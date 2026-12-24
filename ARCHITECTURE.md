# Architecture: Bowl Outline

## Overview

The points of a bowl are given in any order. The task is to find the length of its outline without the open top. Finds the length of a bowl shape from a set of points.

## Diagram

```mermaid
flowchart LR
  n0["Points<br/><small>In any order</small>"]
  n1["Sort<br/><small>Left to right</small>"]
  n2["Lower hull<br/><small>Drop inner points</small>"]
  n3["Length<br/><small>Rounded result</small>"]
  n0 --> n1
  n1 --> n2
  n2 --> n3
```

## Components

| Component | Location | Responsibility |
|---|---|---|
| Solution | `ques1.py` | Complete solution |

## Data flow

1. Read the points
2. Find both walls
3. Build the lower hull
4. Add up the lengths

## Key design decisions

- Sorting first makes one pass enough

## Limitations and current status

**Status:** Completed - live tested

- One solved question
- The task text is not in the folder, so the goal is read from the code
- It reads only the first case and prints no message for wrong input
