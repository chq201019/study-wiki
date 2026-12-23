---
title: "深化：面向BLE GATT的日志分级与断点调试全流程——抓包/串口命令审批与沙箱"
description: "抓包/串口命令审批与沙箱：围绕「面向BLE GATT的日志分级与断点调试全流程」补充 BLE GATT/GAP 连接与通知的失败假设复盘、跨工具对照、弱网/并发注入与回归证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "AI辅助调试", "ble-gatt", "topic/ble"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d05-ai-debugging/r05-012-logs-breakpoints-ble-gatt.md"
sources:
  - "Bluetooth SIG 规范页 · https://www.bluetooth.com/specifications/specs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF NimBLE GATT 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF Connect SDK 文档 · https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-C6 蓝牙文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 面向BLE GATT的日志分级与断点调试全流程——抓包/串口命令审批与沙箱

「深化：面向BLE GATT的日志分级与断点调试全流程——抓包/串口命令审批与沙箱」不假设读者已记住手册细节，因此把对象「BLE GATT/GAP 连接与通知」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-deepen-012）。本页按日志分级与断点调试组织：验收命令为 `bluetoothctl`，通过标准为「在状态入口/出口、错误分支与超时点加结构化日志（键=值）（补充：见「深化：面向BLE GATT的日志分级与断点调试全流程——抓包/串口命令审批与沙箱」）。」，核验日期 2026-12-16；算例口径种子 6222 示例：帧长 110 B、CRC16=0xABEE、RSSI -47 dBm、退避 4 s、输入约 942 token/输出约 582 token（示例单价折算 USD 0.000981）。

## 场景锚点与输入事实：深化：面向BLE GATT的日志分级与断…（D05-deepen-012）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | BLE GATT/GAP 连接与通知 · 记录 D05-deepen-012 |
| 主题焦点 | 抓包/串口命令审批与沙箱：围绕「面向BLE GATT的日志分级与断点调试全流程」补充 BLE GATT/GAP 连接与通知的失败假设复盘、跨工具对照、弱网/并发注入与回归证据 · 记录 D05-deepen-012 |
| 关键参数/锚点 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31… · 记录 D05-deepen-012 |
| 寄存器/环境/约束 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03… · 记录 D05-deepen-012 |
| 主验证命令 | `bluetoothctl` · 记录 D05-deepen-012 |
| 验收指标 | 在状态入口/出口、错误分支与超时点加结构化日志（键=值）。· 记录 D05-deepen-012 |
| 适用版本/核验日期 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4；核验日期：2026-12-16 · 记录 D05-deepen-012 |

## 参数、时序与日志速查：深化：面向BLE GATT的日志分级与断点调…（D05-deepen-012）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4 | 页面对象 BLE GATT（D05-deepen-012） |
| 关键参数与范围 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | nRF52840 32 MHz HFXO 晶振、32.768 kHz LFXO、ANT 50 Ω 匹配、DEC1–DEC6 去耦、SWDIO/SWCLK、复位 nRESET | 按板级设计与数据手册检查 |
| 常用命令 | bluetoothctl ; btmon -w ble.btsnoop ; btmgmt info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms ; W (15320) bt: supervision timeout, reason=0x08 ; E (8120) bt_gatt: ATT error 0x0D… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 6222 示例：帧长 110 B、CRC16=0xABEE、RSSI -47 dBm、退避 4 s、输入约 942 token/输出约 582 token（示例单价折算 USD 0.000981） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | bt-sig；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-deepen-012 的版本、链接与复查周期 |

## 本页事实清单（D05-deepen-012）

- **事实 1：** ATT_MTU 默认 23 字节（ATT 头 3 字节，默认通知有效载荷约 20 字节），可通过 Exchange MTU 协商至最大 517 字节。（D05-deepen-012）
- **事实 2：** BLE 经典广播 PDU 载荷 37 字节 = AdvA 6 字节 + AdvData 31 字节；扩展广播由 BLE 5 扩展链路支持。（D05-deepen-012）
- **事实 3：** CCCD（UUID 0x2902）写 0x0001 使能通知，写 0x0002 使能指示；指示需要 ATT 确认，通知不需要。（D05-deepen-012）
- **事实 4：** 连接参数必须满足 supervision_timeout > (1 + slave_latency) × connection_interval × 2，例如 interval=30 ms、latency=4 时 timeout 应 >300 ms。（D05-deepen-012）
- **事实 5：** nRF52840 支持 BLE 5（2 Mbps PHY、LE 长包 251 字节）与 802.15.4；ESP32-C3/S3 支持 BLE 5；ESP32-C6 支持 BLE 5 与 802.15.4。（D05-deepen-012）
- **事实 6：** 日志级别按 ERR/WARN/INFO/DEBUG 输出，网络故障定位至少保留 ERR/WARN/INFO 且默认不输出每包 DEBUG。（D05-deepen-012）
- **事实 7：** 日志必须带单调时间戳（ms）、模块名、任务名与上下文键（如 conn_id/client_id），否则无法对齐多任务。（D05-deepen-012）
- **事实 8：** 断点优先下在状态转换函数（如 wifi_event_handler、mqtt_event_handler、tcp_err）而不是循环体。（D05-deepen-012）
- **事实 9：** gdb/lldb 条件断点可按 errno、len 或句柄过滤；嵌入式用 J-Link/ST-Link 或 idf.py monitor 加 backtrace。（D05-deepen-012）
- **事实 10：** 种子 6222 示例：帧长 110 B、CRC16=0xABEE、RSSI -47 dBm、退避 4 s、输入约 942 token/输出约 582 token（示例单价折算 USD 0.000981）（D05-deepen-012）

## 工程场景与边界条件：深化：面向BLE GATT的日志分级与断…（D05-deepen-012）

把「深化：面向BLE GATT的日志分级与断点调试全流程——抓包/串口命令审批与沙箱」当作一次可复跑的小工程（D05-deepen-012）：对象 BLE GATT/GAP 连接与通知，关键约束 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节，并用日志分级与断点调试固定变量。（记录 S6222-0239/1） 证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 Bluetooth SIG 规范页的版本与访问日期。（记录 S6222-0239/2）

在 D05-deepen-012 的证据表中补一行：日志必须带单调时间戳（ms）、模块名、任务名与上下文键（如 conn_id/client_id），否则无法对齐多任务。（D05-deepen-012）（编号 S6222-0239）。具体到 D05-deepen-012：gdb/lldb 条件断点可按 errno、len 或句柄过滤；嵌入式用 J-Link/ST-Link 或 idf.py monitor 加 backtrace。（D05-deepen-012）。具体到 D05-deepen-012：ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节。

面向 BLE GATT/GAP 连接与通知的交叉验证：GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03/0x05/0x06/0x07/0x08/0x0C/0x0D/0x0E/0x0F，与 S6222-0239 对应的日志/抓包时间窗一并归档（D05-deepen-012）。面向 BLE GATT/GAP 连接与通知的交叉验证：nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流，与 S6222-0239 对应的日志/抓包时间窗一并归档（D05-deepen-012）。编号 S6222-0239（D05-deepen-012）的算例条件：CRC16=0xABEE，帧长 110 B，信号 -47 dBm，重试退避 4 s，预算 942+582 token（USD 0.000981）。

复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测（补充：见「深化：面向BLE GATT的日志分级与断点调试全流程——抓包/串口命令审批与沙箱」）。（记录 S6222-0239/3） 本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期。（记录 S6222-0239/4）

工作底稿里应保留这一条：典型故障现象：写特征返回 ATT 0x0D（D05-deepen-012 / S6222-0239）（补充：见「深化：面向BLE GATT的日志分级与断点调试全流程——抓包/串口命令审批与沙箱」）。针对日志分级与断点调试的落地：日志样例：I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms；把 D05-deepen-012 的判定结果写入 S6222-0239。现场核对项（D05-deepen-012）：日志样例：E (8120) bt_gatt: ATT error 0x0D invalid attribute value length handle=0x0024，同时保留 S6222-0239 的原始输出。本页 D05-deepen-012 的种子算例（S6222-0239）：帧长 110 B、CRC16=0xABEE、RSSI -47 dBm、退避 4 s、输入约 942 token/输出约 582 token（USD 0.000981）。

本页 D05-deepen-012 的讨论边界限定在 BLE GATT/GAP 连接与通知：不做无关 refactor，只围绕日志分级与断点调试收集可验证证据，种子 6222 示例：帧长 110 B、CRC16=0xABEE、RSSI -47 dBm、退避 4 s、输入约 942 token/输出约 582 token（示例单价折算 USD 0.000981）。（记录 S6222-0239/5） 记录 D05-deepen-012/S6222-0239 的示例参数：110 B 帧、0xABEE 校验、-47 dBm、4 s 退避、942/582 token（USD 0.000981）。复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新（补充：见「深化：面向BLE GATT的日志分级与断点调试全流程——抓包/串口命令审批与沙箱」）。（记录 S6222-0239/6）

工作底稿里应保留这一条：CCCD 没有写入或写入了错误句柄（D05-deepen-012 / S6222-0239）。面向 BLE GATT/GAP 连接与通知的交叉验证：日志级别过低丢失关键错误，或无时间戳/任务名导致无法关联，与 S6222-0239 对应的日志/抓包时间窗一并归档（D05-deepen-012）。现场记录要点：编译时保留符号与 -Og 调试信息，记录 ELF 版本哈希；填写时附上 D05-deepen-012 与编号 S6222-0239。

## 方法要点（8 条）（D05-deepen-012）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `bluetoothctl` 的退出码/摘要，再决定是否修改配置或代码。记录 D05-deepen-012：对象 BLE GATT/GAP 连接与通知，方法日志分级与断点调试，验收命令 `bluetoothctl`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 Bluetooth SIG 规范页，噪声日志先裁剪并保留行号。本页输入标识 logs-breakpoints-ble-gatt-capture-perm，来源锚点 Bluetooth SIG 规范页，算例/预算种子 6222 示例：帧长 110 B、CRC16=0xABEE、RSSI -47 dBm、退避 4 s、输入约 942 token/输出约 582 token（示例单价折算 USD 0.000981）。
3. **事实参数与口径。** 引用官方来源 Bluetooth SIG 规范页时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D05-deepen-012：ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节；寄存器/字段 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D05-deepen-012：先执行 `bluetoothctl` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖在状态入口/出口、错误分支与超时点加结构化日志（键=值）。与异常路径；保留 `bluetoothctl` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D05-deepen-012）：在状态入口/出口、错误分支与超时点加结构化日志（键=值）。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：连接参数与手机策略不兼容导致监督超时；次级风险：CCCD 没有写入或写入了错误句柄。两者都应写成反例/失败注入并加入回归集。反例记录（D05-deepen-012）：连接参数与手机策略不兼容导致监督超时；次级风险 CCCD 没有写入或写入了错误句柄。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D05-deepen-012）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D05-deepen-012）：下次重跑 `bluetoothctl`，更新来源日期与遗留项清单。

## 取材命令与落地模板（D05-deepen-012）

以下命令按 BLE GATT/GAP 连接与通知与日志分级与断点调试的路径改写后执行，输出与版本需保存到证据目录（记录 D05-deepen-012）（补充：见「深化：面向BLE GATT的日志分级与断点调试全流程——抓包/串口命令审批与沙箱」）。

```bash
bluetoothctl
btmon -w ble.btsnoop
btmgmt info
hcitool lescan --duplicates
nrfutil device list && west build -b nrf52840dk_nrf52840 && west flash
# 日志分级与断点调试 记录：在状态入口/出口、错误分支与超时点加结构化日志（键=值）。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 6222 示例：帧长 110 B、CRC16=0xABEE、RSSI -47 dBm、退避 4 s、输入约 942 token/输出约 582 token（示例单价折算 USD 0.000981）
sha256sum evidence_D05-deepen-012.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-deepen-012）

```text
# 观测点：nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流
# 假设 1：连接参数与手机策略不兼容导致监督超时
# 假设 2：CCCD 没有写入或写入了错误句柄
# 预期日志样例：I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms
# 注入/回退：把 timeout 设为 100 ms 复现断连 → 采集证据 → 恢复环境
# 判定：连接保持 10 min 无断开
# 方法要点：在状态入口/出口、错误分支与超时点加结构化日志（键=值）。；编译时保留符号与 -Og 调试信息，记录 ELF 版本哈希。
```

## 风险与证据矩阵（D05-deepen-012）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：面向BLE GATT的日志分级与断点调试全流程…」核对：连上后 30 s 断开 | 监督超时小于 (1+latency)×interval×2 或丢包 | btmon/btsnoop + 连接参数日志 | timeout ≥ 2×(1+latency)×interval 且实测保持 10… |
| 检查维度 2 | 「深化：面向BLE GATT的日志分级与断点调试全流程…」核对：写特征返回 ATT 0x0D | 写入长度与特性值长度不符 | GATT 表 + btmon ATT Write 请求 | 长度/偏移与 GATT 定义一致且返回 0x00 |
| 检查维度 3 | 「深化：面向BLE GATT的日志分级与断点调试全流程…」核对：notify 不触发 | 客户端未写 CCCD 0x2902 或未使能 | btmon Handle Value Indication/Notification | CCCD=0x0001 且每次 notify 有 ATT 包 |
| 检查维度 4 | 「深化：面向BLE GATT的日志分级与断点调试全流程…」核对：在状态入口/出口、错误分支与超时点加结构化日志（键=值）。| 是否满足「在状态入口/出口、错误分支与超时点加结构化日志（键=值）。」 | 命令 `bluetoothctl` 输出/日志 | 通过 / 需复核（D05-deepen-012） |
| 检查维度 5 | 「深化：面向BLE GATT的日志分级与断点调试全流程…」核对：编译时保留符号与 -Og 调试信息，记录 ELF 版本哈希。| 是否满足「编译时保留符号与 -Og 调试信息，记录 ELF 版本哈希。」 | 命令 `bluetoothctl` 输出/日志 | 通过 / 需复核（D05-deepen-012） |

## 预算与权限边界表（D05-deepen-012）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 942 token / 输出约 582 token | 按示例单价折算 USD 0.000981；种子 6222 示例：帧长 110 B、CRC16=0xABEE、RSSI -47 dBm、退避 4 s、输入约 942 token/输出约 582 token（示例单价折算 USD 0.000981） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -47 dBm，帧长 110 B，CRC16=0xABEE | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-deepen-012 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 常见误区（D05-deepen-012）

- **误区 1：** 把「连接参数与手机策略不兼容导致监督超时」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-deepen-012）。纠正：CCCD 没有写入或写入了错误句柄（记录 D05-deepen-012）。
- **误区 2：** 未核对版本与来源就引用参数：Bluetooth SIG 规范页的适用版本/章节需与 BLE GATT/GAP 连接与通知匹配（D05-deepen-012）。纠正：特征长度/偏移校验缺失返回 0x0D（记录 D05-deepen-012）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 CCCD 没有写入或写入了错误句柄，必须保留失败输出与 diff（D05-deepen-012）。纠正：日志级别过低丢失关键错误，或无时间戳/任务名导致无法关联（记录 D05-deepen-012）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 6222 示例：帧长 110 B、CRC16=0xABEE、RSSI -47 dBm、退避 4 s、输入约 942 token/输出约 582 token（示例单价折算 USD 0.000981） 仅作口径说明，上板需仪器与环境记录（D05-deepen-012）。纠正：连接参数与手机策略不兼容导致监督超时（记录 D05-deepen-012）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-deepen-012）。纠正：CCCD 没有写入或写入了错误句柄（记录 D05-deepen-012）。

## 验收核对表（D05-deepen-012）

- [ ] 在状态入口/出口、错误分支与超时点加结构化日志（键=值）。（D05-deepen-012）
- [ ] 编译时保留符号与 -Og 调试信息，记录 ELF 版本哈希。（D05-deepen-012）
- [ ] 用 idf.py monitor / gdb-multiarch / J-Link RTT 实时查看，必要时设置条件断点。（D05-deepen-012）
- [ ] 把日志、抓包时间线和寄存器快照合并到同一时间轴，标注假设与差异。（D05-deepen-012）
- [ ] 连接保持 10 min 无断开（D05-deepen-012）
- [ ] ATT 错误码在异常注入时稳定返回 0x0D（D05-deepen-012）
- [ ] 已保存 `bluetoothctl` 的原始输出、退出码与版本/日期（2026-12-16）（D05-deepen-012）
- [ ] 已核对 Bluetooth SIG 规范页的适用版本/章节并标注来源（D05-deepen-012）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-deepen-012）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-deepen-012）

## 参考与互链（D05-deepen-012）

- 基础页：[r05-012-logs-breakpoints-ble-gatt.md](r05-012-logs-breakpoints-ble-gatt.md)
- 同模块关联：[r05-deepen-090-fix-regression-ota-update-cross-tool.md](r05-deepen-090-fix-regression-ota-update-cross-tool.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 来源与访问日期（D05-deepen-012）

以下来源用于「深化：面向BLE GATT的日志分级与断点调试全流程——抓包…」 口径核对（记录 D05-deepen-012），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-012）
- ESP-IDF NimBLE GATT 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-012）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-012）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-012）
- ESP-IDF ESP32-C6 蓝牙文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-012）

---

**上一篇**：[BLE GATT/GAP 连接与通知最小可复现构建：证据、命令与回归——网络出口、代理与](./r05-deepen-011-min-repro-ble-gatt-egress-offline.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BLE GATT/GAP 连接与通知的Core Dump 与回溯分析：AI 辅助调试实战](./r05-deepen-013-core-dump-ble-gatt-mcp-perm.md)
