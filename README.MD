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


### 3. Sensors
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


