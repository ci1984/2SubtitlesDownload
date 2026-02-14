# 视频字幕生成器

本地桌面应用，使用 AI 从视频文件生成字幕。

## 功能

- 上传本地视频文件（MP4、MKV、AVI、MOV）
- 使用 Whisper AI 生成高质量字幕
- 支持多种语言（中文、英文、日文、韩文等）
- 导出 SRT、VTT、TXT 格式
- 完全本地运行，无需云服务

## 安装

### 1. 安装 Python 依赖

创建 requirements.txt 文件，内容如下：
```
openai-whisper
ffmpeg-python
```

然后安装：
```bash
pip install -r requirements.txt
```

### 2. 安装 FFmpeg

**Windows:**
- 下载 FFmpeg: https://ffmpeg.org/download.html
- 解压并添加到系统 PATH

**macOS:**
```bash
brew install ffmpeg
```

**Linux:**
```bash
sudo apt install ffmpeg
```

## 使用

运行应用：

```bash
python main.py
```

### 操作步骤：

1. **选择视频**：
   - 点击"浏览..."按钮选择本地视频文件

2. **配置设置**：
   - 选择模型大小（tiny/base/small/medium/large）
     - tiny: 最快，准确度较低
     - base: 推荐，速度和准确度平衡
     - small/medium/large: 更准确，但更慢
   - 选择语言（auto 为自动检测）
   - 选择输出格式（SRT/VTT/TXT）

3. **生成字幕**：
   - 点击"生成字幕"按钮
   - 等待处理完成（可能需要几分钟）

4. **导出字幕**：
   - 预览生成的字幕
   - 点击"导出字幕"保存文件

## 注意事项

- 首次运行会自动下载 Whisper 模型（约 150MB）
- 处理长视频可能需要较长时间
- 建议使用 base 或 small 模型以获得最佳性能

## 系统要求

- Python 3.8+
- 4GB+ RAM（推荐 8GB）
- 2GB+ 磁盘空间（用于模型和临时文件）
