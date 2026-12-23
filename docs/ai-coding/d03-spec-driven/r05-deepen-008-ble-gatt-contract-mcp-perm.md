---
title: "深化：BLE GATT/GAP 连接与通知接口契约撰写指南——MCP 工具权限与数据外发"
description: "MCP 工具权限与数据外发：围绕「BLE GATT/GAP 连接与通知接口契约撰写指南」补充规格变更影响、证据链审计、反例与跨平台迁移检查表（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d03", "规格驱动开发", "ble-gatt", "topic/ble"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d03-spec-driven/r05-008-ble-gatt-contract.md"
manual_ref: "GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03/0x05/0x06/0x07/0x08/0x0C/0x0D/0x0E/0x0F"
sources:
  - "Bluetooth SIG 规范页 · https://www.bluetooth.com/specifications/specs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF NimBLE GATT 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF Connect SDK 文档 · https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-C6 蓝牙文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# BLE GATT/GAP 连接与通知接口契约撰写指南——MCP 工具权限与数据外发

「深化：BLE GATT/GAP 连接与通知接口契约撰写指南——MCP 工具权限与数据外发」不假设读者已记住手册细节，因此把对象「BLE GATT/GAP 连接与通知」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D03-deepen-008）。本页按接口契约组织：验收命令为 `bluetoothctl`，通过标准为「接口契约给出精确字符串/字节布局：MQTT topic 命名、QoS、retain、payload JSON…」，核验日期 2026-12-16；算例口径种子 3816 示例：帧长 104 B、CRC16=0xF668、RSSI -61 dBm、退避 2 s、输入约 1336 token/输出约 576 token（示例单价折算 USD 0.001092）。

## 场景锚点与输入事实：深化：BLE GATT/GAP…（D03-deepen-008）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | BLE GATT/GAP 连接与通知 · 记录 D03-deepen-008 |
| 主题焦点 | MCP 工具权限与数据外发：围绕「BLE GATT/GAP 连接与通知接口契约撰写指南」补充规格变更影响、证据链审计、反例与跨平台迁移检查表 · 记录 D03-deepen-008 |
| 关键参数/锚点 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31… · 记录 D03-deepen-008 |
| 寄存器/环境/约束 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03… · 记录 D03-deepen-008 |
| 主验证命令 | `bluetoothctl` · 记录 D03-deepen-008 |
| 验收指标 | 接口契约给出精确字符串/字节布局：MQTT topic 命名、QoS、retain、payload JSON… · 记录 D03-deepen-008 |
| 适用版本/核验日期 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4；核验日期：2026-12-16 · 记录 D03-deepen-008 |

## 参数、时序与日志速查：深化：BLE GATT/GAP 连接与通知…（D03-deepen-008）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4 | 页面对象 BLE GATT（D03-deepen-008） |
| 关键参数与范围 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | nRF52840 32 MHz HFXO 晶振、32.768 kHz LFXO、ANT 50 Ω 匹配、DEC1–DEC6 去耦、SWDIO/SWCLK、复位 nRESET | 按板级设计与数据手册检查 |
| 常用命令 | bluetoothctl ; btmon -w ble.btsnoop ; btmgmt info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms ; W (15320) bt: supervision timeout, reason=0x08 ; E (8120) bt_gatt: ATT error 0x0D… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 3816 示例：帧长 104 B、CRC16=0xF668、RSSI -61 dBm、退避 2 s、输入约 1336 token/输出约 576 token（示例单价折算 USD 0.001092） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | bt-sig；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D03-deepen-008 的版本、链接与复查周期 |

## 具体事实（10 项）（D03-deepen-008）

- **事实 1：** 接口契约给出精确字符串/字节布局：MQTT topic 命名、QoS、retain、payload JSON schema 字段与类型。（D03-deepen-008）
- **事实 2：** 错误语义必须列全：CONNACK 0x04/0x05、ATT 0x0D、CoAP 4.04、TCP errno、HTTP 4xx/5xx 的期望处理。（D03-deepen-008）
- **事实 3：** 契约声明超时与重试：如连接 10 s、请求 5 s、重试最多 3 次、退避 1/2/4 s，幂等键为 packet_id。（D03-deepen-008）
- **事实 4：** 寄存器/外设契约标明地址、位域、复位值、读写属性与访问宽度（8/16/32 位）。（D03-deepen-008）
- **事实 5：** 版本变更遵循兼容原则：新增字段可选，删除/改名需升版本并保留过渡期。（D03-deepen-008）
- **事实 6：** ATT_MTU 默认 23 字节（ATT 头 3 字节，默认通知有效载荷约 20 字节），可通过 Exchange MTU 协商至最大 517 字节。（D03-deepen-008）
- **事实 7：** BLE 经典广播 PDU 载荷 37 字节 = AdvA 6 字节 + AdvData 31 字节；扩展广播由 BLE 5 扩展链路支持。（D03-deepen-008）
- **事实 8：** CCCD（UUID 0x2902）写 0x0001 使能通知，写 0x0002 使能指示；指示需要 ATT 确认，通知不需要。（D03-deepen-008）
- **事实 9：** 连接参数必须满足 supervision_timeout > (1 + slave_latency) × connection_interval × 2，例如 interval=30 ms、latency=4 时 timeout 应 >300 ms。（D03-deepen-008）
- **事实 10：** 种子 3816 示例：帧长 104 B、CRC16=0xF668、RSSI -61 dBm、退避 2 s、输入约 1336 token/输出约 576 token（示例单价折算 USD 0.001092）（D03-deepen-008）

## 适用场景与风险边界：深化：BLE GATT/GAP…（D03-deepen-008）

本页 D03-deepen-008 的讨论边界限定在 BLE GATT/GAP 连接与通知：不做无关 refactor，只围绕接口契约收集可验证证据，种子 3816 示例：帧长 104 B、CRC16=0xF668、RSSI -61 dBm、退避 2 s、输入约 1336 token/输出约 576 token（示例单价折算 USD 0.001092）（补充：见「深化：BLE GATT/GAP 连接与通知接口契约撰写指南——MCP 工具权限与数据外发」）。（记录 S3816-1500/1） 团队复用时把本页的检查清单和模板放入 BLE GATT/GAP 连接与通知的证据包，并在合并前核对权限、脱敏与成本口径。（记录 S3816-1500/2）

复核 D03-deepen-008 时逐字确认：寄存器/外设契约标明地址、位域、复位值、读写属性与访问宽度（8/16/32 位）。（D03-deepen-008）（S3816-1500）。对 D03-deepen-008 的验收而言，ATT_MTU 默认 23 字节（ATT 头 3 字节，默认通知有效载荷约 20 字节），可通过 Exchange MTU 协商至最大 517 字节。（D03-deepen-008）；核对通过后登记 S3816-1500。现场核对项（D03-deepen-008）：CCCD（UUID 0x2902）写 0x0001 使能通知，写 0x0002 使能指示；指示需要 ATT 确认，通知不需要（补充：见「深化：BLE GATT/GAP 连接与通知接口契约撰写指南——MCP 工具权限与数据外发」）。（D03-deepen-008），同时保留 S3816-1500 的原始输出。

面向 BLE GATT/GAP 连接与通知的交叉验证：连接参数必须满足 supervision_timeout > (1 + slave_latency) × connection_interval × 2，例如 interval=30 ms、latency=4 时 timeout 应 >300 ms（补充：见「深化：BLE GATT/GAP 连接与通知接口契约撰写指南——MCP 工具权限与数据外发」）。（D03-deepen-008），与 S3816-1500 对应的日志/抓包时间窗一并归档（D03-deepen-008）。从 BLE GATT/GAP 连接与通知的观测点出发，ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节；D03-deepen-008 的复跑结果记入 S3816-1500。本页 D03-deepen-008 的种子算例（S3816-1500）：帧长 104 B、CRC16=0xF668、RSSI -61 dBm、退避 2 s、输入约 1336 token/输出约 576 token（USD 0.001092）。

证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 Bluetooth SIG 规范页的版本与访问日期（补充：见「深化：BLE GATT/GAP 连接与通知接口契约撰写指南——MCP 工具权限与数据外发」）。（记录 S3816-1500/3） 复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新。（记录 S3816-1500/4）

检查 D03-deepen-008 时不要漏掉：连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE）；把它对应到编号 S3816-1500 的命令输出。针对接口契约的落地：典型故障现象：连接后约 30 s 断开；把 D03-deepen-008 的判定结果写入 S3816-1500。复核清单第 D03-deepen-008 项：典型故障现象：notify 不触发或丢包（编号 S3816-1500）。记录 D03-deepen-008/S3816-1500 的示例参数：104 B 帧、0xF668 校验、-61 dBm、2 s 退避、1336/576 token（USD 0.001092）。

本页 D03-deepen-008 的讨论边界限定在 BLE GATT/GAP 连接与通知：不做无关 refactor，只围绕接口契约收集可验证证据，种子 3816 示例：帧长 104 B、CRC16=0xF668、RSSI -61 dBm、退避 2 s、输入约 1336 token/输出约 576 token（示例单价折算 USD 0.001092）（补充：见「深化：BLE GATT/GAP 连接与通知接口契约撰写指南——MCP 工具权限与数据外发」）。（记录 S3816-1500/5） 本页 S3816-1500 复算样例：0xF668（CRC16）、104 B 载荷、-61 dBm、2 s、1336/576 token、USD 0.001092，记录于 D03-deepen-008。记录 D03-deepen-008 的下一步：按 `bluetoothctl` 复跑并保存输出；若仍失败，把接口契约缺少可测字段或版本引用写成最小反例。（记录 S3816-1500/6）

围绕 D03-deepen-008，日志样例：W (15320) bt: supervision timeout, reason=0x08；该条对应记录编号 S3816-1500。从 BLE GATT/GAP 连接与通知的观测点出发，接口契约缺少可测字段或版本引用；D03-deepen-008 的复跑结果记入 S3816-1500。具体到 D03-deepen-008：连接参数与手机策略不兼容导致监督超时。

## 方法要点（8 条）（D03-deepen-008）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `bluetoothctl` 的退出码/摘要，再决定是否修改配置或代码。记录 D03-deepen-008：对象 BLE GATT/GAP 连接与通知，方法接口契约，验收命令 `bluetoothctl`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 ble-gatt-contract-mcp-perm，来源锚点 Bluetooth SIG 规范页，算例/预算种子 3816 示例：帧长 104 B、CRC16=0xF668、RSSI -61 dBm、退避 2 s、输入约 1336 token/输出约 576 token（示例单价折算 USD 0.001092）。
3. **事实参数与口径。** 引用官方来源 Bluetooth SIG 规范页时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D03-deepen-008：ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节；寄存器/字段 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D03-deepen-008：先执行 `bluetoothctl` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D03-deepen-008）：接口契约给出精确字符串/字节布局：MQTT topic 命名、QoS、retain、payload JSON…；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D03-deepen-008）：接口契约缺少可测字段或版本引用；次级风险规格与测试/接口契约不一致。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D03-deepen-008）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `bluetoothctl` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D03-deepen-008）：下次重跑 `bluetoothctl`，更新来源日期与遗留项清单。

## 取材命令与落地模板（D03-deepen-008）

以下命令按 BLE GATT/GAP 连接与通知与接口契约的路径改写后执行，输出与版本需保存到证据目录（记录 D03-deepen-008）（补充：见「深化：BLE GATT/GAP 连接与通知接口契约撰写指南——MCP 工具权限与数据外发」）。

```bash
bluetoothctl
btmon -w ble.btsnoop
btmgmt info
hcitool lescan --duplicates
git diff --stat
cat spec.md | sed -n '1,120p'
# 证据保存与校验：种子 3816 示例：帧长 104 B、CRC16=0xF668、RSSI -61 dBm、退避 2 s、输入约 1336 token/输出约 576 token（示例单价折算 USD 0.001092）
sha256sum evidence_D03-deepen-008.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 接口契约字段模板（D03-deepen-008）

```yaml
- field: "接口/协议名称与版本"
- field: "端点/主题/资源/寄存器地址"
- field: "字段/参数/单位/范围"
- field: "错误码与重试语义"
- field: "超时/重连/QoS/幂等"
- field: "示例请求与响应"
  source: "GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A…"
  acceptance: "连接保持 10 min 无断开"
  status: draft
```

## 核对、判定与证据矩阵（D03-deepen-008）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：BLE GATT/GAP 连接与通知…」核对：连上后 30 s 断开 | 监督超时小于 (1+latency)×interval×2 或丢包 | btmon/btsnoop + 连接参数日志 | timeout ≥ 2×(1+latency)×interval 且实测保持 10… |
| 检查维度 2 | 「深化：BLE GATT/GAP 连接与通知…」核对：写特征返回 ATT 0x0D | 写入长度与特性值长度不符 | GATT 表 + btmon ATT Write 请求 | 长度/偏移与 GATT 定义一致且返回 0x00 |
| 检查维度 3 | 「深化：BLE GATT/GAP 连接与通知…」核对：notify 不触发 | 客户端未写 CCCD 0x2902 或未使能 | btmon Handle Value Indication/Notification | CCCD=0x0001 且每次 notify 有 ATT 包 |
| 检查维度 4 | 「深化：BLE GATT/GAP 连接与通知…」核对：接口契约给出精确字符串/字节布局：MQTT topic 命名、QoS… | 是否满足「接口契约给出精确字符串/字节布局：MQTT topic 命名、QoS、retain…」 | 命令 `bluetoothctl` 输出/日志 | 通过 / 需复核（D03-deepen-008） |
| 检查维度 5 | 「深化：BLE GATT/GAP 连接与通知…」核对：错误语义必须列全：CONNACK 0x04/0x05、ATT… | 是否满足「错误语义必须列全：CONNACK 0x04/0x05、ATT 0x0D、CoAP… | 命令 `bluetoothctl` 输出/日志 | 通过 / 需复核（D03-deepen-008） |

## token/重试预算表（D03-deepen-008）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1336 token / 输出约 576 token | 按示例单价折算 USD 0.001092；种子 3816 示例：帧长 104 B、CRC16=0xF668、RSSI -61 dBm、退避 2 s、输入约 1336 token/输出约 576 token（示例单价折算 USD 0.001092） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -61 dBm，帧长 104 B，CRC16=0xF668 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D03-deepen-008 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 误区与纠正（D03-deepen-008）

- **误区 1：** 把「接口契约缺少可测字段或版本引用」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D03-deepen-008）。纠正：规格与测试/接口契约不一致（记录 D03-deepen-008）。
- **误区 2：** 未核对版本与来源就引用参数：Bluetooth SIG 规范页的适用版本/章节需与 BLE GATT/GAP 连接与通知匹配（D03-deepen-008）。纠正：连接参数与手机策略不兼容导致监督超时（记录 D03-deepen-008）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖规格与测试/接口契约不一致，必须保留失败输出与 diff（D03-deepen-008）。纠正：CCCD 没有写入或写入了错误句柄（记录 D03-deepen-008）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 3816 示例：帧长 104 B、CRC16=0xF668、RSSI -61 dBm、退避 2 s、输入约 1336 token/输出约 576 token（示例单价折算 USD 0.001092） 仅作口径说明，上板需仪器与环境记录（D03-deepen-008）。纠正：接口契约缺少可测字段或版本引用（记录 D03-deepen-008）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D03-deepen-008）。纠正：规格与测试/接口契约不一致（记录 D03-deepen-008）。

## 交付前自查（D03-deepen-008）

- [ ] 接口契约给出精确字符串/字节布局：MQTT topic 命名、QoS、retain、payload JSON schema 字段与类型。（D03-deepen-008）
- [ ] 错误语义必须列全：CONNACK 0x04/0x05、ATT 0x0D、CoAP 4.04、TCP errno、HTTP 4xx/5xx 的期望处理。（D03-deepen-008）
- [ ] 契约声明超时与重试：如连接 10 s、请求 5 s、重试最多 3 次、退避 1/2/4 s，幂等键为 packet_id。（D03-deepen-008）
- [ ] 寄存器/外设契约标明地址、位域、复位值、读写属性与访问宽度（8/16/32 位）。（D03-deepen-008）
- [ ] 版本变更遵循兼容原则：新增字段可选，删除/改名需升版本并保留过渡期。（D03-deepen-008）
- [ ] 字段带型号/版本/来源章节（D03-deepen-008）
- [ ] 已保存 `bluetoothctl` 的原始输出、退出码与版本/日期（2026-12-16）（D03-deepen-008）
- [ ] 已核对 Bluetooth SIG 规范页的适用版本/章节并标注来源（D03-deepen-008）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D03-deepen-008）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D03-deepen-008）

## 关联页面（D03-deepen-008）

- 基础页：[r05-008-ble-gatt-contract.md](r05-008-ble-gatt-contract.md)
- 同模块关联：[r05-deepen-015-mqtt-tls-testplan-weaknet-stress.md](r05-deepen-015-mqtt-tls-testplan-weaknet-stress.md)
- 跨模块阅读 D06：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D05）：[r05-001-min-repro-wifi-provision.md](../d05-ai-debugging/r05-001-min-repro-wifi-provision.md)
- 跨模块入口（D08）：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)

## 来源与访问日期（D03-deepen-008）

以下来源用于「深化：BLE GATT/GAP 连接与通知…」 口径核对（记录 D03-deepen-008），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认（补充：见「深化：BLE GATT/GAP 连接与通知接口契约撰写指南——MCP 工具权限与数据外发」）。

- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-008）
- ESP-IDF NimBLE GATT 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-008）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-008）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-008）
- ESP-IDF ESP32-C6 蓝牙文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-008）

---

**上一篇**：[架构决策记录 ADR模板：BLE GATT协议栈规格包——抓包/串口命令审批与沙箱](./r05-deepen-007-ble-gatt-adr-capture-perm.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[从需求到证据：BLE GATT 验收标准——模型路由、上下文窗口与长日志](./r05-deepen-009-ble-gatt-acceptance-routing-context.md)
