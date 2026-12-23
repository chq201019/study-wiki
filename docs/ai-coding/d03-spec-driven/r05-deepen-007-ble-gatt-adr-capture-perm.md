---
title: "深化：架构决策记录 ADR模板：BLE GATT协议栈规格包——抓包/串口命令审批与沙箱"
description: "抓包/串口命令审批与沙箱：围绕「架构决策记录 ADR模板：BLE GATT协议栈规格包」补充规格变更影响、证据链审计、反例与跨平台迁移检查表（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d03", "规格驱动开发", "ble-gatt", "topic/ble"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d03-spec-driven/r05-007-ble-gatt-adr.md"
manual_ref: "GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03/0x05/0x06/0x07/0x08/0x0C/0x0D/0x0E/0x0F"
sources:
  - "Bluetooth SIG 规范页 · https://www.bluetooth.com/specifications/specs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF NimBLE GATT 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF Connect SDK 文档 · https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-C6 蓝牙文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 架构决策记录 ADR模板：BLE GATT协议栈规格包——抓包/串口命令审批与沙箱

「深化：架构决策记录 ADR模板：BLE GATT协议栈规格包——抓包/串口命令审批与沙箱」不假设读者已记住手册细节，因此把对象「BLE GATT/GAP 连接与通知」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D03-deepen-007）。本页按架构决策记录 ADR 组织：验收命令为 `bluetoothctl`，通过标准为「ADR 记录为什么选 A 不选 B，必须列出至少 2 个候选方案及被拒原因（补充：见「深化：架构决策记录 ADR模板：BLE GATT协议栈规格包——抓包/串口命令审批与沙箱」）。」，核验日期 2026-12-16；算例口径种子 3719 示例：帧长 127 B、CRC16=0xDA57、RSSI -74 dBm、退避 16 s、输入约 1239 token/输出约 479 token（示例单价折算 USD 0.000947）。

## 事实速查与参数表：深化：架构决策记录 ADR模板：BLE…（D03-deepen-007）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | BLE GATT/GAP 连接与通知 · 记录 D03-deepen-007 |
| 主题焦点 | 抓包/串口命令审批与沙箱：围绕「架构决策记录 ADR模板：BLE GATT协议栈规格包」补充规格变更影响、证据链审计、反例与跨平台迁移检查表 · 记录 D03-deepen-007 |
| 关键参数/锚点 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31… · 记录 D03-deepen-007 |
| 寄存器/环境/约束 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03… · 记录 D03-deepen-007 |
| 主验证命令 | `bluetoothctl` · 记录 D03-deepen-007 |
| 验收指标 | ADR 记录为什么选 A 不选 B，必须列出至少 2 个候选方案及被拒原因。· 记录 D03-deepen-007 |
| 适用版本/核验日期 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4；核验日期：2026-12-16 · 记录 D03-deepen-007 |

## 硬件/网络参数速查：深化：架构决策记录 ADR模板：BLE…（D03-deepen-007）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4 | 页面对象 BLE GATT（D03-deepen-007） |
| 关键参数与范围 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | nRF52840 32 MHz HFXO 晶振、32.768 kHz LFXO、ANT 50 Ω 匹配、DEC1–DEC6 去耦、SWDIO/SWCLK、复位 nRESET | 按板级设计与数据手册检查 |
| 常用命令 | bluetoothctl ; btmon -w ble.btsnoop ; btmgmt info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms ; W (15320) bt: supervision timeout, reason=0x08 ; E (8120) bt_gatt: ATT error 0x0D… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 3719 示例：帧长 127 B、CRC16=0xDA57、RSSI -74 dBm、退避 16 s、输入约 1239 token/输出约 479 token（示例单价折算 USD 0.000947） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | bt-sig；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D03-deepen-007 的版本、链接与复查周期 |

## 核验事实列表（D03-deepen-007）

- **事实 1：** ADR 记录为什么选 A 不选 B，必须列出至少 2 个候选方案及被拒原因。（D03-deepen-007）
- **事实 2：** 嵌入 ADR 需写明资源约束数字：RAM/Flash/功耗/外设，如 TLS 占用内部 RAM 约 40–60 KB（按配置变化）。（D03-deepen-007）
- **事实 3：** ADR 状态可演进：Superseded 时应指向新 ADR 编号，保留历史链接。（D03-deepen-007）
- **事实 4：** ADR 与代码同仓库评审，决策变更需新 ADR 而非直接改旧文。（D03-deepen-007）
- **事实 5：** 协议栈选择 ADR 示例：LwIP vs W5500 硬件栈、Mosquitto 桥接 vs 直连、Thread vs Zigbee。（D03-deepen-007）
- **事实 6：** ATT_MTU 默认 23 字节（ATT 头 3 字节，默认通知有效载荷约 20 字节），可通过 Exchange MTU 协商至最大 517 字节。（D03-deepen-007）
- **事实 7：** BLE 经典广播 PDU 载荷 37 字节 = AdvA 6 字节 + AdvData 31 字节；扩展广播由 BLE 5 扩展链路支持。（D03-deepen-007）
- **事实 8：** CCCD（UUID 0x2902）写 0x0001 使能通知，写 0x0002 使能指示；指示需要 ATT 确认，通知不需要。（D03-deepen-007）
- **事实 9：** 连接参数必须满足 supervision_timeout > (1 + slave_latency) × connection_interval × 2，例如 interval=30 ms、latency=4 时 timeout 应 >300 ms。（D03-deepen-007）
- **事实 10：** 种子 3719 示例：帧长 127 B、CRC16=0xDA57、RSSI -74 dBm、退避 16 s、输入约 1239 token/输出约 479 token（示例单价折算 USD 0.000947）（D03-deepen-007）

## 适用场景与风险边界：深化：架构决策记录 ADR模板：BLE…（D03-deepen-007）

把「深化：架构决策记录 ADR模板：BLE GATT协议栈规格包——抓包/串口命令审批与沙箱」当作一次可复跑的小工程（D03-deepen-007）：对象 BLE GATT/GAP 连接与通知，关键约束 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节，并用架构决策记录 ADR 固定变量。（记录 S3719-1969/1） 把正常与异常现象都转为可判定条目，并保存到 BLE GATT/GAP 连接与通知的证据目录；参数 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节。（记录 S3719-1969/2）

在 D03-deepen-007 的核查（编号 S3719-1969）中，评审并映射测试/验收证据。对 D03-deepen-007 的验收而言，嵌入 ADR 需写明资源约束数字：RAM/Flash/功耗/外设，如 TLS 占用内部 RAM 约 40–60 KB（按配置变化）。（D03-deepen-007）；核对通过后登记 S3719-1969（补充：见「深化：架构决策记录 ADR模板：BLE GATT协议栈规格包——抓包/串口命令审批与沙箱」）。对 D03-deepen-007 的验收而言，ADR 与代码同仓库评审，决策变更需新 ADR 而非直接改旧文。（D03-deepen-007）；核对通过后登记 S3719-1969（补充：见「深化：架构决策记录 ADR模板：BLE GATT协议栈规格包——抓包/串口命令审批与沙箱」）。

在 BLE GATT/GAP 连接与通知任务里，协议栈选择 ADR 示例：LwIP vs W5500 硬件栈、Mosquitto 桥接 vs 直连、Thread vs Zigbee。（D03-deepen-007），随后用 D03-deepen-007/S3719-1969 的记录对照预期。从 BLE GATT/GAP 连接与通知的观测点出发，BLE 经典广播 PDU 载荷 37 字节 = AdvA 6 字节 + AdvData 31 字节；扩展广播由 BLE 5 扩展链路支持。（D03-deepen-007）；D03-deepen-007 的复跑结果记入 S3719-1969。本页 S3719-1969 复算样例：0xDA57（CRC16）、127 B 载荷、-74 dBm、16 s、1239/479 token、USD 0.000947，记录于 D03-deepen-007（补充：见「深化：架构决策记录 ADR模板：BLE GATT协议栈规格包——抓包/串口命令审批与沙箱」）。

风险前置检查：ADR 缺少可测字段或版本引用；同时避免规格与测试/接口契约不一致（补充：见「深化：架构决策记录 ADR模板：BLE GATT协议栈规格包——抓包/串口命令审批与沙箱」）。两项都要写成失败注入或回归用例（补充：见「深化：架构决策记录 ADR模板：BLE GATT协议栈规格包——抓包/串口命令审批与沙箱」）。（记录 S3719-1969/3） 本页 D03-deepen-007 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S3719-1969/4）

将连接参数必须满足 supervision_timeout > (1 + slave_latency) × connection_interval × 2，例如 interval=30 ms、latency=4 时 timeout 应 >300 ms。（D03-deepen-007） 列为 D03-deepen-007 的必填证据（编号 S3719-1969）。从风险控制角度，ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节；在 D03-deepen-007 中把它写成失败注入或回归用例（S3719-1969）。现场记录要点：连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE）；填写时附上 D03-deepen-007 与编号 S3719-1969。本页 S3719-1969 复算样例：0xDA57（CRC16）、127 B 载荷、-74 dBm、16 s、1239/479 token、USD 0.000947，记录于 D03-deepen-007（补充：见「深化：架构决策记录 ADR模板：BLE GATT协议栈规格包——抓包/串口命令审批与沙箱」）。

「深化：架构决策记录 ADR模板：BLE GATT协议栈规格包——抓包/串口命令审批与沙箱」（D03-deepen-007）不假设读者记住手册细节，先把 BLE GATT/GAP 连接与通知的寄存器/协议字段与架构决策记录 ADR 的观测点放到同一证据目录。（记录 S3719-1969/5） 记录 D03-deepen-007/S3719-1969 的示例参数：127 B 帧、0xDA57 校验、-74 dBm、16 s 退避、1239/479 token（USD 0.000947）。关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写（补充：见「深化：架构决策记录 ADR模板：BLE GATT协议栈规格包——抓包/串口命令审批与沙箱」）。（记录 S3719-1969/6）

本页证据要求写明：典型故障现象：连接后约 30 s 断开，并据此记录 S3719-1969。把上述事实落到 BLE GATT/GAP 连接与通知场景：典型故障现象：notify 不触发或丢包，最终以 `bluetoothctl` 输出复核（D03-deepen-007 / S3719-1969）（补充：见「深化：架构决策记录 ADR模板：BLE GATT协议栈规格包——抓包/串口命令审批与沙箱」）。具体到 D03-deepen-007：日志样例：W (15320) bt: supervision timeout, reason=0x08。

## 关键要点（8 条）（D03-deepen-007）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `bluetoothctl` 的退出码/摘要，再决定是否修改配置或代码。记录 D03-deepen-007：对象 BLE GATT/GAP 连接与通知，方法架构决策记录 ADR，验收命令 `bluetoothctl`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 ble-gatt-adr-capture-perm，来源锚点 Bluetooth SIG 规范页，算例/预算种子 3719 示例：帧长 127 B、CRC16=0xDA57、RSSI -74 dBm、退避 16 s、输入约 1239 token/输出约 479 token（示例单价折算 USD 0.000947）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 3719 示例：帧长 127 B、CRC16=0xDA57、RSSI -74 dBm、退避 16 s、输入约 1239 token/输出约 479 token（示例单价折算 USD 0.000947） 仅用于说明计算口径。核验口径 D03-deepen-007：ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节；寄存器/字段 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `bluetoothctl` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D03-deepen-007：先执行 `bluetoothctl` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖 ADR 记录为什么选 A 不选 B，必须列出至少 2 个候选方案及被拒原因。与异常路径；保留 `bluetoothctl` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D03-deepen-007）：ADR 记录为什么选 A 不选 B，必须列出至少 2 个候选方案及被拒原因。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D03-deepen-007）：ADR 缺少可测字段或版本引用；次级风险规格与测试/接口契约不一致。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D03-deepen-007）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `bluetoothctl` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D03-deepen-007）：下次重跑 `bluetoothctl`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D03-deepen-007）

以下命令按 BLE GATT/GAP 连接与通知与架构决策记录 ADR 的路径改写后执行，输出与版本需保存到证据目录（记录 D03-deepen-007）（补充：见「深化：架构决策记录 ADR模板：BLE GATT协议栈规格包——抓包/串口命令审批与沙箱」）。

```bash
bluetoothctl
btmon -w ble.btsnoop
btmgmt info
hcitool lescan --duplicates
git diff --stat
cat spec.md | sed -n '1,120p'
# 证据保存与校验：种子 3719 示例：帧长 127 B、CRC16=0xDA57、RSSI -74 dBm、退避 16 s、输入约 1239 token/输出约 479 token（示例单价折算 USD 0.000947）
sha256sum evidence_D03-deepen-007.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 架构决策记录 ADR 字段模板（D03-deepen-007）

```yaml
- field: "标题与状态（Proposed/Accepted/Superseded）"
- field: "背景与约束"
- field: "候选方案（≥2）"
- field: "决策与理由"
- field: "后果与风险"
- field: "复查日期与关联 ADR"
  source: "GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A…"
  acceptance: "连接保持 10 min 无断开"
  status: draft
```

## 记录与判定表（D03-deepen-007）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：架构决策记录 ADR模板：BLE…」核对：连上后 30 s 断开 | 监督超时小于 (1+latency)×interval×2 或丢包 | btmon/btsnoop + 连接参数日志 | timeout ≥ 2×(1+latency)×interval 且实测保持 10… |
| 检查维度 2 | 「深化：架构决策记录 ADR模板：BLE…」核对：写特征返回 ATT 0x0D | 写入长度与特性值长度不符 | GATT 表 + btmon ATT Write 请求 | 长度/偏移与 GATT 定义一致且返回 0x00 |
| 检查维度 3 | 「深化：架构决策记录 ADR模板：BLE…」核对：notify 不触发 | 客户端未写 CCCD 0x2902 或未使能 | btmon Handle Value Indication/Notification | CCCD=0x0001 且每次 notify 有 ATT 包 |
| 检查维度 4 | 「深化：架构决策记录 ADR模板：BLE…」核对：ADR 记录为什么选 A 不选 B，必须列出至少 2… | 是否满足「ADR 记录为什么选 A 不选 B，必须列出至少 2 个候选方案及被拒原因。」 | 命令 `bluetoothctl` 输出/日志 | 通过 / 需复核（D03-deepen-007） |
| 检查维度 5 | 「深化：架构决策记录 ADR模板：BLE…」核对：嵌入 ADR 需写明资源约束数字：RAM/Flash/功耗/外设，如… | 是否满足「嵌入 ADR 需写明资源约束数字：RAM/Flash/功耗/外设，如 TLS 占用内部…」 | 命令 `bluetoothctl` 输出/日志 | 通过 / 需复核（D03-deepen-007） |

## 成本与时间口径（D03-deepen-007）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1239 token / 输出约 479 token | 按示例单价折算 USD 0.000947；种子 3719 示例：帧长 127 B、CRC16=0xDA57、RSSI -74 dBm、退避 16 s、输入约 1239 token/输出约 479 token（示例单价折算 USD 0.000947） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -74 dBm，帧长 127 B，CRC16=0xDA57 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D03-deepen-007 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D03-deepen-007）

- **误区 1：** 把「ADR 缺少可测字段或版本引用」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D03-deepen-007）。纠正：规格与测试/接口契约不一致（记录 D03-deepen-007）。
- **误区 2：** 未核对版本与来源就引用参数：Bluetooth SIG 规范页的适用版本/章节需与 BLE GATT/GAP 连接与通知匹配（D03-deepen-007）。纠正：连接参数与手机策略不兼容导致监督超时（记录 D03-deepen-007）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖规格与测试/接口契约不一致，必须保留失败输出与 diff（D03-deepen-007）。纠正：CCCD 没有写入或写入了错误句柄（记录 D03-deepen-007）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 3719 示例：帧长 127 B、CRC16=0xDA57、RSSI -74 dBm、退避 16 s、输入约 1239 token/输出约 479 token（示例单价折算 USD 0.000947） 仅作口径说明，上板需仪器与环境记录（D03-deepen-007）。纠正：ADR 缺少可测字段或版本引用（记录 D03-deepen-007）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D03-deepen-007）。纠正：规格与测试/接口契约不一致（记录 D03-deepen-007）。

## 签字前检查（D03-deepen-007）

- [ ] ADR 记录为什么选 A 不选 B，必须列出至少 2 个候选方案及被拒原因。（D03-deepen-007）
- [ ] 嵌入 ADR 需写明资源约束数字：RAM/Flash/功耗/外设，如 TLS 占用内部 RAM 约 40–60 KB（按配置变化）。（D03-deepen-007）
- [ ] ADR 状态可演进：Superseded 时应指向新 ADR 编号，保留历史链接。（D03-deepen-007）
- [ ] ADR 与代码同仓库评审，决策变更需新 ADR 而非直接改旧文。（D03-deepen-007）
- [ ] 协议栈选择 ADR 示例：LwIP vs W5500 硬件栈、Mosquitto 桥接 vs 直连、Thread vs Zigbee。（D03-deepen-007）
- [ ] 字段带型号/版本/来源章节（D03-deepen-007）
- [ ] 已保存 `bluetoothctl` 的原始输出、退出码与版本/日期（2026-12-16）（D03-deepen-007）
- [ ] 已核对 Bluetooth SIG 规范页的适用版本/章节并标注来源（D03-deepen-007）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D03-deepen-007）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D03-deepen-007）

## 相关条目（D03-deepen-007）

- 基础页：[r05-007-ble-gatt-adr.md](r05-007-ble-gatt-adr.md)
- 同模块关联：[r05-deepen-012-mqtt-tls-adr-upgrade-regression.md](r05-deepen-012-mqtt-tls-adr-upgrade-regression.md)
- 跨模块阅读 D06：[r05-001-wifi-provision-boundary-equivalence.md](../d06-ai-testing/r05-001-wifi-provision-boundary-equivalence.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D05）：[r05-001-min-repro-wifi-provision.md](../d05-ai-debugging/r05-001-min-repro-wifi-provision.md)
- 跨模块入口（D08）：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)

## 来源与核验日期（D03-deepen-007）

以下来源用于「深化：架构决策记录 ADR模板：BLE GATT协议栈规格包——…」 口径核对（记录 D03-deepen-007），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-007）
- ESP-IDF NimBLE GATT 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-007）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-007）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-007）
- ESP-IDF ESP32-C6 蓝牙文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D03-deepen-007）

---

**上一篇**：[BLE GATT/GAP 连接与通知产品需求文档 PRD：规格与验收——网络出口](./r05-deepen-006-ble-gatt-prd-egress-offline.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[BLE GATT/GAP 连接与通知接口契约撰写指南——MCP 工具权限与数据外发](./r05-deepen-008-ble-gatt-contract-mcp-perm.md)
