import os
import shutil
import platform
from pathlib import Path
from fastapi import FastAPI, File, UploadFile, Form, HTTPException, Query
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="PineDrive API", version="1.0.0")

'''挂载静态页面'''
@app.get("/", include_in_schema=False)
async def read_index():
    return FileResponse("static/index.html")


# 允许所有来源跨域（开发时使用，生产环境请限制）
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 根目录（存储文件的根路径）
ROOT_DIR = Path("data").resolve()
ROOT_DIR.mkdir(parents=True, exist_ok=True)

# ---------- 辅助函数 ----------
def get_absolute_path(path: str) -> Path:
    """将 '/' 开头的相对路径转为文件系统绝对路径，防止路径穿越"""
    # 移除开头的 '/'
    relative = path.lstrip("/")
    abs_path = (ROOT_DIR / relative).resolve()
    # 确保仍在 ROOT_DIR 下
    if not str(abs_path).startswith(str(ROOT_DIR)):
        raise HTTPException(status_code=400, detail="路径不合法")
    return abs_path

def list_directory(abs_path: Path) -> list:
    """返回目录下的文件和文件夹列表(不含 . 和 ..)"""
    if not abs_path.exists():
        raise HTTPException(status_code=404, detail="路径不存在")
    if not abs_path.is_dir():
        raise HTTPException(status_code=400, detail="路径不是目录")
    items = []
    for entry in abs_path.iterdir():
        # 过滤隐藏文件（. 开头）
        if entry.name.startswith('.'):
            continue
        stat = entry.stat()
        items.append({
            "name": entry.name,
            "size": stat.st_size if entry.is_file() else 0,
            "modified": stat.st_mtime,  # Unix 时间戳，前端可自行转换
            "isDir": entry.is_dir()
        })
    return items

def get_disk_usage(path: str = "/") -> dict:
    """获取磁盘使用情况（跨平台）"""
    try:
        if platform.system() == "Windows":
            # Windows 使用 os 模块
            import ctypes
            free_bytes = ctypes.c_ulonglong(0)
            total_bytes = ctypes.c_ulonglong(0)
            ctypes.windll.kernel32.GetDiskFreeSpaceExW(
                ctypes.c_wchar_p(path),
                None,
                ctypes.pointer(total_bytes),
                ctypes.pointer(free_bytes)
            )
            used_bytes = total_bytes.value - free_bytes.value
            total_gb = total_bytes.value / (1024**3)
            used_gb = used_bytes / (1024**3)
        else:
            # Linux / macOS 使用 os.statvfs
            statvfs = os.statvfs(path)
            total_bytes = statvfs.f_frsize * statvfs.f_blocks
            free_bytes = statvfs.f_frsize * statvfs.f_bfree
            used_bytes = total_bytes - free_bytes
            total_gb = total_bytes / (1024**3)
            used_gb = used_bytes / (1024**3)

        used_percent = (used_gb / total_gb) * 100 if total_gb > 0 else 0
        return {
            "totalGB": round(total_gb, 1),
            "usedGB": round(used_gb, 1),
            "freeGB": round(total_gb - used_gb, 1),
            "usedPercent": round(used_percent, 1)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"获取磁盘信息失败: {str(e)}")

# ---------- API 路由 ----------

# 获取文件列表
@app.get("/api/files")
async def list_files(path: str = Query("/", description="目录路径，如 / 或 /Documents")):
    abs_path = get_absolute_path(path)
    files = list_directory(abs_path)
    return {"files": files}

# 上传文件
@app.post("/api/files/upload")
async def upload_file(
    file: UploadFile = File(...),
    path: str = Form("/")
):
    abs_path = get_absolute_path(path)
    if not abs_path.is_dir():
        raise HTTPException(status_code=400, detail="目标路径不是目录")
    dest = abs_path / file.filename
    # 如果已存在，可以覆盖或报错（这里选择覆盖）
    with open(dest, "wb") as f:
        content = await file.read()
        f.write(content)
    return {
        "name": file.filename,
        "size": len(content),
        "message": "上传成功"
    }

# 创建文件夹
class CreateFolderRequest(BaseModel):
    path: str
    name: str

@app.post("/api/files/folder")
async def create_folder(req: CreateFolderRequest):
    abs_path = get_absolute_path(req.path)
    new_folder = abs_path / req.name
    if new_folder.exists():
        raise HTTPException(status_code=409, detail="文件夹已存在")
    new_folder.mkdir(parents=True)
    return {"name": req.name, "isDir": True, "message": "创建成功"}

# 删除文件/文件夹
class DeleteRequest(BaseModel):
    path: str
    name: str
    isDir: bool = False

@app.delete("/api/files")
async def delete_file(req: DeleteRequest):
    abs_path = get_absolute_path(req.path)
    target = abs_path / req.name
    if not target.exists():
        raise HTTPException(status_code=404, detail="文件或文件夹不存在")
    if req.isDir:
        shutil.rmtree(target)
    else:
        target.unlink()
    return {"message": "删除成功"}

# 下载文件
@app.get("/api/files/download")
async def download_file(
    path: str = Query("/"),
    name: str = Query(...)
):
    abs_path = get_absolute_path(path)
    file_path = abs_path / name
    if not file_path.exists() or file_path.is_dir():
        raise HTTPException(status_code=404, detail="文件不存在")
    return FileResponse(path=str(file_path), filename=name)

# 获取磁盘统计（新增）
@app.get("/api/stats")
async def disk_stats():
    """返回磁盘使用情况，用于前端动态显示"""
    # 使用根目录所在磁盘（也可以固定为 / 或 C:）
    if platform.system() == "Windows":
        disk_path = ROOT_DIR.drive + "\\"
    else:
        disk_path = str(ROOT_DIR)
    return get_disk_usage(disk_path)

# 运行方式
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
