# 第 29 轮发布上线记录

- 时间：2026-12-14 17:42（本机，Asia/Shanghai）
- 分支：`kettu/session-c92b70`；发布前本地 `main` 已 `--ff-only` 快进到 `fc42279`
- 命令：`node _ops/pipeline.mjs publish --round _ops/rounds/round-029.json --message "第 29 轮：校验四页、扩写三课、新建模拟前端栏目并上线"`
- 结果：**退出码 0，已发布**（publish 内 4 条抽检瞬时失败，独立复跑全部 200，见 2.1）

## 1. publish 内部各段

| 段 | 结果 |
| --- | --- |
| gate | 11 页，错误 0，告警 0（发布前另跑 `gate --strict` 同样 0/0，exit 0） |
| build | `[SUCCESS]`，postbuild 正常（search-index 27962 KB）；`build/**/index.html` = **759**，docs = **757**（754→757，+3） |
| git push | `7aaafb8..fc42279  main -> main`（本轮 7 个提交一次推上两个 push URL） |
| deploy | 打包 8.77 MB、上传 1.2 s；服务器构建成功；`publish.sh` 预压缩 1700 文件 / 185 MB；重载 nginx；自检首页 200；`DEPLOY_OK` |
| 线上抽检（publish 内） | 11 条中 7 条 200；`c-lang-08-bit`、`usb-cdc`、`analog-frontend` 首页、`hardware` 首页共 4 条报连接中断（`IncompleteRead` / `Remote end closed`），len=0 |
| 台账回写 | 生成 `rounds[29]`（tasks 11、deployed true、commit fc42279、live 11 条），提交 `ad69c45` |

4 条失败都是 nginx 重载/预压缩刚结束时的连接层瞬时错误，不是 404、不是缺页；独立复跑全部 200 且关键词命中，未额外重部署。

## 2. 独立复跑（不只看 publish 输出）

### 2.1 线上页面 200 + 正文关键词（11/11 通过，含 publish 报错的 4 条）

| 路径 | 状态 | 长度 | 命中关键词 |
| --- | --- | --- | --- |
| /docs/course/l0-basics/c-lang-06-pointer | 200 | 145397 | 指针、字符串 |
| /docs/course/l0-basics/c-lang-07-struct | 200 | 122080 | 结构体、对齐 |
| /docs/course/l0-basics/c-lang-08-bit | 200 | 122339 | 位运算、函数指针 |
| /docs/hardware/stepper/01-driver-microstep | 200 | 108453 | 细分、驱动 |
| /docs/chips/stm32/usb-cdc | 200 | 100214 | USB、CDC |
| /docs/chips/stm32/flash-eeprom | 200 | 123686 | Flash、EEPROM |
| /docs/chips/stm32/can | 200 | 114914 | CAN、报文 |
| /docs/hardware/analog-frontend | 200 | 33700 | 模拟、前端 |
| /docs/hardware/analog-frontend/01-bridge-rtd-tc | 200 | 96495 | RTD、电桥 |
| /docs/hardware/analog-frontend/02-4-20ma-isolation | 200 | 77490 | 4-20、隔离 |
| /docs/hardware | 200 | 37659 | 二十一个横向专题、模拟 |

随机路径 404：`/docs/hardware/analog-frontend/zzz-round29-404`、`/docs/chips/zzz-round29-404`、
`/docs/no-such-section-r29` 三条全部 404。

sitemap.xml：200，`<loc>` = **759**，与 docs 757 页 + 首页等入口一致。

### 2.2 服务器（SSH 实测，未打印任何凭据）

- `systemctl is-active nginx` → `active`；`systemctl is-active study-admin` → `active`；
  running 列表里两者均 `loaded active running`。
- `/opt/study-wiki/www` 时间戳 17:40（本轮发布时刻）；
  `www/index.html` 17:35:06、`www/docs/hardware/analog-frontend/index.html` 17:32:29、
  `www/docs/chips/stm32/usb-cdc/index.html` 17:32:15；
  新栏目目录 `01-bridge-rtd-tc`、`02-4-20ma-isolation`、`index.html(.gz)` 均在。
- `/tmp/study_publish.log` 末尾为预压缩统计（185M）与「重载 nginx / 自检首页 200」。

### 2.3 Git

- 发布前 `main` = `fc42279`（`--ff-only` 从 `7aaafb8` 快进，7 个第 29 轮提交），
  `git push origin main` 成功：`7aaafb8..fc42279`（两个 push URL 均已更新）。
- publish 末尾台账提交 `ad69c45` 在 push 之后，只在本分支；本次发布记录提交后再次把
  `main` 快进到分支头并推送，使远端 main 同时含内容提交与台账提交。

## 3. 台账补漏（交第 8 步）

publish 只更新已存在页面（`if (!p) continue`），本轮 3 个模拟前端新页尚未 seed，已处理：

1. `node _ops/pipeline.mjs seed` → `757 页（新增 3），backlog 0 项`；
2. 3 个新页标 `created / E2 / round 29`：`index.mdx` 54 行、`01-bridge-rtd-tc.mdx` 338 行、`02-4-20ma-isolation.mdx` 300 行；
3. 台账现为 **757 页**：baseline 387 / expanded 35 / verified 103 / polished 174 / created 58。

`rounds[29].commit` 保持 `fc42279`：线上构建内容对应这个提交（台账提交只改 `_ops/`）。

## 4. 结论

线上抽检 11/11、随机 404 3/3、服务器两服务 active、远端 main 含本轮内容与台账提交、工作区干净。
第 8 步只需生成 `round-029.result.json` 后 `record`（3 个新页已在台账，不会被跳过），
并更新 `HANDOVER.md` 与 `PROJECT.md` 统计。backlog 仍为 0，下一轮选页需先提新候选主题。
