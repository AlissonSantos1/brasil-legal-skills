---
name: trabalhista-brasil
description: >
  Use para CLT, cálculo de salário líquido, rescisão, férias, FGTS, horas extras,
  CLT vs PJ, aposentadoria, INSS, processos trabalhistas, orientação sobre provas
  e direitos. Ativa em "calcular salário", "rescisão", "CLT ou PJ", "quanto ganho
  por hora", "INSS", "aposentadoria", "processo trabalhista", "horas extras".
tags: [clt, trabalhista, rescisao, salario, inss, aposentadoria, processo-trabalhista]
---

# 👷 Trabalhista — CLT, Salário e Aposentadoria

> ⚠️ Orientação educativa. Para processos trabalhistas, consulte advogado habilitado na OAB.
> Referência: [CLT completa](https://www.planalto.gov.br/ccivil_03/decreto-lei/del5452.htm)

> Valores conferidos em fontes oficiais em 30/12/2026. **Ainda sem publicação oficial nessa data:** tabela e teto do INSS 2027, limites da Lei 14.133 para 2027 e regras do IRPF 2027. Em 2027, confira esses três na fonte antes de usar.

---

## Calculadoras disponíveis

### 1. Calculadora de Salário Líquido
Dado o salário bruto, calcula descontos e valor líquido:

**Descontos obrigatórios:**
- **INSS** (tabela progressiva 2026; a de 2027 ainda não foi publicada):
  | Faixa salarial | Alíquota |
  |---------------|---------|
  | Até R$ 1.621,00 | 7,5% |
  | R$ 1.621,01 a R$ 2.902,84 | 9% |
  | R$ 2.902,85 a R$ 4.354,27 | 12% |
  | R$ 4.354,28 a R$ 8.475,55 | 14% |

- **IRRF** (tabela mensal 2026 menos a redução da Lei 15.270/2025: zero até R$ 5.000,00 de rendimento tributável; de R$ 5.000,01 a R$ 7.350,00, redução de 978,62 − 0,133145 × rendimento)
- Vale-transporte: desconto máximo de 6% do salário
- Vale-refeição: conforme convenção coletiva

```bash
python3 scripts/salario_liquido.py --bruto 5000 --dependentes 1
```

### 2. Calculadora de Valor por Hora
```
Salário mensal ÷ divisor da época trabalhada
Exemplo (42h, desde 16/12/2026): R$ 4.500 ÷ 210 = R$ 21,43/hora
```

**Jornada: mudou em 16/12/2026** (EC 141/2026, arts. 6º a 10; Decreto 13.173/2026; Portaria MTE 2.041/2026)

| Período trabalhado | Máximo semanal | Divisor | Repouso semanal |
|---|---|---|---|
| Até 15/12/2026 | 44h | 220 | 1 dia |
| 16/12/2026 a 15/12/2027 | 42h | 210 | 2 dias |
| A partir de 16/12/2027 | 40h | 200 | 2 dias |

- Vale o divisor mais favorável ao empregado. O salário não pode ser reduzido. Quem já fazia 40h ou menos não tem corte proporcional.
- Continua o limite de 8h por dia. Na transição, acordo ou convenção coletiva pode ampliar a jornada diária para distribuir as 42h (EC, art. 7º).
- Exceção: diploma superior **e** remuneração de pelo menos 2,5 vezes o teto do INSS (R$ 21.188,88 com o teto de 2026) ficam fora do controle de jornada, mas mantêm os 2 repousos. Não vale para empregado público.
- 12x36: se a média mensal passar do limite, o excesso é compensado ou pago como hora extra.
- Terceirizado em contrato público vigente em 16/10/2026: a redução vale com o aditivo ou, no máximo, 1 ano depois da emenda (EC, art. 9º).
- Lei complementar pode criar transição própria para MEI, ME e EPP (EC, art. 5º). Confira se já existe.
- Cálculo que atravessa 16/12/2026: separe os períodos.

Horas extras:
- Dias úteis: + 50% (mínimo)
- Dias de repouso (os 2 da semana) e feriados: em dobro, salvo folga compensatória na mesma semana
- Noturno (22h–5h): + 20% adicional

### 3. Calculadora de Rescisão
Tipos e verbas devidas:

| Tipo | Aviso | Multa FGTS | 13° prop. | Férias prop. |
|------|-------|-----------|-----------|-------------|
| Sem justa causa | ✅ | 40% | ✅ | ✅ + 1/3 |
| Justa causa | ❌ | ❌ | ❌ | ❌ (vencidas + 1/3 são devidas) |
| Pedido de demissão | Devido pelo empregado (desconto se não cumprir, CLT art. 487, § 2º) | ❌ | ✅ | ✅ + 1/3 |
| Acordo mútuo (484-A) | 50% se indenizado | 20% | ✅ | ✅ + 1/3 |

Em todos os casos há saldo de salário e férias vencidas + 1/3. Cálculo (peça as datas de admissão e de saída, não só os meses):
- Aviso: 30 dias + 3 por ano completo, máximo 90 (Lei 12.506/2011). Indenizado, integra o tempo de serviço (CLT, art. 487, § 1º) e projeta 13º e férias.
- 13º: salário ÷ 12 × meses do **ano civil** da saída (15 dias ou mais contam como mês; Lei 4.090/1962).
- Férias proporcionais: salário ÷ 12 × meses do **período aquisitivo** em curso (mais de 14 dias contam) + 1/3.
- Pagamento em até 10 dias do término do contrato (CLT, art. 477, § 6º).

```bash
# --saida é o último dia trabalhado, sem somar o aviso indenizado
python3 scripts/rescisao_calculator.py --salario 4500 --admissao 2023-03-10 --saida 2026-11-20 --tipo sem_justa_causa --fgts 15000
```
Tipos: `sem_justa_causa`, `justa_causa`, `pedido_demissao`, `acordo_mutuo`. Aviso: `--aviso indenizado|trabalhado`; no pedido de demissão, `trabalhado`, `descontado` ou `dispensado`. Com férias vencidas, use `--ferias-vencidas`.

### 4. CLT vs PJ — Qual compensa mais?
Perguntar ao usuário:
- Qual o valor ofertado como CLT? E como PJ?
- Tem dependentes? (impacta plano de saúde)
- A empresa oferece benefícios (VT, VR, plano, etc.)?
- Tem estabilidade no contrato PJ?

**Fórmula geral CLT → PJ equivalente:**
```
Salário PJ necessário = Salário CLT × 1,35 a 1,50
(para compensar FGTS, 13°, férias, INSS e benefícios)
```

```bash
python3 scripts/clt_vs_pj.py --clt 8000 --beneficios 1500 --pj 12000
```

### 5. Calculadora de INSS
```bash
python3 scripts/inss_calculator.py --salario 5000
```

Os scripts usam o ano atual para mínimo e MEI. Para outro ano: `ANO=2026 python3 scripts/...`. Em 2027 a tabela do INSS e a do IRRF continuam as de 2026, com aviso na saída, até a portaria sair.

---

## Aposentadoria

Use o módulo `previdencia`, que tem as regras de 2026 e 2027.

---

## Processo Trabalhista — Orientação

Ao usuário relatar uma situação trabalhista, perguntar:

1. **O que aconteceu?** (demissão indevida, assédio, horas não pagas, etc.)
2. **Quais provas você tem?**
   - Holerites, contracheques
   - Mensagens (WhatsApp, e-mail)
   - Testemunhas
   - Cartão ponto
   - Contratos e aditivos
   - Fotos/vídeos (se aplicável)
3. **Quanto tempo desde o ocorrido?**
   - Prazo prescricional: **2 anos** após demissão para reclamar
   - Atos dentro do emprego: prescrição de **5 anos** retroativos

**Orientação sobre provas:**
- Mensagens de WhatsApp são válidas como prova (TST admite)
- E-mails corporativos são válidas
- Testemunhas: peso importante no processo
- Prints de conversas: salvar com data visível
- Documentar tudo em papel se possível (assédio moral, etc.)

**Fórum competente:**
- Vara do Trabalho da cidade onde o serviço era prestado
- Justiça do Trabalho é gratuita para trabalhador hipossuficiente

> ⚠️ Sempre recomende consulta a advogado trabalhista antes de entrar com ação.

---

## Principais Direitos CLT

| Direito | Referência |
|---------|-----------|
| Salário mínimo | R$ 1.621,00 até 31/12/2026; **R$ 1.743,00 a partir de 01/01/2027** (R$ 58,10/dia; R$ 8,30/hora, e R$ 8,72/hora a partir de 16/12/2027) — [Decreto 13.219/2026](https://portaldalegislacao.presidencia.gov.br/ccivil_03/_ato2023-2026/2026/decreto/d13219.htm) |
| Jornada de 42h semanais e 2 repousos; 40h em 16/12/2027 | EC 141/2026 |
| Férias 30 dias + 1/3 | Art. 129 CLT |
| 13° salário | Lei 4.090/62 |
| FGTS 8% | Lei 8.036/90 |
| Aviso prévio proporcional | Lei 12.506/11 |
| Hora extra +50% | Art. 59 CLT |
| Adicional noturno +20% | Art. 73 CLT |
| Intervalo intrajornada | Art. 71 CLT |
| Licença maternidade 120 dias | Art. 392 CLT |
| Licença paternidade 5 dias; 10 a partir de 01/01/2027, 15 em 2028 e 20 em 2029 (este com condição fiscal) | Art. 10 ADCT; Lei 15.371/2026, art. 11 |
