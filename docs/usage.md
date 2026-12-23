# OriginStar 使用文档

## 项目简介

OriginStar 是一个基于 Orca 的多智能体协作实验仓库，用于验证多 worker 并行开发与协作流程。

## 目录结构

```text
.
├── README.md          # 项目简介与文档入口
├── AGENTS.md          # Agent 团队分工与协作约定
├── greeting.py        # 问候模块，提供 greet(name) 函数
├── test_greeting.py   # greet 的单元测试
└── docs/
    └── usage.md       # 本文档
```

## `greet` 用法示例

公开接口：`greet(name: str) -> str`，返回 `Hello, <name>!`。

### 示例 1：基本调用

```python
from greeting import greet

print(greet("World"))
# Hello, World!
```

### 示例 2：在代码中拼接使用

```python
from greeting import greet

names = ["Alice", "Bob"]
messages = [greet(name) for name in names]
print(messages)
# ['Hello, Alice!', 'Hello, Bob!']
```

## 运行测试

在仓库根目录执行：

```bash
python -m unittest -v
```

测试文件为 `test_greeting.py`，会验证 `greet` 对多种输入的返回值。
