from DataStructures.List import array_list as al
from DataStructures.Priority_queue import pq_entry as pq

def default_compare_lower_value(father_node, child_node):
    return pq.get_priority(father_node) <= pq.get_priority(child_node)

def default_compare_higher_value(father_node, child_node):
    return pq.get_priority(father_node) >= pq.get_priority(child_node)

def new_heap(is_min_heap=True):
    if is_min_heap:
        cmp_function = default_compare_lower_value
    else:
        cmp_function = default_compare_higher_value
        
    elementos = al.new_list()
    al.add_last(elementos, None)

    return {
        "size": 0,
        "elements": elementos,
        "cmp_function": cmp_function
    }

def swim(my_heap, pos):
    while pos > 1:
        parent = pos // 2
        actual = al.get_element(my_heap["elements"], pos)
        padre = al.get_element(my_heap["elements"], parent)
        
        if priority(my_heap, padre, actual):
            break
        else:
            al.exchange(my_heap["elements"], pos, parent)
            pos = parent
            
def insert(my_heap, priority, value):
    my_entry = pq.new_pq_entry(priority, value)
    al.add_last(my_heap["elements"], my_entry)
    my_heap["size"] += 1
    swim(my_heap, my_heap["size"])
    
def priority(my_heap, parent, child):
    return my_heap["cmp_function"](parent, child)

def size(my_heap):
    return my_heap["size"]

def is_empty(my_heap):
    return size(my_heap) == 0

def sink(my_heap, pos):
    while 2 * pos <= my_heap["size"]:
        menor = 2 * pos
        if menor+1 <= my_heap["size"]:
            hijo_izq = al.get_element(my_heap["elements"], menor)
            hijo_der = al.get_element(my_heap["elements"], menor + 1)
            if priority(my_heap, hijo_der, hijo_izq):
                menor += 1
        actual = al.get_element(my_heap["elements"], pos)
        hijo_menor = al.get_element(my_heap["elements"], menor)
        if priority(my_heap, actual, hijo_menor):
            break
        else:
            al.exchange(my_heap["elements"], pos, menor)
            pos = menor

def exchange(my_heap, pos1, pos2):
    al.exchange(my_heap["elements"], pos1, pos2)
    return my_heap


def get_first_priority(my_heap):
    if is_empty(my_heap):
        return None
    primero = al.get_element(my_heap["elements"], 1)
    return pq.get_value(primero)


def remove(my_heap):
    if is_empty(my_heap):
        return None
    
    primero = al.get_element(my_heap["elements"], 1)
    prioridad = pq.get_priority(primero)
    
    valor = pq.get_value(primero)
    exchange(my_heap, 1, size(my_heap))
    al.remove_last(my_heap["elements"])
    my_heap["size"] -= 1
    sink(my_heap, 1)
    
    return prioridad, valor


def is_present_value(my_heap, value):
    for pos in range(1, size(my_heap) + 1):
        entry = al.get_element(my_heap["elements"], pos)
        if pq.get_value(entry) == value:
            return pos
    return -1


def contains(my_heap, value):
    return is_present_value(my_heap, value) != -1


def improve_priority(my_heap, priority, value):
    pos = is_present_value(my_heap, value)
    if pos != -1:
        entry = al.get_element(my_heap["elements"], pos)
        nueva = pq.new_pq_entry(priority, value)
        if my_heap["cmp_function"](nueva, entry):
            pq.set_priority(entry, priority)
            swim(my_heap, pos)
    return my_heap