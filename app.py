"""
Python 学习工作台 - v0.1
FastAPI 后端服务，提供学习路线数据和静态文件服务。
启动方式: python app.py
访问地址: http://localhost:8000
"""
from pathlib import Path
import json

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

app = FastAPI(title="Python学习工作台", version="0.4.0")

# ---------- 静态文件 ----------
app.mount("/static", StaticFiles(directory="static"), name="static")


# ---------- API 路由 ----------
@app.get("/api/roadmap")
def get_roadmap():
    """返回完整的学习路线数据"""
    data = Path("data/roadmap.json").read_text(encoding="utf-8")
    return json.loads(data)


# ---------- 进度持久化 ----------
PROGRESS_FILE = Path("data/progress.json")


@app.get("/api/progress")
def get_progress():
    """读取已保存的学习进度，文件不存在时返回空字典"""
    if not PROGRESS_FILE.exists():
        return {}
    return json.loads(PROGRESS_FILE.read_text(encoding="utf-8"))


@app.post("/api/progress")
def save_progress(data: dict):
    """保存学习进度：{ "kp-1-1-1": true, "kp-1-1-2": false, ... }"""
    PROGRESS_FILE.write_text(
        json.dumps(data, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    return {"ok": True}


# ---------- 笔记持久化 ----------
NOTES_FILE = Path("data/notes.json")
ROADMAP_FILE = Path("data/roadmap.json")


@app.get("/api/notes")
def get_notes():
    """读取全部笔记，文件不存在时返回空字典"""
    if not NOTES_FILE.exists():
        return {}
    return json.loads(NOTES_FILE.read_text(encoding="utf-8"))


@app.post("/api/notes")
def save_notes(data: dict):
    """保存全部笔记：{ "kp-1-1-1": "## 笔记内容...", ... }"""
    NOTES_FILE.write_text(
        json.dumps(data, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    return {"ok": True}


@app.get("/api/export/notes")
def export_notes():
    """
    将所有笔记按「阶段 → 模块 → 知识点」结构拼接为单个 Markdown 文件。
    通过 Content-Disposition 触发浏览器下载。
    """
    from fastapi.responses import Response

    roadmap = json.loads(ROADMAP_FILE.read_text(encoding="utf-8"))
    notes = {}
    if NOTES_FILE.exists():
        notes = json.loads(NOTES_FILE.read_text(encoding="utf-8"))

    lines = [
        "# 🐍 Python 学习笔记",
        "",
        f"> 导出时间：{__import__('datetime').datetime.now():%Y-%m-%d %H:%M}",
        "",
        "---",
        "",
    ]

    for stage in roadmap["stages"]:
        lines.append(f"## {stage['icon']} {stage['name']}")
        lines.append("")
        for mod in stage["modules"]:
            lines.append(f"### {mod['name']}")
            lines.append("")
            has_content = False
            for pt in mod["points"]:
                note = notes.get(pt["id"], "").strip()
                if note:
                    has_content = True
                    lines.append(f"#### {pt['name']}")
                    lines.append("")
                    lines.append(note)
                    lines.append("")
            if not has_content:
                lines.append("*（暂无笔记）*")
                lines.append("")

    md_content = "\n".join(lines)
    return Response(
        content=md_content.encode("utf-8"),
        media_type="text/markdown; charset=utf-8",
        headers={
            "Content-Disposition": "attachment; filename=python_learning_notes.md"
        },
    )


# ---------- PDF 预览 ----------
@app.post("/api/preview/notes")
def preview_notes(data: dict):
    """
    接收笔记数据，生成打印友好的 HTML 预览页面。
    前端 POST { notes: { kp_id: "markdown内容", ... } }
    """
    from fastapi.responses import HTMLResponse

    roadmap = json.loads(ROADMAP_FILE.read_text(encoding="utf-8"))
    notes = data.get("notes", {})

    body_parts = []
    for stage in roadmap["stages"]:
        body_parts.append(
            f'<h1 class="stage-title">{stage["icon"]} {stage["name"]}</h1>'
        )
        for mod in stage["modules"]:
            body_parts.append(f'<h2 class="module-title">{mod["name"]}</h2>')
            has_content = False
            for pt in mod["points"]:
                note = notes.get(pt["id"], "").strip()
                if not note:
                    continue
                has_content = True
                # 用 marked.js 风格简单转换 Markdown → HTML
                note_html = _simple_md_to_html(note)
                body_parts.append(
                    f'<div class="note-block">'
                    f'<h3>{pt["name"]}</h3>'
                    f'<div class="note-body">{note_html}</div>'
                    f"</div>"
                )
            if not has_content:
                body_parts.append(
                    '<p class="empty-hint">（暂无笔记）</p>'
                )

    html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<title>🐍 Python 学习笔记</title>
<style>
  :root {{ --text: #1a1a1a; --muted: #666; --border: #e0e0e0; --accent: #2563eb; }}
  * {{ margin:0; padding:0; box-sizing:border-box; }}
  body {{
    font-family: "PingFang SC","Microsoft YaHei","Helvetica Neue",sans-serif;
    color: var(--text); line-height: 1.8; max-width: 800px; margin: 0 auto;
    padding: 40px 32px;
  }}
  .cover {{ text-align:center; padding: 60px 0 40px; border-bottom: 2px solid var(--border); margin-bottom: 40px; }}
  .cover h1 {{ font-size: 2rem; margin-bottom: 8px; }}
  .cover p {{ color: var(--muted); font-size: 0.9rem; }}
  .stage-title {{ font-size: 1.4rem; color: var(--accent); margin: 32px 0 16px; padding-bottom: 6px; border-bottom: 1px solid var(--border); }}
  .module-title {{ font-size: 1.1rem; margin: 20px 0 12px; color: #444; }}
  .note-block {{ margin: 12px 0 20px 16px; padding: 12px 16px; border-left: 3px solid var(--accent); background: #f8f9fa; border-radius: 0 6px 6px 0; }}
  .note-block h3 {{ font-size: 0.95rem; color: var(--accent); margin-bottom: 6px; }}
  .note-body {{ font-size: 0.88rem; color: #333; }}
  .note-body p {{ margin: 6px 0; }}
  .note-body strong {{ color: #000; }}
  .note-body code {{ background:#eee; padding:1px 5px; border-radius:3px; font-size:0.84rem; font-family:"Cascadia Code",Consolas,monospace; }}
  .note-body pre {{ background:#f0f0f0; padding:12px; border-radius:6px; overflow-x:auto; font-size:0.82rem; line-height:1.6; margin:8px 0; }}
  .note-body pre code {{ background:none; padding:0; }}
  .note-body mark {{ background:#fff3cd; padding:0 2px; }}
  .note-body ul,.note-body ol {{ padding-left:20px; margin:6px 0; }}
  .note-body blockquote {{ border-left:3px solid #ccc; padding:4px 12px; margin:8px 0; color:#666; }}
  .empty-hint {{ color: var(--muted); font-size: 0.85rem; margin-left: 16px; }}
  .toolbar {{ text-align:center; margin: 40px 0 20px; }}
  .toolbar button {{
    background: var(--accent); color: #fff; border: none;
    padding: 10px 28px; border-radius: 6px; font-size: 0.95rem;
    cursor: pointer; transition: opacity 0.2s;
  }}
  .toolbar button:hover {{ opacity: 0.85; }}
  @media print {{
    body {{ padding: 20px 24px; }}
    .toolbar {{ display: none; }}
    .note-block {{ break-inside: avoid; }}
  }}
</style>
</head>
<body>
<div class="cover">
  <h1>🐍 Python 学习笔记</h1>
  <p>导出时间：{__import__('datetime').datetime.now():%Y年%m月%d日 %H:%M}</p>
</div>
{"".join(body_parts)}
<div class="toolbar">
  <button onclick="window.print()">🖨 导出 PDF</button>
</div>
</body>
</html>"""
    return HTMLResponse(content=html, status_code=200)


def _simple_md_to_html(text: str) -> str:
    """简易 Markdown → HTML 转换（不依赖外部库的服务器端渲染）"""
    import re

    # 代码块 ```...```
    def code_block_repl(m):
        return f"<pre><code>{m.group(1).strip()}</code></pre>"
    text = re.sub(r"```(.*?)```", code_block_repl, text, flags=re.DOTALL)

    # 行内代码 `...`
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)

    # 粗体 **...**
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)

    # 斜体 *...*
    text = re.sub(r"\*(.+?)\*", r"<em>\1</em>", text)

    # 高亮 <mark>...</mark>（原样保留）
    # 无序列表
    text = re.sub(r"^- (.+)$", r"<li>\1</li>", text, flags=re.MULTILINE)
    text = re.sub(r"(<li>.*</li>\n?)+", r"<ul>\g<0></ul>", text)

    # 标题 ##
    text = re.sub(r"^## (.+)$", r"<h4>\1</h4>", text, flags=re.MULTILINE)

    # 引用 >
    text = re.sub(r"^> (.+)$", r"<blockquote>\1</blockquote>", text, flags=re.MULTILINE)

    # 段落：双换行
    paragraphs = text.split("\n\n")
    result = []
    for p in paragraphs:
        p = p.strip()
        if not p:
            continue
        if p.startswith("<"):
            result.append(p)
        else:
            result.append(f"<p>{p.replace(chr(10), '<br>')}</p>")
    return "\n".join(result)


# ---------- 首页 ----------
@app.get("/")
def index():
    return FileResponse("static/index.html")


# ---------- 启动入口 ----------
if __name__ == "__main__":
    import os
    import uvicorn
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run("app:app", host="0.0.0.0", port=port, reload=True)
