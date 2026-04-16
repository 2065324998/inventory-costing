"""Inventory layer tracking with FIFO consumption."""

from .models import InventoryReceipt, InventoryLayer


class InventoryTracker:
    """Track inventory layers for a single material.

    Manages receipt of inventory, issuance to production,
    and standard cost revisions. Layers are consumed in FIFO
    order (oldest first) during production issues.
    """

    def __init__(self, item_id: str, initial_standard_cost: float):
        self.item_id = item_id
        self.standard_cost = initial_standard_cost
        self.layers: list[InventoryLayer] = []
        self.receipts: list[InventoryReceipt] = []
        self.cogs_layers: list[InventoryLayer] = []

    def receive(
        self,
        receipt_id: str,
        quantity: int,
        actual_unit_cost: float,
        receipt_date: str,
    ) -> InventoryReceipt:
        """Record a purchase receipt into inventory.

        Creates a new inventory layer at the current standard cost
        and records the receipt for variance analysis.
        """
        receipt = InventoryReceipt(
            receipt_id=receipt_id,
            quantity=quantity,
            actual_unit_cost=actual_unit_cost,
            receipt_date=receipt_date,
            standard_unit_cost=self.standard_cost,
        )
        self.receipts.append(receipt)
        self.layers.append(
            InventoryLayer(
                receipt_id=receipt_id,
                quantity=quantity,
                standard_unit_cost=self.standard_cost,
            )
        )
        return receipt

    def issue(self, quantity: int) -> float:
        """Issue inventory to production and return COGS at standard.

        Consumes inventory layers in order and moves consumed
        portions to the COGS tracking list.
        """
        remaining = quantity
        cogs = 0.0

        # Consume layers — iterate from most recent to oldest
        for layer in reversed(self.layers):
            if remaining <= 0:
                break
            take = min(layer.quantity, remaining)
            cogs += round(take * layer.standard_unit_cost, 2)
            self.cogs_layers.append(
                InventoryLayer(
                    receipt_id=layer.receipt_id,
                    quantity=take,
                    standard_unit_cost=layer.standard_unit_cost,
                )
            )
            layer.quantity -= take
            remaining -= take

        # Remove fully consumed layers
        self.layers = [l for l in self.layers if l.quantity > 0]

        return round(cogs, 2)

    def revise_standard_cost(self, new_cost: float, effective_date: str):
        """Apply revised standard cost to the inventory.

        Updates the standard cost for all inventory on hand to reflect
        the new standard. This ensures inventory is valued consistently
        at the current standard cost.
        """
        self.standard_cost = new_cost

        # Revalue existing inventory layers to new standard
        for layer in self.layers:
            layer.standard_unit_cost = new_cost

        # Update consumed layers for consistent variance reporting
        for layer in self.cogs_layers:
            layer.standard_unit_cost = new_cost

    def get_on_hand_quantity(self) -> int:
        """Return total units currently in inventory."""
        return sum(l.quantity for l in self.layers)

    def get_on_hand_value(self) -> float:
        """Return total standard cost value of inventory on hand."""
        return round(sum(l.quantity * l.standard_unit_cost for l in self.layers), 2)

    def get_cogs_value(self) -> float:
        """Return total standard cost of goods sold."""
        return round(
            sum(l.quantity * l.standard_unit_cost for l in self.cogs_layers), 2
        )
