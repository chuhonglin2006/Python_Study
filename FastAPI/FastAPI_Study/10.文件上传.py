"""
FastAPI 文件上传示例。

1. bytes = File() 会把整个小文件读入内存；
2. List[bytes] 接收多个小文件；
3. UploadFile 以流式方式读取，更适合较大文件。

运行 /upfile 前必须先创建 files 目录，否则 open() 会抛出 FileNotFoundError。
生产代码还应限制文件大小、扩展名和 MIME 类型，并避免直接信任客户端文件名。
"""

from typing import List
from fastapi import FastAPI,File,UploadFile
import uvicorn
import os

app = FastAPI()


# 小文件上传
@app.post('/file')
async def func(file:bytes = File()):
    """接收单个小文件，仅返回字节长度。"""
    return {
        'file':len(file)
    }

# 上传多个文件
@app.post('/files')
async def func_2(files:List[bytes] = File()):
    """接收多个小文件，返回文件数量。"""
    return {
        'file':len(files)
    }


@app.post('/upfile')
async def func_3(file:UploadFile):
    """逐块读取上传文件并写入本地 files 目录。"""
    path = os.path.join('files',file.filename)
    with open(path,'wb') as f:
        for line in file.file:
            f.write(line)
    return {
        'file':file.filename
    }



if __name__ == '__main__':
    uvicorn.run(app)
