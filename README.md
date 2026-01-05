# Graph Algorithm Visualizer

Step-by-step graph algorithm visualization with NetworkX and Matplotlib.

![BFS Example](bfs.gif)

## Installation

```bash
pip install graphette
```

## Quick Start

```python
from graphette import visualize, Config
from graphette.algo import bfs

edges = [('A', 'B'), ('A', 'C'), ('B', 'D')]
states = bfs(edges, 'A')

# Interactive visualization (arrow keys to navigate)
fig, _ = visualize(states, config=Config(seed=42))

# Or save as GIF
from graphette.visualize import animate
animate(states, 'bfs.gif')
```

## Custom Algorithms

Create a generator that yields `snap()` snapshots:

```python
from graphette.models import snap, h
from graphette.algo import adjacency
from graphette import visualize

def dfs(edges, start):
    adj = adjacency(edges)
    stack, visited = [start], set()

    while stack:
        cur = stack.pop()
        if cur in visited:
            continue
        visited.add(cur)

        yield snap(
            h("lightgreen", "visited", n=visited),
            h("orange", "current", n=[cur]),
            e=edges, ev="visit",
            s={'visited': list(visited)}
        )

        stack.extend(n for n in adj[cur] if n not in visited)

edges = [('A', 'B'), ('B', 'C')]
visualize(dfs(edges, 'A'))
```

### Creating Snapshots

Use `snap()` to create snapshots with concise syntax:

```python
from graphette.models import snap, h

# snap(highlights..., e=edges, ev=event, n=nodes, s=state)
snap(
    h("green", "visited", n=[1, 2, 3]),      # Highlight: color, label, nodes/edges
    h("red", "current", n=[4]),
    e=[('A', 'B'), ('B', 'C')],               # edges
    ev="discover",                            # event
    s={'queue': [1, 2, 3]}                    # algorithm state
)
```

### Highlights

Highlights define what to color and label. Use `h()` shorthand:

```python
h(color, label=None, n=None, e=None)

# Examples:
h("lightgreen", "visited", n=[1, 2, 3])
h("orange", "current", n=[cur])
h("red", e=[(u, v)])  # edge-only highlight
```

### Visualization Config

```python
from graphette import visualize, Config

config = Config(
    seed=42,                    # layout seed for reproducibility
    digraph=False,              # directed graph?
    layout_kwargs={...},        # networkx spring_layout kwargs
    draw_kwargs={...},          # networkx draw_networkx kwargs
    fig_kwargs={...},           # matplotlib subplot kwargs
)

visualize(states, config=config)
```

## Requirements

`matplotlib>=3.5.0`, `networkx>=3.0`, `toolz>=0.10.0`
