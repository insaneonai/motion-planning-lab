# Autonomous Navigation Lab

A project-based journey into:

- pathfinding
- autonomous navigation
- obstacle avoidance
- motion planning
- robotics-inspired simulation

The goal of this repository is to gradually build intuition for how real autonomous systems navigate and avoid collisions in real time.

---

# 🛠️ Tech Stack

## Core
- Python
- NumPy

## Visualization
- Pygame

## Geometry
- Shapely

## Optimization
- CVXPY
- OSQP

## Physics Simulation
- PyBullet

---

# 🟢 Phase 1 — Graph Navigation Foundations

## 🎯 Goal
Learn how pathfinding and shortest path algorithms work.

## Topics
- Grid representation
- Graph traversal
- Heuristics
- Priority queues

## Algorithms
- DFS
- BFS
- Dijkstra
- A*

## Deliverable
✅ Interactive Pathfinding Visualizer

### Features
- Draw obstacles
- Set source & destination
- Visualize search
- Compare algorithms

## Outcome
Understand:
- graph-based navigation
- shortest path search
- heuristic planning

---

# 🟡 Phase 2 — Continuous Motion & Steering

## 🎯 Goal
Move from grid-based movement to smooth autonomous motion.

## Topics
- Vectors
- Velocity
- Acceleration
- Steering forces

## Behaviors
- Seek
- Flee
- Arrive
- Wander

## Deliverable
✅ Autonomous Agent Simulator

### Features
- Smooth movement
- Velocity visualization
- Steering behaviors

## Outcome
Understand:
- continuous movement systems
- steering behaviors
- reactive motion

---

# 🔵 Phase 3 — Reactive Obstacle Avoidance

## 🎯 Goal
Learn real-time obstacle avoidance.

## Topics
- Collision detection
- Raycasting
- Repulsion fields
- Steering correction

## Algorithms
- Potential Fields
- Wall avoidance
- Obstacle steering

## Deliverable
✅ Real-Time Obstacle Avoidance Simulator

### Features
- Static obstacles
- Sensor rays
- Avoidance vectors
- Steering visualization

## Outcome
Understand:
- local obstacle avoidance
- reactive navigation
- geometric collision intuition

---

# 🔴 Phase 4 — Predictive Collision Avoidance

## 🎯 Goal
Predict future collisions before they happen.

## Topics
- Relative velocity
- Collision cones
- Trajectory prediction
- Time-to-collision

## Algorithms
- Velocity Obstacles (VO)
- Reciprocal Velocity Obstacles (RVO)
- ORCA

## Deliverable
✅ Dynamic Multi-Agent Simulator

### Features
- Moving agents
- Predictive avoidance
- Future trajectory rendering
- Crowd navigation

## Outcome
Understand:
- predictive planning
- cooperative avoidance
- safe velocity selection

---

# 🟣 Phase 5 — Robot Kinematics & Constraints

## 🎯 Goal
Learn physically feasible robot motion.

## Topics
- Turning radius
- Acceleration limits
- Nonholonomic motion
- Feasible trajectories

## Algorithms
- Dubins paths
- Trajectory rollout

## Deliverable
✅ Car/Drone Kinematic Simulator

### Features
- Constrained turning
- Acceleration limits
- Realistic motion

## Outcome
Understand:
- robot motion constraints
- feasible trajectory generation

---

# 🟠 Phase 6 — Optimization Foundations

## 🎯 Goal
Understand optimization-based motion planning.

## Topics
- Convex sets
- Constraints
- Quadratic Programming
- KKT conditions

## Tools
- CVXPY
- OSQP

## Deliverable
✅ QP-Based Motion Optimizer

### Features
- Safe velocity optimization
- Obstacle constraints
- Goal-directed optimization

## Outcome
Understand:
- convex optimization
- QP-based planning
- robotics optimization intuition

---

# 🔴 Phase 7 — Optimization-Based Motion Planning

## 🎯 Goal
Build modern real-time trajectory planners.

## Topics
- Trajectory optimization
- Receding horizon control
- Safe corridor planning
- MPC intuition

## Algorithms
- Dynamic Window Approach (DWA)
- MPC
- QP trajectory optimization

## Deliverable
✅ Real-Time Trajectory Planner

### Features
- Dynamic obstacle avoidance
- Trajectory rollout
- Optimization loop
- Constraint visualization

## Outcome
Understand:
- MPC intuition
- real-time planning systems
- optimization-based navigation

---

# ⚫ Phase 8 — Sensor Simulation & Perception

## 🎯 Goal
Learn navigation under uncertainty.

## Topics
- Lidar simulation
- Occupancy grids
- Sensor noise
- Visibility

## Deliverable
✅ Sensor-Based Navigation Simulator

### Features
- Fake lidar
- Noisy sensing
- Partial observability

## Outcome
Understand:
- sensor limitations
- uncertainty in robotics
- perception-aware navigation

---

# ⚪ Phase 9 — Physics & Robotics Simulation

## 🎯 Goal
Integrate navigation with realistic physics.

## Topics
- Rigid body dynamics
- Drone stabilization
- Trajectory tracking
- Force application

## Tools
- PyBullet

## Deliverable
✅ Autonomous Drone/Robot Simulator

### Features
- Realistic physics
- Sensor integration
- Trajectory tracking
- Obstacle avoidance

## Outcome
Understand:
- robotics simulation
- physics-aware planning
- autonomous system integration

---

# 🟢 Phase 10 — Research-Level Systems

## 🎯 Goal
Understand and reproduce modern motion planning research.

## Topics
- Nonlinear MPC
- Safe RL
- Differentiable planning
- Trajectory optimization

## Deliverables
- Paper reproductions
- Planner benchmarks
- Custom experiments

## Outcome
Understand:
- modern robotics planning
- optimization-based autonomy
- research-level navigation systems

---

# 📖 Recommended Resources

## Motion & Steering
- The Nature of Code

## Game AI
- Programming Game AI by Example — Mat Buckland

## Optimization
- Convex Optimization — Stephen Boyd

## Robotics
- Probabilistic Robotics — Sebastian Thrun

---

# 🚀 Final Goal

By the end of this roadmap, the objective is to understand:

- graph search
- reactive navigation
- predictive collision avoidance
- optimization-based planning
- trajectory optimization
- robotics-inspired autonomous systems
