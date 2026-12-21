# Tutorial 12: Min-Max and Alpha-Beta Pruning

## Minimax
1. Generate the game tree from the current board.
2. Assign utility values to terminal states.
3. At MAX nodes, select the largest child value.
4. At MIN nodes, select the smallest child value.
5. Continue backing values up to the root to select the best move.

## Alpha-Beta pruning
- **Alpha (α):** the best value MAX can guarantee so far.
- **Beta (β):** the best value MIN can guarantee so far.
- When **α ≥ β**, remaining siblings can be pruned because they cannot change the final decision.

Alpha-Beta pruning returns the same optimal value as minimax but can examine fewer nodes. The exact trace depends on the supplied game tree and the order in which children are visited.
