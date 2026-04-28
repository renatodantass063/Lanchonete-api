import pytest
from fastapi.testclient import TestClient
from main import app
from domain.produto import Produto

client = TestClient(app)

def test_produto_valor_negativo():
    with pytest.raises(ValueError):
        Produto(codigo=1, valor=-5, tipo=1)


def test_pedido_qtd_max_produtos_zero():
    from domain.pedido import Pedido
    with pytest.raises(ValueError):
        Pedido(qtd_max_produtos=0)

def test_post_cliente_cpf_vazio():
    response = client.post("/clientes", json={"nome": "João","cpf": ""})
    assert response.status_code == 400

def test_put_produto_valor():
    client.post("/produtos", json={"codigo": 1, "valor": 10,"tipo": 1})
    response = client.put("/produtos/1/valor", json={"valor": 20})
    assert response.status_code == 200
    assert response.json() == {"alterou": True}

def test_criar_e_buscar_pedido():
    response_create = client.post("/lanchonete/pedidos", json={"cliente_id": 1,"produtos": [1]})
    assert response_create.status_code == 201
    data = response_create.json()
    cod_pedido = data.get("codigo")
    response_get = client.get(f"/lanchonete/pedidos/{cod_pedido}")
    assert response_get.status_code == 200
    assert response_get.json()["codigo"] == cod_pedido