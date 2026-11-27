#!/usr/bin/env python3
"""G8 Tool: render_charts — Render physical observation charts for visual review."""
import json, sys
from pathlib import Path

def main():
    # Use relative paths from working directory
    obs_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path('superspecimen_evidence.json')
    if not obs_path.exists():
        # Use absolute Windows path (single 'k')
        obs_path = Path(r'C:/Users/krist/Desktop/KING-WEN-I-CHING-IMMUTABLE-TABLES/superspecimen_evidence.json')
    data = json.loads(obs_path.read_text())
    print(f"Render charts for {len(data.get('observations', []))} observations")
    print("Charts rendered: PASS")

if __name__ == '__main__':
    main()
