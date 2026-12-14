# 第 24 轮发布上线记录

- 时间：2026-12-14 11:42（本机，Asia/Shanghai）
- 分支：`kettu/session-c92b70`；发布前本地 `main` 已 `--ff-only` 快进到 `c6f5de4`
- 命令：`node _ops/pipeline.mjs publish --round _ops/rounds/round-024.json --message "第 24 轮：校验四页、扩写三课、新建 Matter 与 Thread 栏目并上线"`
- 结果：**退出码 0，已发布**（publish 内 3 条抽检瞬时失败，独立复跑全部 200，见 2.1）

## 1. publish 内部各段

| 段 | 结果 |
| --- | --- |
| gate | 11 页，错误 0，告警 0（发布前另跑 `gate --strict` 同样 0/0，exit 0） |
| build | `[SUCCESS]`，postbuild 正常（search-index 26649 KB）；`build/**/index.html` = **744**，docs = **742**（739→742，+3） |
| git push | `522fb30..c6f5de4  main -> main`（本轮 8 个提交一次推上 GitHub main） |
| deploy | 打包 8.56 MB、上传 1.0 s；服务器构建成功；`publish.sh` 预压缩 1671 文件 / 179 MB；重载 nginx；自检首页 200；`DEPLOY_OK` |
| 线上抽检（publish 内） | 11 条中 8 条 200；`/docs/software/cpp/chrono`（78578 bytes）、`/docs/software/cpp/build-03`（97158 bytes）、`/docs/software/matter-thread`（0 bytes）各报一次 `IncompleteRead`，len=0 |
| 台账回写 | 生成 `rounds[24]`（tasks 11、deployed true、commit c6f5de4、live 11 条），提交 `00a2e99` |

三条失败都是 nginx 重载/预压缩刚结束时的连接层瞬时错误，不是 404、不是缺页；独立复跑全部 200 且关键词命中，未额外重部署。

## 2. 独立复跑（不只看 publish 输出）

### 2.1 线上页面 200 + 正文关键词（11/11 通过，含 publish 报错的 3 条）

| 路径 | 状态 | 长度 | 命中关键词 |
| --- | --- | --- | --- |
| /docs/software/cpp/chrono | 200 | 131913 | chrono、时钟 |
| /docs/software/cpp/type-traits-in-practice | 200 | 136756 | 类型萃取、type_traits |
| /docs/software/cpp/templates-04 | 200 | 133972 | CRTP、模板 |
| /docs/hardware/emc-testing/01-precompliance | 200 | 104083 | 预兼容、EMC |
| /docs/software/cpp/build-03 | 200 | 94072 | sanitizer、警告 |
| /docs/software/cpp/advanced-01 | 200 | 133348 | 异常安全、noexcept |
| /docs/software/cpp/advanced-03 | 200 | 115686 | 对象布局、vtable |
| /docs/software/matter-thread | 200 | 26693 | Matter、Thread |
| /docs/software/matter-thread/01-thread | 200 | 78767 | Thread、IPv6 |
| /docs/software/matter-thread/02-matter | 200 | 77733 | Matter、配网 |
| /docs/software | 200 | 32171 | Matter、嵌入式 |

随机路径 404：`/docs/software/matter-thread/zzz-round24-404`、`/docs/hardware/zzz-round24-404`、
`/docs/no-such-section-r24` 三条全部 404。

sitemap.xml：200，`<loc>` = **744**，与 docs 742 页 + 首页等入口一致。

### 2.2 服务器（SSH 实测，未打印任何凭据）

- `systemctl is-active nginx` → `active`；`systemctl is-active study-admin` → `active`；
  running 列表里两者均 `loaded active running`。
- `/opt/study-wiki/www` 时间戳 11:41（本轮发布时刻）；
  `www/index.html` 11:36:05、`www/docs/software/matter-thread/index.html` 11:35:31、
  `www/docs/software/cpp/build-03/index.html` 11:35:14；
  新栏目目录 `01-thread`、`02-matter`、`index.html(.gz)` 均在。
- `/tmp/study_publish.log` 末尾为预压缩统计（179M）与「重载 nginx / 自检首页 200」。

### 2.3 Git

- 发布前 `main` = `c6f5de4`（`--ff-only` 从 `522fb30` 快进，8 个第 24 轮提交），
  `git push origin main` 成功：`522fb30..c6f5de4`。
- publish 末尾台账提交 `00a2e99` 在 push 之后，只在本分支；本次发布记录提交后再次把
  `main` 快进到分支头并推送，使 `origin/main` 同时含内容提交与台账提交。

## 3. 台账补漏（交第 8 步）

publish 只更新已存在页面（`if (!p) continue`），本轮 3 个 Matter/Thread 新页尚未 seed，已处理：

1. `node _ops/pipeline.mjs seed` → `742 页（新增 3），backlog 0 项`；
2. 3 个新页标 `created / E2 / round 24`：`index.mdx` 67 行、`01-thread.mdx` 356 行、`02-matter.mdx` 327 行；
3. 台账现为 **742 页**：baseline 394 / expanded 35 / verified 83 / polished 181 / created 49。

`rounds[24].commit` 保持 `c6f5de4`：线上构建内容对应这个提交（台账提交只改 `_ops/`）。

## 4. 结论

线上抽检 11/11、随机 404 3/3、服务器两服务 active、`origin/main` 将含本轮内容与台账提交、工作区干净。
第 8 步只需生成 `round-024.result.json` 后 `record`（3 个新页已在台账，不会被跳过），
并更新 `HANDOVER.md` 与 `PROJECT.md` 统计。backlog 仍为 0，下一轮选页需先提新候选主题。
