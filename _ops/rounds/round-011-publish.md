# 第 11 轮发布上线记录

- 时间：2026-12-13 21:51（本机，Asia/Shanghai）
- 分支：`kettu/session-c92b70`；发布前本地 `main` 已 `--ff-only` 快进到 `1af6360`
- 命令：`node _ops/pipeline.mjs publish --round _ops/rounds/round-011.json --message "第 11 轮：校验四页、扩写四课、新建嵌入式 Rust 栏目并上线"`
- 结果：**退出码 0，已发布**（publish 内 3 条抽检瞬时失败，独立复跑全部 200，见 2.1）

## 1. publish 内部各段

| 段 | 结果 |
| --- | --- |
| gate | 13 页，错误 0，告警 0（发布前另跑 `gate --strict` 同样 0/0，exit 0） |
| build | `[SUCCESS]`，postbuild 正常（search-index 22888 KB）；`build/**/index.html` = **705**，docs = **703**（700→703，+3） |
| git push | `f91a937..1af6360  main -> main`（本轮 13 个提交一次推上 GitHub main） |
| deploy | 打包 8.01 MB、上传 1.0 s；服务器构建成功；`publish.sh` 预压缩 1597 文件 / 163 MB；重载 nginx；自检首页 200；`DEPLOY_OK` |
| 线上抽检（publish 内） | 13 条中 10 条 200；`/docs/software/rust-embedded`、`/docs/software`、`/docs/hardware/boards/stm/l4` 各报一次连接错误（`Remote end closed connection` / `IncompleteRead`），len=0 |
| 台账回写 | 生成 `rounds[11]`（tasks 13、deployed true、commit 1af6360、live 13 条），提交 `8bedee8` |

publish 内那 3 条失败发生在 nginx 重载与预压缩刚结束的瞬间，属连接层瞬时错误（不是 404、不是缺页）。独立复跑每条重试 3 次后全部 200 且关键词命中，未做额外重部署。

## 2. 独立复跑（不只看 publish 输出）

### 2.1 线上页面 200 + 正文关键词（13/13 通过，含 publish 报错的 3 条）

| 路径 | 状态 | 长度 | 命中关键词 |
| --- | --- | --- | --- |
| /docs/hardware/boards/esp/wroom-module | 200 | 101311 | N16R16VA、ESP32-S3-WROOM-1 |
| /docs/hardware/boards/mcu/rp2040 | 200 | 135676 | PIO、264 KB |
| /docs/hardware/boards/linux/raspberry-pi | 200 | 103104 | BCM2712、RP1 |
| /docs/hardware/boards/esp/esp32-c3 | 200 | 176373 | RV32IMC、400 KB |
| /docs/course/l1-hardware/03-minimum-system | 200 | 80057 | DTR、自动下载 |
| /docs/chips/stm32/first-project | 200 | 65693 | arm-none-eabi-size、工程目录 |
| /docs/chips/stm32/from-esp32 | 200 | 88407 | 双体系 API 速查表、HAL_GPIO_WritePin |
| /docs/course/l6-system/usb | 200 | 75932 | bMaxPower、枚举 |
| /docs/software/rust-embedded | 200 | 25563 | 嵌入式 Rust、no_std |
| /docs/software/rust-embedded/01-no-std | 200 | 87937 | memory.x、panic_handler |
| /docs/software/rust-embedded/02-embassy | 200 | 126470 | embassy-executor、executor |
| /docs/software | 200 | 27579 | 第四条线、嵌入式 Rust |
| /docs/hardware/boards/stm/l4 | 200 | 228015 | Stop2、L476RG |

随机路径 404：`/docs/software/zzz-round11-404`、`/docs/hardware/zzz-round11-404`、
`/docs/no-such-section-r11` 三条全部 404。

sitemap.xml：200，`<loc>` = **705**，与 docs 703 页 + 首页等入口一致。

### 2.2 服务器（SSH 实测，未打印任何凭据）

- `systemctl is-active nginx` → `active`；`systemctl is-active study-admin` → `active`；
  running 列表里两者均 `loaded active running`。
- `/opt/study-wiki/www` 时间戳 21:50（本轮发布时刻）；
  `www/index.html` 21:45:50、`www/docs/software/index.html` 21:44:30、
  `www/docs/software/rust-embedded/index.html` 21:45:42；
  新栏目目录 `01-no-std`、`02-embassy`、`index.html(.gz)` 均在。
- `/tmp/study_publish.log` 末尾为预压缩统计（163M）与「重载 nginx / 自检首页 200」。

### 2.3 Git

- 发布前 `main` = `1af6360`（`--ff-only` 从 `f91a937` 快进，13 个第 11 轮提交），
  `git push origin main` 成功：`f91a937..1af6360`。
- publish 末尾台账提交 `8bedee8` 在 push 之后，只在本分支；本次发布记录提交后再次把
  `main` 快进到分支头并推送，使 `origin/main` 同时含内容提交与台账提交。

## 3. 台账补漏（交第 8 步）

publish 只更新已存在页面（`if (!p) continue`），本轮 3 个 Rust 新页尚未 seed，已处理：

1. `node _ops/pipeline.mjs seed` → `703 页（新增 3），backlog 4 项`；
2. 3 个新页标 `created / E2 / round 11`：`index.mdx` 57 行、`01-no-std.mdx` 302 行、`02-embassy.mdx` 328 行；
3. 台账现为 **703 页**：baseline 435 / expanded 16 / verified 31 / polished 190 / created 31。

`rounds[11].commit` 保持 `1af6360`：线上构建内容对应这个提交（台账提交只改 `_ops/`）。

## 4. 结论

线上抽检 13/13、随机 404 3/3、服务器两服务 active、`origin/main` 将含本轮内容与台账提交、工作区干净。
第 8 步只需生成 `round-011.result.json` 后 `record`（3 个新页已在台账，不会被跳过），
并更新 `HANDOVER.md` 与 `PROJECT.md` 统计。
