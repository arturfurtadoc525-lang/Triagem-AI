import csv
from collections import defaultdict

# Nomes dos ficheiros de entrada e saída
input_file = 'articles.ris'
output_decided = 'artigos_com_decisao.csv'
output_triage = 'artigos_para_triagem.csv'

# Mapeamento das colunas finais desejadas no CSV
columns = ['ID do artigo', 'Titulo', 'Ano', 'J2', 'Tags', 'Resumo', 'Decisão tomada']

tag_mapping = {
    'AN': 'ID do artigo',
    'TI': 'Titulo',
    'Y1': 'Ano',
    'J2': 'J2',
    'AB': 'Resumo',
    'N1': 'Decisão tomada'
}

records_decided = []
records_triage = []
current_record = defaultdict(list)

def extract_decision_keyword(decision_text):
    """Extrai apenas a palavra-chave da decisão (Maybe, Excluded, Included)."""
    keywords = ["Maybe", "Excluded", "Included"]
    for keyword in keywords:
        if keyword in decision_text:
            return keyword
    return decision_text  # Se nenhuma palavra-chave encontrada, retorna o texto original

# Leitura e extração dos dados do ficheiro .ris
with open(input_file, 'r', encoding='utf-8') as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        
        if line.startswith('ER  -'):
            if current_record:
                # Verifica se a chave 'Decisão tomada' existe e se tem algum conteúdo
                if 'Decisão tomada' in current_record and current_record['Decisão tomada']:
                    decision_text = ' '.join(current_record['Decisão tomada'])
                    keyword = extract_decision_keyword(decision_text)
                    if keyword in ["Maybe", "Excluded", "Included"]:
                        # Substitui o texto completo pela palavra-chave
                        current_record['Decisão tomada'] = [keyword]
                        records_decided.append(current_record)
                    else:
                        records_triage.append(current_record)
                else:
                        records_triage.append(current_record)
                
                # Limpa o dicionário para o próximo registo
                current_record = defaultdict(list)
            continue
            
        if len(line) >= 6 and line[2:6] == '  - ':
            tag = line[0:2]
            value = line[6:].strip()
            
            if tag in tag_mapping:
                current_record[tag_mapping[tag]].append(value)
            elif tag == 'KW':
                current_record['Tags'].append(value)

# Função auxiliar para gerar os ficheiros .csv
def write_csv(filename, records):
    with open(filename, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=columns)
        writer.writeheader()
        
        for rec in records:
            row = {
                'ID do artigo': ' '.join(rec.get('ID do artigo', [])),
                'Titulo': ' '.join(rec.get('Titulo', [])),
                'Ano': ' '.join(rec.get('Ano', [])),
                'J2': ' '.join(rec.get('J2', [])),
                'Tags': ', '.join(rec.get('Tags', [])),
                'Resumo': ' '.join(rec.get('Resumo', [])),
                'Decisão tomada': ' '.join(rec.get('Decisão tomada', []))
            }
            writer.writerow(row)

# Geração dos dois ficheiros
write_csv(output_decided, records_decided)
write_csv(output_triage, records_triage)

print(f"Processo concluído!")
print(f"- {len(records_decided)} artigos guardados em '{output_decided}'")
print(f"- {len(records_triage)} artigos separados para triagem em '{output_triage}'")