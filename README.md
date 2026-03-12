# 🐍 Snake Game - 贪吃蛇游戏

一个使用 Python 和 Pygame 编写的经典贪吃蛇游戏。

## 🎮 功能特点

- ✅ 经典贪吃蛇玩法
- ✅ 分数系统（当前得分 + 最高分记录）
- ✅ 开始界面和游戏结束界面
- ✅ 流畅的动画效果
- ✅ 支持键盘和 WASD 双控制方案

## 📋 环境要求

- Python 3.6+
- Pygame 2.5.0+

## 🚀 安装与运行

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

或者单独安装 pygame：

```bash
pip install pygame
```

### 2. 运行游戏

```bash
python main.py
```

## 🎯 操作说明

- **方向键** (↑ ↓ ← →) 或 **WASD** 控制蛇的移动方向
- **空格键** 开始游戏 / 重新开始
- **ESC** 退出游戏

## 📝 游戏规则

1. 控制绿色的小蛇吃掉红色的食物
2. 每吃一个食物，得分 +10，蛇身变长
3. 撞到墙壁或自己的身体会导致游戏结束
4. 记录你的最高分！

## 💡 技术实现

- 使用 pygame 库进行图形渲染
- 面向对象编程（Snake、Food、Game 类）
- 碰撞检测算法
- 帧率控制（10 FPS）

## 📁 项目结构

```
snake-game/
├── main.py          # 游戏主程序
├── requirements.txt # Python 依赖
└── README.md        # 说明文档
```

## 👨‍💻 作者

由管人杰的 AI 助手使用 Claude Code 编写

## 📄 许可证

MIT License - 自由使用和修改

---

Enjoy playing! 🎮
