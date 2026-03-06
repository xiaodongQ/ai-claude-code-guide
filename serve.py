#!/usr/bin/env python3
from http.server import HTTPServer, BaseHTTPRequestHandler, SimpleHTTPRequestHandler
import os
import mimetypes

class MarkdownHandler(SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path.endswith('.md'):
            filepath = self.path.lstrip('/')
            if os.path.exists(filepath) and os.path.isfile(filepath):
                with open(filepath, 'r', encoding='utf-8') as f:
                    content = f.read()

                self.send_response(200)
                self.send_header('Content-Type', 'text/html; charset=utf-8')
                self.send_header('Content-Length', str(len(content.encode('utf-8'))))
                self.end_headers()

                # 返回带样式的 HTML 页面
                html = f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{filepath}</title>
    <style>
        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            line-height: 1.6;
            max-width: 900px;
            margin: 0 auto;
            padding: 20px;
            background: #fafafa;
        }}
        pre {{
            background: #1f2937;
            color: #e5e7eb;
            padding: 15px;
            border-radius: 6px;
            overflow-x: auto;
        }}
        code {{
            font-family: 'Monaco', 'Menlo', monospace;
        }}
        :not(pre) > code {{
            background: #f3f4f6;
            color: #dc2626;
            padding: 2px 6px;
            border-radius: 4px;
        }}
        table {{
            border-collapse: collapse;
            width: 100%;
            margin: 15px 0;
        }}
        th, td {{
            border: 1px solid #e5e7eb;
            padding: 10px;
            text-align: left;
        }}
        th {{
            background: #f3f4f6;
        }}
        h1, h2, h3, h4 {{
            color: #1f2937;
            margin-top: 1.5em;
            margin-bottom: 0.5em;
        }}
        a {{
            color: #d97706;
        }}
        blockquote {{
            border-left: 4px solid #d97706;
            padding-left: 15px;
            color: #6b7280;
        }}
        .nav {{
            background: #1f2937;
            padding: 15px;
            border-radius: 8px;
            margin-bottom: 20px;
        }}
        .nav a {{
            color: #e5e7eb;
            margin-right: 15px;
            text-decoration: none;
        }}
        .nav a:hover {{
            text-decoration: underline;
        }}
    </style>
</head>
<body>
    <div class="nav">
        <a href="index.html">🏠 首页</a>
        <a href="view.html">📄 文件选择</a>
    </div>
    <pre><code>{content.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')}</code></pre>
</body>
</html>'''
                self.wfile.write(html.encode('utf-8'))
            else:
                self.send_response(404)
                self.send_header('Content-Type', 'text/plain; charset=utf-8')
                self.end_headers()
                self.wfile.write(b'File not found')
        else:
            # 其他文件使用默认处理
            SimpleHTTPRequestHandler.do_GET(self)

if __name__ == '__main__':
    server = HTTPServer(('0.0.0.0', 8000), MarkdownHandler)
    print('Serving at http://localhost:8000')
    server.serve_forever()
