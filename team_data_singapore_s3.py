"""
Team data for PGL Major Singapore 2026 - Stage 3
Last updated: December 1, 2026
Stage 3 Format: 16-team Swiss System, all BO3, top 8 advance to the playoffs (Dec 2 - 6, 2026)

Sources:
- Seeding: seeds 1-8 are the invited teams in Valve Global Standings order
  (official ValveSoftware/counter-strike_regional_standings file of 2026-11-02);
  seeds 9-16 are the Stage 2 qualifiers by final Stage 2 placing (record,
  Buchholz, initial seed). Together they reproduce all eight official Round 1
  pairings (1v9 ... 8v16) published by HLTV.
- vgs_rank / vgs_points: same VGS snapshot (2026-11-02). Major results are not
  in it; they enter through form/momentum below.
- Form / notes: Stage 2 match results (Wikipedia/HLTV, Hotspawn), ESL Pro League
  S24, PGL Masters Bucharest, IEM Beijing and BLAST Rivals results (Keengamer,
  Pley, Dofrag, Field Level Media), roster reports (HLTV, Strafe, esport.vision).
- r1_market: Round 1 series prices in cents (Dec 1): Polymarket, averaged with
  the BetBoom bookmaker line where one was quoted. Aurora/THE ONE and
  Legacy/NAVI had almost no Polymarket volume.
- adv_market: chance (%) of reaching the playoffs implied by bookmaker odds, as
  published by cs2pickems.com on Dec 1 (bookmaker-odds simulation, all 16 teams).
  market_strength is generated from r1_market + adv_market by
  calibrate_market_singapore_s3.py - do not hand-edit.

Scoring guidelines used for the qualitative fields:
- form_score (0-10) weighs results against top-30 opposition, NOT raw win/loss.
- volatility: how swingy the team is map-to-map ("low" .. "very high"). It is
  applied symmetrically (shrinks any matchup towards 50/50).

Names: BB Team (BetBoom) and THE ONE (1win) compete under alternate names
because of Singapore's gambling-sponsor rules.
"""

TEAMS_DATA_SINGAPORE_S3 = {
    # ------------------------------------------------------------ invited (1-8)
    "MOUZ": {
        "vgs_seed": 1, "vgs_rank": 1, "vgs_points": 1960,
        "s2_record": None, "r1_market": 64, "adv_market": 76, "market_strength": 68.74,
        "momentum": "very good",
        "form_score": 8.5,
        "volatility": "low",
        "consistency": 8.5,
        "notes": "Nº 1 do VGS. Campeões da IEM Beijing (8/nov) sem perder mapa, com 3-0 na The MongolZ na final e xertioN de MVP. Vice da ESL Pro League (0-3 para a Vitality), 3º em Bucharest e semifinal da BLAST Rivals (0-2 para a Spirit). Já bateram a FUT por 2-1 em Hong Kong."
    },
    "Vitality": {
        "vgs_seed": 2, "vgs_rank": 2, "vgs_points": 1922,
        "s2_record": None, "r1_market": 77, "adv_market": 90, "market_strength": 76.0,
        "momentum": "good",
        "form_score": 8.0,
        "volatility": "medium",
        "consistency": 8.0,
        "notes": "Campeões da ESL Pro League em outubro (3-0 na MOUZ). Depois caíram de nível: 4º em Bucharest jogando com jL e fora nas quartas da BLAST Rivals (0-2 para a MOUZ). apEX voltou ao time para o Major. Favoritos do mercado ao título (30% no Polymarket)."
    },
    "FURIA": {
        "vgs_seed": 3, "vgs_rank": 3, "vgs_points": 1912,
        "s2_record": None, "r1_market": 75, "adv_market": 74, "market_strength": 67.0,
        "momentum": "excellent",
        "form_score": 9.0,
        "volatility": "medium",
        "consistency": 8.0,
        "notes": "Melhor fase do campo: campeões do PGL Masters Bucharest (3-2 na Nemiga) e da BLAST Rivals de Hong Kong (3-0 na Spirit, KSCERATO de MVP). Único tropeço recente foi a queda nas quartas da IEM Beijing para a BetBoom (1-2)."
    },
    "Aurora": {
        "vgs_seed": 4, "vgs_rank": 4, "vgs_points": 1860,
        "s2_record": None, "r1_market": 66, "adv_market": 60, "market_strength": 61.51,
        "momentum": "moderate",
        "form_score": 6.5,
        "volatility": "medium",
        "consistency": 6.5,
        "notes": "3º na ESL Pro League em outubro, mas em queda desde então: quartas em Bucharest (0-2 para a MOUZ) e eliminados na fase de grupos da IEM Beijing (1-2). Não jogaram a BLAST Rivals. Estreia contra a THE ONE."
    },
    "Spirit": {
        "vgs_seed": 5, "vgs_rank": 5, "vgs_points": 1842,
        "s2_record": None, "r1_market": 79, "adv_market": 87, "market_strength": 72.06,
        "momentum": "good",
        "form_score": 7.5,
        "volatility": "medium",
        "consistency": 7.0,
        "notes": "Outono irregular para o time do donk: 4º na ESL Pro League, eliminados no Swiss de Bucharest (2-3), depois vice da BLAST Rivals (2-0 na MOUZ na semi, 0-3 para a FURIA na final). Maior favorito da rodada 1, contra a Astralis."
    },
    "BB Team": {
        "vgs_seed": 6, "vgs_rank": 6, "vgs_points": 1786,
        "s2_record": None, "r1_market": 56, "adv_market": 38, "market_strength": 56.25,
        "momentum": "good",
        "form_score": 7.0,
        "volatility": "medium",
        "consistency": 6.5,
        "notes": "BetBoom, com nome trocado pelas regras de Singapura. 3-0 no Swiss de Bucharest (caíram nas quartas para a FURIA) e 4º na IEM Beijing, eliminando a FURIA por 2-1. Não jogam desde 8/nov. Estreia mais equilibrada do stage, contra a Nemiga."
    },
    "Falcons": {
        "vgs_seed": 7, "vgs_rank": 7, "vgs_points": 1764,
        "s2_record": None, "r1_market": 69, "adv_market": 73, "market_strength": 66.12,
        "momentum": "moderate",
        "form_score": 6.5,
        "volatility": "high",
        "consistency": 6.0,
        "notes": "Elenco estrelado (NiKo, m0NESY) sem título no outono: quartas na ESL Pro League, 7º-8º em Beijing e semifinal da BLAST Rivals (0-2 para a FURIA). Clima instável: relatos de que karrigan sai do time depois do Major. Perderam para a 100 Thieves em julho."
    },
    "Legacy": {
        "vgs_seed": 8, "vgs_rank": 9, "vgs_points": 1662,
        "s2_record": None, "r1_market": 29, "adv_market": 40, "market_strength": 55.48,
        "momentum": "poor",
        "form_score": 4.0,
        "volatility": "high",
        "consistency": 4.5,
        "notes": "Pior fase entre os convidados: 12º-14º na ESL Pro League e em Bucharest (1-3), eliminados nos grupos em Beijing e 0-2 na BLAST Rivals. Jogam com ksloks no lugar do n1ssim. O mercado dá a NAVI como favorita na estreia."
    },
    # ------------------------------------------- Stage 2 qualifiers (9-16)
    "FUT": {
        "vgs_seed": 9, "vgs_rank": 8, "vgs_points": 1721,
        "s2_record": "3-0", "r1_market": 36, "adv_market": 48, "market_strength": 61.24,
        "momentum": "very good",
        "form_score": 7.5,
        "volatility": "medium",
        "consistency": 7.0,
        "notes": "3-0 no Stage 2 sem perder mapa (FlyQuest, 100 Thieves e 2-0 na Astralis), com SunPayus e dem0n em alta. Em Bucharest fizeram 3-0 no Swiss, batendo a Vitality. Pegam a MOUZ na estreia, que os venceu por 2-1 em Hong Kong (sem o Krabeni)."
    },
    "G2": {
        "vgs_seed": 10, "vgs_rank": 11, "vgs_points": 1616,
        "s2_record": "3-0", "r1_market": 23, "adv_market": 44, "market_strength": 59.91,
        "momentum": "very good",
        "form_score": 7.0,
        "volatility": "medium",
        "consistency": 5.5,
        "notes": "3-0 no Stage 2 sem perder mapa (Liquid, NIP e 2-0 na THE ONE), com NertZ no melhor rating do stage. Antes disso o outono foi ruim: 0-3 em Bucharest e eliminados nos grupos em Beijing. Estreia dura contra a Vitality."
    },
    "Ninjas in Pyjamas": {
        "vgs_seed": 11, "vgs_rank": 15, "vgs_points": 1564,
        "s2_record": "3-1", "r1_market": 25, "adv_market": 22, "market_strength": 52.35,
        "momentum": "very good",
        "form_score": 7.5,
        "volatility": "medium",
        "consistency": 7.0,
        "notes": "Seis vitórias em sete jogos no Major: 3-0 no Stage 1 e 3-1 no Stage 2, fechando com 2-1 de virada sobre a NAVI. Só perderam para a G2 (10-13). Krimbo de IGL com stavn e sjuush. Estreia contra a FURIA, o time em melhor fase."
    },
    "THE ONE": {
        "vgs_seed": 12, "vgs_rank": 12, "vgs_points": 1598,
        "s2_record": "3-1", "r1_market": 34, "adv_market": 20, "market_strength": 52.63,
        "momentum": "good",
        "form_score": 6.0,
        "volatility": "medium",
        "consistency": 5.5,
        "notes": "1win, com nome trocado. 3-1 no Stage 2: bateram Eternal Fire, The MongolZ e Nemiga (2-1); perderam por 0-2 para a G2. Quartas da ESL Pro League em outubro, onde caíram justamente para a Aurora (0-2), adversária da estreia."
    },
    "Astralis": {
        "vgs_seed": 13, "vgs_rank": 14, "vgs_points": 1572,
        "s2_record": "3-1", "r1_market": 21, "adv_market": 22, "market_strength": 53.88,
        "momentum": "good",
        "form_score": 6.0,
        "volatility": "high",
        "consistency": 5.0,
        "notes": "Surpresa do Stage 2: 3-1 com a formação nova (Anlelele emprestado), batendo Imperial, NAVI e The MongolZ (2-1); perderam por 0-2 para a FUT. Staehr decisivo em clutches. Agora o nível sobe muito: estreiam contra a Spirit."
    },
    "Nemiga": {
        "vgs_seed": 14, "vgs_rank": 10, "vgs_points": 1650,
        "s2_record": "3-2", "r1_market": 44, "adv_market": 23, "market_strength": 53.02,
        "momentum": "moderate",
        "form_score": 6.5,
        "volatility": "medium",
        "consistency": 6.0,
        "notes": "Vice-campeões de Bucharest (bateram FUT e Vitality por 2-0), mas irregulares no Stage 2: 3-2, com derrotas para NIP e THE ONE, e vaga só no decider (2-0 na MIBR). Estreia equilibrada contra a BetBoom."
    },
    "100 Thieves": {
        "vgs_seed": 15, "vgs_rank": 23, "vgs_points": 1511,
        "s2_record": "3-2", "r1_market": 31, "adv_market": 23, "market_strength": 54.8,
        "momentum": "moderate",
        "form_score": 5.5,
        "volatility": "high",
        "consistency": 5.5,
        "notes": "Dois stages seguidos passando no decider (3-2 e 3-2): no Stage 2 bateram MIBR, PVISION (2-0) e FlyQuest (2-1). device e rain experientes, mas o menor VGS do stage. Já venceram a Falcons, rival da estreia, em julho (2-1)."
    },
    "Natus Vincere": {
        "vgs_seed": 16, "vgs_rank": 13, "vgs_points": 1589,
        "s2_record": "3-2", "r1_market": 71, "adv_market": 60, "market_strength": 67.79,
        "momentum": "moderate",
        "form_score": 6.5,
        "volatility": "medium",
        "consistency": 6.0,
        "notes": "3-2 no Stage 2: perderam para Astralis e NIP (1-2) e se salvaram no decider contra a The MongolZ (2-1). 3º na IEM Beijing e quartas em Bucharest. Seed 16 enganoso: são favoritos do mercado contra a Legacy na estreia."
    },
}

# INITIAL SEEDING: invited teams by VGS (1-8), then Stage 2 placing (9-16)
INITIAL_SEEDING_SINGAPORE_S3 = sorted(
    TEAMS_DATA_SINGAPORE_S3, key=lambda t: TEAMS_DATA_SINGAPORE_S3[t]["vgs_seed"]
)

ALL_TEAMS_SINGAPORE_S3 = list(INITIAL_SEEDING_SINGAPORE_S3)

# OFFICIAL Round 1 matchups (HLTV, Dec 2, 2026) - all BO3.
ROUND_1_MATCHUPS_SINGAPORE_S3 = [
    ("MOUZ", "FUT"),                         # 1 v 9
    ("Vitality", "G2"),                      # 2 v 10
    ("FURIA", "Ninjas in Pyjamas"),          # 3 v 11
    ("Aurora", "THE ONE"),                   # 4 v 12
    ("Spirit", "Astralis"),                  # 5 v 13
    ("BB Team", "Nemiga"),                   # 6 v 14
    ("Falcons", "100 Thieves"),              # 7 v 15
    ("Legacy", "Natus Vincere"),             # 8 v 16
]

assert ROUND_1_MATCHUPS_SINGAPORE_S3 == [
    (INITIAL_SEEDING_SINGAPORE_S3[i], INITIAL_SEEDING_SINGAPORE_S3[i + 8]) for i in range(8)
], "Round 1 matchups do not match the 1v9..8v16 seeding pattern"

# Polymarket "reach the playoffs" prices (about a week old, via an aggregator).
# Not used by the model; printed by the calibration script as a sanity check.
POLYMARKET_ADVANCE_SINGAPORE_S3 = {
    "Vitality": 0.92,
    "Spirit": 0.84,
    "FURIA": 0.84,
}
