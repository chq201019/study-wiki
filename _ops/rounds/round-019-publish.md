# 第 19 轮发布上线记录

- 时间：2026-12-14 06:45（本机，Asia/Shanghai）
- 分支：`kettu/session-c92b70`；发布前本地 `main` 已 `--ff-only` 快进到 `0a72a77`
- 命令：`node _ops/pipeline.mjs publish --round _ops/rounds/round-019.json --message "第 19 轮：校验四页、扩写三课、新建车载电源栏目并上线"`
- 结果：**退出码 0，已发布**（本轮 publish 内 11 条抽检全部 200，无瞬时失败）

## 1. publish 内部各段

| 段 | 结果 |
| --- | --- |
| gate | 11 页，错误 0，告警 0（发布前另跑 `gate --strict` 同样 0/0，exit 0） |
| build | `[SUCCESS]`，postbuild 正常（search-index 25268 KB）；`build/**/index.html` = **729**，docs = **727**（724→727，+3） |
| git push | `0d0da98..0a72a77  main -> main`（本轮 8 个提交一次推上 GitHub main） |
| deploy | 打包 8.36 MB、上传 1.0 s；服务器构建成功；`publish.sh` 预压缩 1645 文件 / 174 MB；重载 nginx；自检首页 200；`DEPLOY_OK` |
| 线上抽检（publish 内） | 11 个路径全部 200，无连接错误 |
| 台账回写 | 生成 `rounds[19]`（tasks 11、deployed true、commit 0a72a77、live 11 条），提交 `c3d5380` |

## 2. 独立复跑（不只看 publish 输出）

### 2.1 线上页面 200 + 正文关键词（11/11 通过）

| 路径 | 状态 | 长度 | 命中关键词 |
| --- | --- | --- | --- |
| /docs/hardware/debug-trace/01-swd-jtag | 200 | 72415 | SWD、JTAG |
| /docs/hardware/debug-trace/02-trace | 200 | 74123 | CoreSight、trace |
| /docs/hardware/stm-basics/01-what-is-stm32 | 200 | 59536 | STM32、Cortex-M |
| /docs/hardware/stm-basics/05-toolchain | 200 | 66536 | 工具链、arm-none-eabi |
| /docs/hardware/esp-basics/32-i2c-deep | 200 | 104205 | I2C、时钟延展 |
| /docs/hardware/esp-basics/33-uart-deep | 200 | 105077 | UART、DMA |
| /docs/hardware/esp-basics/34-spi-deep | 200 | 80620 | SPI、CPOL |
| /docs/hardware/automotive-power | 200 | 32326 | 车载、瞬态 |
| /docs/hardware/automotive-power/01-transients | 200 | 80290 | load dump、瞬态 |
| /docs/hardware/automotive-power/02-protection | 200 | 90151 | TVS、防护 |
| /docs/hardware | 200 | 33505 | 十四个横向专题、车载 |

随机路径 404：`/docs/hardware/automotive-power/zzz-round19-404`、`/docs/course/zzz-round19-404`、
`/docs/no-such-section-r19` 三条全部 404。

sitemap.xml：200，`<loc>` = **729**，与 docs 727 页 + 首页等入口一致。

### 2.2 服务器（SSH 实测，未打印任何凭据）

- `systemctl is-active nginx` → `active`；`systemctl is-active study-admin` → `active`；
  running 列表里两者均 `loaded active running`。
- `/opt/study-wiki/www` 时间戳 06:43（本轮发布时刻）；
  `www/index.html` 06:38:36、`www/docs/hardware/automotive-power/index.html` 06:36:10、
  `www/docs/hardware/esp-basics/32-i2c-deep/index.html` 06:36:32；
  新栏目目录 `01-transients`、`02-protection`、`index.html(.gz)` 均在。
- `/tmp/study_publish.log` 末尾为预压缩统计（174M）与「重载 nginx / 自检首页 200」。

### 2.3 Git

- 发布前 `main` = `0a72a77`（`--ff-only` 从 `0d0da98` 快进，8 个第 19 轮提交，含补合 E1 分支的 merge），
  `git push origin main` 成功：`0d0da98..0a72a77`。
- publish 末尾台账提交 `c3d5380` 在 push 之后，只在本分支；本次发布记录提交后再次把
  `main` 快进到分支头并推送，使 `origin/main` 同时含内容提交与台账提交。

## 3. 台账补漏（交第 8 步）

publish 只更新已存在页面（`if (!p) continue`），本轮 3 个车载电源新页尚未 seed，已处理：

1. `node _ops/pipeline.mjs seed` → `727 页（新增 3），backlog 0 项`；
2. 3 个新页标 `created / E2 / round 19`：`index.mdx` 70 行、`01-transients.mdx` 306 行、`02-protection.mdx` 303 行；
3. 台账现为 **727 页**：baseline 402 / expanded 32 / verified 63 / polished 188 / created 42。

`rounds[19].commit` 保持 `0a72a77`：线上构建内容对应这个提交（台账提交只改 `_ops/`）。

## 4. 结论

线上抽检 11/11、随机 404 3/3、服务器两服务 active、`origin/main` 将含本轮内容与台账提交、工作区干净。
第 8 步只需生成 `round-019.result.json` 后 `record`（3 个新页已在台账，不会被跳过），
并更新 `HANDOVER.md` 与 `PROJECT.md` 统计。backlog 仍为 0，下一轮选页需先提新候选主题。
