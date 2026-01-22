# MIT Campus Pathfinder

Finding the shortest route between MIT buildings while minimizing outdoor walking distance using graph-based depth-first search.

## Overview

This project solves a constrained shortest path problem on a graph representation of the MIT campus. Given a start building, destination building, and a maximum outdoor distance constraint, the algorithm finds the shortest total path that doesn't exceed the outdoor walking limit.

## Problem

Walking between MIT buildings in the winter can be cold. This program finds the shortest path between two buildings while allowing users to constrain how much of that path is spent outdoors.

## Approach

- **Graph Representation**: Buildings are nodes, paths between them are weighted edges with two weights (total distance and outdoor distance)
- **Algorithm**: Optimized Depth-First Search with backtracking
- **Optimization**: Pruning paths that exceed the best distance found so far

## Files

| File | Description |
|------|-------------|
| `graph.py` | Graph data structures (Node, Edge, WeightedEdge, Digraph) |
| `ps2.py` | Main implementation (load_map, get_best_path, directed_dfs) |
| `mit_map.txt` | MIT campus map data |
| `test_load_map.txt` | Test file for load_map function |

## Usage

```python
from ps2 import load_map, directed_dfs

# Load the MIT campus map
campus_map = load_map("mit_map.txt")

# Find shortest path from building 32 to 56 with max 100m outdoors
path = directed_dfs(campus_map, "32", "56", max_total_dist=99999, max_dist_outdoors=100)

print(path)  # ['32', '36', '26', '16', '56']
```

## Map Data Format

Each line in the map file contains four space-separated values:

```
source destination total_distance outdoor_distance
```

Example:
```
32 36 70 0
```
This represents an edge from building 32 to 36 with total distance 70m and 0m outdoors.

## Running Tests

```bash
python ps2.py
```

## Key Concepts

- **Objective Function**: Minimize total distance traveled
- **Constraint**: Total outdoor distance must not exceed a given maximum
- **Cycle Detection**: Prevents infinite loops by tracking visited nodes in current path
- **Pruning**: Skips paths that already exceed the best known distance

## Author

Farhan


