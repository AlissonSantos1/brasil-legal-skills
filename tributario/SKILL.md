---
name: tributario-brasil
description: >
  Use para tributação empresarial: Simples Nacional, MEI (abertura de CNPJ, CNAE),
  Reforma Tributária (CBS/IBS, início em março de 2027), PIS/COFINS, ICMS, ISS, emissão de nota fiscal,
  comparação de regimes. Ativa em "MEI", "CNPJ", "Simples Nacional", "nota fiscal",
  "CNAE", "reforma tributária", "CBS", "IBS", "regime tributário".
tags: [tributario, simples-nacional, mei, cnpj, cnae, reforma-tributaria, cbs, ibs, nfe]
---

# 🏛️ Tributário Brasileiro — 2026 e 2027

> ⚠️ Orientação educativa. Não substitui contador registrado no CRC.

> Valores conferidos em fontes oficiais em 30/12/2026. **Ainda sem publicação oficial nessa data:** tabela e teto do INSS 2027, limites da Lei 14.133 para 2027 e regras do IRPF 2027. Em 2027, confira esses três na fonte antes de usar.

---

## Reforma Tributária — O que muda AGORA

### CBS e IBS (substituem PIS/COFINS e ICMS/ISS gradualmente)
**Cobrança adiada para 01/03/2027.** Acordo homologado pelo relator no STF, com eficácia imediata e ainda sujeito a referendo do Plenário, adiou CBS, IBS e Imposto Seletivo ([comunicado conjunto RFB/CGIBS](https://www.gov.br/fazenda/pt-br/canais_atendimento/imprensa/notas-conjuntas/comite-gestor-do-IBS-e-receita-federal-emitem-comunicado-conjunto-sobre-adiamento-da-reforma-tributaria)). Até 28/02/2027:
- PIS/COFINS, IPI e IOF-Seguros continuam iguais, com as mesmas escriturações. Créditos de PIS/COFINS de janeiro e fevereiro poderão abater a CBS a partir de março.
- O destaque de CBS e IBS na nota continua como teste, sem recolhimento. A partir de 01/01/2027 usa as alíquotas reais: **CBS 10,4% e IBS 0,1%**, com os redutores.
- Erro no destaque não gera responsabilização para quem cumpre o Programa de Conformidade.

Cronograma (ADCT, arts. 125 a 129; EC 132/2023; início em março pelo acordo acima):

| Período | O que acontece |
|---|---|
| 2026 a 28/02/2027 | Teste (em 2026): CBS 0,9% e IBS 0,1%, compensáveis com PIS/COFINS; dispensa de recolhimento para quem cumpre as obrigações acessórias |
| 01/03/2027 a 2028 | CBS cobrada por inteiro (menos 0,1 ponto) e IBS a 0,1%; **fim de PIS e COFINS em 01/03/2027**; IPI zerado, salvo produtos com industrialização incentivada na ZFM; começa o Imposto Seletivo |
| 2029 a 2032 | ICMS e ISS caem para 9/10, 8/10, 7/10 e 6/10 das alíquotas; o IBS sobe |
| 2033 | ICMS e ISS extintos |

A alíquota cheia (cerca de 26,5% somadas) é estimativa, não é lei.

**Notas fiscais** ([cronograma da Receita](https://www.gov.br/receitafederal/pt-br/acesso-a-informacao/acoes-e-programas/reforma-tributaria-do-consumo/orientacoes-da-reforma-tributaria/cronograma)): fora do Simples, NF-e e NFC-e desde 03/08/2026; NFS-e em geral desde 01/10/2026; demais NFS-e e NF-e de importação e combustíveis em 01/01/2027; NFS-e de locação em 01/03/2027. **Simples que não optou pelo regime regular: 01/03/2027.** A NFS-e nacional é obrigatória para ME e EPP do Simples desde 01/11/2026.

**Split payment** (LC 214/2025, arts. 31 a 35): recolhimento separado na liquidação do pagamento. Um ato conjunto do Comitê Gestor e da Receita define a implantação gradual. Sem data oficial de obrigatoriedade até 30/12/2026. O comunicado conjunto recomenda, a partir de 01/03/2027, o recolhimento pelo adquirente (RAD) a quem vai tomar crédito, até os bancos oferecerem o split por completo. Não projete caixa com data presumida. O simulador (seção Scripts) mostra o débito cheio, sem créditos; de 2029 em diante as alíquotas são hipótese.

**Simples Nacional:** o regime continua, com CBS e IBS dentro do DAS por padrão (LC 214/2025, Anexos XVIII a XXII; Resolução CGSN 196/2026).
- Opção de pagar CBS e IBS por fora ("híbrido") é semestral: em março para o 2º semestre, em setembro para o 1º. Próxima janela: **março de 2027**. O MEI não tem essa opção.
- Por dentro, o cliente só toma crédito do que foi pago no DAS. Compare antes de recomendar, sobretudo em venda entre empresas.
- Em 2027 e 2028, a alíquota nominal da 6ª faixa cai 0,1 ponto (o script já aplica nos anexos I, III e V); as outras faixas não mudam.
- O comunicado não explica como fica a partilha do DAS de janeiro e fevereiro de 2027. Confira no portal do Simples.

### PIS/COFINS — benefícios reduzidos em 2026
A LC 224/2025 cortou benefícios em 10%. Desde 01/04/2026, operações com alíquota zero ou isenção alcançadas pela lei pagam 10% da alíquota padrão. Há exceções (ex.: Zona Franca de Manaus): confira o produto na lei e no Perguntas e Respostas da Receita.

### Pessoas físicas contribuintes da CBS/IBS
Inscrição no CNPJ e emissão de documento fiscal: adiadas de julho de 2026 para 01/01/2027 (Decreto 13.075/2026 e Resolução CGIBS 13/2026). Com o novo adiamento, a Receita orienta regularizar o CNPJ até **28/02/2027**. É cadastro, não vira pessoa jurídica.

### Lucros e dividendos (Lei 15.270/2025)
Desde janeiro de 2026, a empresa que paga **mais de R$ 50.000 no mês** ao mesmo sócio pessoa física retém 10% sobre o total pago. Vale também para o Simples, segundo a Receita. Lucros apurados até 2025 com distribuição aprovada até 31/12/2025 têm regra própria.

---

## Regimes Tributários

### MEI — Microempreendedor Individual
**Limite de receita** ([LC 238/2026](https://www.planalto.gov.br/ccivil_03/leis/lcp/Lcp238.htm); Resolução CGSN 198/2026)

| Ano | Limite anual | Por mês no início da atividade |
|---|---|---|
| 2026 | R$ 81.000 | R$ 6.750,00 |
| 2027 | **R$ 110.000** | R$ 9.166,67 |
| 2028 | R$ 140.000 (condicionado à previsão no orçamento, LC 238, art. 3º) | R$ 11.666,67 |

**Quem passou de R$ 81.000 em 2026** (Resolução CGSN 140, art. 144-G; limites proporcionais para quem abriu no ano): até 20% acima (R$ 97.200), segue MEI automaticamente; acima disso e até R$ 110.000, pode pedir nova opção em janeiro de 2027; acima de R$ 110.000, não pode. Isso não dispensa o imposto sobre o excesso de 2026.

| Atividade | DAS 2026 | DAS 2027 (calculado) |
|-----------|---|---|
| Comércio | R$ 82,05/mês | R$ 89,15/mês |
| Serviços | R$ 86,05/mês | R$ 93,15/mês |
| Comércio + Serviços | R$ 87,05/mês | R$ 94,15/mês |

O DAS de 2027 é cálculo, não valor publicado: 5% de R$ 1.743,00 + ICMS R$ 1 e/ou ISS R$ 5 + CBS/IBS R$ 1 (LC 214/2025, Anexo XXIII). A Receita ainda não publicou o valor, e em janeiro e fevereiro o R$ 1 de CBS/IBS pode não ser cobrado por causa do adiamento. Confira no PGMEI antes de informar.

**Vedações:** sem sócios · não pode ser sócio de outra empresa · máximo 1 empregado até 31/12/2026 e **2 a partir de 01/01/2027**, com salário mínimo ou piso da categoria

**Perdão de dívidas (LC 238/2026, arts. 5º a 7º):** contribuição do INSS do DAS-MEI até 13/10/2026, com juros e multa. Exige requerimento, desistência das ações sobre esses débitos e pagamento em dia nos 6 meses após 21/10/2026. Depende de ato da PGFN: confira se já saiu. Não alcança ICMS e ISS.

**Como abrir MEI:**
1. Acesse [gov.br/mei](https://www.gov.br/mei)
2. Clique em "Formalize-se"
3. Informe CPF e dados pessoais
4. Escolha a atividade pelo **CNAE**
5. CNPJ emitido na hora — gratuito

### Escolhendo o CNAE correto
O CNAE define o anexo do Simples e se a atividade cabe no MEI. **Desenvolvimento de software (6201-5/01) e consultoria (7020-4/00) não estão entre as ocupações do MEI**. Conferido no [Anexo XI da Resolução CGSN 140/2018](https://www8.receita.fazenda.gov.br/simplesnacional/arquivos/manual/anexo_xi.pdf) (versão de 10/2025). Permitidos em informática: instrutor, técnico de manutenção de computador e instalador de rede. Confira a lista antes de afirmar.

### Simples Nacional (até R$ 4,8 mi/ano)
**Alíquota efetiva = (RBT12 × Alíquota nominal − Parcela a deduzir) ÷ RBT12**

| Anexo | Atividade principal | Alíquota inicial |
|-------|-------------------|-----------------|
| I | Comércio | 4,0% |
| II | Indústria | 4,5% |
| III | Serviços em geral | 6,0% |
| IV | Construção civil, limpeza | 4,5% |
| V | TI, publicidade, engenharia (com fator r abaixo de 28%) | 15,5% |

**Fator r** (LC 123, art. 18, §§ 5º-J, 5º-M e 24): se a folha dos últimos 12 meses, com pró-labore e encargos, for 28% ou mais da receita bruta do mesmo período, essas atividades vão para o Anexo III (inicial de 6%). Calcule antes de afirmar o anexo.

### Lucro Presumido (até R$ 78 mi/ano)
- IRPJ: 15% + 10% adicional sobre lucro presumido
- CSLL: 9%
- Presunção: 8% comércio, 32% serviços

### Lucro Real (acima de R$ 78 mi ou por opção)
- PIS/COFINS não cumulativos: 9,25%
- IRPJ/CSLL sobre lucro contábil ajustado

---

## Emissão de Nota Fiscal

### NF-e (Nota Fiscal Eletrônica — produtos)
1. Ter certificado digital (e-CNPJ A1 ou A3)
2. Cadastrar-se na SEFAZ do estado
3. Usar sistema emissor (DANFE online, NFe.io, ou ERP)
4. Informar: CFOP, NCM, ICMS, IPI, PIS, COFINS
5. Transmitir para a SEFAZ e aguardar autorização

### NFS-e (Nota Fiscal de Serviços — municipal)
1. Acessar o portal da prefeitura do município
2. MEI pode emitir pelo [nfse.gov.br](https://www.nfse.gov.br) (gratuito)
3. Informar: CNAE, valor, tomador, descrição do serviço, ISS

### Quando MEI deve emitir nota:
- **Obrigatório** para pessoa jurídica (CNPJ)
- **Facultativo** para pessoa física (CPF), mas recomendado

---

## Obrigações Acessórias por Regime

| Obrigação | MEI | Simples | Lucro Presumido | Lucro Real |
|-----------|-----|---------|----------------|-----------|
| DAS/DARF mensal | ✅ | ✅ | ✅ | ✅ |
| DASN-SIMEI (anual) | ✅ | — | — | — |
| DEFIS (anual; passa a integrar o PGDAS-D, confira o ano no portal do Simples) | — | ✅ | — | — |
| ECD | — | — | ✅ | ✅ |
| ECF | — | — | ✅ | ✅ |
| SPED Fiscal | — | Alguns | ✅ | ✅ |
| DCTFWeb | Se tiver empregado | Se tiver folha ou retenções | ✅ | ✅ |

---

## Scripts

```bash
# DAS do Simples (anexos 1, 3 e 5). Informe a receita real dos 12 meses em --rbt12
python3 scripts/simples_nacional.py --receita 25000 --rbt12 280000 --anexo 3

# Split payment: caixa que deixa de girar (Presumido, Real ou Simples com --por-fora)
python3 scripts/split_payment_simulator.py --faturamento 50000 --regime presumido --ano 2027
```
