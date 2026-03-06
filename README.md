# Claude Code 完全学习指南

> 系统性掌握 Claude Code：从基础原理到高级技巧

**最后更新**: 2026-03-06 | **版本**: 1.0

---

## 📚 目录结构

```
claude-code-guide/
├── 01-core-principles/
│   └── 01-what-is-claude-code.md
├── 02-installation-init/
│   └── 02-installation-auth.md
├── 03-permission-modes/
│   └── 03-permission-modes.md
├── 04-interaction-skills/
│   └── 04-interaction-skills.md
├── 05-configuration/
│   └── 05-configuration.md
├── 06-mcp-extension/
│   └── 06-mcp-extension.md
├── 07-practical-workflows/
│   └── 07-practical-workflows.md
├── 08-advanced-techniques/
│   └── 08-advanced-techniques.md
├── 09-troubleshooting/
│   └── 09-troubleshooting.md
└── 10-learning-path/
    └── 10-learning-path.md
└── cheat-sheet.md
```

---

## 📖 各部分概览

### 第一部分：核心原理与架构
- **什么是 Claude Code** - 与 Copilot 的本质区别
- **O-T-A-V 工作流** - 感知→思考→行动→验证
- **多 Agent 架构** - 主从 Agent 协同
- **目录结构详解** - 安装、配置、缓存目录

👉 [开始阅读](./01-core-principles/01-what-is-claude-code.md)

---

### 第二部分：安装与初始化
- **npm vs 原生安装** - 两种方式对比
- **OAuth 认证流程** - 首次启动完整步骤
- **CLAUDE.md 编写** - 项目指南最佳实践
- **代理配置** - Linux 环境联网设置

👉 [开始阅读](./02-installation-init/02-installation-auth.md)

---

### 第三部分：权限模式深度解析
- **四种权限模式** - 默认/计划/接受编辑/绕过
- **模式切换方法** - 快捷键、命令行、配置文件
- **精细权限控制** - allow/deny 规则写法
- **安全边界** - 数据发送与保护

👉 [开始阅读](./03-permission-modes/03-permission-modes.md)

---

### 第四部分：交互技巧与快捷键
- **@引用** - 文件/目录引用与补全
- **!命令** - Bash 命令快速执行
- **快捷键大全** - 完整快捷键表格
- **斜杠命令** - /init、/compact、/undo 等

👉 [开始阅读](./04-interaction-skills/04-interaction-skills.md)

---

### 第五部分：配置文件全面指南
- **配置层级** - 用户级 vs 项目级
- **配置项详解** - permissions、mcpServers、thinking
- **CLAUDE.md 黄金法则** - 完整示例与模板

👉 [开始阅读](./05-configuration/05-configuration.md)

---

### 第六部分：MCP 扩展生态
- **MCP 是什么** - 为什么重要
- **GitHub/Context7 配置** - 实战示例
- **Code Reasoning MCP** - 增强推理能力
- **自定义 MCP 开发** - 入门指南

👉 [开始阅读](./06-mcp-extension/06-mcp-extension.md)

---

### 第七部分：实战工作流与提示词工程
- **代码库导航** - 快速理解陌生项目
- **缺陷修复三板斧** - 报错→诊断→修复→验证
- **TDD 工作流** - 测试驱动开发实践
- **高质量提示词模板** - 可直接套用

👉 [开始阅读](./07-practical-workflows/07-practical-workflows.md)

---

### 第八部分：高级技巧与性能优化
- **复杂需求拆解** - 模块化与步骤化
- **自定义斜杠命令** - 创建.md 文件即可
- **上下文工程** - 从提示到上下文
- **Token 优化** - 压缩、忽略、预算控制

👉 [开始阅读](./08-advanced-techniques/08-advanced-techniques.md)

---

### 第九部分：常见问题排查
- **安装失败** - Node 版本、PATH、权限
- **认证失败** - OAuth、代理、令牌
- **网络问题** - 代理配置、防火墙
- **诊断工具** - 日志、命令、脚本

👉 [开始阅读](./09-troubleshooting/09-troubleshooting.md)

---

### 第十部分：学习路线图
- **阶段一（1-3 天）** - 基础入门
- **阶段二（1 周）** - 熟练应用
- **阶段三（2 周）** - 高级技巧
- **阶段四（持续）** - 精通与贡献

👉 [开始阅读](./10-learning-path/10-learning-path.md)

---

## 🚀 快速开始

### 3 分钟速查

| 需求 | 命令/操作 |
|------|----------|
| 启动 Claude | `claude` |
| 引用文件 | `@文件路径` |
| 执行命令 | `!命令` |
| 切换模式 | `Shift + Tab` |
| 查看详细 | `Ctrl + O` |
| 清屏 | `Ctrl + L` |
| 搜索历史 | `Ctrl + R` |
| 压缩上下文 | `/compact` |
| 撤销修改 | `/undo` |
| 查看费用 | `/cost` |
| 权限设置 | `/permissions` |

### 常用权限模式

| 模式 | 适用场景 |
|------|----------|
| `default` | 日常开发，需确认 |
| `plan` | 代码分析、架构设计 |
| `accept-edits` | 批量修改、重构 |

### 核心配置文件

| 文件 | 位置 | 作用 |
|------|------|------|
| `settings.json` | `~/.config/claude-code/` | 全局设置 |
| `CLAUDE.md` | `<project>/` | 项目指南 |
| `.claudeignore` | `<project>/.claude/` | 忽略规则 |

---

## 📋 学习检查清单

### 入门级（1-3 天）
- [ ] 完成安装和认证
- [ ] 理解四种权限模式
- [ ] 会用 @ 引用文件
- [ ] 会用 ! 执行命令
- [ ] 会用基础斜杠命令

### 进阶级（1 周）
- [ ] 配置 allow/deny 规则
- [ ] 编写 settings.json
- [ ] 创建自定义斜杠命令
- [ ] 完成一个小项目重构

### 高级（2 周）
- [ ] 配置 GitHub MCP
- [ ] 配置 Context7 MCP
- [ ] 编写完整 CLAUDE.md
- [ ] 掌握提示词工程

### 精通（持续）
- [ ] 开发自定义 MCP
- [ ] 自动化工作流
- [ ] 制定团队规范
- [ ] 贡献社区资源

---

## 💡 提示词模板速查

### 功能实现
```
请实现 [功能]，要求：
- 技术栈：[技术]
- 验收条件：[条件列表]
- 相关文件：@[文件]
```

### 代码审查
```
请审查 @文件 的代码：
1. 代码规范
2. 潜在 bug
3. 性能问题
4. 安全漏洞
```

### Bug 修复
```
报错信息：[错误日志]
复现步骤：[步骤]
预期行为：[期望]
实际行为：[实际]

请诊断并修复。
```

### 重构优化
```
请重构 @文件，目标：
- 提高可读性
- 降低复杂度
- 添加类型注解
```

---

## 📚 推荐学习顺序

```
新手路线:
01 → 02 → 04 → 03 → 05 → 07 → 08 → 06 → 09 → 10
           ↑
       先学交互，再学权限

进阶路线:
03 → 05 → 06 → 07 → 08
权限   配置   MCP   工作流  优化
```

---

## 🔗 相关资源

### 官方资源
- [官方文档](https://docs.anthropic.com/claude-code/)
- [GitHub 仓库](https://github.com/anthropics/claude-code)
- [Discord 社区](https://discord.gg/claude)

### MCP 资源
- [MCP SDK](https://github.com/modelcontextprotocol/sdk)
- [MCP Servers](https://github.com/modelcontextprotocol/servers)

---

## 📝 使用说明

本学习资料采用 **Markdown** 格式，可以：

1. **在线阅读** - 使用任意 Markdown 阅读器
2. **打印学习** - 导出为 PDF 打印
3. **搜索查找** - 使用编辑器全局搜索
4. **做笔记** - 在文件中添加个人备注

---

## ⭐ 本指南特色

- ✅ **系统化结构** - 十个部分，循序渐进
- ✅ **实战导向** - 大量可执行的示例
- ✅ **表格汇总** - 关键信息一目了然
- ✅ **模板可直接套用** - 提示词、配置文件
- ✅ **Linux 环境适配** - 针对 Linux 优化

---

**祝你学习愉快，早日成为 Claude Code 高手！** 🎉
