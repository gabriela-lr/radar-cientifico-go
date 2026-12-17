# 📡 Radar Científico: Ginecologia & Obstetrícia

Portal web interativo para monitoramento em tempo real de evidências científicas em **Ginecologia, Obstetrícia e Saúde da Mulher**, integrando buscas automatizadas em três das principais bases biomédicas globais e latino-americanas.

🔗 **Acesse o portal online:** [radar-cientifico-go.streamlit.app](https://radar-cientifico-go.streamlit.app)

---

## 🎯 Sobre o Projeto

Desenvolvido para otimizar a atualização clínica e a pesquisa acadêmica, o **Radar Científico** substitui buscas manuais repetitivas por um painel unificado e responsivo. A ferramenta utiliza **8 eixos temáticos híbridos** que combinam descritores controlados (**MeSH** e **DeCS trilíngues**) com termos livres, ampliando a precisão e a abrangência dos estudos recuperados.

## ✨ Funcionalidades

- **Integração Multi-base via API:** Consulta simultânea no **PubMed (NCBI)**, **Europe PMC** e **BVS (SciELO / LILACS)**.
- **8 Eixos Temáticos Estruturados:**
  1. Saúde da Mulher & GO (Geral)
  2. Assistência ao Parto & Nascimento
  3. Pré-Natal & Gestação de Alto Risco
  4. Puerpério & Aleitamento Materno
  5. Enfermagem Obstétrica & Obstetrícia (*Midwifery*)
  6. Ginecologia Clínica & Endócrina
  7. Oncologia Ginecológica & Rastreamento
  8. Saúde Sexual, Reprodutiva & Planejamento
- **Filtros Dinâmicos:** Refinamento por palavra-chave adicional, **Ano de Publicação** (de 6 meses a 5 anos ou todo o período), **Idiomas** (Inglês, Português e Espanhol) e **Base de Dados**.
- **Paginação e Feed em Tempo Real:** Controle do número de artigos por página (6 a 30 estudos) e feed lateral com as publicações mais recentes.
- **Pré-visualização de Resumos:** Expansão rápida do *abstract* e link direto para o artigo completo (DOI ou página da base).

## 🛠️ Tecnologias Utilizadas

- **Python**
- **Streamlit** (Frontend, layout responsivo e estilização customizada em CSS)
- **Biopython (Entrez)** (Comunicação com a API do PubMed)
- **Requests** (Consumo das APIs REST do Europe PMC e BVS/BIREME)
- **python-dateutil** (Cálculo dinâmico das janelas temporais)

## 📁 Estrutura do Repositório

```text
radar-cientifico-go/
├── .streamlit/
│   └── config.toml      # Tema visual personalizado do Streamlit
├── app.py               # Interface web, filtros, paginação e CSS/SVG
├── collector.py         # Motores de coleta e limpeza de dados das 3 APIs
├── requirements.txt     # Dependências Python do projeto
└── README.md            # Documentação do projeto
