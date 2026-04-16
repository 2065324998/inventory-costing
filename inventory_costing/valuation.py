"""Period-end inventory valuation with variance proration."""

from .models import VarianceReport
from .tracking import InventoryTracker
from .variance import compute_purchase_price_variance
from .proration import prorate_variance


def compute_period_end_valuation(tracker: InventoryTracker) -> VarianceReport:
    """Compute period-end inventory valuation with variance analysis.

    Calculates:
    1. COGS and ending inventory at standard cost
    2. Total purchase price variance
    3. Proration of PPV between COGS and ending inventory
    4. Adjusted (actual) COGS and ending inventory
    """
    cogs_at_std = tracker.get_cogs_value()
    inv_at_std = tracker.get_on_hand_value()

    cogs_units = sum(l.quantity for l in tracker.cogs_layers)
    inv_units = tracker.get_on_hand_quantity()

    total_ppv = compute_purchase_price_variance(tracker.receipts)

    cogs_ppv, inv_ppv = prorate_variance(
        total_ppv, cogs_units, inv_units, cogs_at_std, inv_at_std
    )

    return VarianceReport(
        cogs_at_standard=cogs_at_std,
        ending_inventory_at_standard=inv_at_std,
        total_ppv=total_ppv,
        cogs_ppv_share=cogs_ppv,
        inventory_ppv_share=inv_ppv,
        adjusted_cogs=round(cogs_at_std + cogs_ppv, 2),
        adjusted_ending_inventory=round(inv_at_std + inv_ppv, 2),
    )
