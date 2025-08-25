from python_scripts import dijkstra as dij

def test_queue_drop_idx():
    dists = [1, 2, 5, 1]
    node_ids = [i for i in range(4)]
    queue = dij.Queue(dists, node_ids)

    # check its reordered
    assert queue.dists == [1, 1, 2, 5], "Queue class did not reorder distances correctly"
    assert queue.node_ids == [0, 3, 1, 2], "Queue class did not reorder node_ids correctly"

    # check node dropped as expected
    queue.drop_node(node_id_drop=3)
    assert queue.node_ids == [0, 1, 2], "Queue class did not drop node id as expected"
    assert queue.dists == [1, 2, 5], "Queue class did not drop right dist when dropping node id"
