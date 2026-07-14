# Nexus

> AI Agent 枢纽 — 通用智能助手框架

Nexus 是一个通用 AI Agent 框架，支持双模式（通用 + 专业）、四种 Skills（巡检/排障/日报/规则）、三种交互方式（CLI/Web Chat/REST API）。

## 定位

- **通用 AI Agent 框架**，不只是运维助手
- **Vision Agent 只是其中一个专业场景**
- 通过 MCP 协议接入任意工具
- 未来可独立部署，通过 REST API 对接 Vision Agent

## 双模式架构

```
用户输入 → 路由 Agent（意图识别）→ 分发

通用模式：MCP 工具（文件/搜索/天气/浏览器/...）
专业模式：Vision Agent API 工具（摄像头/告警/配置/规则/系统）
```

## 四种 Skills

| Skill | 功能 |
|-------|------|
| `/巡检` | 全系统健康检查 → 报告 |
| `/排障` | 单摄像头深度分析 |
| `/日报` | 汇总今日数据 → 日报 |
| `/规则` | 规则 CRUD 对话式操作 |

## 技术栈

- **框架**：LangChain + LangGraph
- **后端**：FastAPI + uvicorn
- **CLI**：typer + rich
- **定时任务**：APScheduler
- **适配器**：httpx（Vision Agent API）+ MCP

## 目录结构

```
nexus/
├── src/nexus/                  # 源码
│   ├── __init__.py
│   ├── __main__.py             # CLI 入口
│   ├── core/                   # 核心逻辑（state/graph/router）
│   ├── memory/                 # 记忆体系（4层）
│   ├── adapters/               # 适配器层
│   │   ├── vision_agent/       # Vision Agent REST API
│   │   └── mcp/                # MCP 通用工具
│   ├── skills/                 # Skills 编排
│   ├── scheduler.py            # 调度器
│   ├── web.py                  # FastAPI 路由
│   └── audit.py                # 审计日志
├── frontend/                   # 前端
├── configs/                    # 配置文件
│   ├── nexus.yaml              # 主配置
│   └── mcp_servers.yaml        # MCP 服务器配置
├── tests/                      # 测试
├── docs/                       # 文档
│   └── designs/                # 设计书
└── requirements.txt
```

## 文档

- [详细设计书](docs/designs/agent-langchain/detailed-design.md)
- [Agno 框架版设计](docs/designs/agent-agno/)
- [三 Agent 工作流](docs/designs/three-agent-workflow.md)

## 项目关系

- **始于**：Vision Agent 的运维思考
- **目前**：设计文档已完成，代码待实现
- **后续**：独立仓库，通过 REST API 对接 Vision Agent
