# 第 20 轮发布上线记录

- 时间：2026-12-14 07:31（本机，Asia/Shanghai）
- 分支：`kettu/session-c92b70`；发布前本地 `main` 已 `--ff-only` 快进到 `7e284f9`
- 命令：`node _ops/pipeline.mjs publish --round _ops/rounds/round-020.json --message "第 20 轮：校验四页、扩写三课、新建音频编解码器栏目并上线"`
- 结果：**第 3 次执行退出码 0，已发布**（前两次失败都是本步自己留在工作区的临时验证脚本导致，内容与产物未受影响，见 §5）

## 1. publish 内部各段（最终成功的一次）

| 段 | 结果 |
| --- | --- |
| gate | 11 页，错误 0，告警 0（发布前另跑 `gate --strict` 同样 0/0，exit 0） |
| build | `[SUCCESS]`，postbuild 正常（search-index 25536 KB）；`build/**/index.html` = **732**，docs = **730**（727→730，+3） |
| git push | `57fa204..7e284f9  main -> main`（本轮 8 个提交一次推上 GitHub main） |
| deploy | 打包 8.39 MB、上传 1.0 s；服务器构建成功；`publish.sh` 预压缩 1649 文件 / 174 MB；重载 nginx；自检首页 200；`DEPLOY_OK` |
| 线上抽检（publish 内） | 11 个路径全部 200，无连接错误 |
| 台账回写 | 生成 `rounds[20]`（tasks 11、deployed true、commit 7e284f9、live 11 条），提交 `9332aa6` |

## 2. 独立复跑（不只看 publish 输出）

### 2.1 线上页面 200 + 正文关键词（11/11 通过）

| 路径 | 状态 | 长度 | 命中关键词 |
| --- | --- | --- | --- |
| /docs/hardware/esp-basics/32-i2c-deep | 200 | 104559 | I2C、时钟延展 |
| /docs/hardware/esp-basics/33-uart-deep | 200 | 105333 | UART、DMA |
| /docs/hardware/esp-basics/34-spi-deep | 200 | 80624 | SPI、CPOL |
| /docs/hardware/automotive-power/01-transients | 200 | 84831 | load dump、瞬态 |
| /docs/course/l4-peripherals/i2c-spi-uart | 200 | 114048 | I2C、SPI |
| /docs/course/l4-peripherals/adc-dac | 200 | 111676 | ADC、DAC |
| /docs/course/l4-peripherals/bus-timing | 200 | 71872 | 时序、建立时间 |
| /docs/hardware/audio-codec | 200 | 32948 | 音频、codec |
| /docs/hardware/audio-codec/01-codec-chip | 200 | 114676 | codec、I2S |
| /docs/hardware/audio-codec/02-codec-driver | 200 | 89771 | ASoC、ESP-ADF |
| /docs/hardware | 200 | 34126 | 十五个横向专题、音频 |

随机路径 404：`/docs/hardware/audio-codec/zzz-round20-404`、`/docs/course/zzz-round20-404`、
`/docs/no-such-section-r20` 三条全部 404。

sitemap.xml：200，`<loc>` = **732**，与 docs 730 页 + 首页等入口一致。

### 2.2 服务器（SSH 实测，未打印任何凭据）

- `systemctl is-active nginx` → `active`；`systemctl is-active study-admin` → `active`；
  running 列表里两者均 `loaded active running`。
- `/opt/study-wiki/www` 时间戳 07:30（本轮发布时刻）；
  `www/index.html` 07:25:33、`www/docs/course/l4-peripherals/adc-dac/index.html` 07:23:03、
  `www/docs/hardware/audio-codec/index.html` 07:23:10；
  新栏目目录 `01-codec-chip`、`02-codec-driver`、`index.html(.gz)` 均在。
- `/tmp/study_publish.log` 末尾为预压缩统计（174M）与「重载 nginx / 自检首页 200」。

### 2.3 Git

- 发布前 `main` = `7e284f9`（`--ff-only` 从 `57fa204` 快进，8 个第 20 轮提交），
  `git push origin main` 成功：`57fa204..7e284f9`。
- publish 末尾台账提交 `9332aa6` 在 push 之后，只在本分支；本次发布记录提交后再次把
  `main` 快进到分支头并推送，使 `origin/main` 同时含内容提交与台账提交。

## 3. 台账补漏（交第 8 步）

publish 只更新已存在页面（`if (!p) continue`），本轮 3 个音频 codec 新页尚未 seed，已处理：

1. `node _ops/pipeline.mjs seed` → `730 页（新增 3），backlog 0 项`；
2. 3 个新页标 `created / E2 / round 20`：`index.mdx` 59 行、`01-codec-chip.mdx` 326 行、`02-codec-driver.mdx` 312 行；
3. 台账现为 **730 页**：baseline 401 / expanded 32 / verified 67 / polished 186 / created 44。

`rounds[20].commit` 保持 `7e284f9`：线上构建内容对应这个提交（台账提交只改 `_ops/`）。

## 4. 结论

线上抽检 11/11、随机 404 3/3、服务器两服务 active、`origin/main` 将含本轮内容与台账提交、工作区干净。
第 8 步只需生成 `round-020.result.json` 后 `record`（3 个新页已在台账，不会被跳过），
并更新 `HANDOVER.md` 与 `PROJECT.md` 统计。backlog 仍为 0，下一轮选页需先提新候选主题。

## 5. 前两次失败复盘（本步操作失误，非内容/构建问题）

1. 第 1 次：把线上抽检脚本写进了 `build/_verify-round20.mjs`，Docusaurus 清 `build/` 时
   因该文件残留报 `ENOTEMPTY: directory not empty, rmdir '...\build'`，构建失败退出码 1。
   处理：删除脚本与整个 `build/` 目录后重跑。
2. 第 2 次：把脚本移到仓库根 `_verify-round20.mjs`，publish 的 `git add` 不含根目录文件，
   但 `git status` 非空 → 尝试 `git commit` 失败（nothing added to commit），退出码 1。
   处理：把脚本移到仓库外 `D:\项目\study_wiki-worktrees\_verify-round20.mjs`，工作区干净后重跑。
3. 第 3 次：gate / build / push / deploy / 抽检全部成功，退出码 0。

两次失败都发生在 build 或 commit 阶段，**没有 push、没有部署、没有产生半成品提交**；
重跑时 main 仍指向 `7e284f9`，内容与首次完全一致。
