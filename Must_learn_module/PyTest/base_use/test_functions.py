"""
命名约定:
    1.测试文件名以test_*.py 或者 *_test.py 命名
    2.测试文件中的测试函数以 test_ 开头
    3. 类名以 Test 开头 不能有 __init__
"""
# 导入要测试的函数
from functions import add_func,divide_func

def test_add():
    assert add_func(1,2) == 3

def test_divide():
    assert divide_func(6,3) == 2

"""
pytest                      # 运行当前目录下所有测试
pytest -v                   # 显示详细结果
pytest test_calc.py         # 指定文件
pytest test_calc.py::test_add   # 指定函数
pytest -k "add"             # 名称包含 add 的测试
pytest -x                   # 遇到第一个失败就停止
pytest -s                   # 显示 print 输出
pytest --lf                 # 只重跑上次失败的
"""

# 异常测试
import pytest
def test_divide_by_zero():
    with pytest.raises(ValueError,match="除数不能为0"):
        divide_func(1,0)

# match 用正则表达式匹配异常信息 如果需要检查异常对象
def test_divide_by_zero_():
    with pytest.raises(ValueError) as exc_info:
        divide_func(1,0)
    assert "除数" in str(exc_info.value)

# 需要比较浮点数 需要使用 approx
def test_float():
    assert 0.1 + 0.2 == pytest.approx(0.3)


# 需要测试多组数据 需要使用装饰器进行参数化
@pytest.mark.parametrize("a,b,c",[
    (1,2,3),
    (0,0,0),
    (4,5,9),
    (-1,1,0),
    pytest.param(100,200,300,id="正数")# 每组数据会作为独立用例运行、独立报告。可以给用例起名
])
def test_add_(a,b,c):
    assert add_func(a,b) == c


# Fixture  Fixture 用来准备测试所需的资源（数据、连接、临时文件等），测试函数通过参数名直接使用
@pytest.fixture
def user():
    return {"name":"tom","age":20}

def test_user_name(user):
    assert user["name"] == "tom"

def test_user_age(user):
    assert user["age"] == 20












