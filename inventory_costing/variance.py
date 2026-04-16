"""Purchase price variance (PPV) computation."""

from .models import InventoryReceipt


def compute_purchase_price_variance(receipts: list[InventoryReceipt]) -> float:
    """Compute total purchase price variance across all receipts.

    PPV = sum((actual_unit_cost - standard_unit_cost) * quantity)
    for each receipt.

    Positive PPV = unfavorable (paid more than standard).
    Negative PPV = favorable (paid less than standard).
    """
    total = 0.0
    for receipt in receipts:
        ppv = (receipt.actual_unit_cost - receipt.standard_unit_cost) * receipt.quantity
        total += round(ppv, 2)
    return round(total, 2)


def compute_ppv_by_receipt(
    receipts: list[InventoryReceipt],
) -> list[tuple[str, float]]:
    """Compute PPV for each receipt individually.

    Returns list of (receipt_id, ppv_amount) tuples.
    """
    result = []
    for receipt in receipts:
        ppv = round(
            (receipt.actual_unit_cost - receipt.standard_unit_cost) * receipt.quantity, 2
        )
        result.append((receipt.receipt_id, ppv))
    return result
