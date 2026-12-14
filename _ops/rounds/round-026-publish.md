# 第 26 轮发布上线记录

- 时间：2026-12-14 14:13（本机，Asia/Shanghai）
- 分支：`kettu/session-c92b70`；发布前本地 `main` 已 `--ff-only` 快进到 `9121c9e`
- 命令（第 1 次）：`node _ops/pipeline.mjs publish --round _ops/rounds/round-026.json --message "第 26 轮：校验四页、扩写两课、新建 NFC 与 RFID 栏目并上线"`
- 命令（第 2 次，补部署）：同上加 `--skip-build`
- 结果：**第 2 次退出码 0，已发布**

## 1. 第 1 次执行：push 后进程挂起，deploy 未启动

- gate：10 页，错误 0，告警 0。
- build：`[SUCCESS]`，`build/**/index.html` = 750，docs = 748（745→748，+3）。
- git push：`9f0f968..9121c9e  main -> main` 成功。
- 之后 publish 进程（node PID 16720）**在 35 分钟内没有任何输出，也没有任何子进程**：
  `python _ops/deploy.py` 从未被启动（server `/opt/study-wiki/www` 仍是上一轮 12:31 的时间戳，
  服务器 `/tmp/study_build.log` 仍是第 25 轮内容）。进程 CPU 时间停在 0.109 s 不再增长。
- 判定为进程挂起（不是构建或部署失败）。处理：
  1. 确认 `git ls-remote origin main` = `9121c9e`，内容提交已安全在远端；
  2. 终止挂起的 job（`job_kill`），确认 node 16720 已消失；
  3. 本地 `build/` 是第 1 次已成功的产物，改用 `publish --skip-build` 只补 deploy，
     避免重复 4 分钟构建。

## 2. 第 2 次执行（--skip-build）各段

| 段 | 结果 |
| --- | --- |
| gate | 10 页，错误 0，告警 0（另跑 `gate --strict` 同样 0/0） |
| build | 跳过（第 1 次已 `[SUCCESS]`，`build/**/index.html` = 750） |
| git push | `Everything up-to-date`（main 仍 `9121c9e`） |
| deploy | 打包 8.63 MB、上传 1.0 s；服务器构建成功；`publish.sh` 预压缩 1682 文件 / 181 MB；重载 nginx；自检首页 200；`DEPLOY_OK` |
| 线上抽检（publish 内） | 10 条中 5 条 200；`partition-ota`、`touch-camera`、`nfc` 首页、`01-reader-antenna`、`hardware` 首页各报一次连接中断 |
| 台账回写 | 生成/更新 `rounds[26]`（tasks 10、deployed true、commit 9121c9e、live 10 条），提交 `9bd1bab` |

publish 内那 5 条失败仍是 nginx 重载刚结束时的连接层瞬时错误；独立复跑全部 200 且关键词命中，未再重部署。

## 3. 独立复跑（不只看 publish 输出）

### 3.1 线上页面 200 + 正文关键词（10/10 通过，含 publish 报错的 5 条）

| 路径 | 状态 | 长度 | 命中关键词 |
| --- | --- | --- | --- |
| /docs/course/l2-programming-model/component-cmake | 200 | 83399 | CMake、组件 |
| /docs/course/l2-programming-model/logging-backtrace | 200 | 76289 | backtrace、日志 |
| /docs/course/l2-programming-model/partition-ota | 200 | 69273 | 分区、OTA |
| /docs/software/ble-mesh/01-provisioning | 200 | 111940 | 配网、provisioning |
| /docs/course/l4-peripherals/gpio | 200 | 105280 | GPIO、上拉 |
| /docs/course/l4-peripherals/touch-camera | 200 | 78982 | 触摸、摄像头 |
| /docs/hardware/nfc | 200 | 31164 | NFC、RFID |
| /docs/hardware/nfc/01-reader-antenna | 200 | 117373 | 天线、读卡器 |
| /docs/hardware/nfc/02-cards-ndef | 200 | 85656 | NDEF、卡片 |
| /docs/hardware | 200 | 35910 | 十八个横向专题、NFC |

随机路径 404：`/docs/hardware/nfc/zzz-round26-404`、`/docs/course/zzz-round26-404`、
`/docs/no-such-section-r26` 三条全部 404。

sitemap.xml：200，`<loc>` = **750**，与 docs 748 页 + 首页等入口一致。

### 3.2 服务器（SSH 实测，未打印任何凭据）

- `systemctl is-active nginx` → `active`；`systemctl is-active study-admin` → `active`；
  running 列表里两者均 `loaded active running`。
- `/opt/study-wiki/www` 时间戳 14:12（本轮发布时刻）；
  `www/index.html` 14:06:46、`www/docs/course/l4-peripherals/gpio/index.html` 14:04:16、
  `www/docs/hardware/nfc/index.html` 14:05:07；
  新栏目目录 `01-reader-antenna`、`02-cards-ndef`、`index.html(.gz)` 均在。
- `/tmp/study_publish.log` 末尾为预压缩统计（181M）与「重载 nginx / 自检首页 200」。

### 3.3 Git

- 第 1 次 push 已把内容提交推上 main：`9f0f968..9121c9e`。
- publish 末尾台账提交 `9bd1bab` 在 push 之后，只在本分支；本次发布记录提交后把
  `main` 快进到分支头并推送，使 `origin/main` 同时含内容提交与台账提交。

## 4. 台账补漏（交第 8 步）

publish 只更新已存在页面（`if (!p) continue`），本轮 3 个 NFC 新页尚未 seed，已处理：

1. `node _ops/pipeline.mjs seed` → `748 页（新增 3），backlog 0 项`；
2. 3 个新页标 `created / E2 / round 26`：`index.mdx` 54 行、`01-reader-antenna.mdx` 300 行、`02-cards-ndef.mdx` 305 行；
3. 台账现为 **748 页**：baseline 390 / expanded 34 / verified 91 / polished 180 / created 53。

`rounds[26].commit` 保持 `9121c9e`：线上构建内容对应这个提交（台账提交只改 `_ops/`）。

## 5. 结论

线上抽检 10/10、随机 404 3/3、服务器两服务 active、`origin/main` 含本轮内容与台账提交、工作区干净。
第 8 步只需生成 `round-026.result.json` 后 `record`（3 个新页已在台账，不会被跳过），
并更新 `HANDOVER.md` 与 `PROJECT.md` 统计。backlog 仍为 0，下一轮选页需先提新候选主题。
