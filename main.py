import json, sys
from core import calculate

def main():
    if len(sys.argv)!=2:
        print('Usage: python main.py input.json',file=sys.stderr); return 2
    try:
        with open(sys.argv[1],encoding='utf-8') as f: data=json.load(f)
        print(json.dumps(calculate(data),ensure_ascii=False,indent=2,allow_nan=False)); return 0
    except (ValueError,KeyError,TypeError,OSError,json.JSONDecodeError) as exc:
        print(f'Input error: {exc}',file=sys.stderr); return 2
if __name__=='__main__': raise SystemExit(main())
