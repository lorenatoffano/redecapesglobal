import openpyxl, json, sys, re, pathlib
from collections import defaultdict

def extrair(xlsx_path):
    wb = openpyxl.load_workbook(xlsx_path, data_only=True)

    def v(ws, cell):
        val = ws[cell].value
        return val if val is not None else 0

    PT_EN = {
        'AFEGANISTAO': 'Afghanistan', 'AFEGANISTÃO': 'Afghanistan', 'AFRICA DO SUL': 'South Africa', 'ALBANIA': 'Albania',
        'ALBÂNIA': 'Albania', 'ALEMANHA': 'Germany', 'ANGOLA': 'Angola', 'ARABIA SAUDITA': 'Saudi Arabia',
        'ARGELIA': 'Algeria', 'ARGENTINA': 'Argentina', 'ARGÉLIA': 'Algeria', 'ARMENIA': 'Armenia',
        'ARMÊNIA': 'Armenia', 'ARÁBIA SAUDITA': 'Saudi Arabia', 'AUSTRALIA': 'Australia', 'AUSTRIA': 'Austria',
        'AUSTRÁLIA': 'Australia', 'AZERBAIJAO': 'Azerbaijan', 'AZERBAIJÃO': 'Azerbaijan', 'BAHAMAS': 'Bahamas',
        'BAHREIN': 'Bahrain', 'BANGLADESH': 'Bangladesh', 'BARBADOS': 'Barbados', 'BAREIN': 'Bahrain',
        'BELARUS': 'Belarus', 'BELGICA': 'Belgium', 'BELIZE': 'Belize', 'BENIM': 'Benin',
        'BENIN': 'Benin', 'BIELORRUSSIA': 'Belarus', 'BIELORRÚSSIA': 'Belarus', 'BIRMANIA': 'Myanmar',
        'BIRMÂNIA': 'Myanmar', 'BOLIVIA': 'Bolivia', 'BOLÍVIA': 'Bolivia', 'BOSNIA': 'Bosnia and Herz.',
        'BOSNIA E HERZEGOVINA': 'Bosnia and Herz.', 'BOTSUANA': 'Botswana', 'BOTSWANA': 'Botswana', 'BRASIL': 'Brazil',
        'BRUNEI': 'Brunei', 'BULGARIA': 'Bulgaria', 'BULGÁRIA': 'Bulgaria', 'BURKINA FASO': 'Burkina Faso',
        'BURQUINA FASO': 'Burkina Faso', 'BURUNDI': 'Burundi', 'BUTAO': 'Bhutan', 'BUTÃO': 'Bhutan',
        'BÉLGICA': 'Belgium', 'BÓSNIA': 'Bosnia and Herz.', 'BÓSNIA E HERZEGOVINA': 'Bosnia and Herz.', 'CABO VERDE': 'Cabo Verde',
        'CAMAROES': 'Cameroon', 'CAMARÕES': 'Cameroon', 'CAMBOJA': 'Cambodia', 'CANADA': 'Canada',
        'CANADÁ': 'Canada', 'CATAR': 'Qatar', 'CAZAQUISTAO': 'Kazakhstan', 'CAZAQUISTÃO': 'Kazakhstan',
        'CHADE': 'Chad', 'CHILE': 'Chile', 'CHINA': 'China', 'CHIPRE': 'Cyprus',
        'CINGAPURA': 'Singapore', 'COLOMBIA': 'Colombia', 'COLÔMBIA': 'Colombia', 'COMORES': 'Comoros',
        'CONGO': 'Congo', 'COREIA DO NORTE': 'North Korea', 'COREIA DO SUL': 'South Korea', 'CORÉIA DO NORTE': 'North Korea',
        'CORÉIA DO SUL': 'South Korea', 'COSTA DO MARFIM': "Côte d'Ivoire", 'COSTA RICA': 'Costa Rica', 'CROACIA': 'Croatia',
        'CROÁCIA': 'Croatia', 'CUBA': 'Cuba', 'DINAMARCA': 'Denmark', 'DJIBOUTI': 'Djibouti',
        'DJIBUTI': 'Djibouti', 'EGITO': 'Egypt', 'EL SALVADOR': 'El Salvador', 'EMIRADOS ARABES': 'United Arab Emirates',
        'EMIRADOS ARABES UNIDOS': 'United Arab Emirates', 'EMIRADOS ÁRABES': 'United Arab Emirates', 'EMIRADOS ÁRABES UNIDOS': 'United Arab Emirates', 'EQUADOR': 'Ecuador',
        'ERITREIA': 'Eritrea', 'ESLOVAQUIA': 'Slovakia', 'ESLOVENIA': 'Slovenia', 'ESLOVÁQUIA': 'Slovakia',
        'ESLOVÊNIA': 'Slovenia', 'ESPANHA': 'Spain', 'ESTADOS UNIDOS': 'United States of America', 'ESTONIA': 'Estonia',
        'ESTÔNIA': 'Estonia', 'ETIOPIA': 'Ethiopia', 'ETIÓPIA': 'Ethiopia', 'EUA': 'United States of America',
        'FIJI': 'Fiji', 'FILIPINAS': 'Philippines', 'FINLANDIA': 'Finland', 'FINLÂNDIA': 'Finland',
        'FRANCA': 'France', 'FRANÇA': 'France', 'GABAO': 'Gabon', 'GABÃO': 'Gabon',
        'GAMBIA': 'Gambia', 'GANA': 'Ghana', 'GEORGIA': 'Georgia', 'GEÓRGIA': 'Georgia',
        'GRECIA': 'Greece', 'GROENLANDIA': 'Greenland', 'GROENLÂNDIA': 'Greenland', 'GRÉCIA': 'Greece',
        'GUATEMALA': 'Guatemala', 'GUIANA': 'Guyana', 'GUINE': 'Guinea', 'GUINE BISSAU': 'Guinea-Bissau',
        'GUINE EQUATORIAL': 'Eq. Guinea', 'GUINE-BISSAU': 'Guinea-Bissau', 'GUINÉ': 'Guinea', 'GUINÉ BISSAU': 'Guinea-Bissau',
        'GUINÉ EQUATORIAL': 'Eq. Guinea', 'GUINÉ-BISSAU': 'Guinea-Bissau', 'GÂMBIA': 'Gambia', 'HAITI': 'Haiti',
        'HOLANDA': 'Netherlands', 'HONDURAS': 'Honduras', 'HUNGRIA': 'Hungary', 'IEMEN': 'Yemen',
        'INDIA': 'India', 'INDONESIA': 'Indonesia', 'INDONÉSIA': 'Indonesia', 'INGLATERRA': 'United Kingdom',
        'IRA': 'Iran', 'IRAO': 'Iran', 'IRAQUE': 'Iraq', 'IRLANDA': 'Ireland',
        'IRÃ': 'Iran', 'IRÃO': 'Iran', 'ISLANDIA': 'Iceland', 'ISLÂNDIA': 'Iceland',
        'ISRAEL': 'Israel', 'ITALIA': 'Italy', 'ITÁLIA': 'Italy', 'IÊMEN': 'Yemen',
        'JAMAICA': 'Jamaica', 'JAPAO': 'Japan', 'JAPÃO': 'Japan', 'JORDANIA': 'Jordan',
        'JORDÂNIA': 'Jordan', 'KOSOVO': 'Kosovo', 'KUWAIT': 'Kuwait', 'LAOS': 'Laos',
        'LESOTO': 'Lesotho', 'LETONIA': 'Latvia', 'LETÔNIA': 'Latvia', 'LIBANO': 'Lebanon',
        'LIBERIA': 'Liberia', 'LIBIA': 'Libya', 'LIBÉRIA': 'Liberia', 'LITUANIA': 'Lithuania',
        'LITUÂNIA': 'Lithuania', 'LUXEMBURGO': 'Luxembourg', 'LÍBANO': 'Lebanon', 'LÍBIA': 'Libya',
        'MACEDONIA': 'Macedonia', 'MACEDONIA DO NORTE': 'Macedonia', 'MACEDÔNIA': 'Macedonia', 'MACEDÔNIA DO NORTE': 'Macedonia',
        'MADAGASCAR': 'Madagascar', 'MADAGÁSCAR': 'Madagascar', 'MALASIA': 'Malaysia', 'MALAUI': 'Malawi',
        'MALAUÍ': 'Malawi', 'MALAWI': 'Malawi', 'MALDIVAS': 'Maldives', 'MALI': 'Mali',
        'MALTA': 'Malta', 'MALÁSIA': 'Malaysia', 'MARROCOS': 'Morocco', 'MAURICIA': 'Mauritius',
        'MAURICIO': 'Mauritius', 'MAURITANIA': 'Mauritania', 'MAURITÂNIA': 'Mauritania', 'MAURÍCIA': 'Mauritius',
        'MAURÍCIO': 'Mauritius', 'MEXICO': 'Mexico', 'MIANMAR': 'Myanmar', 'MOCAMBIQUE': 'Mozambique',
        'MOLDAVIA': 'Moldova', 'MOLDOVA': 'Moldova', 'MOLDÁVIA': 'Moldova', 'MONGOLIA': 'Mongolia',
        'MONGÓLIA': 'Mongolia', 'MONTENEGRO': 'Montenegro', 'MOÇAMBIQUE': 'Mozambique', 'MYANMAR': 'Myanmar',
        'MÉXICO': 'Mexico', 'NAMIBIA': 'Namibia', 'NAMÍBIA': 'Namibia', 'NEPAL': 'Nepal',
        'NICARAGUA': 'Nicaragua', 'NICARÁGUA': 'Nicaragua', 'NIGER': 'Niger', 'NIGERIA': 'Nigeria',
        'NIGÉRIA': 'Nigeria', 'NORUEGA': 'Norway', 'NOVA ZELANDIA': 'New Zealand', 'NOVA ZELÂNDIA': 'New Zealand',
        'NÍGER': 'Niger', 'OMA': 'Oman', 'OMÃ': 'Oman', 'PAISES BAIXOS': 'Netherlands',
        'PALESTINA': 'Palestine', 'PANAMA': 'Panama', 'PANAMÁ': 'Panama', 'PAPUA NOVA GUINE': 'Papua New Guinea',
        'PAPUA NOVA GUINÉ': 'Papua New Guinea', 'PAPUA-NOVA GUINE': 'Papua New Guinea', 'PAPUA-NOVA GUINÉ': 'Papua New Guinea', 'PAQUISTAO': 'Pakistan',
        'PAQUISTÃO': 'Pakistan', 'PARAGUAI': 'Paraguay', 'PAÍSES BAIXOS': 'Netherlands', 'PERU': 'Peru',
        'POLONIA': 'Poland', 'POLÔNIA': 'Poland', 'PORTO RICO': 'Puerto Rico', 'PORTUGAL': 'Portugal',
        'QATAR': 'Qatar', 'QUENIA': 'Kenya', 'QUIRGUISTAO': 'Kyrgyzstan', 'QUIRGUISTÃO': 'Kyrgyzstan',
        'QUÊNIA': 'Kenya', 'RD CONGO': 'Dem. Rep. Congo', 'RDC': 'Dem. Rep. Congo', 'REINO UNIDO': 'United Kingdom',
        'REPUBLICA CENTRO-AFRICANA': 'Central African Rep.', 'REPUBLICA DEMOCRATICA DO CONGO': 'Dem. Rep. Congo', 'REPUBLICA DO CONGO': 'Congo', 'REPUBLICA DOMINICANA': 'Dominican Rep.',
        'REPUBLICA TCHECA': 'Czechia', 'REPÚBLICA CENTRO-AFRICANA': 'Central African Rep.', 'REPÚBLICA DEMOCRÁTICA DO CONGO': 'Dem. Rep. Congo', 'REPÚBLICA DO CONGO': 'Congo',
        'REPÚBLICA DOMINICANA': 'Dominican Rep.', 'REPÚBLICA TCHECA': 'Czechia', 'ROMENIA': 'Romania', 'ROMÊNIA': 'Romania',
        'RUANDA': 'Rwanda', 'RUSSIA': 'Russia', 'RÚSSIA': 'Russia', 'SAO TOME': 'São Tomé and Principe',
        'SAO TOME E PRINCIPE': 'São Tomé and Principe', 'SEICHELES': 'Seychelles', 'SENEGAL': 'Senegal', 'SERRA LEOA': 'Sierra Leone',
        'SERVIA': 'Serbia', 'SEYCHELLES': 'Seychelles', 'SINGAPURA': 'Singapore', 'SIRIA': 'Syria',
        'SOMALIA': 'Somalia', 'SOMÁLIA': 'Somalia', 'SRI LANKA': 'Sri Lanka', 'SUDAO': 'Sudan',
        'SUDAO DO SUL': 'S. Sudan', 'SUDÃO': 'Sudan', 'SUDÃO DO SUL': 'S. Sudan', 'SUECIA': 'Sweden',
        'SUICA': 'Switzerland', 'SURINAME': 'Suriname', 'SUÉCIA': 'Sweden', 'SUÍÇA': 'Switzerland',
        'SÃO TOMÉ': 'São Tomé and Principe', 'SÃO TOMÉ E PRÍNCIPE': 'São Tomé and Principe', 'SÉRVIA': 'Serbia', 'SÍRIA': 'Syria',
        'TADJIQUISTAO': 'Tajikistan', 'TADJIQUISTÃO': 'Tajikistan', 'TAILANDIA': 'Thailand', 'TAILÂNDIA': 'Thailand',
        'TAIWAN': 'Taiwan', 'TANZANIA': 'Tanzania', 'TANZÂNIA': 'Tanzania', 'TCHEQUIA': 'Czechia',
        'TCHÉQUIA': 'Czechia', 'TIMOR LESTE': 'Timor-Leste', 'TIMOR-LESTE': 'Timor-Leste', 'TOGO': 'Togo',
        'TRINIDAD E TOBAGO': 'Trinidad and Tobago', 'TUNISIA': 'Tunisia', 'TUNÍSIA': 'Tunisia', 'TURCOMENISTAO': 'Turkmenistan',
        'TURCOMENISTÃO': 'Turkmenistan', 'TURQUIA': 'Turkey', 'UCRANIA': 'Ukraine', 'UCRÂNIA': 'Ukraine',
        'UGANDA': 'Uganda', 'URUGUAI': 'Uruguay', 'USA': 'United States of America', 'UZBEQUISTAO': 'Uzbekistan',
        'UZBEQUISTÃO': 'Uzbekistan', 'VANUATU': 'Vanuatu', 'VENEZUELA': 'Venezuela', 'VIETNA': 'Vietnam',
        'VIETNAME': 'Vietnam', 'VIETNÃ': 'Vietnam', 'ZAMBIA': 'Zambia', 'ZIMBABUE': 'Zimbabwe',
        'ZIMBÁBUE': 'Zimbabwe', 'ZÂMBIA': 'Zambia', 'ÁFRICA DO SUL': 'South Africa', 'ÁUSTRIA': 'Austria',
        'ÍNDIA': 'India',
    }
    def norm_pais(pais):
        if not pais: return None
        p = str(pais).strip().upper()
        return PT_EN.get(p, p.title())

    # Continente por país (nomes no padrão do world-atlas) — usado no mapa de fluxo de Bolsas
    _CONT_RAW = {
        'América do Sul': 'Argentina,Bolivia,Brazil,Chile,Colombia,Ecuador,Guyana,Paraguay,Peru,Suriname,Uruguay,Venezuela,Falkland Is.,Fr. S. Antarctic Lands',
        'América do Norte e Central': 'Canada,United States of America,Mexico,Guatemala,Belize,Honduras,El Salvador,Nicaragua,Costa Rica,Panama,Cuba,Haiti,Dominican Rep.,Jamaica,Bahamas,Trinidad and Tobago,Barbados,Puerto Rico,Greenland',
        'Europa': 'Portugal,Spain,France,Germany,Italy,United Kingdom,Ireland,Belgium,Netherlands,Luxembourg,Switzerland,Austria,Sweden,Norway,Finland,Denmark,Iceland,Poland,Czechia,Slovakia,Hungary,Romania,Bulgaria,Greece,Croatia,Slovenia,Serbia,Bosnia and Herz.,Montenegro,Albania,North Macedonia,Kosovo,Lithuania,Latvia,Estonia,Ukraine,Belarus,Moldova,Russia,Malta,Cyprus,Andorra,Macedonia,Monaco,Liechtenstein,San Marino,Vatican,N. Cyprus,Faeroe Is.',
        'África': 'Mozambique,Angola,Cabo Verde,Cape Verde,Guinea-Bissau,São Tomé and Principe,Sao Tome and Principe,South Africa,Zambia,Zimbabwe,Tunisia,Morocco,Algeria,Egypt,Libya,Senegal,Nigeria,Ghana,Kenya,Uganda,Tanzania,Ethiopia,Rwanda,Burundi,Malawi,Namibia,Botswana,Madagascar,Cameroon,Congo,Dem. Rep. Congo,Côte d\'Ivoire,Mali,Burkina Faso,Niger,Chad,Sudan,S. Sudan,Somalia,Gabon,Eq. Guinea,Sierra Leone,Liberia,Guinea,Gambia,Benin,Togo,Mauritania,Eritrea,Djibouti,Lesotho,eSwatini,Central African Rep.,Mauritius,Comoros,Seychelles,W. Sahara,Somaliland',
        'Ásia': 'India,China,Japan,South Korea,North Korea,Singapore,Thailand,Vietnam,Indonesia,Malaysia,Philippines,Bangladesh,Pakistan,Nepal,Sri Lanka,Myanmar,Cambodia,Laos,Mongolia,Kazakhstan,Uzbekistan,Turkey,Israel,Palestine,Lebanon,Jordan,Saudi Arabia,United Arab Emirates,Qatar,Kuwait,Iran,Iraq,Syria,Yemen,Oman,Afghanistan,Georgia,Armenia,Azerbaijan,Timor-Leste,Taiwan,Bhutan,Brunei,Kyrgyzstan,Tajikistan,Turkmenistan,Bahrain,Maldives,Hong Kong,Macao',
        'Oceania': 'Australia,New Zealand,Papua New Guinea,Fiji,Solomon Is.,Vanuatu,New Caledonia,Samoa,Tonga,Kiribati,Micronesia,Palau,Fr. Polynesia',
    }
    CONT = {n.strip(): c for c, lst in _CONT_RAW.items() for n in lst.split(',')}

    def split_paises(raw):
        """'Portugal / Moçambique' -> ['Portugal','Moçambique']; '(Escócia)' é descartado p/ normalização."""
        import re as _re
        out = []
        for part in _re.split(r'\s*[/;]\s*', str(raw or '').strip()):
            part = part.strip()
            if not part: continue
            base = _re.sub(r'\s*\(.*?\)\s*', '', part).strip() or part
            out.append((part, norm_pais(base)))
        return out

    def pct_status(pct):
        if pct <= 0: return 'NÃO INICIADO'
        if pct >= 1: return 'CONCLUÍDO'
        return 'EM ANDAMENTO'

    result = {}

    # ================= RESUMO =================
    ws = wb['📊 Resumo']
    result['resumo'] = {
        'total_rede': {'aprovado': v(ws,'B6'), 'executado': v(ws,'B7'), 'saldo': v(ws,'B8')},
        'bolsas_cg': {'previsto': v(ws,'D6'), 'executado': v(ws,'D7'), 'saldo': v(ws,'D8')},
        'missoes_cg': {'aprovado': v(ws,'F6'), 'executado': v(ws,'F7'), 'saldo': v(ws,'F8')},
        'acoes_inst': {'aprovado': v(ws,'H6'), 'executado': v(ws,'H7'), 'saldo': v(ws,'H8')},
        'missoes_temas': {'aprovado': v(ws,'J6'), 'executado': v(ws,'J7'), 'saldo': v(ws,'J8')},
        'bolsas_temas': {'planejado': v(ws,'L6'), 'executado': v(ws,'L7'), 'saldo': v(ws,'L8')},
    }
    anos = []
    for r in range(12, 17):
        anos.append({'ano': ws[f'A{r}'].value, 'previsto': v(ws,f'B{r}'), 'executado': v(ws,f'C{r}'), 'saldo': v(ws,f'D{r}'), 'pct': v(ws,f'E{r}')})
    result['resumo']['por_ano'] = anos

    # ================= GERAL =================
    ws2 = wb['📈 Geral']
    geral = []
    for row in ws2.iter_rows(min_row=5, max_row=ws2.max_row, values_only=True):
        if row[0] and row[1] and isinstance(row[0], str):
            if row[0].startswith('Total') or row[0].startswith('🌎') or 'Executado por Ano' in str(row[0]):
                continue
            geral.append({'ies': row[0], 'modalidade': row[1], '2026': row[2] or 0, '2027': row[3] or 0,
                           '2028': row[4] or 0, '2029': row[5] or 0, '2030': row[6] or 0,
                           'total_previsto': row[7] or 0, 'total_executado': row[8] or 0})
    result['geral_matrix'] = geral

    # ================= CG =================
    wscg = wb['💼 CG']
    por_ies_cg = []
    for r in range(6, 12):
        por_ies_cg.append({'ies': wscg.cell(r,1).value, 'missoes_prev': v(wscg,f'B{r}'), 'missoes_exec': v(wscg,f'C{r}'),
            'acoes_prev': v(wscg,f'D{r}'), 'acoes_exec': v(wscg,f'E{r}'), 'bolsas_prev': v(wscg,f'F{r}'), 'bolsas_exec': v(wscg,f'G{r}'),
            'previsto': v(wscg,f'H{r}'), 'executado': v(wscg,f'I{r}'), 'saldo': v(wscg,f'J{r}'), 'pct': v(wscg,f'K{r}')})
    totals_row = {'previsto': v(wscg,'H12'), 'executado': v(wscg,'I12'), 'saldo': v(wscg,'J12'), 'pct': v(wscg,'K12')}
    por_modalidade_cg = []
    for r in range(16, 19):
        por_modalidade_cg.append({'modalidade': wscg.cell(r,1).value, 'previsto': v(wscg,f'B{r}'), 'executado': v(wscg,f'C{r}'), 'saldo': v(wscg,f'D{r}'), 'pct': v(wscg,f'E{r}')})
    por_ano_cg = []
    for r in range(23, 28):
        por_ano_cg.append({'ano': wscg.cell(r,1).value, 'previsto': v(wscg,f'B{r}'), 'executado': v(wscg,f'C{r}'), 'saldo': v(wscg,f'D{r}'), 'pct': v(wscg,f'E{r}')})
    result['cg'] = {'kpis': {**totals_row, 'status': pct_status(totals_row['pct'])}, 'por_ies': por_ies_cg,
                     'por_modalidade': por_modalidade_cg, 'por_ano': por_ano_cg}

    # ================= INSTITUIÇÕES =================
    inst_sheets = {'Fiocruz': '🏰Fiocruz', 'UFMS': '🏛️UFMS', 'UNILA': '🏛️UNILA', 'UNIR': '🏛️UNIR', 'UFOPA': '🏛️UFOPA', 'UFPI': '🏛️UFPI'}
    instituicoes = {}
    for nome, sheet_name in inst_sheets.items():
        wsi = wb[sheet_name]
        total_prev = v(wsi,'H4'); total_exec = v(wsi,'I4'); total_saldo = v(wsi,'J4')
        total_pct = total_exec / total_prev if total_prev else 0
        modalidades = []
        for r in range(7, 11):
            mod = wsi.cell(r,1).value
            if not mod: continue
            modalidades.append({'modalidade': mod, '2026': v(wsi,f'B{r}'), '2027': v(wsi,f'C{r}'), '2028': v(wsi,f'D{r}'),
                                 '2029': v(wsi,f'E{r}'), '2030': v(wsi,f'F{r}'), 'total_previsto': v(wsi,f'G{r}'),
                                 'total_executado': v(wsi,f'H{r}'), 'saldo': v(wsi,f'I{r}'), 'pct': v(wsi,f'J{r}')})
        anos_i = []
        for r in range(17, 22):
            ano_val = wsi.cell(r,1).value
            if not ano_val: continue
            anos_i.append({'ano': ano_val, 'previsto': v(wsi,f'B{r}'), 'executado': v(wsi,f'C{r}'), 'saldo': v(wsi,f'D{r}'), 'pct': v(wsi,f'E{r}')})
        instituicoes[nome] = {'kpis': {'previsto': total_prev, 'executado': total_exec, 'saldo': total_saldo, 'pct': total_pct, 'status': pct_status(total_pct)},
                               'modalidades': modalidades, 'por_ano': anos_i}
    result['instituicoes'] = instituicoes

    # ================= TEMAS overview =================
    wst = wb['📚Temas']
    temas_overview_rows = []
    for row in wst.iter_rows(min_row=4, max_row=wst.max_row, values_only=True):
        if row[0] and row[1]:
            temas_overview_rows.append({'tema': row[0], 'componente': row[1], '2026': row[2] or 0, '2027': row[3] or 0,
                                         '2028': row[4] or 0, '2029': row[5] or 0, '2030': row[6] or 0,
                                         'total_previsto': row[7] or 0, 'total_executado': row[8] or 0})
    result['temas_overview'] = temas_overview_rows

    # ================= TEMAS individuais (com detalhamento por ano) =================
    tema_sheets = {'Tema 01': '🦠 Tema 01', 'Tema 02': '🚑Tema 02', 'Tema 03': '🌱Tema 03',
                   'Tema 04': '👨\u200d👩\u200d👧\u200d👦 Tema 04', 'Tema 05': '💡Tema 05'}
    temas = {}
    for nome, sheet_name in tema_sheets.items():
        wst2 = wb[sheet_name]
        total_prev = v(wst2,'F4'); total_exec = v(wst2,'G4'); total_saldo = v(wst2,'H4')
        total_pct = total_exec / total_prev if total_prev else 0

        missoes_ies = []
        for r in range(8, 14):
            ies = wst2.cell(r,1).value
            if not ies: continue
            missoes_ies.append({'ies': ies, 'total_previsto': v(wst2,f'G{r}'), 'total_executado': v(wst2,f'H{r}')})

        # Previsto por ano = soma das missões por IES (linhas 8-13, colunas B-F) + bolsas do tema (linha 16, colunas B-F)
        anos5 = ['2026','2027','2028','2029','2030']
        cols = ['B','C','D','E','F']
        previsto_por_ano = {a: 0 for a in anos5}
        for r in range(8, 14):
            for a, c in zip(anos5, cols):
                previsto_por_ano[a] += v(wst2, f'{c}{r}')
        bolsas_row = 16  # 'TEMA XX - Bolsas' linha logo após subtotal missões
        # localizar dinamicamente a linha "Bolsas do Tema" (rótulo variável)
        for r in range(14, 18):
            label = wst2.cell(r,1).value
            if label and 'Bolsas' in str(label):
                bolsas_row = r
                break
        for a, c in zip(anos5, cols):
            previsto_por_ano[a] += v(wst2, f'{c}{bolsas_row}')

        # Executado por ano: linha TOTAL da tabela "EXECUÇÃO POR ANO - RUBRICA"
        executado_por_ano = {a: 0 for a in anos5}
        exec_total_row = None
        for r in range(1, wst2.max_row+1):
            if wst2.cell(r,1).value == 'TOTAL' and wst2.cell(r-1,1).value and 'Bolsas' in str(wst2.cell(r-1,1).value):
                exec_total_row = r
                break
        if exec_total_row:
            for a, c in zip(anos5, cols):
                executado_por_ano[a] = v(wst2, f'{c}{exec_total_row}')

        por_ano = []
        for a in anos5:
            p = previsto_por_ano[a]; e = executado_por_ano[a]
            por_ano.append({'ano': a, 'previsto': p, 'executado': e, 'saldo': p - e, 'pct': (e/p if p else 0)})

        # ---- Bolsas do tema ----
        bolsas_prev_total = v(wst2, 'D4')
        bolsas_exec_total = v(wst2, 'E4')
        missoes_prev_total = v(wst2, 'B4')
        missoes_exec_total = v(wst2, 'C4')

        # Executado de bolsas por ano: linha 'Bolsas do Tema' logo acima do TOTAL da tabela de execução
        bolsas_exec_row = (exec_total_row - 1) if exec_total_row else None
        bolsas_por_ano = []
        for a, c in zip(anos5, cols):
            bp = v(wst2, f'{c}{bolsas_row}')
            be = v(wst2, f'{c}{bolsas_exec_row}') if bolsas_exec_row else 0
            bolsas_por_ano.append({'ano': a, 'previsto': bp, 'executado': be, 'saldo': bp - be, 'pct': (be/bp if bp else 0)})

        tema_bolsas = {'previsto': bolsas_prev_total, 'executado': bolsas_exec_total,
                       'saldo': bolsas_prev_total - bolsas_exec_total,
                       'pct': (bolsas_exec_total / bolsas_prev_total if bolsas_prev_total else 0),
                       'por_ano': bolsas_por_ano}
        tema_missoes_totais = {'previsto': missoes_prev_total, 'executado': missoes_exec_total}

        temas[nome] = {'kpis': {'previsto': total_prev, 'executado': total_exec, 'saldo': total_saldo, 'pct': total_pct, 'status': pct_status(total_pct)},
                        'missoes_por_ies': missoes_ies, 'por_ano': por_ano,
                        'bolsas': tema_bolsas, 'missoes_totais': tema_missoes_totais}
    result['temas'] = temas

    # ================= BOLSAS (reestruturado) =================
    wsb = wb['🎒 Bolsas']

    # Quantidade de bolsas por IES / Tema / Modalidade (tabela "Quantidade de Bolsas", col O=15 em diante)
    qtd_header = [wsb.cell(5,c).value for c in range(15,28)]  # Modalidade, FIOCRUZ..UFPI, Tema01..05, TOTAL
    qtd_por_modalidade = []
    qtd_por_ies = defaultdict(int)
    qtd_por_tema = defaultdict(int)
    for r in range(6, 14):
        modal = wsb.cell(r,15).value
        if not modal: continue
        vals = {qtd_header[i]: (wsb.cell(r,15+i).value or 0) for i in range(1,13)}  # skip 'Modalidade' col itself
        qtd_por_modalidade.append({'modalidade': modal, **vals})
        for ies in ['FIOCRUZ','UNILA','UFMS','UNIR','UFOPA','UFPI']:
            qtd_por_ies[ies] += vals.get(ies, 0)
        for tema in ['Tema 01','Tema 02','Tema 03','Tema 04','Tema 05']:
            qtd_por_tema[tema] += vals.get(tema, 0)

    # Totais por modalidade (valor executado + qtd ativa/encerrada) — colunas Z(26)..AD(30)
    modalidade_totais = []
    for r in range(20, 28):
        mod = wsb.cell(r,26).value
        if not mod: continue
        modalidade_totais.append({'modalidade': mod, 'qtd_total': wsb.cell(r,27).value or 0,
            'qtd_ativa': wsb.cell(r,28).value or 0, 'qtd_encerrada': wsb.cell(r,29).value or 0,
            'valor_executado': wsb.cell(r,30).value or 0})

    # Publicações / artigos científicos por modalidade — colunas AC(29)/AD(30)
    publicacoes_por_modalidade = []
    for r in range(6, 14):
        mod = wsb.cell(r,29).value
        if not mod: continue
        publicacoes_por_modalidade.append({'modalidade': mod, 'qtd_publicacoes': wsb.cell(r,30).value or 0})
    total_publicacoes = wsb.cell(15,30).value or 0

    # Registros individuais (usados só internamente para o mapa de calor por país/IES destino — não exibidos em tabela)
    registros_bolsas = []
    header_row = 29
    # Colunas localizadas pelo NOME do cabeçalho (tolera colunas inseridas na planilha)
    _hdr = {str(wsb.cell(header_row,c).value or '').strip().lower(): c for c in range(1, wsb.max_column+1)}
    def _col(nome, padrao):
        for k, c in _hdr.items():
            if k.startswith(nome): return c
        return padrao
    c_nome=_col('nome',2); c_mod=_col('modalidade',4); c_sede=_col('ies sede',5); c_dest=_col('ies destino',6)
    c_pais=_col('país destino',7); c_tema=_col('ies / tema',8); c_val=_col('valor total',12); c_st=_col('status',13)
    c_orig=_col('país de origem',0); c_ppg=_col('ppg',7); c_ini=_col('data início',11); c_fim=_col('data fim',12)
    def _dt(v):
        return v.strftime('%Y-%m-%d') if hasattr(v,'strftime') else (str(v).strip() if v else None)
    for r in range(header_row+1, wsb.max_row+1):
        nome = wsb.cell(r,c_nome).value; modal = wsb.cell(r,c_mod).value; pais = wsb.cell(r,c_pais).value
        if not (nome or modal or pais): continue
        _v = wsb.cell(r,c_val).value
        _n = wsb.cell(r,1).value
        _orig = wsb.cell(r,c_orig).value if c_orig else None
        _orig_en = norm_pais(_orig) if _orig else None
        destinos = split_paises(pais) or [(None, None)]
        _ppg_txt = wsb.cell(r,c_ppg).value
        _cod, _sig, _nm = parse_ppg_bolsa(_ppg_txt, wsb.cell(r,c_sede).value)
        for lab, en in destinos:
            registros_bolsas.append({'n': _n if _n is not None else r, 'modalidade': modal,
                'ies_sede': wsb.cell(r,c_sede).value, 'ies_destino': wsb.cell(r,c_dest).value,
                'pais_origem': (str(_orig).strip() if _orig else None), 'origem_en': _orig_en,
                'pais_destino': lab, 'destino_en': en, 'continente_destino': CONT.get(en, 'Outros') if en else None,
                'tema': wsb.cell(r,c_tema).value,
                'ppg_texto': (str(_ppg_txt).strip() if _ppg_txt else None), 'ppg_codigo': _cod, 'ppg_unidade': _sig, 'ppg_nome': _nm,
                'inicio': _dt(wsb.cell(r,c_ini).value), 'fim': _dt(wsb.cell(r,c_fim).value),
                # valor dividido entre os destinos para não duplicar o total
                'valor_total': (_v/len(destinos)) if isinstance(_v,(int,float)) else 0, 'status': wsb.cell(r,c_st).value})

    # Total de bolsas = IES + Temas (coluna J "IES / TEMA" indica a origem do recurso; cada bolsa entra em uma só coluna)
    total_bolsas = sum(qtd_por_ies.values()) + sum(qtd_por_tema.values())

    result['bolsas'] = {'total_bolsas': total_bolsas, 
        'qtd_por_modalidade': qtd_por_modalidade,
        'qtd_por_ies': dict(qtd_por_ies),
        'qtd_por_tema': dict(qtd_por_tema),
        'modalidade_totais': modalidade_totais,
        'publicacoes_por_modalidade': publicacoes_por_modalidade,
        'total_publicacoes': total_publicacoes,
        'registros': registros_bolsas,
    }

    # ================= MISSÕES =================
    wsm = wb['✈️Missões']

    def read_ano_table(ws, search_start, search_end):
        header_row = None
        for r in range(search_start, search_end):
            if str(ws.cell(r,1).value).strip() == 'Ano':
                header_row = r
                break
        rows = []
        if header_row:
            r = header_row + 1
            while True:
                ano_val = ws.cell(r,1).value
                if not ano_val or str(ano_val).strip().upper() == 'TOTAL':
                    break
                rows.append({'ano': ano_val, 'programada': ws.cell(r,2).value or 0, 'realizada': ws.cell(r,3).value or 0,
                             'saldo': ws.cell(r,4).value or 0, 'pct': ws.cell(r,5).value or 0})
                r += 1
        return rows, (header_row or search_start)

    cg_por_ano, _end_cg = read_ano_table(wsm, 1, 20)
    temas_por_ano, _ = read_ano_table(wsm, _end_cg + 1, _end_cg + 20)
    registros_missoes = []
    for r in range(26, wsm.max_row+1):
        tipo = wsm.cell(r,2).value
        if not tipo: continue
        registros_missoes.append({'tipo': tipo, 'tema': wsm.cell(r,3).value, 'ies': wsm.cell(r,4).value, 'ano': wsm.cell(r,5).value,
            'destino': wsm.cell(r,6).value, 'participantes': wsm.cell(r,7).value, 'dias': wsm.cell(r,8).value,
            'valor_total': wsm.cell(r,9).value or 0, 'status': wsm.cell(r,10).value})
    result['missoes'] = {'cg_por_ano': cg_por_ano, 'temas_por_ano': temas_por_ano, 'registros': registros_missoes}

    # ================= EVENTOS (com resumo) =================
    wse = wb['👩\u200d🏫Eventos']
    eventos_resumo = {
        'por_situacao': [{'situacao': wse.cell(r,1).value, 'qtd': wse.cell(r,2).value or 0} for r in range(6,9) if wse.cell(r,1).value],
        'por_abrangencia': [{'abrangencia': wse.cell(r,4).value, 'qtd': wse.cell(r,5).value or 0} for r in range(6,10) if wse.cell(r,4).value],
        'por_modalidade': [{'modalidade': wse.cell(r,7).value, 'qtd': wse.cell(r,8).value or 0} for r in range(6,9) if wse.cell(r,7).value],
        'total': wse.cell(6,10).value or 0,
    }
    registros_eventos = []
    header_row_ev = 14
    for r in range(1, 25):
        if str(wse.cell(r,1).value).strip() == 'Nº':
            header_row_ev = r
            break
    for r in range(header_row_ev + 1, wse.max_row+1):
        titulo = wse.cell(r,3).value
        tipo_ev = wse.cell(r,4).value
        pais_ev = wse.cell(r,9).value
        if not (titulo or tipo_ev or pais_ev): continue
        registros_eventos.append({'ano': wse.cell(r,2).value, 'titulo': titulo or '—', 'tipo': tipo_ev,
            'abrangencia': wse.cell(r,5).value, 'finalidade': wse.cell(r,6).value, 'modalidade': wse.cell(r,7).value,
            'responsavel': wse.cell(r,8).value, 'pais': pais_ev, 'situacao': wse.cell(r,12).value})
    result['eventos'] = {'resumo': eventos_resumo, 'registros': registros_eventos}

    # ================= COMUNICAÇÃO =================
    wscm = wb['📢 Comunicação']
    pub_por_tipo = []
    header_row_com = None
    for r in range(1, 15):
        if str(wscm.cell(r,1).value).strip() == 'Tipo':
            header_row_com = r
            break
    if header_row_com:
        r = header_row_com + 1
        while True:
            tipo = wscm.cell(r,1).value
            if not tipo or str(tipo).strip().upper() == 'TOTAL':
                break
            pub_por_tipo.append({'tipo': tipo, 'qtd': wscm.cell(r,2).value or 0})
            r += 1
    visualizacoes_total = wscm.cell(header_row_com, 4).value if header_row_com else 0
    result['comunicacao'] = {'publicacoes_por_tipo': pub_por_tipo, 'visualizacoes_total': visualizacoes_total or 0}

    # ================= RI (Relações Internacionais) =================
    wri = wb['🌍 RI']
    ri_resumo = {
        'por_tipo_interacao': [{'tipo': wri.cell(r,1).value, 'qtd': wri.cell(r,2).value or 0} for r in range(6,9) if wri.cell(r,1).value],
        'por_tipo_acordo': [{'tipo': wri.cell(r,4).value, 'qtd': wri.cell(r,5).value or 0} for r in range(6,10) if wri.cell(r,4).value],
        'por_situacao': [{'situacao': wri.cell(r,7).value, 'qtd': wri.cell(r,8).value or 0} for r in range(6,10) if wri.cell(r,7).value],
        'total_registros': wri.cell(6,10).value or 0,
        'instituicoes_parceiras': wri.cell(9,10).value or 0,
        'paises_alcancados': wri.cell(12,10).value or 0,
        'por_continente': [{'continente': wri.cell(r,1).value, 'qtd': wri.cell(r,2).value or 0} for r in range(15,22) if wri.cell(r,1).value],
    }
    registros_ri = []
    # Colunas localizadas pelo cabeçalho (a ordem pode mudar na planilha)
    _hri = {}
    _hri_row = 25
    for _r in range(20, 32):
        _vals = {str(wri.cell(_r,c).value or '').strip().lower(): c for c in range(1, wri.max_column+1) if wri.cell(_r,c).value}
        if 'instituição parceira' in _vals:
            _hri, _hri_row = _vals, _r
            break
    def _cri(nome, padrao):
        for k, c in _hri.items():
            if k.startswith(nome): return c
        return padrao
    ri_c = {'data': _cri('data',2), 'inst': _cri('instituição parceira',3), 'pais': _cri('país',4), 'cont': _cri('continente',5),
            'inter': _cri('tipo de interação',6), 'acordo': _cri('tipo de acordo',10), 'ies': _cri('ies da rede',7),
            'obj': _cri('objetivo',8), 'part': _cri('participante',9), 'sit': _cri('situação',11),
            'vini': _cri('vigência início',12), 'vfim': _cri('vigência fim',13)}
    def _dtri(v):
        return v.strftime('%Y-%m-%d') if hasattr(v,'strftime') else (str(v).strip() if v else None)
    for r in range(_hri_row+1, wri.max_row+1):
        inst = wri.cell(r,ri_c['inst']).value
        if not inst: continue
        registros_ri.append({'data': _dtri(wri.cell(r,ri_c['data']).value), 'instituicao': str(inst).strip(),
            'pais': wri.cell(r,ri_c['pais']).value, 'continente': wri.cell(r,ri_c['cont']).value,
            'tipo_interacao': wri.cell(r,ri_c['inter']).value, 'tipo_acordo': wri.cell(r,ri_c['acordo']).value,
            'ies_rede': wri.cell(r,ri_c['ies']).value, 'objetivo': wri.cell(r,ri_c['obj']).value,
            'participante': wri.cell(r,ri_c['part']).value, 'situacao': wri.cell(r,ri_c['sit']).value,
            'vigencia_inicio': _dtri(wri.cell(r,ri_c['vini']).value), 'vigencia_fim': _dtri(wri.cell(r,ri_c['vfim']).value)})
    result['ri'] = {'resumo': ri_resumo, 'registros': registros_ri}

    # ================= PAÍSES (agregados p/ mapas de calor) =================
    def add_registros_paises(lst, registros, campo_pais, origem, campo_valor=None, campo_extra=None):
        for reg in registros:
            pais = reg.get(campo_pais)
            if pais:
                item = {'origem': origem, 'pais': str(pais).strip(), 'pais_en': norm_pais(pais),
                         'valor': reg.get(campo_valor, 0) if campo_valor else 0}
                if campo_extra:
                    item['extra'] = reg.get(campo_extra)
                lst.append(item)

    paises_bolsas = []
    add_registros_paises(paises_bolsas, registros_bolsas, 'pais_destino', 'Bolsas', 'valor_total', 'ies_destino')

    paises_missoes = []
    add_registros_paises(paises_missoes, registros_missoes, 'destino', 'Missões', 'valor_total')

    paises_eventos = []
    add_registros_paises(paises_eventos, registros_eventos, 'pais', 'Eventos')

    paises_ri = []
    add_registros_paises(paises_ri, registros_ri, 'pais', 'RI')

    def aggregate_paises(lst):
        agg = {}
        for reg in lst:
            key = reg['pais_en']
            if key not in agg:
                agg[key] = {'pais': reg['pais'], 'pais_en': key, 'total_registros': 0, 'valor_total': 0, 'por_origem': {}}
            agg[key]['total_registros'] += 1
            agg[key]['valor_total'] += reg['valor']
            agg[key]['por_origem'][reg['origem']] = agg[key]['por_origem'].get(reg['origem'], 0) + 1
        return list(agg.values())

    result['paises'] = {
        'bolsas': {'registros': paises_bolsas, 'por_pais': aggregate_paises(paises_bolsas)},
        'missoes': {'registros': paises_missoes, 'por_pais': aggregate_paises(paises_missoes)},
        'eventos': {'registros': paises_eventos, 'por_pais': aggregate_paises(paises_eventos)},
        'ri': {'registros': paises_ri, 'por_pais': aggregate_paises(paises_ri)},
        'geral': {'por_pais': aggregate_paises(paises_bolsas + paises_missoes + paises_eventos + paises_ri)},
    }

    # qtd_missoes derivadas (para os cards de ano)
    qtd_por_ies_ano = defaultdict(int)
    for reg in registros_missoes:
        if reg['ies'] and reg['ano']:
            qtd_por_ies_ano[(reg['ies'], str(reg['ano']))] += 1
    for nome, inst in instituicoes.items():
        for ano_obj in inst['por_ano']:
            ano_obj['qtd_missoes'] = qtd_por_ies_ano.get((nome, str(ano_obj['ano'])), 0)
    qtd_cg_ano = defaultdict(int)
    for reg in registros_missoes:
        if reg['tipo'] == 'Missões CG' and reg['ano']:
            qtd_cg_ano[str(reg['ano'])] += 1
    for ano_obj in result['cg']['por_ano']:
        ano_obj['qtd_missoes'] = qtd_cg_ano.get(str(ano_obj['ano']), 0)
    qtd_tema = defaultdict(int)
    for reg in registros_missoes:
        if reg['tema'] and reg['tema'] != '—':
            qtd_tema[reg['tema']] += 1
    for nome, t in temas.items():
        t['qtd_missoes'] = qtd_tema.get(nome, 0)


    return result


# ============================================================
# Códigos CAPES dos PPGs da Rede — fonte: https://redeconectacapesglobal.fiocruz.br/programas
# (IES, nome do PPG, código). Atualize aqui se a Rede incluir novos programas.
# ============================================================
PPG_CODIGOS = [
    ('Fiocruz', 'Biociências e Biotecnologia', '31010016025P6'),
    ('Fiocruz', 'Biociências e Biotecnologia em Saúde', '31010016030P0'),
    ('Fiocruz', 'Biodiversidade e Biotecnologia - Rede BIONORTE', '12001015038P1'),
    ('Fiocruz', 'Biodiversidade e Saúde', '31010016028P5'),
    ('Fiocruz', 'Biologia Celular e Molecular', '31010016004P9'),
    ('Fiocruz', 'Biologia Computacional e Sistemas', '31010016021P0'),
    ('Fiocruz', 'Biologia Experimental', '10001018002P1'),
    ('Fiocruz', 'Biologia Parasitária', '31010016001P0'),
    ('Fiocruz', 'Biologia da Interação Patógeno Hospedeiro', '13009001041P0'),
    ('Fiocruz', 'Biotecnologia em Saúde e Medicina Investigativa', '28025016001P4'),
    ('Fiocruz', 'Bioética, Ética Aplicada e Saúde Coletiva', '31001017141P0'),
    ('Fiocruz', 'Ciência em Animais de Laboratório', '31010016148P0'),
    ('Fiocruz', 'Ciências da Saúde', '32067011001P6'),
    ('Fiocruz', 'Condições de Vida e Situações de Saúde na Amazônia', '13009001040P4'),
    ('Fiocruz', 'Divulgação da Ciência, Tecnologia e Saúde', '31010016150P5'),
    ('Fiocruz', 'Educação Profissional em Saúde', '31010016020P4'),
    ('Fiocruz', 'Ensino em Biociências e Saúde', '31010016009P0'),
    ('Fiocruz', 'Epidemiologia em Saúde Pública (Acadêmico)', '31010016019P6'),
    ('Fiocruz', 'Epidemiologia em Saúde Pública (Profissional)', '31010016024P0'),
    ('Fiocruz', 'Gestão, Pesquisa e Desenvolvimento na Indústria Farmacêutica', '31010016023P3'),
    ('Fiocruz', 'História das Ciências e da Saúde', '31010016006P1'),
    ('Fiocruz', 'Informação e Comunicação em Saúde', '31010016022P7'),
    ('Fiocruz', 'Medicina Tropical', '31010016003P2'),
    ('Fiocruz', 'PROF Saúde', '33303002001P9'),
    ('Fiocruz', 'Patologia Humana', '28001010011P4'),
    ('Fiocruz', 'Pesquisa Aplicada à Saúde da Criança e da Mulher', '31010016029P1'),
    ('Fiocruz', 'Pesquisa Clínica', '31010016026P2'),
    ('Fiocruz', 'Pesquisa Clínica e Translacional', '28025016002P0'),
    ('Fiocruz', 'Pesquisa Clínica em Doenças Infecciosas', '31010016008P4'),
    ('Fiocruz', 'Pesquisa Translacional em Fármacos e Medicamentos', '31010016152P8'),
    ('Fiocruz', 'Políticas Públicas em Saúde', '53044002001P7'),
    ('Fiocruz', 'Preservação e Gestão do Patrimônio Cultural das Ciências e da Saúde', '31010016149P7'),
    ('Fiocruz', 'Saúde Coletiva', '31010016031P6'),
    ('Fiocruz', 'Saúde Pública (ENSP Acadêmico)', '31010016002P6'),
    ('Fiocruz', 'Saúde Pública (ENSP Profissional)', '31010016012P1'),
    ('Fiocruz', 'Saúde Pública (IAM Acadêmico)', '25007017001P5'),
    ('Fiocruz', 'Saúde Pública (IAM Profissional)', '25007017002P1'),
    ('Fiocruz', 'Saúde Pública e Meio Ambiente', '31010016015P0'),
    ('Fiocruz', 'Saúde Pública na Amazônia', '13009001042P7'),
    ('Fiocruz', 'Saúde da Criança e da Mulher (Acadêmico)', '31010016005P5'),
    ('Fiocruz', 'Saúde da Criança e da Mulher (Profissional)', '31010016014P4'),
    ('Fiocruz', 'Saúde da Família RENASF', '31010016027P9'),
    ('Fiocruz', 'Tecnologia de Imunobiológicos', '31010016013P8'),
    ('Fiocruz', 'Vigilância Sanitária (Acadêmico)', '31010016007P8'),
    ('Fiocruz', 'Vigilância Sanitária (Profissional)', '31010016016P7'),
    ('Fiocruz', 'Vigilância e Controle de Vetores', '31010016151P1'),
    ('UNILA', 'Biociências', '40043010006P1'),
    ('UNILA', 'Biodiversidade Neotropical', '40043010007P8'),
    ('UNILA', 'Economia', '40043010011P5'),
    ('UNILA', 'Física Aplicada', '40043010003P2'),
    ('UNILA', 'História', '40043010010P9'),
    ('UNILA', 'Interdisciplinar em Energia e Sustentabilidade', '40043010012P1'),
    ('UNILA', 'Interdisciplinar em Estudos Latino-Americanos', '40043010001P0'),
    ('UNILA', 'Políticas Públicas e Desenvolvimento', '40043010004P9'),
    ('UFMS', 'Doenças Infecciosas e Parasitárias', '51001012024P0'),
    ('UFMS', 'Enfermagem', '51001012176P5'),
    ('UFMS', 'Enfermagem', '51001012036P9'),
    ('UFMS', 'Estudos Fronteiriços', '51001012025P7'),
    ('UFMS', 'Geografia', '51001012027P0'),
    ('UFMS', 'Saúde da Família', '51001012037P5'),
    ('UFMS', 'Saúde e Desenvolvimento na Região Centro-Oeste', '51001012019P7'),
    ('UFOPA', 'Biodiversidade', '15010015072P9'),
    ('UFOPA', 'Biodiversidade e Biotecnologia - Rede BIONORTE', '12001015038P1'),
    ('UFOPA', 'Ciência da Sociedade', '15010015070P6'),
    ('UFOPA', 'Ciências da Saúde', '15010015073P5'),
    ('UFOPA', 'Saúde da Família', '33303002001P9'),
    ('UFPI', 'Alimentos e Nutrição', '21001014020P0'),
    ('UFPI', 'Arqueologia', '21001014032P9'),
    ('UFPI', 'Ciência e Engenharia dos Materiais', '21001014024P6'),
    ('UFPI', 'Ciências Farmacêuticas', '21001014022P3'),
    ('UFPI', 'Ciências e Saúde', '21001014011P1'),
    ('UFPI', 'Comunicação', '21001014026P9'),
    ('UFPI', 'Enfermagem', '21001014012P8'),
    ('UFPI', 'Políticas Públicas', '21001014005P1'),
    ('UFPI', 'Química', '21001014003P9'),
    ('UFPI', 'Saúde da Família RENASF', '31010016027P9'),
    ('UFPI', 'Saúde da Mulher', '21001014076P6'),
    ('UFPI', 'Saúde e Comunidade', '21001014075P0'),
    ('UFPI', 'Tecnologias Aplicadas a Animais de Interesse Regional', '21001014080P3'),
    ('UNIR', 'Biologia Experimental', '10001018002P1'),
    ('UNIR', 'Desenvolvimento Regional e Meio Ambiente', '10001018004P4'),
    ('UNIR', 'Geografia', '10001018005P0'),
]

# Apelidos: PPGs da planilha de PPGs cujo nome difere do site. Chave: (IES, UNIDADE ou None, nome normalizado)
PPG_ALIAS = {
    ('FIOCRUZ', 'IGM', 'patologia humana (ufba)'): '28001010011P4',
    ('FIOCRUZ', 'ENSP', 'saude publica (academico)'): '31010016002P6',
    ('FIOCRUZ', 'ENSP', 'saude publica (profissional)'): '31010016012P1',
    ('FIOCRUZ', 'IAM', 'saude publica (academico)'): '25007017001P5',
    ('FIOCRUZ', 'IAM', 'saude publica (profissional)'): '25007017002P1',
    ('FIOCRUZ', None, 'biologia experimental (unir)'): '10001018002P1',
    ('FIOCRUZ', None, 'profsaude'): '33303002001P9',
    ('UFOPA', None, 'biodiversidade ecologia e evolucao sistematica'): '15010015072P9',
    ('UFOPA', None, 'ciencias da sociedade'): '15010015070P6',
    ('UFPI', None, 'saude da familia'): '31010016027P9',
}
_RE_COD = re.compile(r'(\d{11}[pP]\d)\s*$')

def _norm_ppg(t):
    import unicodedata
    t = unicodedata.normalize('NFKD', str(t or '')).encode('ascii', 'ignore').decode().lower()
    t = _RE_COD.sub('', t.strip())
    t = re.sub(r'[,]', ' ', t)
    t = re.sub(r'\s+-\s+', ' ', t)
    return re.sub(r'\s+', ' ', t).strip()

def codigo_do_ppg(ies, unidade, nome):
    """Descobre o código CAPES de um PPG: código no próprio texto > apelido > nome exato no site."""
    m = _RE_COD.search(str(nome or '').strip())
    if m: return m.group(1).upper()
    ies_u = str(ies or '').strip().upper(); uni = str(unidade or '').strip().upper() or None; n = _norm_ppg(nome)
    for k in ((ies_u, uni, n), (ies_u, None, n)):
        if k in PPG_ALIAS: return PPG_ALIAS[k]
    cand = {c for i, nm, c in PPG_CODIGOS if i.upper() == ies_u and _norm_ppg(nm) == n}
    return cand.pop() if len(cand) == 1 else None

def nome_oficial_ppg(codigo, ies):
    ies_u = str(ies or '').strip().upper()
    achados = [(i, nm) for i, nm, c in PPG_CODIGOS if c == codigo]
    for i, nm in achados:
        if i.upper() == ies_u: return nm
    return achados[0][1] if achados else None

def parse_ppg_bolsa(texto, ies_sede):
    """'ioc - biologia celular e molecular 31010016004p9' -> (codigo, sigla/unidade, nome)."""
    t = str(texto or '').strip()
    if not t: return None, None, None
    m = _RE_COD.search(t); codigo = m.group(1).upper() if m else None
    resto = (t[:m.start()] if m else t).strip(' -')
    sigla = ''
    if ' - ' in resto:
        head, tail = resto.split(' - ', 1)
        if len(head.strip()) <= 14: sigla, resto = head.strip(), tail.strip(' -')
    sigla_fmt = (sigla.upper() if len(sigla) <= 6 else sigla.title()) if sigla else str(ies_sede or '').strip()
    nome = nome_oficial_ppg(codigo, ies_sede) if codigo else None
    return codigo, sigla_fmt, nome or resto.strip().title()

def extrair_ppgs(xlsx_path):
    import statistics
    from collections import defaultdict
    wb = openpyxl.load_workbook(xlsx_path, data_only=True)
    ws = wb[wb.sheetnames[0]]

    TEMAS = ['TEMA 1','TEMA 2','TEMA 3','TEMA 4','TEMA 5']
    registros = []
    for r in range(3, ws.max_row + 1):
        ies = ws.cell(r,1).value
        ppg = ws.cell(r,3).value
        unidade = ws.cell(r,2).value
        if isinstance(unidade, str): unidade = unidade.replace('\u200b', '').strip()
        if isinstance(ppg, str): ppg = ppg.replace('\u200b', '').strip()
        if not ies or not ppg or str(ies).strip().upper() == 'TOTAL': continue
        nota = ws.cell(r,4).value or 0
        doc = ws.cell(r,5).value or 0
        disc = ws.cell(r,6).value or 0
        temas_sim = []
        for i, t in enumerate(TEMAS):
            val = ws.cell(r,7+i).value
            if val and str(val).strip().upper() == 'SIM':
                temas_sim.append(f'Tema {i+1}')
        registros.append({'ies': str(ies).strip(), 'unidade': (str(unidade).strip() if unidade else None), 'ppg': str(ppg).strip(),
                           'codigo': codigo_do_ppg(ies, unidade, ppg), 'nota': nota,
                           'docentes': doc, 'discentes': disc, 'temas': temas_sim})

    total = len(registros)
    if total == 0:
        return None
    nota_media = sum(r['nota'] for r in registros) / total
    total_docentes = sum(r['docentes'] for r in registros)
    total_discentes = sum(r['discentes'] for r in registros)
    altas = [r for r in registros if r['nota'] >= 6]

    kpis = {'total': total, 'total_ies': len(set(r['ies'] for r in registros)),
            'nota_media': round(nota_media, 2), 'total_docentes': total_docentes,
            'docentes_media': round(total_docentes/total, 1), 'total_discentes': total_discentes,
            'discentes_media': round(total_discentes/total, 1), 'ppgs_alta_nota': len(altas),
            'ppgs_alta_nota_pct': round(len(altas)/total*100, 0)}

    mediana_geral = {'docentes': statistics.median(r['docentes'] for r in registros),
                      'discentes': statistics.median(r['discentes'] for r in registros)}

    por_ies_map = defaultdict(list)
    for r in registros: por_ies_map[r['ies']].append(r)
    por_ies = []
    for ies, regs in sorted(por_ies_map.items(), key=lambda x: -len(x[1])):
        por_ies.append({'ies': ies, 'qtd': len(regs), 'nota_media': round(sum(x['nota'] for x in regs)/len(regs), 2),
            'docentes': sum(x['docentes'] for x in regs), 'discentes': sum(x['discentes'] for x in regs),
            'mediana_docentes': statistics.median(x['docentes'] for x in regs),
            'mediana_discentes': statistics.median(x['discentes'] for x in regs)})

    mediana_por_tema = []
    for i in range(1,6):
        tema = f'Tema {i}'
        regs = [r for r in registros if tema in r['temas']]
        if regs:
            mediana_por_tema.append({'tema': tema, 'qtd': len(regs),
                'docentes': statistics.median(x['docentes'] for x in regs),
                'discentes': statistics.median(x['discentes'] for x in regs)})

    dist_notas = defaultdict(int)
    for r in registros: dist_notas[r['nota']] += 1
    distribuicao_notas = [{'nota': n, 'qtd': dist_notas[n]} for n in sorted(dist_notas.keys())]

    cobertura_tematica = []
    for i in range(1,6):
        tema = f'Tema {i}'
        qtd = sum(1 for r in registros if tema in r['temas'])
        cobertura_tematica.append({'tema': tema, 'qtd': qtd, 'pct': round(qtd/total*100,1)})
    cobertura_tematica.sort(key=lambda x: -x['qtd'])

    lista = sorted(
        [{'ppg': r['ppg'], 'ies': r['ies'], 'unidade': r.get('unidade'), 'codigo': r.get('codigo'), 'nota': r['nota'], 'docentes': r['docentes'], 'discentes': r['discentes']} for r in registros],
        key=lambda x: (-x['nota'], x['ies'], x['ppg']))

    return {'kpis': kpis, 'mediana_geral': mediana_geral, 'por_ies': por_ies,
            'mediana_por_tema': mediana_por_tema, 'distribuicao_notas': distribuicao_notas,
            'cobertura_tematica': cobertura_tematica, 'lista': lista}


def extrair_parcerias(xlsx_path):
    wb = openpyxl.load_workbook(xlsx_path, data_only=True)
    if 'Parcerias por Tema' not in wb.sheetnames:
        return None
    ws = wb['Parcerias por Tema']

    def norm_pais_parceria(pais):
        if not pais: return None
        p = str(pais).strip().upper()
        # reaproveita o mesmo dicionário PT_EN usado no restante do painel
        import re as _re
        PT_EN_LOCAL = {
            'AFRICA DO SUL':'South Africa', 'ÁFRICA DO SUL':'South Africa', 'ALEMANHA':'Germany',
            'ANGOLA':'Angola', 'ARGENTINA':'Argentina', 'BOLIVIA':'Bolivia', 'BOLÍVIA':'Bolivia',
            'BELGICA':'Belgium', 'BÉLGICA':'Belgium', 'CANADA':'Canada', 'CANADÁ':'Canada',
            'CHILE':'Chile', 'COLOMBIA':'Colombia', 'COLÔMBIA':'Colombia', 'CUBA':'Cuba',
            'EUA':'United States of America', 'ESTADOS UNIDOS':'United States of America',
            'EL SALVADOR':'El Salvador', 'ESPANHA':'Spain', 'FRANCA':'France', 'FRANÇA':'France',
            'ITALIA':'Italy', 'ITÁLIA':'Italy', 'MOCAMBIQUE':'Mozambique', 'MOÇAMBIQUE':'Mozambique',
            'MEXICO':'Mexico', 'MÉXICO':'Mexico', 'PERU':'Peru', 'POLONIA':'Poland', 'POLÔNIA':'Poland',
            'PORTUGAL':'Portugal', 'REINO UNIDO':'United Kingdom', 'SUECIA':'Sweden', 'SUÉCIA':'Sweden',
            'TUNISIA':'Tunisia', 'TUNÍSIA':'Tunisia', 'URUGUAI':'Uruguay',
        }
        return PT_EN_LOCAL.get(p, p.title())

    registros = []
    tema_atual = titulo_atual = None
    for r in range(2, ws.max_row + 1):
        t = ws.cell(r, 1).value
        ti = ws.cell(r, 2).value
        if t: tema_atual = t
        if ti: titulo_atual = ti
        inst = ws.cell(r, 4).value
        regiao = ws.cell(r, 3).value
        pais = ws.cell(r, 5).value
        if not inst: continue
        registros.append({'tema': tema_atual, 'titulo_tema': titulo_atual, 'regiao': regiao,
                           'instituicao': inst, 'pais': pais, 'pais_en': norm_pais_parceria(pais)})

    resumo_por_tema = []
    resumo_total = None
    if 'Resumo por Tema' in wb.sheetnames:
        wsr = wb['Resumo por Tema']
        for r in range(2, wsr.max_row + 1):
            tema = wsr.cell(r, 1).value
            if not tema: continue
            if str(tema).strip().upper() == 'TOTAL':
                resumo_total = {'sul': wsr.cell(r, 3).value or 0, 'norte': wsr.cell(r, 4).value or 0, 'total': wsr.cell(r, 5).value or 0}
                continue
            resumo_por_tema.append({'tema': tema, 'titulo': wsr.cell(r, 2).value,
                                     'sul': wsr.cell(r, 3).value or 0, 'norte': wsr.cell(r, 4).value or 0,
                                     'total': wsr.cell(r, 5).value or 0})
    if resumo_total is None:
        resumo_total = {'sul': sum(x['sul'] for x in resumo_por_tema), 'norte': sum(x['norte'] for x in resumo_por_tema), 'total': len(registros)}

    from collections import defaultdict as _dd
    agg = _dd(lambda: {'pais': '', 'pais_en': '', 'total_registros': 0, 'valor_total': 0, 'por_origem': {}})
    for reg in registros:
        key = reg['pais_en']
        if not key: continue
        a = agg[key]
        a['pais'] = reg['pais']; a['pais_en'] = key
        a['total_registros'] += 1
        a['por_origem'][reg['tema']] = a['por_origem'].get(reg['tema'], 0) + 1

    return {'registros': registros, 'resumo_por_tema': resumo_por_tema,
            'resumo_total': resumo_total, 'por_pais': list(agg.values())}



def enriquecer_ppgs_bolsas(data):
    """Cruza os PPGs das bolsas (por código CAPES) com a lista de PPGs (nota, docentes, discentes)."""
    lista = (data.get('ppgs') or {}).get('lista') or []
    for e in lista:                       # garante código em listas antigas
        if not e.get('codigo'): e['codigo'] = codigo_do_ppg(e.get('ies'), e.get('unidade'), e.get('ppg'))
    info = {}
    for r in (data.get('bolsas') or {}).get('registros', []):
        cod = r.get('ppg_codigo')
        if not cod: continue
        ies_u = str(r.get('ies_sede') or '').strip().upper(); chave = cod + '|' + ies_u
        if chave in info: continue
        cands = [e for e in lista if e.get('codigo') == cod]
        e = next((x for x in cands if str(x.get('ies')).upper() == ies_u), cands[0] if cands else None)
        info[chave] = {'nota': e.get('nota'), 'docentes': e.get('docentes'), 'discentes': e.get('discentes'),
                       'unidade_ppg': e.get('unidade')} if e else None
    # a unidade da planilha de PPGs é a referência (o texto da coluna G às vezes vem sem a sigla)
    for r in (data.get('bolsas') or {}).get('registros', []):
        i = info.get((r.get('ppg_codigo') or '') + '|' + str(r.get('ies_sede') or '').strip().upper())
        if i and i.get('unidade_ppg'): r['ppg_unidade'] = i['unidade_ppg']
    data.setdefault('bolsas', {})['ppg_info'] = info
    return data

def main():
    if len(sys.argv) < 2:
        print("Uso: python3 atualizar_dashboard.py <planilha_controle.xlsx> [planilha_ppgs.xlsx] [planilha_parcerias.xlsx]")
        sys.exit(1)
    xlsx_path = sys.argv[1]
    data = extrair(xlsx_path)

    idx_path = pathlib.Path(__file__).parent / 'index.html'
    html = idx_path.read_text(encoding='utf-8')

    # Preserva os dados de PPGs e Parcerias já existentes no painel, a menos que uma planilha nova seja informada
    m = re.search(r"const DATA = (.*?);\n", html, flags=re.S)
    ppgs_atual = None
    parcerias_atual = None
    if m:
        try:
            atual = json.loads(m.group(1))
            ppgs_atual = atual.get('ppgs')
            parcerias_atual = atual.get('parcerias_prioritarias')
        except Exception:
            pass

    if len(sys.argv) >= 3:
        ppgs_novo = extrair_ppgs(sys.argv[2])
        if ppgs_novo:
            data['ppgs'] = ppgs_novo
            print("Dados de PPGs atualizados a partir de", sys.argv[2])
    elif ppgs_atual:
        data['ppgs'] = ppgs_atual

    if len(sys.argv) >= 4:
        parcerias_novo = extrair_parcerias(sys.argv[3])
        if parcerias_novo:
            data['parcerias_prioritarias'] = parcerias_novo
            print("Dados de Parcerias Prioritárias atualizados a partir de", sys.argv[3])
    elif parcerias_atual:
        data['parcerias_prioritarias'] = parcerias_atual

    enriquecer_ppgs_bolsas(data)
    html = re.sub(r"const DATA = .*?;\n", "const DATA = " + json.dumps(data, ensure_ascii=False) + ";\n", html, count=1, flags=re.S)
    idx_path.write_text(html, encoding='utf-8')
    print("Painel atualizado:", idx_path)
    print("Agora e so: git add . && git commit -m 'atualiza dados' && git push")


if __name__ == '__main__':
    main()
