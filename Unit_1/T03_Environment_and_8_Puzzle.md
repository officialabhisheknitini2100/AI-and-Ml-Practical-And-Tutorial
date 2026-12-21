# Tutorial 3: Environment properties and 8-puzzle state space

## Environment classification
| Environment | Observability | Dynamics | Outcome |
|---|---|---|---|
| Chess | Fully observable | Static (ignoring clock) | Deterministic |
| Self-driving car | Partially observable | Dynamic | Stochastic |
| Crossword puzzle | Fully observable | Static | Deterministic |

Chess and crossword are discrete and sequential. Chess is multi-agent; crossword is single-agent. A self-driving car environment is continuous, sequential and multi-agent.

## 8-puzzle
An 8-puzzle state is a 3×3 arrangement containing tiles 1–8 and a blank (0). A state is formed by moving the blank one square up, down, left or right when legal.

Goal state:
```text
1 2 3
4 5 6
7 8 0
```
Each legal arrangement is a node; an edge represents one legal blank move. The initial arrangement is the start node and the target arrangement is the goal node.
