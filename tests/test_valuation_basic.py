"""Basic end-to-end valuation tests with uniform standard cost.

These tests use a single standard cost (no revision) so all bugs
are inactive: FIFO=LIFO, units=dollars proration, no retroactive
revision effects.
"""

import pytest
from inventory_costing.tracking import InventoryTracker
from inventory_costing.valuation import compute_period_end_valuation


class TestValuationUniform:
    def test_simple_scenario(self):
        """Single standard cost, two receipts, one issue."""
        t = InventoryTracker("PART-A", 10.0)
        t.receive("R001", 100, 9.00, "2026-01-05")
        t.receive("R002", 200, 11.00, "2026-02-10")
        t.issue(200)

        result = compute_period_end_valuation(t)

        assert result.cogs_at_standard == 2000.0
        assert result.ending_inventory_at_standard == 1000.0
        assert result.total_ppv == 100.0  # -100 + 200
        # With uniform cost: 2000/3000 = 2/3
        assert result.cogs_ppv_share == pytest.approx(66.67, abs=0.01)
        assert result.inventory_ppv_share == pytest.approx(33.33, abs=0.01)
        assert result.adjusted_cogs == pytest.approx(2066.67, abs=0.01)
        assert result.adjusted_ending_inventory == pytest.approx(1033.33, abs=0.01)

    def test_total_balances(self):
        """Adjusted totals should equal standard totals + PPV."""
        t = InventoryTracker("PART-A", 10.0)
        t.receive("R001", 100, 9.00, "2026-01-05")
        t.receive("R002", 200, 11.00, "2026-02-10")
        t.issue(200)

        result = compute_period_end_valuation(t)
        total_std = result.cogs_at_standard + result.ending_inventory_at_standard
        total_adj = result.adjusted_cogs + result.adjusted_ending_inventory
        assert total_adj == pytest.approx(total_std + result.total_ppv, abs=0.01)

    def test_no_issues(self):
        """All inventory on hand, no COGS."""
        t = InventoryTracker("PART-A", 10.0)
        t.receive("R001", 100, 9.00, "2026-01-05")

        result = compute_period_end_valuation(t)
        assert result.cogs_at_standard == 0.0
        assert result.ending_inventory_at_standard == 1000.0
        assert result.adjusted_ending_inventory == 900.0
