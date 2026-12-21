# Tutorial 5: Hill-Climbing trace and local maxima

Hill climbing starts from an initial state and evaluates its neighbouring states.

**Procedure:**
1. Start at the given initial state.
2. Evaluate all available neighbouring states.
3. Move to the neighbour with the best evaluation if it improves the current state.
4. Repeat until no neighbour is better.

A **local maximum** is better than its immediate neighbours but is not the global maximum. A **plateau** is a flat region where neighbouring states have equal values. A **ridge** may require a sequence of moves that do not immediately improve the score.

Random-restart hill climbing and simulated annealing are methods that can help overcome some of these problems.
