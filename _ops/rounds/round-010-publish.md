# 第 10 轮发布上线记录

- 时间：2026-12-13 20:11（本机，Asia/Shanghai）
- 分支：`kettu/session-c92b70`；发布前本地 `main` 已 `--ff-only` 快进到 `13a5745`
- 命令：`node _ops/pipeline.mjs publish --round _ops/rounds/round-010.json --message "第 10 轮：校验四页事实、扩写 L1 硬件三课、新建测量与仪器栏目并上线"`
- 结果：**退出码 0，已发布**

## 1. publish 内部各段（原样输出）

| 段 | 结果 |
| --- | --- |
| gate | 11 页，错误 0，告警 0（发布前另跑 `gate --strict` 同样 0/0，exit 0） |
| build | `[SUCCESS] Generated static files in "build"`，postbuild 正常（search-index 22647 KB）；`build/**/index.html` = **702** |
| git push | `79e2a41..13a5745  main -> main`（本轮 11 个提交一次推上 GitHub main） |
| deploy | 打包 7.97 MB、上传 1.0 s；服务器 `npm run build` 成功；`publish.sh` 预压缩 1591 个文件 / 162 MB；重载 nginx；自检首页 200；`DEPLOY_OK` |
| 线上抽检（publish 内） | 11 个路径全部 200 |
| 台账回写 | 生成 `rounds[10]`（tasks 11、deployed true、commit 13a5745、live 11 条），提交 `5d67201` |

## 2. 独立复跑（不只看 publish 输出）

### 2.1 线上页面 200 + 正文关键词（14/14 通过）

| 路径 | 状态 | 长度 | 命中关键词 |
| --- | --- | --- | --- |
| /docs/hardware/measurement | 200 | 25075 | 测量与仪器、示波器 |
| /docs/hardware/measurement/01-oscilloscope | 200 | 83545 | ENOB、0.35 |
| /docs/hardware/measurement/02-current-logic | 200 | 81908 | 分流电阻、INA226 |
| /docs/hardware/power-levels | 200 | 92486 | SCEA044、绝对最大 |
| /docs/hardware/boards/stm/f4 | 200 | 251010 | Rev 12、DS8626 |
| /docs/hardware/boards/stm/g4 | 200 | 206564 | TIM20、DS12288 |
| /docs/hardware/boards/esp/esp32-s3 | 200 | 300741 | Table 5-6、1500 mA |
| /docs/course/l1-hardware/02-power | 200 | 115107 | LM1117、TPS5430 |
| /docs/course/l1-hardware/04-pcb-basics | 200 | 96323 | IPC-2221、kicad-cli |
| /docs/course/l1-hardware/05-soldering | 200 | 75450 | SAC305、Sn63Pb37 |
| /docs/hardware | 200 | 29409 | 七个横向专题、测量与仪器 |
| /docs/hardware/no-such-page-round10 | 404 | — | 随机路径按预期 404 |
| /docs/zzz-round10-404 | 404 | — | 随机路径按预期 404 |
| /docs/hardware/measurement/99-nope | 404 | — | 新栏目下随机路径按预期 404 |

sitemap.xml：200，`<loc>` = **702**，与 `docs/` 700 页 + 首页等入口一致。

### 2.2 服务器（SSH 实测，未打印任何凭据）

- `systemctl is-active nginx` → `active`；`systemctl is-active study-admin` → `active`；
  `list-units --state=running` 里 `nginx.service`、`study-admin.service` 均 `loaded active running`。
- `/opt/study-wiki/www` 目录时间戳 20:10（本轮发布时刻）；
  `www/docs/hardware/measurement/index.html` 时间戳 20:04:27，
  `www/docs/hardware/power-levels/index.html` 时间戳 20:04:32；
  新栏目目录 `01-oscilloscope`、`02-current-logic`、`index.html(.gz)` 均在。

### 2.3 Git

- `git status --porcelain` 为空（提交前清 `GIT_CONFIG_*` 后复跑）。
- 发布前 `main` = `13a5745`（`--ff-only` 从 `79e2a41` 快进，12 个第 10 轮提交），
  `git push origin main` 成功：`79e2a41..13a5745`。
- publish 末尾的台账提交 `5d67201` 发生在 push 之后，只在本分支上；本次发布记录提交后
  再次把 `main` 快进到分支头并推送，使 `origin/main` 同时含内容提交与台账提交。

## 3. 台账补漏（重要，交第 8 步）

publish 只更新**已存在**的页面（`if (!p) continue`），本轮 3 个新页（测量与仪器）尚未 seed，
若不管，第 8 步 `record` 会静默丢掉这 3 页。已处理：

1. `node _ops/pipeline.mjs seed` → `700 页（新增 3），backlog 5 项`；
2. 把 3 个新页标 `created / E2 / round 10 / last_edited 2026-12-13`：
   `index.mdx` 55 行、`01-oscilloscope.mdx` 299 行、`02-current-logic.mdx` 289 行；
3. 台账现为 **700 页**：baseline 439 / expanded 15 / verified 28 / polished 190 / created 28。

`rounds[10].commit` 保持 `13a5745`：这是线上所构建内容对应的提交（台账提交只改 `_ops/`）。

## 4. 环境适配（不改变发布结果）

- 本 worktree 的 `_ops/` 里没有 `deploy.py` / `sshlib.py`（凭据只在主工作区）。
  `_ops/deploy.py` 是第 9 轮留下的薄封装：从主工作区 import 原 deploy、只把 `ROOT`
  指到本 worktree；不复制凭据、不改部署逻辑；`git ls-files` 确认未入库。
- `publish` 固定 `git push origin main`，而工作区在 `kettu/session-c92b70` 分支，
  因此发布前在主工作区执行 `git merge --ff-only 13a5745` 快进 `main`（无 merge commit），
  发布后再快进到包含本次发布记录的分支头。未切换本工作区分支。
- 跑 git 前清掉了 `GIT_CONFIG_COUNT` / `GIT_CONFIG_VALUE_0` / `GIT_CONFIG_KEY_0`。
- 凭据未写进任何提交、日志、文档或输出。

## 5. 结论

线上抽检 14/14、服务器两服务 active、`origin/main` 已含本轮内容与台账提交、工作区干净。
交「已发布」，第 8 步只需生成 `round-010.result.json` 后 `record`（3 个新页已在台账，不会被跳过），
并更新 `HANDOVER.md` 与 `PROJECT.md` 统计。
