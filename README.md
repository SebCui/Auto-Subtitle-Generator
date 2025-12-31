# Auto-Subtitle-Generator (基于 Whisper 的自动字幕生成器)

## 简介
这是一个基于 OpenAI Whisper 模型的 Python 工具。它可以自动识别音频文件，并**同时生成中文和英文**的 SRT 字幕文件。

This is a Python tool based on the OpenAI Whisper model. It can automatically recognize audio files and simultaneously generate SRT subtitle files in both Chinese and English.

## 功能特点
- 自动识别音频中的中文，生成中文字幕。
- 自动将内容翻译成英文，生成英文字幕。
- 自动处理时间轴，输出标准的 `.srt` 格式。

- Automatically recognize Chinese in audio and generate Chinese subtitles.
- Automatically translate the content into English and generate English subtitles.
- Automatically process the timeline and output standard .srt format.

## 依赖环境
需要安装 FFmpeg 和 Whisper 库。
FFmpeg and the Whisper library must be installed.

```bash
pip install -r requirements.txt
```

<img width="1134" height="196" alt="a326ede6-ad75-4666-9833-7720533b13e7" src="https://github.com/user-attachments/assets/9959a85b-16e6-4a5f-82ac-67955af253ee" />
