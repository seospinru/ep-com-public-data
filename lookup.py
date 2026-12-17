#!/usr/bin/env python3
"""Search the offline EP Equipment snapshot. Python 3.10+, standard library."""
import argparse
import json
import re
from pathlib import Path

DATA = Path(__file__).resolve().parent / 'data'

def read(name):
    return json.loads((DATA / (name + '.json')).read_text(encoding='utf-8'))

def norm(text):
    return re.sub(r'[\s‐‑–—-]+', '', text.casefold().replace('ё', 'е').replace(',', '.'))

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('terms', nargs='*', help='All terms must match')
    parser.add_argument('--en', action='store_true', help='English display')
    parser.add_argument('--json', action='store_true', help='Print complete bilingual records')
    parser.add_argument('--review', action='store_true', help='Only show pages with review flags')
    parser.add_argument('--category', choices=[c['id'] for c in read('categories')])
    parser.add_argument('--exact', action='store_true', help='Match a complete designation, SKU or page ID')
    args = parser.parse_args()
    if not any([args.terms,args.review,args.category]) or args.exact and not args.terms:
        parser.error('Enter a search term or a filter. Example: python3 lookup.py CPD15TVE3')
    found = []
    for p in read('products'):
        if args.category and p['category'] != args.category or args.review and not p['review_fields']:
            continue
        if args.exact:
            matches = norm(' '.join(args.terms)) in {norm(p[k] or '') for k in ('id','designation','sku')}
        else:
            fields = [norm(str(v)) for k,v in p.items() if v and not isinstance(v,list) and k not in ('source_url','checked_on')]
            matches = all(any(norm(term) in field for field in fields) for term in args.terms)
        if matches:
            found.append(p)
    if args.json:
        print(json.dumps(found, ensure_ascii=False, indent=2))
        return
    print('Matches' if args.en else 'Найдено',len(found))
    for p in found:
        print('\n'+p['title_en' if args.en else 'title_ru'])
        cap = p['capacity_kg'] or '—'
        lift = p['lift_mm'] or '—'
        print(f'Capacity {cap} kg | Lift {lift} mm' if args.en else f'Грузоподъёмность {cap} кг | Подъём {lift} мм')
        if p['review_fields']:
            print('Check source' if args.en else 'Нужна сверка', ', '.join(p['review_fields']))
        print(p['source_url'])

if __name__=='__main__':
    main()
