import os
import json
from pathlib import Path
import googletrans
from googletrans import Translator

class LanguageError(Exception):
    pass

class Language:
    def __init__(self, default_lang="zh_CN", translation_mode="dict"):
        """初始化语言类
        
        Args:
            default_lang: 默认语言代码
            translation_mode: 翻译模式，可选值："dict"（使用内置字典）或"api"（使用谷歌翻译API）
        """
        # 支持的语言列表
        self.supported_languages = ["zh_CN", "en_US", "ja_JP", "ko_KR", "ru_RU"]
        
        # 当前语言
        self.current_lang = default_lang if default_lang in self.supported_languages else "zh_CN"
        
        # 翻译模式
        self.translation_mode = translation_mode.lower() if translation_mode.lower() in ["dict", "api"] else "dict"
        
        # 翻译API客户端
        self.translator = Translator() if self.translation_mode == "api" else None
        
        # 语言代码映射（googletrans使用的代码与我们使用的略有不同）
        self.lang_code_mapping = {
            "zh_CN": "zh-cn",
            "en_US": "en",
            "ja_JP": "ja",
            "ko_KR": "ko",
            "ru_RU": "ru"
        }
        
        # 语言字典
        self.language_dict = {
            "zh_CN": {
                "file_not_exists": "文件不存在:",
                "copy_file_success": "文件复制成功",
                "move_file_success": "文件移动成功",
                "delete_file_success": "文件删除成功",
                "rename_file_success": "文件重命名成功",
                "create_dir_success": "目录创建成功",
                "github_url": "https://www.github.com/McWds123/pythonTool",
                "welcome_message": "欢迎您添加更多功能。",
                "issue_message": "如果您遇到任何问题，请随时在以下地址留言：",
                "set_language_success": "语言设置成功",
                "set_language_failure": "设置语言失败:",
                "set_window_title_failure": "设置窗口标题失败:",
                "set_window_size_failure": "设置窗口大小失败:",
                "set_window_config_failure": "设置窗口配置失败:",
                "set_window_icon_failure": "设置窗口图标失败:",
                "window_icon_format_error": "窗口图标文件格式错误:",
                "run_window_failure": "运行窗口失败:",
                "create_image_failure": "创建图片失败:",
                "image_format_error": "图片文件格式错误:",
                "create_text_failure": "创建文本失败:",
                "create_button_failure": "创建按钮失败:",
                "create_inputbox_failure": "创建输入框失败:",
                "create_textarea_failure": "创建多行输入框失败:",
                "create_combobox_failure": "创建下拉列表框失败:",
                "display_text_failure": "显示文本失败:",
                "modify_widget_failure": "修改控件属性失败:",
            },
            "en_US": {
                "file_not_exists": "File not exists:",
                "copy_file_success": "File copied successfully",
                "move_file_success": "File moved successfully",
                "delete_file_success": "File deleted successfully",
                "rename_file_success": "File renamed successfully",
                "create_dir_success": "Directory created successfully",
                "github_url": "https://www.github.com/McWds123/pythonTool",
                "welcome_message": "We welcome you to add more features.",
                "issue_message": "If you encounter any issues, feel free to leave comments at:",
                "set_language_success": "Language set successfully",
                "set_language_failure": "Failed to set language:",
                "set_window_title_failure": "Failed to set window title:",
                "set_window_size_failure": "Failed to set window size:",
                "set_window_config_failure": "Failed to set window configuration:",
                "set_window_icon_failure": "Failed to set window icon:",
                "window_icon_format_error": "Window icon file format error:",
                "run_window_failure": "Failed to run window:",
                "create_image_failure": "Failed to create image:",
                "image_format_error": "Image file format error:",
                "create_text_failure": "Failed to create text:",
                "create_button_failure": "Failed to create button:",
                "create_inputbox_failure": "Failed to create input box:",
                "create_textarea_failure": "Failed to create text area:",
                "create_combobox_failure": "Failed to create combo box:",
                "display_text_failure": "Failed to display text:",
                "modify_widget_failure": "Failed to modify widget:",
            },
            "ja_JP": {
                "file_not_exists": "ファイルが存在しません:",
                "copy_file_success": "ファイルのコピーが成功しました",
                "move_file_success": "ファイルの移動が成功しました",
                "delete_file_success": "ファイルの削除が成功しました",
                "rename_file_success": "ファイル名の変更が成功しました",
                "create_dir_success": "ディレクトリの作成が成功しました",
                "github_url": "https://www.github.com/McWds123/pythonTool",
                "welcome_message": "より多くの機能を追加することを歓迎します。",
                "issue_message": "問題が発生した場合は、以下の場所にコメントを残してください：",
                "set_language_success": "言語が正常に設定されました",
                "set_language_failure": "言語の設定に失敗しました:",
                "set_window_title_failure": "ウィンドウのタイトル設定に失敗しました:",
                "set_window_size_failure": "ウィンドウのサイズ設定に失敗しました:",
                "set_window_config_failure": "ウィンドウの設定に失敗しました:",
                "set_window_icon_failure": "ウィンドウのアイコン設定に失敗しました:",
                "window_icon_format_error": "ウィンドウアイコンのファイル形式エラー:",
                "run_window_failure": "ウィンドウの実行に失敗しました:",
                "create_image_failure": "画像の作成に失敗しました:",
                "image_format_error": "画像ファイル形式エラー:",
                "create_text_failure": "テキストの作成に失敗しました:",
                "create_button_failure": "ボタンの作成に失敗しました:",
                "create_inputbox_failure": "入力ボックスの作成に失敗しました:",
                "create_textarea_failure": "テキストエリアの作成に失敗しました:",
                "create_combobox_failure": "コンボボックスの作成に失敗しました:",
                "display_text_failure": "テキストの表示に失敗しました:",
                "modify_widget_failure": "ウィジェットの変更に失敗しました:",
            },
            "ko_KR": {
                "file_not_exists": "파일이 존재하지 않습니다:",
                "copy_file_success": "파일 복사 성공",
                "move_file_success": "파일 이동 성공",
                "delete_file_success": "파일 삭제 성공",
                "rename_file_success": "파일 이름 변경 성공",
                "create_dir_success": "디렉토리 생성 성공",
                "github_url": "https://www.github.com/McWds123/pythonTool",
                "welcome_message": "더 많은 기능을 추가해 주시기를 환영합니다.",
                "issue_message": "문제가 발생하면 다음 주소에 댓글을 남겨주세요:",
                "set_language_success": "언어 설정 성공",
                "set_language_failure": "언어 설정 실패:",
                "set_window_title_failure": "창 제목 설정 실패:",
                "set_window_size_failure": "창 크기 설정 실패:",
                "set_window_config_failure": "창 구성 설정 실패:",
                "set_window_icon_failure": "창 아이콘 설정 실패:",
                "window_icon_format_error": "창 아이콘 파일 형식 오류:",
                "run_window_failure": "창 실행 실패:",
                "create_image_failure": "이미지 생성 실패:",
                "image_format_error": "이미지 파일 형식 오류:",
                "create_text_failure": "텍스트 생성 실패:",
                "create_button_failure": "버튼 생성 실패:",
                "create_inputbox_failure": "입력 상자 생성 실패:",
                "create_textarea_failure": "텍스트 영역 생성 실패:",
                "create_combobox_failure": "콤보 상자 생성 실패:",
                "display_text_failure": "텍스트 표시 실패:",
                "modify_widget_failure": "위젯 수정 실패:",
            },
            "ru_RU": {
                "file_not_exists": "Файл не существует:",
                "copy_file_success": "Файл успешно скопирован",
                "move_file_success": "Файл успешно перемещен",
                "delete_file_success": "Файл успешно удален",
                "rename_file_success": "Файл успешно переименован",
                "create_dir_success": "Директория успешно создана",
                "github_url": "https://www.github.com/McWds123/pythonTool",
                "welcome_message": "Мы приветствуем вас, чтобы добавить больше функций.",
                "issue_message": "Если вы столкнетесь с какими-либо проблемами, не стесняйтесь оставлять комментарии по адресу:",
                "set_language_success": "Язык успешно установлен",
                "set_language_failure": "Не удалось установить язык:",
                "set_window_title_failure": "Не удалось установить заголовок окна:",
                "set_window_size_failure": "Не удалось установить размер окна:",
                "set_window_config_failure": "Не удалось настроить окно:",
                "set_window_icon_failure": "Не удалось установить значок окна:",
                "window_icon_format_error": "Ошибка формата файла значка окна:",
                "run_window_failure": "Не удалось запустить окно:",
                "create_image_failure": "Не удалось создать изображение:",
                "image_format_error": "Ошибка формата файла изображения:",
                "create_text_failure": "Не удалось создать текст:",
                "create_button_failure": "Не удалось создать кнопку:",
                "create_inputbox_failure": "Не удалось создать поле ввода:",
                "create_textarea_failure": "Не удалось создать текстовую область:",
                "create_combobox_failure": "Не удалось создать выпадающий список:",
                "display_text_failure": "Не удалось отобразить текст:",
                "modify_widget_failure": "Не удалось изменить виджет:",
            }
        }
        
        # 加载自定义语言文件
        self.load_custom_languages()
    
    def load_custom_languages(self):
        """加载自定义语言文件"""
        lang_dir = Path(__file__).parent / "languages"
        if not lang_dir.exists():
            return
        
        for file in lang_dir.glob("*.json"):
            try:
                lang_code = file.stem
                with open(file, 'r', encoding='utf-8') as f:
                    custom_dict = json.load(f)
                    if lang_code not in self.language_dict:
                        self.language_dict[lang_code] = {}
                    self.language_dict[lang_code].update(custom_dict)
                    if lang_code not in self.supported_languages:
                        self.supported_languages.append(lang_code)
            except Exception as e:
                print(f"Failed to load custom language file {file}: {e}")
    
    def set_language(self, lang_code):
        """设置当前语言"""
        if lang_code in self.supported_languages:
            self.current_lang = lang_code
            return True
        else:
            raise LanguageError(f"不支持的语言: {lang_code}")
    
    def get(self, key, default=None):
        """获取翻译文本
        
        Args:
            key: 要翻译的键
            default: 当键不存在时返回的默认值
            
        Returns:
            翻译后的文本
        """
        # 优先使用内置字典
        if self.translation_mode == "dict":
            return self.language_dict.get(self.current_lang, {}).get(key, default or key)
        # 使用API翻译
        else:
            try:
                # 尝试从英语字典获取原文
                source_text = self.language_dict.get("en_US", {}).get(key, key)
                
                # 如果当前语言是英语或无法获取原文，直接返回
                if self.current_lang == "en_US" or source_text == key:
                    return default or key
                
                # 使用谷歌翻译API进行翻译
                dest_lang = self.lang_code_mapping.get(self.current_lang, self.current_lang)
                translation = self.translator.translate(source_text, dest=dest_lang)
                return translation.text
            except Exception as e:
                # 如果API翻译失败，回退到使用字典或默认值
                print(f"Translation API error: {e}")
                return self.language_dict.get(self.current_lang, {}).get(key, default or key)
    
    def get_supported_languages(self):
        """获取支持的语言列表"""
        return self.supported_languages
    
    def get_current_language(self):
        """获取当前语言"""
        return self.current_lang
        
    def set_translation_mode(self, mode):
        """设置翻译模式
        
        Args:
            mode: 翻译模式，可选值："dict"（使用内置字典）或"api"（使用谷歌翻译API）
            
        Returns:
            bool: 设置是否成功
        """
        if mode.lower() in ["dict", "api"]:
            self.translation_mode = mode.lower()
            # 初始化或清除翻译API客户端
            self.translator = Translator() if self.translation_mode == "api" else None
            return True
        return False
        
    def get_translation_mode(self):
        """获取当前翻译模式"""
        return self.translation_mode


if __name__ == "__main__":
    print("====== 使用内置字典模式 ======")
    # 示例：创建 Language 实例（默认使用字典模式）
    lang_dict = Language()
    
    # 示例：获取当前支持的语言列表
    print("支持的语言列表:", lang_dict.get_supported_languages())
    
    # 示例：获取当前语言
    print("当前语言:", lang_dict.get_current_language())
    
    # 示例：获取当前翻译模式
    print("当前翻译模式:", lang_dict.get_translation_mode())

    
    # 示例：获取翻译文本
    print("文件不存在提示:", lang_dict.get("file_not_exists"))
    
    # 示例：设置语言
    try:
        lang_dict.set_language("en_US")
        print("语言设置成功，当前语言:", lang_dict.get_current_language())
        print("英文文件不存在提示:", lang_dict.get("file_not_exists"))
    except LanguageError as e:
        print(e)
    
    # 示例：获取不存在的键
    print("不存在的键:", lang_dict.get("non_existent_key", "默认值"))
    
    
    print("\n====== 使用谷歌翻译API模式 ======")
    # 示例：使用API模式创建Language实例
    try:
        lang_api = Language(translation_mode="api")
        print("API模式初始化成功")
        print("当前翻译模式:", lang_api.get_translation_mode())
        
        # 设置为中文
        lang_api.set_language("zh_CN")
        print("使用API翻译 'file_not_exists':", lang_api.get("file_not_exists"))
        
        # 设置为日语
        lang_api.set_language("ja_JP")
        print("使用API翻译 'file_not_exists':", lang_api.get("file_not_exists"))
        
        # 示例：运行时切换翻译模式
        lang_api.set_translation_mode("dict")
        print("切换到字典模式:", lang_api.get_translation_mode())
        print("使用字典翻译 'file_not_exists':", lang_api.get("file_not_exists"))
        
    except Exception as e:
        print(f"API模式初始化或使用失败: {e}")
        print("可能需要安装googletrans库: pip install googletrans==4.0.0-rc1")
