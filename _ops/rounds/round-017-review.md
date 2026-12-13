# 第 17 轮复核记录（合并冲突 / 门禁 / 六项检查 / 构建 / 抽查）

- 复核时间：2026-12-14
- 复核工作区：`D:\项目\study_wiki-worktrees\kettu-session-c92b70-11bf5813`（分支 `kettu/session-c92b70`）
- 复核对象：`7ce0333`（E2）、`bba6a64`（V）、`5f7dc82`（E1），合并后 `bc6f5e4` + `8226e30`；基线 `557fd47`（第 16 轮台账回写，origin/main）
- 结论：**通过**。11/11 条任务完成。

## 0. 合并冲突处理

`_ops/rounds/round-017.json` 冲突，形态与前两轮相同：HEAD 侧是 E2 追加的 `e2_result`（GNSS 三页统计 + 4 条 u-blox 来源 + verification），入站侧是 V 追加的「第 17 轮 V 线完成」note。两边内容都保留：

- `notes` 保留 E2 的「发布提醒」，再接 V 的完成说明（4 页 184 条断言、8 处改正）；
- 保留 `e2_result` 对象。

另外发现入站侧的「发布提醒」句被复制了一遍（`…round-017.json。本步提交只含 _ops/rounds/round-017.json。本步提交只含…`），合并时保留 HEAD 的干净版本，没有把重复句带进来。

解析后 `json.loads` 通过：round 17、11 条任务、9 条 notes、`e2_result` 存在。合并提交 `bc6f5e4`（parents `cbd5362` + `bba6a64`）。

## 0.1 补合 E1 分支（本步额外动作，需记录）

第一次跑 gate 时结果是 **11 页、错误 6**：`lwip.mdx` 150 行 / `ble.mdx` 167 行 / `wifi.mdx` 169 行，且三页「参考资料不足 2 条」。原因是 Kettu 这次只合了 `expand-new-9` 与 `verify-9` 两个分支，**E1 分支 `kettu/session-c92b70-expand-existing-9`（提交 `5f7dc82`，04:43:56 完成，比本步开始早 1 分 46 秒）没有合入**。等 3.5 分钟仍未合入，而该分支相对当前 HEAD 只差这一个提交、只改 3 个 docs 文件（+902/−283，不动 round 文件与 sidebars.ts），因此在本分支上补做了 `git merge --no-ff kettu/session-c92b70-expand-existing-9`（提交 `8226e30`，ort 策略，无冲突），再重新跑门禁。

补合后 gate 由「11 页 / 错误 6」变为「11 页 / 错误 0 / 告警 0」。这一步只做合并、没有修改 E1 的任何内容，E1 三页的行数（378 / 291 / 335 非空）与提交信息（372 / 285 / 330）一致。

## 1. 门禁（补合 E1 后）

```
node _ops/pipeline.mjs gate --round _ops/rounds/round-017.json --strict
→ gate: 11 页，错误 0，告警 0     [exit=0]
```

## 2. 来源校验

```
node _ops/pipeline.mjs sources --round _ops/rounds/round-017.json
→ sources: 11 页，46 个 URL；失败 0 / 46     [exit=0]
```

抽查三页单独验链：

| 页面 | URL | 结果 |
| --- | --- | --- |
| `docs/hardware/ethernet/02-magnetics-poe.mdx` | 7 | 7/7 200 |
| `docs/course/l5-wireless/lwip.mdx` | 6 | 6/6 200（含 GitHub 上的 ESP-IDF Kconfig） |
| `docs/hardware/gnss/02-nmea-ubx.mdx` | 4 | 4/4 200（u-blox 三份 PDF 均按不带括号的 UBX-… 路径） |

## 3. 六项固定检查（全部 exit 0）

| 检查 | 结果 |
| --- | --- |
| `check_sidebar.js` | OK（补 GNSS 栏目后复跑仍 OK） |
| `check_docid.py` | 721 文件 id 与文件名一致 |
| `check_jsx_safe.py` | OK（无参 20 文件）；全仓 721 文件复算 0 处 |
| `check_links.py` | 所有相对链接有效 |
| `check_mdx_all.py` | 721 文件 0 问题 |
| `check_frontmatter.py` | 721 文件 0 问题 |

## 4. 构建

```
npm run build → [SUCCESS]，exit 0，postbuild OK
build/**/index.html = 723（第 16 轮 720，+3；验收预期 ≥723）
docs 下 .mdx = 721（718 → 721）
```

三个新页均产出：`build/docs/hardware/gnss/{index,01-module-antenna,02-nmea-ubx}/index.html`。

## 5. sidebars.ts（本步职责内已补齐）

按 `sidebar_notes` 在「以太网硬件（3 篇）」之后、「传感器与执行器（4 篇）」之前插入「定位与 GNSS（3 篇）」分类（`link` + 三条 items）。三个 doc id 均对应真实文件，`check_sidebar.js` 复跑 OK。

## 6. 抽查三页

| 页面 | 行数（非空） | mermaid | 表格行 | 代码语言 | 参考资料 | 结论 |
| --- | --- | --- | --- | --- | --- | --- |
| `docs/hardware/ethernet/02-magnetics-poe.mdx`（V） | 310 | 2 | 85 | c/mermaid/python/text | 7 条 | 通过 |
| `docs/course/l5-wireless/lwip.mdx`（E1） | 378 | 2 | 95 | bash/c/mermaid/text | 13 条 | 通过 |
| `docs/hardware/gnss/02-nmea-ubx.mdx`（E2） | 328 | 2 | 98 | c/mermaid/python/text | 4 条 | 通过 |

逐项核对：

- **Bob Smith 电流改正可复算**：正文写「百兆口一去一回各过一只 75 Ω（共 150 Ω），48 V ÷ 150 Ω ≈ 0.32 A」「千兆四对并联时才接近 0.6 A」。复算：48/150 = 0.32 A；两对并联时每侧 75 Ω 并成 37.5 Ω、两侧 75 Ω，48/75 = 0.64 A ≈ 0.6 A。改后的两个数与「PoE 板不能做 Bob Smith 端接」的结论自洽（旧值 0.6 A 用在百兆口是错的）。
- **BMSR 位定义与 DP83848C 口径一致**：正文写 bit14/13 为 100BASE-TX 全/半双工、bit12/11 为 10BASE-T 全/半双工，出处标到数据手册 Table 6-10；这与此前「bit11 判全双工」的旧写法相比是对的（DP83848 把 10BASE-T FD 放在 bit12）。
- **lwIP 页**：378 行、13 条来源（ESP-IDF lwIP 指南、Wi-Fi 性能与省电、esp_http_client、esp_tls、esp-mqtt、ESP-IDF Kconfig）全部 200；2 张 mermaid、95 行表格，「连上 → 收发 → 稳定」的链路清楚。
- **NMEA/UBX 页**：328 行，98 行表格覆盖 GGA/RMC/GSA/GSV/VTG/GLL 字段与 UBX 帧、Fletcher 校验、NAV-PVT；4 条来源全是 u-blox 官方 PDF。
- E1 三页非空行 378 / 291 / 335，均 ≥280（lwip 略超目标 340，但在硬上限 450 内）；E2 三页 66 / 319 / 328，符合 new_pages 口径。

## 7. Q 任务：继续由 E2 执行

`docs/hardware/index.mdx` 在本轮 E2 提交 `7ce0333` 里一并改好：标题「十二个横向专题」、两处正文「十二个」、专题表尾加「定位与 GNSS `./gnss/`」一行。产物里 `href=/docs/hardware/gnss/` 2 处（正文表格 + 侧边栏）、「十二个横向专题」7 处、「定位与 GNSS」3 处。PIPELINE 阶段 0 第 5 条的规则连续第三轮生效。

## 8. 完整性

- 本轮 diff 只含 11 个任务页 + `_ops/rounds` + `sidebars.ts`（本步所加）；无删页改名；`scripts/` 无改动。
- 抽查三页的 `## 参考资料` 均为真实二级标题，链接全 200。
