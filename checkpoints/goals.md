# Scaling up the Quantum Model of Ice Fracture

Source: <https://github.com/qiskit-advocate/qamp-2026/issues/21>  
State: open · Opened by @cfilleke on 2026-11-15T17:02:56Z · Last updated 2026-12-01T16:06:59Z  
Copied verbatim from the issue body and comments; snapshot taken 2026-12-10.

---

## Issue body

# Scaling up the Quantum Model of Ice Fracture

## Description
This project is a substantial extension of the work done for [Ice Shelf Calving: a Graph Theoretic Approach with Quantum Computing](https://github.com/qiskit-advocate/qamp-2025/issues/44)" the deliverables of which are in: [the github repo 'craicean-ice'](https://github.com/cfilleke/craiceann-ice).

Specifically we are looking to: 

- scale up the number of ice cracks modeled using [Towards large-scale quantum optimization solvers with few qubits](https://www.nature.com/articles/s41467-024-55346-z)
- scale up the number of ice cracks modeled by mapping the algorithm to Nighthawk
- scale up the quantum/classical iteration using a 
- develop plug-ins to model realistic ice fracture in nature, including 3D effects, the effect of water, salt, and various forcing mechanisms at the boundaries. The videos 
- extract crack geometries from GIS data of the West Antarctic Ice Shelf (WAIS), from several years
- run many scaled-up models with observed crack geometries in order to compare the model's predictions based on one year to what actually happened the following year. 

## Deliverables

**Primary Deliverables:**
- Vector Maps of WAIS ice cracks year-on-year and decade-on-decade
- Interactive Jupyter notebooks with tutorials demonstrating import of Geographical Information Systems (GIS)  glacial crack data and running the craiceann model to make predictions
- Research papers and technical reports to the [AGU](https://www.agu.org/), [IGSOC](https://www.igsoc.org/) and [IEEE](https://www.ieee.org/), among others.
- Open-source application or tool for glaciologists to map and predict ice shelf calving and collapse
- Comprehensive documentation on importing GIS data on ice cracks and using the model software to make predictions of ice shelf calving, cracking and collapse
- Blog posts and educational content for schools, universities, research groups and government officials
- Benchmarking results and analysis of scaled-up models with observed crack geometries in order to compare the model's predictions based on one year to what actually happened the following year. 
- A demonstration of the craiceann-ice model running on a Quantum-Centric Super Computer (QCSC) using  [SLURM](https://slurm.schedmd.com/) / [QRMI](https://quantum.cloud.ibm.com/docs/en/guides/qrmi). 

**Minimal Viable Product (MVP):**
- A scaled-up and well-documented craiceann-ice model with realistic crack geometry 
- A demonstration video and code for the scaled-up craiceann-ice model 


## Mentors

**Name:** Cheryl Anne Fillekes PhD
**GitHub:** @cfilleke
**What I do:** I am an IBM systems engineer with over 5 years quantum development experience and a PhD in nonlinear computational geophysics. [Examples of my current and previous work are available here. ](https://www.researchgate.net/profile/C-A-Fillekes/research)
**Time Zone:** EST (UTC -5)
**Mentoring Approach:** I'm learning too! 

**Name:** Jack G Bray
**GitHub:** @JackGBray
**What I do:** A soon-to-graduate student of physics and computer science at Monash University with 3 years quantum computing experience, I am a primary contributor to  [craiceann-ice](https://github.com/cfilleke/craiceann-ice) starting with its previous incarnation as a [QAMP 2025 project](https://github.com/qiskit-advocate/qamp-2025/issues/44).
**Time Zone:** AEDT (UTC +11)

**Name:**  David Griedel
**GitHub:** @Davo911
**What I do:** An infrastructure devops engineer at IBM with 3 years quantum computing experience, I am also a primary contributor to  [craiceann-ice](https://github.com/cfilleke/craiceann-ice) starting with its previous incarnation as a [QAMP 2025 project](https://github.com/qiskit-advocate/qamp-2025/issues/44).
**Time Zone:** CET (UTC +1)


**Type of mentee sought:** The ideal mix of mentees will include some mixture of backgrounds in GIS data extraction and/or the use of quantum computing to model classical engineering problems, i.e. fluid mechanics, fracture mechanics and/or the deformation of elastoplastic materials. 

**Prerequisites:** An understanding of QAOA and its implementation in Qiskit using any applicable computer language. Python, Rust, C, Julia and/or NetworkX/Retworkx familiarity a real plus! 

**Number of mentees sought:** 5-7

**Additional Information:**
- **Time commitment (for mentees):** 5-10 hours per week
- **Prerequisites:** ability to develop and run quantum circuits, plus some GIS knowledge
- **Bonus Resources:**  It would be really helpful if one or more mentees have access to Quantum-Centered Supercomputer Center resources for developing hybrid iterative quantum/classical models using [SLURM](https://slurm.schedmd.com/) / [QRMI](https://quantum.cloud.ibm.com/docs/en/guides/qrmi). 

---

Checklist after creating this issue:
- [x] Submit the [Project Proposal Form]((link in [#qamp-announcements](https://discord.com/channels/1275388429231984640/1560228453075263528/1562048592775221381) channel in Discord))
- [x] Submit the 2026 Mentor Sign-up Form if I am a mentor (link in the [#qamp-announcements](https://discord.com/channels/1275388429231984640/1560228453075263528/1562048592775221381) channel on Discord)
OR
- [ ] Submit the 2026 QAMP Application Form if I am a mentee (link in the [#qamp-announcements](https://discord.com/channels/1275388429231984640/1560228453075263528/1562048592775221381) channel on Discord)


---

## Comments (5)

### Comment 1 — @IliaFazeli · 2026-11-16T09:29:03Z

<https://github.com/qiskit-advocate/qamp-2026/issues/21#issuecomment-6912577425>

Hey @cfilleke, thanks for the project proposal! I was wondering which of the deliverables you think would be realistic in the scope of this project?


### Comment 2 — @cfilleke · 2026-11-16T13:52:44Z

<https://github.com/qiskit-advocate/qamp-2026/issues/21#issuecomment-6918359027>

> Hey @cfilleke, thanks for the project proposal! I was wondering which of the deliverables you think would be realistic in the scope of this project?

We will aim for a Minimum Viable Product (MVP) that implements the new scaling algorithm, runs on the Nighthawk processor, and produces realistic results for realistic crack geometries by end of year. 

A paper in progress due Jan 1 2027 can showcase those results; the first draft  for the special issue of [Annals of Glaciology ](https://www.cambridge.org/core/journals/annals-of-glaciology) associated with [a presentation based on the previous QAMP group's work](https://youtu.be/NzcMH_g5ga4) at the [International Glaciological Society Symposium on ‘Interactions of Ice Sheets and Glaciers with the Ocean’](https://igs2026.ucsd.edu/) . (The full [playlist ]( https://youtube.com/playlist?list=PLclqrVbIe8fw) is also available.)

Ideally at EOY we should all be able to run & modify our own branches of the model. We can then devote ourselves to running benchmarks for comparison with various GIS data sets, debugging, developing demos and documentation, and implementing optimizations, error mitigation & correction as required to improve the model accuracy. We'll get as far as we get down each of those roads, and by then each mentee will have chosen which road to lead on.

If we get a mentee or additional mentor with access to QCSC resources, the goal of implementing this iterative classical/quantum hybrid model on SLURM will come into scope. 

Note that 'realistic' is doing a lot of hidden heavy lifting here with regard to ice sheet fracture: extracting vector data such as crack geometries from GIS data is no small task; though the data are free, storage and expertise is not. Progress in this area would be anything from observing published images of some known ice crack features before and after crack growth and drawing pictures of them for use in MVP benchmarks, to developing a module to extract these features from satellite data and ground observations, and make them available to the model in a suitable vector format. 


### Comment 3 — @kunal-belapurkar · 2026-11-19T02:21:44Z

<https://github.com/qiskit-advocate/qamp-2026/issues/21#issuecomment-6997717117>

I have applied to this project!


### Comment 4 — @derajohnson · 2026-11-19T17:39:30Z

<https://github.com/qiskit-advocate/qamp-2026/issues/21#issuecomment-7017041392>

I have applied to this project!


### Comment 5 — @quantum-kittens · 2026-11-23T18:27:50Z

<https://github.com/qiskit-advocate/qamp-2026/issues/21#issuecomment-7110199236>

@kunal-belapurkar and @derajohnson have been assigned as mentees to this project!


<!-- This document made with IBM Bob, 2026-12-10 -->
