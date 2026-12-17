import subprocess
import sys
import shutil
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DOCS_DIR = BASE_DIR / 'docs'
PREFIX = '/Gogol-Unfinished'

# Сохранение служебных файлов перед экспортом
service_files = {}

for file in DOCS_DIR.glob('google*.html'):
    service_files[file.name] = file.read_bytes()

sitemap = DOCS_DIR / 'sitemap.xml'

if sitemap.exists():
    service_files[sitemap.name] = sitemap.read_bytes()

# Экспорт страниц Django
subprocess.run(
    [
        sys.executable,
        'manage.py',
        'distill-local',
        'docs',
        '--collectstatic',
        '--force',
    ],
    cwd=BASE_DIR,
    check=True,
)

# Копирование обложек
shutil.copytree(
    BASE_DIR / 'media',
    DOCS_DIR / 'media',
    dirs_exist_ok=True,
)

# Исправление путей для GitHub Pages
pages = [DOCS_DIR / 'index.html']
pages.extend(DOCS_DIR.glob('stories/*/index.html'))

for file in pages:
    content = file.read_text(encoding='utf-8')

    for path in ('/static/', '/media/', '/stories/'):
        content = content.replace(
            f'"{path}',
            f'"{PREFIX}{path}',
        )

    content = content.replace(
        'href="/"',
        f'href="{PREFIX}/"',
    )

    file.write_text(content, encoding='utf-8')

# Отключение Jekyll
(DOCS_DIR / '.nojekyll').touch()

# Восстановление служебных файлов
for filename, content in service_files.items():
    (DOCS_DIR / filename).write_bytes(content)

print('Website export completed successfully!')