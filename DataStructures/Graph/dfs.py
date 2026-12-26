from DataStructures.Graph import digraph as G
from DataStructures.Map import map_linear_probing as mp
from DataStructures.List import array_list as al
from DataStructures.Stack import stack as st


def dfs(my_graph, source):

    visited_map = mp.new_map(num_elements=G.order(my_graph), load_factor=0.5)
    mp.put(visited_map, source, {"marked": True, "edge_from": None})
    dfs_vertex(my_graph, source, visited_map)
    return visited_map


def dfs_vertex(my_graph, vertex, visited_map):
    adj_list = G.adjacents(my_graph, vertex)
    for i in range(al.size(adj_list)):
        w = al.get_element(adj_list, i)
        if not mp.contains(visited_map, w):
            mp.put(visited_map, w, {"marked": True, "edge_from": vertex})
            dfs_vertex(my_graph, w, visited_map)
    return visited_map


def has_path_to(key_v, visited_map):
    return mp.contains(visited_map, key_v)


def path_to(key_v, visited_map):
    if not has_path_to(key_v, visited_map):
        return None

    path = st.new_stack()
    curr = key_v
    while curr is not None:
        st.push(path, curr)
        info = mp.get(visited_map, curr)
        curr = info["edge_from"]
    return path