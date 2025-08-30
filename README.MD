## How to Run

### Option 1: Default Settings
```bash
python3 run.py
```
Runs both BFS and IDS algorithms with default puzzle configuration.

### Option 2: BFS Only
```bash
arguments: python run.py <algorithm> <initial_state> <goal_state> <container_storage>
python3 run.py bfs "800" "440" "853"
```
Runs only the BFS algorithm with custom parameters.

### Option 3: IDS Only
```bash
arguments: python run.py <algorithm> <initial_state> <goal_state> <container_storage>
python3 run.py ids "800" "440" "853"
```
Runs only the IDS algorithm with custom parameters.

### Option 4: Both Algorithms with Custom Parameters
```bash
arguments: python run.py <algorithm> <initial_state> <goal_state> <container_storage>
python3 run.py both "800" "440" "853"
```
Runs both BFS and IDS algorithms with custom parameters.

# Water Pouring Puzzle

## Problem Description
A classic water pouring puzzle where you have three containers with capacities 8, 5, and 3 units. The goal is to split the water so that you end up with 4 units in the first container, 4 units in the second container, and 0 units in the third container.


## Components

### 1. Performance Measure
- **Metric**: Number of steps required to reach the solution
- **Goal**: Achieve the water distribution (4, 4, 0)

## 2. Environment
- **Container 1**: Capacity 8 units
- **Container 2**: Capacity 5 units  
- **Container 3**: Capacity 3 units

### 3. Actuators
- Pour water from one bottle to another
- Available actions: pour between any two containers


### 4. Sensors
- Monitor the current water level in each container
- Track how full each container is

## State-Space Model

### Initial State
- **Container 1**: 8 units (full)
- **Container 2**: 0 units (empty)
- **Container 3**: 0 units (empty)

### Actions
- Pour water from one container to another
- Each pour operation transfers water until either:
  - The source container is empty, or
  - The destination container is full

### Transition Model
- Water moves from source container to destination container
- State changes based on pour operations
- Each action results in a new state configuration

### Goal Test
- **Target State**: (4, 4, 0)
- **Container 1**: Must contain exactly 4 units
- **Container 2**: Must contain exactly 4 units
- **Container 3**: Must contain exactly 0 units

### Path Cost
- **Cost per action**: 1 unit
- **Total cost**: Number of pour operations performed
- **Objective**: Minimize the total number of steps to reach the goal




Analysis
On both instances, **BFS** and **IDS** found optimal solutions with the same **solution cost** and **depth**, as expected for unit-cost domains.  
However, **BFS** was significantly more **efficient** here:
- For `[8,0,0] → [4,4,0]`, BFS expanded **15** nodes vs IDS **78** due to IDS re-exploring nodes at each depth limit.
- BFS also kept a smaller **max frontier** (3 vs 11) in our runs, though note that in other domains BFS may require far more memory because it stores a whole layer of the tree; IDS keeps memory roughly linear in depth.
- BFS’s explicit `visited` prevents duplicates. IDS used path-based duplicate avoidance (no global visited), trading extra work for optimality and low memory.
**Takeaway:** In small, shallow state spaces like these jugs instances, BFS is generally faster. IDS is attractive when the solution depth is unknown and memory is tight.