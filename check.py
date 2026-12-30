#!/usr/bin/env python3
"""Confere as calculadoras contra os valores oficiais de 2026 e 2027. Uso: python3 check.py"""
import importlib.util
import os
import subprocess
import sys
from pathlib import Path


def mod(caminho):
    spec = importlib.util.spec_from_file_location(Path(caminho).stem, Path(__file__).parent / caminho)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def perto(a, b, folga=0.02):
    assert abs(a - b) <= folga, (a, b)


if "ANO" not in os.environ:  # roda uma vez por ano com tabela
    for ano in ("2026", "2027"):
        subprocess.run([sys.executable, __file__], env={**os.environ, "ANO": ano}, check=True)
    for ano, aliq in (("2028", "0.329"), ("2029", "0.33")):
        c = "import simples_nacional as s; print(s.ANEXOS[3]['faixas'][5][1])"
        r = subprocess.run([sys.executable, "-c", c], cwd=Path(__file__).parent / "tributario/scripts",
                           env={**os.environ, "ANO": ano, "PYTHONDONTWRITEBYTECODE": "1"}, capture_output=True, text=True, check=True)
        assert r.stdout.strip() == aliq, (ano, r.stdout)
    sys.exit()
A27 = os.environ["ANO"] == "2027"

inss = mod("trabalhista/scripts/inss_calculator.py")
sal = mod("trabalhista/scripts/salario_liquido.py")
pj = mod("trabalhista/scripts/clt_vs_pj.py")
ir = mod("irpf/scripts/calcular_imposto.py")
das = mod("tributario/scripts/simples_nacional.py")

perto(inss.calcular_inss_clt(20_000)["total_inss"], 988.09)
perto(inss.calcular_inss_autonomo(5_000, "simplificado")["total_inss"], 191.73 if A27 else 178.31)
perto(sal.calcular_salario_liquido(5_000)["irrf"], 0)       # Lei 15.270/2025: zero até R$ 5.000
perto(sal.calcular_irrf(6_000, 0), 394.54)                  # (6.000 - 607,20) x 27,5% - 908,73 - 179,75
perto(sal.calcular_irrf(7_350, 0), sal.calcular_irrf(7_350.01, 0), 0.05)  # sem degrau no fim da redução
perto(sal.calcular_irrf(6_000, 600), pj.calcular_irrf(6_000, 600))
r = ir.calcular_imposto_anual(60_000)
perto(r["modelo_simplificado"]["imposto_devido"], 0)
perto(ir.calcular_imposto_anual(100_000)["modelo_simplificado"]["deducao_padrao"], 17_640)
perto(das.calcular_das(25_000, 300_000, 3)["das_mensal"], 2_020)
perto(pj.aliquota_simples(3, 25_000), 0.0808, 1e-6)
perto(das.calcular_das(100_000, 4_000_000, 1)["das_mensal"], 9_450 if A27 else 9_550)  # 6ª faixa
perto(pj.aliquota_simples(3, 4_000_000 / 12), 0.167 if A27 else 0.168, 1e-6)
perto(pj.DAS_MEI, 93.15 if A27 else 86.05)
perto(pj.LIMITE_MEI, 9_166.67 if A27 else 6_750)
perto(sal.calcular_salario_liquido(5_000, vt_mensal=400)["valor_total_pacote"], 5_000 - 501.51 - 300 + 400)
assert "erro" in das.calcular_das(0, 0, 3)
c = pj.calcular_clt(8_000)
perto(c["decimo_mensal"], c["liquido_base"] / 12)
assert 0 < c["ferias_mensal"] < 8_000 / 36  # terço líquido é menor que o bruto


def roda(script, *args):
    r = subprocess.run([sys.executable, Path(__file__).parent / script, *args], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    return r.stdout


C = "trabalhista/scripts/clt_vs_pj.py"
assert ("87.15" if A27 else "81.05") in roda("trabalhista/scripts/inss_calculator.py", "--tipo", "mei")
assert ("ainda são as de 2026" in roda("trabalhista/scripts/salario_liquido.py", "--bruto", "5000")) == A27
assert ("acima do limite" in roda(C, "--clt", "5000", "--pj", "8000", "--regime-pj", "mei")) != A27
assert "a mais" not in roda(C, "--clt", "5000", "--pj", "0", "--custos-pj", "0")
assert "Não há equilíbrio" in roda(C, "--clt", "12000", "--pj", "6000", "--regime-pj", "mei")
# CLT de 8.000 só cabe no limite do MEI de 2027
assert ("Não há equilíbrio" in roda(C, "--clt", "8000", "--pj", "6000", "--regime-pj", "mei")) != A27

# Rescisão
from datetime import date
rc = mod("trabalhista/scripts/rescisao_calculator.py").calcular_rescisao
D = date.fromisoformat
r = rc(3_000, D("2024-03-10"), D("2026-11-20"), "sem_justa_causa", 8_000)
assert (r["aviso_previo_dias"], r["fim_projetado"], r["meses_13"], r["meses_ferias"]) == (36, D("2026-12-26"), 12, 10)
perto(r["total_bruto"], 2_000 + 3_600 + 3_000 + 3_333.33 + 3_200)
r = rc(3_000, D("2024-03-10"), D("2026-11-20"), "acordo_mutuo", 8_000)
perto(r["aviso_previo_valor"], 1_800)
perto(r["multa_fgts"], 1_600)
r = rc(3_000, D("2024-03-10"), D("2026-11-20"), "pedido_demissao", 8_000, aviso="descontado")
perto(r["aviso_previo_valor"], -3_000)
assert (r["meses_13"], r["meses_ferias"], r["multa_fgts"]) == (11, 8, 0)
r = rc(3_000, D("2024-03-10"), D("2026-11-30"), "justa_causa", 8_000, ferias_vencidas=True)
perto(r["total_bruto"], 3_000 + 4_000)
assert rc(3_000, D("2026-02-01"), D("2026-02-28"), "pedido_demissao")["saldo_salario"] == 3_000

# Aposentadoria
sys.path.insert(0, str(Path(__file__).parent / "previdencia/scripts"))
import aposentadoria_estimativa as ap
def regras(*a, **k):
    return {x["regra"]: x for x in ap.calcular_regras(*a, hoje=D("2026-12-30"), **k)}
assert [ap.pontos_exigidos(a, "M") for a in (2026, 2027, 2040)] == [103, 104, 105]
assert [ap.idade_progressiva(a, "F") for a in (2026, 2027, 2031, 2040)] == [59.5, 60, 62, 62]
r = regras(58, 33, "M", 6_000, True, contrib_2019=28)
assert "Pedágio de 50%" not in r and r["Pedágio de 100%"]["anos_restantes"] == 9  # 35 + 7 - 33
r = regras(56, 35, "M", 6_000, True, contrib_2019=34)
assert r["Pedágio de 50%"]["anos_restantes"] == 0.5 and r["Pedágio de 100%"]["anos_restantes"] == 4
r = regras(45, 15, "M", 6_000, False)
assert list(r) == ["Aposentadoria Programada"] and r["Aposentadoria Programada"]["anos_restantes"] == 20
assert list(regras(58, 33, "M", 6_000, True, so_idade=True)) == ["Transição por Idade"]
r = regras(56, 34, "F", 6_000, True, contrib_2019=27, so_idade=True)  # tempo já cumprido segue valendo
assert r["Pedágio de 100%"]["anos_restantes"] == 1
assert ap.SALARIO_MIN == (1_743 if A27 else 1_621) and bool(ap.AVISO_TETO) == A27
perto(ap.estimar_beneficio(6_000, 25, "M")["taxa_pct"], 70)
P = "previdencia/scripts/planejamento_contributivo.py"
assert "Pedágio" not in roda(P, "--idade", "50", "--contribuicoes", "25", "--salario", "5000", "--sexo", "F", "--pre-reforma", "--plano", "mei")

# Split payment
sp = mod("tributario/scripts/split_payment_simulator.py")
perto(sum(sp.aliquotas(2027, 0.265)[:2]), 0.105, 1e-9)
perto(sum(sp.aliquotas(2033, 0.265)[:2]), 0.265, 1e-9)
S = "tributario/scripts/split_payment_simulator.py"
assert "não se aplica" in roda(S, "--faturamento", "50000", "--regime", "simples")
assert "4,156.25" in roda(S, "--faturamento", "50000", "--regime", "presumido")  # 47.500 x 10,5% x 25/30
print("ok", os.environ["ANO"])
