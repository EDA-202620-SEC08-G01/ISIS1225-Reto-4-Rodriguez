from DataStructures.Graph import digraph as G
from DataStructures.Map import map_linear_probing as mp
from DataStructures.List import array_list as al
from DataStructures.Stack import stack as st
from DataStructures.Priority_queue import priority_queue as pq

def bfs(my_graph, source):
    
    visited_map = mp.new_map(num_elements=G.order(my_graph), load_factor=0.5)
    mp.put(visited_map, source, {"marked": True, "edge_from": None})
    bfs_vertex(my_graph, source, visited_map)
    return visited_map

def bfs_vertex(my_graph, source, visited_map):
    queue = al.new_list()
    al.add_last(queue, source)

    while not al.is_empty(queue):
        current_vertex = al.remove_first(queue)
        adj_list = G.adjacents(my_graph, current_vertex)
    for i in range(al.size(adj_list)):
        neighbor = al.get_element(adj_list, i)
        if not mp.contains(visited_map, neighbor):
                mp.put(visited_map, neighbor, {"marked": True, "edge_from": current_vertex})
                al.add_last(queue, neighbor)

    return visited_map

def has_path_to(key_v, visited_map):
    if not mp.contains(visited_map, key_v):
        return False
    entry = mp.get(visited_map, key_v)
    return (entry and entry.get("marked", False))

def path_to(key_v, visited_map):
    if not has_path_to(key_v, visited_map):
        return None
    path = st.new_stack()
    current = key_v
    
    while current is not None:
        st.push(path, current)
        current = mp.get(visited_map, current)["edge_from"]
        
    return path

def dijkstra(my_graph, source):
    visited_map = mp.new_map(num_elements=G.order(my_graph), load_factor=0.5)
    min_heap = pq.new_heap(is_min_heap=True)
    pq.insert(min_heap, 0, source)
    mp.put(visited_map, source, {"marked": True, "edge_from": None, "distance": 0})
    
    while not pq.is_empty(min_heap):
        current_distance, current_vertex = pq.remove(min_heap)
        
        if current_distance > mp.get(visited_map, current_vertex).get("distance", float('inf')):
            continue
        
        for neighbor in G.adjacent(my_graph, current_vertex):
            distance = current_distance + G.weight(my_graph, current_vertex, neighbor)
            
            existing_entry = mp.get(visited_map, neighbor)
            if existing_entry is not None: 
                existing_distance = existing_entry.get("distance", float('inf'))
            else:
                existing_distance = float('inf')

            if distance < existing_distance:
                mp.put(visited_map, neighbor, {"marked": True, "edge_from": current_vertex, "distance": distance})
                pq.insert(min_heap, distance, neighbor)
                
    return visited_map

def dist_to(key_v, visited_map):
    if not has_path_to(key_v, visited_map):
        return float('inf')
    entry = mp.get(visited_map, key_v)
    return entry.get("distance", float('inf'))

