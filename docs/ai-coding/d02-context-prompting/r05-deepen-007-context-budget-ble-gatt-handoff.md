---
title: "深化：上下文分层与预算：BLE GATT/GAP 连接与通知场景的可验收写法——团队交接与知识沉淀"
description: "团队交接与知识沉淀：围绕「上下文分层与预算：BLE GATT/GAP 连接与通知场景的可验收写法」补充 BLE GATT/GAP 连接与通知的失败样例、裁剪前后 token 对比、反例与团队复用清单（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d02", "上下文与提示工程", "ble-gatt", "topic/ble"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d02-context-prompting/r05-007-context-budget-ble-gatt.md"
sources:
  - "Bluetooth SIG 规范页 · https://www.bluetooth.com/specifications/specs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF NimBLE GATT 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF Connect SDK 文档 · https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-C6 蓝牙文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 上下文分层与预算：BLE GATT/GAP 连接与通知场景的可验收写法——团队交接与知识沉淀

「深化：上下文分层与预算：BLE GATT/GAP 连接与通知场景的可验收写法——团队交接与知识沉淀」不假设读者已记住手册细节，因此把对象「BLE GATT/GAP 连接与通知」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D02-deepen-007）。本页按上下文分层与预算组织：验收命令为 `bluetoothctl`，通过标准为「列出常驻规则并压缩成要点清单（补充：见「深化：上下文分层与预算：BLE GATT/GAP 连接与通知场景的可验收写法——团队交接与知识沉淀」）。」，核验日期 2026-12-16；算例口径种子 2710 示例：帧长 78 B、CRC16=0x37B6、RSSI -55 dBm、退避 1 s、输入约 1630 token/输出约 430 token（示例单价折算 USD 0.001005）。

## 事实速查与参数表：深化：上下文分层与预算：BLE GATT…（D02-deepen-007）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | BLE GATT/GAP 连接与通知 · 记录 D02-deepen-007 |
| 主题焦点 | 团队交接与知识沉淀：围绕「上下文分层与预算：BLE GATT/GAP 连接与通知场景的可验收写法」补充 BLE GATT/GAP 连接与通知的失败样例、裁剪前后 token 对比、反例与团队复用清单 · 记录 D02-deepen-007 |
| 关键参数/锚点 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31… · 记录 D02-deepen-007 |
| 寄存器/环境/约束 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03… · 记录 D02-deepen-007 |
| 主验证命令 | `bluetoothctl` · 记录 D02-deepen-007 |
| 验收指标 | 列出常驻规则并压缩成要点清单。· 记录 D02-deepen-007 |
| 适用版本/核验日期 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4；核验日期：2026-12-16 · 记录 D02-deepen-007 |

## 协议参数与错误码速查：深化：上下文分层与预算：BLE GATT…（D02-deepen-007）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4 | 页面对象 BLE GATT（D02-deepen-007） |
| 关键参数与范围 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | nRF52840 32 MHz HFXO 晶振、32.768 kHz LFXO、ANT 50 Ω 匹配、DEC1–DEC6 去耦、SWDIO/SWCLK、复位 nRESET | 按板级设计与数据手册检查 |
| 常用命令 | bluetoothctl ; btmon -w ble.btsnoop ; btmgmt info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms ; W (15320) bt: supervision timeout, reason=0x08 ; E (8120) bt_gatt: ATT error 0x0D… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 2710 示例：帧长 78 B、CRC16=0x37B6、RSSI -55 dBm、退避 1 s、输入约 1630 token/输出约 430 token（示例单价折算 USD 0.001005） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | bt-sig；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D02-deepen-007 的版本、链接与复查周期 |

## 可核验事实清单（D02-deepen-007）

- **事实 1：** 上下文分三层：常驻规则（项目约定/编码规范）、任务输入（需求/日志/抓包摘要）、按需证据（手册章节/源码片段）。（D02-deepen-007）
- **事实 2：** 给路径与行号区间优于粘贴整文件；单次任务建议把 60% 预算留给源码与日志证据，20% 给规则，20% 留输出。（D02-deepen-007）
- **事实 3：** 长日志先按时间窗与关键字过滤，重复行聚合计数，保留首尾各 20 行与错误上下文。（D02-deepen-007）
- **事实 4：** 上下文接近上限时先做摘要/检查点文件，再开新会话，避免模型遗忘早期约束。（D02-deepen-007）
- **事实 5：** 抓包证据给字段摘要（tshark -T fields）而不是整段 hex dump，除非需要逐字节核对。（D02-deepen-007）
- **事实 6：** ATT_MTU 默认 23 字节（ATT 头 3 字节，默认通知有效载荷约 20 字节），可通过 Exchange MTU 协商至最大 517 字节。（D02-deepen-007）
- **事实 7：** BLE 经典广播 PDU 载荷 37 字节 = AdvA 6 字节 + AdvData 31 字节；扩展广播由 BLE 5 扩展链路支持。（D02-deepen-007）
- **事实 8：** CCCD（UUID 0x2902）写 0x0001 使能通知，写 0x0002 使能指示；指示需要 ATT 确认，通知不需要。（D02-deepen-007）
- **事实 9：** 连接参数必须满足 supervision_timeout > (1 + slave_latency) × connection_interval × 2，例如 interval=30 ms、latency=4 时 timeout 应 >300 ms。（D02-deepen-007）
- **事实 10：** 种子 2710 示例：帧长 78 B、CRC16=0x37B6、RSSI -55 dBm、退避 1 s、输入约 1630 token/输出约 430 token（示例单价折算 USD 0.001005）（D02-deepen-007）

## 场景说明与限制条件：深化：上下文分层与预算：BLE GATT…（D02-deepen-007）

D02-deepen-007 把「深化：上下文分层与预算：BLE GATT/GAP 连接与通知场景的可验收写法——团队交接与知识沉淀」当作可验证工程：对象 BLE GATT/GAP 连接与通知，方法上下文分层与预算，预算口径种子 2710 示例：帧长 78 B、CRC16=0x37B6、RSSI -55 dBm、退避 1 s、输入约 1630 token/输出约 430 token（示例单价折算 USD 0.001005）。（记录 S2710-3187/1） 复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测。（记录 S2710-3187/2）

对 D02-deepen-007 的验收而言，CCCD 没有写入或写入了错误句柄；核对通过后登记 S2710-3187。本页证据要求写明：列出常驻规则并压缩成要点清单，并据此记录 S2710-3187。复核清单第 D02-deepen-007 项：估算 token（中文约 1 字≈0.6–1 token，英文/代码约 4 字符≈1 token）并留出输出余量（编号 S2710-3187）。

针对上下文分层与预算的落地：长任务写检查点文件：已完成/待办/关键事实/下一步命令；把 D02-deepen-007 的判定结果写入 S2710-3187。在 BLE GATT/GAP 连接与通知任务里，给路径与行号区间优于粘贴整文件；单次任务建议把 60% 预算留给源码与日志证据，20% 给规则，20% 留输出。（D02-deepen-007），随后用 D02-deepen-007/S2710-3187 的记录对照预期。对 D02-deepen-007 的预算口径（S2710-3187）：输入 1630 token、输出 430 token、折算 USD 0.001005；伴随 0x37B6/78 B/-55 dBm/1 s 的复算参数。

关键参数包括 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节，寄存器/协议字段涉及 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37…；任何示例值都写成可复算条件而非“实测”口吻（补充：见「深化：上下文分层与预算：BLE GATT/GAP 连接与通知场景的可验收写法——团队交接与知识沉淀」）。（记录 S2710-3187/3） 本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期。（记录 S2710-3187/4）

现场核对项（D02-deepen-007）：上下文接近上限时先做摘要/检查点文件，再开新会话，避免模型遗忘早期约束。（D02-deepen-007），同时保留 S2710-3187 的原始输出。从 BLE GATT/GAP 连接与通知的观测点出发，ATT_MTU 默认 23 字节（ATT 头 3 字节，默认通知有效载荷约 20 字节），可通过 Exchange MTU 协商至最大 517 字节（补充：见「深化：上下文分层与预算：BLE GATT/GAP 连接与通知场景的可验收写法——团队交接与知识沉淀」）。（D02-deepen-007）；D02-deepen-007 的复跑结果记入 S2710-3187。将 CCCD（UUID 0x2902）写 0x0001 使能通知，写 0x0002 使能指示；指示需要 ATT 确认，通知不需要（补充：见「深化：上下文分层与预算：BLE GATT/GAP 连接与通知场景的可验收写法——团队交接与知识沉淀」）。（D02-deepen-007） 列为 D02-deepen-007 的必填证据（编号 S2710-3187）。本页 D02-deepen-007 的种子算例（S2710-3187）：帧长 78 B、CRC16=0x37B6、RSSI -55 dBm、退避 1 s、输入约 1630 token/输出约 430 token（USD 0.001005）。

面向 BLE GATT/GAP 连接与通知的「深化：上下文分层与预算：BLE GATT/GAP 连接与通知场景的可验收写法——团队交接与知识沉淀」（D02-deepen-007）：先列上下文分层与预算的输入/输出与判定阈值，再运行 `bluetoothctl` 对照结果。（记录 S2710-3187/5） 本页 D02-deepen-007 的种子算例（S2710-3187）：帧长 78 B、CRC16=0x37B6、RSSI -55 dBm、退避 1 s、输入约 1630 token/输出约 430 token（USD 0.001005）。本页算例/预算口径：种子 2710 示例：帧长 78 B、CRC16=0x37B6、RSSI -55 dBm、退避 1 s、输入约 1630 token/输出约 430 token（示例单价折算 USD 0.001005）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S2710-3187/6）

现场记录要点：种子 2710 示例：帧长 78 B、CRC16=0x37B6、RSSI -55 dBm、退避 1 s、输入约 1630 token/输出约 430 token（示例单价折算 USD 0.001005）（D02-deepen-007）；填写时附上 D02-deepen-007 与编号 S2710-3187。面向 BLE GATT/GAP 连接与通知的交叉验证：GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03/0x05/0x06/0x07/0x08/0x0C/0x0D/0x0E/0x0F，与 S2710-3187 对应的日志/抓包时间窗一并归档（D02-deepen-007）。现场核对项（D02-deepen-007）：nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流，同时保留 S2710-3187 的原始输出。

## 实践要点速览（8 条）（D02-deepen-007）

1. **范围与完成定义。** 「深化：上下文分层与预算：BLE GATT/GAP 连接与通知场景的可验收写法——团队交接与知识沉淀」的第一约束是边界：对象 BLE GATT/GAP 连接与通知，方法上下文分层与预算，禁止把示例值当实测，任何范围外优化另立任务。记录 D02-deepen-007：对象 BLE GATT/GAP 连接与通知，方法上下文分层与预算，验收命令 `bluetoothctl`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 Bluetooth SIG 规范页，噪声日志先裁剪并保留行号。本页输入标识 context-budget-ble-gatt-handoff，来源锚点 Bluetooth SIG 规范页，算例/预算种子 2710 示例：帧长 78 B、CRC16=0x37B6、RSSI -55 dBm、退避 1 s、输入约 1630 token/输出约 430 token（示例单价折算 USD 0.001005）。
3. **事实参数与口径。** 参数与寄存器以 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37… 为准，写清单位、位宽与条件（如 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节）；涉及写 1 清除/只读位需回读确认。核验口径 D02-deepen-007：ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节；寄存器/字段 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D02-deepen-007：先执行 `bluetoothctl` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D02-deepen-007）：列出常驻规则并压缩成要点清单。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D02-deepen-007）：把整本手册或整份编译日志塞入上下文导致关键错误被淹没；压缩时丢失版本/时间戳；次级风险连接参数与手机策略不兼容导致监督超时。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 2710 示例：帧长 78 B、CRC16=0x37B6、RSSI -55 dBm、退避 1 s、输入约 1630 token/输出约 430 token（示例单价折算 USD 0.001005） 记录。边界记录（D02-deepen-007）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D02-deepen-007）：下次重跑 `bluetoothctl`，更新来源日期与遗留项清单。

## 复现脚本与模块模板（D02-deepen-007）

以下命令按 BLE GATT/GAP 连接与通知与上下文分层与预算的路径改写后执行，输出与版本需保存到证据目录（记录 D02-deepen-007）（补充：见「深化：上下文分层与预算：BLE GATT/GAP 连接与通知场景的可验收写法——团队交接与知识沉淀」）。

```bash
bluetoothctl
btmon -w ble.btsnoop
btmgmt info
hcitool lescan --duplicates
cat task_brief.md | head -80
git diff --check
# 证据保存与校验：种子 2710 示例：帧长 78 B、CRC16=0x37B6、RSSI -55 dBm、退避 1 s、输入约 1630 token/输出约 430 token（示例单价折算 USD 0.001005）
sha256sum evidence_D02-deepen-007.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 任务书/上下文模板骨架（D02-deepen-007）

```yaml
task_id: D02-deepen-007
objective: "深化：上下文分层与预算：BLE GATT/GAP 连接与通知场景的可验收写法——团队交接与知识沉淀"
domain: "ble-gatt"
method: "上下文分层与预算"
params: "ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20…"
evidence: [log_window, pcap_summary, manual_section, version_output]
acceptance: "连接保持 10 min 无断开"
forbidden: ["修改无关模块", "外发密钥/完整固件", "关闭证书校验"]
privacy: "脱敏 password/token/private key/MAC/IP 后再提交"
```

## 证据与判定表（D02-deepen-007）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：上下文分层与预算：BLE GATT/GAP…」核对：连上后 30 s 断开 | 监督超时小于 (1+latency)×interval×2 或丢包 | btmon/btsnoop + 连接参数日志 | timeout ≥ 2×(1+latency)×interval 且实测保持 10… |
| 检查维度 2 | 「深化：上下文分层与预算：BLE GATT/GAP…」核对：写特征返回 ATT 0x0D | 写入长度与特性值长度不符 | GATT 表 + btmon ATT Write 请求 | 长度/偏移与 GATT 定义一致且返回 0x00 |
| 检查维度 3 | 「深化：上下文分层与预算：BLE GATT/GAP…」核对：notify 不触发 | 客户端未写 CCCD 0x2902 或未使能 | btmon Handle Value Indication/Notification | CCCD=0x0001 且每次 notify 有 ATT 包 |
| 检查维度 4 | 「深化：上下文分层与预算：BLE GATT/GAP…」核对：列出常驻规则并压缩成要点清单。| 是否满足「列出常驻规则并压缩成要点清单。」 | 命令 `bluetoothctl` 输出/日志 | 通过 / 需复核（D02-deepen-007） |
| 检查维度 5 | 「深化：上下文分层与预算：BLE GATT/GAP…」核对：按时间窗裁剪日志/抓包并标注来源文件与行号。| 是否满足「按时间窗裁剪日志/抓包并标注来源文件与行号。」 | 命令 `bluetoothctl` 输出/日志 | 通过 / 需复核（D02-deepen-007） |

## 预算与权限边界表（D02-deepen-007）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1630 token / 输出约 430 token | 按示例单价折算 USD 0.001005；种子 2710 示例：帧长 78 B、CRC16=0x37B6、RSSI -55 dBm、退避 1 s、输入约 1630 token/输出约 430 token（示例单价折算 USD 0.001005） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -55 dBm，帧长 78 B，CRC16=0x37B6 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D02-deepen-007 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 常见误区（D02-deepen-007）

- **误区 1：** 把「把整本手册或整份编译日志塞入上下文导致关键错误被淹没；压缩时丢失版本/时间戳」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D02-deepen-007）。纠正：连接参数与手机策略不兼容导致监督超时（记录 D02-deepen-007）。
- **误区 2：** 未核对版本与来源就引用参数：Bluetooth SIG 规范页的适用版本/章节需与 BLE GATT/GAP 连接与通知匹配（D02-deepen-007）。纠正：CCCD 没有写入或写入了错误句柄（记录 D02-deepen-007）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖连接参数与手机策略不兼容导致监督超时，必须保留失败输出与 diff（D02-deepen-007）。纠正：特征长度/偏移校验缺失返回 0x0D（记录 D02-deepen-007）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 2710 示例：帧长 78 B、CRC16=0x37B6、RSSI -55 dBm、退避 1 s、输入约 1630 token/输出约 430 token（示例单价折算 USD 0.001005） 仅作口径说明，上板需仪器与环境记录（D02-deepen-007）。纠正：把整本手册或整份编译日志塞入上下文导致关键错误被淹没；压缩时丢失版本/时间戳（记录 D02-deepen-007）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D02-deepen-007）。纠正：连接参数与手机策略不兼容导致监督超时（记录 D02-deepen-007）。

## 验收核对表（D02-deepen-007）

- [ ] 列出常驻规则并压缩成要点清单。（D02-deepen-007）
- [ ] 按时间窗裁剪日志/抓包并标注来源文件与行号。（D02-deepen-007）
- [ ] 估算 token（中文约 1 字≈0.6–1 token，英文/代码约 4 字符≈1 token）并留出输出余量。（D02-deepen-007）
- [ ] 长任务写检查点文件：已完成/待办/关键事实/下一步命令。（D02-deepen-007）
- [ ] 任务书含验收命令与禁止项（D02-deepen-007）
- [ ] 上下文先给路径/时间窗再看全文（D02-deepen-007）
- [ ] 已保存 `bluetoothctl` 的原始输出、退出码与版本/日期（2026-12-16）（D02-deepen-007）
- [ ] 已核对 Bluetooth SIG 规范页的适用版本/章节并标注来源（D02-deepen-007）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D02-deepen-007）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D02-deepen-007）

## 关联页面（D02-deepen-007）

- 基础页：[r05-007-context-budget-ble-gatt.md](r05-007-context-budget-ble-gatt.md)
- 同模块关联：[r05-deepen-003-task-brief-mqtt-tls-cross-tool.md](r05-deepen-003-task-brief-mqtt-tls-cross-tool.md)
- 跨模块阅读 D05：[r05-001-min-repro-wifi-provision.md](../d05-ai-debugging/r05-001-min-repro-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D04）：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)

## 来源与口径核对（D02-deepen-007）

以下来源用于「深化：上下文分层与预算：BLE GATT/GAP…」 口径核对（记录 D02-deepen-007），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-007）
- ESP-IDF NimBLE GATT 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-007）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-007）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-007）
- ESP-IDF ESP32-C6 蓝牙文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D02-deepen-007）

---

**上一篇**：[Wi-Fi STA/AP 配网与断连场景的上下文分层与预算核对表——自动化脚本与批处理](./r05-deepen-006-context-budget-wifi-provision-automation.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[围绕MQTT 3.1.1/5 over TLS 联网与重连的上下文分层与预算指南——网络出](./r05-deepen-008-context-budget-mqtt-tls-egress-offline.md)
