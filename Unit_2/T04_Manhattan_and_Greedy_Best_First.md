# Tutorial 4: Manhattan distance and Greedy Best-First Search

Given state:
```text
1 2 3
4 0 6
7 5 8
```
Goal state:
```text
1 2 3
4 5 6
7 8 0
```
Only tiles 5 and 8 are displaced. Tile 5 is one move from its goal and tile 8 is one move from its goal.

**Manhattan distance = 1 + 1 = 2.** The blank is not counted.

Greedy Best-First Search selects the frontier state with the smallest heuristic value h(n). It uses h(n) to guide search and does not select based on the total path cost g(n).
