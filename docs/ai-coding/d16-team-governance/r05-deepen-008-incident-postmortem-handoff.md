---
title: "深化：联网事故复盘——面向BLE GATT的操作与验收——团队交接与知识沉淀"
description: "团队交接与知识沉淀：围绕「联网事故复盘——面向BLE GATT的操作与验收」补充 BLE GATT/GAP 连接与通知场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d16", "团队流程与治理", "ble-gatt", "topic/ble"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d16-team-governance/r05-008-incident-postmortem.md"
sources:
  - "Bluetooth SIG 规范页 · https://www.bluetooth.com/specifications/specs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF NimBLE GATT 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF Connect SDK 文档 · https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-C6 蓝牙文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 联网事故复盘——面向BLE GATT的操作与验收——团队交接与知识沉淀

「深化：联网事故复盘——面向BLE GATT的操作与验收——团队交接与知识沉淀」不假设读者已记住手册细节，因此把对象「BLE GATT/GAP 连接与通知」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D16-deepen-008）。本页按团队交接与知识沉淀组织：验收命令为 `python3 tools/postmortem_check.py pm.md`，通过标准为「时间线/根因/改进项完整」，核验日期 2026-12-16；算例口径种子 6960 示例：帧长 8 B、CRC16=0x7C30、RSSI -70 dBm、退避 1 s、输入约 1680 token/输出约 360 token（示例单价折算 USD 0.000936）。

## 本页信息卡：深化：联网事故复盘——面向BLE…（D16-deepen-008）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | BLE GATT/GAP 连接与通知 · 记录 D16-deepen-008 |
| 主题焦点 | 团队交接与知识沉淀：围绕「联网事故复盘——面向BLE GATT的操作与验收」补充 BLE GATT/GAP 连接与通知场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D16-deepen-008 |
| 关键参数/锚点 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31… · 记录 D16-deepen-008 |
| 寄存器/环境/约束 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03… · 记录 D16-deepen-008 |
| 主验证命令 | `python3 tools/postmortem_check.py pm.md` · 记录 D16-deepen-008 |
| 验收指标 | 时间线/根因/改进项完整 · 记录 D16-deepen-008 |
| 适用版本/核验日期 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4；核验日期：2026-12-16 · 记录 D16-deepen-008 |

## 协议字段与现象速查：深化：联网事故复盘——面向BLE…（D16-deepen-008）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4 | 页面对象 BLE GATT（D16-deepen-008） |
| 关键参数与范围 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | nRF52840 32 MHz HFXO 晶振、32.768 kHz LFXO、ANT 50 Ω 匹配、DEC1–DEC6 去耦、SWDIO/SWCLK、复位 nRESET | 按板级设计与数据手册检查 |
| 常用命令 | bluetoothctl ; btmon -w ble.btsnoop ; btmgmt info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms ; W (15320) bt: supervision timeout, reason=0x08 ; E (8120) bt_gatt: ATT error 0x0D… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 6960 示例：帧长 8 B、CRC16=0x7C30、RSSI -70 dBm、退避 1 s、输入约 1680 token/输出约 360 token（示例单价折算 USD 0.000936） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | bt-sig；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D16-deepen-008 的版本、链接与复查周期 |

## 可核验事实清单（D16-deepen-008）

- **事实 1：** 复盘包含时间线、影响、根因、检测方式、恢复过程、改进项与负责人/截止日期。（D16-deepen-008）
- **事实 2：** 区分直接原因与系统性原因（测试缺口/监控缺失/流程问题）。（D16-deepen-008）
- **事实 3：** 改进项必须可验证并进入看板跟踪，逾期升级。（D16-deepen-008）
- **事实 4：** 涉及安全的按合规要求控制访问与披露。（D16-deepen-008）
- **事实 5：** ATT_MTU 默认 23 字节（ATT 头 3 字节，默认通知有效载荷约 20 字节），可通过 Exchange MTU 协商至最大 517 字节。（D16-deepen-008）
- **事实 6：** BLE 经典广播 PDU 载荷 37 字节 = AdvA 6 字节 + AdvData 31 字节；扩展广播由 BLE 5 扩展链路支持。（D16-deepen-008）
- **事实 7：** CCCD（UUID 0x2902）写 0x0001 使能通知，写 0x0002 使能指示；指示需要 ATT 确认，通知不需要。（D16-deepen-008）
- **事实 8：** 连接参数必须满足 supervision_timeout > (1 + slave_latency) × connection_interval × 2，例如 interval=30 ms、latency=4 时 timeout 应 >300 ms。（D16-deepen-008）
- **事实 9：** 对断网/OTA 失败/凭据泄露等事故做无责复盘与改进项跟踪：本页采用 BLE GATT/GAP 连接与通知作为落地对象，示例值均标注条件（D16-deepen-008）
- **事实 10：** 种子 6960 示例：帧长 8 B、CRC16=0x7C30、RSSI -70 dBm、退避 1 s、输入约 1680 token/输出约 360 token（示例单价折算 USD 0.000936）（D16-deepen-008）

## 场景拆解与工程边界：深化：联网事故复盘——面向BLE…（D16-deepen-008）

面向 BLE GATT/GAP 连接与通知的「深化：联网事故复盘——面向BLE GATT的操作与验收——团队交接与知识沉淀」（D16-deepen-008）：先列团队交接与知识沉淀的输入/输出与判定阈值，再运行 `python3 tools/postmortem_check.py pm.md` 对照结果。（记录 S6960-4086/1） 事实依据来自 Bluetooth SIG 规范页与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节。（记录 S6960-4086/2）

复核清单第 D16-deepen-008 项：复盘包含时间线、影响、根因、检测方式、恢复过程、改进项与负责人/截止日期。（D16-deepen-008）（编号 S6960-4086）。把以下内容写入 D16-deepen-008 的复现记录：改进项必须可验证并进入看板跟踪，逾期升级。（D16-deepen-008）（S6960-4086）。工作底稿里应保留这一条：ATT_MTU 默认 23 字节（ATT 头 3 字节，默认通知有效载荷约 20 字节），可通过 Exchange MTU 协商至最大 517 字节。（D16-deepen-008）（D16-deepen-008 / S6960-4086）。

在执行记录中补充：BLE 经典广播 PDU 载荷 37 字节 = AdvA 6 字节 + AdvData 31 字节；扩展广播由 BLE 5 扩展链路支持（补充：见「深化：联网事故复盘——面向BLE GATT的操作与验收——团队交接与知识沉淀」）。（D16-deepen-008），并由 D16-deepen-008 的验收清单核对（S6960-4086）（补充：见「深化：联网事故复盘——面向BLE GATT的操作与验收——团队交接与知识沉淀」）。在执行记录中补充：连接参数必须满足 supervision_timeout > (1 + slave_latency) × connection_interval × 2，例如 interval=30 ms、latency=4 时 timeout 应 >300 ms（补充：见「深化：联网事故复盘——面向BLE GATT的操作与验收——团队交接与知识沉淀」）。（D16-deepen-008），并由 D16-deepen-008 的验收清单核对（S6960-4086）（补充：见「深化：联网事故复盘——面向BLE GATT的操作与验收——团队交接与知识沉淀」）。示例值核对行（D16-deepen-008 / S6960-4086）：8 B、CRC16=0x7C30、-70 dBm、退避 1 s、token 1680/360、费用 USD 0.000936。

验收证据应覆盖正常流、边界值与异常路径：日志关键字、抓包字段、计数与耗时都必须可复查（补充：见「深化：联网事故复盘——面向BLE GATT的操作与验收——团队交接与知识沉淀」）。（记录 S6960-4086/3） 记录 D16-deepen-008 的下一步：按 `python3 tools/postmortem_check.py pm.md` 复跑并保存输出；若仍失败，把复盘变追责导致隐瞒信息写成最小反例。（记录 S6960-4086/4）

对 D16-deepen-008 的验收而言，种子 6960 示例：帧长 8 B、CRC16=0x7C30、RSSI -70 dBm、退避 1 s、输入约 1680 token/输出约 360 token（示例单价折算 USD 0.000936）（D16-deepen-008）；核对通过后登记 S6960-4086。针对团队交接与知识沉淀的落地：GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03/0x05/0x06/0x07/0x08/0x0C/0x0D/0x0E/0x0F；把 D16-deepen-008 的判定结果写入 S6960-4086。现场记录要点：nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流；填写时附上 D16-deepen-008 与编号 S6960-4086。本页 S6960-4086 复算样例：0x7C30（CRC16）、8 B 载荷、-70 dBm、1 s、1680/360 token、USD 0.000936，记录于 D16-deepen-008。

本页 D16-deepen-008 的讨论边界限定在 BLE GATT/GAP 连接与通知：不做无关 refactor，只围绕团队交接与知识沉淀收集可验证证据，种子 6960 示例：帧长 8 B、CRC16=0x7C30、RSSI -70 dBm、退避 1 s、输入约 1680 token/输出约 360 token（示例单价折算 USD 0.000936）。（记录 S6960-4086/5） 示例值核对行（D16-deepen-008 / S6960-4086）：8 B、CRC16=0x7C30、-70 dBm、退避 1 s、token 1680/360、费用 USD 0.000936。完成后把本页 D16-deepen-008 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S6960-4086/6）

围绕 D16-deepen-008，典型故障现象：写特征返回 ATT 0x0D；该条对应记录编号 S6960-4086。把上述事实落到 BLE GATT/GAP 连接与通知场景：日志样例：I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms，最终以 `python3 tools/postmortem_check.py pm.md` 输出复核（D16-deepen-008 / S6960-4086）。对 D16-deepen-008 而言，日志样例：E (8120) bt_gatt: ATT error 0x0D invalid attribute value length handle=0x0024，这是后续判定与回归的依据（S6960-4086）。

## 方法要点（8 条）（D16-deepen-008）

1. **范围与完成定义。** 处理「深化：联网事故复盘——面向BLE GATT的操作与验收——团队交接与知识沉淀」时先固定完成定义：以 `python3 tools/postmortem_check.py pm.md` 复跑并满足「时间线/根因/改进项完整」，改动范围限定在 BLE GATT/GAP 连接与通知，不顺手修改无关模块。记录 D16-deepen-008：对象 BLE GATT/GAP 连接与通知，方法团队交接与知识沉淀，验收命令 `python3 tools/postmortem_check.py pm.md`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 incident-postmortem-handoff，来源锚点 Bluetooth SIG 规范页，算例/预算种子 6960 示例：帧长 8 B、CRC16=0x7C30、RSSI -70 dBm、退避 1 s、输入约 1680 token/输出约 360 token（示例单价折算 USD 0.000936）。
3. **事实参数与口径。** 引用官方来源 Bluetooth SIG 规范页时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D16-deepen-008：ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节；寄存器/字段 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `python3 tools/postmortem_check.py pm.md` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D16-deepen-008：先执行 `python3 tools/postmortem_check.py pm.md` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖时间线/根因/改进项完整与异常路径；保留 `python3 tools/postmortem_check.py pm.md` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D16-deepen-008）：时间线/根因/改进项完整；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：复盘变追责导致隐瞒信息；次级风险：只有结论没有时间线/证据。两者都应写成反例/失败注入并加入回归集。反例记录（D16-deepen-008）：复盘变追责导致隐瞒信息；次级风险只有结论没有时间线/证据。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D16-deepen-008）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D16-deepen-008）：下次重跑 `python3 tools/postmortem_check.py pm.md`，更新来源日期与遗留项清单。

## 命令与模板实操记录（D16-deepen-008）

以下命令按 BLE GATT/GAP 连接与通知与团队交接与知识沉淀的路径改写后执行，输出与版本需保存到证据目录（记录 D16-deepen-008）（补充：见「深化：联网事故复盘——面向BLE GATT的操作与验收——团队交接与知识沉淀」）。

```bash
python3 tools/postmortem_check.py pm.md
grep -n 'Action\|负责人\|截止' pm.md
python3 tools/action_track.py list --overdue
bluetoothctl
btmon -w ble.btsnoop
# 证据保存与校验：种子 6960 示例：帧长 8 B、CRC16=0x7C30、RSSI -70 dBm、退避 1 s、输入约 1680 token/输出约 360 token（示例单价折算 USD 0.000936）
sha256sum evidence_D16-deepen-008.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D16-deepen-008）

```json
{
  "topic": "incident-postmortem",
  "domain": "ble-gatt",
  "steps": [
    "事故后 48 h 内完成初稿。",
    "相关人评审补充时间线/证据。"
  ],
  "checks": [
    "时间线/根因/改进项完整",
    "改进项有主有期",
    "复查关闭"
  ],
  "source": "Bluetooth SIG 规范页",
  "verified_at": "2026-12-16"
}
```

## 证据与判定表（D16-deepen-008）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：联网事故复盘——面向BLE GATT的操作与验…」核对：连上后 30 s 断开 | 监督超时小于 (1+latency)×interval×2 或丢包 | btmon/btsnoop + 连接参数日志 | timeout ≥ 2×(1+latency)×interval 且实测保持 10… |
| 检查维度 2 | 「深化：联网事故复盘——面向BLE GATT的操作与验…」核对：写特征返回 ATT 0x0D | 写入长度与特性值长度不符 | GATT 表 + btmon ATT Write 请求 | 长度/偏移与 GATT 定义一致且返回 0x00 |
| 检查维度 3 | 「深化：联网事故复盘——面向BLE GATT的操作与验…」核对：notify 不触发 | 客户端未写 CCCD 0x2902 或未使能 | btmon Handle Value Indication/Notification | CCCD=0x0001 且每次 notify 有 ATT 包 |
| 检查维度 4 | 「深化：联网事故复盘——面向BLE GATT的操作与验…」核对：时间线/根因/改进项完整 | 是否满足「时间线/根因/改进项完整」 | 命令 `python3 tools/postmortem_check.py pm.md` 输出… | 通过 / 需复核（D16-deepen-008） |
| 检查维度 5 | 「深化：联网事故复盘——面向BLE GATT的操作与验…」核对：改进项有主有期 | 是否满足「改进项有主有期」 | 命令 `python3 tools/postmortem_check.py pm.md` 输出… | 通过 / 需复核（D16-deepen-008） |

## 预算、重试与时间口径（D16-deepen-008）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1680 token / 输出约 360 token | 按示例单价折算 USD 0.000936；种子 6960 示例：帧长 8 B、CRC16=0x7C30、RSSI -70 dBm、退避 1 s、输入约 1680 token/输出约 360 token（示例单价折算 USD 0.000936） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -70 dBm，帧长 8 B，CRC16=0x7C30 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D16-deepen-008 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D16-deepen-008）

- **误区 1：** 把「复盘变追责导致隐瞒信息」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D16-deepen-008）。纠正：只有结论没有时间线/证据（记录 D16-deepen-008）。
- **误区 2：** 未核对版本与来源就引用参数：Bluetooth SIG 规范页的适用版本/章节需与 BLE GATT/GAP 连接与通知匹配（D16-deepen-008）。纠正：改进项无负责人/期限（记录 D16-deepen-008）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖只有结论没有时间线/证据，必须保留失败输出与 diff（D16-deepen-008）。纠正：同类事故复发（记录 D16-deepen-008）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 6960 示例：帧长 8 B、CRC16=0x7C30、RSSI -70 dBm、退避 1 s、输入约 1680 token/输出约 360 token（示例单价折算 USD 0.000936） 仅作口径说明，上板需仪器与环境记录（D16-deepen-008）。纠正：连接参数与手机策略不兼容导致监督超时（记录 D16-deepen-008）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D16-deepen-008）。纠正：CCCD 没有写入或写入了错误句柄（记录 D16-deepen-008）。

## 核对清单（D16-deepen-008）

- [ ] 时间线/根因/改进项完整（D16-deepen-008）
- [ ] 改进项有主有期（D16-deepen-008）
- [ ] 复查关闭（D16-deepen-008）
- [ ] 同类事故下降（D16-deepen-008）
- [ ] 连接保持 10 min 无断开（D16-deepen-008）
- [ ] ATT 错误码在异常注入时稳定返回 0x0D（D16-deepen-008）
- [ ] 已保存 `python3 tools/postmortem_check.py pm.md` 的原始输出、退出码与版本/日期（2026-12-16）（D16-deepen-008）
- [ ] 已核对 Bluetooth SIG 规范页的适用版本/章节并标注来源（D16-deepen-008）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D16-deepen-008）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D16-deepen-008）

## 关联页面（D16-deepen-008）

- 基础页：[r05-008-incident-postmortem.md](r05-008-incident-postmortem.md)
- 同模块关联：[r05-deepen-007-knowledge-sharing-automation.md](r05-deepen-007-knowledge-sharing-automation.md)
- 跨模块阅读 D19：[r05-001-eval-set-design.md](../d19-evaluation-improvement/r05-001-eval-set-design.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D18）：[r05-001-checklist-wifi-provision.md](../d18-checklists-templates/r05-001-checklist-wifi-provision.md)
- 跨模块入口（D01）：[r05-001-tool-01-egress-offline.md](../d01-overview-tools/r05-001-tool-01-egress-offline.md)

## 引用来源与核验（D16-deepen-008）

以下来源用于「深化：联网事故复盘——面向BLE GATT的操作与验收——团队交…」 口径核对（记录 D16-deepen-008），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-deepen-008）
- ESP-IDF NimBLE GATT 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-deepen-008）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-deepen-008）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-deepen-008）
- ESP-IDF ESP32-C6 蓝牙文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-deepen-008）

---

**上一篇**：[联网任务 HardFault/竞态/栈溢出场景下的网络排错知识共享——自动化脚本与批处理](./r05-deepen-007-knowledge-sharing-automation.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[专题：工具/供应商评估与采购（LoRaWAN）——网络出口、代理与离线回退](./r05-deepen-009-vendor-evaluation-egress-offline.md)
