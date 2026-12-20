**🌐 Idioma:** [English](README.md) · [简体中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · [Español](README.es.md) · [العربية](README.ar.md) · [Français](README.fr.md) · [বাংলা](README.bn.md) · **Português** · [Bahasa Indonesia](README.id.md) · [اردو](README.ur.md)

# all_license_na

**Uma coleção mantida de 13 modelos de licença personalizados NA-1.3 para projetos que desejam definir um limite NO ANTHROPIC / NO CLAUDE específico para cada obra, sem serem obrigados a adotar uma única modalidade de licença no estilo MIT.**

[Licença do repositório: GPL-3.0-only](LICENSE) · [Modelo de exemplo: MITNA-1.3](MITna.md) · **Versão: 1.3.1** · [Registro de alterações](CHANGELOG.md)

> Este repositório contém textos de licença e documentação para adoção; não é uma ferramenta de execução nem um sistema técnico de controle de acesso. Os modelos NA são condições personalizadas de tipo source-available, não licenças padrão de código aberto aprovadas pela OSI. Antes de adotar um modelo, leia o texto integral da licença escolhida e os [limites legais](LEGAL.md).

---

## 1. O que é este projeto?

all_license_na amplia a ideia do projeto original [the-shop/mitnc](https://github.com/the-shop/mitnc) para várias licenças-base. Cada modelo-base atual preserva integralmente o texto da licença original correspondente e acrescenta um adendo comum NA-1.3.

Os 13 modelos abrangem as famílias MIT, Apache-2.0, BSD-2-Clause, BSD-3-Clause, GPL-2.0, GPL-3.0, AGPL-3.0, LGPL-2.1, MPL-2.0, EPL-2.0, BSL-1.0, CC0-1.0 e Unlicense.

A distinção central da política é **específica para a obra**: quem enviar conscientemente a Obra abrangida ou Material Protegido a um produto Claude / Anthropic para processamento fica excluído em relação àquela Obra. O uso de Claude em trabalhos sem relação com ela não cria, por si só, uma exclusão permanente baseada na identidade da pessoa. O arquivo integral da licença escolhida define o escopo exato, as definições, as exceções e os deveres de transmissão aos destinatários seguintes.

### Caminho rápido

1. Compare na seção 2 este projeto, o upstream e forks comunitários representativos.
2. Escolha uma licença-base na [matriz de licenças](#3-matriz-de-licenças).
3. Siga o [guia de instalação](INSTALLATION.md), substitua os campos de copyright aplicáveis e preserve o texto integral da licença.
4. Declare na documentação do projeto e nos metadados do pacote o nome completo da licença e o identificador personalizado LicenseRef.

---

## 2. Por que escolher all_license_na em vez do MITNC upstream ou de outro fork?

O objetivo não é afirmar que todos os projetos derivados são inferiores nem que uma única política serve para todos. A diferença prática está na combinação de **várias opções de licença-base, uma política NA-1.3 específica para cada obra e um fluxo comum de adoção e validação**.

| Dimensão | upstream the-shop/mitnc | Derivados comunitários representativos | all_license_na |
|---|---|---|---|
| Escolha da licença-base | MITNC-1.0, no estilo MIT, é a opção central | Em geral se concentram em uma política ou mudança documental específica | 13 famílias de licenças-base, cada uma com um modelo NA-1.3 |
| Entidades excluídas | Define Anthropic e determinadas afiliadas, representantes e sistemas operados por Anthropic | Alguns forks propõem exclusões mais amplas por entidade, uso ou entrega de resultados | NA-1.3 define o grupo Anthropic, relações de propriedade/controle e atividades direcionadas específicas |
| Processamento por Claude | MITNC-1.0 concentra-se em excluir Anthropic e seus sistemas; seu texto mantém a liberdade de usuários independentes usarem as próprias ferramentas para fins próprios não relacionados à Anthropic | Por exemplo, a proposta MITNC-1.1 da CipherLaw desenvolve mais as regras de exclusão e entrega de resultados | Enviar conscientemente a Obra a um produto Claude / Anthropic é restrito para aquela Obra; usar Claude em trabalhos sem relação não cria uma proibição pessoal permanente |
| Obrigações extras de compartilhamento de código-fonte | Não são uma condição central do MITNC-1.0 | Algumas propostas exploram obrigações opt-in mais rigorosas | Uma variante antiga CS-1.0, com nome próprio, é mantida separadamente; ela não é adicionada silenciosamente aos 13 modelos NA-1.3 atuais |
| Materiais de adoção | Inclui instruções de instalação, metadados de pacotes e badges | Alguns forks acrescentam registros opcionais de acesso, badges ou métricas de adoção | Guia comum de instalação, exemplos de metadados, convenções de proveniência, validador e GitHub Actions |
| Manutenção e rastreabilidade | Mantido pelo projeto upstream | Varia conforme o fork | Modelos versionados, fluxo de contribuição, verificações de CI e registro separado da revisão upstream |

**Branches representativos examinados:** [CipherLaw / expand-anthropic-exclusion](https://github.com/CipherLaw/mitnc/tree/expand-anthropic-exclusion), [try-works / add-optional-tracking](https://github.com/try-works/mitnc/tree/add-optional-tracking), [delip / add_declauded_badge](https://github.com/delip/mitnc/tree/add_declauded_badge), [nagisanzenin / docs/adoption-metrics](https://github.com/nagisanzenin/mitnc/tree/docs/adoption-metrics), [Priestru / extend-exclusion-to-anthropic-model-users](https://github.com/Priestru/mitnc/tree/extend-exclusion-to-anthropic-model-users) e [welcome-to-the-sunny-side / only-claude](https://github.com/welcome-to-the-sunny-side/mitnc/tree/only-claude). São exemplos representativos; isso não significa que todos os forks upstream tenham sido auditados. O escopo e os resultados estão em [UPSTREAM.en.md](UPSTREAM.en.md).

### Quando escolher cada alternativa?

- **Escolha o MITNC upstream** se uma licença simples no estilo MIT for suficiente e seus limites de política atenderem às suas necessidades.
- **Escolha all_license_na** se quiser manter outra família de licença-base, precisar da restrição de processamento NA-1.3 específica para uma obra ou quiser materiais unificados de instalação, metadados e validação.
- **Use também controles de acesso no nível da ferramenta** se o objetivo for impedir que um programa ou agente local leia arquivos. Uma licença não é uma barreira técnica e, sozinha, não pode impedir downloads, scraping ou processamento por modelos.

O projeto independente [jiwangyihao/no-anthropic-licenses](https://github.com/jiwangyihao/no-anthropic-licenses) oferece 22 perfis de licença e análise de compatibilidade. [d2e2f2/vnac-license](https://github.com/d2e2f2/vnac-license) oferece FAQ de adoção, exemplos de metadados e automação. Os escopos e compromissos de projeto são diferentes; este projeto não afirma ter o maior catálogo.

---

## 3. Matriz de licenças

Os 13 modelos-base atuais usam NA-1.3. Os identificadores personalizados abaixo começam com LicenseRef porque são textos de licença personalizados, não identificadores padrão de licença SPDX.

| Arquivo | Licença original | ID SPDX original | Identificador personalizado |
|---|---|---|---|
| [Apache-2.0na.md](Apache-2.0na.md) | Apache License 2.0 | Apache-2.0 | LicenseRef-Apache-2.0NA-1.3 |
| [GPL-3.0na.md](GPL-3.0na.md) | GNU General Public License v3.0 | GPL-3.0-only | LicenseRef-GPL-3.0NA-1.3 |
| [MITna.md](MITna.md) | MIT License | MIT | LicenseRef-MITNA-1.3 |
| [BSD-2-Clause-na.md](BSD-2-Clause-na.md) | BSD 2-Clause | BSD-2-Clause | LicenseRef-BSD-2-Clause-NA-1.3 |
| [BSD-3-Clause-na.md](BSD-3-Clause-na.md) | BSD 3-Clause | BSD-3-Clause | LicenseRef-BSD-3-Clause-NA-1.3 |
| [BSL-1.0na.md](BSL-1.0na.md) | Boost Software License 1.0 | BSL-1.0 | LicenseRef-BSL-1.0NA-1.3 |
| [CC0-1.0na.md](CC0-1.0na.md) | Creative Commons Zero 1.0 | CC0-1.0 | LicenseRef-CC0-1.0NA-1.3 |
| [EPL-2.0na.md](EPL-2.0na.md) | Eclipse Public License 2.0 | EPL-2.0 | LicenseRef-EPL-2.0NA-1.3 |
| [AGPL-3.0na.md](AGPL-3.0na.md) | GNU Affero General Public License v3.0 | AGPL-3.0-only | LicenseRef-AGPL-3.0NA-1.3 |
| [GPL-2.0na.md](GPL-2.0na.md) | GNU General Public License v2.0 | GPL-2.0-only | LicenseRef-GPL-2.0NA-1.3 |
| [LGPL-2.1na.md](LGPL-2.1na.md) | GNU Lesser General Public License v2.1 | LGPL-2.1-only | LicenseRef-LGPL-2.1NA-1.3 |
| [MPL-2.0na.md](MPL-2.0na.md) | Mozilla Public License 2.0 | MPL-2.0 | LicenseRef-MPL-2.0NA-1.3 |
| [Unlicense-na.md](Unlicense-na.md) | The Unlicense | Unlicense | LicenseRef-Unlicense-NA-1.3 |

### Materiais antigos separados

[MITna-cs.md](MITna-cs.md) e [NA-CS-1.0-addendum.md](NA-CS-1.0-addendum.md) são materiais antigos NA-1.2 + CS-1.0. Eles não fazem parte dos 13 modelos-base NA-1.3 atuais. Não acrescente o adendo antigo a um modelo NA-1.3 atual.

---

## 4. Instalar e adotar

Comece pelo [guia de instalação e migração](INSTALLATION.md). Ele aborda:

- escolha e download de um arquivo de licença;
- preservação do texto original completo e do adendo NA integral;
- substituição de campos de copyright;
- instalação segura sem sobrescrever silenciosamente um LICENSE existente;
- metadados de pacotes npm, Rust, Python e Maven;
- badges e referências de origem reproduzíveis.

Para um teste rápido, um arquivo raw pode ser baixado da branch main atual. main é mutável e não é uma versão fixada. A tag v1.3.0 é histórica e aponta para a geração anterior NA-1.2; não a use como referência fixa dos modelos NA-1.3 atuais. Para uma adoção reproduzível, revise o commit exato e fixe seu SHA completo.

---

## 5. Validação, manutenção e contribuição

Este repositório inclui um script de validação e um workflow do GitHub Actions para verificar marcadores de licença, integridade do texto original e atribuição obrigatória. Para contribuir, consulte [CONTRIBUTING.md](CONTRIBUTING.md).

- Faça fork do repositório e trabalhe em sua própria branch.
- Preserve literalmente o texto original, a proveniência e o identificador personalizado LicenseRef.
- Ao adicionar um modelo, atualize o README e o mapa do validador.
- Execute o script de validação antes de abrir um Pull Request.
- A branch main é a base mantida do repositório; alterações diretas são revisadas pelo autor.

O próprio repositório está sob a licença padrão **GPL-3.0-only**. O modelo personalizado GPL-3.0NA é uma opção de licença separada para uma obra licenciada independentemente; não é uma segunda camada cumulativa aplicada à mesma cópia do repositório. Consulte [LEGAL.md](LEGAL.md).

---

## 6. Documentação e pesquisa

| Documento | Conteúdo |
|---|---|
| [INSTALLATION.md](INSTALLATION.md) | Instalação, migração, campos, metadados, badges e fixação de versão |
| [ADOPTION.md](ADOPTION.md) | Avisos TDM opt-out, controles auto-hospedados, registros opcionais de verificação e limites de watermark |
| [LEGAL.md](LEGAL.md) | Status source-available, separação GPL-3.0 / GPL-3.0NA, escopo NA-1.3 e limites do CS-1.0 antigo |
| [UPSTREAM.en.md](UPSTREAM.en.md) | Issues e PRs upstream, comparação de forks representativos, pontos fortes e lacunas restantes |
| [CONTRIBUTING.md](CONTRIBUTING.md) | Regras de contribuição, proveniência e validação |
| [CHANGELOG.md](CHANGELOG.md) | Histórico de versões do projeto |

---

## 7. Limites importantes

- NA-1.3 é um texto de licença personalizado do tipo source-available, não uma licença open source aprovada pela OSI. Não identifique um modelo NA apenas como MIT, GPL, Apache ou outro ID SPDX original.
- Use um modelo somente para obras cujos direitos você possui ou para as quais está autorizado a relicenciar. Não remova avisos de dependências de terceiros.
- O LICENSE raiz é GPL-3.0-only padrão. GPL-3.0NA é um modelo LicenseRef personalizado e separado. Não descreva ambos como uma licença dupla cumulativa e sem conflitos para a mesma obra.
- Os 13 modelos atuais são NA-1.3. Os materiais CS-1.0 antigos são baseados em NA-1.2 e devem permanecer separados.
- As condições de uma licença não impedem tecnicamente acesso, crawling, download ou treinamento. Para restrições técnicas, use permissões do repositório, autenticação e controles de acesso na implantação.
- Exigibilidade, proporcionalidade e compatibilidade podem variar conforme a jurisdição. Isto não é aconselhamento jurídico; para usos importantes, solicite revisão de advogado qualificado.

**Autor:** Qxw. Os direitos autorais dos textos das licenças originais permanecem com seus respectivos titulares.
