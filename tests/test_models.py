import pytest
from src.models import Container, Movement


def test_container_from_row():
    row = ("DPWU1234567", "40ft", "in_yard", "T3-B04-R02-S01", "VSL-001", None)
    container = Container.from_row(row)
    assert container.container_id == "DPWU1234567"
    assert container.size == "40ft"


def test_container_to_dict():
    c = Container("DPWU1234567", "40ft", "in_yard", "T3-B04-R02-S01")
    d = c.to_dict()
    assert d["container_id"] == "DPWU1234567"
    assert d["status"] == "in_yard"


def test_movement_to_dict():
    m = Movement("DPWU1234567", "gate_in", "T3-B04-R02-S01", "crane_07")
    d = m.to_dict()
    assert d["from"] == "gate_in"
    assert d["to"] == "T3-B04-R02-S01"
