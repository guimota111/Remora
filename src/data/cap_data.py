"""
Templates de laudos estruturados baseados nos protocolos do
College of American Pathologists (CAP) — versões 2023/2024.

Cada template é um texto que pode ser inserido diretamente no Motion via AHK.
"""

CAP_TEMPLATES = {
    # ──────────────────────────────────────────────────────────────────
    "colon_adenocarcinoma": {
        "nome": "Adenocarcinoma de Cólon e Reto",
        "versao": "CAP Protocol 2024 — v4.3.0.1",
        "categoria": "Gastrointestinal",
        "template": """\
ESPÉCIME: ___
PROCEDIMENTO CIRÚRGICO: ___

LOCALIZAÇÃO DO TUMOR: ___
TAMANHO DO TUMOR: ___ x ___ x ___ cm
CONFIGURAÇÃO MACROSCÓPICA: ___

TIPO HISTOLÓGICO: Adenocarcinoma
GRAU HISTOLÓGICO: ___ (G1 bem diferenciado / G2 moderadamente diferenciado / G3 pouco diferenciado)

EXTENSÃO MICROSCÓPICA DO TUMOR (pT): ___
  [ ] Tis — Carcinoma in situ
  [ ] T1  — Invasão de submucosa
  [ ] T2  — Invasão de muscular própria
  [ ] T3  — Invasão de tecidos pericolorretais
  [ ] T4a — Penetração na superfície peritoneal
  [ ] T4b — Invasão de órgãos adjacentes

MARGENS CIRÚRGICAS:
  Proximal:  [ ] Livre (___mm) / [ ] Comprometida
  Distal:    [ ] Livre (___mm) / [ ] Comprometida
  Radial/Mesocólica: [ ] Livre (___mm) / [ ] Comprometida (<1 mm = margem positiva)

INVASÃO ANGIOLINFÁTICA: [ ] Presente / [ ] Ausente / [ ] Indeterminado
INVASÃO PERINEURAL:     [ ] Presente / [ ] Ausente / [ ] Indeterminado
DEPOSIÇÃO TUMORAL:      [ ] Presente / [ ] Ausente

LINFONODOS REGIONAIS (pN):
  Número de linfonodos examinados: ___
  Número de linfonodos positivos: ___
  pN: ___
  Maior depósito metastático: ___ mm

ESTADIAMENTO PATOLÓGICO (AJCC 8ª ed.):
  pT___ pN___ (c/p)M___  — Estádio ___

ACHADOS ADICIONAIS:
  Pólipos: [ ] Sim (___ tipo ___) / [ ] Não
  Mucosa adjacente: ___
  Resposta ao tratamento neoadjuvante (se aplicável): TRG ___ (Mandard / AJCC)
""",
    },

    # ──────────────────────────────────────────────────────────────────
    "prostata_prostatectomia": {
        "nome": "Carcinoma de Próstata — Prostatectomia Radical",
        "versao": "CAP Protocol 2024 — v4.3.0.0",
        "categoria": "Genitourinário",
        "template": """\
ESPÉCIME: Próstata radical (com / sem vesículas seminais)
PROCEDIMENTO: [ ] Laparoscópico / [ ] Robótico / [ ] Aberto

PESO DA PRÓSTATA: ___ g
DIMENSÕES: ___ x ___ x ___ cm

TIPO HISTOLÓGICO: Adenocarcinoma acinar usual
GRUPO DE GRAU (ISUP/Gleason):
  Escore de Gleason primário: ___
  Escore de Gleason secundário: ___
  Escore de Gleason total: ___ (__ + __)
  ISUP Grupo de Grau: ___
  Padrão terciário (se presente): ___

EXTENSÃO TUMORAL:
  Lado afetado: [ ] Direito / [ ] Esquerdo / [ ] Bilateral
  % do tecido tumoral: ___ %
  Localização (zonas): ___

EXTENSÃO MICROSCÓPICA DO TUMOR (pT):
  [ ] pT2  — Órgão-confinado
  [ ] pT3a — Extensão extracapsular (EEC), uni/bilateral
  [ ] pT3b — Invasão de vesícula(s) seminal(ais)
  [ ] pT4  — Invasão de reto/bexiga/levador/parede pélvica

MARGENS CIRÚRGICAS:
  [ ] Negativas
  [ ] Positivas: localização ___ / extensão ___ mm / Gleason no local ___

INVASÃO DE VESÍCULAS SEMINAIS (pT3b): [ ] Sim / [ ] Não
INVASÃO PERINEURAL: [ ] Presente / [ ] Ausente
INVASÃO ANGIOLINFÁTICA: [ ] Presente / [ ] Ausente

LINFONODOS (pN):
  Número examinado: ___
  Número positivo: ___
  pN: ___

ESTADIAMENTO PATOLÓGICO (AJCC 8ª ed.):
  pT___ pN___ M___  — Grupo de Prognóstico ___
""",
    },

    # ──────────────────────────────────────────────────────────────────
    "mama_carcinoma_invasivo": {
        "nome": "Carcinoma Invasivo de Mama",
        "versao": "CAP Protocol 2024 — v4.3.0.1",
        "categoria": "Mama",
        "template": """\
ESPÉCIME: ___ (quadrantectomia / mastectomia / outra)
PROCEDIMENTO: ___
LATERALIDADE: [ ] Direita / [ ] Esquerda

TUMOR:
  Localização: ___ (quadrante ___)
  Tamanho (maior foco invasivo): ___ mm (pT___)
  Tamanho total com DCIS: ___ mm

TIPO HISTOLÓGICO:
  [ ] Carcinoma ductal infiltrante, SAI (NST)
  [ ] Carcinoma lobular infiltrante
  [ ] Carcinoma mucinoso
  [ ] Carcinoma tubular
  [ ] Carcinoma medular-like
  [ ] Outro: ___

GRAU HISTOLÓGICO (Nottingham/SBR):
  Formação tubular: ___ (1-3)
  Pleomorfismo nuclear: ___ (1-3)
  Contagem mitótica: ___ mit/mm² → escore ___
  Grau total: ___ (I / II / III)

CARCINOMA IN SITU ASSOCIADO (DCIS/LCIS):
  [ ] Presente: tipo ___ / grau ___ / extensão ___
  [ ] Ausente

MARGENS:
  Mais próxima: ___ mm (___ margem)
  Outras margens: ___

INVASÃO ANGIOLINFÁTICA: [ ] Presente / [ ] Ausente
INVASÃO PERINEURAL: [ ] Presente / [ ] Ausente

LINFONODOS (pN):
  Sentinela: ___/____ positivos
  Axilares totais: ___/____ positivos
  Maior metástase: ___ mm
  Extensão extranodal: [ ] Sim / [ ] Não
  pN: ___

RECEPTORES E MARCADORES:
  RE: ___ % (Allred: ___)
  RP: ___ % (Allred: ___)
  HER2 (IHQ): ___ (0 / 1+ / 2+ / 3+)
  HER2 (ISH): [ ] Não amplificado / [ ] Amplificado / [ ] Não realizado
  Ki-67: ___ %

ESTADIAMENTO PATOLÓGICO ANATÔMICO (AJCC 8ª ed.):
  pT___ pN___ (c/p)M___  — Estádio ___

ESTADIAMENTO PROGNÓSTICO (se disponível):
  Grupo Prognóstico: ___
""",
    },

    # ──────────────────────────────────────────────────────────────────
    "pulmao_carcinoma": {
        "nome": "Carcinoma de Pulmão — Ressecção",
        "versao": "CAP Protocol 2024 — v4.3.0.1",
        "categoria": "Pulmonar",
        "template": """\
ESPÉCIME: ___ (bilobectomia / lobectomia / pneumonectomia / ressecção em cunha)
LOCALIZAÇÃO: Lobo ___ — pulmão ___

TUMOR:
  Tamanho total: ___ x ___ x ___ cm (pT com base no componente invasivo)
  Componente invasivo (se adenocarcinoma): ___ mm
  Localização: [ ] Central / [ ] Periférica / [ ] Endobrônquica

TIPO HISTOLÓGICO:
  [ ] Adenocarcinoma — padrão predominante: ___
      (Lepídico / Acinar / Papilar / Micropapilar / Sólido / Invasivo mucinoso)
  [ ] Carcinoma de células escamosas
  [ ] Carcinoma de células pequenas
  [ ] Carcinoma de grandes células
  [ ] Carcinoma adenoescamoso
  [ ] Outro: ___

GRAU (IASLC 2020 — Adenocarcinoma):
  [ ] Grau 1 — Lepídico predominante (sem padrão alto grau)
  [ ] Grau 2 — Acinar ou papilar predominante
  [ ] Grau 3 — Micropapilar/sólido predominante ou alto grau

EXTENSÃO TUMORAL (pT):
  [ ] T1mi  [ ] T1a  [ ] T1b  [ ] T1c  [ ] T2a  [ ] T2b  [ ] T3  [ ] T4

MARGENS:
  Brônquica: ___ mm / [ ] Livre / [ ] Comprometida
  Vascular: ___
  Parênquima: ___

INVASÃO ANGIOLINFÁTICA: [ ] Presente / [ ] Ausente
INVASÃO PERINEURAL: [ ] Presente / [ ] Ausente
INVASÃO PLEURAL VISCERAL (PL): [ ] PL0 / [ ] PL1 / [ ] PL2 / [ ] PL3

LINFONODOS (pN):
  N1 (peribrônquico/hilar): ___/___ positivos — estações: ___
  N2 (mediastinal): ___/___ positivos — estações: ___
  pN: ___

ESTADIAMENTO (AJCC 8ª ed.):
  pT___ pN___ (c/p)M___  — Estádio ___

ACHADOS ADICIONAIS:
  Nódulos satélites: [ ] Sim / [ ] Não
  Cicatriz/fibrose subpleural: [ ] Sim / [ ] Não
  Parênquima adjacente: ___
""",
    },

    # ──────────────────────────────────────────────────────────────────
    "biopsia_generica": {
        "nome": "Biópsia — Modelo Genérico",
        "versao": "Template Remora v0.1",
        "categoria": "Geral",
        "template": """\
MATERIAL: ___
PROCEDIMENTO: ___
LOCALIZAÇÃO: ___

MACROSCOPIA:
  Fragmentos: ___ / Cor: ___ / Consistência: ___
  Dimensões: ___ x ___ x ___ cm (maior fragmento)

MICROSCOPIA:
  ___

DIAGNÓSTICO:
  ___

NOTA:
  ___
""",
    },
}

# Helper
TEMPLATE_OPTIONS = [
    (key, data["nome"], data["categoria"])
    for key, data in CAP_TEMPLATES.items()
]
