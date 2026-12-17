# -*- coding: utf-8 -*-
"""
Created on Mon Sep 28 13:32:37 2026

@author: gaabi
"""
import ssl
import re
import datetime
import requests
from Bio import Entrez

# Ignora restrições de certificados SSL locais no Windows/Anaconda
try:
    _create_unverified_https_context = ssl._create_unverified_context
except AttributeError:
    pass
else:
    ssl._create_default_https_context = _create_unverified_https_context

Entrez.email = "pesquisador.saude@gmail.com"
Entrez.tool = "RadarCientificoGO"

HEADERS_HTTP = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
    "Accept": "application/json"
}

def limpar_html(texto):
    """Remove tags HTML residuais (ex: <sup>, <i>, <b>) dos títulos e resumos."""
    if not texto:
        return ""
    limpo = re.sub(r"<[^>]+>", "", str(texto))
    return re.sub(r"\s+", " ", limpo).strip()

# -------------------------------------------------------------
# 1. COLETOR: PUBMED (NCBI)
# -------------------------------------------------------------
def fetch_pubmed_articles(query, max_results=15, start_date=None, language="all"):
    hoje = datetime.date.today()
    data_fim_str = hoje.strftime("%Y/%m/%d")
    full_query = f"({query})"
    
    # Filtro temporal travado até a data atual (evita ahead-of-print de anos futuros)
    if start_date:
        date_str = start_date.strftime("%Y/%m/%d")
        full_query += f' AND ("{date_str}"[Date - Publication] : "{data_fim_str}"[Date - Publication])'
    else:
        full_query += f' AND ("1900/01/01"[Date - Publication] : "{data_fim_str}"[Date - Publication])'
    
    lang_map = {
        "en": "english[Language]",
        "pt": "portuguese[Language]",
        "es": "spanish[Language]"
    }
    if language in lang_map:
        full_query += f" AND {lang_map[language]}"

    try:
        handle = Entrez.esearch(
            db="pubmed",
            term=full_query,
            sort="pub_date",
            retmax=max_results
        )
        record = Entrez.read(handle)
        handle.close()
        id_list = record.get("IdList", [])

        if not id_list:
            return []

        handle = Entrez.efetch(db="pubmed", id=id_list, retmode="xml")
        records = Entrez.read(handle)
        handle.close()

        articles = []
        for article in records.get("PubmedArticle", []):
            try:
                medline = article["MedlineCitation"]
                art_data = medline["Article"]
                title = limpar_html(art_data.get("ArticleTitle", "Sem título"))
                
                abstract_field = art_data.get("Abstract", {}).get("AbstractText", ["Resumo não disponível na base."])
                raw_abstract = " ".join([str(t) for t in abstract_field]) if isinstance(abstract_field, list) else str(abstract_field)
                abstract = limpar_html(raw_abstract)
                
                authors = []
                for author in art_data.get("AuthorList", []):
                    last = author.get("LastName", "")
                    fore = author.get("ForeName", "")
                    if last:
                        authors.append(f"{last} {fore}".strip())
                authors_str = ", ".join(authors[:4]) + ("..." if len(authors) > 4 else "")
                
                journal = limpar_html(art_data.get("Journal", {}).get("Title", "Periódico não informado"))
                pub_date = art_data.get("Journal", {}).get("JournalIssue", {}).get("PubDate", {})
                year = str(pub_date.get("Year", hoje.year))
                
                pmid = str(medline["PMID"])
                doi = ""
                for article_id in article.get("PubmedData", {}).get("ArticleIdList", []):
                    if article_id.attributes.get("IdType") == "doi":
                        doi = str(article_id)

                articles.append({
                    "source": "PubMed",
                    "title": title,
                    "abstract": abstract if abstract else "Resumo não disponível na base.",
                    "authors": authors_str if authors_str else "Autores não informados",
                    "journal": journal,
                    "year": year,
                    "link": f"https://doi.org/{doi}" if doi else f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/"
                })
            except Exception:
                continue

        return articles
    except Exception as e:
        print(f"[Erro PubMed]: {e}")
        return []

# -------------------------------------------------------------
# 2. COLETOR: EUROPE PMC
# -------------------------------------------------------------
def fetch_europe_pmc_articles(query, max_results=15, start_date=None, language="all"):
    hoje = datetime.date.today()
    data_fim_str = hoje.strftime("%Y-%m-%d")
    full_query = f"({query})"
    
    if start_date:
        date_str = start_date.strftime("%Y-%m-%d")
        full_query += f" AND PUB_DATE:[{date_str} TO {data_fim_str}]"
    else:
        full_query += f" AND PUB_DATE:[1900-01-01 TO {data_fim_str}]"
        
    lang_map = {
        "en": 'LANG:"eng"',
        "pt": 'LANG:"por"',
        "es": 'LANG:"spa"'
    }
    if language in lang_map:
        full_query += f" AND {lang_map[language]}"

    url = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"
    params = {
        "query": full_query,
        "sort": "P_PDATE_D desc",
        "format": "json",
        "pageSize": max_results,
        "resultType": "core"
    }
    try:
        response = requests.get(url, params=params, headers=HEADERS_HTTP, timeout=15)
        if response.status_code != 200:
            return []
            
        data = response.json()
        result_list = data.get("resultList", {}).get("result", [])
        
        articles = []
        for item in result_list:
            title = limpar_html(item.get("title", "Sem título"))
            abstract = limpar_html(item.get("abstractText", "Resumo não disponível na base."))
            authors = limpar_html(item.get("authorString", "Autores não informados"))
            journal = limpar_html(item.get("journalTitle", "Periódico não informado"))
            year = str(item.get("pubYear", hoje.year))
            doi = item.get("doi", "")
            pmid = item.get("pmid", "")
            
            link = f"https://doi.org/{doi}" if doi else (
                f"https://europepmc.org/article/MED/{pmid}" if pmid else "https://europepmc.org"
            )
            
            articles.append({
                "source": "Europe PMC",
                "title": title,
                "abstract": abstract if abstract else "Resumo não disponível na base.",
                "authors": authors,
                "journal": journal,
                "year": year,
                "link": link
            })
        return articles
    except Exception as e:
        print(f"[Erro Europe PMC]: {e}")
        return []

# -------------------------------------------------------------
# 3. COLETOR: BVS / SciELO / LILACS (BIREME / OPAS)
# -------------------------------------------------------------
def fetch_bvs_articles(query, max_results=15, start_date=None, language="all"):
    hoje = datetime.date.today()
    full_query = f"({query})"
    
    # Na BVS, o índice 'da' usa ano com 4 dígitos (ex: da:[2023 TO 2026])
    if start_date:
        ano_ini = start_date.year
        full_query += f" AND da:[{ano_ini} TO {hoje.year}]"
        
    if language in ["en", "pt", "es"]:
        full_query += f' AND la:"{language}"'

    url = "https://pesquisa.bvsalud.org/portal/api/search/"
    params = {
        "q": full_query,
        "output": "json",
        "count": max_results,
        "sort": "da:desc",
        "lang": "pt"
    }
    try:
        response = requests.get(url, params=params, headers=HEADERS_HTTP, timeout=18)
        if response.status_code != 200:
            return []
            
        data = response.json()
        docs = data.get("response", {}).get("docs", [])
        
        articles = []
        for doc in docs:
            title_raw = doc.get("ti", ["Sem título"])
            title_str = limpar_html(title_raw[0] if isinstance(title_raw, list) else title_raw)
            
            abstract_raw = doc.get("ab", ["Resumo não disponível na base."])
            abstract_str = limpar_html(abstract_raw[0] if isinstance(abstract_raw, list) else abstract_raw)
            
            authors = doc.get("au", [])
            authors_str = ", ".join(authors[:4]) + ("..." if len(authors) > 4 else "") if authors else "Autores não informados"
            
            journal_raw = doc.get("fo", ["Periódico não informado"])
            journal_str = limpar_html(journal_raw[0] if isinstance(journal_raw, list) else journal_raw)
            
            da_val = doc.get("da", [str(hoje.year)])
            da_str = da_val[0] if isinstance(da_val, list) else str(da_val)
            year = da_str[:4] if len(da_str) >= 4 else str(hoje.year)
            
            urls = doc.get("ur", [])
            link = urls[0] if urls else f"https://pesquisa.bvsalud.org/portal/resource/pt/{doc.get('id', '')}"
            
            db_list = doc.get("db", ["BVS"])
            db_source = db_list[0] if isinstance(db_list, list) and db_list else "BVS"

            articles.append({
                "source": f"BVS ({str(db_source).upper()})",
                "title": title_str,
                "abstract": abstract_str if abstract_str else "Resumo não disponível na base.",
                "authors": authors_str,
                "journal": journal_str,
                "year": year,
                "link": link
            })
        return articles
    except Exception as e:
        print(f"[Erro BVS/LILACS]: {e}")
        return []
