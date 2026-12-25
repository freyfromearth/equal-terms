# Equal Terms

An experimental platform for studying how AI teams make decisions under resource constraints.

**Can a team of AI agents make better forecasts than one agent on the same budget?**

I’m Freya Thomsen. I design the experiments for Equal Terms and work with coding agents to build the lab. The comparison is still open. Before comparing forecasts, I need to know whether restarting a worker can change the order in which it handles evidence.

## A restart changed the next request

Two requests were due at the same time. Both survived a restart with their data intact, yet the worker picked the wrong one first. Sorting JSON keys had silently changed the order used to break the tie.

![Zebra arrives first. Restoring a sorted JSON object puts Amber first. An ordered list keeps Zebra first.](figures/restart.svg)

[Read the case study](case-study.md) · [See how I’d compare agents](research.md)

## Reproduce the bug

Run these commands from the repository root with Python 3.10 or newer. The example uses only the standard library and runs offline.

```sh
python3 replay.py
python3 -m unittest -v
```

Look for **Same records? True** alongside **Same order? False** in the first example. Reverse the input and the bug disappears. The ordered list preserves both input orders.

## Inside the lab

The private application uses Python rules to decide how to handle a case. A web console backed by Django lets a reviewer trace a decision back to the evidence and read a dissenting opinion. PostgreSQL transactions protect shared budgets when workers try to reserve the same credits.

I review the rules and test evidence against the behavior I want to measure. For the restart fix, that meant checking which request ran next, even when every saved record matched.

The lab currently uses scripted responses and synthetic data. This repository contains an independent recreation of the queue bug with fictional requests. The full application and its data stay private.
