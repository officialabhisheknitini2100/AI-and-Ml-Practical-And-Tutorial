# Tutorial 8: Resolution refutation

Prove Q using the clauses (P ∨ Q) and ¬P.

**Step 1 — Given clauses**
- C1 = (P ∨ Q)
- C2 = (¬P)

**Step 2 — Resolve on P**

Resolving (P ∨ Q) with (¬P) removes the complementary literals P and ¬P. The resulting clause is:

**Q**

**Step 3 — Refutation**

To prove Q by refutation, assume its negation ¬Q. Resolve Q with ¬Q to obtain the empty clause (□).

The empty clause represents a contradiction. Therefore, the assumption ¬Q is false and **Q follows** from the original clauses.
