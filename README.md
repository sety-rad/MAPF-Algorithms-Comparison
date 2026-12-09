# Multi-Agent Path Finding: Conflict-Based Search vs. Prioritized Planning

A comparative study of two Multi-Agent Path Finding (MAPF) algorithms: **Conflict-Based Search (CBS)** and **Prioritized Planning (PP)** under varying environment conditions.

## Project Overview

Multi-Agent Path Finding (MAPF) is a fundamental problem in artificial intelligence and multi-agent systems. The objective is to find collision-free paths for multiple agents moving through a shared environment from their individual starting positions to their target destinations.

This project implements and compares two MAPF algorithms:

- Conflict-Based Search (CBS)
- Prioritized Planning (PP)

The algorithms are evaluated based on runtime, solution cost, success rate, environment complexity, agent density, and priority ordering.

## Research Objectives

The main objectives are:

1. Compare the performance of CBS and Prioritized Planning.
2. Investigate how obstacle density affects algorithm performance.
3. Analyze scalability as the number of agents increases.
4. Evaluate different agent prioritization strategies.
5. Identify and analyze algorithm failure cases.

## Algorithms

### 1. Conflict-Based Search (CBS)

CBS is a two-level search algorithm.

- High-level search detects conflicts between agent paths.
- Low-level search replans individual agents using constraints.
- The process continues until a conflict-free solution is found or no solution is available.

### 2. Prioritized Planning

Prioritized Planning plans paths sequentially.

- Agents are assigned a planning order.
- Each agent plans its path while respecting reservations from previously planned agents.
- Previously planned paths and goal positions are reserved to prevent collisions.

## Experimental Methodology

Experiments are conducted on an 8 × 8 grid environment.

The evaluation considers:

- Different numbers of agents.
- Obstacle densities of 10%, 20%, 30%, and 40%.
- Multiple experimental trials.
- Three priority ordering strategies.

### Priority Ordering Strategies

Three strategies are investigated:

- **Random Ordering:** Agents are randomly ordered.
- **Shortest-Path-First:** Agents with shorter Manhattan distances are planned first.
- **Longest-Path-First:** Agents with longer Manhattan distances are planned first.

The priority ordering experiments use 3, 5, and 8 agents, with 20 trials for each configuration.

## Performance Metrics

The following metrics are used:

| Metric | Description |
|---|---|
| Success Rate | Percentage of experiments that find valid solutions |
| Runtime | Execution time of the algorithm |
| Solution Cost | Total path length of all agents |
| Runtime Std | Standard deviation of execution time |
| Cost Std | Standard deviation of solution cost |

## Experimental Results

### 1. Scalability Analysis

Both algorithms achieved a 100% success rate in the reported scalability experiments.

The experiments included 2, 3, 4, and 5 agents, with 10 trials per configuration.

| Algorithm | Agents | Success Rate | Average Cost |
|---|---:|---:|---:|
| CBS | 2 | 100% | 12.1 |
| CBS | 3 | 100% | 16.4 |
| CBS | 4 | 100% | 21.4 |
| CBS | 5 | 100% | 26.6 |
| Prioritized Planning | 2 | 100% | 12.2 |
| Prioritized Planning | 3 | 100% | 16.6 |
| Prioritized Planning | 4 | 100% | 22.2 |
| Prioritized Planning | 5 | 100% | 27.4 |

### 2. Environment Complexity Analysis

A total of 240 algorithm runs were conducted.

| Obstacle Density | Agents | CBS Success Rate | PP Success Rate |
|---|---:|---:|---:|
| 10% | 2 | 100% | 100% |
| 10% | 3 | 100% | 100% |
| 10% | 4 | 100% | 100% |
| 20% | 2 | 100% | 100% |
| 20% | 3 | 100% | 100% |
| 20% | 4 | 80% | 80% |
| 30% | 2 | 40% | 40% |
| 30% | 3 | 60% | 50% |
| 30% | 4 | 30% | 30% |
| 40% | 2 | 30% | 30% |
| 40% | 3 | 10% | 10% |
| 40% | 4 | 30% | 30% |

The results indicate that higher obstacle density generally reduces the probability of finding valid solutions.

### 3. Priority Ordering Analysis

A total of 180 experiments were conducted using three ordering strategies.

| Agents | Strategy | Success Rate | Average Cost |
|---:|---|---:|---:|
| 3 | Random | 55% | 18.91 |
| 3 | Shortest-First | 55% | 18.91 |
| 3 | Longest-First | 55% | 19.09 |
| 5 | Random | 55% | 31.64 |
| 5 | Shortest-First | 55% | 31.00 |
| 5 | Longest-First | 55% | 32.73 |
| 8 | Random | 15% | 59.67 |
| 8 | Shortest-First | 15% | 55.67 |
| 8 | Longest-First | 15% | 59.67 |

Shortest-Path-First achieved the lowest average solution cost in the 5-agent and 8-agent experiments.

However, all three strategies had the same success rate for each agent count in these experiments.

### 4. Failure Analysis

The failure analysis identified the following results:

**Environment Complexity**
- Total experiments: 240
- Failed experiments: 85
- Failure rate: 35.42%

**Failures by algorithm**
- CBS: 42
- Prioritized Planning: 43

**Scalability**
- Total experiments: 80
- Failed experiments: 0
- Failure rate: 0%

**Priority Ordering**
- Total experiments: 180
- Failed experiments: 105
- Failure rate: 58.33%

The highest number of priority-ordering failures occurred in the 8-agent experiments.

## Visualizations

The project generates performance comparison plots for:

### Scalability
- `scalability_success_rate.png`
- `scalability_runtime.png`
- `scalability_cost.png`

### Environment Complexity
- `environment_success_rate.png`
- `environment_runtime.png`
- `environment_cost.png`

### Priority Ordering
- `priority_success_rate.png`
- `priority_runtime.png`
- `priority_cost.png`

### Final Comparison
- `success_rate_comparison.png`
- `average_runtime_comparison.png`
- `average_cost_comparison.png`

All plots are stored in `experiments/results/`.

## Project Structure

```text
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
│   ├── run_priority_experiments.py
│   ├── failure_analysis.py
│   ├── plot_environment_results.py
│   ├── plot_priority_results.py
│   ├── plot_scalability_results.py
│   ├── plot_final_comparison.py
│   │
│   └── results/
│
├── visualization/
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

The project includes 18 manually executed tests covering:

| Component | Tests | Result |
|---|---:|---|
| A* Pathfinding | 5 | PASS |
| Conflict Detection | 5 | PASS |
| Conflict-Based Search | 4 | PASS |
| Prioritized Planning | 4 | PASS |
| **Total** | **18** | **PASS** |

Test coverage includes:
- Basic pathfinding and obstacle avoidance.
- Vertex and edge constraint handling.
- Waiting actions.
- Vertex and edge conflict detection.
- CBS conflict resolution.
- Impossible scenario detection.
- Prioritized Planning collision prevention.
## Experimental Results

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

Run individual test modules using:

```bash
python -m tests.test_astar
python -m tests.test_conflicts
python -m tests.test_cbs
python -m tests.test_prioritized_planning
```
## Limitations

- Experiments are conducted on relatively small grid environments.
- The number of trials is limited.
- Performance may vary with random environment generation.
- Prioritized Planning is sensitive to agent ordering.
- CBS may require significantly more computation in challenging environments.
## Experimental Results


## Future Work

- Evaluate larger grid environments.
- Increase the number of experimental trials.
- Investigate additional priority assignment strategies.
- Explore improved conflict resolution techniques.
- Evaluate more complex MAPF scenarios.

## Conclusion

This project provides an experimental comparison of Conflict-Based Search and Prioritized Planning under different environment conditions.

The results highlight the influence of obstacle density, agent count, and priority ordering on solution quality and algorithm performance.

Neither algorithm dominates in every tested scenario. The choice of algorithm depends on environment complexity, computational requirements, and the desired solution quality.

## Technologies

- Python
- NumPy
- Pandas
- Matplotlib
- A* Search
- Conflict-Based Search
- Multi-Agent Path Finding

---

**Project:** Multi-Agent Path Finding: Conflict-Based Search vs. Prioritized Planning under Varying Environment Conditions
