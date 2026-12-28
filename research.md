# Can a team beat one forecaster?

**The question is open.** I’ve designed the comparison and haven’t run the study. Scripted cases help check how the software handles decisions. They can’t establish whether a team makes better forecasts.

## What counts as a fair comparison?

I want to know whether mixing models helps agents catch mistakes they might otherwise share. I’d compare a solo forecaster, a team using the same model and a team using different models. The same-model team helps separate the effect of working together from the effect of mixing models.

Each setup gets the same questions, evidence cutoff, access rights, forecast horizon and deadline. The whole team shares the spending ceiling and the total token, tool and call limits available to the solo agent. Either side can spend less. I’ll report actual spending and coverage across all assignments.

## How a better score can mislead

Imagine four shipments. All four arrive on time. The team skips the two storm routes and agrees with the solo agent on the two clear routes. These numbers are fictional.

| Chance of arriving on time | Solo | Team |
| --- | ---: | ---: |
| Two clear routes, each | 90% | 90% |
| Two storm routes, each | 60% | No forecast |
| Shipments covered | 4 of 4 | 2 of 4 |
| Mean Brier loss on answered questions | 0.085 | 0.010 |

The Brier score averages squared probability errors. Lower is better. A 90% forecast for an on-time arrival incurs a loss of 0.01. A 60% forecast incurs 0.16. Averaging the four losses gives the solo agent 0.085.

**On the two shipments both answered, they tie at 0.010.** Skipping the storm routes accounts for the team’s entire apparent advantage.

## What I’d report

I’d show error on shared questions alongside each setup’s coverage, calibration, response times and actual spending. I’d keep unanswered questions in the coverage denominator and distinguish deliberate skips from failed attempts. Even a fair comparison on shared questions leaves open how the team would have done on the routes it skipped.

[Back to Equal Terms](README.md) · [Restart case study](case-study.md)
