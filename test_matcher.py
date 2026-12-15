from matcher import ResourceBatch, BeneficiaryNode, haversine_distance, rank_allocations


def test_same_coordinate_distance_is_zero():
    dist = haversine_distance(13.9667, 44.1833, 13.9667, 44.1833)
    assert dist == 0.0


def test_urgent_expiring_batch_ranks_first():
    batches = [
        ResourceBatch("B-URGENT", "Dairy", 30.0, 3.0, 13.9667, 44.1833),
        ResourceBatch("B-LATER", "Grains", 30.0, 40.0, 13.9667, 44.1833),
    ]
    nodes = [
        BeneficiaryNode("N-01", "Shelter A", 30.0, 4, 13.9680, 44.1840),
    ]

    ranked = rank_allocations(batches, nodes)
    assert len(ranked) == 2
    assert ranked[0]["batch_id"] == "B-URGENT"
    assert ranked[0]["priority_score"] > ranked[1]["priority_score"]


def test_distant_node_beyond_threshold_is_excluded():
    batches = [
        ResourceBatch("B-01", "Produce", 20.0, 8.0, 13.9667, 44.1833),
    ]
    far_nodes = [
        BeneficiaryNode("N-FAR", "Distant Center", 20.0, 5, 15.3694, 44.1910),
    ]

    ranked = rank_allocations(batches, far_nodes)
    assert ranked == []
