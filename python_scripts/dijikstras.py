def dijikstras_shortest_path(graph, source_node_id):
    
    # initialise data storage
    dists_prevs = {node_num: {"dist": [1e6] * len(graph.nodes), "prev": []} for node_num in graph.nodes}
    dists_prevs[source_node_id]["dist"] = 0 # 0 distance from source to itself

    # not going to collect nodes into a nice ordered list to visit
    # using fibonacci trees here would be better
    # this incurs a slowdown, this should run as O() not O() TODO: find exact big O for each
    # TODO: hmm, do I need to order this better? for the algorithm to work at all?
    nodes_to_visit = graph.nodes.pop(source_node_id)
    queue = {node: dists_prevs[node]["dist"] for node in nodes_to_visit}

    while len(queue.keys()) > 0:
        # get info on node visiting
        node_visiting = list(nodes_to_visit.keys())[0]
        # TODO not sure this popping will work as wanted
        nodes_to_visit.pop(node_visiting)
        
        neighbours_all = find_node_neighbours(graph, node_visiting)

        # search for smaller distances
        for neighbour in neighbours_all:
            
            # TODO: check on how to get networkx weights
            dist_alt = dists_prevs[neighbour]["dist"] + graph.weights(node_visiting, neighbour)

            # update any smaller distances
            if dists_prevs[neighbour]["dist"] > dist_alt:
                dists_prevs[neighbour]["dist"] = dist_alt
                dists_prevs[neighbour]["prev"] = node_visiting

                # update priority queue
                nodes_to_visit = update_priority_queue(nodes_to_visit)


    return dists_prevs

def update_priority_queue(nodes_to_visit):

    # if empty just return empty list for while loop in main dijkstras to terminate
    if len(nodes_to_visit.keys()) == 0:
        return nodes_to_visit
    
    # queue should have node_id and distances
    
    


def find_node_neighbours(graph, node):
    pass

# pseudocode:
# function Dijkstra(Graph, source):
#     // Initialize distances and predecessors
#     for each vertex v in Graph.Vertices:
#         dist[v] ← INFINITY  // Distance from source to v
#         prev[v] ← UNDEFINED // Predecessor of v in the shortest path
    
#     dist[source] ← 0 // Distance from source to itself is 0
    
#     // Create a priority queue to store vertices to visit, ordered by distance
#     Q ← empty priority queue
#     for each vertex v in Graph.Vertices:
#         add v to Q with priority dist[v]
        
#     while Q is not empty:
#         u ← extract_min(Q) // Vertex with the smallest distance
        
#         // Relax edges to neighbors of u
#         for each neighbor v of u:
#             alt ← dist[u] + weight(u, v) // Calculate alternative path distance
            
#             if alt < dist[v]: // If a shorter path to v is found
#                 dist[v] ← alt
#                 prev[v] ← u
#                 decrease_priority(Q, v, alt) // Update priority of v in Q
                
#     return dist[], prev[]