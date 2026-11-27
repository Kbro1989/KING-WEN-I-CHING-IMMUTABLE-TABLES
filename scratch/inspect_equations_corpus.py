import json

with open("DATASETS/arxiv_html_corpus/2605.25821.json", "r", encoding="utf-8") as f:
    d = json.load(f)

eqs = d.get("equations", [])

for i, eq in enumerate(eqs):
    latex = eq.get("latex", "")
    mathml = eq.get("mathml", "")
    # Look for mathml id
    m_id = ""
    if 'id="' in mathml:
        m_id = mathml.split('id="')[1].split('"')[0]
    if "E" in m_id or len(latex) > 30:
        print(f"[{i}] id={m_id} len={len(latex)}")
        print(f"     latex: {latex}")
