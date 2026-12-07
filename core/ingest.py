import csv
from datetime import datetime


DATE_FIELD = 'opened'
STATUS_FIELD = 'status'
AMOUNT_FIELD = 'hours'
DONE_STATUS = 'закрыта'


def load_rows(config, dataset):
    filename = config['project_dir'] / config['datasets'][dataset]
    with filename.open('r', encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream, delimiter=';'))


def summarize(rows):
    total = 0.0
    done = 0
    for row in rows:
        datetime.strptime(row[DATE_FIELD], '%d.%m.%Y')
        total += float(row[AMOUNT_FIELD].replace(',', '.'))
        if row[STATUS_FIELD].strip().casefold() == DONE_STATUS:
            done += 1
    return len(rows), done, total
