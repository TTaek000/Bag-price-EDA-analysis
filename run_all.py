"""분석 파이프라인 실행: 파생변수 → 기초 분석 → 그래프.

입력: data/raw_input.csv (데이터 수집 단계에서 만든 시군구 원자료)
실행: python run_all.py
"""
import runpy
import sys
from pathlib import Path

SRC = Path(__file__).resolve().parent / "src"
sys.path.insert(0, str(SRC))

for step in ["derive.py", "describe.py", "figures.py"]:
    print(f"\n=== {step} ===")
    runpy.run_path(str(SRC / step), run_name="__main__")
