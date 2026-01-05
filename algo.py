from collections import defaultdict, deque
from copy import deepcopy


def snapshot(
    step, *, event=None, nodes=[], edges=[], state={},
    node_color={}, nodes_color={}, edges_color={}
):
    return deepcopy(dict(nodes=nodes, edges=edges, step=step, event=event,
                         state=state, node_color=node_color, nodes_color=nodes_color,
                         edges_color=edges_color))


def adjacency(edges, digraph=False):
    adj = defaultdict(list)
    for u, v in edges:
        adj[u].append(v)
        if not digraph: adj[v].append(u)
    return adj


def bfs(edges, start, digraph=False):
    adj = adjacency(edges, digraph=digraph)
    q, v, step = deque([start]), set([start]), 1
    yield snapshot(step, edges=edges, event="init",
                   state={'queue': list(q), 'visited': list(v)},
                   nodes_color={'lightgreen': ('visited', v)})

    while q:
        cur = q.popleft()
        step += 1
        yield snapshot(step, edges=edges, event="dequeue",
                       state={'queue': list(q), 'visited': list(v)},
                       node_color={'orange': ('current', cur)},
                       nodes_color={'lightgreen': ('visited', v)})

        for neigh in adj[cur]:
            if neigh not in v:
                v.add(neigh)
                q.append(neigh)
                step += 1
                yield snapshot(step, edges=edges, event="discover",
                               state={'queue': list(q), 'visited': list(v)},
                               node_color={'red': ('discovered', neigh)},
                               nodes_color={'lightgreen': ('visited', v)},)

    yield snapshot(step+1, edges=edges, event="done",
                   state={'queue': list(q), 'visited': list(v)},
                   nodes_color={'lightgreen': ('visited', v)})


if __name__ == "__main__":
    edges = [('A', 'B'), ('A', 'C'),
            ('B', 'D'), ('B', 'E'),
            ('F', 'C'), ('F', 'E'),]
    print(list(bfs(edges, 'A')))
