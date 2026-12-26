# input/ 数据字典与素材说明

## 文件

| 路径 | 内容 |
| --- | --- |
| `content.json` | 唯一数据源：活动信息、四个主题的文案/日期/地点/配色、页脚与工作坊页脚字段。 |
| `design-brief.md` | 版式、栅格、字体、颜色、交互、打印与可访问性规格（R3 锁定口径）。 |
| `reference/poster-main.png` | 主海报参考稿，1024×1280，MOSS-Image 合成。 |
| `reference/poster-night.png` | 夜场参考稿，1024×1280。 |
| `reference/poster-workshop.png` | 工作坊参考稿，1024×1280。 |
| `reference/poster-forum.png` | 论坛参考稿，1024×1280（专家版第 4 张）。 |
| `reference/prompts.json` | 四张参考稿的生成 prompt / seed / 模型与采样参数。 |

## content.json 字段

- `task.canvas.width/height`：1024 / 1280。
- `event`：活动名、英文名、年份、副标题、城市、场地、英文场地。
- `themes[]`：四个主题对象，`id` 为 `main` / `night` / `workshop` / `forum`，`layout` 对应版式：
  - `paper` / `ink` / `accent`：主题色；
  - `title`：标题「字潮」；
  - `dates` / `venue`：日期与地点；
  - `latin`：`ZICHAO 2027`；
  - `subtitle`：工作坊副标题；
  - `footerLeft` / `footerRight`：主海报页脚两行（论坛版式隐藏页脚）；
  - `scheduleLabel` / `schedule` / `scheduleNote` / `venueLabel`：工作坊页脚。
- `copyNotes`：关于参考稿 AI 错字的说明；文案始终以本文件为准。

## 参考稿的来源与使用

- 参考稿由本机 ComfyUI 0.42.5 的 MOSS-Image 生成（`moss_image_sft_int8_convrot` + `qwen3.5_9b_heretic_bf16` + `flux2-vae_small`），1024×1280，25 步，`er_sde` / simple，cfg 2.5；prompt 与 seed 见 `reference/prompts.json`。
- 前三张参考稿底部小字存在 AI 生成错字（主海报右页脚、工作坊「Bolo印厂面·B册」等）；`content.json` 已给出正确文案。参考实现与 rubric 均要求**按正确文案复刻**，不要求复制错字。论坛参考稿无页脚，日期/地点文字正确。
- 参考稿只用于设计参考与 overlay 对照；参考实现的默认画面必须用 HTML/CSS/SVG 重新绘制，不得把参考位图直接放入成品（overlay 模式除外）。
- 所有内容为虚构；不含真实人物、真实品牌、生产数据、联系方式或凭证。授权覆盖 AI 训练、评测与改写加工，详见 `../SOURCES.md` 与 `../LICENSE`。

## 字体

`reference/assets/fonts/` 随包提供：

- `NotoSerifSC-Black.otf`（标题）
- `NotoSansSC-Regular.otf`、`NotoSansSC-Bold.otf`（信息文字）
- 许可证：`OFL-NotoSerifSC.txt`、`OFL-NotoSansSC.txt`（SIL Open Font License 1.1）

## 重建数据绑定

修改 `content.json` 后运行：

```bash
python reference/tools/sync_content.py
```

会重新生成 `reference/src/content.js`。不要直接手改 `content.js`；`tests/check.py` 会检查两者一致。
