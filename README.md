# pairwise-logistics-tracking-fsm

## 领域

应用开发

## 主题

物流轨迹订阅与状态机

## 说明

轨迹按承运商、状态按异常、刷新按增量。

## 目录

- `fullstack/__init__.py`
- `fullstack/logistics.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_logistics.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
