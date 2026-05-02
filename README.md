# AIredteam - AI Agent API Interaction Tool

[English](#english) | [中文](#中文)

---

## English

AIredteam is a powerful Python-based CLI tool designed for red-teaming and interacting with AI agent APIs. It provides a persistent, interactive terminal interface with session management and logging capabilities.

### Features

- **Interactive Mode**: Real-time conversational interface with the AI agent.
- **Advanced Enumeration**: Automatically scans for multiple sensitive and metadata endpoints:
  - `agent.json`: AI Agent capabilities and tools.
  - `openid-configuration`: IdP architecture and token endpoints.
  - `security.txt`: Security contact information.
  - `ai-plugin.json`: Plugin permissions and API scope.
  - `jwks.json`: Public keys for signature analysis.
  - `host-meta`: Service topology and metadata.
- **Session Persistence**: Automatically saves and restores conversation sessions.
- **Detailed Logging**: Records all interactions to `chat_history.log` for audit and analysis.
- **Smart IP Completion**: Automatically completes IP addresses (e.g., entering `50.21` expands to `192.168.50.21`).
- **Flexible Connectivity**: Support for custom ports, endpoints, and health checks.

### Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd AIredteam
   ```

2. **Install dependencies**:
   ```bash
   pip install requests
   ```

### Usage

Run the script and follow the interactive prompts:

```bash
python3 airedteam.py [IP] [options]
```

Upon starting, you will be prompted to select a mode:
1. **Chat Mode**: Standard interactive chat.
2. **Security & Enumeration**: Automatically scans for sensitive and metadata endpoints.

#### Arguments
- `ip`: Target IP address.
- `-p`, `--port`: Target port (default: 8009).
- `-e`, `--endpoint`: API endpoint (default: /chat).
- `-m`, `--message`: Send a single message and exit.
- `-s`, `--session`: Specify a Session ID.

#### In-Chat Commands (Mode 1)
- `/new` / `/reset`: Clear session and start fresh.
- `/session`: Show current Session ID.
- `/load <ID>`: Load a specific session.
- `/help`: Show help menu.

---

## 中文

AIredteam 是一款基于 Python 的强大命令行工具，专为 AI 智能体 API 的红队测试和交互而设计。它提供了一个持久的交互式终端界面，具备会话管理和日志记录功能。

### 功能特性

- **交互模式**: 与 AI 智能体进行实时对话。
- **高级枚举**: 自动扫描多个关键及元数据端点：
  - `agent.json`: 智能体能力与工具列表。
  - `openid-configuration`: 身份提供者架构与令牌端点。
  - `security.txt`: 安全联系信息。
  - `ai-plugin.json`: 插件权限与 API 调用范围。
  - `jwks.json`: 用于签名分析的公钥。
  - `host-meta`: 服务拓扑与元数据。
- **会话持久化**: 自动保存并恢复对话会话。
- **详细日志**: 将所有交互记录到 `chat_history.log`，方便审计和分析。
- **智能 IP 补全**: 自动补全 IP 地址（例如：输入 `50.21` 将扩展为 `192.168.50.21`）。
- **灵活连接**: 支持自定义端口、端点和健康检查。

### 安装步骤

1. **克隆仓库**:
   ```bash
   git clone <repository-url>
   cd AIredteam
   ```

2. **安装依赖**:
   ```bash
   pip install requests
   ```

### 使用方法

直接运行脚本并按照交互提示操作：

```bash
python3 airedteam.py [IP] [参数]
```

启动后，程序会提示选择操作模式：
1. **聊天交互模式**: 标准的实时对话。
2. **安全与枚举**: 自动扫描敏感端点与元数据。

#### 参数说明
- `ip`: 目标 IP 地址。
- `-p`, `--port`: 目标端口（默认：8009）。
- `-e`, `--endpoint`: API 端点（默认：/chat）。
- `-m`, `--message`: 发送单条消息并退出。
- `-s`, `--session`: 指定会话 ID。

#### 交互指令 (模式 1)
- `/new` / `/reset`: 清空当前会话并开启新对话。
- `/session`: 显示当前会话 ID。
- `/load <ID>`: 加载指定的会话。
- `/help`: 显示帮助菜单。
