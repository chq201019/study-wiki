# 第 28 轮发布上线记录

- 时间：2026-12-14 16:38（本机，Asia/Shanghai）
- 分支：`kettu/session-c92b70`；发布前本地 `main` 已 `--ff-only` 快进到 `7e88535`
- 命令：`node _ops/pipeline.mjs publish --round _ops/rounds/round-028.json --message "第 28 轮：校验四页、扩写三课、新建步进电机栏目并上线"`
- 结果：**退出码 0，已发布**（publish 内 7 条抽检瞬时失败，独立复跑全部 200，见 2.1）

## 1. publish 内部各段

| 段 | 结果 |
| --- | --- |
| gate | 11 页，错误 0，告警 0（发布前另跑 `gate --strict` 同样 0/0，exit 0） |
| build | `[SUCCESS]`，postbuild 正常（search-index 27674 KB）；`build/**/index.html` = **756**，docs = **754**（751→754，+3） |
| git push | `9ddf0e9..7e88535  main -> main`（本轮 8 个提交一次推上两个 push URL） |
| deploy | 打包 8.72 MB、上传 0.9 s；服务器构建成功；`publish.sh` 预压缩 1694 文件 / 184 MB；重载 nginx；自检首页 200；`DEPLOY_OK` |
| 线上抽检（publish 内） | 11 条中 4 条 200；`01-six-step`、`c-lang-06-pointer`、`c-lang-07-struct`、`c-lang-08-bit`、`stepper` 首页、`01-driver-microstep`、`hardware` 首页共 7 条报 `IncompleteRead`，len=0 |
| 台账回写 | 生成 `rounds[28]`（tasks 11、deployed true、commit 7e88535、live 11 条），提交 `7e2aeb2` |

7 条失败都是 nginx 重载/预压缩刚结束时的连接层瞬时错误（同一时刻集中出现），不是 404、不是缺页；独立复跑全部 200 且关键词命中，未额外重部署。

## 2. 独立复跑（不只看 publish 输出）

### 2.1 线上页面 200 + 正文关键词（11/11 通过，含 publish 报错的 7 条）

| 路径 | 状态 | 长度 | 命中关键词 |
| --- | --- | --- | --- |
| /docs/course/l2-programming-model/state-machine | 200 | 168603 | 状态机、状态 |
| /docs/course/l3-arduino/02-library | 200 | 94122 | Arduino、库 |
| /docs/course/l6-system/storage | 200 | 90259 | 存储、NVS |
| /docs/hardware/bldc-esc/01-six-step | 200 | 98337 | 六步、换相 |
| /docs/course/l0-basics/c-lang-06-pointer | 200 | 144442 | 指针、字符串 |
| /docs/course/l0-basics/c-lang-07-struct | 200 | 121514 | 结构体、对齐 |
| /docs/course/l0-basics/c-lang-08-bit | 200 | 122043 | 位运算、函数指针 |
| /docs/hardware/stepper | 200 | 31929 | 步进、电机 |
| /docs/hardware/stepper/01-driver-microstep | 200 | 107424 | 细分、驱动 |
| /docs/hardware/stepper/02-motion-stall | 200 | 88550 | 堵转、加减速 |
| /docs/hardware | 200 | 37049 | 二十个横向专题、步进 |

随机路径 404：`/docs/hardware/stepper/zzz-round28-404`、`/docs/course/zzz-round28-404`、
`/docs/no-such-section-r28` 三条全部 404。

sitemap.xml：200，`<loc>` = **756**，与 docs 754 页 + 首页等入口一致。

### 2.2 服务器（SSH 实测，未打印任何凭据）

- `systemctl is-active nginx` → `active`；`systemctl is-active study-admin` → `active`；
  running 列表里两者均 `loaded active running`。
- `/opt/study-wiki/www` 时间戳 16:36（本轮发布时刻）；
  `www/index.html` 16:31:15、`www/docs/hardware/stepper/index.html` 16:29:32、
  `www/docs/course/l0-basics/c-lang-06-pointer/index.html` 16:28:29；
  新栏目目录 `01-driver-microstep`、`02-motion-stall`、`index.html(.gz)` 均在。
- `/tmp/study_publish.log` 末尾为预压缩统计（184M）与「重载 nginx / 自检首页 200」。

### 2.3 Git

- 发布前 `main` = `7e88535`（`--ff-only` 从 `9ddf0e9` 快进，8 个第 28 轮提交），
  `git push origin main` 成功：`9ddf0e9..7e88535`（两个 push URL 均已更新）。
- publish 末尾台账提交 `7e2aeb2` 在 push 之后，只在本分支；本次发布记录提交后再次把
  `main` 快进到分支头并推送，使远端 main 同时含内容提交与台账提交。

## 3. 台账补漏（交第 8 步）

publish 只更新已存在页面（`if (!p) continue`），本轮 3 个步进电机新页尚未 seed，已处理：

1. `node _ops/pipeline.mjs seed` → `754 页（新增 3），backlog 0 项`；
2. 3 个新页标 `created / E2 / round 28`：`index.mdx` 56 行、`01-driver-microstep.mdx` 328 行、`02-motion-stall.mdx` 301 行；
3. 台账现为 **754 页**：baseline 387 / expanded 35 / verified 99 / polished 177 / created 56。

`rounds[28].commit` 保持 `7e88535`：线上构建内容对应这个提交（台账提交只改 `_ops/`）。

## 4. 结论

线上抽检 11/11、随机 404 3/3、服务器两服务 active、远端 main 含本轮内容与台账提交、工作区干净。
第 8 步只需生成 `round-028.result.json` 后 `record`（3 个新页已在台账，不会被跳过），
并更新 `HANDOVER.md` 与 `PROJECT.md` 统计。backlog 仍为 0，下一轮选页需先提新候选主题。
