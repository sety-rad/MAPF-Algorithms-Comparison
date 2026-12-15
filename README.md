# Multi-Agent Path Finding: Conflict-Based Search vs. Prioritized Planning

A comparative study of two Multi-Agent Path Finding (MAPF) algorithms: **Conflict-Based Search (CBS)** and **Prioritized Planning (PP)** under varying environment conditions.

## Project Overview

Multi-Agent Path Finding (MAPF) is a fundamental problem in artificial intelligence and multi-agent systems. The objective is to find collision-free paths for multiple agents moving through a shared environment from their individual starting positions to their target destinations.

This project implements and compares two MAPF algorithms:
* **Conflict-Based Search (CBS)**
* **Prioritized Planning (PP)**

The algorithms are evaluated based on runtime, solution cost, success rate, environment complexity, agent density, and priority ordering.

## Research Objectives

The main objectives are:
1. Compare the performance of CBS and Prioritized Planning.
2. Investigate how obstacle density affects scenario reachability and algorithm performance.
3. Analyze scalability as the number of agents increases.
4. Evaluate different agent prioritization strategies.
5. Identify and analyze algorithm failure cases.

## Algorithms

### 1. Conflict-Based Search (CBS)
CBS is a two-level optimal search algorithm:
* **High-level search** detects vertex and edge conflicts between agent paths and builds a Conflict Tree (CT).
* **Low-level search** replans individual agent paths using space-time A* while respecting accumulated constraints.
* To prevent unbounded search on highly congested instances, CBS is configured with a node expansion limit (`max_expansions = 5000`).

### 2. Prioritized Planning (PP)
Prioritized Planning plans paths sequentially:
* Agents are assigned a planning order.
* Each agent plans its path using space-time A* while treating previously planned trajectories and target goal positions as dynamic obstacles in a reservation table.

## Experimental Methodology

Experiments are conducted on **8 × 8** grid environments (for scalability and priority ordering) and **10 × 10** grid environments (for obstacle density complexity). The evaluation considers:
* Different numbers of agents.
* Obstacle densities of 10%, 20%, 30%, and 40%.
* Multiple experimental trials per configuration.
* Three priority ordering strategies.

### Priority Ordering Strategies
Three strategies are investigated on an **8 × 8** grid with 3, 5, and 8 agents (50 trials per configuration; 450 total runs):
* **Random Ordering:** Agents are randomly ordered.
* **Shortest-Path-First:** Agents with shorter Manhattan distances are planned first.
* **Longest-Path-First:** Agents with longer Manhattan distances are planned first.

## Performance Metrics

| Metric | Description |
| --- | --- |
| Success Rate | Percentage of valid experiments that find collision-free solutions |
| Runtime | Execution time of the algorithm (seconds) |
| Solution Cost | Total path length (sum of costs) of all agents |
| Runtime Std | Standard deviation of execution time |
| Cost Std | Standard deviation of solution cost |

## Experimental Results

### 1. Scalability Analysis (8 × 8 Grid)
Both algorithms achieved a 100% success rate across 2, 3, 4, and 5 agents (10 trials per configuration; 80 total runs), with CBS never producing a higher total path cost (PP matched CBS on most instances across the experiments; mean gap ≈ 0.5 on the 346 mutually solved environment-complexity instances).

| Algorithm | Agents | Success Rate | Average Cost |
| --- | --- | --- | --- |
| CBS | 2 | 100% | 12.1 |
| CBS | 3 | 100% | 16.4 |
| CBS | 4 | 100% | 21.4 |
| CBS | 5 | 100% | 26.6 |
| Prioritized Planning | 2 | 100% | 12.2 |
| Prioritized Planning | 3 | 100% | 16.6 |
| Prioritized Planning | 4 | 100% | 22.2 |
| Prioritized Planning | 5 | 100% | 27.4 |

### 2. Environment Complexity Analysis (10 × 10 Grid)
A total of 720 algorithm runs were conducted (30 valid trials per configuration across 4 obstacle densities and 3 agent counts). Random grids where any agent's goal was unreachable from its start were identified via BFS and filtered out before benchmarking.

#### Unreachable Random Scenario Rate
Higher obstacle densities substantially increase the proportion of randomly generated maps with disconnected start-goal pairs:

| Obstacle Density | Agents | Valid Trials | Discarded Maps | Unreachable Rate |
| --- | --- | --- | --- | --- |
| 10% | 2 | 30 | 0 | 0.0% |
| 10% | 3 | 30 | 1 | 3.2% |
| 10% | 4 | 30 | 1 | 3.2% |
| 20% | 2 | 30 | 0 | 0.0% |
| 20% | 3 | 30 | 3 | 9.1% |
| 20% | 4 | 30 | 2 | 6.3% |
| 30% | 2 | 30 | 8 | 21.1% |
| 30% | 3 | 30 | 14 | 31.8% |
| 30% | 4 | 30 | 39 | 56.5% |
| 40% | 2 | 30 | 67 | 69.1% |
| 40% | 3 | 30 | 174 | 85.3% |
| 40% | 4 | 30 | 162 | 84.4% |

#### Algorithm Performance on Reachable Instances

| Obstacle Density | Agents | CBS Success | PP Success | CBS Avg Cost | PP Avg Cost | CBS Runtime (s) | PP Runtime (s) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 10% | 2 | 100.0% | 100.0% | 14.90 | 15.10 | 0.0024 | 0.0013 |
| 10% | 3 | 100.0% | 100.0% | 20.00 | 20.10 | 0.0012 | 0.0019 |
| 10% | 4 | 100.0% | 100.0% | 29.53 | 30.33 | 0.0019 | 0.0041 |
| 20% | 2 | 100.0% | 100.0% | 15.47 | 15.50 | 0.0016 | 0.0012 |
| 20% | 3 | 100.0% | 100.0% | 23.23 | 23.93 | 0.0115 | 0.0036 |
| 20% | 4 | 100.0% | 100.0% | 30.00 | 30.83 | 0.0096 | 0.0040 |
| 30% | 2 | 100.0% | 100.0% | 15.47 | 15.50 | 0.0030 | 0.0011 |
| 30% | 3 | 100.0% | 96.7% | 25.00 | 25.48 | 0.0073 | 0.0035 |
| 30% | 4 | 93.3% | 93.3% | 33.61 | 34.32 | 1.5505 | 0.0109 |
| 40% | 2 | 100.0% | 96.7% | 15.70 | 15.86 | 0.0048 | 0.0035 |
| 40% | 3 | 100.0% | 76.7% | 25.43 | 25.30* | 0.5172 | 0.0155 |
| 40% | 4 | 93.3% | 93.3% | 31.18 | 33.64 | 1.5998 | 0.0150 |

*\*Note: At 40% obstacle density with 3 agents, PP's slightly lower mean cost reflects only the 23/30 easier instances it solved, whereas CBS solved all 30/30 instances including tightly coupled bottlenecks.*

CBS solved 98.89% (356/360) of reachable instances, failing only on 4 congested 4-agent scenarios that exceeded the 5,000-node expansion cap. Prioritized Planning solved 96.39% (347/360) of instances, failing on 13 instances (10 solved by CBS as priority-induced deadlocks, and 3 coinciding with CBS hitting its expansion cap; its lowest success rate was 76.7% at 40% density with 3 agents). On congested maps (30%–40% density with 3–4 agents), PP ran roughly 2× to ~142× faster than CBS based on mean runtime.

### 3. Priority Ordering Analysis (8 × 8 Grid)
A total of 450 runs were conducted across three ordering strategies (50 trials per agent count).

| Agents | Strategy | Success Rate | Average Cost | Cost Std | Average Runtime (s) |
| --- | --- | --- | --- | --- | --- |
| 3 | Shortest-First | 100% | 16.94 | 4.46 | 0.0011 |
| 3 | Random | 100% | 17.20 | 4.66 | 0.0012 |
| 3 | Longest-First | 100% | 17.44 | 4.68 | 0.0012 |
| 5 | Shortest-First | 100% | 29.20 | 6.48 | 0.0032 |
| 5 | Random | 100% | 30.06 | 7.10 | 0.0038 |
| 5 | Longest-First | 100% | 30.86 | 7.37 | 0.0042 |
| 8 | Shortest-First | 100% | 46.96 | 10.18 | 0.0079 |
| 8 | Random | 100% | 48.82 | 10.26 | 0.0099 |
| 8 | Longest-First | 100% | 50.14 | 10.65 | 0.0101 |

All three strategies achieved a 100% success rate across all 450 runs. However, **Shortest-Path-First** produced the lowest average total path cost across all three agent counts (paired Wilcoxon signed-rank test vs. Longest-First: $p < 0.01$; vs. Random: $p < 0.05$, uncorrected — note that at 3 agents $p = 0.044$ would not survive multiple-comparison correction). At 5 and 8 agents, Shortest-First also showed slightly lower average runtime, while 3-agent runtimes were essentially tied (~1.1–1.2 ms).

### 4. Failure Analysis
Across all **1,250** individual algorithm executions:
* **Scalability (80 runs):** 0 failures (0.00% failure rate).
* **Priority Ordering (450 runs):** 0 failures (0.00% failure rate).
* **Environment Complexity (720 runs):** 17 failures (2.36% failure rate; 97.64% overall success rate):
  * **CBS:** 4 failures (1.11% failure rate) — all caused by reaching the `max_expansions = 5000` node cap.
  * **Prioritized Planning:** 13 failures (3.61% failure rate) — 10 of them were solved by CBS (priority-induced deadlocks), and 3 coincided with CBS hitting its expansion cap.

## Visualizations

### Algorithm Comparison
![Success Rate](experiments/results/success_rate_comparison.png)
![Runtime](experiments/results/average_runtime_comparison.png)
![Solution Cost](experiments/results/average_cost_comparison.png)

### Environment Complexity
![Environment Success](experiments/results/environment_success_rate.png)
![Environment Runtime](experiments/results/environment_runtime.png)
![Environment Cost](experiments/results/environment_cost.png)

### Priority Ordering
![Priority Success](experiments/results/priority_success_rate.png)
![Priority Runtime](experiments/results/priority_runtime.png)
![Priority Cost](experiments/results/priority_cost.png)

### Scalability Analysis
![Scalability Success](experiments/results/scalability_success_rate.png)
![Scalability Runtime](experiments/results/scalability_runtime.png)
![Scalability Cost](experiments/results/scalability_cost.png)

## Project Structure


```

MAPF-Algorithms-Comparison/
│
├── algorithms/
│   ├── astar.py
│   ├── cbs.py
│   └── prioritized_planning.py
│
├── environment/
│   ├── grid.py
│   └── conflicts.py
│
├── experiments/
│   ├── environment_complexity.py
│   ├── scalability.py
│   ├── priority_strategies.py
│   ├── priority_stats.py
│   ├── failure_analysis.py
│   ├── plot_environment_results.py
│   ├── plot_priority_results.py
│   ├── plot_scalability_results.py
│   ├── plot_final_comparison.py
│   └── results/
│
├── visualization/
├── tests/
├── main.py
├── requirements.txt
└── README.md

```

## Installation

Clone the repository:
```bash
git clone https://github.com/sety-rad/MAPF-Algorithms-Comparison.git
cd MAPF-Algorithms-Comparison

```

Install dependencies:

```bash
pip install -r requirements.txt

```

## Usage

Run the main comparison:

```bash
python main.py

```

Run experiments:

```bash
python -m experiments.scalability
python -m experiments.environment_complexity
python -m experiments.priority_strategies
python -m experiments.priority_stats
python -m experiments.failure_analysis

```

Generate plots:

```bash
python -m experiments.plot_scalability_results
python -m experiments.plot_environment_results
python -m experiments.plot_priority_results
python -m experiments.plot_final_comparison

```

## Testing and Validation

The project includes 18 verification tests covering:

| Component | Tests | Result |
| --- | --- | --- |
| A* Pathfinding | 5 | PASS |
| Conflict Detection | 5 | PASS |
| Conflict-Based Search | 4 | PASS |
| Prioritized Planning | 4 | PASS |
| **Total** | **18** | **PASS** |

Run individual test modules using:

```bash
python -m tests.test_astar
python -m tests.test_conflicts
python -m tests.test_cbs
python -m tests.test_prioritized_planning

```

## Limitations

* Experiments are conducted on relatively small grid environments (8 × 8 and 10 × 10).
* Randomly generated grids at high obstacle densities (30%–40%) frequently produce disconnected start-goal pairs and require BFS reachability filtering.
* CBS is bounded by a node expansion cap (`max_expansions = 5000`) to ensure tractable runtimes on congested bottlenecks.
* In Prioritized Planning, agent ordering noticeably impacts total solution cost (and runtime at 5–8 agents), though not success rate in the tested 8 × 8 configurations.

## Future Work

* Evaluate larger benchmark maps (e.g., MovingAI warehouse and city grids).
* Investigate heuristic conflict selection (e.g., ICBS / Bypassing Conflicts) to reduce CBS high-level node expansions.
* Explore dynamic priority assignment and conflict-driven priority ordering in Prioritized Planning.

## Conclusion

This project provides an experimental comparison of Conflict-Based Search and Prioritized Planning across 1,250 benchmark runs. CBS never produced a higher cost than PP (with PP matching it on most of the 346 mutually solved environment-complexity instances; mean gap ≈ 0.5), whereas Prioritized Planning offered substantially faster execution on congested maps (up to ~142× faster on 4-agent grids) at the cost of slightly higher average solution length and occasional deadlocks in tight environments.

## Technologies

* Python
* NumPy
* Pandas
* Matplotlib
* SciPy
