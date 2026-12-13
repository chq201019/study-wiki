# 第 17 轮发布上线记录

- 时间：2026-12-14 05:05（本机，Asia/Shanghai）
- 分支：`kettu/session-c92b70`；发布前本地 `main` 已 `--ff-only` 快进到 `b601438`
- 命令：`node _ops/pipeline.mjs publish --round _ops/rounds/round-017.json --message "第 17 轮：校验四页、扩写三课、新建定位与 GNSS 栏目并上线"`
- 结果：**退出码 0，已发布**（publish 内 2 条抽检瞬时失败，独立复跑全部 200，见 2.1）

## 1. publish 内部各段

| 段 | 结果 |
| --- | --- |
| gate | 11 页，错误 0，告警 0（发布前另跑 `gate --strict` 同样 0/0，exit 0） |
| build | `[SUCCESS]`，postbuild 正常（search-index 24624 KB）；`build/**/index.html` = **723**，docs = **721**（718→721，+3） |
| git push | `557fd47..b601438  main -> main`（本轮 7 个提交一次推上 GitHub main） |
| deploy | 打包 8.26 MB、上传 0.9 s；服务器构建成功；`publish.sh` 预压缩 1633 文件 / 171 MB；重载 nginx；自检首页 200；`DEPLOY_OK` |
| 线上抽检（publish 内） | 11 条中 9 条 200；`/docs/hardware/gnss/02-nmea-ubx`（IncompleteRead 103353 bytes）、`/docs/hardware`（27292 bytes）各报一次连接中断，len=0 |
| 台账回写 | 生成 `rounds[17]`（tasks 11、deployed true、commit b601438、live 11 条），提交 `92a1875` |

两条失败都是 nginx 重载/预压缩刚结束时的连接层瞬时错误，不是 404、不是缺页；独立复跑全部 200 且关键词命中，未额外重部署。

## 2. 独立复跑（不只看 publish 输出）

### 2.1 线上页面 200 + 正文关键词（11/11 通过，含 publish 报错的 2 条）

| 路径 | 状态 | 长度 | 命中关键词 |
| --- | --- | --- | --- |
| /docs/hardware/ethernet/01-phy-rmii | 200 | 101170 | RMII、PHY |
| /docs/hardware/ethernet/02-magnetics-poe | 200 | 68154 | PoE、变压器 |
| /docs/hardware/esp-basics/35-adc-esp | 200 | 109304 | ADC1、衰减 |
| /docs/hardware/esp-basics/02-choose-board | 200 | 63947 | 选型、ESP32-S3 |
| /docs/course/l5-wireless/lwip | 200 | 152897 | lwIP、socket |
| /docs/course/l5-wireless/ble | 200 | 83561 | BLE、GATT |
| /docs/course/l5-wireless/wifi | 200 | 105456 | Wi-Fi、esp_wifi |
| /docs/hardware/gnss | 200 | 30056 | GNSS、NMEA |
| /docs/hardware/gnss/01-module-antenna | 200 | 75510 | 天线、GNSS |
| /docs/hardware/gnss/02-nmea-ubx | 200 | 103292 | NMEA、UBX |
| /docs/hardware | 200 | 32305 | 十二个横向专题、GNSS |

随机路径 404：`/docs/hardware/gnss/zzz-round17-404`、`/docs/course/zzz-round17-404`、
`/docs/no-such-section-r17` 三条全部 404。

sitemap.xml：200，`<loc>` = **723**，与 docs 721 页 + 首页等入口一致。

### 2.2 服务器（SSH 实测，未打印任何凭据）

- `systemctl is-active nginx` → `active`；`systemctl is-active study-admin` → `active`；
  running 列表里两者均 `loaded active running`。
- `/opt/study-wiki/www` 时间戳 05:04（本轮发布时刻）；
  `www/index.html` 04:59:17、`www/docs/course/l5-wireless/lwip/index.html` 04:56:54、
  `www/docs/hardware/gnss/index.html` 04:57:21；
  新栏目目录 `01-module-antenna`、`02-nmea-ubx`、`index.html(.gz)` 均在。
- `/tmp/study_publish.log` 末尾为预压缩统计（171M）与「重载 nginx / 自检首页 200」。

### 2.3 Git

- 发布前 `main` = `b601438`（`--ff-only` 从 `557fd47` 快进，7 个第 17 轮提交，含补合 E1 分支的 merge），
  `git push origin main` 成功：`557fd47..b601438`。
- publish 末尾台账提交 `92a1875` 在 push 之后，只在本分支；本次发布记录提交后再次把
  `main` 快进到分支头并推送，使 `origin/main` 同时含内容提交与台账提交。

## 3. 台账补漏（交第 8 步）

publish 只更新已存在页面（`if (!p) continue`），本轮 3 个 GNSS 新页尚未 seed，已处理：

1. `node _ops/pipeline.mjs seed` → `721 页（新增 3），backlog 0 项`；
2. 3 个新页标 `created / E2 / round 17`：`index.mdx` 61 行、`01-module-antenna.mdx` 313 行、`02-nmea-ubx.mdx` 322 行；
3. 台账现为 **721 页**：baseline 408 / expanded 30 / verified 55 / polished 188 / created 40。

`rounds[17].commit` 保持 `b601438`：线上构建内容对应这个提交（台账提交只改 `_ops/`）。

## 4. 结论

线上抽检 11/11、随机 404 3/3、服务器两服务 active、`origin/main` 将含本轮内容与台账提交、工作区干净。
第 8 步只需生成 `round-017.result.json` 后 `record`（3 个新页已在台账，不会被跳过），
并更新 `HANDOVER.md` 与 `PROJECT.md` 统计。backlog 仍为 0，下一轮选页需先提新候选主题。
