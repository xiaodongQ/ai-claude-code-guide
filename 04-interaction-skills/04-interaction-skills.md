# 第四部分：交互技巧与快捷键

## 1. @引用文件

### 1.1 基本语法

```bash
@文件路径              # 引用单个文件
@目录/                 # 引用整个目录
@文件 1 @文件 2         # 引用多个文件
```

### 1.2 Tab 自动补全

输入 `@` 后按 Tab 键可以自动补全文件路径：

```bash
@src/components/<TAB>   # 显示该目录下所有文件
@src/<TAB>              # 显示 src 目录结构
```

### 1.3 引用示例

```bash
# 引用单个文件进行分析
请分析 @src/utils/helper.ts 的代码结构

# 引用多个文件
对比 @file1.py 和 @file2.py 的实现差异

# 引用整个目录
@src/ 目录下有哪些组件使用了 Redux？
```

---

## 2. ! 执行命令

### 2.1 基本语法

```bash
!命令                  # 快速执行 Bash 命令
```

### 2.2 常用命令示例

```bash
!ls -la               # 查看目录内容
!cat 文件名             # 查看文件内容
!npm test             # 运行测试
!git status           # 查看 Git 状态
!grep -r "关键词" src/ # 搜索代码
!ps aux | grep node   # 查看进程
```

### 2.3 与 AI 命令结合

```bash
# 先执行命令查看结果，再让 AI 分析
!npm test
测试失败了，请分析错误日志并修复
```

---

## 3. 快捷键大全

| 快捷键 | 功能 | 记忆口诀 |
|--------|------|----------|
| `Ctrl + C` | 取消/中断当前操作 | **C**ancel |
| `Ctrl + L` | 清屏 | **L**ight/Clean |
| `Ctrl + R` | 搜索历史消息 | **R**ecall |
| `Ctrl + O` | 切换详细/简洁模式 | **O**pen view |
| `Ctrl + K` | 清空输入框 | **K**lear |
| `Shift + Tab` | 循环切换权限模式 | 循环切换 |
| `Tab` | 自动补全路径 | 补全 |
| `Shift + Enter` | 换行（不发送） | 多行输入 |
| `Esc` | 打断 AI 当前输出 | 停止 |

### 3.1 详细说明

#### Ctrl + C（取消/中断）
- 中断 AI 的当前响应
- 取消正在执行的命令
- 退出 Claude Code

#### Ctrl + L（清屏）
- 清空当前屏幕内容
- 保持对话历史
- 让界面更清爽

#### Ctrl + R（搜索历史）
- 搜索之前的对话
- 快速找到特定话题
- 支持关键词匹配

#### Ctrl + O（详细模式）
- 切换 AI 输出的详细程度
- 简洁模式 vs 完整模式
- 适合快速浏览

---

## 4. 斜杠命令速查

| 命令 | 功能 | 示例 |
|------|------|------|
| `/init` | 初始化项目，生成 CLAUDE.md | `/init` |
| `/compact` | 压缩上下文，节省 Token | `/compact` |
| `/undo` | 撤销上一次文件修改 | `/undo` |
| `/reset` | 重置当前会话 | `/reset` |
| `/cost` | 查看当前会话费用 | `/cost` |
| `/tokens` | 查看 Token 使用情况 | `/tokens` |
| `/model` | 切换使用的模型 | `/model claude-sonnet-4-6` |
| `/agents` | 管理子代理 | `/agents` |
| `/permissions` | 权限设置 | `/permissions plan` |
| `/mcp` | MCP 服务器管理 | `/mcp list` |
| `/help` | 显示帮助信息 | `/help` |
| `/docs` | 打开官方文档 | `/docs` |

### 4.1 常用命令详解

#### /init
初始化当前项目，自动生成 `CLAUDE.md` 文件：
```bash
/init
# 会生成包含项目结构、构建命令、测试命令的 CLAUDE.md
```

#### /compact
压缩当前对话上下文，保留核心信息：
```bash
/compact
# 减少 Token 使用，适合长对话后使用
```

#### /undo
撤销 AI 上一次的文件修改：
```bash
/undo
# 恢复到修改前的状态
```

#### /model
切换使用的 Claude 模型：
```bash
/model claude-opus-4-6     # 最强模型，适合复杂任务
/model claude-sonnet-4-6   # 平衡性能和速度
/model claude-haiku-4-5    # 快速响应，适合简单任务
```

---

## 5. 高效交互技巧

### 5.1 任务分解

将大任务分解为小步骤：
```bash
# 不好的做法
请重构整个项目

# 好的做法
1. 先分析项目结构
2. 识别需要重构的模块
3. 逐个模块进行重构
```

### 5.2 上下文管理

```bash
# 明确指定相关文件
请分析 @src/auth/login.ts 和 @src/auth/oauth.ts 的认证逻辑

# 使用目录引用
@src/components/ 下有哪些组件使用了 useEffect？
```

### 5.3 迭代式开发

```bash
# 第一轮：分析
请分析这个 bug 的原因

# 第二轮：方案
有哪些修复方案？

# 第三轮：实现
请实施方案一

# 第四轮：验证
运行测试确认修复
```

---

## 6. 提示词技巧

### 6.1 明确具体

```bash
# 模糊
修复这个 bug

# 具体
登录页面在 Safari 浏览器中点击按钮无响应，
请检查 @src/pages/login.tsx 的事件处理代码
```

### 6.2 提供上下文

```bash
# 缺少上下文
为什么不工作？

# 完整上下文
环境：Node 20, React 18
现象：点击按钮后页面空白
错误：控制台显示 "undefined is not a function"
相关文件：@src/components/button.tsx
```

### 6.3 指定输出格式

```bash
请修复这个 bug，输出：
1. 问题原因
2. 修复方案
3. 修改的代码 diff
4. 验证步骤
```

---

*继续阅读：[第五部分 - 配置文件](../05-configuration/05-configuration.md)*
