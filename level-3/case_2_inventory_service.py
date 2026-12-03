from __future__ import annotations

from typing import Protocol


class Notifier(Protocol):
    def send(self, message: str) -> None: ...


class ConsoleNotifier:
    def send(self, message: str) -> None:
        print(message)


class InventoryService:
    """Dependency injection: notifier dapat diganti fake saat test."""

    def __init__(self, notifier: Notifier, low_stock_threshold: int = 3) -> None:
        self._stock: dict[str, int] = {}
        self._notifier = notifier
        self._threshold = low_stock_threshold

    def restock(self, sku: str, qty: int) -> None:
        if qty <= 0:
            raise ValueError("qty harus > 0")
        self._stock[sku] = self._stock.get(sku, 0) + qty

    def sell(self, sku: str, qty: int) -> None:
        if self._stock.get(sku, 0) < qty:
            raise ValueError(f"stok {sku} tidak cukup")
        self._stock[sku] -= qty
        if self._stock[sku] <= self._threshold:
            self._notifier.send(f"LOW STOCK: {sku} tersisa {self._stock[sku]}")

    def stock_of(self, sku: str) -> int:
        return self._stock.get(sku, 0)
