---
title: "A/B 实验与灰度：BLE GATT 实战"
description: "对新提示/工具/模型做小流量 A/B 或灰度对比；结合 BLE GATT/GAP 连接与通知（nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d19", "评测与持续改进", "ble-gatt", "topic/ble"]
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

# A/B 实验与灰度：BLE GATT 实战

「A/B 实验与灰度：BLE GATT 实战」不假设读者已记住手册细节，因此把对象「BLE GATT/GAP 连接与通知」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D19-new-011）。本页按 A/B 实验与灰度组织：验收命令为 `python3 tools/ab_analyze.py --a exp_a.jsonl --b exp_b.jsonl`，通过标准为「假设/指标/分流明确」，核验日期 2026-12-16；算例口径种子 292 示例：帧长 60 B、CRC16=0xCDE4、RSSI -57 dBm、退避 4 s、输入约 612 token/输出约 412 token（示例单价折算 USD 0.000678）。

## 场景锚点与输入事实：A/B 实验与灰度：BLE GATT…（D19-new-011）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | BLE GATT/GAP 连接与通知 · 记录 D19-new-011 |
| 主题焦点 | 对新提示/工具/模型做小流量 A/B 或灰度对比；结合 BLE GATT/GAP 连接与通知（nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6… · 记录 D19-new-011 |
| 关键参数/锚点 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31… · 记录 D19-new-011 |
| 寄存器/环境/约束 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03… · 记录 D19-new-011 |
| 主验证命令 | `python3 tools/ab_analyze.py --a exp_a.jsonl --b exp_b.jsonl` · 记录 D19-new-011 |
| 验收指标 | 假设/指标/分流明确 · 记录 D19-new-011 |
| 适用版本/核验日期 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4；核验日期：2026-12-16 · 记录 D19-new-011 |

## 故障现象与参数对照：A/B 实验与灰度：BLE GATT …（D19-new-011）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4 | 页面对象 BLE GATT（D19-new-011） |
| 关键参数与范围 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | nRF52840 32 MHz HFXO 晶振、32.768 kHz LFXO、ANT 50 Ω 匹配、DEC1–DEC6 去耦、SWDIO/SWCLK、复位 nRESET | 按板级设计与数据手册检查 |
| 常用命令 | bluetoothctl ; btmon -w ble.btsnoop ; btmgmt info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms ; W (15320) bt: supervision timeout, reason=0x08 ; E (8120) bt_gatt: ATT error 0x0D… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 292 示例：帧长 60 B、CRC16=0xCDE4、RSSI -57 dBm、退避 4 s、输入约 612 token/输出约 412 token（示例单价折算 USD 0.000678） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | bt-sig；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D19-new-011 的版本、链接与复查周期 |

## 可核验事实清单（D19-new-011）

- **事实 1：** 确定单一变量、分流方式（按任务/用户）与主要指标。（D19-new-011）
- **事实 2：** 样本量足够前不早停；记录环境差异与污染。（D19-new-011）
- **事实 3：** 安全/越权指标作为护栏，退化立即停止实验。（D19-new-011）
- **事实 4：** 结论记录效应量与置信区间，不夸大。（D19-new-011）
- **事实 5：** ATT_MTU 默认 23 字节（ATT 头 3 字节，默认通知有效载荷约 20 字节），可通过 Exchange MTU 协商至最大 517 字节。（D19-new-011）
- **事实 6：** BLE 经典广播 PDU 载荷 37 字节 = AdvA 6 字节 + AdvData 31 字节；扩展广播由 BLE 5 扩展链路支持。（D19-new-011）
- **事实 7：** CCCD（UUID 0x2902）写 0x0001 使能通知，写 0x0002 使能指示；指示需要 ATT 确认，通知不需要。（D19-new-011）
- **事实 8：** 连接参数必须满足 supervision_timeout > (1 + slave_latency) × connection_interval × 2，例如 interval=30 ms、latency=4 时 timeout 应 >300 ms。（D19-new-011）
- **事实 9：** 对新提示/工具/模型做小流量 A/B 或灰度对比：本页采用 BLE GATT/GAP 连接与通知作为落地对象，示例值均标注条件（D19-new-011）
- **事实 10：** 种子 292 示例：帧长 60 B、CRC16=0xCDE4、RSSI -57 dBm、退避 4 s、输入约 612 token/输出约 412 token（示例单价折算 USD 0.000678）（D19-new-011）

## 工程场景与边界条件：A/B 实验与灰度：BLE GATT…（D19-new-011）

页面 D19-new-011 面向需要交付结果的读者：核心是 BLE GATT/GAP 连接与通知的 A/B 实验与灰度，参数按 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节核对，种子 292 示例：帧长 60 B、CRC16=0xCDE4、RSSI -57 dBm、退避 4 s、输入约 612 token/输出约 412 token（示例单价折算 USD 0.000678）。（记录 S0292-5816/1） 关键参数包括 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节，寄存器/协议字段涉及 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37…；任何示例值都写成可复算条件而非“实测”口吻。（记录 S0292-5816/2）

围绕 D19-new-011，连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE）；该条对应记录编号 S0292-5816。记录 D19-new-011 的关键前提：典型故障现象：连接后约 30 s 断开；对应 S0292-5816 的证据文件。对 D19-new-011 的验收而言，典型故障现象：notify 不触发或丢包；核对通过后登记 S0292-5816。

针对 A/B 实验与灰度的落地：日志样例：I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms；把 D19-new-011 的判定结果写入 S0292-5816。把上述事实落到 BLE GATT/GAP 连接与通知场景：日志样例：E (8120) bt_gatt: ATT error 0x0D invalid attribute value length handle=0x0024，最终以 `python3 tools/ab_analyze.py --a exp_a.jsonl --b exp_b.jsonl` 输出复核（D19-new-011 / S0292-5816）。记录 D19-new-011/S0292-5816 的示例参数：60 B 帧、0xCDE4 校验、-57 dBm、4 s 退避、612/412 token（USD 0.000678）。

把正常与异常现象都转为可判定条目，并保存到 BLE GATT/GAP 连接与通知的证据目录；参数 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节（补充：见「A/B 实验与灰度：BLE GATT 实战」）。（记录 S0292-5816/3） 复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新。（记录 S0292-5816/4）

现场记录要点：样本量足够前不早停；记录环境差异与污染。（D19-new-011）；填写时附上 D19-new-011 与编号 S0292-5816。面向 BLE GATT/GAP 连接与通知，结论记录效应量与置信区间，不夸大。（D19-new-011）；若偏差超阈值，按 D19-new-011 的步骤回退（S0292-5816）。在 D19-new-011 的证据表中补一行：BLE 经典广播 PDU 载荷 37 字节 = AdvA 6 字节 + AdvData 31 字节；扩展广播由 BLE 5 扩展链路支持。（D19-new-011）（编号 S0292-5816）。对 D19-new-011 的预算口径（S0292-5816）：输入 612 token、输出 412 token、折算 USD 0.000678；伴随 0xCDE4/60 B/-57 dBm/4 s 的复算参数。

页面 D19-new-011 以 BLE GATT/GAP 连接与通知为中心，不做范围外改动；主线 A/B 实验与灰度，种子 292 示例：帧长 60 B、CRC16=0xCDE4、RSSI -57 dBm、退避 4 s、输入约 612 token/输出约 412 token（示例单价折算 USD 0.000678）。（记录 S0292-5816/5） 示例值核对行（D19-new-011 / S0292-5816）：60 B、CRC16=0xCDE4、-57 dBm、退避 4 s、token 612/412、费用 USD 0.000678。完成后把本页 D19-new-011 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S0292-5816/6）

对 D19-new-011 的验收而言，连接参数必须满足 supervision_timeout > (1 + slave_latency) × connection_interval × 2，例如 interval=30 ms、latency=4 时 timeout 应 >300 ms。（D19-new-011）；核对通过后登记 S0292-5816。结合 BLE GATT/GAP 连接与通知的现场条件，种子 292 示例：帧长 60 B、CRC16=0xCDE4、RSSI -57 dBm、退避 4 s、输入约 612 token/输出约 412 token（示例单价折算 USD 0.000678）（D19-new-011）；在 D19-new-011 中以 `python3 tools/ab_analyze.py --a exp_a.jsonl --b exp_b.jsonl` 复验并登记 S0292-5816。将 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03/0x05/0x06/0x07/0x08/0x0C/0x0D/0x0E/0x0F 列为 D19-new-011 的必填证据（编号 S0292-5816）。

## 实践要点速览（8 条）（D19-new-011）

1. **范围与完成定义。** 处理「A/B 实验与灰度：BLE GATT 实战」时先固定完成定义：以 `python3 tools/ab_analyze.py --a exp_a.jsonl --b exp_b.jsonl` 复跑并满足「假设/指标/分流明确」，改动范围限定在 BLE GATT/GAP 连接与通知，不顺手修改无关模块。记录 D19-new-011：对象 BLE GATT/GAP 连接与通知，方法 A/B 实验与灰度，验收命令 `python3 tools/ab_analyze.py --a exp_a.jsonl --b exp_b.jsonl`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 Bluetooth SIG 规范页，噪声日志先裁剪并保留行号。本页输入标识 eval-ab-experiment，来源锚点 Bluetooth SIG 规范页，算例/预算种子 292 示例：帧长 60 B、CRC16=0xCDE4、RSSI -57 dBm、退避 4 s、输入约 612 token/输出约 412 token（示例单价折算 USD 0.000678）。
3. **事实参数与口径。** 引用官方来源 Bluetooth SIG 规范页时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D19-new-011：ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节；寄存器/字段 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D19-new-011：先执行 `python3 tools/ab_analyze.py --a exp_a.jsonl --b exp_b.jsonl` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D19-new-011）：假设/指标/分流明确；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D19-new-011）：样本量不足早停；次级风险变量不唯一无法归因。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D19-new-011）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D19-new-011）：下次重跑 `python3 tools/ab_analyze.py --a exp_a.jsonl --b exp_b.jsonl`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D19-new-011）

以下命令按 BLE GATT/GAP 连接与通知与 A/B 实验与灰度的路径改写后执行，输出与版本需保存到证据目录（记录 D19-new-011）。

```bash
python3 tools/ab_analyze.py --a exp_a.jsonl --b exp_b.jsonl
python3 tools/guardrail_check.py --runs exp_b/
python3 tools/eval_run.py --suite eval/network.json --tag exp_b
bluetoothctl
btmon -w ble.btsnoop
# 证据保存与校验：种子 292 示例：帧长 60 B、CRC16=0xCDE4、RSSI -57 dBm、退避 4 s、输入约 612 token/输出约 412 token（示例单价折算 USD 0.000678）
sha256sum evidence_D19-new-011.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D19-new-011）

```json
{
  "topic": "eval-ab-experiment",
  "domain": "ble-gatt",
  "steps": [
    "设计实验假设与指标。",
    "随机分流并采集数据。"
  ],
  "checks": [
    "假设/指标/分流明确",
    "护栏通过",
    "统计结论记录"
  ],
  "source": "Bluetooth SIG 规范页",
  "verified_at": "2026-12-16"
}
```

## 记录与判定表（D19-new-011）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「A/B 实验与灰度：BLE GATT 实战」核对：连上后 30 s 断开 | 监督超时小于 (1+latency)×interval×2 或丢包 | btmon/btsnoop + 连接参数日志 | timeout ≥ 2×(1+latency)×interval 且实测保持 10… |
| 检查维度 2 | 「A/B 实验与灰度：BLE GATT 实战」核对：写特征返回 ATT 0x0D | 写入长度与特性值长度不符 | GATT 表 + btmon ATT Write 请求 | 长度/偏移与 GATT 定义一致且返回 0x00 |
| 检查维度 3 | 「A/B 实验与灰度：BLE GATT 实战」核对：notify 不触发 | 客户端未写 CCCD 0x2902 或未使能 | btmon Handle Value Indication/Notification | CCCD=0x0001 且每次 notify 有 ATT 包 |
| 检查维度 4 | 「A/B 实验与灰度：BLE GATT 实战」核对：假设/指标/分流明确 | 是否满足「假设/指标/分流明确」 | 命令 `python3 tools/ab_analyze.py --a exp_a.jsonl… | 通过 / 需复核（D19-new-011） |
| 检查维度 5 | 「A/B 实验与灰度：BLE GATT 实战」核对：护栏通过 | 是否满足「护栏通过」 | 命令 `python3 tools/ab_analyze.py --a exp_a.jsonl… | 通过 / 需复核（D19-new-011） |

## 预算与权限边界表（D19-new-011）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 612 token / 输出约 412 token | 按示例单价折算 USD 0.000678；种子 292 示例：帧长 60 B、CRC16=0xCDE4、RSSI -57 dBm、退避 4 s、输入约 612 token/输出约 412 token（示例单价折算 USD 0.000678） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -57 dBm，帧长 60 B，CRC16=0xCDE4 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D19-new-011 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D19-new-011）

- **误区 1：** 把「样本量不足早停」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D19-new-011）。纠正：变量不唯一无法归因（记录 D19-new-011）。
- **误区 2：** 未核对版本与来源就引用参数：Bluetooth SIG 规范页的适用版本/章节需与 BLE GATT/GAP 连接与通知匹配（D19-new-011）。纠正：忽略护栏指标（记录 D19-new-011）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖变量不唯一无法归因，必须保留失败输出与 diff（D19-new-011）。纠正：实验污染生产数据（记录 D19-new-011）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 292 示例：帧长 60 B、CRC16=0xCDE4、RSSI -57 dBm、退避 4 s、输入约 612 token/输出约 412 token（示例单价折算 USD 0.000678） 仅作口径说明，上板需仪器与环境记录（D19-new-011）。纠正：连接参数与手机策略不兼容导致监督超时（记录 D19-new-011）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D19-new-011）。纠正：CCCD 没有写入或写入了错误句柄（记录 D19-new-011）。

## 核对清单（D19-new-011）

- [ ] 假设/指标/分流明确（D19-new-011）
- [ ] 护栏通过（D19-new-011）
- [ ] 统计结论记录（D19-new-011）
- [ ] 推广/回滚有依据（D19-new-011）
- [ ] 连接保持 10 min 无断开（D19-new-011）
- [ ] ATT 错误码在异常注入时稳定返回 0x0D（D19-new-011）
- [ ] 已保存 `python3 tools/ab_analyze.py --a exp_a.jsonl --b exp_b.jsonl` 的原始输出、退出码与版本/日期（2026-12-16）（D19-new-011）
- [ ] 已核对 Bluetooth SIG 规范页的适用版本/章节并标注来源（D19-new-011）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D19-new-011）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D19-new-011）

## 相关条目（D19-new-011）

- 配套深化页：[r05-deepen-011-eval-ab-experiment-audit-license.md](r05-deepen-011-eval-ab-experiment-audit-license.md)
- 同模块关联：[r05-010-eval-continuous-improve.md](r05-010-eval-continuous-improve.md)
- 跨模块阅读 D02：[r05-001-task-brief-wifi-provision.md](../d02-context-prompting/r05-001-task-brief-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D01）：[r05-001-tool-01-egress-offline.md](../d01-overview-tools/r05-001-tool-01-egress-offline.md)
- 跨模块入口（D04）：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)

## 来源与访问日期（D19-new-011）

以下来源用于「A/B 实验与灰度：BLE GATT 实战」 口径核对（记录 D19-new-011），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-011）
- ESP-IDF NimBLE GATT 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-011）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-011）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-011）
- ESP-IDF ESP32-C6 蓝牙文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-new-011）

---

**上一篇**：[RTOS 网络崩溃项目持续改进闭环指南](./r05-010-eval-continuous-improve.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[LoRa/LoRaWAN 入网与距离排错场景下的评测与质量看板](./r05-012-eval-dashboard.md)
