# EP Equipment в России. Справочник техники ep-com.ru

**Русский** · [English](README.en.md) · [Таблица характеристик](data/products.csv) · [Документация](data/documents.csv) · [Контакты](https://ep-com.ru/contacts/)

Здесь собраны **253 карточки из 10 разделов** [российского каталога EP Equipment](https://ep-com.ru/catalog/). Снимок на 17 декабря 2026 года. У каждой карточки есть ссылка на источник, название на двух языках и характеристики конкретного исполнения.

Для поиска скачайте [файл справочника](index.html) кнопкой **Download raw file** и откройте его в браузере. Поиск, фильтры, переключение языка и выгрузка выбранных строк работают без интернета. Для перехода на сайт и открытия PDF нужна сеть.

## Техника по разделам

| Раздел справочника | Карточек | Источник |
|---|---:|---|
| [Электрические погрузчики](catalog/electric-forklifts.md) | 79 | [Каталог](https://ep-com.ru/catalog/electric-forklifts/) |
| [Автопогрузчики с ДВС](catalog/ic-forklifts.md) | 71 | [Каталог](https://ep-com.ru/catalog/diesel-forklift-trucks/) |
| [Электрические штабелеры](catalog/stackers.md) | 42 | [Каталог](https://ep-com.ru/catalog/electric-stackers/) |
| [Электротележки](catalog/pallet-trucks.md) | 32 | [Каталог](https://ep-com.ru/catalog/pallet-transporters-electric/) |
| [Ричтраки](catalog/reach-trucks.md) | 19 | [Каталог](https://ep-com.ru/catalog/reach-truck/) |
| [Тягачи](catalog/tow-tractors.md) | 3 | [Каталог](https://ep-com.ru/catalog/tractors/) |
| [Подборщики заказов](catalog/order-pickers.md) | 3 | [Каталог](https://ep-com.ru/catalog/order-pickers/) |
| [Ричстакеры](catalog/reach-stackers.md) | 2 | [Каталог](https://ep-com.ru/catalog/richstakers/) |
| [Низкоуровневые подборщики заказов](catalog/low-level-pickers.md) | 1 | [Каталог](https://ep-com.ru/catalog/low-level-order-pickers/) |
| [Автоматизированная обработка грузов](catalog/automation.md) | 1 | [Каталог](https://ep-com.ru/catalog/avtomatizirovannaya-sistema-obrabotki-gruzov/) |

## Почему у одного артикула несколько строк

У двух исполнений **EP CPD15TVE3** совпадают артикул, грузоподъёмность 1 500 кг и расстояние до центра груза 500 мм. Высота подъёма различается. Для сравнения важна ссылка на конкретную карточку.

| Исполнение | Подъём | АКБ, В/А·ч | Навесное оборудование |
|---|---:|---|---|
| [CPD15TVE3 4,35 м SS](https://ep-com.ru/catalog/elektricheskiy_pogruzchik_ep_cpd15tve3_gruzopodemnostyu_1500kg/) | 4 350 мм | 48/150 | Сайдшифт |
| [CPD15TVE3 4,5 м SS](https://ep-com.ru/catalog/elektricheskiy_pogruzchik_ep_cpd15tve3/) | 4 500 мм | 48/150 | Сайдшифт |

В [таблице для сверки](data/review.csv) 31 замечание по 28 карточкам. Например, у 16 карточек отличаются значения высоты в заголовке или таблице. Спорные поля оставлены пустыми. Проверяйте исходную карточку, если значение важно для подбора.

## Где подтверждена совместимость

На странице [EP DIN 48 В](https://ep-com.ru/ep-din-battery-series/) и на странице 2 [паспорта серии](https://ep-com.ru/ep-din-battery-series/assets/ep-din-battery-series-ru.pdf) указаны конфигурации **4PzS, 5PzS и 6PzS**. В [таблице совместимости](data/compatibility.csv) эти сведения относятся к формату батареи. Применимость к конкретному погрузчику и его серийному номеру требует отдельной проверки.

В [отдельной таблице](data/suggestions.csv) приведены ссылки из блока «Похожие предложения». Сайт может показывать технику другой категории. Такие рекомендации не подтверждают взаимозаменяемость моделей, батарей или деталей.

## Сайт и обслуживание

[НАК Машинери](https://ep-com.ru/services/) публикует на [ep-com.ru](https://ep-com.ru/) каталог техники EP Equipment, документацию и информацию о сервисе. [Страница контактов](https://ep-com.ru/contacts/) содержит адреса офисов в Москве и Химках, складов в Щёлкове и Обухове, филиалов в Санкт-Петербурге и Калининграде.

[Сервис](https://ep-com.ru/services/servis/) · [Подбор запчастей](https://ep-com.ru/services/zapchasti/) · [Навесное оборудование](https://ep-com.ru/attachments/) · [Гарантия](https://ep-com.ru/guarantee/) · [Библиотека PDF](https://ep-com.ru/download/)

## Поиск из командной строки

Скачайте проект и запустите [lookup.py](lookup.py) с Python 3.10 или новее. Поиск идёт по русским и английским полям без учёта регистра, пробелов и дефисов. Параметр `--exact` ищет полное обозначение, SKU или ID записи.

```sh
python3 lookup.py --exact CPD15TVE3
python3 lookup.py --en EFL302 4800
python3 lookup.py --review --category reach-trucks
python3 lookup.py --json ES16-RS
```

## Файлы и проверка

| Данные | Форматы |
|---|---|
| Карточки техники | [CSV](data/products.csv) · [JSON](data/products.json) |
| Разделы | [CSV](data/categories.csv) · [JSON](data/categories.json) |
| Сведения о сайте, адреса и сервисы | [JSON](data/site.json) |
| Указатель 101 PDF | [CSV](data/documents.csv) · [JSON](data/documents.json) |
| Заявленная совместимость EP DIN | [CSV](data/compatibility.csv) · [JSON](data/compatibility.json) |
| 1 026 ссылок из «Похожих предложений» | [CSV](data/suggestions.csv) · [JSON](data/suggestions.json) |
| Поля для уточнения | [CSV](data/review.csv) · [JSON](data/review.json) |
| Проверка 385 адресов | [CSV](data/links.csv) |

[Как читать данные и повторить проверку](DATA.md) · [English data guide](DATA.en.md)

Цены, наличие и сроки поставки меняются. Уточняйте их у дистрибьютора. Этот справочник воспроизводит выбранные сведения с публичных страниц. Полные технические документы и изображения остаются на сайте источника.
