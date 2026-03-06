# 第六部分：MCP 扩展生态

## 1. MCP 是什么

### 1.1 定义

**MCP (Model Context Protocol)** 是一个开放协议，让 AI 模型能够安全地与外部工具和数据源交互。

### 1.2 为什么重要

|  Without MCP | With MCP |
|-------------|----------|
| AI 无法访问实时数据 | 可以获取最新信息 |
| AI 无法执行外部工具 | 可以调用 API、查询数据库 |
| 每个工具需要单独集成 | 统一协议，即插即用 |
| 安全风险高 | 权限可控，安全审计 |

### 1.3 MCP 架构

```
┌─────────────────┐     ┌─────────────────┐
│   Claude Code   │     │  MCP Server     │
│   (AI Client)   │◄───►│  (Tool Provider)│
└─────────────────┘     └─────────────────┘
        │                       │
        │  JSON-RPC 通信        │
        │                       │
        └───────────────────────┘
          通过 stdio 或 SSE
```

---

## 2. 内置 MCP 服务器

### 2.1 GitHub MCP

用于访问 GitHub API，执行代码审查、Issue 管理等操作。

#### 配置方法

```json
{
  "mcpServers": {
    "github": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-github"],
      "env": {
        "GITHUB_TOKEN": "ghp_xxx"
      }
    }
  }
}
```

#### 获取 Token

1. 访问 https://github.com/settings/tokens
2. 创建新 Token
3. 选择权限：`repo`, `read:user`, `user:email`
4. 复制 Token 到配置

#### 可用工具

| 工具 | 功能 |
|------|------|
| `create_pull_request` | 创建 PR |
| `get_issue` | 获取 Issue 详情 |
| `search_repositories` | 搜索仓库 |
| `get_file_contents` | 获取文件内容 |
| `create_issue` | 创建 Issue |

#### 使用示例

```bash
# 让 AI 使用 GitHub MCP
请帮我创建一个 PR，分支是 feature/new-auth，标题是 "Add authentication"
```

---

### 2.2 Context7 MCP

提供实时文档和 API 参考。

#### 配置方法

```json
{
  "mcpServers": {
    "context7": {
      "command": "npx",
      "args": ["-y", "@context7/mcp-server"]
    }
  }
}
```

#### 功能

- 查询最新 API 文档
- 获取库的使用示例
- 检查版本兼容性

#### 使用示例

```bash
# 查询 React 18 的 Suspense 用法
Context7，帮我查一下 React 18 中 Suspense 的最新用法
```

---

### 2.3 Code Reasoning MCP

增强代码分析和推理能力。

#### 配置方法

```json
{
  "mcpServers": {
    "code-reasoning": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/code-reasoning"]
    }
  }
}
```

#### 功能

- 深度代码分析
- 算法复杂度评估
- 安全漏洞检测
- 性能瓶颈分析

---

## 3. 自定义 MCP 开发

### 3.1 开发环境搭建

```bash
# 安装 MCP SDK
npm install @modelcontextprotocol/sdk

# 创建项目
mkdir my-mcp-server
cd my-mcp-server
npm init -y
```

### 3.2 基础 MCP 服务器

```typescript
// index.ts
import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";

const server = new McpServer({
  name: "my-mcp-server",
  version: "1.0.0",
});

// 定义工具
server.tool(
  "hello",
  "Say hello to someone",
  {
    name: { type: "string", description: "Name to greet" },
  },
  async ({ name }) => {
    return {
      content: [
        {
          type: "text",
          text: `Hello, ${name}!`,
        },
      ],
    };
  }
);

// 启动服务器
const transport = new StdioServerTransport();
await server.connect(transport);
```

### 3.3 配置使用

```json
{
  "mcpServers": {
    "my-server": {
      "command": "node",
      "args": ["/path/to/my-mcp-server/index.js"]
    }
  }
}
```

### 3.4 发布到 npm

```bash
# 打包
npm run build

# 发布
npm publish
```

---

## 4. 常用 MCP 服务器推荐

### 4.1 数据库类

| 服务器 | 功能 | 安装 |
|--------|------|------|
| PostgreSQL | 查询 PostgreSQL 数据库 | `@modelcontextprotocol/server-postgres` |
| SQLite | SQLite 数据库操作 | `@modelcontextprotocol/server-sqlite` |
| MongoDB | MongoDB 查询 | `@mongodb/mcp-server` |

### 4.2 文件系统类

| 服务器 | 功能 | 安装 |
|--------|------|------|
| Filesystem | 安全文件操作 | `@modelcontextprotocol/server-filesystem` |
| Google Drive | 访问 Google Drive | `@modelcontextprotocol/server-gdrive` |

### 4.3 开发工具类

| 服务器 | 功能 | 安装 |
|--------|------|------|
| Git | Git 操作增强 | `@modelcontextprotocol/server-git` |
| Puppeteer | 浏览器自动化 | `@modelcontextprotocol/server-puppeteer` |
| Playwright | E2E 测试 | `@playwright/mcp-server` |

---

## 5. MCP 安全最佳实践

### ✅ 推荐做法

1. **最小权限原则**
   - 只授予必要的权限
   - 使用只读 Token

2. **环境变量管理**
   ```bash
   # 使用 .env 文件
   export GITHUB_TOKEN=$(cat ~/.secrets/github_token)
   ```

3. **定期更新 Token**
   - 每 90 天更换一次
   - 发现异常立即更换

### ❌ 避免做法

1. 不要在配置文件中硬编码 Token
2. 不要使用 `sudo` 运行 MCP 服务器
3. 不要开放不必要的网络端口

---

## 6. 故障排查

### 常见问题

#### 问题 1：MCP 服务器无法启动

```bash
# 检查日志
claude --verbose

# 手动测试服务器
npx -y @modelcontextprotocol/server-github
```

#### 问题 2：Token 无效

```bash
# 验证 Token
curl -H "Authorization: token ghp_xxx" https://api.github.com/user
```

#### 问题 3：连接超时

```bash
# 检查网络
ping api.github.com

# 检查代理设置
echo $http_proxy
```

---

*继续阅读：[第七部分 - 实战工作流](../07-practical-workflows/07-practical-workflows.md)*
