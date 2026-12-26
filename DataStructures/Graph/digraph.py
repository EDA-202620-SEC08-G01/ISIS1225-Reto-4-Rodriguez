from DataStructures.Graph import edge as edg
from DataStructures.Map import map_linear_probing as mp
from DataStructures.Graph import vertex as vtx

def new_graph(order):
    return {"vertices": mp.new_map(order, 0.5), "num_edges": 0}

def insert_vertex(graph, key_u, info_u):
    vertex = vtx.new_vertex(key_u, info_u)
    mp.put(graph["vertices"], key_u, vertex)
    return graph

def add_edge(graph, key_u, key_v, weight=1.0):
    vertex_u = mp.get(graph["vertices"], key_u)
    vertex_v = mp.get(graph["vertices"], key_v)
    if vertex_u is None or vertex_v is None:
        raise ValueError("One or both vertices not found in the graph.")
    edge = edg.new_edge(key_v, weight)
    mp.put(vertex_u["adjacents"], key_v, edge)
    graph["num_edges"] += 1
    return graph

def contains_vertex(graph, key_u):
    return mp.contains(graph["vertices"], key_u)

def order(graph):
    return mp.size(graph["vertices"])

def size(graph):
    return graph["num_edges"]



def vertices(my_graph):
    return mp.key_set(my_graph["vertices"])

def degree(my_graph, key_u):
    vertex = mp.get(my_graph["vertices"], key_u)
    if vertex is None:
        raise Exception("El vertice no existe")
    return mp.size(vertex["adjacents"])

def get_vertex_information(my_graph, key_u):
    vertex = mp.get(my_graph["vertices"], key_u)
    if vertex is None:
        raise Exception("El vertice no existe")
    return vertex["value"]

def adjacents(my_graph, key_u):
    vertex = mp.get(my_graph["vertices"], key_u)
    if vertex is None:
        raise Exception("El vertice no existe")
    return mp.key_set(vertex["adjacents"])

def edges_vertex(my_graph, key_u):
    vertex = mp.get(my_graph["vertices"], key_u)
    if vertex is None:
        raise Exception("El vertice no existe")
    return mp.value_set(vertex["adjacents"])

def get_vertex(my_graph, key_u):
    return mp.get(my_graph["vertices"], key_u)

def update_vertex_info(my_graph, key_u, new_info_u):
    vertex = mp.get(my_graph["vertices"], key_u)
    if vertex is not None:
        return None
    return my_graph