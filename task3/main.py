import whisper
import os

def video_to_text(video_path):
    """
    从视频文件中提取音频并识别文字
    :param video_path: 视频文件路径
    """
    # 检查文件是否存在
    if not os.path.exists(video_path):
        print("错误：未找到视频文件，请确认路径！")
        return

    # 加载轻量模型（Mac CPU友好）
    model = whisper.load_model("base")
    print("正在从视频中提取音频并识别，请稍候...")

    # Whisper 自动处理视频文件，提取音频流识别
    result = model.transcribe(video_path, language="Chinese")

    # 输出识别结果
    print("\n" + "="*30)
    print("✅ 语音识别完成！")
    print("识别文本：\n", result["text"])
    print("="*30)
    return result["text"]

if __name__ == "__main__":
    # 视频文件路径（适配你的task2目录）
    VIDEO_FILE = "../task2/3月26日 (2).mp3"
    video_to_text(VIDEO_FILE)