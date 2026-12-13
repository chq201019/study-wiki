# 第 14 轮发布上线记录

- 时间：2026-12-14 02:07（本机，Asia/Shanghai）
- 分支：`kettu/session-c92b70`；发布前本地 `main` 已 `--ff-only` 快进到 `8c642e9`
- 命令：`node _ops/pipeline.mjs publish --round _ops/rounds/round-014.json --message "第 14 轮：校验四页、扩写三课、新建 CAN 上层协议栏目并上线"`
- 结果：**退出码 0，已发布**（publish 内 3 条抽检瞬时失败，独立复跑全部 200，见 2.1）

## 1. publish 内部各段

| 段 | 结果 |
| --- | --- |
| gate | 11 页，错误 0，告警 0（发布前另跑 `gate --strict` 同样 0/0，exit 0） |
| build | `[SUCCESS]`，postbuild 正常（search-index 23761 KB）；`build/**/index.html` = **714**，docs = **712**（709→712，+3） |
| git push | `5bdbbeb..8c642e9  main -> main`（本轮 11 个提交一次推上 GitHub main） |
| deploy | 打包 8.14 MB、上传 1.0 s；服务器构建成功；`publish.sh` 预压缩 1615 文件 / 167 MB；重载 nginx；自检首页 200；`DEPLOY_OK` |
| 线上抽检（publish 内） | 11 条中 8 条 200；`/docs/hardware/bms/02-fuel-gauge-balancing`（IncompleteRead 71768 bytes）、`/docs/course/l5-wireless/esp-mesh-now`（14555 bytes）、`/docs/course/l6-system/gui-lvgl`（31446 bytes）各报一次连接中断，len=0 |
| 台账回写 | 生成 `rounds[14]`（tasks 11、deployed true、commit 8c642e9、live 11 条），提交 `2f60152` |

三条失败都是 nginx 重载/预压缩刚结束时的连接层瞬时错误，不是 404、不是缺页；独立复跑全部 200 且关键词命中，未额外重部署。

## 2. 独立复跑（不只看 publish 输出）

### 2.1 线上页面 200 + 正文关键词（11/11 通过，含 publish 报错的 3 条）

| 路径 | 状态 | 长度 | 命中关键词 |
| --- | --- | --- | --- |
| /docs/course/l1-hardware/02-power | 200 | 115390 | LM1117、TPS5430 |
| /docs/hardware/bms/01-protection | 200 | 95969 | 过放、MOS |
| /docs/hardware/bms/02-fuel-gauge-balancing | 200 | 97966 | 电量计、SOC |
| /docs/hardware/boards/mcu/arduino-uno | 200 | 78810 | ATmega328P、Uno |
| /docs/course/l5-wireless/esp-mesh-now | 200 | 106950 | ESP-NOW、MESH |
| /docs/course/l6-system/gui-lvgl | 200 | 117192 | LVGL、lv_ |
| /docs/hardware/linux/sockets | 200 | 145883 | epoll、socket |
| /docs/hardware/canopen-lin | 200 | 27015 | CANopen、LIN |
| /docs/hardware/canopen-lin/01-canopen | 200 | 102429 | SDO、NMT |
| /docs/hardware/canopen-lin/02-lin | 200 | 92175 | 调度表、LIN |
| /docs/hardware | 200 | 31151 | 十个横向专题、CANopen |

随机路径 404：`/docs/hardware/canopen-lin/zzz-round14-404`、`/docs/course/zzz-round14-404`、
`/docs/no-such-section-r14` 三条全部 404。

sitemap.xml：200，`<loc>` = **714**，与 docs 712 页 + 首页等入口一致。

### 2.2 服务器（SSH 实测，未打印任何凭据）

- `systemctl is-active nginx` → `active`；`systemctl is-active study-admin` → `active`；
  running 列表里两者均 `loaded active running`。
- `/opt/study-wiki/www` 时间戳 02:06（本轮发布时刻）；
  `www/index.html` 02:01:19、`www/docs/course/l6-system/gui-lvgl/index.html` 01:58:58、
  `www/docs/hardware/canopen-lin/index.html` 01:59:16；
  新栏目目录 `01-canopen`、`02-lin`、`index.html(.gz)` 均在。
- `/tmp/study_publish.log` 末尾为预压缩统计（167M）与「重载 nginx / 自检首页 200」。

### 2.3 Git

- 发布前 `main` = `8c642e9`（`--ff-only` 从 `5bdbbeb` 快进，11 个第 14 轮提交，含 `_ops/PIPELINE.md` 规则更新），
  `git push origin main` 成功：`5bdbbeb..8c642e9`。
- publish 末尾台账提交 `2f60152` 在 push 之后，只在本分支；本次发布记录提交后再次把
  `main` 快进到分支头并推送，使 `origin/main` 同时含内容提交与台账提交。

## 3. 台账补漏（交第 8 步）

publish 只更新已存在页面（`if (!p) continue`），本轮 3 个 CAN 上层协议新页尚未 seed，已处理：

1. `node _ops/pipeline.mjs seed` → `712 页（新增 3），backlog 1 项`；
2. 3 个新页标 `created / E2 / round 14`：`index.mdx` 50 行、`01-canopen.mdx` 320 行、`02-lin.mdx` 303 行；
3. 台账现为 **712 页**：baseline 422 / expanded 24 / verified 43 / polished 189 / created 34。

`rounds[14].commit` 保持 `8c642e9`：线上构建内容对应这个提交（台账提交只改 `_ops/`）。

## 4. 结论

线上抽检 11/11、随机 404 3/3、服务器两服务 active、`origin/main` 将含本轮内容与台账提交、工作区干净。
第 8 步只需生成 `round-014.result.json` 后 `record`（3 个新页已在台账，不会被跳过），
并更新 `HANDOVER.md` 与 `PROJECT.md` 统计。
