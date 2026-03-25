import networkx as nx

def build_order_graph(data):

    G = nx.DiGraph()

    orders = data['orders']
    items = data['order_items']
    deliveries = data['delivery_items']

    # 🔹 Orders
    for _, row in orders.iterrows():
        G.add_node(row['salesOrder'], type="order")

    # 🔹 Order → Product
    for _, row in items.iterrows():
        G.add_node(row['material'], type="product")
        G.add_edge(row['salesOrder'], row['material'])

    # 🔹 Order → Delivery
    for _, row in deliveries.iterrows():
        G.add_node(row['deliveryDocument'], type="delivery")
        G.add_edge(row['referenceSdDocument'], row['deliveryDocument'])

    return G