# 第五部分：配置文件全面指南

## 1. 配置层级

Claude Code 的配置分为三个层级：

| 层级 | 位置 | 作用范围 | 优先级 |
|------|------|----------|--------|
| **用户级** | `~/.config/claude-code/settings.json` | 所有项目 | 最低 |
| **项目级** | `<project>/.claude/settings.json` | 当前项目 | 中 |
| **会话级** | 命令行参数 | 当前会话 | 最高 |

---

## 2. 用户级配置

### 2.1 配置文件位置

```bash
# Linux/macOS
~/.config/claude-code/settings.json

# Windows
%APPDATA%\Claude-Code\settings.json
```

### 2.2 完整配置示例

```json
{
  "permissions": {
    "defaultMode": "default",
    "allow": [
      "Bash(echo *)",
      "Bash(ls *)",
      "Bash(git status)",
      "Bash(npm test)",
      "Bash(npm run build)",
      "ReadFile(*)"
    ],
    "deny": [
      "Bash(rm -rf *)",
      "Bash(sudo *)",
      "Bash(curl * | sh *)",
      "WriteFile(**/.env)",
      "WriteFile(**/*.key)"
    ]
  },
  "mcpServers": {
    "github": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-github"],
      "env": {
        "GITHUB_TOKEN": "ghp_xxx"
      }
    },
    "context7": {
      "command": "npx",
      "args": ["-y", "@context7/mcp-server"]
    }
  },
  "thinking": {
    "budget": 8000
  },
  "theme": "dark",
  "language": "zh-CN",
  "autoCompact": true,
  "maxTokens": 4096
}
```

### 2.3 配置项详解

#### permissions（权限设置）
```json
{
  "permissions": {
    "defaultMode": "default|plan|accept-edits|bypass",
    "allow": ["允许的命令/操作列表"],
    "deny": ["禁止的命令/操作列表"]
  }
}
```

#### mcpServers（MCP 服务器）
```json
{
  "mcpServers": {
    "服务器名称": {
      "command": "启动命令",
      "args": ["参数列表"],
      "env": {
        "环境变量": "值"
      }
    }
  }
}
```

#### thinking（思考预算）
```json
{
  "thinking": {
    "budget": 8000  // Token 数量，控制 AI 思考深度
  }
}
```

#### theme（主题）
```json
{
  "theme": "dark|light|system"
}
```

---

## 3. 项目级配置

### 3.1 创建项目配置

在项目根目录创建 `.claude/` 目录：

```bash
mkdir -p .claude
```

### 3.2 项目级 settings.json

`.claude/settings.json` 用于项目特定设置：

```json
{
  "permissions": {
    "defaultMode": "accept-edits"
  },
  "mcpServers": {
    "project-specific-server": {
      "command": "./scripts/start-mcp.sh"
    }
  }
}
```

### 3.3 CLAUDE.md 项目指南

`CLAUDE.md` 是项目的 AI 使用说明文档：

```markdown
# CLAUDE.md - 项目指南

## 项目概述
这是一个 React + TypeScript 项目，用于...

## 构建与测试
- 安装依赖：`npm install`
- 开发启动：`npm run dev`
- 构建：`npm run build`
- 测试：`npm test`

## 代码规范
- 使用 TypeScript
- 缩进：2 空格
- 命名：
  - 变量/函数：camelCase
  - 组件：PascalCase
  - 常量：UPPER_SNAKE_CASE

## 目录结构
```
src/
├── components/     # UI 组件
├── hooks/          # React Hooks
├── utils/          # 工具函数
├── types/          # TypeScript 类型
└── pages/          # 页面组件
```

## 重要说明
- API 基础地址：http://localhost:3000/api
- 使用 JWT 认证
- 数据库：PostgreSQL 15
```

---

## 4. .claudeignore 文件

### 4.1 作用

`.claude/.claudeignore` 文件告诉 Claude Code 忽略哪些文件：

```
# 依赖目录
node_modules/
vendor/

# 构建输出
dist/
build/
*.pyc

# 敏感文件
.env
*.key
*.pem
.secrets/

# 日志文件
*.log
logs/

# 系统文件
.DS_Store
Thumbs.db
```

### 4.2 语法

与 `.gitignore` 语法相同：

| 语法 | 含义 | 示例 |
|------|------|------|
| `*` | 通配符 | `*.log` 忽略所有日志 |
| `**/` | 任意目录深度 | `**/temp` 忽略所有 temp 目录 |
| `/` 开头 | 相对项目根目录 | `/config.local.json` |
| `!` 开头 | 不排除（取反） | `!important.log` |

---

## 5. 自定义斜杠命令

### 5.1 创建自定义命令

在 `.claude/commands/` 目录下创建 `.md` 文件：

```bash
mkdir -p .claude/commands
```

### 5.2 命令示例

#### test.md
```markdown
运行项目的完整测试流程：

1. 先运行 lint：`npm run lint`
2. 运行单元测试：`npm test`
3. 运行集成测试：`npm run test:e2e`
4. 生成测试报告：`npm run test:coverage`
```

使用方法：
```bash
/test
```

#### deploy.md
```markdown
部署流程：

1. 确认当前分支是 main
2. 运行构建：`npm run build`
3. 运行测试确保通过
4. 执行部署脚本：`./scripts/deploy.sh`
5. 验证部署成功
```

使用方法：
```bash
/deploy
```

### 5.3 命令模板

```markdown
# <命令描述>

## 前置条件
- 需要哪些环境
- 需要哪些权限

## 执行步骤
1. 第一步
2. 第二步
...

## 验证方法
- 如何确认成功
```

---

## 6. 配置最佳实践

### ✅ 推荐做法

1. **用户级配置通用设置**
   - 默认权限模式
   - 常用 MCP 服务器
   - 主题偏好

2. **项目级配置特定设置**
   - 项目特定的 MCP 服务器
   - 项目特定的权限规则

3. **编写详细的 CLAUDE.md**
   - 构建和测试流程
   - 代码规范
   - 目录结构说明

4. **合理配置 .claudeignore**
   - 忽略敏感文件
   - 忽略大型依赖目录
   - 忽略构建产物

### ❌ 避免做法

1. 不要在配置文件中存储密钥
2. 不要全局设置 `bypass` 模式
3. 不要忽略 `.env` 等敏感文件保护
4. 不要在 CLAUDE.md 中硬编码路径

---

*继续阅读：[第六部分 - MCP 扩展](../06-mcp-extension/06-mcp-extension.md)*
