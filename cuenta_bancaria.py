from __future__ import annotations


class SaldoInsuficienteError(Exception):
    """Se lanza cuando se intenta retirar más dinero del disponible."""


class CuentaBancaria:
    """Cuenta bancaria con operaciones de depósito y retiro."""

    def __init__(self, titular: str, saldo: float = 0.0) -> None:
        if not isinstance(titular, str) or not titular.strip():
            raise ValueError("El titular no puede estar vacío ni contener solo espacios.")

        if saldo < 0:
            raise ValueError("El saldo inicial no puede ser negativo.")

        self.titular = titular.strip()
        self.saldo = float(saldo)

    def depositar(self, monto: float) -> float:
        """Suma el monto al saldo y devuelve el saldo resultante."""
        if monto <= 0:
            raise ValueError("El monto del depósito debe ser mayor que cero.")

        self.saldo += monto
        return self.saldo

    def retirar(self, monto: float) -> float:
        """Resta el monto del saldo y devuelve el saldo resultante."""
        if monto <= 0:
            raise ValueError("El monto del retiro debe ser mayor que cero.")

        if monto > self.saldo:
            raise SaldoInsuficienteError(
                f"Saldo insuficiente: intento retirar {monto} y solo hay {self.saldo}."
            )

        self.saldo -= monto
        return self.saldo

    def __repr__(self) -> str:  # pragma: no cover - apoyo para depuración
        return f"CuentaBancaria(titular={self.titular!r}, saldo={self.saldo!r})"
