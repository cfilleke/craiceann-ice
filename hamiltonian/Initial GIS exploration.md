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

Exploring rectangular fracture dataset to create our dual graph.  

<img width="1042" height="474" alt="image" src="https://github.com/user-attachments/assets/65f0ee9e-c8e1-4e9d-9353-8cdc4739da12" />


Here,
- The rectangular area forms the ice grid / lattice
- The fractures form the fracture dual-graph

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

I suppose we can calculate this as a local feature of the dual-graph which can be used for scoring if we can understand how the degrees or nodes impact the fracture mechanics.

---

Exploring ESA Antarctica Ice Velocity dataset between 2014-01-01 and 2021-12-31 (https://esa-earthcode.github.io/polar_hackathon/access-8/).

**Visualizing Ice Velocity with the fracture network**

https://github.com/user-attachments/assets/ec92d0b3-04fd-46f1-8d72-2d208f19b0bb

We can see that:
- The northern half of the graph has a increasing velocity in western direction over time.
- The southern half is relatively static, likely indicating the Antarctic ocean.
- The south-east corner has high velocity, but it is away from the fracture data and does not affect the fractures directly.

**Grid transforming based on Ice velocity**

https://github.com/user-attachments/assets/ee7ea7e3-7c69-4abd-bb8f-b86d88f45239

The grid approximately follows the fractures.

---

Exploring moving frame of reference for specific fractures

<img width="1320" height="720" alt="thwaites moving frame of reference" src="https://github.com/user-attachments/assets/1e81fb6a-3cdb-474a-ae53-2bcf614551d1" />

