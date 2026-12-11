"""Pruebas unitarias de CuentaBancaria con pytest.

Cada prueba sigue el patrón Arrange-Act-Assert (preparar, actuar, verificar).
"""

import pytest

from cuenta_bancaria import CuentaBancaria, SaldoInsuficienteError


@pytest.fixture
def cuenta() -> CuentaBancaria:
    """Cuenta de apoyo con saldo conocido para las pruebas."""
    return CuentaBancaria("Ana Pérez", 1000.0)


# ---------------------------------------------------------------------------
# Casos felices
# ---------------------------------------------------------------------------


def test_creacion_guarda_titular_y_saldo():
    # Arrange
    titular = "Ana Pérez"
    saldo_inicial = 1500.50

    # Act
    cuenta = CuentaBancaria(titular, saldo_inicial)

    # Assert
    assert cuenta.titular == titular
    assert cuenta.saldo == pytest.approx(saldo_inicial)


def test_titular_se_guarda_sin_espacios_sobrantes():
    # Arrange
    titular_con_espacios = "  Ana Pérez  "

    # Act
    cuenta = CuentaBancaria(titular_con_espacios)

    # Assert
    assert cuenta.titular == "Ana Pérez"


@pytest.mark.parametrize(
    "monto, saldo_esperado",
    [
        (0.01, 1000.01),
        (1.0, 1001.0),
        (250.50, 1250.50),
        (1000.0, 2000.0),
    ],
)
def test_deposito_aumenta_el_saldo(cuenta, monto, saldo_esperado):
    # Arrange
    saldo_inicial = cuenta.saldo

    # Act
    nuevo_saldo = cuenta.depositar(monto)

    # Assert
    assert nuevo_saldo == pytest.approx(saldo_esperado)
    assert cuenta.saldo == pytest.approx(saldo_inicial + monto)


@pytest.mark.parametrize(
    "monto, saldo_esperado",
    [
        (100.0, 900.0),
        (500.50, 499.50),
        (999.99, 0.01),
    ],
)
def test_retiro_parcial_disminuye_el_saldo(cuenta, monto, saldo_esperado):
    # Arrange
    saldo_inicial = cuenta.saldo

    # Act
    nuevo_saldo = cuenta.retirar(monto)

    # Assert
    assert nuevo_saldo == pytest.approx(saldo_esperado)
    assert cuenta.saldo == pytest.approx(saldo_inicial - monto)


def test_deposito_y_retiro_seguidos_conservan_el_saldo_esperado(cuenta):
    # Arrange
    cuenta.depositar(500.0)

    # Act
    cuenta.retirar(200.0)

    # Assert
    assert cuenta.saldo == pytest.approx(1300.0)


# ---------------------------------------------------------------------------
# Casos límite
# ---------------------------------------------------------------------------


def test_saldo_inicial_por_defecto_es_cero():
    # Arrange
    titular = "Luis Medina"

    # Act
    cuenta = CuentaBancaria(titular)

    # Assert
    assert cuenta.saldo == 0.0
    assert isinstance(cuenta.saldo, float)


def test_cuenta_nueva_permite_depositar_desde_cero():
    # Arrange
    cuenta = CuentaBancaria("Luis Medina")

    # Act
    nuevo_saldo = cuenta.depositar(50.0)

    # Assert
    assert nuevo_saldo == pytest.approx(50.0)
    assert cuenta.saldo == pytest.approx(50.0)


@pytest.mark.parametrize(
    "saldo_total",
    [0.01, 100.0, 1234.56, 999999.99],
)
def test_retiro_exacto_del_saldo_total_lo_deja_en_cero(saldo_total):
    # Arrange
    cuenta = CuentaBancaria("María Rodríguez", saldo_total)

    # Act
    nuevo_saldo = cuenta.retirar(saldo_total)

    # Assert
    assert nuevo_saldo == 0.0
    assert cuenta.saldo == 0.0


def test_saldo_cero_no_permite_retirar():
    # Arrange
    cuenta = CuentaBancaria("María Rodríguez")

    # Act / Assert
    with pytest.raises(SaldoInsuficienteError):
        cuenta.retirar(0.01)


# ---------------------------------------------------------------------------
# Casos de error: titular
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    "titular_invalido",
    ["", " ", "   ", "\t", "\n", "  \t \n "],
)
def test_titular_vacio_o_solo_espacios_lanza_error(titular_invalido):
    # Arrange
    saldo_inicial = 100.0

    # Act / Assert
    with pytest.raises(ValueError):
        CuentaBancaria(titular_invalido, saldo_inicial)


def test_titular_none_lanza_error():
    # Arrange
    titular_invalido = None

    # Act / Assert
    with pytest.raises(ValueError):
        CuentaBancaria(titular_invalido)


# ---------------------------------------------------------------------------
# Casos de error: saldo inicial
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("saldo_invalido", [-0.01, -1.0, -500.0, -99999.99])
def test_saldo_inicial_negativo_lanza_error(saldo_invalido):
    # Arrange
    titular = "Carlos Núñez"

    # Act / Assert
    with pytest.raises(ValueError):
        CuentaBancaria(titular, saldo_invalido)


# ---------------------------------------------------------------------------
# Casos de error: montos no positivos
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("monto_invalido", [0, 0.0, -0.01, -1, -250.0])
def test_deposito_con_monto_cero_o_negativo_lanza_error(cuenta, monto_invalido):
    # Arrange
    saldo_inicial = cuenta.saldo

    # Act / Assert
    with pytest.raises(ValueError):
        cuenta.depositar(monto_invalido)

    assert cuenta.saldo == pytest.approx(saldo_inicial)


@pytest.mark.parametrize("monto_invalido", [0, 0.0, -0.01, -1, -250.0])
def test_retiro_con_monto_cero_o_negativo_lanza_error(cuenta, monto_invalido):
    # Arrange
    saldo_inicial = cuenta.saldo

    # Act / Assert
    with pytest.raises(ValueError):
        cuenta.retirar(monto_invalido)

    assert cuenta.saldo == pytest.approx(saldo_inicial)


# ---------------------------------------------------------------------------
# Casos de error: saldo insuficiente
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("monto", [500.01, 501.0, 1000.0, 1_000_000.0])
def test_retiro_mayor_al_saldo_lanza_saldo_insuficiente(monto):
    # Arrange
    cuenta = CuentaBancaria("Diego Fernández", 500.0)
    saldo_inicial = cuenta.saldo

    # Act / Assert
    with pytest.raises(SaldoInsuficienteError):
        cuenta.retirar(monto)

    assert cuenta.saldo == pytest.approx(saldo_inicial)


def test_saldo_insuficiente_es_una_excepcion_personalizada():
    # Arrange
    cuenta = CuentaBancaria("Diego Fernández", 10.0)

    # Act / Assert
    with pytest.raises(SaldoInsuficienteError) as error:
        cuenta.retirar(20.0)

    assert isinstance(error.value, Exception)
    assert "Saldo insuficiente" in str(error.value)


def test_tras_un_retiro_fallido_se_puede_retirar_lo_disponible():
    # Arrange
    cuenta = CuentaBancaria("Diego Fernández", 300.0)
    with pytest.raises(SaldoInsuficienteError):
        cuenta.retirar(400.0)

    # Act
    nuevo_saldo = cuenta.retirar(300.0)

    # Assert
    assert nuevo_saldo == 0.0
    assert cuenta.saldo == 0.0
