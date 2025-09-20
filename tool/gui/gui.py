
import tkinter as tk
import os
from tkinter import ttk
from colorama import Fore, Back, Style, init
from PIL import Image, ImageTk
from ..language.language import Language

# 初始化，Windows 系统需要这一步
init(autoreset=True)  # autoreset=True 自动重置样式，无需手动添加重置代码
class GuiError(Exception):
    pass
class Gui:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("gui")
        
        # 初始化语言支持
        self.lang = Language()
        
        # 根据语言设置窗口大小
        if self.lang.get_current_language() == "zh_CN":
            self.root.geometry("800x600")
        else:
            self.root.geometry("600x400")
    
    def set_language(self, lang_code):
        """设置模块语言"""
        self.lang.set_language(lang_code)
        # 根据语言设置窗口大小
        if lang_code == "zh_CN":
            self.root.geometry("800x600")
        else:
            self.root.geometry("600x400")
        return True
    def title(self,title):
        try:
            self.root.title(title)
        except Exception as e:
            raise GuiError(f"{self.lang.get('set_window_title_failure')}'{e}'")
    def windowSize(self,width,height):
        try:
            self.root.geometry(f"{width}x{height}")
        except Exception as e:
            raise GuiError(f"{self.lang.get('set_window_size_failure')}'{e}'")
    def windowDonNotSize(self,width = True,height=True):
        try:
            self.root.resizable(width=width, height=height)
        except Exception as e:
            raise GuiError(f"{self.lang.get('set_window_size_failure')}'{e}'")
    def windowConfig(self,background=None,color=None,font=None):
        try:
            # 简化配置，只设置Tk根窗口肯定支持的background参数
            if background is not None:
                self.root.configure(background=background)
        except Exception as e:
            raise GuiError(f"{self.lang.get('set_window_config_failure')}'{e}'")
    def windowIcon(self,iconPath):
        try:
            if os.path.splitext(iconPath)[-1].endswith(".ico"):
                self.root.iconbitmap(iconPath)
            else:
                raise GuiError(f"{self.lang.get('window_icon_format_error')}'{iconPath}'")    
        except Exception as e:
            raise GuiError(f"{self.lang.get('set_window_icon_failure')}'{e}'")
    def windowRun(self):
        try:
            self.root.mainloop()
        except Exception as e:
            raise GuiError(f"{self.lang.get('run_window_failure')}'{e}'")
    def image(self,varName,imagePath,width=999,height=999):
        try:
            if os.path.splitext(imagePath)[-1].endswith((".png",".jpg",".jpeg")):
                self.image = ImageTk.PhotoImage(Image.open(imagePath).resize((width,height)))
                varName.config(image=self.image)
            else:
                raise GuiError(f"{self.lang.get('image_format_error')}'{imagePath}'")
            return self.image
        except Exception as e:
            raise GuiError(f"{self.lang.get('create_image_failure')}'{e}'")
    def text(self,content_text,wight=999,height=999,color="black",font=("SimHei",12),background="white"):
        try:
            # 使用不同的变量名存储Label对象，避免覆盖text方法
            self.text_label = tk.Label(self.root,text=content_text,width=wight,height=height,fg=color,font=font,bg=background)
            # 如果需要，可以返回创建的标签对象
            return self.text_label
        except Exception as e:
            raise GuiError(f"{self.lang.get('create_text_failure')}'{e}'")
    def btn(self,content_text,width=5,height=3,fg="black",bg="white",font=("SimHei",12),command=None):
        try:
            self.btn = tk.Button(self.root,text=content_text,command=command,width=width,height=height,fg=fg,bg=bg,font=font)
            return self.btn
        except Exception as e:
            raise GuiError(f"{self.lang.get('create_button_failure')}'{e}'")
    def inputBox(self,width=10,height=2,fg="black",bg="white",font=("SimHei",12)):
        try:
            self.inputBox = tk.Entry(self.root,width=width,height=height,fg=fg,bg=bg,font=font)
            return self.inputBox
        except Exception as e:
            raise GuiError(f"{self.lang.get('create_inputbox_failure')}'{e}'")
    def inputText(self,width=10,height=2,fg="black",bg="white",font=("SimHei",12),wrap=tk.WORD,relief=tk.SOLID,borderwidth=2):
        try:
            self.inputText = tk.Text(self.root,width=width,height=height,fg=fg,bg=bg,font=font,wrap=wrap,relief=relief,borderwidth=2)
            return self.inputText

        except Exception as e:
            raise GuiError(f"{self.lang.get('create_textarea_failure')}'{e}'")
    def comboBox(self,width=10,height=2,font=("SimHei",12),values=[]):
        try:
            self.comboBox = ttk.Combobox(self.root,width=width,height=height,font=font,values=values)
            return self.comboBox
        except Exception as e:
            raise GuiError(f"{self.lang.get('create_combobox_failure')}'{e}'")
    def dispaly(self,var_name,pady=10,padx=10):
        try:
            var_name.pack(pady=pady,padx=padx)
        except Exception as e:
            raise GuiError(f"{self.lang.get('display_text_failure')}'{e}'")
    def grid(self,var_name,x=0,y=0):
        try:
            var_name.place(x=x,y=y)
        except Exception as e:
            raise GuiError(f"{self.lang.get('display_text_failure')}'{e}'")
    def config(self, var_name, **kwargs):
        try:
            var_name.config(**kwargs)
        except Exception as e:
            raise GuiError(f"{self.lang.get('modify_widget_failure')}'{e}'")
if __name__ == "__main__":
    gui = Gui()
    gui.title("gui")

    gui.windowSize(800,600)
    gui.windowDonNotSize()

    a = gui.text(content_text="HelloWorld",wight=16,height=20)
    gui.dispaly(var_name=a,pady=10,padx=10)

    b = gui.text(content_text="HelloWorld2",wight=16,height=20)
    gui.grid(var_name=b,x=450,y=450)

    btn = gui.btn(content_text="按钮",width=10,height=5,command=lambda:print("按钮被点击了"))
    gui.dispaly(var_name=btn,pady=10,padx=10)

    comboBox = gui.comboBox(values=["1","2","3"])
    comboBox['state'] = 'readonly'
    gui.dispaly(var_name=comboBox,pady=10,padx=10)

    gui.windowRun()