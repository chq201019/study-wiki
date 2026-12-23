---
title: "深化：BLE GATT/GAP 连接与通知最小可复现构建：证据、命令与回归——网络出口、代理与离线回退"
description: "网络出口、代理与离线回退：围绕「BLE GATT/GAP 连接与通知最小可复现构建：证据、命令与回归」补充 BLE GATT/GAP 连接与通知的失败假设复盘、跨工具对照、弱网/并发注入与回归证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "AI辅助调试", "ble-gatt", "topic/ble"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d05-ai-debugging/r05-011-min-repro-ble-gatt.md"
sources:
  - "Bluetooth SIG 规范页 · https://www.bluetooth.com/specifications/specs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF NimBLE GATT 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF Connect SDK 文档 · https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-C6 蓝牙文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# BLE GATT/GAP 连接与通知最小可复现构建：证据、命令与回归——网络出口、代理与离线回退

「深化：BLE GATT/GAP 连接与通知最小可复现构建：证据、命令与回归——网络出口、代理与离线回退」不假设读者已记住手册细节，因此把对象「BLE GATT/GAP 连接与通知」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-deepen-011）。本页按最小可复现构建组织：验收命令为 `bluetoothctl`，通过标准为「列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志（补充：见「深化：BLE GATT/GAP 连接与通知最小可复现构建：证据、命令与回归——网络出口、代理与离线回退」）。」，核验日期 2026-12-16；算例口径种子 6125 示例：帧长 13 B、CRC16=0x8FDD、RSSI -60 dBm、退避 1 s、输入约 845 token/输出约 485 token（示例单价折算 USD 0.000836）。

## 对象、参数与验收锚点：深化：BLE GATT/GAP…（D05-deepen-011）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | BLE GATT/GAP 连接与通知 · 记录 D05-deepen-011 |
| 主题焦点 | 网络出口、代理与离线回退：围绕「BLE GATT/GAP 连接与通知最小可复现构建：证据、命令与回归」补充 BLE GATT/GAP 连接与通知的失败假设复盘、跨工具对照、弱网/并发注入与回归证据 · 记录 D05-deepen-011 |
| 关键参数/锚点 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31… · 记录 D05-deepen-011 |
| 寄存器/环境/约束 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03… · 记录 D05-deepen-011 |
| 主验证命令 | `bluetoothctl` · 记录 D05-deepen-011 |
| 验收指标 | 列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。· 记录 D05-deepen-011 |
| 适用版本/核验日期 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4；核验日期：2026-12-16 · 记录 D05-deepen-011 |

## 协议字段与现象速查：深化：BLE GATT/GAP 连接与通知…（D05-deepen-011）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4 | 页面对象 BLE GATT（D05-deepen-011） |
| 关键参数与范围 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | nRF52840 32 MHz HFXO 晶振、32.768 kHz LFXO、ANT 50 Ω 匹配、DEC1–DEC6 去耦、SWDIO/SWCLK、复位 nRESET | 按板级设计与数据手册检查 |
| 常用命令 | bluetoothctl ; btmon -w ble.btsnoop ; btmgmt info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms ; W (15320) bt: supervision timeout, reason=0x08 ; E (8120) bt_gatt: ATT error 0x0D… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 6125 示例：帧长 13 B、CRC16=0x8FDD、RSSI -60 dBm、退避 1 s、输入约 845 token/输出约 485 token（示例单价折算 USD 0.000836） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | bt-sig；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-deepen-011 的版本、链接与复查周期 |

## 事实与参数记录（D05-deepen-011）

- **事实 1：** ATT_MTU 默认 23 字节（ATT 头 3 字节，默认通知有效载荷约 20 字节），可通过 Exchange MTU 协商至最大 517 字节。（D05-deepen-011）
- **事实 2：** BLE 经典广播 PDU 载荷 37 字节 = AdvA 6 字节 + AdvData 31 字节；扩展广播由 BLE 5 扩展链路支持。（D05-deepen-011）
- **事实 3：** CCCD（UUID 0x2902）写 0x0001 使能通知，写 0x0002 使能指示；指示需要 ATT 确认，通知不需要。（D05-deepen-011）
- **事实 4：** 连接参数必须满足 supervision_timeout > (1 + slave_latency) × connection_interval × 2，例如 interval=30 ms、latency=4 时 timeout 应 >300 ms。（D05-deepen-011）
- **事实 5：** nRF52840 支持 BLE 5（2 Mbps PHY、LE 长包 251 字节）与 802.15.4；ESP32-C3/S3 支持 BLE 5；ESP32-C6 支持 BLE 5 与 802.15.4。（D05-deepen-011）
- **事实 6：** 最小复现应同时固定硬件版本、固件 commit、SDK 版本、配置项、网络环境与输入数据五要素。（D05-deepen-011）
- **事实 7：** 把复现步骤压缩成单条可执行命令或脚本，任何人工前置步骤都会降低复现率。（D05-deepen-011）
- **事实 8：** 一次只保留一个变量（信道/SSID/断网时间/负载），去掉与故障无关的业务逻辑。（D05-deepen-011）
- **事实 9：** 记录复现率（如 10 次中 7 次）比「有时出现」更可验收，目标 ≥80%。（D05-deepen-011）
- **事实 10：** 种子 6125 示例：帧长 13 B、CRC16=0x8FDD、RSSI -60 dBm、退避 1 s、输入约 845 token/输出约 485 token（示例单价折算 USD 0.000836）（D05-deepen-011）

## 场景拆解与工程边界：深化：BLE GATT/GAP…（D05-deepen-011）

面向 BLE GATT/GAP 连接与通知的「深化：BLE GATT/GAP 连接与通知最小可复现构建：证据、命令与回归——网络出口、代理与离线回退」（D05-deepen-011）：先列最小可复现构建的输入/输出与判定阈值，再运行 `bluetoothctl` 对照结果。（记录 S6125-1093/1） 执行顺序采用单变量：先记录基线 `bluetoothctl`，再改一个配置/字段，再复跑并对比差异；失败假设逐条记录。（记录 S6125-1093/2）

检查 D05-deepen-011 时不要漏掉：CCCD 没有写入或写入了错误句柄；把它对应到编号 S6125-1093 的命令输出。复核 D05-deepen-011 时逐字确认：复现依赖手工步骤或特定手机/路由器环境，换人即失效（S6125-1093）。现场核对项（D05-deepen-011）：写 run.sh：烧录指定 commit → 按固定顺序上电 → 等待固定秒数 → 采集日志/抓包，同时保留 S6125-1093 的原始输出。

结合 BLE GATT/GAP 连接与通知的现场条件，连续运行 ≥10 次统计复现率，低于 80% 时继续收敛变量；在 D05-deepen-011 中以 `bluetoothctl` 复验并登记 S6125-1093。在执行记录中补充：ATT_MTU 默认 23 字节（ATT 头 3 字节，默认通知有效载荷约 20 字节），可通过 Exchange MTU 协商至最大 517 字节。（D05-deepen-011），并由 D05-deepen-011 的验收清单核对（S6125-1093）。示例值核对行（D05-deepen-011 / S6125-1093）：13 B、CRC16=0x8FDD、-60 dBm、退避 1 s、token 845/485、费用 USD 0.000836。

事实依据来自 Bluetooth SIG 规范页与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节（补充：见「深化：BLE GATT/GAP 连接与通知最小可复现构建：证据、命令与回归——网络出口、代理与离线回退」）。（记录 S6125-1093/3） 复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新。（记录 S6125-1093/4）

复核 D05-deepen-011 时逐字确认：CCCD（UUID 0x2902）写 0x0001 使能通知，写 0x0002 使能指示；指示需要 ATT 确认，通知不需要。（D05-deepen-011）（S6125-1093）。执行最小可复现构建时注意：nRF52840 支持 BLE 5（2 Mbps PHY、LE 长包 251 字节）与 802.15.4；ESP32-C3/S3 支持 BLE 5；ESP32-C6 支持 BLE 5 与 802.15.4。（D05-deepen-011）；最终由 D05-deepen-011 的清单核验（S6125-1093）。在 D05-deepen-011 的核查（编号 S6125-1093）中，把复现步骤压缩成单条可执行命令或脚本，任何人工前置步骤都会降低复现率。（D05-deepen-011）。编号 S6125-1093（D05-deepen-011）的算例条件：CRC16=0x8FDD，帧长 13 B，信号 -60 dBm，重试退避 1 s，预算 845+485 token（USD 0.000836）。

本页 D05-deepen-011 的讨论边界限定在 BLE GATT/GAP 连接与通知：不做无关 refactor，只围绕最小可复现构建收集可验证证据，种子 6125 示例：帧长 13 B、CRC16=0x8FDD、RSSI -60 dBm、退避 1 s、输入约 845 token/输出约 485 token（示例单价折算 USD 0.000836）。（记录 S6125-1093/5） 本页 S6125-1093 复算样例：0x8FDD（CRC16）、13 B 载荷、-60 dBm、1 s、845/485 token、USD 0.000836，记录于 D05-deepen-011。关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写（补充：见「深化：BLE GATT/GAP 连接与通知最小可复现构建：证据、命令与回归——网络出口、代理与离线回退」）。（记录 S6125-1093/6）

在 D05-deepen-011 的证据表中补一行：记录复现率（如 10 次中 7 次）比「有时出现」更可验收，目标 ≥80%。（D05-deepen-011）（编号 S6125-1093）。面向 BLE GATT/GAP 连接与通知的交叉验证：ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节，与 S6125-1093 对应的日志/抓包时间窗一并归档（D05-deepen-011）。在 D05-deepen-011 的证据表中补一行：连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE）（编号 S6125-1093）。

## 交付要点（8 条）（D05-deepen-011）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `bluetoothctl` 的退出码/摘要，再决定是否修改配置或代码。记录 D05-deepen-011：对象 BLE GATT/GAP 连接与通知，方法最小可复现构建，验收命令 `bluetoothctl`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 min-repro-ble-gatt-egress-offline，来源锚点 Bluetooth SIG 规范页，算例/预算种子 6125 示例：帧长 13 B、CRC16=0x8FDD、RSSI -60 dBm、退避 1 s、输入约 845 token/输出约 485 token（示例单价折算 USD 0.000836）。
3. **事实参数与口径。** 引用官方来源 Bluetooth SIG 规范页时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D05-deepen-011：ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节；寄存器/字段 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `bluetoothctl` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D05-deepen-011：先执行 `bluetoothctl` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。与异常路径；保留 `bluetoothctl` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D05-deepen-011）：列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D05-deepen-011）：连接参数与手机策略不兼容导致监督超时；次级风险 CCCD 没有写入或写入了错误句柄。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D05-deepen-011）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D05-deepen-011）：下次重跑 `bluetoothctl`，更新来源日期与遗留项清单。

## 复现脚本与模块模板（D05-deepen-011）

以下命令按 BLE GATT/GAP 连接与通知与最小可复现构建的路径改写后执行，输出与版本需保存到证据目录（记录 D05-deepen-011）（补充：见「深化：BLE GATT/GAP 连接与通知最小可复现构建：证据、命令与回归——网络出口、代理与离线回退」）。

```bash
bluetoothctl
btmon -w ble.btsnoop
btmgmt info
hcitool lescan --duplicates
nrfutil device list && west build -b nrf52840dk_nrf52840 && west flash
# 最小可复现构建 记录：列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 6125 示例：帧长 13 B、CRC16=0x8FDD、RSSI -60 dBm、退避 1 s、输入约 845 token/输出约 485 token（示例单价折算 USD 0.000836）
sha256sum evidence_D05-deepen-011.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-deepen-011）

```text
# 观测点：nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流
# 假设 1：连接参数与手机策略不兼容导致监督超时
# 假设 2：CCCD 没有写入或写入了错误句柄
# 预期日志样例：I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms
# 注入/回退：把 timeout 设为 100 ms 复现断连 → 采集证据 → 恢复环境
# 判定：连接保持 10 min 无断开
# 方法要点：列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。；写 run.sh：烧录指定 commit → 按固定顺序上电 → 等待固定秒数 → 采集日志/抓包。
```

## 判定矩阵与证据（D05-deepen-011）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：BLE GATT/GAP 连接与通知…」核对：连上后 30 s 断开 | 监督超时小于 (1+latency)×interval×2 或丢包 | btmon/btsnoop + 连接参数日志 | timeout ≥ 2×(1+latency)×interval 且实测保持 10… |
| 检查维度 2 | 「深化：BLE GATT/GAP 连接与通知…」核对：写特征返回 ATT 0x0D | 写入长度与特性值长度不符 | GATT 表 + btmon ATT Write 请求 | 长度/偏移与 GATT 定义一致且返回 0x00 |
| 检查维度 3 | 「深化：BLE GATT/GAP 连接与通知…」核对：notify 不触发 | 客户端未写 CCCD 0x2902 或未使能 | btmon Handle Value Indication/Notification | CCCD=0x0001 且每次 notify 有 ATT 包 |
| 检查维度 4 | 「深化：BLE GATT/GAP 连接与通知…」核对：列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。| 是否满足「列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。」 | 命令 `bluetoothctl` 输出/日志 | 通过 / 需复核（D05-deepen-011） |
| 检查维度 5 | 「深化：BLE GATT/GAP 连接与通知…」核对：写 run.sh：烧录指定 commit → 按固定顺序上电 →… | 是否满足「写 run.sh：烧录指定 commit → 按固定顺序上电 → 等待固定秒数 →… | 命令 `bluetoothctl` 输出/日志 | 通过 / 需复核（D05-deepen-011） |

## 资源与成本口径（D05-deepen-011）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 845 token / 输出约 485 token | 按示例单价折算 USD 0.000836；种子 6125 示例：帧长 13 B、CRC16=0x8FDD、RSSI -60 dBm、退避 1 s、输入约 845 token/输出约 485 token（示例单价折算 USD 0.000836） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -60 dBm，帧长 13 B，CRC16=0x8FDD | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-deepen-011 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D05-deepen-011）

- **误区 1：** 把「连接参数与手机策略不兼容导致监督超时」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-deepen-011）。纠正：CCCD 没有写入或写入了错误句柄（记录 D05-deepen-011）。
- **误区 2：** 未核对版本与来源就引用参数：Bluetooth SIG 规范页的适用版本/章节需与 BLE GATT/GAP 连接与通知匹配（D05-deepen-011）。纠正：特征长度/偏移校验缺失返回 0x0D（记录 D05-deepen-011）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 CCCD 没有写入或写入了错误句柄，必须保留失败输出与 diff（D05-deepen-011）。纠正：复现依赖手工步骤或特定手机/路由器环境，换人即失效（记录 D05-deepen-011）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 6125 示例：帧长 13 B、CRC16=0x8FDD、RSSI -60 dBm、退避 1 s、输入约 845 token/输出约 485 token（示例单价折算 USD 0.000836） 仅作口径说明，上板需仪器与环境记录（D05-deepen-011）。纠正：连接参数与手机策略不兼容导致监督超时（记录 D05-deepen-011）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-deepen-011）。纠正：CCCD 没有写入或写入了错误句柄（记录 D05-deepen-011）。

## 验收检查清单（D05-deepen-011）

- [ ] 列出故障现象、时间窗口与触发条件，裁剪无关任务/外设/日志。（D05-deepen-011）
- [ ] 写 run.sh：烧录指定 commit → 按固定顺序上电 → 等待固定秒数 → 采集日志/抓包。（D05-deepen-011）
- [ ] 连续运行 ≥10 次统计复现率，低于 80% 时继续收敛变量。（D05-deepen-011）
- [ ] 把最小复现目录、hex/elf 校验和与网络拓扑图归档到证据目录。（D05-deepen-011）
- [ ] 连接保持 10 min 无断开（D05-deepen-011）
- [ ] ATT 错误码在异常注入时稳定返回 0x0D（D05-deepen-011）
- [ ] 已保存 `bluetoothctl` 的原始输出、退出码与版本/日期（2026-12-16）（D05-deepen-011）
- [ ] 已核对 Bluetooth SIG 规范页的适用版本/章节并标注来源（D05-deepen-011）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-deepen-011）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-deepen-011）

## 关联页面（D05-deepen-011）

- 基础页：[r05-011-min-repro-ble-gatt.md](r05-011-min-repro-ble-gatt.md)
- 同模块关联：[r05-deepen-087-instrument-capture-ota-update-team-seat.md](r05-deepen-087-instrument-capture-ota-update-team-seat.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 来源与核验日期（D05-deepen-011）

以下来源用于「深化：BLE GATT/GAP 连接与通知最小可复现构建：证据…」 口径核对（记录 D05-deepen-011），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-011）
- ESP-IDF NimBLE GATT 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-011）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-011）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-011）
- ESP-IDF ESP32-C6 蓝牙文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-011）

---

**上一篇**：[AI 辅助调试——Wi-Fi STA/AP 配网与断连×修复验证与回归防复发——团队交接与](./r05-deepen-010-fix-regression-wifi-provision-handoff.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[面向BLE GATT的日志分级与断点调试全流程——抓包/串口命令审批与沙箱](./r05-deepen-012-logs-breakpoints-ble-gatt-capture-perm.md)
