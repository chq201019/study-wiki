# 第 18 轮发布上线记录

- 时间：2026-12-14 05:55（本机，Asia/Shanghai）
- 分支：`kettu/session-c92b70`；发布前本地 `main` 已 `--ff-only` 快进到 `2c9963c`
- 命令：`node _ops/pipeline.mjs publish --round _ops/rounds/round-018.json --message "第 18 轮：校验四页、扩写三课、新建调试与追踪栏目并上线"`
- 结果：**退出码 0，已发布**（publish 内 1 条抽检瞬时失败，独立复跑 200，见 2.1）

## 1. publish 内部各段

| 段 | 结果 |
| --- | --- |
| gate | 11 页，错误 0，告警 0（发布前另跑 `gate --strict` 同样 0/0，exit 0） |
| build | `[SUCCESS]`，postbuild 正常（search-index 24923 KB）；`build/**/index.html` = **726**，docs = **724**（721→724，+3） |
| git push | `f345ca9..2c9963c  main -> main`（本轮 8 个提交一次推上 GitHub main） |
| deploy | 打包 8.31 MB、上传 0.9 s；服务器构建成功；`publish.sh` 预压缩 1639 文件 / 172 MB；重载 nginx；自检首页 200；`DEPLOY_OK` |
| 线上抽检（publish 内） | 11 条中 10 条 200；`/docs/course/l5-wireless/lwip` 报一次 `Remote end closed connection`，len=0 |
| 台账回写 | 生成 `rounds[18]`（tasks 11、deployed true、commit 2c9963c、live 11 条），提交 `fde5b47` |

该失败是 nginx 重载/预压缩刚结束时的连接层瞬时错误，不是 404、不是缺页；独立复跑 200 且关键词命中，未额外重部署。

## 2. 独立复跑（不只看 publish 输出）

### 2.1 线上页面 200 + 正文关键词（11/11 通过，含 publish 报错的那条）

| 路径 | 状态 | 长度 | 命中关键词 |
| --- | --- | --- | --- |
| /docs/hardware/gnss/01-module-antenna | 200 | 76127 | 天线、GNSS |
| /docs/hardware/gnss/02-nmea-ubx | 200 | 103768 | NMEA、UBX |
| /docs/course/l5-wireless/lwip | 200 | 154047 | lwIP、socket |
| /docs/course/l5-wireless/ble | 200 | 84110 | BLE、GATT |
| /docs/hardware/stm-basics/01-what-is-stm32 | 200 | 58953 | STM32、Cortex-M |
| /docs/hardware/stm-basics/03-choose-board | 200 | 53931 | 选型、STM32 |
| /docs/hardware/stm-basics/05-toolchain | 200 | 66516 | 工具链、arm-none-eabi |
| /docs/hardware/debug-trace | 200 | 31956 | 调试、SWD |
| /docs/hardware/debug-trace/01-swd-jtag | 200 | 71476 | SWD、JTAG |
| /docs/hardware/debug-trace/02-trace | 200 | 73614 | CoreSight、trace |
| /docs/hardware | 200 | 32904 | 十三个横向专题、调试 |

随机路径 404：`/docs/hardware/debug-trace/zzz-round18-404`、`/docs/course/zzz-round18-404`、
`/docs/no-such-section-r18` 三条全部 404。

sitemap.xml：200，`<loc>` = **726**，与 docs 724 页 + 首页等入口一致。

### 2.2 服务器（SSH 实测，未打印任何凭据）

- `systemctl is-active nginx` → `active`；`systemctl is-active study-admin` → `active`；
  running 列表里两者均 `loaded active running`。
- `/opt/study-wiki/www` 时间戳 05:54（本轮发布时刻）；
  `www/index.html` 05:49:26、`www/docs/course/l5-wireless/lwip/index.html` 05:46:57、
  `www/docs/hardware/debug-trace/index.html` 05:47:16；
  新栏目目录 `01-swd-jtag`、`02-trace`、`index.html(.gz)` 均在。
- `/tmp/study_publish.log` 末尾为预压缩统计（172M）与「重载 nginx / 自检首页 200」。

### 2.3 Git

- 发布前 `main` = `2c9963c`（`--ff-only` 从 `f345ca9` 快进，8 个第 18 轮提交，含补合 E1 分支的 merge），
  `git push origin main` 成功：`f345ca9..2c9963c`。
- publish 末尾台账提交 `fde5b47` 在 push 之后，只在本分支；本次发布记录提交后再次把
  `main` 快进到分支头并推送，使 `origin/main` 同时含内容提交与台账提交。

## 3. 台账补漏（交第 8 步）

publish 只更新已存在页面（`if (!p) continue`），本轮 3 个调试与追踪新页尚未 seed，已处理：

1. `node _ops/pipeline.mjs seed` → `724 页（新增 3），backlog 0 项`；
2. 3 个新页标 `created / E2 / round 18`：`index.mdx` 66 行、`01-swd-jtag.mdx` 341 行、`02-trace.mdx` 348 行；
3. 台账现为 **724 页**：baseline 405 / expanded 31 / verified 59 / polished 188 / created 41。

`rounds[18].commit` 保持 `2c9963c`：线上构建内容对应这个提交（台账提交只改 `_ops/`）。

## 4. 结论

线上抽检 11/11、随机 404 3/3、服务器两服务 active、`origin/main` 将含本轮内容与台账提交、工作区干净。
第 8 步只需生成 `round-018.result.json` 后 `record`（3 个新页已在台账，不会被跳过），
并更新 `HANDOVER.md` 与 `PROJECT.md` 统计。backlog 仍为 0，下一轮选页需先提新候选主题。
