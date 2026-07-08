from PIL import Image
import os

def split_gif(gif_path, output_dir="cat_frames"):
    os.makedirs(output_dir, exist_ok=True)
    gif = Image.open(gif_path)
    frame_count = 0
    try:
        while True:
            frame = gif.copy()
            frame.save(f"{output_dir}/frame_{frame_count:03d}.png")
            frame_count += 1
            gif.seek(gif.tell() + 1)
    except EOFError:
        pass
    print(f"✅ 拆分完成，共 {frame_count} 帧")

# 运行拆分
split_gif("cat.gif")