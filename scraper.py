import requests # Faz a requisição do endereço a internet e obtém o conteúdo (HTML) da página
from bs4 import BeautifulSoup

import json

url = 'https://infosimples.com/vagas/desafio/stellarcraft/product.html'

pagina = requests.get(url)
pagina.raise_for_status()
soup = BeautifulSoup(pagina.text, 'html.parser')

produto = {}

# TITLE
produto['title'] = soup.select_one(
    'h1#product_title'
).get_text(strip=True)

# BRAND
produto['brand'] = soup.select_one(
    'div.product-brand'
).get_text(strip=True)

# CATEGORIES
categories = []

breadcrumb = soup.select('.breadcrumb-bar a')

for item in breadcrumb:
    categories.append(
        item.get_text(strip=True)
    )

produto['categories'] = categories

# DESCRIPTION
description_div = soup.select_one('#tab-description')

paragrafos = description_div.select('p')

description = ' '.join(
    p.get_text(strip=True)
    for p in paragrafos
)

produto['description'] = description

# SPECIFICATION
specification = []

tables = soup.select('table.specs-table')

for table in tables:
    rows = table.select('tr')

    for row in rows:
        cols = row.select('td')

        if len(cols) >= 2:
            specification.append({
                "label": cols[0].get_text(strip=True),
                "value": cols[1].get_text(strip=True)
            })

produto['specification'] = specification

# REVIEWS
reviews = []

review_items = soup.select('.review-card')

for review in review_items:
    name = review.select_one('.reviewer-name')

    date = review.select_one('.reviewer-date')

    score = len(
        review.select_one('.review-stars').get_text(strip=True)
    )

    text = review.select_one('.review-text')

    reviews.append({
        "name": name.get_text(strip=True),
        "date": date.get_text(strip=True),
        "score": score,
        "text": text.get_text(strip=True)
    })

produto['reviews'] = reviews

# REVIEWS_AVERAGE_SCORE
produto['review_average_score'] = float(
     soup.select_one('.avg-score').get_text(strip=True)
)

# SKUS
skus = []

sku_items = soup.select('.variant-btn')

for item in sku_items:
    name = item.select_one(".vname")

    current_price = item.get('data-price')
    if current_price:
        current_price = float(
            current_price
                .replace('R$', ' ')
                .replace('.', ' ')
                .replace(',','.')
                .replace(' ', '')
        )

    else:
        current_price = None
    
    old_price = item.get('data-old-price')
    if old_price:
        old_price = float(
            old_price
                .replace('R$', ' ')
                .replace('.', ' ')
                .replace(',','.')
                .replace(' ', '')
            )
        
    else:
        old_price = None

    available = 'unavailable' not in item.get('class', [])
 
    skus.append({
        'name': name.get_text(strip=True),
        'current_price': current_price,
        'old_price': old_price,
        'available': available
    })

produto['skus'] = skus

# URL
produto['url'] = url

# JSON
with open('produto.json', 'w', encoding='utf-8') as arquivo:
    json.dump(produto, arquivo, indent=4, ensure_ascii=False)