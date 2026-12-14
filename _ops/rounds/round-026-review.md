# 第 26 轮复核记录（门禁 / 六项检查 / 构建 / 抽查）

- 复核时间：2026-12-14
- 复核工作区：`D:\项目\study_wiki-worktrees\kettu-session-c92b70-11bf5813`（分支 `kettu/session-c92b70`）
- 复核对象：`af0a10a`（V）、`9d74f6f`（E1）、`79c144e`（E2），合并后 `0390663`；基线 `522fb30`（第 23 轮台账回写，origin/main）
- 结论：**通过**。10/10 条任务完成；三支写作分支已全部合入，无合并冲突。

## 1. 门禁

```
node _ops/pipeline.mjs gate --round _ops/rounds/round-026.json --strict
→ gate: 10 页，错误 0，告警 0     [exit=0]
```

本轮任务单是 10 条（V 4 + E1 2 + E2 3 + Q 1）。

## 2. 来源校验

```
node _ops/pipeline.mjs sources --round _ops/rounds/round-026.json
→ sources: 10 页，47 个 URL；失败 0 / 47     [exit=0]
```

抽查三页单独验链：

| 页面 | URL | 结果 |
| --- | --- | --- |
| `docs/course/l2-programming-model/partition-ota.mdx` | 6 | 6/6 200（ESP-IDF OTA、otatool.py、esp_delta_ota） |
| `docs/course/l4-peripherals/gpio.mdx` | 5 | 5/5 200（GPIO/睡眠 API、ESP32-S3 数据手册） |
| `docs/hardware/nfc/01-reader-antenna.mdx` | 6 | 6/6 200（ST AN4974、DM00591454、ST25R3911B 数据手册） |

## 3. 六项固定检查（全部 exit 0）

| 检查 | 结果 |
| --- | --- |
| `check_sidebar.js` | OK（补 NFC 栏目后复跑仍 OK） |
| `check_docid.py` | 748 文件 id 与文件名一致 |
| `check_jsx_safe.py` | OK（无参 20 文件） |
| `check_links.py` | 所有相对链接有效 |
| `check_mdx_all.py` | 748 文件 0 问题 |
| `check_frontmatter.py` | 748 文件 0 问题 |

## 4. 构建

```
npm run build → [SUCCESS]，exit 0，postbuild OK
build/**/index.html = 750（第 25 轮 747，+3；验收预期 ≥750）
docs 下 .mdx = 748（745 → 748）
```

三个新页均产出：`build/docs/hardware/nfc/{index,01-reader-antenna,02-cards-ndef}/index.html`。

## 5. sidebars.ts（本步职责内已补齐）

按 `sidebar_notes` 在「EMC 测试与整改（3 篇）」之后、「传感器与执行器（4 篇）」之前插入「NFC 与 RFID（3 篇）」。**这次的锚点写得好**：两个相邻分类都在 `hardwareSidebar` 里、顺序唯一，不用判断即可落位。doc id 按 note 原文并核对 frontmatter（`01-reader-antenna` / `02-cards-ndef`）。

## 6. 抽查三页

| 页面 | 行数（非空） | mermaid | 表格行 | 代码语言 | 参考资料 | 结论 |
| --- | --- | --- | --- | --- | --- | --- |
| `docs/course/l2-programming-model/partition-ota.mdx`（V） | 308 | 1 | 95 | bash/c/cmake/csv/kconfig/mermaid | 6 条 | 通过 |
| `docs/course/l4-peripherals/gpio.mdx`（E1） | 347 | 2 | 59 | c/mermaid/text | 5 条 | 通过 |
| `docs/hardware/nfc/01-reader-antenna.mdx`（E2） | 306 | 2 | 53 | c/mermaid/python/text | 6 条 | 通过 |

- **NFC 天线算例可复算**：`λ = c/f = 3.0e8/13.56e6 ≈ 22.1 m`（对）；线圈目标电感 200～1000 nH 标到 AN4974 §5；示例天线 `L = 926 nH`、`Rp = 2.76 kΩ`、自谐振 62.67 MHz、寄生电容 6.96 pF——用 `Cp = 1/((2πf_self)²L)` 复算得 6.96 pF，与正文一致；再据此算 13.56 MHz 所需总电容约 150 pF，量级合理。数字都能指到 AN4974 的节号。
- **GPIO 课**：347 行、2 张 mermaid、59 行表格，来源为 ESP-IDF GPIO/睡眠模式 API 与 ESP32-S3 数据手册。
- **partition-ota**：95 行表格覆盖 `ota_0`/`ota_1`/`otadata` 与回滚，来源含 `otatool.py` 与 `esp_delta_ota`。
- E1 两页非空 347 / 300（gpio 略超目标 340，在硬上限 450 内）；E2 三页 59 / 306 / 311，符合口径。

## 7. Q 任务：连续第九轮由 E2 执行

`docs/hardware/index.mdx` 在 E2 提交 `79c144e` 里一并改好：标题「十八个横向专题」、两处正文、专题表尾加「NFC 与 RFID `./nfc/`」。产物里 `href=/docs/hardware/nfc/` 2 处、「十八个横向专题」7 处、「NFC 与 RFID」3 处。

## 8. 完整性

- 本轮 diff 只含 10 个任务页 + `_ops/rounds` + `sidebars.ts`（本步所加）；无删页改名；`scripts/` 无改动。
