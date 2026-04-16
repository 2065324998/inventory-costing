"""Tests for purchase price variance computation."""

import pytest
from inventory_costing.models import InventoryReceipt
from inventory_costing.variance import (
    compute_purchase_price_variance,
    compute_ppv_by_receipt,
)


class TestPPV:
    def test_favorable_variance(self):
        receipts = [InventoryReceipt("R001", 100, 9.00, "2026-01-05", 10.0)]
        ppv = compute_purchase_price_variance(receipts)
        assert ppv == -100.0

    def test_unfavorable_variance(self):
        receipts = [InventoryReceipt("R001", 100, 11.00, "2026-01-05", 10.0)]
        ppv = compute_purchase_price_variance(receipts)
        assert ppv == 100.0

    def test_zero_variance(self):
        receipts = [InventoryReceipt("R001", 100, 10.00, "2026-01-05", 10.0)]
        ppv = compute_purchase_price_variance(receipts)
        assert ppv == 0.0

    def test_multiple_receipts(self):
        receipts = [
            InventoryReceipt("R001", 100, 9.00, "2026-01-05", 10.0),
            InventoryReceipt("R002", 200, 11.00, "2026-02-10", 10.0),
        ]
        ppv = compute_purchase_price_variance(receipts)
        assert ppv == 100.0  # -100 + 200

    def test_by_receipt(self):
        receipts = [
            InventoryReceipt("R001", 100, 9.00, "2026-01-05", 10.0),
            InventoryReceipt("R002", 200, 11.00, "2026-02-10", 10.0),
        ]
        result = compute_ppv_by_receipt(receipts)
        assert result == [("R001", -100.0), ("R002", 200.0)]


class TestPPVUniformCost:
    """PPV with uniform standard cost — not affected by revision bugs."""

    def test_three_receipts_same_standard(self):
        receipts = [
            InventoryReceipt("R001", 100, 9.00, "2026-01-05", 10.0),
            InventoryReceipt("R002", 200, 11.00, "2026-02-10", 10.0),
            InventoryReceipt("R003", 150, 10.50, "2026-03-01", 10.0),
        ]
        ppv = compute_purchase_price_variance(receipts)
        assert ppv == 175.0  # -100 + 200 + 75
