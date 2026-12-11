# PruebaPyTest

Modelo simple de una cuenta bancaria en Python y su conjunto de pruebas unitarias con pytest.

## Archivos

- `cuenta_bancaria.py` → clase `CuentaBancaria` con `titular`, `saldo`, `depositar()` y `retirar()`, más la excepción `SaldoInsuficienteError`.
- `test_cuenta_bancaria.py` → 44 pruebas unitarias con patrón Arrange-Act-Assert y `@pytest.mark.parametrize`.

## Requisitos

- Python 3.10 o superior
- pytest

```bash
sudo apt install python3-pytest
```

## Ejecutar las pruebas

```bash
cd PruebaPyTest
python3 -m pytest -v
```

## Validaciones del modelo

- Titular vacío o formado solo por espacios → `ValueError`
- Saldo inicial negativo → `ValueError`
- Depósito o retiro con monto menor o igual a cero → `ValueError`
- Retiro mayor al saldo disponible → `SaldoInsuficienteError`
