---
title: "BLE GATT/GAP 连接与通知的寄存器/配置差异对比：AI 辅助调试实战"
description: "BLE GATT/GAP 连接与通知场景下的寄存器/配置差异对比：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "AI辅助调试", "ble-gatt", "topic/ble"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "Bluetooth SIG 规范页 · https://www.bluetooth.com/specifications/specs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF NimBLE GATT 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF Connect SDK 文档 · https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-C6 蓝牙文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# BLE GATT/GAP 连接与通知的寄存器/配置差异对比：AI 辅助调试实战

「BLE GATT/GAP 连接与通知的寄存器/配置差异对比：AI 辅助调试实战」不假设读者已记住手册细节，因此把对象「BLE GATT/GAP 连接与通知」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-new-019）。本页按寄存器/配置差异对比组织：验收命令为 `bluetoothctl`，通过标准为「保存正常与异常场景下的完整寄存器/配置 dump 及时间点（补充：见「BLE GATT/GAP 连接与通知的寄存器/配置差异对比：AI 辅助调试实战」）。」，核验日期 2026-12-16；算例口径种子 6888 示例：帧长 56 B、CRC16=0x4268、RSSI -53 dBm、退避 8 s、输入约 1608 token/输出约 288 token（示例单价折算 USD 0.000828）。

## 场景事实卡：BLE GATT/GAP 连接与通知的寄…（D05-new-019）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | BLE GATT/GAP 连接与通知 · 记录 D05-new-019 |
| 主题焦点 | BLE GATT/GAP 连接与通知场景下的寄存器/配置差异对比：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16） · 记录 D05-new-019 |
| 关键参数/锚点 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31… · 记录 D05-new-019 |
| 寄存器/环境/约束 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03… · 记录 D05-new-019 |
| 主验证命令 | `bluetoothctl` · 记录 D05-new-019 |
| 验收指标 | 保存正常与异常场景下的完整寄存器/配置 dump 及时间点。· 记录 D05-new-019 |
| 适用版本/核验日期 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4；核验日期：2026-12-16 · 记录 D05-new-019 |

## 关键字段与命令速查表：BLE GATT/GAP 连接与通知的寄存器…（D05-new-019）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4 | 页面对象 BLE GATT（D05-new-019） |
| 关键参数与范围 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | nRF52840 32 MHz HFXO 晶振、32.768 kHz LFXO、ANT 50 Ω 匹配、DEC1–DEC6 去耦、SWDIO/SWCLK、复位 nRESET | 按板级设计与数据手册检查 |
| 常用命令 | bluetoothctl ; btmon -w ble.btsnoop ; btmgmt info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms ; W (15320) bt: supervision timeout, reason=0x08 ; E (8120) bt_gatt: ATT error 0x0D… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 6888 示例：帧长 56 B、CRC16=0x4268、RSSI -53 dBm、退避 8 s、输入约 1608 token/输出约 288 token（示例单价折算 USD 0.000828） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | bt-sig；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-new-019 的版本、链接与复查周期 |

## 本页事实清单（D05-new-019）

- **事实 1：** ATT_MTU 默认 23 字节（ATT 头 3 字节，默认通知有效载荷约 20 字节），可通过 Exchange MTU 协商至最大 517 字节。（D05-new-019）
- **事实 2：** BLE 经典广播 PDU 载荷 37 字节 = AdvA 6 字节 + AdvData 31 字节；扩展广播由 BLE 5 扩展链路支持。（D05-new-019）
- **事实 3：** CCCD（UUID 0x2902）写 0x0001 使能通知，写 0x0002 使能指示；指示需要 ATT 确认，通知不需要。（D05-new-019）
- **事实 4：** 连接参数必须满足 supervision_timeout > (1 + slave_latency) × connection_interval × 2，例如 interval=30 ms、latency=4 时 timeout 应 >300 ms。（D05-new-019）
- **事实 5：** nRF52840 支持 BLE 5（2 Mbps PHY、LE 长包 251 字节）与 802.15.4；ESP32-C3/S3 支持 BLE 5；ESP32-C6 支持 BLE 5 与 802.15.4。（D05-new-019）
- **事实 6：** 寄存器检查需记录芯片型号、SDK 版本、地址、复位值、当前值与读写属性。（D05-new-019）
- **事实 7：** 只读/写 1 清除（W1C）/自清除位不能按普通读写理解，写回读值可能误清中断。（D05-new-019）
- **事实 8：** 对比两份配置（正常 vs 异常）时按功能块分组：射频、时钟、GPIO、DMA、协议栈选项。（D05-new-019）
- **事实 9：** 读回寄存器后要回读确认，特别是间接寻址/页切换寄存器（如 SPI 屏、射频芯片 bank）。（D05-new-019）
- **事实 10：** 种子 6888 示例：帧长 56 B、CRC16=0x4268、RSSI -53 dBm、退避 8 s、输入约 1608 token/输出约 288 token（示例单价折算 USD 0.000828）（D05-new-019）

## 工程边界与上下文：BLE GATT/GAP 连接与通知的寄…（D05-new-019）

本页 D05-new-019 处理「BLE GATT/GAP 连接与通知的寄存器/配置差异对比：AI 辅助调试实战」，对象锁定为 BLE GATT/GAP 连接与通知，方法以寄存器/配置差异对比为主线，先固定种子 6888 示例：帧长 56 B、CRC16=0x4268、RSSI -53 dBm、退避 8 s、输入约 1608 token/输出约 288 token（示例单价折算 USD 0.000828）。（记录 S6888-6541/1） 把正常与异常现象都转为可判定条目，并保存到 BLE GATT/GAP 连接与通知的证据目录；参数 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节。（记录 S6888-6541/2）

在 D05-new-019 的核查（编号 S6888-6541）中，ATT_MTU 默认 23 字节（ATT 头 3 字节，默认通知有效载荷约 20 字节），可通过 Exchange MTU 协商至最大 517 字节。（D05-new-019）。复核 D05-new-019 时逐字确认：CCCD（UUID 0x2902）写 0x0001 使能通知，写 0x0002 使能指示；指示需要 ATT 确认，通知不需要。（D05-new-019）（S6888-6541）。复核清单第 D05-new-019 项：nRF52840 支持 BLE 5（2 Mbps PHY、LE 长包 251 字节）与 802.15.4；ESP32-C3/S3 支持 BLE 5；ESP32-C6 支持 BLE 5 与 802.15.4。（D05-new-019）（编号 S6888-6541）。

在执行记录中补充：寄存器检查需记录芯片型号、SDK 版本、地址、复位值、当前值与读写属性。（D05-new-019），并由 D05-new-019 的验收清单核对（S6888-6541）。针对寄存器/配置差异对比的落地：对比两份配置（正常 vs 异常）时按功能块分组：射频、时钟、GPIO、DMA、协议栈选项。（D05-new-019）；把 D05-new-019 的判定结果写入 S6888-6541。本页 S6888-6541 复算样例：0x4268（CRC16）、56 B 载荷、-53 dBm、8 s、1608/288 token、USD 0.000828，记录于 D05-new-019。

事实依据来自 Bluetooth SIG 规范页与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节（补充：见「BLE GATT/GAP 连接与通知的寄存器/配置差异对比：AI 辅助调试实战」）。（记录 S6888-6541/3） 本页算例/预算口径：种子 6888 示例：帧长 56 B、CRC16=0x4268、RSSI -53 dBm、退避 8 s、输入约 1608 token/输出约 288 token（示例单价折算 USD 0.000828）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S6888-6541/4）

在 D05-new-019 的核查（编号 S6888-6541）中，种子 6888 示例：帧长 56 B、CRC16=0x4268、RSSI -53 dBm、退避 8 s、输入约 1608 token/输出约 288 token（示例单价折算 USD 0.000828）（D05-new-019）。把上述事实落到 BLE GATT/GAP 连接与通知场景：GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03/0x05/0x06/0x07/0x08/0x0C/0x0D/0x0E/0x0F，最终以 `bluetoothctl` 输出复核（D05-new-019 / S6888-6541）（补充：见「BLE GATT/GAP 连接与通知的寄存器/配置差异对比：AI 辅助调试实战」）。在 D05-new-019 的核查（编号 S6888-6541）中，nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流。示例值核对行（D05-new-019 / S6888-6541）：56 B、CRC16=0x4268、-53 dBm、退避 8 s、token 1608/288、费用 USD 0.000828。

把「BLE GATT/GAP 连接与通知的寄存器/配置差异对比：AI 辅助调试实战」当作一次可复跑的小工程（D05-new-019）：对象 BLE GATT/GAP 连接与通知，关键约束 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节，并用寄存器/配置差异对比固定变量。（记录 S6888-6541/5） 本页 D05-new-019 的种子算例（S6888-6541）：帧长 56 B、CRC16=0x4268、RSSI -53 dBm、退避 8 s、输入约 1608 token/输出约 288 token（USD 0.000828）。完成后把本页 D05-new-019 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S6888-6541/6）

在 D05-new-019 的证据表中补一行：典型故障现象：写特征返回 ATT 0x0D（编号 S6888-6541）。结合 BLE GATT/GAP 连接与通知的现场条件，日志样例：I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms；在 D05-new-019 中以 `bluetoothctl` 复验并登记 S6888-6541。现场核对项（D05-new-019）：日志样例：E (8120) bt_gatt: ATT error 0x0D invalid attribute value length handle=0x0024，同时保留 S6888-6541 的原始输出。

## 交付要点（8 条）（D05-new-019）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `bluetoothctl` 的退出码/摘要，再决定是否修改配置或代码。记录 D05-new-019：对象 BLE GATT/GAP 连接与通知，方法寄存器/配置差异对比，验收命令 `bluetoothctl`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 Bluetooth SIG 规范页，噪声日志先裁剪并保留行号。本页输入标识 register-diff-ble-gatt，来源锚点 Bluetooth SIG 规范页，算例/预算种子 6888 示例：帧长 56 B、CRC16=0x4268、RSSI -53 dBm、退避 8 s、输入约 1608 token/输出约 288 token（示例单价折算 USD 0.000828）。
3. **事实参数与口径。** 引用官方来源 Bluetooth SIG 规范页时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D05-new-019：ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节；寄存器/字段 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D05-new-019：先执行 `bluetoothctl` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D05-new-019）：保存正常与异常场景下的完整寄存器/配置 dump 及时间点。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：连接参数与手机策略不兼容导致监督超时；次级风险：CCCD 没有写入或写入了错误句柄。两者都应写成反例/失败注入并加入回归集。反例记录（D05-new-019）：连接参数与手机策略不兼容导致监督超时；次级风险 CCCD 没有写入或写入了错误句柄。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D05-new-019）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D05-new-019）：下次重跑 `bluetoothctl`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D05-new-019）

以下命令按 BLE GATT/GAP 连接与通知与寄存器/配置差异对比的路径改写后执行，输出与版本需保存到证据目录（记录 D05-new-019）（补充：见「BLE GATT/GAP 连接与通知的寄存器/配置差异对比：AI 辅助调试实战」）。

```bash
bluetoothctl
btmon -w ble.btsnoop
btmgmt info
hcitool lescan --duplicates
nrfutil device list && west build -b nrf52840dk_nrf52840 && west flash
# 寄存器/配置差异对比 记录：保存正常与异常场景下的完整寄存器/配置 dump 及时间点。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 6888 示例：帧长 56 B、CRC16=0x4268、RSSI -53 dBm、退避 8 s、输入约 1608 token/输出约 288 token（示例单价折算 USD 0.000828）
sha256sum evidence_D05-new-019.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-new-019）

```text
# 观测点：nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流
# 假设 1：连接参数与手机策略不兼容导致监督超时
# 假设 2：CCCD 没有写入或写入了错误句柄
# 预期日志样例：I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms
# 注入/回退：把 timeout 设为 100 ms 复现断连 → 采集证据 → 恢复环境
# 判定：连接保持 10 min 无断开
# 方法要点：保存正常与异常场景下的完整寄存器/配置 dump 及时间点。；按模块分组 diff，标注地址、字段、期望值与实际值。
```

## 风险与证据矩阵（D05-new-019）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「BLE GATT/GAP 连接与通知的寄存器…」核对：连上后 30 s 断开 | 监督超时小于 (1+latency)×interval×2 或丢包 | btmon/btsnoop + 连接参数日志 | timeout ≥ 2×(1+latency)×interval 且实测保持 10… |
| 检查维度 2 | 「BLE GATT/GAP 连接与通知的寄存器…」核对：写特征返回 ATT 0x0D | 写入长度与特性值长度不符 | GATT 表 + btmon ATT Write 请求 | 长度/偏移与 GATT 定义一致且返回 0x00 |
| 检查维度 3 | 「BLE GATT/GAP 连接与通知的寄存器…」核对：notify 不触发 | 客户端未写 CCCD 0x2902 或未使能 | btmon Handle Value Indication/Notification | CCCD=0x0001 且每次 notify 有 ATT 包 |
| 检查维度 4 | 「BLE GATT/GAP 连接与通知的寄存器…」核对：保存正常与异常场景下的完整寄存器/配置 dump 及时间点。| 是否满足「保存正常与异常场景下的完整寄存器/配置 dump 及时间点。」 | 命令 `bluetoothctl` 输出/日志 | 通过 / 需复核（D05-new-019） |
| 检查维度 5 | 「BLE GATT/GAP 连接与通知的寄存器…」核对：按模块分组 diff，标注地址、字段、期望值与实际值。| 是否满足「按模块分组 diff，标注地址、字段、期望值与实际值。」 | 命令 `bluetoothctl` 输出/日志 | 通过 / 需复核（D05-new-019） |

## 预算与权限边界表（D05-new-019）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1608 token / 输出约 288 token | 按示例单价折算 USD 0.000828；种子 6888 示例：帧长 56 B、CRC16=0x4268、RSSI -53 dBm、退避 8 s、输入约 1608 token/输出约 288 token（示例单价折算 USD 0.000828） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -53 dBm，帧长 56 B，CRC16=0x4268 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-new-019 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 失败样例与纠正（D05-new-019）

- **误区 1：** 把「连接参数与手机策略不兼容导致监督超时」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-new-019）。纠正：CCCD 没有写入或写入了错误句柄（记录 D05-new-019）。
- **误区 2：** 未核对版本与来源就引用参数：Bluetooth SIG 规范页的适用版本/章节需与 BLE GATT/GAP 连接与通知匹配（D05-new-019）。纠正：特征长度/偏移校验缺失返回 0x0D（记录 D05-new-019）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 CCCD 没有写入或写入了错误句柄，必须保留失败输出与 diff（D05-new-019）。纠正：页切换寄存器未切页读错地址；未区分复位值与运行值；写 1 清除位误操作（记录 D05-new-019）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 6888 示例：帧长 56 B、CRC16=0x4268、RSSI -53 dBm、退避 8 s、输入约 1608 token/输出约 288 token（示例单价折算 USD 0.000828） 仅作口径说明，上板需仪器与环境记录（D05-new-019）。纠正：连接参数与手机策略不兼容导致监督超时（记录 D05-new-019）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-new-019）。纠正：CCCD 没有写入或写入了错误句柄（记录 D05-new-019）。

## 交付前自查（D05-new-019）

- [ ] 保存正常与异常场景下的完整寄存器/配置 dump 及时间点。（D05-new-019）
- [ ] 按模块分组 diff，标注地址、字段、期望值与实际值。（D05-new-019）
- [ ] 对照数据手册/参考手册确认复位值、位域与副作用。（D05-new-019）
- [ ] 修改单个字段验证因果关系并回读确认。（D05-new-019）
- [ ] 连接保持 10 min 无断开（D05-new-019）
- [ ] ATT 错误码在异常注入时稳定返回 0x0D（D05-new-019）
- [ ] 已保存 `bluetoothctl` 的原始输出、退出码与版本/日期（2026-12-16）（D05-new-019）
- [ ] 已核对 Bluetooth SIG 规范页的适用版本/章节并标注来源（D05-new-019）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-new-019）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-new-019）

## 关联阅读（D05-new-019）

- 配套深化页：[r05-deepen-019-register-diff-ble-gatt-failure-postmortem.md](r05-deepen-019-register-diff-ble-gatt-failure-postmortem.md)
- 同模块关联：[r05-017-instrument-capture-ble-gatt.md](r05-017-instrument-capture-ble-gatt.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 来源与访问日期（D05-new-019）

以下来源用于「BLE GATT/GAP 连接与通知的寄存器/配置差异对比：AI…」 口径核对（记录 D05-new-019），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-019）
- ESP-IDF NimBLE GATT 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-019）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-019）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-019）
- ESP-IDF ESP32-C6 蓝牙文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-019）

---

**上一篇**：[面向BLE GATT的故障注入与边界复现全流程](./r05-018-fault-inject-ble-gatt.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BLE GATT/GAP 连接与通知：修复验证与回归防复发排错手册](./r05-020-fix-regression-ble-gatt.md)
