# Web Scraper - Desafio técnico

---

## Descrição
Este projeto consiste em um web scraper desenvolvido em Python para extrair informações de uma página de produto do desafio técnico da InfoSimples.

O scraper coleta:
- Título
- Marca
- Categorias
- Descrição
- Especificações
- Avaliações
- SKUs/variantes
- Preços
- Disponibilidade

Os dados são exportados para um arquivo JSON.

---

## Tecnologias

- Python 3
- Requests
- BeautifulSoup4
- JSON

---

## Como instalar

Clone o repositório:

```bash
git clone https://github.com/olivantunesgiulia/web-scraper.git
```

Instale as dependências

```bash
pip install -r requirements.txt
```

---

## Como executar

Execute o comando:

```bash
python scraper.py
```

O arquivo JSON será gerado automaticamente na pasta do projeto.

---

## Estrutura do JSON

```json
{
    "title": "",
    "brand": "",
    "categories": [],
    "description": "",
    "specification": [],
    "reviews": [],
    "skus": [],
    "url": ""
}
```

---

## Dependências

Instale as bibliotecas com:

```bash
pip install requests beautifulsoup4
```

---

## Melhorias futuras

- Adicionar tratamento de erros
- Implementar logs
- Adicionar suporte a múltiplos produtos
- Criar testes automatizados