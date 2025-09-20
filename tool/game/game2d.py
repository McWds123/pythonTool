import pygame
import sys
from ..language.language import Language

class Game:
    def __init__(self):
        self.pygame = pygame
        self.init_result = pygame.init()
        self.width = 800
        self.height = 600
        self.screen = pygame.display.set_mode((self.width, self.height))
        self.clock = pygame.time.Clock()  # 用于控制帧率
        self.font = pygame.font.SysFont('Arial', 24)  # 默认字体
        
        # 初始化语言支持
        self.lang = Language()
        
    def set_language(self, lang_code):
        """设置模块语言"""
        self.lang.set_language(lang_code)
        # 根据语言选择合适的字体
        if lang_code in ['zh_CN', 'ja_JP', 'ko_KR']:
            # 尝试使用支持亚洲语言的字体
            try:
                self.font = pygame.font.SysFont(['SimHei', 'WenQuanYi Micro Hei', 'Heiti TC', 'Arial Unicode MS'], 24)
            except:
                self.font = pygame.font.SysFont('Arial', 24)  # 回退到默认字体
        return True

    def windowSize(self, x, y):
        self.width = x
        self.height = y
        self.screen = pygame.display.set_mode((self.width, self.height))

    def windowTitle(self, text="my2DGame"):
        self.pygame.display.set_caption(text)

    def windowLoopGet(self):
        return self.pygame.event.get()

    def exit(self):
        self.pygame.quit()
        sys.exit()

    def set_fps(self, fps):
        """设置游戏帧率"""
        self.clock.tick(fps)

    def draw_rect(self, color, rect, width=0):
        """绘制矩形"""
        self.pygame.draw.rect(self.screen, color, rect, width)

    def draw_circle(self, color, center, radius, width=0):
        """绘制圆形"""
        self.pygame.draw.circle(self.screen, color, center, radius, width)

    def draw_line(self, color, start_pos, end_pos, width=1):
        """绘制直线"""
        self.pygame.draw.line(self.screen, color, start_pos, end_pos, width)

    def draw_text(self, text, color, pos):
        """绘制文本"""
        text_surface = self.font.render(text, True, color)
        self.screen.blit(text_surface, pos)

    def load_image(self, path):
        """加载图像"""
        return self.pygame.image.load(path).convert_alpha()

    def blit_image(self, image, pos):
        """绘制图像"""
        self.screen.blit(image, pos)

    def fill_screen(self, color):
        """填充屏幕颜色"""
        self.screen.fill(color)

    def update_display(self):
        """更新屏幕显示"""
        self.pygame.display.flip()

    def set_icon(self, icon_path):
        """设置窗口图标"""
        icon = self.load_image(icon_path)
        self.pygame.display.set_icon(icon)

    def play_sound(self, sound_path):
        """播放音效"""
        sound = self.pygame.mixer.Sound(sound_path)
        sound.play()

    def set_music(self, music_path):
        """设置背景音乐"""
        self.pygame.mixer.music.load(music_path)
        self.pygame.mixer.music.play(-1)  # -1 表示循环播放

    def stop_music(self):
        """停止背景音乐"""
        self.pygame.mixer.music.stop()

    def get_key_pressed(self):
        """获取当前按下的所有按键"""
        return self.pygame.key.get_pressed()

    def get_mouse_pos(self):
        """获取鼠标位置"""
        return self.pygame.mouse.get_pos()

    def get_mouse_pressed(self):
        """获取鼠标按键状态"""
        return self.pygame.mouse.get_pressed()


if __name__ == "__main__":
    game = Game()
    # 添加多语言支持的文本
    game.lang.language_dict['zh_CN']['hello_pygame'] = "你好，Pygame!"
    game.lang.language_dict['en_US']['hello_pygame'] = "Hello Pygame!"
    game.lang.language_dict['ja_JP']['hello_pygame'] = "こんにちは、Pygame!"
    game.lang.language_dict['ko_KR']['hello_pygame'] = "안녕하세요, Pygame!"
    game.lang.language_dict['ru_RU']['hello_pygame'] = "Привет, Pygame!"
    
    game.windowTitle("多语言游戏示例")
    game.windowSize(x=900, y=900)
    
    # 设置为中文
    game.set_language("zh_CN")

    running = True
    while running:
        game.set_fps(60)
        for event in game.windowLoopGet():
            if event.type == pygame.QUIT:
                running = False
                game.exit()
            # 按键盘1-5切换语言
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1:
                    game.set_language("zh_CN")
                elif event.key == pygame.K_2:
                    game.set_language("en_US")
                elif event.key == pygame.K_3:
                    game.set_language("ja_JP")
                elif event.key == pygame.K_4:
                    game.set_language("ko_KR")
                elif event.key == pygame.K_5:
                    game.set_language("ru_RU")

        game.fill_screen((255, 255, 255))
        game.draw_rect((255, 0, 0), (100, 100, 200, 100))
        game.draw_circle((0, 255, 0), (450, 450), 50)
        game.draw_text(game.lang.get("hello_pygame"), (0, 0, 0), (100, 250))
        game.draw_text("按1-5切换语言", (0, 0, 0), (100, 300))
        game.update_display()