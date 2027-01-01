
import json
import os
import pathlib

import numpy as np
import pytest

NOTEBOOK = os.environ.get("PCE_NOTEBOOK", "Full_Ice_Model_PCE.ipynb")


@pytest.fixture(scope="session")
def ns():
    cells = ["".join(c["source"]) for c in json.loads(pathlib.Path(NOTEBOOK).read_text())["cells"]
             if c["cell_type"] == "code"]
    space = {}
    exec(next(c for c in cells if "import math" in c and "generate_preset_pass_manager" in c and "def " not in c), space)
    for marker in ["def build_selection_qubo", "def pce_num_qubits",
                   "def build_pce_brickwork_ansatz", "def pce_loss_and_grad", "class PCEEvaluator"]:
        exec(next(c for c in cells if marker in c), space)
    return space


# 3 bonds: bonds 0 and 1 touch (share node (0,1)); bond 2 is far away.  Stress scores 1.0, 0.6, 0.2.
EDGES = [((0, 0), (0, 1)), ((0, 1), (0, 2)), ((5, 5), (5, 6))]
SCORES = dict(zip(EDGES, [1.0, 0.6, 0.2]))


# Step 1: the QUBO (the scoring system)
def test_step1_best_choice_has_the_lowest_cost(ns):
    q = ns["build_selection_qubo"](EDGES, SCORES, k_new=2, beta=0.5)
    cost = lambda z: ns["qubo_energy"](q, z)
    assert cost([1, 1, 0]) == pytest.approx(-2.1)    # top 2 scores + they touch -> best
    assert cost([1, 0, 1]) == pytest.approx(-1.2)
    assert cost([0, 1, 1]) == pytest.approx(-0.8)


def test_step1_wrong_number_of_bonds_is_penalised(ns):
    q = ns["build_selection_qubo"](EDGES, SCORES, k_new=2, beta=0.5)
    assert ns["qubo_energy"](q, [1, 0, 0]) == pytest.approx(4.0)     # only 1 bond
    assert ns["qubo_energy"](q, [1, 1, 1]) == pytest.approx(2.7)     # 3 bonds
    assert ns["qubo_energy"](q, [0, 0, 0]) == pytest.approx(20.0)    # none


def test_step1_scores_are_scaled_so_the_best_is_one(ns):
    tiny = {e: s * 1e-3 for e, s in SCORES.items()}
    q = ns["build_selection_qubo"](EDGES, tiny, k_new=2, beta=0.5)
    assert q["s"].max() == pytest.approx(1.0)


# Step 2: encoding bonds into qubit pairs
def test_step2_number_of_qubits(ns):
    assert ns["pce_num_qubits"](10) == 4      # 3 * C(4,2) = 18 slots
    assert ns["pce_num_qubits"](60) == 7      # 3 * C(7,2) = 63 slots
    assert ns["pce_num_qubits"](87) == 9      # 3 * C(9,2) = 108 slots


# Step 3: the circuit
def test_step3_circuit_size(ns):
    qc = ns["build_pce_brickwork_ansatz"](5, 4)
    assert qc.num_parameters == 50            # 2 angles x 5 qubits x 5 rounds
    assert qc.count_ops()["cz"] == 8


def test_step3_cz_gates_only_join_neighbours(ns):
    qc = ns["build_pce_brickwork_ansatz"](7, 4)
    for gate in qc.data:
        if gate.operation.name == "cz":
            a, b = (qc.find_bit(q).index for q in gate.qubits)
            assert abs(a - b) == 1


# Step 4: the loss
def test_step4_loss_and_gradient(ns):
    q = dict(m=3, c=20.0, a=np.array([-16, -15.6, -15.2]),
             Q=np.array([[0, 9.5, 10], [9.5, 0, 10], [10, 10, 0]]))
    ev = np.array([-0.30, 0.05, 0.20])
    loss, grad = ns["pce_loss_and_grad"](ev, q, alpha=7.0, nu=3.0)
    assert loss == pytest.approx(0.871, abs=1e-3)

    # the hand-written gradient must agree with a numerical one
    h = 1e-6
    for i in range(3):
        up, down = ev.copy(), ev.copy()
        up[i] += h; down[i] -= h
        numeric = (ns["pce_loss_and_grad"](up, q, 7.0, 3.0)[0]
                   - ns["pce_loss_and_grad"](down, q, 7.0, 3.0)[0]) / (2 * h)
        assert grad[i] == pytest.approx(numeric, abs=1e-5)


# Step 5: the evaluator
def test_step5_evaluator_gives_correct_correlators(ns):
    from qiskit.quantum_info import Statevector
    from qiskit_aer import AerSimulator
    from qiskit_aer.primitives import EstimatorV2

    enc = ns["build_pce_encoding"](10)
    observables = ns["pce_observables"](enc)
    circuit = ns["build_pce_brickwork_ansatz"](enc["n"], 2)
    evaluator = ns["PCEEvaluator"](circuit, observables, EstimatorV2(), AerSimulator(), precision=0.0)

    theta = np.random.default_rng(0).uniform(-np.pi, np.pi, circuit.num_parameters)
    result = evaluator(theta)[0]
    assert result.shape == (10,)                       # one correlator per bond

    # compare with an independent calculation
    state = Statevector(circuit.assign_parameters(dict(zip(circuit.parameters, theta))))
    expected = [state.expectation_value(o).real for o in observables]
    np.testing.assert_allclose(result, expected, atol=1e-8)


def test_step5_correlator_slopes_has_the_right_shape(ns):
    from qiskit_aer import AerSimulator
    from qiskit_aer.primitives import EstimatorV2

    enc = ns["build_pce_encoding"](10)
    circuit = ns["build_pce_brickwork_ansatz"](enc["n"], 2)
    evaluator = ns["PCEEvaluator"](circuit, ns["pce_observables"](enc), EstimatorV2(),
                                   AerSimulator(), precision=0.0)
    _, jac = evaluator.correlator_slopes(np.zeros(circuit.num_parameters))
    assert jac.shape == (10, circuit.num_parameters)   # bonds x angles