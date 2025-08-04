import pytest
import yaml
def add(a,b):
    return a+b;
#读取yaml数据
files=open("datayaml.yaml", "r", encoding="utf-8");
datax=yaml.load(files,Loader=yaml.FullLoader);
class TestAdd:
    @pytest.mark.parametrize("datas",datax)
    def test_adds(self,datas):
        assert add(datas['a'],datas['b'])==datas['c'];
#在终端生成html报告命令 pytest test-demo11-1.py --html=report/report.html
