# 第 25 轮发布上线记录

- 时间：2026-12-14 12:38（本机，Asia/Shanghai）
- 分支：`kettu/session-c92b70`；发布前本地 `main` 已 `--ff-only` 快进到 `beb87d4`
- 命令：`node _ops/pipeline.mjs publish --round _ops/rounds/round-025.json --message "第 25 轮：校验四页、扩写三课、新建 BLE Mesh 栏目并上线"`
- 结果：**退出码 0，已发布**（publish 内 2 条抽检瞬时失败，独立复跑全部 200，见 2.1）

## 1. publish 内部各段

| 段 | 结果 |
| --- | --- |
| gate | 11 页，错误 0，告警 0（发布前另跑 `gate --strict` 同样 0/0，exit 0） |
| build | `[SUCCESS]`，postbuild 正常（search-index 26916 KB）；`build/**/index.html` = **747**，docs = **745**（742→745，+3） |
| git push | `ca6b837..beb87d4  main -> main`（本轮 7 个提交一次推上 GitHub main） |
| deploy | 打包 8.60 MB、上传 1.1 s；服务器构建成功；`publish.sh` 预压缩 1677 文件 / 180 MB；重载 nginx；自检首页 200；`DEPLOY_OK` |
| 线上抽检（publish 内） | 11 条中 9 条 200；`/docs/software/cpp/advanced-03`（78622 bytes）、`/docs/software`（39909 bytes）各报一次 `IncompleteRead`，len=0 |
| 台账回写 | 生成 `rounds[25]`（tasks 11、deployed true、commit beb87d4、live 11 条），提交 `4b160e9` |

两条失败都是 nginx 重载/预压缩刚结束时的连接层瞬时错误，不是 404、不是缺页；独立复跑全部 200 且关键词命中，未额外重部署。

## 2. 独立复跑（不只看 publish 输出）

### 2.1 线上页面 200 + 正文关键词（11/11 通过，含 publish 报错的 2 条）

| 路径 | 状态 | 长度 | 命中关键词 |
| --- | --- | --- | --- |
| /docs/software/cpp/build-03 | 200 | 94320 | sanitizer、警告 |
| /docs/software/cpp/advanced-01 | 200 | 133891 | 异常安全、noexcept |
| /docs/software/cpp/advanced-03 | 200 | 116241 | 对象布局、vtable |
| /docs/software/matter-thread/01-thread | 200 | 79828 | Thread、IPv6 |
| /docs/course/l2-programming-model/component-cmake | 200 | 83055 | CMake、组件 |
| /docs/course/l2-programming-model/logging-backtrace | 200 | 74444 | backtrace、日志 |
| /docs/course/l2-programming-model/partition-ota | 200 | 68152 | 分区、OTA |
| /docs/software/ble-mesh | 200 | 27322 | Mesh、BLE |
| /docs/software/ble-mesh/01-provisioning | 200 | 109871 | 配网、provisioning |
| /docs/software/ble-mesh/02-models | 200 | 94270 | 模型、Model |
| /docs/software | 200 | 32830 | Mesh、嵌入式 |

随机路径 404：`/docs/software/ble-mesh/zzz-round25-404`、`/docs/course/zzz-round25-404`、
`/docs/no-such-section-r25` 三条全部 404。

sitemap.xml：200，`<loc>` = **747**，与 docs 745 页 + 首页等入口一致。

### 2.2 服务器（SSH 实测，未打印任何凭据）

- `systemctl is-active nginx` → `active`；`systemctl is-active study-admin` → `active`；
  running 列表里两者均 `loaded active running`。
- `/opt/study-wiki/www` 时间戳 12:37（本轮发布时刻）；
  `www/index.html` 12:31:41、`www/docs/software/ble-mesh/index.html` 12:30:12、
  `www/docs/software/cpp/advanced-03/index.html` 12:30:45；
  新栏目目录 `01-provisioning`、`02-models`、`index.html(.gz)` 均在。
- `/tmp/study_publish.log` 末尾为预压缩统计（180M）与「重载 nginx / 自检首页 200」。

### 2.3 Git

- 发布前 `main` = `beb87d4`（`--ff-only` 从 `ca6b837` 快进，7 个第 25 轮提交），
  `git push origin main` 成功：`ca6b837..beb87d4`。
- publish 末尾台账提交 `4b160e9` 在 push 之后，只在本分支；本次发布记录提交后再次把
  `main` 快进到分支头并推送，使 `origin/main` 同时含内容提交与台账提交。

## 3. 台账补漏（交第 8 步）

publish 只更新已存在页面（`if (!p) continue`），本轮 3 个 BLE Mesh 新页尚未 seed，已处理：

1. `node _ops/pipeline.mjs seed` → `745 页（新增 3），backlog 0 项`；
2. 3 个新页标 `created / E2 / round 25`：`index.mdx` 72 行、`01-provisioning.mdx` 402 行、`02-models.mdx` 370 行；
3. 台账现为 **745 页**：baseline 391 / expanded 35 / verified 87 / polished 181 / created 51。

`rounds[25].commit` 保持 `beb87d4`：线上构建内容对应这个提交（台账提交只改 `_ops/`）。

## 4. 结论

线上抽检 11/11、随机 404 3/3、服务器两服务 active、`origin/main` 将含本轮内容与台账提交、工作区干净。
第 8 步只需生成 `round-025.result.json` 后 `record`（3 个新页已在台账，不会被跳过），
并更新 `HANDOVER.md` 与 `PROJECT.md` 统计。backlog 仍为 0，下一轮选页需先提新候选主题。
