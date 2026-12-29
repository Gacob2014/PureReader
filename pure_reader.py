# -*- coding: utf-8 -*-
# Copyright © 2026 Gacob2014. All rights reserved.
# PureReader 为作者原创软件，未经书面许可不得复制、分发、修改或用于商业用途（详见仓库 LICENSE）。
"""PureReader 1.0 —— 轻量本地阅读器（原 PDF reader Lite）

PureReader 1.0 新增
  · 更名 PureReader：独立配置目录与程序名，首次启动沿用旧版 PDF reader Lite 的偏好设置
  · 打印对话框增加可展开 / 收起的实时打印预览窗（随纸张规格、方向、缩放模式即时刷新）
  · 矩阵打印：把选中页按行 × 列平铺到同一张纸上，可调行数、列数、页边距、页间距，
    页面保持比例自动适配单元格，支持实时预览、多张分页与直接打印
  · 全屏阅读：背景改为纯黑，整页适应时长边顶满屏幕边缘，退出后恢复原缩放
  · 界面 → 语言 / 主题：「自动（随系统）」「浅色」「深色」，深色下窗口深灰、阅读区纯黑、按钮浅灰线条
  · 「允许跨页」与滚轮功能合并（滚动 = 允许跨页，翻页 = 禁止跨页）；打开多个文件默认滚动 + 适应整页

历史版本（2.03 及以前）功能

阅读
  · 适应宽度（Ctrl+9） / 适应整页（Ctrl+0），Ctrl+滚轮缩放，Ctrl+L 全屏（全屏翻页 0.7 秒淡入淡出）
  · 滚轮功能「滚动」= 允许跨页，连续排版、多页同屏逐行滚动；「翻页」= 禁止跨页，单页浏览、滚到页边即停
  · 禁止跨页（翻页模式）下每翻一页都自动回到「适应整页」
页面组织
  · 缩略图可隐藏；Ctrl/Shift 多选；整块拖动换序；左右旋转；复制；删除；插入 PDF
  · 文件拖入预览区按松开位置插入阅读列表；单个图片可一键「载入本文件夹图片」加入列表
  · 所有页面操作可撤销（Ctrl+Z）
选择
  · 框选（十字光标）取矩形内的文字或图片
  · 文字选择（竖杠光标）字符级选字，连续取文，仅自然段换行
  · 复制文字 / 文字存 TXT / 复制图片 / 图片存 PNG / 取原分辨率嵌入图
翻译
  · 选中文字后点「翻译」或 Alt+F，弹出便签式小窗显示译文，顶端「复制」按钮一键复制（复制为连续文本，不含换行）
  · 便签默认贴着选区右侧；拖到别处后固定在拖到的位置，关闭便签后下次再翻译恢复跟随选区
  · 自动判断中译英 / 英译中；其他语言忽略
  · 引擎可切换：MyMemory（免密钥，国内直连）/ 谷歌翻译 / 百度翻译（需填开放平台 APPID 与密钥）
  · 右键菜单、保存下拉均为 Windows 原生菜单
2.0 版新增
  · OCR：文字选择模式下，图片（含扫描件）里的文字自动用 Windows 自带识别引擎认出来，
    整页没有文字层的页面（扫描页、文字已转曲的 PDF）同样整页 OCR，
    照样按字符拖选、复制、另存、翻译；右键图片也可「OCR 识别此图片文字并选中」
  · 打印（Ctrl+P）：选打印机 / 打印范围（全部、当前页、页码）/ 份数，把按当前整理结果发给打印机

2.01 版新增
  · 支持更多格式：txt、md（按标题/列表/代码块/表格等排版渲染成阅读版）、doc/docx、图片（jpg/bmp/png）
  · 文字「编辑」模式：点页面上的文字块可修改或删除，点空白处可添加文字（可撤销）
  · 页面预览「移动到页前…」：把选中页移动到指定页码那一页的前面；预览按钮排在第二排最左边
  · 界面语言按钮（中文 / English），按钮图标换成新 logo

2.02 版新增
  · 页面放大后：鼠标中键向任意方向拖动平移；全屏里 Ctrl+滚轮缩放；Ctrl+0 改为适应整页
  · 把文件拖进窗口即可打开（多个图片 / 多个 PDF / 混合文件按顺序连成多页）；「打开」按钮也支持多选连页
  · 方向键：禁止跨页时上下左右都是翻页；允许跨页时为滚动；全屏时页面超过适应整页则滚动，否则翻页
  · 图标换成 2.02 新 logo（透明底紫色 PDF 字样）

2.03 版新增
  · 查找（Ctrl+F）：在文字层里查找，上一处 / 下一处、区分大小写、命中处高亮
    （不跑 OCR，保持即输即查；扫描件 / 文字已转曲的页面请用文字选择模式里的 OCR 取字）
  · 翻译快捷键改为 Alt+F（Ctrl+T 与系统/工具栏习惯冲突，让出来）
  · 性能优化：页面位图只保留当前缩放并设总像素上限，滚动 / 平移只移动已有位图不再重建，
    Ctrl+滚轮连续缩放合并为一次重绘，超大页面限制渲染像素；缩略图改为快速铺开 + 后台分批补齐
  · 修订：翻译快捷键改为 Alt+F、译文复制去换行；查找只查文字层不跑 OCR；
    整页无文字层（扫描件 / 文字转曲）时文字选择自动整页 OCR；「允许跨页」并入滚轮功能
    （滚动 = 允许跨页，翻页 = 禁止跨页），禁止跨页时每翻一页回到适应整页；适应宽度快捷键 Ctrl+9
  · 修订：打开单个图片默认禁止跨页（适应整页），打开多张图片 / PDF 默认允许跨页，其它情况沿用当前选择；
    新增「载入本文件夹图片」按钮（仅单个图片时可用，把同文件夹全部图片按自然顺序载入预览列表并定位回当前图片）；
    拖入文件到页面预览区时按松开位置插入当前阅读列表（拖到其它区域仍是打开）；涂鸦笔默认黑色
  · 修订：PPT / PPTX 统一调用本机 Microsoft PowerPoint / WPS 演示导出为矢量 PDF 后阅读，
    保留文字、图形矢量和本机/内嵌字体，不再走位图静态渲染；
    打开多张图片、单个或多个 PDF、PPT / PPTX（含混合多文件）默认允许跨页（滚动）且保持适应整页显示

PureReader 1.1 修订
  · 彻底移除页面内联文字「编辑」功能及悬浮格式条（只保留阅读、框选、复制、涂鸦、翻译、查找等）
  · Word（.doc/.docx/.docm）与 Excel（.xlsx/.xlsm/.xls/.xlsb）优先调用本机 Microsoft Office / WPS
    导出为矢量 PDF 后阅读，完整保留页面设置、样式、表格、图片、图表等版式；本机无 Office 时
    .docx 回退内置排版、.xlsx 回退内置只读表格渲染
  · 启动提示改为「打开一个文件开始阅读」；未载入文件时单击提示文字或双击阅读区空白处都会弹出
    打开文件对话框，默认位置为系统「我的文档」（已载入文档后仍默认「桌面」）

依赖：PyMuPDF 必需；Pillow（手绘涂鸦 / 全屏淡入淡出）；PPT / PPTX 需本机安装 Microsoft PowerPoint 或 WPS 演示；
Word / Excel 需本机安装 Microsoft Office（Word / Excel）或对应 WPS 组件才能获得与 Office 一致的版式。
OCR 用系统自带的 Windows OCR 语言包（winrt 接口，缺失时 OCR 不可用、其余功能不受影响）。
md/txt/docx 排版用 PyMuPDF 的 Story（HTML/CSS 排版引擎），字体取系统自带的微软雅黑等。
"""

import base64
import ctypes
from ctypes import wintypes
import hashlib
import html
import io
import json
import math
import queue
import random
import re
import socket
import threading
import time
import traceback
import os
import struct
import subprocess
import sys
import tempfile
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
import zipfile
import xml.etree.ElementTree as ET

import tkinter as tk
import tkinter.font as tkfont
from tkinter import filedialog, messagebox, ttk

try:
    import pymupdf
except ImportError:  # 兼容旧版包名
    import fitz as pymupdf

try:
    from PIL import Image, ImageDraw, ImageGrab, ImageTk
    HAS_PIL = True
except Exception:  # 没装 Pillow 也能用，只是全屏没有淡入淡出
    HAS_PIL = False

APP_NAME = "PureReader"
APP_VERSION = "1.1"
APP_TITLE = APP_NAME + " " + APP_VERSION
FONT = ("Microsoft YaHei UI", 9)
FONT_S = ("Microsoft YaHei UI", 8)
ACCENT = "#2f6fdf"
THUMB_W = 132
RAW_DPI = 300.0
UNDO_LIMIT = 10
MAX_PAGE_PIXELS = 24_000_000    # 单页位图最多渲染约 2400 万像素（约 96 MB RGB），再大会自动降采样
PAGE_CACHE_PIXELS = 40_000_000  # 页面位图缓存总像素上限（约 160 MB），超出先丢离屏页、再丢最久未用的
THUMB_BATCH = 4                 # 缩略图后台补齐时每批渲染的页数

# 主题：auto 随系统 / light 浅色 / dark 深色（存在 config.json 的 theme 里）
THEME_MODE = "auto"
THEME = "light"


def _system_dark():
    """读取 Windows 的「应用使用深色模式」设置；读不到时按浅色处理。"""
    try:
        import winreg
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER,
                            r"Software\Microsoft\Windows\CurrentVersion\Themes\Personalize") as k:
            val, _ = winreg.QueryValueEx(k, "AppsUseLightTheme")
            return int(val) == 0
    except Exception:
        return False


def resolve_theme(mode=None):
    mode = THEME_MODE if mode is None else mode
    if mode == "dark":
        return "dark"
    if mode == "light":
        return "light"
    return "dark" if _system_dark() else "light"


def theme_palette(theme=None):
    """界面配色表。浅色保持原样；深色为整体深灰 + 阅读区纯黑 + 浅灰按钮描边。"""
    t = THEME if theme is None else theme
    if t == "dark":
        return {
            "bg": "#24272c", "bar": "#24272c", "panel": "#24272c", "thumb": "#181a1e",
            "canvas": "#000000", "menu_bg": "#2b2f35", "menu_hover": "#3a4049",
            "border": "#565d68", "line": "#3a3f47", "frame_border": "#4f5661",
            "text": "#e7eaee", "muted": "#a3aab5", "status": "#c8cdd5",
            "hint_text": "#d4d8de", "field_bg": "#1d2025", "field_text": "#f1f3f6",
            "button_bg": "#30343b", "button_active": "#3d434c", "button_pressed": "#474e59",
            "disabled": "#6f7681", "select_bg": "#3d5a85", "select_fg": "#ffffff",
            "zoom": "#e7eaee", "note_bg": "#fff8d6", "note_top": "#f5e6a6",
            "accent": "#78a8ff", "preview_canvas": "#16181b",
        }
    return {
        "bg": "#f0f0f0", "bar": "#f4f5f7", "panel": "#f4f5f7", "thumb": "#e9ebef",
        "canvas": "#5b616b", "menu_bg": "#ffffff", "menu_hover": "#eef3fc",
        "border": "#aab1bb", "line": "#e5e8ee",
        "text": "#2b2b2b", "muted": "#7a7f88", "status": "#4a4f57",
        "hint_text": "#c9ced6", "field_bg": "#ffffff", "field_text": "#22262c",
        "button_bg": "#f0f0f0", "button_active": "#e5ebf5", "button_pressed": "#d8e0ee",
        "disabled": "#9aa0a8", "select_bg": "#cfe0ff", "select_fg": "#111111",
        "zoom": "#333a44", "note_bg": "#fff8d6", "note_top": "#f5e6a6",
        "accent": "#2f6fdf", "preview_canvas": "#e7eaee",
    }


def _set_dark_titlebar(win, dark=True):
    """Windows 10/11：让系统标题栏跟随深色主题（失败时静默忽略）。"""
    if os.name != "nt":
        return
    try:
        win.update_idletasks()
        hwnd = ctypes.windll.user32.GetParent(win.winfo_id()) or win.winfo_id()
        val = ctypes.c_int(1 if dark else 0)
        dwm = ctypes.windll.dwmapi
        for attr in (20, 19):
            dwm.DwmSetWindowAttribute(hwnd, attr, ctypes.byref(val), ctypes.sizeof(val))
    except Exception:
        pass


# ---------------------------------------------------------------- Windows 原生窗口图标
# Tk 的 iconbitmap 会把 ICO 中最小的 16px 帧拉伸成 20/40px 的 HICON，在 125% 等高 DPI 下
# 任务栏图标会发糊。这里按实际 DPI 从 ICO 中加载精确尺寸的帧，再用 WM_SETICON 设置到窗口。
_NATIVE_ICON_HANDLES = []
_NATIVE_ICON_CACHE = {}


def _native_icon_load(ico_path, size):
    key = (ico_path, int(size))
    if key in _NATIVE_ICON_CACHE:
        return _NATIVE_ICON_CACHE[key]
    try:
        user32 = ctypes.windll.user32
        load = user32.LoadImageW
        load.restype = ctypes.c_void_p
        load.argtypes = [ctypes.c_void_p, wintypes.LPCWSTR, wintypes.UINT,
                         ctypes.c_int, ctypes.c_int, wintypes.UINT]
        h = load(None, ico_path, 1, int(size), int(size), 0x10)  # IMAGE_ICON, LR_LOADFROMFILE
        if h:
            _NATIVE_ICON_HANDLES.append(h)
            _NATIVE_ICON_CACHE[key] = h
        return h
    except Exception:
        return None


def _apply_native_window_icon(win, ico_path=None):
    """给 Tk 顶层窗口设置精确 DPI 尺寸的原生 HICON（任务栏 / 标题栏清晰）。"""
    if os.name != "nt":
        return
    ico_path = ico_path or getattr(win, "_app_icon_path", "")
    if not ico_path or not os.path.exists(ico_path):
        return
    try:
        win.update_idletasks()
        user32 = ctypes.windll.user32
        get_anc = user32.GetAncestor
        get_anc.restype = ctypes.c_void_p
        get_anc.argtypes = [wintypes.HWND, wintypes.UINT]
        send = user32.SendMessageW
        send.restype = ctypes.c_ssize_t
        send.argtypes = [wintypes.HWND, wintypes.UINT, ctypes.c_void_p, ctypes.c_void_p]
        hwnd = get_anc(win.winfo_id(), 2) or user32.GetParent(win.winfo_id()) or win.winfo_id()  # GA_ROOT
        dpi = 96
        try:
            get_dpi = user32.GetDpiForWindow
            get_dpi.restype = wintypes.UINT
            get_dpi.argtypes = [wintypes.HWND]
            d = int(get_dpi(hwnd))
            if d > 0:
                dpi = d
        except Exception:
            pass
        taskbar_px = max(16, int(round(24.0 * dpi / 96.0)))
        small_px = max(16, int(user32.GetSystemMetrics(49) or round(16.0 * dpi / 96.0)))  # SM_CXSMICON
        hbig = _native_icon_load(ico_path, taskbar_px) or _native_icon_load(ico_path, 256)
        hsm = _native_icon_load(ico_path, small_px) or hbig
        if hbig:
            send(hwnd, 0x80, ctypes.c_void_p(1), ctypes.c_void_p(hbig))  # WM_SETICON, ICON_BIG
        if hsm:
            send(hwnd, 0x80, ctypes.c_void_p(0), ctypes.c_void_p(hsm))   # ICON_SMALL
    except Exception:
        pass


# 翻译：(内部标识, 显示名)。默认用免密钥的 MyMemory（国内可直连）
TR_ENGINES = (("mymemory", "MyMemory"), ("google", "谷歌翻译"), ("baidu", "百度翻译"))
TR_ENGINE_EN = {"mymemory": "MyMemory", "google": "Google Translate", "baidu": "Baidu Translate"}

# ---------------------------------------------------------------- 界面语言（中文 / English）
LANG = "zh"          # "zh" 中文 / "en" English（存在 config.json 的 lang 里）


def L(zh, en=None):
    """按当前界面语言返回文案（en 省略时查词典 tr）。"""
    if LANG != "en":
        return zh
    if en is not None:
        return en
    return EN.get(zh, zh)


# 状态栏 / 右键菜单 / 对话框里出现的整句（精确匹配）
EN = {
    # 右键菜单、保存菜单
    "保存": "Save", "另存为…": "Save As…",
    "打开": "Open", "打印": "Print", "撤销": "Undo", "重做": "Redo",
    "上一页": "Prev", "下一页": "Next",
    "适应宽度": "Fit Width", "适应整页": "Fit Page",
    "适应宽度 Ctrl+9": "Fit Width Ctrl+9", "适应整页 Ctrl+0": "Fit Page Ctrl+0",
    "左转 90°": "Rotate Left 90°", "右转 90°": "Rotate Right 90°",
    "编辑": "Edit", "编辑：开": "Edit: On", "完成": "Done", "涂鸦": "Doodle", "载全图片": "Load All Images",
    "新建文字块": "New Text Block", "删除此文字块": "Delete This Text Block", "删除当前文字块": "Delete Current Text Block",
    "完成编辑": "Done Editing", "字体": "Font", "字号": "Size", "加粗": "Bold", "斜体": "Italic",
    "文字颜色": "Text Colour", "删除文字块": "Delete Block", "文字样式": "Text Style",
    "查找 Ctrl+F": "Find Ctrl+F", "翻译 Alt+F": "Translate Alt+F", "全屏 Ctrl+L": "Fullscreen Ctrl+L",
    "上一处": "Previous", "下一处": "Next", "区分大小写": "Match case",
    "请先打开文档，再使用查找": "Open a document before searching",
    "请输入要查找的文字": "Type something to find",
    "未找到": "No matches", "未找到匹配项": "No matches found",
    "查找已清空": "Find cleared",
    "复制此处原图": "Copy Original Image Here",
    "原图另存为 PNG…": "Save Original Image as PNG…",
    "OCR 识别此图片文字并选中": "OCR Text in Image && Select",
    "复制整页文字": "Copy Page Text",
    "整页另存为 PNG…": "Save Page as PNG…",
    "旋转本页 90°": "Rotate This Page 90°",
    "在本页后插入 PDF…": "Insert PDF After This Page…",
    "删除本页": "Delete This Page",
    "复制文字": "Copy Text",
    "文字另存为 TXT…": "Save Text as TXT…",
    "翻译选中文字": "Translate Selected Text",
    "复制选区图片": "Copy Selection as Image",
    "选区图片另存为 PNG…": "Save Selection as PNG…",
    "复制该处原始图片（原分辨率）": "Copy Original Image Here (Full Resolution)",
    "原始图片另存为…": "Save Original Image As…",
    "取消选择": "Clear Selection",
    "上移": "Move Up", "下移": "Move Down",
    "复制": "Copy", "删除": "Delete",
    "向左旋转 90°": "Rotate Left 90°", "向右旋转 90°": "Rotate Right 90°",
    "复制选中页": "Duplicate Selected Page(s)", "删除选中页": "Delete Selected Page(s)",
    "在此页后插入 PDF 文件…": "Insert PDF After This Page…",
    "在资源管理器中定位文件": "Show in File Explorer",
    "移动到页前…": "Move Before Page…",
    # 状态
    "就绪": "Ready",
    "页面预览已显示": "Page preview shown", "页面预览已隐藏": "Page preview hidden",
    "滚轮功能：滚动 —— 允许跨页（连续排版，多页可同屏逐行滚动）":
        "Mouse wheel: Scroll — cross-page on (continuous layout, pages scroll together)",
    "滚轮功能：翻页 —— 禁止跨页（单页浏览，滚到页边即停，翻页后自动适应整页）":
        "Mouse wheel: Flip — cross-page off (single page, stops at page edge, fits page after each flip)",
    "没有需要保存的修改。": "Nothing to save — no changes.",
    "仅在打开单个图片文件时可用": "Only available when a single image file is open",
    "当前文件夹没有其他图片": "No other images in this folder",
    "正在调用 PowerPoint 转换幻灯片版面，请稍候…": "Converting slides with PowerPoint, please wait…",
    "请先打开一个 PDF 再打印": "Open a document before printing",
    "正在准备打印…": "Preparing to print…",
    "图片里有文字，正在 OCR 识别，请稍候…": "Image text found — running OCR, please wait…",
    "图片文字已识别（OCR）—— 按住拖动选择": "Image text recognised (OCR) — drag to select",
    "图片里没有识别到文字": "No text recognised in this image",
    "正在 OCR 识别图片文字，请稍候…": "Recognising text in image (OCR), please wait…",
    "已框选 —— 右键可复制或另存为图片": "Boxed — right-click to copy or save as image",
    "已取消选择（按住拖动可选择文字）": "Selection cleared (drag to select text)",
    "可按住拖动选择文字后 Ctrl+C 复制": "Drag to select text, then Ctrl+C to copy",
    "已取消选择": "Selection cleared",
    "请先用文字选择方式拖选要翻译的文字，再点「翻译」或按 Alt+F":
        "Select text with the Text select mode first, then click Translate or press Alt+F",
    "图文页没有文字层（可能是扫描件，或文字已转曲），正在 OCR 识别，请稍候…":
        "This page has no text layer (scanned or outlined text) — running OCR, please wait…",
    "本页没有文字层（可能是扫描件，或文字已转曲），OCR 已识别文字 —— 按住拖动选择":
        "No text layer on this page (scanned or outlined) — OCR text ready, drag to select",
    "本页没有文字层（可能是扫描件，或文字已转曲），也没有识别到文字":
        "No text layer on this page (scanned or outlined), and OCR found no text",
    "已忽略：翻译仅支持中译英 / 英译中（选区不含中英文，或混有其他语言）":
        "Ignored: translation only supports Chinese ↔ English (selection has no Chinese/English or mixes other languages)",
    "选区内没有可提取的文字（可能是扫描图片）": "No extractable text in the selection (it may be a scanned image)",
    "选区内没有可提取的文字": "No extractable text in the selection",
    "选区图片已复制到剪贴板（可直接粘贴到 Word / 微信）":
        "Selection image copied to clipboard (paste into Word / WeChat)",
    "本页没有可提取的文字（可能是扫描件，OCR 也没认出文字）":
        "No extractable text on this page (scanned image, and OCR found nothing)",
    "没有可撤销的操作": "Nothing to undo",
    "已退出编辑模式": "Edit mode off",
    "编辑模式：点击文字可修改或删除，点击空白处可添加文字":
        "Edit mode: click text to modify/delete, click empty area to add text",
    "编辑模式：直接在页面文字块上修改；拖动左上角圆点移动；右键空白处新建文字块；退出编辑即保存":
        "Edit mode: type directly in page text boxes; drag the dot badge to move; right-click empty space for a new block; changes save on exit",
    "文字块已移动到新位置，退出编辑后保存": "Text block moved — saved when you exit edit mode",
    "已退出编辑模式并保存修改": "Edit mode off — changes saved",
    "文字太长，这一页放不下：请删短一些或调小字号": "Text is too long to fit on this page: shorten it or reduce the font size",
    "目标页在选中的页面之内，位置未变化": "Target page is inside the selection — nothing moved",
    "页面已在目标位置，无需移动": "Pages are already there — nothing moved",
    "语言已切换为中文": "语言已切换为中文",
    "Language switched to English": "Language switched to English",
    "（没有翻译结果）": "(no translation result)",
    # 删除确认等其它
    "确定": "OK", "取消": "Cancel", "确定删除": "Delete",
    "此操作用于删除选中的页面": "This deletes the selected pages",
}

_DYN_CACHE = {}


def _ocr_sfx(s):
    return (s or "").replace("（OCR 识别）", " (OCR)")


def _tr_repl(text, lang_en=True):
    """把状态栏 / 菜单里的中文句子按规则换成英文。"""
    if LANG != "en" or not text:
        return text
    v = EN.get(text)
    if v is not None:
        return v
    for rx, fn in EN_PATTERNS:
        m = rx.match(text)
        if m:
            try:
                return fn(m)
            except Exception:
                return text
    return text


EN_PATTERNS = []


def _p(pattern, fn):
    EN_PATTERNS.append((re.compile("^" + pattern + "$"), fn))


_p(r"已打开 (\d+) 页：(.+)", lambda m: "Opened %s page(s): %s" % (m.group(1), m.group(2)))
_p(r"页面预览已(显示|隐藏)", lambda m: "Page preview " + ("shown" if m.group(1) == "显示" else "hidden"))
_p(r"选择方式：(.+)", lambda m: "Select mode: " + {
    "文字选择（竖杠光标，字符级选字）": "Text (I-beam cursor, character selection)",
    "框选（矩形取文字或图片）": "Box (drag a rectangle for text or image)",
}.get(m.group(1), m.group(1)))
_p(r"滚轮功能：(翻页|滚动).*",
   lambda m: "Mouse wheel: " + ("Flip — cross-page off" if m.group(1) == "翻页" else "Scroll — cross-page on"))
_p(r"已保存：(.+)", lambda m: "Saved: " + m.group(1))
_p(r"正在打印：第 (\d+) / (\d+) 份，第 (\d+) 页（总计 (\d+) 页）…",
   lambda m: "Printing: copy %s/%s, page %s (of %s total)…" % (m.group(1), m.group(2), m.group(3), m.group(4)))
_p(r"打印失败：(.+)", lambda m: "Print failed: " + m.group(1))
_p(r"已打印输出为 PDF：(.+)", lambda m: "Printed to PDF: " + m.group(1))
_p(r"已发送打印任务：(.+)（(\d+) 页 × (\d+) 份）",
   lambda m: "Print job sent: %s (%s page(s) × %s copies)" % (m.group(1), m.group(2), m.group(3)))
_p(r"已框选 (\d+) 字 —— 右键可复制文字或图片",
   lambda m: "Boxed %s chars — right-click to copy text or image" % m.group(1))
_p(r"已选 (\d+) 字 / (\d+) 行(.*?) —— 右键可复制或另存",
   lambda m: "Selected %s chars / %s lines%s — right-click to copy or save" % (m.group(1), m.group(2), _ocr_sfx(m.group(3))))
_p(r"已选 (\d+) 字 / (\d+) 行(（OCR 识别）)?",
   lambda m: "%s chars / %s lines selected%s" % (m.group(1), m.group(2), _ocr_sfx(m.group(3))))
_p(r"OCR 识别失败：(.+)", lambda m: "OCR failed: " + m.group(1))
_p(r"OCR 已识别 (\d+) 字 / (\d+) 行 —— 右键可复制、另存或翻译",
   lambda m: "OCR recognised %s chars / %s lines — right-click to copy, save or translate" % (m.group(1), m.group(2)))
_p(r"已复制文字 (\d+) 字到剪贴板", lambda m: "Copied %s chars to clipboard" % m.group(1))
_p(r"文字已保存：(.+)", lambda m: "Text saved: " + m.group(1))
_p(r"图片已保存（300 dpi）：(.+)", lambda m: "Image saved (300 dpi): " + m.group(1))
_p(r"整页图片已保存：(.+)", lambda m: "Page image saved: " + m.group(1))
_p(r"已复制整页文字 (\d+) 字(（OCR 识别）)?",
   lambda m: "Copied page text (%s chars)%s" % (m.group(1), (_ocr_sfx(m.group(2)) if m.group(2) else "")))
_p(r"本页没有文字层，OCR 识别失败：(.+)", lambda m: "This page has no text layer; OCR failed: " + m.group(1))
_p(r"已复制该图片到剪贴板（(.+)）", lambda m: "Image copied to clipboard (%s)" % {
    "原分辨率": "original resolution", "高清渲染": "high-res render", "按屏幕渲染": "screen render",
}.get(m.group(1), m.group(1)))
_p(r"原图已保存：(.+)", lambda m: "Original image saved: " + m.group(1))
_p(r"已撤销（还可撤销 (\d+) 步）", lambda m: "Undone (%s step(s) left)" % m.group(1))
_p(r"(\d+) 页已移动到第 (\d+) 位（Ctrl\+Z 可撤销）",
   lambda m: "%s page(s) moved to position %s (Ctrl+Z to undo)" % (m.group(1), m.group(2)))
_p(r"已将 (\d+) 页移动到第 (\d+) 页前（Ctrl\+Z 可撤销）",
   lambda m: "Moved %s page(s) before page %s (Ctrl+Z to undo)" % (m.group(1), m.group(2)))
_p(r"第 (\d+) 页旋转至 (\d+)°（Ctrl\+Z 可撤销）",
   lambda m: "Page %s rotated to %s° (Ctrl+Z to undo)" % (m.group(1), m.group(2)))
_p(r"已旋转 (\d+) 页（(向左|向右) 90°，Ctrl\+Z 可撤销）",
   lambda m: "Rotated %s page(s) %s 90° (Ctrl+Z to undo)" % (m.group(1), "left" if m.group(2) == "向左" else "right"))
_p(r"已复制 (\d+) 页（Ctrl\+Z 可撤销）", lambda m: "Duplicated %s page(s) (Ctrl+Z to undo)" % m.group(1))
_p(r"已删除 (\d+) 页（Ctrl\+Z 可撤销）", lambda m: "Deleted %s page(s) (Ctrl+Z to undo)" % m.group(1))
_p(r"已插入 (\d+) 页（Ctrl\+Z 可撤销）", lambda m: "Inserted %s page(s) (Ctrl+Z to undo)" % m.group(1))
_p(r"已载入当前文件夹的 (\d+) 张图片（当前为第 (\d+) 页）",
   lambda m: "Loaded %s images from this folder (now on page %s)" % (m.group(1), m.group(2)))
_p(r"已将 (\d+) 页插入到第 (\d+) 页前（Ctrl\+Z 可撤销）",
   lambda m: "Inserted %s page(s) before page %s (Ctrl+Z to undo)" % (m.group(1), m.group(2)))
_p(r"已在末尾追加 (\d+) 页（Ctrl\+Z 可撤销）",
   lambda m: "Appended %s page(s) at the end (Ctrl+Z to undo)" % m.group(1))
_p(r"翻译完成（(.+)）", lambda m: "Translated (%s)" % m.group(1))
_p(r"翻译失败（(.+)）：(.+)", lambda m: "Translation failed (%s): %s" % (m.group(1), tr(m.group(2))))
_p(r"翻译引擎：(.+)", lambda m: "Translation engine: " + m.group(1))
_p(r"译文已复制到剪贴板（(\d+) 字）", lambda m: "Translation copied to clipboard (%s chars)" % m.group(1))
_p(r"已修改第 (\d+) 页文字（Ctrl\+Z 可撤销）", lambda m: "Text on page %s edited (Ctrl+Z to undo)" % m.group(1))
_p(r"已在第 (\d+) 页添加文字（Ctrl\+Z 可撤销）", lambda m: "Text added on page %s (Ctrl+Z to undo)" % m.group(1))
_p(r"已删除第 (\d+) 页的一段文字（Ctrl\+Z 可撤销）", lambda m: "Deleted a text block on page %s (Ctrl+Z to undo)" % m.group(1))
_p(r"已更新第 (\d+) 页文字（(\d+) 处修改，Ctrl\+Z 可撤销）",
   lambda m: "Updated text on page %s (%s change(s), Ctrl+Z to undo)" % (m.group(1), m.group(2)))
_p(r"第 (\d+) 页", lambda m: "Page " + m.group(1))
_p(r"已选 (\d+) 页", lambda m: "%s page(s) selected" % m.group(1))


def tr(text):
    """界面语言翻译入口：中文环境原样返回，英文环境按词典 / 规则替换。"""
    if LANG != "en" or not text:
        return text
    return _tr_repl(text)


def _resource_path(name):
    base = getattr(sys, "_MEIPASS", None) or os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base, name)
TR_MAX_CHARS = 6000
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/126.0 Safari/537.36")
CONFIG_DIR = os.path.join(os.environ.get("APPDATA") or os.path.expanduser("~"), "PureReader")
CONFIG_FILE = os.path.join(CONFIG_DIR, "config.json")
CRASH_LOG = os.path.join(CONFIG_DIR, "crash.log")

def _desktop_dir():
    """系统「桌面」文件夹的真实路径（支持桌面被重定向到 OneDrive 等情况）。"""
    try:
        import uuid
        class GUID(ctypes.Structure):
            _fields_ = [("Data1", wintypes.DWORD), ("Data2", wintypes.WORD),
                        ("Data3", wintypes.WORD), ("Data4", ctypes.c_ubyte * 8)]
        u = uuid.UUID("{B4BFCC3A-DB2C-424C-B029-7FE99A87C641}")
        g = GUID(u.time_low, u.time_mid, u.time_hi_version,
                 (ctypes.c_ubyte * 8)(*u.bytes[8:]))
        path_ptr = ctypes.c_wchar_p()
        if ctypes.windll.shell32.SHGetKnownFolderPath(ctypes.byref(g), 0, None, ctypes.byref(path_ptr)) == 0:
            path = path_ptr.value
            ctypes.windll.ole32.CoTaskMemFree(path_ptr)
            if path and os.path.isdir(path):
                return path
    except Exception:
        pass
    d = os.path.join(os.path.expanduser("~"), "Desktop")
    return d if os.path.isdir(d) else os.path.expanduser("~")


def _documents_dir():
    """系统「我的文档 / Documents」文件夹的真实路径（支持被重定向到 OneDrive 等情况）。"""
    try:
        import uuid
        class GUID(ctypes.Structure):
            _fields_ = [("Data1", wintypes.DWORD), ("Data2", wintypes.WORD),
                        ("Data3", wintypes.WORD), ("Data4", ctypes.c_ubyte * 8)]
        u = uuid.UUID("{FDD39AD0-238F-46AF-ADB4-6C85480369C7}")
        g = GUID(u.time_low, u.time_mid, u.time_hi_version,
                 (ctypes.c_ubyte * 8)(*u.bytes[8:]))
        path_ptr = ctypes.c_wchar_p()
        if ctypes.windll.shell32.SHGetKnownFolderPath(ctypes.byref(g), 0, None, ctypes.byref(path_ptr)) == 0:
            path = path_ptr.value
            ctypes.windll.ole32.CoTaskMemFree(path_ptr)
            if path and os.path.isdir(path):
                return path
    except Exception:
        pass
    d = os.path.join(os.path.expanduser("~"), "Documents")
    return d if os.path.isdir(d) else os.path.expanduser("~")


def format_icon_dir():
    """返回程序目录旁的格式图标文件夹（PDF / DOCX / MD / TXT / 图片…）。
    这些图标不打包进 exe，避免程序体积变大；随程序目录的「格式图标」文件夹提供，
    可供 Windows 文件关联的 DefaultIcon 等外部用途引用。仅返回路径，不改注册表。"""
    base = (os.path.dirname(sys.executable) if getattr(sys, "frozen", False)
            else os.path.dirname(os.path.abspath(__file__)))
    for sub in ("格式图标", "format_icons"):
        p = os.path.join(base, sub)
        if os.path.isdir(p):
            return p
    return ""



# ---------------------------------------------------------------- 异常 / 闪退日志
def log_crash(prefix="", text=None):
    """把错误信息追加写入 %APPDATA%\\PureReader\\crash.log（写失败就静默忽略）。"""
    try:
        os.makedirs(CONFIG_DIR, exist_ok=True)
        if text is None:
            text = traceback.format_exc()
        with open(CRASH_LOG, "a", encoding="utf-8") as f:
            f.write("\n===== %s  %s  pid=%s  [%s] =====\n" % (time.strftime("%Y-%m-%d %H:%M:%S"), APP_TITLE, os.getpid(), prefix))
            f.write(text)
            if not text.endswith("\n"):
                f.write("\n")
    except Exception:
        pass


def install_crash_hooks():
    """尽量捕获各类崩溃并写日志：原生层 faulthandler + 未捕获异常 + 线程异常 + Tk 回调异常。"""
    try:
        import faulthandler
        os.makedirs(CONFIG_DIR, exist_ok=True)
        f = open(CRASH_LOG, "a", encoding="utf-8")
        f.write("\n----- 启动 %s  pid=%s  argv=%s  cwd=%s -----\n"
                % (time.strftime("%Y-%m-%d %H:%M:%S"), os.getpid(), sys.argv, os.getcwd()))
        f.flush()
        faulthandler.enable(file=f, all_threads=True)
        sys._crashlog_handle = f        # 保持文件对象存活
    except Exception:
        pass

    def _hook(exc_type, exc, tb):
        log_crash("Uncaught", "".join(traceback.format_exception(exc_type, exc, tb)))
        try:
            messagebox.showerror(APP_TITLE, "程序遇到错误：\n%s: %s\n\n详细信息已写入：\n%s"
                                 % (exc_type.__name__, exc, CRASH_LOG))
        except Exception:
            pass
    try:
        sys.excepthook = _hook
    except Exception:
        pass
    try:
        import threading as _th

        def _thook(args):
            log_crash("Thread %s" % getattr(getattr(args, "thread", None), "name", ""),
                      "".join(traceback.format_exception(args.exc_type, args.exc_value, args.exc_traceback)))
        _th.excepthook = _thook
    except Exception:
        pass


# ---------------------------------------------------------------- 剪贴板
def pix_to_dib(pix):
    """Pixmap -> Windows CF_DIB（24 位、4 字节对齐、自下而上）。"""
    if pix.alpha or pix.n != 3:
        pix = pymupdf.Pixmap(pymupdf.csRGB, pix, 0)
    w, h = pix.width, pix.height
    row = w * 3
    pad = (4 - row % 4) % 4
    samples = pix.samples
    out = bytearray()
    for y in range(h - 1, -1, -1):
        off = y * row
        seg = samples[off:off + row]
        bgr = bytearray(row)
        bgr[0::3] = seg[2::3]
        bgr[1::3] = seg[1::3]
        bgr[2::3] = seg[0::3]
        out += bgr
        if pad:
            out += b"\x00" * pad
    header = struct.pack("<IiiHHIIiiII", 40, w, h, 1, 24, 0, len(out), 0, 0, 0, 0)
    return header + bytes(out)


def copy_pix_to_clipboard(pix):
    data = pix_to_dib(pix)
    user32 = ctypes.windll.user32
    kernel32 = ctypes.windll.kernel32
    kernel32.GlobalAlloc.restype = ctypes.c_void_p
    kernel32.GlobalAlloc.argtypes = [ctypes.c_uint, ctypes.c_size_t]
    kernel32.GlobalLock.restype = ctypes.c_void_p
    kernel32.GlobalLock.argtypes = [ctypes.c_void_p]
    kernel32.GlobalUnlock.argtypes = [ctypes.c_void_p]
    user32.SetClipboardData.restype = ctypes.c_void_p
    user32.SetClipboardData.argtypes = [ctypes.c_uint, ctypes.c_void_p]

    GMEM_MOVEABLE, CF_DIB = 0x0002, 8
    if not user32.OpenClipboard(None):
        raise RuntimeError("无法打开剪贴板")
    try:
        user32.EmptyClipboard()
        h = kernel32.GlobalAlloc(GMEM_MOVEABLE, len(data))
        if not h:
            raise RuntimeError("剪贴板内存分配失败")
        ptr = kernel32.GlobalLock(h)
        ctypes.memmove(ptr, data, len(data))
        kernel32.GlobalUnlock(h)
        if not user32.SetClipboardData(CF_DIB, h):
            raise RuntimeError("写入剪贴板失败")
    finally:
        user32.CloseClipboard()


def win_popup_menu(hwnd, x, y, entries):
    """用 Win32 原生菜单弹出一个下拉/右键菜单（外观、圆角、阴影、悬停与系统菜单一致）。

    entries: [(文字, 快捷键, 命令号[, 是否可点])]，文字为 None 表示分隔线；
             快捷键会靠右对齐显示；不可点的项置灰。
    返回选中的命令号；点空白处或按 Esc 取消返回 0。
    """
    try:
        user32 = ctypes.windll.user32
        user32.CreatePopupMenu.restype = ctypes.c_void_p
        user32.AppendMenuW.restype = ctypes.c_int
        user32.AppendMenuW.argtypes = [ctypes.c_void_p, ctypes.c_uint,
                                       ctypes.c_size_t, ctypes.c_wchar_p]
        user32.TrackPopupMenuEx.restype = ctypes.c_int
        user32.TrackPopupMenuEx.argtypes = [ctypes.c_void_p, ctypes.c_uint, ctypes.c_int,
                                            ctypes.c_int, ctypes.c_void_p, ctypes.c_void_p]
        user32.DestroyMenu.argtypes = [ctypes.c_void_p]
        user32.SetForegroundWindow.argtypes = [ctypes.c_void_p]
        MF_SEPARATOR, MF_STRING, MF_GRAYED, MF_DISABLED = 0x0800, 0x0000, 0x0001, 0x0002
        TPM_RETURNCMD, TPM_RIGHTBUTTON = 0x0100, 0x0002
        hmenu = user32.CreatePopupMenu()
        if not hmenu:
            return 0
        try:
            for item in entries:
                text, accel, cid = item[0], item[1], item[2]
                enabled = item[3] if len(item) > 3 else True
                if text is None:
                    user32.AppendMenuW(hmenu, MF_SEPARATOR, 0, None)
                else:
                    label = "%s\t%s" % (text, accel) if accel else text
                    flags = MF_STRING if enabled else (MF_STRING | MF_DISABLED | MF_GRAYED)
                    user32.AppendMenuW(hmenu, flags, cid, label)
            user32.SetForegroundWindow(hwnd)
            return int(user32.TrackPopupMenuEx(hmenu, TPM_RETURNCMD | TPM_RIGHTBUTTON,
                                               int(x), int(y), hwnd, None))
        finally:
            user32.DestroyMenu(hmenu)
    except Exception:
        return 0


# ---------------------------------------------------------------- OCR（Windows 自带识别引擎，离线、零体积）
OCR_RENDER_SCALE = 2.5          # 页面先按约 180 dpi 渲染成图，再交给 Windows OCR
_CN_PUNCT = "，。、；：！？（）【】《》〈〉「」『』“”‘’…—～·"

_ocr_engine = None
_ocr_engine_tried = False


def _get_ocr_engine():
    """取 Windows 自带的 OCR 引擎：优先中文（中英文都能认），没有中文就退到其它可用语言。"""
    global _ocr_engine, _ocr_engine_tried
    if _ocr_engine_tried:
        return _ocr_engine
    _ocr_engine_tried = True
    try:
        from winrt.windows.media.ocr import OcrEngine
        from winrt.windows.globalization import Language
        try:
            tags = [l.language_tag for l in OcrEngine.available_recognizer_languages]
        except Exception:
            tags = []
        pick = None
        for want in ("zh-Hans-CN", "zh-Hans", "zh-CN"):
            for tag in tags:
                if tag.lower() == want.lower():
                    pick = tag
                    break
            if pick:
                break
        if pick is None:
            for tag in tags:
                if tag.lower().startswith("zh"):
                    pick = tag
                    break
        if pick is None and tags:
            pick = tags[0]
        if pick:
            _ocr_engine = OcrEngine.try_create_from_language(Language(pick))
        if _ocr_engine is None:
            _ocr_engine = OcrEngine.try_create_from_user_profile_languages()
    except Exception:
        _ocr_engine = None
    return _ocr_engine


def ocr_recognize_png(png_bytes):
    """识别一张 PNG 图片里的文字。返回 [[(文字, (x, y, w, h)), ...], ...]：按行分组的词及其像素坐标。
    引擎 / 语言包不可用时抛 RuntimeError（中文原因）。"""
    eng = _get_ocr_engine()
    if eng is None:
        raise RuntimeError("本机没有可用的 Windows OCR 识别语言（请在 设置→时间和语言→语言 里安装中文语言包）")
    import asyncio
    from winrt.windows.storage.streams import InMemoryRandomAccessStream, DataWriter
    from winrt.windows.graphics.imaging import BitmapDecoder

    async def run():
        stream = InMemoryRandomAccessStream()
        writer = DataWriter(stream)
        writer.write_bytes(png_bytes)
        await writer.store_async()
        stream.seek(0)
        dec = await BitmapDecoder.create_async(stream)
        bmp = await dec.get_software_bitmap_async()
        res = await eng.recognize_async(bmp)
        out = []
        for line in res.lines:
            words = []
            for wd in line.words:
                r = wd.bounding_rect
                words.append((str(wd.text), (float(r.x), float(r.y), float(r.width), float(r.height))))
            out.append(words)
        return out

    try:
        return asyncio.run(run())
    except Exception as exc:
        raise RuntimeError(str(exc) or type(exc).__name__)


# ---------------------------------------------------------------- 打印（Win32 GDI，直接驱动本机打印机）
class _DOCINFO(ctypes.Structure):
    _fields_ = [("cbSize", ctypes.c_int), ("lpszDocName", wintypes.LPCWSTR),
                ("lpszOutput", wintypes.LPCWSTR), ("lpszDatatype", wintypes.LPCWSTR),
                ("fwType", wintypes.DWORD)]


class _BITMAPINFO(ctypes.Structure):
    _fields_ = [("biSize", wintypes.DWORD), ("biWidth", wintypes.LONG),
                ("biHeight", wintypes.LONG), ("biPlanes", wintypes.WORD),
                ("biBitCount", wintypes.WORD), ("biCompression", wintypes.DWORD),
                ("biSizeImage", wintypes.DWORD), ("biXPelsPerMeter", wintypes.LONG),
                ("biYPelsPerMeter", wintypes.LONG), ("biClrUsed", wintypes.DWORD),
                ("biClrImportant", wintypes.DWORD)]


class _PRINTER_INFO_4(ctypes.Structure):
    _fields_ = [("pPrinterName", wintypes.LPWSTR), ("pServerName", wintypes.LPWSTR),
                ("Attributes", wintypes.DWORD)]


PRINT_DPI = 200.0


def list_printers():
    """返回 (本机可用打印机名列表, 默认打印机名或 "")。"""
    names, default = [], ""
    try:
        winspool = ctypes.WinDLL("winspool.drv", use_last_error=True)
        winspool.EnumPrintersW.argtypes = [wintypes.DWORD, wintypes.LPWSTR, wintypes.DWORD,
                                           ctypes.c_void_p, wintypes.DWORD,
                                           ctypes.POINTER(wintypes.DWORD),
                                           ctypes.POINTER(wintypes.DWORD)]
        winspool.EnumPrintersW.restype = wintypes.BOOL
        need, got = wintypes.DWORD(0), wintypes.DWORD(0)
        flags = 0x2 | 0x4           # PRINTER_ENUM_LOCAL | PRINTER_ENUM_CONNECTIONS
        winspool.EnumPrintersW(flags, None, 4, None, 0, ctypes.byref(need), ctypes.byref(got))
        if need.value:
            buf = ctypes.create_string_buffer(need.value)
            ok = winspool.EnumPrintersW(flags, None, 4, buf, need.value,
                                        ctypes.byref(need), ctypes.byref(got))
            if ok:
                arr = ctypes.cast(buf, ctypes.POINTER(_PRINTER_INFO_4))
                for i in range(got.value):
                    n = arr[i].pPrinterName
                    if n and n not in names:
                        names.append(n)
        size = wintypes.DWORD(512)
        dbuf = ctypes.create_unicode_buffer(512)
        if winspool.GetDefaultPrinterW(dbuf, ctypes.byref(size)):
            default = dbuf.value
    except Exception:
        pass
    return names, default


def _winspool():
    d = ctypes.WinDLL("winspool.drv", use_last_error=True)
    d.OpenPrinterW.restype = wintypes.BOOL
    d.OpenPrinterW.argtypes = [wintypes.LPCWSTR, ctypes.POINTER(ctypes.c_void_p), ctypes.c_void_p]
    d.ClosePrinter.restype = wintypes.BOOL
    d.ClosePrinter.argtypes = [ctypes.c_void_p]
    d.DocumentPropertiesW.restype = ctypes.c_long
    d.DocumentPropertiesW.argtypes = [wintypes.HWND, ctypes.c_void_p, wintypes.LPCWSTR,
                                      ctypes.c_void_p, ctypes.c_void_p, wintypes.DWORD]
    return d


# DEVMODEW 字段偏移（结构固定，64 位下也是这个布局）
_DM_FIELDS, _DM_ORIENT, _DM_PAPER, _DM_DUPLEX = 72, 76, 78, 94
DM_ORIENTATION = 0x00000001
DM_PAPERSIZE = 0x00000002
DM_DUPLEX = 0x00001000
DM_OUT_BUFFER, DM_IN_BUFFER, DM_IN_PROMPT = 0x2, 0x8, 0x4
DMDUP_SIMPLEX, DMDUP_VERTICAL, DMDUP_HORIZONTAL = 1, 2, 3


def get_printer_devmode(printer):
    """取打印机当前默认设置的 DEVMODE 字节串；失败返回 None。"""
    ws = _winspool()
    hp = ctypes.c_void_p()
    if not ws.OpenPrinterW(printer, ctypes.byref(hp), None):
        return None
    try:
        need = ws.DocumentPropertiesW(None, hp, printer, None, None, 0)
        if need <= 0:
            return None
        buf = ctypes.create_string_buffer(need)
        if ws.DocumentPropertiesW(None, hp, printer, buf, None, DM_OUT_BUFFER) < 0:
            return None
        return buf.raw
    finally:
        ws.ClosePrinter(hp)


def read_devmode_fields(dev):
    """从 DEVMODE 字节串里读 (方向, 纸张编号, 双面)。"""
    if not dev or len(dev) < 100:
        return None
    return (struct.unpack_from("<h", dev, _DM_ORIENT)[0],
            struct.unpack_from("<h", dev, _DM_PAPER)[0],
            struct.unpack_from("<h", dev, _DM_DUPLEX)[0])


def build_printer_devmode(printer, base_dev, orientation=None, paper_id=None, duplex=None):
    """以 base_dev 为底，覆盖方向/纸张/双面设置，再让驱动补全（返回新的 DEVMODE 字节串）。
    任何一步失败返回 None（调用方退回驱动默认值）。"""
    if not base_dev:
        return None
    ws = _winspool()
    hp = ctypes.c_void_p()
    if not ws.OpenPrinterW(printer, ctypes.byref(hp), None):
        return None
    try:
        size = len(base_dev)
        inbuf = ctypes.create_string_buffer(base_dev, size)
        fields = struct.unpack_from("<I", base_dev, _DM_FIELDS)[0]
        if orientation in (1, 2):
            struct.pack_into("<h", inbuf, _DM_ORIENT, orientation)
            fields |= DM_ORIENTATION
        if paper_id and paper_id > 0:
            struct.pack_into("<h", inbuf, _DM_PAPER, paper_id)
            fields |= DM_PAPERSIZE
        if duplex in (1, 2, 3):
            struct.pack_into("<h", inbuf, _DM_DUPLEX, duplex)
            fields |= DM_DUPLEX
        struct.pack_into("<I", inbuf, _DM_FIELDS, fields)
        outbuf = ctypes.create_string_buffer(size)
        rc = ws.DocumentPropertiesW(None, hp, printer, outbuf, inbuf, DM_IN_BUFFER | DM_OUT_BUFFER)
        if rc < 0:
            return None
        return outbuf.raw
    finally:
        ws.ClosePrinter(hp)


def show_printer_properties(printer, base_dev, hwnd=None):
    """弹出打印机原生的「打印首选项」属性窗口（Windows 系统对话框）。
    用户点确定返回新的 DEVMODE 字节串，取消返回 None。"""
    ws = _winspool()
    hp = ctypes.c_void_p()
    if not ws.OpenPrinterW(printer, ctypes.byref(hp), None):
        raise RuntimeError("无法打开打印机「%s」" % printer)
    try:
        size = len(base_dev) if base_dev else ws.DocumentPropertiesW(None, hp, printer, None, None, 0)
        if size <= 0:
            raise RuntimeError("无法读取打印机属性")
        buf = ctypes.create_string_buffer(size)
        if base_dev:
            ctypes.memmove(buf, base_dev, min(size, len(base_dev)))
        else:
            ws.DocumentPropertiesW(None, hp, printer, buf, None, DM_OUT_BUFFER)
        rc = ws.DocumentPropertiesW(hwnd or None, hp, printer, buf, buf,
                                    DM_IN_PROMPT | DM_IN_BUFFER | DM_OUT_BUFFER)
        if rc == 1:            # IDOK
            return buf.raw
        return None
    finally:
        ws.ClosePrinter(hp)


def list_printer_papers(printer):
    """查打印机支持的纸张：[{id, name, w_mm, h_mm}, ...]；失败返回空列表。"""
    try:
        ws = ctypes.WinDLL("winspool.drv", use_last_error=True)
        ws.DeviceCapabilitiesW.restype = ctypes.c_int
        ws.DeviceCapabilitiesW.argtypes = [wintypes.LPCWSTR, wintypes.LPCWSTR, wintypes.WORD,
                                           ctypes.c_void_p, ctypes.c_void_p]
        DC_PAPERS, DC_PAPERSIZE, DC_PAPERNAMES = 2, 3, 16
        n = ws.DeviceCapabilitiesW(printer, None, DC_PAPERS, None, None)
        if n <= 0 or n > 400:
            return []
        pbuf = ctypes.create_string_buffer(n * 2)
        nbuf = ctypes.create_string_buffer(n * 64 * 2)
        sbuf = ctypes.create_string_buffer(n * 8)
        if ws.DeviceCapabilitiesW(printer, None, DC_PAPERS, pbuf, None) != n:
            return []
        if ws.DeviceCapabilitiesW(printer, None, DC_PAPERNAMES, nbuf, None) != n:
            return []
        if ws.DeviceCapabilitiesW(printer, None, DC_PAPERSIZE, sbuf, None) != n:
            return []
        ids = (wintypes.WORD * n).from_buffer(pbuf)
        out = []
        for i in range(n):
            name = ctypes.wstring_at(ctypes.addressof(nbuf) + i * 128).strip()
            x, y = struct.unpack_from("<ii", sbuf.raw, i * 8)
            out.append({"id": int(ids[i]), "name": name or ("纸张 %d" % ids[i]),
                        "w_mm": x / 10.0, "h_mm": y / 10.0})
        return out
    except Exception:
        return []


def print_bitmaps_win32(printer, total, render_bgrx, title, output_path=None, on_progress=None,
                        options=None, devmode=None):
    """把页面位图逐页发给打印机。render_bgrx(k) 返回 (bgrx_bytes, w, h)，k 从 0 起；
    output_path 给 "Microsoft Print to PDF" 这类虚拟 PDF 打印机用时直接写到该文件。
    options: {"scale_mode": "fit"|"actual"|"custom", "scale_pct": 100}
      fit    适合页面（等比缩放居中）
      actual 实际大小（按纸张物理尺寸 100%）
      custom 自定义缩放（实际大小的百分比）
    devmode: 由 build_printer_devmode 组装好的 DEVMODE 字节串（含纸张/方向/双面）。
    失败抛 RuntimeError。"""
    gdi32 = ctypes.WinDLL("gdi32", use_last_error=True)
    HDC_ = wintypes.HDC
    gdi32.CreateDCW.restype = HDC_
    gdi32.CreateDCW.argtypes = [wintypes.LPCWSTR, wintypes.LPCWSTR, wintypes.LPCWSTR, ctypes.c_void_p]
    gdi32.StartDocW.restype = ctypes.c_int
    gdi32.StartDocW.argtypes = [HDC_, ctypes.POINTER(_DOCINFO)]
    gdi32.StartPage.restype = ctypes.c_int
    gdi32.StartPage.argtypes = [HDC_]
    gdi32.EndPage.restype = ctypes.c_int
    gdi32.EndPage.argtypes = [HDC_]
    gdi32.EndDoc.restype = ctypes.c_int
    gdi32.EndDoc.argtypes = [HDC_]
    gdi32.AbortDoc.restype = ctypes.c_int
    gdi32.AbortDoc.argtypes = [HDC_]
    gdi32.DeleteDC.restype = wintypes.BOOL
    gdi32.DeleteDC.argtypes = [HDC_]
    gdi32.GetDeviceCaps.restype = ctypes.c_int
    gdi32.GetDeviceCaps.argtypes = [HDC_, ctypes.c_int]
    gdi32.SetStretchBltMode.restype = ctypes.c_int
    gdi32.SetStretchBltMode.argtypes = [HDC_, ctypes.c_int]
    gdi32.StretchDIBits.restype = ctypes.c_int
    gdi32.StretchDIBits.argtypes = [HDC_, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int,
                                    ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int,
                                    ctypes.c_void_p, ctypes.POINTER(_BITMAPINFO),
                                    wintypes.UINT, wintypes.DWORD]

    dev_buf = None
    if devmode:
        dev_buf = ctypes.create_string_buffer(bytes(devmode), len(devmode))
    hdc = gdi32.CreateDCW("WINSPOOL", printer, None,
                          ctypes.cast(dev_buf, ctypes.c_void_p) if dev_buf else None)
    if not hdc:
        raise RuntimeError("无法打开打印机「%s」（错误 %d）" % (printer, ctypes.get_last_error()))
    try:
        HORZRES, VERTRES, PHYSX, PHYSY = 8, 10, 112, 113
        LOGPIXELSX, LOGPIXELSY = 88, 90
        pw = gdi32.GetDeviceCaps(hdc, HORZRES)
        ph = gdi32.GetDeviceCaps(hdc, VERTRES)
        offx = max(gdi32.GetDeviceCaps(hdc, PHYSX), 0)
        offy = max(gdi32.GetDeviceCaps(hdc, PHYSY), 0)
        if pw <= 0 or ph <= 0:
            raise RuntimeError("读不到打印机的纸张尺寸")
        mode = (options or {}).get("scale_mode", "fit")
        try:
            pct = float((options or {}).get("scale_pct", 100))
        except (TypeError, ValueError):
            pct = 100.0
        pct = max(1.0, min(1000.0, pct))
        lpx = gdi32.GetDeviceCaps(hdc, LOGPIXELSX) or 96
        lpy = gdi32.GetDeviceCaps(hdc, LOGPIXELSY) or 96
        doc = _DOCINFO()
        doc.cbSize = ctypes.sizeof(_DOCINFO)
        doc.lpszDocName = title or "PureReader"
        if output_path:
            doc.lpszOutput = output_path
            doc.lpszDatatype = "RAW"
        if gdi32.StartDocW(hdc, ctypes.byref(doc)) <= 0:
            raise RuntimeError("打印机拒绝了打印任务（错误 %d）" % ctypes.get_last_error())
        try:
            gdi32.SetStretchBltMode(hdc, 4)           # HALFTONE，缩小打印时图像更平滑
            for k in range(total):
                if on_progress:
                    on_progress(k, total)
                buf, bw, bh = render_bgrx(k)
                if gdi32.StartPage(hdc) <= 0:
                    raise RuntimeError("开始一页失败（错误 %d）" % ctypes.get_last_error())
                # 计算目标尺寸：适合页面 / 实际大小 / 自定义百分比，均居中到可打印区域
                if mode == "fit":
                    scale = min(pw / float(bw), ph / float(bh))
                    dw, dh = max(int(bw * scale), 1), max(int(bh * scale), 1)
                else:
                    k = pct / 100.0
                    dw = max(int(round(bw * (lpx / PRINT_DPI) * k)), 1)
                    dh = max(int(round(bh * (lpy / PRINT_DPI) * k)), 1)
                dx = offx + (pw - dw) // 2
                dy = offy + (ph - dh) // 2
                bmi = _BITMAPINFO()
                bmi.biSize = ctypes.sizeof(_BITMAPINFO)
                bmi.biWidth = bw
                bmi.biHeight = -bh                    # 负数 = 自上而下
                bmi.biPlanes = 1
                bmi.biBitCount = 32
                bmi.biCompression = 0                 # BI_RGB
                bmi.biSizeImage = len(buf)
                cbuf = ctypes.create_string_buffer(buf, len(buf))
                rc = gdi32.StretchDIBits(hdc, dx, dy, dw, dh, 0, 0, bw, bh,
                                         ctypes.cast(cbuf, ctypes.c_void_p),
                                         ctypes.byref(bmi), 0, 0x00CC0020)
                if rc <= 0 or gdi32.EndPage(hdc) <= 0:
                    raise RuntimeError("页面绘制失败（错误 %d）" % ctypes.get_last_error())
            if gdi32.EndDoc(hdc) <= 0:
                raise RuntimeError("结束打印任务失败（错误 %d）" % ctypes.get_last_error())
        except Exception:
            gdi32.AbortDoc(hdc)
            raise
    finally:
        gdi32.DeleteDC(hdc)


# ---------------------------------------------------------------- 联网翻译
class TranslateError(Exception):
    pass


LEGACY_CONFIG_FILE = os.path.join(
    os.environ.get("APPDATA") or os.path.expanduser("~"), "PDF reader Lite", "config.json")


def load_config():
    # 新的配置目录优先；首次升级到 PureReader 时沿用旧版 PDF reader Lite 的配置（语言/翻译引擎等）
    for path in (CONFIG_FILE, LEGACY_CONFIG_FILE):
        try:
            with open(path, encoding="utf-8") as f:
                data = json.load(f)
            if isinstance(data, dict):
                return data
        except Exception:
            continue
    return {}


def save_config(cfg):
    try:
        os.makedirs(CONFIG_DIR, exist_ok=True)
        with open(CONFIG_FILE, "w", encoding="utf-8") as f:
            json.dump(cfg, f, ensure_ascii=False, indent=2)
    except Exception:
        pass


def detect_translate_direction(text):
    """自动判断翻译方向：('zh', 'en') 中译英；('en', 'zh') 英译中。
    空内容，或夹带日文假名、韩文、俄文等其他语言（超过 15%）时返回 None（忽略）。"""
    cjk = latin = other = 0
    for ch in unicodedata.normalize("NFKC", text or ""):
        if not ch.isalpha():
            continue
        o = ord(ch)
        if (0x4E00 <= o <= 0x9FFF or 0x3400 <= o <= 0x4DBF
                or 0xF900 <= o <= 0xFAFF or 0x20000 <= o <= 0x2A6DF):
            cjk += 1
        elif ch.isascii():
            latin += 1
        else:
            try:
                name = unicodedata.name(ch)
            except ValueError:
                name = ""
            if "LATIN" in name:
                latin += 1
            elif "CJK" in name or "IDEOGRAPH" in name:
                cjk += 1
            else:
                other += 1
    total = cjk + latin + other
    if total == 0 or other > 0.15 * total:
        return None
    if cjk and latin:
        return ("zh", "en") if cjk >= latin * 0.6 else ("en", "zh")
    if cjk:
        return ("zh", "en")
    if latin:
        return ("en", "zh")
    return None


def _split_sentences(para):
    """把一段切成句子（保留标点与空格），仅用于分块，不改动文字本身。"""
    out, buf = [], ""
    n = len(para)
    for i, ch in enumerate(para):
        buf += ch
        nxt = para[i + 1] if i + 1 < n else ""
        if ch in "。！？!?；;…":
            out.append(buf)
            buf = ""
        elif ch == "." and (nxt == "" or nxt.isspace()):
            out.append(buf)       # 英文句号后跟空格才算句末，"3.14" 不会被切开
            buf = ""
    if buf:
        out.append(buf)
    return out


def _pack_chunks(parts, limit, size):
    """把句子按顺序装进不超过 limit 的块里；超长句子先在逗号处切，再硬切。"""
    chunks, cur = [], ""
    for part in parts:
        if not part.strip():
            continue
        if size(part) <= limit:
            pieces = [part]
        else:
            pieces = []
            for piece in re.split(r"(?<=[，,、：:])", part):
                while size(piece) > limit:
                    lo, hi = 1, len(piece)
                    while lo < hi:
                        mid = (lo + hi + 1) // 2
                        if size(piece[:mid]) <= limit:
                            lo = mid
                        else:
                            hi = mid - 1
                    pieces.append(piece[:lo])
                    piece = piece[lo:]
                if piece:
                    pieces.append(piece)
        for piece in pieces:
            if cur.strip() and size(cur + piece) > limit:
                chunks.append(cur.strip())
                cur = piece
            else:
                cur += piece
    if cur.strip():
        chunks.append(cur.strip())
    return chunks


def _translate_paragraphs(text, limit, size, fn, joiner, progress=None):
    """逐段翻译：段内按句子分块，小块译文按 joiner 拼回；段与段之间保留换行。"""
    paras = [p.strip() for p in (text or "").replace("\r\n", "\n").split("\n") if p.strip()]
    jobs = []
    for pi, para in enumerate(paras):
        for chunk in _pack_chunks(_split_sentences(para), limit, size):
            jobs.append((pi, chunk))
    total = len(jobs)
    got = {}
    for k, (pi, chunk) in enumerate(jobs):
        if progress:
            progress(k, total)
        got.setdefault(pi, []).append(fn(chunk).strip())
    return "\n".join(joiner.join(got[i]) for i in range(len(paras)))


def _http_text(url, data=None, headers=None, timeout=12):
    req = urllib.request.Request(url, data=data,
                                 headers=dict({"User-Agent": UA}, **(headers or {})))
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read()
    except urllib.error.HTTPError as exc:
        raise TranslateError("服务器返回 HTTP %s" % exc.code)
    except Exception as exc:
        reason = getattr(exc, "reason", None) or exc
        raise TranslateError("网络连接失败（%s）" % reason)
    return raw.decode("utf-8", "replace")


def _tr_mymemory(text, src, dst, progress=None):
    pair = "zh-CN|en" if src == "zh" else "en|zh-CN"

    def one(chunk):
        url = "https://api.mymemory.translated.net/get?" + urllib.parse.urlencode(
            {"q": chunk, "langpair": pair})
        body = _http_text(url, timeout=15)
        try:
            js = json.loads(body)
        except Exception:
            raise TranslateError("返回内容无法解析")
        out = str((js.get("responseData") or {}).get("translatedText") or "")
        if js.get("quotaFinished") or "MYMEMORY WARNING" in out.upper():
            raise TranslateError("MyMemory 今日免费额度已用完，请切换其他引擎")
        if str(js.get("responseStatus")) != "200":
            raise TranslateError(str(js.get("responseDetails") or "服务返回异常")[:60])
        return html.unescape(out)

    return _translate_paragraphs(text, 480, lambda s: len(s.encode("utf-8")), one,
                                 " " if dst == "en" else "", progress)


# ---- 谷歌翻译的出口探测
# 浏览器能翻墙、但 Python 走直连超时，最常见的原因是代理软件只接管了浏览器（或「系统代理」开关没开），
# 本地代理端口仍在本机监听。这里按「环境变量 → 注册表登记的代理 → 常见本地端口」找候选，
# 逐个试通，成功的那个记下来给后面的分块复用。
_GOOGLE_ROUTE = None
_GOOGLE_LOCAL_PORTS = (7890, 7897, 7891, 7892, 10808, 10809, 1080, 1081, 2080, 8889, 20171, 33210)


def _local_proxy_candidates():
    out = []
    try:
        env = urllib.request.getproxies()
        for k in ("https", "http"):
            v = env.get(k)
            if v:
                if "://" not in v:
                    v = "http://" + v
                if v not in out:
                    out.append(v)
    except Exception:
        pass
    try:
        import winreg
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER,
                            r"Software\Microsoft\Windows\CurrentVersion\Internet Settings") as key:
            server, _ = winreg.QueryValueEx(key, "ProxyServer")
        for part in str(server).split(";"):
            part = part.strip()
            if "=" in part:
                part = part.split("=", 1)[1].strip()
            if not part:
                continue
            if "://" not in part:
                part = "http://" + part
            if part not in out:
                out.append(part)
    except Exception:
        pass
    for port in _GOOGLE_LOCAL_PORTS:
        who = "http://127.0.0.1:%d" % port
        if who in out:
            continue
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(0.15)
            ok = s.connect_ex(("127.0.0.1", port)) == 0
            s.close()
        except Exception:
            ok = False
        if ok:
            out.append(who)
    return out


def _google_fetch(url, proxy, timeout):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    if proxy:
        opener = urllib.request.build_opener(urllib.request.ProxyHandler({"https": proxy, "http": proxy}))
    else:
        opener = urllib.request.build_opener()      # 默认：系统代理（若已开）/ 直连
    with opener.open(req, timeout=timeout) as resp:
        return resp.read().decode("utf-8", "replace")


def _google_get(url):
    """取谷歌翻译接口内容：探明能走通的出口（本地代理或直连），成功一次后记住。"""
    global _GOOGLE_ROUTE
    if _GOOGLE_ROUTE:
        try:
            return _google_fetch(url, _GOOGLE_ROUTE, 12)
        except Exception:
            _GOOGLE_ROUTE = None                    # 代理关了或网络变了：重新探测
    last = None
    for cand in _local_proxy_candidates():
        try:
            body = _google_fetch(url, cand, 6)
            _GOOGLE_ROUTE = cand
            return body
        except Exception as exc:
            last = exc
    try:
        body = _google_fetch(url, "", 8)
        _GOOGLE_ROUTE = ""
        return body
    except Exception as exc:
        last = exc
    reason = getattr(last, "reason", None) or last or "未知原因"
    if isinstance(reason, (socket.timeout, TimeoutError)) or "timed out" in str(reason).lower():
        reason_txt = "连接超时"
    else:
        reason_txt = str(reason) or type(last).__name__
    raise TranslateError("网络连接失败（%s）。谷歌翻译需要能连上 Google：如果开着代理软件，"
                         "请开启它的「系统代理」或 TUN 模式" % reason_txt)


def _tr_google(text, src, dst, progress=None):
    sl, tl = ("zh-CN", "en") if src == "zh" else ("en", "zh-CN")

    def one(chunk):
        url = "https://translate.googleapis.com/translate_a/single?" + urllib.parse.urlencode(
            {"client": "gtx", "sl": sl, "tl": tl, "dt": "t", "q": chunk})
        body = _google_get(url)
        try:
            data = json.loads(body)
            segs = data[0] or []
            out = html.unescape("".join(s[0] for s in segs if s and s[0]))
            return out.replace("\u200b", "").replace("\ufeff", "")   # 去掉谷歌夹带的零宽字符
        except Exception:
            raise TranslateError("返回内容无法解析")

    return _translate_paragraphs(text, 1500, len, one, " " if dst == "en" else "", progress)


def _tr_baidu(text, src, dst, progress=None, appid="", key=""):
    if not appid or not key:
        raise TranslateError("百度翻译需先点上方「密钥…」填入开放平台的 APPID 和密钥（个人认证后每月有5万字免费额度）")

    def one(chunk):
        salt = str(random.randint(32768, 65536))
        sign = hashlib.md5((appid + chunk + salt + key).encode("utf-8")).hexdigest()
        data = urllib.parse.urlencode({"q": chunk, "from": src, "to": dst, "appid": appid,
                                       "salt": salt, "sign": sign}).encode("utf-8")
        body = _http_text("https://fanyi-api.baidu.com/api/trans/vip/translate", data=data,
                          headers={"Content-Type": "application/x-www-form-urlencoded"}, timeout=12)
        try:
            js = json.loads(body)
        except Exception:
            raise TranslateError("返回内容无法解析")
        if js.get("error_code"):
            code = str(js.get("error_code"))
            hints = {"52003": "APPID 或密钥不正确", "54001": "签名错误（请检查密钥）",
                     "54003": "请求过于频繁，请稍后再试", "54004": "账户余额不足",
                     "54005": "长文本请求过于频繁", "58001": "不支持的语言方向",
                     "52001": "请求超时，请重试", "58002": "服务已关闭"}
            raise TranslateError(hints.get(code) or ("错误 %s：%s" % (code, js.get("error_msg", ""))))
        res = js.get("trans_result") or []
        if not res:
            raise TranslateError("没有返回翻译结果")
        return "\n".join(str(item.get("dst", "")) for item in res)

    return _translate_paragraphs(text, 1000, len, one, " " if dst == "en" else "", progress)


def translate_text(engine, text, src, dst, progress=None, baidu_cfg=None):
    if engine == "google":
        return _tr_google(text, src, dst, progress)
    if engine == "baidu":
        cfg = baidu_cfg or {}
        return _tr_baidu(text, src, dst, progress, cfg.get("baidu_appid", ""), cfg.get("baidu_key", ""))
    return _tr_mymemory(text, src, dst, progress)


def _engine_name(key):
    for k, name in TR_ENGINES:
        if k == key:
            if LANG == "en":
                return TR_ENGINE_EN.get(k, name)
            return name
    return key


# ---------------------------------------------------------------- 多格式文档（txt / md / docx / doc / 图片）
SUPPORTED_EXTS = (".pdf", ".txt", ".md", ".markdown", ".doc", ".docx", ".docm", ".ppt", ".pptx",
                  ".xlsx", ".xlsm", ".xls", ".xlsb", ".jpg", ".jpeg", ".bmp", ".png")
_FONT_DIR = os.path.join(os.environ.get("WINDIR", r"C:\Windows"), "Fonts")


def _find_ui_fonts():
    """找系统自带的中文字体（常规 / 粗体 / 等宽），供 Story 排版 HTML 用。返回文件名。"""
    cands = (("msyh.ttc", "msyhbd.ttc", "consola.ttf"),
             ("simsun.ttc", "simhei.ttf", "consola.ttf"),
             ("simhei.ttf", "simhei.ttf", "consola.ttf"))
    for reg, bold, mono in cands:
        rp = os.path.join(_FONT_DIR, reg)
        if os.path.exists(rp):
            bp = os.path.join(_FONT_DIR, bold)
            mp = os.path.join(_FONT_DIR, mono)
            return (reg, bold if os.path.exists(bp) else reg, mono if os.path.exists(mp) else reg)
    return None


_STORY_CSS = """
body { font-family: cjk; font-size: 10.5pt; line-height: 1.6; color: #1f2328; }
h1 { font-family: cjkb; font-size: 19pt; margin: 0 0 10pt 0; padding-bottom: 5pt; border-bottom: 1px solid #d0d7de; }
h2 { font-family: cjkb; font-size: 15.5pt; margin: 15pt 0 6pt 0; padding-bottom: 3pt; border-bottom: 1px solid #e4e8ec; }
h3 { font-family: cjkb; font-size: 13pt; margin: 12pt 0 5pt 0; }
h4, h5, h6 { font-family: cjkb; font-size: 11.5pt; margin: 10pt 0 4pt 0; }
p { margin: 0 0 7pt 0; }
b, strong { font-family: cjkb; font-weight: normal; }
em, i { font-style: italic; }
code { font-family: mono; font-size: 9.5pt; color: #b3261e; background-color: #f3f4f6; }
pre { font-family: mono; font-size: 9pt; margin: 6pt 0 9pt 0; padding: 8pt 10pt; background-color: #f6f8fa; border: 1px solid #e4e8ec; white-space: pre-wrap; }
ul, ol { margin: 3pt 0 8pt 0; padding-left: 22pt; }
li { margin: 0 0 3pt 0; }
blockquote { margin: 6pt 0 9pt 0; padding-left: 10pt; border-left: 3px solid #b8c0cc; color: #57606a; }
hr { border: 0; border-top: 1px solid #d0d7de; margin: 10pt 0; }
table { border-collapse: collapse; margin: 6pt 0 10pt 0; width: 100%; }
th, td { border: 1px solid #c9d1d9; padding: 4pt 6pt; font-size: 9.5pt; vertical-align: top; }
th { font-family: cjkb; background-color: #f2f4f7; }
a { color: #1f5fbf; }
del { color: #8a8f96; }
"""


def _html_to_pdf(html_str):
    """用 PyMuPDF 的 Story（HTML/CSS 排版引擎）把 HTML 排成 A4 PDF 文档。"""
    fonts = _find_ui_fonts()
    if fonts:
        reg, bold, mono = fonts
        css = ("@font-face{font-family:cjk;src:url(%s);}"
               "@font-face{font-family:cjkb;src:url(%s);}"
               "@font-face{font-family:mono;src:url(%s);}" % (reg, bold, mono)) + _STORY_CSS
        arch = pymupdf.Archive(_FONT_DIR)
    else:
        css = _STORY_CSS.replace("font-family: cjkb;", "").replace("font-family: cjk;", "").replace("font-family: mono;", "")
        arch = None
    try:
        story = pymupdf.Story(html=html_str, user_css=css, archive=arch)
    except Exception:
        story = pymupdf.Story(html=html_str, user_css=css)
    buf = io.BytesIO()
    writer = pymupdf.DocumentWriter(buf)
    mb = pymupdf.paper_rect("a4")
    where = mb + (54, 54, -54, -54)
    n = 0
    while n < 3000:
        dev = writer.begin_page(mb)
        try:
            more, _ = story.place(where)
        except Exception:
            more = False
        story.draw(dev)
        writer.end_page()
        n += 1
        if not more:
            break
    writer.close()
    doc = pymupdf.open("pdf", buf.getvalue())
    if doc.page_count == 0:
        doc.new_page(width=mb.width, height=mb.height)
    try:
        doc.subset_fonts()      # 只保留用到的字形，把内嵌字体从十几 MB 压到几十 KB
    except Exception:
        pass
    return doc


def _read_text_file(path):
    """读文本文件：自动识别 UTF-8 / UTF-16 / GB18030 / Big5。"""
    with open(path, "rb") as f:
        raw = f.read()
    if raw[:2] in (b"\xff\xfe", b"\xfe\xff"):
        try:
            return raw.decode("utf-16")
        except Exception:
            pass
    for enc in ("utf-8-sig", "gb18030", "big5"):
        try:
            return raw.decode(enc)
        except Exception:
            pass
    return raw.decode("utf-8", "replace")


# ---- Markdown → HTML
def _md_img(alt, url, base_dir):
    url = url.strip().strip("<>")
    if url.startswith("data:"):
        return "<img src='%s'>" % url
    if re.match(r"^https?://", url, re.I):
        return "<em>[image: %s]</em>" % html.escape(alt or url)
    p = urllib.parse.unquote(url)
    if p.lower().startswith("file:///"):
        p = p[8:]
    if not os.path.isabs(p):
        p = os.path.join(base_dir or ".", p)
    try:
        with open(p, "rb") as f:
            data = f.read()
        ext = os.path.splitext(p)[1].lower().lstrip(".")
        mime = {"jpg": "jpeg", "jpeg": "jpeg", "png": "png", "gif": "gif", "bmp": "bmp"}.get(ext)
        if mime is None and HAS_PIL:
            im = Image.open(io.BytesIO(data))
            if im.mode not in ("RGB", "L"):
                im = im.convert("RGB")
            b = io.BytesIO()
            im.save(b, format="PNG")
            data = b.getvalue()
            mime = "png"
        if mime is None:
            return "<em>[image: %s]</em>" % html.escape(alt or url)
        style = " style='max-width:100%'"
        if HAS_PIL:
            try:
                im = Image.open(io.BytesIO(data))
                wpt = im.width * 0.75
                if wpt > 470:
                    style = " style='width:470pt'"
                elif wpt < 40:
                    style = " style='width:%dpt'" % max(int(wpt), 24)
            except Exception:
                pass
        return "<img src='data:image/%s;base64,%s' alt='%s'%s>" % (
            mime, base64.b64encode(data).decode(), html.escape(alt or ""), style)
    except Exception:
        return "<em>[image: %s]</em>" % html.escape(alt or url)


def _md_inline(text, base_dir):
    """行内 Markdown：代码、图片、链接、粗体、斜体、删除线。"""
    out, pos = [], 0
    tokens = []
    for m in re.finditer(r"`([^`]+)`", text):
        tokens.append(("t", text[pos:m.start()]))
        tokens.append(("c", m.group(1)))
        pos = m.end()
    tokens.append(("t", text[pos:]))
    for kind, val in tokens:
        if kind == "c":
            out.append("<code>%s</code>" % html.escape(val))
            continue
        s = html.escape(val, quote=False)
        s = re.sub(r"!\[([^\]]*)\]\(([^)]+)\)",
                   lambda m: _md_img(m.group(1), m.group(2), base_dir), s)
        s = re.sub(r"\[([^\]]+)\]\(([^)\s]+)(?:\s+&quot;[^&]*&quot;)?\)", r'<a href="\2">\1</a>', s)
        s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
        s = re.sub(r"__(.+?)__", r"<strong>\1</strong>", s)
        s = re.sub(r"(?<!\*)\*(?!\s)(.+?)(?<!\s)\*(?!\*)", r"<em>\1</em>", s)
        s = re.sub(r"(?<![A-Za-z0-9_])_(?!\s)(.+?)(?<!\s)_(?![A-Za-z0-9_])", r"<em>\1</em>", s)
        s = re.sub(r"~~(.+?)~~", r"<del>\1</del>", s)
        out.append(s)
    return "".join(out)


def _split_table_row(s):
    s = s.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|"):
        s = s[:-1]
    return [c.strip() for c in s.split("|")]


def _md_to_html(md, base_dir=None):
    """基础 Markdown 排版：标题、段落、粗斜体、行内代码、代码块、引用、列表、表格、分隔线、图片、链接。"""
    md = (md or "").replace("\r\n", "\n").replace("\r", "\n").replace("\t", "    ")
    lines = md.split("\n")
    n = len(lines)
    out = []
    para = []

    def flush_para():
        if para:
            txt = " ".join(x.strip() for x in para)
            out.append("<p>%s</p>" % _md_inline(txt, base_dir))
            para.clear()

    i = 0
    while i < n:
        line = lines[i]
        s = line.strip()
        # 围栏代码块
        if s.startswith("```") or s.startswith("~~~"):
            flush_para()
            fence = s[:3]
            i += 1
            code = []
            while i < n and not lines[i].strip().startswith(fence):
                code.append(lines[i])
                i += 1
            i += 1
            out.append("<pre>%s</pre>" % html.escape("\n".join(code)))
            continue
        if not s:
            flush_para()
            i += 1
            continue
        # 分隔线
        if re.match(r"^([-*_])(\s*\1){2,}\s*$", s):
            flush_para()
            out.append("<hr>")
            i += 1
            continue
        # 标题
        m = re.match(r"^(#{1,6})\s+(.*?)\s*#*\s*$", s)
        if m:
            flush_para()
            lv = len(m.group(1))
            out.append("<h%d>%s</h%d>" % (lv, _md_inline(m.group(2), base_dir), lv))
            i += 1
            continue
        # 表格（表头 + 分隔行 |---|---|）
        if "|" in s and i + 1 < n and re.match(r"^\s*\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)*\|?\s*$", lines[i + 1]) \
                and "-" in lines[i + 1]:
            flush_para()
            heads = _split_table_row(s)
            i += 2
            rows = []
            while i < n and "|" in lines[i] and lines[i].strip():
                rows.append(_split_table_row(lines[i]))
                i += 1
            t = ["<table><tr>"]
            t += ["<th>%s</th>" % _md_inline(c, base_dir) for c in heads]
            t.append("</tr>")
            for r in rows:
                t.append("<tr>")
                t += ["<td>%s</td>" % _md_inline(c, base_dir) for c in r]
                t.append("</tr>")
            t.append("</table>")
            out.append("".join(t))
            continue
        # 引用
        if s.startswith(">"):
            flush_para()
            bq = []
            while i < n and lines[i].strip().startswith(">"):
                bq.append(re.sub(r"^\s*>\s?", "", lines[i]))
                i += 1
            out.append("<blockquote>%s</blockquote>" % _md_to_html("\n".join(bq), base_dir))
            continue
        # 列表（- * + 或 1. 1)）
        if re.match(r"^\s*([-*+]|\d+[.)])\s+", line):
            flush_para()
            ordered = bool(re.match(r"^\s*\d+[.)]\s+", line))
            items = []
            while i < n:
                mm = re.match(r"^\s*([-*+]|\d+[.)])\s+(.*)$", lines[i])
                if not mm:
                    # 列表项的缩进续行
                    if items and lines[i].strip() and lines[i].startswith(("    ", "  ")):
                        items[-1] = items[-1][:-5] + " " + _md_inline(lines[i].strip(), base_dir) + "</li>"
                        i += 1
                        continue
                    break
                items.append("<li>%s</li>" % _md_inline(mm.group(2), base_dir))
                i += 1
            tag = "ol" if ordered else "ul"
            out.append("<%s>%s</%s>" % (tag, "".join(items), tag))
            continue
        para.append(line)
        i += 1
    flush_para()
    return "\n".join(out)


# ---- DOCX → HTML（不依赖 Word / python-docx：直接读 OOXML）
_NS_W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
_NS_A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
_NS_R = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"
_NS_WP = "{http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing}"


def _docx_img_html(node, z, rels):
    out = []
    for blip in node.iter(_NS_A + "blip"):
        rid = blip.get(_NS_R + "embed") or blip.get(_NS_R + "link")
        tgt = (rels.get(rid) or "").replace("\\", "/")
        if not tgt:
            continue
        zname = tgt.lstrip("/") if tgt.startswith("/") else ("word/" + tgt.lstrip("./"))
        try:
            data = z.read(zname)
            ext = os.path.splitext(zname)[1].lower().lstrip(".")
            mime = {"jpg": "jpeg", "jpeg": "jpeg", "png": "png", "gif": "gif", "bmp": "bmp"}.get(ext)
            if mime is None and HAS_PIL:
                im = Image.open(io.BytesIO(data))
                if im.mode not in ("RGB", "L"):
                    im = im.convert("RGB")
                b = io.BytesIO()
                im.save(b, format="PNG")
                data = b.getvalue()
                mime = "png"
            if mime is None:
                continue
            style = ""
            ext_el = node.find(".//" + _NS_WP + "extent")
            if ext_el is not None:
                try:
                    wpt = int(ext_el.get("cx")) / 12700.0
                    wpt = min(max(wpt, 24.0), 480.0)
                    style = " style='width:%.1fpt'" % wpt
                except Exception:
                    pass
            out.append("<img src='data:image/%s;base64,%s'%s>" % (
                mime, base64.b64encode(data).decode(), style))
        except Exception:
            pass
    return "".join(out)


def _docx_run_html(r, z, rels):
    rPr = r.find(_NS_W + "rPr")
    bold = italic = strike = False
    if rPr is not None:
        b = rPr.find(_NS_W + "b")
        if b is not None and b.get(_NS_W + "val") not in ("0", "false", "off"):
            bold = True
        i_el = rPr.find(_NS_W + "i")
        if i_el is not None and i_el.get(_NS_W + "val") not in ("0", "false", "off"):
            italic = True
        strike = (rPr.find(_NS_W + "strike") is not None or rPr.find(_NS_W + "dstrike") is not None)
    parts = []
    for ch in r:
        tag = ch.tag
        if tag == _NS_W + "t":
            parts.append(html.escape(ch.text or ""))
        elif tag == _NS_W + "tab":
            parts.append("&nbsp;&nbsp;&nbsp;&nbsp;")
        elif tag == _NS_W + "br":
            parts.append("<br>")
        elif tag == _NS_W + "drawing" or tag == _NS_W + "pict":
            parts.append(_docx_img_html(ch, z, rels))
    s = "".join(parts)
    if not s:
        return ""
    if strike:
        s = "<del>%s</del>" % s
    if italic:
        s = "<em>%s</em>" % s
    if bold:
        s = "<strong>%s</strong>" % s
    return s


def _docx_para_html(p, z, rels):
    pPr = p.find(_NS_W + "pPr")
    style = ""
    outline = None
    has_num = False
    if pPr is not None:
        ps = pPr.find(_NS_W + "pStyle")
        if ps is not None:
            style = (ps.get(_NS_W + "val") or "").strip()
            if style.lower().replace(" ", "").startswith("list"):
                has_num = True      # 用“列表段落”样式实现的列表（numPr 不在段落上）
        ol = pPr.find(_NS_W + "outlineLvl")
        if ol is not None:
            try:
                outline = int(ol.get(_NS_W + "val"))
            except Exception:
                outline = None
        has_num = pPr.find(_NS_W + "numPr") is not None
    parts = []
    for child in p:
        if child.tag == _NS_W + "r":
            parts.append(_docx_run_html(child, z, rels))
        elif child.tag == _NS_W + "hyperlink":
            for r in child.findall(_NS_W + "r"):
                parts.append(_docx_run_html(r, z, rels))
        elif child.tag == _NS_W + "sdt":
            c = child.find(_NS_W + "sdtContent")
            if c is not None:
                for r in c.iter(_NS_W + "r"):
                    parts.append(_docx_run_html(r, z, rels))
    body = "".join(parts).strip()
    if not body:
        return ""
    st = style.lower().replace(" ", "")
    level = 0
    if st in ("title", "标题"):
        level = 1
    else:
        m = re.match(r"^(?:heading|标题)(\d)$", st)
        if m:
            level = int(m.group(1))
        elif outline is not None and 0 <= outline <= 5:
            level = outline + 1
    if level:
        return "<h%d>%s</h%d>" % (level, body, level)
    if has_num:
        return "<ul><li>%s</li></ul>" % body
    return "<p>%s</p>" % body


def _docx_tbl_html(tbl, z, rels):
    rows = []
    for tr in tbl.findall(_NS_W + "tr"):
        cells = []
        for tc in tr.findall(_NS_W + "tc"):
            inner = []
            for ch in tc:
                if ch.tag == _NS_W + "p":
                    inner.append(_docx_para_html(ch, z, rels))
                elif ch.tag == _NS_W + "tbl":
                    inner.append(_docx_tbl_html(ch, z, rels))
            cells.append("<td>%s</td>" % "".join(inner))
        if cells:
            rows.append("<tr>" + "".join(cells) + "</tr>")
    return "<table>%s</table>" % "".join(rows)


def _docx_walk(container, z, rels, out):
    for ch in container:
        if ch.tag == _NS_W + "p":
            out.append(_docx_para_html(ch, z, rels))
        elif ch.tag == _NS_W + "tbl":
            out.append(_docx_tbl_html(ch, z, rels))
        elif ch.tag == _NS_W + "sdt":
            c = ch.find(_NS_W + "sdtContent")
            if c is not None:
                _docx_walk(c, z, rels, out)


def _docx_to_html(path):
    try:
        with zipfile.ZipFile(path) as z:
            docroot = ET.fromstring(z.read("word/document.xml"))
            rels = {}
            try:
                rroot = ET.fromstring(z.read("word/_rels/document.xml.rels"))
                for rel in rroot:
                    rid = rel.get("Id")
                    if rid:
                        rels[rid] = rel.get("Target") or ""
            except Exception:
                pass
            body = docroot.find(_NS_W + "body")
            out = []
            if body is not None:
                _docx_walk(body, z, rels, out)
            return "\n".join(x for x in out if x)
    except Exception as exc:
        raise RuntimeError(L("不是有效的 .docx 文档或已损坏：%s" % exc, "Not a valid .docx file or corrupted: %s" % exc))


def _doc_to_pdf_via_word(path):
    """旧版 .doc：借本机安装的 Microsoft Word 转成 PDF 再读（没有 Word 返回 None）。"""
    if os.name != "nt":
        return None
    tmp = os.path.join(tempfile.gettempdir(), "purereader_%d_%d.pdf" % (os.getpid(), int(time.time() * 1000)))

    def q(s):
        return s.replace("'", "''")

    script = ("$ErrorActionPreference='Stop';"
              "$w=New-Object -ComObject Word.Application;$w.Visible=$false;$w.DisplayAlerts=0;"
              "try{$d=$w.Documents.Open('%s',$false,$true);$d.ExportAsFixedFormat('%s',17);$d.Close($false)}"
              "finally{$w.Quit()}" % (q(os.path.abspath(path)), q(tmp)))
    try:
        subprocess.run(["powershell", "-NoProfile", "-NonInteractive", "-Command", script],
                       creationflags=0x08000000, timeout=150,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if os.path.exists(tmp) and os.path.getsize(tmp) > 0:
            with open(tmp, "rb") as f:
                data = f.read()
            return pymupdf.open("pdf", data)
    except Exception:
        pass
    finally:
        try:
            if os.path.exists(tmp):
                os.remove(tmp)
        except OSError:
            pass
    return None


# ================================================================ PPTX 原生静态渲染（快速）
from PIL import Image, ImageDraw, ImageFont

try:
    from pptx import Presentation
except Exception:  # pragma: no cover
    Presentation = None

A_NS = "http://schemas.openxmlformats.org/drawingml/2006/main"
P_NS = "http://schemas.openxmlformats.org/presentationml/2006/main"
R_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"


def _q(ns, tag):
    return "{%s}%s" % (ns, tag)


def _local(el):
    try:
        return el.tag.split("}")[-1]
    except Exception:
        return ""


def _hex_rgb(s):
    s = (s or "").strip().lstrip("#")
    if len(s) == 8:  # ARGB
        s = s[2:]
    if len(s) != 6:
        return None
    try:
        return (int(s[0:2], 16), int(s[2:4], 16), int(s[4:6], 16))
    except ValueError:
        return None


PRESET_COLORS = {
    "black": "000000", "white": "FFFFFF", "red": "FF0000", "green": "008000",
    "blue": "0000FF", "yellow": "FFFF00", "gray": "808080", "grey": "808080",
    "orange": "FFA500", "purple": "800080", "cyan": "00FFFF", "magenta": "FF00FF",
}

# ---- 字体映射（Windows 自带字体；优先粗体/常规两套） ----
FONT_DIR = os.path.join(os.environ.get("WINDIR", r"C:\Windows"), "Fonts")
FONT_MAP = {
    "calibri": ("calibri.ttf", "calibrib.ttf"),
    "calibri light": ("calibril.ttf", "calibri.ttf"),
    "arial": ("arial.ttf", "arialbd.ttf"),
    "arial narrow": ("arialn.ttf", "arialnb.ttf"),
    "times new roman": ("times.ttf", "timesbd.ttf"),
    "georgia": ("georgia.ttf", "georgiab.ttf"),
    "cambria": ("cambria.ttc", "cambriab.ttf"),
    "segoe ui": ("segoeui.ttf", "segoeuib.ttf"),
    "segoe ui semibold": ("seguisb.ttf", "seguisb.ttf"),
    "segoe ui light": ("segoeuil.ttf", "segoeuil.ttf"),
    "consolas": ("consola.ttf", "consolab.ttf"),
    "courier new": ("cour.ttf", "courbd.ttf"),
    "verdana": ("verdana.ttf", "verdanab.ttf"),
    "tahoma": ("tahoma.ttf", "tahomabd.ttf"),
    "trebuchet ms": ("trebuc.ttf", "trebucbd.ttf"),
    "microsoft yahei": ("msyh.ttc", "msyhbd.ttc"),
    "微软雅黑": ("msyh.ttc", "msyhbd.ttc"),
    "microsoft yahei ui": ("msyh.ttc", "msyhbd.ttc"),
    "dengxian": ("deng.ttf", "dengb.ttf"),
    "等线": ("deng.ttf", "dengb.ttf"),
    "simsun": ("simsun.ttc", "simsun.ttc"),
    "宋体": ("simsun.ttc", "simsun.ttc"),
    "nsimsun": ("simsun.ttc", "simsun.ttc"),
    "simhei": ("simhei.ttf", "simhei.ttf"),
    "黑体": ("simhei.ttf", "simhei.ttf"),
    "kaiti": ("simkai.ttf", "simkai.ttf"),
    "楷体": ("simkai.ttf", "simkai.ttf"),
    "fangsong": ("simfang.ttf", "simfang.ttf"),
    "仿宋": ("simfang.ttf", "simfang.ttf"),
}
FONT_CACHE = {}
FONT_PATH_CACHE = {}
_WIN_FONT_NAMES = None


def _win_font_names():
    """读取本机已安装字体名称 → 字体文件名（含第三方/中文/新版 Office 字体），
    让直接阅读 PPTX 时尽可能用上文件指定且本机已安装的字体。"""
    global _WIN_FONT_NAMES
    if _WIN_FONT_NAMES is not None:
        return _WIN_FONT_NAMES
    out = {}
    try:
        import winreg
        sub = r"SOFTWARE\Microsoft\Windows NT\CurrentVersion\Fonts"
        for root in (winreg.HKEY_LOCAL_MACHINE, winreg.HKEY_CURRENT_USER):
            try:
                k = winreg.OpenKey(root, sub)
            except OSError:
                continue
            try:
                i = 0
                while True:
                    try:
                        disp, val, _typ = winreg.EnumValue(k, i)
                    except OSError:
                        break
                    i += 1
                    if not isinstance(val, str):
                        continue
                    base = re.sub(r"\s*\((TrueType|OpenType|All res|VGA res|Type 1)\)\s*$",
                                  "", disp, flags=re.I)
                    for nm in re.split(r"\s*&\s*", base):
                        nm = nm.strip().lower()
                        if nm and nm not in out:
                            out[nm] = val
            finally:
                try:
                    winreg.CloseKey(k)
                except Exception:
                    pass
    except Exception:
        pass
    _WIN_FONT_NAMES = out
    return out


def _font_path(name, bold=False, italic=False):
    key = ((name or "").strip().lower(), bool(bold), bool(italic))
    if key in FONT_PATH_CACHE:
        return FONT_PATH_CACHE[key]
    fn = FONT_MAP.get(key[0])
    path = None
    if fn:
        cand = fn[1 if bold else 0]
        p = os.path.join(FONT_DIR, cand)
        if os.path.exists(p):
            path = p
        else:
            p = os.path.join(FONT_DIR, fn[0])
            if os.path.exists(p):
                path = p
    if path is None:
        # 查 Windows 字体注册表：支持任意已安装字体（如 Aptos / 思源黑体 / 自定义中文字体）
        win = _win_font_names()
        suffix_groups = []
        if bold and italic:
            suffix_groups = [" bold italic", " italic", " bold", ""]
        elif bold:
            suffix_groups = [" bold", " semibold", " black", " heavy", " demi", ""]
        elif italic:
            suffix_groups = [" italic", " oblique", ""]
        else:
            suffix_groups = ["", " regular"]
        for suf in suffix_groups:
            val = win.get(key[0] + suf)
            if not val:
                continue
            p = os.path.join(FONT_DIR, os.path.basename(val))
            if os.path.exists(p):
                path = p
                break
    if path is None:
        # 未知字体：中文名/中文字体回退微软雅黑，西文字体回退 Arial
        nm = key[0]
        is_cjk_name = (any(ord(ch) > 127 for ch in nm)
                       or any(k in nm for k in ("hei", "song", "kai", "ming", "yahei", "deng",
                                                 "fang", "yuan", "source han", "noto sans cjk")))
        cands = (("msyhbd.ttc", "msyh.ttc") if bold else ("msyh.ttc",)) if is_cjk_name else \
                (("arialbd.ttf", "arial.ttf") if bold else ("arial.ttf",))
        for cand in cands:
            p = os.path.join(FONT_DIR, cand)
            if os.path.exists(p):
                path = p
                break
    FONT_PATH_CACHE[key] = path
    return path


def _get_font(name, px, bold=False, italic=False):
    px = max(1, int(round(px)))
    key = (name, px, bool(bold), bool(italic))
    f = FONT_CACHE.get(key)
    if f is not None:
        return f
    path = _font_path(name, bold, italic)
    try:
        if path and path.lower().endswith(".ttc"):
            f = ImageFont.truetype(path, px, index=0)
        elif path:
            f = ImageFont.truetype(path, px)
        else:
            f = ImageFont.load_default()
    except Exception:
        try:
            f = ImageFont.load_default()
        except Exception:
            f = None
    FONT_CACHE[key] = f
    return f


class PPTXRenderError(Exception):
    pass


_CJK_RE = re.compile(r"[\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff\u3040-\u30ff\uac00-\ud7af]")


def _has_cjk(text):
    return bool(_CJK_RE.search(text or ""))


def _apply_lum(rgb, el):
    """应用 DrawingML 颜色变换（alpha 单独处理）：lumMod/lumOff/tint/shade 近似。"""
    r, g, b = [c / 255.0 for c in rgb]
    for ch in el:
        ln = _local(ch)
        try:
            val = int(ch.get("val", "0")) / 100000.0
        except ValueError:
            continue
        if ln == "lumMod":
            r, g, b = r * val, g * val, b * val
        elif ln == "lumOff":
            r, g, b = r + val, g + val, b + val
        elif ln == "tint":
            r = r + (1 - r) * (1 - val)
            g = g + (1 - g) * (1 - val)
            b = b + (1 - b) * (1 - val)
        elif ln == "shade":
            r, g, b = r * val, g * val, b * val
    return tuple(max(0, min(255, int(round(c * 255)))) for c in (r, g, b))


def _color_from_el(el, ctx, default=None):
    """把 <a:srgbClr>/<a:schemeClr>/<a:sysClr>/<a:prstClr> 元素解析成 (r,g,b,a)。"""
    if el is None:
        return default
    rgb = None
    alpha = 255
    for ch in el.iter():
        if _local(ch) == "alpha":
            try:
                alpha = max(0, min(255, int(round(int(ch.get("val", "100000")) * 255 / 100000.0))))
            except ValueError:
                pass
    ln = _local(el)
    if ln == "srgbClr":
        rgb = _hex_rgb(el.get("val"))
    elif ln == "schemeClr":
        val = el.get("val") or ""
        rgb = ctx.scheme_color(val)
    elif ln == "sysClr":
        rgb = _hex_rgb(el.get("lastClr")) or _hex_rgb(el.get("val"))
    elif ln == "prstClr":
        rgb = _hex_rgb(PRESET_COLORS.get((el.get("val") or "").lower(), ""))
    elif ln == "scrgbClr":
        try:
            rgb = tuple(int(round(int(el.get(k, "0")) / 100000.0 * 255)) for k in ("r", "g", "b"))
        except ValueError:
            rgb = None
    if rgb is None:
        return default
    rgb = _apply_lum(rgb, el)
    return (rgb[0], rgb[1], rgb[2], alpha)


def _color_of_format(cf, ctx, default=None):
    """python-pptx ColorFormat -> (r,g,b,a)。"""
    if cf is None:
        return default
    x = None
    try:
        x = cf._color._xClr
    except Exception:
        x = None
    if x is not None:
        got = _color_from_el(x, ctx, None)
        if got is not None:
            return got
    try:
        if cf.type is not None and int(cf.type) == 1:  # RGB
            rgb = tuple(cf.rgb)
            return (rgb[0], rgb[1], rgb[2], 255)
    except Exception:
        pass
    try:
        tc = cf.theme_color
        if tc is not None and int(tc) != 0:
            rgb = ctx.theme_enum_rgb(int(tc))
            if rgb:
                return (rgb[0], rgb[1], rgb[2], 255)
    except Exception:
        pass
    return default


def _fill_spec(fill, ctx):
    """返回 ('solid', rgba) / ('grad', [(pos, rgba)...], angle) / ('picture', None) / None。"""
    try:
        t = fill.type
    except Exception:
        return None
    if t is None:
        return None
    try:
        ti = int(t)
    except Exception:
        ti = 0
    if ti == 1:  # SOLID
        c = _color_of_format(getattr(fill, "fore_color", None), ctx, None)
        return ("solid", c) if c else None
    if ti == 3:  # GRADIENT
        stops = []
        try:
            for st in fill.gradient_stops:
                c = _color_of_format(st.color, ctx, None)
                if c:
                    stops.append((float(st.position), c))
        except Exception:
            stops = []
        try:
            angle = float(fill.gradient_angle or 0.0)
        except Exception:
            angle = 0.0
        if stops:
            return ("grad", sorted(stops, key=lambda x: x[0]), angle)
        c = _color_of_format(getattr(fill, "fore_color", None), ctx, None)
        return ("solid", c) if c else None
    if ti == 6:  # PICTURE
        return ("picture", None)
    return None


def _gradient_rgba(size, spec):
    """按渐变规格生成一张 RGBA 小图（再放大）。angle 为度，0=左到右，90=上到下。"""
    _, stops, angle = spec
    if not stops:
        return Image.new("RGBA", size, (255, 255, 255, 255))
    w, h = size
    if w <= 0 or h <= 0:
        return Image.new("RGBA", (1, 1), (0, 0, 0, 0))
    # 用 1D 渐变沿角度方向投影
    rad = math.radians(angle)
    dx, dy = math.cos(rad), math.sin(rad)
    # 采样足够的分辨率
    sw, sh = max(2, min(w, 512)), max(2, min(h, 512))
    img = Image.new("RGBA", (sw, sh))
    px = img.load()
    # 投影范围：[-0.5..0.5] 归一化
    span = abs(dx) * (sw - 1) + abs(dy) * (sh - 1)
    if span <= 0:
        span = 1.0
    # 投影起点偏移（负方向）
    xoff = -min(0.0, dx) * (sw - 1)
    yoff = -min(0.0, dy) * (sh - 1)

    def sample(t):
        t = max(0.0, min(1.0, t))
        if t <= stops[0][0]:
            return stops[0][1]
        for k in range(1, len(stops)):
            p0, c0 = stops[k - 1]
            p1, c1 = stops[k]
            if t <= p1:
                f = 0.0 if p1 == p0 else (t - p0) / (p1 - p0)
                return tuple(int(round(c0[j] + (c1[j] - c0[j]) * f)) for j in range(4))
        return stops[-1][1]

    for y in range(sh):
        for x in range(sw):
            t = ((x * dx + y * dy) - (xoff * dx + yoff * dy)) / span
            px[x, y] = sample(t)
    if (sw, sh) != (w, h):
        img = img.resize((w, h), Image.Resampling.BILINEAR)
    return img


def _shape_mask(w, h, prst, adj=None):
    """生成形状的灰度蒙版（L 模式）。"""
    w, h = max(1, int(w)), max(1, int(h))
    m = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(m)
    prst = (prst or "rect").lower()
    if prst in ("roundrect", "round2same", "roundrectcallout"):
        a = 0.16667 if adj is None else max(0.0, min(0.5, float(adj)))
        rad = int(round(min(w, h) * a))
        d.rounded_rectangle([0, 0, w - 1, h - 1], radius=rad, fill=255)
    elif prst in ("ellipse", "circle", "oval"):
        d.ellipse([0, 0, w - 1, h - 1], fill=255)
    elif prst in ("diamond",):
        d.polygon([(w / 2, 0), (w, h / 2), (w / 2, h), (0, h / 2)], fill=255)
    elif prst in ("triangle", "rtriangle"):
        d.polygon([(0, h), (w / 2, 0), (w, h)] if prst == "triangle" else [(0, 0), (0, h), (w, h)], fill=255)
    elif prst in ("parallelogram",):
        f = 0.25
        d.polygon([(w * f, 0), (w, 0), (w * (1 - f), h), (0, h)], fill=255)
    elif prst in ("trapezoid",):
        f = 0.25
        d.polygon([(w * f, 0), (w * (1 - f), 0), (w, h), (0, h)], fill=255)
    elif prst in ("pentagon", "homeplate"):
        d.polygon([(w * 0.5, 0), (w, h * 0.38), (w * 0.82, h), (w * 0.18, h), (0, h * 0.38)], fill=255)
    elif prst in ("hexagon",):
        f = 0.25
        d.polygon([(w * f, 0), (w * (1 - f), 0), (w, h / 2), (w * (1 - f), h), (w * f, h), (0, h / 2)], fill=255)
    elif prst in ("star5",):
        pts = []
        cx, cy, R, r = w / 2, h / 2, min(w, h) / 2, min(w, h) / 5
        for i in range(10):
            ang = -math.pi / 2 + i * math.pi / 5
            rr = R if i % 2 == 0 else r
            pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
        d.polygon(pts, fill=255)
    elif prst in ("plus", "cross"):
        t = min(w, h) * 0.28
        d.rectangle([w / 2 - t / 2, 0, w / 2 + t / 2, h], fill=255)
        d.rectangle([0, h / 2 - t / 2, w, h / 2 + t / 2], fill=255)
    elif prst in ("rightarrow", "leftarrow", "uparrow", "downarrow", "notchedrightarrow", "chevron"):
        shaft = h * 0.28
        head = w * 0.35
        if prst in ("uparrow", "downarrow"):
            shaft, head = w * 0.28, h * 0.35
            pts = [(w / 2, 0), (w, head), (w / 2 + shaft / 2, head), (w / 2 + shaft / 2, h),
                   (w / 2 - shaft / 2, h), (w / 2 - shaft / 2, head), (0, head)]
            if prst == "downarrow":
                pts = [(x, h - y) for x, y in pts]
        else:
            pts = [(0, h / 2 - shaft / 2), (w - head, h / 2 - shaft / 2), (w - head, 0),
                   (w, h / 2), (w - head, h), (w - head, h / 2 + shaft / 2), (0, h / 2 + shaft / 2)]
            if prst == "leftarrow":
                pts = [(w - x, y) for x, y in pts]
        d.polygon(pts, fill=255)
    elif prst in ("chevron",):
        f = 0.25
        d.polygon([(0, 0), (w * (1 - f), 0), (w, h / 2), (w * (1 - f), h), (0, h), (w * f, h / 2)], fill=255)
    elif prst in ("octagon",):
        f = 0.29
        d.polygon([(w * f, 0), (w * (1 - f), 0), (w, h * f), (w, h * (1 - f)),
                   (w * (1 - f), h), (w * f, h), (0, h * (1 - f)), (0, h * f)], fill=255)
    elif prst in ("line", "straightconnector1", "bentconnector3", "curvedconnector3"):
        d.rectangle([0, 0, w - 1, h - 1], fill=0)
    else:
        d.rectangle([0, 0, w - 1, h - 1], fill=255)
    return m


class PPTXRenderer(object):
    OUTPUT_LONG_SIDE = 1920
    SUPERSAMPLE = 2

    def __init__(self, path):
        if Presentation is None:
            raise PPTXRenderError("python-pptx not installed")
        self.path = path
        self.prs = Presentation(path)
        self.slide_w_emu = int(self.prs.slide_width or 9144000)
        self.slide_h_emu = int(self.prs.slide_height or 6858000)
        self.slide_w_pt = self.slide_w_emu / 12700.0
        self.slide_h_pt = self.slide_h_emu / 12700.0
        self._load_theme()
        long_side = max(self.slide_w_pt, self.slide_h_pt)
        self.output_scale = self.OUTPUT_LONG_SIDE / max(long_side, 1.0)   # px per pt（最终输出）
        self.S = self.output_scale * self.SUPERSAMPLE                     # px per pt（绘制时）
        self.W = max(1, int(round(self.slide_w_pt * self.S)))
        self.H = max(1, int(round(self.slide_h_pt * self.S)))
        self.emu_scale = self.S / 12700.0                                # EMU -> px（1 pt = 12700 EMU）
        self.text_boxes = []      # [(text, x_pt, y_pt_baseline, size_pt, bold)]

    # ---- 主题 ----
    def _load_theme(self):
        self.scheme = {
            "dk1": (0, 0, 0), "lt1": (255, 255, 255), "dk2": (31, 73, 125), "lt2": (238, 238, 238),
            "accent1": (68, 114, 196), "accent2": (237, 125, 49), "accent3": (165, 165, 165),
            "accent4": (255, 192, 0), "accent5": (91, 155, 213), "accent6": (112, 173, 71),
            "hlink": (5, 99, 193), "folHlink": (149, 79, 114),
        }
        self.clr_map = {"bg1": "lt1", "tx1": "dk1", "bg2": "lt2", "tx2": "dk2",
                        "accent1": "accent1", "accent2": "accent2", "accent3": "accent3",
                        "accent4": "accent4", "accent5": "accent5", "accent6": "accent6",
                        "hlink": "hlink", "folHlink": "folHlink"}
        self.font_major = ("Calibri Light", "Calibri Light")
        self.font_minor = ("Calibri", "Calibri")
        try:
            master = self.prs.slide_masters[0]
        except Exception:
            return
        # clrMap 在 slideMaster 根节点下
        try:
            cm = master.element.find(_q(P_NS, "clrMap"))
            if cm is None:
                cm = master.element.find(".//" + _q(P_NS, "clrMap"))
            if cm is not None:
                for k, v in cm.attrib.items():
                    self.clr_map[k] = v
        except Exception:
            pass
        # 找主题 XML（通过关系）
        theme_blob = None
        try:
            for rel in master.part.rels.values():
                if str(rel.reltype).endswith("/theme") and not rel.is_external:
                    theme_blob = rel.target_part.blob
                    break
        except Exception:
            theme_blob = None
        if not theme_blob:
            try:
                with __import__("zipfile").ZipFile(self.path) as z:
                    names = [n for n in z.namelist() if n.startswith("ppt/theme/") and n.endswith(".xml")]
                    if names:
                        theme_blob = z.read(names[0])
            except Exception:
                theme_blob = None
        if not theme_blob:
            return
        try:
            from lxml import etree
            root = etree.fromstring(theme_blob)
        except Exception:
            return
        cs = root.find(".//" + _q(A_NS, "clrScheme"))
        if cs is not None:
            for ch in cs:
                key = _local(ch)
                if not key:
                    continue
                for col in ch:
                    c = _color_from_el(col, self, None)
                    if c:
                        self.scheme[key] = (c[0], c[1], c[2])
                        break
        fs = root.find(".//" + _q(A_NS, "fontScheme"))
        if fs is not None:
            for kind, attr in (("majorFont", "font_major"), ("minorFont", "font_minor")):
                el = fs.find(_q(A_NS, kind))
                if el is None:
                    continue
                latin = el.find(_q(A_NS, "latin"))
                ea = el.find(_q(A_NS, "ea"))
                lat = latin.get("typeface") if latin is not None else None
                eaf = ea.get("typeface") if ea is not None else None
                if lat or eaf:
                    setattr(self, attr, (lat or eaf, eaf or lat))

    def scheme_color(self, val):
        val = val or ""
        if val == "phClr":
            return (0, 0, 0)
        key = self.clr_map.get(val, val)
        return self.scheme.get(key, self.scheme.get(val, (0, 0, 0)))

    def theme_enum_rgb(self, v):
        mapping = {1: "dk1", 2: "lt1", 3: "dk2", 4: "lt2", 5: "accent1", 6: "accent2",
                   7: "accent3", 8: "accent4", 9: "accent5", 10: "accent6",
                   11: "hlink", 12: "folHlink", 13: "tx1", 14: "bg1", 15: "tx2", 16: "bg2"}
        k = mapping.get(v)
        if k == "tx1":
            return self.scheme.get(self.clr_map.get("tx1", "dk1"))
        if k == "bg1":
            return self.scheme.get(self.clr_map.get("bg1", "lt1"))
        if k == "tx2":
            return self.scheme.get(self.clr_map.get("tx2", "dk2"))
        if k == "bg2":
            return self.scheme.get(self.clr_map.get("bg2", "lt2"))
        return self.scheme.get(k) if k else None

    # ---- 颜色/填充/描边 ----
    def _fill_of(self, shape):
        try:
            fill = shape.fill
        except Exception:
            return None
        return _fill_spec(fill, self)

    def _line_of(self, shape):
        """返回 (rgba, width_px) 或 None。显式 noFill 视为无描边；缺省时按主题样式 accent1。"""
        el = getattr(shape, "_element", None)
        spPr = None
        try:
            spPr = el.find(_q(P_NS, "spPr"))
        except Exception:
            spPr = None
        ln = spPr.find(_q(A_NS, "ln")) if spPr is not None else None
        col = None
        width_emu = None
        if ln is not None:
            width_emu = ln.get("w")
            if ln.find(_q(A_NS, "noFill")) is not None:
                return None
            if ln.find(_q(A_NS, "solidFill")) is not None:
                for ch in ln.iter():
                    if _local(ch) in ("srgbClr", "schemeClr", "sysClr", "prstClr"):
                        col = _color_from_el(ch, self, None)
                        break
            elif ln.find(_q(A_NS, "gradFill")) is not None:
                for ch in ln.iter():
                    if _local(ch) in ("srgbClr", "schemeClr"):
                        col = _color_from_el(ch, self, None)
                        break
        style_has_ln = False
        try:
            style_has_ln = el.find(".//" + _q(P_NS, "style")) is not None and \
                el.find(".//" + _q(A_NS, "lnRef")) is not None
        except Exception:
            pass
        if col is None:
            if ln is not None and width_emu is None and not style_has_ln:
                return None
            if not style_has_ln and ln is None:
                return None
            # 主题样式线：取 lnRef 的颜色（通常 accent1），按 idx 粗略映射粗细
            col = None
            try:
                lnref = el.find(".//" + _q(A_NS, "lnRef"))
                if lnref is not None:
                    for ch in lnref:
                        if _local(ch) in ("srgbClr", "schemeClr", "sysClr", "prstClr"):
                            col = _color_from_el(ch, self, None)
                            break
                    if col is None:
                        col = (self.scheme.get("accent1", (68, 114, 196)) + (255,))
            except Exception:
                pass
            if col is None:
                return None
        w_px = 1.0
        if width_emu is not None:
            try:
                w_px = max(1.0, float(width_emu) * self.emu_scale)
            except ValueError:
                w_px = 1.0
        else:
            # 主题线默认约 0.75~1pt
            w_px = max(1.0, 0.75 * self.S)
        return (col, w_px)

    # ---- 几何 ----
    def _xfrm(self, shape):
        x = int(getattr(shape, "left", 0) or 0)
        y = int(getattr(shape, "top", 0) or 0)
        w = int(getattr(shape, "width", 0) or 0)
        h = int(getattr(shape, "height", 0) or 0)
        rot = float(getattr(shape, "rotation", 0.0) or 0.0)
        return x, y, w, h, rot

    # ---- 文本排版 ----
    def _para_default_style(self, para, shape, default_font_pt):
        """返回 (size_pt, bold, italic, underline, color, font_name) 从段落默认与形状样式中读取。"""
        size = None
        bold = None
        italic = None
        underline = False
        color = None
        fname = None
        # 段落 defRPr / lstStyle
        try:
            pPr = para._p.find(_q(A_NS, "pPr"))
            if pPr is not None:
                d = pPr.find(_q(A_NS, "defRPr"))
                if d is not None:
                    if d.get("sz"):
                        size = int(d.get("sz")) / 100.0
                    if d.get("b") is not None:
                        bold = d.get("b") in ("1", "true")
                    if d.get("i") is not None:
                        italic = d.get("i") in ("1", "true")
                    if d.get("u") and d.get("u") != "none":
                        underline = True
                    for ch in d:
                        ln = _local(ch)
                        if ln in ("solidFill", "gradFill"):
                            for c2 in ch.iter():
                                if _local(c2) in ("srgbClr", "schemeClr", "sysClr", "prstClr"):
                                    color = _color_from_el(c2, self, None)
                                    break
                            if color:
                                break
                        elif ln == "latin":
                            fname = ch.get("typeface")
        except Exception:
            pass
        # 形状 style/fontRef
        style_font_color = None
        style_font_name = None
        try:
            fref = shape._element.find(".//" + _q(A_NS, "fontRef"))
            if fref is not None:
                for ch in fref:
                    if _local(ch) in ("srgbClr", "schemeClr", "sysClr", "prstClr"):
                        style_font_color = _color_from_el(ch, self, None)
                        break
                # 主题字族
                idx = fref.get("idx") or ""
                lat, ea = self.font_minor if idx.startswith("minor") else self.font_major
                style_font_name = ea if _has_cjk("".join(r.text or "" for r in para.runs)) else lat
        except Exception:
            pass
        if fname is None:
            fname = style_font_name
        if color is None:
            color = style_font_color
        return size, bold, italic, underline, color, fname

    def _run_style(self, run, para, shape, default_font_pt):
        dsize, dbold, dital, dunder, dcolor, dfname = self._para_default_style(para, shape, default_font_pt)
        size = run.font.size.pt if run.font.size is not None else None
        if size is None:
            size = dsize if dsize is not None else default_font_pt
        bold = run.font.bold if run.font.bold is not None else (dbold if dbold is not None else False)
        italic = run.font.italic if run.font.italic is not None else (dital if dital is not None else False)
        underline = bool(run.font.underline) if run.font.underline is not None else dunder
        color = None
        try:
            cf = run.font.color
            if cf.type is not None:
                color = _color_of_format(cf, self, None)
        except Exception:
            color = None
        if color is None:
            color = dcolor
        if color is None:
            # 默认正文色：tx1
            color = self.theme_enum_rgb(13) + (255,) if self.theme_enum_rgb(13) else (0, 0, 0, 255)
        fname = run.font.name or dfname
        if not fname:
            fname = (self.font_minor[1] if _has_cjk(run.text) else self.font_minor[0])
        elif _has_cjk(run.text) and not run.font.name:
            fname = self.font_minor[1]
        return {
            "size": float(size), "bold": bool(bold), "italic": bool(italic),
            "underline": underline, "color": color, "font": fname,
        }

    def _tokenize(self, text):
        # 拉丁单词整体换行；CJK 每字可断行；空白单独成 token
        out = []
        for part in re.findall(r"[A-Za-z0-9_\-'’.,:;!?%&/+*#@=<>\[\](){}]+|\s+|.", text or "", re.S):
            out.append(part)
        return out

    def _layout_paragraph(self, para, shape, default_font_pt, max_w_px):
        """返回 (lines, line_h_px, align, space_before_px, space_after_px, line_spacing_mult)
        lines: [[(text, font, color, underline, width_px, size_pt, baseline_offset), ...]]"""
        runs = list(para.runs)
        styles = [self._run_style(r, para, shape, default_font_pt) for r in runs]
        # 空段落
        if not runs:
            try:
                end_r = para.end_paragraph_run
                if end_r is not None and getattr(end_r, "text", ""):
                    pass
            except Exception:
                pass
            size = default_font_pt
            try:
                if para.font.size is not None:
                    size = para.font.size.pt
            except Exception:
                pass
            f = _get_font("Microsoft YaHei", size * self.S, False)
            return ([[[("", f, None, False, 0.0, size, 0)]]], size * self.S * 1.2, "left", 0.0, 0.0, 1.0)
        # 行距
        ls = para.line_spacing
        if isinstance(ls, (int, float)):
            mult = float(ls)
        elif ls is not None:
            try:
                mult = None
                exact_pt = float(ls.pt) if hasattr(ls, "pt") else None
            except Exception:
                mult = 1.0
                exact_pt = None
        else:
            mult = None
            exact_pt = None
        # 对齐
        align = "left"
        try:
            from pptx.enum.text import PP_ALIGN
            al = para.alignment
            if al is not None:
                if al in (PP_ALIGN.CENTER,):
                    align = "center"
                elif al in (PP_ALIGN.RIGHT,):
                    align = "right"
                elif al in (PP_ALIGN.JUSTIFY, PP_ALIGN.DISTRIBUTE):
                    align = "justify"
        except Exception:
            pass
        # 构建 tokens
        tokens = []
        cjk_font_names = ("microsoft yahei", "微软雅黑", "microsoft yahei ui", "dengxian", "等线",
                          "simsun", "宋体", "nsimsun", "simhei", "黑体", "kaiti", "楷体",
                          "fangsong", "仿宋", "宋体", "新宋体")
        for ri, r in enumerate(runs):
            st = styles[ri]
            fname = st["font"] or "Calibri"
            f_latin = _get_font(fname, st["size"] * self.S, st["bold"], st["italic"])
            need_cjk = _has_cjk(r.text or "")
            use_cjk_font = need_cjk and not any(k in fname.lower() for k in cjk_font_names)
            f_cjk = _get_font("Microsoft YaHei", st["size"] * self.S, st["bold"], st["italic"]) if use_cjk_font else f_latin
            for tok in self._tokenize(r.text or ""):
                if tok == "":
                    continue
                f = f_cjk if (use_cjk_font and _has_cjk(tok)) else f_latin
                try:
                    tw = f.getlength(tok)
                except Exception:
                    tw = len(tok) * st["size"] * self.S * 0.6
                tokens.append((tok, st, f, tw))
        lines = []
        cur = []
        cur_w = 0.0
        max_w = max(max_w_px, 4.0)

        def flush():
            nonlocal cur, cur_w
            if cur:
                lines.append(cur)
            cur = []
            cur_w = 0.0

        for tok, st, f, tw in tokens:
            if tok.isspace():
                # 行首空格丢弃；行尾保留
                if cur:
                    if cur_w + tw <= max_w + 0.5:
                        cur.append([tok, f, st["color"], st["underline"], tw, st["size"], 0])
                        cur_w += tw
                continue
            if cur and cur_w + tw > max_w + 0.5:
                flush()
            if tw > max_w and len(tok) > 1:
                # 超长单词按字符硬切
                buf = ""
                for ch in tok:
                    try:
                        cw = f.getlength(buf + ch)
                    except Exception:
                        cw = len(buf + ch) * st["size"] * self.S * 0.6
                    if buf and cw > max_w:
                        cur.append([buf, f, st["color"], st["underline"], cw - (cw - f.getlength(ch) if False else 0), st["size"], 0])
                        # 重新精确计算宽度
                        try:
                            cur[-1][4] = f.getlength(buf)
                        except Exception:
                            pass
                        flush()
                        buf = ch
                    else:
                        buf += ch
                if buf:
                    try:
                        bw = f.getlength(buf)
                    except Exception:
                        bw = len(buf) * st["size"] * self.S * 0.6
                    cur.append([buf, f, st["color"], st["underline"], bw, st["size"], 0])
                    cur_w = bw
            else:
                cur.append([tok, f, st["color"], st["underline"], tw, st["size"], 0])
                cur_w += tw
        flush()
        if not lines:
            lines = [[]]
        # 计算行高（取该行最大字号）
        line_sizes = []
        for ln in lines:
            mx = max([it[5] for it in ln] or [default_font_pt])
            line_sizes.append(mx)
        max_size = max(line_sizes) if line_sizes else default_font_pt
        if mult is None:
            try:
                mult = 1.2 if exact_pt is None else exact_pt / max(max_size, 1.0)
            except Exception:
                mult = 1.2
            if exact_pt is not None:
                line_h_base = exact_pt * self.S
            else:
                line_h_base = None
        else:
            line_h_base = None
        line_hs = []
        for mx in line_sizes:
            if line_h_base is not None:
                line_hs.append(line_h_base)
            elif isinstance(ls, (int, float)):
                line_hs.append(mx * self.S * 1.2 * float(ls))
            else:
                line_hs.append(mx * self.S * 1.2)
        sb = sa = 0.0
        try:
            sb = float(para.space_before.pt) * self.S if para.space_before is not None else 0.0
            sa = float(para.space_after.pt) * self.S if para.space_after is not None else 0.0
        except Exception:
            pass
        return lines, line_hs, align, sb, sa

    def _draw_text_frame(self, frame, layer, box_x, box_y, box_w, box_h, shape,
                         default_font_pt=18.0, default_color=None, record=True,
                         align_override=None, vertical_override=None, origin=None):
        """在 RGBA layer 的 (box_x, box_y, box_w, box_h) 区域绘制文本框内容。返回实际占用高度。"""
        if frame is None:
            return 0.0
        try:
            ml = frame.margin_left
            mr = frame.margin_right
            mt = frame.margin_top
            mb = frame.margin_bottom
        except Exception:
            ml = mr = 91440
            mt = mb = 45720
        lx = box_x + int((ml or 0) * self.emu_scale)
        rx = box_x + box_w - int((mr or 0) * self.emu_scale)
        ty = box_y + int((mt or 0) * self.emu_scale)
        by = box_y + box_h - int((mb or 0) * self.emu_scale)
        max_w = max(4, rx - lx)
        max_h = max(4, by - ty)

        # 收集段落排版
        paras = []
        total_h = 0.0
        try:
            plist = list(frame.paragraphs)
        except Exception:
            plist = []
        for para in plist:
            lines, line_hs, align, sb, sa = self._layout_paragraph(para, shape, default_font_pt, max_w)
            ph = sb + sum(line_hs) + sa
            paras.append((lines, line_hs, align, sb, sa, ph))
            total_h += ph
        if not paras:
            return 0.0

        # 垂直锚定
        anchor = None
        try:
            anchor = frame.vertical_anchor
        except Exception:
            anchor = None
        va = "top"
        if vertical_override:
            va = vertical_override
        elif anchor is not None:
            try:
                from pptx.enum.text import MSO_ANCHOR
                if anchor == MSO_ANCHOR.MIDDLE:
                    va = "middle"
                elif anchor == MSO_ANCHOR.BOTTOM:
                    va = "bottom"
            except Exception:
                pass
        y = ty
        if va == "middle":
            y = ty + max(0.0, (max_h - total_h) / 2.0)
        elif va == "bottom":
            y = by - total_h

        d = ImageDraw.Draw(layer)
        for lines, line_hs, align, sb, sa, ph in paras:
            y += sb
            for ln, lh in zip(lines, line_hs):
                # 收集该行总宽
                line_w = sum(it[4] for it in ln)
                al = align_override or align
                if al == "center":
                    x = lx + max(0.0, (max_w - line_w) / 2.0)
                elif al == "right":
                    x = rx - line_w
                elif al == "justify":
                    x = lx
                else:
                    x = lx
                # 计算基线位置：用该行最高字体的 ascent
                if ln:
                    mx_size = max([it[5] for it in ln] or [default_font_pt])
                    f0 = ln[0][1]
                    try:
                        asc, desc = f0.getmetrics()
                        base = y + min(lh * 0.86, max(asc, mx_size * self.S * 0.9))
                    except Exception:
                        base = y + lh * 0.8
                else:
                    mx_size = default_font_pt
                    base = y + lh * 0.8
                full_line_text = []
                first_x_pt = None
                for (tok, f, color, underline, tw, size_pt, _bo) in ln:
                    col = color or default_color or (0, 0, 0, 255)
                    try:
                        d.text((x, base), tok, font=f, fill=col, anchor="ls")
                    except Exception:
                        try:
                            d.text((x, y), tok, font=f, fill=col)
                        except Exception:
                            pass
                    if underline and tok.strip():
                        try:
                            asc, desc = f.getmetrics()
                            d.line([(x, base + max(1, size_pt * self.S * 0.12)),
                                    (x + tw, base + max(1, size_pt * self.S * 0.12))],
                                   fill=col, width=max(1, int(round(size_pt * self.S * 0.05))))
                        except Exception:
                            pass
                    full_line_text.append(tok)
                    x += tw
                txt = "".join(full_line_text).strip()
                if record and txt:
                    # 记录隐形文本层位置（页面 pt 坐标；origin 为 layer 左上角在页面中的像素坐标）
                    ox, oy = origin if origin is not None else (0, 0)
                    self.text_boxes.append({
                        "text": txt,
                        "x": (ox + lx) / self.S,
                        "y": (oy + base) / self.S,
                        "size": max(mx_size * 0.85, 4.0),
                        "bold": False,
                    })
                y += lh
            y += sa
        return total_h

    def _text_frame_defaults(self, shape):
        """占位符/默认字号近似。"""
        size = 18.0
        try:
            if getattr(shape, "is_placeholder", False):
                ph = shape.placeholder_format
                t = str(ph.type).upper() if ph.type is not None else ""
                if "TITLE" in t:
                    size = 32.0
                elif "SUBTITLE" in t:
                    size = 20.0
                elif "BODY" in t or "CONTENT" in t:
                    size = 18.0
                else:
                    size = 18.0
        except Exception:
            pass
        return size

    # ---- 形状绘制 ----
    def _draw_shape_common(self, shape, slide_img, x, y, w, h, rot, tx=0.0, ty=0.0,
                           tw=None, th=None, prst="rect", adj=None, is_line=False):
        """把一个形状（填充+描边+文本）绘到 slide_img（RGBA）。x/y/w/h 为目标像素框。"""
        ix, iy, iw, ih = int(round(x)), int(round(y)), max(1, int(round(w))), max(1, int(round(h)))
        # 本地层：留出描边与旋转空间
        pad = max(4, int(round(2.5 * self.S)))
        lw, lh = iw + 2 * pad, ih + 2 * pad
        layer = Image.new("RGBA", (lw, lh), (0, 0, 0, 0))
        fill_spec = self._fill_of(shape)
        line_spec = self._line_of(shape)
        d = ImageDraw.Draw(layer)
        ltx, lty = pad, pad

        if is_line:
            # 线条/连接线：按 bounding box 画对角线（考虑翻转）
            if line_spec:
                col, wpx = line_spec
                el = getattr(shape, "_element", None)
                flip_h = flip_v = False
                try:
                    xf = el.find(".//" + _q(A_NS, "xfrm"))
                    if xf is not None:
                        flip_h = xf.get("flipH") in ("1", "true")
                        flip_v = xf.get("flipV") in ("1", "true")
                except Exception:
                    pass
                x0, x1 = ltx, ltx + iw
                if flip_h:
                    x0, x1 = x1, x0
                y0, y1 = lty, lty + ih
                if flip_v:
                    y0, y1 = y1, y0
                try:
                    d.line([(x0, y0), (x1, y1)], fill=col, width=max(1, int(round(wpx))))
                except Exception:
                    pass
        else:
            mask = _shape_mask(iw, ih, prst, adj)
            # 填充
            if fill_spec:
                kind = fill_spec[0]
                if kind == "solid" and fill_spec[1]:
                    paint = Image.new("RGBA", (iw, ih), fill_spec[1])
                    layer.paste(paint, (ltx, lty), mask)
                elif kind == "grad":
                    grad = _gradient_rgba((iw, ih), fill_spec)
                    layer.paste(grad, (ltx, lty), mask)
                # picture fill 暂不处理
            # 描边
            if line_spec:
                col, wpx = line_spec
                # 用蒙版边缘差分画抗锯齿描边
                try:
                    from PIL import ImageFilter
                    m2 = Image.new("L", (iw + 2 * pad, ih + 2 * pad), 0)
                    m2.paste(mask, (pad, pad))
                    # 外扩描边：多次膨胀近似
                    k = max(1, int(round(wpx)))
                    dil = m2
                    for _ in range(max(1, k)):
                        dil = dil.filter(ImageFilter.MaxFilter(3))
                    edge = Image.new("L", dil.size, 0)
                    # edge = dil - m2
                    edge = Image.eval(dil, lambda v: v)
                    edge.paste(0, (0, 0), m2)
                    # 上面 paste(0,m2) 会挖空内部；但外扩像素超出画布 pad 需裁剪
                    stroke_layer = Image.new("RGBA", layer.size, col)
                    layer.paste(stroke_layer, (0, 0), edge)
                    # 再把内部填充盖回（保持描边只在外沿）
                    if fill_spec and fill_spec[0] == "solid" and fill_spec[1]:
                        paint = Image.new("RGBA", (iw, ih), fill_spec[1])
                        layer.paste(paint, (ltx, lty), mask)
                    elif fill_spec and fill_spec[0] == "grad":
                        grad = _gradient_rgba((iw, ih), fill_spec)
                        layer.paste(grad, (ltx, lty), mask)
                except Exception:
                    try:
                        outline = col[:3] + (255,)
                        d.rectangle([ltx, lty, ltx + iw - 1, lty + ih - 1], outline=outline,
                                    width=max(1, int(round(wpx))))
                    except Exception:
                        pass

        # 文本
        if getattr(shape, "has_text_frame", False):
            tf = shape.text_frame
            if tf is not None and (tf.text or "").strip():
                # 文本与形状同框（不用 tx/ty 外部）
                default_pt = self._text_frame_defaults(shape)
                col_default = None
                try:
                    fref = shape._element.find(".//" + _q(A_NS, "fontRef"))
                    if fref is not None:
                        for ch in fref:
                            if _local(ch) in ("srgbClr", "schemeClr", "sysClr", "prstClr"):
                                col_default = _color_from_el(ch, self, None)
                                break
                except Exception:
                    pass
                if col_default is None:
                    c = self.theme_enum_rgb(13)
                    col_default = (c + (255,)) if c else (0, 0, 0, 255)
                try:
                    self._draw_text_frame(tf, layer, ltx, lty, iw, ih, shape,
                                          default_font_pt=default_pt, default_color=col_default,
                                          record=True, origin=(ix - pad, iy - pad))
                except Exception:
                    pass

        # 旋转并贴到整页（绕过 Pillow 对大图 rotate 的旋转中心偏移）
        # 先把 layer 裁剪到非透明区域
        try:
            bbox = layer.getbbox()
        except Exception:
            bbox = None
        if not bbox:
            return
        layer = layer.crop(bbox)
        cx = ix + iw / 2.0
        cy = iy + ih / 2.0
        if abs(rot) > 0.01:
            rot_layer = layer.rotate(-rot, resample=Image.Resampling.BICUBIC, expand=True)
            px = int(round(cx - rot_layer.width / 2.0))
            py = int(round(cy - rot_layer.height / 2.0))
        else:
            # 记录时保持原坐标（裁剪后偏移=bbox 原点）
            px = ix - pad + bbox[0]
            py = iy - pad + bbox[1]
            rot_layer = layer
        try:
            slide_img.alpha_composite(rot_layer, (max(0, px), max(0, py))) if px >= 0 and py >= 0 else \
                slide_img.paste(rot_layer, (px, py), rot_layer)
        except Exception:
            slide_img.paste(rot_layer, (px, py), rot_layer)

    def _get_prst_adj(self, shape):
        prst = "rect"
        adj = None
        try:
            el = shape._element
            pg = el.find(".//" + _q(A_NS, "prstGeom"))
            if pg is not None:
                prst = pg.get("prst") or "rect"
                av = pg.find(_q(A_NS, "avLst"))
                if av is not None:
                    for gd in av:
                        if _local(gd) == "gd" and gd.get("name") in ("adj", "adj1", "adj2"):
                            try:
                                v = int(gd.get("fmla", "").replace("val", "").strip())
                                adj = v / 100000.0
                                break
                            except Exception:
                                pass
        except Exception:
            pass
        return prst, adj

    def _render_shape(self, shape, img, tx=0.0, ty=0.0, sx=1.0, sy=1.0):
        """渲染单个形状；tx/ty 像素偏移，sx/sy 缩放（组合坐标用）。"""
        try:
            stype = shape.shape_type
            sti = int(stype) if stype is not None else 0
        except Exception:
            sti = 0
        x, y, w, h, rot = self._xfrm(shape)
        px = tx + x * sx * self.emu_scale
        py = ty + y * sy * self.emu_scale
        pw = w * sx * self.emu_scale
        ph = h * sy * self.emu_scale
        # 图片
        pic_types = set()
        try:
            from pptx.enum.shapes import MSO_SHAPE_TYPE
            pic_types = {int(MSO_SHAPE_TYPE.PICTURE), 13}
            grp = int(MSO_SHAPE_TYPE.GROUP)
            table_t = int(MSO_SHAPE_TYPE.TABLE)
            chart_t = int(MSO_SHAPE_TYPE.CHART) if hasattr(MSO_SHAPE_TYPE, "CHART") else 99
            media_t = int(MSO_SHAPE_TYPE.MEDIA) if hasattr(MSO_SHAPE_TYPE, "MEDIA") else 98
        except Exception:
            grp, table_t, chart_t, media_t = 6, 19, 3, 99
        if sti in pic_types:
            self._render_picture(shape, img, px, py, pw, ph, rot)
            return
        if sti == grp:
            # 组合：把子形状坐标映射到组合区域
            gx_off = gy_off = gw = gh = None
            try:
                xf = shape._element.find(".//" + _q(A_NS, "xfrm"))
                choff = xf.find(_q(A_NS, "chOff"))
                chext = xf.find(_q(A_NS, "chExt"))
                gx_off = int(choff.get("x")); gy_off = int(choff.get("y"))
                gw = int(chext.get("cx")); gh = int(chext.get("cy"))
            except Exception:
                gx_off = gy_off = gw = gh = None
            if gw and gh and gw > 0 and gh > 0:
                scx = pw / (gw * self.emu_scale)
                scy = ph / (gh * self.emu_scale)
                # transform: child_x_px = px + (child.x - gx_off)*emu_scale*scx
                for child in shape.shapes:
                    self._render_child_transformed(child, img, px, py, scx, scy, gx_off, gy_off)
            else:
                for child in shape.shapes:
                    self._render_shape(child, img, px, py, 1.0, 1.0)
            return
        if sti == table_t or getattr(shape, "has_table", False):
            self._render_table(shape, img, px, py, pw, ph, rot)
            return
        name = (getattr(shape, "name", "") or "")
        if sti == chart_t:
            self._render_placeholder(shape, img, px, py, pw, ph, rot, "[Chart] " + name)
            return
        try:
            from pptx.enum.shapes import MSO_SHAPE_TYPE
            smart = getattr(MSO_SHAPE_TYPE, "SMART_ART", None)
            if smart is not None and sti == int(smart):
                self._render_placeholder(shape, img, px, py, pw, ph, rot, "[SmartArt] " + name)
                return
        except Exception:
            pass
        if sti == media_t:
            self._render_placeholder(shape, img, px, py, pw, ph, rot, "[Media] " + name)
            return
        # 连接线 / 直线
        is_line = False
        prst = "rect"
        adj = None
        try:
            prst, adj = self._get_prst_adj(shape)
            if prst in ("line", "straightconnector1", "bentconnector2", "bentconnector3",
                        "curvedconnector2", "curvedconnector3") or \
                    (shape.shape_type is not None and int(shape.shape_type) in (9, 20)):
                is_line = True
        except Exception:
            pass
        # 无填充无线条的 connection placeholder 等跳过
        self._draw_shape_common(shape, img, px, py, pw, ph, rot, prst=prst, adj=adj, is_line=is_line)

    def _render_child_transformed(self, child, img, px, py, scx, scy, gx_off, gy_off):
        """组合内子形状：把自身坐标换算成页面像素后单独渲染。"""
        x, y, w, h, rot = self._xfrm(child)
        cpx = px + (x - gx_off) * scx * self.emu_scale
        cpy = py + (y - gy_off) * scy * self.emu_scale
        cpw = w * scx * self.emu_scale
        cph = h * scy * self.emu_scale
        # 直接借助临时包装：以本地坐标方式绘制（图片/表格需特殊处理）
        try:
            st = int(child.shape_type) if child.shape_type is not None else 0
        except Exception:
            st = 0
        if st == 13:
            self._render_picture(child, img, cpx, cpy, cpw, cph, rot)
            return
        if st == 6:
            # 嵌套组合：近似逐个绘制子项（暂不支持二次缩放复杂映射，直接按比例）
            try:
                for gc in child.shapes:
                    self._render_child_transformed(gc, img, cpx, cpy, scx, scy, gx_off, gy_off)
            except Exception:
                pass
            return
        if getattr(child, "has_table", False):
            self._render_table(child, img, cpx, cpy, cpw, cph, rot)
            return
        prst, adj = self._get_prst_adj(child)
        is_line = prst in ("line", "straightconnector1", "bentconnector3", "curvedconnector3")
        self._draw_shape_common(child, img, cpx, cpy, cpw, cph, rot, prst=prst, adj=adj, is_line=is_line)

    def _render_picture(self, shape, img, px, py, pw, ph, rot):
        try:
            blob = shape.image.blob
            ext = (shape.image.ext or "").lower()
            if ext == "svg":
                return
            im = Image.open(io.BytesIO(blob))
            im.load()
            if getattr(im, "is_animated", False):
                try:
                    im.seek(0)
                except Exception:
                    pass
            im = im.convert("RGBA")
        except Exception:
            return
        iw, ih = im.size
        if iw <= 0 or ih <= 0:
            return
        # 裁剪
        try:
            cl, ct, cr, cb = float(shape.crop_left or 0), float(shape.crop_top or 0), \
                float(shape.crop_right or 0), float(shape.crop_bottom or 0)
            if any(abs(v) > 1e-4 for v in (cl, ct, cr, cb)):
                im = im.crop((int(iw * cl), int(ih * ct), int(iw * (1 - cr)), int(ih * (1 - cb))))
        except Exception:
            pass
        # 目标尺寸
        iw, ih = im.size
        if iw <= 0 or ih <= 0:
            return
        # 因页面坐标已缩放，直接拉伸到 px/py/pw/ph？按 PowerPoint 显示框拉伸（保持用户设定长宽比）
        tw, th = max(1, int(round(pw))), max(1, int(round(ph)))
        try:
            im = im.resize((tw, th), Image.Resampling.LANCZOS)
        except Exception:
            return
        # 蒙版（非矩形图片）
        prst, adj = "rect", None
        try:
            pg = shape._element.find(".//" + _q(A_NS, "prstGeom"))
            if pg is not None:
                prst = pg.get("prst") or "rect"
        except Exception:
            pass
        rot_im = im
        if prst not in ("rect", None):
            mask = _shape_mask(tw, th, prst, adj)
            rot_im = Image.new("RGBA", (tw, th), (0, 0, 0, 0))
            rot_im.paste(im, (0, 0), mask)
        if abs(rot) > 0.01:
            rot_im = rot_im.rotate(-rot, resample=Image.Resampling.BICUBIC, expand=True)
            dx = int(round(px + pw / 2.0 - rot_im.width / 2.0))
            dy = int(round(py + ph / 2.0 - rot_im.height / 2.0))
        else:
            dx = int(round(px))
            dy = int(round(py))
        try:
            img.paste(rot_im, (dx, dy), rot_im)
        except Exception:
            pass

    def _render_placeholder(self, shape, img, px, py, pw, ph, rot, label):
        iw, ih = max(1, int(round(pw))), max(1, int(round(ph)))
        layer = Image.new("RGBA", (iw, ih), (0, 0, 0, 0))
        d = ImageDraw.Draw(layer)
        d.rectangle([1, 1, iw - 2, ih - 2], fill=(245, 247, 250, 255), outline=(190, 197, 207, 255), width=2)
        f = _get_font("Microsoft YaHei", max(10, min(22, ih * 0.12)), False)
        try:
            d.text((iw / 2, ih / 2), label, font=f, fill=(110, 116, 126, 255), anchor="mm")
        except Exception:
            pass
        self._blit(layer, img, int(round(px)), int(round(py)), pw, ph, rot)

    def _blit(self, layer, img, px, py, pw, ph, rot):
        if abs(rot) > 0.01:
            layer = layer.rotate(-rot, resample=Image.Resampling.BICUBIC, expand=True)
            px = int(round(px + pw / 2.0 - layer.width / 2.0))
            py = int(round(py + ph / 2.0 - layer.height / 2.0))
        try:
            img.paste(layer, (px, py), layer)
        except Exception:
            pass

    def _render_table(self, shape, img, px, py, pw, ph, rot):
        table = shape.table
        rows = list(table.rows)
        cols = list(table.columns)
        nrows, ncols = len(rows), len(cols)
        if not nrows or not ncols:
            return
        # 行高列宽（EMU）
        col_w = [int(c.width or 0) for c in cols]
        row_h = [int(r.height or 0) for r in rows]
        tot_w = sum(col_w) or 1
        tot_h = sum(row_h) or 1
        iw, ih = max(1, int(round(pw))), max(1, int(round(ph)))
        layer = Image.new("RGBA", (iw, ih), (0, 0, 0, 0))
        d = ImageDraw.Draw(layer)
        xs = [0.0]
        for cwv in col_w:
            xs.append(xs[-1] + cwv * iw / tot_w)
        ys = [0.0]
        for rhv in row_h:
            ys.append(ys[-1] + rhv * ih / tot_h)
        # 第一遍画填充
        for ri in range(nrows):
            for ci in range(ncols):
                cell = table.cell(ri, ci)
                try:
                    if cell.is_spanned:
                        continue
                except Exception:
                    pass
                x0, x1 = xs[ci], xs[ci + 1]
                y0, y1 = ys[ri], ys[ri + 1]
                try:
                    spec = _fill_spec(cell.fill, self)
                except Exception:
                    spec = None
                if spec:
                    if spec[0] == "solid" and spec[1]:
                        d.rectangle([x0, y0, x1, y1], fill=spec[1])
                    elif spec[0] == "grad":
                        try:
                            g = _gradient_rgba((max(1, int(x1 - x0)), max(1, int(y1 - y0))), spec)
                            layer.paste(g, (int(x0), int(y0)), g)
                        except Exception:
                            pass
                d.rectangle([x0, y0, x1, y1], outline=(200, 204, 210, 255), width=max(1, int(round(0.75 * self.S))))
        # 第二遍画文字
        for ri in range(nrows):
            for ci in range(ncols):
                cell = table.cell(ri, ci)
                try:
                    if cell.is_spanned:
                        continue
                except Exception:
                    pass
                x0, x1 = xs[ci], xs[ci + 1]
                y0, y1 = ys[ri], ys[ri + 1]
                try:
                    tf = cell.text_frame
                except Exception:
                    continue
                if tf is None or not (tf.text or "").strip():
                    continue
                ccol = None
                try:
                    c = tf.paragraphs[0].runs[0].font.color
                    if c.type is not None:
                        ccol = _color_of_format(c, self, None)
                except Exception:
                    ccol = None
                if ccol is None:
                    cc = self.theme_enum_rgb(13)
                    ccol = (cc + (255,)) if cc else (0, 0, 0, 255)
                try:
                    self._draw_text_frame(tf, layer, int(x0), int(y0), int(x1 - x0), int(y1 - y0),
                                          shape, default_font_pt=14.0, default_color=ccol, record=True,
                                          origin=(int(round(px)), int(round(py))))
                except Exception:
                    pass
        self._blit(layer, img, int(round(px)), int(round(py)), pw, ph, rot)

    # ---- 页面渲染 ----
    def _slide_background(self, slide):
        """按 slide → layout → master 顺序找背景填充。"""
        chain = []
        try:
            chain.append(slide.background)
        except Exception:
            pass
        try:
            chain.append(slide.slide_layout.background)
        except Exception:
            pass
        try:
            chain.append(slide.slide_layout.slide_master.background)
        except Exception:
            pass
        for bg in chain:
            try:
                spec = _fill_spec(bg.fill, self)
            except Exception:
                spec = None
            if spec and spec[0] in ("solid", "grad"):
                return spec
        return ("solid", (255, 255, 255, 255))

    def render_slide(self, slide):
        self.text_boxes = []
        bg = self._slide_background(slide)
        if bg[0] == "solid" and bg[1]:
            base = Image.new("RGBA", (self.W, self.H), bg[1])
        elif bg[0] == "grad":
            base = _gradient_rgba((self.W, self.H), bg)
        else:
            base = Image.new("RGBA", (self.W, self.H), (255, 255, 255, 255))
        try:
            for shape in slide.shapes:
                try:
                    self._render_shape(shape, base)
                except Exception:
                    continue
        except Exception as exc:
            raise PPTXRenderError(str(exc))
        # 下采样到最终输出尺寸，得到抗锯齿效果
        out_scale = self.output_scale
        fw = max(1, int(round(self.slide_w_pt * out_scale)))
        fh = max(1, int(round(self.slide_h_pt * out_scale)))
        if (self.W, self.H) != (fw, fh):
            final = base.convert("RGB").resize((fw, fh), Image.Resampling.LANCZOS)
        else:
            final = base.convert("RGB")
        # 文本层坐标换算：绘制时用 self.S，最终 72dpi 页面 pt 坐标 = px / self.S
        boxes = list(self.text_boxes)
        return final, boxes


def pptx_to_pdf_native(path, progress=None):
    """把 .pptx 静态渲染成一个新的 PyMuPDF 文档（内嵌高清页图 + 可搜索的隐形文字层）。
    失败时抛异常，由调用方决定是否回退 PowerPoint。"""
    import pymupdf
    t0 = time.time()
    r = PPTXRenderer(path)
    out = pymupdf.open()
    slides = list(r.prs.slides)
    n = len(slides)
    if n == 0:
        raise PPTXRenderError("no slides")
    w_pt, h_pt = r.slide_w_pt, r.slide_h_pt
    # 记录绘制时像素 -> PDF pt 的换算：绘制 px = pt * self.S
    for i, slide in enumerate(slides):
        if progress:
            try:
                progress(i + 1, n)
            except Exception:
                pass
        # 隐藏页（show="0"）跳过，与 PowerPoint 导出 PDF 默认行为一致
        try:
            if slide._element.get("show") in ("0", "false"):
                continue
        except Exception:
            pass
        img, boxes = r.render_slide(slide)
        page = out.new_page(width=w_pt, height=h_pt)
        buf = io.BytesIO()
        img.save(buf, format="JPEG", quality=92, subsampling=0, optimize=True)
        page.insert_image(page.rect, stream=buf.getvalue())
        # 隐形文字层：可搜索、可复制、可文字选择（不与图片视觉冲突）
        for b in boxes:
            txt = (b.get("text") or "").strip()
            if not txt:
                continue
            try:
                fname = "china-s" if _has_cjk(txt) else "helv"
                page.insert_text((max(0.0, b["x"]), max(0.0, b["y"])), txt,
                                 fontname=fname, fontsize=max(4.0, b["size"]),
                                 render_mode=3, color=(0, 0, 0))
            except Exception:
                continue
    if out.page_count == 0:
        raise PPTXRenderError("no visible slides")
    try:
        out.set_metadata({"title": os.path.basename(path), "creator": "PureReader"})
    except Exception:
        pass
    return out




# PPTX 不再走「原生静态渲染成位图」的路径：统一交给本机 Microsoft PowerPoint / WPS 演示
# 导出为矢量 PDF，保留文字、矢量图形和图片；字体优先使用本机已安装字体，文件内嵌字体也能还原。


def _ppt_cache_path(path):
    """PPT/PPTX 导出 PDF 的缓存路径：按 源文件绝对路径 + 大小 + 修改时间 生成键。"""
    try:
        base = os.environ.get("LOCALAPPDATA") or tempfile.gettempdir()
        cache_dir = os.path.join(base, "PureReader", "ppt_cache")
        os.makedirs(cache_dir, exist_ok=True)
        st = os.stat(path)
        key_raw = "%s|%d|%d" % (os.path.normcase(os.path.abspath(path)), st.st_size,
                                getattr(st, "st_mtime_ns", int(st.st_mtime * 1e9)))
        key = hashlib.sha1(key_raw.encode("utf-8")).hexdigest()[:24]
        return os.path.join(cache_dir, key + ".pdf")
    except Exception:
        return None


def _load_cached_ppt_pdf(path):
    cache = _ppt_cache_path(path)
    if not cache or not os.path.exists(cache):
        return None
    try:
        with open(cache, "rb") as f:
            data = f.read()
        if not data.startswith(b"%PDF"):
            return None
        d = pymupdf.open("pdf", data)
        if d.page_count > 0:
            return d
        d.close()
    except Exception:
        pass
    return None


def _store_cached_ppt_pdf(path, doc):
    cache = _ppt_cache_path(path)
    if not cache:
        return
    tmp = "%s.tmp%d" % (cache, os.getpid())
    try:
        doc.save(tmp, garbage=3, deflate=True)
        os.replace(tmp, cache)
        # 只保留最近 24 个导出缓存
        try:
            cache_dir = os.path.dirname(cache)
            files = [os.path.join(cache_dir, f) for f in os.listdir(cache_dir) if f.endswith(".pdf")]
            files.sort(key=lambda x: os.path.getmtime(x), reverse=True)
            for old in files[24:]:
                try:
                    os.remove(old)
                except OSError:
                    pass
        except Exception:
            pass
    except Exception:
        try:
            if os.path.exists(tmp):
                os.remove(tmp)
        except OSError:
            pass


def _ppt_to_pdf_cached(path):
    """优先读缓存；没有缓存时调用 PowerPoint / WPS 导出为矢量 PDF 并写入缓存。"""
    d = _load_cached_ppt_pdf(path)
    if d is not None:
        return d
    d = _ppt_to_pdf_via_powerpoint(path)
    if d is not None:
        _store_cached_ppt_pdf(path, d)
    return d


def _ppt_to_pdf_via_powerpoint(path):
    """PPT / PPTX：借本机安装的 Microsoft PowerPoint（或 WPS 演示）导出为 PDF 再读，
    完整保留幻灯片的版式、配色、图片与图形（没有可用程序返回 None）。
    优先 PowerPoint，失败再试 WPS 演示；只关闭本次打开的演示文稿，不退出用户已打开的窗口。"""
    if os.name != "nt":
        return None
    src = os.path.abspath(path)
    tmp = os.path.join(tempfile.gettempdir(),
                       "purereader_ppt_%d_%d.pdf" % (os.getpid(), int(time.time() * 1000)))

    def q(s):
        return s.replace("'", "''")

    try:
        for prog in ("PowerPoint.Application", "KWPP.Application", "KWPP.Application.15"):
            try:
                if os.path.exists(tmp):
                    os.remove(tmp)
            except OSError:
                pass
            script = ("$ErrorActionPreference='Stop';"
                      "$had=[bool](Get-Process POWERPNT,wpp -ErrorAction SilentlyContinue);"
                      "$app=New-Object -ComObject %s;"
                      "$pres=$null;"
                      "try{"
                      "if(-not $had){try{$app.Visible=0}catch{}};"
                      "try{$app.DisplayAlerts=1}catch{};"
                      "$pres=$app.Presentations.Open('%s',$true,$false,$false);"
                      "$pres.SaveAs('%s',32)"
                      "}finally{"
                      "try{if($pres -ne $null){$pres.Close()}}catch{};"
                      "if(-not $had){try{$app.Quit()}catch{}}"
                      "}" % (prog, q(src), q(tmp)))
            try:
                subprocess.run(["powershell", "-NoProfile", "-NonInteractive", "-Command", script],
                               creationflags=0x08000000, timeout=180,
                               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                if os.path.exists(tmp) and os.path.getsize(tmp) > 0:
                    with open(tmp, "rb") as f:
                        data = f.read()
                    return pymupdf.open("pdf", data)
            except Exception:
                pass
        return None
    finally:
        try:
            if os.path.exists(tmp):
                os.remove(tmp)
        except OSError:
            pass




# ---------------------------------------------------------------- Word / Excel：调用本机 Microsoft Office / WPS 导出为矢量 PDF
# 与 PPT / PPTX 一致：先经 Office 导出 PDF 再阅读，版式、字体、颜色、图片、图表、打印区域等
# 与在 Microsoft Office 中看到/打印的效果保持一致；导出结果按 路径+大小+修改时间 缓存。
# 本机没有 Office / WPS 时：.docx 回退内置排版；.xlsx 回退内置只读表格渲染（保证仍能打开）。

_NS_X = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
_NS_R = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"


def _office_cache_path(path, kind):
    """Word / Excel 导出 PDF 的缓存路径（kind: word / excel）。"""
    try:
        base = os.environ.get("LOCALAPPDATA") or tempfile.gettempdir()
        cache_dir = os.path.join(base, "PureReader", kind + "_cache")
        os.makedirs(cache_dir, exist_ok=True)
        st = os.stat(path)
        key_raw = "%s|%d|%d" % (os.path.normcase(os.path.abspath(path)), st.st_size,
                                getattr(st, "st_mtime_ns", int(st.st_mtime * 1e9)))
        key = hashlib.sha1(key_raw.encode("utf-8")).hexdigest()[:24]
        return os.path.join(cache_dir, key + ".pdf")
    except Exception:
        return None


def _load_cached_office_pdf(path, kind):
    cache = _office_cache_path(path, kind)
    if not cache or not os.path.exists(cache):
        return None
    try:
        with open(cache, "rb") as f:
            data = f.read()
        if not data.startswith(b"%PDF"):
            return None
        d = pymupdf.open("pdf", data)
        if d.page_count > 0:
            return d
        d.close()
    except Exception:
        pass
    return None


def _store_cached_office_pdf(path, kind, doc):
    cache = _office_cache_path(path, kind)
    if not cache:
        return
    tmp = "%s.tmp%d" % (cache, os.getpid())
    try:
        doc.save(tmp, garbage=3, deflate=True)
        os.replace(tmp, cache)
        try:
            cache_dir = os.path.dirname(cache)
            files = [os.path.join(cache_dir, f) for f in os.listdir(cache_dir) if f.endswith(".pdf")]
            files.sort(key=lambda x: os.path.getmtime(x), reverse=True)
            for old in files[24:]:
                try:
                    os.remove(old)
                except OSError:
                    pass
        except Exception:
            pass
    except Exception:
        try:
            if os.path.exists(tmp):
                os.remove(tmp)
        except OSError:
            pass


def _run_office_export(path, progs, script_builder, ext_label):
    """依次尝试 prog 导出 PDF；成功读取为 PyMuPDF 文档并返回，全部失败返回 None。"""
    if os.name != "nt":
        return None
    if not path:
        return None
    src = os.path.abspath(path)
    tmp = os.path.join(tempfile.gettempdir(),
                       "purereader_%s_%d_%d.pdf" % (ext_label, os.getpid(), int(time.time() * 1000)))

    def q(x):
        return x.replace("'", "''")

    try:
        for prog in progs:
            try:
                if os.path.exists(tmp):
                    os.remove(tmp)
            except OSError:
                pass
            script = script_builder(prog, q(src), q(tmp))
            try:
                subprocess.run(["powershell", "-NoProfile", "-NonInteractive", "-Command", script],
                               creationflags=0x08000000, timeout=180,
                               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                if os.path.exists(tmp) and os.path.getsize(tmp) > 0:
                    with open(tmp, "rb") as f:
                        data = f.read()
                    if data.startswith(b"%PDF"):
                        return pymupdf.open("pdf", data)
            except Exception:
                pass
        return None
    finally:
        try:
            if os.path.exists(tmp):
                os.remove(tmp)
        except OSError:
            pass


def _office_ps_prelude(prog, proc_names):
    """PowerShell 前缀：记录启动前已有进程，创建 COM 实例后识别「本次新建的进程」。
    只有这样，结束时才只退出自己创建的隐藏 Office 实例，不会关掉用户正在使用的 Word / Excel。"""
    names_ps = ",".join("'%s'" % n for n in proc_names)
    return ("$ErrorActionPreference='Stop';"
            "$names=@(" + names_ps + ");"
            "$before=@(Get-Process -Name $names -ErrorAction SilentlyContinue | ForEach-Object {$_.Id});"
            "$app=New-Object -ComObject %s;"
            "$after=@(Get-Process -Name $names -ErrorAction SilentlyContinue | ForEach-Object {$_.Id});"
            "$newpids=@($after | Where-Object {$before -notcontains $_});"
            "$mine=$newpids.Count -gt 0;"
            "$doc=$null;" % prog)


def _office_ps_cleanup():
    """关闭文档并退出本次新建的隐藏 Office 进程（并等待其真正退出，避免连续转换时串到旧实例）。"""
    return ("}finally{"
            "try{if($doc -ne $null){$doc.Close(%s)}}catch{};"
            "if($mine){"
            "try{$app.Quit()}catch{};"
            "try{[void][System.Runtime.InteropServices.Marshal]::FinalReleaseComObject($doc)}catch{};"
            "try{[void][System.Runtime.InteropServices.Marshal]::FinalReleaseComObject($app)}catch{};"
            "$doc=$null;$app=$null;"
            "[GC]::Collect();[GC]::WaitForPendingFinalizers();"
            "foreach($p in $newpids){"
            "try{$pp=Get-Process -Id $p -ErrorAction SilentlyContinue;if($pp){[void]$pp.WaitForExit(5000)}}catch{};"
            "try{$pp=Get-Process -Id $p -ErrorAction SilentlyContinue;if($pp){Stop-Process -Id $p -Force -ErrorAction SilentlyContinue}}catch{}"
            "}"
            "}"
            "}")


def _word_to_pdf_via_office(path):
    """DOC / DOCX / DOCM：调用本机 Microsoft Word（或 WPS 文字）导出为矢量 PDF。
    完整保留页面设置、分栏、页眉页脚、编号、表格、图片、形状、主题字体与颜色等 Word 版式。"""
    procs = ("WINWORD", "wps")

    def build(prog, src, tmp):
        return (_office_ps_prelude(prog, procs) +
                "try{"
                "try{$app.DisplayAlerts=0}catch{};"
                "$app.AutomationSecurity=3;"          # 禁止宏，避免启用宏的文档弹安全提示
                "try{$app.Options.UpdateLinksAtOpen=$false}catch{};"
                "$doc=$app.Documents.Open('%s',$false,$true);"
                "try{$doc.ExportAsFixedFormat('%s',17)}catch{"
                "try{if(Test-Path '%s'){Remove-Item '%s' -Force}}catch{};"
                "$doc.SaveAs2('%s',17)}"
                % (src, tmp, tmp, tmp, tmp) +
                _office_ps_cleanup() % "0")

    return _run_office_export(path, ("Word.Application", "KWPS.Application", "WPS.Application"),
                              build, "word")


def _word_to_pdf_cached(path):
    d = _load_cached_office_pdf(path, "word")
    if d is not None:
        return d
    d = _word_to_pdf_via_office(path)
    if d is not None:
        _store_cached_office_pdf(path, "word", d)
    return d


def _excel_to_pdf_via_office(path):
    """XLSX / XLSM / XLS / XLSB：调用本机 Microsoft Excel（或 WPS 表格）导出为矢量 PDF。
    按工作簿自身的页面设置 / 打印区域导出全部工作表，保留单元格样式、条件格式、合并单元格、
    图片、图表、冻结窗格对应的打印版式等，与 Excel 中导出 PDF 的效果一致。"""
    procs = ("EXCEL", "wps", "et")

    def build(prog, src, tmp):
        return (_office_ps_prelude(prog, procs) +
                "try{"
                "try{$app.DisplayAlerts=$false}catch{};"
                "$app.AutomationSecurity=3;"          # 禁止宏，避免启用宏的工作簿执行代码或弹提示
                "try{$app.ScreenUpdating=$false}catch{};"
                "try{$app.EnableEvents=$false}catch{};"
                "try{$app.AskToUpdateLinks=$false}catch{};"
                "$doc=$app.Workbooks.Open('%s',0,$true);"
                "$doc.ExportAsFixedFormat(0,'%s')"
                % (src, tmp) +
                _office_ps_cleanup() % "$false")

    return _run_office_export(path, ("Excel.Application", "KET.Application", "ET.Application"),
                              build, "excel")


def _excel_to_pdf_cached(path):
    d = _load_cached_office_pdf(path, "excel")
    if d is not None:
        return d
    d = _excel_to_pdf_via_office(path)
    if d is not None:
        _store_cached_office_pdf(path, "excel", d)
    return d


def _xlsx_col_index(cell_ref):
    n = 0
    for ch in (cell_ref or ""):
        if "A" <= ch <= "Z":
            n = n * 26 + (ord(ch) - 64)
        elif "a" <= ch <= "z":
            n = n * 26 + (ord(ch) - 96)
        else:
            break
    return max(0, n - 1)


def _xlsx_to_html(path):
    """本机没有 Excel / WPS 时的只读回退：直接读 .xlsx 的 OOXML，把每个工作表排成表格。
    仅保留文字与数值（无样式、图表、图片），有 Office 时不会走这里。"""
    with zipfile.ZipFile(path) as z:
        names = set(z.namelist())
        shared = []
        if "xl/sharedStrings.xml" in names:
            root = ET.fromstring(z.read("xl/sharedStrings.xml"))
            for si in root.findall(_NS_X + "si"):
                shared.append("".join((t.text or "") for t in si.iter(_NS_X + "t")))
        wb = ET.fromstring(z.read("xl/workbook.xml"))
        rels = {}
        if "xl/_rels/workbook.xml.rels" in names:
            rr = ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))
            for rel in rr:
                rels[rel.get("Id")] = rel.get("Target")
        sheets = []
        shs = wb.find(_NS_X + "sheets")
        if shs is not None:
            for sh in shs:
                name = sh.get("name", "Sheet")
                rid = sh.get(_NS_R + "id")
                target = rels.get(rid, "")
                if target.startswith("/"):
                    target = target.lstrip("/")
                else:
                    target = "xl/" + target.lstrip("./")
                if target in names:
                    sheets.append((name, target))
        out = []
        for name, target in sheets:
            root = ET.fromstring(z.read(target))
            data = root.find(_NS_X + "sheetData")
            rows_html = []
            if data is not None:
                for row in list(data)[:2000]:
                    cells = []
                    max_col = -1
                    for c in row:
                        ci = _xlsx_col_index(c.get("r", ""))
                        if ci < 0:
                            ci = len(cells)
                        while len(cells) <= ci:
                            cells.append("")
                        t = c.get("t")
                        v = c.find(_NS_X + "v")
                        if t == "s":
                            try:
                                val = shared[int(v.text if v is not None else "0")]
                            except Exception:
                                val = ""
                        elif t == "inlineStr":
                            is_node = c.find(_NS_X + "is")
                            val = "".join((x.text or "") for x in is_node.iter(_NS_X + "t")) if is_node is not None else ""
                        elif t == "b":
                            val = "TRUE" if (v is not None and v.text == "1") else "FALSE"
                        else:
                            val = (v.text or "") if v is not None else ""
                        cells[ci] = val
                        max_col = max(max_col, ci)
                    if max_col >= 0:
                        rows_html.append("<tr>" + "".join("<td>%s</td>" % html.escape(x) for x in cells) + "</tr>")
            out.append("<h2>%s</h2><table>%s</table>" % (html.escape(name), "".join(rows_html) or "<tr><td> </td></tr>"))
        if not out:
            raise RuntimeError("empty workbook")
        return "".join(out)


def _image_to_pdf(path):
    ext = os.path.splitext(path)[1].lower().lstrip(".")
    ft = {"jpg": "jpg", "jpeg": "jpg", "png": "png", "bmp": "bmp"}.get(ext, "png")
    with open(path, "rb") as f:
        data = f.read()
    try:
        return pymupdf.open(stream=data, filetype=ft)
    except Exception:
        if HAS_PIL:
            im = Image.open(io.BytesIO(data))
            im.load()
            if im.mode not in ("RGB", "L"):
                im = im.convert("RGB")
            b = io.BytesIO()
            im.save(b, format="PNG")
            return pymupdf.open(stream=b.getvalue(), filetype="png")
        raise


def load_any_document(path):
    """按扩展名把文件读成 PyMuPDF 文档，返回 (doc, kind)。
    kind: pdf / text / markdown / docx / doc / ppt / image"""
    ext = os.path.splitext(path)[1].lower()
    if ext == ".pdf":
        return pymupdf.open(path), "pdf"
    if ext == ".txt":
        text = _read_text_file(path)
        if not text.strip():
            text = " "
        html_str = ("<pre style=\"font-family:cjk;font-size:10.5pt;line-height:1.55;"
                    "white-space:pre-wrap;\">%s</pre>" % html.escape(text))
        return _html_to_pdf(html_str), "text"
    if ext in (".md", ".markdown"):
        body = _md_to_html(_read_text_file(path), os.path.dirname(path))
        return _html_to_pdf(body if body.strip() else "<p> </p>"), "markdown"
    if ext in (".docx", ".docm"):
        # 优先调用本机 Word / WPS 导出为矢量 PDF，版式与 Microsoft Office 保持一致
        try:
            d = _word_to_pdf_cached(path)
        except Exception:
            d = None
        if d is not None:
            return d, "docx"
        body = _docx_to_html(path)
        return _html_to_pdf(body if body.strip() else "<p> </p>"), "docx"
    if ext == ".doc":
        try:
            d = _word_to_pdf_cached(path)
        except Exception:
            d = None
        if d is None:
            raise RuntimeError(L(
                "无法打开旧版 .doc 文件：本机没有可用的 Microsoft Word / WPS 文字。\n请先用 Word / WPS 把它另存为 .docx 或 PDF 再打开。",
                "Cannot open legacy .doc: Microsoft Word / WPS Writer is not available.\nPlease save it as .docx or PDF first."))
        return d, "doc"
    if ext in (".xlsx", ".xlsm", ".xls", ".xlsb"):
        # 优先调用本机 Excel / WPS 表格导出为矢量 PDF，版式与 Microsoft Office 保持一致
        try:
            d = _excel_to_pdf_cached(path)
        except Exception:
            d = None
        if d is not None:
            return d, "excel"
        if ext in (".xlsx", ".xlsm"):
            try:
                body = _xlsx_to_html(path)
                return _html_to_pdf(body if body.strip() else "<p> </p>"), "excel"
            except Exception as native_exc:
                raise RuntimeError(L(
                    "无法打开 Excel 文件：%s\n本机没有可用的 Microsoft Excel / WPS 表格，内置表格渲染也失败。",
                    "Cannot open Excel workbook: %s\nMicrosoft Excel / WPS Spreadsheets is not available and built-in rendering also failed.") % native_exc)
        raise RuntimeError(L(
            "无法打开 Excel 文件：本机没有可用的 Microsoft Excel / WPS 表格。\n请确认文件能正常打开，或另存为 .xlsx / PDF 后再试。",
            "Cannot open Excel workbook: Microsoft Excel / WPS Spreadsheets is not available.\n"
            "Please verify the file or save it as .xlsx / PDF and try again."))
    if ext == ".pptx":
        # 优先经本机 PowerPoint / WPS 导出为矢量 PDF 再读：文字、形状保持矢量，插入的图片
        # 作为独立图片对象保留，不会把整页压成一张位图；导出结果按文件信息缓存，后续打开很快。
        try:
            d = _ppt_to_pdf_cached(path)
        except Exception:
            d = None
        if d is not None:
            return d, "ppt"
        # 没有可用的 PowerPoint / WPS，或导出失败时，退回内置静态渲染（保证仍能阅读）
        try:
            return pptx_to_pdf_native(path), "ppt"
        except Exception as native_exc:
            raise RuntimeError(L(
                "无法打开 PPTX 文件：%s\n请确认文件能正常打开，或另存为 PDF 后再试。" % native_exc,
                "Cannot open PPTX: %s\nPlease verify the file or save it as PDF and try again." % native_exc))
    if ext == ".ppt":
        # 旧版 .ppt 不在 python-pptx 支持范围内，仍走 PowerPoint / WPS 转换
        d = _ppt_to_pdf_via_powerpoint(path)
        if d is None:
            raise RuntimeError(L(
                "无法打开旧版 .ppt 文件：文件可能已损坏或受密码保护，且本机没有可用的 "
                "Microsoft PowerPoint / WPS 演示。\n请确认文件能正常打开，或另存为 .pptx / PDF 后再试。",
                "Cannot open legacy .ppt: the file may be damaged or password-protected, and "
                "Microsoft PowerPoint / WPS Presentation is not available.\n"
                "Please verify the file or save it as .pptx / PDF and try again."))
        return d, "ppt"
    if ext in (".jpg", ".jpeg", ".bmp", ".png"):
        return _image_to_pdf(path), "image"
    return pymupdf.open(path), "pdf"


def _natural_key(name):
    """文件名自然排序键：img2 排在 img10 前面（数字段按数值比较，大小写不敏感）。"""
    return [int(t) if t.isdigit() else t.lower() for t in re.split(r"(\d+)", name or "")]


def _same_path(a, b):
    try:
        return os.path.normcase(os.path.abspath(a)) == os.path.normcase(os.path.abspath(b))
    except Exception:
        return False


# ---------------------------------------------------------------- 涂鸦设置小面板
class DoodleMenu(tk.Toplevel):
    """涂鸦笔设置：粗细画成线条、颜色画成色块，选中项用固定宽度的 ✓ 列，不挤压文字对齐。
    外观走自绘（原生菜单只能放文字，画不了线条和色块）。"""

    ROW_H = 31
    PAD_X = 8

    WIDTHS = [(1.5, "细", "Fine"), (2.5, "标准", "Medium"), (4.0, "粗", "Thick"), (7.0, "特粗", "Extra thick")]
    COLORS = [("#202124", "黑色", "Black"), ("#d62728", "红色", "Red"),
              ("#2458d3", "蓝色", "Blue"), ("#16803c", "绿色", "Green")]

    def __init__(self, app):
        super().__init__(app)
        self.withdraw()                       # 摆好位置再显示，避免在左上角闪一下
        self.app = app
        self.overrideredirect(True)
        self.p = theme_palette()
        self.configure(bg=self.p["border"])   # 1px 描边
        try:
            self.attributes("-topmost", True)
        except tk.TclError:
            pass
        self.body = tk.Frame(self, bg=self.p["menu_bg"])
        self.body.pack(fill="both", expand=True, padx=1, pady=1)
        self._rows = []
        self._build()
        self.bind("<Escape>", lambda e: self.close())

    # ---- 外观
    def _header(self, text):
        lab = tk.Label(self.body, text=text, bg=self.p["menu_bg"], fg=self.p["muted"], font=FONT_S, anchor="w")
        lab.pack(fill="x", padx=(self.PAD_X + 4, self.PAD_X), pady=(6, 2))

    def _row(self, cmd, selected, painter, text):
        """一行：固定宽度 ✓ 列 + 固定宽度示意画布 + 文字，选中与否都不影响对齐。"""
        row = tk.Frame(self.body, bg=self.p["menu_bg"])
        row.pack(fill="x")
        chk = tk.Label(row, text="✓" if selected else "", width=2, bg=self.p["menu_bg"],
                       fg=self.p["accent"], font=("Microsoft YaHei UI", 9, "bold"))
        chk.pack(side="left", padx=(self.PAD_X, 0), pady=3)
        cv = tk.Canvas(row, width=96, height=self.ROW_H - 8, bg=self.p["menu_bg"], highlightthickness=0, bd=0)
        cv.pack(side="left")
        painter(cv)
        lab = tk.Label(row, text=text, bg=self.p["menu_bg"], fg=self.p["text"], font=FONT_S, anchor="w")
        lab.pack(side="left", padx=(2, self.PAD_X + 10), pady=3)
        widgets = [row, chk, cv, lab]

        def enter(_e=None):
            for w in widgets:
                w.configure(bg=self.p["menu_hover"])

        def leave(_e=None):
            for w in widgets:
                w.configure(bg=self.p["menu_bg"])

        for w in widgets:
            w.bind("<Enter>", enter)
            w.bind("<Leave>", leave)
            w.bind("<Button-1>", lambda e, c=cmd: self._pick(c))
        self._rows.append((row, widgets))

    def _paint_width(self, w):
        def draw(cv):
            cv.delete("all")
            px = max(1, int(round(w * 1.1)))
            pts = [(8, 18), (26, 11), (44, 19), (62, 11), (80, 17)]
            flat = [v for p in pts for v in p]
            disp = self.app.doodle_color
            if THEME == "dark" and disp.lower() in ("#202124", "#000000"):
                disp = "#e7eaee"
            cv.create_line(*flat, fill=disp, width=px,
                           capstyle=tk.ROUND, joinstyle=tk.ROUND, smooth=True)
        return draw

    def _paint_color(self, color):
        def draw(cv):
            cv.delete("all")
            cv.create_rectangle(8, 7, 30, 24, fill=color, outline="#b9bfc8")
            cv.create_line(38, 15, 54, 15, 66, 15, 84, 15, fill=color, width=4,
                           capstyle=tk.ROUND, joinstyle=tk.ROUND, smooth=True)
        return draw

    def _separator(self):
        tk.Frame(self.body, bg=self.p["line"], height=1).pack(fill="x", pady=4)

    def _build(self):
        self._header(L("画笔粗细", "Pen width"))
        for w, zh, en in self.WIDTHS:
            sel = abs(self.app.doodle_width - w) < 0.01
            self._row(lambda v=w: self.app._set_doodle_width(v), sel,
                      self._paint_width(w),
                      ("%g pt · %s" % (w, zh)) if LANG == "zh" else ("%g pt · %s" % (w, en)))
        self._separator()
        self._header(L("画笔颜色", "Pen color"))
        for color, zh, en in self.COLORS:
            sel = self.app.doodle_color.lower() == color
            self._row(lambda c=color, z=zh, e=en: self.app._set_doodle_color(c, z, e), sel,
                      self._paint_color(color), zh if LANG == "zh" else en)
        self._separator()
        self._row(self.app.toggle_doodle, False, lambda cv: None,
                  L("退出涂鸦", "Exit Doodle") if self.app.doodle_on else L("开始涂鸦", "Start Doodling"))

    # ---- 交互
    def _pick(self, cmd):
        self.close()
        try:
            cmd()
        except Exception:
            pass

    def popup(self, anchor):
        self.update_idletasks()
        w = self.winfo_reqwidth()
        h = self.winfo_reqheight()
        ax, ay = anchor.winfo_rootx(), anchor.winfo_rooty()
        aw, ah = anchor.winfo_width(), anchor.winfo_height()
        sw, sh = self.winfo_screenwidth(), self.winfo_screenheight()
        x = max(4, min(ax + aw - w, sw - w - 8))
        y = ay + ah + 2
        if y + h > sh - 8:
            y = max(8, ay - h - 2)
        self.geometry("+%d+%d" % (x, y))
        self.deiconify()
        self.lift()
        self.focus_force()
        try:
            self.grab_set()                  # 抓取指针：点面板外面就收起
        except tk.TclError:
            pass
        self.bind("<Button-1>", self._on_click_outside, add="+")

    def _on_click_outside(self, event):
        try:
            if not (0 <= event.x <= self.winfo_width() and 0 <= event.y <= self.winfo_height()):
                self.close()
        except Exception:
            self.close()

    def close(self):
        try:
            self.grab_release()
        except Exception:
            pass
        try:
            if self.app._doodle_popup is self:
                self.app._doodle_popup = None
        except Exception:
            pass
        try:
            self.destroy()
        except Exception:
            pass


# ---------------------------------------------------------------- 自动换行工具条
class FlowBar(ttk.Frame):
    """把按钮从左往右排，宽度不够时自动换到下一行（类似流式布局）。"""

    def __init__(self, master, row_h=32, gap=5, pad=8, group_gap=14, **kw):
        super().__init__(master, style="Toolbar.TFrame", **kw)
        self.row_h = row_h
        self.gap = gap
        self.pad = pad
        self.group_gap = group_gap
        self.items = []
        self.groups = []
        self.brk_widgets = set()    # 这些控件所在的分组必须另起一行（brk）
        self.widths = {}
        self._last = None
        self._busy = False
        self._pending = False       # 已排队一次 after_idle 的 relayout
        self.bind("<Configure>", self._on_configure, add="+")

    def add(self, widget, width=None):
        """width 可以是固定像素数，也可以是取宽度的函数（布局时才算）。"""
        self.items.append(widget)
        self.groups.append([widget])
        if width is not None:
            self.widths[widget] = width
        self._schedule()
        return widget

    def _iw(self, w):
        hint = self.widths.get(w)
        if hint is not None:
            try:
                return int(hint() if callable(hint) else hint)
            except Exception:
                pass
        return max(w.winfo_reqwidth(), 24)

    def group_with(self, *widgets, brk=False):
        """把已有控件合并进同一个不可拆分的组；brk=True 表示这组必须另起一行。"""
        idx = [i for i, g in enumerate(self.groups) if any(w in g for w in widgets)]
        if not idx:
            return
        merged = []
        for i in idx:
            merged.extend(self.groups[i])
        for i in reversed(idx):
            self.groups.pop(i)
        pos = idx[0]
        self.groups.insert(pos, merged)
        if brk:
            self.brk_widgets.add(merged[0])
        self._schedule()

    def _on_configure(self, event):
        if abs(event.width - (self._last or 0)) > 1:
            self._schedule()

    def _schedule(self):
        """把重排推迟到空闲时再做（合并多次请求），不在 <Configure> 里同步重排。"""
        if self._pending:
            return
        self._pending = True
        self.after_idle(self._run_scheduled)

    def _run_scheduled(self):
        try:
            hold = self.winfo_toplevel()._anim_hold_ms()      # 主窗口正在播放最大化 / 还原动画
        except Exception:
            hold = 0
        if hold > 0:
            # 动画期间工具条先保持原样不动，等系统动画播完再一次性换到新布局
            self.after(hold + 12, self._run_scheduled)
            return
        self._pending = False
        self.relayout()

    def relayout(self):
        if not self.items or self._busy:
            return
        self._busy = True
        try:
            self.update_idletasks()
            width = self.winfo_width()
            if width <= 1:
                width = self.winfo_reqwidth()
            self._last = width
            avail = max(width - 2 * self.pad - 12, 160)

            def gw(ws):
                return sum(self._iw(w) for w in ws) + self.gap * (len(ws) - 1)

            rows, cur, used = [], [], 0
            for i, g in enumerate(self.groups):
                need_w = gw(g)
                if cur and (g[0] in self.brk_widgets or used + self.group_gap + need_w > avail):
                    rows.append(cur)
                    cur, used = [], 0
                used += (self.group_gap if cur else 0) + need_w
                cur.append(g)
            if cur:
                rows.append(cur)
            need = len(rows) * self.row_h + 2
            if abs(self.winfo_height() - need) > 1:
                self.configure(height=need)
            y = 2
            for row in rows:
                x = self.pad
                for gi, g in enumerate(row):
                    if gi:
                        x += self.group_gap - self.gap
                    for w in g:
                        iw = self._iw(w)
                        w.place(x=x, y=y, width=iw, height=self.row_h - 4)
                        x += iw + self.gap
                y += self.row_h
        finally:
            self._busy = False
        if abs(self.winfo_width() - self._last) > 1:
            # 排版过程中宽度又变了：空闲时再排一次
            self._schedule()


# ---------------------------------------------------------------- 翻译便签小窗
def join_continuous(text):
    """把多行文本接成连续的一段，翻译结果复制时用它去掉换行（粘贴出来不会被断行打断）：
    · 中文与中文之间直接相连；
    · 英文 / 数字（或中英交界且两侧都不是中文）之间补一个空格；标点旁按英文排版习惯不加空格。"""
    no_before = ",.;:!?)]}，。；：！？、）】》」』…"
    no_after = "([{（【《「『/-–—"

    def cjk(ch):
        return ("\u2e80" <= ch <= "\u303f" or "\u4e00" <= ch <= "\u9fff"
                or "\uff00" <= ch <= "\uffef" or "\u3000" <= ch <= "\u303f")

    out = []
    for ln in (text or "").splitlines():
        ln = ln.strip()
        if not ln:
            continue
        if out:
            a, b = out[-1][-1], ln[0]
            if not cjk(a) and not cjk(b) and b not in no_before and a not in no_after:
                out.append(" ")
        out.append(ln)
    return "".join(out)


class TranslateNote(tk.Toplevel):
    """便签样式的翻译悬浮小窗：顶端「复制」「引擎」「密钥…」，正文显示译文。"""

    MAX_LINES = 18

    def __init__(self, app):
        super().__init__(app)
        self.withdraw()             # 先隐藏：摆好位置、算好尺寸后再显示，避免在屏幕左上角闪一下
        self.app = app
        self.engine = "mymemory"
        self.src_text = ""
        self.direction = ("zh", "en")
        self.result = None
        self._token = 0
        self._pending = False
        self._poll_job = None
        self._copy_job = None
        self._placed = False
        self._placed_xy = None      # 程序给便签摆的位置；坐标和它不一样就说明是用户把便签拖走了
        self._settled = False       # 窗口是否已落到程序摆的位置（摆好后 Tk 还会报几次过渡坐标）
        self._placed_at = 0.0
        self._pinned = False        # 用户拖动过 → 固定在拖到的位置，后续翻译不再挪回选区旁；关闭便签即解除
        self._queue = queue.Queue()

        self.title(L("翻译", "Translate"))
        try:
            self.attributes("-toolwindow", True)   # 细标题栏，像便签
        except tk.TclError:
            pass
        self.attributes("-topmost", True)
        self.resizable(False, False)
        self.protocol("WM_DELETE_WINDOW", self.close)
        self.bind("<Escape>", lambda e: self.close())
        self.bind("<Configure>", self._on_configure, add="+")

        bg = "#fff8d6"
        self.configure(bg=bg)
        top = tk.Frame(self, bg="#f5e6a6")
        top.pack(side="top", fill="x")
        self.dir_label = tk.Label(top, text=L("翻译", "Translate"), bg="#f5e6a6", fg="#5b4a12",
                                  font=("Microsoft YaHei UI", 9, "bold"))
        self.dir_label.pack(side="left", padx=(10, 4), pady=4)
        self.btn_copy = ttk.Button(top, text=L("复制", "Copy"), style="Note.TButton", width=4, command=self._copy)
        self.btn_copy.pack(side="right", padx=(4, 8), pady=3)
        self.btn_engine = ttk.Button(top, text=L("引擎", "Engine"), style="Note.TButton", command=self._cycle_engine)
        self.btn_engine.pack(side="right", padx=4, pady=3)
        self.btn_key = ttk.Button(top, text=L("密钥…", "Key…"), style="Note.TButton", width=5, command=self._edit_keys)

        self.note = tk.Label(self, text="", bg=bg, fg="#8a7736", font=FONT_S, anchor="w")
        self.note.pack(side="bottom", fill="x", padx=12, pady=(0, 6))

        self.wrap = tk.Frame(self, bg=bg)
        self.wrap.pack(side="top", fill="both", expand=True)
        self.text = tk.Text(self.wrap, width=46, height=3, wrap="word", bd=0, highlightthickness=0,
                            bg=bg, fg="#2b2b2b", font=("Microsoft YaHei UI", 10),
                            padx=12, pady=9, spacing1=2, spacing3=2, cursor="arrow",
                            selectbackground="#ffd76a", selectforeground="#000000")
        self.vsb = ttk.Scrollbar(self.wrap, orient="vertical", command=self.text.yview)
        self.text.configure(yscrollcommand=self.vsb.set)
        self.text.pack(side="left", fill="both", expand=True)
        self.text.tag_configure("err", foreground="#b3261e")
        self.text.tag_configure("dim", foreground="#7a6a2f")
        self.text.configure(state="disabled")

    # ---- 内容
    def engine_name(self, key=None):
        return _engine_name(key or self.engine)

    def _show_body(self, content, tag=None):
        self.text.configure(state="normal")
        self.text.delete("1.0", "end")
        if tag:
            self.text.insert("1.0", content, tag)
        else:
            self.text.insert("1.0", content)
        self.text.configure(state="disabled")
        self._resize()

    def _show_result(self, res):
        self.result = res
        self._show_body(res if res else L("（没有翻译结果）", "(no translation result)"), None if res else "dim")

    def _display_lines(self):
        self.update_idletasks()
        try:
            if self.text.winfo_width() > 20:
                v = self.text.count("1.0", "end-1c", "displaylines")
                if v is None:          # 只有一行时 Tk 返回空
                    return 1
                if isinstance(v, (tuple, list)):
                    v = v[0]
                return max(1, int(v) + 1)
        except Exception:
            pass
        # 窗口还没映射（首次弹出前），拿不到 text 的真实像素宽度：按当前显示的内容估算行数
        # （汉字/全角算 2 个单位、其余算 1 个单位，宽 46 字符约合 84 个单位/行）
        try:
            content = self.text.get("1.0", "end-1c")
        except Exception:
            content = self.src_text
        total = 0
        for seg in content.split("\n"):
            u = 0
            for ch in seg:
                u += 2 if unicodedata.east_asian_width(ch) in ("W", "F", "A") else 1
            total += max(1, (u + 83) // 84)
        return max(1, total)

    def _resize(self):
        total = self._display_lines()
        self.text.configure(height=max(2, min(total, self.MAX_LINES)))
        if total > self.MAX_LINES:
            if not self.vsb.winfo_ismapped():
                self.vsb.pack(side="right", fill="y")
        else:
            self.vsb.pack_forget()

    # ---- 翻译请求
    def start(self, text, direction, reposition=True):
        self.src_text = text
        self.direction = direction
        self._token += 1
        token = self._token
        self.result = None
        self.dir_label.configure(text=(
            L("翻译 · 中 → 英", "Translate · ZH → EN") if direction[0] == "zh"
            else L("翻译 · 英 → 中", "Translate · EN → ZH")))
        self._sync_buttons()
        cached = self.app._tr_cache.get((self.engine, direction, text))
        if cached is not None:
            self._show_result(cached)
        else:
            self._show_body(L("正在翻译（%s）…", "Translating (%s)…") % self.engine_name(), "dim")
            self._pending = True
            cfg = self.app._tr_config()
            eng = self.engine
            q = self._queue

            def progress(i, n):
                q.put((token, "progress", i, n))

            def worker():
                try:
                    res = translate_text(eng, text, direction[0], direction[1], progress, cfg)
                    q.put((token, "ok", res))
                except TranslateError as exc:
                    q.put((token, "err", str(exc)))
                except Exception as exc:  # 意外错误也显示出来，不让窗口卡在“正在翻译”
                    q.put((token, "err", L("未知错误：%s", "Unknown error: %s") % exc))

            threading.Thread(target=worker, daemon=True).start()
            if self._poll_job is None:
                self._poll_job = self.after(60, self._poll)
        if reposition or not self._placed:
            self._place_near_selection()
        # 便签此时还是隐藏的（位置、尺寸都已按隐藏状态算好），现在才显示 → 首次出现就在选区旁，不会在左上角闪现
        self.deiconify()
        self.lift()
        try:
            self.update_idletasks()
            self._resize()          # 映射后 text 才有真实宽度，按实际折行把高度校正一次
        except tk.TclError:
            pass

    def _poll(self):
        self._poll_job = None
        try:
            while True:
                msg = self._queue.get_nowait()
                token, kind = msg[0], msg[1]
                if token != self._token:
                    continue
                if kind == "progress":
                    self._show_body(L("正在翻译（%s）… %d/%d", "Translating (%s)… %d/%d") % (self.engine_name(), msg[2] + 1, msg[3]), "dim")
                elif kind == "ok":
                    self._pending = False
                    self.app._tr_cache[(self.engine, self.direction, self.src_text)] = msg[2]
                    self._show_result(msg[2])
                    ename = self.engine_name()
                    if self.engine == "google" and _GOOGLE_ROUTE:
                        ename += L(" · 经本地代理 ", " · via local proxy ") + _GOOGLE_ROUTE.replace("http://", "")
                    self.app.set_status("翻译完成（%s）" % ename)
                elif kind == "err":
                    self._pending = False
                    self._show_body(L("翻译失败：%s", "Translation failed: %s") % msg[2], "err")
                    self.app.set_status("翻译失败（%s）：%s" % (self.engine_name(), msg[2]))
        except queue.Empty:
            pass
        if self._pending and self.winfo_exists():
            self._poll_job = self.after(60, self._poll)

    # ---- 顶部按钮
    def _sync_buttons(self):
        self.btn_engine.configure(text=L("引擎：%s", "Engine: %s") % self.engine_name())
        if self.engine == "baidu":
            self.btn_key.pack(side="right", padx=4, pady=3)
        else:
            self.btn_key.pack_forget()

    def _cycle_engine(self):
        keys = [k for k, _ in TR_ENGINES]
        i = (keys.index(self.engine) + 1) % len(keys) if self.engine in keys else 0
        self.set_engine(keys[i])

    def set_engine(self, key):
        self.engine = key
        cfg = self.app._tr_config()
        cfg["engine"] = key
        save_config(cfg)
        self._sync_buttons()
        self.app.set_status("翻译引擎：%s" % self.engine_name())
        if self.src_text:
            self.start(self.src_text, self.direction, reposition=False)

    def _edit_keys(self):
        BaiduKeyDialog(self, self.app)

    def _copy(self):
        if not self.result:
            return
        text = join_continuous(self.result)      # 去掉换行，复制出来是连续一段文字
        self.clipboard_clear()
        self.clipboard_append(text)
        self.update_idletasks()
        self.btn_copy.configure(text=L("已复制", "Copied"))
        if self._copy_job:
            self.after_cancel(self._copy_job)
        self._copy_job = self.after(1200, self._reset_copy_label)
        self.app.set_status("译文已复制到剪贴板（%d 字）" % len(text))

    def _reset_copy_label(self):
        self._copy_job = None
        try:
            self.btn_copy.configure(text=L("复制", "Copy"))
        except tk.TclError:
            pass

    # ---- 位置与关闭
    def _on_configure(self, event):
        """窗口位置变了：不是程序摆的坐标，就是用户把便签拖到了别处 → 固定住。"""
        if event.widget is not self or self._placed_xy is None:
            return
        xy = (event.x, event.y)
        if xy == self._placed_xy:
            self._settled = True
            return
        if not self._settled:
            # 刚摆好位置时 Tk 还会报几次过渡性的坐标（窗口尚未落到最终位置），短暂忽略
            if time.time() - self._placed_at < 0.8:
                return
            self._settled = True
        self._placed_xy = xy
        if not self._pinned:
            self._pinned = True
            self.app.set_status(L("翻译便签已固定在当前位置（关闭便签后再翻译，会重新出现在选区旁）",
                                  "Translation note pinned here (close it and translate again to re-attach to the selection)"))

    def _place_near_selection(self):
        if self._pinned:            # 用户拖过：保持他放的位置
            self._placed = True
            return
        app = self.app
        self.update_idletasks()
        w = max(self.winfo_reqwidth(), 360)
        h = max(self.winfo_reqheight(), 120)
        x = y = None
        try:
            if app.sel is not None and app.sel_page is not None:
                px, py = app._page_origin(app.sel_page)
                x = app.canvas.winfo_rootx() + int(px + app.sel.x1 * app.zoom) + 16
                y = app.canvas.winfo_rooty() + int(py + app.sel.y0 * app.zoom)
        except Exception:
            pass
        if x is None:
            x = app.winfo_rootx() + app.winfo_width() - w - 48
            y = app.winfo_rooty() + 120
        sw, sh = self.winfo_screenwidth(), self.winfo_screenheight()
        x = min(max(8, x), max(8, sw - w - 8))
        y = min(max(8, y), max(8, sh - h - 56))
        self._placed_xy = (x, y)
        self._settled = False
        self._placed_at = time.time()
        self.geometry("+%d+%d" % (x, y))
        self._placed = True

    def close(self):
        self._pinned = False
        if self._poll_job:
            try:
                self.after_cancel(self._poll_job)
            except Exception:
                pass
            self._poll_job = None
        if self._copy_job:
            try:
                self.after_cancel(self._copy_job)
            except Exception:
                pass
            self._copy_job = None
        self._token += 1
        self._pending = False
        self.app.trans_note = None
        self.destroy()


class BaiduKeyDialog(tk.Toplevel):
    """填写百度翻译开放平台的 APPID 与密钥（保存在 %APPDATA%\\PureReader\\config.json）。"""

    def __init__(self, parent, app):
        super().__init__(parent)
        self.app = app
        self.title(L("百度翻译开放平台密钥", "Baidu Translate API Key"))
        self.resizable(False, False)
        self.attributes("-topmost", True)
        cfg = app._tr_config()
        frm = ttk.Frame(self, padding=(14, 12, 14, 10))
        frm.pack(fill="both", expand=True)
        ttk.Label(frm, style="Status.TLabel",
                  text=L("在 fanyi-api.baidu.com 注册并开通「通用文本翻译」后，把 APPID 和密钥填在这里：",
                         "Register at fanyi-api.baidu.com, enable text translation, then fill in APPID and key here:")
                  ).grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 8))
        self.v_appid = tk.StringVar(value=cfg.get("baidu_appid", ""))
        self.v_key = tk.StringVar(value=cfg.get("baidu_key", ""))
        ttk.Label(frm, text="APPID").grid(row=1, column=0, sticky="e", padx=(0, 6), pady=3)
        e1 = ttk.Entry(frm, textvariable=self.v_appid, width=38)
        e1.grid(row=1, column=1, sticky="w", pady=3)
        ttk.Label(frm, text=L("密钥", "Key")).grid(row=2, column=0, sticky="e", padx=(0, 6), pady=3)
        e2 = ttk.Entry(frm, textvariable=self.v_key, width=38)
        e2.grid(row=2, column=1, sticky="w", pady=3)
        btns = ttk.Frame(frm)
        btns.grid(row=3, column=0, columnspan=2, sticky="e", pady=(10, 0))
        ttk.Button(btns, text=L("取消", "Cancel"), style="Tool.TButton", command=self.destroy).pack(side="right", padx=(6, 0))
        ttk.Button(btns, text=L("保存", "Save"), style="Tool.TButton", command=self._save).pack(side="right")
        self.bind("<Return>", lambda e: self._save())
        self.bind("<Escape>", lambda e: self.destroy())
        self.update_idletasks()
        self.geometry("+%d+%d" % (parent.winfo_rootx() + 24, parent.winfo_rooty() + 46))
        e1.focus_set()

    def _save(self):
        cfg = self.app._tr_config()
        cfg["baidu_appid"] = self.v_appid.get().strip()
        cfg["baidu_key"] = self.v_key.get().strip()
        cfg["engine"] = "baidu"
        save_config(cfg)
        self.destroy()
        note = self.app.trans_note
        if note is not None and note.winfo_exists() and note.src_text:
            note.engine = "baidu"
            note._sync_buttons()
            note.start(note.src_text, note.direction, reposition=False)


# ---------------------------------------------------------------- 打印对话框
# ---------------------------------------------------------------- 打印预览 / 矩阵打印辅助
def _render_doc_page_image(doc, idx, px_per_pt):
    """把文档某页渲染成 PIL RGB 图（px_per_pt = 像素/点）。"""
    page = doc[idx]
    z = max(0.05, min(4.0, float(px_per_pt)))
    pix = page.get_pixmap(matrix=pymupdf.Matrix(z, z), alpha=False)
    return Image.frombytes("RGB", (pix.width, pix.height), pix.samples)


def _render_regular_preview(doc, idx, paper_w_mm, paper_h_mm, scale_mode="fit", scale_pct=100.0,
                            width_px=340, height_px=470, bg=(231, 234, 238)):
    """普通打印预览：把某页按 适合/实际大小/自定义 放到纸张上。返回 PIL RGB（画布大小）。"""
    canvas = Image.new("RGB", (width_px, height_px), bg)
    d = ImageDraw.Draw(canvas)
    pad = 16
    sc = min((width_px - 2 * pad) / max(paper_w_mm, 1.0), (height_px - 2 * pad) / max(paper_h_mm, 1.0))
    pw, ph = max(1, int(round(paper_w_mm * sc))), max(1, int(round(paper_h_mm * sc)))
    px0 = (width_px - pw) // 2
    py0 = (height_px - ph) // 2
    # 阴影 + 纸张
    d.rectangle([px0 + 4, py0 + 4, px0 + pw + 4, py0 + ph + 4], fill=(190, 194, 202) if bg[0] > 100 else (0, 0, 0))
    d.rectangle([px0, py0, px0 + pw - 1, py0 + ph - 1], fill=(255, 255, 255), outline=(170, 176, 186))
    page = doc[idx]
    rect = page.rect
    ppm = sc  # 预览里 1 mm 对应像素
    if scale_mode == "fit":
        inner_w = max(1.0, paper_w_mm - 8.0)
        inner_h = max(1.0, paper_h_mm - 8.0)
        page_w_mm = rect.width / 72.0 * 25.4
        page_h_mm = rect.height / 72.0 * 25.4
        k = min(inner_w / max(page_w_mm, 1e-3), inner_h / max(page_h_mm, 1e-3))
        target_w_mm = page_w_mm * k
        target_h_mm = page_h_mm * k
    else:
        pct = max(1.0, float(scale_pct)) / 100.0
        target_w_mm = rect.width / 72.0 * 25.4 * pct
        target_h_mm = rect.height / 72.0 * 25.4 * pct
    tw = max(1, int(round(target_w_mm * ppm)))
    th = max(1, int(round(target_h_mm * ppm)))
    try:
        # 控制预览渲染分辨率，避免大图浪费
        z = min(2.0, max(0.08, tw / max(rect.width, 1.0)))
        im = _render_doc_page_image(doc, idx, z)
        if im.size != (tw, th):
            im = im.resize((tw, th), Image.Resampling.LANCZOS)
        # 超出的部分裁掉（模拟打印纸裁切）
        x = px0 + (pw - tw) // 2
        y = py0 + (ph - th) // 2
        cx0, cy0 = max(0, -x), max(0, -y)
        sx0, sy0 = max(px0, x), max(py0, y)
        sx1, sy1 = min(px0 + pw, x + tw), min(py0 + ph, y + th)
        if sx1 > sx0 and sy1 > sy0:
            crop = im.crop((sx0 - x, sy0 - y, sx1 - x, sy1 - y))
            canvas.paste(crop, (sx0, sy0))
    except Exception:
        pass
    return canvas


def _render_matrix_sheet_pil(doc, pages, rows, cols, margin_mm, gap_mm,
                             paper_w_mm, paper_h_mm, sheet_index=0, px_width=None,
                             brightness_bg=None, guides=False):
    """生成矩阵打印的一张纸预览/打印位图。px_width 为 None 时按 200 DPI 生成打印用位图。
    每页在单元格内保持自身纵横比，按 min(宽比, 高比) 自动放大/缩小并居中。"""
    dpi = 200.0
    if px_width is None:
        scale = dpi / 25.4
    else:
        scale = float(px_width) / max(paper_w_mm, 1.0)
    W = max(8, int(round(paper_w_mm * scale)))
    H = max(8, int(round(paper_h_mm * scale)))
    img = Image.new("RGB", (W, H), (255, 255, 255))
    d = ImageDraw.Draw(img)
    per = max(1, int(rows) * int(cols))
    total_sheets = max(1, int(math.ceil(len(pages) / float(per)))) if pages else 1
    sheet_index = max(0, min(sheet_index, total_sheets - 1))
    chunk = pages[sheet_index * per:(sheet_index + 1) * per]
    m = max(0.0, float(margin_mm)) * scale
    g = max(0.0, float(gap_mm)) * scale
    rows, cols = max(1, int(rows)), max(1, int(cols))
    avail_w = max(1.0, W - 2 * m - (cols - 1) * g)
    avail_h = max(1.0, H - 2 * m - (rows - 1) * g)
    cw = avail_w / cols
    ch = avail_h / rows
    guide_col = (205, 210, 218) if not guides else (180, 196, 222)
    for k, idx in enumerate(chunk):
        r, c = divmod(k, cols)
        if r >= rows:
            break
        cx0 = m + c * (cw + g)
        cy0 = m + r * (ch + g)
        if guides:
            try:
                d.rectangle([cx0, cy0, cx0 + cw - 1, cy0 + ch - 1], outline=guide_col, width=1)
            except Exception:
                pass
        if idx is None or idx < 0 or idx >= doc.page_count:
            continue
        page = doc[idx]
        rect = page.rect
        if rect.width <= 0 or rect.height <= 0:
            continue
        s = min(cw / rect.width, ch / rect.height)
        if s <= 0:
            continue
        tw = max(1, int(round(rect.width * s)))
        th = max(1, int(round(rect.height * s)))
        # 渲染分辨率略高于目标尺寸，再 LANCZOS 缩小，文字边缘更干净
        try:
            z = min(4.0, max(0.1, s * 1.15))
            pim = _render_doc_page_image(doc, idx, z)
            if pim.size != (tw, th):
                pim = pim.resize((tw, th), Image.Resampling.LANCZOS)
            x = int(round(cx0 + (cw - tw) / 2.0))
            y = int(round(cy0 + (ch - th) / 2.0))
            img.paste(pim, (x, y))
        except Exception:
            continue
    if guides:
        # 纸张外框
        try:
            d.rectangle([0, 0, W - 1, H - 1], outline=(165, 171, 181), width=1)
        except Exception:
            pass
    return img, total_sheets


def _format_page_ranges(pages):
    """[0,1,2,4] -> '1-3,5'"""
    if not pages:
        return ""
    ps = sorted(set(int(p) for p in pages))
    out = []
    start = prev = ps[0]
    for p in ps[1:]:
        if p == prev + 1:
            prev = p
            continue
        out.append(("%d-%d" % (start + 1, prev + 1)) if start != prev else str(start + 1))
        start = prev = p
    out.append(("%d-%d" % (start + 1, prev + 1)) if start != prev else str(start + 1))
    return ",".join(out)


class MatrixPrintDialog(tk.Toplevel):
    """矩阵打印：把选定页面按 行×列 排到纸张上（可调边距/间距，带实时预览）。"""

    def __init__(self, parent, app, printer, base_pages, devmode, paper_mm, paper_name=""):
        super().__init__(parent)
        self.parent_dlg = parent
        self.app = app
        self.printer = printer
        self.base_pages = list(base_pages or [])
        self.devmode = devmode
        self.paper_w_mm, self.paper_h_mm = float(paper_mm[0]), float(paper_mm[1])
        self.paper_name = paper_name
        self.pal = theme_palette()
        self.title(L("矩阵打印", "Matrix Print"))
        self.resizable(False, False)
        self.transient(parent)
        self.configure(padx=16, pady=12, bg=theme_palette()["bg"])
        try:
            _set_dark_titlebar(self, THEME == "dark")
        except Exception:
            pass
        self.protocol("WM_DELETE_WINDOW", self._cancel)
        self._photo = None
        self._preview_job = None
        self._sheet_idx = 0
        self._setting_grid = False
        self._auto_grid = True
        self._printing = False

        n = app.doc.page_count
        sel = sorted(i for i in (getattr(app, "selection", set()) or set()) if 0 <= i < n)
        if not sel:
            sel = [min(app.cur, n - 1)]
        cur = [min(app.cur, n - 1)]
        allp = list(range(n))
        base = [p for p in self.base_pages if 0 <= p < n]
        self._sources = []
        seen = set()
        def add_src(label, pages):
            key = tuple(pages)
            if not pages or key in seen:
                return
            seen.add(key)
            self._sources.append((label, pages))
        if len(sel) > 1:
            add_src(L("主窗口选中的页（%d 页）", "Selected in main window (%d pages)") % len(sel), sel)
        add_src(L("全部页面（%d 页）", "All pages (%d pages)") % len(allp), allp)
        add_src(L("当前页（第 %d 页）", "Current page (page %d)") % (app.cur + 1), cur)
        add_src(L("打印范围（%d 页）", "Print range (%d pages)") % len(base), base)
        # 默认：若主窗口多选了页面，就用选中页；否则用打印范围（若全选/未选则等同全部）
        if len(sel) > 1:
            default_pages = sel
        else:
            default_pages = base if base else allp
        self._default_pages = default_pages

        wrap = ttk.Frame(self)
        wrap.pack(fill="both", expand=True)
        left = ttk.Frame(wrap)
        left.pack(side="left", fill="y")
        right = ttk.Frame(wrap, padding=(14, 0, 0, 0))
        right.pack(side="left", fill="both", expand=True)

        ttk.Label(left, text=L("页面来源：", "Pages from:")).pack(anchor="w")
        labels = [s[0] for s in self._sources]
        self.src_var = tk.StringVar()
        self.src_cb = ttk.Combobox(left, textvariable=self.src_var, values=labels,
                                   state="readonly", width=30)
        self.src_cb.pack(anchor="w", pady=(3, 10))
        # 选默认项
        def_pages = tuple(default_pages)
        def_idx = 0
        for i, (lab, pg) in enumerate(self._sources):
            if tuple(pg) == def_pages:
                def_idx = i
                break
        self.src_cb.current(def_idx)
        self.src_cb.bind("<<ComboboxSelected>>", self._on_source_change)

        gf = ttk.Labelframe(left, text=L(" 矩阵设置 ", " Grid "), padding=(10, 6))
        gf.pack(fill="x")
        self.rows_var = tk.StringVar(value="1")
        self.cols_var = tk.StringVar(value="1")
        self.margin_var = tk.StringVar(value="10")
        self.gap_var = tk.StringVar(value="6")
        for r, (label, var, lo, hi, unit) in enumerate((
                (L("行数：", "Rows:"), self.rows_var, 1, 12, ""),
                (L("列数：", "Columns:"), self.cols_var, 1, 12, ""),
                (L("边距（mm）：", "Margin (mm):"), self.margin_var, 0, 80, "mm"),
                (L("间距（mm）：", "Spacing (mm):"), self.gap_var, 0, 80, "mm"))):
            ttk.Label(gf, text=label).grid(row=r, column=0, sticky="e", padx=(0, 6), pady=4)
            sp = ttk.Spinbox(gf, from_=lo, to=hi, width=7, textvariable=var,
                             increment=1 if var in (self.rows_var, self.cols_var) else 0.5)
            sp.grid(row=r, column=1, sticky="w", pady=4)
            if unit:
                ttk.Label(gf, text=unit).grid(row=r, column=2, sticky="w", padx=(4, 0), pady=4)
        ttk.Label(left, text=L("每页在单元格内保持原始比例，\n自动缩放并居中放置；超出页数自动分张。",
                                "Each page keeps its aspect ratio and is\nauto-fitted and centered in its cell."),
                  style="Hint.TLabel", justify="left").pack(anchor="w", pady=(10, 0))

        # 右侧预览
        ttk.Label(right, text=L("矩阵预览", "Matrix preview")).pack(anchor="w")
        self.canvas = tk.Canvas(right, width=500, height=520, bg=self.pal["preview_canvas"],
                                highlightthickness=0, bd=0)
        self.canvas.pack(fill="both", expand=True, pady=(4, 4))
        nav = ttk.Frame(right)
        nav.pack(fill="x")
        self.btn_prev = ttk.Button(nav, text="◀", width=3, style="Tool.TButton",
                                   command=lambda: self._nav(-1))
        self.btn_prev.pack(side="left")
        self.sheet_var = tk.StringVar(value="")
        ttk.Label(nav, textvariable=self.sheet_var, anchor="center").pack(side="left", expand=True)
        self.btn_next = ttk.Button(nav, text="▶", width=3, style="Tool.TButton",
                                   command=lambda: self._nav(1))
        self.btn_next.pack(side="left")
        self.info_var = tk.StringVar(value="")
        ttk.Label(right, textvariable=self.info_var, style="Hint.TLabel").pack(anchor="w", pady=(4, 0))

        btns = ttk.Frame(self)
        btns.pack(fill="x", pady=(10, 0))
        ttk.Button(btns, text=L("取消", "Cancel"), style="Tool.TButton",
                   command=self._cancel).pack(side="right")
        self.btn_ok = ttk.Button(btns, text=L("打印", "Print"), style="Tool.TButton", command=self._ok)
        self.btn_ok.pack(side="right", padx=(0, 8))
        if not printer:
            self.btn_ok.state(["disabled"])

        # 初始网格根据页数自动推荐
        self._set_auto_grid(default_pages)
        for v in (self.rows_var, self.cols_var, self.margin_var, self.gap_var):
            v.trace_add("write", self._on_param_change)
        self.canvas.bind("<Configure>", lambda e: self._schedule_preview(60))
        self.bind("<Escape>", lambda e: self._cancel())
        self.bind("<Return>", lambda e: self._ok())

        # 居中到父对话框
        self.update_idletasks()
        try:
            px = parent.winfo_rootx() + (parent.winfo_width() - self.winfo_width()) // 2
            py = parent.winfo_rooty() + (parent.winfo_height() - self.winfo_height()) // 3
            self.geometry("+%d+%d" % (max(px, 0), max(py, 0)))
        except Exception:
            pass
        try:
            self.grab_set()
            self.focus_set()
        except Exception:
            pass
        self._schedule_preview(30)

    # ---- 页面来源 / 参数
    def _current_pages(self):
        try:
            idx = self.src_cb.current()
            if 0 <= idx < len(self._sources):
                return list(self._sources[idx][1])
        except Exception:
            pass
        return list(self._default_pages)

    def _set_auto_grid(self, pages):
        n = max(1, len(pages))
        aspect = self.paper_w_mm / max(self.paper_h_mm, 1.0)
        cols = max(1, min(4, int(round(math.sqrt(n * aspect)))))
        rows = int(math.ceil(n / float(cols)))
        if rows > 8:
            # 页数较多时优先多列，避免太长的纸
            cols = min(6, cols + 1)
            rows = int(math.ceil(n / float(cols)))
        self._setting_grid = True
        try:
            self.rows_var.set(str(max(1, rows)))
            self.cols_var.set(str(max(1, cols)))
        finally:
            self._setting_grid = False

    def _on_source_change(self, event=None):
        self._sheet_idx = 0
        if self._auto_grid:
            self._set_auto_grid(self._current_pages())
        self._schedule_preview()

    def _on_param_change(self, *args):
        if self._setting_grid:
            return
        # 用户手动改了行/列后，不再自动改网格
        try:
            if str(self.rows_var.get()) or str(self.cols_var.get()):
                self._auto_grid = False
        except Exception:
            pass
        self._schedule_preview()

    def _read_params(self, warn=False):
        try:
            rows = int(str(self.rows_var.get()).strip())
            cols = int(str(self.cols_var.get()).strip())
            if not (1 <= rows <= 12 and 1 <= cols <= 12):
                raise ValueError
        except Exception:
            if warn:
                messagebox.showwarning(APP_TITLE, L("行数和列数请输入 1–12 的整数", "Rows and columns must be integers from 1 to 12"), parent=self)
            return None
        try:
            margin = float(str(self.margin_var.get()).strip())
            gap = float(str(self.gap_var.get()).strip())
            if margin < 0 or gap < 0:
                raise ValueError
            if margin > 80 or gap > 80:
                raise ValueError
        except Exception:
            if warn:
                messagebox.showwarning(APP_TITLE, L("边距和间距请输入 0–80 之间的数值（mm）", "Margin and spacing must be between 0 and 80 mm"), parent=self)
            return None
        return rows, cols, margin, gap

    def _schedule_preview(self, delay=160):
        if self._preview_job is not None:
            try:
                self.after_cancel(self._preview_job)
            except Exception:
                pass
        self._preview_job = self.after(delay, self._update_preview)

    def _nav(self, step):
        params = self._read_params(False)
        pages = self._current_pages()
        if not params:
            total = 1
        else:
            rows, cols, _, _ = params
            total = max(1, int(math.ceil(len(pages) / float(max(1, rows * cols))))) if pages else 1
        self._sheet_idx = max(0, min(total - 1, self._sheet_idx + step))
        self._update_preview()

    def _update_preview(self):
        self._preview_job = None
        params = self._read_params(False)
        pages = self._current_pages()
        self.info_var.set(L("共 %d 页 · 纸张：%s（%.0f × %.0f mm）",
                            "%d pages · Paper: %s (%.0f × %.0f mm)")
                          % (len(pages), self.paper_name or L("当前纸张", "current paper"),
                             self.paper_w_mm, self.paper_h_mm))
        total = 1
        if params:
            rows, cols, margin, gap = params
            total = max(1, int(math.ceil(len(pages) / float(max(1, rows * cols))))) if pages else 1
            self._sheet_idx = max(0, min(total - 1, self._sheet_idx))
            cw = self.canvas.winfo_width()
            ch = self.canvas.winfo_height()
            if cw <= 10:
                cw, ch = 500, 520
            # 纸张在画布内可用的像素尺寸
            avail_w = max(60, cw - 36)
            avail_h = max(60, ch - 36)
            aspect = self.paper_w_mm / max(self.paper_h_mm, 1.0)
            if avail_w / avail_h > aspect:
                ph = avail_h
                pw = int(round(ph * aspect))
            else:
                pw = avail_w
                ph = int(round(pw / aspect))
            base = Image.new("RGB", (cw, ch), self.pal["preview_canvas"])
            if pages:
                try:
                    sheet, _tot = _render_matrix_sheet_pil(
                        self.app.doc, pages, rows, cols, margin, gap,
                        self.paper_w_mm, self.paper_h_mm,
                        sheet_index=self._sheet_idx, px_width=max(120, pw), guides=True,
                        brightness_bg=self.pal["preview_canvas"])
                    x = (cw - pw) // 2
                    y = (ch - ph) // 2
                    dd = ImageDraw.Draw(base)
                    dd.rectangle([x + 4, y + 4, x + pw + 4, y + ph + 4],
                                 fill=(0, 0, 0) if self.pal["preview_canvas"].startswith("#1") or self.pal["preview_canvas"].startswith("#0") else (188, 193, 201))
                    base.paste(sheet.resize((pw, ph), Image.Resampling.LANCZOS), (x, y))
                except Exception:
                    pass
            self._photo = ImageTk.PhotoImage(base)
            self.canvas.delete("all")
            self.canvas.create_image(cw // 2, ch // 2, image=self._photo)
            self.sheet_var.set(L("第 %d / %d 张", "Sheet %d / %d") % (self._sheet_idx + 1, total))
        else:
            self.sheet_var.set("")
        try:
            st = ["!disabled"] if total > 1 else ["disabled"]
            self.btn_prev.state(st if self._sheet_idx > 0 else ["disabled"])
            self.btn_next.state(st if self._sheet_idx < total - 1 else ["disabled"])
        except Exception:
            pass

    # ---- 打印
    def _cancel(self):
        if self._printing:
            return
        try:
            self.grab_release()
        except Exception:
            pass
        try:
            if self.parent_dlg is not None and self.parent_dlg.winfo_exists():
                self.parent_dlg.grab_set()
        except Exception:
            pass
        self.destroy()

    def _ok(self):
        if self._printing:
            return
        app = self.app
        if app.doc is None:
            self._cancel()
            return
        if not self.printer:
            messagebox.showwarning(APP_TITLE, L("没有可用的打印机，请先在 Windows 里添加打印机。", "No printer available — add a printer in Windows first."), parent=self)
            return
        params = self._read_params(True)
        if not params:
            return
        rows, cols, margin, gap = params
        pages = self._current_pages()
        if not pages:
            messagebox.showwarning(APP_TITLE, L("没有可打印的页面", "No pages to print"), parent=self)
            return
        output = None
        if "print to pdf" in self.printer.lower():
            base = app._base_name()
            target = filedialog.asksaveasfilename(
                parent=self, title=L("矩阵打印到 PDF 文件", "Matrix Print to PDF File"),
                defaultextension=".pdf",
                initialfile="%s_%s.pdf" % (base, L("矩阵打印", "matrix")),
                filetypes=[(L("PDF 文件", "PDF files"), "*.pdf")])
            if not target:
                return
            output = target
        self._printing = True
        try:
            self.btn_ok.state(["disabled"])
        except Exception:
            pass
        ok = app.do_print_matrix(
            self.printer, pages, rows, cols, margin, gap,
            self.paper_w_mm, self.paper_h_mm,
            output_path=output, devmode=self.devmode)
        self._printing = False
        if ok:
            try:
                app._print_dialog = None
                if self.parent_dlg is not None and self.parent_dlg.winfo_exists():
                    self.parent_dlg.destroy()
            except Exception:
                pass
            try:
                self.grab_release()
            except Exception:
                pass
            self.destroy()
        else:
            try:
                self.btn_ok.state(["!disabled"])
                self.grab_set()
            except Exception:
                pass

class PaperSetupDialog(tk.Toplevel):
    """「页面设置」：选择纸张规格（打印机支持的纸张列表）和方向（纵向/横向）。"""

    def __init__(self, dlg):
        super().__init__(dlg)
        self.dlg = dlg
        self.title(L("页面设置", "Page Setup"))
        self.transient(dlg)
        self.resizable(False, False)
        self.configure(padx=16, pady=12)
        self.pal = theme_palette()
        try:
            self.configure(bg=self.pal["bg"])
            _set_dark_titlebar(self, THEME == "dark")
        except Exception:
            pass
        self.papers = list(dlg.papers)
        self.result = None

        ttk.Label(self, text=L("纸张规格：", "Paper size:")).pack(anchor="w")
        lf = ttk.Frame(self)
        lf.pack(fill="both", expand=True, pady=(4, 8))
        sb = ttk.Scrollbar(lf, orient="vertical")
        self.lb = tk.Listbox(lf, height=12, width=46, activestyle="dotbox",
                             yscrollcommand=sb.set, exportselection=False,
                             bg=self.pal["field_bg"], fg=self.pal["field_text"],
                             selectbackground=self.pal["select_bg"],
                             selectforeground=self.pal["select_fg"],
                             highlightthickness=1, highlightbackground=self.pal["line"],
                             highlightcolor=self.pal["accent"], relief="flat")
        sb.config(command=self.lb.yview)
        sb.pack(side="right", fill="y")
        self.lb.pack(side="left", fill="both", expand=True)
        self._idx_map = []
        cur_idx = 0
        for i, p in enumerate(self.papers):
            txt = "%s  (%.0f × %.0f mm)" % (p["name"], p["w_mm"], p["h_mm"])
            self.lb.insert("end", txt)
            self._idx_map.append(p["id"])
            if p["id"] == dlg.paper_id:
                cur_idx = i
        if self.papers:
            self.lb.selection_set(cur_idx)
            self.lb.see(cur_idx)
        else:
            self.lb.insert("end", L("（该打印机未提供可选纸张列表）", "(No paper list from this printer)"))
            self.lb.config(state="disabled")

        of = ttk.Frame(self)
        of.pack(anchor="w", pady=(0, 4))
        ttk.Label(of, text=L("方向：", "Orientation:")).pack(side="left", padx=(0, 8))
        self.orient_var = tk.StringVar(value=dlg.orient_var.get())
        ttk.Radiobutton(of, text=L("纵向", "Portrait"), variable=self.orient_var, value="portrait").pack(side="left")
        ttk.Radiobutton(of, text=L("横向", "Landscape"), variable=self.orient_var, value="landscape").pack(side="left", padx=(10, 0))

        btns = ttk.Frame(self)
        btns.pack(anchor="e", pady=(12, 0))
        ttk.Button(btns, text=L("取消", "Cancel"), style="Tool.TButton", command=self._cancel).pack(side="right")
        ttk.Button(btns, text=L("确定", "OK"), style="Tool.TButton", command=self._ok).pack(side="right", padx=(0, 8))

        self.bind("<Return>", lambda e: self._ok())
        self.bind("<Escape>", lambda e: self._cancel())
        self.lb.bind("<Double-Button-1>", lambda e: self._ok())
        self.update_idletasks()
        try:
            x = dlg.winfo_rootx() + (dlg.winfo_width() - self.winfo_width()) // 2
            y = dlg.winfo_rooty() + (dlg.winfo_height() - self.winfo_height()) // 2
            self.geometry("+%d+%d" % (max(x, 0), max(y, 0)))
        except Exception:
            pass
        try:
            self.grab_set()
            self.focus_set()
        except Exception:
            pass

    def _cancel(self):
        self.result = None
        try:
            self.grab_release()
        except Exception:
            pass
        self.destroy()

    def _ok(self):
        paper_id, paper = self.dlg.paper_id, None
        if self.papers:
            sel = self.lb.curselection()
            if sel:
                idx = int(sel[0])
                if 0 <= idx < len(self.papers):
                    paper = self.papers[idx]
                    paper_id = paper["id"]
        self.result = {"paper_id": paper_id, "paper": paper,
                       "orientation": self.orient_var.get()}
        try:
            self.grab_release()
        except Exception:
            pass
        self.destroy()


class PrintDialog(tk.Toplevel):
    """打印：选打印机、打印范围（全部 / 当前页 / 页码）、份数、
    页面大小和处理（适合 / 实际大小 / 自定义缩放比例）、方向（纵向 / 横向）、
    双面打印（关闭 / 沿长边翻转 / 沿短边翻转）、页面设置（纸张规格）、打印机属性。"""

    ORIENT_TO_DM = {"portrait": 1, "landscape": 2}
    DM_TO_ORIENT = {1: "portrait", 2: "landscape"}
    DUPLEX_TO_DM = {"simplex": 1, "long": 2, "short": 3}
    DM_TO_DUPLEX = {1: "simplex", 2: "long", 3: "short"}

    def __init__(self, app):
        super().__init__(app)
        self.withdraw()   # 先在隐藏状态下建好界面并居中，避免左上角闪一下
        self.app = app
        self.title(L("打印", "Print"))
        self.resizable(False, False)
        self.transient(app)
        self.configure(padx=18, pady=14, bg=theme_palette()["bg"])
        try:
            _set_dark_titlebar(self, THEME == "dark")
        except Exception:
            pass
        self.protocol("WM_DELETE_WINDOW", self._cancel)

        printers, default = list_printers()
        self.printers = printers
        n = app.doc.page_count
        prefs = getattr(app, "_print_prefs", None) or {}
        self.prefs = prefs

        self.papers = []
        self.paper_id = 0
        self.paper_name = ""
        self._devmode = None
        self.pal = theme_palette()
        self.preview_on = False
        self._preview_pos = 0
        self._preview_job = None
        self._preview_photo = None
        self._geom_before_preview = None

        self.wrap = ttk.Frame(self)
        self.wrap.pack(fill="both", expand=True)
        frm = ttk.Frame(self.wrap)
        frm.pack(side="left", fill="both", expand=True)
        self._build_preview_panel()

        # ---- 打印机 + 属性
        ttk.Label(frm, text=L("打印机：", "Printer:")).grid(row=0, column=0, sticky="e", pady=5, padx=(0, 6))
        want = prefs.get("printer")
        if want in printers:
            cur = want
        elif default in printers:
            cur = default
        else:
            cur = printers[0] if printers else ""
        self.printer_var = tk.StringVar(value=cur)
        self.cb = ttk.Combobox(frm, textvariable=self.printer_var, values=printers,
                               state="readonly", width=38)
        self.cb.grid(row=0, column=1, sticky="w", pady=5)
        self.cb.bind("<<ComboboxSelected>>", self._on_printer_change)
        self.btn_props = ttk.Button(frm, text=L("属性…", "Properties…"), style="Tool.TButton",
                                    command=self._open_props)
        self.btn_props.grid(row=0, column=2, sticky="w", padx=(8, 0), pady=5)

        # ---- 打印范围
        ttk.Label(frm, text=L("打印范围：", "Pages:")).grid(row=1, column=0, sticky="ne", pady=(10, 3), padx=(0, 6))
        rf = ttk.Frame(frm)
        rf.grid(row=1, column=1, columnspan=2, sticky="w", pady=(10, 3))
        self.range_var = tk.StringVar(value=prefs.get("range", "all"))
        ttk.Radiobutton(rf, text=L("全部（共 %d 页）", "All (%d pages)") % n, variable=self.range_var, value="all",
                        command=self._on_range_change).pack(anchor="w")
        ttk.Radiobutton(rf, text=L("当前页（第 %d 页）", "Current page (page %d)") % (app.cur + 1), variable=self.range_var,
                        value="cur", command=self._on_range_change).pack(anchor="w", pady=(2, 0))
        row3 = ttk.Frame(rf)
        row3.pack(anchor="w", pady=(2, 0))
        ttk.Radiobutton(row3, text=L("指定页码：", "Custom pages:"), variable=self.range_var, value="custom",
                        command=self._on_range_change).pack(side="left")
        self.custom_var = tk.StringVar(value=prefs.get("custom", ""))
        self.ent = ttk.Entry(row3, textvariable=self.custom_var, width=18)
        self.ent.pack(side="left", padx=(2, 6))
        ttk.Label(rf, text=L("例：1-3,5（按当前整理后的顺序编号）", "e.g. 1-3,5 (numbered in current page order)"),
                  style="Hint.TLabel").pack(anchor="w", padx=(22, 0))

        # ---- 份数
        ttk.Label(frm, text=L("份数：", "Copies:")).grid(row=2, column=0, sticky="e", pady=(8, 4), padx=(0, 6))
        self.copies_var = tk.StringVar(value=str(prefs.get("copies", 1)))
        self.spin = ttk.Spinbox(frm, from_=1, to=99, width=6, textvariable=self.copies_var)
        self.spin.grid(row=2, column=1, sticky="w", pady=(8, 4))

        # ---- 页面大小和处理 / 方向 / 双面打印
        sf = ttk.Labelframe(frm, text=L(" 页面设置 ", " Page Settings "), padding=(10, 6))
        sf.grid(row=3, column=0, columnspan=3, sticky="ew", pady=(6, 2))
        for col in range(4):
            sf.columnconfigure(col, weight=1 if col in (1, 3) else 0)

        ttk.Label(sf, text=L("页面大小和处理：", "Page sizing & handling:")).grid(row=0, column=0, sticky="e", pady=4, padx=(0, 6))
        self._scale_map = {L("适合打印区域", "Fit to printable area"): "fit",
                           L("实际大小", "Actual size"): "actual",
                           L("自定义缩放比例", "Custom scale"): "custom"}
        self._scale_rev = {v: k for k, v in self._scale_map.items()}
        self.scale_mode_var = tk.StringVar(
            value=self._scale_rev.get(prefs.get("scale_mode", "fit"), self._scale_rev["fit"]))
        self.scale_cb = ttk.Combobox(sf, textvariable=self.scale_mode_var, state="readonly", width=16,
                                     values=list(self._scale_map.keys()))
        self.scale_cb.grid(row=0, column=1, sticky="w", pady=4)
        self.scale_cb.bind("<<ComboboxSelected>>", lambda e: self._sync())
        self.pct_var = tk.StringVar(value=str(prefs.get("scale_pct", 100)))
        self._custom_pct = str(prefs.get("scale_pct", 100))
        self._setting_pct = False
        self._last_scale_mode = None
        self.pct_ent = ttk.Entry(sf, textvariable=self.pct_var, width=6)
        self.pct_ent.grid(row=0, column=2, sticky="w", padx=(8, 2), pady=4)
        ttk.Label(sf, text="%").grid(row=0, column=3, sticky="w", pady=4)

        ttk.Label(sf, text=L("方向：", "Orientation:")).grid(row=1, column=0, sticky="e", pady=4, padx=(0, 6))
        # 显示为中文/英文，内部代号 portrait / landscape
        self._orient_map = {L("纵向", "Portrait"): "portrait", L("横向", "Landscape"): "landscape"}
        self._orient_rev = {v: k for k, v in self._orient_map.items()}
        self.orient_var = tk.StringVar(value=self._orient_rev["portrait"])
        self.orient_cb = ttk.Combobox(sf, textvariable=self.orient_var, state="readonly", width=16,
                                      values=list(self._orient_map.keys()))
        self.orient_cb.grid(row=1, column=1, sticky="w", pady=4)
        self.orient_cb.bind("<<ComboboxSelected>>",
                            lambda e: (self._refresh_scale_display(), self._schedule_preview(120)))
        self.pct_ent.bind("<FocusOut>", lambda e: self._schedule_preview(500))
        self.pct_ent.bind("<Return>", lambda e: self._schedule_preview(500))
        self.pct_ent.bind("<MouseWheel>", self._on_pct_wheel)
        self.pct_var.trace_add("write", self._on_pct_var_changed)
        self.custom_var.trace_add("write", lambda *a: (self._refresh_scale_display(), self._schedule_preview(250)))

        ttk.Label(sf, text=L("双面打印：", "Double-sided printing:")).grid(row=2, column=0, sticky="e", pady=4, padx=(0, 6))
        self._duplex_map = {L("关闭（单面）", "Off (single-sided)"): "simplex",
                            L("沿长边翻转", "Flip on long edge"): "long",
                            L("沿短边翻转", "Flip on short edge"): "short"}
        self._duplex_rev = {v: k for k, v in self._duplex_map.items()}
        self.duplex_var = tk.StringVar(value=self._duplex_rev["simplex"])
        self.duplex_cb = ttk.Combobox(sf, textvariable=self.duplex_var, state="readonly", width=16,
                                      values=list(self._duplex_map.keys()))
        self.duplex_cb.grid(row=2, column=1, sticky="w", pady=4)

        # ---- 纸张规格（页面设置）
        pf = ttk.Frame(frm)
        pf.grid(row=4, column=0, columnspan=3, sticky="ew", pady=(6, 0))
        self.btn_paper = ttk.Button(pf, text=L("页面设置…", "Page Setup…"), style="Tool.TButton",
                                    command=self._open_paper_setup)
        self.btn_paper.pack(side="left")
        self.paper_label = ttk.Label(pf, text="", style="Hint.TLabel")
        self.paper_label.pack(side="left", padx=(10, 0))

        # ---- 底部按钮
        btns = ttk.Frame(frm)
        btns.grid(row=5, column=0, columnspan=3, sticky="e", pady=(14, 0))
        ttk.Button(btns, text=L("取消", "Cancel"), style="Tool.TButton", command=self._cancel).pack(side="right")
        self.btn_ok = ttk.Button(btns, text=L("打印", "Print"), style="Tool.TButton", command=self._ok)
        self.btn_ok.pack(side="right", padx=(0, 8))
        self.btn_prev_toggle = ttk.Button(btns, text=L("显示预览 ▾", "Show Preview ▾"),
                                          style="Tool.TButton", command=self._toggle_preview)
        self.btn_prev_toggle.pack(side="left")
        self.btn_matrix = ttk.Button(btns, text=L("矩阵打印…", "Matrix Print…"),
                                     style="Tool.TButton", command=self._open_matrix)
        self.btn_matrix.pack(side="left", padx=(8, 0))
        if not printers:
            self.btn_ok.state(["disabled"])
            self.btn_props.state(["disabled"])
            self.btn_paper.state(["disabled"])
            self.btn_matrix.state(["disabled"])

        self.bind("<Return>", lambda e: self._ok())
        self.bind("<Escape>", lambda e: self._cancel())
        self._load_printer(cur, use_prefs=True)
        self._sync()
        self.update_idletasks()
        # 隐藏状态下按最终窗口大小算好位置，再显示，避免窗口在左上角闪一下
        try:
            w = max(self.winfo_reqwidth(), self.winfo_width())
            h = max(self.winfo_reqheight(), self.winfo_height())
            x = app.winfo_rootx() + (app.winfo_width() - w) // 2
            y = app.winfo_rooty() + (app.winfo_height() - h) // 3
            self.geometry("+%d+%d" % (max(x, 0), max(y, 0)))
        except Exception:
            pass
        self.deiconify()
        try:
            self.update_idletasks()
            # 实际映射后的窗口尺寸可能比隐藏时预估略大，再按真实宽高精确居中一次；
            # 此时窗口已在主窗口中部，不会从左上角闪过来
            w, h = self.winfo_width(), self.winfo_height()
            x = app.winfo_rootx() + (app.winfo_width() - w) // 2
            y = app.winfo_rooty() + (app.winfo_height() - h) // 3
            self.geometry("+%d+%d" % (max(x, 0), max(y, 0)))
            self.update_idletasks()
            self.lift()
            self.grab_set()
            self.ent.focus_set()
        except Exception:
            pass

    # ---------------------------------------------------------- 打印机相关
    def _load_printer(self, printer, use_prefs=False):
        """切换/初始化打印机：读默认 DEVMODE、纸张列表，并刷新界面控件。"""
        self.papers = list_printer_papers(printer) if printer else []
        self._devmode = get_printer_devmode(printer) if printer else None
        orient_dm, paper_id, duplex_dm = read_devmode_fields(self._devmode) or (1, 0, 1)
        orient = self.DM_TO_ORIENT.get(orient_dm, "portrait")
        duplex = self.DM_TO_DUPLEX.get(duplex_dm, "simplex")
        if use_prefs and self.prefs.get("printer") == printer:
            orient = self.prefs.get("orient", orient)
            duplex = self.prefs.get("duplex", duplex)
            saved_paper = self.prefs.get("paper_id")
            if saved_paper and any(p["id"] == saved_paper for p in self.papers):
                paper_id = saved_paper
        valid_ids = [p["id"] for p in self.papers]
        if paper_id and valid_ids and paper_id not in valid_ids:
            paper_id = valid_ids[0]
        self.paper_id = paper_id
        self.paper_name = ""
        for p in self.papers:
            if p["id"] == self.paper_id:
                self.paper_name = p["name"]
                break
        self.orient_var.set(self._orient_rev.get(orient, self._orient_rev["portrait"]))
        self.duplex_var.set(self._duplex_rev.get(duplex, self._duplex_rev["simplex"]))
        self._update_paper_label()
        self._preview_pos = 0
        self._refresh_scale_display()
        self._schedule_preview(120)

    def _update_paper_label(self):
        info = None
        for p in self.papers:
            if p["id"] == self.paper_id:
                info = p
                break
        if info:
            self.paper_label.config(text=L("纸张：%s（%.0f × %.0f mm）", "Paper: %s (%.0f × %.0f mm)")
                                    % (info["name"], info["w_mm"], info["h_mm"]))
        elif self.paper_id:
            self.paper_label.config(text=L("纸张：编号 %d", "Paper: #%d") % self.paper_id)
        else:
            self.paper_label.config(text=L("纸张：打印机默认", "Paper: printer default"))

    def _on_printer_change(self, event=None):
        self._load_printer(self.printer_var.get().strip(), use_prefs=False)

    def _current_orient(self):
        return self._orient_map.get(self.orient_var.get(), "portrait")

    def _current_duplex(self):
        return self._duplex_map.get(self.duplex_var.get(), "simplex")

    def _open_props(self):
        printer = self.printer_var.get().strip()
        if not printer:
            return
        try:
            newdev = show_printer_properties(printer, self._devmode, int(self.winfo_id()))
        except Exception as exc:
            messagebox.showerror(APP_TITLE, L("无法打开打印机属性：\n%s", "Cannot open printer properties:\n%s") % exc, parent=self)
            return
        if not newdev:
            return
        self._devmode = newdev
        o, p, d = read_devmode_fields(newdev) or (1, 0, 1)
        self.orient_var.set(self._orient_rev.get(self.DM_TO_ORIENT.get(o, "portrait")))
        self.duplex_var.set(self._duplex_rev.get(self.DM_TO_DUPLEX.get(d, "simplex")))
        if p and any(x["id"] == p for x in self.papers):
            self.paper_id = p
        self._update_paper_label()
        self._refresh_scale_display()
        self._schedule_preview(60)

    def _open_paper_setup(self):
        d = PaperSetupDialog(self)
        try:
            self.wait_window(d)
        except Exception:
            return
        res = getattr(d, "result", None)
        if not res:
            return
        self.paper_id = res.get("paper_id", self.paper_id)
        if res.get("paper"):
            self.paper_name = res["paper"]["name"]
        self.orient_var.set(self._orient_rev.get(res.get("orientation", "portrait")))
        self._update_paper_label()
        self._refresh_scale_display()
        self._schedule_preview(60)

    def _clamp_pct(self, value):
        try:
            return max(1, min(500, int(round(float(value)))))
        except (TypeError, ValueError):
            return 100

    def _mode(self):
        return self._scale_map.get(self.scale_mode_var.get(), "fit")

    def _current_preview_idx(self):
        pages = self._resolve_pages(warn=False) or []
        if pages:
            pos = max(0, min(getattr(self, "_preview_pos", 0), len(pages) - 1))
            return pages[pos]
        return self.app.cur if self.app.doc else 0

    def _fit_pct_for_current(self):
        """按当前页和纸张计算“适合打印区域”缩放后的百分比（与预览算法一致）。"""
        try:
            paper_w, paper_h = self._paper_size_mm()
            idx = self._current_preview_idx()
            r = self.app.doc[idx].rect
            pw = r.width / 72.0 * 25.4
            ph = r.height / 72.0 * 25.4
            if pw <= 0 or ph <= 0:
                return 100
            inner_w = max(1.0, paper_w - 8.0)
            inner_h = max(1.0, paper_h - 8.0)
            pct = min(inner_w / pw, inner_h / ph) * 100.0
            return max(1, min(500, int(round(pct))))
        except Exception:
            return 100

    def _set_pct_text(self, text):
        self._setting_pct = True
        try:
            self.pct_var.set(str(text))
        finally:
            self._setting_pct = False

    def _refresh_scale_display(self):
        """非自定义缩放模式下数值框保持灰色，但显示折算后的百分比。"""
        if not hasattr(self, "pct_var"):
            return
        sm = self._mode()
        if sm == "custom":
            return
        val = 100 if sm == "actual" else self._fit_pct_for_current()
        self._set_pct_text(str(val))

    def _on_pct_var_changed(self, *args):
        if getattr(self, "_setting_pct", False):
            return
        if self._mode() != "custom":
            return
        txt = str(self.pct_var.get()).strip().replace("％", "").replace("%", "")
        self._custom_pct = txt
        try:
            v = float(txt)
        except ValueError:
            return
        if not (1 <= v <= 500):
            return
        # 输入后等待约半秒再刷新打印预览
        self._schedule_preview(500)

    def _on_pct_wheel(self, event):
        """鼠标悬停在缩放数值上时滚轮逐 1 调节，最大 500；会自动切到自定义缩放。"""
        delta = getattr(event, "delta", 0)
        if not delta:
            return "break"
        step = 1 if delta > 0 else -1
        sm = self._mode()
        if sm == "custom":
            try:
                cur = float(str(self.pct_var.get()).strip().replace("％", "").replace("%", ""))
            except ValueError:
                cur = 100.0
            cur = self._clamp_pct(cur)
        else:
            cur = self._fit_pct_for_current() if sm == "fit" else 100
            self.scale_mode_var.set(self._scale_rev["custom"])
            self.pct_ent.state(["!disabled"])
            self._last_scale_mode = "custom"
        val = max(1, min(500, int(cur) + step))
        self._custom_pct = str(val)
        self._set_pct_text(str(val))
        self._schedule_preview(120)
        return "break"

    def _sync(self):
        if self.range_var.get() == "custom":
            self.ent.state(["!disabled"])
            self.ent.focus_set()
        else:
            self.ent.state(["disabled"])
        sm = self._mode()
        prev = getattr(self, "_last_scale_mode", None)
        if sm == "custom":
            if prev != "custom":
                self._set_pct_text(self._custom_pct or "100")
            self.pct_ent.state(["!disabled"])
        else:
            if prev == "custom":
                txt = str(self.pct_var.get()).strip()
                if txt:
                    self._custom_pct = txt
            self.pct_ent.state(["disabled"])
            self._refresh_scale_display()
        self._last_scale_mode = sm
        self._schedule_preview(250)

    def _on_range_change(self):
        self._preview_pos = 0
        self._sync()

    def _parse_pages(self, n, warn=True):
        """解析 “1-3,5,8-10” → 排序去重后的 0 起页号列表；不合法返回 None。"""
        txt = self.custom_var.get().replace("，", ",").replace("；", ",").replace(";", ",").strip()
        if not txt:
            if warn:
                messagebox.showwarning(APP_TITLE, L("请输入要打印的页码，例如 1-3,5", "Enter page numbers, e.g. 1-3,5"), parent=self)
            return None
        out = set()
        for part in txt.split(","):
            part = part.strip()
            if not part:
                continue
            try:
                if "-" in part:
                    a, b = part.split("-", 1)
                    a, b = int(a.strip()), int(b.strip())
                    if a > b:
                        a, b = b, a
                    rng = range(a, b + 1)
                else:
                    v = int(part)
                    rng = range(v, v + 1)
            except ValueError:
                if warn:
                    messagebox.showwarning(APP_TITLE, L("页码格式不对：「%s」\n请输入形如 1-3,5 的页码", "Invalid page format: \"%s\"\nUse a format like 1-3,5") % part, parent=self)
                return None
            for p in rng:
                if 1 <= p <= n:
                    out.add(p - 1)
        if not out:
            if warn:
                messagebox.showwarning(APP_TITLE, L("没有符合条件的页码（文档共 %d 页）", "No matching pages (document has %d pages)") % n, parent=self)
            return None
        return sorted(out)

    def _resolve_pages(self, warn=True):
        app = self.app
        if app.doc is None or not app.doc.page_count:
            return None
        n = app.doc.page_count
        rv = self.range_var.get()
        if rv == "all":
            return list(range(n))
        if rv == "cur":
            return [min(app.cur, n - 1)]
        return self._parse_pages(n, warn=warn)

    # ---------------------------------------------------------- 预览窗
    def _build_preview_panel(self):
        self.preview_wrap = ttk.Frame(self.wrap, padding=(14, 0, 0, 0))
        top = ttk.Frame(self.preview_wrap)
        top.pack(fill="x")
        ttk.Label(top, text=L("打印预览", "Print Preview"),
                  font=("Microsoft YaHei UI", 10, "bold")).pack(side="left")
        self.preview_page_var = tk.StringVar(value="")
        ttk.Label(top, textvariable=self.preview_page_var, style="Hint.TLabel").pack(side="right")
        self.preview_canvas = tk.Canvas(self.preview_wrap, width=360, height=480,
                                        bg=self.pal["preview_canvas"], highlightthickness=0, bd=0)
        self.preview_canvas.pack(fill="both", expand=True, pady=(4, 6))
        nav = ttk.Frame(self.preview_wrap)
        nav.pack(fill="x")
        self.btn_pv_prev = ttk.Button(nav, text="◀", width=3, style="Tool.TButton",
                                      command=lambda: self._nav_preview(-1))
        self.btn_pv_prev.pack(side="left")
        self.preview_page_var2 = tk.StringVar(value="")
        ttk.Label(nav, textvariable=self.preview_page_var2, anchor="center").pack(side="left", expand=True)
        self.btn_pv_next = ttk.Button(nav, text="▶", width=3, style="Tool.TButton",
                                      command=lambda: self._nav_preview(1))
        self.btn_pv_next.pack(side="left")

    def _paper_size_mm(self):
        w, h = 210.0, 297.0
        for p in self.papers:
            if p["id"] == self.paper_id:
                w, h = float(p["w_mm"]), float(p["h_mm"])
                break
        if self._current_orient() == "landscape":
            w, h = h, w
        return w, h

    def _toggle_preview(self):
        if not self.preview_on:
            self._geom_before_preview = self.geometry()
            self.preview_wrap.pack(side="right", fill="y")
            self.preview_on = True
            self.btn_prev_toggle.configure(text=L("隐藏预览 ▴", "Hide Preview ▴"))
            self.update_idletasks()
            try:
                self.geometry("%dx%d" % (self.winfo_reqwidth(), self.winfo_reqheight()))
            except Exception:
                pass
            self.after(40, self._update_preview)
        else:
            self.preview_wrap.pack_forget()
            self.preview_on = False
            self.btn_prev_toggle.configure(text=L("显示预览 ▾", "Show Preview ▾"))
            if self._geom_before_preview:
                try:
                    self.geometry(self._geom_before_preview)
                except Exception:
                    pass

    def _nav_preview(self, step):
        pages = self._resolve_pages(warn=False) or []
        if not pages:
            return
        self._preview_pos = max(0, min(len(pages) - 1, self._preview_pos + step))
        self._refresh_scale_display()
        self._update_preview()

    def _schedule_preview(self, delay=140):
        if not getattr(self, "preview_on", False):
            return
        if self._preview_job is not None:
            try:
                self.after_cancel(self._preview_job)
            except Exception:
                pass
        self._preview_job = self.after(delay, self._update_preview)

    def _update_preview(self):
        self._preview_job = None
        if not self.preview_on or not self.winfo_exists():
            return
        app = self.app
        pages = self._resolve_pages(warn=False) or []
        if not pages:
            self.preview_canvas.delete("all")
            self.preview_page_var.set("")
            self.preview_page_var2.set(L("无有效页码", "No valid pages"))
            return
        if self._preview_pos >= len(pages):
            self._preview_pos = len(pages) - 1
        if self._preview_pos < 0:
            self._preview_pos = 0
        idx = pages[self._preview_pos]
        self._refresh_scale_display()
        paper_w, paper_h = self._paper_size_mm()
        sm = self._mode()
        if sm == "actual":
            mode, pct = "actual", 100.0
        elif sm == "custom":
            mode = "custom"
            try:
                pct = float(str(self.pct_var.get()).strip().replace("％", "").replace("%", ""))
            except ValueError:
                pct = 100.0
            pct = max(1.0, min(500.0, pct))
        else:
            mode, pct = "fit", 100.0
        cw = self.preview_canvas.winfo_width()
        ch = self.preview_canvas.winfo_height()
        if cw <= 10 or ch <= 10:
            cw, ch = 360, 480
        bg = tuple(int(self.pal["preview_canvas"][i:i + 2], 16) for i in (1, 3, 5))
        try:
            im = _render_regular_preview(app.doc, idx, paper_w, paper_h, mode, pct,
                                         width_px=cw, height_px=ch, bg=bg)
            self._preview_photo = ImageTk.PhotoImage(im)
            self.preview_canvas.delete("all")
            self.preview_canvas.create_image(cw // 2, ch // 2, image=self._preview_photo)
        except Exception:
            pass
        self.preview_page_var.set(L("纸张 %.0f×%.0f mm", "Paper %.0f×%.0f mm") % (paper_w, paper_h))
        self.preview_page_var2.set(L("第 %d / %d 页（文档第 %d 页）",
                                     "Page %d / %d (doc page %d)")
                                   % (self._preview_pos + 1, len(pages), idx + 1))
        try:
            self.btn_pv_prev.state(["!disabled"] if self._preview_pos > 0 else ["disabled"])
            self.btn_pv_next.state(["!disabled"] if self._preview_pos < len(pages) - 1 else ["disabled"])
        except Exception:
            pass

    def _open_matrix(self):
        printer = self.printer_var.get().strip()
        if not printer:
            messagebox.showwarning(APP_TITLE, L("没有可用的打印机，请先在 Windows 里添加打印机。", "No printer available — add a printer in Windows first."), parent=self)
            return
        pages = self._resolve_pages(warn=True)
        if not pages:
            return
        orient = self._current_orient()
        duplex = self._current_duplex()
        devmode = build_printer_devmode(
            printer, self._devmode,
            orientation=self.ORIENT_TO_DM.get(orient),
            paper_id=self.paper_id or None,
            duplex=self.DUPLEX_TO_DM.get(duplex)) or self._devmode
        paper_mm = self._paper_size_mm()
        name = self.paper_name or ""
        for p in self.papers:
            if p["id"] == self.paper_id:
                name = p["name"]
                break
        try:
            MatrixPrintDialog(self, self.app, printer, pages, devmode, paper_mm, name)
        except Exception as exc:
            messagebox.showerror(APP_TITLE, L("无法打开矩阵打印：\n%s", "Cannot open matrix print:\n%s") % exc, parent=self)

    def _cancel(self):
        self.app._print_dialog = None
        self.destroy()

    def _ok(self):
        app = self.app
        if app.doc is None:
            self._cancel()
            return
        printer = self.printer_var.get().strip()
        if not printer:
            messagebox.showwarning(APP_TITLE, L("没有可用的打印机，请先在 Windows 里添加打印机。", "No printer available — add a printer in Windows first."), parent=self)
            return
        rv = self.range_var.get()
        pages = self._resolve_pages(True)
        if not pages:
            return
        try:
            copies = int(str(self.copies_var.get()).strip())
        except ValueError:
            copies = 1
        copies = max(1, min(99, copies))

        # 页面大小和处理
        sm = self._scale_map.get(self.scale_mode_var.get(), "fit")
        if sm == "actual":
            scale_mode, scale_pct = "actual", 100.0
        elif sm == "custom":
            try:
                scale_pct = float(str(self.pct_var.get()).strip().replace("％", "").replace("%", ""))
            except ValueError:
                messagebox.showwarning(APP_TITLE, L("自定义缩放比例请输入数字（1–500）", "Enter a number for custom scale (1–500)"), parent=self)
                return
            if not (1 <= scale_pct <= 500):
                messagebox.showwarning(APP_TITLE, L("自定义缩放比例需在 1–500 之间", "Custom scale must be between 1 and 500"), parent=self)
                return
            scale_mode = "custom"
        else:
            scale_mode, scale_pct = "fit", 100.0

        orient = self._current_orient()
        duplex = self._current_duplex()
        options = {"scale_mode": scale_mode, "scale_pct": scale_pct}

        # 组装最终 DEVMODE（方向/纸张/双面），失败就用打印机默认
        devmode = build_printer_devmode(
            printer, self._devmode,
            orientation=self.ORIENT_TO_DM.get(orient),
            paper_id=self.paper_id or None,
            duplex=self.DUPLEX_TO_DM.get(duplex)) or self._devmode

        output = None
        if "print to pdf" in printer.lower():
            base = app._base_name()
            target = filedialog.asksaveasfilename(
                parent=self, title=L("打印到 PDF 文件", "Print to PDF File"), defaultextension=".pdf",
                initialfile="%s_%s.pdf" % (base, L("打印", "print")),
                filetypes=[(L("PDF 文件", "PDF files"), "*.pdf")])
            if not target:
                return
            output = target
        app._print_prefs = {"printer": printer, "range": rv,
                            "custom": self.custom_var.get(), "copies": copies,
                            "orient": orient, "duplex": duplex, "paper_id": self.paper_id,
                            "scale_mode": scale_mode, "scale_pct": scale_pct}
        app._print_dialog = None
        self.destroy()
        app.do_print(printer, pages, copies, output, options=options, devmode=devmode)


# ---------------------------------------------------------------- 移动到页前对话框
class MovePageDialog(tk.Toplevel):
    """页面预览的「移动到页前」：输入目标页码，把选中的页面移动到该页前面。"""

    def __init__(self, app):
        super().__init__(app)
        self.app = app
        self.count = self.app.doc.page_count if self.app.doc else 0
        self.sel_count = len(self.app.selection)
        self.resizable(False, False)
        self.transient(app)
        self.configure(padx=18, pady=14)
        self.title(L("移动到页前", "Move Before Page"))
        frm = ttk.Frame(self)
        frm.pack(fill="both", expand=True)
        ttk.Label(frm, text=L("将选中的 %d 页移动到哪一页前面？", "Move the %d selected page(s) before which page?") % self.sel_count,
                  style="Status.TLabel").pack(anchor="w")
        row = ttk.Frame(frm)
        row.pack(anchor="w", pady=(8, 2))
        ttk.Label(row, text=L("目标页码：", "Target page:")).pack(side="left")
        self.var = tk.StringVar(value=str(self._default()))
        self.ent = ttk.Entry(row, textvariable=self.var, width=8, justify="center")
        self.ent.pack(side="left", padx=(4, 6))
        ttk.Label(row, text=L("／ 共 %d 页", "/ %d pages total") % self.count, style="Status.TLabel").pack(side="left")
        ttk.Label(frm, text=L("输入 1–%d 的页码，按回车确认；选中的页面会插到该页前面。",
                              "Enter a page number 1–%d and press Enter; the selected pages will be inserted before that page.") % self.count,
                  style="Hint.TLabel").pack(anchor="w", pady=(2, 2))
        self.err = ttk.Label(frm, text="", style="Status.TLabel", foreground="#b3261e")
        self.err.pack(anchor="w", pady=(0, 6))
        btns = ttk.Frame(frm)
        btns.pack(fill="x")
        ttk.Button(btns, text=L("取消", "Cancel"), style="Tool.TButton", command=self._cancel).pack(side="right")
        ttk.Button(btns, text=L("确定", "OK"), style="Tool.TButton", command=self._ok).pack(side="right", padx=(0, 6))
        self.bind("<Return>", lambda e: self._ok())
        self.bind("<Escape>", lambda e: self._cancel())
        self.protocol("WM_DELETE_WINDOW", self._cancel)
        self.update_idletasks()
        try:
            x = app.winfo_rootx() + (app.winfo_width() - self.winfo_width()) // 2
            y = app.winfo_rooty() + (app.winfo_height() - self.winfo_height()) // 3
            self.geometry("+%d+%d" % (max(x, 0), max(y, 0)))
        except Exception:
            pass
        try:
            self.grab_set()
            self.ent.focus_set()
            self.ent.selection_range(0, "end")
        except Exception:
            pass

    def _default(self):
        sel = sorted(self.app.selection)
        if not sel or not self.count:
            return 1
        return min(max(sel[0], 1), self.count)

    def _cancel(self):
        try:
            if self.app._move_dialog is self:
                self.app._move_dialog = None
        except Exception:
            pass
        try:
            self.destroy()
        except Exception:
            pass

    def _ok(self):
        raw = self.var.get().strip()
        try:
            num = int(raw)
        except ValueError:
            self.err.configure(text=L("请输入页码数字（1–%d）", "Please enter a page number (1–%d)") % self.count)
            return
        if not (1 <= num <= self.count):
            self.err.configure(text=L("页码超出范围：请输入 1–%d", "Out of range: enter 1–%d") % self.count)
            return
        self._cancel()
        self.app.move_selection_before(num - 1)


class FindDialog(tk.Toplevel):
    """查找对话框（2.03，Ctrl+F 呼出）：在整篇文档的文字层里查找，回车下一处、Shift+回车上一处、Esc 关闭。
    不跑 OCR（搜索要即输即得）；没有文字层的图片页 / 扫描页请用文字选择模式里的 OCR 取字。"""

    def __init__(self, app, initial=""):
        super().__init__(app)
        self.withdraw()                     # 先藏起来，摆好位置再显示，避免在左上角闪一下
        self.app = app
        self._job = None
        self._closed = False
        self.title(L("查找", "Find"))
        try:
            self.attributes("-toolwindow", True)
        except tk.TclError:
            pass
        try:
            self.transient(app)
        except tk.TclError:
            pass
        self.resizable(False, False)
        self.configure(padx=14, pady=10)

        self.var = tk.StringVar(value=initial or "")
        self.case_var = tk.BooleanVar(value=False)

        row = ttk.Frame(self)
        row.pack(fill="x")
        ttk.Label(row, text=L("查找：", "Find:"), style="Status.TLabel").pack(side="left")
        self.entry = ttk.Entry(row, textvariable=self.var, width=32)
        self.entry.pack(side="left", padx=(4, 0), ipady=2)

        row2 = ttk.Frame(self)
        row2.pack(fill="x", pady=(9, 0))
        self.btn_prev = ttk.Button(row2, text=L("上一处", "Previous"), style="Tool.TButton", width=7,
                                   command=lambda: self._step(-1))
        self.btn_prev.pack(side="left")
        self.btn_next = ttk.Button(row2, text=L("下一处", "Next"), style="Tool.TButton", width=7,
                                   command=lambda: self._step(1))
        self.btn_next.pack(side="left", padx=(4, 12))
        self.chk_case = ttk.Checkbutton(row2, text=L("区分大小写", "Match case"), variable=self.case_var,
                                        command=self._run_search)
        self.chk_case.pack(side="left")
        ttk.Button(row2, text=L("关闭", "Close"), style="Tool.TButton", width=5,
                   command=self.close).pack(side="right")

        self.count = ttk.Label(self, text="", style="Hint.TLabel", anchor="w")
        self.count.pack(fill="x", pady=(6, 0))

        self.entry.bind("<Return>", self._on_return)
        self.entry.bind("<KP_Enter>", self._on_return)
        self.entry.bind("<Shift-Return>", lambda e: self._step(-1))
        self.bind("<Escape>", lambda e: self.close())
        self.protocol("WM_DELETE_WINDOW", self.close)
        self._trace = self.var.trace_add("write", self._on_var)

        self.update_idletasks()
        try:
            x = app.canvas.winfo_rootx() + app.canvas.winfo_width() - self.winfo_reqwidth() - 26
            y = app.canvas.winfo_rooty() + 14
            self.geometry("+%d+%d" % (max(x, 0), max(y, 0)))
        except Exception:
            pass
        self.deiconify()
        try:
            self.lift()
        except Exception:
            pass
        self.entry.focus_set()
        self.entry.selection_range(0, "end")
        if (initial or "").strip():
            self._run_search()
        else:
            self._set_count(L("输入要查找的文字，回车查下一处", "Type text to find; Enter for next"))
            self._set_buttons(False)

    # ---- 内部
    def _set_count(self, text):
        try:
            self.count.configure(text=text)
        except tk.TclError:
            pass

    def _set_buttons(self, enabled):
        for b in (self.btn_prev, self.btn_next):
            try:
                b.state(["!disabled"] if enabled else ["disabled"])
            except tk.TclError:
                pass

    def _cancel_job(self):
        if self._job is not None:
            try:
                self.after_cancel(self._job)
            except Exception:
                pass
            self._job = None

    def _on_var(self, *_):
        self._cancel_job()
        if not self._closed:
            self._job = self.after(220, self._run_search)

    def _on_return(self, event=None):
        self._step(1)
        return "break"

    def _run_search(self):
        self._cancel_job()
        if self._closed:
            return
        q = self.var.get()
        if not q.strip():
            self.app.clear_find(keep_query=True)
            self._set_count(L("输入要查找的文字，回车查下一处", "Type text to find; Enter for next"))
            self._set_buttons(False)
            return
        self.app.find_text(q, bool(self.case_var.get()))
        self.refresh_label()

    def _step(self, step):
        self._cancel_job()
        if self._closed:
            return "break"
        q = self.var.get()
        if not q.strip():
            return "break"
        if not self.app._find_hits or self.app._find_query != q or self.app._find_case != bool(self.case_var.get()):
            self._run_search()
            return "break"
        self.app.find_step(step)
        self.refresh_label()
        return "break"

    def refresh_label(self):
        """按主窗口当前的查找状态刷新「第 x / y 处」。"""
        if self._closed:
            return
        hits = self.app._find_hits
        n = len(hits)
        self._set_buttons(n > 0)
        if n <= 0:
            self._set_count(L("未找到「%s」", "No matches for \"%s\"") % self.var.get().strip())
            return
        k = max(0, min(self.app._find_idx, n - 1))
        h = hits[k]
        self._set_count(L("第 %d / %d 处 · 第 %d 页", "Match %d of %d · page %d")
                        % (k + 1, n, h["page"] + 1))

    def refresh_after_doc_change(self):
        """文档内容变了（编辑 / 撤销 / 旋转 / 增删页）：等主窗口改完再按原关键词重查一遍。"""
        self._cancel_job()
        if not self._closed:
            self._job = self.after(260, self._run_search)

    def present(self):
        """已经从其它入口再次按 Ctrl+F：把对话框带到前面、全选关键词。"""
        try:
            self.deiconify()
            self.lift()
        except Exception:
            pass
        self.entry.focus_set()
        self.entry.select_range(0, "end")

    def close(self):
        if self._closed:
            return
        self._closed = True
        self._cancel_job()
        try:
            self.var.trace_remove("write", self._trace)
        except Exception:
            pass
        try:
            self.app.clear_find(quiet=True)
        except Exception:
            pass
        try:
            if self.app._find_dialog is self:
                self.app._find_dialog = None
        except Exception:
            pass
        try:
            self.destroy()
        except Exception:
            pass
        try:
            self.app.canvas.focus_set()
        except Exception:
            pass


# ---------------------------------------------------------------- 主程序
class PDFReader(tk.Tk):
    def __init__(self):
        super().__init__()
        self.withdraw()   # 先隐藏，等界面建好、窗口居中定位后再显示，避免启动时在左上角闪一下
        global LANG, THEME_MODE, THEME
        try:
            _cfg0 = load_config()
            if _cfg0.get("lang") in ("zh", "en"):
                LANG = _cfg0["lang"]
            if _cfg0.get("theme") in ("auto", "light", "dark"):
                THEME_MODE = _cfg0["theme"]
        except Exception:
            pass
        THEME = resolve_theme()
        self._hint_text = ""
        self.title(APP_TITLE)
        try:
            _ico = _resource_path("app_icon.ico")
            self._app_icon_path = _ico
            if os.path.exists(_ico):
                self.iconbitmap(_ico)
                _apply_native_window_icon(self, _ico)
        except Exception:
            self._app_icon_path = ""
        sw, sh = self.winfo_screenwidth(), self.winfo_screenheight()
        w = min(1520, max(940, sw - 40))
        h = min(880, max(600, sh - 100))
        self.geometry("%dx%d+%d+%d" % (w, h, max(0, (sw - w) // 2), max(0, (sh - h) // 3)))
        self.minsize(820, 560)

        self.doc = None
        self.path = None
        self._source_path = None      # 最近打开文件的原始路径（txt/md/docx/图片也记在这里）
        self._doc_name = ""           # 最近打开 / 另存后的文件名（用于另存默认名、打印、标题）
        self._single_image_path = None  # 当前是「打开单个图片文件」时记下该图片路径（「载全图片」仅此时可用）
        self._ppt_source_path = None    # 当前是直接阅读的单个 PPT/PPTX 时记下原始文件路径（保存时再导出 PDF）
        self._move_dialog = None
        self._lang_widgets = []
        self.dirty = False
        self.cur = 0
        self.zoom = 1.0
        self.scroll_y = 0.0        # 连续模式的纵向滚动量
        self.scroll_x = 0.0        # 横向滚动量（0 = 居中；放大超过阅读区后可用中键 / 方向键左右移动）
        self.ox = 0.0              # 单页模式的页面左上角
        self.oy = 0.0
        self.page_px = (1, 1)
        self.layout = []           # [(页号, 顶部y, 宽, 高)]
        self.content_h = 0.0
        self._pix_cache = {}
        self._pix_px = {}            # 位图键 → 像素数（用于按总像素预算淘汰）
        self._raster_px = {}         # 位图键 → 实际栅格化像素数（超限时小于显示像素）
        self._pil_cache = {}
        self._page_items = {}        # 页 → (画布图片项 id, PhotoImage)：滚动 / 平移时只移动已有图片项
        self._render_job = None      # 缩放时合并重绘的定时器
        self._chars_cache = {}
        self._lines_cache = {}
        self._ocr_layer_cache = {}   # 页 → OCR 字符列表（None 表示识别过但没有结果 / 失败）
        self._ocr_lines_cache = {}
        self._ocr_err = ""
        self._photo = None

        self.sel_page = None
        self.sel = None
        self.sel_text = None
        self.sel_rects = []
        self.sel_layer = "text"     # text = 文字层 / ocr = 图片 OCR 层
        self._drag = None
        self._print_dialog = None
        self._print_prefs = None

        # 手绘涂鸦：笔迹以 PDF Ink 批注保存，缩放不失真，支持撤销
        self.doodle_on = False
        self.doodle_width = 2.5       # 页面 pt，不随屏幕缩放改变实际粗细
        self.doodle_color = "#202124"  # 默认黑色（与 DoodleMenu.COLORS 第一项一致）
        self._doodle_points = []      # 当前笔迹 [(页面 pt x, y), ...]
        self._doodle_canvas_points = []

        self.selection = set()
        self.anchor = 0
        self._thumb_photos = []
        self._thumb_items = []
        self._thumb_drag = None

        self.mode = "box"           # box | text
        self.wheel_flip = False
        self.cross_page = True
        self.fit_mode = "width"
        self.preview_on = True
        self.thumb_w = THUMB_W          # 左侧页面预览宽度（像素）——每次启动恢复默认 THUMB_W，不写配置
        self._preview_dragging = None
        self._preview_reflow_job = None
        self._ext_dropmark_y = None
        self.fullscreen = False
        self.undo_stack = []
        self._undo_meta = []          # 与 undo_stack 一一对应：记录这一步是什么操作（涂鸦撤销可原地删批注，不必整档回滚）
        self._retired_photos = []     # 已退出缓存的旧位图：等新页面画上画布后再释放，避免擦除瞬间画布空白
        self._doodle_popup = None
        self._last_size = (0, 0)
        self._resize_job = None
        self._anim_until = 0.0        # 系统最大化 / 还原 / 贴靠动画播放期间，重排重绘先按住，等动画播完再一次性做
        self._root_wh = None
        self._root_state = None
        self._fade_job = None
        self._fade_photo = None
        self.trans_note = None       # 翻译便签小窗
        self._find_dialog = None     # 查找对话框（2.03）
        self._find_hits = []         # 查找命中：[{page, layer, rects, union, c0, c1}, ...]
        self._find_idx = -1
        self._find_query = ""
        self._find_case = False
        self._thumb_gen = 0          # 缩略图批次代号：重建后旧批次自动作废
        self._thumb_pending = {}
        self._thumb_photo_by_idx = {}
        self._thumb_job = None
        self._tr_cache = {}
        self._tr_cfg = None

        self._style()
        self._build_ui()
        self._bind_keys()
        try:
            self.bind_all("<Map>", self._on_toplevel_map, add="+")
            self.after(80, lambda: _set_dark_titlebar(self, THEME == "dark"))
        except Exception:
            pass
        self._update_toolbar_state()
        self._sync_toggles()
        self._drop_seen = 0
        self._drop_job = None
        self._enable_drop()
        self._drop_job = self.after(80, self._poll_drops)
        self.after(1500, self._poll_system_theme)
        _argv_files = [a for a in sys.argv[1:] if os.path.isfile(a)]
        if _argv_files:
            self.after(120, lambda: self.open_files(_argv_files))
        # 定位与布局都在隐藏状态下完成；显示时先以透明状态映射窗口，等首帧界面绘制完成后
        # 再显出，避免窗口刚出现时中部先闪一下白底
        try:
            self.update_idletasks()
            try:
                self.attributes("-alpha", 0.0)
                transparent_start = True
            except Exception:
                transparent_start = False
            self.deiconify()
            try:
                _apply_native_window_icon(self)
            except Exception:
                pass
            if transparent_start:
                self.update()   # 在透明状态下让 Tk 完成首帧布局与绘制
                try:
                    self._enable_drop()
                except Exception:
                    pass
                self.after(150, self._reveal_startup)
            else:
                self.lift()
        except Exception:
            pass

    def _reveal_startup(self):
        """启动首帧绘制完成后显现主窗口。"""
        try:
            self.attributes("-alpha", 1.0)
            self.lift()
            _apply_native_window_icon(self)
        except Exception:
            pass
        try:
            self._enable_drop()   # 透明启动会重置窗口扩展样式，显现后重新挂接拖放
        except Exception:
            pass

    # ------------------------------------------------------------ 外观
    def _style(self):
        self.option_add("*Font", FONT)
        p = theme_palette()
        self.configure(bg=p["bg"])
        style = ttk.Style(self)
        if THEME == "dark":
            try:
                style.theme_use("clam")
            except tk.TclError:
                pass
        else:
            try:
                style.theme_use("vista")
            except tk.TclError:
                pass
        style.configure("TFrame", background=p["bg"])
        style.configure("TLabel", background=p["bg"], foreground=p["text"])
        style.configure("TCheckbutton", background=p["bg"], foreground=p["text"])
        style.map("TCheckbutton", background=[("active", p["bg"])],
                  foreground=[("disabled", p["disabled"])])
        style.configure("TRadiobutton", background=p["bg"], foreground=p["text"])
        style.map("TRadiobutton", background=[("active", p["bg"])],
                  foreground=[("disabled", p["disabled"])])
        if THEME == "dark":
            # 深色对话框分组框：柔和灰细线（clam 默认 light/darkcolor 会画出亮白边）
            style.configure("TLabelframe", background=p["bg"], foreground=p["text"],
                            bordercolor=p["frame_border"], lightcolor=p["frame_border"],
                            darkcolor=p["frame_border"], borderwidth=1, relief="solid")
        else:
            style.configure("TLabelframe", background=p["bg"], foreground=p["text"],
                            bordercolor=p["line"])
        style.configure("TLabelframe.Label", background=p["bg"], foreground=p["text"])
        style.configure("Toolbar.TFrame", background=p["bar"])
        style.configure("Panel.TFrame", background=p["panel"])
        style.configure("Hint.TLabel", foreground=p["muted"], background=p["bg"], font=FONT_S)
        style.configure("Status.TLabel", foreground=p["status"], background=p["bg"], font=FONT_S)
        style.configure("Zoom.TLabel", foreground=p["zoom"], background=p["bar"], font=FONT)
        style.configure("TSeparator", background=p["line"])
        if THEME == "dark":
            btn_opts = dict(background=p["button_bg"], foreground=p["text"],
                            bordercolor=p["border"], lightcolor=p["button_bg"],
                            darkcolor=p["button_bg"], focuscolor=p["accent"],
                            insertcolor=p["text"], relief="raised")
            for name, extra in (("TButton", dict(padding=(7, 2), anchor="center")),
                                ("Tool.TButton", dict(padding=(5, 2), font=FONT, anchor="center")),
                                ("Rotate.TButton", dict(padding=(0, 0), font=("Segoe UI Symbol", 11), anchor="center")),
                                ("Note.TButton", dict(padding=(5, 1), font=FONT_S, anchor="center"))):
                style.configure(name, **btn_opts, **extra)
                style.map(name,
                          background=[("disabled", p["bg"]), ("pressed", p["button_pressed"]),
                                      ("active", p["button_active"])],
                          foreground=[("disabled", p["disabled"])],
                          bordercolor=[("focus", p["accent"]), ("active", p["border"])])
            for name in ("TEntry", "TSpinbox", "TCombobox"):
                style.configure(name, fieldbackground=p["field_bg"], background=p["button_bg"],
                                foreground=p["field_text"], arrowcolor=p["text"],
                                bordercolor=p["border"], lightcolor=p["field_bg"],
                                darkcolor=p["field_bg"], insertcolor=p["text"])
                style.map(name,
                          fieldbackground=[("readonly", p["field_bg"]), ("disabled", p["bg"])],
                          foreground=[("disabled", p["disabled"])],
                          background=[("active", p["button_active"])],
                          bordercolor=[("focus", p["accent"])])
            style.configure("Vertical.TScrollbar", troughcolor=p["panel"], background=p["button_bg"],
                            bordercolor=p["line"], arrowcolor=p["text"], lightcolor=p["button_bg"],
                            darkcolor=p["button_bg"])
            style.map("Vertical.TScrollbar", background=[("active", p["button_active"])])
            style.configure("Horizontal.TScrollbar", troughcolor=p["panel"], background=p["button_bg"],
                            bordercolor=p["line"], arrowcolor=p["text"], lightcolor=p["button_bg"],
                            darkcolor=p["button_bg"])
            style.map("Horizontal.TScrollbar", background=[("active", p["button_active"])])
            style.configure("TNotebook", background=p["bg"], bordercolor=p["line"])
            style.configure("TNotebook.Tab", background=p["button_bg"], foreground=p["text"])
            style.map("TNotebook.Tab", background=[("selected", p["button_active"])])
        else:
            style.configure("TButton", padding=(7, 2), anchor="center")
            style.configure("Tool.TButton", padding=(5, 2), font=FONT, anchor="center")
            style.configure("Rotate.TButton", padding=(0, 0), font=("Segoe UI Symbol", 11), anchor="center")
            style.configure("Note.TButton", padding=(5, 1), font=FONT_S, anchor="center")

    def _on_toplevel_map(self, event):
        try:
            w = event.widget
            if isinstance(w, tk.Toplevel) and w is not self and not w.overrideredirect():
                _set_dark_titlebar(w, THEME == "dark")
        except Exception:
            pass

    def _apply_theme(self, theme=None, mode=None):
        """应用浅色/深色主题到主窗口现有控件（供主题切换与随系统自动切换调用）。"""
        global THEME, THEME_MODE
        if mode in ("auto", "light", "dark"):
            THEME_MODE = mode
        THEME = resolve_theme() if theme is None else theme
        p = theme_palette()
        try:
            self._style()
        except Exception:
            pass
        try:
            self.configure(bg=p["bg"])
            _set_dark_titlebar(self, THEME == "dark")
        except Exception:
            pass
        try:
            for w in self.winfo_children():
                if isinstance(w, tk.Toplevel) and not w.overrideredirect():
                    try:
                        w.configure(bg=p["bg"])
                        _set_dark_titlebar(w, THEME == "dark")
                    except Exception:
                        pass
        except Exception:
            pass
        try:
            # 页面预览区背景：深色主题与阅读区一致（黑色），浅色主题恢复浅灰
            preview_bg = p["canvas"] if THEME == "dark" else p["thumb"]
            self.thumb_canvas.configure(bg=preview_bg)
            if hasattr(self, "thumb_wrap"):
                self.thumb_wrap.configure(bg=preview_bg)
            self.preview_grip.configure(bg=p["line"])
        except Exception:
            pass
        try:
            self.canvas.configure(bg=("#000000" if self.fullscreen else p["canvas"]))
        except Exception:
            pass
        for w in getattr(self, "left", []).winfo_children() if hasattr(self, "left") else []:
            try:
                if isinstance(w, ttk.Frame) and not str(w.cget("style")):
                    w.configure(style="Panel.TFrame")
            except Exception:
                pass
        try:
            self.bar.configure(style="Toolbar.TFrame")
            self.bar._schedule()
        except Exception:
            pass
        # 自定义弹窗若开着，颜色已和新主题不一致，直接关闭（再次点击会按新主题重建）
        for attr, cls in (("_doodle_popup", "close"), ("trans_note", "close")):
            try:
                w = getattr(self, attr, None)
                if w is not None and w.winfo_exists():
                    getattr(w, cls)()
            except Exception:
                pass
        try:
            if self._print_dialog is not None and self._print_dialog.winfo_exists():
                self._print_dialog._cancel()
        except Exception:
            pass
        try:
            if self._find_dialog is not None and self._find_dialog.winfo_exists():
                self._find_dialog.close()
        except Exception:
            pass
        try:
            self.thumb_canvas.configure(highlightthickness=0)
            self.rebuild_thumbs()
            self.redraw()
        except Exception:
            pass
        try:
            if not self.doc:
                self._draw_hint(L("打开一个文件开始阅读", "Open a file to start reading"))
            self._update_toolbar_state()
        except Exception:
            pass

    def _poll_system_theme(self):
        """「自动（随系统）」模式下定时检查系统深浅色设置，变化时静默跟随。"""
        try:
            if THEME_MODE == "auto":
                want = resolve_theme("auto")
                if want != THEME:
                    self._apply_theme(theme=want)
        except Exception:
            pass
        try:
            self.after(1500, self._poll_system_theme)
        except Exception:
            pass

    def _open_interface_menu(self):
        """「界面」下拉菜单：语言 / 主题 两个二级选项。"""
        p = theme_palette()
        try:
            b = self.btn_interface
            x = b.winfo_rootx()
            y = b.winfo_rooty() + b.winfo_height() + 2
        except Exception:
            x, y = self.winfo_rootx() + 20, self.winfo_rooty() + 60
        opts = dict(tearoff=0, bg=p["menu_bg"], fg=p["text"],
                    activebackground=p["menu_hover"], activeforeground=p["text"],
                    disabledforeground=p["disabled"], bd=1, relief="solid",
                    activeborderwidth=0, selectcolor=p["text"])
        menu = tk.Menu(self, **opts)
        lang_var = tk.StringVar(value=LANG)
        theme_var = tk.StringVar(value=THEME_MODE)
        lang_menu = tk.Menu(menu, **opts)
        lang_menu.add_radiobutton(label="中文", variable=lang_var, value="zh",
                                  command=lambda: self._set_language("zh", from_menu=True))
        lang_menu.add_radiobutton(label="English", variable=lang_var, value="en",
                                  command=lambda: self._set_language("en", from_menu=True))
        theme_menu = tk.Menu(menu, **opts)
        theme_menu.add_radiobutton(label=L("自动（随系统）", "Auto (follow system)"),
                                   variable=theme_var, value="auto",
                                   command=lambda: self.set_theme("auto"))
        theme_menu.add_radiobutton(label=L("浅色", "Light"), variable=theme_var, value="light",
                                   command=lambda: self.set_theme("light"))
        theme_menu.add_radiobutton(label=L("深色", "Dark"), variable=theme_var, value="dark",
                                   command=lambda: self.set_theme("dark"))
        menu.add_cascade(label=L("语言", "Language"), menu=lang_menu)
        menu.add_cascade(label=L("主题", "Theme"), menu=theme_menu)
        try:
            menu.tk_popup(x, y)
        finally:
            try:
                menu.grab_release()
            except Exception:
                pass

    def set_theme(self, mode):
        """切换界面主题：auto 随系统 / light 浅色 / dark 深色，并写入 config.json。"""
        if mode not in ("auto", "light", "dark"):
            return
        try:
            cfg = self._tr_config()
            cfg["theme"] = mode
            save_config(cfg)
        except Exception:
            pass
        self._apply_theme(mode=mode)
        labels = {"auto": L("主题：自动（随系统）", "Theme: Auto"),
                  "light": L("主题：浅色", "Theme: Light"),
                  "dark": L("主题：深色", "Theme: Dark")}
        self.set_status(labels.get(mode, ""))

    def _set_language(self, lang, from_menu=False):
        global LANG
        if lang == LANG:
            return
        LANG = lang
        try:
            cfg = self._tr_config()
            cfg["lang"] = LANG
            save_config(cfg)
        except Exception:
            pass
        self._apply_language()
        self.set_status("语言已切换为中文" if LANG == "zh" else "Language switched to English")

    def _build_ui(self):
        self.bar = FlowBar(self, row_h=36, gap=3, group_gap=8)
        self.bar.pack(side="top", fill="x")

        def T(text, cmd, width=None, reg=True):
            b = ttk.Button(self.bar, text=text, command=cmd, style="Tool.TButton", width=width)
            if reg:
                self._lang_widgets.append((b, text, EN.get(text, text)))
            return self.bar.add(b)

        def L(textvar, width=6):
            lab = ttk.Label(self.bar, textvariable=textvar, style="Zoom.TLabel",
                            anchor="center", width=width)
            return self.bar.add(lab)

        self.btn_open = T("打开", self.open_dialog)

        # 保存：普通按钮，点一下在按钮下方弹出系统原生下拉菜单（无三角标记）
        self.save_mb = T("保存", self._save_menu)
        self.btn_print = T("打印", self.open_print_dialog)
        # 撤销：正方形符号按钮（↶），不占文字、不随界面语言切换
        self.btn_undo = ttk.Button(self.bar, text="↶", command=self.undo, style="Rotate.TButton")
        self.bar.add(self.btn_undo, width=32)
        self.bar.group_with(self.btn_open, self.save_mb, self.btn_print, self.btn_undo)

        b_prev = T("上一页", lambda: self.goto(self.cur - 1, fade=True))
        self.page_var = tk.StringVar(value="- / -")
        self.page_entry = ttk.Entry(self.bar, textvariable=self.page_var, width=7,
                                    justify="center")
        self.bar.add(self.page_entry)
        self.page_entry.bind("<Return>", self._jump_entry)
        b_next = T("下一页", lambda: self.goto(self.cur + 1, fade=True))
        self.bar.group_with(b_prev, self.page_entry, b_next)

        self.btn_fitw = T("适应宽度 Ctrl+9", lambda: self.set_fit("width"))
        self.btn_fitp = T("适应整页 Ctrl+0", lambda: self.set_fit("page"))
        self.btn_out = T("−", lambda: self.set_zoom(self.zoom / 1.2), width=3, reg=False)
        self.zoom_var = tk.StringVar(value="100%")
        zoom_label = L(self.zoom_var)
        self.btn_in = T("+", lambda: self.set_zoom(self.zoom * 1.2), width=3, reg=False)
        self.bar.group_with(self.btn_fitw, self.btn_fitp, self.btn_out, zoom_label, self.btn_in)

        # 第一排最右：涂鸦主按钮 + 小三角（粗细 / 颜色）
        self.btn_doodle = T("涂鸦", self.toggle_doodle)
        self.btn_doodle_arrow = T("▾", self._doodle_menu, width=2, reg=False)
        self.bar.group_with(self.btn_doodle, self.btn_doodle_arrow)

        # ---- 第二排（从左到右）：页面预览 载入本文件夹图片 | 左转 右转 | 选择方式 滚轮 | 查找 翻译 全屏 | 语言
        self.btn_preview = T("页面预览", self.toggle_preview, reg=False)
        self.btn_folder = T("载全图片", self.load_folder_images)
        # 左 / 右旋转：正方形符号按钮（↺ / ↻），不占文字
        self.btn_rotl = ttk.Button(self.bar, text="↺", command=lambda: self.rotate_selection(-90),
                                   style="Rotate.TButton")
        self.bar.add(self.btn_rotl, width=32)
        self.btn_rotr = ttk.Button(self.bar, text="↻", command=lambda: self.rotate_selection(90),
                                   style="Rotate.TButton")
        self.bar.add(self.btn_rotr, width=32)
        self.bar.group_with(self.btn_rotl, self.btn_rotr)

        self.btn_mode = T("选择方式", self.toggle_mode, reg=False)
        # 滚轮功能同时决定是否允许跨页：滚动 = 允许跨页，翻页 = 禁止跨页（单独的「跨页」按钮已并入这里）
        self.btn_wheel = T("滚轮", self.toggle_wheel, reg=False)
        self.btn_find = T("查找 Ctrl+F", self.open_find_dialog)
        self.btn_tr = T("翻译 Alt+F", self.translate_selection)
        self.btn_full = T("全屏 Ctrl+L", self.toggle_fullscreen)
        self.bar.group_with(self.btn_mode, self.btn_wheel)
        self.bar.group_with(self.btn_find, self.btn_tr, self.btn_full)
        self.btn_interface = T("界面", self._open_interface_menu, reg=False)
        self.btn_lang = self.btn_interface   # 兼容旧引用

        self.bar.group_with(self.btn_preview, self.btn_folder, brk=True)

        self.hint = ttk.Label(self, text="拖动鼠标选择 · 右键出菜单 · 双击图片取原图 · Ctrl+Z 撤销 · Ctrl+F 查找 · Alt+F 翻译 · Ctrl+P 打印",
                              style="Hint.TLabel", padding=(10, 3))
        self.hint.pack(side="top", fill="x")

        self.status = ttk.Label(self, text="就绪", style="Status.TLabel",
                                padding=(10, 4), anchor="w")
        self.status.pack(side="bottom", fill="x")

        self.body = ttk.Frame(self)
        self.body.pack(side="top", fill="both", expand=True)

        self.left = ttk.Frame(self.body, width=self.thumb_w + 48, style="Panel.TFrame")
        self.left.pack(side="left", fill="y")
        self.left.pack_propagate(False)
        # 预览区右侧的拖动分隔条：左右拖动调宽，松手后缩略图按新宽度自适应
        self.preview_grip = tk.Frame(self.body, width=6, cursor="sb_h_double_arrow",
                                     bg=theme_palette()["line"])
        self.preview_grip.pack(side="left", fill="y")
        self.preview_grip.bind("<ButtonPress-1>", self._preview_grip_press)
        self.preview_grip.bind("<B1-Motion>", self._preview_grip_motion)
        self.preview_grip.bind("<ButtonRelease-1>", self._preview_grip_release)
        # 悬停/拖动时都不高亮竖向蓝条；保持普通分隔线颜色
        self.preview_grip.bind("<Enter>", lambda e: None)
        self.preview_grip.bind("<Leave>", lambda e: self.preview_grip.configure(bg=theme_palette()["line"]))
        head = ttk.Frame(self.left, padding=(8, 6, 8, 2), style="Panel.TFrame")
        head.pack(side="top", fill="x")
        ttk.Label(head, text="页面", font=("Microsoft YaHei UI", 10, "bold")).pack(side="left")
        self.thumb_info = ttk.Label(head, text="", style="Hint.TLabel")
        self.thumb_info.pack(side="right")

        ops = ttk.Frame(self.left, padding=(6, 4, 6, 8), style="Panel.TFrame")
        ops.pack(side="bottom", fill="x")
        self.thumb_ops = []
        for n, (text, cmd) in enumerate((("上移", lambda: self.move_selection(-1)),
                                         ("下移", lambda: self.move_selection(1)),
                                         ("复制", self.duplicate_selection),
                                         ("删除", self.delete_selection))):
            b = ttk.Button(ops, text=text, command=cmd, style="Tool.TButton")
            b.grid(row=n // 2, column=n % 2, sticky="ew", padx=2, pady=2)
            self.thumb_ops.append(b)
            self._lang_widgets.append((b, text, EN.get(text, text)))
        b = ttk.Button(ops, text="移动到页前…", command=self.open_move_dialog, style="Tool.TButton")
        b.grid(row=2, column=0, columnspan=2, sticky="ew", padx=2, pady=2)
        self.thumb_ops.append(b)
        self._lang_widgets.append((b, "移动到页前…", EN.get("移动到页前…", "Move Before Page…")))
        ops.columnconfigure(0, weight=1)
        ops.columnconfigure(1, weight=1)

        _pal0 = theme_palette()
        _preview_bg = _pal0["canvas"] if THEME == "dark" else _pal0["thumb"]
        wrap = tk.Frame(self.left, bg=_preview_bg, bd=0, highlightthickness=0)
        self.thumb_wrap = wrap
        wrap.pack(side="top", fill="both", expand=True)
        self.thumb_canvas = tk.Canvas(wrap, width=self.thumb_w, bg=_preview_bg,
                                      highlightthickness=0, bd=0)
        vsb = ttk.Scrollbar(wrap, orient="vertical", command=self.thumb_canvas.yview)
        self.thumb_canvas.configure(yscrollcommand=vsb.set)
        self.thumb_canvas.pack(side="left", fill="both", expand=True)
        vsb.pack(side="right", fill="y")
        self.thumb_canvas.bind("<Button-1>", self._thumb_press)
        self.thumb_canvas.bind("<B1-Motion>", self._thumb_motion)
        self.thumb_canvas.bind("<ButtonRelease-1>", self._thumb_release)
        self.thumb_canvas.bind("<Button-3>", self._thumb_menu)
        self.thumb_canvas.bind("<MouseWheel>", self._thumb_wheel)

        self.right = ttk.Frame(self.body)
        self.right.pack(side="left", fill="both", expand=True)
        self.canvas = tk.Canvas(self.right, bg=theme_palette()["canvas"], highlightthickness=0, bd=0,
                                cursor="crosshair")
        self.canvas.pack(fill="both", expand=True)
        self.canvas.bind("<Configure>", self._on_resize)
        self.canvas.bind("<ButtonPress-1>", self._on_press)
        self.canvas.bind("<B1-Motion>", self._on_motion)
        self.canvas.bind("<ButtonRelease-1>", self._on_release)
        self.canvas.bind("<Double-Button-1>", self._on_double)
        self.canvas.bind("<Button-3>", self._on_right)
        self.canvas.bind("<ButtonPress-2>", self._pan_start)
        self.canvas.bind("<B2-Motion>", self._pan_move)
        self.canvas.bind("<ButtonRelease-2>", self._pan_end)
        self.canvas.bind("<MouseWheel>", self._on_wheel)
        self.canvas.bind("<Motion>", self._on_hover)
        self.canvas.tag_bind("hint", "<Button-1>", self._on_hint_click)
        self.canvas.tag_bind("hint", "<Enter>", self._on_hint_enter)
        self.canvas.tag_bind("hint", "<Leave>", self._on_hint_leave)
        self.bind("<Configure>", self._on_root_configure, add="+")

        self._draw_hint(L("打开一个文件开始阅读", "Open a file to start reading"))
        self.after(60, self._initial_sash)

    # ------------------------------------------------------------ 窗口动画（最大化 / 还原 / 贴靠）
    ANIM_HOLD_MS = 330

    def _on_root_configure(self, event):
        """盯住主窗口自身的尺寸/状态变化：一旦是「最大化 / 还原 / 贴靠」这种系统会播放约 0.3 秒动画的跳变，
        就记下动画结束时刻（_anim_until）。动画期间工具条重排、页面重排重绘都先按住不动，
        让 Windows 把旧画面平滑过渡到「原样的新窗口」；等动画播完再一次性换成新布局，
        避免中途改布局导致系统在两帧之间交叉淡入时按钮位置对不上、闪出灰黑块。"""
        if event.widget is not self:
            return
        w, h = event.width, event.height
        prev = self._root_wh
        self._root_wh = (w, h)
        try:
            st = self.state()
        except Exception:
            st = "normal"
        prev_st = self._root_state
        self._root_state = st
        if prev is None or self.fullscreen:
            return
        anim = False
        if st != prev_st and ("zoomed" in (st, prev_st)):
            anim = True                                   # 最大化 / 还原
        elif abs(w - prev[0]) > 90 or abs(h - prev[1]) > 80:
            anim = True                                   # 贴靠分屏 / 双击还原 等一次性大跳变
        if anim:
            self._anim_until = time.time() + self.ANIM_HOLD_MS / 1000.0

    def _anim_hold_ms(self):
        """离系统动画结束还剩多少毫秒；不在动画里则返回 0。"""
        left = self._anim_until - time.time()
        return int(left * 1000) if left > 0 else 0

    # ------------------------------------------------------------ 开关状态
    def _sync_toggles(self):
        self.btn_preview.configure(text=(L("页面预览：显示", "Preview: On") if self.preview_on
                                         else L("页面预览：隐藏", "Preview: Off")))
        if self.mode == "text":
            mtxt = L("选择方式：文字", "Select: Text")
        else:
            mtxt = L("选择方式：框选", "Select: Box")
        self.btn_mode.configure(text=mtxt)
        self.btn_wheel.configure(text=(L("滚轮：翻页（禁止跨页）", "Wheel: Flip (single page)") if self.wheel_flip
                                       else L("滚轮：滚动（允许跨页）", "Wheel: Scroll (cross-page)")))
        self.btn_doodle.configure(text=(L("涂鸦：开", "Doodle: On") if self.doodle_on else L("涂鸦", "Doodle")))
        self.btn_interface.configure(text=L("界面", "Interface"))
        if self.doodle_on:
            cur = "pencil"
        elif self.mode == "text":
            cur = "xterm"
        else:
            cur = "crosshair"
        self.canvas.configure(cursor=cur)

    def _apply_language(self):
        """切换界面语言后，刷新所有静态按钮文字、动态开关文字、提示与状态栏。"""
        for w, zh, en in self._lang_widgets:
            try:
                w.configure(text=(en if LANG == "en" else zh))
            except tk.TclError:
                pass
        self._sync_toggles()
        try:
            self.hint.configure(text=L(
                "拖动鼠标选择 · 右键出菜单 · 双击图片取原图 · Ctrl+Z 撤销 · Ctrl+F 查找 · Alt+F 翻译 · Ctrl+P 打印",
                "Drag to select · Right-click for menu · Double-click image for original · Ctrl+Z undo · Ctrl+F find · Alt+F translate · Ctrl+P print"))
            self.status.configure(text=tr(self.status.cget("text")))
            self.title("%s — %s" % (os.path.basename(self.path or self._doc_name or APP_TITLE), APP_TITLE)
                       if (self.path or self._doc_name) else APP_TITLE)
        except Exception:
            pass
        if not self.doc:
            self._draw_hint(L("打开一个文件开始阅读", "Open a file to start reading"))
        try:
            self._update_toolbar_state()
        except Exception:
            pass
        try:
            self.bar._schedule()
        except Exception:
            pass
        # 翻译便签、打印对话框、涂鸦小面板如果是旧语言打开的，先关掉（再点按钮会用新语言重开）
        try:
            if self._doodle_popup is not None and self._doodle_popup.winfo_exists():
                self._doodle_popup.close()
        except Exception:
            pass
        try:
            if self.trans_note is not None and self.trans_note.winfo_exists():
                self.trans_note.close()
        except Exception:
            pass
        try:
            if self._print_dialog is not None and self._print_dialog.winfo_exists():
                self._print_dialog._cancel()
        except Exception:
            pass
        try:
            if self._find_dialog is not None and self._find_dialog.winfo_exists():
                self._find_dialog.close()
        except Exception:
            pass

    def toggle_language(self):
        self._set_language("en" if LANG == "zh" else "zh")

    # ------------------------------------------------------------ 手绘涂鸦
    def toggle_doodle(self):
        if not self.doc or not self.doc.page_count:
            self.set_status(L("请先打开文档，再使用涂鸦", "Open a document before doodling"))
            return
        self.doodle_on = not self.doodle_on
        if self.doodle_on:
            self._drag = None
            self.clear_selection(quiet=True)
            self.set_status(L("涂鸦模式：按住鼠标左键拖动绘制；点 ▾ 选择粗细和颜色，Esc 退出",
                              "Doodle: drag with the left mouse button to draw; use ▾ for width/color, Esc to exit"))
        else:
            self._cancel_doodle_stroke()
            self.set_status(L("已退出涂鸦模式", "Doodle mode off"))
        self._sync_toggles()

    def _cancel_doodle_stroke(self):
        if self._drag and self._drag[0] == "doodle":
            self._drag = None
        self._doodle_points = []
        self._doodle_canvas_points = []
        try:
            self.canvas.delete("doodle_preview")
        except Exception:
            pass

    def _set_doodle_width(self, width):
        self.doodle_width = float(width)
        self.set_status(L("涂鸦粗细：%g pt", "Doodle width: %g pt") % self.doodle_width)

    def _set_doodle_color(self, color, name_zh, name_en):
        self.doodle_color = color
        self.set_status(L("涂鸦颜色：%s", "Doodle color: %s") % (name_zh if LANG == "zh" else name_en))

    def _doodle_menu(self):
        """小三角：自绘的小面板，粗细用线条示意、颜色用色块示意，比纯文字直观。"""
        d = getattr(self, "_doodle_popup", None)
        if d is not None:
            try:
                if d.winfo_exists():
                    d.close()
                    return
            except Exception:
                pass
        self._doodle_popup = DoodleMenu(self)
        self._doodle_popup.popup(self.btn_doodle_arrow)

    def _redraw_doodle_preview(self):
        self.canvas.delete("doodle_preview")
        pts = self._doodle_canvas_points
        if len(pts) < 2:
            return
        flat = [v for p in pts for v in p]
        self.canvas.create_line(*flat, fill=self.doodle_color,
                                width=max(1.0, self.doodle_width * self.zoom),
                                capstyle=tk.ROUND, joinstyle=tk.ROUND, smooth=True,
                                tags="doodle_preview")

    def _commit_doodle(self, idx):
        """把一次拖动写成 PDF Ink 批注；失败时不留下半个快照。"""
        points = list(self._doodle_points)
        self.canvas.delete("doodle_preview")
        self._doodle_points = []
        self._doodle_canvas_points = []
        if not points or not self.doc or not (0 <= idx < self.doc.page_count):
            return False
        # 图片 / 文本等导入文档在 PyMuPDF 里并不是 PDF（is_pdf = False），写不了批注，先转成真正的 PDF
        if not getattr(self.doc, "is_pdf", True):
            pdf = self._as_pdf(self.doc)
            if not getattr(pdf, "is_pdf", False):
                messagebox.showerror(APP_TITLE, L("当前文档不支持涂鸦。", "This document does not support doodling."),
                                     parent=self)
                return False
            self.doc = pdf
            self._retire_page_cache()
            self.render_all()
        if len(points) == 1:                    # 单击也留下一个小圆点
            x, y = points[0]
            points.append((x + 0.15, y + 0.15))
        if not self._snapshot():
            messagebox.showerror(APP_TITLE, L("涂鸦保存到页面失败：\n无法读取当前页面数据",
                                              "Could not add doodle to page:\nCannot snapshot the document"),
                                 parent=self)
            return False
        try:
            page = self.doc[idx]
            # 批注使用未旋转坐标；屏幕坐标需先逆旋转
            pts = []
            for x, y in points:
                p = pymupdf.Point(x, y)
                if page.rotation:
                    p = page.derotation_matrix * p
                pts.append((p.x, p.y))
            annot = page.add_ink_annot([pts])
            h = self.doodle_color.lstrip("#")
            rgb = tuple(int(h[i:i + 2], 16) / 255.0 for i in (0, 2, 4))
            annot.set_colors(stroke=rgb)
            annot.set_border(width=float(self.doodle_width))
            annot.update()
            if self._undo_meta:
                self._undo_meta[-1] = ("doodle", idx, annot.xref)
        except Exception as exc:
            try:
                self.undo_stack.pop()
                self._undo_meta.pop()
            except Exception:
                pass
            messagebox.showerror(APP_TITLE, L("涂鸦保存到页面失败：\n%s", "Could not add doodle to page:\n%s") % exc,
                                 parent=self)
            self.render_all()
            return False
        self.dirty = True
        self._retire_page_cache()
        self._touch()
        self.render_all()
        self.rebuild_thumbs()
        self.set_status(L("已添加手绘笔迹（Ctrl+Z 可撤销，保存后写入 PDF）",
                          "Doodle added (Ctrl+Z to undo; save to write it into the PDF)"))
        return True

    def toggle_preview(self):
        self.preview_on = not self.preview_on
        if self.preview_on:
            self.left.pack(side="left", fill="y", before=self.right)
            self.preview_grip.pack(side="left", fill="y", before=self.right)
        else:
            self.left.pack_forget()
            self.preview_grip.pack_forget()
            self._clear_ext_dropmark()
        self._sync_toggles()
        self.set_status("页面预览已%s" % ("显示" if self.preview_on else "隐藏"))
        self.after(60, self._refit_auto)

    def toggle_mode(self):
        if self.doodle_on:
            self.doodle_on = False
            self._cancel_doodle_stroke()
        self.mode = "text" if self.mode == "box" else "box"
        self.clear_selection(quiet=True)
        self._sync_toggles()
        self.set_status("选择方式：%s" % ("文字选择（竖杠光标，字符级选字）" if self.mode == "text"
                                          else "框选（矩形取文字或图片）"))

    def _set_wheel_default(self, mode):
        """设置滚轮 / 跨页模式（不改视图）：
        'flip' = 翻页（禁止跨页），'scroll' = 滚动（允许跨页）。"""
        self.wheel_flip = (mode == "flip")
        self.cross_page = not self.wheel_flip
        self._sync_toggles()

    def toggle_wheel(self):
        """滚轮功能：滚动 = 允许跨页（连续排版），翻页 = 禁止跨页（单页浏览）。
        切到翻页模式时当前页也回到「适应整页」，之后每翻一页都按适应整页显示。"""
        self.wheel_flip = not self.wheel_flip
        self.cross_page = not self.wheel_flip
        self._sync_toggles()
        if self.cross_page:
            self.layout_pages()
            self.align_to_page(self.cur, "top")
            self.render_all()
            self.set_status("滚轮功能：滚动 —— 允许跨页（连续排版，多页可同屏逐行滚动）")
        else:
            if self.doc:
                self._fit_page_for(self.cur)
                self.layout_pages()
            self.oy = 0.0
            self.scroll_x = 0.0
            if self.doc:
                self.align_to_page(self.cur, "top")
            self.render_all()
            self.set_status("滚轮功能：翻页 —— 禁止跨页（单页浏览，滚到页边即停，翻页后自动适应整页）")

    def _fit_page_margins(self):
        """适应整页时四周预留的像素边距；全屏下为 0，让页面长边顶满屏幕边缘。"""
        return (0, 0) if getattr(self, "fullscreen", False) else (30, 26)

    def _fit_page_for(self, idx):
        """把缩放设为第 idx 页的「适应整页」比例（只改缩放状态，不排版不重绘）。"""
        r = self.doc[idx].rect
        cw, ch = self._content_size()
        mx, my = self._fit_page_margins()
        self.zoom = max(0.1, min(8.0, min((cw - mx) / max(r.width, 1), (ch - my) / max(r.height, 1))))
        self.fit_mode = "page"
        try:
            self.zoom_var.set("%d%%" % int(self.zoom * 100))
        except Exception:
            pass

    def _refit_auto(self):
        if not self.doc:
            return
        if self.fit_mode == "width":
            self.fit_width()
        elif self.fit_mode == "page":
            self.fit_page()
        else:
            self.layout_pages()
            self.render_all()

    # ------------------------------------------------------------ 快捷键
    def _bind_keys(self):
        self.bind("<Control-o>", lambda e: self.open_dialog())
        self.bind("<Control-s>", lambda e: self.save())
        self.bind("<Control-Shift-S>", lambda e: self.save_as())
        self.bind("<Control-c>", lambda e: self.copy_text())
        self.bind("<Control-Shift-C>", lambda e: self.copy_image())
        self.bind("<Control-b>", lambda e: self.toggle_preview())
        self.bind("<Control-m>", lambda e: self.toggle_mode())
        self.bind("<Control-l>", lambda e: self.toggle_fullscreen())
        self.bind("<F11>", lambda e: self.toggle_fullscreen())
        self.bind("<Control-z>", lambda e: self.undo())
        self.bind("<Control-f>", lambda e: self.open_find_dialog())
        self.bind("<Alt-f>", lambda e: self.translate_selection())
        self.bind("<Alt-F>", lambda e: self.translate_selection())
        self.bind("<Control-p>", self.open_print_dialog)
        self.bind("<Escape>", lambda e: self._escape())
        self.bind("<Control-plus>", lambda e: self.set_zoom(self.zoom * 1.2))
        self.bind("<Control-equal>", lambda e: self.set_zoom(self.zoom * 1.2))
        self.bind("<Control-minus>", lambda e: self.set_zoom(self.zoom / 1.2))
        self.bind("<Control-0>", lambda e: self.set_fit("page"))
        self.bind("<Control-9>", lambda e: self.set_fit("width"))
        self.bind("<Prior>", lambda e: self.goto(self.cur - 1, fade=True))
        self.bind("<Next>", lambda e: self.goto(self.cur + 1, fade=True))
        self.bind("<Left>", lambda e: self._arrow(-1))
        self.bind("<Right>", lambda e: self._arrow(1))
        self.bind("<Up>", lambda e: self._arrow_y(-1))
        self.bind("<Down>", lambda e: self._arrow_y(1))
        self.bind("<Home>", lambda e: self.goto(0, fade=True))
        self.bind("<End>", lambda e: self.goto(self.doc.page_count - 1 if self.doc else 0, fade=True))

    def _fit_page_zoom(self, idx=None):
        """当前页「适应整页」时的缩放比例。"""
        if not self.doc:
            return 1.0
        idx = self.cur if idx is None else idx
        cw, ch = self._content_size()
        r = self.doc[idx].rect
        mx, my = self._fit_page_margins()
        return max(0.1, min(8.0, min((cw - mx) / max(r.width, 1), (ch - my) / max(r.height, 1))))

    def _arrows_scroll(self):
        """方向键此刻是「滚动」还是「翻页」（2.02 最新规则）：
        - 放大超过「适应整页」→ 上下左右都是滚动（禁止跨页、全屏时也一样）；
        - 禁止跨页 + 适应整页（或更小）→ 四个方向键都翻页；
        - 允许跨页 + 非全屏 → 连续排版中始终滚动；全屏适应整页时仍翻页。"""
        if self.fullscreen:
            return self.zoom > self._fit_page_zoom() + 0.004
        if self.cross_page:
            return True
        return self.zoom > self._fit_page_zoom() + 0.004

    def _arrow(self, step):
        """左右方向键；焦点在页码框时不抢键。"""
        if self.focus_get() is self.page_entry:
            return None
        self._nav_key("x", step)
        return "break"

    def _arrow_y(self, step):
        """上下方向键（2.02 新增）。"""
        if self.focus_get() is self.page_entry:
            return None
        self._nav_key("y", step)
        return "break"

    def _nav_key(self, axis, sign):
        if not self.doc or not self.doc.page_count:
            return
        if not self._arrows_scroll():
            # 翻页模式：上 / 左 = 上一页，下 / 右 = 下一页
            self.goto(self.cur + sign, anchor="bottom" if sign < 0 else "top", fade=True)
            return
        # 滚动模式：按一下移动 120 像素（放大时也能左右移动；到边即停，不翻页）
        if axis == "x":
            if not self.cross_page and self.page_geo(self.cur)[2] <= self._content_size()[0]:
                return
            self.scroll_x += sign * 120
        else:
            if self.cross_page:
                self.scroll_y += sign * 120
            else:
                self.oy -= sign * 120
        self._clamp_scroll()
        self.render_all()

    def _escape(self):
        if self._drag and self._drag[0] == "doodle":
            self._cancel_doodle_stroke()
            return
        if self.doodle_on:
            self.toggle_doodle()
            return
        if self.fullscreen:
            self.toggle_fullscreen()
        else:
            self.clear_selection()

    def toggle_fullscreen(self):
        self.fullscreen = not self.fullscreen
        if self.fullscreen:
            self._preview_before_fs = self.preview_on
            self._fit_before_fs = self.fit_mode
            self.fit_mode = "page"                # 全屏默认整页适应，页面长边顶满屏幕
            self.attributes("-fullscreen", True)
            try:
                self.configure(bg="#000000")
                self.canvas.configure(bg="#000000")   # 全屏阅读区背景纯黑
            except Exception:
                pass
            if self.preview_on:
                self.preview_on = False
                self.left.pack_forget()
                self.preview_grip.pack_forget()
                self._clear_ext_dropmark()
                self._sync_toggles()
            self.bar.pack_forget()
            self.hint.pack_forget()
            self.status.pack_forget()
        else:
            self.attributes("-fullscreen", False)
            self.fit_mode = getattr(self, "_fit_before_fs", self.fit_mode)
            try:
                self.configure(bg=theme_palette()["bg"])
                self.canvas.configure(bg=theme_palette()["canvas"])
            except Exception:
                pass
            self.bar.pack(side="top", fill="x", before=self.body)
            self.hint.pack(side="top", fill="x", before=self.body)
            self.status.pack(side="bottom", fill="x", before=self.body)
            if getattr(self, "_preview_before_fs", False) and not self.preview_on:
                self.preview_on = True
                self.left.pack(side="left", fill="y", before=self.right)
                self.preview_grip.pack(side="left", fill="y", before=self.right)
                self._sync_toggles()
        self.after(120, self._refit_auto)
        self.after(140, self.render_all)
        self.after(180, self._enable_drop)   # 全屏切换后窗口重建，重新挂接拖放

    # ------------------------------------------------------------ 基础
    def set_status(self, text):
        self.status.configure(text=tr(text))

    def _base_name(self):
        """当前文档的文件名主干（用于另存 / 打印的默认文件名）。"""
        name = os.path.basename(self.path or self._doc_name or "") or os.path.basename(self._source_path or "")
        name = name.split(" 等 ")[0]
        if name.endswith(")") and " (+" in name:
            name = name.split(" (+")[0]
        stem = os.path.splitext(name)[0]
        return stem or L("未命名", "Untitled")

    def _draw_hint(self, text):
        self._hint_text = text
        self.canvas.delete("hint")
        w = max(self.canvas.winfo_width(), 400)
        h = max(self.canvas.winfo_height(), 300)
        self.canvas.create_text(w / 2, h / 2, text=text,
                                fill=theme_palette()["hint_text"],
                                font=("Microsoft YaHei UI", 14), tags="hint")

    def _on_hint_click(self, event=None):
        """未载入文件时单击「打开一个文件开始阅读」→ 打开文件对话框。"""
        if not self.doc:
            self.open_dialog()
            return "break"

    def _on_hint_enter(self, event=None):
        if not self.doc:
            try:
                self.canvas.configure(cursor="hand2")
            except Exception:
                pass

    def _on_hint_leave(self, event=None):
        if not self.doc:
            try:
                self.canvas.configure(cursor="")
            except Exception:
                pass

    def _ask_password(self, name):
        from tkinter import simpledialog
        return simpledialog.askstring(APP_TITLE,
                                      "「%s」已加密，请输入密码：" % os.path.basename(name),
                                      show="*", parent=self)

    # ------------------------------------------------------------ 打开 / 保存
    def open_dialog(self):
        # 2.02：允许一次选多个文件，按顺序连成多页（等同拖入窗口）
        # 未载入文件时从「我的文档」打开；已载入文档后沿用之前的默认位置「桌面」
        initialdir = _documents_dir() if not self.doc else _desktop_dir()
        paths = filedialog.askopenfilenames(
            parent=self,
            initialdir=initialdir,
            title=L("打开文件（可多选，多个文件将按顺序连成多页）",
                    "Open File(s) (multi-select: files are joined in order)"),
            filetypes=[(L("支持的文件（PDF / 文本 / Markdown / Word / Excel / PPT / 图片）",
                          "Supported files (PDF / text / Markdown / Word / Excel / PPT / image)"),
                        "*.pdf *.txt *.md *.markdown *.doc *.docx *.docm *.ppt *.pptx *.xlsx *.xls *.xlsm *.xlsb *.jpg *.jpeg *.bmp *.png"),
                       (L("PDF 文件", "PDF files"), "*.pdf"),
                       (L("文本 / Markdown", "Text / Markdown"), "*.txt *.md *.markdown"),
                       (L("Word 文档", "Word documents"), "*.doc *.docx *.docm"),
                       (L("Excel 表格", "Excel workbooks"), "*.xlsx *.xls *.xlsm *.xlsb"),
                       (L("PPT 演示文稿", "PowerPoint presentations"), "*.ppt *.pptx"),
                       (L("图片", "Images"), "*.jpg *.jpeg *.bmp *.png"),
                       (L("所有文件", "All files"), "*.*")])
        if paths:
            self.open_files(list(paths))

    def _as_pdf(self, doc):
        """图片文档在 PyMuPDF 里不是 PDF（is_pdf=False），写批注 / 编辑都会被拒。
        统一在打开时转成真正的 PDF，页面尺寸和内容保持不变。"""
        if doc is None or getattr(doc, "is_pdf", True):
            return doc
        try:
            pdf = pymupdf.open("pdf", doc.convert_to_pdf())
        except Exception:
            return doc
        try:
            doc.close()
        except Exception:
            pass
        return pdf

    def _show_loading_status(self, path):
        """打开较慢的格式前先把状态栏提示刷出来。"""
        ext = os.path.splitext(path)[1].lower()
        if ext == ".pptx":
            self.set_status(L("正在载入演示文稿（矢量渲染，首次需数秒，之后使用缓存）…",
                              "Loading presentation (vector, first time may take a few seconds)…"))
        elif ext == ".ppt":
            self.set_status(L("正在转换旧版 .ppt（需要 PowerPoint / WPS），请稍候…",
                              "Converting legacy .ppt with PowerPoint / WPS, please wait…"))
        elif ext in (".docx", ".docm", ".doc"):
            self.set_status(L("正在调用 Word 转换文档版面（首次需数秒，之后使用缓存）…",
                              "Converting document layout with Word (first time may take a few seconds)…"))
        elif ext in (".xlsx", ".xlsm", ".xls", ".xlsb"):
            self.set_status(L("正在调用 Excel 转换表格版面（首次需数秒，之后使用缓存）…",
                              "Converting workbook layout with Excel (first time may take a few seconds)…"))
        else:
            return
        try:
            self.update_idletasks()
        except Exception:
            pass

    def open_pdf(self, path):
        self._show_loading_status(path)
        try:
            doc, kind = load_any_document(path)
        except Exception as exc:
            messagebox.showerror(APP_TITLE, L("无法打开文件：\n%s", "Cannot open file:\n%s") % exc, parent=self)
            return "err"
        if doc.needs_pass:
            pwd = self._ask_password(path)
            if not pwd or not doc.authenticate(pwd):
                doc.close()
                messagebox.showwarning(APP_TITLE, L("密码错误或已取消。", "Wrong password or cancelled."), parent=self)
                return "err"
        doc = self._as_pdf(doc)
        self._install_document(doc, kind, path, os.path.basename(path), merged=False)
        return "ok"

    def _load_merge_sources(self, paths):
        """把若干文件读成可合并的 PDF 文档列表，返回 (docs, used_paths, errors)。
        图片 / 文本 / Markdown / Word 读出来不是 PDF，不能直接 insert_pdf，先转成 PDF 文档。"""
        docs, used, errors = [], [], []
        for p in paths:
            try:
                self._show_loading_status(p)
                d, kind = load_any_document(p)
                try:
                    if not getattr(d, "is_pdf", True):
                        old_d = d
                        d = pymupdf.open("pdf", old_d.convert_to_pdf())
                        try:
                            old_d.close()
                        except Exception:
                            pass
                except Exception:
                    pass
                if d.needs_pass:
                    pwd = self._ask_password(p)
                    if not pwd or not d.authenticate(pwd):
                        d.close()
                        errors.append((os.path.basename(p), L("需要密码，已跳过", "password required, skipped")))
                        continue
                docs.append(d)
                used.append(p)
            except Exception as exc:
                errors.append((os.path.basename(p), str(exc)))
        return docs, used, errors

    def open_files(self, paths):
        """打开一个或多个文件。多个文件按给定顺序把页面连成一个文档（2.02）：
        - 多张图片：每张一页，操作同 PDF；
        - 多个 PDF：按顺序连成多页；
        - 也可混合（PDF / 文本 / Markdown / Word / 图片）。"""
        paths = [p for p in paths if p and os.path.isfile(p)]
        if not paths:
            return
        if len(paths) == 1:
            self.open_pdf(paths[0])
            return
        docs, used, errors = self._load_merge_sources(paths)
        first_name = os.path.basename(used[0]) if used else ""
        if not docs:
            detail = "\n".join("• %s：%s" % (n, e) for n, e in errors[:8])
            messagebox.showerror(APP_TITLE, L("无法打开所选文件：\n%s", "Cannot open the selected files:\n%s") % detail, parent=self)
            return
        if len(docs) == 1:
            # 其余文件都失败了，就只打开成功的那一个
            self._install_document(docs[0], "pdf" if used[0].lower().endswith(".pdf") else "mixed",
                                   used[0], os.path.basename(used[0]), merged=False)
        else:
            out = pymupdf.open()
            kept = 0
            for k, d in enumerate(docs):
                try:
                    out.insert_pdf(d)
                    kept += 1
                except Exception as exc:
                    errors.append((os.path.basename(used[k]), str(exc)))
            for d in docs:
                try:
                    d.close()
                except Exception:
                    pass
            if out.page_count == 0:
                out.close()
                detail = "\n".join("• %s：%s" % (nm, e) for nm, e in errors[:8])
                messagebox.showerror(APP_TITLE, L("合并文件失败：\n%s", "Failed to join files:\n%s") % detail, parent=self)
                return
            n = kept
            if LANG == "en":
                name = first_name if n == 1 else "%s (+%d more)" % (first_name, n - 1)
            else:
                name = first_name if n == 1 else "%s 等 %d 个文件" % (first_name, n)
            self._install_document(out, "merged", used[0], name, merged=True,
                                   path_none=True, extra_count=n)
        if errors and used:
            # 只保留「有文件被跳过」的提示（单个文件全失败时上面已报错返回）
            detail = "\n".join("• %s：%s" % (n, e) for n, e in errors[:8])
            messagebox.showwarning(APP_TITLE, L("以下文件未能打开，已跳过：\n%s", "These files could not be opened and were skipped:\n%s") % detail, parent=self)

    def _folder_image_paths(self, current_path):
        """当前图片所在文件夹内所有支持的图片（不含子文件夹），按文件名自然顺序排序。"""
        folder = os.path.dirname(os.path.abspath(current_path))
        out = []
        for name in os.listdir(folder):
            p = os.path.join(folder, name)
            if os.path.isfile(p) and os.path.splitext(name)[1].lower() in self.IMAGE_EXTS:
                out.append(p)
        out.sort(key=lambda p: _natural_key(os.path.basename(p)))
        return out

    def load_folder_images(self):
        """仅当打开的是单个图片文件时可用：把该图片所在文件夹内的所有图片按顺序载入
        预览 / 阅读列表，并停在正在阅读的那张图片上。"""
        if not self.doc or not self._single_image_path or self.doc.page_count != 1:
            self.set_status(L("仅在打开单个图片文件时可用", "Only available when a single image file is open"))
            return
        cur_path = self._single_image_path
        try:
            images = self._folder_image_paths(cur_path)
        except OSError as exc:
            messagebox.showerror(APP_TITLE, L("无法读取文件夹：\n%s", "Cannot read folder:\n%s") % exc, parent=self)
            return
        if len(images) <= 1:
            self.set_status(L("当前文件夹没有其他图片", "No other images in this folder"))
            return
        docs, used, errors = self._load_merge_sources(images)
        if not docs:
            detail = "\n".join("• %s：%s" % (n, e) for n, e in errors[:8])
            messagebox.showerror(APP_TITLE, L("无法载入文件夹里的图片：\n%s", "Cannot load images in this folder:\n%s") % detail, parent=self)
            return
        out = pymupdf.open()
        target_page = 0
        kept = 0
        for k, d in enumerate(docs):
            is_cur = _same_path(used[k], cur_path)
            if is_cur:
                target_page = out.page_count
            try:
                out.insert_pdf(d)
                kept += 1
            except Exception as exc:
                errors.append((os.path.basename(used[k]), str(exc)))
        for d in docs:
            try:
                d.close()
            except Exception:
                pass
        if out.page_count == 0:
            out.close()
            detail = "\n".join("• %s：%s" % (n, e) for n, e in errors[:8])
            messagebox.showerror(APP_TITLE, L("无法载入文件夹里的图片：\n%s", "Cannot load images in this folder:\n%s") % detail, parent=self)
            return
        folder_name = os.path.basename(os.path.dirname(os.path.abspath(cur_path))) or "Images"
        if LANG == "en":
            name = "%s (%d images)" % (folder_name, kept)
        else:
            name = "%s（%d 张图片）" % (folder_name, kept)
        target_page = max(0, min(target_page, out.page_count - 1))
        # 以 merged 安装：多图连页 → 默认允许跨页（滚动模式），并清掉单图状态（按钮随之置灰）
        self._install_document(out, "merged", cur_path, name, merged=True, path_none=True, extra_count=kept)
        if target_page > 0:
            self.goto(target_page, anchor="top")
        else:
            self.selection = {0}
            self.anchor = 0
            self._highlight_thumbs()
        self.set_status(L("已载入当前文件夹的 %d 张图片（当前为第 %d 页）",
                          "Loaded %d images from this folder (now on page %d)") % (out.page_count, target_page + 1))
        if errors:
            detail = "\n".join("• %s：%s" % (n, e) for n, e in errors[:8])
            messagebox.showwarning(APP_TITLE, L("以下图片未能载入，已跳过：\n%s", "These images could not be loaded and were skipped:\n%s") % detail, parent=self)

    def _install_document(self, doc, kind, path, display_name, merged=False, path_none=False, extra_count=0):
        """把已读好的 PyMuPDF 文档装进窗口并刷新界面。"""
        if getattr(self, "doc", None):
            try:
                self.doc.close()
            except Exception:
                pass
        self.doc = doc
        self._source_path = path
        self._doc_name = display_name
        self._merged = bool(merged)
        # 打开时的滚轮 / 跨页与初始缩放默认规则：
        # · 单个图片文件                                         → 禁止跨页（翻页），适应整页显示
        # · 多张图片、单个或多个 PDF、PPT / PPTX（含混合多文件）→ 允许跨页（滚动），仍适应整页显示
        # · 单个 Word / Excel（Office 导出的分页文档）           → 沿用用户当前的滚轮选择，默认适应整页显示
        # · 其它（单个 txt / md）                                → 沿用用户当前的滚轮选择，适应宽度显示
        self._single_image_path = path if (kind == "image" and not merged) else None
        # 单个 PPT/PPTX 直接阅读时记下原文件：只有保存 / 另存为时才借 PowerPoint 输出为 PDF
        self._ppt_source_path = (path if (kind == "ppt" and not merged and not path_none) else None)
        open_fit = "width"
        if self._single_image_path:
            self._set_wheel_default("flip")
            open_fit = "page"
        elif merged or extra_count or kind in ("pdf", "ppt", "merged", "mixed"):
            self._set_wheel_default("scroll")
            open_fit = "page"
        elif kind in ("docx", "doc", "excel"):
            open_fit = "page"
        # 只有原文件本身就是 PDF 时才把保存目标指向它；文本 / Word / 图片 / 多文件合并是「只读导入 / 虚拟合并」，
        # Ctrl+S 会走另存为，把当前（可整理的）PDF 另存成一个新的 .pdf 文件，不覆盖原文件
        self.path = None if (path_none or kind != "pdf") else path
        self.dirty = False
        self.cur = 0
        self.scroll_y = 0.0
        self.scroll_x = 0.0
        self.oy = 0.0
        self.selection = {0}
        self.anchor = 0
        self.undo_stack = []
        self._undo_meta = []
        self._retired_photos = []
        self._cancel_render_job()
        self._pix_cache.clear()
        self._pix_px.clear()
        self._raster_px.clear()
        self._pil_cache.clear()
        self._page_items = {}
        self._chars_cache.clear()
        self._lines_cache.clear()
        self._ocr_layer_cache.clear()
        self._ocr_lines_cache.clear()
        self._ocr_err = ""
        self.clear_selection(quiet=True)
        self.title("%s — %s" % (display_name, APP_TITLE))
        self.canvas.delete("page")
        self._refresh_find()
        self.rebuild_thumbs()
        self.update_idletasks()
        self.set_fit(open_fit)
        self._sync_toggles()
        self._update_toolbar_state()
        if extra_count:
            self.set_status(L("已将 %d 个文件按顺序连成 %d 页：%s",
                              "Joined %d files in order into %d pages: %s")
                            % (extra_count, doc.page_count, display_name))
        else:
            self.set_status("已打开 %d 页：%s" % (doc.page_count, path))

    def _retire_page_cache(self):
        """清页面位图缓存，但先把旧 PhotoImage 收着：直接 clear() 会让 Tk 图片对象被回收，
        画布上那一页会先变成空白，等新位图渲染完才回来（撤销时看到的“闪无”就是这个）。
        旧图等到 render_all() 画好新图后再释放。"""
        self._retired_photos.extend(self._pix_cache.values())
        self._pix_cache.clear()
        self._pix_px.clear()
        self._raster_px.clear()
        self._pil_cache.clear()

    def _after_doc_change(self, page_hint=None):
        self._retire_page_cache()
        self._chars_cache.clear()
        self._lines_cache.clear()
        self._ocr_layer_cache.clear()
        self._ocr_lines_cache.clear()
        self._ocr_err = ""
        self._refresh_find()
        self.rebuild_thumbs()
        hint = self.cur if page_hint is None else page_hint
        self.cur = min(max(hint, 0), max(self.doc.page_count - 1, 0))
        self.clear_selection(quiet=True)
        self.layout_pages()
        self.align_to_page(self.cur, "top")
        self.render_all()
        self._highlight_thumbs()
        self._update_toolbar_state()
        self.after_idle(self._initial_sash)

    def _initial_sash(self):
        """让缩略图栏按当前宽度重排一次（宽度拖动后调用）。"""
        if self.preview_on:
            self.thumb_canvas.configure(width=self.thumb_w)

    # ------------------------------------------------------------ 预览区宽度拖动
    PREVIEW_MIN_W = 90
    PREVIEW_MAX_W = 420

    def _preview_grip_press(self, event):
        self._preview_dragging = {"x": event.x_root, "w": self.thumb_w}
        # 拖动边界时只调宽度：不显示边界上的竖向蓝条，也不显示页间拖入横杠
        self._clear_ext_dropmark()
        try:
            self.thumb_canvas.delete("dropmark")
            self.preview_grip.configure(bg=theme_palette()["line"])
        except Exception:
            pass
        return "break"

    def _preview_set_width(self, w, reflow=True):
        try:
            body_w = self.body.winfo_width()
        except Exception:
            body_w = 1200
        max_w = min(self.PREVIEW_MAX_W, max(180, int(body_w * 0.45)))
        self.thumb_w = int(max(self.PREVIEW_MIN_W, min(max_w, w)))
        try:
            self.left.configure(width=self.thumb_w + 48)
            self.thumb_canvas.configure(width=self.thumb_w)
        except Exception:
            pass
        if reflow:
            self._schedule_preview_reflow()

    def _preview_grip_motion(self, event):
        if not self._preview_dragging:
            return "break"
        self._preview_set_width(self._preview_dragging["w"] + (event.x_root - self._preview_dragging["x"]))
        return "break"

    def _preview_grip_release(self, event):
        if not self._preview_dragging:
            return "break"
        self._preview_dragging = None
        try:
            self.preview_grip.configure(bg=theme_palette()["line"])
        except Exception:
            pass
        if self._preview_reflow_job is not None:
            try:
                self.after_cancel(self._preview_reflow_job)
            except Exception:
                pass
            self._preview_reflow_job = None
        self._flow_preview_reflow()
        return "break"

    def _schedule_preview_reflow(self):
        if self._preview_reflow_job is not None:
            try:
                self.after_cancel(self._preview_reflow_job)
            except Exception:
                pass
        self._preview_reflow_job = self.after(45, self._flow_preview_reflow)

    def _flow_preview_reflow(self):
        self._preview_reflow_job = None
        try:
            self.rebuild_thumbs()
            self._scroll_thumb_into_view()
        except Exception:
            pass
        try:
            if self.doc and self.fit_mode in ("width", "page"):
                self._refit_auto()
        except Exception:
            pass

    # ------------------------------------------------------------ 拖入文件打开（2.02）
    def _build_drop_thunk(self):
        """在内存里生成一小段原生 x64 机器码，代替 Python 回调充当窗口过程：
        收到 WM_DROPFILES(0x233) 时只做两件事——把 HDROP 句柄存进数据槽、计数器加一，然后返回 0；
        其余消息原样跳回 Tk 原来的窗口过程。
        为什么不用 ctypes 回调：Tk 的消息循环里 GIL 处于释放状态，ctypes 回调再进 Python 会触发
        PyEval_RestoreThread 致命错误（真实拖拽时整个程序闪退）。纯机器码完全不碰 Python 运行时。
        数据槽（相对内存块起始）：0x100 = 原窗口过程地址，0x108 = HDROP 句柄，0x110 = 计数。"""
        if sys.platform != "win32" or ctypes.sizeof(ctypes.c_void_p) != 8:
            return None
        k32 = ctypes.windll.kernel32
        k32.VirtualAlloc.restype = ctypes.c_void_p
        k32.VirtualAlloc.argtypes = [ctypes.c_void_p, ctypes.c_size_t, wintypes.DWORD, wintypes.DWORD]
        base = k32.VirtualAlloc(None, 4096, 0x3000, 0x40)   # MEM_COMMIT|MEM_RESERVE, PAGE_EXECUTE_READWRITE
        if not base:
            return None
        base = int(base)
        D1, D2, D3 = 0x100, 0x108, 0x110
        code = bytearray()
        code += b"\x81\xFA\x33\x02\x00\x00"      # cmp edx, 0x233
        jne_pos = len(code)
        code += b"\x75\x00"                        # jne short .forward（位移稍后回填）
        code += b"\x4C\x89\xC0"                    # mov rax, r8
        code += b"\x48\x89\x05" + b"\x00" * 4      # mov [rip+disp32], rax
        disp1_pos = len(code) - 4
        code += b"\x48\xFF\x05" + b"\x00" * 4      # inc qword ptr [rip+disp32]
        disp2_pos = len(code) - 4
        code += b"\x31\xC0\xC3"                    # xor eax, eax ; ret
        fwd = len(code)
        code += b"\xFF\x25" + b"\x00" * 4          # jmp qword ptr [rip+disp32]
        disp3_pos = len(code) - 4
        code[jne_pos + 1] = (fwd - (jne_pos + 2)) & 0xFF

        def patch(pos, target_off):
            code[pos:pos + 4] = struct.pack("<I", (target_off - (pos + 4)) & 0xFFFFFFFF)

        patch(disp1_pos, D2)
        patch(disp2_pos, D3)
        patch(disp3_pos, D1)
        ctypes.memmove(base, bytes(code), len(code))
        self._drop_base = base
        return base

    def _enable_drop(self):
        """接受把文件从资源管理器拖进窗口打开（Windows：WM_DROPFILES / DragAcceptFiles）。"""
        if sys.platform != "win32":
            return
        try:
            from ctypes import wintypes as wt
            user32 = ctypes.windll.user32
            shell32 = ctypes.windll.shell32
            hwnd = int(self._menu_hwnd())
            if not hwnd:
                return
            DragAcceptFiles = shell32.DragAcceptFiles
            DragAcceptFiles.argtypes = [wt.HWND, wt.BOOL]
            # 全屏切换时 Tk 会重建外壳窗口，所以每个新 hwnd 都要重新挂接一次；
            # 同一个窗口也可能因透明启动/主题刷新被重置扩展样式，此时只需补回 DragAcceptFiles
            if getattr(self, "_drop_hwnd", None) == hwnd:
                try:
                    if not (user32.GetWindowLongW(hwnd, -20) & 0x10):   # WS_EX_ACCEPTFILES
                        DragAcceptFiles(hwnd, True)
                except Exception:
                    pass
                return
            base = getattr(self, "_drop_base", None) or self._build_drop_thunk()
            if not base:
                return
            try:
                SetWLC = user32.SetWindowLongPtrW
            except AttributeError:
                SetWLC = user32.SetWindowLongW
            SetWLC.restype = ctypes.c_void_p
            SetWLC.argtypes = [wt.HWND, ctypes.c_int, ctypes.c_void_p]
            old = SetWLC(hwnd, -4, None)              # GWLP_WNDPROC
            if not old:
                return
            # 原窗口过程地址 + 句柄槽清零 + 计数保持不变（继续累计）
            ctypes.memmove(base + 0x100, struct.pack("<Q", int(old) & 0xFFFFFFFFFFFFFFFF), 8)
            ctypes.memmove(base + 0x108, b"\x00" * 8, 8)
            SetWLC(hwnd, -4, ctypes.c_void_p(base))
            DragAcceptFiles(hwnd, True)
            self._drop_hwnd = hwnd
        except Exception:
            pass

    def _poll_drops(self):
        """Tk 定时器（80ms）：看原生拖放钩子记的计数有没有变化，有就取文件并打开。
        真正的文件枚举和打开都在 Tk 正常回调里做，不在窗口过程里，不会再崩。"""
        self._drop_job = None
        try:
            if sys.platform == "win32":
                self._enable_drop()
        except Exception:
            pass
        try:
            base = getattr(self, "_drop_base", None)
            if base and sys.platform == "win32":
                cnt = ctypes.c_uint64.from_address(base + 0x110).value
                if cnt != getattr(self, "_drop_seen", 0):
                    self._drop_seen = cnt
                    hdrop = ctypes.c_uint64.from_address(base + 0x108).value
                    ctypes.c_uint64.from_address(base + 0x108).value = 0
                    if hdrop:
                        paths = self._query_drop_files(hdrop)
                        if paths:
                            self._handle_dropped_paths(paths)
        except Exception:
            pass
        try:
            self._poll_external_dragmark()
        except Exception:
            pass
        try:
            self._drop_job = self.after(80, self._poll_drops)
        except Exception:
            pass

    # ---- 外部文件拖到页面预览区时，实时在页面之间显示横杠（同拖动页面的 dropmark 效果）
    def _external_drag_boundary(self, cursor_xy=None, button_down=None):
        """若鼠标左键正按着、光标停在预览缩略图区域内，返回插入边界；否则 None。"""
        if os.name != "nt" or not self.doc or not self.preview_on:
            return None
        if getattr(self, "_thumb_drag", None) or getattr(self, "_drag", None):
            return None
        if getattr(self, "_preview_dragging", None):
            return None
        try:
            cv = self.thumb_canvas
            if not cv.winfo_exists() or not cv.winfo_ismapped():
                return None
            if button_down is None:
                button_down = bool(ctypes.windll.user32.GetAsyncKeyState(0x01) & 0x8000)
            if not button_down:
                return None
            xy = cursor_xy if cursor_xy is not None else self._drop_cursor_xy()
            if not xy:
                return None
            rx, ry = cv.winfo_rootx(), cv.winfo_rooty()
            rw, rh = cv.winfo_width(), cv.winfo_height()
            if not (rx <= xy[0] < rx + rw and ry <= xy[1] < ry + rh):
                return None
            # 只认光标下正是缩略图画布（排除滚动条等其它控件）
            try:
                under = self.winfo_containing(int(xy[0]), int(xy[1]))
                if under is not None and str(under) != str(cv):
                    return None
            except Exception:
                pass
            return self._thumb_boundary_at(cv.canvasy(xy[1] - ry))
        except Exception:
            return None

    def _clear_ext_dropmark(self):
        if getattr(self, "_ext_dropmark_y", None) is not None:
            try:
                self.thumb_canvas.delete("extdropmark")
            except Exception:
                pass
            self._ext_dropmark_y = None

    def _thumb_boundary_line_y(self, boundary):
        """页间插入横杠统一画在相邻两页之间「居中」的位置（不画在下页顶端）。"""
        n = len(self._thumb_items)
        if n == 0:
            return None
        boundary = max(0, min(int(boundary), n))
        if boundary <= 0:
            return max(4, self._thumb_items[0][0] - 6)
        return self._thumb_items[boundary - 1][1] - 4

    def _draw_thumb_drop_line(self, tag, boundary):
        line_y = self._thumb_boundary_line_y(boundary)
        if line_y is None:
            return None
        self.thumb_canvas.delete(tag)
        # 横杠宽度跟随页面预览图的实际宽度（居中排版后右侧也要覆盖到）
        rects = getattr(self, "_thumb_rects", {}) or {}
        rect = rects.get(0) or next(iter(rects.values()), None)
        if rect:
            x0, _y, tw, _th = rect
        else:
            total = max(int(self.thumb_canvas.winfo_width()), int(self.thumb_w))
            x0, tw = 12, max(20, total - 24)
        self.thumb_canvas.create_line(x0, line_y, x0 + tw, line_y,
                                      fill=ACCENT, width=2, capstyle=tk.ROUND,
                                      tags=tag)
        return line_y

    def _show_ext_dropmark(self, boundary):
        if not self._thumb_items:
            return
        line_y = self._thumb_boundary_line_y(boundary)
        if line_y is None:
            return
        if getattr(self, "_ext_dropmark_y", None) == line_y:
            return
        self._draw_thumb_drop_line("extdropmark", boundary)
        self._ext_dropmark_y = line_y

    def _poll_external_dragmark(self):
        if (not self.doc or not self.preview_on or getattr(self, "_thumb_drag", None)
                or getattr(self, "_preview_dragging", None)):
            self._clear_ext_dropmark()
            return
        b = self._external_drag_boundary()
        if b is None:
            self._clear_ext_dropmark()
        else:
            self._show_ext_dropmark(b)

    @staticmethod
    def _query_drop_files(hdrop):
        shell32 = ctypes.windll.shell32
        DragQueryFileW = shell32.DragQueryFileW
        DragQueryFileW.restype = wintypes.UINT
        DragQueryFileW.argtypes = [ctypes.c_void_p, wintypes.UINT, wintypes.LPWSTR, wintypes.UINT]
        DragFinish = shell32.DragFinish
        DragFinish.argtypes = [ctypes.c_void_p]
        out = []
        try:
            cnt = DragQueryFileW(ctypes.c_void_p(hdrop), 0xFFFFFFFF, None, 0)
            for i in range(cnt):
                n = DragQueryFileW(ctypes.c_void_p(hdrop), i, None, 0)
                if n <= 0:
                    continue
                buf = ctypes.create_unicode_buffer(n + 1)
                DragQueryFileW(ctypes.c_void_p(hdrop), i, buf, n + 1)
                if buf.value:
                    out.append(buf.value)
        finally:
            try:
                DragFinish(ctypes.c_void_p(hdrop))
            except Exception:
                pass
        return out

    # ---- 拖放到页面预览区：按松开位置把文件插入当前阅读列表
    def _drop_cursor_xy(self):
        """当前鼠标在屏幕上的坐标（拖放松开时的位置）。"""
        try:
            pt = wintypes.POINT()
            if ctypes.windll.user32.GetCursorPos(ctypes.byref(pt)):
                return (pt.x, pt.y)
        except Exception:
            pass
        return None

    def _thumb_boundary_at(self, cy):
        """预览栏画布坐标 cy 对应的插入页边界（0..页数）：落点在某页上半 → 插到它前面，下半 → 插到它后面。"""
        if not self.doc:
            return 0
        boundary = 0
        for y0, y1, idx in self._thumb_items:
            if cy > (y0 + y1) / 2.0:
                boundary = idx + 1
            else:
                break
        return max(0, min(boundary, self.doc.page_count))

    def _drop_preview_boundary(self, cursor_xy=None):
        """拖放落点在页面预览区（缩略图列表）里时返回插入边界（0..页数），否则返回 None。"""
        if not self.doc or not self.doc.page_count or not self.preview_on:
            return None
        try:
            cv = self.thumb_canvas
            if not cv.winfo_exists() or not cv.winfo_ismapped():
                return None
            xy = cursor_xy if cursor_xy is not None else self._drop_cursor_xy()
            if not xy:
                return None
            rx, ry = cv.winfo_rootx(), cv.winfo_rooty()
            rw, rh = cv.winfo_width(), cv.winfo_height()
            if not (rx <= xy[0] < rx + rw and ry <= xy[1] < ry + rh):
                return None
            return self._thumb_boundary_at(cv.canvasy(xy[1] - ry))
        except Exception:
            return None

    def _expand_dropped_paths(self, paths):
        """拖入的可以是文件或文件夹：文件夹展开为其中（不递归子文件夹）全部支持格式的文件，
        按文件名自然顺序排列；跳过 Office 的 ~$ 临时锁文件。"""
        expanded = []
        seen = set()

        def add(p):
            key = os.path.normcase(os.path.abspath(p))
            if key not in seen:
                seen.add(key)
                expanded.append(p)

        for p in paths or []:
            if not p:
                continue
            if os.path.isdir(p):
                try:
                    names = os.listdir(p)
                except OSError:
                    continue
                files = []
                for name in names:
                    if name.startswith("~$"):
                        continue
                    fp = os.path.join(p, name)
                    if (os.path.isfile(fp)
                            and os.path.splitext(name)[1].lower() in SUPPORTED_EXTS):
                        files.append(fp)
                files.sort(key=lambda fp: _natural_key(os.path.basename(fp)))
                for fp in files:
                    add(fp)
            elif os.path.isfile(p):
                add(p)
        return expanded

    def _handle_dropped_paths(self, paths, cursor_xy=None):
        """窗口收到拖放的文件/文件夹：落在页面预览区里 → 按松开位置插入当前阅读列表；
        落在别处（或还没有打开文档）→ 照旧作为新文件打开。文件夹展开为全部支持格式的文件。"""
        had_folder = any(p and os.path.isdir(p) for p in (paths or []))
        paths = self._expand_dropped_paths(paths)
        if not paths:
            self._clear_ext_dropmark()
            if had_folder:
                self.set_status(L("文件夹里没有支持的文件", "No supported files found in the folder"))
            return
        boundary = self._drop_preview_boundary(cursor_xy)
        self._clear_ext_dropmark()
        if boundary is not None:
            self.insert_dropped_files(paths, boundary)
        else:
            self.open_files(paths)

    def insert_dropped_files(self, paths, boundary):
        """把拖进预览区的文件转成页面，插入当前文档第 boundary 页前（0 = 最前，页数 = 末尾）；可撤销。"""
        if not self.doc:
            self.open_files(paths)
            return
        if not paths:
            return
        n_pages = self.doc.page_count
        boundary = max(0, min(int(boundary), n_pages))
        docs, used, errors = self._load_merge_sources(paths)
        if not docs:
            detail = "\n".join("• %s：%s" % (n, e) for n, e in errors[:8])
            messagebox.showerror(APP_TITLE, L("无法插入拖入的文件：\n%s", "Cannot insert the dropped files:\n%s") % detail, parent=self)
            return
        src = pymupdf.open()
        for k, d in enumerate(docs):
            try:
                src.insert_pdf(d)
            except Exception as exc:
                errors.append((os.path.basename(used[k]), str(exc)))
        for d in docs:
            try:
                d.close()
            except Exception:
                pass
        if src.page_count == 0:
            src.close()
            detail = "\n".join("• %s：%s" % (n, e) for n, e in errors[:8])
            messagebox.showerror(APP_TITLE, L("无法插入拖入的文件：\n%s", "Cannot insert the dropped files:\n%s") % detail, parent=self)
            return
        if not self._snapshot():
            src.close()
            messagebox.showerror(APP_TITLE, L("插入失败：无法保存撤销快照", "Insert failed: cannot take an undo snapshot"), parent=self)
            return
        try:
            self.doc.insert_pdf(src, start_at=boundary)
        except Exception as exc:
            src.close()
            if self.undo_stack:
                self.undo_stack.pop()
            if self._undo_meta:
                self._undo_meta.pop()
            messagebox.showerror(APP_TITLE, L("插入失败：\n%s", "Insert failed:\n%s") % exc, parent=self)
            return
        n_ins = src.page_count
        src.close()
        self._touch()
        self.selection = {boundary}
        self.anchor = boundary
        self._after_doc_change(boundary)
        self._scroll_thumb_into_view()
        if boundary >= n_pages:
            self.set_status(L("已在末尾追加 %d 页（Ctrl+Z 可撤销）", "Appended %d page(s) at the end (Ctrl+Z to undo)") % n_ins)
        else:
            self.set_status(L("已将 %d 页插入到第 %d 页前（Ctrl+Z 可撤销）",
                              "Inserted %d page(s) before page %d (Ctrl+Z to undo)") % (n_ins, boundary + 1))
        if errors:
            detail = "\n".join("• %s：%s" % (n, e) for n, e in errors[:8])
            messagebox.showwarning(APP_TITLE, L("以下文件未能插入，已跳过：\n%s", "These files could not be inserted and were skipped:\n%s") % detail, parent=self)

    def _menu_hwnd(self):
        """Tk 顶层窗口在 Windows 上有一层外壳窗口，取它做原生菜单的宿主。"""
        hwnd = self.winfo_id()
        try:
            parent = ctypes.windll.user32.GetParent(ctypes.c_void_p(hwnd))
            if parent:
                hwnd = parent
        except Exception:
            pass
        return hwnd

    def _native_menu(self, x_root, y_root, items):
        """弹出 Windows 原生菜单。items: [(文字, 快捷键, 回调)]；None 为分隔线；
        回调为 None 表示该项置灰不可点。菜单关闭后执行被选中的回调。"""
        entries, actions = [], {}
        cid = 0
        for it in items:
            if it is None:
                entries.append((None, "", 0))
                continue
            text, accel, cb = it
            text = tr(text)
            if cb is None:
                entries.append((text, accel, 0, False))
            else:
                cid += 1
                entries.append((text, accel, cid, True))
                actions[cid] = cb
        rc = win_popup_menu(self._menu_hwnd(), x_root, y_root, entries)
        cb = actions.get(rc)
        if cb is not None:
            cb()
        return rc

    def _save_menu(self):
        """保存按钮：弹出系统原生下拉菜单（保存 / 另存为…），外观与 Windows 菜单一致。"""
        b = self.save_mb
        x = b.winfo_rootx()
        y = b.winfo_rooty() + b.winfo_height() + 2
        self._native_menu(x, y, [("保存", "Ctrl+S", self.save),
                                 ("另存为…", "Ctrl+Shift+S", self.save_as)])

    def save(self):
        if not self.doc:
            return
        if not self.dirty and not self._merged and not getattr(self, "_ppt_source_path", None) and self.path:
            self.set_status("没有需要保存的修改。")
            return
        if not self.path:
            return self.save_as()
        self._write_pdf(self.path)

    IMAGE_EXTS = (".png", ".jpg", ".jpeg", ".bmp")

    def save_as(self):
        if not self.doc:
            return
        base = self._base_name()
        if getattr(self, "_ppt_source_path", None):
            initial_name = "%s.pdf" % base
        else:
            initial_name = "%s_%s.pdf" % (base, L("已整理", "edited"))
        target = filedialog.asksaveasfilename(
            title=L("另存为", "Save As"), defaultextension=".pdf",
            initialfile=initial_name,
            filetypes=[(L("PDF 文件", "PDF files"), "*.pdf"),
                       (L("PNG 图片", "PNG image"), "*.png"),
                       (L("JPEG 图片", "JPEG image"), "*.jpg"),
                       (L("BMP 图片", "BMP image"), "*.bmp")])
        if not target:
            return
        ext = os.path.splitext(target)[1].lower()
        if ext in self.IMAGE_EXTS:
            self._export_images(target)
            return
        if not ext:
            target += ".pdf"
        same = bool(self.path) and os.path.normcase(target) == os.path.normcase(self.path)
        self._write_pdf(target, adopt=not same)

    def _export_images(self, target):
        """把每页导出成图片：单页就用给的文件名，多页依次加 -1、-2…… 后缀（200 dpi）。"""
        ext = os.path.splitext(target)[1].lower()
        if ext == ".jpeg":
            ext = ".jpg"
        fmt = {".png": "PNG", ".jpg": "JPEG", ".bmp": "BMP"}.get(ext, "PNG")
        if fmt == "BMP" and not HAS_PIL:
            fmt = "PNG"
            target = os.path.splitext(target)[0] + ".png"
            ext = ".png"
        stem = os.path.splitext(target)[0]
        n = self.doc.page_count
        z = 200 / 72.0
        made = []
        try:
            for i in range(n):
                pix = self.doc[i].get_pixmap(matrix=pymupdf.Matrix(z, z), alpha=False)
                if pix.n != 3:
                    pix = pymupdf.Pixmap(pymupdf.csRGB, pix, 0)
                out = target if n == 1 else "%s-%d%s" % (stem, i + 1, ext)
                if fmt == "PNG":
                    pix.save(out)
                else:
                    img = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
                    if fmt == "JPEG":
                        img.save(out, "JPEG", quality=92, optimize=True)
                    else:
                        img.save(out, "BMP")
                made.append(out)
        except Exception as exc:
            messagebox.showerror(APP_TITLE, L("导出图片失败：\n%s", "Failed to export images:\n%s") % exc, parent=self)
            return
        if n == 1:
            self.set_status(L("已导出图片：%s", "Image exported: %s") % made[0])
        else:
            self.set_status(L("已导出 %d 张图片到：%s", "Exported %d images to: %s") % (n, os.path.dirname(target)))

    def _write_pdf(self, target, adopt=True):
        tmp = target + ".saving.tmp"
        closed_for_replace = False
        try:
            ppt_src = getattr(self, "_ppt_source_path", None)
            if ppt_src and not self.dirty and not self._merged:
                # 直接阅读的 PPTX 平时不转换；只有保存 / 另存为时才导出为矢量 PDF
                self.set_status(L("正在导出为 PDF，请稍候…", "Exporting to PDF, please wait…"))
                try:
                    self.update_idletasks()
                except Exception:
                    pass
                export_doc = _ppt_to_pdf_cached(ppt_src)
                if export_doc is not None:
                    try:
                        export_doc.save(tmp, garbage=3, deflate=True)
                    finally:
                        try:
                            export_doc.close()
                        except Exception:
                            pass
                else:
                    # 没有可用的 PowerPoint / WPS 时，退回把当前阅读文档存成 PDF
                    self.doc.save(tmp, garbage=3, deflate=True)
            else:
                self.doc.save(tmp, garbage=3, deflate=True)
            # Windows 上当前打开的自有 PDF 仍占用着原文件句柄，覆盖前必须先关闭，
            # 否则 os.replace 会报 WinError 5（拒绝访问）。仅当目标正是当前打开的文档时才关闭。
            same_open = False
            try:
                cur_name = getattr(self.doc, "name", "") or ""
                if cur_name and not str(cur_name).startswith("<"):
                    same_open = (os.path.normcase(os.path.abspath(cur_name))
                                 == os.path.normcase(os.path.abspath(target)))
            except Exception:
                same_open = False
            if not same_open and self.path:
                try:
                    same_open = (os.path.normcase(os.path.abspath(self.path))
                                 == os.path.normcase(os.path.abspath(target)))
                except Exception:
                    same_open = False
            if same_open:
                try:
                    self.doc.close()
                except Exception:
                    pass
                closed_for_replace = True
            if os.path.exists(target):
                os.replace(tmp, target)
            else:
                os.rename(tmp, target)
        except Exception as exc:
            if os.path.exists(tmp):
                try:
                    os.remove(tmp)
                except OSError:
                    pass
            if closed_for_replace:
                # 覆盖失败（如目标被其它程序占用）时重新打开原文档，保持界面可继续操作
                recover = target if os.path.exists(target) else (self.path or self._source_path)
                try:
                    if recover and os.path.exists(recover):
                        self.doc = pymupdf.open(recover)
                except Exception:
                    pass
            messagebox.showerror(APP_TITLE, "保存失败：\n%s" % exc, parent=self)
            return
        page = self.cur
        if not closed_for_replace:
            try:
                self.doc.close()
            except Exception:
                pass
        self.doc = pymupdf.open(target)
        self._retire_page_cache()
        self._chars_cache.clear()
        self._lines_cache.clear()
        self._ocr_layer_cache.clear()
        self._ocr_lines_cache.clear()
        self._ocr_err = ""
        if adopt:
            self.path = target
            self._merged = False
            self._doc_name = os.path.basename(target)
            self._source_path = target
            # 已保存为普通 PDF，后续直接保存 PDF 即可
            self._ppt_source_path = None
            self.title("%s — %s" % (os.path.basename(target), APP_TITLE))
        self.dirty = False
        self.cur = min(page, self.doc.page_count - 1)
        self.rebuild_thumbs()
        self.layout_pages()
        self.align_to_page(self.cur, "top")
        self.render_all()
        self.set_status("已保存：%s" % target)

    # ------------------------------------------------------------ 打印
    def open_print_dialog(self, event=None):
        if not self.doc or not self.doc.page_count:
            self.set_status("请先打开一个 PDF 再打印")
            return "break"
        d = self._print_dialog
        if d is not None:
            try:
                if d.winfo_exists():
                    d.lift()
                    d.focus_set()
                    return "break"
            except Exception:
                pass
        self._print_dialog = PrintDialog(self)
        return "break"

    def _render_for_print(self, idx):
        """把页面渲染成打印机要的 32 位 BGRX 位图（200 dpi）。"""
        page = self.doc[idx]
        z = PRINT_DPI / 72.0
        pix = page.get_pixmap(matrix=pymupdf.Matrix(z, z), alpha=False)
        if pix.n != 3:
            pix = pymupdf.Pixmap(pymupdf.csRGB, pix, 0)
        if HAS_PIL:
            img = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
            buf = img.tobytes("raw", "BGRX")
        else:
            s = pix.samples
            n = len(s) // 3
            out = bytearray(n * 4)
            out[0::4] = s[2::3]
            out[1::4] = s[1::3]
            out[2::4] = s[0::3]
            buf = bytes(out)
        return buf, pix.width, pix.height

    def do_print(self, printer, pages, copies=1, output_path=None, options=None, devmode=None):
        """按页号列表发打印任务（按份数重复）；output_path 只给虚拟 PDF 打印机用。
        options: {"scale_mode": "fit"|"actual"|"custom", "scale_pct": float}
        devmode: build_printer_devmode 组装好的 DEVMODE 字节串（方向/纸张/双面）"""
        if not self.doc or not pages:
            return False
        total = len(pages) * copies
        per = len(pages)
        title = "%s — %s" % (self._doc_name or L("未命名.pdf", "Untitled.pdf"), APP_TITLE)

        def render(k):
            return self._render_for_print(pages[k % per])

        def prog(k, tot):
            self.set_status("正在打印：第 %d / %d 份，第 %d 页（总计 %d 页）…"
                            % (k // per + 1, copies, pages[k % per] + 1, tot))
            self.update_idletasks()

        self.set_status("正在准备打印…")
        self.update_idletasks()
        try:
            print_bitmaps_win32(printer, total, render, title,
                                output_path=output_path, on_progress=prog,
                                options=options, devmode=devmode)
        except Exception as exc:
            messagebox.showerror(APP_TITLE, "打印失败：\n%s" % exc, parent=self)
            self.set_status("打印失败：%s" % exc)
            return False
        if output_path:
            self.set_status("已打印输出为 PDF：%s" % output_path)
        else:
            self.set_status("已发送打印任务：%s（%d 页 × %d 份）" % (printer, per, copies))
        return True

    def do_print_matrix(self, printer, pages, rows, cols, margin_mm, gap_mm,
                        paper_w_mm, paper_h_mm, output_path=None, devmode=None):
        """矩阵打印：把 pages 按 rows×cols 排到纸张位图上逐张发送到打印机（200 DPI）。
        每页保持原始纵横比在单元格内自动适配并居中；纸张留边/间距按 mm 参数。"""
        if not self.doc or not pages:
            return False
        per = max(1, int(rows) * int(cols))
        total = max(1, int(math.ceil(len(pages) / float(per))))
        title = "%s — %s" % (self._doc_name or L("未命名.pdf", "Untitled.pdf"), APP_TITLE)

        def render(k):
            sheet, _tot = _render_matrix_sheet_pil(
                self.doc, pages, rows, cols, margin_mm, gap_mm,
                paper_w_mm, paper_h_mm, sheet_index=k, px_width=None, guides=False)
            if HAS_PIL:
                buf = sheet.convert("RGB").tobytes("raw", "BGRX")
            else:
                raw = sheet.convert("RGB").tobytes()
                n = len(raw) // 3
                out = bytearray(n * 4)
                out[0::4] = raw[2::3]
                out[1::4] = raw[1::3]
                out[2::4] = raw[0::3]
                buf = bytes(out)
            return buf, sheet.width, sheet.height

        def prog(k, tot):
            self.set_status("正在矩阵打印：第 %d / %d 张（每张 %d 行 × %d 列）…" % (k + 1, tot, rows, cols))
            self.update_idletasks()

        self.set_status("正在准备矩阵打印…")
        self.update_idletasks()
        try:
            print_bitmaps_win32(printer, total, render, title,
                                output_path=output_path, on_progress=prog,
                                options={"scale_mode": "fit", "scale_pct": 100.0},
                                devmode=devmode)
        except Exception as exc:
            messagebox.showerror(APP_TITLE, "矩阵打印失败：\n%s" % exc, parent=self)
            self.set_status("矩阵打印失败：%s" % exc)
            return False
        if output_path:
            self.set_status("已矩阵打印输出为 PDF：%s（共 %d 张）" % (output_path, total))
        else:
            self.set_status("已发送矩阵打印任务：%s（%d 页，每张 %d×%d，共 %d 张）"
                            % (printer, len(pages), rows, cols, total))
        return True

    # ------------------------------------------------------------ 排版与缩放
    def layout_pages(self):
        self.layout = []
        y = 16.0
        if not self.doc:
            self.content_h = 0
            return
        for i in range(self.doc.page_count):
            r = self.doc[i].rect
            w, h = r.width * self.zoom, r.height * self.zoom
            self.layout.append((i, y, w, h))
            y += h + 16
        self.content_h = y

    def page_geo(self, idx):
        if not self.layout:
            return (0, 0.0, 1.0, 1.0)
        return self.layout[min(idx, len(self.layout) - 1)]

    def _content_size(self):
        cw = max(self.canvas.winfo_width(), 200)
        ch = max(self.canvas.winfo_height(), 200)
        return cw, ch

    def set_fit(self, mode):
        if not self.doc:
            return
        self.fit_mode = mode
        self._refit_auto()

    def fit_width(self):
        page = self.doc[self.cur]
        cw, _ = self._content_size()
        self.zoom = max(0.1, min(8.0, (cw - 36) / page.rect.width))
        self._after_zoom()

    def fit_page(self):
        page = self.doc[self.cur]
        cw, ch = self._content_size()
        mx, my = self._fit_page_margins()
        self.zoom = max(0.1, min(8.0, min((cw - mx) / page.rect.width,
                                          (ch - my) / page.rect.height)))
        self._after_zoom()

    def _after_zoom(self):
        self.zoom_var.set("%d%%" % int(self.zoom * 100))
        self.layout_pages()
        self.align_to_page(self.cur, "top")
        self.render_all()

    def set_zoom(self, z, anchor=None):
        if not self.doc:
            return
        z = min(max(z, 0.1), 8.0)
        cw, ch = self._content_size()
        if anchor is None:
            anchor = (cw / 2, ch / 2)
        old_z = self.zoom
        old_layout = list(self.layout)
        old_sy, old_sx = self.scroll_y, self.scroll_x
        # 先按缩放前的排版，算出鼠标指针下那个文档点的位置（页面坐标）
        hit = None
        if old_layout and old_z > 0:
            if self.cross_page:
                y_doc = old_sy + anchor[1]
                for (i, top, w, h) in old_layout:
                    if top <= y_doc <= top + h:
                        hit = (i, (anchor[0] - ((cw - w) / 2.0 - old_sx)) / old_z,
                               (y_doc - top) / old_z)
                        break
            else:
                i = self.cur
                r = self.doc[i].rect
                ow, oh = r.width * old_z, r.height * old_z
                ox = (cw - ow) / 2.0 - old_sx
                hit = (i, (anchor[0] - ox) / old_z, (anchor[1] - self.oy) / old_z)
        self.zoom = z
        self.fit_mode = "free"
        self.zoom_var.set("%d%%" % int(self.zoom * 100))
        self.layout_pages()
        if hit is not None:
            idx, px, py = hit
            _, top, w, h = self.page_geo(idx)
            # 把缩放前指针下的那个点保持在指针位置（横向、纵向都跟手）
            if self.cross_page:
                self.scroll_y = top + py * z - anchor[1]
            else:
                self.cur = idx
                self.oy = anchor[1] - py * z
            self.scroll_x = (cw - w) / 2.0 + px * z - anchor[0]
        else:
            self.scroll_x = 0.0
        self._clamp_scroll()
        self._schedule_render()          # 连续 Ctrl+滚轮时合并重绘，只渲染停下来的那一档

    def _cancel_render_job(self):
        if self._render_job is not None:
            try:
                self.after_cancel(self._render_job)
            except Exception:
                pass
            self._render_job = None

    def _schedule_render(self, delay=70):
        """缩放时把连续多次重绘合并成一次：排版和百分比立即更新，位图等约 70ms 没有新动作再渲染。"""
        self._cancel_render_job()
        self._render_job = self.after(delay, self._run_scheduled_render)

    def _run_scheduled_render(self):
        self._render_job = None
        self.render_all()

    def _clamp_scroll(self):
        cw, ch = self._content_size()
        if self.cross_page:
            self.scroll_y = min(max(self.scroll_y, 0.0), max(self.content_h - ch, 0.0))
            mw = max((w for (_, _, w, _h) in self.layout), default=cw)
            ex = max((mw - cw) / 2.0, 0.0)
            self.scroll_x = min(max(self.scroll_x, -ex), ex)
        else:
            _, _, w, h = self.page_geo(self.cur)
            if h < ch:
                self.oy = (ch - h) / 2
            else:
                self.oy = min(0.0, max(ch - h, self.oy))
            ex = max((w - cw) / 2.0, 0.0)
            self.scroll_x = min(max(self.scroll_x, -ex), ex)

    # ------------------------------------------------------------ 渲染
    def _page_photo(self, idx):
        """取某页在当前缩放下的 Tk 位图（带缓存）。
        超大页面（当前缩放下的像素数超过 MAX_PAGE_PIXELS）先按比例降采样渲染，再用双三次插值拉到显示尺寸，
        避免动辄几百 MB 的位图；只缓存当前缩放的位图，旧缩放的位图在 render_all 里释放。"""
        key = (idx, round(self.zoom, 4))
        ph = self._pix_cache.get(key)
        if ph is not None:
            self._pix_cache.pop(key)             # 移到最后：保持“最近用过”的顺序
            self._pix_cache[key] = ph
            return ph
        page = self.doc[idx]
        z = self.zoom
        r = page.rect
        full_w = max(1, int(round(r.width * z)))
        full_h = max(1, int(round(r.height * z)))
        photo = None
        pw = phh = 0
        raster_px = 0
        if full_w * full_h > MAX_PAGE_PIXELS and HAS_PIL:
            try:
                k = (MAX_PAGE_PIXELS / float(full_w * full_h)) ** 0.5
                zr = z * k
                pix = page.get_pixmap(matrix=pymupdf.Matrix(zr, zr), alpha=False)
                raster_px = pix.width * pix.height
                im = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
                pw = max(1, int(round(pix.width * z / zr)))
                phh = max(1, int(round(pix.height * z / zr)))
                del pix
                im = im.resize((pw, phh), Image.Resampling.BICUBIC)
                photo = self._ppm_photo(im)      # PPM 直喂 Tk，比 PNG 编码 + 解码快得多
                del im
            except Exception:
                photo = None
                pw = phh = 0
        if photo is None:
            pix = page.get_pixmap(matrix=pymupdf.Matrix(z, z), alpha=False)
            pw, phh = pix.width, pix.height
            raster_px = pw * phh
            photo = tk.PhotoImage(data=b"P6\n%d %d\n255\n" % (pw, phh) + pix.samples)
            del pix
        self._pix_cache[key] = photo
        self._pix_px[key] = pw * phh
        self._raster_px[key] = raster_px     # 实际交给 MuPDF 栅格化的像素数（诊断 / 测试用）
        return photo

    def _trim_page_cache(self, keep_keys):
        """只保留当前缩放的位图；总像素超出预算时，先按“最久没用过”的顺序丢不在屏幕上的页。"""
        zk = round(self.zoom, 4)
        for k in list(self._pix_cache):
            if k[1] != zk:
                self._pix_cache.pop(k, None)
        for k in list(self._pix_px):
            if k not in self._pix_cache:
                self._pix_px.pop(k, None)
        for k in list(self._raster_px):
            if k not in self._pix_cache:
                self._raster_px.pop(k, None)
        total = sum(self._pix_px.values())
        if total <= PAGE_CACHE_PIXELS:
            return
        for k in list(self._pix_cache):
            if total <= PAGE_CACHE_PIXELS:
                break
            if k in keep_keys:
                continue
            self._pix_cache.pop(k, None)
            total -= self._pix_px.pop(k, 0)

    def render_all(self):
        """重画阅读区（连续模式画可见页，单页模式只画当前页）。
        · 画布上的页图项保留复用，滚动 / 平移只改坐标，不再删了重建（更跟手，也更省资源）；
        · 只有出现新页或换了缩放才真正栅格化；新位图先渲染好再一次性换上，中间不留空白帧，
          所以撤销、重排、换页时不会先“闪没”一下再出现。"""
        self._cancel_render_job()
        if not self.doc or self.doc.page_count == 0:
            self.canvas.delete("page")
            self._page_items = {}
            self._pix_cache.clear()
            self._pix_px.clear()
            self._pil_cache.clear()
            self._draw_hint(L("文档中没有页面", "The document has no pages"))
            return
        self.canvas.delete("hint")
        cw, ch = self._content_size()
        plan = []                                   # [(页号, 画布 x, 画布 y)]
        if self.cross_page:
            self._clamp_scroll()
            top, bot = self.scroll_y, self.scroll_y + ch
            for (i, y, w, h) in self.layout:
                if y + h < top - 20 or y > bot + 20:
                    continue
                plan.append((i, (cw - w) / 2 - self.scroll_x, y - self.scroll_y))
            self._sync_current_from_scroll()
        else:
            i = self.cur
            _, _, w, h = self.page_geo(i)
            self.page_px = (w, h)
            self._clamp_scroll()
            self.ox = (cw - w) / 2 - self.scroll_x
            plan.append((i, self.ox, self.oy))
        keep_keys = set()
        created = False
        for (i, x, y) in plan:
            ph = self._page_photo(i)
            keep_keys.add((i, round(self.zoom, 4)))
            view = self._page_items.get(i)
            if view is None:
                item = self.canvas.create_image(x, y, anchor="nw", image=ph, tags="page")
                self._page_items[i] = (item, ph)
                created = True
            elif view[1] is not ph:
                self.canvas.itemconfigure(view[0], image=ph)
                self.canvas.coords(view[0], x, y)
                self._page_items[i] = (view[0], ph)
            else:
                self.canvas.coords(view[0], x, y)
        if len(self._page_items) != len(plan):
            live = {p[0] for p in plan}
            for i in list(self._page_items):
                if i not in live:
                    try:
                        self.canvas.delete(self._page_items[i][0])
                    except Exception:
                        pass
                    self._page_items.pop(i, None)
        self._retired_photos = []                   # 新图已经在画布上了，旧位图这时才真正释放
        if created:
            self.canvas.tag_lower("page")
        self._trim_page_cache(keep_keys)
        self.redraw_selection()
        self.redraw_find()
        self._update_page_label()
        self._highlight_thumbs()

    # 兼容旧调用
    def render_page(self, keep_point=None):
        self.render_all()

    def redraw(self):
        self.render_all()

    def _sync_current_from_scroll(self):
        if not self.layout:
            return
        ch = self._content_size()[1]
        mid = self.scroll_y + ch / 2
        best = self.cur
        for (i, y, w, h) in self.layout:
            if y <= mid <= y + h:
                best = i
                break
            if y > mid:
                best = max(i - 1, 0)
                break
        else:
            best = len(self.layout) - 1
        if best != self.cur:
            self.cur = best
            self._scroll_thumb_into_view()

    def align_to_page(self, idx, where="top"):
        if not self.doc:
            return
        idx = max(0, min(idx, self.doc.page_count - 1))
        _, top, w, h = self.page_geo(idx)
        ch = self._content_size()[1]
        self.scroll_x = 0.0          # 翻到新页时横向回到居中
        if self.cross_page:
            self.scroll_y = top - 16 if where == "top" else (top + h - ch if h > ch else top - 16)
            self._clamp_scroll()
        else:
            self.oy = 0.0 if where == "top" else min(0.0, ch - h)
            self._clamp_scroll()

    def goto(self, index, anchor=None, fade=False):
        if not self.doc or self.doc.page_count == 0:
            return
        index = max(0, min(index, self.doc.page_count - 1))
        if index == self.cur and self.canvas.find_withtag("page"):
            return
        self.selection = {index}
        self.anchor = index
        changed = index != self.cur
        self.clear_selection(quiet=True)
        self._pending_fade = bool(fade and self.fullscreen and HAS_PIL)
        if self._pending_fade:
            self._fade_old = self._grab_canvas()
        self.cur = index
        if changed and not self.cross_page:
            # 禁止跨页（翻页模式）：每翻到新的一页都回到「适应整页」
            self._fit_page_for(index)
            self.layout_pages()
            self.oy = 0.0
            self.scroll_x = 0.0
        self.align_to_page(index, "top" if anchor is None else anchor)
        self.render_all()
        if self._pending_fade:
            # 新页画面直接按排版合成到内存里，不经过屏幕——否则会先闪一下新页再开始淡入
            self._fade_new = self._compose_canvas()
            self._start_fade()
        self._scroll_thumb_into_view()

    def _jump_entry(self, event=None):
        text = self.page_var.get().split("/")[0].strip()
        try:
            self.goto(int(text) - 1, fade=True)
        except ValueError:
            self._update_page_label()
        return "break"

    # ---- 全屏淡入淡出
    def _grab_canvas(self):
        """按画布真实像素抓一帧（原分辨率，不缩放，避免放大后发虚）。"""
        if not HAS_PIL:
            return None
        try:
            x0 = self.canvas.winfo_rootx()
            y0 = self.canvas.winfo_rooty()
            w = self.canvas.winfo_width()
            h = self.canvas.winfo_height()
            img = ImageGrab.grab(bbox=(x0, y0, x0 + w, y0 + h)).convert("RGB")
            if img.size != (w, h):
                img = img.resize((w, h), Image.BILINEAR)
            return img
        except Exception as exc:
            self._grab_err = "%s: %s" % (type(exc).__name__, exc)
            return None

    def _pil_page(self, idx):
        """页面位图的 PIL 版本（只有全屏淡入淡出合成时才用，按需栅格化、只留最近 4 张，
        平时不再随页面缓存常驻一份，省下约四成常驻内存）。"""
        key = (idx, round(self.zoom, 4))
        im = self._pil_cache.get(key)
        if im is None and HAS_PIL and self.doc and 0 <= idx < self.doc.page_count:
            try:
                pix = self.doc[idx].get_pixmap(matrix=pymupdf.Matrix(self.zoom, self.zoom), alpha=False)
                im = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
                del pix
                self._pil_cache[key] = im
                if len(self._pil_cache) > 4:
                    for k in list(self._pil_cache)[:-3]:
                        self._pil_cache.pop(k, None)
            except Exception:
                im = None
        return im

    def _compose_canvas(self):
        """按当前排版把“翻页后画布上应显示的画面”直接合成成 PIL 图（不经过屏幕）。"""
        if not HAS_PIL:
            return None
        try:
            cw, ch = self._content_size()
            try:
                bg = self.canvas.cget("bg")
                img = Image.new("RGB", (cw, ch), bg)
            except Exception:
                img = Image.new("RGB", (cw, ch), (91, 97, 107))
            if self.cross_page:
                top, bot = self.scroll_y, self.scroll_y + ch
                pages = []
                for (i, y, w, h) in self.layout:
                    if y + h < top - 20 or y > bot + 20:
                        continue
                    pages.append((i, (cw - w) / 2.0 - self.scroll_x, y - self.scroll_y))
            else:
                i = self.cur
                _, _, w, h = self.page_geo(i)
                pages = [(i, self.ox, self.oy)]
            for (i, x, y) in pages:
                pim = self._pil_page(i)
                if pim is not None:
                    img.paste(pim, (int(round(x)), int(round(y))))
            return img
        except Exception as exc:
            self._grab_err = "%s: %s" % (type(exc).__name__, exc)
            return None

    def _ppm_photo(self, img):
        """PIL 图 → tk PhotoImage（手写 PPM 头 + tobytes，比 ImageTk 快且不缩放）。"""
        w, h = img.size
        return tk.PhotoImage(data=b"P6\n%d %d\n255\n" % (w, h) + img.tobytes())

    def _start_fade(self, duration=0.7):
        """按真实时钟做 duration 秒的淡入淡出，缓入缓出，帧随机器快慢自适应。"""
        old, new = getattr(self, "_fade_old", None), getattr(self, "_fade_new", None)
        if not old or not new:
            return
        if old.size != new.size:
            new = new.resize(old.size)
        state = {"item": None, "t0": time.perf_counter()}

        def tick():
            t = min(1.0, (time.perf_counter() - state["t0"]) / duration)
            # smoothstep：两端慢、中间快，比线性更接近真实淡出淡入
            a = t * t * (3.0 - 2.0 * t)
            try:
                self._fade_photo = self._ppm_photo(Image.blend(old, new, a))
            except Exception as exc:
                self._grab_err = "%s: %s" % (type(exc).__name__, exc)
                self.canvas.delete("fade")
                self._fade_job = None
                return
            if state["item"] is None:
                state["item"] = self.canvas.create_image(0, 0, anchor="nw",
                                                         image=self._fade_photo,
                                                         tags="fade")
            else:
                self.canvas.itemconfigure(state["item"], image=self._fade_photo)
            self.canvas.tag_raise("fade")
            if t >= 1.0:
                self.canvas.delete("fade")
                self._fade_job = None
                return
            self._fade_job = self.after(1, tick)

        if self._fade_job:
            try:
                self.after_cancel(self._fade_job)
            except Exception:
                pass
        tick()

    def _on_resize(self, event):
        if not self.doc:
            self.canvas.delete("hint")
            self._draw_hint(L("打开一个文件开始阅读", "Open a file to start reading"))
            return
        size = (self.canvas.winfo_width(), self.canvas.winfo_height())
        if size == self._last_size:
            return
        self._last_size = size
        # 拖边框：等尺寸稳定约 70ms 再统一重排、重绘一次；
        # 最大化 / 还原 / 贴靠：系统会播放约 0.3 秒的窗口动画，这期间先按住不动，
        # 动画播完再一次性贴合、重绘，画面才和系统自带动画一致、不会闪灰黑块
        if self._resize_job is not None:
            try:
                self.after_cancel(self._resize_job)
            except Exception:
                pass
        hold = self._anim_hold_ms()
        delay = (hold + 20) if hold > 0 else 70
        self._resize_job = self.after(delay, self._apply_resize)

    def _apply_resize(self):
        self._resize_job = None
        if not self.doc:
            return
        hold = self._anim_hold_ms()
        if hold > 0:                 # 还在系统动画里：接着等
            self._resize_job = self.after(hold + 20, self._apply_resize)
            return
        if self.fit_mode in ("width", "page"):
            self._refit_auto()
        else:
            self._clamp_scroll()
            self.render_all()

    def _update_page_label(self):
        if not self.doc or self.doc.page_count == 0:
            self.page_var.set("- / -")
            return
        self.page_var.set("%d / %d" % (self.cur + 1, self.doc.page_count))

    def _update_toolbar_state(self):
        has = self.doc is not None and self.doc.page_count > 0
        for b in (self.btn_fitw, self.btn_fitp, self.btn_out, self.btn_in,
                  self.btn_rotl, self.btn_rotr, self.save_mb, self.btn_print,
                  self.btn_doodle, self.btn_doodle_arrow, self.btn_find):
            b.state(["!disabled"] if has else ["disabled"])
        if getattr(self, "btn_undo", None) is not None:
            self.btn_undo.state(["!disabled"] if (has and self.undo_stack) else ["disabled"])
        # 「载入本文件夹图片」只在当前打开的是单个图片文件（且仍是一页）时可用
        can_folder = bool(has and self._single_image_path and self.doc.page_count == 1)
        self.btn_folder.state(["!disabled"] if can_folder else ["disabled"])
        self.page_entry.state(["!disabled"] if has else ["disabled"])
        if self.doc:
            self.thumb_info.configure(text="%d 页%s" % (self.doc.page_count,
                                                       "  •" if self.dirty else ""))

    # ------------------------------------------------------------ 滚轮 / 平移
    def _on_wheel(self, event):
        if not self.doc:
            return
        if event.state & 0x0004:  # Ctrl + 滚轮：以鼠标位置为中心缩放（全屏里同样可用）
            self.set_zoom(self.zoom * (1.12 if event.delta > 0 else 1 / 1.12),
                          anchor=(event.x, event.y))
            return
        up = event.delta > 0
        # 全屏与窗口内规则一致：翻页模式 → 翻页（带淡入淡出）；滚动模式 → 滚动（连续排版）
        if self.wheel_flip:
            self.goto(self.cur - 1 if up else self.cur + 1,
                      anchor="bottom" if up else "top", fade=True)
            return
        cw, ch = self._content_size()
        step = 96 if up else -96
        if self.cross_page:
            self.scroll_y -= step
            self._clamp_scroll()
            self.render_all()
            return
        # 单页模式：滚到页边就停（不允许跨页）
        _, _, w, h = self.page_geo(self.cur)
        self.oy += step
        if h <= ch:
            self.oy = (ch - h) / 2
        else:
            self.oy = min(0.0, max(ch - h, self.oy))
        self.render_all()

    def _pan_start(self, event):
        # 中键拖动：上下左右都能平移（页面放大超过阅读区时，横向也能拖着看），全屏同样有效
        self._drag = ("pan", event.x, event.y, self.scroll_x, self.scroll_y, self.oy)
        try:
            self.canvas.configure(cursor="fleur")
        except tk.TclError:
            pass

    def _pan_move(self, event):
        if not self._drag or self._drag[0] != "pan":
            return
        _, x0, y0, sx0, sy0, oy0 = self._drag
        dx = event.x - x0
        dy = event.y - y0
        self.scroll_x = sx0 - dx
        if self.cross_page:
            self.scroll_y = sy0 - dy
        else:
            self.oy = oy0 + dy
        self._clamp_scroll()
        self.render_all()

    def _pan_end(self, event):
        if self._drag and self._drag[0] == "pan":
            self._drag = None
            try:
                self.canvas.configure(cursor="pencil" if self.doodle_on else
                                      ("xterm" if self.mode == "text" else "crosshair"))
            except tk.TclError:
                pass

    # ------------------------------------------------------------ 坐标换算
    def _page_origin(self, idx):
        cw, ch = self._content_size()
        if self.cross_page:
            _, top, w, h = self.page_geo(idx)
            return ((cw - w) / 2 - self.scroll_x, top - self.scroll_y)
        return (self.ox, self.oy)

    def _canvas_to_page(self, cx, cy):
        """返回 (页号, 页面坐标 Point)；点在页面外则页号为 None。"""
        if not self.doc:
            return None, None
        cw, ch = self._content_size()
        if self.cross_page:
            y = self.scroll_y + cy
            for (i, top, w, h) in self.layout:
                if top <= y <= top + h:
                    x0 = (cw - w) / 2 - self.scroll_x
                    if x0 <= cx <= x0 + w:
                        return i, pymupdf.Point((cx - x0) / self.zoom,
                                                (y - top) / self.zoom)
                    return i, None
            return None, None
        i = self.cur
        _, _, w, h = self.page_geo(i)
        x0, y0 = self.ox, self.oy
        if x0 <= cx <= x0 + w and y0 <= cy <= y0 + h:
            return i, pymupdf.Point((cx - x0) / self.zoom, (cy - y0) / self.zoom)
        return None, None

    def _point_in_page(self, cx, cy):
        return self._canvas_to_page(cx, cy)[1] is not None

    # ------------------------------------------------------------ 鼠标选择
    def _on_hover(self, event):
        if self._drag:
            return
        if not self.doc:
            # 未载入文档时只有提示文字可点击：悬停其上显示手型
            try:
                cur = self.canvas.find_withtag("current")
                if cur and "hint" in self.canvas.gettags(cur[0]):
                    self.canvas.configure(cursor="hand2")
                else:
                    self.canvas.configure(cursor="")
            except Exception:
                pass
            return
        if self.doodle_on:
            self.canvas.configure(cursor="pencil")
        elif self.mode == "text":
            self.canvas.configure(cursor="xterm")
        else:
            self.canvas.configure(cursor="crosshair")

    def _on_press(self, event):
        if not self.doc:
            return
        idx, pt = self._canvas_to_page(event.x, event.y)
        if pt is None:
            self.clear_selection(quiet=True)
            return
        if self.doodle_on:
            # 一笔只能留在起始页内；拖出页面时坐标会钳在页边上
            self.clear_selection(quiet=True)
            self._drag_moved = False
            self._doodle_points = [(pt.x, pt.y)]
            self._doodle_canvas_points = [(event.x, event.y)]
            self._drag = ("doodle", idx, pt, event.x, event.y)
            self.canvas.delete("doodle_preview")
            return
        self.sel_page = idx
        self.canvas.delete("sel")
        self.sel = None
        self.sel_text = None
        self.sel_rects = []
        self._drag_moved = False
        if self.mode == "text":
            # 按在图片上且这里没有文字层字符：走 OCR 层（第一次会先把这一页的图片文字认一遍并缓存）
            layer = self._press_layer(idx, pt)
            ci = self._char_index_at(idx, pt, layer)
            self._drag = ("text", idx, ci, event.x, event.y, layer)
        else:
            self._drag = ("sel", idx, pt, event.x, event.y)
        self._drag_moved = False

    def _press_layer(self, idx, pt):
        """文字模式下按下时用哪一层：'text' 文字层 / 'ocr' 图片 OCR 层。
        · 按在图片上、且该处没有文字层字符 → 用 OCR 层；
        · 整页都没有文字层（扫描页 / 文字已转曲导出的 PDF）→ 整页按图片做 OCR 层；
        这一页没识别过就先识别一次（结果缓存，下次按下直接用）。"""
        try:
            on_img = self._image_at(idx, pt) is not None
        except Exception:
            on_img = False
        page_has_text = True
        if not on_img:
            # 没按在图片上：看这一页有没有文字层；整页都没有就整页 OCR
            page_has_text = bool(self._page_chars(idx))
            on_img = not page_has_text
        if on_img:
            for (r, c, b, l) in self._page_chars(idx):
                if r.x0 - 2 <= pt.x <= r.x1 + 2 and r.y0 - 4 <= pt.y <= r.y1 + 4:
                    on_img = False          # 这里本来就有可选中的文字（含隐藏文字层），不用 OCR
                    page_has_text = True
                    break
        if not on_img:
            return "text"
        if idx in self._ocr_layer_cache:
            return "ocr" if self._ocr_layer_cache[idx] else "text"
        if page_has_text:
            self.set_status("图片里有文字，正在 OCR 识别，请稍候…")
        else:
            self.set_status("图文页没有文字层（可能是扫描件，或文字已转曲），正在 OCR 识别，请稍候…")
        self.update_idletasks()
        chars = self._ocr_layer(idx)
        if chars:
            if page_has_text:
                self.set_status("图片文字已识别（OCR）—— 按住拖动选择")
            else:
                self.set_status("本页没有文字层（可能是扫描件，或文字已转曲），OCR 已识别文字 —— 按住拖动选择")
            return "ocr"
        if self._ocr_err:
            self.set_status("OCR 识别失败：%s" % self._ocr_err)
        elif page_has_text:
            self.set_status("图片里没有识别到文字")
        else:
            self.set_status("本页没有文字层（可能是扫描件，或文字已转曲），也没有识别到文字")
        return "text"

    def _ocr_layer(self, idx, force=False):
        """取某页的 OCR 文字层：[(Rect, 字符, 1, 行号), ...]（坐标是页面 pt）。
        每页只识别一次并缓存；失败 / 无文字也记住。识别失败原因放在 self._ocr_err。"""
        if not force and idx in self._ocr_layer_cache:
            return self._ocr_layer_cache[idx] or []
        chars = []
        self._ocr_err = ""
        try:
            page = self.doc[idx]
            z = OCR_RENDER_SCALE
            pix = page.get_pixmap(matrix=pymupdf.Matrix(z, z), alpha=False)
            if pix.width > 9000 or pix.height > 9000:     # Windows OCR 单边上限 10000 像素
                z = z * min(9000.0 / pix.width, 9000.0 / pix.height)
                pix = page.get_pixmap(matrix=pymupdf.Matrix(z, z), alpha=False)
            lines = ocr_recognize_png(pix.tobytes("png"))
            chars = self._ocr_words_to_chars(lines, z)
            # 这页本来就有文字层（如扫描件自带的隐藏文字层）：与文字层重叠的识别结果丢掉，避免重复
            tchars = self._page_chars(idx)
            if tchars and chars:
                keep = []
                for item in chars:
                    r = item[0]
                    cx, cy = (r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2
                    dup = False
                    for (tr, tc, tb, tl) in tchars:
                        if tr.x0 - 1.5 <= cx <= tr.x1 + 1.5 and tr.y0 - 1.5 <= cy <= tr.y1 + 1.5:
                            dup = True
                            break
                    if not dup:
                        keep.append(item)
                chars = keep
        except Exception as exc:
            self._ocr_err = str(exc)
            chars = []
        self._ocr_layer_cache[idx] = chars or None
        self._ocr_lines_cache.pop(idx, None)
        return chars or []

    @staticmethod
    def _ocr_words_to_chars(lines, z):
        """把 OCR 的按行词列表转成与文字层同格式的字符表：[(Rect, 字, 1, 行号), ...]。
        OCR 给的坐标是图片像素，除以 z 换成页面 pt；英文单词按宽度均分成单字符，中文本来就是逐字的。
        相邻两词都是英文 / 数字字符且间距够大时补一个空格。"""
        out = []
        for li, words in enumerate(lines):
            words = [(t, b) for (t, b) in words if t]
            heights = sorted(h for (_, (_, _, _, h)) in words if h > 0)
            hmed = heights[len(heights) // 2] if heights else 20.0
            gap_th = hmed * 0.28
            prev = None                     # (x1, 末字符, 词文本)
            for text, (x, y, w, h) in words:
                if prev is not None:
                    gap = x - prev[0]
                    pc, fc = prev[1], text[0]
                    # 两个词之间留白够大才补空格，且只在英文 / 数字之间补：
                    # · 中文及中文标点旁不补（中文本来就逐字成词，标点自带留白）；
                    # · 两个相邻的单字母不补 —— Windows OCR 常把带字距的英文单词拆成一个个单独字母，
                    #   拼回去后整词才能被搜到、复制出来也正常。
                    ascii_alnum = lambda c: c.isascii() and c.isalnum()
                    letter_pair = (len(prev[2]) == 1 and len(text) == 1
                                   and ascii_alnum(pc) and ascii_alnum(fc))
                    if (gap > gap_th and not letter_pair and not pc.isspace()
                            and ascii_alnum(pc) and ascii_alnum(fc)
                            and pc not in _CN_PUNCT and fc not in _CN_PUNCT):
                        out.append((pymupdf.Rect(prev[0] / z, y / z, x / z, (y + h) / z),
                                    " ", 1, li))
                n = len(text)
                cw = w / float(n)
                for k, ch in enumerate(text):
                    x0 = x + k * cw
                    out.append((pymupdf.Rect(x0 / z, y / z, (x0 + cw) / z, (y + h) / z),
                                ch, 1, li))
                prev = (x + w, text[-1], text)
        return out

    def _on_motion(self, event):
        if not self._drag:
            return
        if abs(event.x - self._drag[3]) + abs(event.y - self._drag[4]) > 3:
            self._drag_moved = True
        if self._drag[0] == "doodle":
            idx = self._drag[1]
            p = self._clamp_point(idx, event)
            x0, y0 = self._page_origin(idx)
            cp = (x0 + p.x * self.zoom, y0 + p.y * self.zoom)
            if not self._doodle_canvas_points:
                self._doodle_canvas_points = [cp]
                self._doodle_points = [(p.x, p.y)]
            else:
                lx, ly = self._doodle_canvas_points[-1]
                if abs(cp[0] - lx) + abs(cp[1] - ly) >= 1.5:
                    self._doodle_canvas_points.append(cp)
                    self._doodle_points.append((p.x, p.y))
            self._redraw_doodle_preview()
            return
        if self._drag[0] == "sel":
            idx, p0 = self._drag[1], self._drag[2]
            _, p1 = self._canvas_to_page(event.x, event.y)
            if p1 is None or idx != self.sel_page:
                p1 = self._clamp_point(idx, event)
            rect = pymupdf.Rect(p0, p1).normalize()
            self.sel = rect
            self.sel_rects = [rect]
            self.redraw_selection()
        else:
            idx, ci = self._drag[1], self._drag[2]
            layer = self._drag[5] if len(self._drag) > 5 else "text"
            ci2 = self._char_index_at(idx, self._clamp_point(idx, event), layer)
            self._select_chars(idx, ci, ci2, layer)

    def _clamp_point(self, idx, event):
        _, _, w, h = self.page_geo(idx)
        x0, y0 = self._page_origin(idx)
        px = (event.x - x0) / self.zoom
        py = (event.y - y0) / self.zoom
        r = self.doc[idx].rect
        return pymupdf.Point(min(max(px, 0), r.width), min(max(py, 0), r.height))

    def _on_release(self, event):
        drag = self._drag
        self._drag = None
        if not drag:
            return
        if drag[0] == "doodle":
            p = self._clamp_point(drag[1], event)
            if not self._doodle_points or abs(p.x - self._doodle_points[-1][0]) + abs(p.y - self._doodle_points[-1][1]) > 0.5:
                self._doodle_points.append((p.x, p.y))
            self._commit_doodle(drag[1])
            return
        if drag[0] == "sel":
            if not self._drag_moved or not self.sel or self.sel.width < 3 or self.sel.height < 3:
                self.clear_selection(quiet=True)
                return
            text = self._clip_text(self.sel_page, self.sel)
            n = len([c for c in text if not c.isspace()])
            self.set_status(("已框选 %d 字 —— 右键可复制文字或图片" % n) if n else
                            "已框选 —— 右键可复制或另存为图片")
            self._show_action_menu(event.x_root, event.y_root)
        else:
            if not self._drag_moved or not self.sel_text:
                # 单击/没拖出内容：取消选择，不弹菜单
                self.clear_selection(quiet=True)
                self.set_status("已取消选择（按住拖动可选择文字）")
                return
            n, lines = self._sel_stats()
            suffix = "（OCR 识别）" if self.sel_layer == "ocr" else ""
            self.set_status("已选 %d 字 / %d 行%s —— 右键可复制或另存" % (n, lines, suffix))

    def _on_double(self, event):
        if not self.doc:
            # 未载入文件时双击阅读区 → 打开文件对话框
            self.open_dialog()
            return "break"
        if self.doodle_on:
            return
        idx, pt = self._canvas_to_page(event.x, event.y)
        if pt is None:
            return
        info = self._image_at(idx, pt)
        if info:
            self.copy_embedded(idx, info)
        elif self.mode == "text":
            self.set_status("可按住拖动选择文字后 Ctrl+C 复制")

    def _page_chars(self, idx):
        chars = self._chars_cache.get(idx)
        if chars is not None:
            return chars
        out = []
        try:
            d = self.doc[idx].get_text("rawdict")
            for bi, block in enumerate(d.get("blocks", [])):
                if block.get("type", 0) != 0:
                    continue
                for li, line in enumerate(block.get("lines", [])):
                    for span in line.get("spans", []):
                        for ch in span.get("chars", []):
                            c = ch.get("c", "")
                            if c.strip() == "" and c != " ":
                                continue
                            out.append((pymupdf.Rect(ch["bbox"]), c, bi, li))
        except Exception:
            out = []
        if not out:  # 退化到按词
            try:
                for w in sorted(self.doc[idx].get_text("words"),
                                key=lambda w: (w[5], w[6], w[7])):
                    out.append((pymupdf.Rect(w[:4]), w[4], w[5], w[6]))
            except Exception:
                pass
        self._chars_cache[idx] = out
        return out

    def _layer_chars(self, idx, layer="text"):
        return self._page_chars(idx) if layer != "ocr" else self._ocr_layer(idx)

    def _char_index_at(self, idx, point, layer="text"):
        chars = self._layer_chars(idx, layer)
        if not chars:
            return None
        best, bestd = 0, None
        for i, (r, c, b, l) in enumerate(chars):
            if r.contains(point):
                return i
            cx, cy = (r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2
            d = (cx - point.x) ** 2 + (cy - point.y) ** 2
            if bestd is None or d < bestd:
                best, bestd = i, d
        return best

    def _page_lines(self, idx, layer="text"):
        """整页按“视觉行”归并，并算好判断自然段所需的版面量（左/右边界、正常行距）。"""
        cache = self._lines_cache if layer != "ocr" else self._ocr_lines_cache
        info = cache.get(idx)
        if info is not None:
            return info
        chars = self._layer_chars(idx, layer)
        lines = []
        line_of = []
        for (r, c, bi, li) in chars:
            if lines and lines[-1]["key"] == (bi, li):
                ln = lines[-1]
                ln["rect"] |= r
                ln["text"] += c
            else:
                lines.append({"key": (bi, li), "rect": pymupdf.Rect(r), "text": c})
            line_of.append(len(lines) - 1)
        left = min((ln["rect"].x0 for ln in lines), default=0.0)
        right = max((ln["rect"].x1 for ln in lines), default=0.0)
        pitches = []
        for a, b in zip(lines, lines[1:]):
            d = b["rect"].y0 - a["rect"].y0
            h = max(a["rect"].height, 1.0)
            if 0 < d < h * 2.2:
                pitches.append(d)
        pitches.sort()
        pitch = pitches[len(pitches) // 2] if pitches else 0.0
        for ln in lines:
            t = ln["text"].strip()
            ln["first"] = t[:1]
            ln["last"] = t[-1:]
            w = ln["rect"].x1 - ln["rect"].x0
            ln["cw"] = max(w / max(len(t), 1), 1.0)
            cjk = sum(1 for ch in t if "\u3000" <= ch <= "\u9fff"
                      or "\uff00" <= ch <= "\uffef")
            ln["cjk"] = cjk / max(len(t), 1)
        info = {"lines": lines, "line_of": line_of, "left": left,
                "right": right, "pitch": pitch}
        cache[idx] = info
        return info

    @staticmethod
    def _is_para_break(A, B, info):
        """A、B 是上下相邻的两行，判断 B 是否另起一个自然段。"""
        # 1) 行距明显大于正常行距 → 段间距
        pitch = info["pitch"]
        if pitch > 0 and (B["rect"].y0 - A["rect"].y0) > pitch * 1.45:
            return True
        # 2) B 首行缩进（比页面左边界明显靠右，而 A 是从左边界起的普通行）
        cwA = A["cw"]
        if (B["rect"].x0 > info["left"] + 1.2 * cwA
                and A["rect"].x0 <= info["left"] + 0.6 * cwA):
            return True
        # 3) A 是段末短行：中文一行占满到右边界才算没写完；英文只在句末标点处断
        short_by = info["right"] - A["rect"].x1
        if A["cjk"] >= 0.35:
            return short_by > 2.2 * cwA
        return A["last"] in "。！？!?.:：;；…" and short_by > 1.5 * cwA

    def _select_chars(self, idx, i0, i1, layer="text"):
        if i0 is None or i1 is None:
            return
        chars = self._layer_chars(idx, layer)
        if not chars:
            return
        a, b = sorted((i0, i1))
        b = min(b, len(chars) - 1)
        info = self._page_lines(idx, layer)
        self.sel_layer = layer
        lines, line_of = info["lines"], info["line_of"]
        # 文本：段内连续（不按排版断行），只有换自然段才换行
        out = []
        prev_line = None
        for k in range(a, b + 1):
            r, c, bi, li = chars[k]
            ln = line_of[k]
            if prev_line is not None and ln != prev_line:
                A, B = lines[prev_line], lines[ln]
                if self._is_para_break(A, B, info):
                    out.append("\n")
                elif (A["last"] in "-\u00ad\u2010\u2011" and A["cjk"] < 0.35
                      and B["first"].isalpha() and not B["first"].isupper()):
                    # 英文行尾连字符：把单词接回去，不留连字符也不加空格
                    if out and out[-1] in "-\u00ad\u2010\u2011":
                        out.pop()
                elif _need_space(A["last"], B["first"]):
                    out.append(" ")
            out.append(c)
            prev_line = ln
        self.sel_text = "".join(out)
        # 高亮矩形：同一行合并
        rects = []
        cur = None
        cur_key = None
        for k in range(a, b + 1):
            r, c, bi, li = chars[k]
            key = (bi, li)
            if cur is None:
                cur, cur_key = pymupdf.Rect(r), key
            elif key == cur_key:
                cur |= r
            else:
                rects.append(cur)
                cur, cur_key = pymupdf.Rect(r), key
        if cur is not None:
            rects.append(cur)
        self.sel_rects = rects
        union = None
        for r in rects:
            union = r if union is None else (union | r)
        self.sel = union
        self.sel_page = idx
        self.redraw_selection()

    def _sel_stats(self):
        text = self.sel_text or ""
        chars = len([c for c in text if not c.isspace()])
        lines = len([1 for r in self.sel_rects]) or 0
        if self.mode == "text" and self.sel_page is not None:
            pass
        return chars, lines

    def redraw_selection(self):
        self.canvas.delete("sel")
        if not self.sel or self.sel_page is None:
            return
        x0, y0 = self._page_origin(self.sel_page)
        if self.mode == "text" and self.sel_rects:
            for r in self.sel_rects:
                self.canvas.create_rectangle(
                    x0 + r.x0 * self.zoom, y0 + r.y0 * self.zoom,
                    x0 + r.x1 * self.zoom, y0 + r.y1 * self.zoom,
                    outline="", fill="#ffcf4d", stipple="gray50", tags="sel")
        else:
            r = self.sel
            self.canvas.create_rectangle(
                x0 + r.x0 * self.zoom, y0 + r.y0 * self.zoom,
                x0 + r.x1 * self.zoom, y0 + r.y1 * self.zoom,
                outline=ACCENT, width=1, dash=(4, 3), fill="#2f6fdf", stipple="gray12",
                tags="sel")

    def clear_selection(self, quiet=False):
        self.sel = None
        self.sel_text = None
        self.sel_rects = []
        self.sel_page = None
        self.sel_layer = "text"
        self.canvas.delete("sel")
        if not quiet:
            self.set_status("已取消选择")

    # ------------------------------------------------------------ 右键菜单
    def _on_right(self, event):
        if not self.doc:
            return
        if self.sel and self.sel_page is not None:
            x0, y0 = self._page_origin(self.sel_page)
            inx = (x0 + self.sel.x0 * self.zoom - 3 <= event.x <=
                   x0 + self.sel.x1 * self.zoom + 3)
            iny = (y0 + self.sel.y0 * self.zoom - 3 <= event.y <=
                   y0 + self.sel.y1 * self.zoom + 3)
            if inx and iny:
                self._show_action_menu(event.x_root, event.y_root)
                return
        idx, pt = self._canvas_to_page(event.x, event.y)
        if pt is None:
            self.clear_selection()
            return
        info = self._image_at(idx, pt)
        items = []
        if info:
            items += [("复制此处原图", "", lambda: self.copy_embedded(idx, info)),
                      ("原图另存为 PNG…", "", lambda: self.save_embedded(idx, info)),
                      ("OCR 识别此图片文字并选中", "", lambda: self.ocr_select_image(idx)),
                      None]
        items += [("复制整页文字", "", lambda: self.copy_page_text(idx)),
                  ("整页另存为 PNG…", "", lambda: self.save_page_png(idx)),
                  None,
                  ("旋转本页 90°", "", lambda: self.rotate_page(idx, 90)),
                  ("在本页后插入 PDF…", "", lambda: self.insert_pdf(idx)),
                  ("删除本页", "", lambda: self.delete_pages([idx]))]
        self._native_menu(event.x_root, event.y_root, items)

    def _show_action_menu(self, x_root, y_root):
        if not self.sel or self.sel_page is None:
            return
        has_text = bool(self.sel_text) or bool(self._clip_text(self.sel_page, self.sel))
        items = []
        if self.mode == "text" and self.sel_text:
            n, lines = self._sel_stats()
            head = "已选 %d 字 / %d 行" % (n, lines)
            if self.sel_layer == "ocr":
                head += "（OCR 识别）"
            items += [(head, "", None), None]
        items += [("复制文字", "Ctrl+C", self.copy_text if has_text else None),
                  ("文字另存为 TXT…", "", self.save_text if has_text else None)]
        if has_text:
            items.append(("翻译选中文字", "Alt+F", self.translate_selection))
        items += [None,
                  ("复制选区图片", "Ctrl+Shift+C", self.copy_image),
                  ("选区图片另存为 PNG…", "", self.save_image)]
        info = self._image_at(self.sel_page,
                              pymupdf.Point((self.sel.x0 + self.sel.x1) / 2,
                                            (self.sel.y0 + self.sel.y1) / 2))
        if info:
            items += [None,
                      ("复制该处原始图片（原分辨率）", "",
                       lambda: self.copy_embedded(self.sel_page, info)),
                      ("原始图片另存为…", "", lambda: self.save_embedded(self.sel_page, info))]
        items += [None, ("取消选择", "", self.clear_selection)]
        self._native_menu(x_root, y_root, items)

    # ------------------------------------------------------------ OCR
    def ocr_select_image(self, idx):
        """右键菜单「OCR 识别此图片文字并选中」：把这一页图片里的文字识别出来并整段选上，方便复制 / 翻译。"""
        if not self.doc:
            return
        if self.mode != "text":
            self.mode = "text"
            self.clear_selection(quiet=True)
            self._sync_toggles()
        self.set_status("正在 OCR 识别图片文字，请稍候…")
        self.update_idletasks()
        chars = self._ocr_layer(idx)
        if not chars:
            self.set_status(("OCR 识别失败：%s" % self._ocr_err) if self._ocr_err
                            else "图片里没有识别到文字")
            return
        self.sel_page = idx
        self._select_chars(idx, 0, len(chars) - 1, layer="ocr")
        n, lines = self._sel_stats()
        self.set_status("OCR 已识别 %d 字 / %d 行 —— 右键可复制、另存或翻译" % (n, lines))

    # ------------------------------------------------------------ 查找（2.03）
    def open_find_dialog(self, event=None):
        """Ctrl+F / 工具栏「查找」：打开查找对话框；已打开则把焦点带回输入框。"""
        if not self.doc or not self.doc.page_count:
            self.set_status(L("请先打开文档，再使用查找", "Open a document before searching"))
            return "break"
        d = getattr(self, "_find_dialog", None)
        if d is not None:
            try:
                if d.winfo_exists():
                    d.present()
                    return "break"
            except Exception:
                pass
        initial = ""
        try:
            sel = (self._selection_text() or "").strip()
            if sel and "\n" not in sel and len(sel) <= 60:
                initial = sel
        except Exception:
            initial = ""
        self._find_dialog = FindDialog(self, initial=initial)
        return "break"

    @staticmethod
    def _norm_query(raw, case):
        """查找关键词归一化（默认忽略大小写）：
        · 英文 / 数字之间的空白（含换行）压成一个空格，其余空白去掉 —— 中文跨行时多出来的
          换行 / 空格不影响匹配，英文跨行仍按一个空格算；
        · 与 _hits_in_layer 里对页面文本做的处理完全一致，两边才能对得上。"""
        s = "" if raw is None else str(raw)
        if not case:
            s = s.lower()
        out = []
        pending = False
        for ch in s:
            if ch.isspace() or ch in ("\u00a0", "\u200b", "\ufeff"):
                pending = True
                continue
            if pending and out and _need_space(out[-1], ch):
                out.append(" ")
            pending = False
            out.append(ch)
        return "".join(out)

    def _hits_in_layer(self, idx, layer, q_norm, case):
        """在一页的某一层（text 文字层 / ocr 识别层）里找关键词，返回命中列表。
        逐字符建立「归一化文本 → 原字符下标」的映射：跨行、多余空格、大小写不同的写法都能对上，
        中文行与行之间、以及 OCR 在中文词中间多认出来的空格会自动忽略。查找只用 text 层。"""
        chars = self._layer_chars(idx, layer)
        if not chars or not q_norm:
            return []
        info = self._page_lines(idx, layer)
        line_of = info["line_of"]
        buf, src = [], []
        prev_line = None
        pending = False
        for k, item in enumerate(chars):
            c = item[1]
            ln = line_of[k] if k < len(line_of) else 0
            if prev_line is not None and ln != prev_line:
                pending = True              # 换行：先记一个“待定空白”，等看到下一行的首字再决定要不要真补空格
            prev_line = ln
            for ch in (c if case else c.lower()):
                if ch.isspace() or ch in ("\u00a0", "\u200b", "\ufeff"):
                    pending = True
                    continue
                if pending and buf and _need_space(buf[-1], ch):
                    buf.append(" ")
                    src.append(-1)
                pending = False
                buf.append(ch)
                src.append(k)
        text = "".join(buf)
        hits = []
        ql = len(q_norm)
        pos = 0
        while True:
            p = text.find(q_norm, pos)
            if p < 0:
                break
            a, b = p, p + ql - 1
            while a <= b and src[a] < 0:
                a += 1
            while b >= a and src[b] < 0:
                b -= 1
            if a <= b:
                c0, c1 = src[a], src[b]
                rects = []
                cur = None
                cur_key = None
                for kk in range(c0, c1 + 1):
                    r, cc, bi, li = chars[kk]
                    key = (bi, li)
                    if cur is None:
                        cur, cur_key = pymupdf.Rect(r), key
                    elif key == cur_key:
                        cur |= r
                    else:
                        rects.append(cur)
                        cur, cur_key = pymupdf.Rect(r), key
                if cur is not None:
                    rects.append(cur)
                union = pymupdf.Rect(rects[0])
                for r in rects[1:]:
                    union |= r
                hits.append({"page": idx, "layer": layer, "rects": rects, "union": union,
                             "c0": c0, "c1": c1})
            pos = p + 1
        return hits

    def find_text(self, raw, case=False):
        """全篇查找（只查文字层，不跑 OCR）：返回命中总数；自动跳到离当前位置最近的一处并高亮。"""
        q = self._norm_query(raw, case)
        self._find_hits = []
        self._find_idx = -1
        self._find_query = raw
        self._find_case = bool(case)
        try:
            self.canvas.delete("find")
        except Exception:
            pass
        if not self.doc or not self.doc.page_count or not q:
            if self._find_dialog is not None:
                try:
                    self._find_dialog.refresh_label()
                except Exception:
                    pass
            return 0
        npages = self.doc.page_count
        hits = []
        any_text = False
        for idx in range(npages):
            try:
                if not any_text and self._page_chars(idx):
                    any_text = True
                phits = self._hits_in_layer(idx, "text", q, case)
            except Exception:
                phits = []
            hits.extend(phits)
        self._find_hits = hits
        if not hits:
            if not any_text:
                self.set_status(L("未找到「%s」：文档没有文字层（可能是扫描件，或文字已转曲，无法查找）",
                                  "No matches for \"%s\": the document has no text layer (scanned or outlined text)")
                                % raw.strip())
            else:
                self.set_status(L("未找到「%s」", "No matches for \"%s\"") % raw.strip())
            if self._find_dialog is not None:
                try:
                    self._find_dialog.refresh_label()
                except Exception:
                    pass
            return 0
        self._find_idx = self._find_start_index()
        self._goto_find_hit(self._find_idx)
        return len(hits)

    def _find_start_index(self):
        """第一次跳转从哪一处开始：优先当前页里在视野中部及下方的第一处，没有就取后面页的第一处。"""
        hits = self._find_hits
        if not hits:
            return -1
        if not self.cross_page:
            for k, h in enumerate(hits):
                if h["page"] >= self.cur:
                    return k
            return 0
        ch = self._content_size()[1]
        view_mid = self.scroll_y + ch * 0.42
        for k, h in enumerate(hits):
            if h["page"] < self.cur:
                continue
            if h["page"] > self.cur:
                return k
            try:
                top = self.page_geo(h["page"])[1]
            except Exception:
                top = 0.0
            if top + h["union"].y0 * self.zoom >= view_mid:
                return k
        for k, h in enumerate(hits):
            if h["page"] > self.cur:
                return k
        return 0

    def find_step(self, step):
        if not self._find_hits:
            return
        self._find_idx = (self._find_idx + step) % len(self._find_hits)
        self._goto_find_hit(self._find_idx)

    def _goto_find_hit(self, k):
        if not self._find_hits or not self.doc:
            return
        k = max(0, min(k, len(self._find_hits) - 1))
        self._find_idx = k
        h = self._find_hits[k]
        idx = h["page"]
        if not (0 <= idx < self.doc.page_count):
            return
        r = h["union"]
        cw, ch = self._content_size()
        self.cur = idx
        try:
            _, top, w, hh = self.page_geo(idx)
            cy = (r.y0 + r.y1) / 2.0 * self.zoom
            if self.cross_page:
                self.scroll_y = top + cy - ch * 0.42
            else:
                self.oy = ch * 0.42 - cy
            self.scroll_x = (cw - w) / 2.0 + r.x0 * self.zoom - cw / 2.0
        except Exception:
            pass
        self._clamp_scroll()
        self.render_all()
        try:
            self._scroll_thumb_into_view()
        except Exception:
            pass
        self.set_status(L("第 %d / %d 处 · 第 %d 页", "Match %d of %d · page %d")
                        % (k + 1, len(self._find_hits), idx + 1))
        d = getattr(self, "_find_dialog", None)
        if d is not None:
            try:
                if d.winfo_exists():
                    d.refresh_label()
            except Exception:
                pass

    def clear_find(self, quiet=False, keep_query=False):
        """关掉查找高亮（关闭对话框 / 清空关键词时调用）。"""
        had = bool(self._find_hits) or self._find_idx >= 0
        self._find_hits = []
        self._find_idx = -1
        if not keep_query:
            self._find_query = ""
            self._find_case = False
        try:
            self.canvas.delete("find")
        except Exception:
            pass
        if not quiet and had:
            self.set_status(L("查找已清空", "Find cleared"))

    def _refresh_find(self):
        """文档变动之后：旧的命中坐标作废，清掉高亮；对话框开着就按原关键词重查。"""
        self._find_hits = []
        self._find_idx = -1
        try:
            self.canvas.delete("find")
        except Exception:
            pass
        d = getattr(self, "_find_dialog", None)
        if d is not None:
            try:
                if d.winfo_exists():
                    d.refresh_after_doc_change()
            except Exception:
                pass

    def redraw_find(self):
        """在画布上画查找高亮：当前处深橙色、本页其它命中浅黄色（滚动时随 render_all 自动重画）。"""
        try:
            self.canvas.delete("find")
        except Exception:
            pass
        if not self._find_hits or not self.doc or not self.layout:
            return
        cw, ch = self._content_size()
        vis_top = self.scroll_y
        vis_bot = self.scroll_y + ch
        for k, h in enumerate(self._find_hits):
            idx = h["page"]
            if idx >= len(self.layout):
                continue
            _, top, w, hh = self.layout[idx]
            if self.cross_page:
                if top + hh < vis_top - 20 or top > vis_bot + 20:
                    continue
            elif idx != self.cur:
                continue
            try:
                x0, y0 = self._page_origin(idx)
            except Exception:
                continue
            cur = (k == self._find_idx)
            fill = "#ff8c1a" if cur else "#ffd84d"
            stip = "gray25" if cur else "gray50"
            for r in h["rects"]:
                self.canvas.create_rectangle(x0 + r.x0 * self.zoom, y0 + r.y0 * self.zoom,
                                             x0 + r.x1 * self.zoom, y0 + r.y1 * self.zoom,
                                             outline="", fill=fill, stipple=stip, tags="find")

    # ------------------------------------------------------------ 翻译
    def _tr_config(self):
        if self._tr_cfg is None:
            self._tr_cfg = load_config()
        return self._tr_cfg

    def translate_selection(self, event=None):
        """翻译当前选中的文字：中译英 / 英译中自动判断，其他语言忽略。"""
        if not self.doc:
            return "break"
        text = (self._selection_text() or "").strip()
        if not text:
            self.set_status("请先用文字选择方式拖选要翻译的文字，再点「翻译」或按 Alt+F")
            return "break"
        direction = detect_translate_direction(text)
        if direction is None:
            self.set_status("已忽略：翻译仅支持中译英 / 英译中（选区不含中英文，或混有其他语言）")
            return "break"
        truncated = len(text) > TR_MAX_CHARS
        if truncated:
            text = text[:TR_MAX_CHARS]
        if self.trans_note is None or not self.trans_note.winfo_exists():
            self.trans_note = TranslateNote(self)
            saved = self._tr_config().get("engine")
            if saved in [k for k, _ in TR_ENGINES]:
                self.trans_note.engine = saved
        self.trans_note.note.configure(
            text=("选区较长，仅翻译了前 %d 字" % TR_MAX_CHARS) if truncated else "")
        self.trans_note.start(text, direction, reposition=True)
        return "break"

    # ------------------------------------------------------------ 复制 / 导出
    def _clip_text(self, idx, rect):
        if not self.doc or idx is None or rect is None:
            return ""
        try:
            return self.doc[idx].get_text("text", clip=rect, sort=True).strip()
        except Exception:
            return ""

    def _selection_text(self):
        if self.sel_text is not None:
            return self.sel_text.strip()
        return self._clip_text(self.sel_page, self.sel)

    def copy_text(self):
        text = self._selection_text()
        if not text:
            if self.sel:
                self.set_status("选区内没有可提取的文字（可能是扫描图片）")
            return
        self.clipboard_clear()
        self.clipboard_append(text)
        self.update_idletasks()
        n = len([c for c in text if not c.isspace()])
        self.set_status("已复制文字 %d 字到剪贴板" % n)

    def save_text(self):
        text = self._selection_text()
        if not text:
            self.set_status("选区内没有可提取的文字")
            return
        target = filedialog.asksaveasfilename(
            title="文字另存为", defaultextension=".txt",
            initialfile=self._auto_name("txt"), filetypes=[("文本文件", "*.txt")])
        if not target:
            return
        with open(target, "w", encoding="utf-8") as f:
            f.write(text)
        self.set_status("文字已保存：%s" % target)

    def _selection_pix(self, dpi=RAW_DPI):
        page = self.doc[self.sel_page]
        z = dpi / 72.0
        return page.get_pixmap(matrix=pymupdf.Matrix(z, z), clip=self.sel, alpha=False)

    def copy_image(self):
        if not self.sel or self.sel_page is None:
            return
        try:
            copy_pix_to_clipboard(self._selection_pix(200))
            self.set_status("选区图片已复制到剪贴板（可直接粘贴到 Word / 微信）")
        except Exception as exc:
            messagebox.showerror(APP_TITLE, "复制图片失败：\n%s" % exc, parent=self)

    def save_image(self):
        if not self.sel or self.sel_page is None:
            return
        target = filedialog.asksaveasfilename(
            title="选取图片另存为", defaultextension=".png",
            initialfile=self._auto_name("png"), filetypes=[("PNG 图片", "*.png")])
        if not target:
            return
        self._selection_pix(RAW_DPI).save(target)
        self.set_status("图片已保存（300 dpi）：%s" % target)

    def save_page_png(self, idx=None):
        if not self.doc:
            return
        idx = self.cur if idx is None else idx
        target = filedialog.asksaveasfilename(
            title="整页另存为图片", defaultextension=".png",
            initialfile=self._auto_name("png", suffix="page%d" % (idx + 1)),
            filetypes=[("PNG 图片", "*.png")])
        if not target:
            return
        z = RAW_DPI / 72.0
        self.doc[idx].get_pixmap(matrix=pymupdf.Matrix(z, z), alpha=False).save(target)
        self.set_status("整页图片已保存：%s" % target)

    def _auto_name(self, ext, suffix=""):
        base = self._base_name()
        tag = suffix if suffix else "p%d" % (self.cur + 1)
        return "%s_%s.%s" % (base, tag, ext)

    def copy_page_text(self, idx=None):
        if not self.doc:
            return
        idx = self.cur if idx is None else idx
        text = self.doc[idx].get_text("text", sort=True).strip()
        used_ocr = False
        if not text:
            # 这一页没有文字层（扫描件 / 图片）：用 OCR 认出来的文字代替
            chars = self._ocr_layer(idx)
            if chars:
                info = self._page_lines(idx, "ocr")
                lines = info["lines"]
                parts = []
                for i, ln in enumerate(lines):
                    t = ln["text"].strip()
                    if not t:
                        continue
                    if parts and lines[i - 1]["text"].strip():
                        if self._is_para_break(lines[i - 1], ln, info):
                            parts.append("\n")
                        elif _need_space(lines[i - 1]["last"], ln["first"]):
                            parts.append(" ")
                    parts.append(t)
                text = "".join(parts).strip()
                used_ocr = bool(text)
        if not text:
            self.set_status("本页没有可提取的文字（可能是扫描件，OCR 也没认出文字）" if not self._ocr_err
                            else "本页没有文字层，OCR 识别失败：%s" % self._ocr_err)
            return
        self.clipboard_clear()
        self.clipboard_append(text)
        self.update_idletasks()
        self.set_status("已复制整页文字 %d 字%s" % (
            len([c for c in text if not c.isspace()]), "（OCR 识别）" if used_ocr else ""))

    # ------------------------------------------------------------ 嵌入图片
    def _image_at(self, idx, point):
        if not self.doc:
            return None
        try:
            infos = self.doc[idx].get_image_info(xrefs=True)
        except Exception:
            return None
        best = None
        for info in infos:
            r = pymupdf.Rect(info["bbox"])
            if r.contains(point):
                if best is None or abs(r) < abs(best[0]):
                    best = (r, info)
        return best[1] if best else None

    def _render_region(self, idx, bbox, dpi=200):
        page = self.doc[idx]
        z = dpi / 72.0
        return page.get_pixmap(matrix=pymupdf.Matrix(z, z),
                               clip=pymupdf.Rect(bbox), alpha=False)

    def _embedded_pix(self, idx, info):
        """尽量取出原始嵌入图：处理 alpha / CMYK / 索引色等，失败则按区域高分辨率渲染。"""
        xref = info.get("xref", 0)
        if xref:
            try:
                pix = pymupdf.Pixmap(self.doc, xref)
                if pix.alpha or pix.n not in (1, 3):
                    try:
                        pix = pymupdf.Pixmap(pymupdf.csRGB, pix, 0)
                    except Exception:
                        pix = pymupdf.Pixmap(pymupdf.csRGB, pix)
                return pix
            except Exception:
                pass
        return self._render_region(idx, info["bbox"], 300)

    def copy_embedded(self, idx, info):
        attempts = (("原分辨率", lambda: self._embedded_pix(idx, info)),
                    ("高清渲染", lambda: self._render_region(idx, info["bbox"], 300)),
                    ("按屏幕渲染", lambda: self._render_region(idx, info["bbox"], 150)))
        last = None
        for label, maker in attempts:
            try:
                copy_pix_to_clipboard(maker())
                self.set_status("已复制该图片到剪贴板（%s）" % label)
                return
            except Exception as exc:
                last = exc
        messagebox.showerror(APP_TITLE, "复制图片失败：\n%s" % last, parent=self)

    def save_embedded(self, idx, info):
        target = filedialog.asksaveasfilename(
            title="原图另存为", defaultextension=".png",
            initialfile=self._auto_name("png", suffix="img%d" % (idx + 1)),
            filetypes=[("PNG 图片", "*.png")])
        if not target:
            return
        for maker in (lambda: self._embedded_pix(idx, info),
                      lambda: self._render_region(idx, info["bbox"], 300)):
            try:
                maker().save(target)
                self.set_status("原图已保存：%s" % target)
                return
            except Exception as exc:
                last = exc
        messagebox.showerror(APP_TITLE, "保存失败：\n%s" % last, parent=self)

    # ------------------------------------------------------------ 撤销
    def _snapshot(self):
        try:
            data = self.doc.tobytes(garbage=0, deflate=True)
        except Exception:
            return False
        self.undo_stack.append(data)
        self._undo_meta.append(None)
        if len(self.undo_stack) > UNDO_LIMIT:
            self.undo_stack.pop(0)
            if self._undo_meta:
                self._undo_meta.pop(0)
        self._update_toolbar_state()
        return True

    def _undo_doodle_annot(self, idx, xref):
        """原地删掉某一笔涂鸦批注（不重载文档，画面不会闪）。找不到就返回 False 走整档回滚。"""
        try:
            if not (0 <= idx < self.doc.page_count):
                return False
            page = self.doc[idx]
            for annot in page.annots() or []:
                if annot.xref == xref:
                    page.delete_annot(annot)
                    self._retire_page_cache()
                    self.render_all()
                    self.rebuild_thumbs()
                    return True
        except Exception:
            return False
        return False

    def undo(self):
        if not self.doc:
            return
        if not self.undo_stack:
            self.set_status(L("没有可撤销的操作", "Nothing to undo"))
            return
        meta = self._undo_meta.pop() if self._undo_meta else None
        data = self.undo_stack.pop()
        # 涂鸦撤销：直接从页面上删掉最后一笔 Ink 批注即可，不必把整份文档回滚重开
        if meta and meta[0] == "doodle" and getattr(self.doc, "is_pdf", False):
            if self._undo_doodle_annot(meta[1], meta[2]):
                self.dirty = True
                self._update_toolbar_state()
                self.set_status(L("已撤销一笔涂鸦（还可撤销 %d 步）",
                                  "Doodle stroke undone (%d step(s) left)") % len(self.undo_stack))
                return
        page = self.cur
        try:
            doc = pymupdf.open(stream=data, filetype="pdf")
        except Exception as exc:
            messagebox.showerror(APP_TITLE, L("撤销失败：\n%s", "Undo failed:\n%s") % exc, parent=self)
            return
        self.doc.close()
        self.doc = doc
        self.dirty = True
        hint = min(page, doc.page_count - 1)
        self.selection = {hint}
        self.anchor = hint
        self._after_doc_change(hint)
        self.set_status(L("已撤销（还可撤销 %d 步）", "Undone (%d step(s) left)") % len(self.undo_stack))

    # ------------------------------------------------------------ 页面预览
    def rebuild_thumbs(self):
        """重建左侧页面预览栏：先把全部页的白框 / 页码摆好（几乎瞬间完成），
        可见范围里的缩略图马上渲染，其余在后台每批几张补齐；
        缩略图改用 PPM 直接喂给 Tk（不再 PNG 编码 + base64），每张更快、更省内存。"""
        self._thumb_gen = getattr(self, "_thumb_gen", 0) + 1
        gen = self._thumb_gen
        if self._thumb_job is not None:
            try:
                self.after_cancel(self._thumb_job)
            except Exception:
                pass
            self._thumb_job = None
        self.thumb_canvas.delete("all")
        self._thumb_photos.clear()
        self._thumb_items.clear()
        self._thumb_rects = {}
        self._thumb_pending = {}
        self._thumb_photo_by_idx = {}
        # 按预览区实际可用宽度排版：缩略图水平居中，充分利用整个预览区，右侧不再留大块空白
        try:
            cv_w = int(self.thumb_canvas.winfo_width())
        except Exception:
            cv_w = 1
        if cv_w > 20:
            tw_total = max(self.PREVIEW_MIN_W, cv_w)
        else:
            tw_total = max(self.PREVIEW_MIN_W, int(self.thumb_w) + 18)
        if not self.doc:
            self.thumb_canvas.configure(scrollregion=(0, 0, tw_total, 10))
            return
        pal = theme_palette()
        y = 10
        tw = max(20, tw_total - 24)
        x0 = (tw_total - tw) // 2
        for i in range(self.doc.page_count):
            r = self.doc[i].rect
            # 高度与 PyMuPDF 的 ceil 取整对齐，zoom 略微收一点点保证位图正好是 tw × th；
            # 白底与细边框都只画到位图外沿，不再在缩略图右侧留出 1px 白条
            th = max(1, int(math.ceil(tw * r.height / r.width - 1e-6)))
            z = (tw - 1e-4) / r.width
            self._thumb_rects[i] = (x0, y, tw, th)
            self.thumb_canvas.create_rectangle(x0, y, x0 + tw - 1, y + th - 1,
                                               outline="", fill="#ffffff", tags=("frame", i))
            self.thumb_canvas.create_rectangle(x0 - 1, y - 1, x0 + tw, y + th,
                                               outline=pal.get("line", "#c3c7cd"), fill="",
                                               tags=("frameline", i))
            self.thumb_canvas.create_text(tw_total // 2, y + th + 9, text=str(i + 1),
                                          fill=pal.get("hint_text", "#5c626b"), font=FONT_S, tags=("num", i))
            self._thumb_items.append((y, y + th + 18, i))
            self._thumb_pending[i] = (x0, y, tw, th, z)
            y += th + 24
        self.thumb_canvas.configure(scrollregion=(0, 0, tw_total, y + 10))
        self._update_toolbar_state()
        self._highlight_thumbs()
        self._render_thumb_visible(gen)
        if self._thumb_pending:
            self._thumb_job = self.after(20, lambda: self._render_thumb_batch(gen))
        else:
            self._highlight_thumbs()

    def _render_one_thumb(self, i):
        """渲染第 i 页的缩略图（若还在待渲染队列里）。失败就留白框，不影响其它页。"""
        info = self._thumb_pending.pop(i, None)
        if info is None or not self.doc or not (0 <= i < self.doc.page_count):
            return False
        x0, y, tw, th, z = info
        try:
            page = self.doc[i]
            pix = page.get_pixmap(matrix=pymupdf.Matrix(z, z), alpha=False)
            w, h = pix.width, pix.height
            photo = tk.PhotoImage(data=b"P6\n%d %d\n255\n" % (w, h) + pix.samples)
            del pix
        except Exception:
            return False
        self._thumb_photos.append(photo)
        self._thumb_photo_by_idx[i] = photo
        self.thumb_canvas.create_image(x0, y, anchor="nw", image=photo, tags=("thumb", i))
        return True

    def _render_thumb_visible(self, gen):
        """先把当前可见（上下各多留一点）的缩略图渲染出来，滚动预览栏时也调用。"""
        if gen != self._thumb_gen or not self._thumb_pending:
            return
        try:
            top = self.thumb_canvas.canvasy(0) - 120
            bot = self.thumb_canvas.canvasy(max(self.thumb_canvas.winfo_height(), 200)) + 120
        except Exception:
            top, bot = -1e9, 1e9
        todo = []
        for i in list(self._thumb_pending):
            if i < len(self._thumb_items):
                y0, y1, _ = self._thumb_items[i]
                if y1 >= top and y0 <= bot:
                    todo.append(i)
            else:
                todo.append(i)
        for i in todo:
            if gen != self._thumb_gen:
                return
            self._render_one_thumb(i)
        if todo:
            self._highlight_thumbs()

    def _render_thumb_batch(self, gen):
        """后台分批补齐剩余缩略图：每批 THUMB_BATCH 张，批与批之间让出事件循环，界面不卡。"""
        self._thumb_job = None
        if gen != self._thumb_gen:
            return
        if not self._thumb_pending or not self.doc:
            return
        done = 0
        for i in list(self._thumb_pending):
            if gen != self._thumb_gen:
                return
            if self._render_one_thumb(i):
                done += 1
            if done >= THUMB_BATCH:
                break
        self._highlight_thumbs()
        if self._thumb_pending and gen == self._thumb_gen:
            self._thumb_job = self.after(15, lambda: self._render_thumb_batch(gen))

    def _thumb_index_at(self, y):
        for y0, y1, idx in self._thumb_items:
            if y0 - 3 <= y <= y1:
                return idx
        return None

    def _thumb_press(self, event):
        self.thumb_canvas.focus_set()
        self._clear_ext_dropmark()
        self.thumb_canvas.delete("dropmark")
        idx = self._thumb_index_at(self.thumb_canvas.canvasy(event.y))
        if idx is None:
            return
        ctrl = bool(event.state & 0x0004)
        shift = bool(event.state & 0x0001)
        if ctrl:
            if idx in self.selection and len(self.selection) > 1:
                self.selection.discard(idx)
            else:
                self.selection.add(idx)
            self.anchor = idx
        elif shift:
            a, b = sorted((self.anchor, idx))
            self.selection = set(range(a, b + 1))
        else:
            if idx not in self.selection or len(self.selection) == 1:
                self.selection = {idx}
            self.anchor = idx
        self._thumb_drag = {"from": idx, "y": event.y, "moved": False}
        self.show_page(min(self.selection))
        self._highlight_thumbs()

    def show_page(self, idx):
        if not self.doc:
            return
        idx = min(max(idx, 0), self.doc.page_count - 1)
        changed = idx != self.cur
        self.cur = idx
        if changed and not self.cross_page:
            # 禁止跨页（翻页模式）：换到另一页同样回到「适应整页」
            self._fit_page_for(idx)
            self.layout_pages()
            self.oy = 0.0
            self.scroll_x = 0.0
        self.clear_selection(quiet=True)
        self.align_to_page(self.cur, "top")
        self.render_all()
        self._scroll_thumb_into_view()

    def _thumb_motion(self, event):
        if not self._thumb_drag:
            return
        if abs(event.y - self._thumb_drag["y"]) < 6:
            return
        self._thumb_drag["moved"] = True
        y = self.thumb_canvas.canvasy(event.y)
        target = self._thumb_index_at(y)
        self.thumb_canvas.delete("dropmark")
        if target is None:
            self.thumb_canvas.delete("extdropmark")
            self._ext_dropmark_y = None
            return
        y0, y1, _ = self._thumb_items[target]
        boundary = target if y < (y0 + y1) / 2 else target + 1
        self._draw_thumb_drop_line("dropmark", boundary)

    def _thumb_release(self, event):
        drag = self._thumb_drag
        self._thumb_drag = None
        self.thumb_canvas.delete("dropmark")
        self.thumb_canvas.delete("extdropmark")
        self._ext_dropmark_y = None
        if not drag or not drag["moved"] or not self.doc:
            return
        y = self.thumb_canvas.canvasy(event.y)
        target = self._thumb_index_at(y)
        if target is None:
            return
        y0, y1, _ = self._thumb_items[target]
        boundary = target if y < (y0 + y1) / 2 else target + 1
        self._move_block(boundary)

    def _thumb_wheel(self, event):
        step = -1 if event.delta > 0 else 1
        self.thumb_canvas.yview_scroll(step * 3, "units")
        self._render_thumb_visible(self._thumb_gen)

    def _highlight_thumbs(self):
        self.thumb_canvas.delete("thumbsel")
        if not self.doc or not self._thumb_items:
            return
        rects = getattr(self, "_thumb_rects", {})
        for idx in sorted(self.selection):
            if idx >= len(self._thumb_items):
                continue
            rect = rects.get(idx)
            if not rect:
                continue
            x0, y, tw, th = rect
            current = idx == self.cur
            # 蓝框按缩略图实际矩形向外扩 3px，完整包住页面
            self.thumb_canvas.create_rectangle(
                x0 - 3, y - 3, x0 + tw + 3, y + th + 3,
                outline=ACCENT if current else "#7ea3ea", width=2, tags="thumbsel")

    def _scroll_thumb_into_view(self):
        if not self.doc or not self._thumb_items:
            return
        y0, y1, _ = self._thumb_items[min(self.cur, len(self._thumb_items) - 1)]
        box = self.thumb_canvas.bbox("all")
        total = max(box[3] if box else 1, 1)
        view_top = self.thumb_canvas.canvasy(0)
        view_h = self.thumb_canvas.winfo_height()
        if y0 < view_top + 4:
            self.thumb_canvas.yview_moveto(max(0.0, (y0 - 10) / total))
        elif y1 > view_top + view_h - 4:
            self.thumb_canvas.yview_moveto(max(0.0, (y1 - view_h + 10) / total))

    def _thumb_menu(self, event):
        if not self.doc:
            return
        idx = self._thumb_index_at(self.thumb_canvas.canvasy(event.y))
        if idx is None:
            return
        if idx not in self.selection:
            self.selection = {idx}
            self.anchor = idx
            self.show_page(idx)
            self._highlight_thumbs()
        n = len(self.selection)
        first, last = min(self.selection), max(self.selection)
        items = [("第 %d 页" % (idx + 1) if n == 1 else "已选 %d 页" % n, "", None), None,
                 ("上移", "", (lambda: self.move_selection(-1)) if first > 0 else None),
                 ("下移", "", (lambda: self.move_selection(1)) if last < self.doc.page_count - 1 else None),
                 ("移动到页前…", "", self.open_move_dialog),
                 None,
                 ("向左旋转 90°", "", lambda: self.rotate_selection(-90)),
                 ("向右旋转 90°", "", lambda: self.rotate_selection(90)),
                 ("复制选中页", "", self.duplicate_selection),
                 ("删除选中页", "", self.delete_selection),
                 None,
                 ("在此页后插入 PDF 文件…", "", lambda: self.insert_pdf(last)),
                 ("在资源管理器中定位文件", "", self.reveal_file)]
        self._native_menu(event.x_root, event.y_root, items)

    # ------------------------------------------------------------ 页面编辑
    def _touch(self):
        self.dirty = True
        self._update_toolbar_state()

    def _move_block(self, boundary):
        n = self.doc.page_count
        sel = sorted(self.selection)
        if not sel:
            return
        rest = [i for i in range(n) if i not in self.selection]
        slot = len([i for i in rest if i < boundary])
        order = rest[:slot] + sel + rest[slot:]
        if order == list(range(n)):
            return
        self._snapshot()
        try:
            self.doc.select(order)
        except Exception as exc:
            self.undo_stack.pop()
            messagebox.showerror(APP_TITLE, "调整顺序失败：\n%s" % exc, parent=self)
            return
        self._touch()
        self.selection = set(range(slot, slot + len(sel)))
        self.anchor = slot
        self._after_doc_change(slot)
        self.set_status("%d 页已移动到第 %d 位（Ctrl+Z 可撤销）" % (len(sel), slot + 1))

    def move_selection(self, step):
        if not self.doc or not self.selection:
            return
        sel = sorted(self.selection)
        first, last = sel[0], sel[-1]
        if step < 0 and first == 0:
            return
        if step > 0 and last >= self.doc.page_count - 1:
            return
        self._move_block(first - 1 if step < 0 else last + 2)

    def open_move_dialog(self):
        """弹出「移动到页前」输入框（页面预览按钮 / 缩略图右键菜单都会调用）。"""
        if not self.doc or not self.selection:
            return
        try:
            if self._move_dialog is not None and self._move_dialog.winfo_exists():
                self._move_dialog.lift()
                self._move_dialog.focus_set()
                return
        except Exception:
            pass
        self._move_dialog = MovePageDialog(self)

    def move_selection_before(self, target_idx):
        """把选中的页面整块移动到第 target_idx 页（0 起）前面。"""
        if not self.doc or not self.selection:
            return
        n = self.doc.page_count
        if not (0 <= target_idx < n):
            return
        sel = sorted(self.selection)
        if target_idx in self.selection:
            self.set_status("目标页在选中的页面之内，位置未变化")
            return
        rest = [i for i in range(n) if i not in self.selection]
        slot = len([i for i in rest if i < target_idx])
        order = rest[:slot] + sel + rest[slot:]
        if order == list(range(n)):
            self.set_status("页面已在目标位置，无需移动")
            return
        self._move_block(target_idx)
        self.set_status("已将 %d 页移动到第 %d 页前（Ctrl+Z 可撤销）" % (len(sel), target_idx + 1))

    def rotate_page(self, idx, delta=90):
        if not self.doc or not (0 <= idx < self.doc.page_count):
            return
        self._snapshot()
        page = self.doc[idx]
        page.set_rotation((page.rotation + delta) % 360)
        self._touch()
        self.selection = {idx}
        self.anchor = idx
        self._after_doc_change(idx)
        self.set_status("第 %d 页旋转至 %d°（Ctrl+Z 可撤销）" % (idx + 1, page.rotation))

    def rotate_selection(self, delta=90):
        if not self.doc or not self.selection:
            return
        self._snapshot()
        for idx in sorted(self.selection):
            if 0 <= idx < self.doc.page_count:
                page = self.doc[idx]
                page.set_rotation((page.rotation + delta) % 360)
        self._touch()
        self._after_doc_change(self.cur)
        self.set_status("已旋转 %d 页（%s 90°，Ctrl+Z 可撤销）" %
                        (len(self.selection), "向左" if delta < 0 else "向右"))

    def duplicate_selection(self):
        if not self.doc or not self.selection:
            return
        self._snapshot()
        sel = sorted(self.selection)
        insert_at = sel[-1] + 1
        for k, idx in enumerate(sel):
            self.doc.fullcopy_page(idx, insert_at + k)
        self._touch()
        self.selection = set(range(insert_at, insert_at + len(sel)))
        self.anchor = insert_at
        self._after_doc_change(insert_at)
        self.set_status("已复制 %d 页（Ctrl+Z 可撤销）" % len(sel))

    def delete_selection(self):
        if self.doc and self.selection:
            self.delete_pages(sorted(self.selection))

    def delete_pages(self, indexes):
        if not self.doc:
            return
        indexes = sorted({i for i in indexes if 0 <= i < self.doc.page_count})
        if not indexes:
            return
        if self.doc.page_count - len(indexes) < 1:
            messagebox.showwarning(APP_TITLE, "至少要保留一页。", parent=self)
            return
        label = ("第 %d 页" % (indexes[0] + 1) if len(indexes) == 1 else
                 "第 %s 页" % "、".join(str(i + 1) for i in indexes[:8]) +
                 ("…" if len(indexes) > 8 else "") + "（共 %d 页）" % len(indexes))
        if not messagebox.askyesno(
                APP_TITLE, "确定删除%s？\n（原文件在保存前不受影响，Ctrl+Z 可撤销）" % label,
                parent=self):
            return
        self._snapshot()
        for i in reversed(indexes):
            self.doc.delete_page(i)
        self._touch()
        new_cur = min(indexes[0], self.doc.page_count - 1)
        self.selection = {new_cur}
        self.anchor = new_cur
        self._after_doc_change(new_cur)
        self.set_status("已删除 %d 页（Ctrl+Z 可撤销）" % len(indexes))

    def insert_pdf(self, after_idx):
        path = filedialog.askopenfilename(
            parent=self, initialdir=_desktop_dir(),
            title="选择要插入的 PDF", filetypes=[("PDF 文件", "*.pdf")])
        if not path:
            return
        try:
            src = pymupdf.open(path)
            if src.needs_pass:
                pwd = self._ask_password(path)
                if not pwd or not src.authenticate(pwd):
                    src.close()
                    messagebox.showwarning(APP_TITLE, "无法解密该文件。", parent=self)
                    return
            n = src.page_count
            self._snapshot()
            self.doc.insert_pdf(src, start_at=after_idx + 1)
            src.close()
        except Exception as exc:
            messagebox.showerror(APP_TITLE, "插入失败：\n%s" % exc, parent=self)
            return
        self._touch()
        self.selection = {after_idx + 1}
        self.anchor = after_idx + 1
        self._after_doc_change(after_idx + 1)
        self.set_status("已插入 %d 页（Ctrl+Z 可撤销）" % n)

    def reveal_file(self):
        target = self.path or self._source_path
        if target and os.path.exists(target):
            subprocess.Popen('explorer /select,"%s"' % os.path.normpath(target))

    # ------------------------------------------------------------ 关闭
    def on_close(self):
        if self.doc and self.dirty:
            ans = messagebox.askyesnocancel(
                APP_TITLE, "页面组织有未保存的修改，是否保存？", parent=self)
            if ans is None:
                return
            if ans:
                self.save()
                if self.dirty:
                    return
        try:
            if self._find_dialog is not None and self._find_dialog.winfo_exists():
                self._find_dialog.close()
        except Exception:
            pass
        self._cancel_render_job()
        if self._thumb_job is not None:
            try:
                self.after_cancel(self._thumb_job)
            except Exception:
                pass
            self._thumb_job = None
        self.destroy()


def _need_space(prev, cur):
    """英文单词跨行时才补空格；中文直接相连。"""
    if not prev or not cur:
        return False
    if prev.isspace() or cur.isspace():
        return False
    latin = lambda ch: ("a" <= ch.lower() <= "z") or ch.isdigit()
    return latin(prev) and latin(cur)


def main():
    install_crash_hooks()
    try:
        format_icon_dir()
    except Exception:
        pass
    try:
        ctypes.windll.shcore.SetProcessDpiAwareness(1)
    except Exception:
        pass
    try:
        app = PDFReader()

        def _tk_err(exc, val, tb):
            txt = "".join(traceback.format_exception(exc, val, tb))
            log_crash("Tk callback", txt)
            try:
                messagebox.showerror(APP_TITLE, "操作出错：\n%s: %s\n\n详细信息已写入：\n%s" % (exc.__name__, val, CRASH_LOG), parent=app)
            except Exception:
                pass
        app.report_callback_exception = _tk_err
        app.protocol("WM_DELETE_WINDOW", app.on_close)
        app.mainloop()
    except Exception:
        log_crash("Fatal in main")
        try:
            messagebox.showerror(APP_TITLE, "程序启动失败：\n%s\n\n详细信息已写入：\n%s"
                                 % (traceback.format_exc().strip().splitlines()[-1], CRASH_LOG))
        except Exception:
            pass
        raise


if __name__ == "__main__":
    main()
