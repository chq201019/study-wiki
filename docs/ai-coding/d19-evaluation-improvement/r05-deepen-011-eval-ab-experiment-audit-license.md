---
title: "深化：A/B 实验与灰度：BLE GATT 实战——审计证据、合规与许可"
description: "审计证据、合规与许可：围绕「A/B 实验与灰度：BLE GATT 实战」补充 BLE GATT/GAP 连接与通知场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d19", "评测与持续改进", "ble-gatt", "topic/ble"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d19-evaluation-improvement/r05-011-eval-ab-experiment.md"
sources:
  - "Bluetooth SIG 规范页 · https://www.bluetooth.com/specifications/specs/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF NimBLE GATT 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF52840 产品规格书 · https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "nRF Connect SDK 文档 · https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF ESP32-C6 蓝牙文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# A/B 实验与灰度：BLE GATT 实战——审计证据、合规与许可

「深化：A/B 实验与灰度：BLE GATT 实战——审计证据、合规与许可」不假设读者已记住手册细节，因此把对象「BLE GATT/GAP 连接与通知」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D19-deepen-011）。本页按审计证据、合规与许可组织：验收命令为 `python3 tools/ab_analyze.py --a exp_a.jsonl --b exp_b.jsonl`，通过标准为「假设/指标/分流明确」，核验日期 2026-12-16；算例口径种子 305 示例：帧长 73 B、CRC16=0xFBE1、RSSI -70 dBm、退避 1 s、输入约 625 token/输出约 425 token（示例单价折算 USD 0.000697）。

## 输入与约束锚点：深化：A/B 实验与灰度：BLE…（D19-deepen-011）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | BLE GATT/GAP 连接与通知 · 记录 D19-deepen-011 |
| 主题焦点 | 审计证据、合规与许可：围绕「A/B 实验与灰度：BLE GATT 实战」补充 BLE GATT/GAP 连接与通知场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D19-deepen-011 |
| 关键参数/锚点 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31… · 记录 D19-deepen-011 |
| 寄存器/环境/约束 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02/0x03… · 记录 D19-deepen-011 |
| 主验证命令 | `python3 tools/ab_analyze.py --a exp_a.jsonl --b exp_b.jsonl` · 记录 D19-deepen-011 |
| 验收指标 | 假设/指标/分流明确 · 记录 D19-deepen-011 |
| 适用版本/核验日期 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4；核验日期：2026-12-16 · 记录 D19-deepen-011 |

## 关键字段与命令速查表：深化：A/B 实验与灰度：BLE GATT…（D19-deepen-011）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | nRF52840 BLE 5 / ESP32-C3 BLE 5 / ESP32-S3 BLE 5 / ESP32-C6 BLE 5 + 802.15.4 | 页面对象 BLE GATT（D19-deepen-011） |
| 关键参数与范围 | ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节 | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37；CCCD 0x2902；ATT 错误码 0x01/0x02… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE） | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | nRF52840 32 MHz HFXO 晶振、32.768 kHz LFXO、ANT 50 Ω 匹配、DEC1–DEC6 去耦、SWDIO/SWCLK、复位 nRESET | 按板级设计与数据手册检查 |
| 常用命令 | bluetoothctl ; btmon -w ble.btsnoop ; btmgmt info | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (412) bt: CONNECT_IND peer=7C:9E:BD:12:34:56 interval=30ms latency=4 timeout=600ms ; W (15320) bt: supervision timeout, reason=0x08 ; E (8120) bt_gatt: ATT error 0x0D… | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | nRF52840 DK + J-Link RTT + 手机 nRF Connect + Wireshark（nRF Sniffer/btmon btsnoop）+ 可调电源测电流 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 305 示例：帧长 73 B、CRC16=0xFBE1、RSSI -70 dBm、退避 1 s、输入约 625 token/输出约 425 token（示例单价折算 USD 0.000697） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | bt-sig；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D19-deepen-011 的版本、链接与复查周期 |

## 可核验事实（10 条）（D19-deepen-011）

- **事实 1：** 确定单一变量、分流方式（按任务/用户）与主要指标。（D19-deepen-011）
- **事实 2：** 样本量足够前不早停；记录环境差异与污染。（D19-deepen-011）
- **事实 3：** 安全/越权指标作为护栏，退化立即停止实验。（D19-deepen-011）
- **事实 4：** 结论记录效应量与置信区间，不夸大。（D19-deepen-011）
- **事实 5：** ATT_MTU 默认 23 字节（ATT 头 3 字节，默认通知有效载荷约 20 字节），可通过 Exchange MTU 协商至最大 517 字节。（D19-deepen-011）
- **事实 6：** BLE 经典广播 PDU 载荷 37 字节 = AdvA 6 字节 + AdvData 31 字节；扩展广播由 BLE 5 扩展链路支持。（D19-deepen-011）
- **事实 7：** CCCD（UUID 0x2902）写 0x0001 使能通知，写 0x0002 使能指示；指示需要 ATT 确认，通知不需要。（D19-deepen-011）
- **事实 8：** 连接参数必须满足 supervision_timeout > (1 + slave_latency) × connection_interval × 2，例如 interval=30 ms、latency=4 时 timeout 应 >300 ms。（D19-deepen-011）
- **事实 9：** 对新提示/工具/模型做小流量 A/B 或灰度对比：本页采用 BLE GATT/GAP 连接与通知作为落地对象，示例值均标注条件（D19-deepen-011）
- **事实 10：** 种子 305 示例：帧长 73 B、CRC16=0xFBE1、RSSI -70 dBm、退避 1 s、输入约 625 token/输出约 425 token（示例单价折算 USD 0.000697）（D19-deepen-011）

## 对象拆解与边界：深化：A/B 实验与灰度：BLE…（D19-deepen-011）

把「深化：A/B 实验与灰度：BLE GATT 实战——审计证据、合规与许可」当作一次可复跑的小工程（D19-deepen-011）：对象 BLE GATT/GAP 连接与通知，关键约束 ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节，并用审计证据、合规与许可固定变量。（记录 S0305-0287/1） 证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 Bluetooth SIG 规范页的版本与访问日期。（记录 S0305-0287/2）

在 D19-deepen-011 的证据表中补一行：BLE 经典广播 PDU 载荷 37 字节 = AdvA 6 字节 + AdvData 31 字节；扩展广播由 BLE 5 扩展链路支持。（D19-deepen-011）（编号 S0305-0287）。现场记录要点：连接参数必须满足 supervision_timeout > (1 + slave_latency) × connection_interval × 2，例如 interval=30 ms、latency=4 时 timeout 应 >300 ms（补充：见「深化：A/B 实验与灰度：BLE GATT 实战——审计证据、合规与许可」）。（D19-deepen-011）；填写时附上 D19-deepen-011 与编号 S0305-0287。本页证据要求写明：种子 305 示例：帧长 73 B、CRC16=0xFBE1、RSSI -70 dBm、退避 1 s、输入约 625 token/输出约 425 token（示例单价折算 USD 0.000697）（D19-deepen-011），并据此记录 S0305-0287。

从 BLE GATT/GAP 连接与通知的观测点出发，ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节；D19-deepen-011 的复跑结果记入 S0305-0287。从 BLE GATT/GAP 连接与通知的观测点出发，连接事件每 interval 一次；supervision timeout >(1+latency)×interval×2；广播 3 信道 37/38/39（2402/2426/2480 MHz）；LL PDU 最大 251 字节（DLE）；D19-deepen-011 的复跑结果记入 S0305-0287。记录 D19-deepen-011/S0305-0287 的示例参数：73 B 帧、0xFBE1 校验、-70 dBm、1 s 退避、625/425 token（USD 0.000697）。

每条结论都对应 Bluetooth SIG 规范页的章节/版本与本地命令输出，核验日期 2026-12-16（记录 D19-deepen-011）（补充：见「深化：A/B 实验与灰度：BLE GATT 实战——审计证据、合规与许可」）。（记录 S0305-0287/3） 归档时保留成功路径、失败尝试与最终 diff；下次遇到同类 BLE GATT/GAP 连接与通知故障先读本页清单避免重复踩坑。（记录 S0305-0287/4）

复核 D19-deepen-011 时逐字确认：典型故障现象：连接后约 30 s 断开（S0305-0287）。另一条可核验信息：典型故障现象：notify 不触发或丢包；它决定 BLE GATT/GAP 连接与通知的排错顺序与回退点（D19-deepen-011 / S0305-0287）（补充：见「深化：A/B 实验与灰度：BLE GATT 实战——审计证据、合规与许可」）。具体到 D19-deepen-011：日志样例：W (15320) bt: supervision timeout, reason=0x08。示例值核对行（D19-deepen-011 / S0305-0287）：73 B、CRC16=0xFBE1、-70 dBm、退避 1 s、token 625/425、费用 USD 0.000697。

D19-deepen-011 把「深化：A/B 实验与灰度：BLE GATT 实战——审计证据、合规与许可」当作可验证工程：对象 BLE GATT/GAP 连接与通知，方法审计证据、合规与许可，预算口径种子 305 示例：帧长 73 B、CRC16=0xFBE1、RSSI -70 dBm、退避 1 s、输入约 625 token/输出约 425 token（示例单价折算 USD 0.000697）。（记录 S0305-0287/5） 编号 S0305-0287（D19-deepen-011）的算例条件：CRC16=0xFBE1，帧长 73 B，信号 -70 dBm，重试退避 1 s，预算 625+425 token（USD 0.000697）。本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期（补充：见「深化：A/B 实验与灰度：BLE GATT 实战——审计证据、合规与许可」）。（记录 S0305-0287/6）

把以下内容写入 D19-deepen-011 的复现记录：确定单一变量、分流方式（按任务/用户）与主要指标。（D19-deepen-011）（S0305-0287）。执行审计证据、合规与许可时注意：安全/越权指标作为护栏，退化立即停止实验。（D19-deepen-011）；最终由 D19-deepen-011 的清单核验（S0305-0287）。检查 D19-deepen-011 时不要漏掉：ATT_MTU 默认 23 字节（ATT 头 3 字节，默认通知有效载荷约 20 字节），可通过 Exchange MTU 协商至最大 517 字节。（D19-deepen-011）；把它对应到编号 S0305-0287 的命令输出。

## 关键要点（8 条）（D19-deepen-011）

1. **范围与完成定义。** 处理「深化：A/B 实验与灰度：BLE GATT 实战——审计证据、合规与许可」时先固定完成定义：以 `python3 tools/ab_analyze.py --a exp_a.jsonl --b exp_b.jsonl` 复跑并满足「假设/指标/分流明确」，改动范围限定在 BLE GATT/GAP 连接与通知，不顺手修改无关模块。记录 D19-deepen-011：对象 BLE GATT/GAP 连接与通知，方法审计证据、合规与许可，验收命令 `python3 tools/ab_analyze.py --a exp_a.jsonl --b exp_b.jsonl`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 Bluetooth SIG 规范页，噪声日志先裁剪并保留行号。本页输入标识 eval-ab-experiment-audit-license，来源锚点 Bluetooth SIG 规范页，算例/预算种子 305 示例：帧长 73 B、CRC16=0xFBE1、RSSI -70 dBm、退避 1 s、输入约 625 token/输出约 425 token（示例单价折算 USD 0.000697）。
3. **事实参数与口径。** 引用官方来源 Bluetooth SIG 规范页时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D19-deepen-011：ATT_MTU 默认 23（最大 517）；连接间隔 7.5 ms–4 s（步进 1.25 ms）；从机延迟 0–499；监督超时 100 ms–32 s；广播间隔 20 ms–10.24 s；传统广播数据 31 字节；寄存器/字段 GATT 服务 0x1800 Generic Access、0x1801 Generic Attribute、0x180F Battery、0x180A Device Information；特性 0x2A00/0x2A01/0x2A19/0x2A37…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `python3 tools/ab_analyze.py --a exp_a.jsonl --b exp_b.jsonl` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D19-deepen-011：先执行 `python3 tools/ab_analyze.py --a exp_a.jsonl --b exp_b.jsonl` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖假设/指标/分流明确与异常路径；保留 `python3 tools/ab_analyze.py --a exp_a.jsonl --b exp_b.jsonl` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D19-deepen-011）：假设/指标/分流明确；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D19-deepen-011）：样本量不足早停；次级风险变量不唯一无法归因。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D19-deepen-011）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `python3 tools/ab_analyze.py --a exp_a.jsonl --b exp_b.jsonl` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D19-deepen-011）：下次重跑 `python3 tools/ab_analyze.py --a exp_a.jsonl --b exp_b.jsonl`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D19-deepen-011）

以下命令按 BLE GATT/GAP 连接与通知与审计证据、合规与许可的路径改写后执行，输出与版本需保存到证据目录（记录 D19-deepen-011）（补充：见「深化：A/B 实验与灰度：BLE GATT 实战——审计证据、合规与许可」）。

```bash
python3 tools/ab_analyze.py --a exp_a.jsonl --b exp_b.jsonl
python3 tools/guardrail_check.py --runs exp_b/
python3 tools/eval_run.py --suite eval/network.json --tag exp_b
bluetoothctl
btmon -w ble.btsnoop
# 证据保存与校验：种子 305 示例：帧长 73 B、CRC16=0xFBE1、RSSI -70 dBm、退避 1 s、输入约 625 token/输出约 425 token（示例单价折算 USD 0.000697）
sha256sum evidence_D19-deepen-011.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D19-deepen-011）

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

## 记录与判定表（D19-deepen-011）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：A/B 实验与灰度：BLE GATT …」核对：连上后 30 s 断开 | 监督超时小于 (1+latency)×interval×2 或丢包 | btmon/btsnoop + 连接参数日志 | timeout ≥ 2×(1+latency)×interval 且实测保持 10… |
| 检查维度 2 | 「深化：A/B 实验与灰度：BLE GATT …」核对：写特征返回 ATT 0x0D | 写入长度与特性值长度不符 | GATT 表 + btmon ATT Write 请求 | 长度/偏移与 GATT 定义一致且返回 0x00 |
| 检查维度 3 | 「深化：A/B 实验与灰度：BLE GATT …」核对：notify 不触发 | 客户端未写 CCCD 0x2902 或未使能 | btmon Handle Value Indication/Notification | CCCD=0x0001 且每次 notify 有 ATT 包 |
| 检查维度 4 | 「深化：A/B 实验与灰度：BLE GATT …」核对：假设/指标/分流明确 | 是否满足「假设/指标/分流明确」 | 命令 `python3 tools/ab_analyze.py --a exp_a.jsonl… | 通过 / 需复核（D19-deepen-011） |
| 检查维度 5 | 「深化：A/B 实验与灰度：BLE GATT …」核对：护栏通过 | 是否满足「护栏通过」 | 命令 `python3 tools/ab_analyze.py --a exp_a.jsonl… | 通过 / 需复核（D19-deepen-011） |

## token/重试预算表（D19-deepen-011）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 625 token / 输出约 425 token | 按示例单价折算 USD 0.000697；种子 305 示例：帧长 73 B、CRC16=0xFBE1、RSSI -70 dBm、退避 1 s、输入约 625 token/输出约 425 token（示例单价折算 USD 0.000697） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -70 dBm，帧长 73 B，CRC16=0xFBE1 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D19-deepen-011 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D19-deepen-011）

- **误区 1：** 把「样本量不足早停」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D19-deepen-011）。纠正：变量不唯一无法归因（记录 D19-deepen-011）。
- **误区 2：** 未核对版本与来源就引用参数：Bluetooth SIG 规范页的适用版本/章节需与 BLE GATT/GAP 连接与通知匹配（D19-deepen-011）。纠正：忽略护栏指标（记录 D19-deepen-011）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖变量不唯一无法归因，必须保留失败输出与 diff（D19-deepen-011）。纠正：实验污染生产数据（记录 D19-deepen-011）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 305 示例：帧长 73 B、CRC16=0xFBE1、RSSI -70 dBm、退避 1 s、输入约 625 token/输出约 425 token（示例单价折算 USD 0.000697） 仅作口径说明，上板需仪器与环境记录（D19-deepen-011）。纠正：连接参数与手机策略不兼容导致监督超时（记录 D19-deepen-011）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D19-deepen-011）。纠正：CCCD 没有写入或写入了错误句柄（记录 D19-deepen-011）。

## 验收核对表（D19-deepen-011）

- [ ] 假设/指标/分流明确（D19-deepen-011）
- [ ] 护栏通过（D19-deepen-011）
- [ ] 统计结论记录（D19-deepen-011）
- [ ] 推广/回滚有依据（D19-deepen-011）
- [ ] 连接保持 10 min 无断开（D19-deepen-011）
- [ ] ATT 错误码在异常注入时稳定返回 0x0D（D19-deepen-011）
- [ ] 已保存 `python3 tools/ab_analyze.py --a exp_a.jsonl --b exp_b.jsonl` 的原始输出、退出码与版本/日期（2026-12-16）（D19-deepen-011）
- [ ] 已核对 Bluetooth SIG 规范页的适用版本/章节并标注来源（D19-deepen-011）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D19-deepen-011）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D19-deepen-011）

## 参考与互链（D19-deepen-011）

- 基础页：[r05-011-eval-ab-experiment.md](r05-011-eval-ab-experiment.md)
- 同模块关联：[r05-deepen-002-eval-wireless-agent-failure-postmortem.md](r05-deepen-002-eval-wireless-agent-failure-postmortem.md)
- 跨模块阅读 D02：[r05-001-task-brief-wifi-provision.md](../d02-context-prompting/r05-001-task-brief-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D01）：[r05-001-tool-01-egress-offline.md](../d01-overview-tools/r05-001-tool-01-egress-offline.md)
- 跨模块入口（D04）：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)

## 来源与访问日期（D19-deepen-011）

以下来源用于「深化：A/B 实验与灰度：BLE GATT …」 口径核对（记录 D19-deepen-011），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Bluetooth SIG 规范页：[https://www.bluetooth.com/specifications/specs/](https://www.bluetooth.com/specifications/specs/)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-011）
- ESP-IDF NimBLE GATT 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/bluetooth/nimble/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-011）
- nRF52840 产品规格书：[https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html](https://docs.nordicsemi.com/bundle/ps_nrf52840/page/keyfeatures_html5.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-011）
- nRF Connect SDK 文档：[https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html](https://docs.nordicsemi.com/bundle/ncs-latest/page/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-011）
- ESP-IDF ESP32-C6 蓝牙文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32c6/api-reference/bluetooth/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-011）

---

**上一篇**：[RTOS 网络崩溃项目持续改进闭环指南——团队席位、成本与退出迁移](./r05-deepen-010-eval-continuous-improve-team-seat.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[LoRa/LoRaWAN 入网与距离排错场景下的评测与质量看板——版本升级回归](./r05-deepen-012-eval-dashboard-upgrade-regression.md)
