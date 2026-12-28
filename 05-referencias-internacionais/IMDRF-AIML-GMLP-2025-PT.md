---
id_documento: 'IMDRF-AIML-GMLP-2025'
titulo: 'Boas práticas de aprendizado de máquina para o desenvolvimento de dispositivos médicos: Princípios orientadores (IMDRF/AIML WG/N88 FINAL:2025)'
tipo_documental: 'Documento Técnico Final — International Medical Device Regulators Forum'
instituicao_origem: 'International Medical Device Regulators Forum (IMDRF)'
autor: 'IMDRF Artificial Intelligence/Machine Learning-enabled Working Group (AIML WG)'
data_criacao: '2025-01-27'
data_publicacao: '2025-02'
idioma: 'Português (Brasil)'
status_documental: 'Vigente — documento final do IMDRF (N88 FINAL:2025, de 27/01/2025); cita o N10 FINAL:2013 e o N12 FINAL:2014, já no acervo'
arquivo_original: 'IMDRF-AIML-GMLP-2025.pdf'
fonte_externa: 'https://www.imdrf.org/sites/default/files/2025-02/IMDRF_AIML%20WG_GMLP_N88%20Final.pdf'
data_transcricao: '2026-12-27'
versao_transcricao: '1.0'
idioma_original: 'Inglês (EN)'
versao_idioma: 'Tradução integral PT-BR'
documento_par: 'IMDRF-AIML-GMLP-2025-EN.md'
temas: [ia-e-software-medico]
subtemas: []
esfera: internacional
orgao_emissor: organismo-internacional
especie: guia
natureza: referencia-externa
vigencia:
  situacao: sem-vigencia-normativa
  inicio: null
  fim: null
  verificada_em: "2026-12-27"
  fonte_verificacao: "Natureza do documento (não normativo); página do documento no portal do IMDRF"
relacoes: []
publicacao_oficial:
  publicado: false
  veiculo: "publicacao-institucional"
acesso: publico
---

# Ficha Técnica Documental

| Campo | Valor |
|---|---|
| Título do Documento | Boas práticas de aprendizado de máquina para o desenvolvimento de dispositivos médicos: Princípios orientadores (IMDRF/AIML WG/N88 FINAL:2025) |
| Tipo Documental | Documento Técnico Final — International Medical Device Regulators Forum |
| Instituição de Origem | International Medical Device Regulators Forum (IMDRF) |
| Autor(es) | IMDRF Artificial Intelligence/Machine Learning-enabled Working Group (AIML WG) |
| Data de Criação | 2025-01-27 |
| Data de Publicação | 2025-02 (documento datado de 27/01/2025; pasta 2025-02 do portal do IMDRF) |
| Data de Transcrição | 2026-12-27 |
| Idioma | Português (Brasil) |
| Número de Páginas | 9 |
| Nome do Arquivo Original | IMDRF-AIML-GMLP-2025.pdf |
| Link Externo de Acesso | https://www.imdrf.org/sites/default/files/2025-02/IMDRF_AIML%20WG_GMLP_N88%20Final.pdf |
| Versão da Transcrição | 1.0 |

---

# Observações da Conversão

- **Fonte:** tradução integral para o português do Brasil feita pelo Claude em 27/12/2026 a partir da transcrição em inglês `IMDRF-AIML-GMLP-2025-EN.md` (mesmo PDF-fonte: `IMDRF-AIML-GMLP-2025.pdf`, SHA-256 `ed79bf6799bdca022f311c5bc265d5911384e0d72777d637ab5239953c9a8280`). Tradução não oficial: o IMDRF autoriza a tradução para uso pessoal, de pesquisa, educacional ou interno, sem fim comercial, e não endossa traduções (Prefácio).
- **Estrutura:** a mesma da versão em inglês, bloco a bloco (58 blocos), com as dez chamadas de nota nos mesmos lugares e o Sumário em tabela com âncoras para os títulos traduzidos.
- **Termos:** "Good Machine Learning Practice (GMLP)" traduzido como Boas Práticas de Aprendizado de Máquina, mantida a sigla GMLP; "intended use/ intended purpose" como uso pretendido/finalidade pretendida; "total product life cycle" como ciclo de vida do produto; "reference standard" como padrão de referência; "dataset drift" como deriva do conjunto de dados; "overfitting" como sobreajuste (com o termo em inglês entre parênteses na primeira ocorrência); "human-AI team" como equipe humano-IA; "foundation models" como modelos de fundação. Os títulos das referências e das notas ficaram em inglês, por serem nomes de documentos. Os traços do original foram mantidos: "© Copyright 205" da contracapa e o reconhecimento anunciado e ausente no Prefácio.
- **Conferência:** a versão traduzida tem 2.337 palavras; a correspondência com a versão em inglês foi conferida bloco a bloco (mesma sequência de 58 blocos, mesmos títulos e itens e as mesmas chamadas de nota em cada bloco).

---

# Conteúdo Integral Transcrito

Documento Final

IMDRF/AIML WG/N88 FINAL: 2025

Boas práticas de aprendizado de máquina para o desenvolvimento de dispositivos médicos: Princípios orientadores

GRUPO AUTOR

Grupo de Trabalho sobre Inteligência Artificial/Dispositivos com Aprendizado de Máquina

27 de janeiro de 2025

### Prefácio

© Copyright 2025 do International Medical Device Regulators Forum.

Esta obra é protegida por direitos autorais. Sujeito a estes Termos e Condições, você pode baixar, exibir, imprimir, traduzir, modificar e reproduzir o todo ou parte desta obra para uso pessoal, para pesquisa, para fins educacionais ou, se fizer parte de uma organização, para uso interno na sua organização, mas somente se você ou sua organização não usarem a reprodução para qualquer fim comercial e mantiverem todos os avisos de isenção de responsabilidade como parte dessa reprodução. Se usar qualquer parte desta obra, você deve incluir o seguinte reconhecimento (apague o que não se aplicar):

Todos os demais direitos são reservados, e você não está autorizado a reproduzir o todo ou qualquer parte desta obra de nenhuma forma (eletrônica ou outra) sem antes obter permissão específica, por escrito, do IMDRF. Pedidos e consultas sobre reprodução e direitos devem ser enviados ao Secretariado do IMDRF.

A incorporação deste documento, em parte ou no todo, em outro documento, ou a sua tradução para outros idiomas que não o inglês, não transmite nem representa endosso de qualquer tipo pelo IMDRF.

Naoyuki YASUDA, Presidente do IMDRF

### Sumário

| Item | Página (PDF) |
|---|---|
| [1. Introdução](#introdução) | 4 |
| [2. Referências](#referências) | 5 |
| [3. Princípios orientadores](#princípios-orientadores) | 6 |

### Introdução

As tecnologias de inteligência artificial (IA), inclusive o aprendizado de máquina, têm o potencial de transformar a atenção à saúde ao extrair percepções novas e importantes da vasta quantidade de dados gerados na atenção à saúde todos os dias. Elas usam algoritmos capazes de aprender com o uso no mundo real e, potencialmente, de usar essa informação para melhorar o desempenho do produto. Mas também trazem considerações próprias, por causa da natureza iterativa e orientada por dados do seu desenvolvimento. Este documento estabelece um conjunto comum de princípios para a comunidade, a fim de promover o desenvolvimento de dispositivos médicos seguros, eficazes e de alta qualidade que incorporem IA. É importante aplicar esses princípios em todo o ciclo de vida do dispositivo médico.

Os 10 princípios orientadores de Boas Práticas de Aprendizado de Máquina (GMLP, na sigla em inglês) apresentados neste documento são um chamado à ação para as organizações internacionais de normalização, os reguladores internacionais e outros organismos colaborativos, para que avancem ainda mais nas GMLP. As áreas de colaboração incluem pesquisa, criação de ferramentas e recursos educacionais, harmonização internacional e normas de consenso, para subsidiar as políticas e as diretrizes regulatórias. Estes princípios orientadores podem ser usados para adotar práticas de outros setores, adaptá-las à tecnologia médica e à atenção à saúde e desenvolver práticas novas para este campo.

Novos avanços das tecnologias de IA na saúde, de que a IA generativa é exemplo, realçam a importância de descrever com clareza o uso pretendido/finalidade pretendida de um produto e de identificar a sua situação regulatória. Além disso, a IA generativa pode aumentar a importância das GMLP, inclusive das práticas fundamentais de engenharia de software. Por exemplo, tecnologias de saúde que incorporam IA generativa podem empregar modelos de fundação que não estão sob o domínio dos fabricantes do dispositivo médico, o que pode introduzir riscos próprios. A IA generativa também pode impor um desafio mais fundamental quanto à demonstração do desempenho do dispositivo. A ciência regulatória de medir o desempenho e de caracterizar e detectar erros nesses modelos está amadurecendo para enfrentar esse desafio.

À medida que o campo dos dispositivos médicos com IA continua a evoluir, as GMLP e as normas de consenso também devem evoluir. Parcerias sólidas com os nossos parceiros internacionais de saúde pública são essenciais para viabilizar inovações responsáveis nesta área. Assim, esperamos que este trabalho colaborativo possa subsidiar futuros trabalhos do IMDRF e outras iniciativas internacionais.

### Referências

IMDRF/SaMD WG/N10 FINAL:2013 Software as a Medical Device (SaMD): Key Definitions

IMDRF/SaMD WG/N12 FINAL:2014 Software as a Medical Device: Possible Framework for Risk Categorization and Corresponding Considerations

IMDRF/SaMD WG/N23 FINAL:2015 Software as a Medical Device (SaMD): Application of Quality Management System

IMDRF/SaMD WG/N41 FINAL:2017 Software as a Medical Device (SaMD): Clinical Evaluation

IMDRF/CYBER WG/N60 FINAL:2020 Principles and Practices for Medical Device Cybersecurity

IMDRF/AIMD WG/N67 (Edition 1):2022 Machine Learning-enabled Medical Devices: Key Terms and Definitions

IMDRF/CYBER WG/N70 FINAL:2023 (Edition1) Principles and Practices for the Cybersecurity of Legacy Medical Devices

IMDRF/CYBER WG/N73 FINAL:2023 (Edition 1) Principles and Practices for Software Bill of Materials for Medical Device Cybersecurity

IMDRF/MC/N79 DRAFT: 2023 Guiding Principles to Support Medical Device Health Equity

IMDRF/SaMD WG/N81 DRAFT:2024 Medical Device Software: Considerations for Device and Risk Characterization

### Princípios orientadores

1. **O uso pretendido/finalidade pretendida do dispositivo é bem compreendido, e a expertise multidisciplinar é aproveitada ao longo de todo o ciclo de vida do produto**: A compreensão aprofundada do uso pretendido/finalidade pretendida de um dispositivo médico¹, inclusive o contexto de uso no fluxo de trabalho clínico, e dos benefícios desejados e dos riscos associados para o paciente, pode ajudar a garantir que os dispositivos médicos com IA²,³ atendam a necessidades clinicamente relevantes ao longo de todo o ciclo de vida do produto⁴. A expertise multidisciplinar oferece percepção e experiência específicas do contexto, subsidia o uso pretendido/finalidade pretendida e aumenta a segurança e a eficácia do dispositivo.

2. **Boas práticas de engenharia de software, de projeto de dispositivos médicos e de segurança são implementadas ao longo de todo o ciclo de vida do produto**: O projeto do modelo é implementado e mantido com atenção aos fundamentos: práticas robustas de engenharia de software, usabilidade, garantia da qualidade dos dados, gestão de dados, cibersegurança⁵,⁶,⁷ e práticas de gestão da qualidade⁴. Essas práticas incluem gestão metódica de riscos⁸ e processos de projeto capazes de registrar e comunicar adequadamente as decisões e a sua fundamentação, bem como de assegurar rastreabilidade, reprodutibilidade, autenticidade, confidencialidade, integridade e disponibilidade dos dados. A infraestrutura necessária para a implantação, o monitoramento e a manutenção do modelo é considerada com cuidado. Essas práticas ajudam a proteger os direitos, a segurança e o bem-estar dos pacientes, inclusive por meio do uso ético dos dados dos pacientes.

<sub>¹ IMDRF/SaMD WG/N81 DRAFT:2024 Medical Device Software: Considerations for Device and Risk Characterization</sub>

<sub>² IMDRF/SaMD WG/N10 FINAL:2013 Software as a Medical Device (SaMD): Key Definitions</sub>

<sub>³ IMDRF/AIMD WG/N67 (Edition 1):2022 Machine Learning-enabled Medical Devices: Key Terms and Definitions</sub>

<sub>⁴ IMDRF/SaMD WG/N23 FINAL:2015 Software as a Medical Device (SaMD): Application of Quality Management System</sub>

<sub>⁵ IMDRF/CYBER WG/N60 FINAL:2020 Principles and Practices for Medical Device Cybersecurity</sub>

<sub>⁶ IMDRF/CYBER WG/N70 FINAL:2023 (Edition1) Principles and Practices for the Cybersecurity of Legacy Medical Devices</sub>

<sub>⁷ IMDRF/CYBER WG/N73 FINAL:2023 (Edition 1) Principles and Practices for Software Bill of Materials for Medical Device Cybersecurity</sub>

<sub>⁸ IMDRF/SaMD WG/N12 FINAL:2014 Software as a Medical Device: Possible Framework for Risk Categorization and Corresponding Considerations</sub>

3. **A avaliação clínica inclui o uso de conjuntos de dados representativos da população de pacientes pretendida**: Os protocolos de coleta de dados buscam garantir que as características relevantes da população de pacientes pretendida (por exemplo, quanto a idade, gênero, sexo, raça, etnia, localização geográfica e condição clínica)⁹, o ambiente de uso pretendido e as entradas de medição estejam suficientemente representados, numa amostra de tamanho adequado, nos conjuntos de dados de treinamento, teste e monitoramento, de modo que os resultados possam ser razoavelmente generalizados para a população de interesse pretendida. Esses elementos são fundamentais para as avaliações clínicas¹⁰ e importantes para gerir qualquer viés não intencional³ ou deriva do conjunto de dados, promover desempenho adequado e generalizável em toda a população de pacientes pretendida, avaliar a usabilidade e identificar circunstâncias e subgrupos em que o modelo possa ter desempenho inferior, inclusive ao longo do tempo.

4. **Os conjuntos de dados de treinamento são independentes dos conjuntos de teste**: Os conjuntos de dados de treinamento e de teste³ são selecionados e mantidos de modo a serem adequadamente independentes entre si. Todas as fontes potenciais de dependência, inclusive fatores relacionados a pacientes, locais e aquisição de dados, são consideradas e tratadas para assegurar a independência. A extensão da validação externa é proporcional ao risco.

5. **Os padrões de referência selecionados são adequados à finalidade**: Métodos aceitos para desenvolver um padrão de referência³ adequado à finalidade garantem que sejam coletados dados clinicamente relevantes e bem caracterizados e que as limitações dos padrões de referência sejam compreendidas. Isso inclui documentar a fundamentação da escolha dos padrões de referência com base no uso pretendido/finalidade pretendida do dispositivo e avaliar a sua adequação para o ambiente de uso pretendido. Quando disponíveis, são usados, no desenvolvimento e no teste do modelo, padrões de referência aceitos que promovam e demonstrem a robustez e a generalizabilidade do modelo em toda a população de pacientes pretendida. A seleção dos padrões de referência se baseia em amplo consenso, quando houver, e em expertise adequada.

6. **A escolha e o projeto do modelo são ajustados aos dados disponíveis e ao uso pretendido/finalidade pretendida do dispositivo**: A escolha e o projeto do modelo são avaliados e se demonstram adequados aos dados disponíveis e favorecem a mitigação ativa de riscos conhecidos, como sobreajuste (overfitting), degradação do desempenho e riscos de segurança. Os benefícios e os riscos clínicos relacionados ao produto são bem compreendidos, usados para derivar metas de desempenho clinicamente relevantes para os testes e sustentam a segurança e a eficácia do produto no cumprimento do seu uso pretendido/finalidade pretendida¹. As considerações incluem o impacto tanto sobre a população de pacientes pretendida como um todo quanto sobre os seus subgrupos, bem como a incerteza e a variabilidade nas entradas e saídas do dispositivo e nas condições de uso clínico.

7. **O dispositivo é avaliado com foco nas interações entre humano e IA no ambiente de uso pretendido, inclusive no desempenho da equipe humano-IA, e não apenas no dispositivo isolado.** O desempenho do dispositivo é avaliado no contexto do ambiente de uso pretendido e do fluxo de trabalho clínico, considerando as interações com profissionais de saúde, pacientes e cuidadores, quando aplicável. São tratadas as considerações de fatores humanos, inclusive, por exemplo, as habilidades e a expertise do usuário, a compreensão, pelo usuário, das saídas e das limitações do modelo, o potencial de confiança excessiva, o nível de autonomia do dispositivo e o erro do usuário, no uso normal e no uso indevido razoavelmente previsível.

<sub>⁹ IMDRF/MC/N79 DRAFT: 2023 Guiding Principles to Support Medical Device Health Equity</sub>

<sub>¹⁰ IMDRF/SaMD WG/N41 FINAL:2017 Software as a Medical Device (SaMD): Clinical Evaluation</sub>

8. **Os testes demonstram o desempenho do dispositivo em condições clinicamente relevantes**: Planos de teste metodológica e estatisticamente sólidos são elaborados e executados para gerar informação clinicamente relevante sobre o desempenho do dispositivo¹⁰, de forma independente do conjunto de dados de treinamento. As considerações incluem a população de pacientes pretendida, os subgrupos relevantes, o ambiente clínico e o uso pela equipe humano-IA, as entradas de medição e os potenciais fatores de confusão.

9. **Os usuários recebem informação clara e essencial**: O público pretendido (como profissionais de saúde ou pacientes) recebe informação clara e relevante para o contexto, adequada às suas necessidades. Isso inclui o uso pretendido/finalidade pretendida do produto¹ e as indicações de uso, os benefícios e os riscos, o desempenho do modelo nos subgrupos adequados, a metodologia do estudo, as características dos dados usados para treinar e testar o modelo, as entradas aceitáveis, as limitações conhecidas, a interpretação da interface do usuário, a integração do modelo ao fluxo de trabalho clínico e, na medida do possível, a base da saída do modelo. Os usuários também são informados sobre o alcance e o momento das modificações e atualizações do dispositivo. Eles dispõem de um meio para comunicar ao fabricante preocupações sobre o produto.

10. **Os modelos implantados são monitorados quanto ao desempenho, e os riscos do retreinamento são geridos**: Os modelos implantados têm capacidade para um nível adequado de monitoramento contínuo no uso no "mundo real", com foco, baseado no risco, na manutenção ou na melhoria da segurança e do desempenho⁴,¹⁰. Além disso, quando os modelos são retreinados depois da implantação, há controles adequados para gerir os riscos de sobreajuste, de viés não intencional ou de degradação do modelo (por exemplo, deriva do conjunto de dados) que possam afetar a segurança e o desempenho do modelo.

Visite o nosso sítio eletrônico para mais detalhes.

www.imdrf.org

Isenção de responsabilidade

© Copyright 205 do International Medical Device Regulators Forum.

Esta obra é protegida por direitos autorais. Sujeito a estes Termos e Condições, você pode baixar, exibir, imprimir, traduzir, modificar e reproduzir o todo ou parte desta obra para uso pessoal, para pesquisa, para fins educacionais ou, se fizer parte de uma organização, para uso interno na sua organização, mas somente se você ou sua organização não usarem a reprodução para qualquer fim comercial e mantiverem todos os avisos de isenção de responsabilidade como parte dessa reprodução. Se usar qualquer parte desta obra, você deve incluir o seguinte reconhecimento (apague o que não se aplicar):

Todos os demais direitos são reservados, e você não está autorizado a reproduzir o todo ou qualquer parte desta obra de nenhuma forma (eletrônica ou outra) sem antes obter permissão específica, por escrito, do IMDRF. Pedidos e consultas sobre reprodução e direitos devem ser enviados ao Secretariado do IMDRF.

A incorporação deste documento, em parte ou no todo, em outro documento, ou a sua tradução para outros idiomas que não o inglês, não transmite nem representa endosso de qualquer tipo pelo IMDRF.

---

# Controle de Integridade

## Resultado da Conversão

- Total de páginas identificadas: 9
- Total de páginas processadas: 9
- OCR utilizado: Não
- Falhas de leitura: Não
- Conteúdo parcialmente recuperado: Não

## Status da Conversão

**Conversão Completa**
