---
title: "深化：BLE GATT 连接生命周期与并发审查——面向BLE GATT的操作与验收——弱网与并发压测"
description: "弱网与并发压测：围绕「BLE GATT 连接生命周期与并发审查——面向BLE GATT的操作与验收」补充 BLE GATT/GAP 连接与通知场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d07", "AI 辅助代码审查", "ble-gatt", "topic/ble"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d07-ai-code-review/r05-003-review-ble-lifecycle.md"
sources:
  - "Bluetooth SIG 规范页 · https://www.bluetooth.com/specifications/specs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF NimBLE GATT 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF Connect SDK 文档 · https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-C6 蓝牙文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# BLE GATT 连接生命周期与并发审查——面向BLE GATT的操作与验收——弱网与并发压测

「深化：BLE GATT 连接生命周期与并发审查——面向BLE GATT的操作与验收——弱网与并发压测」不假设读者已记住手册细节，因此把对象「BLE GATT/GAP 连接与通知」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D07-deepen-003）。本页按弱网与并发压测组织：验收命令为 `btmon -w ble.btsnoop`，通过标准为「连接 10 次断开后无泄漏」，核验日期 2026-12-16；算例口径种子 7367 示例：帧长 55 B、CRC16=0xF497、RSSI -92 dBm、退避 4 s、输入约 687 token/输出约 287 token（示例单价折算 USD 0.00055）。

## 场景锚点与输入事实：深化：BLE GATT 连接生命周期与并…（D07-deepen-003）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | BLE GATT/GAP 连接与通知 · 记录 D07-deepen-003 |
| 主题焦点 | 弱网与并发压测：围绕「BLE GATT 连接生命周期与并发审查——面向BLE GATT的操作与验收」补充 BLE GATT/GAP 连接与通知场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D07-deepen-003 |
| 关键参数/锚点 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31… · 记录 D07-deepen-003 |
| 寄存器/环境/约束 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03… · 记录 D07-deepen-003 |
| 主验证命令 | `btmon -w ble.btsnoop` · 记录 D07-deepen-003 |
| 验收指标 | 连接 10 次断开后无泄漏 · 记录 D07-deepen-003 |
| 适用版本/核验日期 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4；核验日期：2026-12-16 · 记录 D07-deepen-003 |

## 协议字段与现象速查：深化：BLE GATT 连接生命周期与并发审…（D07-deepen-003）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4 | 页面对象 BLE GATT（D07-deepen-003） |
| 关键参数与范围 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | nRF52840 32 MHz HFXO 晶振、32.768 kHz LFXO、ANT 50 Ω 匹配、DEC1–DEC6 去耦、SWDIO/SWCLK、复位 nRESET | 按板级设计与数据手册检查 |
| 常用命令 | bluetoothctl ; btmon -w ble.btsnoop ; btmgmt info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms ; W (15320) bt: supervision timeout, reason=0x08 ; E (8120) bt_gatt: ATT error 0x0D… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 7367 示例：帧长 55 B、CRC16=0xF497、RSSI -92 dBm、退避 4 s、输入约 687 token/输出约 287 token（示例单价折算 USD 0.00055） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | bt-sig；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D07-deepen-003 的版本、链接与复查周期 |

## 具体事实（10 项）（D07-deepen-003）

- **事实 1：** 检查连接参数 interval/latency/timeout 是否满足 timeout > (1+latency)×interval×2。（D07-deepen-003）
- **事实 2：** GATT 服务/特性表在连接期间不可释放；断开事件中停止 notify/indicate 并清理 CCCD 状态。（D07-deepen-003）
- **事实 3：** 长写/准备写（Prepare Write）需检查偏移与长度，越界返回 ATT 0x07/0x0D。（D07-deepen-003）
- **事实 4：** 广播数据 ≤31 字节（传统广播），超过应使用扩展广播或扫描响应分段。（D07-deepen-003）
- **事实 5：** ATT_MTU 默认 23 字节（ATT 头 3 字节，默认通知有效载荷约 20 字节），可通过 Exchange MTU 协商至最大 517 字节。（D07-deepen-003）
- **事实 6：** BLE 经典广播 PDU 载荷 37 字节 = AdvA 6 字节 + AdvData 31 字节；扩展广播由 BLE 5 扩展链路支持。（D07-deepen-003）
- **事实 7：** CCCD（UUID 0x2902）写 0x0001 使能通知，写 0x0002 使能指示；指示需要 ATT 确认，通知不需要。（D07-deepen-003）
- **事实 8：** 连接参数必须满足 supervision_timeout > (1 + slave_latency) × connection_interval × 2，例如 interval=30 ms、latency=4 时 timeout 应 >300 ms。（D07-deepen-003）
- **事实 9：** 审查 BLE 广播、连接参数、GATT 句柄生命周期与回调竞态：本页采用 BLE GATT/GAP 连接与通知作为落地对象，示例值均标注条件（D07-deepen-003）
- **事实 10：** 种子 7367 示例：帧长 55 B、CRC16=0xF497、RSSI -92 dBm、退避 4 s、输入约 687 token/输出约 287 token（示例单价折算 USD 0.00055）（D07-deepen-003）

## 场景拆解与工程边界：深化：BLE GATT 连接生命周期与并…（D07-deepen-003）

D07-deepen-003 把「深化：BLE GATT 连接生命周期与并发审查——面向BLE GATT的操作与验收——弱网与并发压测」当作可验证工程：对象 BLE GATT/GAP 连接与通知，方法弱网与并发压测，预算口径种子 7367 示例：帧长 55 B、CRC16=0xF497、RSSI -92 dBm、退避 4 s、输入约 687 token/输出约 287 token（示例单价折算 USD 0.00055）。（记录 S7367-4991/1） 关键参数包括 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节，寄存器/协议字段涉及 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37…；任何示例值都写成可复算条件而非“实测”口吻。（记录 S7367-4991/2）

检查 D07-deepen-003 时不要漏掉：日志样例：I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms；把它对应到编号 S7367-4991 的命令输出。在 D07-deepen-003 的核查（编号 S7367-4991）中，日志样例：E (8120) bt_gatt: ATT error 0x0D invalid attribute value length handle=0x0024。现场记录要点：写长度未校验返回错误码不当；填写时附上 D07-deepen-003 与编号 S7367-4991。

针对弱网与并发压测的落地：notify 无流控导致内存增长；把 D07-deepen-003 的判定结果写入 S7367-4991。面向 BLE GATT/GAP 连接与通知的交叉验证：连接 10 次断开后无泄漏，与 S7367-4991 对应的日志/抓包时间窗一并归档（D07-deepen-003）。记录 D07-deepen-003/S7367-4991 的示例参数：55 B 帧、0xF497 校验、-92 dBm、4 s 退避、687/287 token（USD 0.00055）。

复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测（补充：见「深化：BLE GATT 连接生命周期与并发审查——面向BLE GATT的操作与验收——弱网与并发压测」）。（记录 S7367-4991/3） 记录 D07-deepen-003 的下一步：按 `btmon -w ble.btsnoop` 复跑并保存输出；若仍失败，把 GATT 表静态初始化但连接后释放指针写成最小反例。（记录 S7367-4991/4）

围绕 D07-deepen-003，连接参数协商符合平台要求；该条对应记录编号 S7367-4991。把上述事实落到 BLE GATT/GAP 连接与通知场景：用 btmon 抓 HCI 日志核对连接参数与 ATT 错误码，最终以 `btmon -w ble.btsnoop` 输出复核（D07-deepen-003 / S7367-4991）。现场核对项（D07-deepen-003）：检查连接参数 interval/latency/timeout 是否满足 timeout > (1+latency)×interval×2。（D07-deepen-003），同时保留 S7367-4991 的原始输出。本页 S7367-4991 复算样例：0xF497（CRC16）、55 B 载荷、-92 dBm、4 s、687/287 token、USD 0.00055，记录于 D07-deepen-003。

对「深化：BLE GATT 连接生命周期与并发审查——面向BLE GATT的操作与验收——弱网与并发压测」而言（D07-deepen-003），最省时间的顺序是先核对 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节，再按弱网与并发压测执行并保留 `btmon -w ble.btsnoop` 的原始输出。（记录 S7367-4991/5） 记录 D07-deepen-003/S7367-4991 的示例参数：55 B 帧、0xF497 校验、-92 dBm、4 s 退避、687/287 token（USD 0.00055）。本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期（补充：见「深化：BLE GATT 连接生命周期与并发审查——面向BLE GATT的操作与验收——弱网与并发压测」）。（记录 S7367-4991/6）

在 D07-deepen-003 的证据表中补一行：长写/准备写（Prepare Write）需检查偏移与长度，越界返回 ATT 0x07/0x0D。（D07-deepen-003）（编号 S7367-4991）。从风险控制角度，ATT_MTU 默认 23 字节（ATT 头 3 字节，默认通知有效载荷约 20 字节），可通过 Exchange MTU 协商至最大 517 字节。（D07-deepen-003）；在 D07-deepen-003 中把它写成失败注入或回归用例（S7367-4991）。对 D07-deepen-003 而言，CCCD（UUID 0x2902）写 0x0001 使能通知，写 0x0002 使能指示；指示需要 ATT 确认，通知不需要。（D07-deepen-003），这是后续判定与回归的依据（S7367-4991）。

## 关键要点（8 条）（D07-deepen-003）

1. **范围与完成定义。** 处理「深化：BLE GATT 连接生命周期与并发审查——面向BLE GATT的操作与验收——弱网与并发压测」时先固定完成定义：以 `btmon -w ble.btsnoop` 复跑并满足「连接 10 次断开后无泄漏」，改动范围限定在 BLE GATT/GAP 连接与通知，不顺手修改无关模块。记录 D07-deepen-003：对象 BLE GATT/GAP 连接与通知，方法弱网与并发压测，验收命令 `btmon -w ble.btsnoop`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 Bluetooth SIG 规范页，噪声日志先裁剪并保留行号。本页输入标识 review-ble-lifecycle-weaknet-stress，来源锚点 Bluetooth SIG 规范页，算例/预算种子 7367 示例：帧长 55 B、CRC16=0xF497、RSSI -92 dBm、退避 4 s、输入约 687 token/输出约 287 token（示例单价折算 USD 0.00055）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 7367 示例：帧长 55 B、CRC16=0xF497、RSSI -92 dBm、退避 4 s、输入约 687 token/输出约 287 token（示例单价折算 USD 0.00055） 仅用于说明计算口径。核验口径 D07-deepen-003：ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节；寄存器/字段 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D07-deepen-003：先执行 `btmon -w ble.btsnoop` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D07-deepen-003）：连接 10 次断开后无泄漏；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：GATT 表静态初始化但连接后释放指针；次级风险：写长度未校验返回错误码不当。两者都应写成反例/失败注入并加入回归集。反例记录（D07-deepen-003）：GATT 表静态初始化但连接后释放指针；次级风险写长度未校验返回错误码不当。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D07-deepen-003）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D07-deepen-003）：下次重跑 `btmon -w ble.btsnoop`，更新来源日期与遗留项清单。

## 取材命令与落地模板（D07-deepen-003）

以下命令按 BLE GATT/GAP 连接与通知与弱网与并发压测的路径改写后执行，输出与版本需保存到证据目录（记录 D07-deepen-003）（补充：见「深化：BLE GATT 连接生命周期与并发审查——面向BLE GATT的操作与验收——弱网与并发压测」）。

```bash
btmon -w ble.btsnoop
bluetoothctl  # connect / gatt.list-attributes
idf.py -p /dev/ttyUSB0 monitor
bluetoothctl
btmon -w ble.btsnoop
# 证据保存与校验：种子 7367 示例：帧长 55 B、CRC16=0xF497、RSSI -92 dBm、退避 4 s、输入约 687 token/输出约 287 token（示例单价折算 USD 0.00055）
sha256sum evidence_D07-deepen-003.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D07-deepen-003）

```json
{
  "topic": "review-ble-lifecycle",
  "domain": "ble-gatt",
  "steps": [
    "检查 GATT 表与连接/断开事件处理。",
    "用 btmon 抓 HCI 日志核对连接参数与 ATT 错误码。"
  ],
  "checks": [
    "连接 10 次断开后无泄漏",
    "ATT 错误码符合规范",
    "长包/大 MTU 行为正确"
  ],
  "source": "Bluetooth SIG 规范页",
  "verified_at": "2026-12-16"
}
```

## 风险与证据矩阵（D07-deepen-003）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：BLE GATT 连接生命周期与并发审查——面…」核对：连上后 30 s 断开 | 监督超时小于 (1+latency)×interval×2 或丢包 | btmon/btsnoop + 连接参数日志 | timeout ≥ 2×(1+latency)×interval 且实测保持 10… |
| 检查维度 2 | 「深化：BLE GATT 连接生命周期与并发审查——面…」核对：写特征返回 ATT 0x0D | 写入长度与特性值长度不符 | GATT 表 + btmon ATT Write 请求 | 长度/偏移与 GATT 定义一致且返回 0x00 |
| 检查维度 3 | 「深化：BLE GATT 连接生命周期与并发审查——面…」核对：notify 不触发 | 客户端未写 CCCD 0x2902 或未使能 | btmon Handle Value Indication/Notification | CCCD=0x0001 且每次 notify 有 ATT 包 |
| 检查维度 4 | 「深化：BLE GATT 连接生命周期与并发审查——面…」核对：连接 10 次断开后无泄漏 | 是否满足「连接 10 次断开后无泄漏」 | 命令 `btmon -w ble.btsnoop` 输出/日志 | 通过 / 需复核（D07-deepen-003） |
| 检查维度 5 | 「深化：BLE GATT 连接生命周期与并发审查——面…」核对：ATT 错误码符合规范 | 是否满足「ATT 错误码符合规范」 | 命令 `btmon -w ble.btsnoop` 输出/日志 | 通过 / 需复核（D07-deepen-003） |

## 资源与成本口径（D07-deepen-003）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 687 token / 输出约 287 token | 按示例单价折算 USD 0.00055；种子 7367 示例：帧长 55 B、CRC16=0xF497、RSSI -92 dBm、退避 4 s、输入约 687 token/输出约 287 token（示例单价折算 USD 0.00055） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -92 dBm，帧长 55 B，CRC16=0xF497 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D07-deepen-003 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 误区与纠正（D07-deepen-003）

- **误区 1：** 把「GATT 表静态初始化但连接后释放指针」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D07-deepen-003）。纠正：写长度未校验返回错误码不当（记录 D07-deepen-003）。
- **误区 2：** 未核对版本与来源就引用参数：Bluetooth SIG 规范页的适用版本/章节需与 BLE GATT/GAP 连接与通知匹配（D07-deepen-003）。纠正：notify 无流控导致内存增长（记录 D07-deepen-003）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖写长度未校验返回错误码不当，必须保留失败输出与 diff（D07-deepen-003）。纠正：连接参数不兼容手机被断开（记录 D07-deepen-003）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 7367 示例：帧长 55 B、CRC16=0xF497、RSSI -92 dBm、退避 4 s、输入约 687 token/输出约 287 token（示例单价折算 USD 0.00055） 仅作口径说明，上板需仪器与环境记录（D07-deepen-003）。纠正：连接参数与手机策略不兼容导致监督超时（记录 D07-deepen-003）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D07-deepen-003）。纠正：CCCD 没有写入或写入了错误句柄（记录 D07-deepen-003）。

## 交付前自查（D07-deepen-003）

- [ ] 连接 10 次断开后无泄漏（D07-deepen-003）
- [ ] ATT 错误码符合规范（D07-deepen-003）
- [ ] 长包/大 MTU 行为正确（D07-deepen-003）
- [ ] 连接参数协商符合平台要求（D07-deepen-003）
- [ ] 连接保持 10 min 无断开（D07-deepen-003）
- [ ] ATT 错误码在异常注入时稳定返回 0x0D（D07-deepen-003）
- [ ] 已保存 `btmon -w ble.btsnoop` 的原始输出、退出码与版本/日期（2026-12-16）（D07-deepen-003）
- [ ] 已核对 Bluetooth SIG 规范页的适用版本/章节并标注来源（D07-deepen-003）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D07-deepen-003）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D07-deepen-003）

## 参考与互链（D07-deepen-003）

- 基础页：[r05-003-review-ble-lifecycle.md](r05-003-review-ble-lifecycle.md)
- 同模块关联：[r05-deepen-006-review-socket-leak-egress-offline.md](r05-deepen-006-review-socket-leak-egress-offline.md)
- 跨模块阅读 D10：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D09）：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)
- 跨模块入口（D12）：[r05-001-token-metering-mqtt.md](../d12-cost-quota/r05-001-token-metering-mqtt.md)

## 来源与口径核对（D07-deepen-003）

以下来源用于「深化：BLE GATT 连接生命周期与并发审查——面向BLE…」 口径核对（记录 D07-deepen-003），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-deepen-003）
- ESP-IDF NimBLE GATT 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-deepen-003）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-deepen-003）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-deepen-003）
- ESP-IDF ESP32-C6 蓝牙文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-deepen-003）

---

**上一篇**：[联网任务 HardFault/竞态/栈溢出场景下的TLS 证书校验与 SNI 审查——失败](./r05-deepen-002-review-tls-config-failure-postmortem.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[专题：Wi-Fi 重连退避与事件审查（LoRaWAN）——自动化脚本与批处理](./r05-deepen-004-review-wifi-reconnect-automation.md)
