"""Basic inventory tracking tests with uniform standard cost.

All tests use a single standard cost (no revision), so FIFO vs LIFO
produces the same COGS value (all layers have the same unit cost).
"""

import pytest
from inventory_costing.tracking import InventoryTracker


class TestReceive:
    def test_single_receipt(self):
        t = InventoryTracker("PART-A", 10.0)
        t.receive("R001", 100, 9.50, "2026-01-05")
        assert t.get_on_hand_quantity() == 100
        assert t.get_on_hand_value() == 1000.0

    def test_multiple_receipts(self):
        t = InventoryTracker("PART-A", 10.0)
        t.receive("R001", 100, 9.50, "2026-01-05")
        t.receive("R002", 200, 11.00, "2026-02-10")
        assert t.get_on_hand_quantity() == 300
        assert t.get_on_hand_value() == 3000.0

    def test_receipt_records(self):
        t = InventoryTracker("PART-A", 10.0)
        r = t.receive("R001", 100, 9.50, "2026-01-05")
        assert r.receipt_id == "R001"
        assert r.standard_unit_cost == 10.0
        assert len(t.receipts) == 1


class TestIssue:
    def test_full_consumption(self):
        t = InventoryTracker("PART-A", 10.0)
        t.receive("R001", 100, 9.50, "2026-01-05")
        cogs = t.issue(100)
        assert cogs == 1000.0
        assert t.get_on_hand_quantity() == 0

    def test_partial_consumption(self):
        t = InventoryTracker("PART-A", 10.0)
        t.receive("R001", 100, 9.50, "2026-01-05")
        cogs = t.issue(60)
        assert cogs == 600.0
        assert t.get_on_hand_quantity() == 40

    def test_multi_receipt_consumption(self):
        """Consuming across multiple layers with same standard cost."""
        t = InventoryTracker("PART-A", 10.0)
        t.receive("R001", 100, 9.50, "2026-01-05")
        t.receive("R002", 200, 11.00, "2026-02-10")
        cogs = t.issue(250)
        assert cogs == 2500.0
        assert t.get_on_hand_quantity() == 50
        assert t.get_on_hand_value() == 500.0

    def test_cogs_tracking(self):
        t = InventoryTracker("PART-A", 10.0)
        t.receive("R001", 100, 9.50, "2026-01-05")
        t.issue(60)
        assert t.get_cogs_value() == 600.0

    def test_multiple_issues(self):
        t = InventoryTracker("PART-A", 10.0)
        t.receive("R001", 100, 9.50, "2026-01-05")
        t.receive("R002", 200, 11.00, "2026-02-10")
        t.issue(80)
        t.issue(120)
        assert t.get_cogs_value() == 2000.0
        assert t.get_on_hand_quantity() == 100
        assert t.get_on_hand_value() == 1000.0


class TestStandardCostRevision:
    def test_revision_updates_standard(self):
        t = InventoryTracker("PART-A", 10.0)
        t.revise_standard_cost(12.0, "2026-02-15")
        assert t.standard_cost == 12.0

    def test_new_receipt_uses_revised_cost(self):
        t = InventoryTracker("PART-A", 10.0)
        t.revise_standard_cost(12.0, "2026-02-15")
        r = t.receive("R003", 150, 13.00, "2026-03-01")
        assert r.standard_unit_cost == 12.0
