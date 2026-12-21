# Tutorial 11: Two-level Tic-Tac-Toe game tree

A game tree represents possible moves as branches. Each node is a board state and each edge is a legal move.

**Construction:**
1. Start with the given 3×3 board as the root node.
2. Generate a child node for every legal empty square where X can move.
3. From each child, generate the possible replies by O.
4. Evaluate terminal states: X win = +1, draw = 0, O win = −1.
5. Back up the values through the tree.

X is the MAX player and chooses the move with the highest backed-up value. O is the MIN player and chooses the move with the lowest value.

The center and corners are generally strong opening choices. The exact optimal move depends on the board state supplied in the question.
