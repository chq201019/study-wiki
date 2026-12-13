# 第 12 轮发布上线记录

- 时间：2026-12-13 23:19（本机，Asia/Shanghai）
- 分支：`kettu/session-c92b70`；发布前本地 `main` 已 `--ff-only` 快进到 `6808275`
- 命令：`node _ops/pipeline.mjs publish --round _ops/rounds/round-012.json --message "第 12 轮：校验四页、扩写三课、新建热设计与散热栏目并上线"`
- 结果：**退出码 0，已发布**（publish 内 2 条抽检瞬时失败，独立复跑全部 200，见 2.1）

## 1. publish 内部各段

| 段 | 结果 |
| --- | --- |
| gate | 11 页，错误 0，告警 0（发布前另跑 `gate --strict` 同样 0/0，exit 0） |
| build | `[SUCCESS]`，postbuild 正常（search-index 23217 KB）；`build/**/index.html` = **708**，docs = **706**（703→706，+3） |
| git push | `f687d20..6808275  main -> main`（本轮 10 个提交一次推上 GitHub main） |
| deploy | 打包 8.06 MB、上传 1.0 s；服务器构建成功；`publish.sh` 预压缩 1603 文件 / 165 MB；重载 nginx；自检首页 200；`DEPLOY_OK` |
| 线上抽检（publish 内） | 11 条中 9 条 200；`/docs/course/l5-wireless/ota`（IncompleteRead 105045 bytes）、`/docs/hardware/thermal/02-cooling-and-measurement`（Remote end closed）各报一次连接错误，len=0 |
| 台账回写 | 生成 `rounds[12]`（tasks 11、deployed true、commit 6808275、live 11 条），提交 `011ee48` |

两条失败都是 nginx 重载/预压缩刚结束时的连接层瞬时错误，不是 404、不是缺页；独立复跑全部 200 且关键词命中，未额外重部署。

## 2. 独立复跑（不只看 publish 输出）

### 2.1 线上页面 200 + 正文关键词（11/11 通过，含 publish 报错的 2 条）

| 路径 | 状态 | 长度 | 命中关键词 |
| --- | --- | --- | --- |
| /docs/hardware/boards/mcu/stc8051 | 200 | 107898 | STC8、1T |
| /docs/hardware/boards/stm/h7 | 200 | 191717 | H743、UM2407 |
| /docs/hardware/boards/esp/esp32-c6 | 200 | 173003 | LP SRAM、802.15.4 |
| /docs/hardware/measurement/01-oscilloscope | 200 | 84193 | 218 mW、ENOB |
| /docs/chips/stm32/peripherals | 200 | 131050 | Vrefint、EXTI |
| /docs/chips/stm32/rtos-dma-power | 200 | 102354 | tickless、DMA1 |
| /docs/course/l5-wireless/ota | 200 | 93086 | esp_https_ota、回滚 |
| /docs/hardware/thermal | 200 | 25663 | 热设计、结温 |
| /docs/hardware/thermal/01-junction-temperature | 200 | 74957 | θJA、热阻 |
| /docs/hardware/thermal/02-cooling-and-measurement | 200 | 72850 | 导热、散热器 |
| /docs/hardware | 200 | 29979 | 八个横向专题、热设计 |

随机路径 404：`/docs/hardware/thermal/zzz-round12-404`、`/docs/chips/zzz-round12-404`、
`/docs/no-such-section-r12` 三条全部 404。

sitemap.xml：200，`<loc>` = **708**，与 docs 706 页 + 首页等入口一致。

### 2.2 服务器（SSH 实测，未打印任何凭据）

- `systemctl is-active nginx` → `active`；`systemctl is-active study-admin` → `active`；
  running 列表里两者均 `loaded active running`。
- `/opt/study-wiki/www` 时间戳 23:17（本轮发布时刻）；
  `www/index.html` 23:13:13、`www/docs/course/l5-wireless/ota/index.html` 23:10:51、
  `www/docs/hardware/thermal/index.html` 23:11:45；
  新栏目目录 `01-junction-temperature`、`02-cooling-and-measurement`、`index.html(.gz)` 均在。
- `/tmp/study_publish.log` 末尾为预压缩统计（165M）与「重载 nginx / 自检首页 200」。

### 2.3 Git

- 发布前 `main` = `6808275`（`--ff-only` 从 `f687d20` 快进，10 个第 12 轮提交），
  `git push origin main` 成功：`f687d20..6808275`。
- publish 末尾台账提交 `011ee48` 在 push 之后，只在本分支；本次发布记录提交后再次把
  `main` 快进到分支头并推送，使 `origin/main` 同时含内容提交与台账提交。

## 3. 台账补漏（交第 8 步）

publish 只更新已存在页面（`if (!p) continue`），本轮 3 个热设计新页尚未 seed，已处理：

1. `node _ops/pipeline.mjs seed` → `706 页（新增 3），backlog 3 项`；
2. 3 个新页标 `created / E2 / round 12`：`index.mdx` 55 行、`01-junction-temperature.mdx` 303 行、`02-cooling-and-measurement.mdx` 303 行；
3. 台账现为 **706 页**：baseline 430 / expanded 19 / verified 35 / polished 189 / created 33。

`rounds[12].commit` 保持 `6808275`：线上构建内容对应这个提交（台账提交只改 `_ops/`）。

## 4. 结论

线上抽检 11/11、随机 404 3/3、服务器两服务 active、`origin/main` 将含本轮内容与台账提交、工作区干净。
第 8 步只需生成 `round-012.result.json` 后 `record`（3 个新页已在台账，不会被跳过），
并更新 `HANDOVER.md` 与 `PROJECT.md` 统计。
