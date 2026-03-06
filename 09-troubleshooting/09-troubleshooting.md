# 第九部分：常见问题排查

## 1. 安装失败

### 1.1 Node 版本问题

#### 症状
```bash
$ claude --version
Error: Unsupported Node.js version. Required: >=18.0.0
```

#### 解决方案
```bash
# 检查当前 Node 版本
node --version

# 使用 nvm 升级 Node
nvm install 20
nvm use 20
nvm alias default 20

# 重新安装 Claude Code
npm install -g @anthropic-ai/claude-code
```

---

### 1.2 PATH 问题

#### 症状
```bash
$ claude
command not found: claude
```

#### 解决方案
```bash
# 查找安装位置
npm list -g @anthropic-ai/claude-code

# 检查全局 bin 目录
npm config get prefix

# 添加 PATH（Linux/macOS）
export PATH=$(npm config get prefix)/bin:$PATH

# 添加到 ~/.zshrc 或 ~/.bashrc
echo 'export PATH=$(npm config get prefix)/bin:$PATH' >> ~/.zshrc
source ~/.zshrc
```

---

### 1.3 权限问题

#### 症状
```bash
$ npm install -g @anthropic-ai/claude-code
npm ERR! Error: EACCES: permission denied
```

#### 解决方案
```bash
# 方法 1：使用 nvm（推荐）
curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.39.0/install.sh | bash
nvm install 20

# 方法 2：修改 npm 目录权限
mkdir ~/.npm-global
npm config set prefix '~/.npm-global'
echo 'export PATH=~/.npm-global/bin:$PATH' >> ~/.zshrc
source ~/.zshrc

# 方法 3：临时使用 sudo（不推荐）
sudo npm install -g @anthropic-ai/claude-code
```

---

## 2. 认证失败

### 2.1 OAuth 认证超时

#### 症状
```
Error: OAuth timeout. Please try again.
```

#### 解决方案
```bash
# 清除认证缓存
rm -rf ~/.config/claude-code/auth.json

# 重新认证
claude

# 如果仍然失败，检查网络
curl -v https://claude.ai
```

---

### 2.2 Token 无效

#### 症状
```
Error: Invalid authentication token
```

#### 解决方案
```bash
# 查看当前认证
cat ~/.config/claude-code/auth.json

# 清除并重新认证
rm ~/.config/claude-code/auth.json
claude --login

# 检查系统时间是否准确（时间偏差会导致 Token 失效）
date
```

---

### 2.3 代理问题

#### 症状
```
Error: Network error. Unable to connect to Claude API
```

#### 解决方案
```bash
# 检查代理设置
echo $http_proxy
echo $https_proxy

# 临时禁用代理
unset http_proxy
unset https_proxy
claude

# 或者配置正确的代理
export https_proxy=http://proxy.example.com:8080
export http_proxy=http://proxy.example.com:8080
```

---

## 3. 网络问题

### 3.1 连接超时

#### 诊断步骤
```bash
# 测试 DNS 解析
nslookup claude.ai

# 测试连接
curl -v https://claude.ai

# 检查防火墙
iptables -L -n | grep claude
```

#### 解决方案
```bash
# 更换 DNS
sudo nano /etc/resolv.conf
# 添加：nameserver 8.8.8.8

# 检查防火墙规则
sudo ufw allow out 443/tcp
```

---

### 3.2 代理配置

#### Linux 环境配置
```bash
# 临时设置（当前会话）
export https_proxy=http://user:password@proxy:port
export http_proxy=http://user:password@proxy:port

# 永久设置（添加到 ~/.zshrc）
cat >> ~/.zshrc << EOF
export https_proxy=http://user:password@proxy:port
export http_proxy=http://user:password@proxy:port
EOF
source ~/.zshrc

# 验证
echo $https_proxy
```

#### 免代理设置
```bash
# 设置免代理域名
export no_proxy="localhost,127.0.0.1,localaddress,.local"
```

---

## 4. 诊断工具

### 4.1 日志查看

```bash
# 查看会话日志
ls -la ~/.config/claude-code/logs/

# 查看最近的错误
tail -n 100 ~/.config/claude-code/logs/*.json
```

### 4.2 诊断命令

```bash
# 系统信息诊断
claude --doctor

# 网络诊断
curl -v https://api.anthropic.com

# 认证诊断
cat ~/.config/claude-code/auth.json | jq .

# Token 使用诊断
/tokens
```

### 4.3 自检脚本

```bash
#!/bin/bash
# claude-diagnose.sh

echo "=== Claude Code 诊断脚本 ==="

echo -e "\n1. Node 版本"
node --version

echo -e "\n2. npm 版本"
npm --version

echo -e "\n3. Claude 版本"
claude --version 2>/dev/null || echo "未安装"

echo -e "\n4. 全局安装位置"
npm list -g @anthropic-ai/claude-code 2>/dev/null || echo "未全局安装"

echo -e "\n5. 配置文件"
ls -la ~/.config/claude-code/ 2>/dev/null || echo "配置目录不存在"

echo -e "\n6. 认证状态"
if [ -f ~/.config/claude-code/auth.json ]; then
    echo "认证文件存在"
    cat ~/.config/claude-code/auth.json | jq .expiresAt 2>/dev/null
else
    echo "未认证"
fi

echo -e "\n7. 网络连接"
curl -s -o /dev/null -w "%{http_code}" https://claude.ai || echo "无法连接"

echo -e "\n8. 代理设置"
echo "HTTP_PROXY: $http_proxy"
echo "HTTPS_PROXY: $https_proxy"
```

使用方法：
```bash
chmod +x claude-diagnose.sh
./claude-diagnose.sh
```

---

## 5. 常见问题速查

| 问题 | 可能原因 | 解决方案 |
|------|----------|----------|
| `command not found` | PATH 未配置 | 添加 npm bin 到 PATH |
| `OAuth timeout` | 网络问题 | 检查代理/防火墙 |
| `Invalid token` | Token 过期 | 清除 auth.json 重新认证 |
| 响应慢 | 模型负载高 | 切换模型或重试 |
| 内存不足 | 上下文太大 | 使用 /compact 压缩 |
| 文件无法读取 | 权限问题 | 检查文件权限 |

---

## 6. 获取帮助

### 6.1 官方渠道
```bash
# 内置帮助
/help

# 官方文档
/docs

# 命令行帮助
claude --help
```

### 6.2 社区资源
- GitHub Issues: https://github.com/anthropics/claude-code/issues
- Discord: https://discord.gg/claude
- 官方文档：https://docs.anthropic.com/claude-code/

---

*继续阅读：[第十部分 - 学习路线](../10-learning-path/10-learning-path.md)*
