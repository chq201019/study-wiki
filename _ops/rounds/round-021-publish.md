# 第 21 轮发布上线记录

- 时间：2026-12-14 08:21（本机，Asia/Shanghai）
- 分支：`kettu/session-c92b70`；发布前本地 `main` 已 `--ff-only` 快进到 `2577047`
- 命令：`node _ops/pipeline.mjs publish --round _ops/rounds/round-021.json --message "第 21 轮：校验四页、扩写三课、新建嵌入式软件架构栏目并上线"`
- 结果：**退出码 0，已发布**（本轮 publish 内 11 条抽检全部 200，无瞬时失败）

## 1. publish 内部各段

| 段 | 结果 |
| --- | --- |
| gate | 11 页，错误 0，告警 0（发布前另跑 `gate --strict` 同样 0/0，exit 0） |
| build | `[SUCCESS]`，postbuild 正常（search-index 25765 KB）；`build/**/index.html` = **735**，docs = **733**（730→733，+3） |
| git push | `a1f21b1..2577047  main -> main`（本轮 8 个提交一次推上 GitHub main） |
| deploy | 打包 8.43 MB、上传 1.6 s；服务器构建成功；`publish.sh` 预压缩 1655 文件 / 176 MB；重载 nginx；自检首页 200；`DEPLOY_OK` |
| 线上抽检（publish 内） | 11 个路径全部 200，无连接错误 |
| 台账回写 | 生成 `rounds[21]`（tasks 11、deployed true、commit 2577047、live 11 条），提交 `087cce7` |

## 2. 独立复跑（不只看 publish 输出）

### 2.1 线上页面 200 + 正文关键词（11/11 通过）

| 路径 | 状态 | 长度 | 命中关键词 |
| --- | --- | --- | --- |
| /docs/course/l4-peripherals/i2c-spi-uart | 200 | 115288 | I2C、SPI |
| /docs/course/l4-peripherals/adc-dac | 200 | 112581 | ADC、DAC |
| /docs/hardware/audio-codec/01-codec-chip | 200 | 114921 | codec、I2S |
| /docs/hardware/audio-codec/02-codec-driver | 200 | 91174 | ASoC、ESP-ADF |
| /docs/chips/stm32/link-script | 200 | 76129 | 链接脚本、.ld |
| /docs/chips/stm32/pool-allocator | 200 | 121478 | 分配、固定块池 |
| /docs/chips/stm32/profiling-embedded | 200 | 81380 | DWT、采样 |
| /docs/software/architecture | 200 | 29089 | 架构、分层 |
| /docs/software/architecture/01-layers | 200 | 128889 | 分层、接口 |
| /docs/software/architecture/02-events-state | 200 | 110288 | 状态机、事件 |
| /docs/software | 200 | 30528 | 架构、嵌入式 |

随机路径 404：`/docs/software/architecture/zzz-round21-404`、`/docs/chips/zzz-round21-404`、
`/docs/no-such-section-r21` 三条全部 404。

sitemap.xml：200，`<loc>` = **735**，与 docs 733 页 + 首页等入口一致。

### 2.2 服务器（SSH 实测，未打印任何凭据）

- `systemctl is-active nginx` → `active`；`systemctl is-active study-admin` → `active`；
  running 列表里两者均 `loaded active running`。
- `/opt/study-wiki/www` 时间戳 08:20（本轮发布时刻）；
  `www/index.html` 08:14:26、`www/docs/chips/stm32/link-script/index.html` 08:10:30、
  `www/docs/software/architecture/index.html` 08:12:34；
  新栏目目录 `01-layers`、`02-events-state`、`index.html(.gz)` 均在。
- `/tmp/study_publish.log` 末尾为预压缩统计（176M）与「重载 nginx / 自检首页 200」。

### 2.3 Git

- 发布前 `main` = `2577047`（`--ff-only` 从 `a1f21b1` 快进，8 个第 21 轮提交，含补合 E1 分支的 merge），
  `git push origin main` 成功：`a1f21b1..2577047`。
- publish 末尾台账提交 `087cce7` 在 push 之后，只在本分支；本次发布记录提交后再次把
  `main` 快进到分支头并推送，使 `origin/main` 同时含内容提交与台账提交。

## 3. 台账补漏（交第 8 步）

publish 只更新已存在页面（`if (!p) continue`），本轮 3 个嵌入式软件架构新页尚未 seed，已处理：

1. `node _ops/pipeline.mjs seed` → `733 页（新增 3），backlog 0 项`；
2. 3 个新页标 `created / E2 / round 21`：`index.mdx` 61 行、`01-layers.mdx` 367 行、`02-events-state.mdx` 300 行；
3. 台账现为 **733 页**：baseline 399 / expanded 33 / verified 71 / polished 185 / created 45。

`rounds[21].commit` 保持 `2577047`：线上构建内容对应这个提交（台账提交只改 `_ops/`）。

## 4. 结论

线上抽检 11/11、随机 404 3/3、服务器两服务 active、`origin/main` 将含本轮内容与台账提交、工作区干净。
第 8 步只需生成 `round-021.result.json` 后 `record`（3 个新页已在台账，不会被跳过），
并更新 `HANDOVER.md` 与 `PROJECT.md` 统计。backlog 仍为 0，下一轮选页需先提新候选主题。
