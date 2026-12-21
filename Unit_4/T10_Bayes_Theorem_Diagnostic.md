# Tutorial 10: Prior, conditional and posterior probability

Assume:
- Disease prevalence: P(D) = 0.01
- Sensitivity: P(+|D) = 0.95
- False-positive rate: P(+|¬D) = 0.05

**Prior probability:** P(D) = 0.01.

**Conditional probability:** P(+|D) = 0.95.

Using Bayes’ theorem:

P(D|+) = P(+|D) × P(D) / [P(+|D) × P(D) + P(+|¬D) × P(¬D)]

= (0.95 × 0.01) / [(0.95 × 0.01) + (0.05 × 0.99)]

= 0.0095 / 0.059

= **0.1610 = 16.10%**

Therefore, the posterior probability of disease after a positive test is approximately 16.10% under these assumptions.
