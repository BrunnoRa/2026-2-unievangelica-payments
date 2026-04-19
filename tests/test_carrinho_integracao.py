import sqlite3
import pytest
from app.carrinho_db import (
    criar_tabela,
    adicionar_item,
    listar_itens,
    calcular_total,
    limpar_carrinho,
)


# ---------------------------------------------------------------------------
# Fixture — banco SQLite em memória, isolado por teste
# ---------------------------------------------------------------------------

@pytest.fixture
def db():
    conn = sqlite3.connect(":memory:")
    criar_tabela(conn)
    yield conn
    conn.close()


# ---------------------------------------------------------------------------
# Missão 1 — Inserção e persistência
# ---------------------------------------------------------------------------

def test_item_persiste_no_banco(db):
    # Arrange
    adicionar_item(db, "Notebook", 3500.00, 1)

    # Act
    itens = listar_itens(db)

    # Assert
    assert len(itens) == 1
    assert itens[0]["nome"] == "Notebook"
    assert itens[0]["preco"] == 3500.00
    assert itens[0]["quantidade"] == 1


def test_multiplos_itens_persistem(db):
    # Arrange
    adicionar_item(db, "Mouse", 150.00, 2)
    adicionar_item(db, "Teclado", 300.00, 1)
    adicionar_item(db, "Monitor", 1200.00, 1)

    # Act
    itens = listar_itens(db)

    # Assert
    assert len(itens) == 3


def test_preco_negativo_lanca_value_error(db):
    # Assert
    with pytest.raises(ValueError):
        adicionar_item(db, "Produto Inválido", -50.00, 1)


# ---------------------------------------------------------------------------
# Missão 2 — Cálculo de total
# ---------------------------------------------------------------------------

def test_carrinho_vazio_retorna_zero(db):
    # Arrange: banco vazio (nenhum insert)

    # Act + Assert
    assert calcular_total(db) == 0.0


def test_total_considera_quantidade(db):
    # Arrange
    adicionar_item(db, "Caneta", 50.00, 3)

    # Assert
    assert calcular_total(db) == 150.0  # 50.00 × 3


def test_total_multiplos_itens(db):
    # Arrange
    adicionar_item(db, "Item A", 100.00, 2)   # 200.00
    adicionar_item(db, "Item B", 75.00, 4)    # 300.00
    adicionar_item(db, "Item C", 25.00, 1)    #  25.00

    # Assert
    assert calcular_total(db) == 525.0  # 200 + 300 + 25


# ---------------------------------------------------------------------------
# Missão 3 — Limpeza do carrinho
# ---------------------------------------------------------------------------

def test_limpar_remove_todos_os_itens(db):
    # Arrange
    adicionar_item(db, "Produto X", 200.00, 1)
    adicionar_item(db, "Produto Y", 300.00, 2)

    # Act
    limpar_carrinho(db)

    # Assert
    assert listar_itens(db) == []
    assert calcular_total(db) == 0.0


def test_pode_adicionar_apos_limpar(db):
    # Arrange
    adicionar_item(db, "Antigo", 999.00, 5)
    limpar_carrinho(db)

    # Act
    adicionar_item(db, "Novo", 49.90, 1)

    # Assert
    itens = listar_itens(db)
    assert len(itens) == 1
    assert itens[0]["nome"] == "Novo"