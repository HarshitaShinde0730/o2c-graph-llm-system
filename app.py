import streamlit as st
from pyvis.network import Network
from src.graph_builder import build_order_graph
from src.data_loader import load_data
import streamlit.components.v1 as components
from src.query_engine import handle_query

st.set_page_config(layout="wide")

# =========================
# 🌌 UI CSS
# =========================
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #a1c4fd, #c2e9fb, #e0c3fc, #fbc2eb);
    background-size: 300% 300%;
    animation: gradientMove 15s ease infinite;
    color: #111;
}
@keyframes gradientMove {
    0% {background-position: 0% 50%;}
    50% {background-position: 100% 50%;}
    100% {background-position: 0% 50%;}
}
.stApp::before {
    content: "";
    position: fixed;
    width: 100%;
    height: 100%;
    background-image:
        radial-gradient(white 1px, transparent 1px),
        radial-gradient(#ffd6f7 1px, transparent 1px);
    background-size: 30px 30px;
    background-position: 0 0, 15px 15px;
    opacity: 0.05;
    z-index: -1;
}
.card {
    background: rgba(255,255,255,0.3);
    backdrop-filter: blur(15px);
    padding: 15px;
    border-radius: 15px;
    box-shadow: 0 0 15px rgba(0,0,0,0.2);
}
.stButton button {
    background: linear-gradient(135deg, #ff9a9e, #fad0c4);
    border-radius: 10px;
    color: #111;
    border: none;
}
input {
    background: rgba(255,255,255,0.2) !important;
    color: #111 !important;
    border-radius: 8px !important;
}
.block-container {
    padding-top: 2rem;
}
</style>
""", unsafe_allow_html=True)

# =========================
# TITLE
# =========================
st.markdown("## 🔥 O2C Network Graph")

# =========================
# LOAD DATA & GRAPH
# =========================
data = load_data()
G = build_order_graph(data)

# =========================
# METRICS
# =========================
col1, col2, col3 = st.columns(3)
with col1:
    st.markdown(f'<div class="card">📦 Orders<br><h2>{len(data["orders"])}</h2></div>', unsafe_allow_html=True)
with col2:
    st.markdown(f'<div class="card">🚚 Deliveries<br><h2>{len(data["deliveries"])}</h2></div>', unsafe_allow_html=True)
with col3:
    st.markdown(f'<div class="card">💰 Invoices<br><h2>{len(data["invoices"])}</h2></div>', unsafe_allow_html=True)

st.markdown(f"Nodes: {len(G.nodes)} | Edges: {len(G.edges)}")

# =========================
# LAYOUT
# =========================
col1, col2 = st.columns([3, 1])

# =========================
# GRAPH
# =========================
with col1:
    st.markdown('<div class="section"><h4>📊 Order-to-Cash Flow Network</h4>', unsafe_allow_html=True)
    net = Network(height="600px", width="100%", directed=True, bgcolor="#f0f8ff", font_color="#111")

    for node, attr in G.nodes(data=True):
        color = "#a0e7e5" if attr.get("type")=="product" else "#ffd6a5"
        net.add_node(node, label=str(attr.get("name", node)), title=str(attr), color=color, size=15)

    for u,v in G.edges():
        net.add_edge(u,v,color="#888", width=1)

    net.set_options("""
    var options = {
      "physics": {
        "enabled": true,
        "barnesHut": {"gravitationalConstant": -2000,"springLength": 150}
      }
    }
    """)
    net.save_graph("graph.html")
    with open("graph.html", "r", encoding="utf-8") as f:
        html = f.read()
    components.html(html, height=600)
    st.markdown('</div>', unsafe_allow_html=True)

# =========================
# CHAT
# =========================
with col2:
    st.markdown('<div class="section"><h4>💬 Chat with Graph</h4>', unsafe_allow_html=True)

    if "chat" not in st.session_state:
        st.session_state.chat = []

    user_input = st.text_input("Ask something...")

    if st.button("Send") and user_input:
        result = handle_query(user_input, data)
        st.session_state.chat.append(("You", user_input))
        st.session_state.chat.append(("AI", result))

    for role,msg in st.session_state.chat:
        st.markdown(f"<div class='card'><b>{role}:</b> {msg}</div>", unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)