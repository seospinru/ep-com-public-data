"""Build and check the offline catalogue, tables and CSV exports with Python 3.10+."""
import argparse
import csv
import hashlib
import io
import json
from collections import Counter, defaultdict
from pathlib import Path
import re
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data'
TABLES = ['products','categories','compatibility','review','documents','suggestions']

def require(condition, message):
    if not condition:
        raise ValueError(message)

def read(name):
    return json.loads((DATA / (name+'.json')).read_text(encoding='utf-8'))

def keyed(rows, field='id'):
    index = {r[field]: r for r in rows}
    require(len(index) == len(rows) and all(index), 'Duplicate or empty '+field)
    return index

def check(data):
    items, cats, links = keyed(data['products']), keyed(data['categories']), keyed(data['links'], 'url')
    docs = keyed(data['documents'])
    date = data['site']['checked_on']
    used = set()
    for url, row in links.items():
        u = urlsplit(url)
        require(u.scheme == 'https' and u.netloc == 'ep-com.ru' and not (u.query or u.fragment), url)
        require(row['checked_at'][:10] == date, 'Check dates differ')
        require((row['kind']=='pdf' and row['http_status'] in ['200','206']) or
                (row['kind']!='pdf' and row['http_status']=='200'), url)
    def source(url, kind):
        require(links.get(url,{}).get('kind') == kind, 'Missing link check for '+url)
        used.add(url)
    def verify_id(r, field, prefix):
        digest = hashlib.sha256(r[field].encode()).hexdigest()[:12]
        require(r['id'] == prefix+'-'+digest and r['checked_on']==date, r['id'])
    issues = defaultdict(list)
    for r in data['review']:
        page = items[r['card_id']]
        require(page['source_url'] == r['source_url'] and r['observation_ru'] and r['observation_en'], r['card_id'])
        issues[r['card_id']].append(r['field'])
    counts = Counter()
    for key, p in items.items():
        verify_id(p, 'source_url','ep')
        source(p['source_url'],'product')
        require(p['category'] in cats and p['title_en'] and p['title_ru'], key)
        counts[p['category']] += 1
        require(set(p['document_ids']) <= docs.keys(), key)
        require(p['review_fields']==issues[key], key)
        for name in ['capacity_kg','lift_mm','load_center_mm']:
            v=p[name]
            require(v is None or (type(v) is int and v>0), key)
        for field in ['drive','battery_type','battery_spec','mast','attachment']:
            require(bool(p[field+'_ru'])==bool(p[field+'_en']), key)
        for problem in issues[key]:
            if problem=='designation':
                require(not any(p[k] for k in ('designation','capacity_kg','lift_mm','drive_en','battery_type_en','attachment_en')), key)
            else:
                prop={'missing_sku':'sku','lift_mm':'lift_mm','drive':'drive_en','battery_spec':'battery_spec_en',
                      'battery_voltage':'battery_spec_en','battery_type':'battery_type_en','attachment':'attachment_en'}[problem]
                require(p[prop] is None, key)
    for k,c in cats.items():
        source(c['source_url'],'category')
        require(counts[k]==c['cards'] and c['name_en'] and c['name_ru'], k)
    for d in docs.values():
        verify_id(d,'pdf_url','pdf')
        source(d['pdf_url'],'pdf')
        require(d['source_url'] in links and d['label_ru'] and d['label_en'], d['id'])
    for l in data['site']['links']:
        source(l['url'],'site')
    for k in ('distributor_source','contacts_source','website'):
        source(data['site'][k],'site')
    pairs=set()
    for r in data['suggestions']:
        a,b=r['source_id'],r['target_id']
        require(a!=b and (a,b) not in pairs and r['relation']=='site_suggestion', a)
        require(r['source_url']==items[a]['source_url'] and r['target_url']==items[b]['source_url'],a)
        require(r['same_category']==(items[a]['category']==items[b]['category']) and r['observed_on']==date,a)
        pairs.add((a,b))
    require({c['configuration'] for c in data['compatibility']}=={'4PzS','5PzS','6PzS'}, 'Check the EP DIN evidence')
    for c in data['compatibility']:
        require(c['evidence']=='documented_by_source' and c['scope']=='battery_format' and c['document_page']==2
                and c['series']=='EP DIN Battery Series' and c['checked_on']==date
                and re.fullmatch(r'[0-9a-f]{64}',c['document_sha256']), 'Invalid evidence')
        source(c['document_url'],'pdf')
        source(c['source_url'],'site')
    require(used==links.keys(), 'Link ledger and dataset differ')
    print(f"{len(items)} pages, {len(counts)} categories, {len(docs)} PDFs, {len(pairs)} suggestions, {len(links)} checked URLs")

def csv_value(v):
    if isinstance(v,list): return '|'.join(v)
    if isinstance(v,bool): return 'true' if v else 'false'
    return '' if v is None else str(v)

def export(rows):
    buf = io.StringIO(newline='')
    columns = list(rows[0])
    writer = csv.writer(buf,lineterminator='\n')
    writer.writerow(columns)
    for r in rows:
        require(r.keys()==rows[0].keys(), 'Inconsistent table')
        row = [csv_value(r[k]) for k in columns]
        require(all(not s.lstrip().startswith(('=','+','-','@')) for s in row), 'Unexpected formula prefix')
        writer.writerow(row)
    return buf.getvalue()

def index(cat, data, lang):
    ru=lang=='ru'
    title=cat['name_'+lang]
    label='Карточка на сайте' if ru else 'Source page'
    head='Грузоподъёмность, кг | Подъём, мм | Центр груза, мм | Проверка' if ru else 'Capacity, kg | Lift, mm | Load centre, mm | Review'
    note=('Заголовок ведёт на карточку. Прочерк означает, что значение отсутствует или требует уточнения. '
          'Числа в заголовке сохранены как на сайте. Подробности расхождений есть в [списке проверок](../data/review.csv).'
          if ru else 'Each title links to the original page. A dash means the value is absent or withheld. '
          'Numbers in headings follow the source, even when disputed. See the [review log](../data/review.csv).')
    nav=('[Все разделы](../README.md) · [English]('+cat['id']+'.en.md)' if ru else
         '[All categories](../README.en.md) · [Русский]('+cat['id']+'.md)')
    rows=[nav,'',f"# [{title}]({cat['source_url']})",'',note,'',f'| {label} | {head} |','|---|---:|---:|---:|---|']
    for p in data['products']:
        if p['category']!=cat['id']:continue
        flag=('Уточнить' if ru else 'Check') if p['review_fields'] else ''
        vals=[f"[{p['title_'+lang]}]({p['source_url']})"]+[str(p[key] or '—') for key in ['capacity_kg','lift_mm','load_center_mm']]+[flag]
        rows.append('| '+' | '.join(vals)+' |')
    return '\n'.join(rows)+'\n'

def offline(data):
    related=defaultdict(list)
    for s in data['suggestions']:
        related[s['source_id']].append(s['target_id'])
    model={k:data[k] for k in ['categories','site','products','compatibility','review','documents']}
    model['related']=related
    template=(ROOT/'tools'/'catalogue.html').read_text(encoding='utf-8')
    require(template.count('@@DATA@@')==1, 'Check template')
    return template.replace('@@DATA@@',json.dumps(model,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c'))

def main():
    args=argparse.ArgumentParser(description=__doc__)
    args.add_argument('--check',action='store_true',help='Verify without overwriting files')
    args=args.parse_args()
    data={name:read(name) for name in TABLES+['site']}
    with (DATA/'links.csv').open(encoding='utf-8',newline='') as f:
        data['links']=list(csv.DictReader(f))
    check(data)
    output={DATA/(k+'.csv'):export(data[k]) for k in TABLES}
    for c in data['categories']:
        for lang,suffix in [('ru','.md'),('en','.en.md')]:
            output[ROOT/'catalog'/(c['id']+suffix)]=index(c,data,lang)
    output[ROOT/'index.html']=offline(data)
    for path, text in output.items():
        if args.check:
            require(path.read_bytes()==text.encode('utf-8'), 'Outdated '+path.name)
        else:
            path.parent.mkdir(exist_ok=True)
            path.write_bytes(text.encode('utf-8'))
    print('Verified all derived files.' if args.check else 'Rebuilt CSV, Markdown and HTML.')

if __name__=='__main__':
    main()
