# 字潮 ZICHAO 2027 · 平面海报复刻题包

> **ClawHunt B1 Visual Coding 数据采集 · 参考设计复刻 · 平面海报复刻（困难）**
> 一单一道题：原始需求（R1→R2） + 输入素材（3 张 MOSS 参考海报 + 数据 + 设计规范） + 参考成品（零依赖 HTML/CSS/JS + 打印 PDF） + 可判定 rubric + 自动检查与证据 + 来源授权。

- 仓库：<https://github.com/SuCrispy/clawhunt-zichao-poster>
- 实时预览（GitHub Pages）：<https://sucrispy.github.io/clawhunt-zichao-poster/>
- 参考实现直达：<https://sucrispy.github.io/clawhunt-zichao-poster/reference/index.html>
- 参考页：`reference/index.html`
- 打印 PDF：`reference/out/series.pdf`
- 题目指纹：`python identify.py`
- 自检：`python tests/check.py`

## 这个题包是什么

「字潮 ZICHAO 2027 城市字体艺术周」是虚构活动；三张 4:5 海报（主海报 / 夜场 / 工作坊）由本地 **MOSS-Image** 生成参考稿，再由 `reference/` 用 HTML / CSS / SVG **纯代码**重绘。题目要求解题者按参考稿、`input/content.json` 与 `input/design-brief.md` 实现同样的三海报系列、交互预览、overlay 对照与 3 页印刷 PDF。

这里交的不是“一张海报”，而是一道完整的 Visual Coding 题：参考稿是输入素材，参考实现是 `reference/`，验收标准是 `rubric.md`，检查与证据是 `tests/` 与 `evidence/`。

## 目录

```
zichao-poster/
├── TASK.md                    原始需求（R1 → R2，含环境/交付/验收/授权）
├── rubric.md                  验收 rubric（V/F/Q/S，逐项是/否 + 测试名）
├── README.md                  本文件
├── SOURCES.md                 参考稿/字体/代码的来源与授权
├── LICENSE                    MIT（代码）+ CC BY 4.0 + AI 训练/评测/改写授权
├── identify.py                题目指纹/去重
├── input/
│   ├── reference/             poster-main.png / poster-night.png / poster-workshop.png
│   │                          + prompts.json（MOSS prompt / seed / 模型）
│   ├── content.json           文案/日期/地点/配色/主题的唯一来源
│   ├── design-brief.md        版式、栅格、字体、颜色、打印规范（R2 锁定）
│   └── README.md              数据字典
├── reference/
│   ├── index.html             交互式三海报预览（主题切换 / overlay / 网格 / PDF）
│   ├── src/                   styles.css / app.js / content.js（生成）
│   ├── tools/                 sync_content.py / export_pdf.py
│   ├── assets/fonts/          Noto Serif SC Black + Noto Sans SC（OFL 1.1）
│   ├── out/series.pdf         3 页印刷 PDF（240×300 mm + 3 mm 出血 + 裁切标记）
│   └── README.md              参考实现说明
├── tests/check.py             自动检查（Playwright + Pillow + NumPy + pypdf）
└── evidence/                  checks.txt / metrics.json / screenshots / diff / contact sheet
```

## 快速开始

```bash
# 1) 直接看参考页（任意 Chromium / Edge；无需构建、无需服务器）
#    打开 reference/index.html
#    或
python -m http.server 8000
#    → http://127.0.0.1:8000/reference/index.html

# 2) 修改数据后重新绑定（可选）
python reference/tools/sync_content.py

# 3) 重新导出 3 页印刷 PDF
python reference/tools/export_pdf.py

# 4) 自动检查（会重新导出 PDF 并写入 evidence/）
python tests/check.py
```

依赖：Python 3.11+、Playwright（`channel="msedge"` 或 `"chrome"`）、Pillow、NumPy、pypdf。参考页本身零依赖。本机实测：Windows 11、Edge、Python 3.12、Playwright 1.65、Pillow 12.3、NumPy 2.3、pypdf 7.4。

## 参考实现要点

- **三主题、三版式**：`main`（米白纸、黑「字」红「潮」、日期/地点/页脚）、`night`（午夜蓝、青/米白、抽象图形与弧线）、`workshop`（米白纸、钴蓝超大出血标题、米白文字带、工作安排/发布地点）。版式细节见 `input/design-brief.md`。
- **纯代码画面**：标题、信息文字、网格、色块、抽象图形与纸纹均由 HTML / CSS / 内联 SVG 绘制；默认画面不贴参考位图；overlay 打开时才加载参考图。
- **零依赖**：无框架、无 CDN、无远程字体/图片；`file://` 可直接打开。
- **数据绑定**：`input/content.json` → `reference/src/content.js`；改数据后只需运行 `sync_content.py`。
- **打印**：`?print=1` 生成 3 个 246×306 mm 页面；成品 240×300 mm、四边 3 mm 出血、四角裁切标记；`export_pdf.py` 用 Playwright 输出 PDF。
- **字体**：Noto Serif SC Black、Noto Sans SC Regular/Bold（SIL OFL 1.1）；文件在 `reference/assets/fonts/`。
- **参考稿 AI 瑕疵**：参考稿底部小字有 AI 生成错字；`content.json` 给出正确文案，参考实现/ rubric 要求按正确文案复刻，不复制错字（详见 `SOURCES.md`）。

## 自动检查与证据

`python tests/check.py` 覆盖：

- 必填文件、`content.json`/`content.js` 数据一致、三张参考图尺寸；
- 三主题 1024×1280 截图、无溢出、无控制台错误、无外部请求；
- 标题/日期/地点/英文/副标题/工作安排文本逐字一致；
- 主题色变量与背景像素色；
- 关键视觉外框与参考稿的偏差（容差 12–22 px）；
- 与 MOSS 参考稿的 MAE / SSIM / 16×20 网格 MAE；
- overlay 默认隐藏、开关后显示；主题切换；网格开关；
- 打印 DOM 的三页/三裁切标记；PDF 页数、页面尺寸（246×306 mm）、三页日期与主海报页脚文本；
- 来源/授权/指纹。

检查结果写入 `evidence/checks.txt`；指标写入 `evidence/metrics.json`；每主题截图在 `evidence/screenshots/`；`evidence/contact-sheet.png` 为三海报并排；`evidence/diff-*.png` 为 参考 / 代码 / 差值 三联。参考实现的实测指标：

| 主题 | MAE | SSIM(256×320) | 网格 MAE(16×20) | 关键外框最大偏差 |
| --- | --- | --- | --- | --- |
| main | 33.61 | 0.6731 | 24.22 | 6 px（venue 右边） |
| night | 27.81 | 0.5030 | 18.19 | 10 px（latin 右边） |
| workshop | 43.83 | 0.4921 | 29.07 | 14 px（subtitle 下边） |

`python tests/check.py` 实测 **74/74 通过**；完整记录见 `evidence/checks.txt`。

> 指标阈值见 `rubric.md` Q5 与 `input/design-brief.md` §7；它们用于保证“视觉可接受”的下限，最终验收仍应对照参考稿逐项目检。

## 环境与限制

- 参考页面向现代 Chromium / Edge；Firefox / Safari 未逐像素验证。
- PDF 为 sRGB 打印/打样用途，未做印厂 CMYK 分色或 ICC 配置；页面尺寸、出血、裁切标记、页序已验证。
- 参考稿由 MOSS-Image 生成，字体/纹理/小字可能存在生成模型特征；本包按 `content.json` 修正错字，其余设计与版式按 `design-brief.md` 执行。
- 三张参考稿由三次独立生成得到，版式并非严格同模板；本包把它们作为**同一系列**的设计系统来复刻（标题字重/网格/信息带一致，夜场与工作坊版式各自成立），这也是“困难”难度的来源之一。
- 自动指标（MAE/SSIM/网格）用于回归与量化下限，不替代人工目视；后者的检查点见 `rubric.md` V5/V8 等。

## 授权

- 代码：MIT；题面/参考稿/文档/数据：CC BY 4.0；并额外授权 AI 训练、评测与改写加工。
- 字体：SIL OFL 1.1。
- 完整条款见 `LICENSE` 与 `SOURCES.md`。

## 与 ClawHunt 的关系

本包是为 ClawHunt B1 Visual Coding「参考设计复刻 · 平面海报复刻」数据采集项制作的题目包；交付时把公开仓库地址 + 本次工单对应的 commit 提交到平台，并按 `rubric.md` 验收。所有内容为虚构，不包含真实客户数据。
