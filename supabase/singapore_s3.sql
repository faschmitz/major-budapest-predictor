-- ============================================================================
-- Bolão do Major - abertura do Stage 3 (PGL Major Singapore 2026)
--
-- Cole no "SQL Editor" do Supabase e clique em "Run". Pode rodar mais de uma
-- vez: os stages só são criados se ainda não existirem e os resultados dos
-- Stages 1 e 2 são sempre regravados com o placar final. Não precisa rodar o
-- singapore_s2.sql antes: este arquivo já inclui tudo.
-- ============================================================================

-- 0. Resultado final do Stage 1 (mesmo conteúdo do singapore_s2.sql).
update public.stages
set results = '{
    "FlyQuest": [3, 0], "Ninjas in Pyjamas": [3, 0],
    "Liquid": [3, 1], "Eternal Fire": [3, 1], "PVISION": [3, 1],
    "Imperial": [3, 2], "Lynn Vision": [3, 2], "100 Thieves": [3, 2],
    "M80": [2, 3], "Wildcard": [2, 3], "HEROIC": [2, 3],
    "9z": [1, 3], "FaZe": [1, 3], "Chinggis Warriors": [1, 3],
    "DENDELE": [0, 3], "GOSH": [0, 3]
}'::jsonb
where id = 'singapore_s1';

-- 1. Garante o Stage 2 (caso o singapore_s2.sql não tenha sido rodado).
insert into public.stages (id, name, teams, lock_at)
values (
    'singapore_s2',
    'PGL Major Singapore 2026 · Stage 2',
    array[
        'FUT', 'Nemiga', 'G2', 'THE ONE',
        'Natus Vincere', 'Astralis', 'The MongolZ', 'MIBR',
        'FlyQuest', 'Ninjas in Pyjamas', 'Liquid', 'Eternal Fire',
        'PVISION', 'Imperial', 'Lynn Vision', '100 Thieves'
    ],
    '2026-11-28T04:00:00Z'
)
on conflict (id) do nothing;

-- 2. Resultado final do Stage 2 (fonte: Wikipedia/HLTV e Hotspawn, 1/dez).
update public.stages
set results = '{
    "FUT": [3, 0], "G2": [3, 0],
    "Ninjas in Pyjamas": [3, 1], "THE ONE": [3, 1], "Astralis": [3, 1],
    "Nemiga": [3, 2], "100 Thieves": [3, 2], "Natus Vincere": [3, 2],
    "The MongolZ": [2, 3], "FlyQuest": [2, 3], "MIBR": [2, 3],
    "Liquid": [1, 3], "Eternal Fire": [1, 3], "PVISION": [1, 3],
    "Imperial": [0, 3], "Lynn Vision": [0, 3]
}'::jsonb
where id = 'singapore_s2';

-- 3. Stage 3. Trava: 2/dez/2026 12:00 em Singapura (01:00 de Brasília, 04:00 UTC).
insert into public.stages (id, name, teams, lock_at)
values (
    'singapore_s3',
    'PGL Major Singapore 2026 · Stage 3',
    array[
        'MOUZ', 'Vitality', 'FURIA', 'Aurora',
        'Spirit', 'BB Team', 'Falcons', 'Legacy',
        'FUT', 'G2', 'Ninjas in Pyjamas', 'THE ONE',
        'Astralis', 'Nemiga', '100 Thieves', 'Natus Vincere'
    ],
    '2026-12-02T04:00:00Z'
)
on conflict (id) do nothing;

-- Conferência: deve listar os três stages, o 1 e o 2 com 16 resultados.
select id, lock_at, (select count(*) from jsonb_object_keys(results)) as resultados
from public.stages order by id;
