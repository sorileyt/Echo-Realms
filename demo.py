import gradio as gr
from pathlib import Path


DATA_DIR = Path("data")         

def list_people():
    if not DATA_DIR.exists():
        return []
    return sorted([p.name for p in DATA_DIR.iterdir() if p.is_dir()])

def list_videos(person:str):
    if not person:
        return []
    person_dir = DATA_DIR / person
    videos = sorted(person_dir.glob("*.mp4"))[:4]   # 只取前4个
    return [v.name for v in videos]

def video_path(person:str, video:str)->Path:
    return DATA_DIR / person / video

with gr.Blocks(title="人物-视频浏览器") as demo:
    gr.Markdown("## 📁 人物 - 视频浏览器")
    with gr.Row():
        with gr.Column(scale=1):
            people = list_people()
            person_dd = gr.Dropdown(choices=people, label="选择人物", interactive=True)
            video_dd = gr.Dropdown(choices=[], label="选择视频", interactive=True)
        with gr.Column(scale=3):
            player = gr.Video(label="播放窗口")

    def update_videos(person):
        return gr.Dropdown(choices=list_videos(person), value=None)

    person_dd.change(fn=update_videos, inputs=person_dd, outputs=video_dd)

    def play(person, video):
        if not person or not video:
            return None
        return str(video_path(person, video))

    video_dd.change(fn=play, inputs=[person_dd, video_dd], outputs=player)

if __name__ == "__main__":
    demo.launch(share=True)