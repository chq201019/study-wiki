---
title: "深化：BLE GATT/GAP 连接与通知产品需求文档 PRD：规格与验收——网络出口、代理与离线回退"
description: "网络出口、代理与离线回退：围绕「BLE GATT/GAP 连接与通知产品需求文档 PRD：规格与验收」补充规格变更影响、证据链审计、反例与跨平台迁移检查表（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d03", "规格驱动开发", "ble-gatt", "topic/ble"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d03-spec-driven/r05-006-ble-gatt-prd.md"
manual_ref: "GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03/0x05/0x06/0x07/0x08/0x0C/0x0D/0x0E/0x0F"
sources:
  - "Bluetooth SIG 规范页 · https://www.bluetooth.com/specifications/specs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF NimBLE GATT 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF Connect SDK 文档 · https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-C6 蓝牙文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# BLE GATT/GAP 连接与通知产品需求文档 PRD：规格与验收——网络出口、代理与离线回退

「深化：BLE GATT/GAP 连接与通知产品需求文档 PRD：规格与验收——网络出口、代理与离线回退」不假设读者已记住手册细节，因此把对象「BLE GATT/GAP 连接与通知」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D03-deepen-006）。本页按产品需求文档 PRD 组织：验收命令为 `bluetoothctl`，通过标准为「PRD 每条需求有唯一编号（FR-01），可被后续接口契约、测试用例与代码提交引用（补充：见「深化：BLE GATT/GAP 连接与通知产品需求文档 PRD：规格与验收——网络出口、代理与离线回退」）。」，核验日期 2026-12-16；算例口径种子 3622 示例：帧长 30 B、CRC16=0xBE46、RSSI -87 dBm、退避 4 s、输入约 1142 token/输出约 382 token（示例单价折算 USD 0.000801）。

## 输入与约束锚点：深化：BLE GATT/GAP…（D03-deepen-006）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | BLE GATT/GAP 连接与通知 · 记录 D03-deepen-006 |
| 主题焦点 | 网络出口、代理与离线回退：围绕「BLE GATT/GAP 连接与通知产品需求文档 PRD：规格与验收」补充规格变更影响、证据链审计、反例与跨平台迁移检查表 · 记录 D03-deepen-006 |
| 关键参数/锚点 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31… · 记录 D03-deepen-006 |
| 寄存器/环境/约束 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03… · 记录 D03-deepen-006 |
| 主验证命令 | `bluetoothctl` · 记录 D03-deepen-006 |
| 验收指标 | PRD 每条需求有唯一编号（FR-01），可被后续接口契约、测试用例与代码提交引用。· 记录 D03-deepen-006 |
| 适用版本/核验日期 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4；核验日期：2026-12-16 · 记录 D03-deepen-006 |

## 现场速查卡：深化：BLE GATT/GAP 连接与通知…（D03-deepen-006）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4 | 页面对象 BLE GATT（D03-deepen-006） |
| 关键参数与范围 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | nRF52840 32 MHz HFXO 晶振、32.768 kHz LFXO、ANT 50 Ω 匹配、DEC1–DEC6 去耦、SWDIO/SWCLK、复位 nRESET | 按板级设计与数据手册检查 |
| 常用命令 | bluetoothctl ; btmon -w ble.btsnoop ; btmgmt info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms ; W (15320) bt: supervision timeout, reason=0x08 ; E (8120) bt_gatt: ATT error 0x0D… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 3622 示例：帧长 30 B、CRC16=0xBE46、RSSI -87 dBm、退避 4 s、输入约 1142 token/输出约 382 token（示例单价折算 USD 0.000801） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | bt-sig；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D03-deepen-006 的版本、链接与复查周期 |

## 本页事实清单（D03-deepen-006）

- **事实 1：** PRD 每条需求有唯一编号（FR-01），可被后续接口契约、测试用例与代码提交引用。（D03-deepen-006）
- **事实 2：** 非功能指标写成可测量阈值：如 2.4 GHz 重连 <15 s、MQTT 断线重连 <30 s、休眠电流 <50 µA（按场景）。（D03-deepen-006）
- **事实 3：** PRD 明确协议版本：MQTT 3.1.1 或 5.0、TLS 1.2/1.3、CoAP RFC 7252、LoRaWAN 1.0.3。（D03-deepen-006）
- **事实 4：** 硬件约束写明芯片型号/外设数量/引脚冲突，避免需求超出资源（如 ESP32-S3 无 802.15.4）。（D03-deepen-006）
- **事实 5：** 不在范围（Out of Scope）单列，避免开发把 5 GHz Wi-Fi 等未支持能力当默认要求。（D03-deepen-006）
- **事实 6：** ATT_MTU 默认 23 字节（ATT 头 3 字节，默认通知有效载荷约 20 字节），可通过 Exchange MTU 协商至最大 517 字节。（D03-deepen-006）
- **事实 7：** BLE 经典广播 PDU 载荷 37 字节 = AdvA 6 字节 + AdvData 31 字节；扩展广播由 BLE 5 扩展链路支持。（D03-deepen-006）
- **事实 8：** CCCD（UUID 0x2902）写 0x0001 使能通知，写 0x0002 使能指示；指示需要 ATT 确认，通知不需要。（D03-deepen-006）
- **事实 9：** 连接参数必须满足 supervision_timeout > (1 + slave_latency) × connection_interval × 2，例如 interval=30 ms、latency=4 时 timeout 应 >300 ms。（D03-deepen-006）
- **事实 10：** 种子 3622 示例：帧长 30 B、CRC16=0xBE46、RSSI -87 dBm、退避 4 s、输入约 1142 token/输出约 382 token（示例单价折算 USD 0.000801）（D03-deepen-006）

## 适用场景与风险边界：深化：BLE GATT/GAP…（D03-deepen-006）

D03-deepen-006 记录的对象为 BLE GATT/GAP 连接与通知，主验证命令 `bluetoothctl`；本文用产品需求文档 PRD 组织事实、操作与反例，种子 3622 示例：帧长 30 B、CRC16=0xBE46、RSSI -87 dBm、退避 4 s、输入约 1142 token/输出约 382 token（示例单价折算 USD 0.000801）（补充：见「深化：BLE GATT/GAP 连接与通知产品需求文档 PRD：规格与验收——网络出口、代理与离线回退」）。（记录 S3622-7847/1） 把正常与异常现象都转为可判定条目，并保存到 BLE GATT/GAP 连接与通知的证据目录；参数 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节。（记录 S3622-7847/2）

复核 D03-deepen-006 时逐字确认：PRD 明确协议版本：MQTT 3.1.1 或 5.0、TLS 1.2/1.3、CoAP RFC 7252、LoRaWAN 1.0.3（S3622-7847）。记录 D03-deepen-006 的关键前提：收集官方手册章节与现有实现；对应 S3622-7847 的证据文件。对 D03-deepen-006 的验收而言，评审并映射测试/验收证据；核对通过后登记 S3622-7847。

执行产品需求文档 PRD 时注意：PRD 每条需求有唯一编号（FR-01），可被后续接口契约、测试用例与代码提交引用。（D03-deepen-006）；最终由 D03-deepen-006 的清单核验（S3622-7847）（补充：见「深化：BLE GATT/GAP 连接与通知产品需求文档 PRD：规格与验收——网络出口、代理与离线回退」）。结合产品需求文档 PRD，PRD 明确协议版本：MQTT 3.1.1 或 5.0、TLS 1.2/1.3、CoAP RFC 7252、LoRaWAN 1.0.3。（D03-deepen-006）；若与预期不符，按 S3622-7847 回到原始证据定位（D03-deepen-006）。编号 S3622-7847（D03-deepen-006）的算例条件：CRC16=0xBE46，帧长 30 B，信号 -87 dBm，重试退避 4 s，预算 1142+382 token（USD 0.000801）。

证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 Bluetooth SIG 规范页的版本与访问日期（补充：见「深化：BLE GATT/GAP 连接与通知产品需求文档 PRD：规格与验收——网络出口、代理与离线回退」）。（记录 S3622-7847/3） 最终交付包含：证据包、命令记录、种子 3622 示例：帧长 30 B、CRC16=0xBE46、RSSI -87 dBm、退避 4 s、输入约 1142 token/输出约 382 token（示例单价折算 USD 0.000801） 的预算说明、风险清单与验收签字。（记录 S3622-7847/4）

在 D03-deepen-006 的证据表中补一行：不在范围（Out of Scope）单列，避免开发把 5 GHz Wi-Fi 等未支持能力当默认要求。（D03-deepen-006）（编号 S3622-7847）（补充：见「深化：BLE GATT/GAP 连接与通知产品需求文档 PRD：规格与验收——网络出口、代理与离线回退」）。执行产品需求文档 PRD 时注意：BLE 经典广播 PDU 载荷 37 字节 = AdvA 6 字节 + AdvData 31 字节；扩展广播由 BLE 5 扩展链路支持。（D03-deepen-006）；最终由 D03-deepen-006 的清单核验（S3622-7847）（补充：见「深化：BLE GATT/GAP 连接与通知产品需求文档 PRD：规格与验收——网络出口、代理与离线回退」）。复核清单第 D03-deepen-006 项：连接参数必须满足 supervision_timeout > (1 + slave_latency) × connection_interval × 2，例如 interval=30 ms、latency=4 时 timeout 应 >300 ms。（D03-deepen-006）（编号 S3622-7847）（补充：见「深化：BLE GATT/GAP 连接与通知产品需求文档 PRD：规格与验收——网络出口、代理与离线回退」）。本页 D03-deepen-006 的种子算例（S3622-7847）：帧长 30 B、CRC16=0xBE46、RSSI -87 dBm、退避 4 s、输入约 1142 token/输出约 382 token（USD 0.000801）。

D03-deepen-006 记录的对象为 BLE GATT/GAP 连接与通知，主验证命令 `bluetoothctl`；本文用产品需求文档 PRD 组织事实、操作与反例，种子 3622 示例：帧长 30 B、CRC16=0xBE46、RSSI -87 dBm、退避 4 s、输入约 1142 token/输出约 382 token（示例单价折算 USD 0.000801）（补充：见「深化：BLE GATT/GAP 连接与通知产品需求文档 PRD：规格与验收——网络出口、代理与离线回退」）。（记录 S3622-7847/5） 编号 S3622-7847（D03-deepen-006）的算例条件：CRC16=0xBE46，帧长 30 B，信号 -87 dBm，重试退避 4 s，预算 1142+382 token（USD 0.000801）。本页算例/预算口径：种子 3622 示例：帧长 30 B、CRC16=0xBE46、RSSI -87 dBm、退避 4 s、输入约 1142 token/输出约 382 token（示例单价折算 USD 0.000801）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S3622-7847/6）

将 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节列为 D03-deepen-006 的必填证据（编号 S3622-7847）。从风险控制角度，连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE）；在 D03-deepen-006 中把它写成失败注入或回归用例（S3622-7847）。现场核对项（D03-deepen-006）：典型故障现象：连接后约 30 s 断开，同时保留 S3622-7847 的原始输出。

## 落地步骤要点（8 条）（D03-deepen-006）

1. **范围与完成定义。** 处理「深化：BLE GATT/GAP 连接与通知产品需求文档 PRD：规格与验收——网络出口…」时先固定完成定义：以 `bluetoothctl` 复跑并满足「PRD 每条需求有唯一编号（FR-01），可被后续接口契约、测试用例与代码提交引用。」，改动范围限定在 BLE GATT/GAP 连接与通知，不顺手修改无关模块。记录 D03-deepen-006：对象 BLE GATT/GAP 连接与通知，方法产品需求文档 PRD，验收命令 `bluetoothctl`。
2. **输入证据与上下文。** 把 Bluetooth SIG 规范页的适用版本、章节与本地 `bluetoothctl` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 ble-gatt-prd-egress-offline，来源锚点 Bluetooth SIG 规范页，算例/预算种子 3622 示例：帧长 30 B、CRC16=0xBE46、RSSI -87 dBm、退避 4 s、输入约 1142 token/输出约 382 token（示例单价折算 USD 0.000801）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 3622 示例：帧长 30 B、CRC16=0xBE46、RSSI -87 dBm、退避 4 s、输入约 1142 token/输出约 382 token（示例单价折算 USD 0.000801） 仅用于说明计算口径。核验口径 D03-deepen-006：ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节；寄存器/字段 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D03-deepen-006：先执行 `bluetoothctl` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D03-deepen-006）：PRD 每条需求有唯一编号（FR-01），可被后续接口契约、测试用例与代码提交引用。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D03-deepen-006）：PRD 缺少可测字段或版本引用；次级风险规格与测试/接口契约不一致。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 3622 示例：帧长 30 B、CRC16=0xBE46、RSSI -87 dBm、退避 4 s、输入约 1142 token/输出约 382 token（示例单价折算 USD 0.000801） 记录。边界记录（D03-deepen-006）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `bluetoothctl` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D03-deepen-006）：下次重跑 `bluetoothctl`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D03-deepen-006）

以下命令按 BLE GATT/GAP 连接与通知与产品需求文档 PRD 的路径改写后执行，输出与版本需保存到证据目录（记录 D03-deepen-006）（补充：见「深化：BLE GATT/GAP 连接与通知产品需求文档 PRD：规格与验收——网络出口、代理与离线回退」）。

```bash
bluetoothctl
btmon -w ble.btsnoop
btmgmt info
hcitool lescan --duplicates
git diff --stat
cat spec.md | sed -n '1,120p'
# 证据保存与校验：种子 3622 示例：帧长 30 B、CRC16=0xBE46、RSSI -87 dBm、退避 4 s、输入约 1142 token/输出约 382 token（示例单价折算 USD 0.000801）
sha256sum evidence_D03-deepen-006.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 产品需求文档 PRD 字段模板（D03-deepen-006）

```yaml
- field: "背景与问题陈述"
- field: "目标用户/使用场景"
- field: "功能需求（编号 FR-01…）"
- field: "非功能需求（吞吐/延迟/功耗/安全）"
- field: "硬件/协议约束与型号"
- field: "验收指标与不在范围"
  source: "GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A…"
  acceptance: "连接保持 10 min 无断开"
  status: draft
```

## 核对、判定与证据矩阵（D03-deepen-006）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：BLE GATT/GAP 连接与通知…」核对：连上后 30 s 断开 | 监督超时小于 (1+latency)×interval×2 或丢包 | btmon/btsnoop + 连接参数日志 | timeout ≥ 2×(1+latency)×interval 且实测保持 10… |
| 检查维度 2 | 「深化：BLE GATT/GAP 连接与通知…」核对：写特征返回 ATT 0x0D | 写入长度与特性值长度不符 | GATT 表 + btmon ATT Write 请求 | 长度/偏移与 GATT 定义一致且返回 0x00 |
| 检查维度 3 | 「深化：BLE GATT/GAP 连接与通知…」核对：notify 不触发 | 客户端未写 CCCD 0x2902 或未使能 | btmon Handle Value Indication/Notification | CCCD=0x0001 且每次 notify 有 ATT 包 |
| 检查维度 4 | 「深化：BLE GATT/GAP 连接与通知…」核对：PRD 每条需求有唯一编号（FR-01），可被后续接口契约… | 是否满足「PRD 每条需求有唯一编号（FR-01），可被后续接口契约、测试用例与代码提交引用。」 | 命令 `bluetoothctl` 输出/日志 | 通过 / 需复核（D03-deepen-006） |
| 检查维度 5 | 「深化：BLE GATT/GAP 连接与通知…」核对：非功能指标写成可测量阈值：如 2.4 GHz 重连 <15 s… | 是否满足「非功能指标写成可测量阈值：如 2.4 GHz 重连 <15 s、MQTT 断线重连… | 命令 `bluetoothctl` 输出/日志 | 通过 / 需复核（D03-deepen-006） |

## 预算、重试与时间口径（D03-deepen-006）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1142 token / 输出约 382 token | 按示例单价折算 USD 0.000801；种子 3622 示例：帧长 30 B、CRC16=0xBE46、RSSI -87 dBm、退避 4 s、输入约 1142 token/输出约 382 token（示例单价折算 USD 0.000801） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -87 dBm，帧长 30 B，CRC16=0xBE46 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D03-deepen-006 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D03-deepen-006）

- **误区 1：** 把「PRD 缺少可测字段或版本引用」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D03-deepen-006）。纠正：规格与测试/接口契约不一致（记录 D03-deepen-006）。
- **误区 2：** 未核对版本与来源就引用参数：Bluetooth SIG 规范页的适用版本/章节需与 BLE GATT/GAP 连接与通知匹配（D03-deepen-006）。纠正：连接参数与手机策略不兼容导致监督超时（记录 D03-deepen-006）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖规格与测试/接口契约不一致，必须保留失败输出与 diff（D03-deepen-006）。纠正：CCCD 没有写入或写入了错误句柄（记录 D03-deepen-006）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 3622 示例：帧长 30 B、CRC16=0xBE46、RSSI -87 dBm、退避 4 s、输入约 1142 token/输出约 382 token（示例单价折算 USD 0.000801） 仅作口径说明，上板需仪器与环境记录（D03-deepen-006）。纠正：PRD 缺少可测字段或版本引用（记录 D03-deepen-006）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D03-deepen-006）。纠正：规格与测试/接口契约不一致（记录 D03-deepen-006）。

## 签字前检查（D03-deepen-006）

- [ ] PRD 每条需求有唯一编号（FR-01），可被后续接口契约、测试用例与代码提交引用。（D03-deepen-006）
- [ ] 非功能指标写成可测量阈值：如 2.4 GHz 重连 <15 s、MQTT 断线重连 <30 s、休眠电流 <50 µA（按场景）。（D03-deepen-006）
- [ ] PRD 明确协议版本：MQTT 3.1.1 或 5.0、TLS 1.2/1.3、CoAP RFC 7252、LoRaWAN 1.0.3。（D03-deepen-006）
- [ ] 硬件约束写明芯片型号/外设数量/引脚冲突，避免需求超出资源（如 ESP32-S3 无 802.15.4）。（D03-deepen-006）
- [ ] 不在范围（Out of Scope）单列，避免开发把 5 GHz Wi-Fi 等未支持能力当默认要求。（D03-deepen-006）
- [ ] 字段带型号/版本/来源章节（D03-deepen-006）
- [ ] 已保存 `bluetoothctl` 的原始输出、退出码与版本/日期（2026-12-16）（D03-deepen-006）
- [ ] 已核对 Bluetooth SIG 规范页的适用版本/章节并标注来源（D03-deepen-006）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D03-deepen-006）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D03-deepen-006）

## 相关条目（D03-deepen-006）

- 基础页：[r05-006-ble-gatt-prd.md](r05-006-ble-gatt-prd.md)
- 同模块关联：[r05-deepen-009-ble-gatt-acceptance-routing-context.md](r05-deepen-009-ble-gatt-acceptance-routing-context.md)
- 跨模块阅读 D06：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D05）：[r05-001-min-repro-wifi-provision.md](../d05-ai-debugging/r05-001-min-repro-wifi-provision.md)
- 跨模块入口（D08）：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)

## 来源与口径核对（D03-deepen-006）

以下来源用于「深化：BLE GATT/GAP 连接与通知产品需求文档 PRD…」 口径核对（记录 D03-deepen-006），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-006）
- ESP-IDF NimBLE GATT 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-006）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-006）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-006）
- ESP-IDF ESP32-C6 蓝牙文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-006）

---

**上一篇**：[Wi-Fi 配网项目测试计划字段与判定表——团队交接与知识沉淀](./r05-deepen-005-wifi-provision-testplan-handoff.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[架构决策记录 ADR模板：BLE GATT协议栈规格包——抓包/串口命令审批与沙箱](./r05-deepen-007-ble-gatt-adr-capture-perm.md)
