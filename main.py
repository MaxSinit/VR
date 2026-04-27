from flask import Flask, send_from_directory, render_template_string
import os

app = Flask(__name__)

# ВАЖНО: Укажите путь к вашей папке
VIDEO_FOLDER = r"D:\VR_Videos"


@app.route('/')
def index():
    files = []

    # Поддерживаемые форматы
    video_formats = ('.mp4', '.mkv', '.avi', '.mov', '.webm', '.m4v')
    image_formats = ('.jpg', '.jpeg', '.png', '.gif', '.bmp', '.webp')

    for filename in os.listdir(VIDEO_FOLDER):
        file_path = os.path.join(VIDEO_FOLDER, filename)

        # Пропускаем папки и служебные файлы
        if os.path.isdir(file_path) or filename.startswith('.') or filename == 'server.py':
            continue

        file_lower = filename.lower()

        # Определяем тип файла
        if file_lower.endswith(video_formats):
            file_type = 'video'
            icon = '🎬'
        elif file_lower.endswith(image_formats):
            file_type = 'image'
            icon = '🖼️'
        else:
            continue  # Пропускаем неподдерживаемые файлы

        # Получаем размер файла
        try:
            size_mb = os.path.getsize(file_path) / (1024 * 1024)
            size_str = f'{size_mb:.1f} MB' if size_mb < 1024 else f'{size_mb / 1024:.1f} GB'
        except:
            size_str = 'Unknown'

        files.append({
            'name': filename,
            'size': size_str,
            'type': file_type,
            'icon': icon
        })

    # Сортируем: сначала видео, потом фото, по алфавиту
    files.sort(key=lambda x: (x['type'] != 'video', x['name'].lower()))

    html = '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>VR Media Library</title>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <style>
            * { margin: 0; padding: 0; box-sizing: border-box; }
            body { 
                font-family: 'Segoe UI', Arial, sans-serif; 
                padding: 20px; 
                background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
                color: white; 
                min-height: 100vh;
            }
            .container {
                max-width: 1200px;
                margin: 0 auto;
            }
            h1 { 
                color: #00d9ff; 
                text-shadow: 2px 2px 4px rgba(0,0,0,0.5);
                margin-bottom: 20px;
                font-size: 2.5em;
            }
            .stats {
                background: rgba(233, 69, 96, 0.3);
                padding: 15px 20px;
                border-radius: 8px;
                margin: 15px 0;
                display: flex;
                justify-content: space-around;
                flex-wrap: wrap;
                gap: 15px;
            }
            .stat-item {
                display: flex;
                align-items: center;
                gap: 8px;
            }
            .media-grid {
                display: grid;
                grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
                gap: 15px;
                margin-top: 20px;
            }
            .media-item { 
                background: rgba(15, 52, 96, 0.6);
                padding: 15px; 
                border-radius: 8px;
                transition: all 0.3s;
                border-left: 4px solid transparent;
                cursor: pointer;
                text-decoration: none;
                color: white;
                display: flex;
                flex-direction: column;
                gap: 10px;
            }
            .media-item:hover { 
                background: rgba(15, 52, 96, 0.9);
                transform: translateY(-5px);
                box-shadow: 0 10px 20px rgba(0,0,0,0.3);
            }
            .media-item.video {
                border-left-color: #00d9ff;
            }
            .media-item.image {
                border-left-color: #e94560;
            }
            .media-header {
                display: flex;
                align-items: center;
                gap: 10px;
                font-size: 1.5em;
            }
            .media-name {
                font-size: 0.95em;
                word-break: break-word;
                flex: 1;
            }
            .media-footer {
                display: flex;
                justify-content: space-between;
                align-items: center;
                font-size: 0.85em;
                color: #aaa;
                margin-top: auto;
            }
            .type-badge {
                background: rgba(0, 217, 255, 0.3);
                padding: 4px 10px;
                border-radius: 12px;
                font-size: 0.8em;
            }
            .image .type-badge {
                background: rgba(233, 69, 96, 0.3);
            }
            .empty-state {
                text-align: center;
                padding: 60px 20px;
                color: #aaa;
            }
            .empty-state h2 {
                color: #555;
                margin-bottom: 15px;
            }
            @media (max-width: 768px) {
                .media-grid {
                    grid-template-columns: 1fr;
                }
                h1 {
                    font-size: 1.8em;
                }
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🎬 VR Media Library</h1>

            <div class="stats">
                <div class="stat-item">
                    <span>🎥 Videos:</span>
                    <strong>{{ videos_count }}</strong>
                </div>
                <div class="stat-item">
                    <span>🖼️ Images:</span>
                    <strong>{{ images_count }}</strong>
                </div>
                <div class="stat-item">
                    <span>📦 Total:</span>
                    <strong>{{ files|length }}</strong>
                </div>
            </div>

            {% if files %}
                <div class="media-grid">
                    {% for file in files %}
                    <a href="/file/{{ file.name }}" class="media-item {{ file.type }}">
                        <div class="media-header">
                            <span>{{ file.icon }}</span>
                            <div class="media-name">{{ file.name }}</div>
                        </div>
                        <div class="media-footer">
                            <span class="type-badge">{{ file.type|upper }}</span>
                            <span>{{ file.size }}</span>
                        </div>
                    </a>
                    {% endfor %}
                </div>
            {% else %}
                <div class="empty-state">
                    <h2>📭 No files found</h2>
                    <p>Add .mp4 videos or .jpg/.png images to:</p>
                    <p><strong>C:\VR_Videos\</strong></p>
                </div>
            {% endif %}
        </div>
    </body>
    </html>
    '''

    videos_count = sum(1 for f in files if f['type'] == 'video')
    images_count = sum(1 for f in files if f['type'] == 'image')

    return render_template_string(
        html,
        files=files,
        videos_count=videos_count,
        images_count=images_count
    )


@app.route('/file/<filename>')
def serve_file(filename):
    """Отдача файлов (видео и фото)"""
    return send_from_directory(VIDEO_FOLDER, filename)


# Для обратной совместимости
@app.route('/video/<filename>')
def video(filename):
    return send_from_directory(VIDEO_FOLDER, filename)


if __name__ == '__main__':
    print("\n" + "=" * 60)
    print("🚀 VR Media Server запущен!")
    print("=" * 60)
    print(f"📁 Папка: {VIDEO_FOLDER}")
    print("\n🎬 Поддерживаемые видео: MP4, MKV, AVI, MOV, WEBM")
    print("🖼️  Поддерживаемые фото: JPG, PNG, GIF, BMP, WEBP")
    print("\n🌐 Откройте в DeoVR на Quest:")

    import socket

    hostname = socket.gethostname()
    ip = socket.gethostbyname(hostname)
    print(f"\n   ➡️  http://{ip}:5000\n")
    print("💡 Кидайте файлы в папку → обновите страницу в DeoVR")
    print("=" * 60 + "\n")

    app.run(host='0.0.0.0', port=5000, debug=True)