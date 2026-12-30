---
name: previdencia-brasil
description: >
  Use para INSS, aposentadoria, benefícios previdenciários, cálculo de contribuição,
  regras de transição 2026 e 2027, auxílio-doença, salário-maternidade, pensão por morte.
  Ativa em "aposentadoria", "INSS", "quando posso me aposentar", "auxílio-doença",
  "salário-maternidade", "BPC", "contribuição INSS".
tags: [inss, aposentadoria, previdencia, beneficios, transicao-2026, auxilio-doenca]
---

# 💊 Previdência Social — INSS e Aposentadoria

> ⚠️ Orientação educativa. Para planejamento previdenciário personalizado,
> consulte advogado previdenciarista. Fontes: [gov.br/inss](https://www.gov.br/inss)

> Valores conferidos em fontes oficiais em 30/12/2026. **Ainda sem publicação oficial nessa data:** tabela e teto do INSS 2027, limites da Lei 14.133 para 2027 e regras do IRPF 2027. Em 2027, confira esses três na fonte antes de usar.

---

## Tabela de Contribuição INSS 2026

### Empregado CLT (progressiva)

| Faixa salarial (R$) | Alíquota |
|--------------------|---------|
| Até R$ 1.621,00 | 7,5% |
| R$ 1.621,01 a R$ 2.902,84 | 9% |
| R$ 2.902,85 a R$ 4.354,27 | 12% |
| R$ 4.354,28 a R$ 8.475,55 | 14% |

> Contribuição calculada progressivamente (como o IR), não sobre o total.

**2027:** o salário mínimo passa a R$ 1.743,00 ([Decreto 13.219/2026](https://portaldalegislacao.presidencia.gov.br/ccivil_03/_ato2023-2026/2026/decreto/d13219.htm)). As demais faixas e o teto dependem de portaria, que costuma sair em janeiro, depois do INPC. Até lá, não invente faixa: calcule com as de 2026 e avise. Confira em [gov.br/inss](https://www.gov.br/inss/pt-br/direitos-e-deveres/inscricao-e-contribuicao/tabela-de-contribuicao-mensal).

### MEI
- 5% do salário mínimo = R$ 81,05/mês em 2026 e R$ 87,15/mês em 2027 (MEI caminhoneiro, 12%: R$ 194,52 e R$ 209,16)
- Garante aposentadoria por idade (não por tempo)
- Garante também benefícios por incapacidade, salário-maternidade e pensão, cumprida a carência de cada um

### Autônomo / Contribuinte Individual
- 20% sobre o salário de contribuição (em 2026, entre R$ 1.621,00 e R$ 8.475,55; em 2027 o piso é R$ 1.743,00 e o teto ainda não saiu)
- Pode optar por 11% **só sobre o salário mínimo** (R$ 178,31 em 2026; R$ 191,73 em 2027), sem direito à aposentadoria por tempo (Lei 8.212/1991, art. 21, § 2º)

---

## Modalidades de Aposentadoria 2026 e 2027

### Para quem ingressou após nov/2019 (regra permanente)

| Modalidade | Mulheres | Homens |
|------------|----------|--------|
| Programada (EC 103, art. 19) | 62 anos + 15 anos contrib. | 65 anos + 20 anos contrib. |
| Especial (atividade nociva) | 15/20/25 anos com 55/58/60 de idade | 15/20/25 anos com 55/58/60 de idade |
| Por incapacidade permanente | Qualquer idade | Qualquer idade |

### Regras de Transição (filiado ao RGPS até 13/11/2019)

Não existe mais aposentadoria só por tempo fora destas regras. Quem já era filiado também pode usar a **regra por idade** (EC 103, art. 18): 62 anos mulher, 65 homem, com 15 anos de contribuição para ambos.

**Opção 1 — Regra de Pontos (mais popular)**
- Mulheres: 93 pontos em 2026, **94 em 2027** (aumenta 1/ano até 100)
- Homens: 103 pontos em 2026, **104 em 2027** (aumenta 1/ano até 105)
- Fórmula: idade + anos de contribuição = pontos
- Contribuição mínima: mulheres 30 anos, homens 35 anos

**Opção 2 — Idade Progressiva**
- Mulheres: 59 anos e 6 meses em 2026, **60 anos em 2027** (aumenta 0,5/ano até 62, em 2031)
- Homens: 64 anos e 6 meses em 2026, **65 anos em 2027** (limite atingido)
- Contribuição mínima: mulheres 30 anos, homens 35 anos

Fonte de 2027: [INSS](https://www.gov.br/inss/pt-br/noticias/inss-2027-conheca-as-novas-regras-para-se-aposentar).

**Opção 3 — Pedágio de 50%**
- Só para quem tinha mais de 28 (mulher) ou 33 (homem) anos de contribuição em 13/11/2019
- Completar 30/35 anos + 50% do que faltava naquela data
- Sem idade mínima, mas o valor leva **fator previdenciário** (art. 17)

**Opção 4 — Pedágio de 100%**
- Qualquer filiado até 13/11/2019 (art. 20)
- Completar 30/35 anos + 100% do que faltava naquela data
- Valor: **100% da média**, sem o redutor de 60%
- Mulheres: mínimo 57 anos | Homens: mínimo 60 anos

---

## Cálculo do Benefício

### Salário de Benefício
- Média de **100% dos salários** de contribuição desde julho/1994
- Corrigidos pelo INPC (índice de correção previdenciária)

### Alíquota do benefício (regra geral; veja as exceções dos pedágios)
- **60%** do salário de benefício (base)
- **+2% por ano** que exceder 20 anos (homens) ou 15 anos (mulheres)
- **Exemplo:** homem com 40 anos de contribuição = 60% + (20 × 2%) = **100%**

### Teto do INSS 2026
- R$ 8.475,55/mês. O de 2027 não foi publicado até 30/12/2026

### Calculadoras (estimativa; confirme no simulador do Meu INSS)

```bash
# Quando e quanto, em cada regra. --pre-reforma: já era filiado em 13/11/2019
python3 scripts/aposentadoria_estimativa.py --idade 58 --contribuicoes 33 --salario-medio 6000 --sexo M --pre-reforma --contribuicoes-2019 26

# Custo por plano (mei, simplificado, pleno) e análise de PGBL
python3 scripts/planejamento_contributivo.py --idade 45 --contribuicoes 15 --salario 5000 --sexo F --plano pleno
```
Pergunte quantos anos a pessoa tinha em 13/11/2019: sem `--contribuicoes-2019`, os pedágios supõem contribuição sem falhas desde então.

---

## Outros Benefícios Previdenciários

| Benefício | Carência | Valor |
|-----------|----------|-------|
| Auxílio por incapacidade temporária | 12 meses | 91% do salário de benefício, limitado à média dos últimos 12 salários |
| Aposentadoria por incapacidade permanente | 12 meses, dispensada em acidente | 60% + 2% por ano acima de 20 (homem) ou 15 (mulher); 100% da média se acidente de trabalho ou doença ocupacional |
| Salário-maternidade (CLT) | — | Último salário (pago pelo INSS) |
| Salário-maternidade (autônoma) | Conferir no INSS (a carência de 10 meses foi questionada nas ADIs 2.110 e 2.111) | Média dos últimos 12 salários |
| Pensão por morte | — | 50% + 10% por dependente (mín. 60%) |
| BPC/LOAS (assistencial) | — | 1 salário mínimo |
| Auxílio-acidente | — | 50% do salário de benefício |

---

## Planejamento Previdenciário — Perguntas para orientar

1. Qual sua idade atual e há quantos anos contribui?
2. Pretende se aposentar em qual idade?
3. É empregado CLT, autônomo, MEI ou servidor público?
4. Tem períodos sem contribuição (desemprego, MEI, etc.)?
5. Trabalhou em atividades especiais (insalubres)?
6. Tem previdência privada (PGBL/VGBL)?

Com essas informações, calcular:
- Qual regra de transição é mais vantajosa
- Quantos anos ainda faltam
- Se vale a pena contribuir como autônomo para antecipar

---

## Planejamento Avançado de Carreira Contributiva

### Estratégias por perfil

| Perfil | Problema comum | Estratégia |
|--------|---------------|------------|
| **CLT com lacunas** | Períodos desempregado sem contribuir | Só há retroativo se houve atividade remunerada no período; sem atividade não se paga atrasado |
| **MEI querendo + benefícios** | MEI só garante aposentadoria por idade | Complementar com contribuição de 15% (total 20%) |
| **Autônomo** | Sem vínculo — benefício depende só das contribuições | Escolher plano pleno (20%) para garantir todos benefícios |
| **Próximo da aposentadoria** | Poucos anos faltando | Simular custo vs. benefício de contribuir até o limite |
| **Alto salário** | Teto INSS em R$ 8.475,55 (2026) | PGBL para compensar; avaliar previdência privada complementar |

### Períodos sem contribuição — como regularizar

1. **Contribuição retroativa** — exige atividade remunerada comprovada no período
   - Últimos 5 anos: GPS com juros e multa de mora
   - Mais de 5 anos: indenização de 20% da média (art. 45-A da Lei 8.212/91), calculada pelo INSS

2. **Certidão de Tempo de Contribuição (CTC)** — unifica períodos de regimes diferentes
   (RPPS ↔ RGPS)

3. **Período MEI** — conta como contribuição, mas apenas para aposentadoria por **idade**;
   para tempo de contribuição, é necessário ter contribuído pelo plano complementar

### PGBL vs. VGBL — quando usar cada um

| | PGBL | VGBL |
|---|------|------|
| **Deduz no IR** | Sim — até 12% da renda tributável | Não |
| **Tributação no resgate** | Sobre valor total (principal + rendimento) | Só sobre rendimento |
| **Para quem** | Quem declara IR completo e paga imposto | Quem declara simplificado ou isento |
| **Estratégia** | Deduzir agora na alíquota alta, resgatar na aposentadoria com alíquota menor | Acumular sem tributação sobre principal |

