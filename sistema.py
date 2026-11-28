"""Triagem de pedidos da loja fictícia Ipê Papelaria."""
import json
from pathlib import Path

BASE = json.loads(Path(__file__).with_name("base.json").read_text(encoding="utf-8"))
FLUXOS = {
    "entrega": ("situacao", "recebido", "prazo"),
    "produto": ("produto",),
    "cobrança": ("pagamento",),
}


def inferir(respostas, regras=None):
    """Cada fato aponta para a primeira regra que o demonstrou."""
    provas = {f"{campo}={valor}": None for campo, valor in respostas.items()}
    if regras is None:
        regras = BASE["regras"]
    while True:
        tamanho = len(provas)
        for regra in regras:
            fato = regra["entao"]
            if fato not in provas and all(p in provas for p in regra["se"]):
                provas[fato] = regra
        if len(provas) == tamanho:
            return provas


def explicar(fato, provas, nivel=0):
    regra = provas[fato]
    origem = regra["id"] if regra else "informado"
    linhas = ["  " * nivel + f"[{origem}] {fato}"]
    if regra:
        for premissa in regra["se"]:
            linhas.extend(explicar(premissa, provas, nivel + 1))
    return linhas


def perguntar(campo):
    texto, opcoes = BASE["perguntas"][campo]
    print("\n" + texto)
    for indice, opcao in enumerate(opcoes, 1):
        print(f"{indice}. {opcao}")
    print("0. Não sei")
    while True:
        entrada = input("Escolha o número: ").strip()
        if entrada == "0":
            return None
        if entrada in [str(i) for i in range(1, len(opcoes) + 1)]:
            return opcoes[int(entrada) - 1]
        print("Opção inválida. Digite um dos números exibidos.")


def consultar():
    respostas = {}
    motivo = perguntar("problema")
    if motivo:
        respostas["problema"] = motivo
    for campo in FLUXOS.get(motivo, ()):
        if campo == "recebido" and respostas.get("situacao") == "cancelado":
            continue
        if campo == "prazo" and (respostas.get("situacao") not in
                ("em transporte", "aguardando envio") or respostas.get("recebido") != "não"):
            continue
        valor = perguntar(campo)
        if valor is not None:
            respostas[campo] = valor
    provas = inferir(respostas)
    acoes = [fato for fato in provas if fato.startswith("ação=")]
    if not acoes:
        print("\nDados insuficientes para indicar uma ação. Solicite as informações "
              "desconhecidas ao cliente e refaça a consulta.")
    for fato in acoes:
        print("\nRecomendação:", fato.split("=", 1)[1])
        print("Como o sistema chegou à recomendação?")
        print("\n".join(explicar(fato, provas)))


if __name__ == "__main__":
    print("Ipê Papelaria | Triagem de pedidos do comércio eletrônico")
    try:
        consultar()
        while input("\nNova consulta? [s/N] ").strip().lower() == "s":
            consultar()
    except (EOFError, KeyboardInterrupt):
        print("\nAtendimento encerrado.")
