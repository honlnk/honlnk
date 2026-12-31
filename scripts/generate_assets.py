#!/usr/bin/env python3
"""
Generate dark & light SVG assets and README.md for honlnk/honlnk GitHub profile.
Usage:
  python3 scripts/generate_assets.py
"""

from __future__ import annotations
from pathlib import Path
import xml.etree.ElementTree as ET
from xml.sax.saxutils import escape

ROOT_DIR = Path(__file__).resolve().parent.parent
ASSETS_DIR = ROOT_DIR / "assets"

MONO_FONT = (
    "ui-monospace, 'SFMono-Regular', 'SF Mono', Menlo, Monaco, Consolas, "
    "'PingFang SC', 'Hiragino Sans GB', 'Microsoft YaHei', monospace"
)
SANS_FONT = (
    "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'PingFang SC', "
    "'Hiragino Sans GB', 'Microsoft YaHei', sans-serif"
)

THEMES = {
    "dark": {
        "win_bg_top": "#11161d",
        "win_bg_bot": "#0b0f14",
        "win_border": "#30363d",
        "win_header": "#161b22",
        "win_divider": "#262c36",
        "grid_dot": "#ffffff",
        "grid_opacity": "0.035",
        "text_primary": "#e6edf3",
        "text_secondary": "#9198a1",
        "text_muted": "#6e7681",
        "badge_bg": "#12261e",
        "badge_border": "#234934",
        "badge_text": "#3fb950",
        "dot_green": "#3fb950",
        "prompt_arrow": "#3fb950",
        "prompt_dir": "#58a6ff",
        "cmd_text": "#f0f6fc",
        "cmd_flag": "#79c0ff",
        "quote_bar": "#58a6ff",
        "code_box_bg": "#141a23",
        "code_box_border": "#242c38",
        "toml_section": "#8b949e",
        "toml_key": "#79c0ff",
        "toml_str": "#a5d6ff",
        "toml_punct": "#8b949e",
        "highlight": "#ffa657",
        "cursor": "#58a6ff",
        "card_bg_top": "#131922",
        "card_bg_bot": "#0e131a",
        "card_border": "#2a313c",
        "card_pill_bg": "#19212c",
        "card_pill_border": "#2d3746",
        "card_pill_text": "#9ca6b2",
    },
    "light": {
        "win_bg_top": "#ffffff",
        "win_bg_bot": "#f7f9fc",
        "win_border": "#d0d7de",
        "win_header": "#f0f3f6",
        "win_divider": "#d8dee4",
        "grid_dot": "#0f172a",
        "grid_opacity": "0.035",
        "text_primary": "#1f2328",
        "text_secondary": "#59636e",
        "text_muted": "#818b98",
        "badge_bg": "#dafbe1",
        "badge_border": "#aceebb",
        "badge_text": "#1a7f37",
        "dot_green": "#1a7f37",
        "prompt_arrow": "#1a7f37",
        "prompt_dir": "#0969da",
        "cmd_text": "#1f2328",
        "cmd_flag": "#0550ae",
        "quote_bar": "#0969da",
        "code_box_bg": "#f2f5f9",
        "code_box_border": "#dfe5ec",
        "toml_section": "#6e7781",
        "toml_key": "#0550ae",
        "toml_str": "#0a3069",
        "toml_punct": "#6e7781",
        "highlight": "#bc4c00",
        "cursor": "#0969da",
        "card_bg_top": "#ffffff",
        "card_bg_bot": "#f8fafc",
        "card_border": "#d0d7de",
        "card_pill_bg": "#f1f5f9",
        "card_pill_border": "#dce3ec",
        "card_pill_text": "#475569",
    },
}

PROJECTS = [
    {
        "slug": "gpt-image",
        "name": "GPT Image Studio",
        "pill": "image.honlnk.com ↗",
        "url": "https://image.honlnk.com",
        "line1": "本地优先的 AI 图片创作工作台，支持多轮生图、",
        "line2": "参数对比与提示词资产管理，打开浏览器即用。",
        "lang": "TypeScript · Local-First",
        "lang_color": "#3178c6",
        "accent": "#8b5cf6",
        "meta": "★ 27",
        "icon": "image",
    },
    {
        "slug": "novai",
        "name": "NovAI",
        "pill": "novai.honlnk.com ↗",
        "url": "https://novai.honlnk.com",
        "line1": "专为长篇小说创作打造的 AI 写作工作空间，",
        "line2": "围绕本地文件与 RAG 驱动的上下文管理构建。",
        "lang": "TypeScript · RAG Engine",
        "lang_color": "#3178c6",
        "accent": "#f59e0b",
        "meta": "★ 9",
        "icon": "book",
    },
    {
        "slug": "linkseek",
        "name": "linkseek",
        "pill": "linkseek.honlnk.com ↗",
        "url": "https://linkseek.honlnk.com",
        "line1": "自托管远程 MCP 联网搜索与网页抓取服务，",
        "line2": "集成 SearXNG 与管理后台（配套视觉服务 picsense）。",
        "lang": "TypeScript · MCP Server",
        "lang_color": "#3178c6",
        "accent": "#06b6d4",
        "meta": "★ 3",
        "icon": "globe",
    },
    {
        "slug": "heying",
        "name": "HeYing · 鹤影",
        "pill": "GitHub Repo ↗",
        "url": "https://github.com/honlnk/HeYing",
        "line1": "仅菜单栏常驻的 macOS 小鹤双拼实时练习副屏助手，",
        "line2": "提供三栏实时回显与小鹤键位虚拟键盘。",
        "lang": "Swift · macOS MenuBar",
        "lang_color": "#F05138",
        "accent": "#f97316",
        "meta": "macOS 13+",
        "icon": "keyboard",
    },
    {
        "slug": "mdopener",
        "name": "MDOpener",
        "pill": "mdopener.honlnk.com ↗",
        "url": "https://mdopener.honlnk.com",
        "line1": "开箱即用的移动端原生 Markdown 阅读查看器",
        "line2": "（另有百万字对话记录气泡回放器 ChatOpener）。",
        "lang": "Swift / Kotlin · Mobile",
        "lang_color": "#10b981",
        "accent": "#10b981",
        "meta": "★ 2",
        "icon": "markdown",
    },
    {
        "slug": "dsh-input",
        "name": "dsh-input-assist",
        "pill": "dsh-input-assist ↗",
        "url": "https://dsh-input-assist.honlnk.com",
        "line1": "DeepSeek Harness Web UI 输入增强助手：",
        "line2": "行内 AI 实时补全（FIM）与中文友好的错别字检查。",
        "lang": "TypeScript · FIM Assist",
        "lang_color": "#3178c6",
        "accent": "#3b82f6",
        "meta": "Web Plugin",
        "icon": "spark",
    },
]

CONTACTS = [
    {
        "slug": "home",
        "label": "个人主页",
        "value": "honlnk.com",
        "url": "https://honlnk.com",
        "accent": "#3b82f6",
        "icon": "compass",
    },
    {
        "slug": "blog",
        "label": "个人博客",
        "value": "blog.honlnk.com",
        "url": "https://blog.honlnk.com",
        "accent": "#10b981",
        "icon": "article",
    },
    {
        "slug": "mail",
        "label": "联系邮箱",
        "value": "hi@honlnk.com",
        "url": "mailto:hi@honlnk.com",
        "accent": "#8b5cf6",
        "icon": "mail",
    },
]


def icon_svg(name: str, color: str) -> str:
    stroke = f'fill="none" stroke="{color}" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"'
    if name == "image":
        return (
            f'<g {stroke} transform="translate(27,27)">'
            '<rect x="1" y="1" width="16" height="16" rx="3"/>'
            '<circle cx="6" cy="6" r="1.5"/>'
            '<path d="M17 12l-3.8-3.8a1.5 1.5 0 0 0-2.1 0L3 16.3"/>'
            "</g>"
        )
    if name == "book":
        return (
            f'<g {stroke} transform="translate(27,27)">'
            '<path d="M2 3.5A2.5 2.5 0 0 1 4.5 1H16v16H4.5A2.5 2.5 0 0 1 2 14.5v-11z"/>'
            '<path d="M2 14.5A2.5 2.5 0 0 1 4.5 12H16"/>'
            '<path d="M6 5h6M6 8h4"/>'
            "</g>"
        )
    if name == "globe":
        return (
            f'<g {stroke} transform="translate(27,27)">'
            '<circle cx="9" cy="9" r="7.5"/>'
            '<path d="M1.8 9h14.4"/>'
            '<path d="M9 1.5c2.2 2.1 3.4 4.7 3.4 7.5S11.2 14.4 9 16.5c-2.2-2.1-3.4-4.7-3.4-7.5S6.8 3.6 9 1.5z"/>'
            "</g>"
        )
    if name == "keyboard":
        return (
            f'<g {stroke} transform="translate(27,27)">'
            '<rect x="1" y="3" width="16" height="12" rx="2.5"/>'
            '<path d="M4.5 7h1M8.5 7h1M12.5 7h1M5.5 11h7"/>'
            "</g>"
        )
    if name == "markdown":
        return (
            f'<g {stroke} transform="translate(27,27)">'
            '<rect x="1" y="3" width="16" height="12" rx="2.5"/>'
            '<path d="M4 11.5v-5l2.5 2.8L9 6.5v5M13 6.5v5m0 0l-1.8-1.8M13 11.5l1.8-1.8"/>'
            "</g>"
        )
    if name == "spark":
        return (
            f'<g {stroke} transform="translate(27,27)">'
            '<path d="M9 1.5l1.9 5.1 5.1 1.9-5.1 1.9L9 15.5l-1.9-5.1-5.1-1.9 5.1-1.9L9 1.5z"/>'
            "</g>"
        )
    if name == "compass":
        return (
            f'<g {stroke} transform="translate(23,19)">'
            '<circle cx="9" cy="9" r="7.5"/>'
            '<polygon points="12.2,5.8 10.3,10.3 5.8,12.2 7.7,7.7"/>'
            "</g>"
        )
    if name == "article":
        return (
            f'<g {stroke} transform="translate(23,19)">'
            '<rect x="2" y="1.5" width="14" height="15" rx="2.5"/>'
            '<path d="M5.5 6h7M5.5 9.5h7M5.5 13h4.5"/>'
            "</g>"
        )
    if name == "mail":
        return (
            f'<g {stroke} transform="translate(23,19)">'
            '<rect x="1.5" y="3" width="15" height="12" rx="2.5"/>'
            '<path d="M2.5 4.5L9 9.8l6.5-5.3"/>'
            "</g>"
        )
    return ""


def build_terminal_svg(mode: str) -> str:
    t = THEMES[mode]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 404" width="880" height="404" role="img" aria-label="鸿影 (honlnk) 终端主页介绍">
  <defs>
    <linearGradient id="winBg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{t['win_bg_top']}"/>
      <stop offset="100%" stop-color="{t['win_bg_bot']}"/>
    </linearGradient>
    <linearGradient id="barGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{t['quote_bar']}"/>
      <stop offset="100%" stop-color="#3fb950"/>
    </linearGradient>
    <pattern id="dots" width="20" height="20" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="1" fill="{t['grid_dot']}" fill-opacity="{t['grid_opacity']}"/>
    </pattern>
    <clipPath id="winClip">
      <rect x="2" y="2" width="876" height="400" rx="14"/>
    </clipPath>
  </defs>

  <style>
    .mono {{ font-family: {MONO_FONT}; }}
    .sans {{ font-family: {SANS_FONT}; }}
    @keyframes fadeUp {{
      0% {{ opacity: 0; transform: translateY(5px); }}
      100% {{ opacity: 1; transform: translateY(0); }}
    }}
    @keyframes blink {{
      0%, 48% {{ opacity: 1; }}
      50%, 100% {{ opacity: 0; }}
    }}
    @keyframes pulse {{
      0%, 100% {{ opacity: 0.35; transform: scale(1); }}
      50% {{ opacity: 0.85; transform: scale(1.45); }}
    }}
    .s1 {{ animation: fadeUp 0.35s ease-out 0.10s backwards; }}
    .s2 {{ animation: fadeUp 0.40s ease-out 0.42s backwards; }}
    .s3 {{ animation: fadeUp 0.35s ease-out 0.95s backwards; }}
    .s4 {{ animation: fadeUp 0.40s ease-out 1.28s backwards; }}
    .s5 {{ animation: fadeUp 0.35s ease-out 1.85s backwards; }}
    .cursor {{ animation: blink 1.05s steps(1) infinite; }}
    .pulse-ring {{ transform-box: fill-box; transform-origin: center; animation: pulse 2.4s ease-in-out infinite; }}
    @media (prefers-reduced-motion: reduce) {{
      .s1, .s2, .s3, .s4, .s5, .cursor, .pulse-ring {{ animation: none; }}
    }}
  </style>

  <!-- Window Surface -->
  <g clip-path="url(#winClip)">
    <rect x="2" y="2" width="876" height="400" fill="url(#winBg)"/>
    <rect x="2" y="44" width="876" height="358" fill="url(#dots)"/>
    <rect x="2" y="2" width="876" height="42" fill="{t['win_header']}"/>
    <line x1="2" y1="44" x2="878" y2="44" stroke="{t['win_divider']}" stroke-width="1"/>
  </g>
  <rect x="2" y="2" width="876" height="400" rx="14" fill="none" stroke="{t['win_border']}" stroke-width="1.2"/>

  <!-- Traffic Lights -->
  <circle cx="26" cy="23" r="6" fill="#ff5f56"/>
  <circle cx="46" cy="23" r="6" fill="#ffbd2e"/>
  <circle cx="66" cy="23" r="6" fill="#27c93f"/>

  <!-- Window Title -->
  <text x="440" y="27.5" text-anchor="middle" class="mono" font-size="12.5" fill="{t['text_secondary']}">honlnk@macbook-pro — zsh · ~/profile</text>

  <!-- Status Pill -->
  <rect x="708" y="11" width="152" height="24" rx="12" fill="{t['badge_bg']}" stroke="{t['badge_border']}" stroke-width="1"/>
  <circle class="pulse-ring" cx="724" cy="23" r="5.5" fill="{t['dot_green']}"/>
  <circle cx="724" cy="23" r="3.2" fill="{t['dot_green']}"/>
  <text x="736" y="27" class="sans" font-size="12" font-weight="600" fill="{t['badge_text']}">独立开发 · 持续构建</text>

  <!-- Step 1: whoami -->
  <g class="s1">
    <text x="26" y="78" class="mono" font-size="13.5">
      <tspan fill="{t['prompt_arrow']}" font-weight="700">➜</tspan><tspan fill="{t['prompt_dir']}" font-weight="600">&#160;&#160;~&#160;</tspan><tspan fill="{t['cmd_text']}" font-weight="600">whoami</tspan><tspan fill="{t['cmd_flag']}">&#160;--profile</tspan>
    </text>
  </g>

  <!-- Step 2: Bio Block -->
  <g class="s2">
    <rect x="28" y="92" width="3.2" height="78" rx="1.6" fill="url(#barGrad)"/>
    <text x="46" y="110" class="sans" font-size="16" fill="{t['text_primary']}">
      <tspan font-weight="700">鸿影 (honlnk)</tspan>
      <tspan fill="{t['text_muted']}">  ·  </tspan>
      <tspan font-size="14" fill="{t['text_secondary']}" font-weight="500">独立开发者 / AI 应用全栈</tspan>
    </text>
    <text x="46" y="136" class="mono" font-size="12.5" font-style="italic" fill="{t['text_muted']}">"This loser is lazy and leaves nothing behind."</text>
    <text x="46" y="162" class="sans" font-size="13.5" fill="{t['text_secondary']}">
      <tspan>热衷于把 AI 能力打磨成</tspan>
      <tspan fill="{t['highlight']}" font-weight="600">能真正用起来的产品</tspan>
      <tspan>——从图像创作、长篇写作工作空间，到自托管 MCP 工具链与原生小工具。</tspan>
    </text>
  </g>

  <!-- Step 3: stack.toml command -->
  <g class="s3">
    <text x="26" y="202" class="mono" font-size="13.5">
      <tspan fill="{t['prompt_arrow']}" font-weight="700">➜</tspan><tspan fill="{t['prompt_dir']}" font-weight="600">&#160;&#160;~&#160;</tspan><tspan fill="{t['cmd_text']}" font-weight="600">cat</tspan><tspan fill="{t['cmd_flag']}">&#160;~/.stack.toml</tspan>
    </text>
  </g>

  <!-- Step 4: TOML Code Box -->
  <g class="s4">
    <rect x="26" y="214" width="828" height="110" rx="9" fill="{t['code_box_bg']}" stroke="{t['code_box_border']}" stroke-width="1"/>
    <text x="42" y="237" class="mono" font-size="12.5" fill="{t['toml_section']}">[tech_stack]</text>
    <text x="42" y="262" class="mono" font-size="13">
      <tspan fill="{t['toml_key']}">frontend</tspan><tspan fill="{t['toml_punct']}">&#160;&#160;= [</tspan><tspan fill="{t['toml_str']}">"TypeScript"</tspan><tspan fill="{t['toml_punct']}">, </tspan><tspan fill="{t['toml_str']}">"Vue 3"</tspan><tspan fill="{t['toml_punct']}">, </tspan><tspan fill="{t['toml_str']}">"Astro"</tspan><tspan fill="{t['toml_punct']}">, </tspan><tspan fill="{t['toml_str']}">"Swift"</tspan><tspan fill="{t['toml_punct']}">, </tspan><tspan fill="{t['toml_str']}">"Kotlin"</tspan><tspan fill="{t['toml_punct']}">]</tspan>
    </text>
    <text x="42" y="286" class="mono" font-size="13">
      <tspan fill="{t['toml_key']}">backend&#160;</tspan><tspan fill="{t['toml_punct']}">&#160;&#160;= [</tspan><tspan fill="{t['toml_str']}">"Java (Spring Boot)"</tspan><tspan fill="{t['toml_punct']}">, </tspan><tspan fill="{t['toml_str']}">"Go"</tspan><tspan fill="{t['toml_punct']}">, </tspan><tspan fill="{t['toml_str']}">"Python"</tspan><tspan fill="{t['toml_punct']}">]</tspan>
    </text>
    <text x="42" y="310" class="mono" font-size="13">
      <tspan fill="{t['toml_key']}">ai_infra</tspan><tspan fill="{t['toml_punct']}">&#160;&#160;= [</tspan><tspan fill="{t['toml_str']}">"MCP 工具生态"</tspan><tspan fill="{t['toml_punct']}">, </tspan><tspan fill="{t['toml_str']}">"RAG 检索增强"</tspan><tspan fill="{t['toml_punct']}">, </tspan><tspan fill="{t['toml_str']}">"智能体编排"</tspan><tspan fill="{t['toml_punct']}">, </tspan><tspan fill="{t['toml_str']}">"Docker 自托管"</tspan><tspan fill="{t['toml_punct']}">]</tspan>
    </text>
  </g>

  <!-- Step 5: featured-projects & blinking cursor -->
  <g class="s5">
    <text x="26" y="354" class="mono" font-size="13.5">
      <tspan fill="{t['prompt_arrow']}" font-weight="700">➜</tspan><tspan fill="{t['prompt_dir']}" font-weight="600">&#160;&#160;~&#160;</tspan><tspan fill="{t['cmd_text']}" font-weight="600">ls</tspan><tspan fill="{t['cmd_flag']}">&#160;./featured-projects/</tspan><tspan fill="{t['text_muted']}" font-size="12.5">&#160;&#160;&#160;# 点击下方作品卡片直达在线站点或仓库</tspan>
    </text>
    <text x="26" y="382" class="mono" font-size="13.5">
      <tspan fill="{t['prompt_arrow']}" font-weight="700">➜</tspan><tspan fill="{t['prompt_dir']}" font-weight="600">&#160;&#160;~&#160;</tspan>
    </text>
    <rect class="cursor" x="67" y="368" width="8.5" height="16.5" rx="1.5" fill="{t['cursor']}"/>
  </g>
</svg>
"""


def build_project_card_svg(proj: dict, mode: str) -> str:
    t = THEMES[mode]
    accent = proj["accent"]
    icon_bg_opacity = "0.14" if mode == "dark" else "0.10"
    pill_text = escape(proj["pill"])
    pill_w = max(112, int(len(proj["pill"]) * 7.2 + 22))
    pill_x = 412 - pill_w

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 432 148" width="432" height="148" role="img" aria-label="{escape(proj['name'])}">
  <defs>
    <linearGradient id="cardBg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{t['card_bg_top']}"/>
      <stop offset="100%" stop-color="{t['card_bg_bot']}"/>
    </linearGradient>
    <linearGradient id="topGlow" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{accent}"/>
      <stop offset="100%" stop-color="{accent}" stop-opacity="0"/>
    </linearGradient>
  </defs>

  <style>
    .mono {{ font-family: {MONO_FONT}; }}
    .sans {{ font-family: {SANS_FONT}; }}
  </style>

  <rect x="1.5" y="1.5" width="429" height="145" rx="12" fill="url(#cardBg)" stroke="{t['card_border']}" stroke-width="1.2"/>
  <rect x="22" y="1.5" width="110" height="2.2" rx="1.1" fill="url(#topGlow)"/>

  <rect x="20" y="20" width="32" height="32" rx="8" fill="{accent}" fill-opacity="{icon_bg_opacity}"/>
  {icon_svg(proj['icon'], accent)}

  <text x="62" y="42" class="sans" font-size="16" font-weight="700" fill="{t['text_primary']}">{escape(proj['name'])}</text>

  <rect x="{pill_x}" y="24" width="{pill_w}" height="24" rx="12" fill="{t['card_pill_bg']}" stroke="{t['card_pill_border']}" stroke-width="1"/>
  <text x="{pill_x + pill_w / 2:.1f}" y="40" text-anchor="middle" class="mono" font-size="11.5" fill="{t['card_pill_text']}">{pill_text}</text>

  <text x="20" y="76" class="sans" font-size="13" fill="{t['text_secondary']}">{escape(proj['line1'])}</text>
  <text x="20" y="97" class="sans" font-size="13" fill="{t['text_secondary']}">{escape(proj['line2'])}</text>

  <line x1="20" y1="112" x2="412" y2="112" stroke="{t['card_border']}" stroke-width="0.8" stroke-opacity="0.65"/>
  <circle cx="25.5" cy="127.5" r="4.5" fill="{proj['lang_color']}"/>
  <text x="36" y="132" class="mono" font-size="12" fill="{t['text_muted']}">{escape(proj['lang'])}</text>
  <text x="412" y="132" text-anchor="end" class="mono" font-size="12" fill="{t['text_secondary']}">{escape(proj['meta'])}</text>
</svg>
"""


def build_contact_svg(item: dict, mode: str) -> str:
    t = THEMES[mode]
    accent = item["accent"]
    icon_bg_opacity = "0.14" if mode == "dark" else "0.10"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 284 56" width="284" height="56" role="img" aria-label="{escape(item['label'])}: {escape(item['value'])}">
  <defs>
    <linearGradient id="cBg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{t['card_bg_top']}"/>
      <stop offset="100%" stop-color="{t['card_bg_bot']}"/>
    </linearGradient>
  </defs>
  <style>
    .mono {{ font-family: {MONO_FONT}; }}
    .sans {{ font-family: {SANS_FONT}; }}
  </style>
  <rect x="1.5" y="1.5" width="281" height="53" rx="11" fill="url(#cBg)" stroke="{t['card_border']}" stroke-width="1.2"/>
  <rect x="16" y="12" width="32" height="32" rx="8" fill="{accent}" fill-opacity="{icon_bg_opacity}"/>
  {icon_svg(item['icon'], accent)}
  <text x="58" y="24" class="sans" font-size="11.5" fill="{t['text_muted']}">{escape(item['label'])}</text>
  <text x="58" y="42" class="mono" font-size="13" font-weight="600" fill="{t['text_primary']}">{escape(item['value'])}</text>
  <text x="266" y="33" text-anchor="end" class="mono" font-size="13" fill="{t['text_muted']}">↗</text>
</svg>
"""


def build_readme() -> str:
    rows = []
    for i in range(0, len(PROJECTS), 2):
        pair = PROJECTS[i : i + 2]
        lines = ['<p align="center">']
        for p in pair:
            lines.append(
                f'  <a href="{p["url"]}">'
                f"<picture>"
                f'<source media="(prefers-color-scheme: dark)" srcset="./assets/card-{p["slug"]}-dark.svg" />'
                f'<source media="(prefers-color-scheme: light)" srcset="./assets/card-{p["slug"]}-light.svg" />'
                f'<img alt="{p["name"]}" src="./assets/card-{p["slug"]}-light.svg" width="49%" />'
                f"</picture></a>"
            )
        lines.append("</p>")
        rows.append("\n".join(lines))

    contact_lines = ['<p align="center">']
    for c in CONTACTS:
        contact_lines.append(
            f'  <a href="{c["url"]}">'
            f"<picture>"
            f'<source media="(prefers-color-scheme: dark)" srcset="./assets/contact-{c["slug"]}-dark.svg" />'
            f'<source media="(prefers-color-scheme: light)" srcset="./assets/contact-{c["slug"]}-light.svg" />'
            f'<img alt="{c["label"]}" src="./assets/contact-{c["slug"]}-light.svg" width="32%" />'
            f"</picture></a>"
        )
    contact_lines.append("</p>")

    return f"""<!-- Generated by scripts/generate_assets.py -->
<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/terminal-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/terminal-light.svg" />
    <img alt="鸿影 (honlnk)" src="./assets/terminal-light.svg" width="100%" />
  </picture>
</div>

{chr(10).join(rows)}

{chr(10).join(contact_lines)}

<!-- snake -->
<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/honlnk/honlnk/output/github-snake-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/honlnk/honlnk/output/github-snake.svg" />
    <img alt="github-snake" src="https://raw.githubusercontent.com/honlnk/honlnk/output/github-snake.svg" width="100%" />
  </picture>
</div>
"""


def write_and_validate(path: Path, svg_text: str) -> None:
    ET.fromstring(svg_text.encode("utf-8"))
    path.write_text(svg_text, encoding="utf-8")


def main() -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    for mode in ("dark", "light"):
        write_and_validate(ASSETS_DIR / f"terminal-{mode}.svg", build_terminal_svg(mode))
        for p in PROJECTS:
            write_and_validate(
                ASSETS_DIR / f"card-{p['slug']}-{mode}.svg",
                build_project_card_svg(p, mode),
            )
        for c in CONTACTS:
            write_and_validate(
                ASSETS_DIR / f"contact-{c['slug']}-{mode}.svg",
                build_contact_svg(c, mode),
            )

    (ROOT_DIR / "README.md").write_text(build_readme(), encoding="utf-8")
    print(f"Generated {len(list(ASSETS_DIR.glob('*.svg')))} valid SVGs and README.md in {ROOT_DIR}")


if __name__ == "__main__":
    main()
