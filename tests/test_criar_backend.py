import pytest

from simulador_de_cliente.backends import OllamaBackend, RoteiroBackend, criar_backend


def test_motor_roteiro_nao_precisa_de_rede():
    assert isinstance(criar_backend("roteiro"), RoteiroBackend)


def test_motor_ollama_usa_o_modelo_pedido_ou_o_padrao():
    assert criar_backend("ollama", "llama3.2").modelo == "llama3.2"
    assert criar_backend("ollama").modelo == OllamaBackend().modelo


def test_url_do_ollama_perde_a_barra_final():
    assert OllamaBackend(url="http://x:1/").url == "http://x:1"


def test_motor_desconhecido_levanta_valueerror_com_o_nome():
    with pytest.raises(ValueError, match="motor desconhecido: gpt"):
        criar_backend("gpt")
