---
title: "深化：BLE GATT/GAP 连接与通知：修复验证与回归防复发排错手册——弱网与并发压测"
description: "弱网与并发压测：围绕「BLE GATT/GAP 连接与通知：修复验证与回归防复发排错手册」补充 BLE GATT/GAP 连接与通知的失败假设复盘、跨工具对照、弱网/并发注入与回归证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "AI辅助调试", "ble-gatt", "topic/ble"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d05-ai-debugging/r05-020-fix-regression-ble-gatt.md"
sources:
  - "Bluetooth SIG 规范页 · https://www.bluetooth.com/specifications/specs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF NimBLE GATT 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF Connect SDK 文档 · https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-C6 蓝牙文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# BLE GATT/GAP 连接与通知：修复验证与回归防复发排错手册——弱网与并发压测

「深化：BLE GATT/GAP 连接与通知：修复验证与回归防复发排错手册——弱网与并发压测」不假设读者已记住手册细节，因此把对象「BLE GATT/GAP 连接与通知」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-deepen-020）。本页按修复验证与回归防复发组织：验收命令为 `bluetoothctl`，通过标准为「保存修复前失败日志与基线指标（补充：见「深化：BLE GATT/GAP 连接与通知：修复验证与回归防复发排错手册——弱网与并发压测」）。」，核验日期 2026-12-16；算例口径种子 6998 示例：帧长 46 B、CRC16=0x8C76、RSSI -53 dBm、退避 8 s、输入约 1718 token/输出约 398 token（示例单价折算 USD 0.000993）。

## 事实速查与参数表：深化：BLE GATT/GAP…（D05-deepen-020）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | BLE GATT/GAP 连接与通知 · 记录 D05-deepen-020 |
| 主题焦点 | 弱网与并发压测：围绕「BLE GATT/GAP 连接与通知：修复验证与回归防复发排错手册」补充 BLE GATT/GAP 连接与通知的失败假设复盘、跨工具对照、弱网/并发注入与回归证据 · 记录 D05-deepen-020 |
| 关键参数/锚点 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31… · 记录 D05-deepen-020 |
| 寄存器/环境/约束 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03… · 记录 D05-deepen-020 |
| 主验证命令 | `bluetoothctl` · 记录 D05-deepen-020 |
| 验收指标 | 保存修复前失败日志与基线指标。· 记录 D05-deepen-020 |
| 适用版本/核验日期 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4；核验日期：2026-12-16 · 记录 D05-deepen-020 |

## 协议字段与现象速查：深化：BLE GATT/GAP 连接与通知…（D05-deepen-020）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4 | 页面对象 BLE GATT（D05-deepen-020） |
| 关键参数与范围 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | nRF52840 32 MHz HFXO 晶振、32.768 kHz LFXO、ANT 50 Ω 匹配、DEC1–DEC6 去耦、SWDIO/SWCLK、复位 nRESET | 按板级设计与数据手册检查 |
| 常用命令 | bluetoothctl ; btmon -w ble.btsnoop ; btmgmt info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms ; W (15320) bt: supervision timeout, reason=0x08 ; E (8120) bt_gatt: ATT error 0x0D… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 6998 示例：帧长 46 B、CRC16=0x8C76、RSSI -53 dBm、退避 8 s、输入约 1718 token/输出约 398 token（示例单价折算 USD 0.000993） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | bt-sig；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-deepen-020 的版本、链接与复查周期 |

## 事实与参数记录（D05-deepen-020）

- **事实 1：** ATT_MTU 默认 23 字节（ATT 头 3 字节，默认通知有效载荷约 20 字节），可通过 Exchange MTU 协商至最大 517 字节。（D05-deepen-020）
- **事实 2：** BLE 经典广播 PDU 载荷 37 字节 = AdvA 6 字节 + AdvData 31 字节；扩展广播由 BLE 5 扩展链路支持。（D05-deepen-020）
- **事实 3：** CCCD（UUID 0x2902）写 0x0001 使能通知，写 0x0002 使能指示；指示需要 ATT 确认，通知不需要。（D05-deepen-020）
- **事实 4：** 连接参数必须满足 supervision_timeout > (1 + slave_latency) × connection_interval × 2，例如 interval=30 ms、latency=4 时 timeout 应 >300 ms。（D05-deepen-020）
- **事实 5：** nRF52840 支持 BLE 5（2 Mbps PHY、LE 长包 251 字节）与 802.15.4；ESP32-C3/S3 支持 BLE 5；ESP32-C6 支持 BLE 5 与 802.15.4。（D05-deepen-020）
- **事实 6：** 修复前必须先复现失败并保存日志，修复后在同一环境跑同一用例确认由失败变通过。（D05-deepen-020）
- **事实 7：** 改动遵循最小化：只改根因相关代码，不顺手重构无关模块，diff 可逐行解释。（D05-deepen-020）
- **事实 8：** 回归用例应加入自动化测试/CI，覆盖原始故障与至少两个相邻边界。（D05-deepen-020）
- **事实 9：** 验证通过需同时检查错误计数、内存/句柄、功耗或延迟等非功能指标未退化。（D05-deepen-020）
- **事实 10：** 种子 6998 示例：帧长 46 B、CRC16=0x8C76、RSSI -53 dBm、退避 8 s、输入约 1718 token/输出约 398 token（示例单价折算 USD 0.000993）（D05-deepen-020）

## 场景拆解与工程边界：深化：BLE GATT/GAP…（D05-deepen-020）

阅读「深化：BLE GATT/GAP 连接与通知：修复验证与回归防复发排错手册——弱网与并发压测」（D05-deepen-020）前先确认 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节，再按修复验证与回归防复发收集证据并运行 `bluetoothctl`。（记录 S6998-0122/1） 操作时先读 Bluetooth SIG 规范页的版本与章节，再对照本地 `bluetoothctl` 输出；若结果不符，回到 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37… 检查配置差异。（记录 S6998-0122/2）

复核清单第 D05-deepen-020 项：运行复现脚本 + 回归套件 + 压力/弱网测试（编号 S6998-0122）。把以下内容写入 D05-deepen-020 的复现记录：ATT_MTU 默认 23 字节（ATT 头 3 字节，默认通知有效载荷约 20 字节），可通过 Exchange MTU 协商至最大 517 字节。（D05-deepen-020）（S6998-0122）。对 D05-deepen-020 而言，CCCD（UUID 0x2902）写 0x0001 使能通知，写 0x0002 使能指示；指示需要 ATT 确认，通知不需要。（D05-deepen-020），这是后续判定与回归的依据（S6998-0122）。

结合 BLE GATT/GAP 连接与通知的现场条件，连接参数必须满足 supervision_timeout > (1 + slave_latency) × connection_interval × 2，例如 interval=30 ms、latency=4 时 timeout 应 >300 ms。（D05-deepen-020）；在 D05-deepen-020 中以 `bluetoothctl` 复验并登记 S6998-0122。从风险控制角度，修复前必须先复现失败并保存日志，修复后在同一环境跑同一用例确认由失败变通过。（D05-deepen-020）；在 D05-deepen-020 中把它写成失败注入或回归用例（S6998-0122）。对 D05-deepen-020 的预算口径（S6998-0122）：输入 1718 token、输出 398 token、折算 USD 0.000993；伴随 0x8C76/46 B/-53 dBm/8 s 的复算参数。

复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测（补充：见「深化：BLE GATT/GAP 连接与通知：修复验证与回归防复发排错手册——弱网与并发压测」）。（记录 S6998-0122/3） 验收以「保存修复前失败日志与基线指标。」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径（补充：见「深化：BLE GATT/GAP 连接与通知：修复验证与回归防复发排错手册——弱网与并发压测」）。（记录 S6998-0122/4）

复核 D05-deepen-020 时逐字确认：回归用例应加入自动化测试/CI，覆盖原始故障与至少两个相邻边界。（D05-deepen-020）（S6998-0122）。把上述事实落到 BLE GATT/GAP 连接与通知场景：种子 6998 示例：帧长 46 B、CRC16=0x8C76、RSSI -53 dBm、退避 8 s、输入约 1718 token/输出约 398 token（示例单价折算 USD 0.000993）（D05-deepen-020），最终以 `bluetoothctl` 输出复核（D05-deepen-020 / S6998-0122）。将 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03/0x05/0x06/0x07/0x08/0x0C/0x0D/0x0E/0x0F 列为 D05-deepen-020 的必填证据（编号 S6998-0122）。示例值核对行（D05-deepen-020 / S6998-0122）：46 B、CRC16=0x8C76、-53 dBm、退避 8 s、token 1718/398、费用 USD 0.000993。

D05-deepen-020 把「深化：BLE GATT/GAP 连接与通知：修复验证与回归防复发排错手册——弱网与并发压测」当作可验证工程：对象 BLE GATT/GAP 连接与通知，方法修复验证与回归防复发，预算口径种子 6998 示例：帧长 46 B、CRC16=0x8C76、RSSI -53 dBm、退避 8 s、输入约 1718 token/输出约 398 token（示例单价折算 USD 0.000993）。（记录 S6998-0122/5） 记录 D05-deepen-020/S6998-0122 的示例参数：46 B 帧、0x8C76 校验、-53 dBm、8 s 退避、1718/398 token（USD 0.000993）。复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新（补充：见「深化：BLE GATT/GAP 连接与通知：修复验证与回归防复发排错手册——弱网与并发压测」）。（记录 S6998-0122/6）

复核 D05-deepen-020 时逐字确认：nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流（S6998-0122）。面向 BLE GATT/GAP 连接与通知的交叉验证：典型故障现象：写特征返回 ATT 0x0D，与 S6998-0122 对应的日志/抓包时间窗一并归档（D05-deepen-020）。对 D05-deepen-020 而言，日志样例：I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms，这是后续判定与回归的依据（S6998-0122）。

## 交付要点（8 条）（D05-deepen-020）

1. **范围与完成定义。** 处理「深化：BLE GATT/GAP 连接与通知：修复验证与回归防复发排错手册——弱网与并发压测」时先固定完成定义：以 `bluetoothctl` 复跑并满足「保存修复前失败日志与基线指标。」，改动范围限定在 BLE GATT/GAP 连接与通知，不顺手修改无关模块。记录 D05-deepen-020：对象 BLE GATT/GAP 连接与通知，方法修复验证与回归防复发，验收命令 `bluetoothctl`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 fix-regression-ble-gatt-weaknet-stress，来源锚点 Bluetooth SIG 规范页，算例/预算种子 6998 示例：帧长 46 B、CRC16=0x8C76、RSSI -53 dBm、退避 8 s、输入约 1718 token/输出约 398 token（示例单价折算 USD 0.000993）。
3. **事实参数与口径。** 引用官方来源 Bluetooth SIG 规范页时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D05-deepen-020：ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节；寄存器/字段 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D05-deepen-020：先执行 `bluetoothctl` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖保存修复前失败日志与基线指标。与异常路径；保留 `bluetoothctl` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D05-deepen-020）：保存修复前失败日志与基线指标。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：连接参数与手机策略不兼容导致监督超时；次级风险：CCCD 没有写入或写入了错误句柄。两者都应写成反例/失败注入并加入回归集。反例记录（D05-deepen-020）：连接参数与手机策略不兼容导致监督超时；次级风险 CCCD 没有写入或写入了错误句柄。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D05-deepen-020）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D05-deepen-020）：下次重跑 `bluetoothctl`，更新来源日期与遗留项清单。

## 复现脚本与模块模板（D05-deepen-020）

以下命令按 BLE GATT/GAP 连接与通知与修复验证与回归防复发的路径改写后执行，输出与版本需保存到证据目录（记录 D05-deepen-020）（补充：见「深化：BLE GATT/GAP 连接与通知：修复验证与回归防复发排错手册——弱网与并发压测」）。

```bash
bluetoothctl
btmon -w ble.btsnoop
btmgmt info
hcitool lescan --duplicates
nrfutil device list && west build -b nrf52840dk_nrf52840 && west flash
# 修复验证与回归防复发 记录：保存修复前失败日志与基线指标。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 6998 示例：帧长 46 B、CRC16=0x8C76、RSSI -53 dBm、退避 8 s、输入约 1718 token/输出约 398 token（示例单价折算 USD 0.000993）
sha256sum evidence_D05-deepen-020.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-deepen-020）

```text
# 观测点：nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流
# 假设 1：连接参数与手机策略不兼容导致监督超时
# 假设 2：CCCD 没有写入或写入了错误句柄
# 预期日志样例：I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms
# 注入/回退：把 timeout 设为 100 ms 复现断连 → 采集证据 → 恢复环境
# 判定：连接保持 10 min 无断开
# 方法要点：保存修复前失败日志与基线指标。；实施最小修复，逐行审查 diff 与副作用。
```

## 证据与判定表（D05-deepen-020）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：BLE GATT/GAP 连接与通知…」核对：连上后 30 s 断开 | 监督超时小于 (1+latency)×interval×2 或丢包 | btmon/btsnoop + 连接参数日志 | timeout ≥ 2×(1+latency)×interval 且实测保持 10… |
| 检查维度 2 | 「深化：BLE GATT/GAP 连接与通知…」核对：写特征返回 ATT 0x0D | 写入长度与特性值长度不符 | GATT 表 + btmon ATT Write 请求 | 长度/偏移与 GATT 定义一致且返回 0x00 |
| 检查维度 3 | 「深化：BLE GATT/GAP 连接与通知…」核对：notify 不触发 | 客户端未写 CCCD 0x2902 或未使能 | btmon Handle Value Indication/Notification | CCCD=0x0001 且每次 notify 有 ATT 包 |
| 检查维度 4 | 「深化：BLE GATT/GAP 连接与通知…」核对：保存修复前失败日志与基线指标。| 是否满足「保存修复前失败日志与基线指标。」 | 命令 `bluetoothctl` 输出/日志 | 通过 / 需复核（D05-deepen-020） |
| 检查维度 5 | 「深化：BLE GATT/GAP 连接与通知…」核对：实施最小修复，逐行审查 diff 与副作用。| 是否满足「实施最小修复，逐行审查 diff 与副作用。」 | 命令 `bluetoothctl` 输出/日志 | 通过 / 需复核（D05-deepen-020） |

## 成本与时间口径（D05-deepen-020）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1718 token / 输出约 398 token | 按示例单价折算 USD 0.000993；种子 6998 示例：帧长 46 B、CRC16=0x8C76、RSSI -53 dBm、退避 8 s、输入约 1718 token/输出约 398 token（示例单价折算 USD 0.000993） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -53 dBm，帧长 46 B，CRC16=0x8C76 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-deepen-020 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 失败样例与纠正（D05-deepen-020）

- **误区 1：** 把「连接参数与手机策略不兼容导致监督超时」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-deepen-020）。纠正：CCCD 没有写入或写入了错误句柄（记录 D05-deepen-020）。
- **误区 2：** 未核对版本与来源就引用参数：Bluetooth SIG 规范页的适用版本/章节需与 BLE GATT/GAP 连接与通知匹配（D05-deepen-020）。纠正：特征长度/偏移校验缺失返回 0x0D（记录 D05-deepen-020）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 CCCD 没有写入或写入了错误句柄，必须保留失败输出与 diff（D05-deepen-020）。纠正：只验证成功路径不跑回归；改了配置未同步文档；临时绕过未登记导致复发（记录 D05-deepen-020）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 6998 示例：帧长 46 B、CRC16=0x8C76、RSSI -53 dBm、退避 8 s、输入约 1718 token/输出约 398 token（示例单价折算 USD 0.000993） 仅作口径说明，上板需仪器与环境记录（D05-deepen-020）。纠正：连接参数与手机策略不兼容导致监督超时（记录 D05-deepen-020）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-deepen-020）。纠正：CCCD 没有写入或写入了错误句柄（记录 D05-deepen-020）。

## 核对清单（D05-deepen-020）

- [ ] 保存修复前失败日志与基线指标。（D05-deepen-020）
- [ ] 实施最小修复，逐行审查 diff 与副作用。（D05-deepen-020）
- [ ] 运行复现脚本 + 回归套件 + 压力/弱网测试。（D05-deepen-020）
- [ ] 记录根因、修复与复查日期，更新知识库与检查清单。（D05-deepen-020）
- [ ] 连接保持 10 min 无断开（D05-deepen-020）
- [ ] ATT 错误码在异常注入时稳定返回 0x0D（D05-deepen-020）
- [ ] 已保存 `bluetoothctl` 的原始输出、退出码与版本/日期（2026-12-16）（D05-deepen-020）
- [ ] 已核对 Bluetooth SIG 规范页的适用版本/章节并标注来源（D05-deepen-020）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-deepen-020）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-deepen-020）

## 相关页面（D05-deepen-020）

- 基础页：[r05-020-fix-regression-ble-gatt.md](r05-020-fix-regression-ble-gatt.md)
- 同模块关联：[r05-deepen-014-git-bisect-ble-gatt-routing-context.md](r05-deepen-014-git-bisect-ble-gatt-routing-context.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 引用来源与核验（D05-deepen-020）

以下来源用于「深化：BLE GATT/GAP 连接与通知…」 口径核对（记录 D05-deepen-020），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认（补充：见「深化：BLE GATT/GAP 连接与通知：修复验证与回归防复发排错手册——弱网与并发压测」）。

- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-020）
- ESP-IDF NimBLE GATT 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-020）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-020）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-020）
- ESP-IDF ESP32-C6 蓝牙文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-020）

---

**上一篇**：[BLE GATT/GAP 连接与通知的寄存器/配置差异对比：AI 辅助调试实战——失败案例](./r05-deepen-019-register-diff-ble-gatt-failure-postmortem.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[最小可复现构建：MQTT 3.1.1/5 over TLS 联网与重连场景的操作与验收—](./r05-deepen-021-min-repro-mqtt-tls-automation.md)
