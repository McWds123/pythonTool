# Python Tool

## I. Dependencies / 依赖的python库
Please check requirements.txt first to see the required libraries
1. PIL
2. colorama
3. pygame

## II. File Directory Structure /文件结构
tool/                 # Main directory / 主目录
│
├─ file/              # File tool module / 文件工具模块
│  └─ file.py         # File tool source code / 文件工具源文件
│
├─ gui/               # Graphical interface module / 图形界面模块
│  └─ gui.py          # GUI related source code / GUI相关源文件
│
├─ game/              # Game function module / 游戏功能模块
│  └─ game2d.py    # Game code source file / 游戏代码源文件
│
└─ language/          # Language resource module / 语言资源模块
   └─ language.py     # Language management code / 语言管理代码


## 多语言支持 | Multilingual Support

本项目支持五种语言：中文、英文、日语、韩语和俄语。提供两种翻译模式：内置字典模式和谷歌翻译API模式。

The project supports five languages: Chinese, English, Japanese, Korean, and Russian. Two translation modes are provided: built-in dictionary mode and Google Translate API mode.

### 翻译模式 | Translation Modes

1. **内置字典模式（默认）| Built-in Dictionary Mode (Default)**
   - 使用预定义的翻译字典，无需网络连接
   - Uses predefined translation dictionaries, no internet connection required

2. **谷歌翻译API模式 | Google Translate API Mode**
   - 使用谷歌翻译API进行实时翻译，支持更多动态内容
   - Uses Google Translate API for real-time translation, supporting more dynamic content

### 语言切换方法 | Language Switching Method

```python
# 示例 | Example
from tool.language import Language

# 创建语言实例（默认使用字典模式）| Create language instance (using dictionary mode by default)
gui = Gui()  # 或 game = Game() 或 file = File()

# 切换语言 | Switch language
gui.set_language("en_US")  # 英文 | English
gui.set_language("zh_CN")  # 中文 | Chinese
gui.set_language("ja_JP")  # 日语 | Japanese
gui.set_language("ko_KR")  # 韩语 | Korean
gui.set_language("ru_RU")  # 俄语 | Russian
```

### 使用谷歌翻译API模式 | Using Google Translate API Mode

```python
# 示例 | Example
from tool.file import File
from tool.game import Game
from tool.gui import Gui

# 创建实例时指定使用API模式 | Specify API mode when creating instances
file = File(translation_mode="api")
game = Game(translation_mode="api")
gui = Gui(translation_mode="api")

# 运行时切换翻译模式 | Switch translation mode at runtime
file.set_translation_mode("dict")  # 切换到字典模式 | Switch to dictionary mode
game.set_translation_mode("api")   # 切换到API模式 | Switch to API mode

# 检查当前翻译模式 | Check current translation mode
print(file.get_translation_mode())  # 输出: dict 或 api
```


## 贡献和反馈 | Contribution and Feedback

欢迎您为这个项目添加更多功能。如果您遇到任何问题，请随时在以下地址留言：

We welcome you to add more features. If you encounter any issues, feel free to leave comments at:

https://www.github.com/McWds123/pythonTool


## 许可证 | License

本项目遵循 MIT 许可证。

This project is licensed under the MIT License.



