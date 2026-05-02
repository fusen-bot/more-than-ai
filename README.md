# More Than AI

> Beyond artificial intelligence — an interactive DJ music assistant powered by iFlytek Spark AI, blending neural networks with creative audio engineering.

[English](#english) | [中文](#中文)

---

## English

### Overview

**More Than AI** reimagines the intersection of artificial intelligence and music production. Built with a Flask backend and an interactive web frontend, it serves as an AI-powered DJ companion capable of real-time music recommendations, intelligent mixing, and natural language music conversations.

### Architecture

```
┌─────────────────────────────────────────────────┐
│                   Frontend                       │
│  ┌──────────────┐  ┌──────────────────────────┐ │
│  │  Chat UI     │  │  DJ Stage (Three.js)     │ │
│  │  (Marked.js) │  │  WebGL Visualization     │ │
│  └──────────────┘  └──────────────────────────┘ │
│  ┌──────────────────────────────────────────┐   │
│  │  Audio Manager (Web Audio API)           │   │
│  └──────────────────────────────────────────┘   │
├─────────────────────────────────────────────────┤
│                   Backend                        │
│  ┌──────────────┐  ┌──────────────────────────┐ │
│  │  Flask API   │  │  iFlytek Spark AI        │ │
│  │  Routes      │  │  Streaming Chat Engine   │ │
│  └──────────────┘  └──────────────────────────┘ │
│  ┌──────────────────────────────────────────┐   │
│  │  DJ Brain — Music Recommendation Engine  │   │
│  └──────────────────────────────────────────┘   │
└─────────────────────────────────────────────────┘
```

### Features

- **AI-Powered Chat** — Real-time streaming conversations with iFlytek Spark LLM
- **Smart DJ Recommendations** — Genre-based music suggestions powered by AI analysis
- **Intelligent Mixing** — Audio track overlay with crossfade using pydub
- **WebGL DJ Stage** — Immersive 3D visualization built with Three.js
- **Conversation Persistence** — Chat history logging and replay
- **Danmaku Display** — Recent conversations rendered as floating chat overlays

### Tech Stack

| Layer        | Technology                              |
|-------------|-----------------------------------------|
| Frontend    | HTML5, CSS3, JavaScript, Three.js       |
| AI Engine   | iFlytek Spark AI (WebSocket streaming)  |
| Backend     | Flask, Python 3                         |
| Audio       | Web Audio API, pydub                    |
| Visualization | Three.js (WebGL)                      |

### Quick Start

```bash
# Clone the repository
git clone https://github.com/fusen-bot/more-than-ai.git
cd more-than-ai

# Configure environment
cp .env.example .env
# Edit .env with your iFlytek Spark API credentials

# Install dependencies
cd backend
pip install -r requirements.txt

# Launch the server
python main.py
```

Visit `http://localhost:5007` to interact with the AI DJ assistant.

### API Endpoints

| Method | Endpoint                    | Description               |
|--------|----------------------------|---------------------------|
| POST   | `/chat`                    | Send message to AI        |
| POST   | `/save_conversation`       | Save chat history         |
| POST   | `/load_conversation`       | Load saved conversation   |
| GET    | `/get_recent_conversations`| Get recent 10 messages    |

### Security

API credentials are loaded from environment variables. Never commit `.env` files to version control. See `.env.example` for required configuration.

### License

MIT

---

## 中文

### 项目简介

**More Than AI** — 不止于 AI。一个由讯飞星火大模型驱动的交互式 DJ 音乐助手，将神经网络与创意音频工程相融合。基于 Flask 后端与互动式 Web 前端，实现 AI 智能推荐、实时混音和自然语言音乐对话。

### 核心特性

- **AI 智能对话** — 基于讯飞星火大模型的流式实时聊天
- **DJ 智能推荐** — 基于流派的 AI 音乐分析与推荐
- **智能混音引擎** — 使用 pydub 实现音轨叠加与交叉淡入淡出
- **WebGL DJ 舞台** — 基于 Three.js 的沉浸式 3D 可视化
- **对话持久化** — 聊天记录日志与回放
- **弹幕展示** — 历史对话以浮动弹幕形式呈现

### 快速启动

```bash
git clone https://github.com/fusen-bot/more-than-ai.git
cd more-than-ai
cp .env.example .env
# 编辑 .env 文件，填入你的讯飞星火 API 凭证
cd backend
pip install -r requirements.txt
python main.py
```

访问 `http://localhost:5007` 开始与 AI DJ 助手互动。
