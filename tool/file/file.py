import os
import shutil
from subprocess import check_output
from colorama import Fore
from ..language.language import Language

class filePyError(Exception):
    pass

class File:
    def __init__(self, file_path):
        # 初始化语言支持
        self.lang = Language()
        
        # 使用多语言显示欢迎信息
        print(Fore.GREEN + self.lang.get("github_url"))
        print(Fore.YELLOW + self.lang.get("welcome_message"))
        print(Fore.YELLOW + self.lang.get("issue_message"))
        print(Fore.GREEN + self.lang.get("github_url"))
        return
        
    def set_language(self, lang_code):
        """设置模块语言"""
        self.lang.set_language(lang_code)
        return True
    def copyFile(self,filePath,distFilePath):
        if not os.path.exists(filePath):
            raise filePyError(f"{self.lang.get('file_not_exists')}'{filePath}'")
        else:
            shutil.copy(filePath,distFilePath)
            return True
    def moveFile(self,filePath,distFilePath):
        if not os.path.exists(filePath):
            raise filePyError(f"{self.lang.get('file_not_exists')}'{filePath}'")
        else:
            shutil.move(filePath,distFilePath)
            return True
    def deleteFile(self,filePath):
        if not os.path.exists(filePath):
            raise filePyError(f"{self.lang.get('file_not_exists')}'{filePath}'")
        else:
            os.remove(filePath)
            return True
    def renameFile(self,filePath,newName):
        if not os.path.exists(filePath):
            raise filePyError(f"{self.lang.get('file_not_exists')}'{filePath}'")
        else:
            os.rename(filePath,os.path.join(os.path.dirname(filePath),newName))
            return True
    def makeDir(self,dirPath):
        if not os.path.exists(dirPath):
            os.mkdir(dirPath)
            return True
        else:
            raise filePyError(f"{self.lang.get('file_not_exists')}'{dirPath}'")
    def makeDirs(self,dirPath):
        if not os.path.exists(dirPath):
            os.makedirs(dirPath)
            return True
        else:
            raise filePyError(f"{self.lang.get('file_not_exists')}'{dirPath}'")
    def getFileSize(self,filePath):
        if not os.path.exists(filePath):
            raise filePyError(f"文件不存在:'{filePath}'")
        else:
            return os.path.getsize(filePath)
    def getFileModTime(self,filePath):
        if not os.path.exists(filePath):
            raise filePyError(f"文件不存在:'{filePath}'")
        else:
            return os.path.getmtime(filePath)
    def getFileAccessTime(self,filePath):
        if not os.path.exists(filePath):
            raise filePyError(f"文件不存在:'{filePath}'")
        else:
            return os.path.getatime(filePath)
    def getFileCreateTime(self,filePath):
        if not os.path.exists(filePath):
            raise filePyError(f"文件不存在:'{filePath}'")
        else:
            return os.path.getctime(filePath)
    def openPath(self,FilePath,mode,encoding="utf-8"):
        if not os.path.exists(FilePath):
            raise filePyError(f"文件不存在:'{FilePath}'")
        else:
            with open(FilePath,mode,encoding=encoding) as f:
                return f.read()
    class Path:
        def __init__(self):
            pass
        def checkPath(self,path):
            if os.path.exists(path):
                return True
            else:
                return False
        def join(self,*path):
            return os.path.join(*path)
        def split(self,path):
            if not self.checkPath(path = path):
                raise filePyError(f"{self.lang.get('file_not_exists')}'{path}'")
            else:
                return os.path.split(path)

    def makeDir(self,dirPath):
        if not os.path.exists(dirPath):
            os.mkdir(dirPath)
            return True
        else:
            return False
    def makeDirs(self,dirPath):
        if not os.path.exists(dirPath):
            os.makedirs(dirPath)
            return True
        else:
            return False
    def getFileSize(self,filePath):
        if not os.path.exists(filePath):
            return False
        else:
            return os.path.getsize(filePath)
    def getFileModTime(self,filePath):
        if not os.path.exists(filePath):
            return False
        else:
            return os.path.getmtime(filePath)
    def getFileAccessTime(self,filePath):
        if not os.path.exists(filePath):
            return False
        else:
            return os.path.getatime(filePath)
    def getFileCreateTime(self,filePath):
        if not os.path.exists(filePath):
            return False
        else:
            return os.path.getctime(filePath)
    def openPath(self,FilePath,mode,encoding="utf-8"):
        if not os.path.exists(FilePath):
            return False
        else:
            with open(FilePath,mode,encoding=encoding) as f:
                return f.read()
    class Path:
        def __init__(self):
            pass
        def checkPath(self,path):
            if os.path.exists(path):
                return True
            else:
                return False