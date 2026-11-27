import csv
with open('DATASETS/handler_runtime_observation_ledger.csv', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for r in reader:
        print(f"{r['observation_id']:28} {r['paper_id']:12} {r['equation_id']:25} {r['verification_verdict']:16} {r['min_clearance_pt']:6}pt {r['clearance_status']:5}")

