# Tutorial 14: Confusion-matrix metrics

Given:
- TP = 45
- TN = 40
- FP = 5
- FN = 10

Total = 45 + 40 + 5 + 10 = 100

**1. Accuracy**

Accuracy = (TP + TN) / Total = (45 + 40) / 100 = **85%**

**2. Precision**

Precision = TP / (TP + FP) = 45 / (45 + 5) = **90%**

**3. Recall**

Recall = TP / (TP + FN) = 45 / (45 + 10) = 45/55 = **81.82%**

**4. F1-score**

F1 = 2 × Precision × Recall / (Precision + Recall)

= 2 × 0.90 × 0.8182 / (0.90 + 0.8182)

= **85.71%**
