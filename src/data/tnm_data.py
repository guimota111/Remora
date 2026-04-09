"""
TNM staging data — AJCC Cancer Staging Manual, 8ª Edição (2017).

Estrutura por tipo tumoral:
  nome      : nome de exibição
  edicao    : edição do manual
  nota      : informações especiais
  T / N / M : dict {código: descrição}
  estadios  : list de {estadio, descricao, nota?}
"""

TNM_DATA = {
    # ──────────────────────────────────────────────────────────────────
    "colon_reto": {
        "nome": "Cólon e Reto",
        "edicao": "AJCC 8ª Ed. — Caps. 17/20 (2017)",
        "nota": (
            "Para cólon: linfonodos regionais incluem pericólicos, "
            "mesentéricos, ileocólicos, cólicos direito/médio/esquerdo, "
            "mesentérico inferior e retal superior.\n"
            "Mínimo recomendado: 12 linfonodos examinados."
        ),
        "T": {
            "Tx": "Tumor primário não pode ser avaliado.",
            "T0": "Sem evidência de tumor primário.",
            "Tis": (
                "Carcinoma in situ: células neoplásicas intraepiteliais ou "
                "invasão da lâmina própria sem penetrar a muscular da mucosa."
            ),
            "T1": "Tumor invade a submucosa (penetra a muscular da mucosa).",
            "T2": "Tumor invade a muscular própria.",
            "T3": (
                "Tumor invade através da muscular própria até os tecidos "
                "pericolorretais (subserosa ou gordura periretal não peritonizada)."
            ),
            "T4a": (
                "Tumor penetra na superfície do peritônio visceral "
                "(inclui perfuração macroscópica e invasão contínua)."
            ),
            "T4b": "Tumor invade diretamente ou adere a outros órgãos ou estruturas.",
        },
        "N": {
            "Nx": "Linfonodos regionais não podem ser avaliados.",
            "N0": "Sem metástase em linfonodos regionais.",
            "N1": (
                "1–3 linfonodos regionais positivos (depósito > 0,2 mm), "
                "ou qualquer número de depósitos tumorais com todos os linfonodos negativos."
            ),
            "N1a": "1 linfonodo regional positivo.",
            "N1b": "2–3 linfonodos regionais positivos.",
            "N1c": (
                "Depósito(s) tumoral(ais) na subserosa, mesentério ou tecidos "
                "pericólicos/periretais não peritonizados — sem linfonodos positivos."
            ),
            "N2": "≥ 4 linfonodos regionais positivos.",
            "N2a": "4–6 linfonodos regionais positivos.",
            "N2b": "≥ 7 linfonodos regionais positivos.",
        },
        "M": {
            "M0": "Sem metástase a distância (categoria não atribuída pelo patologista).",
            "M1": "Metástase a distância.",
            "M1a": (
                "Metástase confinada a um órgão ou sítio sem envolvimento peritoneal "
                "(fígado, pulmão, ovário, linfonodo não regional)."
            ),
            "M1b": "Metástase em dois ou mais órgãos/sítios sem envolvimento peritoneal.",
            "M1c": "Metástase na superfície peritoneal, com ou sem outros sítios.",
        },
        "estadios": [
            {"estadio": "0",    "descricao": "Tis  N0  M0"},
            {"estadio": "I",    "descricao": "T1–T2  N0  M0"},
            {"estadio": "IIA",  "descricao": "T3  N0  M0"},
            {"estadio": "IIB",  "descricao": "T4a  N0  M0"},
            {"estadio": "IIC",  "descricao": "T4b  N0  M0"},
            {"estadio": "IIIA", "descricao": "T1–T2  N1/N1c  M0  |  T1  N2a  M0"},
            {"estadio": "IIIB", "descricao": "T3–T4a  N1/N1c  M0  |  T2–T3  N2a  M0  |  T1–T2  N2b  M0"},
            {"estadio": "IIIC", "descricao": "T4a  N2a  M0  |  T3–T4a  N2b  M0  |  T4b  N1–N2  M0"},
            {"estadio": "IVA",  "descricao": "Qualquer T  Qualquer N  M1a"},
            {"estadio": "IVB",  "descricao": "Qualquer T  Qualquer N  M1b"},
            {"estadio": "IVC",  "descricao": "Qualquer T  Qualquer N  M1c"},
        ],
    },

    # ──────────────────────────────────────────────────────────────────
    "prostata": {
        "nome": "Próstata",
        "edicao": "AJCC 8ª Ed. — Cap. 58 (2017)",
        "nota": (
            "O estadiamento patológico (pT) usa prefixo 'p'. "
            "Não existe pT1. Grau histológico integra o estadiamento "
            "junto com PSA (tabela de grupos de grau de Gleason/ISUP)."
        ),
        "T": {
            "T1":   "Tumor clinicamente inaparente — não palpável nem visível à imagem.",
            "T1a":  "Achado histológico incidental em ≤ 5% do tecido ressecado.",
            "T1b":  "Achado histológico incidental em > 5% do tecido ressecado.",
            "T1c":  "Tumor identificado por biópsia de agulha (ex.: por PSA elevado).",
            "T2":   "Tumor palpável, confinado à próstata.",
            "T2a":  "Tumor envolve ≤ 1/2 de um lobo.",
            "T2b":  "Tumor envolve > 1/2 de um lobo, mas não ambos.",
            "T2c":  "Tumor envolve ambos os lobos.",
            "T3":   "Tumor estende além da cápsula prostática.",
            "T3a":  "Extensão extracapsular (uni ou bilateral), incluindo invasão microscópica do colo vesical.",
            "T3b":  "Tumor invade vesícula(s) seminal(ais).",
            "T4":   "Tumor fixo ou invade estruturas adjacentes além das vesículas seminais: reto, músculos elevadores, parede pélvica.",
            "pT2":  "Patológico — tumor órgão-confinado.",
            "pT3":  "Patológico — extensão extraprostática.",
            "pT3a": "Patológico — extensão extracapsular ou invasão microscópica do colo vesical.",
            "pT3b": "Patológico — invasão de vesícula(s) seminal(ais).",
            "pT4":  "Patológico — invasão de reto, músculo elevador e/ou parede pélvica.",
        },
        "N": {
            "Nx": "Linfonodos regionais não podem ser avaliados.",
            "N0": "Sem metástase em linfonodos regionais.",
            "N1": "Metástase em linfonodo(s) regional(ais).",
        },
        "M": {
            "M0":  "Sem metástase a distância.",
            "M1":  "Metástase a distância.",
            "M1a": "Linfonodo(s) não regional(ais).",
            "M1b": "Osso(s).",
            "M1c": "Outro(s) sítio(s), com ou sem envolvimento ósseo.",
        },
        "estadios": [
            {"estadio": "I",    "descricao": "T1–T2a  N0  M0  PSA<10  Grupo de Grau 1"},
            {"estadio": "IIA",  "descricao": "T1–T2a  N0  M0  PSA<20  Grupo de Grau 1–2"},
            {"estadio": "IIB",  "descricao": "T1–T2  N0  M0  PSA<20  Grupo de Grau 3"},
            {"estadio": "IIC",  "descricao": "T1–T2  N0  M0  Qualquer PSA  Grupo de Grau 4–5"},
            {"estadio": "IIIA", "descricao": "T1–T2  N0  M0  PSA≥20  Grupo de Grau 1–4"},
            {"estadio": "IIIB", "descricao": "T3–T4  N0  M0  Qualquer PSA  Grupo de Grau 1–4"},
            {"estadio": "IIIC", "descricao": "Qualquer T  N0  M0  Qualquer PSA  Grupo de Grau 5"},
            {"estadio": "IVA",  "descricao": "Qualquer T  N1  M0"},
            {"estadio": "IVB",  "descricao": "Qualquer T  Qualquer N  M1"},
        ],
    },

    # ──────────────────────────────────────────────────────────────────
    "mama": {
        "nome": "Mama",
        "edicao": "AJCC 8ª Ed. — Cap. 48 (2017)",
        "nota": (
            "O estadiamento clínico-patológico integra biologia tumoral "
            "(RE, RP, HER2, Ki-67, grau). Estadiamento anatômico "
            "permanece obrigatório; o prognostic stage group é opcional "
            "mas recomendado em países com acesso a biomarcadores."
        ),
        "T": {
            "Tx":      "Tumor primário não pode ser avaliado.",
            "T0":      "Sem evidência de tumor primário.",
            "Tis":     "Carcinoma in situ.",
            "Tis(DCIS)": "Carcinoma ductal in situ.",
            "Tis(Paget)": "Doença de Paget do mamilo SEM carcinoma invasivo associado.",
            "T1":      "Tumor ≤ 20 mm na maior dimensão.",
            "T1mi":    "Microinvasão: foco(s) ≤ 1 mm.",
            "T1a":     "Tumor > 1 mm e ≤ 5 mm.",
            "T1b":     "Tumor > 5 mm e ≤ 10 mm.",
            "T1c":     "Tumor > 10 mm e ≤ 20 mm.",
            "T2":      "Tumor > 20 mm e ≤ 50 mm.",
            "T3":      "Tumor > 50 mm.",
            "T4":      "Tumor de qualquer tamanho com extensão direta à parede torácica e/ou pele.",
            "T4a":     "Extensão à parede torácica (não inclui apenas invasão muscular).",
            "T4b":     "Ulceração e/ou nódulos satélites ipsilaterais e/ou edema de pele (peau d'orange).",
            "T4c":     "T4a + T4b.",
            "T4d":     "Carcinoma inflamatório.",
        },
        "N": {
            "pN0":     "Sem metástase em linfonodos regionais.",
            "pN0(i+)": "Apenas CTCs isoladas em linfonodo(s) regional(ais) (≤ 0,2 mm).",
            "pN1mi":   "Micrometástases (> 0,2 mm e/ou > 200 células, mas ≤ 2,0 mm).",
            "pN1a":    "Metástase em 1–3 linfonodos axilares, ao menos 1 > 2 mm.",
            "pN1b":    "Metástase em linfonodos sentinela mamários internos ipsilaterais (excluindo CTCs).",
            "pN1c":    "pN1a + pN1b.",
            "pN2a":    "Metástase em 4–9 linfonodos axilares (ao menos 1 > 2 mm).",
            "pN2b":    "Metástase em linfonodos mamários internos clinicamente detectados (sem axila).",
            "pN3a":    "Metástase em ≥ 10 linfonodos axilares ou infraclaviculares (nível III).",
            "pN3b":    "pN1a ou pN2a + pN2b; ou pN2a + pN1b.",
            "pN3c":    "Metástase em linfonodo(s) supraclavicular(ares) ipsilateral(ais).",
        },
        "M": {
            "M0":       "Sem metástase a distância.",
            "cM0(i+)":  "Sem evidência clínica ou radiológica de metástase a distância; células tumorais ≤ 0,2 mm em sangue, medula ou outro linfonodo não regional.",
            "M1":       "Metástase a distância detectável clinicamente.",
        },
        "estadios": [
            {"estadio": "0",    "descricao": "Tis  N0  M0"},
            {"estadio": "IA",   "descricao": "T1  N0  M0"},
            {"estadio": "IB",   "descricao": "T0–T1  pN1mi  M0"},
            {"estadio": "IIA",  "descricao": "T0–T1  pN1  M0  |  T2  N0  M0"},
            {"estadio": "IIB",  "descricao": "T2  pN1  M0  |  T3  N0  M0"},
            {"estadio": "IIIA", "descricao": "T0–T2  pN2  M0  |  T3  pN1–pN2  M0"},
            {"estadio": "IIIB", "descricao": "T4  N0–pN2  M0"},
            {"estadio": "IIIC", "descricao": "Qualquer T  pN3  M0"},
            {"estadio": "IV",   "descricao": "Qualquer T  Qualquer N  M1"},
        ],
    },

    # ──────────────────────────────────────────────────────────────────
    "pulmao": {
        "nome": "Pulmão (NSCLC / SCLC)",
        "edicao": "AJCC 8ª Ed. — Cap. 36 (2017)",
        "nota": (
            "Aplica-se a carcinomas de células não pequenas (NSCLC) e "
            "carcinoma de células pequenas (SCLC). "
            "Tumores carcinoides pulmonares usam classificação separada."
        ),
        "T": {
            "Tx":   "Tumor primário não pode ser avaliado; ou tumor comprovado por citologia de escarro/lavado sem visualização radiológica/broncoscópica.",
            "T0":   "Sem evidência de tumor primário.",
            "Tis":  "Carcinoma in situ (adeno ou escamoso).",
            "T1":   "Tumor ≤ 3 cm, rodeado por pulmão/pleura visceral, sem invasão brônquica acima do lobar.",
            "T1mi": "Adenocarcinoma minimamente invasivo: ≤ 3 cm, componente invasivo ≤ 5 mm.",
            "T1a":  "Tumor ≤ 1 cm.",
            "T1b":  "Tumor > 1 cm e ≤ 2 cm.",
            "T1c":  "Tumor > 2 cm e ≤ 3 cm.",
            "T2":   "Tumor > 3 cm e ≤ 5 cm; ou envolve brônquio principal (sem carina); ou invade pleura visceral; ou associado a atelectasia.",
            "T2a":  "Tumor > 3 cm e ≤ 4 cm.",
            "T2b":  "Tumor > 4 cm e ≤ 5 cm.",
            "T3":   "Tumor > 5 cm e ≤ 7 cm; ou invade parede torácica, pericárdio parietal, nervo frênico; ou nódulo tumoral no mesmo lobo.",
            "T4":   "Tumor > 7 cm; ou invade diafragma, mediastino, coração, grandes vasos, traquéia, nervo laríngeo recorrente, esôfago, carina, vértebras; ou nódulo em lobo ipsilateral diferente.",
        },
        "N": {
            "Nx": "Linfonodos regionais não podem ser avaliados.",
            "N0": "Sem metástase em linfonodos regionais.",
            "N1": "Metástase em linfonodos peribrônquicos ipsilaterais e/ou hilares ipsilaterais e intrapulmonares.",
            "N2": "Metástase em linfonodos mediastinais ipsilaterais e/ou subcarinais.",
            "N3": "Metástase em linfonodos mediastinais ou hilares contralaterais, ou escaleno/supraclavicular.",
        },
        "M": {
            "M0":  "Sem metástase a distância.",
            "M1":  "Metástase a distância.",
            "M1a": "Nódulo(s) tumoral(ais) no lobo pulmonar contralateral; nódulos pleurais ou pericárdicos; derrame pleural/pericárdico maligno.",
            "M1b": "Metástase a distância única, em um sítio extrapulmonar.",
            "M1c": "Metástase a distância múltipla (um ou mais órgãos).",
        },
        "estadios": [
            {"estadio": "0",    "descricao": "Tis  N0  M0"},
            {"estadio": "IA1",  "descricao": "T1mi ou T1a  N0  M0"},
            {"estadio": "IA2",  "descricao": "T1b  N0  M0"},
            {"estadio": "IA3",  "descricao": "T1c  N0  M0"},
            {"estadio": "IB",   "descricao": "T2a  N0  M0"},
            {"estadio": "IIA",  "descricao": "T2b  N0  M0"},
            {"estadio": "IIB",  "descricao": "T1–T2  N1  M0  |  T3  N0  M0"},
            {"estadio": "IIIA", "descricao": "T1–T2  N2  M0  |  T3  N1  M0  |  T4  N0–N1  M0"},
            {"estadio": "IIIB", "descricao": "T1–T2  N3  M0  |  T3–T4  N2  M0"},
            {"estadio": "IIIC", "descricao": "T3–T4  N3  M0"},
            {"estadio": "IVA",  "descricao": "Qualquer T  Qualquer N  M1a–M1b"},
            {"estadio": "IVB",  "descricao": "Qualquer T  Qualquer N  M1c"},
        ],
    },

    # ──────────────────────────────────────────────────────────────────
    "tireoide": {
        "nome": "Tireoide (Diferenciado / Medular / Anaplásico)",
        "edicao": "AJCC 8ª Ed. — Cap. 73 (2017)",
        "nota": (
            "Carcinomas diferenciados (papilífero / folicular): "
            "estadiamento depende da IDADE (< 55 anos vs ≥ 55 anos). "
            "Carcinoma medular: estadiamento próprio (ver tabela). "
            "Carcinoma anaplásico: sempre Estádio IVA–IVC."
        ),
        "T": {
            "Tx":  "Tumor primário não pode ser avaliado.",
            "T0":  "Sem evidência de tumor primário.",
            "T1":  "Tumor ≤ 2 cm, limitado à tireoide.",
            "T1a": "Tumor ≤ 1 cm.",
            "T1b": "Tumor > 1 cm e ≤ 2 cm.",
            "T2":  "Tumor > 2 cm e ≤ 4 cm, limitado à tireoide.",
            "T3":  "Tumor > 4 cm limitado à tireoide, ou extensão grosseira a músculos pré-tireóideos.",
            "T3a": "Tumor > 4 cm limitado à tireoide.",
            "T3b": "Extensão grosseira a músculos pré-tireóideos (esternohioideo, esternotireoideo, tireo-hioideo, omohioideo).",
            "T4":  "Extensão grosseira além da cápsula tireoidiana.",
            "T4a": "Extensão a tecidos subcutâneos, laringe, traquéia, esôfago ou nervo laríngeo recorrente.",
            "T4b": "Invasão de fáscia pré-vertebral ou artéria carótida ou vasos mediastinais.",
        },
        "N": {
            "Nx":  "Linfonodos regionais não podem ser avaliados.",
            "N0":  "Sem metástase em linfonodos regionais.",
            "N0a": "Um ou mais linfonodos confirmados benignos.",
            "N0b": "Sem evidência radiológica ou clínica de metástase em linfonodo regional.",
            "N1":  "Metástase em linfonodos regionais.",
            "N1a": "Metástase em linfonodos do nível VI ou VII (pré-traqueal, paratraqueal, pré-laríngeo/Delphiano, mediastino superior).",
            "N1b": "Metástase em linfonodos cervicais unilaterais, bilaterais ou contralaterais (níveis I–V) ou retrofaríngeos.",
        },
        "M": {
            "M0": "Sem metástase a distância.",
            "M1": "Metástase a distância.",
        },
        "estadios": [
            {"estadio": "I (< 55 a)",   "descricao": "Qualquer T  Qualquer N  M0"},
            {"estadio": "II (< 55 a)",  "descricao": "Qualquer T  Qualquer N  M1"},
            {"estadio": "I (≥ 55 a)",   "descricao": "T1–T2  N0/Nx  M0"},
            {"estadio": "II (≥ 55 a)",  "descricao": "T1–T2  N1  M0  |  T3a–T3b  Qualquer N  M0"},
            {"estadio": "III (≥ 55 a)", "descricao": "T4a  Qualquer N  M0"},
            {"estadio": "IVA (≥ 55 a)", "descricao": "T4b  Qualquer N  M0"},
            {"estadio": "IVB (≥ 55 a)", "descricao": "Qualquer T  Qualquer N  M1"},
            {"estadio": "IVA (Anap.)",  "descricao": "T1–T3a  N0/Nx  M0  (anaplásico, ressecável)"},
            {"estadio": "IVB (Anap.)",  "descricao": "T1–T3a  N1  M0  |  T3b–T4 Qualquer N  M0"},
            {"estadio": "IVC (Anap.)",  "descricao": "Qualquer T  Qualquer N  M1"},
        ],
    },
}

# Helper: list of (key, display_name) for dropdown population
CANCER_OPTIONS = [
    (key, data["nome"]) for key, data in TNM_DATA.items()
]
