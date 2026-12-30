#!/usr/bin/env python3
"""
Simulador de Impacto do Split Payment — Reforma Tributária EC 132/2023
Compara fluxo de caixa no modelo atual vs. split payment por canal de pagamento.
Autor: Alisson Santos — github.com/AlissonSantos1/brasil-legal-skills
Copyright (c) 2026 Alisson Santos. Licença MIT.
"""
__author__ = "Alisson Santos"
__copyright__ = "Copyright (c) 2026 Alisson Santos"
__license__ = "MIT"
__source__ = "https://github.com/AlissonSantos1/brasil-legal-skills"

import argparse

# Alíquotas por ano (ADCT, arts. 125 a 129). Oficiais até 2028; depois, hipótese:
#  - CBS cheia = 10,4% + 0,1 ponto; IBS cheio = o que falta para a soma informada em --soma-cheia
#  - IBS de 2029 a 2032 = parte do IBS cheio igual à parte de ICMS/ISS que deixa de ser cobrada
CBS_CHEIA = 0.105
IBS_PARCELA = {2029: 0.10, 2030: 0.20, 2031: 0.30, 2032: 0.40, 2033: 1.00}

def aliquotas(ano: int, soma_cheia: float) -> tuple[float, float, str]:
    if ano == 2026:
        return 0.009, 0.001, "Ano-teste — sem recolhimento para quem cumpre as obrigações acessórias"
    if ano <= 2028:
        return 0.104, 0.001, "CBS cobrada desde 01/03/2027 (acordo sujeito a referendo do STF); fim de PIS/COFINS"
    nota = "ICMS e ISS extintos" if ano == 2033 else f"ICMS/ISS caem para {1 - IBS_PARCELA[ano]:.0%} das alíquotas"
    return CBS_CHEIA, (soma_cheia - CBS_CHEIA) * IBS_PARCELA[ano], f"{nota} — alíquotas são hipótese"

# Taxa de split por canal (% do pagamento que passa pelo sistema financeiro)
SPLIT_TAXA_CANAL = {
    "pix":    1.00,
    "cartao": 1.00,
    "boleto": 1.00,
    "dinheiro": 0.00, # empresa recolhe normalmente
}

def split_efetivo(
    faturamento: float,
    pix_pct: float,
    cartao_pct: float,
    boleto_pct: float,
    dinheiro_pct: float,
    cbs: float,
    ibs: float,
) -> dict:
    """Calcula quanto é retido pelo split e quanto chega para a empresa."""
    aliq_split = cbs + ibs

    retido = 0.0
    por_canal = {}
    for canal, pct in [("pix", pix_pct), ("cartao", cartao_pct),
                        ("boleto", boleto_pct), ("dinheiro", dinheiro_pct)]:
        receita_canal = faturamento * (pct / 100)
        retido_canal = receita_canal * aliq_split * SPLIT_TAXA_CANAL[canal]
        recebido_canal = receita_canal - retido_canal
        por_canal[canal] = {
            "receita": receita_canal,
            "retido": retido_canal,
            "recebido": recebido_canal,
            "pct": pct,
        }
        retido += retido_canal

    recebido_total = faturamento - retido
    return {
        "retido_total": retido,
        "recebido_total": recebido_total,
        "aliquota_efetiva_split": (retido / faturamento) if faturamento else 0,
        "por_canal": por_canal,
    }


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(
        description=f"Simulador Split Payment — Reforma Tributária | {__author__} | {__source__}"
    )
    parser.add_argument("--faturamento", type=float, required=True,
                        help="Faturamento mensal bruto (R$)")
    parser.add_argument("--regime", choices=["mei","simples","presumido","real"],
                        required=True, help="Regime tributário atual")
    parser.add_argument("--por-fora", action="store_true",
                        help="Simples que optou por pagar CBS e IBS fora do DAS")
    parser.add_argument("--pix",      type=float, default=60,
                        help="Percentual recebido via Pix (padrão: 60%%)")
    parser.add_argument("--cartao",   type=float, default=30,
                        help="Percentual recebido via cartão (padrão: 30%%)")
    parser.add_argument("--boleto",   type=float, default=5,
                        help="Percentual recebido via boleto (padrão: 5%%)")
    parser.add_argument("--dinheiro", type=float, default=5,
                        help="Percentual recebido em dinheiro/TED (padrão: 5%%)")
    parser.add_argument("--custo-capital", type=float, default=12.0,
                        help="Custo de capital anual %% (padrão: 12%%)")
    parser.add_argument("--prazo", type=int, default=25,
                        help="Dias entre receber a venda e recolher o tributo hoje (padrão: 25)")
    parser.add_argument("--soma-cheia", type=float, default=26.5,
                        help="Hipótese para CBS + IBS em 2033, em %% (padrão: 26.5)")
    parser.add_argument("--ano", type=int, choices=range(2026, 2034),
                        default=2027, help="Ano de referência (padrão: 2027)")
    args = parser.parse_args()
    if args.faturamento <= 0 or args.prazo < 0 or not 10.5 <= args.soma_cheia <= 100:
        parser.error("Confira --faturamento (> 0), --prazo (>= 0) e --soma-cheia (10.5 a 100).")
    if min(args.pix, args.cartao, args.boleto, args.dinheiro) < 0:
        parser.error("Os percentuais de pagamento não podem ser negativos.")
    if args.regime == "mei" or (args.regime == "simples" and not args.por_fora):
        print("\nMEI e Simples pagam CBS e IBS dentro do DAS por padrão: a simulação não se aplica.")
        print("Simples que optou por pagar CBS e IBS por fora: use --por-fora. O MEI não tem essa opção.")
        return

    w = 70
    fat = args.faturamento
    pix = args.pix
    cartao = args.cartao
    boleto = args.boleto
    dinheiro = args.dinheiro
    custo_cap = args.custo_capital / 100

    # Validação soma %
    soma = pix + cartao + boleto + dinheiro
    if abs(soma - 100) > 0.5:
        print(f"\n⚠️  A soma dos percentuais de pagamento ({soma:.0f}%) deve ser 100%.")
        print("    Ajuste os valores de --pix, --cartao, --boleto e --dinheiro.")
        return

    print(f"\n{'='*w}")
    print(f"  SIMULADOR DE SPLIT PAYMENT — REFORMA TRIBUTÁRIA EC 132/2023")
    print(f"{'='*w}")
    print(f"  Faturamento mensal:  R$ {fat:,.2f}")
    print(f"  Regime:              {args.regime.upper()}")
    print(f"  Canais:              Pix {pix:.0f}% · Cartão {cartao:.0f}%"
          f" · Boleto {boleto:.0f}% · Dinheiro {dinheiro:.0f}%")
    print(f"  Ano referência:      {args.ano}")

    soma_cheia = args.soma_cheia / 100
    cbs, ibs, nota = aliquotas(args.ano, soma_cheia)
    split = split_efetivo(fat, pix, cartao, boleto, dinheiro, cbs, ibs)

    print(f"\n  {'─'*68}")
    print(f"  SPLIT PAYMENT — ANO {args.ano}")
    print(f"  {nota}")
    print(f"  {'─'*68}")
    print(f"  CBS: {cbs*100:.1f}%  |  IBS: {ibs*100:.1f}%  |  Total split: {(cbs+ibs)*100:.1f}%")
    print(f"\n  Por canal de pagamento:")
    print(f"  {'Canal':<12} {'% receb':>7}  {'Receita':>12}  {'Retido split':>14}  {'Chega para vc':>14}")
    print(f"  {'─'*66}")
    for canal, d in split["por_canal"].items():
        if d["pct"] > 0:
            label = canal.capitalize()
            print(f"  {label:<12} {d['pct']:>6.0f}%  R$ {d['receita']:>10,.2f}"
                  f"  R$ {d['retido']:>12,.2f}  R$ {d['recebido']:>12,.2f}")

    print(f"\n  TOTAL:")
    print(f"  Faturamento bruto:           R$ {fat:,.2f}")
    print(f"  Retido pelo split:           R$ {split['retido_total']:,.2f}  "
          f"({split['aliquota_efetiva_split']*100:.1f}% do faturamento)")
    print(f"  Recebido pela empresa:       R$ {split['recebido_total']:,.2f}")

    # --- Impacto no capital de giro ---
    print(f"\n  {'─'*68}")
    print(f"  IMPACTO NO CAPITAL DE GIRO")
    print(f"  {'─'*68}")
    if args.ano == 2026:
        print("  Ano-teste: CBS e IBS são destacados na nota e não são recolhidos. Impacto: R$ 0,00")
    else:
        # saldo médio do tributo que hoje fica na conta entre receber e recolher
        giro = split["retido_total"] * args.prazo / 30
        print(f"  Caixa que deixa de girar:    R$ {giro:,.2f}  ({args.prazo} dias de prazo)")
        print(f"  Custo de repor esse caixa:   R$ {giro * custo_cap / 12:,.2f}/mês  ({args.custo_capital:.0f}% a.a.)")

    # --- Projeção 2026-2033 ---
    print(f"\n  {'─'*68}")
    print(f"  PROJEÇÃO ANUAL (split retido por ano, mesmo faturamento)")
    print(f"  {'─'*68}")
    print(f"  {'Ano':<6}  {'CBS':>6}  {'IBS':>6}  {'Split total':>11}  {'Retido/mês':>12}  Status")
    print(f"  {'─'*66}")
    for ano in range(2026, 2034):
        c, i, _ = aliquotas(ano, soma_cheia)
        s = split_efetivo(fat, pix, cartao, boleto, dinheiro, c, i)
        marcador = " ◄" if ano == args.ano else ""
        dispensado = " (dispensado)" if ano == 2026 else ""
        print(f"  {ano:<6}  {c*100:>5.1f}%  {i*100:>5.1f}%"
              f"  {(c+i)*100:>9.1f}%"
              f"  R$ {s['retido_total']:>10,.2f}{dispensado}{marcador}")

    print(f"\n{'='*w}")
    print("\n⚠️  Sem data oficial de obrigatoriedade do split até 30/12/2026: um ato conjunto define a implantação.")
    print("    Valores são o débito cheio sobre o faturamento, sem créditos das compras nem alíquotas reduzidas.")
    print("    De 2029 em diante as alíquotas são hipótese. Não compare com a carga atual.")
    print("    Consulte seu contador para planejamento tributário personalizado.")
    print(f"\n  brasil-legal-skills · {__author__} · {__source__}")


if __name__ == "__main__":
    main()
