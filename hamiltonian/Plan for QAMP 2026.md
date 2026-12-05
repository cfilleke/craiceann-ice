We have 4 topics to work on:
 
# 1. Use GIS data to create dual graph

We want to use WAIS satellite datasets as the input for creating the dual graph which can represent the fractures. 

---

# 2. Incorporate Full Ice Model with Recho Hamiltonian

We currently have 2 separate pipelines:
1. Recho Hamiltonian for Crack-Tip failures
2. Full Ice Model for creating the dual graph and predicting the fractures

The Full Ice Model currently has a placeholder for scoring using Recho Hamiltonian. We can complete this function to make our score more realistic. 

The challenge here is translating the local Hamiltonian information into global graph interactions.

---

# 3. Enrich the graph / Hamiltonian with initial conditions (IC), boundary conditions (BC), constitutive relations (CR) and physical parameters
We plan on adding additional parameters and relations in the graph / Hamiltonian to produce realistic results. 
 
This involves:
- Considering what physical parameters are available from the satellite data.
- Learning more about the IC/BC/CR relationships and useful physical parameters.
- Understanding and implementing these relationships and parameters into the graph or the Hamiltonian for realistic results.
 
---

# 4. Optimize graph / Hamiltonian for new QAOA algorithm
We are using the new QAOA algorithm which stores nodes as relationships between the qubits instead of one-to-one node-to-qubit mapping.
We can consider this relationship while working on the graph to see if we can optimize the graph for the new QAOA algorithm.
