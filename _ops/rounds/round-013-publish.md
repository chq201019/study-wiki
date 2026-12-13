# 第 13 轮发布上线记录

- 时间：2026-12-14 00:52（本机，Asia/Shanghai）
- 分支：`kettu/session-c92b70`；发布前本地 `main` 已 `--ff-only` 快进到 `792f69a`
- 命令：`node _ops/pipeline.mjs publish --round _ops/rounds/round-013.json --message "第 13 轮：校验四页、扩写三课、新建电池管理与 BMS 栏目并上线"`
- 结果：**退出码 0，已发布**（publish 内 2 条抽检瞬时失败，独立复跑全部 200，见 2.1）

## 1. publish 内部各段

| 段 | 结果 |
| --- | --- |
| gate | 11 页，错误 0，告警 0（发布前另跑 `gate --strict` 同样 0/0，exit 0） |
| build | `[SUCCESS]`，postbuild 正常（search-index 23489 KB）；`build/**/index.html` = **711**，docs = **709**（706→709，+3） |
| git push | `56ea1f1..792f69a  main -> main`（本轮 10 个提交一次推上 GitHub main） |
| deploy | 打包 8.10 MB、上传 1.0 s；服务器构建成功；`publish.sh` 预压缩 1609 文件 / 166 MB；重载 nginx；自检首页 200；`DEPLOY_OK` |
| 线上抽检（publish 内） | 11 条中 9 条 200；`/docs/course/l6-system/power`、`/docs/hardware` 各报一次 `IncompleteRead(0 bytes)`，len=0 |
| 台账回写 | 生成 `rounds[13]`（tasks 11、deployed true、commit 792f69a、live 11 条），提交 `0f2c293` |

两条失败都是 nginx 重载/预压缩刚结束时的连接层瞬时错误，不是 404、不是缺页；独立复跑全部 200 且关键词命中，未额外重部署。

## 2. 独立复跑（不只看 publish 输出）

### 2.1 线上页面 200 + 正文关键词（11/11 通过，含 publish 报错的 2 条）

| 路径 | 状态 | 长度 | 命中关键词 |
| --- | --- | --- | --- |
| /docs/hardware/measurement/02-current-logic | 200 | 82982 | INA226、分流电阻 |
| /docs/hardware/thermal/01-junction-temperature | 200 | 75468 | θJA、热阻 |
| /docs/hardware/thermal/02-cooling-and-measurement | 200 | 73298 | 导热、散热器 |
| /docs/hardware/boards/esp/esp32-classic | 200 | 179870 | WROOM、霍尔 |
| /docs/hardware/esp-basics/35-adc-esp | 200 | 108828 | ADC1、衰减 |
| /docs/hardware/esp-basics/38-wifi-deep | 200 | 97162 | Wi-Fi、esp_wifi |
| /docs/course/l6-system/power | 200 | 93419 | tickless、续航 |
| /docs/hardware/bms | 200 | 26183 | 电池管理、均衡 |
| /docs/hardware/bms/01-protection | 200 | 95245 | 过放、MOS |
| /docs/hardware/bms/02-fuel-gauge-balancing | 200 | 92861 | 电量计、SOC |
| /docs/hardware | 200 | 30554 | 九个横向专题、电池管理 |

随机路径 404：`/docs/hardware/bms/zzz-round13-404`、`/docs/course/zzz-round13-404`、
`/docs/no-such-section-r13` 三条全部 404。

sitemap.xml：200，`<loc>` = **711**，与 docs 709 页 + 首页等入口一致。

### 2.2 服务器（SSH 实测，未打印任何凭据）

- `systemctl is-active nginx` → `active`；`systemctl is-active study-admin` → `active`；
  running 列表里两者均 `loaded active running`。
- `/opt/study-wiki/www` 时间戳 00:51（本轮发布时刻）；
  `www/index.html` 00:46:17、`www/docs/course/l6-system/power/index.html` 00:44:02、
  `www/docs/hardware/bms/index.html` 00:44:06；
  新栏目目录 `01-protection`、`02-fuel-gauge-balancing`、`index.html(.gz)` 均在。
- `/tmp/study_publish.log` 末尾为预压缩统计（166M）与「重载 nginx / 自检首页 200」。

### 2.3 Git

- 发布前 `main` = `792f69a`（`--ff-only` 从 `56ea1f1` 快进，10 个第 13 轮提交），
  `git push origin main` 成功：`56ea1f1..792f69a`。
- publish 末尾台账提交 `0f2c293` 在 push 之后，只在本分支；本次发布记录提交后再次把
  `main` 快进到分支头并推送，使 `origin/main` 同时含内容提交与台账提交。

## 3. 台账补漏（交第 8 步）

publish 只更新已存在页面（`if (!p) continue`），本轮 3 个 BMS 新页尚未 seed，已处理：

1. `node _ops/pipeline.mjs seed` → `709 页（新增 3），backlog 2 项`；
2. 3 个新页标 `created / E2 / round 13`：`index.mdx` 55 行、`01-protection.mdx` 303 行、`02-fuel-gauge-balancing.mdx` 300 行；
3. 台账现为 **709 页**：baseline 426 / expanded 22 / verified 39 / polished 189 / created 33。

`rounds[13].commit` 保持 `792f69a`：线上构建内容对应这个提交（台账提交只改 `_ops/`）。

## 4. 结论

线上抽检 11/11、随机 404 3/3、服务器两服务 active、`origin/main` 将含本轮内容与台账提交、工作区干净。
第 8 步只需生成 `round-013.result.json` 后 `record`（3 个新页已在台账，不会被跳过），
并更新 `HANDOVER.md` 与 `PROJECT.md` 统计。
