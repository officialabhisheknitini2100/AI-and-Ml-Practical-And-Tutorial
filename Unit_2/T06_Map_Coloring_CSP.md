# Tutorial 6: Map-Coloring as a CSP

- **Variables:** regions A, B, C and D.
- **Domains:** {Red, Green, Blue}.
- **Constraints:** adjacent regions must have different colors.
- **Example adjacency:** A-B, A-C, B-C, B-D and C-D.

## Backtracking procedure
1. Select an unassigned region.
2. Assign a color from its domain.
3. Check whether the assignment violates any adjacency constraint.
4. If there is a conflict, undo the assignment and try another color.
5. Continue until all regions have valid colors.

One valid assignment is:
- A = Red
- B = Green
- C = Blue
- D = Red

A and D can both be Red because they are not adjacent in the example graph.
