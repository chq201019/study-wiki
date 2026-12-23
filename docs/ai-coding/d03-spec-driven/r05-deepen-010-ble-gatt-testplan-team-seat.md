---
title: "深化：BLE GATT项目测试计划字段与判定表——团队席位、成本与退出迁移"
description: "团队席位、成本与退出迁移：围绕「BLE GATT项目测试计划字段与判定表」补充规格变更影响、证据链审计、反例与跨平台迁移检查表（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d03", "规格驱动开发", "ble-gatt", "topic/ble"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d03-spec-driven/r05-010-ble-gatt-testplan.md"
manual_ref: "GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03/0x05/0x06/0x07/0x08/0x0C/0x0D/0x0E/0x0F"
sources:
  - "Bluetooth SIG 规范页 · https://www.bluetooth.com/specifications/specs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF NimBLE GATT 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF Connect SDK 文档 · https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-C6 蓝牙文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# BLE GATT项目测试计划字段与判定表——团队席位、成本与退出迁移

「深化：BLE GATT项目测试计划字段与判定表——团队席位、成本与退出迁移」不假设读者已记住手册细节，因此把对象「BLE GATT/GAP 连接与通知」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D03-deepen-010）。本页按测试计划组织：验收命令为 `bluetoothctl`，通过标准为「测试计划覆盖正常路径、边界、异常与弱网四类，每类给出用例数量与通过阈值（补充：见「深化：BLE GATT项目测试计划字段与判定表——团队席位、成本与退出迁移」）。」，核验日期 2026-12-16；算例口径种子 4010 示例：帧长 58 B、CRC16=0x2E8A、RSSI -90 dBm、退避 1 s、输入约 1530 token/输出约 290 token（示例单价折算 USD 0.000807）。

## 场景锚点与输入事实：深化：BLE GATT项目测试计划…（D03-deepen-010）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | BLE GATT/GAP 连接与通知 · 记录 D03-deepen-010 |
| 主题焦点 | 团队席位、成本与退出迁移：围绕「BLE GATT项目测试计划字段与判定表」补充规格变更影响、证据链审计、反例与跨平台迁移检查表 · 记录 D03-deepen-010 |
| 关键参数/锚点 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31… · 记录 D03-deepen-010 |
| 寄存器/环境/约束 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03… · 记录 D03-deepen-010 |
| 主验证命令 | `bluetoothctl` · 记录 D03-deepen-010 |
| 验收指标 | 测试计划覆盖正常路径、边界、异常与弱网四类，每类给出用例数量与通过阈值。· 记录 D03-deepen-010 |
| 适用版本/核验日期 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4；核验日期：2026-12-16 · 记录 D03-deepen-010 |

## 关键字段与命令速查表：深化：BLE GATT项目测试计划…（D03-deepen-010）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4 | 页面对象 BLE GATT（D03-deepen-010） |
| 关键参数与范围 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | nRF52840 32 MHz HFXO 晶振、32.768 kHz LFXO、ANT 50 Ω 匹配、DEC1–DEC6 去耦、SWDIO/SWCLK、复位 nRESET | 按板级设计与数据手册检查 |
| 常用命令 | bluetoothctl ; btmon -w ble.btsnoop ; btmgmt info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms ; W (15320) bt: supervision timeout, reason=0x08 ; E (8120) bt_gatt: ATT error 0x0D… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 4010 示例：帧长 58 B、CRC16=0x2E8A、RSSI -90 dBm、退避 1 s、输入约 1530 token/输出约 290 token（示例单价折算 USD 0.000807） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | bt-sig；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D03-deepen-010 的版本、链接与复查周期 |

## 数据与来源事实（D03-deepen-010）

- **事实 1：** 测试计划覆盖正常路径、边界、异常与弱网四类，每类给出用例数量与通过阈值。（D03-deepen-010）
- **事实 2：** 弱网测试用 tc netem 或衰减器设定明确参数：delay 200 ms、loss 5%、duplicate 1%、reorder 10%。（D03-deepen-010）
- **事实 3：** 网络协议测试需包含抓包断言（如四步握手完整、无 SYN 重传风暴、CoAP ACK 匹配 Message ID）。（D03-deepen-010）
- **事实 4：** 硬件在环测试记录板卡序列号、固件 commit、烧录方式与供电条件，保证可复现。（D03-deepen-010）
- **事实 5：** 退出标准：P0/P1 用例 100% 通过、P2 ≥95%、无未关闭阻断缺陷，并附原始日志/抓包。（D03-deepen-010）
- **事实 6：** ATT_MTU 默认 23 字节（ATT 头 3 字节，默认通知有效载荷约 20 字节），可通过 Exchange MTU 协商至最大 517 字节。（D03-deepen-010）
- **事实 7：** BLE 经典广播 PDU 载荷 37 字节 = AdvA 6 字节 + AdvData 31 字节；扩展广播由 BLE 5 扩展链路支持。（D03-deepen-010）
- **事实 8：** CCCD（UUID 0x2902）写 0x0001 使能通知，写 0x0002 使能指示；指示需要 ATT 确认，通知不需要。（D03-deepen-010）
- **事实 9：** 连接参数必须满足 supervision_timeout > (1 + slave_latency) × connection_interval × 2，例如 interval=30 ms、latency=4 时 timeout 应 >300 ms。（D03-deepen-010）
- **事实 10：** 种子 4010 示例：帧长 58 B、CRC16=0x2E8A、RSSI -90 dBm、退避 1 s、输入约 1530 token/输出约 290 token（示例单价折算 USD 0.000807）（D03-deepen-010）

## 场景拆解与适用边界：深化：BLE GATT项目测试计划…（D03-deepen-010）

面向 BLE GATT/GAP 连接与通知的「深化：BLE GATT项目测试计划字段与判定表——团队席位、成本与退出迁移」（D03-deepen-010）：先列测试计划的输入/输出与判定阈值，再运行 `bluetoothctl` 对照结果（补充：见「深化：BLE GATT项目测试计划字段与判定表——团队席位、成本与退出迁移」）。（记录 S4010-1187/1） 若日志或抓包与预期不符，先复核 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37… 与版本信息，再调整假设（D03-deepen-010）。（记录 S4010-1187/2）

本页证据要求写明：GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03/0x05/0x06/0x07/0x08/0x0C/0x0D/0x0E/0x0F，并据此记录 S4010-1187。对 D03-deepen-010 而言，nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流，这是后续判定与回归的依据（S4010-1187）。对 D03-deepen-010 的验收而言，典型故障现象：写特征返回 ATT 0x0D；核对通过后登记 S4010-1187。

另一条可核验信息：典型故障现象：notify 不触发或丢包；它决定 BLE GATT/GAP 连接与通知的排错顺序与回退点（D03-deepen-010 / S4010-1187）（补充：见「深化：BLE GATT项目测试计划字段与判定表——团队席位、成本与退出迁移」）。在执行记录中补充：日志样例：W (15320) bt: supervision timeout, reason=0x08，并由 D03-deepen-010 的验收清单核对（S4010-1187）。示例值核对行（D03-deepen-010 / S4010-1187）：58 B、CRC16=0x2E8A、-90 dBm、退避 1 s、token 1530/290、费用 USD 0.000807。

每条结论都对应 Bluetooth SIG 规范页的章节/版本与本地命令输出，核验日期 2026-12-16（记录 D03-deepen-010）（补充：见「深化：BLE GATT项目测试计划字段与判定表——团队席位、成本与退出迁移」）。（记录 S4010-1187/3） 验收以「测试计划覆盖正常路径、边界、异常与弱网四类，每类给出用例数量与通过阈值。」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径（补充：见「深化：BLE GATT项目测试计划字段与判定表——团队席位、成本与退出迁移」）。（记录 S4010-1187/4）

复核 D03-deepen-010 时逐字确认：测试计划缺少可测字段或版本引用（S4010-1187）。把上述事实落到 BLE GATT/GAP 连接与通知场景：连接参数与手机策略不兼容导致监督超时，最终以 `bluetoothctl` 输出复核（D03-deepen-010 / S4010-1187）（补充：见「深化：BLE GATT项目测试计划字段与判定表——团队席位、成本与退出迁移」）。本页证据要求写明：测试计划覆盖正常路径、边界、异常与弱网四类，每类给出用例数量与通过阈值，并据此记录 S4010-1187。本页 D03-deepen-010 的种子算例（S4010-1187）：帧长 58 B、CRC16=0x2E8A、RSSI -90 dBm、退避 1 s、输入约 1530 token/输出约 290 token（USD 0.000807）。

面向 BLE GATT/GAP 连接与通知的「深化：BLE GATT项目测试计划字段与判定表——团队席位、成本与退出迁移」（D03-deepen-010）：先列测试计划的输入/输出与判定阈值，再运行 `bluetoothctl` 对照结果（补充：见「深化：BLE GATT项目测试计划字段与判定表——团队席位、成本与退出迁移」）。（记录 S4010-1187/5） 编号 S4010-1187（D03-deepen-010）的算例条件：CRC16=0x2E8A，帧长 58 B，信号 -90 dBm，重试退避 1 s，预算 1530+290 token（USD 0.000807）。验收以「测试计划覆盖正常路径、边界、异常与弱网四类，每类给出用例数量与通过阈值（补充：见「深化：BLE GATT项目测试计划字段与判定表——团队席位、成本与退出迁移」）。」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径（补充：见「深化：BLE GATT项目测试计划字段与判定表——团队席位、成本与退出迁移」）。（记录 S4010-1187/6）

在 D03-deepen-010 的核查（编号 S4010-1187）中，网络协议测试需包含抓包断言（如四步握手完整、无 SYN 重传风暴、CoAP ACK 匹配 Message ID）。面向 BLE GATT/GAP 连接与通知的交叉验证：收集官方手册章节与现有实现，与 S4010-1187 对应的日志/抓包时间窗一并归档（D03-deepen-010）。现场核对项（D03-deepen-010）：评审并映射测试/验收证据，同时保留 S4010-1187 的原始输出。

## 落地步骤要点（8 条）（D03-deepen-010）

1. **范围与完成定义。** 「深化：BLE GATT项目测试计划字段与判定表——团队席位、成本与退出迁移」的第一约束是边界：对象 BLE GATT/GAP 连接与通知，方法测试计划，禁止把示例值当实测，任何范围外优化另立任务。记录 D03-deepen-010：对象 BLE GATT/GAP 连接与通知，方法测试计划，验收命令 `bluetoothctl`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 ble-gatt-testplan-team-seat，来源锚点 Bluetooth SIG 规范页，算例/预算种子 4010 示例：帧长 58 B、CRC16=0x2E8A、RSSI -90 dBm、退避 1 s、输入约 1530 token/输出约 290 token（示例单价折算 USD 0.000807）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 4010 示例：帧长 58 B、CRC16=0x2E8A、RSSI -90 dBm、退避 1 s、输入约 1530 token/输出约 290 token（示例单价折算 USD 0.000807） 仅用于说明计算口径。核验口径 D03-deepen-010：ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节；寄存器/字段 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `bluetoothctl` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D03-deepen-010：先执行 `bluetoothctl` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D03-deepen-010）：测试计划覆盖正常路径、边界、异常与弱网四类，每类给出用例数量与通过阈值。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D03-deepen-010）：测试计划缺少可测字段或版本引用；次级风险规格与测试/接口契约不一致。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D03-deepen-010）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `bluetoothctl` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D03-deepen-010）：下次重跑 `bluetoothctl`，更新来源日期与遗留项清单。

## 命令与模板实操记录（D03-deepen-010）

以下命令按 BLE GATT/GAP 连接与通知与测试计划的路径改写后执行，输出与版本需保存到证据目录（记录 D03-deepen-010）（补充：见「深化：BLE GATT项目测试计划字段与判定表——团队席位、成本与退出迁移」）。

```bash
bluetoothctl
btmon -w ble.btsnoop
btmgmt info
hcitool lescan --duplicates
git diff --stat
cat spec.md | sed -n '1,120p'
# 证据保存与校验：种子 4010 示例：帧长 58 B、CRC16=0x2E8A、RSSI -90 dBm、退避 1 s、输入约 1530 token/输出约 290 token（示例单价折算 USD 0.000807）
sha256sum evidence_D03-deepen-010.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 测试计划字段模板（D03-deepen-010）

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

## 证据与判定表（D03-deepen-010）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：BLE GATT项目测试计划…」核对：连上后 30 s 断开 | 监督超时小于 (1+latency)×interval×2 或丢包 | btmon/btsnoop + 连接参数日志 | timeout ≥ 2×(1+latency)×interval 且实测保持 10… |
| 检查维度 2 | 「深化：BLE GATT项目测试计划…」核对：写特征返回 ATT 0x0D | 写入长度与特性值长度不符 | GATT 表 + btmon ATT Write 请求 | 长度/偏移与 GATT 定义一致且返回 0x00 |
| 检查维度 3 | 「深化：BLE GATT项目测试计划…」核对：notify 不触发 | 客户端未写 CCCD 0x2902 或未使能 | btmon Handle Value Indication/Notification | CCCD=0x0001 且每次 notify 有 ATT 包 |
| 检查维度 4 | 「深化：BLE GATT项目测试计划…」核对：测试计划覆盖正常路径、边界、异常与弱网四类，每类给出用例数量与通过阈… | 是否满足「测试计划覆盖正常路径、边界、异常与弱网四类，每类给出用例数量与通过阈值。」 | 命令 `bluetoothctl` 输出/日志 | 通过 / 需复核（D03-deepen-010） |
| 检查维度 5 | 「深化：BLE GATT项目测试计划…」核对：弱网测试用 tc netem 或衰减器设定明确参数：delay… | 是否满足「弱网测试用 tc netem 或衰减器设定明确参数：delay 200 ms、loss… | 命令 `bluetoothctl` 输出/日志 | 通过 / 需复核（D03-deepen-010） |

## 预算、重试与时间口径（D03-deepen-010）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1530 token / 输出约 290 token | 按示例单价折算 USD 0.000807；种子 4010 示例：帧长 58 B、CRC16=0x2E8A、RSSI -90 dBm、退避 1 s、输入约 1530 token/输出约 290 token（示例单价折算 USD 0.000807） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -90 dBm，帧长 58 B，CRC16=0x2E8A | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D03-deepen-010 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 常见误区（D03-deepen-010）

- **误区 1：** 把「测试计划缺少可测字段或版本引用」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D03-deepen-010）。纠正：规格与测试/接口契约不一致（记录 D03-deepen-010）。
- **误区 2：** 未核对版本与来源就引用参数：Bluetooth SIG 规范页的适用版本/章节需与 BLE GATT/GAP 连接与通知匹配（D03-deepen-010）。纠正：连接参数与手机策略不兼容导致监督超时（记录 D03-deepen-010）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖规格与测试/接口契约不一致，必须保留失败输出与 diff（D03-deepen-010）。纠正：CCCD 没有写入或写入了错误句柄（记录 D03-deepen-010）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 4010 示例：帧长 58 B、CRC16=0x2E8A、RSSI -90 dBm、退避 1 s、输入约 1530 token/输出约 290 token（示例单价折算 USD 0.000807） 仅作口径说明，上板需仪器与环境记录（D03-deepen-010）。纠正：测试计划缺少可测字段或版本引用（记录 D03-deepen-010）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D03-deepen-010）。纠正：规格与测试/接口契约不一致（记录 D03-deepen-010）。

## 放行检查（D03-deepen-010）

- [ ] 测试计划覆盖正常路径、边界、异常与弱网四类，每类给出用例数量与通过阈值。（D03-deepen-010）
- [ ] 弱网测试用 tc netem 或衰减器设定明确参数：delay 200 ms、loss 5%、duplicate 1%、reorder 10%。（D03-deepen-010）
- [ ] 网络协议测试需包含抓包断言（如四步握手完整、无 SYN 重传风暴、CoAP ACK 匹配 Message ID）。（D03-deepen-010）
- [ ] 硬件在环测试记录板卡序列号、固件 commit、烧录方式与供电条件，保证可复现。（D03-deepen-010）
- [ ] 退出标准：P0/P1 用例 100% 通过、P2 ≥95%、无未关闭阻断缺陷，并附原始日志/抓包。（D03-deepen-010）
- [ ] 字段带型号/版本/来源章节（D03-deepen-010）
- [ ] 已保存 `bluetoothctl` 的原始输出、退出码与版本/日期（2026-12-16）（D03-deepen-010）
- [ ] 已核对 Bluetooth SIG 规范页的适用版本/章节并标注来源（D03-deepen-010）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D03-deepen-010）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D03-deepen-010）

## 关联阅读（D03-deepen-010）

- 基础页：[r05-010-ble-gatt-testplan.md](r05-010-ble-gatt-testplan.md)
- 同模块关联：[r05-deepen-021-lwip-tcp-prd-routing-context.md](r05-deepen-021-lwip-tcp-prd-routing-context.md)
- 跨模块阅读 D06：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D05）：[r05-001-min-repro-wifi-provision.md](../d05-ai-debugging/r05-001-min-repro-wifi-provision.md)
- 跨模块入口（D08）：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)

## 来源与口径核对（D03-deepen-010）

以下来源用于「深化：BLE GATT项目测试计划字段与判定表——团队席位…」 口径核对（记录 D03-deepen-010），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-010）
- ESP-IDF NimBLE GATT 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-010）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-010）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-010）
- ESP-IDF ESP32-C6 蓝牙文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-010）

---

**上一篇**：[从需求到证据：BLE GATT 验收标准——模型路由、上下文窗口与长日志](./r05-deepen-009-ble-gatt-acceptance-routing-context.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[r05-deepen-011-mqtt-tls-prd-audit-license](./r05-deepen-011-mqtt-tls-prd-audit-license.md)
