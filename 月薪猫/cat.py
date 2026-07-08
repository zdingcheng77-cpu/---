import pygame
import os

# 初始化
pygame.init()

# 窗口大小
screen = pygame.display.set_mode((1200, 1200))
pygame.display.set_caption("月薪猫 + 背景音乐")
clock = pygame.time.Clock()

# 猫咪尺寸
CAT_SIZE = (800, 800)

# 加载并设置背景音乐
pygame.mixer.music.load("bgm.mp3")
pygame.mixer.music.set_volume(0.5)  # 音量 0.0 ~ 1.0
pygame.mixer.music.play(-1)         # -1 无限循环

# 加载动画帧
frames = []
frame_dir = "cat_frames"
for filename in sorted(os.listdir(frame_dir)):
    if filename.endswith(".png"):
        img = pygame.image.load(os.path.join(frame_dir, filename)).convert_alpha()
        img = pygame.transform.scale(img, CAT_SIZE)
        frames.append(img)

# 动画参数
frame_counter = 0
frame_speed = 0.5

# 主循环
running = True
while running:
    for event in pygame.event.get():
        # 关闭窗口
        if event.type == pygame.QUIT:
            running = False
        # 空格键 切换音乐暂停/播放
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                if pygame.mixer.music.get_busy():
                    pygame.mixer.music.pause()
                else:
                    pygame.mixer.music.unpause()

    # 清屏
    screen.fill((255, 255, 255))

    # 动画帧更新
    frame_counter += frame_speed
    if frame_counter >= len(frames):
        frame_counter = 0
    current_frame = int(frame_counter)

    # 绘制猫咪（居中）
    cat = frames[current_frame]
    x = screen.get_width() // 2 - cat.get_width() // 2
    y = screen.get_height() // 2 - cat.get_height() // 2
    screen.blit(cat, (x, y))

    pygame.display.flip()
    clock.tick(30)

# 退出收尾
pygame.mixer.music.stop()
pygame.quit()