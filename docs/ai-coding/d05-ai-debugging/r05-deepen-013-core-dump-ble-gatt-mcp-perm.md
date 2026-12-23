---
title: "深化：BLE GATT/GAP 连接与通知的Core Dump 与回溯分析：AI 辅助调试实战——MCP 工具权限与数据外发"
description: "MCP 工具权限与数据外发：围绕「BLE GATT/GAP 连接与通知的Core Dump 与回溯分析：AI 辅助调试实战」补充 BLE GATT/GAP 连接与通知的失败假设复盘、跨工具对照、弱网/并发注入与回归证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "AI辅助调试", "ble-gatt", "topic/ble"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d05-ai-debugging/r05-013-core-dump-ble-gatt.md"
sources:
  - "Bluetooth SIG 规范页 · https://www.bluetooth.com/specifications/specs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF NimBLE GATT 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF Connect SDK 文档 · https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-C6 蓝牙文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# BLE GATT/GAP 连接与通知的Core Dump 与回溯分析：AI 辅助调试实战——MCP 工具权限与数据外发

「深化：BLE GATT/GAP 连接与通知的Core Dump 与回溯分析：AI 辅助调试实战——MCP 工具权限与数据外发」不假设读者已记住手册细节，因此把对象「BLE GATT/GAP 连接与通知」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-deepen-013）。本页按 Core Dump 与回溯分析组织：验收命令为 `bluetoothctl`，通过标准为「复现故障并保存完整日志与 coredump（flash 读取或 UART base64）（补充：见「深化：BLE GATT/GAP 连接与通知的Core Dump 与回溯分析：AI 辅助调试实战——MCP 工具权限与数据外发」）。」，核验日期 2026-12-16；算例口径种子 6319 示例：帧长 87 B、CRC16=0xC7FF、RSSI -89 dBm、退避 16 s、输入约 1039 token/输出约 199 token（示例单价折算 USD 0.00055）。

## 本页信息卡：深化：BLE GATT/GAP…（D05-deepen-013）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | BLE GATT/GAP 连接与通知 · 记录 D05-deepen-013 |
| 主题焦点 | MCP 工具权限与数据外发：围绕「BLE GATT/GAP 连接与通知的Core Dump 与回溯分析：AI 辅助调试实战」补充 BLE GATT/GAP 连接与通知的失败假设复盘、跨工具对照、弱网… · 记录 D05-deepen-013 |
| 关键参数/锚点 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31… · 记录 D05-deepen-013 |
| 寄存器/环境/约束 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03… · 记录 D05-deepen-013 |
| 主验证命令 | `bluetoothctl` · 记录 D05-deepen-013 |
| 验收指标 | 复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。· 记录 D05-deepen-013 |
| 适用版本/核验日期 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4；核验日期：2026-12-16 · 记录 D05-deepen-013 |

## 关键字段与命令速查表：深化：BLE GATT/GAP…（D05-deepen-013）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4 | 页面对象 BLE GATT（D05-deepen-013） |
| 关键参数与范围 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | nRF52840 32 MHz HFXO 晶振、32.768 kHz LFXO、ANT 50 Ω 匹配、DEC1–DEC6 去耦、SWDIO/SWCLK、复位 nRESET | 按板级设计与数据手册检查 |
| 常用命令 | bluetoothctl ; btmon -w ble.btsnoop ; btmgmt info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms ; W (15320) bt: supervision timeout, reason=0x08 ; E (8120) bt_gatt: ATT error 0x0D… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 6319 示例：帧长 87 B、CRC16=0xC7FF、RSSI -89 dBm、退避 16 s、输入约 1039 token/输出约 199 token（示例单价折算 USD 0.00055） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | bt-sig；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-deepen-013 的版本、链接与复查周期 |

## 数据与来源事实（D05-deepen-013）

- **事实 1：** ATT_MTU 默认 23 字节（ATT 头 3 字节，默认通知有效载荷约 20 字节），可通过 Exchange MTU 协商至最大 517 字节。（D05-deepen-013）
- **事实 2：** BLE 经典广播 PDU 载荷 37 字节 = AdvA 6 字节 + AdvData 31 字节；扩展广播由 BLE 5 扩展链路支持。（D05-deepen-013）
- **事实 3：** CCCD（UUID 0x2902）写 0x0001 使能通知，写 0x0002 使能指示；指示需要 ATT 确认，通知不需要。（D05-deepen-013）
- **事实 4：** 连接参数必须满足 supervision_timeout > (1 + slave_latency) × connection_interval × 2，例如 interval=30 ms、latency=4 时 timeout 应 >300 ms。（D05-deepen-013）
- **事实 5：** nRF52840 支持 BLE 5（2 Mbps PHY、LE 长包 251 字节）与 802.15.4；ESP32-C3/S3 支持 BLE 5；ESP32-C6 支持 BLE 5 与 802.15.4。（D05-deepen-013）
- **事实 6：** ESP-IDF 支持 coredump 到 flash/UART，开启 CONFIG_ESP_COREDUMP_ENABLE 并预留分区。（D05-deepen-013）
- **事实 7：** espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf 可还原任务栈、寄存器与回溯。（D05-deepen-013）
- **事实 8：** Cortex-M 用 CFSR/HFSR/MMFAR/BFAR 判定总线错误、入栈错误或非法指令。（D05-deepen-013）
- **事实 9：** addr2line 需要与固件完全一致的 ELF（同一次构建），否则行号与函数名错误。（D05-deepen-013）
- **事实 10：** 种子 6319 示例：帧长 87 B、CRC16=0xC7FF、RSSI -89 dBm、退避 16 s、输入约 1039 token/输出约 199 token（示例单价折算 USD 0.00055）（D05-deepen-013）

## 工程边界与上下文：深化：BLE GATT/GAP…（D05-deepen-013）

页面 D05-deepen-013 以 BLE GATT/GAP 连接与通知为中心，不做范围外改动；主线 Core Dump 与回溯分析，种子 6319 示例：帧长 87 B、CRC16=0xC7FF、RSSI -89 dBm、退避 16 s、输入约 1039 token/输出约 199 token（示例单价折算 USD 0.00055）。（记录 S6319-3485/1） 若日志或抓包与预期不符，先复核 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37… 与版本信息，再调整假设（D05-deepen-013）。（记录 S6319-3485/2）

检查 D05-deepen-013 时不要漏掉：日志样例：E (8120) bt_gatt: ATT error 0x0D invalid attribute value length handle=0x0024；把它对应到编号 S6319-3485 的命令输出。具体到 D05-deepen-013：CCCD 没有写入或写入了错误句柄。将用错 ELF 版本导致回溯全部错位；coredump 未脱敏即上传公共工单列为 D05-deepen-013 的必填证据（编号 S6319-3485）。

针对 Core Dump 与回溯分析的落地：复现故障并保存完整日志与 coredump（flash 读取或 UART base64）；把 D05-deepen-013 的判定结果写入 S6319-3485。从 BLE GATT/GAP 连接与通知的观测点出发，检查线程/任务栈与异常寄存器，定位野指针/栈溢出/非法访问；D05-deepen-013 的复跑结果记入 S6319-3485。编号 S6319-3485（D05-deepen-013）的算例条件：CRC16=0xC7FF，帧长 87 B，信号 -89 dBm，重试退避 16 s，预算 1039+199 token（USD 0.00055）。

事实依据来自 Bluetooth SIG 规范页与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节（补充：见「深化：BLE GATT/GAP 连接与通知的Core Dump 与回溯分析：AI 辅助调试实战——MCP 工具权限与数据外发」）。（记录 S6319-3485/3） 最终交付包含：证据包、命令记录、种子 6319 示例：帧长 87 B、CRC16=0xC7FF、RSSI -89 dBm、退避 16 s、输入约 1039 token/输出约 199 token（示例单价折算 USD 0.00055） 的预算说明、风险清单与验收签字。（记录 S6319-3485/4）

围绕 D05-deepen-013，ATT_MTU 默认 23 字节（ATT 头 3 字节，默认通知有效载荷约 20 字节），可通过 Exchange MTU 协商至最大 517 字节。（D05-deepen-013）；该条对应记录编号 S6319-3485。针对 Core Dump 与回溯分析的落地：CCCD（UUID 0x2902）写 0x0001 使能通知，写 0x0002 使能指示；指示需要 ATT 确认，通知不需要。（D05-deepen-013）；把 D05-deepen-013 的判定结果写入 S6319-3485。本页证据要求写明：nRF52840 支持 BLE 5（2 Mbps PHY、LE 长包 251 字节）与 802.15.4；ESP32-C3/S3 支持 BLE 5；ESP32-C6 支持 BLE 5 与 802.15.4。（D05-deepen-013），并据此记录 S6319-3485（补充：见「深化：BLE GATT/GAP 连接与通知的Core Dump 与回溯分析：AI 辅助调试实战——MCP 工具权限与数据外发」）。示例值核对行（D05-deepen-013 / S6319-3485）：87 B、CRC16=0xC7FF、-89 dBm、退避 16 s、token 1039/199、费用 USD 0.00055。

把「深化：BLE GATT/GAP 连接与通知的Core Dump 与回溯分析：AI 辅助调试实战——MCP…」当作一次可复跑的小工程（D05-deepen-013）：对象 BLE GATT/GAP 连接与通知，关键约束 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节，并用 Core Dump 与回溯分析固定变量。（记录 S6319-3485/5） 示例值核对行（D05-deepen-013 / S6319-3485）：87 B、CRC16=0xC7FF、-89 dBm、退避 16 s、token 1039/199、费用 USD 0.00055。记录 D05-deepen-013 的下一步：按 `bluetoothctl` 复跑并保存输出；若仍失败，把连接参数与手机策略不兼容导致监督超时写成最小反例。（记录 S6319-3485/6）

本页证据要求写明：espcoredump.py info_corefile -t b64 -c coredump.b64 build/app.elf 可还原任务栈、寄存器与回溯（补充：见「深化：BLE GATT/GAP 连接与通知的Core Dump 与回溯分析：AI 辅助调试实战——MCP 工具权限与数据外发」）。（D05-deepen-013），并据此记录 S6319-3485（补充：见「深化：BLE GATT/GAP 连接与通知的Core Dump 与回溯分析：AI 辅助调试实战——MCP 工具权限与数据外发」）。在执行记录中补充：addr2line 需要与固件完全一致的 ELF（同一次构建），否则行号与函数名错误。（D05-deepen-013），并由 D05-deepen-013 的验收清单核对（S6319-3485）。复核 D05-deepen-013 时逐字确认：ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节（S6319-3485）。

## 交付要点（8 条）（D05-deepen-013）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `bluetoothctl` 的退出码/摘要，再决定是否修改配置或代码。记录 D05-deepen-013：对象 BLE GATT/GAP 连接与通知，方法 Core Dump 与回溯分析，验收命令 `bluetoothctl`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 Bluetooth SIG 规范页，噪声日志先裁剪并保留行号。本页输入标识 core-dump-ble-gatt-mcp-perm，来源锚点 Bluetooth SIG 规范页，算例/预算种子 6319 示例：帧长 87 B、CRC16=0xC7FF、RSSI -89 dBm、退避 16 s、输入约 1039 token/输出约 199 token（示例单价折算 USD 0.00055）。
3. **事实参数与口径。** 引用官方来源 Bluetooth SIG 规范页时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D05-deepen-013：ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节；寄存器/字段 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D05-deepen-013：先执行 `bluetoothctl` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。与异常路径；保留 `bluetoothctl` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D05-deepen-013）：复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D05-deepen-013）：连接参数与手机策略不兼容导致监督超时；次级风险 CCCD 没有写入或写入了错误句柄。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 6319 示例：帧长 87 B、CRC16=0xC7FF、RSSI -89 dBm、退避 16 s、输入约 1039 token/输出约 199 token（示例单价折算 USD 0.00055） 记录。边界记录（D05-deepen-013）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `bluetoothctl` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D05-deepen-013）：下次重跑 `bluetoothctl`，更新来源日期与遗留项清单。

## 取材命令与落地模板（D05-deepen-013）

以下命令按 BLE GATT/GAP 连接与通知与 Core Dump 与回溯分析的路径改写后执行，输出与版本需保存到证据目录（记录 D05-deepen-013）（补充：见「深化：BLE GATT/GAP 连接与通知的Core Dump 与回溯分析：AI 辅助调试实战——MCP 工具权限与数据外发」）。

```bash
bluetoothctl
btmon -w ble.btsnoop
btmgmt info
hcitool lescan --duplicates
nrfutil device list && west build -b nrf52840dk_nrf52840 && west flash
# Core Dump 与回溯分析 记录：复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 6319 示例：帧长 87 B、CRC16=0xC7FF、RSSI -89 dBm、退避 16 s、输入约 1039 token/输出约 199 token（示例单价折算 USD 0.00055）
sha256sum evidence_D05-deepen-013.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-deepen-013）

```text
# 观测点：nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流
# 假设 1：连接参数与手机策略不兼容导致监督超时
# 假设 2：CCCD 没有写入或写入了错误句柄
# 预期日志样例：I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms
# 注入/回退：把 timeout 设为 100 ms 复现断连 → 采集证据 → 恢复环境
# 判定：连接保持 10 min 无断开
# 方法要点：复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。；确认 ELF 与固件版本哈希一致，运行 espcoredump/gdb 解析回溯。
```

## 核对、判定与证据矩阵（D05-deepen-013）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：BLE GATT/GAP 连接与通知的Core…」核对：连上后 30 s 断开 | 监督超时小于 (1+latency)×interval×2 或丢包 | btmon/btsnoop + 连接参数日志 | timeout ≥ 2×(1+latency)×interval 且实测保持 10… |
| 检查维度 2 | 「深化：BLE GATT/GAP 连接与通知的Core…」核对：写特征返回 ATT 0x0D | 写入长度与特性值长度不符 | GATT 表 + btmon ATT Write 请求 | 长度/偏移与 GATT 定义一致且返回 0x00 |
| 检查维度 3 | 「深化：BLE GATT/GAP 连接与通知的Core…」核对：notify 不触发 | 客户端未写 CCCD 0x2902 或未使能 | btmon Handle Value Indication/Notification | CCCD=0x0001 且每次 notify 有 ATT 包 |
| 检查维度 4 | 「深化：BLE GATT/GAP 连接与通知的Core…」核对：复现故障并保存完整日志与 coredump（flash 读取或… | 是否满足「复现故障并保存完整日志与 coredump（flash 读取或 UART base64）… | 命令 `bluetoothctl` 输出/日志 | 通过 / 需复核（D05-deepen-013） |
| 检查维度 5 | 「深化：BLE GATT/GAP 连接与通知的Core…」核对：确认 ELF 与固件版本哈希一致，运行 espcoredump… | 是否满足「确认 ELF 与固件版本哈希一致，运行 espcoredump/gdb 解析回溯。」 | 命令 `bluetoothctl` 输出/日志 | 通过 / 需复核（D05-deepen-013） |

## 预算、重试与时间口径（D05-deepen-013）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1039 token / 输出约 199 token | 按示例单价折算 USD 0.00055；种子 6319 示例：帧长 87 B、CRC16=0xC7FF、RSSI -89 dBm、退避 16 s、输入约 1039 token/输出约 199 token（示例单价折算 USD 0.00055） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -89 dBm，帧长 87 B，CRC16=0xC7FF | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-deepen-013 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 误区与纠正（D05-deepen-013）

- **误区 1：** 把「连接参数与手机策略不兼容导致监督超时」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-deepen-013）。纠正：CCCD 没有写入或写入了错误句柄（记录 D05-deepen-013）。
- **误区 2：** 未核对版本与来源就引用参数：Bluetooth SIG 规范页的适用版本/章节需与 BLE GATT/GAP 连接与通知匹配（D05-deepen-013）。纠正：特征长度/偏移校验缺失返回 0x0D（记录 D05-deepen-013）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 CCCD 没有写入或写入了错误句柄，必须保留失败输出与 diff（D05-deepen-013）。纠正：用错 ELF 版本导致回溯全部错位；coredump 未脱敏即上传公共工单（记录 D05-deepen-013）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 6319 示例：帧长 87 B、CRC16=0xC7FF、RSSI -89 dBm、退避 16 s、输入约 1039 token/输出约 199 token（示例单价折算 USD 0.00055） 仅作口径说明，上板需仪器与环境记录（D05-deepen-013）。纠正：连接参数与手机策略不兼容导致监督超时（记录 D05-deepen-013）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-deepen-013）。纠正：CCCD 没有写入或写入了错误句柄（记录 D05-deepen-013）。

## 验收检查清单（D05-deepen-013）

- [ ] 复现故障并保存完整日志与 coredump（flash 读取或 UART base64）。（D05-deepen-013）
- [ ] 确认 ELF 与固件版本哈希一致，运行 espcoredump/gdb 解析回溯。（D05-deepen-013）
- [ ] 检查线程/任务栈与异常寄存器，定位野指针/栈溢出/非法访问。（D05-deepen-013）
- [ ] 修复后用同一压力用例回归并确认不再产生新的 coredump。（D05-deepen-013）
- [ ] 连接保持 10 min 无断开（D05-deepen-013）
- [ ] ATT 错误码在异常注入时稳定返回 0x0D（D05-deepen-013）
- [ ] 已保存 `bluetoothctl` 的原始输出、退出码与版本/日期（2026-12-16）（D05-deepen-013）
- [ ] 已核对 Bluetooth SIG 规范页的适用版本/章节并标注来源（D05-deepen-013）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-deepen-013）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-deepen-013）

## 参考与互链（D05-deepen-013）

- 基础页：[r05-013-core-dump-ble-gatt.md](r05-013-core-dump-ble-gatt.md)
- 同模块关联：[r05-deepen-093-core-dump-at-uart-automation.md](r05-deepen-093-core-dump-at-uart-automation.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 来源与口径核对（D05-deepen-013）

以下来源用于「深化：BLE GATT/GAP 连接与通知的Core Dump…」 口径核对（记录 D05-deepen-013），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-013）
- ESP-IDF NimBLE GATT 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-013）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-013）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-013）
- ESP-IDF ESP32-C6 蓝牙文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-013）

---

**上一篇**：[面向BLE GATT的日志分级与断点调试全流程——抓包/串口命令审批与沙箱](./r05-deepen-012-logs-breakpoints-ble-gatt-capture-perm.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BLE GATT/GAP 连接与通知：Git Bisect 二分定位排错手册——模型路由、](./r05-deepen-014-git-bisect-ble-gatt-routing-context.md)
