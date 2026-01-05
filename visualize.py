import matplotlib.animation as animation
import matplotlib.pyplot as plt
import networkx as nx
from toolz import curry


@curry
def draw_state(
    fig, ax, pos, states, idx, digraph=False,
    draw_kwargs=None, handles_kwargs=None, legend_kwargs=None
):
    ax.clear()
    s = states[idx]

    G = nx.DiGraph() if digraph else nx.Graph()
    G.add_nodes_from(s["nodes"])
    G.add_edges_from(s["edges"])

    legend_entries = {k: v for v, (k, _) in s["nodes_color"].items()}
    node_color_map = {n: c for c, (_, nodes) in s["nodes_color"].items()
                      for n in nodes}

    legend_entries.update({k: v for v, (k, _) in s["node_color"].items()})
    node_color_map.update({n: c for c, (_, n) in s["node_color"].items()})
    node_colors = [node_color_map.get(n, "lightgray") for n in G.nodes()]

    legend_entries.update({k: v for v, (k, _) in s["edges_color"].items()})
    edge_color_map = {e: c for c, (_, edges) in s["edges_color"].items()
                      for e in edges}
    edge_colors = [edge_color_map.get(e, "black") for e in G.edges()]

    nx.draw_networkx(G, pos=pos, ax=ax, node_color=node_colors,
                     edge_color=edge_colors, **draw_kwargs or {})

    legend_handles = [plt.Line2D([0], [0], markerfacecolor=c,
                                 label=lbl, **handles_kwargs or {})
                      for lbl, c in legend_entries.items()]

    ax.legend(handles=legend_handles, loc='upper right', **legend_kwargs or {})

    t = f"Step {s['step']}/{len(states)}"
    if s["event"]: t += f" - {s['event']}"
    if s["state"]:
        state_str = ", ".join(f"{k}: {v}" for k, v in s["state"].items())
        t += f"\n{state_str}"

    ax.set_title(t)
    ax.axis("off")
    fig.tight_layout()
    fig.canvas.draw_idle()


def visualize(
    states, seed=None, digraph=False, fig_kwargs=None,
    draw_kwargs=None, handles_kwargs=None, legend_kwargs=None
):
    states = list(states)

    G_init = nx.DiGraph() if digraph else nx.Graph()
    G_init.add_nodes_from(states[0]["nodes"])
    G_init.add_edges_from(states[0]["edges"])
    pos = nx.spring_layout(G_init, seed=seed, k=0.5)

    fig, ax = plt.subplots(**fig_kwargs or {})
    draw_fn = draw_state(fig, ax, pos, states, digraph=digraph,
                         draw_kwargs=draw_kwargs,
                         handles_kwargs=handles_kwargs,
                         legend_kwargs=legend_kwargs)

    current_index = 0
    def on_key(event):
        nonlocal current_index
        if event.key == "right":
            current_index = (current_index + 1) % len(states)
            draw_fn(current_index)
        elif event.key == "left":
            current_index = (current_index - 1) % len(states)
            draw_fn(current_index)

    fig.canvas.mpl_connect("key_press_event", on_key)
    draw_fn(0)
    return fig, draw_fn


def animate(
    states, filename, *, writer=animation.PillowWriter(fps=1),
    seed=None, viz_kwargs=None, ani_kwargs=None,
):
    viz_kwargs = viz_kwargs or {'draw_kwargs': None, 'handles_kwargs': None,
                                'legend_kwargs': None}
    fig, draw = visualize(states, seed=seed, digraph=False, **viz_kwargs)
    ani = animation.FuncAnimation(fig, draw, frames=len(states), **ani_kwargs or {})
    ani.save(filename, writer=writer)


if __name__ == "__main__":
    from algo import bfs

    edges = [('A', 'B'), ('A', 'C'),
             ('B', 'D'), ('B', 'E'),
             ('F', 'C'), ('F', 'E'),]
    states = bfs(edges, 'A')

    fig, _ = visualize(
        states,
        seed=42,
        draw_kwargs={"node_size": 1500, "edgecolors": "k", "width": 2,
                     "linewidths": 2, "with_labels": True},
        handles_kwargs={"marker": 'o', "color": "w", "markersize":10},
        legend_kwargs={"fontsize": 10, "framealpha": 0.9}
    )
    plt.show()
