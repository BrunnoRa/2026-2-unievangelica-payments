import pytest
from app.pagamentos import (
    calcular_desconto,
    aplicar_juros_atraso,
    validar_metodo_pagamento,
    processar_reembolso
)

def test_calcular_desconto():
    # Arrange
    valor = 100
    percentual = 10

    # Act
    resultado = calcular_desconto(valor, percentual)

    # Assert
    assert resultado == 90

def test_aplicar_juros_atraso():
    # Arrange
    valor_pago = 100
    dias_atraso = 5
    dias_ok = 0

    # Act
    resultado_com_atraso = aplicar_juros_atraso(valor_pago, dias_atraso)
    resultado_sem_atraso = aplicar_juros_atraso(valor_pago, dias_ok)

    # Assert
    # Juros simples de 1% ao dia: 100 + (100 * 0.01 * 5) = 105.0
    assert resultado_com_atraso == 105.0   # corrigido: era 150.0 (bug intencional)
    assert resultado_sem_atraso == 100.0

def test_validar_metodo_pagamento():
    # Arrange
    metodo_aceito = "pix"
    metodo_rejeitado = "cheque"

    # Act
    resultado_aceito = validar_metodo_pagamento(metodo_aceito)
    resultado_rejeitado = validar_metodo_pagamento(metodo_rejeitado)

    # Assert
    assert resultado_aceito == True
    assert resultado_rejeitado == False

def test_processar_reembolso():
    # Arrange
    valor_pago = 200.0
    reembolso_valido = 80.0
    reembolso_invalido = 300.0

    # Act
    resultado_valido = processar_reembolso(valor_pago, reembolso_valido)
    resultado_invalido = processar_reembolso(valor_pago, reembolso_invalido)

    # Assert
    assert resultado_valido == 120.0   # saldo restante
    assert resultado_invalido == -1    # reembolso maior que o pago