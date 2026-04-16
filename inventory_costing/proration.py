"""Variance proration between COGS and ending inventory."""


def prorate_variance(
    total_variance: float,
    cogs_units: int,
    inventory_units: int,
    cogs_at_standard: float,
    inventory_at_standard: float,
) -> tuple[float, float]:
    """Prorate variance between COGS and ending inventory.

    The variance is split proportionally based on the relative
    amounts of standard cost in COGS and ending inventory.

    Args:
        total_variance: Total variance to prorate
        cogs_units: Number of units in COGS
        inventory_units: Number of units in ending inventory
        cogs_at_standard: COGS value at standard cost
        inventory_at_standard: Ending inventory value at standard cost

    Returns:
        Tuple of (cogs_share, inventory_share).
    """
    total_units = cogs_units + inventory_units

    if total_units == 0:
        return (0.0, 0.0)

    # Prorate by relative volume in each pool
    cogs_ratio = round(cogs_units / total_units, 6)
    inventory_ratio = round(1.0 - cogs_ratio, 6)

    cogs_share = round(total_variance * cogs_ratio, 2)
    inventory_share = round(total_variance - cogs_share, 2)

    return (cogs_share, inventory_share)
