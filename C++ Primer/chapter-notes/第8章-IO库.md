# 第 8 章：IO 库

> **推荐指数：★★★ | 约 30 页 | 基础 IO 熟练即可，高级内容用时再查**

---

## 8.1 IO 类（★核心）

### 知识要点
| 头文件 | 类型 | 用途 |
|--------|------|------|
| `<iostream>` | `istream`/`ostream`/`iostream` | 控制台输入输出 |
| `<fstream>` | `ifstream`/`ofstream`/`fstream` | 文件输入输出 |
| `<sstream>` | `istringstream`/`ostringstream`/`stringstream` | 字符串流 |

- **继承关系**：`ifstream` 继承自 `istream`，`ofstream` 继承自 `ostream`
- 可以传递派生类对象给接受基类引用/指针的函数

### IO 对象无拷贝/赋值
- 不能拷贝或赋值 IO 对象
- 流不能是 const 的（读/写会改变其状态）
- 通常以**引用**方式传递和返回

### 条件状态
| 状态 | 含义 |
|------|------|
| `strm::good()` | 流有效，无错误 |
| `strm::eof()` | 到达文件尾 |
| `strm::fail()` | 可恢复的错误（如读到一个类型不匹配的值）|
| `strm::bad()` | 不可恢复的系统级错误 |
| `strm::clear()` | 重置所有状态 |
| `strm::clear(flags)` | 设置指定状态 |
| `strm::rdstate()` | 返回当前状态 |

- 流作为条件时，等价于 `!fail()`
- eof 和 fail 可能同时为 true（如读到文件尾时类型不匹配）

### 管理输出缓冲
- 刷新缓冲的时机：`endl`、程序结束、缓冲区满、`unitbuf`、读 cin/cerr
- `cout << flush;` —— 只刷新缓冲区
- `cout << ends;` —— 插入空字符并刷新
- `cout << unitbuf;` —— 每次输出都刷新
- `cout << nounitbuf;` —— 恢复正常缓冲

---

## 8.2 文件输入输出（★核心）

### 知识要点
```cpp
ifstream in(filename);         // 打开文件读
ofstream out(filename);        // 打开文件写（默认截断）
ofstream out(filename, ofstream::app);  // 追加模式
```

### 文件模式
| 模式 | 含义 |
|------|------|
| `in` | 读模式 |
| `out` | 写模式（隐式截断）|
| `app` | 追加模式（写前定位到文件尾）|
| `ate` | 打开后定位到文件尾 |
| `trunc` | 截断（覆盖原内容）|
| `binary` | 二进制模式 |

- `ofstream` 默认 `out | trunc`
- `fstream` 默认 `in | out`
- 每次 `open` 前应确保流已关闭（或创建新流对象）

---

## 8.3 string 流（★核心）

### 知识要点
```cpp
istringstream istr(s);  // 从 string 读取
ostringstream ostr;     // 写入 string
ostr.str();             // 获取构建的 string
```

- **istringstream**：适合将一行文本中的词逐个解析
- **ostringstream**：适合构造复杂的格式化字符串（渐进式构建）
- 模式与文件流相同

---

## 习题分级

### ⭐⭐⭐⭐⭐ 必做

| 习题 | 内容 | 理由 |
|------|------|------|
| 8.1 | 读入流直到 EOF，输出后重置流 | 条件状态核心操作 |
| 8.2 | 测试传递流引用的函数 | 流不能拷贝 |
| 8.4 | 从文件读入多行存入 vector | 文件读取基础 |
| 8.5 | 从文件逐个词读入 vector | 文件+vector 组合 |
| 8.9 | 用 istringstream 重写读入操作 | string 流核心 |
| 8.10 | 从 vector 逐行用 istringstream 解析 | string 流经典模式 |
| 8.11 | ostringstream 格式化电话号码 | string 输出流 |
| 8.13 | 格式化人名和电话号码到文件 | 综合 IO 练习 |

### ⭐⭐⭐⭐ 推荐

| 习题 | 内容 | 理由 |
|------|------|------|
| 8.3 | 各种 failbit/badbit/eofbit 的测试 | 条件状态深入 |
| 8.6 | 接受文件名作为参数的 Sales_data | 文件流参数 |
| 8.7 | 书店程序（文件输入+文件输出）| 完整文件处理 |
| 8.8 | 追加模式 vs 截断模式 | 文件模式区别 |

### ⭐⭐⭐ 选做

| 习题 | 内容 | 理由 |
|------|------|------|
| 8.12 | 为 PersonInfo 设计类内初始值 | 设计题 |
| 8.14 | 范围 for 中 auto& 的含义 | 引用理解 |

### ⭐⭐ 可跳过
（本章无此级别习题）

### ⭐ 跳过
（本章无此级别习题）
