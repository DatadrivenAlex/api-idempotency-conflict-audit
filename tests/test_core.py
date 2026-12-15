import copy, json, sys
from pathlib import Path
import pytest
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from core import calculate
SAMPLE=json.loads((Path(__file__).resolve().parents[1]/"example.json").read_text())

def test_tenant_isolation():
    r=calculate(SAMPLE); assert len(r['conflicts'])==1 and r['conflicts'][0]['tenant']=='t1'
def test_key_order_stable():
    x={'requests':[{'tenant':'t','key':'k','body':{'a':1,'b':2}},{'tenant':'t','key':'k','body':{'b':2,'a':1}}]}; assert calculate(x)['conflicts']==[]
def test_no_conflicts(): assert calculate({'requests':[]})['conflicts']==[]
def test_bad_key():
    d=copy.deepcopy(SAMPLE); d['requests'][0]['key']=''
    with pytest.raises(ValueError): calculate(d)
def test_nan_fails():
    d=copy.deepcopy(SAMPLE); d['requests'][0]['body']={'x':float('nan')}
    with pytest.raises(ValueError): calculate(d)
