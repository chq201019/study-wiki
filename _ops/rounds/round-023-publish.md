# 第 23 轮发布上线记录

- 时间：2026-12-14 10:04（本机，Asia/Shanghai）
- 分支：`kettu/session-c92b70`；发布前本地 `main` 已 `--ff-only` 快进到 `ad5005b`
- 命令：`node _ops/pipeline.mjs publish --round _ops/rounds/round-023.json --message "第 23 轮：校验四页、扩写三课、新建 EMC 测试与整改栏目并上线"`
- 结果：**退出码 0，已发布**（publish 内 3 条抽检瞬时失败，独立复跑全部 200，见 2.1）

## 1. publish 内部各段

| 段 | 结果 |
| --- | --- |
| gate | 11 页，错误 0，告警 0（发布前另跑 `gate --strict` 同样 0/0，exit 0） |
| build | `[SUCCESS]`，postbuild 正常（search-index 26330 KB）；`build/**/index.html` = **741**，docs = **739**（736→739，+3） |
| git push | `b0d27b4..ad5005b  main -> main`（本轮 7 个提交一次推上 GitHub main） |
| deploy | 打包 8.52 MB、上传 0.5 s；服务器构建成功；`publish.sh` 预压缩 1665 文件 / 178 MB；重载 nginx；自检首页 200；`DEPLOY_OK` |
| 线上抽检（publish 内） | 11 条中 8 条 200；`/docs/hardware/isolated-power/01-flyback`（60151 bytes）、`/docs/software/cpp/chrono`（85730 bytes）、`/docs/hardware`（15889 bytes）各报一次 `IncompleteRead`，len=0 |
| 台账回写 | 生成 `rounds[23]`（tasks 11、deployed true、commit ad5005b、live 11 条），提交 `dfe3613` |

三条失败都是 nginx 重载/预压缩刚结束时的连接层瞬时错误，不是 404、不是缺页；独立复跑全部 200 且关键词命中，未额外重部署。

## 2. 独立复跑（不只看 publish 输出）

### 2.1 线上页面 200 + 正文关键词（11/11 通过，含 publish 报错的 3 条）

| 路径 | 状态 | 长度 | 命中关键词 |
| --- | --- | --- | --- |
| /docs/hardware/isolated-power/01-flyback | 200 | 105503 | 反激、变压器 |
| /docs/hardware/isolated-power/02-isolation-safety | 200 | 89909 | 隔离、安规 |
| /docs/hardware/linux/tcp-ip | 200 | 73743 | TCP、拥塞 |
| /docs/hardware/linux/ebpf | 200 | 73955 | eBPF、BPF |
| /docs/software/cpp/chrono | 200 | 128981 | chrono、时钟 |
| /docs/software/cpp/type-traits-in-practice | 200 | 135450 | 类型萃取、type_traits |
| /docs/software/cpp/templates-04 | 200 | 133546 | CRTP、模板 |
| /docs/hardware/emc-testing | 200 | 31987 | EMC、整改 |
| /docs/hardware/emc-testing/01-precompliance | 200 | 103733 | 预兼容、EMC |
| /docs/hardware/emc-testing/02-fix-cases | 200 | 112322 | 整改、案例 |
| /docs/hardware | 200 | 35314 | 十七个横向专题、EMC |

随机路径 404：`/docs/hardware/emc-testing/zzz-round23-404`、`/docs/software/zzz-round23-404`、
`/docs/no-such-section-r23` 三条全部 404。

sitemap.xml：200，`<loc>` = **741**，与 docs 739 页 + 首页等入口一致。

### 2.2 服务器（SSH 实测，未打印任何凭据）

- `systemctl is-active nginx` → `active`；`systemctl is-active study-admin` → `active`；
  running 列表里两者均 `loaded active running`。
- `/opt/study-wiki/www` 时间戳 10:03（本轮发布时刻）；
  `www/index.html` 09:58:10、`www/docs/hardware/emc-testing/index.html` 09:55:55、
  `www/docs/software/cpp/chrono/index.html` 09:57:18；
  新栏目目录 `01-precompliance`、`02-fix-cases`、`index.html(.gz)` 均在。
- `/tmp/study_publish.log` 末尾为预压缩统计（178M）与「重载 nginx / 自检首页 200」。

### 2.3 Git

- 发布前 `main` = `ad5005b`（`--ff-only` 从 `b0d27b4` 快进，7 个第 23 轮提交），
  `git push origin main` 成功：`b0d27b4..ad5005b`。
- publish 末尾台账提交 `dfe3613` 在 push 之后，只在本分支；本次发布记录提交后再次把
  `main` 快进到分支头并推送，使 `origin/main` 同时含内容提交与台账提交。

## 3. 台账补漏（交第 8 步）

publish 只更新已存在页面（`if (!p) continue`），本轮 3 个 EMC 新页尚未 seed，已处理：

1. `node _ops/pipeline.mjs seed` → `739 页（新增 3），backlog 0 项`；
2. 3 个新页标 `created / E2 / round 23`：`index.mdx` 64 行、`01-precompliance.mdx` 315 行、`02-fix-cases.mdx` 314 行；
3. 台账现为 **739 页**：baseline 394 / expanded 35 / verified 79 / polished 184 / created 47。

`rounds[23].commit` 保持 `ad5005b`：线上构建内容对应这个提交（台账提交只改 `_ops/`）。

## 4. 结论

线上抽检 11/11、随机 404 3/3、服务器两服务 active、`origin/main` 将含本轮内容与台账提交、工作区干净。
第 8 步只需生成 `round-023.result.json` 后 `record`（3 个新页已在台账，不会被跳过），
并更新 `HANDOVER.md` 与 `PROJECT.md` 统计。backlog 仍为 0，下一轮选页需先提新候选主题。
