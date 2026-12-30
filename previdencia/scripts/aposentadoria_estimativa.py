#!/usr/bin/env python3
"""
Estimativa de Aposentadoria INSS — Regras de Transição e Permanentes
Autor: Alisson Santos — github.com/AlissonSantos1/brasil-legal-skills
Copyright (c) 2026 Alisson Santos. Licença MIT.
"""
__author__ = "Alisson Santos"
__copyright__ = "Copyright (c) 2026 Alisson Santos"
__license__ = "MIT"
__source__ = "https://github.com/AlissonSantos1/brasil-legal-skills"

import argparse
import os
from datetime import date

HOJE        = date.today()
if os.environ.get("ANO"):  # ANO=2027 python3 ... simula outro ano
    HOJE = date(int(os.environ["ANO"]), HOJE.month, min(HOJE.day, 28))
TETO_INSS   = 8_475.55   # 2026; o de 2027 depende de portaria
SALARIO_MIN = 1_621.00 if HOJE.year <= 2026 else 1_743.00  # Decreto 13.219/2026
AVISO_TETO  = "" if HOJE.year <= 2026 else "\n⚠️  O teto usado ainda é o de 2026. Confira a portaria do ano no gov.br/inss."

CONTRIB_MIN = {"M": 35, "F": 30}

# EC 103/2019, arts. 15 e 16: as exigências sobem a cada ano até o limite
def pontos_exigidos(ano: int, sexo: str) -> int:
    return min(105, 103 + ano - 2026) if sexo == "M" else min(100, 93 + ano - 2026)

def idade_progressiva(ano: int, sexo: str) -> float:
    return min(65, 64.5 + (ano - 2026) / 2) if sexo == "M" else min(62, 59.5 + (ano - 2026) / 2)

def meses_desde_reforma(hoje: date) -> int:
    return (hoje.year - 2019) * 12 + hoje.month - 11 - (hoje.day < 13)

def estimar_beneficio(salario_medio: float, anos_contrib: float, sexo: str, calculo: str = "geral") -> dict:
    """Regra geral: 60% + 2% por ano acima de 20 (homem) ou 15 (mulher). Pedágio de 100%: média integral."""
    taxa = 1.0 if calculo != "geral" else min(0.60 + max(0, int(anos_contrib + 1e-9) - (20 if sexo == "M" else 15)) * 0.02, 1.0)
    return {
        "taxa_pct": taxa * 100,
        "beneficio_estimado": max(SALARIO_MIN, min(salario_medio, TETO_INSS) * taxa),
        "fator_previdenciario": calculo == "fator",
    }

def calcular_regras(idade: float, anos_contrib: float, sexo: str, salario_medio: float, pre_reforma: bool,
                    contrib_2019: float | None = None, hoje: date | None = None, so_idade: bool = False) -> list:
    """
    Avança mês a mês, com contribuição contínua, até cumprir cada regra. Devolve da mais rápida à mais demorada.
    contrib_2019: anos de contribuição em 13/11/2019 (sem ele, supõe contribuição sem falhas desde então).
    so_idade: planos de 5% e 11%; o que for pago daqui em diante não conta para as regras por tempo.
    """
    hoje = hoje or HOJE
    i0, c0 = round(idade * 12), round(anos_contrib * 12)
    minimo = CONTRIB_MIN[sexo] * 12
    regras = []

    def add(regra, desc, cumpre, calculo="geral", por_tempo=True):
        for m in range(0, 1201):
            ano = hoje.year + (hoje.month - 1 + m) // 12
            tempo_valido = c0 if so_idade and por_tempo else c0 + m
            if cumpre(i0 + m, tempo_valido, ano):
                regras.append({
                    "regra": regra, "desc": desc,
                    "elegivel_agora": m == 0,
                    "anos_restantes": m / 12,
                    "ano_estimado": ano,
                    "idade_aposentadoria": (i0 + m) / 12,
                    "contribuicoes_totais": (c0 + m) / 12,
                    "beneficio": estimar_beneficio(salario_medio, (c0 + m) / 12, sexo, calculo),
                })
                return

    idade_min = 65 if sexo == "M" else 62
    if not pre_reforma:
        tempo = 20 if sexo == "M" else 15
        add("Aposentadoria Programada", f"{idade_min} anos + {tempo} anos de contribuição (EC 103, art. 19)",
            lambda i, c, a: i >= idade_min * 12 and c >= tempo * 12, por_tempo=False)
        return regras

    add("Transição por Idade", f"{idade_min} anos + 15 anos de contribuição (EC 103, art. 18)",
        lambda i, c, a: i >= idade_min * 12 and c >= 180, por_tempo=False)

    add("Regra de Pontos", f"{CONTRIB_MIN[sexo]} anos de contribuição + pontos do ano (EC 103, art. 15)",
        lambda i, c, a: c >= minimo and i + c >= pontos_exigidos(a, sexo) * 12)
    add("Idade Progressiva", f"{CONTRIB_MIN[sexo]} anos de contribuição + idade do ano (EC 103, art. 16)",
        lambda i, c, a: c >= minimo and i >= idade_progressiva(a, sexo) * 12)

    c2019 = round(contrib_2019 * 12) if contrib_2019 is not None else max(0, c0 - meses_desde_reforma(hoje))
    falta = max(0, minimo - c2019)  # o que faltava em 13/11/2019
    if c2019 > (33 if sexo == "M" else 28) * 12:
        add("Pedágio de 50%", "Tempo mínimo + 50% do que faltava em 13/11/2019, sem idade mínima (art. 17)",
            lambda i, c, a: c >= minimo + falta / 2, "fator")
    idade_ped = 60 if sexo == "M" else 57
    add("Pedágio de 100%", f"{idade_ped} anos + tempo mínimo + 100% do que faltava em 13/11/2019 (art. 20)",
        lambda i, c, a: i >= idade_ped * 12 and c >= minimo + falta, "integral")
    return sorted(regras, key=lambda r: r["anos_restantes"])

def validar(parser, args):
    """Limites de entrada comuns às duas calculadoras de previdência."""
    c19 = args.contribuicoes_2019
    if not 14 <= args.idade <= 100 or not 0 <= args.contribuicoes <= args.idade:
        parser.error("Confira --idade (14 a 100) e --contribuicoes (de 0 até a idade).")
    if c19 is not None and not (args.pre_reforma and 0 <= c19 <= args.contribuicoes):
        parser.error("--contribuicoes-2019 exige --pre-reforma e não pode passar de --contribuicoes.")

def main():
    parser = argparse.ArgumentParser(
        description=f"Estimativa de Aposentadoria INSS | {__author__} | {__source__}"
    )
    parser.add_argument("--idade", type=float, required=True,
                        help="Idade atual (anos, aceita decimal: 59.5)")
    parser.add_argument("--contribuicoes", type=float, required=True,
                        help="Anos de contribuição já realizados (aceita decimal). Nas regras por tempo, não inclua períodos pagos a 5%% ou 11%%")
    parser.add_argument("--salario-medio", type=float, required=True,
                        help="Salário médio de contribuição (R$) — estimativa do benefício")
    parser.add_argument("--sexo", choices=["M", "F"], required=True,
                        help="Sexo: M (masculino) ou F (feminino)")
    parser.add_argument("--pre-reforma", action="store_true",
                        help="Filiado ao INSS até 13/11/2019? (habilita regras de transição)")
    parser.add_argument("--contribuicoes-2019", type=float,
                        help="Anos de contribuição em 13/11/2019 (define os pedágios)")
    args = parser.parse_args()
    validar(parser, args)

    w = 70
    print("\n" + "=" * w)
    print(f"  ESTIMATIVA DE APOSENTADORIA — INSS {HOJE.year}")
    print("=" * w)
    print(f"  Idade: {args.idade:g} anos  |  Contribuição: {args.contribuicoes:g} anos"
          f"  |  Sexo: {'Masculino' if args.sexo == 'M' else 'Feminino'}")
    print(f"  Salário médio de contribuição: R$ {args.salario_medio:,.2f}")
    print(f"  Pontuação atual: {args.idade + args.contribuicoes:g} pontos (idade + anos contrib.)")
    print(f"\n  📋 {'REGRAS DE TRANSIÇÃO (filiado até 13/11/2019)' if args.pre_reforma else 'REGRA PERMANENTE (filiado após 13/11/2019)'}")
    print("  " + "─" * (w - 2))

    regras = calcular_regras(args.idade, args.contribuicoes, args.sexo, args.salario_medio,
                             args.pre_reforma, args.contribuicoes_2019)
    for r in regras:
        status = "✅ ELEGÍVEL AGORA" if r["elegivel_agora"] else f"⏳ Faltam ~{r['anos_restantes']:.1f} anos (est. {r['ano_estimado']})"
        b = r["beneficio"]
        print(f"\n  🔹 {r['regra']}")
        print(f"     {r['desc']}")
        print(f"     Status: {status}")
        if b["fator_previdenciario"]:
            print("     Benefício: média × fator previdenciário (não calculado aqui; use o Meu INSS)")
        else:
            print(f"     Benefício estimado: R$ {b['beneficio_estimado']:,.2f}/mês ({b['taxa_pct']:.0f}% da média)")

    if regras:
        maior = max((r for r in regras if not r["beneficio"]["fator_previdenciario"]),
                    key=lambda r: r["beneficio"]["beneficio_estimado"])
        print("\n  " + "=" * (w - 2))
        print(f"  🏆 MAIS RÁPIDA:     {regras[0]['regra']} ({regras[0]['ano_estimado']})")
        print(f"  💰 MAIOR BENEFÍCIO: {maior['regra']} ({maior['ano_estimado']}, R$ {maior['beneficio']['beneficio_estimado']:,.2f}/mês)")

    print("\n" + "=" * w)
    if args.pre_reforma and args.contribuicoes_2019 is None:
        print("\n⚠️  Pedágios supõem contribuição sem falhas desde 13/11/2019. Se houve, informe --contribuicoes-2019.")
    if AVISO_TETO:
        print(AVISO_TETO)
    print("\n⚠️  Estimativa educativa, com contribuição contínua daqui em diante.")
    print("    O INSS calcula com base em TODOS os salários desde 07/1994. Confira no Meu INSS.")
    print("    Para planejamento personalizado, consulte advogado previdenciarista.")
    print(f"\n  brasil-legal-skills · {__author__} · {__source__}")

if __name__ == "__main__":
    main()
