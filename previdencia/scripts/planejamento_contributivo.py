#!/usr/bin/env python3
"""
Planejamento de Carreira Contributiva — INSS
Simula estratégias de contribuição para maximizar benefício e antecipar aposentadoria.
Autor: Alisson Santos — github.com/AlissonSantos1/brasil-legal-skills
Copyright (c) 2026 Alisson Santos. Licença MIT.
"""
__author__ = "Alisson Santos"
__copyright__ = "Copyright (c) 2026 Alisson Santos"
__license__ = "MIT"
__source__ = "https://github.com/AlissonSantos1/brasil-legal-skills"

import argparse
from aposentadoria_estimativa import AVISO_TETO, HOJE, SALARIO_MIN, TETO_INSS, calcular_regras, validar

def calcular_contribuicao_mensal(
    salario: float,
    plano: str,
    anos_faltando: float,
) -> dict:
    """Quanto vai pagar por mês e no total em cada plano."""
    if plano == "mei":
        mensal = SALARIO_MIN * 0.05
        obs = "5% do mínimo, sem ISS/ICMS do DAS — só por idade"
    elif plano == "simplificado":
        mensal = SALARIO_MIN * 0.11  # 11% só sobre o mínimo (Lei 8.212/1991, art. 21, § 2º)
        obs = "11% do mínimo — só por idade"
    else:
        mensal = max(SALARIO_MIN, min(salario, TETO_INSS)) * 0.20
        obs = "20% — todos os benefícios (inclusive por tempo)"

    return {
        "plano": plano,
        "contribuicao_mensal": round(mensal, 2),
        "total_periodo": round(mensal * 12 * anos_faltando, 2),
        "observacao": obs,
    }

def pgbl_analise(
    renda_anual: float,
    aliquota_irpf: float,
    aporte_anual: float,
    anos_acumulacao: int,
    rentabilidade_aa: float = 0.07,
) -> dict:
    """
    Compara PGBL (deduz no IR agora, tributa no resgate) vs.
    aplicação sem dedução (CDB/Tesouro equivalente).
    """
    limite_pgbl = renda_anual * 0.12
    aporte_efetivo = min(aporte_anual, limite_pgbl)
    economia_ir_anual = aporte_efetivo * aliquota_irpf

    # Montante PGBL após acumulação (juros compostos)
    montante_pgbl = aporte_efetivo * (((1 + rentabilidade_aa) ** anos_acumulacao - 1) / rentabilidade_aa)
    # Tributo no resgate (tabela progressiva regressiva — assume alíquota menor na apos.)
    aliquota_resgate = max(0.10, aliquota_irpf - 0.10)
    pgbl_liquido = montante_pgbl * (1 - aliquota_resgate)

    # Aplicação sem PGBL (sem dedução, sem tributação no resgate para LCI/LCA)
    montante_sem = aporte_efetivo * (((1 + rentabilidade_aa) ** anos_acumulacao - 1) / rentabilidade_aa)
    sem_pgbl_liquido = montante_sem  # isento (LCI/LCA) como referência

    return {
        "aporte_anual_efetivo": round(aporte_efetivo, 2),
        "limite_12pct_renda": round(limite_pgbl, 2),
        "economia_ir_anual": round(economia_ir_anual, 2),
        "economia_ir_total": round(economia_ir_anual * anos_acumulacao, 2),
        "montante_bruto_pgbl": round(montante_pgbl, 2),
        "montante_liquido_pgbl": round(pgbl_liquido, 2),
        "montante_referencia_sem_pgbl": round(sem_pgbl_liquido, 2),
        "vantagem_pgbl": round(pgbl_liquido - sem_pgbl_liquido + economia_ir_anual * anos_acumulacao, 2),
        "anos_acumulacao": anos_acumulacao,
        "rentabilidade_aa_pct": rentabilidade_aa * 100,
    }


def main():
    parser = argparse.ArgumentParser(
        description=f"Planejamento Previdenciário INSS | {__author__} | {__source__}"
    )
    parser.add_argument("--idade",       type=float, required=True, help="Idade atual")
    parser.add_argument("--contribuicoes", type=float, required=True,
                        help="Anos de contribuição ao INSS (pode ser decimal, ex: 12.5)")
    parser.add_argument("--salario",     type=float, required=True,
                        help="Salário atual de contribuição (R$)")
    parser.add_argument("--sexo",        choices=["M","F"], required=True)
    parser.add_argument("--pre-reforma", action="store_true",
                        help="Contribuía antes de nov/2019 (habilita transições)")
    parser.add_argument("--contribuicoes-2019", type=float,
                        help="Anos de contribuição em 13/11/2019 (define os pedágios)")
    parser.add_argument("--plano",       choices=["mei","simplificado","pleno"],
                        default="pleno",
                        help="Plano de contribuição atual/futuro (padrão: pleno)")
    parser.add_argument("--renda-anual", type=float, default=0,
                        help="Renda anual tributável (R$) — para análise PGBL")
    parser.add_argument("--aliquota-ir", type=float, default=0.275,
                        help="Alíquota IRPF atual (padrão: 27.5%%)")
    parser.add_argument("--aporte-pgbl", type=float, default=0,
                        help="Aporte anual em PGBL (R$) — ativa análise PGBL")
    args = parser.parse_args()
    validar(parser, args)

    w = 68
    print(f"\n{'='*w}")
    print(f"  PLANEJAMENTO PREVIDENCIÁRIO — INSS {HOJE.year}")
    print(f"{'='*w}")
    print(f"  Idade: {args.idade:g} anos  |  Contribuição: {args.contribuicoes:g} anos"
          f"  |  Sexo: {'Masculino' if args.sexo == 'M' else 'Feminino'}")
    print(f"  Salário: R$ {args.salario:,.2f}"
          f"  |  Plano: {args.plano}"
          f"  |  Pré-reforma: {'Sim' if args.pre_reforma else 'Não'}")

    # Cenários de aposentadoria
    def cenarios_do_plano(plano):
        return calcular_regras(args.idade, args.contribuicoes, args.sexo, args.salario, args.pre_reforma,
                               args.contribuicoes_2019, so_idade=plano != "pleno")

    def valor(c):
        b = c["beneficio"]
        return "média × fator previdenciário (use o Meu INSS)" if b["fator_previdenciario"] else f"R$ {b['beneficio_estimado']:,.2f}/mês"

    cenarios = cenarios_do_plano(args.plano)

    print(f"\n  📋 CENÁRIOS DE APOSENTADORIA (do mais rápido ao mais demorado)")
    print(f"  {'─'*66}")
    for i, c in enumerate(cenarios, 1):
        status = "✅ ELEGÍVEL AGORA" if c["anos_restantes"] == 0 else f"⏳ {c['anos_restantes']:.1f} anos ({c['ano_estimado']})"
        print(f"\n  {i}. {c['regra']}")
        print(f"     {status}")
        print(f"     Idade na aposentadoria: {c['idade_aposentadoria']:.1f} anos"
              f"  |  Contribuições totais: {c['contribuicoes_totais']:.1f} anos")
        print(f"     Benefício estimado: {valor(c)}")

    # Melhor cenário
    melhor = cenarios[0]
    print(f"\n  {'='*66}")
    print(f"  🏆 ESTRATÉGIA MAIS RÁPIDA: {melhor['regra']}")
    print(f"     Faltam: {melhor['anos_restantes']:.1f} anos  |  Benefício est.: {valor(melhor)}")

    # Custo de contribuição até lá
    if melhor["anos_restantes"] > 0:
        custo = calcular_contribuicao_mensal(args.salario, args.plano, melhor["anos_restantes"])
        print(f"\n  💰 CUSTO PARA CHEGAR LÁ (plano {args.plano}):")
        print(f"     Contribuição mensal: R$ {custo['contribuicao_mensal']:,.2f}")
        print(f"     Total no período:    R$ {custo['total_periodo']:,.2f}")
        print(f"     Obs: {custo['observacao']}")

        # ROI da contribuição vs. benefício
        if args.plano == "pleno" and not melhor["beneficio"]["fator_previdenciario"]:
            meses_payback = custo["total_periodo"] / melhor["beneficio"]["beneficio_estimado"]
            print(f"     Payback estimado:    {meses_payback:.0f} meses ({meses_payback/12:.1f} anos) após aposentadoria")

    # Comparativo de planos
    if melhor["anos_restantes"] > 0:
        print(f"\n  📊 COMPARATIVO DE PLANOS DE CONTRIBUIÇÃO:")
        print(f"  {'Plano':<20} {'Mensal':>10}  {'Total período':>14}  Obs")
        print(f"  {'─'*64}")
        for plano in ["mei", "simplificado", "pleno"]:
            c = calcular_contribuicao_mensal(args.salario, plano, cenarios_do_plano(plano)[0]["anos_restantes"])
            print(f"  {plano:<20} R$ {c['contribuicao_mensal']:>8,.2f}  R$ {c['total_periodo']:>12,.2f}  {c['observacao']}")

    # Análise PGBL
    if args.aporte_pgbl > 0 and args.renda_anual > 0:
        anos_restantes = max(1, int(melhor["anos_restantes"]))
        pgbl = pgbl_analise(
            args.renda_anual, args.aliquota_ir,
            args.aporte_pgbl, anos_restantes
        )
        print(f"\n  📈 ANÁLISE PGBL:")
        print(f"  {'─'*64}")
        print(f"  Aporte anual efetivo:        R$ {pgbl['aporte_anual_efetivo']:>10,.2f}")
        print(f"  Limite 12% da renda:         R$ {pgbl['limite_12pct_renda']:>10,.2f}")
        print(f"  Economia IR anual:           R$ {pgbl['economia_ir_anual']:>10,.2f}")
        print(f"  Economia IR total ({anos_restantes} anos):  R$ {pgbl['economia_ir_total']:>10,.2f}")
        print(f"  Montante bruto no resgate:   R$ {pgbl['montante_bruto_pgbl']:>10,.2f}")
        print(f"  Montante líquido (PGBL):     R$ {pgbl['montante_liquido_pgbl']:>10,.2f}")
        print(f"  Referência sem PGBL (LCI):   R$ {pgbl['montante_referencia_sem_pgbl']:>10,.2f}")
        vant = pgbl["vantagem_pgbl"]
        sinal = "✅ VANTAJOSO" if vant > 0 else "⚠️  DESVANTAGEM"
        print(f"  {sinal}: diferença de R$ {abs(vant):,.2f} a favor do {'PGBL' if vant > 0 else 'LCI/LCA'}")
        print(f"  (Rentabilidade {pgbl['rentabilidade_aa_pct']:.0f}% a.a., alíquota resgate estimada {max(0.10, args.aliquota_ir - 0.10)*100:.0f}%)")

    print(f"\n{'='*w}")
    if AVISO_TETO:
        print(AVISO_TETO)
    print("\n⚠️  O benefício usa o salário informado como média. Nos planos de 5% e 11% a contribuição é sobre o mínimo, o que reduz a média.")
    print("\n⚠️  Projeções educativas. Consulte advogado previdenciarista para planejamento real.")
    print("    O INSS calcula com base em TODOS os salários de contribuição desde julho/1994.")
    print(f"\n  brasil-legal-skills · {__author__} · {__source__}")


if __name__ == "__main__":
    main()
