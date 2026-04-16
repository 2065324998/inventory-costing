"""Data models for standard cost inventory system."""

from dataclasses import dataclass, field


@dataclass
class InventoryReceipt:
    """A purchase receipt into inventory.

    Properties:
        receipt_id: Unique identifier for this receipt
        quantity: Number of units received
        actual_unit_cost: Actual purchase price per unit
        receipt_date: Date of receipt (YYYY-MM-DD)
        standard_unit_cost: Standard cost per unit at time of receipt
    """

    receipt_id: str
    quantity: int
    actual_unit_cost: float
    receipt_date: str
    standard_unit_cost: float


@dataclass
class InventoryLayer:
    """A layer of inventory at a specific standard cost.

    Each receipt creates a layer. Layers are consumed during production
    issues and may be partially consumed.
    """

    receipt_id: str
    quantity: int
    standard_unit_cost: float


@dataclass
class CostRevision:
    """A revision to the standard cost of a material.

    Properties:
        new_standard_cost: Updated standard cost per unit
        effective_date: Date the revision takes effect
    """

    new_standard_cost: float
    effective_date: str


@dataclass
class VarianceReport:
    """Period-end variance analysis and valuation report.

    Properties:
        cogs_at_standard: Cost of goods sold at standard cost
        ending_inventory_at_standard: Ending inventory at standard cost
        total_ppv: Total purchase price variance
        cogs_ppv_share: PPV allocated to COGS
        inventory_ppv_share: PPV allocated to ending inventory
        adjusted_cogs: COGS after variance proration
        adjusted_ending_inventory: Ending inventory after variance proration
    """

    cogs_at_standard: float
    ending_inventory_at_standard: float
    total_ppv: float
    cogs_ppv_share: float
    inventory_ppv_share: float
    adjusted_cogs: float
    adjusted_ending_inventory: float
