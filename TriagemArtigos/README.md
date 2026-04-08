# 🩺 AI Medical Abstract Triage (Local LLM)

Um pipeline automatizado e 100% offline para triagem de artigos científicos médicos utilizando Inteligência Artificial Generativa Local (LLMs). 

Este projeto foi desenvolvido para analisar resumos (abstracts) da literatura médica, aplicando rigorosos critérios de inclusão e exclusão de forma autônoma, gerando saídas estruturadas em JSON.

## ✨ Principais Funcionalidades

* **Processamento 100% Local:** Não utiliza APIs externas pagas. Os dados dos pacientes e artigos nunca saem da sua máquina.
* **Extração Estruturada (JSON):** Utiliza engenharia de prompt avançada aliada a um limpador Regex para garantir que a saída da IA seja perfeitamente formatada para análise de dados.
* **Suporte a Múltiplos Modelos:** Arquitetura pronta para rodar torneios comparativos entre diferentes LLMs (ex: Llama 3.1 vs Qwen 2.5).
* **Few-Shot Prompting Dinâmico:** O sistema lê um arquivo de treino (`artigosTreino.csv`) e aprende o julgamento clínico do pesquisador antes de processar os novos dados.

## 🛠️ Tecnologias Utilizadas

* **Linguagem:** Python 3.13 (Jupyter Notebooks)
* **Motor de IA:** [Ollama](https://ollama.com/)
* **Modelos LLM:** Llama 3.1 (8B) / Qwen 2.5
* **Manipulação de Dados:** Pandas

## 📁 Estrutura do Projeto

A organização segue o padrão ouro para Ciência de Dados:

```text
Projetos/TriagemArtigos/
├── artigos/
│   ├── artigosTreino.csv       # Amostra com gabarito manual (Few-shot learning)
│   └── artigosTriagem.csv      # Base de dados bruta para análise
├── resultados/
│   └── triagem_finalizada.csv  # Output gerado pelo modelo com as decisões
├── .env                        # Variáveis de ambiente e configurações locais
├── triagem.ipynb               # Pipeline principal de processamento
├── teste.ipynb                 # Ambiente de experimentação e torneio de modelos
└── README.md                   # Documentação do projeto