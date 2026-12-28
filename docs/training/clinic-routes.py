"""Summarize one local, one-way origin-to-clinic travel scenario.

Run: python clinic-routes.py synthetic-routes.csv output.csv

Use synthetic IDs for practice. Keep approved research inputs and outputs in
a restricted workspace. This script never geocodes or calls a routing service.
Provide every origin paired with every clinic, including ineligible pairs.
Compare the IDs with your source lists first. The table cannot reveal an
entirely missing origin or clinic, or distinguish mixed routing scenarios.
"""
import argparse
import csv
import re
from decimal import Decimal
from pathlib import Path

INPUT = 'origin_id clinic_id eligible route_status route_seconds route_meters'.split()
OUTPUT = 'origin_id result clinic_id route_seconds route_meters drive_minutes drive_miles minute_band'.split()


def read_matrix(stream):
    reader = csv.reader(stream, strict=True)
    if next(reader, None) != INPUT:
        raise ValueError('Expected CSV header ' + ','.join(INPUT))
    matrix, clinics = {}, set()
    for row in reader:
        where = f'Line {reader.line_num}. '
        if len(row) != len(INPUT):
            raise ValueError(where + 'Expected six fields.')
        origin, clinic, eligible, status, seconds, meters = (v.strip() for v in row)
        if not all(re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_.-]*', v) for v in (origin, clinic)):
            raise ValueError(where + 'Use simple letter or number IDs without spaces.')
        routes = matrix.setdefault(origin, {})
        if clinic in routes:
            raise ValueError(where + 'Duplicate origin and clinic pair.')
        if eligible not in ('0', '1'):
            raise ValueError(where + 'Use 1 for eligible or 0 for ineligible.')
        if status == 'ok':
            if not all(re.fullmatch(r'[0-9]+(?:\.[0-9]+)?', v) for v in (seconds, meters)):
                raise ValueError(where + 'Supply nonnegative seconds and meters for an ok route.')
            seconds, meters = Decimal(seconds), Decimal(meters)
        elif status not in ('failed', 'unknown', 'unreachable'):
            raise ValueError(where + 'Expected ok, failed, unknown or unreachable.')
        elif seconds or meters:
            raise ValueError(where + 'Leave both measures blank unless the route is ok.')
        clinics.add(clinic)
        routes[clinic] = (eligible == '1', status, seconds, meters)
    if not matrix:
        raise ValueError('The matrix has no data rows.')
    if any(len(routes) != len(clinics) for routes in matrix.values()):
        raise ValueError('Missing pairs. Include each clinic for every origin, even if ineligible.')
    return matrix


def minute_band(seconds):
    # Compare the unrounded time against exact upper bounds in seconds.
    if seconds <= 1800:
        return '0_to_30'
    if seconds <= 3600:
        return 'over_30_to_60'
    if seconds <= 5400:
        return 'over_60_to_90'
    return 'over_90'


def summarize(origin, routes):
    candidates = [(s, m, clinic) for clinic, (eligible, status, s, m) in routes.items()
                  if eligible and status == 'ok']
    states = {status for eligible, status, _, _ in routes.values() if eligible}
    result = {'origin_id': origin}
    if not states:
        result['result'] = 'no_eligible'
    elif states & {'failed', 'unknown'}:
        # An unmeasured eligible route could beat the fastest known route.
        result['result'] = 'incomplete'
    elif not candidates:
        result['result'] = 'unreachable'
    else:
        seconds, meters, clinic = min(candidates)  # tie by route length, then clinic ID
        result.update(result='ok', clinic_id=clinic, route_seconds=seconds, route_meters=meters,
                      drive_minutes=f'{seconds / 60:.2f}',
                      drive_miles=f'{meters / Decimal("1609.344"):.2f}',
                      minute_band=minute_band(seconds))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('matrix', type=Path)
    parser.add_argument('output', type=Path, help='new CSV file')
    args = parser.parse_args()
    try:
        with args.matrix.open(encoding='utf-8-sig', newline='') as source:
            matrix = read_matrix(source)
        with args.output.open('x', encoding='utf-8', newline='') as output:
            writer = csv.DictWriter(output, fieldnames=OUTPUT)
            writer.writeheader()
            for origin in sorted(matrix):
                writer.writerow(summarize(origin, matrix[origin]))
    except FileExistsError:
        parser.error('Output already exists. Choose a new file name.')
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))


if __name__ == '__main__':
    main()
