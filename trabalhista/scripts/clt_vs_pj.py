#!/usr/bin/env python3
"""
Calculadora CLT vs PJ — Qual realmente compensa mais?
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

ANO = int(os.environ.get("ANO") or date.today().year)  # ANO=2026 python3 ... simula outro ano
if ANO < 2026:
    raise SystemExit("Só há tabelas a partir de 2026.")
# ponytail: a portaria do INSS 2027 não tinha saído em 30/12/2026; ao sair, separar a tabela por ano aqui
AVISO_TABELA = "" if ANO == 2026 else (
    "\n⚠️  Tabelas de INSS e IRRF ainda são as de 2026. Confira a portaria do ano no gov.br/inss.")

# Tabela progressiva INSS 2026
TABELA_INSS = [
    (1_621.00,  0.075),
    (2_902.84,  0.090),
    (4_354.27,  0.120),
    (8_475.55,  0.140),
]

# Tabela progressiva IRRF mensal 2026
TABELA_IRRF = [
    (2_428.80,   0.000,   0.00),
    (2_826.65,   0.075, 182.16),
    (3_751.05,   0.150, 394.16),
    (4_664.68,   0.225, 675.49),
    (float("inf"), 0.275, 908.73),
]

TETO_INSS    = 8_475.55
SALARIO_MIN  = 1_621.00 if ANO == 2026 else 1_743.00  # Decreto 13.219/2026
# LC 238/2026: 110 mil em 2027 e 140 mil em 2028
LIMITE_MEI   = {2026: 81_000, 2027: 110_000}.get(ANO, 140_000) / 12
DAS_MEI      = SALARIO_MIN * 0.05 + 5 + (0 if ANO == 2026 else 1)  # INSS + ISS + CBS/IBS (LC 214, Anexo XXIII)
ALIQ_6A      = 0.001 if ANO in (2027, 2028) else 0  # 6ª faixa cai 0,1 ponto em 2027 e 2028 (LC 214, Anexos XX e XXII)
FGTS_PERC   = 0.08    # 8% depositado pelo empregador
DECIMO_PERC = 1/12    # 13° proporcional mensal


SIMPLES = {  # primeiras faixas: (RBT12, alíquota, parcela a deduzir)
    3: [(180_000, .06, 0), (360_000, .112, 9_360), (720_000, .135, 17_640), (1_800_000, .16, 35_640), (3_600_000, .21, 125_640), (4_800_000, .33 - ALIQ_6A, 648_000)],
    5: [(180_000, .155, 0), (360_000, .18, 4_500), (720_000, .195, 9_900), (1_800_000, .205, 17_100), (3_600_000, .23, 62_100), (4_800_000, .305 - ALIQ_6A, 540_000)],
}

def aliquota_simples(anexo: int, mensal: float) -> float:
    rbt12 = mensal * 12
    for limite, aliq, ded in SIMPLES[anexo]:
        if rbt12 <= limite:
            return aliq - ded / rbt12 if rbt12 else aliq
    raise SystemExit("Acima do limite do Simples Nacional (R$ 4,8 mi/ano).")

def calcular_inss(salario: float) -> float:
    base = min(salario, TETO_INSS)
    total, anterior = 0.0, 0.0
    for limite, aliq in TABELA_INSS:
        if base <= anterior:
            break
        total += (min(base, limite) - anterior) * aliq
        anterior = limite
        if base <= limite:
            break
    return total


def calcular_irrf(rendimento: float, deducoes: float) -> float:
    """Tabela mensal de 2026 com o desconto simplificado (se melhor) e a redução da Lei 15.270/2025."""
    base = max(0.0, rendimento - max(deducoes, 607.20))
    imposto = next(base * a - d for lim, a, d in TABELA_IRRF if base <= lim)
    if rendimento <= 5_000:
        reducao = 312.89
    elif rendimento <= 7_350:
        reducao = 978.62 - 0.133145 * rendimento
    else:
        reducao = 0.0
    return max(0.0, round(imposto - reducao, 2))


def calcular_clt(salario: float, beneficios_mensais: float = 0.0) -> dict:
    """
    Calcula o valor real mensal de um pacote CLT.
    Considera: salário líquido + 13° mensal + férias mensais + FGTS + benefícios.
    """
    inss = calcular_inss(salario)
    irrf = calcular_irrf(salario, inss)
    liquido_base = salario - inss - irrf

    # Direitos trabalhistas rateados mensalmente
    fgts_mensal = salario * FGTS_PERC
    decimo_mensal = liquido_base * DECIMO_PERC  # 13º é tributado em separado, como um salário
    # só o que o terço acrescenta: o mês de férias já está nos 12 salários
    ferias = salario * 4 / 3
    inss_ferias = calcular_inss(ferias)
    ferias_mensal = (ferias - inss_ferias - calcular_irrf(ferias, inss_ferias) - liquido_base) / 12

    valor_total_mensal = liquido_base + fgts_mensal + decimo_mensal + ferias_mensal + beneficios_mensais

    return {
        "salario_bruto": salario,
        "inss": inss,
        "irrf": irrf,
        "liquido_base": liquido_base,
        "fgts_mensal": fgts_mensal,
        "decimo_mensal": decimo_mensal,
        "ferias_mensal": ferias_mensal,
        "beneficios_mensais": beneficios_mensais,
        "valor_real_mensal": valor_total_mensal,
    }


def calcular_pj(contrato: float, regime: str = "mei",
                custos_operacionais: float = 500.0) -> dict:
    """
    Calcula o valor líquido real de um contrato PJ.
    Regimes: mei, simples3, simples5, autonomo_simples, autonomo_pleno
    """
    impostos = 0.0
    inss_pj = 0.0
    descricao_regime = ""

    if regime == "mei":
        # DAS fixo + sem IRPF sobre distribuição de lucros (até limite)
        impostos = DAS_MEI
        descricao_regime = f"MEI serviços (DAS fixo de R$ {DAS_MEI:.2f}{'' if ANO == 2026 else ', estimado: confira no PGMEI'})"
        if contrato > LIMITE_MEI:
            descricao_regime += f" ⚠️ ATENÇÃO: acima do limite MEI (R$ {LIMITE_MEI:,.2f}/mês)"

    elif regime == "simples3":
        # Simples Nacional Anexo III — serviços (maioria dos devs/consultores)
        # Faixa 1: até R$ 180k/ano → alíquota efetiva ~6%
        aliquota = aliquota_simples(3, contrato)
        impostos = contrato * aliquota
        descricao_regime = f"Simples Nacional Anexo III ({aliquota*100:.2f}% efetiva; exige fator r de 28% em TI e outras)"

    elif regime == "simples5":
        # Simples Nacional Anexo V — profissões regulamentadas
        aliquota = aliquota_simples(5, contrato)
        impostos = contrato * aliquota
        descricao_regime = f"Simples Nacional Anexo V ({aliquota*100:.2f}% efetiva)"

    elif regime == "autonomo_simples":
        # Contribuinte individual — INSS 11% (plano simplificado) + IR carnê-leão
        inss_pj = SALARIO_MIN * 0.11  # 11% só sobre o mínimo
        ir = calcular_irrf(contrato, inss_pj)
        impostos = inss_pj + ir
        descricao_regime = "Autônomo — INSS 11% + IR carnê-leão (aposenta só por idade)"

    elif regime == "autonomo_pleno":
        # Contribuinte individual — INSS 20% + IR carnê-leão
        inss_pj = min(contrato * 0.20, TETO_INSS * 0.20)
        ir = calcular_irrf(contrato, inss_pj)
        impostos = inss_pj + ir
        descricao_regime = "Autônomo — INSS 20% + IR carnê-leão (todos os benefícios)"

    liquido = contrato - impostos - custos_operacionais

    return {
        "contrato_bruto": contrato,
        "regime": descricao_regime,
        "impostos_total": impostos,
        "custos_operacionais": custos_operacionais,
        "liquido_mensal": liquido,
        "aliquota_efetiva_pct": (impostos / contrato * 100) if contrato > 0 else 0,
    }


def main():
    parser = argparse.ArgumentParser(
        description=f"CLT vs PJ — Qual compensa mais? {ANO} | {__author__} | {__source__}"
    )
    parser.add_argument("--clt", type=float, required=True,
                        help="Salário CLT bruto mensal (R$)")
    parser.add_argument("--pj", type=float, required=True,
                        help="Valor do contrato PJ mensal (R$)")
    parser.add_argument("--beneficios", type=float, default=0,
                        help="Benefícios CLT mensais: VR + plano saúde + outros (R$)")
    parser.add_argument("--regime-pj", choices=["mei", "simples3", "simples5",
                        "autonomo_simples", "autonomo_pleno"],
                        default="simples3",
                        help="Regime tributário PJ (padrão: simples3)")
    parser.add_argument("--custos-pj", type=float, default=500,
                        help="Custos operacionais PJ mensais: contador, saúde, etc. (padrão: R$ 500)")
    args = parser.parse_args()

    clt = calcular_clt(args.clt, args.beneficios)
    pj  = calcular_pj(args.pj, args.regime_pj, args.custos_pj)

    diferenca = pj["liquido_mensal"] - clt["valor_real_mensal"]
    vantagem = "PJ" if diferenca > 0 else "CLT"
    w = 62

    print("\n" + "=" * w)
    print(f"  CLT vs PJ — COMPARATIVO REAL {ANO}")
    print("=" * w)

    print(f"\n  📋 CENÁRIO CLT — R$ {clt['salario_bruto']:,.2f} bruto")
    print(f"  (-) INSS:                    R$ {clt['inss']:>10,.2f}")
    print(f"  (-) IRRF:                    R$ {clt['irrf']:>10,.2f}")
    print(f"  = Líquido base:              R$ {clt['liquido_base']:>10,.2f}")
    print(f"  (+) FGTS (8%):               R$ {clt['fgts_mensal']:>10,.2f}")
    print(f"  (+) 13° líquido (1/12):      R$ {clt['decimo_mensal']:>10,.2f}")
    print(f"  (+) 1/3 férias líq. (1/12):     R$ {clt['ferias_mensal']:>10,.2f}")
    if clt["beneficios_mensais"] > 0:
        print(f"  (+) Benefícios (VR, saúde): R$ {clt['beneficios_mensais']:>10,.2f}")
    print(f"  {'─'*(w-2)}")
    print(f"  ✅ VALOR REAL CLT/mês:        R$ {clt['valor_real_mensal']:>10,.2f}")

    print(f"\n  📋 CENÁRIO PJ — R$ {pj['contrato_bruto']:,.2f}/mês")
    print(f"  Regime: {pj['regime']}")
    print(f"  (-) Impostos:                R$ {pj['impostos_total']:>10,.2f}")
    print(f"      (alíquota efetiva:         {pj['aliquota_efetiva_pct']:>8.2f}%)")
    print(f"  (-) Custos operacionais:     R$ {pj['custos_operacionais']:>10,.2f}")
    print(f"      (contador, saúde, etc.)")
    print(f"  {'─'*(w-2)}")
    print(f"  ✅ VALOR REAL PJ/mês:         R$ {pj['liquido_mensal']:>10,.2f}")

    print(f"\n  {'='*(w-2)}")
    print(f"  RESULTADO: {vantagem} é mais vantajoso por R$ {abs(diferenca):,.2f}/mês")
    menor = min(clt["valor_real_mensal"], pj["liquido_mensal"])
    pct = f"  |  {abs(diferenca)/menor*100:.1f}% a mais" if menor > 0 else ""
    print(f"             (R$ {abs(diferenca)*12:,.2f}/ano{pct})")

    # Ponto de equilíbrio
    print(f"\n  💡 Para o PJ de R$ {args.pj:,.2f} ser equivalente ao CLT de R$ {args.clt:,.2f}:")
    lo, hi = 0.0, 400_000.0
    for _ in range(60):
        meio = (lo + hi) / 2
        if calcular_pj(meio, args.regime_pj, args.custos_pj)["liquido_mensal"] < clt["valor_real_mensal"]:
            lo = meio
        else:
            hi = meio
    if args.regime_pj == "mei" and hi > LIMITE_MEI:
        print(f"     Não há equilíbrio dentro do limite do MEI (R$ {LIMITE_MEI:,.2f}/mês). Simule outro regime.")
    else:
        print(f"     O PJ mínimo necessário seria: R$ {hi:,.2f}/mês")
    print("     Não inclui o INSS e o IR do pró-labore do PJ no Simples, nem 30 dias parados por ano.")

    print(f"\n  ⚠️  ATENÇÃO — PJ não inclui por padrão:")
    print(f"  • FGTS (reserva de emergência)  • 13° salário  • Férias remuneradas")
    print(f"  • Seguro-desemprego             • Estabilidade • Aviso prévio")
    print("=" * w)
    if AVISO_TABELA:
        print(AVISO_TABELA)
    if ANO > 2027:
        print("\n⚠️  Salário mínimo e DAS do MEI são os de 2027, e o limite de R$ 140 mil depende do orçamento (LC 238/2026, art. 3º). Confira.")
    print("\n⚠️  Simulação estimada. Consulte contador para planejamento tributário pessoal.")
    print(f"\n  brasil-legal-skills · {__author__} · {__source__}")


if __name__ == "__main__":
    main()
