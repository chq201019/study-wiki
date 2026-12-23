---
title: "深化：AI 辅助调试——BLE GATT/GAP 连接与通知×调试上下文打包与脱敏——审计证据、合规与许可"
description: "审计证据、合规与许可：围绕「AI 辅助调试——BLE GATT/GAP 连接与通知×调试上下文打包与脱敏」补充 BLE GATT/GAP 连接与通知的失败假设复盘、跨工具对照、弱网/并发注入与回归证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "AI辅助调试", "ble-gatt", "topic/ble"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d05-ai-debugging/r05-016-context-pack-ble-gatt.md"
sources:
  - "Bluetooth SIG 规范页 · https://www.bluetooth.com/specifications/specs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF NimBLE GATT 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF Connect SDK 文档 · https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-C6 蓝牙文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# AI 辅助调试——BLE GATT/GAP 连接与通知×调试上下文打包与脱敏——审计证据、合规与许可

「深化：AI 辅助调试——BLE GATT/GAP 连接与通知×调试上下文打包与脱敏——审计证据、合规与许可」不假设读者已记住手册细节，因此把对象「BLE GATT/GAP 连接与通知」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-deepen-016）。本页按调试上下文打包与脱敏组织：验收命令为 `bluetoothctl`，通过标准为「按模板整理问题、证据、版本与约束四块内容（补充：见「深化：AI 辅助调试——BLE GATT/GAP 连接与通知×调试上下文打包与脱敏——审计证据、合规与许可」）。」，核验日期 2026-12-16；算例口径种子 6610 示例：帧长 18 B、CRC16=0x1C32、RSSI -50 dBm、退避 1 s、输入约 1330 token/输出约 490 token（示例单价折算 USD 0.000987）。

## 输入与约束锚点：深化：AI 辅助调试——BLE GATT…（D05-deepen-016）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | BLE GATT/GAP 连接与通知 · 记录 D05-deepen-016 |
| 主题焦点 | 审计证据、合规与许可：围绕「AI 辅助调试——BLE GATT/GAP 连接与通知×调试上下文打包与脱敏」补充 BLE GATT/GAP 连接与通知的失败假设复盘、跨工具对照、弱网/并发注入与回归证据 · 记录 D05-deepen-016 |
| 关键参数/锚点 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31… · 记录 D05-deepen-016 |
| 寄存器/环境/约束 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03… · 记录 D05-deepen-016 |
| 主验证命令 | `bluetoothctl` · 记录 D05-deepen-016 |
| 验收指标 | 按模板整理问题、证据、版本与约束四块内容。· 记录 D05-deepen-016 |
| 适用版本/核验日期 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4；核验日期：2026-12-16 · 记录 D05-deepen-016 |

## 协议参数与错误码速查：深化：AI 辅助调试——BLE GATT…（D05-deepen-016）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4 | 页面对象 BLE GATT（D05-deepen-016） |
| 关键参数与范围 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | nRF52840 32 MHz HFXO 晶振、32.768 kHz LFXO、ANT 50 Ω 匹配、DEC1–DEC6 去耦、SWDIO/SWCLK、复位 nRESET | 按板级设计与数据手册检查 |
| 常用命令 | bluetoothctl ; btmon -w ble.btsnoop ; btmgmt info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms ; W (15320) bt: supervision timeout, reason=0x08 ; E (8120) bt_gatt: ATT error 0x0D… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 6610 示例：帧长 18 B、CRC16=0x1C32、RSSI -50 dBm、退避 1 s、输入约 1330 token/输出约 490 token（示例单价折算 USD 0.000987） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | bt-sig；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-deepen-016 的版本、链接与复查周期 |

## 本页事实清单（D05-deepen-016）

- **事实 1：** ATT_MTU 默认 23 字节（ATT 头 3 字节，默认通知有效载荷约 20 字节），可通过 Exchange MTU 协商至最大 517 字节。（D05-deepen-016）
- **事实 2：** BLE 经典广播 PDU 载荷 37 字节 = AdvA 6 字节 + AdvData 31 字节；扩展广播由 BLE 5 扩展链路支持。（D05-deepen-016）
- **事实 3：** CCCD（UUID 0x2902）写 0x0001 使能通知，写 0x0002 使能指示；指示需要 ATT 确认，通知不需要。（D05-deepen-016）
- **事实 4：** 连接参数必须满足 supervision_timeout > (1 + slave_latency) × connection_interval × 2，例如 interval=30 ms、latency=4 时 timeout 应 >300 ms。（D05-deepen-016）
- **事实 5：** nRF52840 支持 BLE 5（2 Mbps PHY、LE 长包 251 字节）与 802.15.4；ESP32-C3/S3 支持 BLE 5；ESP32-C6 支持 BLE 5 与 802.15.4。（D05-deepen-016）
- **事实 6：** 上下文包包含：问题描述、复现命令、版本/commit、配置、最小日志、抓包摘要、硬件接线图与期望结果。（D05-deepen-016）
- **事实 7：** 日志先按时间窗与关键字裁剪，单次提交给模型的证据建议 ≤4–8 k token 并标注文件名/行号。（D05-deepen-016）
- **事实 8：** 提交前脱敏：Wi-Fi 密码、MQTT 口令、TLS 私钥、设备 MAC 后 3 字节、公网 IP 与客户数据。（D05-deepen-016）
- **事实 9：** 抓包只提供关键帧摘要（握手、断连、重传、错误码），完整 pcap 仅本地留存。（D05-deepen-016）
- **事实 10：** 种子 6610 示例：帧长 18 B、CRC16=0x1C32、RSSI -50 dBm、退避 1 s、输入约 1330 token/输出约 490 token（示例单价折算 USD 0.000987）（D05-deepen-016）

## 场景拆解与适用边界：深化：AI 辅助调试——BLE GATT…（D05-deepen-016）

页面 D05-deepen-016 面向需要交付结果的读者：核心是 BLE GATT/GAP 连接与通知的调试上下文打包与脱敏，参数按 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节核对，种子 6610 示例：帧长 18 B、CRC16=0x1C32、RSSI -50 dBm、退避 1 s、输入约 1330 token/输出约 490 token（示例单价折算 USD 0.000987）。（记录 S6610-4629/1） 关键参数包括 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节，寄存器/协议字段涉及 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37…；任何示例值都写成可复算条件而非“实测”口吻。（记录 S6610-4629/2）

本页证据要求写明：CCCD（UUID 0x2902）写 0x0001 使能通知，写 0x0002 使能指示；指示需要 ATT 确认，通知不需要。（D05-deepen-016），并据此记录 S6610-4629。在 D05-deepen-016 的证据表中补一行：nRF52840 支持 BLE 5（2 Mbps PHY、LE 长包 251 字节）与 802.15.4；ESP32-C3/S3 支持 BLE 5；ESP32-C6 支持 BLE 5 与 802.15.4。（D05-deepen-016）（编号 S6610-4629）。工作底稿里应保留这一条：日志先按时间窗与关键字裁剪，单次提交给模型的证据建议 ≤4–8 k token 并标注文件名/行号。（D05-deepen-016）（D05-deepen-016 / S6610-4629）。

面向 BLE GATT/GAP 连接与通知，提交前脱敏：Wi-Fi 密码、MQTT 口令、TLS 私钥、设备 MAC 后 3 字节、公网 IP 与客户数据。（D05-deepen-016）；若偏差超阈值，按 D05-deepen-016 的步骤回退（S6610-4629）。从 BLE GATT/GAP 连接与通知的观测点出发，种子 6610 示例：帧长 18 B、CRC16=0x1C32、RSSI -50 dBm、退避 1 s、输入约 1330 token/输出约 490 token（示例单价折算 USD 0.000987）（D05-deepen-016）；D05-deepen-016 的复跑结果记入 S6610-4629。编号 S6610-4629（D05-deepen-016）的算例条件：CRC16=0x1C32，帧长 18 B，信号 -50 dBm，重试退避 1 s，预算 1330+490 token（USD 0.000987）（补充：见「深化：AI 辅助调试——BLE GATT/GAP 连接与通知×调试上下文打包与脱敏——审计证据、合规与许可」）。

把正常与异常现象都转为可判定条目，并保存到 BLE GATT/GAP 连接与通知的证据目录；参数 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节（补充：见「深化：AI 辅助调试——BLE GATT/GAP 连接与通知×调试上下文打包与脱敏——审计证据、合规与许可」）。（记录 S6610-4629/3） 完成后把本页 D05-deepen-016 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S6610-4629/4）

围绕 D05-deepen-016，GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03/0x05/0x06/0x07/0x08/0x0C/0x0D/0x0E/0x0F；该条对应记录编号 S6610-4629。结合调试上下文打包与脱敏，nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流；若与预期不符，按 S6610-4629 回到原始证据定位（D05-deepen-016）。对 D05-deepen-016 而言，典型故障现象：写特征返回 ATT 0x0D，这是后续判定与回归的依据（S6610-4629）。编号 S6610-4629（D05-deepen-016）的算例条件：CRC16=0x1C32，帧长 18 B，信号 -50 dBm，重试退避 1 s，预算 1330+490 token（USD 0.000987）（补充：见「深化：AI 辅助调试——BLE GATT/GAP 连接与通知×调试上下文打包与脱敏——审计证据、合规与许可」）。

围绕「深化：AI 辅助调试——BLE GATT/GAP 连接与通知×调试上下文打包与脱敏——审计证据…」（记录 D05-deepen-016），工程对象是 BLE GATT/GAP 连接与通知，本轮用调试上下文打包与脱敏把现象、证据与验收拆成可复跑步骤，种子 6610 示例：帧长 18 B、CRC16=0x1C32、RSSI -50 dBm、退避 1 s、输入约 1330 token/输出约 490 token（示例单价折算 USD 0.000987）。（记录 S6610-4629/5） 本页 S6610-4629 复算样例：0x1C32（CRC16）、18 B 载荷、-50 dBm、1 s、1330/490 token、USD 0.000987，记录于 D05-deepen-016。遗留项须写清影响范围、临时绕过方式与到期复查日；D05-deepen-016 记录不得只留结论。（记录 S6610-4629/6）

工作底稿里应保留这一条：日志样例：I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms（D05-deepen-016 / S6610-4629）（补充：见「深化：AI 辅助调试——BLE GATT/GAP 连接与通知×调试上下文打包与脱敏——审计证据、合规与许可」）。执行调试上下文打包与脱敏时注意：日志样例：E (8120) bt_gatt: ATT error 0x0D invalid attribute value length handle=0x0024；最终由 D05-deepen-016 的清单核验（S6610-4629）。复核 D05-deepen-016 时逐字确认：CCCD 没有写入或写入了错误句柄（S6610-4629）。

## 落地步骤要点（8 条）（D05-deepen-016）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `bluetoothctl` 的退出码/摘要，再决定是否修改配置或代码。记录 D05-deepen-016：对象 BLE GATT/GAP 连接与通知，方法调试上下文打包与脱敏，验收命令 `bluetoothctl`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 context-pack-ble-gatt-audit-license，来源锚点 Bluetooth SIG 规范页，算例/预算种子 6610 示例：帧长 18 B、CRC16=0x1C32、RSSI -50 dBm、退避 1 s、输入约 1330 token/输出约 490 token（示例单价折算 USD 0.000987）。
3. **事实参数与口径。** 引用官方来源 Bluetooth SIG 规范页时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D05-deepen-016：ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节；寄存器/字段 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D05-deepen-016：先执行 `bluetoothctl` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D05-deepen-016）：按模板整理问题、证据、版本与约束四块内容。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D05-deepen-016）：连接参数与手机策略不兼容导致监督超时；次级风险 CCCD 没有写入或写入了错误句柄。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D05-deepen-016）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `bluetoothctl` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D05-deepen-016）：下次重跑 `bluetoothctl`，更新来源日期与遗留项清单。

## 取材命令与落地模板（D05-deepen-016）

以下命令按 BLE GATT/GAP 连接与通知与调试上下文打包与脱敏的路径改写后执行，输出与版本需保存到证据目录（记录 D05-deepen-016）（补充：见「深化：AI 辅助调试——BLE GATT/GAP 连接与通知×调试上下文打包与脱敏——审计证据、合规与许可」）。

```bash
bluetoothctl
btmon -w ble.btsnoop
btmgmt info
hcitool lescan --duplicates
nrfutil device list && west build -b nrf52840dk_nrf52840 && west flash
# 调试上下文打包与脱敏 记录：按模板整理问题、证据、版本与约束四块内容。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 6610 示例：帧长 18 B、CRC16=0x1C32、RSSI -50 dBm、退避 1 s、输入约 1330 token/输出约 490 token（示例单价折算 USD 0.000987）
sha256sum evidence_D05-deepen-016.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-deepen-016）

```text
# 观测点：nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流
# 假设 1：连接参数与手机策略不兼容导致监督超时
# 假设 2：CCCD 没有写入或写入了错误句柄
# 预期日志样例：I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms
# 注入/回退：把 timeout 设为 100 ms 复现断连 → 采集证据 → 恢复环境
# 判定：连接保持 10 min 无断开
# 方法要点：按模板整理问题、证据、版本与约束四块内容。；脱敏脚本扫描 token/password/private key/MAC/IP 并替换为替换标记。
```

## 检查维度对照（D05-deepen-016）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：AI 辅助调试——BLE GATT/GAP…」核对：连上后 30 s 断开 | 监督超时小于 (1+latency)×interval×2 或丢包 | btmon/btsnoop + 连接参数日志 | timeout ≥ 2×(1+latency)×interval 且实测保持 10… |
| 检查维度 2 | 「深化：AI 辅助调试——BLE GATT/GAP…」核对：写特征返回 ATT 0x0D | 写入长度与特性值长度不符 | GATT 表 + btmon ATT Write 请求 | 长度/偏移与 GATT 定义一致且返回 0x00 |
| 检查维度 3 | 「深化：AI 辅助调试——BLE GATT/GAP…」核对：notify 不触发 | 客户端未写 CCCD 0x2902 或未使能 | btmon Handle Value Indication/Notification | CCCD=0x0001 且每次 notify 有 ATT 包 |
| 检查维度 4 | 「深化：AI 辅助调试——BLE GATT/GAP…」核对：按模板整理问题、证据、版本与约束四块内容。| 是否满足「按模板整理问题、证据、版本与约束四块内容。」 | 命令 `bluetoothctl` 输出/日志 | 通过 / 需复核（D05-deepen-016） |
| 检查维度 5 | 「深化：AI 辅助调试——BLE GATT/GAP…」核对：脱敏脚本扫描 token/password/private key… | 是否满足「脱敏脚本扫描 token/password/private key/MAC/IP…」 | 命令 `bluetoothctl` 输出/日志 | 通过 / 需复核（D05-deepen-016） |

## 预算、重试与时间口径（D05-deepen-016）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1330 token / 输出约 490 token | 按示例单价折算 USD 0.000987；种子 6610 示例：帧长 18 B、CRC16=0x1C32、RSSI -50 dBm、退避 1 s、输入约 1330 token/输出约 490 token（示例单价折算 USD 0.000987） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -50 dBm，帧长 18 B，CRC16=0x1C32 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-deepen-016 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 常见误区（D05-deepen-016）

- **误区 1：** 把「连接参数与手机策略不兼容导致监督超时」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-deepen-016）。纠正：CCCD 没有写入或写入了错误句柄（记录 D05-deepen-016）。
- **误区 2：** 未核对版本与来源就引用参数：Bluetooth SIG 规范页的适用版本/章节需与 BLE GATT/GAP 连接与通知匹配（D05-deepen-016）。纠正：特征长度/偏移校验缺失返回 0x0D（记录 D05-deepen-016）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 CCCD 没有写入或写入了错误句柄，必须保留失败输出与 diff（D05-deepen-016）。纠正：把含密钥的完整日志/固件直接贴给云端模型；上下文过长淹没关键错误（记录 D05-deepen-016）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 6610 示例：帧长 18 B、CRC16=0x1C32、RSSI -50 dBm、退避 1 s、输入约 1330 token/输出约 490 token（示例单价折算 USD 0.000987） 仅作口径说明，上板需仪器与环境记录（D05-deepen-016）。纠正：连接参数与手机策略不兼容导致监督超时（记录 D05-deepen-016）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-deepen-016）。纠正：CCCD 没有写入或写入了错误句柄（记录 D05-deepen-016）。

## 验收检查清单（D05-deepen-016）

- [ ] 按模板整理问题、证据、版本与约束四块内容。（D05-deepen-016）
- [ ] 脱敏脚本扫描 token/password/private key/MAC/IP 并替换为替换标记。（D05-deepen-016）
- [ ] 裁剪日志到故障前后 10 s 窗口并按模块分组。（D05-deepen-016）
- [ ] 归档原始证据与脱敏上下文包的映射关系（哈希）。（D05-deepen-016）
- [ ] 连接保持 10 min 无断开（D05-deepen-016）
- [ ] ATT 错误码在异常注入时稳定返回 0x0D（D05-deepen-016）
- [ ] 已保存 `bluetoothctl` 的原始输出、退出码与版本/日期（2026-12-16）（D05-deepen-016）
- [ ] 已核对 Bluetooth SIG 规范页的适用版本/章节并标注来源（D05-deepen-016）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-deepen-016）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-deepen-016）

## 关联页面（D05-deepen-016）

- 基础页：[r05-016-context-pack-ble-gatt.md](r05-016-context-pack-ble-gatt.md)
- 同模块关联：[r05-deepen-002-logs-breakpoints-wifi-provision-routing-context.md](r05-deepen-002-logs-breakpoints-wifi-provision-routing-context.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 引用来源与核验（D05-deepen-016）

以下来源用于「深化：AI 辅助调试——BLE GATT/GAP…」 口径核对（记录 D05-deepen-016），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-016）
- ESP-IDF NimBLE GATT 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-016）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-016）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-016）
- ESP-IDF ESP32-C6 蓝牙文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-016）

---

**上一篇**：[假设清单与单变量实验：BLE GATT/GAP 连接与通知场景的操作与验收——团队席位、成](./r05-deepen-015-hypothesis-loop-ble-gatt-team-seat.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BLE GATT/GAP 连接与通知抓包与仪器协作取证：证据、命令与回归——版本升级回归](./r05-deepen-017-instrument-capture-ble-gatt-upgrade-regression.md)
