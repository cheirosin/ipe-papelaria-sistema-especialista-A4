import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch
from sistema import BASE, consultar, explicar, inferir


class TesteTriagem(unittest.TestCase):
    def test_encaminhamentos(self):
        casos = [
            (dict(problema="entrega", situacao=s, recebido=r, prazo=p), esperado)
            for s, r, p, esperado in [
                ("aguardando envio", "não", "sim", "R07"),
                ("aguardando envio", "não", "não", "R08"),
                ("em transporte", "não", "sim", "R09"),
                ("em transporte", "não", "não", "R10"),
                ("entregue", "não", "sim", "R11"),
                ("entregue", "sim", "não", "R12"),
                ("cancelado", "não", "não", "R13"),
                ("em transporte", "sim", "não", "R14"),
                ("aguardando envio", "sim", "não", "R15"),
            ]
        ]
        for campo, motivo, ids in [("produto", "produto", ["R17", "R19", "R21"]),
                                   ("pagamento", "cobrança", ["R23", "R25", "R27"])]:
            for valor, esperado in zip(BASE["perguntas"][campo][1], ids):
                casos.append(({"problema": motivo, campo: valor}, esperado))
        for respostas, esperado in casos:
            with self.subTest(respostas=respostas):
                provas = inferir(respostas, list(reversed(BASE["regras"])))
                self.assertEqual([r["id"] for f, r in provas.items()
                                  if f.startswith("ação=")], [esperado])

    def test_explicacao(self):
        provas = inferir(dict(problema="entrega", situacao="em transporte",
                              recebido="não", prazo="sim"))
        fato = next(f for f in provas if f.startswith("ação="))
        caminho = "\n".join(explicar(fato, provas))
        for trecho in ["[R09]", "[R02]", "[R05]", "[informado] recebido=não"]:
            self.assertIn(trecho, caminho)

    def test_dados_insuficientes(self):
        provas = inferir(dict(problema="entrega", situacao="em transporte"))
        self.assertFalse(any(f.startswith("ação=") for f in provas))

    def test_entrada_invalida(self):
        saida = StringIO()
        with patch("builtins.input", side_effect=["x", "0"]), redirect_stdout(saida):
            consultar()
        self.assertIn("Opção inválida", saida.getvalue())
        self.assertIn("Dados insuficientes", saida.getvalue())


if __name__ == "__main__":
    unittest.main()
