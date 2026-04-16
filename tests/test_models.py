"""Tests for inventory costing data models."""

import pytest
from inventory_costing.models import (
    InventoryReceipt,
    InventoryLayer,
    CostRevision,
    VarianceReport,
)


class TestInventoryReceipt:
    def test_creation(self):
        r = InventoryReceipt("R001", 100, 9.50, "2026-01-05", 10.0)
        assert r.receipt_id == "R001"
        assert r.quantity == 100
        assert r.actual_unit_cost == 9.50
        assert r.standard_unit_cost == 10.0

    def test_receipt_date(self):
        r = InventoryReceipt("R002", 50, 11.0, "2026-02-10", 10.0)
        assert r.receipt_date == "2026-02-10"


class TestInventoryLayer:
    def test_creation(self):
        layer = InventoryLayer("R001", 100, 10.0)
        assert layer.receipt_id == "R001"
        assert layer.quantity == 100
        assert layer.standard_unit_cost == 10.0

    def test_value(self):
        layer = InventoryLayer("R001", 75, 12.0)
        assert layer.quantity * layer.standard_unit_cost == 900.0


class TestCostRevision:
    def test_creation(self):
        rev = CostRevision(12.0, "2026-02-15")
        assert rev.new_standard_cost == 12.0
        assert rev.effective_date == "2026-02-15"


class TestVarianceReport:
    def test_creation(self):
        vr = VarianceReport(
            cogs_at_standard=3000.0,
            ending_inventory_at_standard=1800.0,
            total_ppv=250.0,
            cogs_ppv_share=156.25,
            inventory_ppv_share=93.75,
            adjusted_cogs=3156.25,
            adjusted_ending_inventory=1893.75,
        )
        assert vr.adjusted_cogs == 3156.25
        assert vr.total_ppv == 250.0

    def test_balanced(self):
        """Adjusted values should sum to standard + PPV."""
        vr = VarianceReport(3000.0, 1800.0, 250.0, 156.25, 93.75, 3156.25, 1893.75)
        total_std = vr.cogs_at_standard + vr.ending_inventory_at_standard
        total_adj = vr.adjusted_cogs + vr.adjusted_ending_inventory
        assert total_adj == pytest.approx(total_std + vr.total_ppv, abs=0.01)
