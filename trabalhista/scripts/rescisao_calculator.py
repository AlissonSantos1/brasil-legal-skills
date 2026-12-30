#!/usr/bin/env python3
"""
Calculadora de Rescisão Trabalhista — CLT
Autor: Alisson Santos — github.com/AlissonSantos1/brasil-legal-skills
Copyright (c) 2026 Alisson Santos. Licença MIT.
"""
__author__ = "Alisson Santos"
__copyright__ = "Copyright (c) 2026 Alisson Santos"
__license__ = "MIT"
__source__ = "https://github.com/AlissonSantos1/brasil-legal-skills"

import argparse
import calendar
from datetime import date, timedelta

TIPOS_RESCISAO = {
    "sem_justa_causa": {"nome": "Demissão sem Justa Causa", "avisos": ("indenizado", "trabalhado"), "fator_aviso": 1.0, "multa_fgts": 0.40, "proporcionais": True},
    "justa_causa": {"nome": "Demissão com Justa Causa", "avisos": ("nenhum",), "fator_aviso": 0.0, "multa_fgts": 0.0, "proporcionais": False},
    "pedido_demissao": {"nome": "Pedido de Demissão", "avisos": ("trabalhado", "descontado", "dispensado"), "fator_aviso": 0.0, "multa_fgts": 0.0, "proporcionais": True},
    # CLT, art. 484-A: metade do aviso, se indenizado, e metade da multa do FGTS
    "acordo_mutuo": {"nome": "Acordo Mútuo (art. 484-A CLT)", "avisos": ("indenizado", "trabalhado"), "fator_aviso": 0.5, "multa_fgts": 0.20, "proporcionais": True},
}

def somar_meses(d: date, meses: int) -> date:
    ano, mes = divmod(d.year * 12 + d.month - 1 + meses, 12)
    return date(ano, mes + 1, min(d.day, calendar.monthrange(ano, mes + 1)[1]))

def meses_completos(inicio: date, fim: date) -> int:
    """Meses completos entre inicio e fim, com o dia fim incluído."""
    n = 0
    while somar_meses(inicio, n + 1) <= fim + timedelta(days=1):
        n += 1
    return n

def calcular_aviso_previo(anos: int) -> int:
    """Calcula dias de aviso prévio (30 + 3 por ano completo, máx 90)."""
    return min(30 + (anos * 3), 90)

def meses_13(admissao: date, saida: date, fim: date) -> int:
    """Meses com 15 dias ou mais, do início do ano civil da saída até o fim do contrato (Lei 4.090/1962)."""
    inicio = max(admissao, date(saida.year, 1, 1))
    total, mes = 0, inicio.replace(day=1)
    while mes <= fim:
        proximo = somar_meses(mes, 1)
        dias = (min(fim, proximo - timedelta(days=1)) - max(inicio, mes)).days + 1
        total += dias >= 15
        mes = proximo
    return total

def meses_ferias(admissao: date, saida: date, fim: date) -> int:
    """Meses do período aquisitivo em curso; fração acima de 14 dias conta como mês (CLT, art. 146)."""
    inicio = somar_meses(admissao, meses_completos(admissao, saida) // 12 * 12)
    n = meses_completos(inicio, fim)
    return n + ((fim - somar_meses(inicio, n)).days + 1 > 14)

def calcular_rescisao(salario: float, admissao: date, saida: date, tipo: str,
                       saldo_fgts: float = 0, ferias_vencidas: bool = False,
                       aviso: str | None = None) -> dict:
    if saida < admissao:
        raise ValueError("A saída não pode ser anterior à admissão.")
    if salario <= 0 or saldo_fgts < 0:
        raise ValueError("Salário deve ser positivo e o saldo do FGTS não pode ser negativo.")
    reg = TIPOS_RESCISAO[tipo]
    aviso = aviso or reg["avisos"][0]
    if aviso not in reg["avisos"]:
        raise ValueError(f"Aviso '{aviso}' não se aplica a {tipo}. Opções: {', '.join(reg['avisos'])}.")

    meses = meses_completos(admissao, saida)
    dias_aviso, valor_aviso, fim = 0, 0.0, saida
    if aviso == "indenizado":
        # no acordo, paga e projeta metade dos dias; a projeção no acordo é discutida
        dias_aviso = int(calcular_aviso_previo(meses // 12) * reg["fator_aviso"])
        valor_aviso = salario / 30 * calcular_aviso_previo(meses // 12) * reg["fator_aviso"]
        fim = saida + timedelta(days=dias_aviso)  # integra o tempo de serviço (CLT, art. 487, § 1º)
    elif aviso == "descontado":
        dias_aviso, valor_aviso = 30, -salario  # CLT, art. 487, § 2º

    inicio_mes = max(admissao, saida.replace(day=1))
    dias_mes = (saida - inicio_mes).days + 1
    mes_cheio = dias_mes == calendar.monthrange(saida.year, saida.month)[1]
    saldo_salario = salario if mes_cheio else salario / 30 * min(dias_mes, 30)

    n13 = meses_13(admissao, saida, fim) if reg["proporcionais"] else 0
    nferias = meses_ferias(admissao, saida, fim) if reg["proporcionais"] else 0
    valor_13 = salario / 12 * n13
    valor_ferias_prop = salario / 12 * nferias * (4/3)
    valor_ferias_venc = salario * (4/3) if ferias_vencidas else 0
    multa = saldo_fgts * reg["multa_fgts"]

    return {
        "tipo": tipo,
        "salario": salario,
        "meses_trabalhados": meses,
        "saldo_salario": saldo_salario,
        "aviso": aviso,
        "aviso_previo_dias": dias_aviso,
        "aviso_previo_valor": valor_aviso,
        "fim_projetado": fim,
        "meses_13": n13,
        "decimo_terceiro_proporcional": valor_13,
        "meses_ferias": nferias,
        "ferias_proporcionais": valor_ferias_prop,
        "ferias_vencidas": valor_ferias_venc,
        "multa_fgts": multa,
        "total_bruto": saldo_salario + valor_aviso + valor_13 + valor_ferias_prop + valor_ferias_venc + multa,
    }

def main():
    parser = argparse.ArgumentParser(description="Calculadora de Rescisão CLT")
    parser.add_argument("--salario", type=float, required=True, help="Salário mensal (R$)")
    parser.add_argument("--admissao", type=date.fromisoformat, required=True, help="Data de admissão (AAAA-MM-DD)")
    parser.add_argument("--saida", type=date.fromisoformat, required=True,
                        help="Último dia trabalhado (AAAA-MM-DD), sem a projeção do aviso indenizado")
    parser.add_argument("--tipo", choices=list(TIPOS_RESCISAO.keys()),
                        default="sem_justa_causa", help="Tipo de rescisão")
    parser.add_argument("--aviso", choices=["indenizado", "trabalhado", "descontado", "dispensado"],
                        help="Padrão: indenizado; no pedido de demissão, trabalhado")
    parser.add_argument("--fgts", type=float, default=0, help="Saldo FGTS acumulado (R$)")
    parser.add_argument("--ferias-vencidas", action="store_true", help="Tem um período de férias vencidas?")
    args = parser.parse_args()

    try:
        r = calcular_rescisao(args.salario, args.admissao, args.saida, args.tipo, args.fgts, args.ferias_vencidas, args.aviso)
    except ValueError as e:
        parser.error(str(e))

    def linha(rotulo, valor):
        if valor:
            print(f"  {rotulo:<26} R$ {valor:>10,.2f}")

    print("\n" + "=" * 55)
    print(f"  RESCISÃO — {TIPOS_RESCISAO[r['tipo']]['nome'].upper()}")
    print("=" * 55)
    linha("Salário:", r["salario"])
    print(f"  Tempo de serviço:          {r['meses_trabalhados'] // 12} anos e {r['meses_trabalhados'] % 12} meses")
    if r["fim_projetado"] != args.saida:
        print(f"  Fim com aviso projetado:   {r['fim_projetado']:%d/%m/%Y}")
    print("\n  VERBAS RESCISÓRIAS:")
    linha("Saldo de salário:", r["saldo_salario"])
    linha(f"Aviso {r['aviso']} ({r['aviso_previo_dias']}d):", r["aviso_previo_valor"])
    linha(f"13° ({r['meses_13']}/12):", r["decimo_terceiro_proporcional"])
    linha(f"Férias ({r['meses_ferias']}/12) + 1/3:", r["ferias_proporcionais"])
    linha("Férias vencidas + 1/3:", r["ferias_vencidas"])
    linha("Multa FGTS:", r["multa_fgts"])
    print("  " + "-" * 42)
    linha("TOTAL BRUTO:", r["total_bruto"])
    print("=" * 55)
    print("\n⚠️  Valor bruto, sem INSS e IR. Desconte o 13° já adiantado.")
    print("    Não inclui médias de horas extras nem férias vencidas em dobro.")
    if r["tipo"] == "acordo_mutuo" and r["aviso"] == "indenizado":
        print("    A projeção do aviso no acordo é discutida: aqui projeta só a metade paga.")
    print("    Consulte um advogado trabalhista para sua situação.")
    print(f"\n  brasil-legal-skills · {__author__} · {__source__}")

if __name__ == "__main__":
    main()
