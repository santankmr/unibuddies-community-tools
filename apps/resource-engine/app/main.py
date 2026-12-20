import hashlib
from contextlib import asynccontextmanager
import os
import re
import uuid
from pathlib import Path

from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.responses import FileResponse, HTMLResponse
from pydantic import BaseModel, HttpUrl

from .database import connect, initialise

APP_DIR = Path(__file__).resolve().parent
UPLOAD_DIR = Path(os.getenv("UNIBUDDIES_UPLOAD_DIR", "uploads"))
MAX_UPLOAD_BYTES = 25 * 1024 * 1024
UPLOADS_ENABLED = os.getenv("UNIBUDDIES_ENABLE_UPLOADS", "false").strip().lower() == "true"
LINK_SUBMISSIONS_ENABLED = os.getenv("UNIBUDDIES_ENABLE_LINK_SUBMISSIONS", "false").strip().lower() == "true"
ALLOWED_EXTENSIONS = {".pdf", ".doc", ".docx", ".ppt", ".pptx", ".xls", ".xlsx", ".csv", ".txt", ".png", ".jpg", ".jpeg"}
OLE_SIGNATURE = bytes.fromhex("D0CF11E0A1B11AE1")
PNG_SIGNATURE = bytes.fromhex("89504E470D0A1A0A")
ZIP_SIGNATURES = (b"PK\x03\x04", b"PK\x05\x06", b"PK\x07\x08")


def validate_file_content(extension: str, data: bytes) -> bool:
    """Perform basic file-signature checks; this is not malware scanning."""
    if extension == ".pdf":
        return data.startswith(b"%PDF-")
    if extension == ".png":
        return data.startswith(PNG_SIGNATURE)
    if extension in {".jpg", ".jpeg"}:
        return data.startswith(b"\xff\xd8\xff")
    if extension in {".doc", ".ppt", ".xls"}:
        return data.startswith(OLE_SIGNATURE)
    if extension in {".docx", ".pptx", ".xlsx"}:
        return data.startswith(ZIP_SIGNATURES)
    if extension in {".txt", ".csv"}:
        try:
            data.decode("utf-8-sig")
        except UnicodeDecodeError:
            return False
        return b"\x00" not in data
    return False

@asynccontextmanager
async def lifespan(app: FastAPI):
    initialise()
    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
    yield


app = FastAPI(title="UniBuddies Resource Engine", version="0.1.0", lifespan=lifespan)

class ResourceLink(BaseModel):
    title: str
    description: str = ""
    subject: str = ""
    institution: str = ""
    course: str = ""
    semester: str = ""
    source_channel: str = ""
    url: HttpUrl

def clean(value: str) -> str:
    return re.sub(r"\s+", " ", value or "").strip()

def resource_dict(row):
    return dict(row)

@app.get("/api/health")
def health():
    return {
        "status": "ok",
        "service": "unibuddies-resource-engine",
        "uploads_enabled": UPLOADS_ENABLED,
        "link_submissions_enabled": LINK_SUBMISSIONS_ENABLED,
    }

@app.get("/", response_class=HTMLResponse)
def home():
    page = """<!doctype html><html><head><title>UniBuddies Resource Engine</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <style>body{font:16px system-ui;max-width:900px;margin:40px auto;padding:0 18px;color:#172033}
    input,textarea,button{box-sizing:border-box;padding:10px;margin:4px 0;border:1px solid #ccd2dc;border-radius:8px;max-width:100%}
    input,textarea{width:100%}button{background:#172033;color:white;cursor:pointer;padding:10px 16px}
    section{border:1px solid #e4e7ec;border-radius:12px;padding:18px;margin:22px 0}
    li{padding:8px 0;border-bottom:1px solid #eee}.muted{color:#667085}#status{min-height:24px}</style></head><body>
    <h1>UniBuddies Resource Engine</h1><p class="muted">A prototype catalogue for shared academic resources.</p>
    <section><h2>Find resources</h2><input id="q" placeholder="Search notes, subjects, courses...">
    <button type="button" onclick="search()">Search</button><ul id="results"></ul></section>
    <section><h2>Share a resource</h2><p class="muted">File uploads are disabled by default and should only be enabled for isolated local testing.</p><form id="upload">
    <label>Title<input name="title" required maxlength="200"></label>
    <label>Description<textarea name="description" rows="2"></textarea></label>
    <label>Subject<input name="subject"></label><label>Institution<input name="institution"></label>
    <label>Course<input name="course"></label><label>Semester<input name="semester"></label>
    <label>Source channel<input name="source_channel" placeholder="e.g. Telegram, WhatsApp, Drive"></label>
    <label>File (PDF, Office document, CSV, TXT or image; max 25 MB)<input name="file" type="file" required></label>
    <button type="submit">Upload resource</button></form><p id="status" class="muted" role="status"></p></section>
    <script>
    function esc(s){return String(s||'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));}
    async function search(){const q=document.getElementById('q').value;const r=await fetch('/api/resources?q='+encodeURIComponent(q));const d=await r.json();
    document.getElementById('results').innerHTML=d.map(x=>'<li><b>'+esc(x.title)+'</b><br>'+esc(x.description)+
    (x.url?'<br><a href="'+esc(x.url)+'" target="_blank" rel="noopener noreferrer">Open resource</a>':'')+
    (x.filename?'<br><a href="/api/resources/'+Number(x.id)+'/download">Download '+esc(x.filename)+'</a>':'')+'</li>').join('')||'<li>No resources found.</li>';}
    document.getElementById('upload').addEventListener('submit',async event=>{event.preventDefault();const status=document.getElementById('status');
    status.textContent='Uploading...';try{const response=await fetch('/api/resources/upload',{method:'POST',body:new FormData(event.target)});
    const result=await response.json();if(!response.ok)throw new Error(result.detail||'Upload failed');
    status.textContent='Resource uploaded successfully.';event.target.reset();await search();}
    catch(error){status.textContent=error.message;}});search();
    </script></body></html>"""
    if not UPLOADS_ENABLED:
        page = page.replace('<form id="upload">', '<p class="muted">File uploads are disabled in this environment.</p><form id="upload" hidden>')
    return page

@app.get("/api/resources")
def list_resources(q: str = "", subject: str = "", institution: str = "", channel: str = ""):
    sql = "SELECT * FROM resources WHERE 1=1"
    params = []
    if q:
        term = f"%{clean(q)}%"
        sql += " AND (title LIKE ? OR description LIKE ? OR course LIKE ? OR subject LIKE ?)"
        params.extend([term, term, term, term])
    for column, value in (("subject", subject), ("institution", institution), ("source_channel", channel)):
        if value:
            sql += f" AND {column} = ?"
            params.append(value)
    sql += " ORDER BY created_at DESC, id DESC"
    with connect() as db:
        return [resource_dict(row) for row in db.execute(sql, params).fetchall()]

@app.post("/api/resources")
def add_link(resource: ResourceLink):
    if not LINK_SUBMISSIONS_ENABLED:
        raise HTTPException(503, "Link submissions are disabled in this environment")
    title = clean(resource.title)
    if not title or len(title) > 200:
        raise HTTPException(422, "Title must contain 1 to 200 non-whitespace characters")
    with connect() as db:
        cursor = db.execute("""INSERT INTO resources
            (title,description,subject,institution,course,semester,source_channel,url)
            VALUES (?,?,?,?,?,?,?,?)""",
            (title, clean(resource.description), clean(resource.subject),
             clean(resource.institution), clean(resource.course), clean(resource.semester),
             clean(resource.source_channel), str(resource.url)))
        row = db.execute("SELECT * FROM resources WHERE id=?", (cursor.lastrowid,)).fetchone()
        return resource_dict(row)

@app.post("/api/resources/upload")
async def upload_resource(
    title: str = Form(...), description: str = Form(""), subject: str = Form(""),
    institution: str = Form(""), course: str = Form(""), semester: str = Form(""),
    source_channel: str = Form(""), file: UploadFile = File(...)
):
    if not UPLOADS_ENABLED:
        raise HTTPException(503, "File uploads are disabled in this environment")
    title = clean(title)
    if not title or len(title) > 200:
        raise HTTPException(422, "Title must contain 1 to 200 non-whitespace characters")
    original = Path(file.filename or "upload").name
    extension = Path(original).suffix.lower()
    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(415, "Unsupported file type")
    data = await file.read(MAX_UPLOAD_BYTES + 1)
    if len(data) > MAX_UPLOAD_BYTES:
        raise HTTPException(413, "File exceeds 25 MB limit")
    if not validate_file_content(extension, data):
        raise HTTPException(415, "File content does not match the selected file type")
    digest = hashlib.sha256(data).hexdigest()
    with connect() as db:
        duplicate = db.execute("SELECT id FROM resources WHERE sha256=? AND sha256!=''", (digest,)).fetchone()
        if duplicate:
            raise HTTPException(409, f"Duplicate file already exists as resource {duplicate['id']}")
    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
    stored = f"{uuid.uuid4().hex}{extension}"
    stored_path = UPLOAD_DIR / stored
    stored_path.write_bytes(data)
    try:
        with connect() as db:
            cursor = db.execute("""INSERT INTO resources
            (title,description,subject,institution,course,semester,source_channel,
             filename,stored_name,mime_type,size_bytes,sha256)
            VALUES (?,?,?,?,?,?,?,?,?,?,?,?)""",
                (title, clean(description), clean(subject), clean(institution),
                 clean(course), clean(semester), clean(source_channel), original, stored,
                 file.content_type or "", len(data), digest))
            return resource_dict(db.execute("SELECT * FROM resources WHERE id=?", (cursor.lastrowid,)).fetchone())
    except Exception:
        stored_path.unlink(missing_ok=True)
        raise

@app.get("/api/resources/{resource_id}")
def get_resource(resource_id: int):
    with connect() as db:
        row = db.execute("SELECT * FROM resources WHERE id=?", (resource_id,)).fetchone()
    if not row:
        raise HTTPException(404, "Resource not found")
    return resource_dict(row)

@app.get("/api/resources/{resource_id}/download")
def download_resource(resource_id: int):
    if not UPLOADS_ENABLED:
        raise HTTPException(503, "File downloads are disabled in this environment")
    with connect() as db:
        row = db.execute("SELECT * FROM resources WHERE id=?", (resource_id,)).fetchone()
    if not row or not row["stored_name"]:
        raise HTTPException(404, "Uploaded file not found")
    path = UPLOAD_DIR / row["stored_name"]
    if not path.is_file():
        raise HTTPException(404, "File is missing from storage")
    return FileResponse(
        path,
        filename=row["filename"],
        media_type=row["mime_type"] or "application/octet-stream",
        headers={"X-Content-Type-Options": "nosniff"},
    )
