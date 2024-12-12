## 作品概况
    勇士决斗：屠魔之旅
    一个2D动作类游戏
    类似简化版《魂斗罗》，玩家操控角色奔跑、跳跃、挥剑攻击，凭借快速反应和精准操作躲避敌人攻击，击败三关boss方能取得胜利

## 文件目录
```
project3/
│
├── main.py
├── assets/
│   ├── images/
│   │   └── background/
│   │   │   └── bgBamboo.png
│   │   │   └── Preview.png
│   │   │   └── Reference.png
│   │   │   └── start_menu.png
│   │   └── Enemy/
│   │   │   └── enemy1
│   │   │   └── enemy2
│   │   │   └── enemy3
│   │   └── Sprites/
│   │       └── 等 
│   ├── sounds/
│   │   └── 背景音乐.mp3
│   │   └── 剑挥舞音效.mp3
│   │   └── 胜利.mp3
│   │   └── 失败.mp3
│   └── fonts/
│       └── Kaishu.ttf
├── game/
    ├── game.py
    │── player.py
    └── settings.py
```
                            
## 项目打包
但需要先更改并配置资源路径 
```
pyinstaller --name=MyGame --onefile --windowed --add-data "assets;assets" main.py
```