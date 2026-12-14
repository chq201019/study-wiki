# 第 27 轮发布上线记录

- 时间：2026-12-14 15:19（本机，Asia/Shanghai）
- 分支：`kettu/session-c92b70`；发布前本地 `main` 已 `--ff-only` 快进到 `0087e15`
- 命令：`node _ops/pipeline.mjs publish --round _ops/rounds/round-027.json --message "第 27 轮：校验四页、扩写三课、新建无刷电机栏目并上线"`
- 结果：**退出码 0，已发布**（publish 内 2 条抽检瞬时失败，独立复跑全部 200，见 2.1）

## 1. publish 内部各段

| 段 | 结果 |
| --- | --- |
| gate | 11 页，错误 0，告警 0（发布前另跑 `gate --strict` 同样 0/0，exit 0） |
| build | `[SUCCESS]`，postbuild 正常（search-index 27397 KB）；`build/**/index.html` = **753**，docs = **751**（748→751，+3） |
| git push | `d01701f..0087e15  main -> main`（本轮 8 个提交一次推上两个 push URL） |
| deploy | 打包 8.68 MB、上传 1.0 s；服务器构建成功；`publish.sh` 预压缩 1688 文件 / 182 MB；重载 nginx；自检首页 200；`DEPLOY_OK` |
| 线上抽检（publish 内） | 11 条中 9 条 200；`/docs/course/l2-programming-model/state-machine`（89364 bytes）、`/docs/hardware/bldc-esc/01-six-step`（82637 bytes）各报一次 `IncompleteRead`，len=0 |
| 台账回写 | 生成 `rounds[27]`（tasks 11、deployed true、commit 0087e15、live 11 条），提交 `1469ffe` |

两条失败都是 nginx 重载/预压缩刚结束时的连接层瞬时错误，不是 404、不是缺页；独立复跑全部 200 且关键词命中，未额外重部署。本轮 deploy 正常启动，未复现上一轮的进程挂起。

## 2. 独立复跑（不只看 publish 输出）

### 2.1 线上页面 200 + 正文关键词（11/11 通过，含 publish 报错的 2 条）

| 路径 | 状态 | 长度 | 命中关键词 |
| --- | --- | --- | --- |
| /docs/course/l4-peripherals/gpio | 200 | 105662 | GPIO、上拉 |
| /docs/course/l4-peripherals/touch-camera | 200 | 79186 | 触摸、摄像头 |
| /docs/hardware/nfc/01-reader-antenna | 200 | 118033 | 天线、读卡器 |
| /docs/hardware/nfc/02-cards-ndef | 200 | 86612 | NDEF、卡片 |
| /docs/course/l2-programming-model/state-machine | 200 | 168536 | 状态机、状态 |
| /docs/course/l3-arduino/02-library | 200 | 91814 | Arduino、库 |
| /docs/course/l6-system/storage | 200 | 89485 | 存储、NVS |
| /docs/hardware/bldc-esc | 200 | 32302 | 无刷、换相 |
| /docs/hardware/bldc-esc/01-six-step | 200 | 96781 | 六步、换相 |
| /docs/hardware/bldc-esc/02-esc-hardware | 200 | 98309 | 电调、ESC |
| /docs/hardware | 200 | 36479 | 十九个横向专题、无刷 |

随机路径 404：`/docs/hardware/bldc-esc/zzz-round27-404`、`/docs/course/zzz-round27-404`、
`/docs/no-such-section-r27` 三条全部 404。

sitemap.xml：200，`<loc>` = **753**，与 docs 751 页 + 首页等入口一致。

### 2.2 服务器（SSH 实测，未打印任何凭据）

- `systemctl is-active nginx` → `active`；`systemctl is-active study-admin` → `active`；
  running 列表里两者均 `loaded active running`。
- `/opt/study-wiki/www` 时间戳 15:18（本轮发布时刻）；
  `www/index.html` 15:12:57、`www/docs/hardware/bldc-esc/index.html` 15:10:31、
  `www/docs/course/l2-programming-model/state-machine/index.html` 15:10:23；
  新栏目目录 `01-six-step`、`02-esc-hardware`、`index.html(.gz)` 均在。
- `/tmp/study_publish.log` 末尾为预压缩统计（182M）与「重载 nginx / 自检首页 200」。

### 2.3 Git

- 发布前 `main` = `0087e15`（`--ff-only` 从 `d01701f` 快进，8 个第 27 轮提交），
  `git push origin main` 成功：`d01701f..0087e15`（origin 的两个 push URL 均已更新）。
- publish 末尾台账提交 `1469ffe` 在 push 之后，只在本分支；本次发布记录提交后再次把
  `main` 快进到分支头并推送，使远端 main 同时含内容提交与台账提交。

## 3. 台账补漏（交第 8 步）

publish 只更新已存在页面（`if (!p) continue`），本轮 3 个无刷电机新页尚未 seed，已处理：

1. `node _ops/pipeline.mjs seed` → `751 页（新增 3），backlog 0 项`；
2. 3 个新页标 `created / E2 / round 27`：`index.mdx` 65 行、`01-six-step.mdx` 333 行、`02-esc-hardware.mdx` 354 行；
3. 台账现为 **751 页**：baseline 389 / expanded 35 / verified 95 / polished 178 / created 54。

`rounds[27].commit` 保持 `0087e15`：线上构建内容对应这个提交（台账提交只改 `_ops/`）。

## 4. 结论

线上抽检 11/11、随机 404 3/3、服务器两服务 active、远端 main 含本轮内容与台账提交、工作区干净。
第 8 步只需生成 `round-027.result.json` 后 `record`（3 个新页已在台账，不会被跳过），
并更新 `HANDOVER.md` 与 `PROJECT.md` 统计。backlog 仍为 0，下一轮选页需先提新候选主题。
