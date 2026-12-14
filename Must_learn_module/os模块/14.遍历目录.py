import os




for root, dirs, files in os.walk(r"E:\py工程文件"):
    print(f"当前目录: {root}")
    print(f"子目录: {dirs}")
    print(f"文件: {files}")


