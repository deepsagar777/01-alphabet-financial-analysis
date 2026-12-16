# Methods and mathematical formulation

Historical cutoff: 31 May 2023. Written in December 2026 with AI assistance.

All values are nominal USD millions. The historical financial figures and the fictional decision inputs are stored separately.

Let x_i equal 1 if project i is selected and 0 otherwise. Let c_i be the project cost and v_i,s the assumed net present value under scenario s. For a budget B, require sum(c_i × x_i) ≤ B.

Base-case objective: maximize sum(v_i,base × x_i).

Robust objective: maximize min(sum(v_i,base × x_i), sum(v_i,stress × x_i)).

The model uses a shared stress scenario for all selected projects. It does not mix individually worst outcomes across scenarios. This is a small binary optimization problem. There are 2^5 = 32 possible selections, and enumeration gives the exact optimum for these inputs. Ties favor lower cost, then a deterministic project-ID ordering.

## Worked example

At B = 2000, A + B + D costs 900 + 500 + 600 = 2000. Base NPV is 330 + 200 + 160 = 690; stress NPV is 180 + 120 + 150 = 450. The robust score is min(690,450) = 450.

B + C + E costs 1700 and has base NPV 790 and stress NPV 50. Its robust score is 50.

NPV normally equals the sum of discounted future net cash flows minus the upfront investment. Here the NPV assumptions are supplied directly; no historical data support the invented project values, cash-flow timing or discount rate. Costs are also used in the budget constraint but are not subtracted from NPV again.

## Sensitivity

| Deployment limit | Base-optimal base/stress NPV | Robust-optimal base/stress NPV |
|---:|---:|---:|
| 1000 | 420 / -50 | 330 / 180 |
| 1500 | 620 / 70 | 490 / 330 |
| 2000 | 790 / 50 | 690 / 450 |
| 2500 | 950 / 250 | 690 / 450 |

The robust objective does not improve above the 2000 limit for this candidate set. More money does not automatically create more downside-protected value. The 2500 case is a sensitivity calculation, not a proposal to spend the reserve.

The nine unit tests check both objectives, budget feasibility, all subsets, empty selections, invalid inputs and the option to reject a negative-value investment. They validate code behavior, not the commercial assumptions.
