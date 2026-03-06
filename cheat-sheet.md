# Claude Code 速查表 (Cheat Sheet)

> 打印此页面，放在桌边随时参考！

---

## 🎯 核心命令

### 启动与退出
```bash
claude              # 启动 Claude Code
claude --version    # 查看版本
claude --help       # 查看帮助
Ctrl + C            # 退出/中断
Esc                 # 打断当前操作
```

### 权限模式切换
```bash
Shift + Tab              # 循环切换模式
claude --plan-mode       # 启动为计划模式
/permissions plan        # 切换为计划模式
/permissions default     # 切换为默认模式
/permissions accept-edits # 切换为接受编辑模式
```

---

## ⌨️ 快捷键大全

| 快捷键 | 功能 | 记忆口诀 |
|--------|------|----------|
| `Ctrl + C` | 取消/中断 | **C**ancel |
| `Ctrl + L` | 清屏 | **L**ight/Clean |
| `Ctrl + R` | 搜索历史 | **R**ecall |
| `Ctrl + O` | 详细模式 | **O**pen view |
| `Shift + Tab` | 切换模式 | 循环切换 |
| `Tab` | 自动补全 | 补全路径 |
| `Shift + Enter` | 换行 | 多行输入 |

---

## 📛 斜杠命令速查

| 命令 | 功能 | 示例 |
|------|------|------|
| `/init` | 初始化项目 | `/init` |
| `/compact` | 压缩上下文 | `/compact` |
| `/undo` | 撤销修改 | `/undo` |
| `/reset` | 重置会话 | `/reset` |
| `/cost` | 查看费用 | `/cost` |
| `/tokens` | Token 使用 | `/tokens` |
| `/model` | 切换模型 | `/model claude-sonnet-4-6` |
| `/agents` | 管理子代理 | `/agents` |
| `/permissions` | 权限设置 | `/permissions plan` |
| `/mcp` | MCP 管理 | `/mcp list` |
| `/help` | 帮助信息 | `/help` |

---

## 📂 文件引用与命令执行

### @ 引用文件
```
@文件路径              # 引用单个文件
@目录/                 # 引用整个目录
@文件 1 @文件 2         # 引用多个文件
@src/comp<TAB>         # Tab 补全
```

### ! 执行命令
```
!ls -la               # 查看目录
!cat 文件               # 查看文件内容
!npm test             # 运行测试
!git status           # Git 状态
!grep -r "xxx" src/   # 搜索代码
```

---

## 🔐 权限模式对比

| 模式 | 文件修改 | 命令执行 | 适用场景 |
|------|----------|----------|----------|
| **默认** | 需确认 | 需确认 | 日常开发 |
| **计划** | ❌ 禁止 | ❌ 禁止 | 代码分析 |
| **接受编辑** | ✅ 自动 | ⚠️ 部分确认 | 批量修改 |
| **绕过** | ✅ 自动 | ✅ 自动 | ⚠️ 沙盒专用 |

---

## 📝 配置文件模板

### 用户配置 (~/.config/claude-code/settings.json)
```json
{
  "permissions": {
    "defaultMode": "default",
    "allow": [
      "Bash(echo *)",
      "Bash(ls *)",
      "Bash(git status)",
      "Bash(npm test)"
    ],
    "deny": [
      "Bash(rm -rf *)",
      "Bash(sudo *)",
      "WriteFile(**/.env)"
    ]
  },
  "thinking": { "budget": 8000 },
  "theme": "dark"
}
```

### 项目忽略 (.claude/.claudeignore)
```
node_modules/
dist/
.env
*.log
.DS_Store
```

---

## 🤖 MCP 服务器配置

```json
{
  "mcpServers": {
    "github": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-github"],
      "env": { "GITHUB_TOKEN": "ghp_xxx" }
    },
    "context7": {
      "command": "npx",
      "args": ["-y", "@context7/mcp-server"]
    }
  }
}
```

---

## 💬 提示词模板

### Bug 修复
```
报错信息：[粘贴错误日志]
复现步骤：1... 2... 3...
预期：[应该怎样]
实际：[实际怎样]
请诊断并修复 @相关文件
```

### 功能实现
```
请实现 [功能]
验收条件：
- [ ] 条件 1
- [ ] 条件 2
技术栈：[技术]
相关文件：@[文件]
```

### 代码审查
```
请审查 @文件 的代码：
1. 代码规范 2. 潜在 bug
3. 性能问题 4. 安全漏洞
输出：问题表格 + 修复代码
```

### 重构优化
```
请重构 @文件：
目标：提高可读性、降低复杂度
约束：保持 API 兼容
输出：diff + 说明
```

---

## 🗂️ 目录结构

```
~/.claude-code/              # 全局安装目录
~/.config/claude-code/       # 用户配置目录
├── auth.json                # OAuth 认证
├── settings.json            # 用户设置
├── memory/                  # 记忆文件
└── logs/                    # 日志

<project>/.claude/           # 项目配置目录
├── CLAUDE.md                # 项目指南
├── .claudeignore            # 忽略规则
├── settings.json            # 项目设置
└── commands/                # 自定义命令

~/.cache/claude-code/        # 缓存目录
```

---

## 🔧 故障排查命令

```bash
# 检查安装
claude --version

# 检查认证
cat ~/.config/claude-code/auth.json

# 清除认证重新登录
rm ~/.config/claude-code/auth.json

# 检查代理
echo $http_proxy
echo $https_proxy

# 测试网络
curl -v https://claude.ai

# 查看 Token 使用
/tokens

# 压缩上下文
/compact
```

---

## 📚 学习路线

| 阶段 | 时间 | 目标 |
|------|------|------|
| 入门 | 1-3 天 | 安装、认证、基础交互 |
| 熟练 | 1 周 | 权限模式、配置文件 |
| 高级 | 2 周 | MCP、提示词工程 |
| 精通 | 持续 | 自定义开发、贡献 |

---

## 🎯 最佳实践

### ✅ 推荐
- 新项目先用 `/init` 生成 CLAUDE.md
- 修复 bug 用默认模式，重构用接受编辑模式
- 定期用 `/compact` 压缩上下文
- 敏感文件加入 `.claudeignore`

### ❌ 避免
- 不要在代码中硬编码密钥
- 绕过模式仅限沙盒环境
- 不要忽略 `.env` 文件保护

---

## 📞 获取帮助

```bash
/help                   # 查看帮助
claude --help          # 命令行帮助
/docs                  # 官方文档
```

**官方资源**：
- 文档：https://docs.anthropic.com/claude-code/
- GitHub: https://github.com/anthropics/claude-code
- Discord: https://discord.gg/claude

---

*速查表版本：1.0 | 更新日期：2026-03-06*
