import time
import os
import csv
csv.field_size_limit(2147483647)
from DataStructures.Graph import digraph as G
from DataStructures.Graph import bfs, dijkstra
from DataStructures.List import array_list as al
from DataStructures.Stack import stack as st
from DataStructures.Map import map_linear_probing as mp


def new_logic():
    """
    Inicializa las estructuras generales para
    representar una red vial.
    """

    catalog = {
        "graphs": {
            "directed": G.new_graph(3000, directed=True),
            "undirected": G.new_graph(3000, directed=False)
        },

        "records": {
            "nodes": mp.new_map(3000, 0.7),
            "edges": mp.new_map(7000, 0.7)
        },

        "collections": {
            "nodes": al.new_list(),
            "edges": al.new_list()
        },

        "status": {
            "loaded": False,
            "node_count": 0,
            "edge_count": 0
        }
    }

    return catalog


def load_data(catalog, filename):
    """
    Lee los archivos CSV de nodos y arcos,
    almacena sus registros y construye
    los grafos de la red vial.
    """

    if catalog["status"]["loaded"]:
        raise ValueError("Los datos ya fueron cargados")

    size = str(filename).strip()

    if size.startswith(("nodes-", "edges-")):
        size = size.split("-")[1].replace(".csv", "")

    if size.isdigit():
        size = size.zfill(2)

    base_path = os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )

    data_path = os.path.join(base_path, "Data")

    files = {
        "nodes": os.path.join(
            data_path, f"nodes-{size}.csv"
        ),
        "edges": os.path.join(
            data_path, f"edges-{size}.csv"
        )
    }

    directed = catalog["graphs"]["directed"]
    undirected = catalog["graphs"]["undirected"]

    #CARGAR VERTICES

    with open(
        files["nodes"],
        encoding="utf-8-sig",
        newline=""
    ) as csv_file:

        for row in csv.DictReader(csv_file):

            node_id = int(row["node_id"])

            node = al.new_list()

            values = (
                node_id,
                float(row["latitude"]),
                float(row["longitude"]),
                row["traffic_signal"].strip().lower() == "true"
            )

            for value in values:
                al.add_last(node, value)

            mp.put(
                catalog["records"]["nodes"],
                node_id,
                node
            )

            al.add_last(
                catalog["collections"]["nodes"],
                node
            )

            G.insert_vertex(
                directed, node_id, node
            )

            G.insert_vertex(
                undirected, node_id, node
            )

            catalog["status"]["node_count"] += 1

    #CARGAR CONEXIONES

    with open(
        files["edges"],
        encoding="utf-8-sig",
        newline=""
    ) as csv_file:

        for row in csv.DictReader(csv_file):

            edge_id = int(row["edge_id"])
            origin = int(row["source"])
            destination = int(row["target"])
            distance = float(row["distance_m"])

            edge = al.new_list()

            values = (
                edge_id,
                origin,
                destination,
                distance,
                float(row["speed_kph"]),
                float(row["travel_time_s"]),
                row["highway"],
                row["oneway"].strip().lower() == "true",
                row["name"].strip() or "Vía sin nombre"
            )

            for value in values:
                al.add_last(edge, value)

            mp.put(
                catalog["records"]["edges"],
                edge_id,
                edge
            )

            al.add_last(
                catalog["collections"]["edges"],
                edge
            )

            G.add_edge(
                directed,
                origin,
                destination,
                distance
            )

            G.add_edge(
                undirected,
                origin,
                destination,
                distance
            )

            catalog["status"]["edge_count"] += 1

    catalog["status"]["loaded"] = True

    return catalog





def comparar_id(a, b):
    return a["node_id"] < b["node_id"]


def contar_nodos_ruta(search_map, origin, target):
    count, curr = 1, target
    while curr != origin:
        info = mp.get(search_map, curr)
        if info is None or info["edge_from"] is None:
            break
        curr = info["edge_from"]
        count += 1
    return count


def req_1(catalog, origin_id, dest_id):
    start = time.perf_counter()
    graph = catalog["graphs"]["directed"]
    nodes_map = catalog["records"]["nodes"]
    edges_list = catalog["collections"]["edges"]

    search = bfs.bfs(graph, origin_id)
    if not bfs.has_path_to(search, dest_id):
        return {"time_ms": (time.perf_counter() - start) * 1000, "found": False}

    # Mapa rápido (origin, destination) -> edge
    pair_map = mp.new_map(al.size(edges_list), 0.7)
    for i in range(al.size(edges_list)):
        e = al.get_element(edges_list, i)
        mp.put(pair_map, (al.get_element(e, 1), al.get_element(e, 2)), e)

    # Reconstruir camino desde la pila
    stack = bfs.path_to(search, dest_id)
    path = al.new_list()
    while not st.is_empty(stack):
        al.add_last(path, st.pop(stack))

    n_nodes = al.size(path)
    n_edges = n_nodes - 1 if n_nodes > 0 else 0
    total_dist, total_time = 0.0, 0.0
    nodes_info, edges_info = al.new_list(), al.new_list()

    for i in range(n_nodes):
        nid = al.get_element(path, i)
        nd = mp.get(nodes_map, nid)
        al.add_last(nodes_info, {"node_id": nid, "lat": al.get_element(nd, 1), "lon": al.get_element(nd, 2)})

        if i < n_edges:
            ed = mp.get(pair_map, (nid, al.get_element(path, i + 1)))
            total_dist += al.get_element(ed, 3)
            total_time += al.get_element(ed, 5)
            al.add_last(edges_info, {
                "edge_id": al.get_element(ed, 0),
                "name": al.get_element(ed, 8),
                "speed": al.get_element(ed, 4),
            })

    return {
        "time_ms": (time.perf_counter() - start) * 1000,
        "found": True,
        "total_nodes": n_nodes,
        "total_edges": n_edges,
        "total_dist": total_dist,
        "total_time": total_time,
        "nodes": nodes_info,
        "edges": edges_info,
    }


def req_4(catalog, origin_id):
    start = time.perf_counter()
    nodes_list = catalog["collections"]["nodes"]
    edges_list = catalog["collections"]["edges"]

    # Construir grafo dirigido con peso = travel_time_s (índice 5)
    graph_time = G.new_graph(al.size(nodes_list), directed=True)
    for i in range(al.size(nodes_list)):
        n = al.get_element(nodes_list, i)
        G.insert_vertex(graph_time, al.get_element(n, 0), n)
    for i in range(al.size(edges_list)):
        e = al.get_element(edges_list, i)
        G.add_edge(graph_time, al.get_element(e, 1), al.get_element(e, 2), al.get_element(e, 5))

    s_dist = dijkstra.dijkstra(catalog["graphs"]["directed"], origin_id)
    s_time = dijkstra.dijkstra(graph_time, origin_id)

    keys = mp.key_set(s_time)
    n_reach = al.size(keys)
    far_t_id, max_t = None, -1.0
    far_d_id, max_d = None, -1.0
    results = al.new_list()

    for i in range(n_reach):
        nid = al.get_element(keys, i)
        # AVISO: Verifica si tu dijkstra retorna directamente el mapa de vértices
        t_val = mp.get(s_time, nid)["dist_to"]
        d_val = mp.get(s_dist, nid)["dist_to"]

        if t_val > max_t or (t_val == max_t and nid < far_t_id):
            max_t, far_t_id = t_val, nid
        if d_val > max_d or (d_val == max_d and nid < far_d_id):
            max_d, far_d_id = d_val, nid

        al.add_last(results, {
            "node_id": nid,
            "t_nodes": contar_nodos_ruta(s_time, origin_id, nid),
            "min_t": t_val,
            "d_nodes": contar_nodos_ruta(s_dist, origin_id, nid),
            "min_d": d_val,
        })

    # AVISO: Cambia merge_sort si tu array_list usa otro nombre de ordenamiento
    results = al.merge_sort(results, comparar_id)

    return {
        "time_ms": (time.perf_counter() - start) * 1000,
        "reachable": n_reach,
        "unreachable": catalog["status"]["node_count"] - n_reach,
        "far_t": far_t_id,
        "far_d": far_d_id,
        "nodes": results,
    }






# Funciones para medir tiempos de ejecucion


def get_time():
    """
    devuelve el instante tiempo de procesamiento en milisegundos
    """
    return float(time.perf_counter()*1000)


def delta_time(start, end):
    """
    devuelve la diferencia entre tiempos de procesamiento muestreados
    """
    elapsed = float(end - start)
    return elapsed
