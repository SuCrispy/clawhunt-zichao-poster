# 来源、授权与合规 · 字潮 ZICHAO 2027 四海报专家题包

## 1. 参考海报的来源

四张参考海报（`input/reference/poster-main.png`、`poster-night.png`、`poster-workshop.png`、`poster-forum.png`）由本机 **MOSS-Image** 生成，生成时间为 2026-12-27（Asia/Shanghai），全部为虚构设计稿，不包含真实人物、真实品牌、真实活动或生产数据。

| 项目 | 值 |
| --- | --- |
| 生成环境 | ComfyUI 0.42.5（Windows，RTX 4070 Ti SUPER 16 GB） |
| 扩散模型 | `moss_image_sft_int8_convrot.safetensors` |
| 文本编码器 | `qwen3.5_9b_heretic_bf16.safetensors` |
| VAE | `flux2-vae_small.safetensors` |
| 画布 | 1024 × 1280 |
| 采样 | 25 步，cfg 2.5，`er_sde` / simple，denoise 1.0 |
| 四张 seed | main 20261227；night 20261228；workshop 20261229；forum 20261230 |
| 完整 prompt | `input/reference/prompts.json` |

参考稿是**设计参考**，不是成品画面：参考实现 `reference/` 用 HTML / CSS / SVG 重新绘制文字、网格、色块与图形；默认画面不贴参考位图，只有在 overlay 对照模式才显示参考图。

**AI 生成瑕疵的处理**：前三张参考稿底部有少量 AI 生成错字（主海报右页脚、工作坊「Bolo印厂面·B册」等）；论坛参考稿无页脚，日期/地点正确。`input/content.json` 给出正确文案；`input/design-brief.md`、`TASK.md` 与 `rubric.md` 明确要求按 `content.json` 复刻，不复制错字。该修正属于任务的一部分，不改变参考稿作为设计依据的地位。

## 2. 字体

| 字体 | 文件 | 来源 | 许可证 |
| --- | --- | --- | --- |
| Noto Serif SC Black | `reference/assets/fonts/NotoSerifSC-Black.otf` | [googlefonts/noto-cjk](https://github.com/googlefonts/noto-cjk)（Serif/OTF/SimplifiedChinese） | SIL Open Font License 1.1；见 `OFL-NotoSerifSC.txt` |
| Noto Sans SC Regular / Bold | `reference/assets/fonts/NotoSansSC-Regular.otf`、`NotoSansSC-Bold.otf` | Google Noto（本机 Windows 字体目录中的 Noto Sans SC） | SIL Open Font License 1.1；见 `OFL-NotoSansSC.txt` |

字体文件随仓库提供，供离线渲染与打印；OFL 允许嵌入、再分发与商业使用，须保留许可证与版权声明。论坛海报使用 Noto Sans SC Black（几何无衬线标题），其余标题使用 Noto Serif SC Black。除这两个字体外，未使用其他字体文件；CSS 的回退链为系统字体（`SimSun` / `Helvetica Neue` / `Arial` 等）。

## 3. 代码与工具

- `reference/index.html`、`reference/src/styles.css`、`reference/src/app.js`、`reference/src/content.js`（生成）、`reference/tools/sync_content.py`、`reference/tools/export_pdf.py`、`tests/check.py`、`identify.py`：本题原创代码，作者为本次任务执行方（2026-12-27）。
- 参考页 **零第三方运行时依赖**：不引入框架、CDN、远程字体或远程图片；只用 HTML / CSS / 原生 JS / 内联 SVG。
- 离线工具依赖（不随仓库捆绑运行时，需自行安装）：Playwright（Apache-2.0）、Pillow（HPND）、NumPy（BSD-3-Clause）、pypdf（BSD-3-Clause）。这些工具仅用于截图、指标计算与 PDF 检查；各自保留其许可证。
- 参考实现未从其他仓库复制代码；`tests/check.py` 中的 SSIM 与网格误差计算为本题自行实现。

## 4. 授权范围（覆盖训练、评测与改写）

- **代码**（`reference/`、`tests/`、`identify.py`、`tools/`）：以 **MIT License** 授权；详见 `LICENSE`。
- **题面、参考稿、说明文档、数据、证据**（`TASK.md`、`input/`、`rubric.md`、`README.md`、`SOURCES.md`、`evidence/`）：以 **CC BY 4.0** 授权，并**额外明确授权**用于 AI 模型的 **training（训练）、evaluation（评测）与 modification / modify（改写加工）**，包括训练数据的制备、模型评测、再标注、再创作与衍生作品；授权为非独占、全球范围、免版税。
- 允许接收方对参考稿、文案、版式、代码进行改写、翻译、重排、再分发；唯一要求是保留来源说明与许可证文本（CC BY 4.0 署名）。用于模型训练/评测时，建议以本仓库 URL 与 `SOURCES.md` 作为署名来源。
- 字体按其自身 OFL 1.1 授权；不因本仓库的 MIT/CC BY 声明而改变。
- 若接收方将本包用于商业产品，需自行确认其所在司法辖区对 AI 训练数据与合成内容的要求；本包不包含真实个人信息或第三方版权素材。

## 5. 不包含的内容

- 不包含真实人物、真实品牌、真实活动、真实生产数据、联系方式、有效凭证、个人隐私。
- 不包含未获授权的第三方图片、字体、音乐、商标或代码。
- 不包含真实印刷厂 CMYK 分色/ICC 配置；打印 PDF 为 sRGB 屏幕/打样用途，详见 `input/design-brief.md` §7；ink bar/套准/叠印为可验证的印刷控制模拟，不声称已完成真实印厂分色。
- 不包含对任何真实活动、品牌或地点的暗示或背书；「字潮 ZICHAO 2027」「西岸艺术中心」等名称与日期均为虚构设定（本包中的场地名称仅作为虚构活动文案使用）。

## 6. 合成与替代文字说明

参考海报由 AI 生成；画面中的小字、纹理、图形细节可能带有生成模型的特征。题面要求的是**按设计规范与 `content.json` 的代码复刻**；参考稿用于视觉对照。若参考稿与文案/规范冲突，以 `content.json`、`design-brief.md`、`rubric.md` 为准。

## 7. 引用

- ClawHunt（平台）：https://clawhunt.store
- Noto CJK 字体仓库：https://github.com/googlefonts/noto-cjk
- MOSS-Image（本地部署）：本机 ComfyUI 环境；模型文件与参数见 `input/reference/prompts.json`。

如对授权范围有疑问，请以 `LICENSE` 与本题包的 `SOURCES.md` 为准。
