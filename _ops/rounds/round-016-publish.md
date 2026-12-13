# 第 16 轮发布上线记录

- 时间：2026-12-14 04:14（本机，Asia/Shanghai）
- 分支：`kettu/session-c92b70`；发布前本地 `main` 已 `--ff-only` 快进到 `a39d436`
- 命令：`node _ops/pipeline.mjs publish --round _ops/rounds/round-016.json --message "第 16 轮：校验四页、扩写三课、新建以太网硬件栏目并上线"`
- 结果：**退出码 0，已发布**（publish 内 3 条抽检瞬时失败，独立复跑全部 200，见 2.1）

## 1. publish 内部各段

| 段 | 结果 |
| --- | --- |
| gate | 11 页，错误 0，告警 0（发布前另跑 `gate --strict` 同样 0/0，exit 0） |
| build | `[SUCCESS]`，postbuild 正常（search-index 24360 KB）；`build/**/index.html` = **720**，docs = **718**（715→718，+3） |
| git push | `0554857..a39d436  main -> main`（本轮 7 个提交一次推上 GitHub main） |
| deploy | 打包 8.22 MB、上传 1.0 s；服务器构建成功；`publish.sh` 预压缩 1627 文件 / 170 MB；重载 nginx；自检首页 200；`DEPLOY_OK` |
| 线上抽检（publish 内） | 11 条中 8 条 200；`/docs/hardware/audio-i2s`（IncompleteRead 90960 bytes）、`/docs/course/l7-engineering/project-template`（34672 bytes）、`/docs/hardware/ethernet/01-phy-rmii`（112967 bytes）各报一次连接中断，len=0 |
| 台账回写 | 生成 `rounds[16]`（tasks 11、deployed true、commit a39d436、live 11 条），提交 `3bbb30b` |

三条失败都是 nginx 重载/预压缩刚结束时的连接层瞬时错误，不是 404、不是缺页；独立复跑全部 200 且关键词命中，未额外重部署。

## 2. 独立复跑（不只看 publish 输出）

### 2.1 线上页面 200 + 正文关键词（11/11 通过，含 publish 报错的 3 条）

| 路径 | 状态 | 长度 | 命中关键词 |
| --- | --- | --- | --- |
| /docs/hardware/boards/esp/devkitc-1 | 200 | 93743 | DevKitC、GPIO |
| /docs/hardware/audio-i2s | 200 | 80547 | I2S、采样率 |
| /docs/hardware/i2c-addresses | 200 | 96155 | 0x、地址 |
| /docs/hardware/canopen-lin/02-lin | 200 | 93420 | LIN、调度表 |
| /docs/course/l7-engineering/profiling | 200 | 93742 | perf、剖析 |
| /docs/course/l7-engineering/project-template | 200 | 100347 | Kconfig、目录 |
| /docs/reference/porting | 200 | 87079 | 移植、HAL |
| /docs/hardware/ethernet | 200 | 30319 | 以太网、PHY |
| /docs/hardware/ethernet/01-phy-rmii | 200 | 100583 | RMII、PHY |
| /docs/hardware/ethernet/02-magnetics-poe | 200 | 66920 | PoE、变压器 |
| /docs/hardware | 200 | 31732 | 十一个横向专题、以太网 |

随机路径 404：`/docs/hardware/ethernet/zzz-round16-404`、`/docs/course/zzz-round16-404`、
`/docs/no-such-section-r16` 三条全部 404。

sitemap.xml：200，`<loc>` = **720**，与 docs 718 页 + 首页等入口一致。

### 2.2 服务器（SSH 实测，未打印任何凭据）

- `systemctl is-active nginx` → `active`；`systemctl is-active study-admin` → `active`；
  running 列表里两者均 `loaded active running`。
- `/opt/study-wiki/www` 时间戳 04:12（本轮发布时刻）；
  `www/index.html` 04:07:40、`www/docs/course/l7-engineering/project-template/index.html` 04:05:26、
  `www/docs/hardware/ethernet/index.html` 04:05:49；
  新栏目目录 `01-phy-rmii`、`02-magnetics-poe`、`index.html(.gz)` 均在。
- `/tmp/study_publish.log` 末尾为预压缩统计（170M）与「重载 nginx / 自检首页 200」。

### 2.3 Git

- 发布前 `main` = `a39d436`（`--ff-only` 从 `0554857` 快进，7 个第 16 轮提交），
  `git push origin main` 成功：`0554857..a39d436`。
- publish 末尾台账提交 `3bbb30b` 在 push 之后，只在本分支；本次发布记录提交后再次把
  `main` 快进到分支头并推送，使 `origin/main` 同时含内容提交与台账提交。

## 3. 台账补漏（交第 8 步）

publish 只更新已存在页面（`if (!p) continue`），本轮 3 个以太网新页尚未 seed，已处理：

1. `node _ops/pipeline.mjs seed` → `718 页（新增 3），backlog 0 项`；
2. 3 个新页标 `created / E2 / round 16`：`index.mdx` 61 行、`01-phy-rmii.mdx` 319 行、`02-magnetics-poe.mdx` 302 行；
3. 台账现为 **718 页**：baseline 410 / expanded 29 / verified 51 / polished 189 / created 39。

`rounds[16].commit` 保持 `a39d436`：线上构建内容对应这个提交（台账提交只改 `_ops/`）。

## 4. 结论

线上抽检 11/11、随机 404 3/3、服务器两服务 active、`origin/main` 将含本轮内容与台账提交、工作区干净。
第 8 步只需生成 `round-016.result.json` 后 `record`（3 个新页已在台账，不会被跳过），
并更新 `HANDOVER.md` 与 `PROJECT.md` 统计。backlog 仍为 0，下一轮选页需先提新候选主题。
