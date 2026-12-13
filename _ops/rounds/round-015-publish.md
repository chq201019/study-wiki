# 第 15 轮发布上线记录

- 时间：2026-12-14 03:20（本机，Asia/Shanghai）
- 分支：`kettu/session-c92b70`；发布前本地 `main` 已 `--ff-only` 快进到 `13ecdc5`
- 命令：`node _ops/pipeline.mjs publish --round _ops/rounds/round-015.json --message "第 15 轮：校验四页、扩写三课、新建 MCU DSP 栏目并上线"`
- 结果：**退出码 0，已发布**（本轮 publish 内 11 条抽检全部 200，无瞬时失败）

## 1. publish 内部各段

| 段 | 结果 |
| --- | --- |
| gate | 11 页，错误 0，告警 0（发布前另跑 `gate --strict` 同样 0/0，exit 0） |
| build | `[SUCCESS]`，postbuild 正常（search-index 24069 KB）；`build/**/index.html` = **717**，docs = **715**（712→715，+3） |
| git push | `63a5cee..13ecdc5  main -> main`（本轮 8 个提交一次推上 GitHub main） |
| deploy | 打包 8.18 MB、上传 0.9 s；服务器构建成功；`publish.sh` 预压缩 1621 文件 / 169 MB；重载 nginx；自检首页 200；`DEPLOY_OK` |
| 线上抽检（publish 内） | 11 个路径全部 200，无连接错误 |
| 台账回写 | 生成 `rounds[15]`（tasks 11、deployed true、commit 13ecdc5、live 11 条），提交 `8790127` |

## 2. 独立复跑（不只看 publish 输出）

### 2.1 线上页面 200 + 正文关键词（11/11 通过）

| 路径 | 状态 | 长度 | 命中关键词 |
| --- | --- | --- | --- |
| /docs/hardware/power/01-topology | 200 | 85175 | LDO、Buck |
| /docs/hardware/boards/linux/rpi-4-5 | 200 | 83104 | BCM2712、Pi 5 |
| /docs/hardware/motor-driver | 200 | 134597 | H 桥、DRV |
| /docs/hardware/boards/stm/blue-pill | 200 | 89027 | STM32F103、Blue Pill |
| /docs/hardware/esp-basics/01-what-is-esp32 | 200 | 59257 | ESP32、Xtensa |
| /docs/hardware/esp-basics/02-choose-board | 200 | 63411 | 选型、ESP32-S3 |
| /docs/chips/stm32/ecosystem | 200 | 68953 | CubeMX、HAL |
| /docs/software/mcu-dsp | 200 | 25534 | DSP、FIR |
| /docs/software/mcu-dsp/01-filters | 200 | 107267 | FIR、IIR |
| /docs/software/mcu-dsp/02-fft | 200 | 102702 | CMSIS、FFT |
| /docs/software | 200 | 28983 | DSP、嵌入式 |

随机路径 404：`/docs/software/mcu-dsp/zzz-round15-404`、`/docs/hardware/zzz-round15-404`、
`/docs/no-such-section-r15` 三条全部 404。

sitemap.xml：200，`<loc>` = **717**，与 docs 715 页 + 首页等入口一致。

### 2.2 服务器（SSH 实测，未打印任何凭据）

- `systemctl is-active nginx` → `active`；`systemctl is-active study-admin` → `active`；
  running 列表里两者均 `loaded active running`。
- `/opt/study-wiki/www` 时间戳 03:19（本轮发布时刻）；
  `www/index.html` 03:14:13、`www/docs/chips/stm32/ecosystem/index.html` 03:11:40、
  `www/docs/software/mcu-dsp/index.html` 03:13:39；
  新栏目目录 `01-filters`、`02-fft`、`index.html(.gz)` 均在。
- `/tmp/study_publish.log` 末尾为预压缩统计（169M）与「重载 nginx / 自检首页 200」。

### 2.3 Git

- 发布前 `main` = `13ecdc5`（`--ff-only` 从 `63a5cee` 快进，8 个第 15 轮提交），
  `git push origin main` 成功：`63a5cee..13ecdc5`。
- publish 末尾台账提交 `8790127` 在 push 之后，只在本分支；本次发布记录提交后再次把
  `main` 快进到分支头并推送，使 `origin/main` 同时含内容提交与台账提交。

## 3. 台账补漏（交第 8 步）

publish 只更新已存在页面（`if (!p) continue`），本轮 3 个 DSP 新页尚未 seed，已处理：

1. `node _ops/pipeline.mjs seed` → `715 页（新增 3），backlog 0 项`；
2. 3 个新页标 `created / E2 / round 15`：`index.mdx` 58 行、`01-filters.mdx` 315 行、`02-fft.mdx` 323 行；
3. 台账现为 **715 页**：baseline 415 / expanded 27 / verified 47 / polished 189 / created 37。

`rounds[15].commit` 保持 `13ecdc5`：线上构建内容对应这个提交（台账提交只改 `_ops/`）。

## 4. 结论

线上抽检 11/11、随机 404 3/3、服务器两服务 active、`origin/main` 将含本轮内容与台账提交、工作区干净。
第 8 步只需生成 `round-015.result.json` 后 `record`（3 个新页已在台账，不会被跳过），
并更新 `HANDOVER.md` 与 `PROJECT.md` 统计。注意 backlog 已为 0，下一轮选页需先提新候选主题。
