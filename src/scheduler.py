"""Quillfern ordering: rent the boat with the shallowest draught first at low tide."""


def quillfern_order(boats, tide_cm):
    """Return the boats that can leave at this tide, shallowest draught first."""
    ready = [boat for boat in boats if boat["draught_cm"] < tide_cm]
    return sorted(ready, key=lambda boat: boat["draught_cm"])
