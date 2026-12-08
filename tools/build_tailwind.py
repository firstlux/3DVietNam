#!/usr/bin/env python3
"""Biên dịch Tailwind CSS v3 chỉ cho các class có trong index.html và nhúng vào khối <style id="tailwind-css">.

Cần Node.js. Cách dùng:  python3 tools/build_tailwind.py
Chạy lại mỗi khi thêm/đổi class Tailwind trong index.html.
"""
import os, re, subprocess, sys, tempfile

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
HTML = os.path.abspath(os.path.join(ROOT, 'index.html'))

with tempfile.TemporaryDirectory() as d:
    open(os.path.join(d, 'in.css'), 'w').write('@tailwind base;\n@tailwind components;\n@tailwind utilities;\n')
    # Bỏ khối CSS cũ khỏi nội dung quét để không quét chính nó
    html = open(HTML, encoding='utf-8').read()
    block = re.compile(r'(    <style id="tailwind-css">\n).*?(\n    </style>)', re.S)
    if not block.search(html):
        sys.exit('Không tìm thấy <style id="tailwind-css"> trong index.html')
    scan = os.path.join(d, 'scan.html')
    open(scan, 'w', encoding='utf-8').write(block.sub(r'\1\2', html))
    open(os.path.join(d, 'tailwind.config.js'), 'w').write('module.exports={content:[%r]}\n' % scan)
    out = os.path.join(d, 'out.css')
    subprocess.run(['npx', '--yes', 'tailwindcss@3', '-c', os.path.join(d, 'tailwind.config.js'),
                    '-i', os.path.join(d, 'in.css'), '-o', out, '--minify'], check=True)
    css = open(out, encoding='utf-8').read().strip()
    open(HTML, 'w', encoding='utf-8').write(block.sub(lambda m: m.group(1) + css + m.group(2), html))
    print(f'Đã nhúng Tailwind CSS: {len(css) // 1024} KB')
