# 第 22 轮发布上线记录

- 时间：2026-12-14 09:08（本机，Asia/Shanghai）
- 分支：`kettu/session-c92b70`；发布前本地 `main` 已 `--ff-only` 快进到 `a560a34`
- 命令：`node _ops/pipeline.mjs publish --round _ops/rounds/round-022.json --message "第 22 轮：校验四页、扩写三课、新建隔离电源栏目并上线"`
- 结果：**退出码 0，已发布**（publish 内 3 条抽检瞬时失败，独立复跑全部 200，见 2.1）

## 1. publish 内部各段

| 段 | 结果 |
| --- | --- |
| gate | 11 页，错误 0，告警 0（发布前另跑 `gate --strict` 同样 0/0，exit 0） |
| build | `[SUCCESS]`，postbuild 正常（search-index 26058 KB）；`build/**/index.html` = **738**，docs = **736**（733→736，+3） |
| git push | `245ffab..a560a34  main -> main`（本轮 7 个提交一次推上 GitHub main） |
| deploy | 打包 8.48 MB、上传 1.1 s；服务器构建成功；`publish.sh` 预压缩 1659 文件 / 177 MB；重载 nginx；自检首页 200；`DEPLOY_OK` |
| 线上抽检（publish 内） | 11 条中 8 条 200；`/docs/software/architecture/01-layers`（13663 bytes）、`/docs/chips/stm32/pool-allocator`（111027 bytes）、`/docs/hardware/linux/tcp-ip`（86757 bytes）各报一次 `IncompleteRead`，len=0 |
| 台账回写 | 生成 `rounds[22]`（tasks 11、deployed true、commit a560a34、live 11 条），提交 `858cd53` |

三条失败都是 nginx 重载/预压缩刚结束时的连接层瞬时错误，不是 404、不是缺页；独立复跑全部 200 且关键词命中，未额外重部署。

## 2. 独立复跑（不只看 publish 输出）

### 2.1 线上页面 200 + 正文关键词（11/11 通过，含 publish 报错的 3 条）

| 路径 | 状态 | 长度 | 命中关键词 |
| --- | --- | --- | --- |
| /docs/software/architecture/01-layers | 200 | 130151 | 分层、接口 |
| /docs/software/architecture/02-events-state | 200 | 110618 | 状态机、事件 |
| /docs/chips/stm32/link-script | 200 | 76455 | 链接脚本、.ld |
| /docs/chips/stm32/pool-allocator | 200 | 123222 | 分配、固定块池 |
| /docs/hardware/linux/tcp-ip | 200 | 73340 | TCP、拥塞 |
| /docs/hardware/linux/ebpf | 200 | 73909 | eBPF、BPF |
| /docs/hardware/linux/secrets | 200 | 89342 | 密钥、加密 |
| /docs/hardware/isolated-power | 200 | 32087 | 隔离、反激 |
| /docs/hardware/isolated-power/01-flyback | 200 | 104046 | 反激、变压器 |
| /docs/hardware/isolated-power/02-isolation-safety | 200 | 89292 | 隔离、安规 |
| /docs/hardware | 200 | 34723 | 十六个横向专题、隔离 |

随机路径 404：`/docs/hardware/isolated-power/zzz-round22-404`、`/docs/chips/zzz-round22-404`、
`/docs/no-such-section-r22` 三条全部 404。

sitemap.xml：200，`<loc>` = **738**，与 docs 736 页 + 首页等入口一致。

### 2.2 服务器（SSH 实测，未打印任何凭据）

- `systemctl is-active nginx` → `active`；`systemctl is-active study-admin` → `active`；
  running 列表里两者均 `loaded active running`。
- `/opt/study-wiki/www` 时间戳 09:06（本轮发布时刻）；
  `www/index.html` 09:01:43、`www/docs/hardware/isolated-power/index.html` 08:59:37、
  `www/docs/hardware/linux/tcp-ip/index.html` 08:59:51；
  新栏目目录 `01-flyback`、`02-isolation-safety`、`index.html(.gz)` 均在。
- `/tmp/study_publish.log` 末尾为预压缩统计（177M）与「重载 nginx / 自检首页 200」。

### 2.3 Git

- 发布前 `main` = `a560a34`（`--ff-only` 从 `245ffab` 快进，7 个第 22 轮提交），
  `git push origin main` 成功：`245ffab..a560a34`。
- publish 末尾台账提交 `858cd53` 在 push 之后，只在本分支；本次发布记录提交后再次把
  `main` 快进到分支头并推送，使 `origin/main` 同时含内容提交与台账提交。

## 3. 台账补漏（交第 8 步）

publish 只更新已存在页面（`if (!p) continue`），本轮 3 个隔离电源新页尚未 seed，已处理：

1. `node _ops/pipeline.mjs seed` → `736 页（新增 3），backlog 0 项`；
2. 3 个新页标 `created / E2 / round 22`：`index.mdx` 61 行、`01-flyback.mdx` 362 行、`02-isolation-safety.mdx` 391 行；
3. 台账现为 **736 页**：baseline 396 / expanded 34 / verified 75 / polished 185 / created 46。

`rounds[22].commit` 保持 `a560a34`：线上构建内容对应这个提交（台账提交只改 `_ops/`）。

## 4. 结论

线上抽检 11/11、随机 404 3/3、服务器两服务 active、`origin/main` 将含本轮内容与台账提交、工作区干净。
第 8 步只需生成 `round-022.result.json` 后 `record`（3 个新页已在台账，不会被跳过），
并更新 `HANDOVER.md` 与 `PROJECT.md` 统计。backlog 仍为 0，下一轮选页需先提新候选主题。
