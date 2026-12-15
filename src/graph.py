EDGE_CONTAINS = "CONTAINS"  
EDGE_SYMLINK = "SYMLINK"  


class GraphEdge:
    def __init__(self, src_id, dst_id, edge_type):
        self.src_id = src_id
        self.dst_id = dst_id
        self.edge_type = edge_type


def _without(edges, unwanted):
    return [edge for edge in edges if edge is not unwanted]


def _only_type(edges, edge_type):
    if edge_type is None:
        return list(edges)
    return [edge for edge in edges if edge.edge_type == edge_type]


class DirectedGraph:
    def __init__(self):
        self.outgoing = []
        self.incoming = []

    def add_node(self, node_id):
        if node_id != len(self.outgoing):
            raise ValueError(f"{len(self.outgoing)}")
        self.outgoing.append([])
        self.incoming.append([])

    def add_edge(self, src_id, dst_id, edge_type):
        edge = GraphEdge(src_id, dst_id, edge_type)
        self.outgoing[src_id].append(edge)
        self.incoming[dst_id].append(edge)

    def remove_edges_involving(self, node_id):
        for edge in self.outgoing[node_id]:
            self.incoming[edge.dst_id] = _without(self.incoming[edge.dst_id], edge)
        for edge in self.incoming[node_id]:
            self.outgoing[edge.src_id] = _without(self.outgoing[edge.src_id], edge)
        self.outgoing[node_id] = []
        self.incoming[node_id] = []

    def get_outgoing(self, src_id, edge_type=None):
        return _only_type(self.outgoing[src_id], edge_type)

    def get_incoming(self, dst_id, edge_type=None):
        return _only_type(self.incoming[dst_id], edge_type)

    def edge_count(self):
        return sum(len(edges) for edges in self.outgoing)
