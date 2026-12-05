I have started learning about GIS. 

I found out GIS datasets usually have the following 2 types of data formats:
1. Vector (Nodes and edges that can be easily converted into a network)
2. Raster (Image data which requires additional processing before converting into a network)

---

For the initial POC, I explored a 2002-2022 Thwaites vector dataset with fracture information to understand how the fractures develop over time.

<img width="398" height="398" alt="image" src="https://github.com/user-attachments/assets/acd96c7a-67c3-4549-b808-464a2e128022" />

(Banerjee, D., Alley, K., Lilien, D., Luckman, A., Muto, A., Pettit, E. C., et al. (2025) "Pinning-point shear-zone fractures in Thwaites Eastern Ice Shelf (2002 - 2022)" U.S. Antarctic Program (USAP) Data Center. doi: https://doi.org/10.15784/601903)


<img width="1000" height="800" alt="thwaites_fractures_2002_2022" src="https://github.com/user-attachments/assets/4bf469c0-69b1-4f0b-9cce-af4ab0bf33ee" />

We can see that it is important to consider the ice shelf velocity as the fractures move forward with time.

---

I wonder if we can use this rectangular fracture dataset to create our dual graph.  

<img width="1148" height="576" alt="image" src="https://github.com/user-attachments/assets/6b599927-4d51-4688-8f10-f74796b6a3b1" />

<img width="561" height="425" alt="image" src="https://github.com/user-attachments/assets/595d63c9-5cdf-4ae5-adfc-3074bb3bddf3" />

Here,
- The rectangular area would form the grid / lattice
- The fractures would form the fracture dual-graph

---

Building further, I explored if we can identify node types for describing the fracture geometry as suggested in David J. Sanderson, David C.P. Peacock, Casey W. Nixon, Atle Rotevatn, "Graph theory and the analysis of fracture networks" https://doi.org/10.1016/j.jsg.2018.04.011

<img width="1063" height="490" alt="image" src="https://github.com/user-attachments/assets/360f6650-8adc-4791-a1b4-5336e47643fe" />


`I-nodes (Green): 111`
`Y-nodes (Yellow): 1`
`X-nodes (Red): 17`
`Other nodes: 0`
`Total nodes: 129`
`Total edges: 91`
`Average degree:  1.4108527131782946`

We can see that this feature changes based on the region. 
- The leftmost region has dense green nodes. 
- The central region has brick structure with red nodes.
- The rightmost region has parallel and isolated fractures.

I suppose we can calculate this as a local feature of the dual-graph going forward.
