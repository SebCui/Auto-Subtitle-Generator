import sys
import os
import whisper
from datetime import timedelta

def format_timestamp(seconds: float):
    """将秒数转换为 SRT 时间戳格式 (00:00:00,000)"""
    td = timedelta(seconds=seconds)
    total_seconds = int(td.total_seconds())
    hours = total_seconds // 3600
    minutes = (total_seconds % 3600) // 60
    secs = total_seconds % 60
    millis = int(td.microseconds / 1000)
    return f"{hours:02}:{minutes:02}:{secs:02},{millis:03}"

def write_srt(segments, output_file):
    """将识别结果写入 SRT 文件"""
    with open(output_file, 'w', encoding='utf-8') as f:
        for i, segment in enumerate(segments, start=1):
            start = format_timestamp(segment['start'])
            end = format_timestamp(segment['end'])
            text = segment['text'].strip()
            f.write(f"{i}\n{start} --> {end}\n{text}\n\n")

def main():
    if len(sys.argv) < 2:
        print("使用方法: python transcribe.py <音频文件路径>")
        return

    input_path = sys.argv[1]
    if not os.path.exists(input_path):
        print(f"错误: 找不到文件 {input_path}")
        return

    # 获取文件目录和基本文件名
    file_dir = os.path.dirname(input_path)
    file_name = os.path.splitext(os.path.basename(input_path))[0]
    
    # 定义输出路径
    zh_srt_path = os.path.join(file_dir, f"{file_name}_中文.srt")
    en_srt_path = os.path.join(file_dir, f"{file_name}_English.srt")

    print("--- 正在加载 Whisper 模型 (可能会耗费一点时间) ---")
    # model 选型: 'base', 'small', 'medium', 'large' 
    # 'small' 速度和精度平衡较好
    model = whisper.load_model("small")

    # 1. 生成中文转录
    print(f"正在生成中文 SRT: {zh_srt_path}...")
    result_zh = model.transcribe(input_path, language="zh", fp16=False)
    write_srt(result_zh['segments'], zh_srt_path)

    # 2. 生成英文翻译转录
    print(f"正在生成英文 SRT: {en_srt_path}...")
    # task="translate" 会自动将音频翻译为英文
    result_en = model.transcribe(input_path, task="translate", fp16=False)
    write_srt(result_en['segments'], en_srt_path)

    print("-" * 30)
    print("处理完成！")
    print(f"1. 中文版: {zh_srt_path}")
    print(f"2. 英文版: {en_srt_path}")

if __name__ == "__main__":
    main()