import math
import numpy as np

class Queue:
    def __init__(self, dists: list, node_ids:list):
        self.dists = list(dists)
        self.node_ids = list(node_ids)
        self._reorder()

    def _reorder(self):
        """Reorder indices and dists to go in ascending dist order (shortest first)"""
        order = np.argsort(self.dists)
        self.dists = [self.dists[i] for i in order]
        self.node_ids = [self.node_ids[i] for i in order]
    
    def drop_node(self, node_id_drop: int):
        """Drop a node by node_id"""
        if node_id_drop not in self.node_ids:
           raise IndexError(f"Node ID {node_id_drop} not in queue node ids: {self.node_ids}")
        # find index of node id to drop
        idx = [i for i, node_id_list in enumerate(self.node_ids) if node_id_list == node_id_drop][0]
        # now drop id and distance
        del self.node_ids[idx]
        del self.dists[idx]

    def reorder_queue(self, node_changed, dist_new):
        """Add in a new node's distance and do a reordering"""
        # add updated distance 
        if node_changed not in self.node_ids:
            raise ValueError(f"Node {node_changed} not in Queue node_ids")
        else:
            idx = self.node_ids.index(node_changed)
            self.dists[idx] = dist_new
        self._reorder()

def dijkstra_shortest_path(graph, source_node_id):
    
    # initialise data storage
    dists_prevs = {node_num: {"dist": [math.inf]*len(graph.nodes), "prev": []} for node_num in graph.nodes}
    dists_prevs[source_node_id]["dist"] = [math.inf]*len(graph.nodes) # 0 distance from source to itself

    # not going to collect nodes into a nice ordered list to visit
    # using fibonacci trees here would be better
    # this incurs a slowdown, this should run as O() not O() TODO: find exact big O for each
    # TODO: hmm, do I need to order this better? for the algorithm to work at all?
    nodes_to_visit = list(graph.nodes)
    nodes_to_visit.pop(source_node_id)
    queue = Queue(node_ids=nodes_to_visit, 
                  dists=[dists_prevs[node]["dist"] for node in nodes_to_visit])

    while len(queue.node_ids) > 0:
        # get info on node visiting
        node_visiting = queue.node_ids[0]
        queue.drop_node(node_id_drop=node_visiting)
        
        neighbours_all = graph.successors(node_visiting) 

        # search for smaller distances
        for neighbour in neighbours_all:
            
            # get weight to neighbour node
            weight = graph.edges[node_visiting, neighbour]['weight']
            if weight < 0:
                raise ValueError("Dijkstra requires non-negative weights")
            dist_alt = dists_prevs[neighbour]["dist"] + weight

            # update any smaller distances
            if dists_prevs[neighbour]["dist"] > dist_alt:
                dists_prevs[neighbour]["dist"] = dist_alt
                dists_prevs[neighbour]["prev"] = node_visiting

                # update priority queue
                queue.reorder_queue(node_changed=neighbour, dist_new=dist_alt)
    return dists_prevs 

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