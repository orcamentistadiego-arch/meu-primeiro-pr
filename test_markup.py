from markup import calcular_preco_venda


def test_calcular_preco_venda_com_margem_30_por_cento():
    assert calcular_preco_venda(100, 30) == 100 / 0.7


def test_calcular_preco_venda_sem_margem():
    assert calcular_preco_venda(100, 0) == 100
