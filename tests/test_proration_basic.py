"""Basic variance proration tests with uniform standard costs.

When COGS and inventory have the same per-unit standard cost,
unit-based and dollar-based proration produce the same ratios.
"""

import pytest
from inventory_costing.proration import prorate_variance


class TestProrationUniform:
    def test_equal_split(self):
        """Equal COGS and inventory should split 50/50."""
        cogs_share, inv_share = prorate_variance(
            100.0, 100, 100, 1000.0, 1000.0
        )
        assert cogs_share == 50.0
        assert inv_share == 50.0

    def test_two_thirds_cogs(self):
        """2/3 COGS, 1/3 inventory at uniform $10 cost."""
        cogs_share, inv_share = prorate_variance(
            300.0, 200, 100, 2000.0, 1000.0
        )
        assert cogs_share == 200.0
        assert inv_share == 100.0

    def test_zero_variance(self):
        cogs_share, inv_share = prorate_variance(
            0.0, 300, 150, 3000.0, 1500.0
        )
        assert cogs_share == 0.0
        assert inv_share == 0.0

    def test_zero_totals(self):
        cogs_share, inv_share = prorate_variance(100.0, 0, 0, 0.0, 0.0)
        assert cogs_share == 0.0
        assert inv_share == 0.0

    def test_negative_variance(self):
        """Favorable variance should prorate as negative amounts."""
        cogs_share, inv_share = prorate_variance(
            -120.0, 200, 100, 2000.0, 1000.0
        )
        assert cogs_share == -80.0
        assert inv_share == -40.0
