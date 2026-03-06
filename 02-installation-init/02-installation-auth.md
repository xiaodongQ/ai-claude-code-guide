# 第二部分：安装与初始化（Linux 环境）

## 1. 两种安装方式对比

### 1.1 npm 安装（推荐）

**安装命令**：

```bash
npm install -g @anthropic-ai/claude-code
```

**优点**：
- ✅ 自动处理依赖
- ✅ 跨平台兼容
- ✅ 更新方便（`npm update -g`）

**缺点**：
- ❌ 需要 Node.js 环境（v18+）

**前置要求**：

```bash
# 检查 Node.js 版本
node --version  # 需要 v18.0.0 或更高

# 如未安装，使用 nvm 安装
curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.39.0/install.sh | bash
nvm install 18
```

### 1.2 原生安装（独立二进制）

**安装命令**：

```bash
# 下载最新版本的二进制文件
curl -fsSL https://claude.ai/install.sh | bash
```

**优点**：
- ✅ 无需 Node.js 运行时
- ✅ 启动速度略快
- ✅ 更小的内存占用

**缺点**：
- ❌ 平台特定版本
- ❌ 手动更新

### 1.3 安装方式对比表

| 特性 | npm 安装 | 原生安装 |
|------|----------|----------|
| 依赖要求 | Node.js v18+ | 无 |
| 安装大小 | ~150MB | ~50MB |
| 启动速度 | 正常 | 略快 |
| 更新方式 | `npm update -g` | 重新下载 |
| 推荐场景 | 已有 Node 环境 | 最小化安装 |

---

## 2. 首次启动完整流程

### 2.1 启动命令

```bash
# 进入项目目录
cd /home/my-project

# 启动 Claude Code
claude
```

### 2.2 OAuth 认证详解

**认证流程**：

```
1. 首次运行 claude，检测到未认证
   ↓
2. 显示认证 URL 和激活码
   ↓
3. 用户在浏览器打开 URL
   ↓
4. 登录 Anthropic 账号并授权
   ↓
5. 自动跳转回终端，完成认证
   ↓
6. 令牌保存到 ~/.config/claude-code/auth.json
```

**认证输出示例**：

```
Welcome to Claude Code!

To authenticate, please visit:
https://claude.ai/oauth/activate?code=ABCD-1234

Or enter the code manually at: https://claude.ai/activate

Waiting for authentication...
```

### 2.3 认证问题排查

```bash
# 查看认证状态
cat ~/.config/claude-code/auth.json

# 清除认证重新登录
rm ~/.config/claude-code/auth.json
claude  # 重新认证

# 检查认证目录权限
ls -la ~/.config/claude-code/
```

---

## 3. 关键初始化文件

### 3.1 CLAUDE.md - 项目指南文件

**位置**：`<project>/.claude/CLAUDE.md` 或项目根目录 `CLAUDE.md`

**这是最重要的初始化文件！** 它定义了 AI 如何理解你的项目。

#### 完整示例

```markdown
# CLAUDE.md

## 项目概述
这是一个基于 React + TypeScript 的电商前台应用。

## 技术栈
- **框架**: React 18
- **语言**: TypeScript 5
- **样式**: Tailwind CSS
- **状态管理**: Zustand
- **构建工具**: Vite

## 构建与测试
```bash
# 安装依赖
npm install

# 开发模式
npm run dev

# 构建生产版本
npm run build

# 运行测试
npm test
npm run test:coverage
```

## 代码规范
- **命名**:
  - 组件：PascalCase (如 `UserProfile.tsx`)
  - 函数：camelCase (如 `getUserData`)
  - 常量：UPPER_CASE (如 `MAX_RETRY_COUNT`)
- **缩进**: 2 空格
- **引号**: 单引号
- **分号**: 不使用

## 目录结构
```
src/
├── components/     # 可复用 UI 组件
├── pages/          # 页面组件
├── hooks/          # 自定义 Hooks
├── stores/         # Zustand 状态
├── utils/          # 工具函数
├── types/          # TypeScript 类型
└── assets/         # 静态资源
```

## 重要业务逻辑
- 用户认证通过 JWT，令牌存储在 localStorage
- API 基础 URL: `https://api.example.com/v1`
- 购物车数据需要持久化到 IndexedDB

## 注意事项
- 不要修改 `src/legacy/` 目录的旧代码
- 所有新组件必须编写单元测试
- 使用 `pnpm` 而非 `npm` 管理依赖
```

#### CLAUDE.md 最佳实践

| 原则 | 说明 |
|------|------|
| **保持简洁** | 只写关键信息，避免冗长 |
| **及时更新** | 技术栈变化时同步更新 |
| **具体明确** | 避免模糊描述，给出具体路径和命令 |
| **分层组织** | 使用标题分层，便于快速定位 |

### 3.2 .claudeignore - 忽略文件配置

**位置**：`<project>/.claude/.claudeignore`

**语法**：与 `.gitignore` 完全兼容

#### 完整示例

```
# 依赖目录
node_modules/
vendor/
.venv/

# 构建输出
dist/
build/
out/
*.o
*.so

# 环境文件
.env
.env.local
.env.*.local

# 日志文件
*.log
npm-debug.log*
yarn-debug.log*

# 编辑器文件
.vscode/
.idea/
*.swp
*.swo

# 系统文件
.DS_Store
Thumbs.db

# 敏感数据
*.key
*.pem
secrets/
credentials/

# 大型数据（除非明确引用）
data/*.csv
data/*.xlsx
*.parquet

# Git 历史（默认已忽略，但可显式声明）
.git/
```

#### 高级用法

```
# 忽略所有 .log 文件
*.log

# 但保留 important.log
!important.log

# 忽略整个目录
logs/

# 只忽略根目录的文件
/root-only-file.txt

# 使用通配符
temp_*
build-v?.txt
```

---

## 4. 代理配置（Linux 环境）

### 4.1 为什么需要代理

由于 Anthropic 的服务可能需要通过代理访问，在 Linux 环境下正确配置代理至关重要。

### 4.2 系统级代理配置

#### 临时配置（当前会话）

```bash
# HTTP 代理
export http_proxy="http://proxy.example.com:8080"

# HTTPS 代理
export https_proxy="http://proxy.example.com:8080"

# 无代理列表（可选）
export no_proxy="localhost,127.0.0.1,.local"

# 验证配置
echo $http_proxy
echo $https_proxy
```

#### 永久配置（~/.bashrc 或 ~/.zshrc）

```bash
# 添加到 ~/.zshrc
cat >> ~/.zshrc << 'EOF'

# 代理配置
export http_proxy="http://proxy.example.com:8080"
export https_proxy="http://proxy.example.com:8080"
export no_proxy="localhost,127.0.0.1,.local"
EOF

# 使配置生效
source ~/.zshrc
```

### 4.3 验证代理连接

```bash
# 测试代理是否工作
curl -vvk https://claude.ai

# 检查代理连接
curl -x http://proxy.example.com:8080 https://claude.ai

# 测试 without 代理（应该失败）
unset http_proxy https_proxy
curl https://claude.ai
```

### 4.4 常见问题排查

```bash
# 1. 检查代理是否可达
nc -vz proxy.example.com 8080

# 2. 检查 DNS 解析
nslookup proxy.example.com

# 3. 检查防火墙
sudo iptables -L -n | grep 8080

# 4. 使用代理诊断工具
curl -x http://proxy.example.com:8080 https://httpbin.org/ip
```

### 4.5 企业环境代理配置

如果你的公司使用 PAC 文件或特殊认证：

```bash
# 使用认证代理（用户名: 密码@代理）
export https_proxy="http://username:password@proxy.company.com:8080"

# 或使用 CNTLM（NTLM 认证）
# 安装：sudo apt install cntlm
# 配置：/etc/cntlm.conf
cntlm -c /etc/cntlm.conf -u username -d DOMAIN -p password

# 然后指向本地 CNTLM
export https_proxy="http://localhost:3128"
```

---

## 5. 初始化检查清单

完成以下检查，确保 Claude Code 正确初始化：

```bash
# □ 1. 检查安装
claude --version

# □ 2. 检查认证状态
ls -la ~/.config/claude-code/auth.json

# □ 3. 创建测试项目
mkdir -p /home/test-claude-project
cd /home/test-claude-project

# □ 4. 初始化项目配置
claude /init

# □ 5. 验证 CLAUDE.md 生成
cat .claude/CLAUDE.md

# □ 6. 测试基础对话
echo "Hello, 请帮我创建一个简单的 Python 脚本" | claude
```

---

## 6. 快速开始模板

### 6.1 标准项目 CLAUDE.md 模板

```markdown
# CLAUDE.md

## 技术栈
- 语言：
- 框架：
- 构建工具：

## 命令
- 构建：
- 测试：
- 运行：

## 代码规范
- 命名：
- 缩进：

## 核心目录
-

## 注意事项
-
```

### 6.2 标准 .claudeignore 模板

```
node_modules/
dist/
.env
*.log
.DS_Store
```

---

*继续阅读：[第三部分 - 权限模式深度解析](../03-permission-modes/03-permission-modes.md)*
