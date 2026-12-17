---
title: "BLE GATT项目 测试计划 字段与判定表"
description: "为 BLE GATT/GAP 连接与通知（nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4）编写 测试计划：字段 测试范围与不在范围、测试环境/硬件/仪器…（第2层 R05，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d03", "round/r05", "规格驱动开发", "新写", "ble-gatt", "topic/ble"]
category: AI 辅助开发
round: R05
updated: 2026-12-16
verified_at: 2026-12-16
manual_ref: "GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03/0x05/0x06/0x07/0x08/0x0C/0x0D/0x0E/0x0F"
sources:
  - "Bluetooth SIG 规范页 · https://www.bluetooth.com/specifications/specs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF NimBLE GATT 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF Connect SDK 文档 · https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-C6 蓝牙文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# BLE GATT项目 测试计划 字段与判定表

「BLE GATT项目 测试计划 字段与判定表」不假设读者已记住手册细节，因此把对象「BLE GATT/GAP 连接与通知」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D03-new-010）。 本页按 测试计划 组织：验收命令为 `bluetoothctl`，通过标准为「测试计划覆盖正常路径、边界、异常与弱网四类，每类给出用例数量与通过阈值（补充：见「BLE GATT项目 测试计划 字段与判定表」）。」，核验日期 2026-12-16；算例口径 种子 3997 示例：帧长 45 B、CRC16=0x008D、RSSI -77 dBm、退避 4 s、输入约 1517 token/输出约 277 token（示例单价折算 USD 0.000788）。

## 本页信息卡：BLE GATT项目 测试计划…（D03-new-010）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | BLE GATT/GAP 连接与通知 · 记录 D03-new-010 |
| 主题焦点 | 为 BLE GATT/GAP 连接与通知（nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4）编写 测试计划：字段… · 记录 D03-new-010 |
| 关键参数/锚点 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31… · 记录 D03-new-010 |
| 寄存器/环境/约束 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03… · 记录 D03-new-010 |
| 主验证命令 | `bluetoothctl` · 记录 D03-new-010 |
| 验收指标 | 测试计划覆盖正常路径、边界、异常与弱网四类，每类给出用例数量与通过阈值。 · 记录 D03-new-010 |
| 适用版本/核验日期 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4；核验日期：2026-12-16 · 记录 D03-new-010 |

## 协议字段与现象速查：BLE GATT项目 测试计划 字段与判定表（D03-new-010）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4 | 页面对象 BLE GATT（D03-new-010） |
| 关键参数与范围 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | nRF52840 32 MHz HFXO 晶振、32.768 kHz LFXO、ANT 50 Ω 匹配、DEC1–DEC6 去耦、SWDIO/SWCLK、复位 nRESET | 按板级设计与数据手册检查 |
| 常用命令 | bluetoothctl ; btmon -w ble.btsnoop ; btmgmt info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms ; W (15320) bt: supervision timeout, reason=0x08 ; E (8120) bt_gatt: ATT error 0x0D… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 3997 示例：帧长 45 B、CRC16=0x008D、RSSI -77 dBm、退避 4 s、输入约 1517 token/输出约 277 token（示例单价折算 USD 0.000788） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | bt-sig；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D03-new-010 的版本、链接与复查周期 |

## 核验事实列表（D03-new-010）

- **事实 1：** 测试计划覆盖正常路径、边界、异常与弱网四类，每类给出用例数量与通过阈值。（D03-new-010）
- **事实 2：** 弱网测试用 tc netem 或衰减器设定明确参数：delay 200 ms、loss 5%、duplicate 1%、reorder 10%。（D03-new-010）
- **事实 3：** 网络协议测试需包含抓包断言（如四步握手完整、无 SYN 重传风暴、CoAP ACK 匹配 Message ID）。（D03-new-010）
- **事实 4：** 硬件在环测试记录板卡序列号、固件 commit、烧录方式与供电条件，保证可复现。（D03-new-010）
- **事实 5：** 退出标准：P0/P1 用例 100% 通过、P2 ≥95%、无未关闭阻断缺陷，并附原始日志/抓包。（D03-new-010）
- **事实 6：** ATT_MTU 默认 23 字节（ATT 头 3 字节，默认通知有效载荷约 20 字节），可通过 Exchange MTU 协商至最大 517 字节。（D03-new-010）
- **事实 7：** BLE 经典广播 PDU 载荷 37 字节 = AdvA 6 字节 + AdvData 31 字节；扩展广播由 BLE 5 扩展链路支持。（D03-new-010）
- **事实 8：** CCCD（UUID 0x2902）写 0x0001 使能通知，写 0x0002 使能指示；指示需要 ATT 确认，通知不需要。（D03-new-010）
- **事实 9：** 连接参数必须满足 supervision_timeout > (1 + slave_latency) × connection_interval × 2，例如 interval=30 ms、latency=4 时 timeout 应 >300 ms。（D03-new-010）
- **事实 10：** 种子 3997 示例：帧长 45 B、CRC16=0x008D、RSSI -77 dBm、退避 4 s、输入约 1517 token/输出约 277 token（示例单价折算 USD 0.000788）（D03-new-010）

## 工程边界与上下文：BLE GATT项目 测试计划…（D03-new-010）

「BLE GATT项目 测试计划 字段与判定表」是 D03-new-010 的核心记录：对象 BLE GATT/GAP 连接与通知，方法 测试计划，所有数值均标注来源/测试条件，种子 3997 示例：帧长 45 B、CRC16=0x008D、RSSI -77 dBm、退避 4 s、输入约 1517 token/输出约 277 token（示例单价折算 USD 0.000788）。（记录 S3997-7894/1） 事实依据来自 Bluetooth SIG 规范页 与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节。（记录 S3997-7894/2）

把以下内容写入 D03-new-010 的复现记录：填写测试计划字段并标注来源（S3997-7894）。 检查 D03-new-010 时不要漏掉：测试计划覆盖正常路径、边界、异常与弱网四类，每类给出用例数量与通过阈值。（D03-new-010）；把它对应到编号 S3997-7894 的命令输出（补充：见「BLE GATT项目 测试计划 字段与判定表」）。 围绕 D03-new-010，网络协议测试需包含抓包断言（如四步握手完整、无 SYN 重传风暴、CoAP ACK 匹配 Message ID）。（D03-new-010）；该条对应记录编号 S3997-7894。

在执行记录中补充：硬件在环测试记录板卡序列号、固件 commit、烧录方式与供电条件，保证可复现。（D03-new-010），并由 D03-new-010 的验收清单核对（S3997-7894）。 从 BLE GATT/GAP 连接与通知 的观测点出发，ATT_MTU 默认 23 字节（ATT 头 3 字节，默认通知有效载荷约 20 字节），可通过 Exchange MTU 协商至最大 517 字节（补充：见「BLE GATT项目 测试计划 字段与判定表」）。（D03-new-010）；D03-new-010 的复跑结果记入 S3997-7894。 记录 D03-new-010/S3997-7894 的示例参数：45 B 帧、0x008D 校验、-77 dBm、4 s 退避、1517/277 token（USD 0.000788）。

关键参数包括 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节，寄存器/协议字段涉及 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37…；任何示例值都写成可复算条件而非“实测”口吻（补充：见「BLE GATT项目 测试计划 字段与判定表」）。（记录 S3997-7894/3） 本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期。（记录 S3997-7894/4）

检查 D03-new-010 时不要漏掉：CCCD（UUID 0x2902）写 0x0001 使能通知，写 0x0002 使能指示；指示需要 ATT 确认，通知不需要。（D03-new-010）；把它对应到编号 S3997-7894 的命令输出（补充：见「BLE GATT项目 测试计划 字段与判定表」）。 从风险控制角度，种子 3997 示例：帧长 45 B、CRC16=0x008D、RSSI -77 dBm、退避 4 s、输入约 1517 token/输出约 277 token（示例单价折算 USD 0.000788）（D03-new-010）；在 D03-new-010 中把它写成失败注入或回归用例（S3997-7894）。 本页证据要求写明：GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03/0x05/0x06/0x07/0x08/0x0C/0x0D/0x0E/0x0F，并据此记录 S3997-7894。 示例值核对行（D03-new-010 / S3997-7894）：45 B、CRC16=0x008D、-77 dBm、退避 4 s、token 1517/277、费用 USD 0.000788。

面向 BLE GATT/GAP 连接与通知 的「BLE GATT项目 测试计划 字段与判定表」（D03-new-010）：先列 测试计划 的输入/输出与判定阈值，再运行 `bluetoothctl` 对照结果。（记录 S3997-7894/5） 本页 S3997-7894 复算样例：0x008D（CRC16）、45 B 载荷、-77 dBm、4 s、1517/277 token、USD 0.000788，记录于 D03-new-010。 归档时保留成功路径、失败尝试与最终 diff；下次遇到同类 BLE GATT/GAP 连接与通知 故障先读本页清单避免重复踩坑（补充：见「BLE GATT项目 测试计划 字段与判定表」）。（记录 S3997-7894/6）

复核 D03-new-010 时逐字确认：nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流（S3997-7894）。 另一条可核验信息：典型故障现象：写特征返回 ATT 0x0D；它决定 BLE GATT/GAP 连接与通知 的排错顺序与回退点（D03-new-010 / S3997-7894）（补充：见「BLE GATT项目 测试计划 字段与判定表」）。 对 D03-new-010 的验收而言，日志样例：I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms；核对通过后登记 S3997-7894。

## 关键结论与口径（8 条）（D03-new-010）

1. **范围与完成定义。** 「BLE GATT项目 测试计划 字段与判定表」的第一约束是边界：对象 BLE GATT/GAP 连接与通知，方法 测试计划，禁止把示例值当实测，任何范围外优化另立任务。 记录 D03-new-010：对象 BLE GATT/GAP 连接与通知，方法 测试计划，验收命令 `bluetoothctl`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。 本页输入标识 ble-gatt-testplan，来源锚点 Bluetooth SIG 规范页，算例/预算 种子 3997 示例：帧长 45 B、CRC16=0x008D、RSSI -77 dBm、退避 4 s、输入约 1517 token/输出约 277 token（示例单价折算 USD 0.000788）。
3. **事实参数与口径。** 引用官方来源 Bluetooth SIG 规范页 时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。 核验口径 D03-new-010：ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节；寄存器/字段 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。 步骤记录 D03-new-010：先执行 `bluetoothctl` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖 测试计划覆盖正常路径、边界、异常与弱网四类，每类给出用例数量与通过阈值。 与异常路径；保留 `bluetoothctl` 输出、关键日志/抓包字段与截图/文件哈希。 通过标准（D03-new-010）：测试计划覆盖正常路径、边界、异常与弱网四类，每类给出用例数量与通过阈值。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。 反例记录（D03-new-010）：测试计划 缺少可测字段或版本引用；次级风险 规格与测试/接口契约不一致。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。 边界记录（D03-new-010）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。 复查安排（D03-new-010）：下次重跑 `bluetoothctl`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D03-new-010）

以下命令按 BLE GATT/GAP 连接与通知 与 测试计划 的路径改写后执行，输出与版本需保存到证据目录（记录 D03-new-010）（补充：见「BLE GATT项目 测试计划 字段与判定表」）。

```bash
bluetoothctl
btmon -w ble.btsnoop
btmgmt info
hcitool lescan --duplicates
git diff --stat
cat spec.md | sed -n '1,120p'
# 证据保存与校验：种子 3997 示例：帧长 45 B、CRC16=0x008D、RSSI -77 dBm、退避 4 s、输入约 1517 token/输出约 277 token（示例单价折算 USD 0.000788）
sha256sum evidence_D03-new-010.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 测试计划 字段模板（D03-new-010）

```yaml
- field: "测试范围与不在范围"
- field: "测试环境/硬件/仪器/版本"
- field: "测试类型（单元/集成/弱网/压力/安全）"
- field: "用例矩阵与优先级"
- field: "通过/退出标准"
- field: "缺陷跟踪与回归策略"
  source: "GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A…"
  acceptance: "连接保持 10 min 无断开"
  status: draft
```

## 判定矩阵与证据（D03-new-010）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「BLE GATT项目 测试计划 字段与判定表」核对：连上后 30 s 断开 | 监督超时小于 (1+latency)×interval×2 或丢包 | btmon/btsnoop + 连接参数日志 | timeout ≥ 2×(1+latency)×interval 且实测保持 10… |
| 检查维度 2 | 「BLE GATT项目 测试计划 字段与判定表」核对：写特征返回 ATT 0x0D | 写入长度与特性值长度不符 | GATT 表 + btmon ATT Write 请求 | 长度/偏移与 GATT 定义一致且返回 0x00 |
| 检查维度 3 | 「BLE GATT项目 测试计划 字段与判定表」核对：notify 不触发 | 客户端未写 CCCD 0x2902 或未使能 | btmon Handle Value Indication/Notification | CCCD=0x0001 且每次 notify 有 ATT 包 |
| 检查维度 4 | 「BLE GATT项目 测试计划 字段与判定表」核对：测试计划覆盖正常路径、边界、异常与弱网四类，每类给出用例数量与通过阈… | 是否满足「测试计划覆盖正常路径、边界、异常与弱网四类，每类给出用例数量与通过阈值。」 | 命令 `bluetoothctl` 输出/日志 | 通过 / 需复核（D03-new-010） |
| 检查维度 5 | 「BLE GATT项目 测试计划 字段与判定表」核对：弱网测试用 tc netem 或衰减器设定明确参数：delay… | 是否满足「弱网测试用 tc netem 或衰减器设定明确参数：delay 200 ms、loss… | 命令 `bluetoothctl` 输出/日志 | 通过 / 需复核（D03-new-010） |

## 资源与成本口径（D03-new-010）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1517 token / 输出约 277 token | 按示例单价折算 USD 0.000788；种子 3997 示例：帧长 45 B、CRC16=0x008D、RSSI -77 dBm、退避 4 s、输入约 1517 token/输出约 277 token（示例单价折算 USD 0.000788） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -77 dBm，帧长 45 B，CRC16=0x008D | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D03-new-010 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 误区与纠正（D03-new-010）

- **误区 1：** 把「测试计划 缺少可测字段或版本引用」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D03-new-010）。 纠正：规格与测试/接口契约不一致（记录 D03-new-010）。
- **误区 2：** 未核对版本与来源就引用参数：Bluetooth SIG 规范页 的适用版本/章节需与 BLE GATT/GAP 连接与通知 匹配（D03-new-010）。 纠正：连接参数与手机策略不兼容导致监督超时（记录 D03-new-010）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 规格与测试/接口契约不一致，必须保留失败输出与 diff（D03-new-010）。 纠正：CCCD 没有写入或写入了错误句柄（记录 D03-new-010）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 3997 示例：帧长 45 B、CRC16=0x008D、RSSI -77 dBm、退避 4 s、输入约 1517 token/输出约 277 token（示例单价折算 USD 0.000788） 仅作口径说明，上板需仪器与环境记录（D03-new-010）。 纠正：测试计划 缺少可测字段或版本引用（记录 D03-new-010）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D03-new-010）。 纠正：规格与测试/接口契约不一致（记录 D03-new-010）。

## 验收检查清单（D03-new-010）

- [ ] 测试计划覆盖正常路径、边界、异常与弱网四类，每类给出用例数量与通过阈值。（D03-new-010）
- [ ] 弱网测试用 tc netem 或衰减器设定明确参数：delay 200 ms、loss 5%、duplicate 1%、reorder 10%。（D03-new-010）
- [ ] 网络协议测试需包含抓包断言（如四步握手完整、无 SYN 重传风暴、CoAP ACK 匹配 Message ID）。（D03-new-010）
- [ ] 硬件在环测试记录板卡序列号、固件 commit、烧录方式与供电条件，保证可复现。（D03-new-010）
- [ ] 退出标准：P0/P1 用例 100% 通过、P2 ≥95%、无未关闭阻断缺陷，并附原始日志/抓包。（D03-new-010）
- [ ] 字段带型号/版本/来源章节（D03-new-010）
- [ ] 已保存 `bluetoothctl` 的原始输出、退出码与版本/日期（2026-12-16）（D03-new-010）
- [ ] 已核对 Bluetooth SIG 规范页 的适用版本/章节并标注来源（D03-new-010）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D03-new-010）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D03-new-010）

## 相关页面（D03-new-010）

- R05 配套深化页：[r05-deepen-010-ble-gatt-testplan-team-seat.md](r05-deepen-010-ble-gatt-testplan-team-seat.md)
- 同模块关联：[r05-005-wifi-provision-testplan.md](r05-005-wifi-provision-testplan.md)
- 跨模块阅读 D06：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D05）：[r05-001-min-repro-wifi-provision.md](../d05-ai-debugging/r05-001-min-repro-wifi-provision.md)
- 跨模块入口（D08）：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)

## 引用来源与核验（D03-new-010）

以下来源用于「BLE GATT项目 测试计划 字段与判定表」R05 口径核对（记录 D03-new-010），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-010）
- ESP-IDF NimBLE GATT 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-010）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-010）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-010）
- ESP-IDF ESP32-C6 蓝牙文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-new-010）
