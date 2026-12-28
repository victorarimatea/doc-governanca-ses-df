"""Ajustes de forma no corpo gerado por imdrf_n88.py (sem mudar palavra):
título da capa em um bloco; Sumário em tabela (D3); ' :' depois do negrito; parágrafos partidos na
quebra de linha da nota ou da página unidos, com as notas da página 7 depois do parágrafo; princípio 9
(número na mesma linha da primeira linha do texto, à direita) remontado; negrito da capa e da contracapa
retirado, como no par N90 (IMDRF-SAMD-PCCP-2026).
Uso: python3 -I imdrf_n88_ajustes.py <entrada.body.md> <saida.md>
"""
import re, sys
t = open(sys.argv[1], encoding='utf-8').read()
R = [
 ('**Final Document**', 'Final Document'),
 ('### Good machine learning\n\n### practice for medical device\n\n### development: Guiding\n\n### principles',
  'Good machine learning practice for medical device development: Guiding principles'),
 ('**AUTHORING GROUP**\n\n**Artificial Intelligence/Machine Learning-enabled Working**\n\n**Group**',
  'AUTHORING GROUP\n\nArtificial Intelligence/Machine Learning-enabled Working Group'),
 ('**Naoyuki YASUDA, IMDRF Chair**', 'Naoyuki YASUDA, IMDRF Chair'),
 ('**1.Introduction 4**\n\n**2.References 5**\n\n**3.Guiding principles 6**',
  '| Item | Página (PDF) |\n|---|---|\n| [1. Introduction](#introduction) | 4 |\n| [2. References](#references) | 5 |\n| [3. Guiding principles](#guiding-principles) | 6 |'),
 ('** :', '**:'),
 ('context-specific insight and\n\nexperience,', 'context-specific insight and experience,'),
 ('medical condition)⁹,\n\nintended use', 'medical condition)⁹, intended use'),
 ('**Users are provided clear, essential information**: The intended audience (such 9. as health',
  '9. **Users are provided clear, essential information**: The intended audience (such as health'),
 ('**Please visit our website**\n\n**for more details.**', 'Please visit our website for more details.'),
 ('**Disclaimer**', 'Disclaimer'),
]
for a, b in R:
    if a == '** :':
        assert t.count(a) >= 1; t = t.replace(a, b); continue
    assert t.count(a) == 1, a
    t = t.replace(a, b)
# princípio 7: continua na página 8; notas 9 e 10 (página 7) depois do parágrafo
a = 'user understanding of the model outputs and limitations,\n\n<sub>⁹ IMDRF/MC/N79 DRAFT: 2023 Guiding Principles to Support Medical Device Health Equity</sub>\n\n<sub>¹⁰ IMDRF/SaMD WG/N41 FINAL:2017 Software as a Medical Device (SaMD): Clinical Evaluation</sub>\n\npotential for overreliance, level of device autonomy, and user error, for normal use and reasonably foreseeable misuse.'
b = 'user understanding of the model outputs and limitations, potential for overreliance, level of device autonomy, and user error, for normal use and reasonably foreseeable misuse.\n\n<sub>⁹ IMDRF/MC/N79 DRAFT: 2023 Guiding Principles to Support Medical Device Health Equity</sub>\n\n<sub>¹⁰ IMDRF/SaMD WG/N41 FINAL:2017 Software as a Medical Device (SaMD): Clinical Evaluation</sub>'
assert t.count(a) == 1; t = t.replace(a, b)
# capa: data no rodapé da página 1, logo depois do grupo autor
open(sys.argv[2], 'w', encoding='utf-8').write(t)
