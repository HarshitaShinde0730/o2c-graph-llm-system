from pyvis.network import Network
from graph_builder import build_order_graph
from data_loader import load_data

# Load data
data = load_data()

# Build graph
G = build_order_graph(data)

print(f"Nodes: {len(G.nodes)} | Edges: {len(G.edges)}")

# Create network
net = Network(
    height="850px",
    width="100%",
    directed=True,
    bgcolor="#f8fafc",
    font_color="#0f172a"
)

# 🎨 Final Color System
color_map = {
    # CORE FLOW
    "order": "#2563eb",
    "order_item": "#16a34a",
    "schedule": "#f59e0b",
    "delivery": "#7c3aed",
    "invoice": "#dc2626",
    "payment": "#0891b2",
    "journal": "#334155",

    # SIDE DATA
    "customer": "#94a3b8",
    "product": "#cbd5e1"
}

# Node Styling Logic
for node, attr in G.nodes(data=True):
    node_type = attr.get("type")

    # Core vs Side
    if node_type in ["order", "order_item", "schedule", "delivery", "invoice", "payment", "journal"]:
        size = 25
        opacity = 1
    else:
        size = 12
        opacity = 0.5

    net.add_node(
        node,
        label=node,
        color=color_map.get(node_type, "#94a3b8"),
        size=size,
        level=attr.get("level", 0),
        borderWidth=1.5
    )

# Edges
for u, v in G.edges():
    net.add_edge(
        u, v,
        color="#cbd5e1",
        width=1.2,
        smooth={"type": "cubicBezier"}
    )

# Layout (CLEAN LEFT → RIGHT)
net.set_options("""
var options = {
  "layout": {
    "hierarchical": {
      "enabled": true,
      "direction": "LR",
      "levelSeparation": 160,
      "nodeSpacing": 120
    }
  },
  "physics": {
    "enabled": false
  },
  "interaction": {
    "hover": true
  }
}
""")

# Show graph
net.show("sap_o2c_graph.html")