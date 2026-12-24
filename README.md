# Bowl Outline

Finds the length of a bowl shape from a set of points.

<!-- demo:start -->
[![Watch the demo of Bowl Outline](./demo-thumbnail.jpg)](https://drive.google.com/file/d/107su6BHjvfyWX33ZJVD6HH1KhESG0Lyf/view)

**[Watch the video on Google Drive](https://drive.google.com/file/d/107su6BHjvfyWX33ZJVD6HH1KhESG0Lyf/view)** (2:53, AI voice) · [Architecture](./ARCHITECTURE.md) · [Narration script](./DEMO_SCRIPT.md)

**Status:** Completed - live tested
<!-- demo:end -->

## The problem

The points of a bowl are given in any order. The task is to find the length of its outline without the open top.

## What it does

- Two walls and a lower curve
- Ignores points inside the shape
- Fast sorting based method

## How it works

```mermaid
flowchart LR
    n00["Points<br/>In any order"]
    n10["Sort<br/>Left to right"]
    n20["Lower hull<br/>Drop inner points"]
    n30["Length<br/>Rounded result"]
    n00 --> n10
    n10 --> n20
    n20 --> n30
```

## Components

| Part | Where | What it does |
|---|---|---|
| Solution | `ques1.py` | Complete solution |

## Design decisions

- Sorting first makes one pass enough

## Run it

```
python ques1.py
```

## Built with

Python, standard library

## Known limits

- One solved question
- The task text is not in the folder, so the goal is read from the code
