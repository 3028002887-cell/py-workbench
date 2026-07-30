"""
一键生成 data/roadmap.json，包含所有知识点的详细描述和代码示例。
运行：python scripts/build_roadmap.py
"""
import json

ROADMAP = {
    "stages": [
        {
            "id": "stage-1",
            "name": "阶段一：基础语法",
            "icon": "🔤",
            "modules": [
                {
                    "id": "mod-1-1",
                    "name": "环境搭建与第一个程序",
                    "points": [
                        {
                            "id": "kp-1-1-1",
                            "name": "安装 Python 解释器",
                            "desc": (
                                "Python 是一门**解释型**语言，运行代码前需要安装解释器来执行 `.py` 文件。\n\n"
                                "**三种主流安装方式：**\n"
                                "1. 官网 [python.org](https://python.org) 下载安装包 → 最简单直接\n"
                                "2. 命令行包管理器 → `winget install Python.Python` (Win) 或 `brew install python` (Mac)\n"
                                "3. Anaconda 发行版 → 预装科学计算库，适合数据分析方向\n\n"
                                "> ⚠️ Windows 安装时务必勾选 **\"Add Python to PATH\"**，否则终端无法识别 `python` 命令。"
                            ),
                            "code": (
                                "# 安装完成后在终端验证版本\n"
                                "python --version\n"
                                "# Python 3.13.0\n\n"
                                "# 进入交互式解释器 (REPL)\n"
                                "python\n"
                                ">>> 2 + 3\n"
                                "5\n"
                                ">>> exit()"
                            ),
                        },
                        {
                            "id": "kp-1-1-2",
                            "name": "配置 VS Code 开发环境",
                            "desc": (
                                "VS Code 是当前最流行的 Python 编辑器，免费且扩展丰富。\n\n"
                                "**必装插件：**\n"
                                "- **Python** (ms-python.python)：语法高亮、智能提示、调试器\n"
                                "- **Pylance**：类型检查 + 更快的自动补全\n\n"
                                "**推荐设置：**\n"
                                "- `Ctrl+,` → 搜索 `format on save` → 开启（保存时自动格式化）\n"
                                "- 选择格式化工具：Black 或 autopep8\n"
                                "- `Ctrl+Shift+P` → `Python: Select Interpreter` 选择正确的 Python 版本"
                            ),
                            "code": (
                                "# 新建 test.py，点击右上角 ▶ 或按 Ctrl+F5 运行\n"
                                "name = input(\"请输入你的名字：\")\n"
                                "print(f\"欢迎 {name}，开始 Python 之旅！🐍\")"
                            ),
                        },
                        {
                            "id": "kp-1-1-3",
                            "name": "print() 函数与运行脚本",
                            "desc": (
                                "`print()` 是学习 Python 的第一站，但它远比看起来强大。\n\n"
                                "**三个核心参数：**\n"
                                "- `sep`：多个值之间的分隔符（默认空格）\n"
                                "- `end`：末尾追加的字符（默认换行 `\\n`）\n"
                                "- `file`：输出目标，可写入文件\n\n"
                                "**运行 Python 脚本的方式：**\n"
                                "1. `python 文件名.py` — 终端执行\n"
                                "2. VS Code 中按 `F5` 或点击运行按钮\n"
                                "3. 脚本第一行加 `#!/usr/bin/env python3`（Mac/Linux）后 `./文件名.py`"
                            ),
                            "code": (
                                "# 基本用法\n"
                                "print(\"Hello, World!\")\n\n"
                                "# sep — 修改分隔符\n"
                                "print(\"2024\", \"01\", \"15\", sep=\"-\")   # 2024-01-15\n\n"
                                "# end — 抑制换行\n"
                                "print(\"加载中\", end=\"...\")\n"
                                "print(\"完成！\")   # 加载中...完成！\n\n"
                                "# 输出到文件\n"
                                "with open(\"log.txt\", \"w\") as f:\n"
                                "    print(\"错误信息\", file=f)"
                            ),
                        },
                        {
                            "id": "kp-1-1-4",
                            "name": "input() 获取用户输入",
                            "desc": (
                                "`input()` 让程序从键盘读取用户的输入，返回**字符串**类型。\n\n"
                                "**关键点：**\n"
                                "- `input()` 会**阻塞**程序，等待用户按回车\n"
                                "- 返回值永远是 `str`，需要数字时必须用 `int()` / `float()` 转换\n"
                                "- 括号内可以写提示文字作为参数\n\n"
                                "**常见坑：**输入数字直接做运算会报错 — 因为 `\"5\" + 1` 是类型错误。"
                            ),
                            "code": (
                                "# 基本用法\n"
                                "name = input(\"你的名字：\")\n"
                                "print(f\"你好，{name}！\")\n\n"
                                "# ⚠ input() 返回字符串，要数字必须转换\n"
                                "age_str = input(\"你的年龄：\")\n"
                                "age = int(age_str)           # str → int\n"
                                "print(f\"明年你 {age + 1} 岁\")"
                            ),
                        },
                        {
                            "id": "kp-1-1-5",
                            "name": "注释与代码规范 (PEP8)",
                            "desc": (
                                "**注释**是写给人类看的说明，Python 解释器会忽略它们。\n\n"
                                "- 单行注释以 `#` 开头\n"
                                "- 多行注释用三个引号 `\"\"\"...\"\"\"`（本质是字符串，常被用作文档字符串 docstring）\n\n"
                                "**PEP8** 是 Python 官方编码风格指南，核心规则：\n"
                                "- 缩进用 4 个空格（不要混用 Tab）\n"
                                "- 每行不超过 79 字符（实际项目一般放宽到 120）\n"
                                "- 函数和类之间空两行\n"
                                "- `import` 每个模块单独一行"
                            ),
                            "code": (
                                "# 这是单行注释 —— 解释下面代码的意图\n\n"
                                "def greet(name):\n"
                                "    \"\"\"\n"
                                "    这是文档字符串 (docstring)\n"
                                "    用于描述函数的功能、参数和返回值\n"
                                "    \"\"\"\n"
                                "    return f\"Hello, {name}!\"  # 行尾注释也可以\n\n"
                                "# ⚠ 糟糕风格示范（不要学）：\n"
                                "# x=1;y=2;print(x+y)  ← 没空格、一行多条语句"
                            ),
                        },
                    ],
                },
                {
                    "id": "mod-1-2",
                    "name": "变量与数据类型",
                    "points": [
                        {
                            "id": "kp-1-2-1",
                            "name": "变量与命名规则",
                            "desc": (
                                "**变量** = 一个有名字的容器，用来存储数据。Python 是**动态类型**语言——声明变量时不需要指定类型。\n\n"
                                "**命名规则（硬性要求）：**\n"
                                "- 只能包含字母、数字、下划线，且不能以数字开头\n"
                                "- 大小写敏感：`name` 和 `Name` 是两个变量\n"
                                "- 不能使用 Python 关键字（`if`、`for`、`class` 等）\n\n"
                                "**命名建议（PEP8 风格）：**\n"
                                "- 普通变量用 `snake_case`：`user_name`、`max_count`\n"
                                "- 常量用 `UPPER_CASE`：`MAX_SIZE`、`PI`\n"
                                "- 见名知意：`d` 不如 `days`，`x` 不如 `user_count`"
                            ),
                            "code": (
                                "# Python 是动态类型——无需声明类型\n"
                                "name = \"Alice\"       # 字符串\n"
                                "age = 25              # 整数\n"
                                "height = 1.68         # 浮点数（小数）\n\n"
                                "# 变量可以随时赋新值，类型也可以变化\n"
                                "data = 100            # 现在是 int\n"
                                "data = \"hello\"        # 现在变成 str — 合法但不推荐"
                            ),
                        },
                        {
                            "id": "kp-1-2-2",
                            "name": "数字类型：int / float / complex",
                            "desc": (
                                "Python 内置三种数值类型：\n\n"
                                "| 类型 | 示例 | 说明 |\n"
                                "|------|------|------|\n"
                                "| `int` | `42`, `-7`, `0` | 任意精度整数（不会溢出！） |\n"
                                "| `float` | `3.14`, `-0.5`, `1e-3` | 双精度浮点（IEEE 754） |\n"
                                "| `complex` | `1+2j` | 复数，科学计算用 |\n\n"
                                "**常见操作：**`+` `-` `*` `/`（真除） `//`（整除） `%`（取余） `**`（幂运算）"
                            ),
                            "code": (
                                "# int — 任意大\n"
                                "big = 2 ** 100   # 1267650600228229401496703205376\n\n"
                                "# 除法区别\n"
                                "print(7 / 2)    # 3.5   — / 永远返回 float\n"
                                "print(7 // 2)   # 3     — // 向下取整\n"
                                "print(7 % 2)    # 1     — 取余数\n\n"
                                "# 浮点精度问题\n"
                                "print(0.1 + 0.2)  # 0.30000000000000004  ← 不是 bug，是 IEEE 754 特性"
                            ),
                        },
                        {
                            "id": "kp-1-2-3",
                            "name": "字符串 str 基本操作",
                            "desc": (
                                "**字符串**是 Python 中最常用的数据类型之一，用单引号 `'...'` 或双引号 `\"...\"` 包裹。\n\n"
                                "**三种引号形式：**\n"
                                "- 单引号 `'hello'` — 适合简短字符串\n"
                                "- 双引号 `\"hello\"` — 字符串内含单引号时方便\n"
                                "- 三引号 `\"\"\"...\"\"\"` — 多行字符串\n\n"
                                "**f-string（3.6+）**是最推荐的格式化方式：`f\"你好 {name}\"`。\n\n"
                                "**转义字符：**`\\n` 换行，`\\t` 制表，`\\\\` 反斜杠，`\\\"` 引号。"
                            ),
                            "code": (
                                "# 三种引号\n"
                                "s1 = 'I\\'m fine'        # 单引号中嵌单引号需转义\n"
                                "s2 = \"I'm fine\"         # 双引号更干净\n"
                                "s3 = \"\"\"第一行\n"
                                "第二行\"\"\"               # 三引号多行\n\n"
                                "# f-string（强烈推荐）\n"
                                "name = \"Bob\"\n"
                                "age = 20\n"
                                "print(f\"{name} 今年 {age} 岁\")  # Bob 今年 20 岁"
                            ),
                        },
                        {
                            "id": "kp-1-2-4",
                            "name": "列表 list 创建与索引",
                            "desc": (
                                "**列表** = 有序的可变容器，用 `[]` 创建，元素用逗号分隔。\n\n"
                                "**三大特性：**\n"
                                "1. **有序** — 元素的排列顺序是固定的\n"
                                "2. **可变** — 可以增删改元素\n"
                                "3. **可重复** — 同一个值可以出现多次\n\n"
                                "**索引规则：**\n"
                                "- 正向索引从 `0` 开始（第一个元素是 `[0]`）\n"
                                "- 反向索引从 `-1` 开始（最后一个元素是 `[-1]`）\n"
                                "- `list[开始:结束:步长]` 切片获取子列表"
                            ),
                            "code": (
                                "# 创建列表\n"
                                "fruits = [\"apple\", \"banana\", \"cherry\"]\n"
                                "mixed = [1, \"hello\", 3.14, True]    # 可混合类型\n\n"
                                "# 索引\n"
                                "print(fruits[0])     # apple  — 第一个\n"
                                "print(fruits[-1])    # cherry — 最后一个\n\n"
                                "# 切片 [开始:结束:步长]\n"
                                "nums = [0, 1, 2, 3, 4, 5]\n"
                                "print(nums[1:4])     # [1, 2, 3]  — 不含索引 4\n"
                                "print(nums[::2])     # [0, 2, 4]  — 每隔一个"
                            ),
                        },
                        {
                            "id": "kp-1-2-5",
                            "name": "元组 tuple 与不可变性",
                            "desc": (
                                "**元组** = 有序的**不可变**容器，用 `()` 创建。一旦创建就不能修改。\n\n"
                                "**什么时候用 tuple 而不是 list？**\n"
                                "- 数据不应被修改时（如坐标 `(x, y)`、RGB 颜色 `(255, 128, 0)`）\n"
                                "- 作为字典的 key（tuple 可哈希，list 不行）\n"
                                "- 函数返回多个值时自动打包为 tuple\n\n"
                                "**注意：**只有单个元素的元组必须加逗号：`(42,)` 才是 tuple，`(42)` 只是加了括号的 int。"
                            ),
                            "code": (
                                "# 创建元组\n"
                                "point = (3, 4)\n"
                                "rgb = (255, 128, 0)\n\n"
                                "# 单元素陷阱\n"
                                "t = (42,)    # 这才是 tuple\n"
                                "x = (42)     # 这是 int！括号只是分组  \n"
                                "print(type(t))  # <class 'tuple'>\n"
                                "print(type(x))  # <class 'int'>\n\n"
                                "# 不可变 — 这会报错\n"
                                "# point[0] = 5   # TypeError!"
                            ),
                        },
                        {
                            "id": "kp-1-2-6",
                            "name": "字典 dict 键值对操作",
                            "desc": (
                                "**字典**是 Python 最强大的数据结构之一——通过\"键\"快速查找\"值\"，类似现实中的字典（通过单词查释义）。\n\n"
                                "**核心特性：**\n"
                                "- 键值对存储（key → value），用 `{}` 创建\n"
                                "- **键必须可哈希**（字符串、数字、元组；列表不行）\n"
                                "- 查找速度极快（O(1) 时间复杂度）\n"
                                "- Python 3.7+ 字典保持插入顺序\n\n"
                                "**安全取值：**`d.get(key, default)` 比 `d[key]` 安全——key 不存在时返回默认值而不是报错。"
                            ),
                            "code": (
                                "# 创建字典\n"
                                "user = {\"name\": \"Alice\", \"age\": 25, \"city\": \"Beijing\"}\n\n"
                                "# 访问\n"
                                "print(user[\"name\"])          # Alice\n"
                                "print(user.get(\"phone\", \"无\"))  # 无 — 安全取值\n\n"
                                "# 增 / 改 / 删\n"
                                "user[\"email\"] = \"a@b.com\"     # 新增\n"
                                "user[\"age\"] = 26              # 修改\n"
                                "del user[\"city\"]              # 删除\n\n"
                                "# 遍历\n"
                                "for k, v in user.items():\n"
                                "    print(f\"{k}: {v}\")"
                            ),
                        },
                        {
                            "id": "kp-1-2-7",
                            "name": "集合 set 与去重运算",
                            "desc": (
                                "**集合** = 无序、**不重复**元素的容器，用 `{}` 或 `set()` 创建。\n\n"
                                "**核心用途：**\n"
                                "1. **去重** — 一行 `set(list)` 搞定\n"
                                "2. **集合运算** — 交集 `&`、并集 `|`、差集 `-`\n"
                                "3. **成员检查** — `x in my_set` 比列表快得多（O(1) vs O(n)）\n\n"
                                "**注意：**`{}` 是空字典！空集合必须用 `set()`。"
                            ),
                            "code": (
                                "# 去重\n"
                                "nums = [1, 2, 2, 3, 3, 3]\n"
                                "unique = set(nums)     # {1, 2, 3}\n\n"
                                "# 集合运算\n"
                                "a = {1, 2, 3}\n"
                                "b = {2, 3, 4}\n"
                                "print(a & b)  # {2, 3}  — 交集\n"
                                "print(a | b)  # {1, 2, 3, 4} — 并集\n"
                                "print(a - b)  # {1}  — 差集\n\n"
                                "# 快速成员检查\n"
                                "if 3 in a:\n"
                                "    print(\"找到了！\")  # 比 list 快很多"
                            ),
                        },
                        {
                            "id": "kp-1-2-8",
                            "name": "类型转换与 type() 判断",
                            "desc": (
                                "Python 中有丰富的类型转换函数，理解它们可以避免很多 bug。\n\n"
                                "**常用类型转换：**\n"
                                "- `int(\"42\")` → 42（字符串转整数）\n"
                                "- `float(\"3.14\")` → 3.14\n"
                                "- `str(100)` → \"100\"（数字转字符串）\n"
                                "- `list(\"abc\")` → [\"a\", \"b\", \"c\"]（可迭代对象转列表）\n\n"
                                "**判断类型：**`type(x)` 返回类型对象，`isinstance(x, t)` 更推荐（支持继承判断）。"
                            ),
                            "code": (
                                "# 类型转换\n"
                                "num = int(\"42\")          # str → int\n"
                                "text = str(3.14)         # float → str\n"
                                "chars = list(\"hello\")    # str → list: ['h','e','l','l','o']\n\n"
                                "# 判断类型\n"
                                "x = 10\n"
                                "print(type(x))           # <class 'int'>\n"
                                "print(isinstance(x, int))  # True  ← 推荐用法\n"
                                "print(isinstance(x, (int, float)))  # True ← 多类型检查"
                            ),
                        },
                    ],
                },
                {
                    "id": "mod-1-3",
                    "name": "运算符与表达式",
                    "points": [
                        {
                            "id": "kp-1-3-1",
                            "name": "算术运算符 (+, -, *, /, //, %, **)",
                            "desc": (
                                "Python 提供 7 种算术运算符，注意 `/` 和 `//` 的区别：\n\n"
                                "| 运算符 | 含义 | 示例 | 结果 |\n"
                                "|--------|------|------|------|\n"
                                "| `+` | 加 | `3 + 2` | `5` |\n"
                                "| `-` | 减 | `3 - 2` | `1` |\n"
                                "| `*` | 乘 | `3 * 2` | `6` |\n"
                                "| `/` | 真除 | `7 / 2` | `3.5` |\n"
                                "| `//`| 整除 | `7 // 2`| `3` |\n"
                                "| `%` | 取余 | `7 % 2` | `1` |\n"
                                "| `**`| 幂 | `2 ** 10`| `1024` |\n\n"
                                "**运算符优先级：**`**` > `* / // %` > `+ -`。不确定时加括号最安全。"
                            ),
                            "code": (
                                "# /  vs //\n"
                                "print(7 / 2)     # 3.5    — 真除法\n"
                                "print(7 // 2)    # 3      — 整除（向下取整）\n"
                                "print(-7 // 2)   # -4     — 注意！向下取整意味着 -4\n\n"
                                "# %  取余（模运算）\n"
                                "print(10 % 3)    # 1      — 判断奇偶：n % 2 == 0 为偶数\n\n"
                                "# ** 幂运算\n"
                                "print(2 ** 10)   # 1024\n"
                                "print(16 ** 0.5) # 4.0    — 开平方"
                            ),
                        },
                        {
                            "id": "kp-1-3-2",
                            "name": "比较运算符 (==, !=, >, <, >=, <=)",
                            "desc": (
                                "比较运算符用于比较两个值，结果总是布尔值 `True` 或 `False`。\n\n"
                                "**核心规则：**\n"
                                "- `==` 是**值相等**判断，`=` 是**赋值**——初学者最常见错误\n"
                                "- `!=` 表示\"不等于\"\n"
                                "- 字符串也可以比较大小（按 Unicode 码点逐字符比较）\n"
                                "- **链式比较：**Python 支持 `0 < x < 10`，等价于 `0 < x and x < 10`"
                            ),
                            "code": (
                                "# 基本比较\n"
                                "print(5 == 5)    # True\n"
                                "print(5 != 3)    # True\n"
                                "print(10 > 5)    # True\n\n"
                                "# ⚠ 常见错误：= 是赋值，== 才是比较\n"
                                "# if x = 5:  ← 报错！\n"
                                "# if x == 5: ← 正确\n\n"
                                "# 链式比较（Python 独有）\n"
                                "x = 7\n"
                                "print(0 < x < 10)  # True — 等价于 0 < x and x < 10"
                            ),
                        },
                        {
                            "id": "kp-1-3-3",
                            "name": "逻辑运算符 (and, or, not)",
                            "desc": (
                                "逻辑运算符用于组合多个条件。注意 Python 用的是**英文单词**而不是符号 `&&`、`||`。\n\n"
                                "**短路求值（重要！）：**\n"
                                "- `A and B`：A 为 False → 直接返回 False，**不执行 B**\n"
                                "- `A or B`：A 为 True → 直接返回 True，**不执行 B**\n\n"
                                "这个特性常用于**安全调用**：`if obj and obj.value > 0`——obj 为 None 时不会报错。"
                            ),
                            "code": (
                                "# 基本用法\n"
                                "age = 22\n"
                                "has_id = True\n"
                                "print(age >= 18 and has_id)   # True — 两个条件都满足\n"
                                "print(age < 18 or age > 60)   # False\n"
                                "print(not has_id)              # False — 取反\n\n"
                                "# 短路求值 → 安全调用\n"
                                "data = None\n"
                                "# if data and len(data) > 0:  ← 不会报错，短路保护了 len(None)"
                            ),
                        },
                        {
                            "id": "kp-1-3-4",
                            "name": "赋值运算符与复合赋值",
                            "desc": (
                                "赋值运算符 `=` 把右边的值\"绑定\"到左边的变量名。\n\n"
                                "**复合赋值** = 运算 + 赋值合二为一：`x += 5` 等价于 `x = x + 5`。\n\n"
                                "**多重赋值（Python 特色）：**\n"
                                "- `a, b = 1, 2` — 同时赋值\n"
                                "- `a, b = b, a` — 一行交换两个变量的值，无需临时变量！\n\n"
                                "**海象运算符 `:=`**（3.8+）：在表达式中同时赋值和取值。"
                            ),
                            "code": (
                                "# 复合赋值\n"
                                "count = 0\n"
                                "count += 1    # count = count + 1\n"
                                "count *= 2    # count = count * 2\n\n"
                                "# 多重赋值 —— Python 特色\n"
                                "x, y = 10, 20       # 同时赋值\n"
                                "x, y = y, x         # 一行交换！x=20, y=10\n\n"
                                "# 海象运算符 (3.8+)\n"
                                "# if (n := len(data)) > 10:  # 赋值 + 判断合一\n"
                                "#     print(f\"数据太长：{n} 条\")"
                            ),
                        },
                        {
                            "id": "kp-1-3-5",
                            "name": "成员运算符 (in, not in)",
                            "desc": (
                                "`in` 和 `not in` 检查一个值是否存在于容器中（字符串、列表、字典、集合等）。\n\n"
                                "**性能差异（面试常考）：**\n"
                                "- `x in list` — O(n)，需要遍历整个列表\n"
                                "- `x in set` — O(1)，哈希查找\n"
                                "- `x in dict` — O(1)，键查找\n\n"
                                "**字符串中的 in：**检查子串是否存在，非常常用。\n"
                                "**字典中的 in：**检查的是**键**，不是值。"
                            ),
                            "code": (
                                "# 字符串\n"
                                "print(\"py\" in \"python\")       # True — 子串检查\n\n"
                                "# 列表\n"
                                "fruits = [\"apple\", \"banana\"]\n"
                                "print(\"apple\" in fruits)        # True\n\n"
                                "# 字典 — 检查的是 key！\n"
                                "d = {\"name\": \"Alice\"}\n"
                                "print(\"name\" in d)   # True  — 键存在\n"
                                "print(\"Alice\" in d)  # False — 不检查 value！"
                            ),
                        },
                    ],
                },
                {
                    "id": "mod-1-4",
                    "name": "流程控制",
                    "points": [
                        {
                            "id": "kp-1-4-1",
                            "name": "if / elif / else 条件判断",
                            "desc": (
                                "**条件分支**让程序根据不同的条件执行不同的代码。\n\n"
                                "**结构：**`if` → `elif`（可选，可以多个）→ `else`（可选）\n"
                                "- `if` 必须有一个\n"
                                "- `elif` 可以有 0 到多个，按顺序检查，命中第一个为 True 的\n"
                                "- `else` 只在所有条件都为 False 时执行\n\n"
                                "**Python 的缩进决定代码块**，不像其他语言用 `{}`。缩进必须一致（4 个空格）。"
                            ),
                            "code": (
                                "score = 85\n\n"
                                "if score >= 90:\n"
                                "    grade = \"A\"\n"
                                "elif score >= 80:\n"
                                "    grade = \"B\"\n"
                                "elif score >= 60:\n"
                                "    grade = \"C\"\n"
                                "else:\n"
                                "    grade = \"D\"\n\n"
                                "print(f\"成绩等级：{grade}\")  # B"
                            ),
                        },
                        {
                            "id": "kp-1-4-2",
                            "name": "for 循环遍历序列",
                            "desc": (
                                "`for` 循环是 Python 中**最常用**的循环方式，它可以遍历任何\"可迭代\"对象。\n\n"
                                "**常用的可迭代对象：**list、tuple、str、dict、set、文件对象、range()。\n\n"
                                "**核心工具组合：**\n"
                                "- `range(n)` — 生成 0 到 n-1 的整数序列\n"
                                "- `range(start, stop, step)` — 自定义起止和步长\n"
                                "- `enumerate()` — 同时获取索引和值\n"
                                "- `zip()` — 并行遍历多个序列"
                            ),
                            "code": (
                                "# 遍历列表\n"
                                "for fruit in [\"apple\", \"banana\"]:\n"
                                "    print(fruit)\n\n"
                                "# range\n"
                                "for i in range(5):       # 0, 1, 2, 3, 4\n"
                                "    print(i)\n\n"
                                "# enumerate — 同时拿索引和值\n"
                                "names = [\"Alice\", \"Bob\"]\n"
                                "for idx, name in enumerate(names):\n"
                                "    print(f\"{idx}: {name}\")  # 0: Alice  1: Bob"
                            ),
                        },
                        {
                            "id": "kp-1-4-3",
                            "name": "while 循环与死循环",
                            "desc": (
                                "`while` 循环在条件为 True 时反复执行代码块。\n\n"
                                "**while vs for：**\n"
                                "- `for` — 已知循环次数，遍历一个集合\n"
                                "- `while` — 不知道循环次数，等某个条件变化\n\n"
                                "**死循环 `while True:`** 是合法且有用的写法（服务器监听、游戏主循环），但**必须**确保有 `break` 退出。"
                            ),
                            "code": (
                                "# while 基本用法\n"
                                "count = 0\n"
                                "while count < 5:\n"
                                "    print(count)\n"
                                "    count += 1          # ← 别忘了更新条件！\n\n"
                                "# while True + break（经典模式）\n"
                                "while True:\n"
                                "    cmd = input(\"输入 quit 退出：\")\n"
                                "    if cmd == \"quit\":\n"
                                "        break         # 退出循环"
                            ),
                        },
                        {
                            "id": "kp-1-4-4",
                            "name": "break / continue / pass",
                            "desc": (
                                "三个控制循环流程的关键字，各自用途完全不同：\n\n"
                                "| 关键字 | 作用 |\n"
                                "|--------|------|\n"
                                "| `break` | **跳出**整个循环 |\n"
                                "| `continue` | **跳过**当次迭代，进入下一次 |\n"
                                "| `pass` | **占位**，什么都不做 |\n\n"
                                "`pass` 也常用于定义空函数、空类（\"我先占个坑，待会再实现\"）。"
                            ),
                            "code": (
                                "# break — 找到目标就退出\n"
                                "for num in [1, 3, 5, 7, 9]:\n"
                                "    if num == 5:\n"
                                "        print(\"找到了！\")\n"
                                "        break\n\n"
                                "# continue — 跳过偶数\n"
                                "for i in range(10):\n"
                                "    if i % 2 == 0:\n"
                                "        continue          # 跳过偶数\n"
                                "    print(i)              # 只打印奇数\n\n"
                                "# pass — 占位\n"
                                "def todo():\n"
                                "    pass   # 以后再实现"
                            ),
                        },
                        {
                            "id": "kp-1-4-5",
                            "name": "列表推导式",
                            "desc": (
                                "**列表推导式**是 Python 的标志性语法——用一行代码生成列表，读起来像自然语言。\n\n"
                                "**写法：**`[表达式 for 变量 in 可迭代对象 if 条件]`\n\n"
                                "**优点：**简洁、高效（C 级别实现，比 for + append 快）\n"
                                "**注意：**不要嵌套超过 2 层，否则可读性急剧下降。复杂的逻辑还是用普通 for 循环。"
                            ),
                            "code": (
                                "# 基本推导式\n"
                                "squares = [x**2 for x in range(10)]\n"
                                "# [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]\n\n"
                                "# 带条件过滤\n"
                                "evens = [x for x in range(20) if x % 2 == 0]\n\n"
                                "# 字典推导式 & 集合推导式\n"
                                "d = {x: x**2 for x in range(5)}     # {0:0, 1:1, 2:4, 3:9, 4:16}\n"
                                "s = {x % 3 for x in range(10)}      # {0, 1, 2} 自动去重"
                            ),
                        },
                        {
                            "id": "kp-1-4-6",
                            "name": "zip() 与 enumerate() 遍历技巧",
                            "desc": (
                                "这是两个非常实用的内置函数，让你写出更 Pythonic 的循环。\n\n"
                                "**`enumerate(iterable, start=0)`**：返回 `(索引, 元素)` 元组。\n"
                                "- 终于可以扔掉 `range(len(list))` 了！\n\n"
                                "**`zip(*iterables)`**：把多个可迭代对象\"拉链\"配对。\n"
                                "- 长度不一致时以最短的为准\n"
                                "- `zip(*zipped)` 可以反向解压缩\n"
                                "- 配合 `dict()` 可以快速创建字典"
                            ),
                            "code": (
                                "# enumerate — 别再写 range(len())\n"
                                "items = [\"a\", \"b\", \"c\"]\n"
                                "for i, val in enumerate(items, start=1):\n"
                                "    print(f\"{i}. {val}\")    # 1. a  2. b  3. c\n\n"
                                "# zip — 并行遍历\n"
                                "names = [\"Alice\", \"Bob\"]\n"
                                "scores = [95, 87]\n"
                                "for name, score in zip(names, scores):\n"
                                "    print(f\"{name}: {score}\")\n\n"
                                "# zip + dict 快速建字典\n"
                                "d = dict(zip(names, scores))  # {'Alice': 95, 'Bob': 87}"
                            ),
                        },
                    ],
                },
                {
                    "id": "mod-1-5",
                    "name": "函数",
                    "points": [
                        {
                            "id": "kp-1-5-1",
                            "name": "函数定义 def 与调用",
                            "desc": (
                                "**函数** = 一段**有名字的、可复用的**代码块。定义用 `def` 关键字。\n\n"
                                "**为什么用函数？**\n"
                                "1. **DRY**（Don't Repeat Yourself）——避免重复代码\n"
                                "2. **分而治之**——把大问题拆成小问题\n"
                                "3. **可测试性**——每个函数可以独立测试\n\n"
                                "**Python 函数特点：**\n"
                                "- 不需要声明返回类型\n"
                                "- `return` 可以返回任意对象，无 `return` 默认返回 `None`"
                            ),
                            "code": (
                                "# 定义\n"
                                "def greet(name):\n"
                                "    \"\"\"返回问候语\"\"\"\n"
                                "    return f\"Hello, {name}!\"\n\n"
                                "# 调用\n"
                                "msg = greet(\"World\")\n"
                                "print(msg)  # Hello, World!\n\n"
                                "# 无 return → 返回 None\n"
                                "def say_hi():\n"
                                "    print(\"Hi!\")\n"
                                "result = say_hi()\n"
                                "print(result)  # None"
                            ),
                        },
                        {
                            "id": "kp-1-5-2",
                            "name": "参数：位置参数、默认值、关键字参数",
                            "desc": (
                                "Python 函数参数非常灵活，三种传参方式可以混合使用：\n\n"
                                "1. **位置参数** — 按顺序传递，最常用\n"
                                "2. **默认参数** — `def f(name=\"world\")`，不传时用默认值\n"
                                "3. **关键字参数** — `f(name=\"Alice\", age=20)`，指定参数名，顺序无关\n\n"
                                "**陷阱：**默认参数的值在函数**定义时**只计算一次！不要用可变对象（`[]`、`{}`）做默认值。"
                            ),
                            "code": (
                                "def introduce(name, age=18, city=\"Beijing\"):\n"
                                "    print(f\"{name}, {age}岁, 来自{city}\")\n\n"
                                "introduce(\"Alice\")                          # 用默认值\n"
                                "introduce(\"Bob\", 25)                        # 位置参数\n"
                                "introduce(\"Carol\", city=\"Shanghai\")        # 关键字参数\n\n"
                                "# ⚠ 经典陷阱——永远不要这样写：\n"
                                "# def bad(lst=[]):  ← 每次调用共享同一个列表！\n"
                                "# 正确写法：\n"
                                "def good(lst=None):\n"
                                "    if lst is None:\n"
                                "        lst = []"
                            ),
                        },
                        {
                            "id": "kp-1-5-3",
                            "name": "*args 与 **kwargs 可变参数",
                            "desc": (
                                "当你不确定会传多少个参数时：\n\n"
                                "- **`*args`**：接收任意数量的**位置**参数，打包成**元组**\n"
                                "- **`**kwargs`**：接收任意数量的**关键字**参数，打包成**字典**\n\n"
                                "变量名 `args` 和 `kwargs` 只是约定，`*names` 和 `**options` 也可以。\n\n"
                                "**解包（unpacking）：**调用时 `func(*list)` 把列表展开为位置参数。"
                            ),
                            "code": (
                                "# *args — 接收多个位置参数\n"
                                "def sum_all(*args):\n"
                                "    return sum(args)\n\n"
                                "print(sum_all(1, 2, 3, 4))  # 10\n\n"
                                "# **kwargs — 接收多个关键字参数\n"
                                "def print_info(**kwargs):\n"
                                "    for k, v in kwargs.items():\n"
                                "        print(f\"{k}: {v}\")\n\n"
                                "print_info(name=\"Alice\", age=25)\n\n"
                                "# 解包调用\n"
                                "nums = [1, 2, 3]\n"
                                "print(*nums)  # 1 2 3 — 等同于 print(1, 2, 3)"
                            ),
                        },
                        {
                            "id": "kp-1-5-4",
                            "name": "return 返回值与多返回值",
                            "desc": (
                                "`return` 从函数中返回结果并结束函数执行。\n\n"
                                "**Python 可以\"返回多个值\"** —— 实际上是返回一个**元组**。\n"
                                "```python\n"
                                "def get_coord():\n"
                                "    return 10, 20\n"
                                "x, y = get_coord()  # 自动解包\n"
                                "```\n\n"
                                "**没有 return 的函数返回 `None`**，这在 Python 中是合法的，但在链式调用时容易出错。"
                            ),
                            "code": (
                                "def divide(a, b):\n"
                                "    if b == 0:\n"
                                "        return None, \"除数不能为零\"   # 错误提前返回\n"
                                "    return a / b, None\n\n"
                                "result, error = divide(10, 2)\n"
                                "if error:\n"
                                "    print(f\"错误：{error}\")\n"
                                "else:\n"
                                "    print(f\"结果：{result}\")  # 5.0\n\n"
                                "# 多返回值本质是元组\n"
                                "def coords():\n"
                                "    return 3, 4          # 实际返回 (3, 4)\n"
                                "x, y = coords()"
                            ),
                        },
                        {
                            "id": "kp-1-5-5",
                            "name": "作用域：local / global / nonlocal",
                            "desc": (
                                "**LEGB 规则**——Python 按这个顺序查找变量：\n"
                                "1. **L**ocal — 函数内部\n"
                                "2. **E**nclosing — 外层函数（闭包）\n"
                                "3. **G**lobal — 模块全局\n"
                                "4. **B**uilt-in — Python 内置\n\n"
                                "**在函数内修改全局变量**需要用 `global` 声明（但尽量避免这样做！用参数和返回值更好）。\n"
                                "**闭包中修改外层变量**用 `nonlocal`。"
                            ),
                            "code": (
                                "x = \"global\"           # 全局变量\n\n"
                                "def outer():\n"
                                "    x = \"outer\"        # 外层函数的局部变量\n"
                                "    def inner():\n"
                                "        nonlocal x      # 声明要修改外层的 x\n"
                                "        x = \"inner\"\n"
                                "    inner()\n"
                                "    print(x)           # inner\n\n"
                                "def modify_global():\n"
                                "    global x            # 声明要修改全局的 x\n"
                                "    x = \"modified\""
                            ),
                        },
                        {
                            "id": "kp-1-5-6",
                            "name": "lambda 匿名函数",
                            "desc": (
                                "`lambda` 创建一个**一次性**的、**不需要名字**的小函数。\n\n"
                                "**语法：**`lambda 参数: 返回值`（只能有一个表达式，不能有语句）\n\n"
                                "**最常用场景：**\n"
                                "- `sorted(list, key=lambda x: x.age)` — 按对象的某个属性排序\n"
                                "- `map(lambda x: x*2, nums)` — 快速转换\n"
                                "- `filter(lambda x: x>0, nums)` — 快速过滤\n\n"
                                "**注意：**lambda 只适合简单逻辑。超过一行？写正常的 `def`。"
                            ),
                            "code": (
                                "# sorted + lambda\n"
                                "users = [{\"name\": \"Bob\", \"age\": 30}, {\"name\": \"Alice\", \"age\": 25}]\n"
                                "users.sort(key=lambda u: u[\"age\"])\n"
                                "print(users)  # Alice 在前\n\n"
                                "# map + lambda\n"
                                "nums = [1, 2, 3, 4]\n"
                                "doubled = list(map(lambda x: x * 2, nums))  # [2, 4, 6, 8]\n\n"
                                "# filter + lambda\n"
                                "evens = list(filter(lambda x: x % 2 == 0, nums))  # [2, 4]"
                            ),
                        },
                    ],
                },
                {
                    "id": "mod-1-6",
                    "name": "数据结构进阶操作",
                    "points": [
                        {
                            "id": "kp-1-6-1",
                            "name": "字符串常用方法 (split/join/strip/replace)",
                            "desc": (
                                "字符串方法是日常编程中使用频率最高的 API 之一。\n\n"
                                "| 方法 | 作用 | 示例 |\n"
                                "|------|------|------|\n"
                                "| `split(sep)` | 按分隔符拆成列表 | `\"a,b\".split(\",\")` → `[\"a\",\"b\"]` |\n"
                                "| `join(iterable)` | 用字符串连接列表 | `\",\".join([\"a\",\"b\"])` → `\"a,b\"` |\n"
                                "| `strip()` | 去除首尾空白 | `\" hi \".strip()` → `\"hi\"` |\n"
                                "| `replace(old, new)` | 替换子串 | `\"abc\".replace(\"b\",\"x\")` → `\"axc\"` |\n\n"
                                "**split 和 join 是一对逆操作**，处理 CSV、日志格式时特别常用。"
                            ),
                            "code": (
                                "# split — 字符串 → 列表\n"
                                "csv = \"apple,banana,cherry\"\n"
                                "items = csv.split(\",\")     # ['apple', 'banana', 'cherry']\n\n"
                                "# join — 列表 → 字符串\n"
                                "result = \" | \".join(items)  # 'apple | banana | cherry'\n\n"
                                "# strip / replace\n"
                                "s = \"  hello world  \"\n"
                                "print(s.strip())            # 'hello world'\n"
                                "print(s.replace(\"world\", \"Python\"))  # '  hello Python  '"
                            ),
                        },
                        {
                            "id": "kp-1-6-2",
                            "name": "列表方法 (append/pop/sort/slice)",
                            "desc": (
                                "列表是最常用的数据结构，掌握这些方法事半功倍。\n\n"
                                "| 方法 | 作用 | 是否修改原列表 |\n"
                                "|------|------|:--:|\n"
                                "| `append(x)` | 末尾添加一个元素 | ✅ |\n"
                                "| `extend(iter)` | 末尾扩展多个元素 | ✅ |\n"
                                "| `pop(i)` | 移除并返回索引 i 的元素（默认最后一个） | ✅ |\n"
                                "| `insert(i, x)` | 在索引 i 处插入 | ✅ |\n"
                                "| `remove(x)` | 移除第一个值为 x 的元素 | ✅ |\n"
                                "| `sort()` | 原地排序 | ✅ |\n"
                                "| `sorted(lst)` | 返回新排序列表 | ❌（原列表不变） |"
                            ),
                            "code": (
                                "nums = [3, 1, 4, 1, 5]\n\n"
                                "# 增\n"
                                "nums.append(9)        # [3, 1, 4, 1, 5, 9]\n\n"
                                "# 删\n"
                                "last = nums.pop()     # last=9, nums=[3, 1, 4, 1, 5]\n"
                                "first = nums.pop(0)   # first=3, nums=[1, 4, 1, 5]\n\n"
                                "# 排序\n"
                                "nums.sort()           # [1, 1, 4, 5] — 原地排序\n"
                                "new = sorted(nums, reverse=True)  # [5, 4, 1, 1] — 新列表"
                            ),
                        },
                        {
                            "id": "kp-1-6-3",
                            "name": "字典方法 (get/items/keys/values)",
                            "desc": (
                                "字典方法让你优雅地处理键值数据。\n\n"
                                "**三大访问方式：**\n"
                                "- `d[key]` — 直接访问，key 不存在会报 KeyError\n"
                                "- `d.get(key, default)` — 安全访问，key 不存在返回 default\n"
                                "- `d.setdefault(key, default)` — 如果 key 不存在就设置默认值\n\n"
                                "**遍历字典的三种视图：**\n"
                                "- `d.keys()` — 所有键\n"
                                "- `d.values()` — 所有值\n"
                                "- `d.items()` — (键, 值) 元组列表"
                            ),
                            "code": (
                                "user = {\"name\": \"Alice\", \"age\": 25}\n\n"
                                "# 安全访问\n"
                                "phone = user.get(\"phone\", \"N/A\")  # N/A — 不会报错\n\n"
                                "# setdefault — 惰性初始化\n"
                                "counter = {}\n"
                                "for word in [\"a\", \"b\", \"a\"]:\n"
                                "    counter.setdefault(word, 0)\n"
                                "    counter[word] += 1\n"
                                "# {'a': 2, 'b': 1}\n\n"
                                "# 遍历\n"
                                "for k, v in user.items():\n"
                                "    print(f\"{k} → {v}\")"
                            ),
                        },
                        {
                            "id": "kp-1-6-4",
                            "name": "切片操作 [start:stop:step]",
                            "desc": (
                                "**切片**是 Python 最优雅的特性之一，适用于 list、tuple、str 等序列类型。\n\n"
                                "**语法：**`sequence[开始:结束:步长]`\n"
                                "- `start`：起始索引（包含），默认 0\n"
                                "- `stop`：结束索引（**不包含**），默认末尾\n"
                                "- `step`：步长，默认 1，负数表示反向\n\n"
                                "**经典技巧：**\n"
                                "- `s[::-1]` — 反转序列\n"
                                "- `s[::2]` — 每隔一个取一个\n"
                                "- `s[-3:]` — 取最后 3 个"
                            ),
                            "code": (
                                "s = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]\n\n"
                                "print(s[2:5])     # [2, 3, 4]  — 索引 2 到 4\n"
                                "print(s[:3])      # [0, 1, 2]  — 前 3 个\n"
                                "print(s[-3:])     # [7, 8, 9]  — 最后 3 个\n"
                                "print(s[::2])     # [0, 2, 4, 6, 8] — 隔一个取\n"
                                "print(s[::-1])    # [9, 8, ..., 0] — 反转！\n\n"
                                "# 字符串也可以用切片\n"
                                "text = \"Hello, World!\"\n"
                                "print(text[::-1])  # !dlroW ,olleH"
                            ),
                        },
                        {
                            "id": "kp-1-6-5",
                            "name": "sorted() 排序与 key 参数",
                            "desc": (
                                "Python 的排序非常强大，核心是 `key` 参数。\n\n"
                                "**sorted() vs .sort()：**\n"
                                "- `sorted(lst)` — 返回**新**列表，原列表不变（可用于任何可迭代对象）\n"
                                "- `lst.sort()` — **原地**排序，列表被修改，返回 None\n\n"
                                "**key 参数**是精髓：传入一个函数，排序时按函数返回值比较而不是原始值。\n"
                                "- `key=len` — 按长度排序\n"
                                "- `key=str.lower` — 忽略大小写排序\n"
                                "- `key=lambda x: x[\"age\"]` — 按字典某字段排序"
                            ),
                            "code": (
                                "# sorted vs sort\n"
                                "nums = [3, 1, 4, 1, 5]\n"
                                "new = sorted(nums)    # 新列表 [1, 1, 3, 4, 5]\n"
                                "nums.sort()           # 原地修改，返回 None\n\n"
                                "# key 参数的威力\n"
                                "words = [\"Python\", \"a\", \"hello\", \"code\"]\n"
                                "words.sort(key=len)           # 按长度排序\n\n"
                                "users = [{\"n\": \"Bob\", \"a\": 30}, {\"n\": \"Alice\", \"a\": 25}]\n"
                                "users.sort(key=lambda u: u[\"a\"])  # 按年龄排序"
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "id": "stage-2",
            "name": "阶段二：进阶编程",
            "icon": "⚙️",
            "modules": [
                {
                    "id": "mod-2-1",
                    "name": "异常处理",
                    "points": [
                        {
                            "id": "kp-2-1-1",
                            "name": "try / except 捕获异常",
                            "desc": (
                                "**异常** = 程序运行时的错误。Python 用 `try/except` 来\"抓住\"错误，防止程序崩溃。\n\n"
                                "**基本结构：**\n"
                                "```python\n"
                                "try:\n"
                                "    可能出错的代码\n"
                                "except 异常类型 as e:\n"
                                "    出错后执行的代码\n"
                                "```\n\n"
                                "**关键原则：**\n"
                                "- 只捕获你**知道如何处理**的异常\n"
                                "- 不要用空 `except:` 吞掉所有异常（会隐藏 bug）\n"
                                "- `except Exception` 比裸 `except:` 好（不会捕获 Ctrl+C 等系统退出信号）"
                            ),
                            "code": (
                                "# 基本异常捕获\n"
                                "try:\n"
                                "    num = int(input(\"输入数字：\"))\n"
                                "    print(10 / num)\n"
                                "except ValueError:\n"
                                "    print(\"请输入有效的数字！\")\n"
                                "except ZeroDivisionError:\n"
                                "    print(\"不能除以 0！\")"
                            ),
                        },
                        {
                            "id": "kp-2-1-2",
                            "name": "else / finally 子句",
                            "desc": (
                                "`try` 可以搭配 `else` 和 `finally` 实现更精细的控制：\n\n"
                                "- **`else`**：在 try 块**没有发生异常时**执行\n"
                                "- **`finally`**：**无论如何都会执行**（常用于释放资源：关闭文件、释放锁等）\n\n"
                                "执行顺序：`try` →（无异常→`else`）→ `finally`。"
                            ),
                            "code": (
                                "def read_config(path):\n"
                                "    try:\n"
                                "        f = open(path, encoding=\"utf-8\")\n"
                                "    except FileNotFoundError:\n"
                                "        print(f\"配置文件 {path} 不存在，使用默认配置\")\n"
                                "        return {}\n"
                                "    else:\n"
                                "        # 没有任何异常才执行\n"
                                "        return json.load(f)\n"
                                "    finally:\n"
                                "        # 无论如何都会关闭文件\n"
                                "        f.close()"
                            ),
                        },
                        {
                            "id": "kp-2-1-3",
                            "name": "常见异常类型 (ValueError, TypeError...)",
                            "desc": (
                                "了解常见异常类型能帮你更快定位问题：\n\n"
                                "| 异常 | 触发场景 |\n"
                                "|------|----------|\n"
                                "| `ValueError` | 类型对但值不对（如 `int(\"abc\")`） |\n"
                                "| `TypeError` | 操作不支持的类型（如 `\"a\" + 1`） |\n"
                                "| `KeyError` | 字典访问不存在的键 |\n"
                                "| `IndexError` | 列表索引越界 |\n"
                                "| `AttributeError` | 对象没有这个属性 |\n"
                                "| `FileNotFoundError` | 文件不存在 |\n"
                                "| `ImportError` | 导入模块失败 |\n\n"
                                "**调试技巧：**`print(type(x))` 和 `print(dir(x))` 是排查类型/属性问题的利器。"
                            ),
                            "code": (
                                "# ValueError — 类型对但值不对\n"
                                "# int(\"abc\")  → ValueError\n\n"
                                "# TypeError — 操作不兼容的类型\n"
                                "# \"hello\" + 5  → TypeError\n\n"
                                "# KeyError — 字典键不存在\n"
                                "d = {\"a\": 1}\n"
                                "# d[\"b\"]  → KeyError\n"
                                "d.get(\"b\", 0)   # ← 用 get 避免 KeyError\n\n"
                                "# IndexError — 列表越界\n"
                                "lst = [1, 2, 3]\n"
                                "# lst[5]  → IndexError"
                            ),
                        },
                        {
                            "id": "kp-2-1-4",
                            "name": "raise 主动抛出异常",
                            "desc": (
                                "`raise` 让你主动触发异常，用于：\n"
                                "1. **参数校验** — 输入不合法时立即报错\n"
                                "2. **标识未实现** — `raise NotImplementedError`\n"
                                "3. **重新抛出** — `raise`（无参数）在 except 块中把捕获的异常原样抛出\n\n"
                                "**最佳实践：**越早报错越好——在函数入口处校验参数，而不是让错误传播到深层。"
                            ),
                            "code": (
                                "def set_age(age):\n"
                                "    if not isinstance(age, int):\n"
                                "        raise TypeError(f\"age 必须是 int，收到 {type(age)}\")\n"
                                "    if age < 0 or age > 150:\n"
                                "        raise ValueError(f\"age 范围是 0~150，收到 {age}\")\n"
                                "    print(f\"年龄设置为 {age}\")\n\n"
                                "# 重新抛出\n"
                                "try:\n"
                                "    set_age(-5)\n"
                                "except ValueError:\n"
                                "    print(\"记录日志...\")\n"
                                "    raise   # 记录后继续向上抛出"
                            ),
                        },
                        {
                            "id": "kp-2-1-5",
                            "name": "自定义异常类",
                            "desc": (
                                "当内置异常不够用时，可以定义自己的异常类。只需继承 `Exception`。\n\n"
                                "**命名约定：**以 `Error` 结尾（如 `PaymentError`、`ValidationError`）。\n\n"
                                "**为什么自定义？**\n"
                                "- 语义更清晰：`raise InsufficientBalanceError` 比 `raise ValueError` 更好懂\n"
                                "- 方便精准捕获：`except InsufficientBalanceError` 只捕获你的业务异常\n"
                                "- 可以携带额外信息：在 `__init__` 中保存上下文数据"
                            ),
                            "code": (
                                "class PaymentError(Exception):\n"
                                "    \"\"\"支付相关异常基类\"\"\"\n"
                                "    pass\n\n"
                                "class InsufficientBalanceError(PaymentError):\n"
                                "    def __init__(self, balance, amount):\n"
                                "        self.balance = balance\n"
                                "        self.amount = amount\n"
                                "        super().__init__(\n"
                                "            f\"余额不足！余额 {balance}，需要 {amount}\"\n"
                                "        )\n\n"
                                "# 使用\n"
                                "# raise InsufficientBalanceError(100, 500)"
                            ),
                        },
                    ],
                },
                {
                    "id": "mod-2-2",
                    "name": "文件操作与 IO",
                    "points": [
                        {
                            "id": "kp-2-2-1",
                            "name": "open() 与文件模式 (r/w/a/b)",
                            "desc": (
                                "`open()` 是 Python 文件操作的入口，返回一个文件对象。\n\n"
                                "**文件模式（mode）：**\n"
                                "| 模式 | 含义 | 文件不存在时 |\n"
                                "|------|------|:--:|\n"
                                "| `'r'` | 只读 | ❌ 报错 |\n"
                                "| `'w'` | 只写（覆盖） | ✅ 创建 |\n"
                                "| `'a'` | 追加写入 | ✅ 创建 |\n"
                                "| `'x'` | 新建（排他） | ❌ 报错 |\n"
                                "| `'b'` | 二进制模式 | — |\n\n"
                                "**组合：**`'rb'` 读二进制文件，`'w'` 写文本，`'a+'` 追加+读。"
                            ),
                            "code": (
                                "# 写文件\n"
                                "with open(\"data.txt\", \"w\", encoding=\"utf-8\") as f:\n"
                                "    f.write(\"第一行\\n\")\n"
                                "    f.write(\"第二行\\n\")\n\n"
                                "# 读文件\n"
                                "with open(\"data.txt\", \"r\", encoding=\"utf-8\") as f:\n"
                                "    content = f.read()           # 一次性读全部\n"
                                "    # lines = f.readlines()      # 读成列表\n"
                                "print(content)\n\n"
                                "# 追加\n"
                                "with open(\"data.txt\", \"a\", encoding=\"utf-8\") as f:\n"
                                "    f.write(\"追加的内容\\n\")"
                            ),
                        },
                        {
                            "id": "kp-2-2-2",
                            "name": "with 上下文管理器读写文件",
                            "desc": (
                                "`with` 语句是文件操作的最佳实践——它保证文件在代码块结束后**自动关闭**。\n\n"
                                "**为什么不用手动 `.close()`？**\n"
                                "1. 容易忘记关闭 → 资源泄露\n"
                                "2. 发生异常时可能跳过 close\n"
                                "3. `with` 在异常时也会自动关闭\n\n"
                                "**原理：**`with` 调用对象的 `__enter__` 和 `__exit__` 方法，这就是\"上下文管理器协议\"。\n\n"
                                "**逐行读取大文件：**\n"
                                "```python\n"
                                "with open('huge.log') as f:\n"
                                "    for line in f:  # 逐行迭代，不一次性加载到内存\n"
                                "        print(line)\n"
                                "```"
                            ),
                            "code": (
                                "# with 是文件操作的标准写法\n"
                                "with open(\"test.txt\", \"w\", encoding=\"utf-8\") as f:\n"
                                "    f.write(\"Hello\")\n"
                                "# 缩进结束后文件自动关闭，无需 f.close()\n\n"
                                "# 逐行处理大文件（内存友好）\n"
                                "with open(\"large_file.txt\", encoding=\"utf-8\") as f:\n"
                                "    for line in f:\n"
                                "        if \"ERROR\" in line:\n"
                                "            print(line.strip())"
                            ),
                        },
                        {
                            "id": "kp-2-2-3",
                            "name": "JSON 文件读写 (json 模块)",
                            "desc": (
                                "JSON 是数据交换的事实标准。Python 的 `json` 模块提供了 4 个核心函数：\n\n"
                                "| 函数 | 方向 |\n"
                                "|------|------|\n"
                                "| `json.dumps(obj)` | Python 对象 → JSON 字符串 |\n"
                                "| `json.loads(str)` | JSON 字符串 → Python 对象 |\n"
                                "| `json.dump(obj, f)` | 写入文件 |\n"
                                "| `json.load(f)` | 从文件读取 |\n\n"
                                "**常用参数：**`ensure_ascii=False` 让中文正常显示，`indent=2` 格式化输出。"
                            ),
                            "code": (
                                "import json\n\n"
                                "# Python dict → JSON 字符串\n"
                                "user = {\"name\": \"张三\", \"age\": 25}\n"
                                "text = json.dumps(user, ensure_ascii=False, indent=2)\n"
                                "print(text)  # {\"name\": \"张三\", \"age\": 25}\n\n"
                                "# 写入 JSON 文件\n"
                                "with open(\"config.json\", \"w\", encoding=\"utf-8\") as f:\n"
                                "    json.dump(user, f, ensure_ascii=False, indent=2)\n\n"
                                "# 从文件读取\n"
                                "with open(\"config.json\", encoding=\"utf-8\") as f:\n"
                                "    data = json.load(f)\n"
                                "    print(data[\"name\"])  # 张三"
                            ),
                        },
                        {
                            "id": "kp-2-2-4",
                            "name": "CSV 文件处理 (csv 模块)",
                            "desc": (
                                "CSV 是最常见的表格数据格式。Python 内置 `csv` 模块处理起来非常方便。\n\n"
                                "**读 CSV：**\n"
                                "- `csv.reader(f)` — 基础读取，每行是个 list\n"
                                "- `csv.DictReader(f)` — 把第一行当表头，每行是 dict，推荐！\n\n"
                                "**写 CSV：**\n"
                                "- `csv.writer(f)` — 写 list\n"
                                "- `csv.DictWriter(f, fieldnames=...)` — 写 dict\n\n"
                                "**注意：**`newline=''` 参数在 Windows 上必须加，否则会多空行。"
                            ),
                            "code": (
                                "import csv\n\n"
                                "# 写入 CSV\n"
                                "with open(\"users.csv\", \"w\", newline=\"\", encoding=\"utf-8\") as f:\n"
                                "    writer = csv.DictWriter(f, fieldnames=[\"name\", \"age\"])\n"
                                "    writer.writeheader()\n"
                                "    writer.writerow({\"name\": \"Alice\", \"age\": 25})\n"
                                "    writer.writerow({\"name\": \"Bob\", \"age\": 30})\n\n"
                                "# 读取 CSV （DictReader 最方便）\n"
                                "with open(\"users.csv\", encoding=\"utf-8\") as f:\n"
                                "    for row in csv.DictReader(f):\n"
                                "        print(f\"{row['name']}, {row['age']}岁\")"
                            ),
                        },
                        {
                            "id": "kp-2-2-5",
                            "name": "pathlib 现代化路径操作",
                            "desc": (
                                "`pathlib` 是 Python 3.4+ 引入的现代化路径处理库，比 `os.path` 更优雅。\n\n"
                                "**核心类：`Path`**\n"
                                "- `Path('a/b/c')` — 创建路径对象（跨平台，自动处理 `/` 和 `\\`）\n"
                                "- `p / 'subdir' / 'file.txt'` — 用 `/` 拼接路径\n"
                                "- `p.read_text()` / `p.write_text()` — 一行读写文件\n"
                                "- `p.exists()` / `p.is_file()` / `p.mkdir()` — 路径操作\n\n"
                                "**建议：**新项目全部用 `pathlib`，它是未来的标准。"
                            ),
                            "code": (
                                "from pathlib import Path\n\n"
                                "# 创建路径\n"
                                "data_dir = Path(\"data\")\n"
                                "config = data_dir / \"config.json\"   # 用 / 拼接\n\n"
                                "# 一行读写\n"
                                "content = config.read_text(encoding=\"utf-8\")\n"
                                "config.write_text(\"{}\", encoding=\"utf-8\")\n\n"
                                "# 路径操作\n"
                                "if not data_dir.exists():\n"
                                "    data_dir.mkdir()          # 创建目录\n"
                                "print(config.suffix)         # .json\n"
                                "print(config.stem)           # config"
                            ),
                        },
                    ],
                },
                {
                    "id": "mod-2-3",
                    "name": "面向对象编程 (OOP)",
                    "points": [
                        {
                            "id": "kp-2-3-1",
                            "name": "类 class 与对象实例化",
                            "desc": (
                                "**类 (class)** = 蓝图 / 模板，**对象 (object)** = 根据蓝图创建的实例。\n\n"
                                "**核心理念：**把**数据**（属性）和**操作数据的方法**（函数）封装在一起。\n\n"
                                "```python\n"
                                "class Dog:        # 类 — 狗的概念\n"
                                "    pass\n"
                                "my_dog = Dog()    # 对象 — 一只具体的狗\n"
                                "```\n\n"
                                "**`self`** = 指向实例本身的引用，类中每个方法的第一个参数必须是 `self`（约定俗成，不一定要叫 self 但建议遵守）。"
                            ),
                            "code": (
                                "class Dog:\n"
                                "    \"\"\"狗类\"\"\"\n"
                                "    def __init__(self, name, breed):\n"
                                "        self.name = name       # 实例属性\n"
                                "        self.breed = breed\n\n"
                                "    def bark(self):\n"
                                "        print(f\"{self.name}：汪汪！\")\n\n"
                                "# 实例化\n"
                                "dog1 = Dog(\"旺财\", \"金毛\")\n"
                                "dog2 = Dog(\"小白\", \"萨摩耶\")\n"
                                "dog1.bark()   # 旺财：汪汪！"
                            ),
                        },
                        {
                            "id": "kp-2-3-2",
                            "name": "__init__ 构造方法与 self",
                            "desc": (
                                "`__init__` 是**构造方法**（初始化方法），在创建对象时自动调用。\n\n"
                                "**工作流程：**\n"
                                "1. `Dog(\"旺财\")` → Python 创建一个空对象\n"
                                "2. 自动调用 `__init__(self, \"旺财\")`\n"
                                "3. `self` 指向这个新对象，`self.name = \"旺财\"` 设置属性\n\n"
                                "**`__init__` vs 其他语言中的构造函数：**\n"
                                "不是真正的构造器（`__new__` 才是），但 99% 的场景你只需要 `__init__`。"
                            ),
                            "code": (
                                "class Student:\n"
                                "    def __init__(self, name, score=0):\n"
                                "        self.name = name\n"
                                "        self.score = score\n"
                                "        self.id = id(self)  # 自动生成唯一 ID\n\n"
                                "    def show(self):\n"
                                "        print(f\"{self.name}: {self.score}分\")\n\n"
                                "s1 = Student(\"小明\", 85)\n"
                                "s2 = Student(\"小红\")       # score 用默认值 0\n"
                                "s1.show()  # 小明: 85分"
                            ),
                        },
                        {
                            "id": "kp-2-3-3",
                            "name": "实例属性 vs 类属性",
                            "desc": (
                                "**实例属性：**在 `__init__` 中通过 `self.xxx` 定义——每个对象各自拥有。\n"
                                "**类属性：**在类体中直接定义——所有对象**共享**同一份。\n\n"
                                "**关键陷阱：**\n"
                                "```python\n"
                                "class Dog:\n"
                                "    tricks = []         # ← 类属性，所有狗共享一个列表！\n"
                                "```\n"
                                "给可变类属性赋值 `obj.attr = value` 会创建实例属性覆盖类属性，但 `obj.attr.append(x)` 会修改共享的那个。"
                            ),
                            "code": (
                                "class Dog:\n"
                                "    species = \"犬科\"     # 类属性 — 所有狗共享\n\n"
                                "    def __init__(self, name):\n"
                                "        self.name = name   # 实例属性 — 每只狗不同\n\n"
                                "d1 = Dog(\"旺财\")\n"
                                "d2 = Dog(\"小白\")\n"
                                "print(d1.species)  # 犬科\n"
                                "print(d2.species)  # 犬科\n"
                                "Dog.species = \"Canidae\"   # 修改类属性，所有实例都变\n"
                                "print(d1.species)  # Canidae"
                            ),
                        },
                        {
                            "id": "kp-2-3-4",
                            "name": "继承与 super()",
                            "desc": (
                                "**继承**让子类自动获得父类的属性和方法，实现代码复用。\n\n"
                                "**`super()`** 用于调用父类的方法——尤其在重写 `__init__` 时需要先初始化父类。\n\n"
                                "**多继承：**Python 支持多继承，用 **MRO**（方法解析顺序，C3 线性化）决定调用顺序。\n"
                                "可以用 `ClassName.__mro__` 查看。\n\n"
                                "**组合优于继承：**GoF 设计模式的核心原则——能用组合（has-a）就别继承（is-a）。"
                            ),
                            "code": (
                                "class Animal:\n"
                                "    def __init__(self, name):\n"
                                "        self.name = name\n\n"
                                "    def speak(self):\n"
                                "        return \"...\"\n\n"
                                "class Cat(Animal):          # Cat 继承 Animal\n"
                                "    def __init__(self, name, color):\n"
                                "        super().__init__(name)  # 调用父类 __init__\n"
                                "        self.color = color\n\n"
                                "    def speak(self):           # 重写父类方法\n"
                                "        return f\"{self.name}：喵喵！\"\n\n"
                                "cat = Cat(\"小咪\", \"橘色\")\n"
                                "print(cat.speak())  # 小咪：喵喵！"
                            ),
                        },
                        {
                            "id": "kp-2-3-5",
                            "name": "多态与鸭子类型",
                            "desc": (
                                "**多态** = 同一个方法名，不同类的对象表现出不同的行为。\n\n"
                                "**鸭子类型（Duck Typing）**是 Python 多态的核心：\n"
                                "> \"如果它走路像鸭子，叫像鸭子，那它就是鸭子。\"\n\n"
                                "Python 不检查类型，只检查对象**有没有那个方法**。这比严格的接口/抽象类更灵活，但也需要更好的测试覆盖。\n\n"
                                "**`hasattr(obj, 'method')`** 可以在调用前检查方法是否存在。"
                            ),
                            "code": (
                                "class Duck:\n"
                                "    def speak(self):\n"
                                "        return \"嘎嘎\"\n\n"
                                "class Dog:\n"
                                "    def speak(self):\n"
                                "        return \"汪汪\"\n\n"
                                "class Car:\n"
                                "    def speak(self):\n"
                                "        return \"嘀嘀\"\n\n"
                                "# 鸭子类型 — 不关心类型，只关心有没有 speak()\n"
                                "def make_sound(animal):\n"
                                "    print(animal.speak())\n\n"
                                "for obj in [Duck(), Dog(), Car()]:\n"
                                "    make_sound(obj)  # 嘎嘎 汪汪 嘀嘀"
                            ),
                        },
                        {
                            "id": "kp-2-3-6",
                            "name": "魔术方法 (__str__, __repr__, __len__)",
                            "desc": (
                                "**魔术方法（Magic/Dunder Methods）**是 Python 中以双下划线开头结尾的特殊方法。\n\n"
                                "| 方法 | 触发场景 | 用途 |\n"
                                "|------|----------|------|\n"
                                "| `__str__` | `print(obj)`, `str(obj)` | 给人看的可读表示 |\n"
                                "| `__repr__` | `repr(obj)`, 交互环境直接输入 obj | 给开发者看的调试表示 |\n"
                                "| `__len__` | `len(obj)` | 返回容器长度 |\n"
                                "| `__eq__` | `obj1 == obj2` | 自定义相等判断 |\n"
                                "| `__lt__` | `obj1 < obj2` | 自定义大小比较（排序用） |"
                            ),
                            "code": (
                                "class Point:\n"
                                "    def __init__(self, x, y):\n"
                                "        self.x, self.y = x, y\n\n"
                                "    def __repr__(self):\n"
                                "        return f\"Point({self.x}, {self.y})\"\n\n"
                                "    def __eq__(self, other):\n"
                                "        return self.x == other.x and self.y == other.y\n\n"
                                "    def __add__(self, other):\n"
                                "        return Point(self.x + other.x, self.y + other.y)\n\n"
                                "p1 = Point(1, 2)\n"
                                "p2 = Point(1, 2)\n"
                                "print(p1)             # Point(1, 2)\n"
                                "print(p1 == p2)       # True  ← 自定义的 __eq__\n"
                                "print(p1 + p2)        # Point(2, 4)  ← __add__"
                            ),
                        },
                        {
                            "id": "kp-2-3-7",
                            "name": "@property 装饰器",
                            "desc": (
                                "`@property` 让你把方法当作属性来调用——访问 `obj.prop` 实际执行了方法。\n\n"
                                "**何时使用：**\n"
                                "- 需要**计算属性**（动态计算而非存储）\n"
                                "- 需要**属性校验**（赋值时检查合法性）\n"
                                "- 需要**向后兼容**（原来是属性，后来需要加逻辑）\n\n"
                                "**配套装饰器：**\n"
                                "- `@property` — getter（读取）\n"
                                "- `@xxx.setter` — setter（设置）\n"
                                "- `@xxx.deleter` — deleter（删除）"
                            ),
                            "code": (
                                "class Circle:\n"
                                "    def __init__(self, radius):\n"
                                "        self._radius = radius\n\n"
                                "    @property\n"
                                "    def radius(self):\n"
                                "        return self._radius\n\n"
                                "    @radius.setter\n"
                                "    def radius(self, value):\n"
                                "        if value <= 0:\n"
                                "            raise ValueError(\"半径必须 > 0\")\n"
                                "        self._radius = value\n\n"
                                "    @property\n"
                                "    def area(self):     # 只读计算属性\n"
                                "        return 3.14159 * self._radius ** 2\n\n"
                                "c = Circle(5)\n"
                                "print(c.area)   # 78.53975  — 像属性一样访问"
                            ),
                        },
                        {
                            "id": "kp-2-3-8",
                            "name": "@classmethod 与 @staticmethod",
                            "desc": (
                                "两者都是定义**不需要实例**就能调用的方法，但用途不同：\n\n"
                                "| | `@classmethod` | `@staticmethod` |\n"
                                "|------|:--:|:--:|\n"
                                "| 第一个参数 | `cls`（类本身） | 无 |\n"
                                "| 访问类属性 | ✅ | ❌（除非手动写类名） |\n"
                                "| 被继承时 | cls 指向子类 | 不变 |\n"
                                "| 典型用途 | 工厂方法、替代构造器 | 工具函数、不依赖类状态 |\n\n"
                                "**简单判断：**方法需要访问 `cls` → `@classmethod`；只是逻辑上属于这类 → `@staticmethod`。"
                            ),
                            "code": (
                                "class Date:\n"
                                "    def __init__(self, year, month, day):\n"
                                "        self.year, self.month, self.day = year, month, day\n\n"
                                "    @classmethod\n"
                                "    def from_string(cls, date_str):\n"
                                "        \"\"\"工厂方法：从 '2024-01-15' 创建\"\"\"\n"
                                "        y, m, d = map(int, date_str.split(\"-\"))\n"
                                "        return cls(y, m, d)    # cls 指向 Date（或子类）\n\n"
                                "    @staticmethod\n"
                                "    def is_valid_date(y, m, d):\n"
                                "        \"\"\"工具方法：不依赖类状态\"\"\"\n"
                                "        return 1 <= m <= 12 and 1 <= d <= 31\n\n"
                                "d = Date.from_string(\"2024-01-15\")  # 不需要先创建实例"
                            ),
                        },
                    ],
                },
                {
                    "id": "mod-2-4",
                    "name": "模块与包管理",
                    "points": [
                        {
                            "id": "kp-2-4-1",
                            "name": "import 导入机制",
                            "desc": (
                                "`import` 让你使用其他 `.py` 文件（模块）中的代码。\n\n"
                                "**四种导入方式：**\n"
                                "```python\n"
                                "import os              # 导入整个模块，用 os.path.join()\n"
                                "from os import path    # 导入模块中的某个名字\n"
                                "from os import *       # 导入所有（不推荐！污染命名空间）\n"
                                "import numpy as np     # 导入并起别名\n"
                                "```\n\n"
                                "**搜索路径：**Python 在 `sys.path` 中找模块 → 当前目录 → PYTHONPATH → 标准库 → site-packages。"
                            ),
                            "code": (
                                "# 标准导入方式\n"
                                "import json                          # 方式1：模块导入\n"
                                "from pathlib import Path             # 方式2：按需导入\n"
                                "import numpy as np                   # 方式3：别名（常用）\n\n"
                                "# ⚠ 不推荐的写法\n"
                                "# from json import *    ← 不知道导入了啥，容易命名冲突\n\n"
                                "# 查看模块搜索路径\n"
                                "import sys\n"
                                "print(sys.path)"
                            ),
                        },
                        {
                            "id": "kp-2-4-2",
                            "name": "自定义模块与 __name__",
                            "desc": (
                                "任何 `.py` 文件都是一个模块，文件名就是模块名。\n\n"
                                "**`__name__` 变量**：\n"
                                "- 当文件被**直接运行**时：`__name__` = `\"__main__\"`\n"
                                "- 当文件被**import**时：`__name__` = 模块名\n\n"
                                "**惯用法：**`if __name__ == \"__main__\":` 让代码既可以作为脚本运行，也可以作为模块被导入（此时测试代码不会执行）。"
                            ),
                            "code": (
                                "# ---- utils.py ----\n"
                                "def add(a, b):\n"
                                "    return a + b\n\n"
                                "def multiply(a, b):\n"
                                "    return a * b\n\n"
                                "# 只在直接运行时执行\n"
                                "if __name__ == \"__main__\":\n"
                                "    print(\"测试 add:\", add(1, 2))\n"
                                "    print(\"测试 multiply:\", multiply(3, 4))\n\n"
                                "# ---- main.py ----\n"
                                "# from utils import add  ← 导入时上面测试代码不运行"
                            ),
                        },
                        {
                            "id": "kp-2-4-3",
                            "name": "虚拟环境 venv 创建与激活",
                            "desc": (
                                "**虚拟环境** = 每个项目独立的 Python 环境，各项目的依赖互不干扰。\n\n"
                                "**为什么必须用？**\n"
                                "- 项目 A 需要 Django 3.2，项目 B 需要 Django 5.0 → 全局装两个版本会冲突\n"
                                "- 虚拟环境把依赖隔离在项目目录中\n\n"
                                "**创建方式：**\n"
                                "- 内置 `python -m venv .venv`（推荐）\n"
                                "- 第三方 `poetry` / `pipenv` / `conda`"
                            ),
                            "code": (
                                "# 创建虚拟环境（在项目根目录执行）\n"
                                "# python -m venv .venv\n\n"
                                "# 激活（Windows PowerShell）\n"
                                "# .venv\\Scripts\\Activate.ps1\n\n"
                                "# 激活（Mac/Linux）\n"
                                "# source .venv/bin/activate\n\n"
                                "# 激活后终端提示符会显示环境名：\n"
                                "# (.venv) $ pip install requests  ← 只装在这个项目里\n\n"
                                "# 退出虚拟环境\n"
                                "# deactivate"
                            ),
                        },
                        {
                            "id": "kp-2-4-4",
                            "name": "pip 包管理 (install / freeze / list)",
                            "desc": (
                                "`pip` 是 Python 的包管理器，从 [PyPI](https://pypi.org) 安装第三方库。\n\n"
                                "**常用命令：**\n"
                                "| 命令 | 作用 |\n"
                                "|------|------|\n"
                                "| `pip install 包名` | 安装包 |\n"
                                "| `pip install 包名==1.0` | 安装指定版本 |\n"
                                "| `pip install -r requirements.txt` | 批量安装 |\n"
                                "| `pip uninstall 包名` | 卸载 |\n"
                                "| `pip list` | 列出已安装的包 |\n"
                                "| `pip freeze > requirements.txt` | 导出依赖列表 |\n"
                                "| `pip show 包名` | 查看包的详细信息 |"
                            ),
                            "code": (
                                "# 安装\n"
                                "# pip install requests\n\n"
                                "# 安装指定版本\n"
                                "# pip install django==5.0.0\n\n"
                                "# 列出已安装\n"
                                "# pip list\n"
                                "# Package    Version\n"
                                "# ---------- -------\n"
                                "# fastapi     0.140.0\n"
                                "# requests    2.32.0\n\n"
                                "# 导出依赖 → 别人可以一键复现环境\n"
                                "# pip freeze > requirements.txt\n"
                                "# pip install -r requirements.txt"
                            ),
                        },
                        {
                            "id": "kp-2-4-5",
                            "name": "requirements.txt 依赖管理",
                            "desc": (
                                "`requirements.txt` 是 Python 项目的依赖清单。\n\n"
                                "**格式规则：**\n"
                                "```\n"
                                "fastapi>=0.100.0    # 至少 0.100\n"
                                "django==5.0         # 精确版本\n"
                                "requests>=2.28,<3.0 # 版本范围\n"
                                "```\n\n"
                                "**最佳实践：**\n"
                                "1. 开发用宽松版本（`>=`），锁定在 `requirements.txt`\n"
                                "2. 生产部署用 `pip freeze` 生成精确版本的锁文件\n"
                                "3. 每个项目独立维护自己的 requirements.txt"
                            ),
                            "code": (
                                "# requirements.txt 示例\n"
                                "# ---- 核心依赖 ----\n"
                                "# fastapi>=0.100.0\n"
                                "# uvicorn[standard]\n\n"
                                "# ---- 精确版本（生产环境推荐） ----\n"
                                "# fastapi==0.115.0\n"
                                "# uvicorn==0.34.0\n\n"
                                "# 安装\n"
                                "# pip install -r requirements.txt\n\n"
                                "# 导出当前环境\n"
                                "# pip freeze > requirements.txt"
                            ),
                        },
                    ],
                },
                {
                    "id": "mod-2-5",
                    "name": "常用标准库",
                    "points": [
                        {
                            "id": "kp-2-5-1",
                            "name": "datetime 日期时间处理",
                            "desc": (
                                "`datetime` 模块处理日期和时间，比手动处理字符串安全得多。\n\n"
                                "**核心类：**\n"
                                "- `datetime.date` — 日期（年/月/日）\n"
                                "- `datetime.time` — 时间（时/分/秒）\n"
                                "- `datetime.datetime` — 日期+时间（最常用）\n"
                                "- `datetime.timedelta` — 时间差（用于加减运算）\n\n"
                                "**格式化：**`strftime`（datetime→字符串）和 `strptime`（字符串→datetime）。"
                            ),
                            "code": (
                                "from datetime import datetime, timedelta\n\n"
                                "# 当前时间\n"
                                "now = datetime.now()\n"
                                "print(now)  # 2024-08-15 14:30:00.123456\n\n"
                                "# 格式化\n"
                                "print(now.strftime(\"%Y-%m-%d %H:%M\"))  # 2024-08-15 14:30\n\n"
                                "# 字符串解析\n"
                                "d = datetime.strptime(\"2024-08-15\", \"%Y-%m-%d\")\n\n"
                                "# 时间运算\n"
                                "tomorrow = now + timedelta(days=1)\n"
                                "one_week_ago = now - timedelta(weeks=1)\n"
                                "print((now - d).days)  # 相差天数"
                            ),
                        },
                        {
                            "id": "kp-2-5-2",
                            "name": "random 随机数生成",
                            "desc": (
                                "`random` 模块生成伪随机数，满足绝大多数日常需求（密码学场景请用 `secrets` 模块）。\n\n"
                                "**常用函数：**\n"
                                "| 函数 | 作用 |\n"
                                "|------|------|\n"
                                "| `random.random()` | [0, 1) 之间的浮点数 |\n"
                                "| `random.randint(a, b)` | [a, b] 之间的整数 |\n"
                                "| `random.choice(seq)` | 从序列中随机选一个 |\n"
                                "| `random.shuffle(lst)` | 原地打乱列表 |\n"
                                "| `random.sample(pop, k)` | 不重复抽取 k 个 |\n"
                                "| `random.seed(n)` | 设置种子（使随机可复现） |"
                            ),
                            "code": (
                                "import random\n\n"
                                "# 整数 / 浮点\n"
                                "print(random.randint(1, 100))   # 1~100 随机整数\n"
                                "print(random.random())          # 0~1 随机浮点\n\n"
                                "# 序列操作\n"
                                "colors = [\"红\", \"绿\", \"蓝\"]\n"
                                "print(random.choice(colors))      # 随机选一个\n"
                                "print(random.sample(colors, 2))   # 不重复抽 2 个\n"
                                "random.shuffle(colors)            # 打乱\n\n"
                                "# 设置种子 → 每次运行结果相同\n"
                                "random.seed(42)"
                            ),
                        },
                        {
                            "id": "kp-2-5-3",
                            "name": "collections (Counter, defaultdict, deque)",
                            "desc": (
                                "`collections` 模块提供了比内置 list/dict/set 更强大的容器：\n\n"
                                "- **`Counter`**：统计出现次数，`Counter(\"abracadabra\")` 一行搞定词频统计\n"
                                "- **`defaultdict`**：访问不存在的 key 时自动生成默认值，避免 KeyError\n"
                                "- **`deque`**：双端队列，两端 append/pop 都是 O(1)，适合做队列/栈\n"
                                "- **`namedtuple`**：有名字的元组，像轻量级的不可变对象"
                            ),
                            "code": (
                                "from collections import Counter, defaultdict, deque\n\n"
                                "# Counter — 词频统计\n"
                                "text = \"abracadabra\"\n"
                                "freq = Counter(text)\n"
                                "print(freq.most_common(2))  # [('a', 5), ('b', 2)]\n\n"
                                "# defaultdict — 自动默认值\n"
                                "group = defaultdict(list)\n"
                                "group[\"fruit\"].append(\"apple\")  # 无需初始化 list！\n\n"
                                "# deque — 高效双端队列\n"
                                "dq = deque([1, 2, 3])\n"
                                "dq.appendleft(0)   # 左边加 → [0, 1, 2, 3]\n"
                                "dq.pop()           # 右边弹 → 3"
                            ),
                        },
                        {
                            "id": "kp-2-5-4",
                            "name": "re 正则表达式",
                            "desc": (
                                "**正则表达式**是处理文本的瑞士军刀——用一个模式字符串匹配、查找、替换文本。\n\n"
                                "**常用函数：**\n"
                                "| 函数 | 作用 |\n"
                                "|------|------|\n"
                                "| `re.search(p, s)` | 搜索第一个匹配 |\n"
                                "| `re.findall(p, s)` | 返回所有匹配的列表 |\n"
                                "| `re.sub(p, r, s)` | 替换所有匹配 |\n"
                                "| `re.match(p, s)` | 从开头匹配 |\n\n"
                                "**常用模式：**`\\d`（数字）`\\w`（字母数字）`.`（任意字符）`+`（1+次）`*`（0+次）`[abc]`（集合）`()`（分组）"
                            ),
                            "code": (
                                "import re\n\n"
                                "text = \"我的电话是 138-1234-5678，他的是 159-0000-1111\"\n\n"
                                "# 查找所有手机号\n"
                                "pattern = r\"\\d{3}-\\d{4}-\\d{4}\"\n"
                                "phones = re.findall(pattern, text)\n"
                                "print(phones)  # ['138-1234-5678', '159-0000-1111']\n\n"
                                "# 替换\n"
                                "masked = re.sub(pattern, \"***-****-****\", text)\n\n"
                                "# 分组提取\n"
                                "m = re.search(r\"(\\d{3})-(\\d{4})-(\\d{4})\", text)\n"
                                "if m:\n"
                                "    print(m.group(1))  # 138"
                            ),
                        },
                        {
                            "id": "kp-2-5-5",
                            "name": "os 与 sys 系统交互",
                            "desc": (
                                "这两个模块让你的脚本能和操作系统对话：\n\n"
                                "**`os` — 操作系统接口：**\n"
                                "- `os.getcwd()` / `os.chdir()` — 当前工作目录\n"
                                "- `os.listdir()` / `os.mkdir()` — 目录操作\n"
                                "- `os.environ` — 环境变量\n"
                                "- `os.path.join()` — 跨平台路径拼接\n\n"
                                "**`sys` — Python 运行时：**\n"
                                "- `sys.argv` — 命令行参数列表\n"
                                "- `sys.exit()` — 退出程序\n"
                                "- `sys.path` — 模块搜索路径\n"
                                "- `sys.stdin` / `sys.stdout` — 标准输入输出"
                            ),
                            "code": (
                                "import os, sys\n\n"
                                "# 环境变量\n"
                                "home = os.environ.get(\"HOME\") or os.environ.get(\"USERPROFILE\")\n\n"
                                "# 目录操作\n"
                                "cwd = os.getcwd()     # 当前目录\n"
                                "files = os.listdir(\".\")  # 列出文件\n\n"
                                "# 命令行参数\n"
                                "script_name = sys.argv[0]\n"
                                "# args = sys.argv[1:]  # 用户传的参数\n\n"
                                "# 跨平台路径（推荐用 pathlib 替代）\n"
                                "path = os.path.join(\"data\", \"config.json\")"
                            ),
                        },
                        {
                            "id": "kp-2-5-6",
                            "name": "itertools 迭代工具",
                            "desc": (
                                "`itertools` 提供高效迭代器工具，处理组合、排列、无限序列等场景。\n\n"
                                "**最常用的几个：**\n"
                                "- `itertools.permutations(seq, r)` — 排列（有序）\n"
                                "- `itertools.combinations(seq, r)` — 组合（无序）\n"
                                "- `itertools.product(seq1, seq2)` — 笛卡尔积\n"
                                "- `itertools.chain(*iters)` — 拼接多个迭代器\n"
                                "- `itertools.groupby(seq, key)` — 按 key 分组\n\n"
                                "这些返回的都是**迭代器**，需要 `list()` 或遍历来消费。"
                            ),
                            "code": (
                                "from itertools import permutations, combinations, product, chain\n\n"
                                "# 排列与组合\n"
                                "items = [\"A\", \"B\", \"C\"]\n"
                                "print(list(permutations(items, 2)))  # 6 种排列\n"
                                "print(list(combinations(items, 2)))  # 3 种组合\n\n"
                                "# 笛卡尔积\n"
                                "colors = [\"红\", \"绿\"]\n"
                                "sizes = [\"S\", \"M\"]\n"
                                "print(list(product(colors, sizes)))\n"
                                "# [('红','S'), ('红','M'), ('绿','S'), ('绿','M')]\n\n"
                                "# 拼接迭代器\n"
                                "all_items = chain([1,2], [3,4], [5])  # 1,2,3,4,5"
                            ),
                        },
                    ],
                },
            ],
        },
        {
            "id": "stage-3",
            "name": "阶段三：实战方向",
            "icon": "🚀",
            "modules": [
                {
                    "id": "mod-3-1",
                    "name": "Web 开发方向",
                    "points": [
                        {
                            "id": "kp-3-1-1",
                            "name": "HTTP 协议基础 (请求/响应/状态码)",
                            "desc": (
                                "HTTP 是 Web 的基石协议，理解它才能写好 Web 应用。\n\n"
                                "**请求 (Request) 三要素：**\n"
                                "1. **方法** — GET（获取）POST（创建）PUT（更新）DELETE（删除）PATCH（部分更新）\n"
                                "2. **URL** — 资源的地址\n"
                                "3. **Headers** — 元数据（认证 token、内容类型等）\n\n"
                                "**响应 (Response) 三要素：**\n"
                                "1. **状态码** — 2xx 成功 / 3xx 重定向 / 4xx 客户端错误 / 5xx 服务器错误\n"
                                "2. **Headers** — Content-Type、Set-Cookie 等\n"
                                "3. **Body** — 实际数据（JSON、HTML、图片等）"
                            ),
                            "code": (
                                "import requests\n\n"
                                "# 发送 GET 请求\n"
                                "resp = requests.get(\"https://httpbin.org/get\")\n"
                                "print(resp.status_code)  # 200\n"
                                "print(resp.headers[\"Content-Type\"])  # application/json\n"
                                "print(resp.json())       # 解析 JSON 响应体\n\n"
                                "# POST 请求\n"
                                "resp = requests.post(\n"
                                "    \"https://httpbin.org/post\",\n"
                                "    json={\"name\": \"Alice\", \"age\": 25}\n"
                                ")"
                            ),
                        },
                        {
                            "id": "kp-3-1-2",
                            "name": "Flask 入门：路由与视图函数",
                            "desc": (
                                "**Flask** 是一个轻量级 Web 框架，核心概念是**路由**和**视图函数**。\n\n"
                                "```python\n"
                                "@app.route(\"/hello/<name>\")  # 路由：URL 映射到函数\n"
                                "def hello(name):              # 视图函数：返回响应内容\n"
                                "    return f\"Hello, {name}!\"\n"
                                "```\n\n"
                                "**Flask 的特点：**\n"
                                "- 微框架，核心只有路由和模板，其他按需添加\n"
                                "- 学习曲线平缓，适合入门和小项目\n"
                                "- 生态丰富（Flask-SQLAlchemy、Flask-Login 等扩展）"
                            ),
                            "code": (
                                "from flask import Flask, jsonify, request\n\n"
                                "app = Flask(__name__)\n\n"
                                "@app.route(\"/\")\n"
                                "def index():\n"
                                "    return \"<h1>欢迎访问首页</h1>\"\n\n"
                                "@app.route(\"/api/user/<int:user_id>\")\n"
                                "def get_user(user_id):\n"
                                "    return jsonify({\"id\": user_id, \"name\": \"Alice\"})\n\n"
                                "@app.route(\"/api/user\", methods=[\"POST\"])\n"
                                "def create_user():\n"
                                "    data = request.get_json()\n"
                                "    return jsonify(data), 201\n\n"
                                "# if __name__ == \"__main__\":\n"
                                "#     app.run(debug=True)"
                            ),
                        },
                        {
                            "id": "kp-3-1-3",
                            "name": "FastAPI 入门：类型提示与自动文档",
                            "desc": (
                                "**FastAPI** 是目前最快的 Python Web 框架之一，核心卖点：\n\n"
                                "1. **类型提示驱动** — 用 Python 类型注解自动做参数校验和序列化\n"
                                "2. **自动文档** — `/docs` 自动生成 Swagger UI，`/redoc` 生成 ReDoc\n"
                                "3. **高性能** — 基于 Starlette + Pydantic，异步支持好\n\n"
                                "**与 Flask 对比：**FastAPI 更适合 API 开发（自动校验、文档），Flask 更灵活（模板、插件）。"
                            ),
                            "code": (
                                "from fastapi import FastAPI\n"
                                "from pydantic import BaseModel\n\n"
                                "app = FastAPI()\n\n"
                                "class User(BaseModel):\n"
                                "    name: str\n"
                                "    age: int\n"
                                "    email: str | None = None  # 可选字段\n\n"
                                "@app.get(\"/\")\n"
                                "def root():\n"
                                "    return {\"message\": \"Hello FastAPI\"}\n\n"
                                "@app.post(\"/users\")\n"
                                "def create_user(user: User):\n"
                                "    # FastAPI 自动校验 JSON → User 对象\n"
                                "    return {\"id\": 1, \"name\": user.name}\n\n"
                                "# 访问 http://localhost:8000/docs 看自动文档"
                            ),
                        },
                        {
                            "id": "kp-3-1-4",
                            "name": "模板渲染 (Jinja2)",
                            "desc": (
                                "**Jinja2** 是 Python Web 开发中最流行的模板引擎，在 HTML 中嵌入动态数据。\n\n"
                                "**核心语法：**\n"
                                "- `{{ variable }}` — 输出变量值\n"
                                "- `{% if/for %}` — 控制流（条件、循环）\n"
                                "- `{% block %}` — 模板继承（layout → 子页面）\n\n"
                                "**模板继承**是最重要的概念：定义一个 base 模板，各页面只替换内容区域。\n"
                                "DRY（Don't Repeat Yourself）原则在模板层面同样适用。"
                            ),
                            "code": (
                                "# ---- app.py ----\n"
                                "# from flask import Flask, render_template\n"
                                "# app = Flask(__name__)\n"
                                "# @app.route(\"/\")\n"
                                "# def index():\n"
                                "#     return render_template(\"index.html\",\n"
                                "#                            title=\"首页\",\n"
                                "#                            users=[\"Alice\", \"Bob\"])\n\n"
                                "# ---- templates/index.html ----\n"
                                "# <h1>{{ title }}</h1>\n"
                                "# <ul>\n"
                                "# {% for user in users %}\n"
                                "#     <li>{{ user }}</li>\n"
                                "# {% endfor %}\n"
                                "# </ul>"
                            ),
                        },
                        {
                            "id": "kp-3-1-5",
                            "name": "SQLite 数据库基础操作",
                            "desc": (
                                "**SQLite** 是一个零配置的嵌入式数据库，Python 内置 `sqlite3` 模块。\n\n"
                                "**特点：**\n"
                                "- 数据库是一个文件（`.db`），无需安装服务器\n"
                                "- 适合个人项目、桌面应用、原型开发\n"
                                "- 支持标准 SQL，但不适合高并发写入\n\n"
                                "**基本流程：**连接 → 创建游标 → 执行 SQL → 提交 → 关闭。\n"
                                "推荐用 `with` 语句管理事务。"
                            ),
                            "code": (
                                "import sqlite3\n\n"
                                "# 连接（不存在自动创建）\n"
                                "conn = sqlite3.connect(\"app.db\")\n"
                                "cursor = conn.cursor()\n\n"
                                "# 建表\n"
                                "cursor.execute(\"\"\"\n"
                                "    CREATE TABLE IF NOT EXISTS users (\n"
                                "        id INTEGER PRIMARY KEY AUTOINCREMENT,\n"
                                "        name TEXT NOT NULL,\n"
                                "        age INTEGER\n"
                                "    )\n"
                                "\"\"\")\n\n"
                                "# 插入\n"
                                "cursor.execute(\"INSERT INTO users (name, age) VALUES (?, ?)\",\n"
                                "               (\"Alice\", 25))\n"
                                "conn.commit()\n\n"
                                "# 查询\n"
                                "cursor.execute(\"SELECT * FROM users\")\n"
                                "for row in cursor.fetchall():\n"
                                "    print(row)\n"
                                "conn.close()"
                            ),
                        },
                    ],
                },
                {
                    "id": "mod-3-2",
                    "name": "数据分析方向",
                    "points": [
                        {
                            "id": "kp-3-2-1",
                            "name": "NumPy 数组与矩阵运算",
                            "desc": (
                                "**NumPy** 是 Python 科学计算的基石，核心是 `ndarray`——多维数组。\n\n"
                                "**为什么比 Python 原生的 list 快？**\n"
                                "- 连续内存存储（list 存的是指针）\n"
                                "- 底层用 C 实现，支持向量化运算\n"
                                "- 一次操作用到整个数组，避免 Python 层循环\n\n"
                                "**核心操作：**创建数组、形状变换、切片索引、广播机制、通用函数 (ufunc)。"
                            ),
                            "code": (
                                "import numpy as np\n\n"
                                "# 创建数组\n"
                                "a = np.array([1, 2, 3, 4, 5])\n"
                                "zeros = np.zeros((3, 4))       # 3x4 全零矩阵\n"
                                "ones = np.ones(10)             # 10 个 1\n"
                                "rng = np.arange(0, 10, 2)      # [0, 2, 4, 6, 8]\n\n"
                                "# 向量化运算（不需要循环！）\n"
                                "print(a * 2)            # [2, 4, 6, 8, 10]\n"
                                "print(a[a > 3])         # [4, 5] — 布尔索引\n\n"
                                "# 矩阵运算\n"
                                "m = np.array([[1, 2], [3, 4]])\n"
                                "print(m.T)              # 转置\n"
                                "print(m @ m)            # 矩阵乘法"
                            ),
                        },
                        {
                            "id": "kp-3-2-2",
                            "name": "Pandas Series 与 DataFrame",
                            "desc": (
                                "**Pandas** 是 Python 数据分析的核心库，提供两种数据结构：\n\n"
                                "- **Series**：一维带标签数组（类似 Excel 的一列）\n"
                                "- **DataFrame**：二维表格（类似 Excel 工作表），每列可以是不同类型\n\n"
                                "**DataFrame 是 Pandas 的灵魂**——绝大多数数据分析操作都围绕它展开。\n"
                                "可以从 CSV、Excel、SQL、JSON 等多种格式创建。"
                            ),
                            "code": (
                                "import pandas as pd\n\n"
                                "# Series\n"
                                "s = pd.Series([10, 20, 30], index=[\"a\", \"b\", \"c\"])\n"
                                "print(s[\"b\"])           # 20\n\n"
                                "# DataFrame\n"
                                "df = pd.DataFrame({\n"
                                "    \"姓名\": [\"Alice\", \"Bob\", \"Carol\"],\n"
                                "    \"年龄\": [25, 30, 28],\n"
                                "    \"城市\": [\"北京\", \"上海\", \"广州\"]\n"
                                "})\n"
                                "print(df.head())         # 看前几行\n"
                                "print(df.describe())     # 统计摘要\n"
                                "print(df[\"年龄\"].mean()) # 平均年龄"
                            ),
                        },
                        {
                            "id": "kp-3-2-3",
                            "name": "Pandas 数据清洗与筛选",
                            "desc": (
                                "真实世界的数据是**脏**的——缺失值、异常值、格式不一致。Pandas 擅长处理这些问题。\n\n"
                                "**核心操作：**\n"
                                "- `df.dropna()` — 删除含空值的行/列\n"
                                "- `df.fillna(value)` — 用指定值填充空值\n"
                                "- `df[df[\"列\"] > 阈值]` — 条件筛选\n"
                                "- `df.drop_duplicates()` — 去重\n"
                                "- `df[\"列\"].str.strip()` — 字符串列清洗\n"
                                "- `df.rename(columns=...)` — 重命名列\n"
                                "- `pd.merge(df1, df2, on=\"key\")` — 关联查询"
                            ),
                            "code": (
                                "import pandas as pd\n"
                                "import numpy as np\n\n"
                                "df = pd.DataFrame({\n"
                                "    \"name\": [\"Alice\", \"Bob\", None, \"Bob\"],\n"
                                "    \"age\": [25, np.nan, 30, 30],\n"
                                "    \"score\": [85, 90, 78, 90]\n"
                                "})\n\n"
                                "# 清洗\n"
                                "df = df.dropna(subset=[\"name\"])     # 去掉 name 为空的行\n"
                                "df[\"age\"] = df[\"age\"].fillna(df[\"age\"].median())  # 中位数填年龄\n"
                                "df = df.drop_duplicates()            # 去重\n\n"
                                "# 筛选\n"
                                "high = df[df[\"score\"] >= 80]         # 分数 >= 80"
                            ),
                        },
                        {
                            "id": "kp-3-2-4",
                            "name": "Matplotlib 折线图/柱状图/饼图",
                            "desc": (
                                "**Matplotlib** 是 Python 最基础的可视化库，用法类似 MATLAB。\n\n"
                                "**三类最常用的图：**\n"
                                "- `plt.plot(x, y)` — 折线图（趋势）\n"
                                "- `plt.bar(x, y)` — 柱状图（对比）\n"
                                "- `plt.pie(values, labels=...)` — 饼图（占比）\n\n"
                                "**基本流程：**创建 figure → 绘图 → 设置标题/标签/图例 → 保存或显示。\n"
                                "`plt.rcParams['font.sans-serif'] = ['SimHei']` 解决中文乱码。"
                            ),
                            "code": (
                                "import matplotlib.pyplot as plt\n\n"
                                "# 折线图\n"
                                "x = [1, 2, 3, 4, 5]\n"
                                "y = [2, 4, 6, 8, 10]\n"
                                "plt.plot(x, y, marker=\"o\", label=\"y=2x\")\n"
                                "plt.xlabel(\"X 轴\")\n"
                                "plt.ylabel(\"Y 轴\")\n"
                                "plt.title(\"折线图示例\")\n"
                                "plt.legend()\n"
                                "plt.grid(True)\n"
                                "# plt.savefig(\"plot.png\", dpi=150)  # 保存\n"
                                "plt.show()"
                            ),
                        },
                        {
                            "id": "kp-3-2-5",
                            "name": "数据可视化综合实战",
                            "desc": (
                                "实际项目中的数据可视化往往需要多图组合、自定义样式。\n\n"
                                "**进阶技巧：**\n"
                                "- `plt.subplots(2, 2)` — 创建多个子图\n"
                                "- `sns.heatmap(df.corr())` — Seaborn 画相关性热力图\n"
                                "- `df.plot(kind='bar')` — Pandas 内置绘图（基于 Matplotlib）\n\n"
                                "**库选择建议：**\n"
                                "- 基础图表 → Matplotlib\n"
                                "- 统计图表、漂亮默认 → Seaborn\n"
                                "- 交互式图表 → Plotly"
                            ),
                            "code": (
                                "import matplotlib.pyplot as plt\n"
                                "import pandas as pd\n"
                                "import numpy as np\n\n"
                                "# 多子图\n"
                                "fig, axes = plt.subplots(1, 3, figsize=(15, 4))\n\n"
                                "x = np.linspace(0, 10, 100)\n"
                                "axes[0].plot(x, np.sin(x))\n"
                                "axes[0].set_title(\"sin(x)\")\n"
                                "axes[1].bar([\"A\", \"B\", \"C\"], [10, 20, 15])\n"
                                "axes[2].pie([30, 25, 45], labels=[\"Python\", \"JS\", \"其他\"])\n\n"
                                "plt.tight_layout()\n"
                                "plt.show()"
                            ),
                        },
                    ],
                },
                {
                    "id": "mod-3-3",
                    "name": "爬虫方向",
                    "points": [
                        {
                            "id": "kp-3-3-1",
                            "name": "requests 发送 HTTP 请求",
                            "desc": (
                                "`requests` 是 Python 最流行的 HTTP 客户端库，API 比标准库 `urllib` 友好得多。\n\n"
                                "**核心 API：**\n"
                                "- `requests.get(url, params=...)` — GET 请求\n"
                                "- `requests.post(url, json=...)` — POST JSON 数据\n"
                                "- `requests.post(url, data=...)` — POST 表单数据\n"
                                "- `resp.status_code` / `resp.text` / `resp.json()` — 响应处理\n\n"
                                "**Session 对象：**保持 cookie 跨请求（登录后保持会话）。"
                            ),
                            "code": (
                                "import requests\n\n"
                                "# GET 请求\n"
                                "resp = requests.get(\n"
                                "    \"https://api.github.com/search/repositories\",\n"
                                "    params={\"q\": \"python\", \"sort\": \"stars\"},\n"
                                "    headers={\"User-Agent\": \"MyApp/1.0\"}\n"
                                ")\n"
                                "print(resp.status_code)  # 200\n"
                                "data = resp.json()\n"
                                "print(f\"共 {data['total_count']} 个仓库\")\n\n"
                                "# 用 Session 保持会话\n"
                                "session = requests.Session()\n"
                                "# session.post(\"https://example.com/login\", data={...})\n"
                                "# session.get(\"https://example.com/profile\")  # 自动带 cookie"
                            ),
                        },
                        {
                            "id": "kp-3-3-2",
                            "name": "BeautifulSoup 解析 HTML",
                            "desc": (
                                "**BeautifulSoup4** 是 HTML/XML 解析库，让你用 Python 对象的方式操作网页结构。\n\n"
                                "**核心方法：**\n"
                                "- `soup.find(\"tag\", class_=\"...\")` — 找第一个匹配元素\n"
                                "- `soup.find_all(\"tag\")` — 找所有匹配元素\n"
                                "- `soup.select(\"css选择器\")` — CSS 选择器（最推荐！）\n"
                                "- `elem.get_text()` — 提取文本内容\n"
                                "- `elem[\"href\"]` — 获取属性\n\n"
                                "**配合 `requests` 使用：**先发请求拿 HTML，再传给 BeautifulSoup 解析。"
                            ),
                            "code": (
                                "from bs4 import BeautifulSoup\n"
                                "import requests\n\n"
                                "# 获取网页\n"
                                "# resp = requests.get(\"https://example.com\")\n"
                                "# soup = BeautifulSoup(resp.text, \"html.parser\")\n\n"
                                "# 或直接解析 HTML 字符串\n"
                                "html = \"\"\"\n"
                                "<html><body>\n"
                                "  <h1 class=\"title\">标题</h1>\n"
                                "  <ul><li>A</li><li>B</li></ul>\n"
                                "</body></html>\n"
                                "\"\"\"\n"
                                "soup = BeautifulSoup(html, \"html.parser\")\n"
                                "print(soup.find(\"h1\").get_text())          # 标题\n"
                                "print([li.get_text() for li in soup.find_all(\"li\")])  # ['A', 'B']"
                            ),
                        },
                        {
                            "id": "kp-3-3-3",
                            "name": "XPath 与 CSS 选择器定位元素",
                            "desc": (
                                "定位网页元素是爬虫的核心技能。两种主要方式：\n\n"
                                "**CSS 选择器（推荐新手）：**\n"
                                "- `soup.select(\"div.title\")` — 类选择\n"
                                "- `soup.select(\"#main a\")` — ID + 后代\n"
                                "- `soup.select(\"li:nth-child(2)\")` — 伪类\n\n"
                                "**XPath（功能更强）：**\n"
                                "- `//div[@class=\"title\"]` — 按属性匹配\n"
                                "- `//a/@href` — 直接提取属性（CSS 做不到）\n"
                                "- `//a[contains(text(),\"下一页\")]` — 文本包含匹配\n\n"
                                "简单场景用 CSS，复杂条件用 XPath。"
                            ),
                            "code": (
                                "# CSS 选择器（BeautifulSoup）\n"
                                "# soup.select(\"div.product\")        — 所有商品 div\n"
                                "# soup.select(\"#main > ul > li\")   — 直接子元素\n"
                                "# soup.select_one(\"h1.title\")       — 第一个匹配\n\n"
                                "# XPath（lxml / Scrapy）\n"
                                "# //div[@class='product']            — 所有商品 div\n"
                                "# //a/@href                           — 提取所有链接\n"
                                "# //span[contains(text(),'价格')]    — 包含特定文本\n\n"
                                "# 浏览器开发者工具右键 → Copy → Copy selector / Copy XPath"
                            ),
                        },
                        {
                            "id": "kp-3-3-4",
                            "name": "反爬基础：User-Agent 与延时",
                            "desc": (
                                "网站会检测爬虫行为，最基础的应对：\n\n"
                                "**1. User-Agent — 假装成浏览器：**\n"
                                "```python\n"
                                "headers = {\"User-Agent\": \"Mozilla/5.0 ...\"}\n"
                                "```\n\n"
                                "**2. 请求间隔 — 不要频繁请求：**\n"
                                "```python\n"
                                "import time\n"
                                "time.sleep(2)  # 每次请求间隔 2 秒\n"
                                "```\n\n"
                                "**3. 遵守 robots.txt：**\n"
                                "访问 `https://域名/robots.txt` 查看爬取规则。\n\n"
                                "> ⚠️ 爬虫涉及法律和道德问题，务必遵守网站条款、不爬取个人信息、不商用未授权数据。"
                            ),
                            "code": (
                                "import requests\n"
                                "import time\n\n"
                                "headers = {\n"
                                "    \"User-Agent\": (\n"
                                "        \"Mozilla/5.0 (Windows NT 10.0; Win64; x64) \"\n"
                                "        \"AppleWebKit/537.36 (KHTML, like Gecko) \"\n"
                                "        \"Chrome/120.0.0.0 Safari/537.36\"\n"
                                "    )\n"
                                "}\n\n"
                                "# 礼貌爬虫 —— 加延时\n"
                                "urls = [\"page1\", \"page2\", \"page3\"]\n"
                                "for url in urls:\n"
                                "    resp = requests.get(url, headers=headers)\n"
                                "    # 处理数据...\n"
                                "    time.sleep(2)  # 间隔 2 秒，别给服务器压力"
                            ),
                        },
                    ],
                },
                {
                    "id": "mod-3-4",
                    "name": "自动化脚本",
                    "points": [
                        {
                            "id": "kp-3-4-1",
                            "name": "os / shutil 文件批量操作",
                            "desc": (
                                "批量处理文件是 Python 自动化最常见的场景。\n\n"
                                "**`os` 模块：**\n"
                                "- `os.listdir()` — 列出目录内容\n"
                                "- `os.rename(src, dst)` — 重命名/移动\n"
                                "- `os.remove()` — 删除文件\n\n"
                                "**`shutil` 模块（高级文件操作）：**\n"
                                "- `shutil.copy(src, dst)` — 复制文件\n"
                                "- `shutil.copytree(src, dst)` — 复制整个目录\n"
                                "- `shutil.move(src, dst)` — 移动文件/目录\n"
                                "- `shutil.make_archive()` — 打包压缩"
                            ),
                            "code": (
                                "import os, shutil\n"
                                "from pathlib import Path\n\n"
                                "# 批量重命名\n"
                                "folder = Path(\"photos\")\n"
                                "for i, file in enumerate(folder.iterdir(), start=1):\n"
                                "    new_name = folder / f\"photo_{i:03d}{file.suffix}\"\n"
                                "    file.rename(new_name)\n"
                                "    print(f\"{file.name} → {new_name.name}\")\n\n"
                                "# 复制和归档\n"
                                "# shutil.copy(\"source.txt\", \"backup/source.txt\")\n"
                                "# shutil.make_archive(\"backup\", \"zip\", \"project_folder\")"
                            ),
                        },
                        {
                            "id": "kp-3-4-2",
                            "name": "openpyxl 读写 Excel",
                            "desc": (
                                "**openpyxl** 是 Python 处理 `.xlsx` 文件的首选库（不支持 `.xls`）。\n\n"
                                "**核心对象层次：** Workbook → Worksheet → Cell\n\n"
                                "**常用操作：**\n"
                                "- `wb = openpyxl.load_workbook(\"x.xlsx\")` — 打开已有文件\n"
                                "- `ws = wb.active` — 获取活动工作表\n"
                                "- `ws[\"A1\"] = \"值\"` — 写入单元格\n"
                                "- `ws.append([...])` — 追加一行\n"
                                "- `wb.save(\"x.xlsx\")` — 保存\n\n"
                                "**注意：**Pandas 的 `df.to_excel()` 更简洁，适合纯数据导出；openpyxl 适合需要格式化（颜色、合并单元格）的场景。"
                            ),
                            "code": (
                                "# pip install openpyxl\n"
                                "import openpyxl\n\n"
                                "# 创建工作簿\n"
                                "wb = openpyxl.Workbook()\n"
                                "ws = wb.active\n"
                                "ws.title = \"数据统计\"\n\n"
                                "# 写入数据\n"
                                "ws[\"A1\"] = \"姓名\"\n"
                                "ws[\"B1\"] = \"分数\"\n"
                                "data = [(\"Alice\", 85), (\"Bob\", 92), (\"Carol\", 78)]\n"
                                "for row in data:\n"
                                "    ws.append(row)\n\n"
                                "# 保存\n"
                                "wb.save(\"report.xlsx\")\n"
                                "print(\"Excel 报告已生成！\")"
                            ),
                        },
                        {
                            "id": "kp-3-4-3",
                            "name": "schedule / 定时任务脚本",
                            "desc": (
                                "让 Python 脚本按固定时间自动执行。\n\n"
                                "**方案对比：**\n"
                                "| 方案 | 适用场景 |\n"
                                "|------|----------|\n"
                                "| `time.sleep()` 循环 | 最简单，适合间隔固定 |\n"
                                "| `schedule` 库 | 人性化语法，如 `schedule.every().day.at(\"09:00\")` |\n"
                                "| `APScheduler` | 更复杂，支持持久化、多种触发器 |\n"
                                "| 系统定时任务 | 生产环境推荐（crontab / 任务计划程序） |\n\n"
                                "`schedule` 的 API 读起来像英文：`schedule.every(10).minutes.do(job)`。"
                            ),
                            "code": (
                                "# pip install schedule\n"
                                "import schedule\n"
                                "import time\n\n"
                                "def backup():\n"
                                "    print(f\"备份中... {time.ctime()}\")\n\n"
                                "def report():\n"
                                "    print(f\"生成日报... {time.ctime()}\")\n\n"
                                "# 设定任务\n"
                                "schedule.every(10).minutes.do(backup)   # 每 10 分钟\n"
                                "schedule.every().day.at(\"09:00\").do(report)  # 每天 9 点\n"
                                "schedule.every().monday.do(report)       # 每周一\n\n"
                                "# 主循环（生产环境用系统 cron 更好）\n"
                                "# while True:\n"
                                "#     schedule.run_pending()\n"
                                "#     time.sleep(1)"
                            ),
                        },
                        {
                            "id": "kp-3-4-4",
                            "name": "argparse 命令行工具开发",
                            "desc": (
                                "`argparse` 让你把 Python 脚本变成专业的命令行工具，支持参数解析和帮助文档。\n\n"
                                "**核心步骤：**\n"
                                "1. 创建 `ArgumentParser` 对象\n"
                                "2. 用 `add_argument()` 定义参数\n"
                                "3. 调用 `parse_args()` 解析\n\n"
                                "**参数类型：**\n"
                                "- 位置参数 — `parser.add_argument(\"filename\")`\n"
                                "- 可选参数 — `parser.add_argument(\"-o\", \"--output\")`\n"
                                "- 标志位 — `parser.add_argument(\"-v\", \"--verbose\", action=\"store_true\")`"
                            ),
                            "code": (
                                "import argparse\n\n"
                                "parser = argparse.ArgumentParser(\n"
                                "    description=\"批量重命名文件\"\n"
                                ")\n"
                                "parser.add_argument(\"folder\", help=\"目标文件夹路径\")\n"
                                "parser.add_argument(\"-p\", \"--prefix\", default=\"file_\",\n"
                                "                    help=\"文件名前缀（默认 file_）\")\n"
                                "parser.add_argument(\"-d\", \"--dry-run\", action=\"store_true\",\n"
                                "                    help=\"预览模式，不真正执行\")\n\n"
                                "args = parser.parse_args()\n"
                                "print(f\"文件夹: {args.folder}\")\n"
                                "print(f\"前缀:   {args.prefix}\")\n"
                                "print(f\"预览:   {args.dry_run}\")\n\n"
                                "# 运行：python rename.py ./photos -p photo_ -d"
                            ),
                        },
                    ],
                },
            ],
        },
    ]
}

if __name__ == "__main__":
    import json
    from pathlib import Path
    output = Path(__file__).parent.parent / "data" / "roadmap.json"
    output.write_text(
        json.dumps(ROADMAP, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(f"✅ roadmap.json 已生成，共 {sum(len(m['points']) for s in ROADMAP['stages'] for m in s['modules'])} 个知识点")
