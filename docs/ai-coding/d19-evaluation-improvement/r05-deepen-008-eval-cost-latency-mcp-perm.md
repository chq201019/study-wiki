---
title: "深化：成本/延迟评测——面向LoRaWAN的操作与验收——MCP 工具权限与数据外发"
description: "MCP 工具权限与数据外发：围绕「成本/延迟评测——面向LoRaWAN的操作与验收」补充 LoRa/LoRaWAN 入网与距离排错场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d19", "评测与持续改进", "lorawan", "topic/lorawan"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d19-evaluation-improvement/r05-008-eval-cost-latency.md"
sources:
  - "Semtech SX1276 产品页 · https://www.semtech.com/products/wireless-rf/lora-connect/sx1276 · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "LoRaWAN 规范 1.0.3 · https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF SPI Master 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "tcpdump 手册页 · https://www.tcpdump.org/manpages/tcpdump.1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 成本/延迟评测——面向LoRaWAN的操作与验收——MCP 工具权限与数据外发

「深化：成本/延迟评测——面向LoRaWAN的操作与验收——MCP 工具权限与数据外发」不假设读者已记住手册细节，因此把对象「LoRa/LoRaWAN 入网与距离排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D19-deepen-008）。本页按 MCP 工具权限与数据外发组织：验收命令为 `python3 tools/bench_cost_latency.py --configs configs/*.json -…`，通过标准为「成功任务成本/延迟可算」，核验日期 2026-12-16；算例口径种子 14 示例：帧长 22 B、CRC16=0xA7AE、RSSI -54 dBm、退避 16 s、输入约 334 token/输出约 134 token（示例单价折算 USD 0.000261）。

## 事实与参数锚点：深化：成本/延迟评测——面向LoRaWA…（D19-deepen-008）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | LoRa/LoRaWAN 入网与距离排错 · 记录 D19-deepen-008 |
| 主题焦点 | MCP 工具权限与数据外发：围绕「成本/延迟评测——面向LoRaWAN的操作与验收」补充 LoRa/LoRaWAN 入网与距离排错场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D19-deepen-008 |
| 关键参数/锚点 | EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8… · 记录 D19-deepen-008 |
| 寄存器/环境/约束 | SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）… · 记录 D19-deepen-008 |
| 主验证命令 | `python3 tools/bench_cost_latency.py --configs configs/*.json -…` · 记录 D19-deepen-008 |
| 验收指标 | 成功任务成本/延迟可算 · 记录 D19-deepen-008 |
| 适用版本/核验日期 | STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关；核验日期：2026-12-16 · 记录 D19-deepen-008 |

## 寄存器与命令速查：深化：成本/延迟评测——面向LoRaWAN的…（D19-deepen-008）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关 | 页面对象 LoRaWAN（D19-deepen-008） |
| 关键参数与范围 | EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8 symbol；发射功率典型 14 dBm（按地区规范） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 符号时间 Tsym=2^SF/BW：SF7/BW125=1.024 ms、SF12/BW125=32.768 ms；LoRaWAN RX1=1 s、RX2=2 s；JoinAccept 延迟 5 s/6 s | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | SPI SCK/MISO/MOSI/NSS、DIO0/DIO1 中断、RESET、3.3 V 去耦、ANT 50 Ω π 型匹配、TCXO 供电可选 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700' ; mosquitto_sub -h localhost -t 'application/+/device/+/event/up' -v ; journalctl -u… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) lorawan: JoinRequest DevEUI=... DevNonce=0x1A2B ; W (6500) lorawan: JoinAccept not received, retry 1 ; E (9000) sx1276: SPI read RegOpMode=0x00 (expected 0x80) | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | SX1276 模块 + STM32/ESP32 开发板 + 频谱仪/功率计 + LoRaWAN 网关（EU868/US915）+ ChirpStack | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 14 示例：帧长 22 B、CRC16=0xA7AE、RSSI -54 dBm、退避 16 s、输入约 334 token/输出约 134 token（示例单价折算 USD 0.000261） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | sx1276；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D19-deepen-008 的版本、链接与复查周期 |

## 本页事实清单（D19-deepen-008）

- **事实 1：** 记录每次调用输入/输出/缓存 token、费用、首 token 延迟与总耗时。（D19-deepen-008）
- **事实 2：** 按成功任务计算成本与延迟，纳入重试与人工接管。（D19-deepen-008）
- **事实 3：** 对比不同上下文裁剪/模型档位/并发的 Pareto 前沿。（D19-deepen-008）
- **事实 4：** 结果标注计价日期与硬件环境。（D19-deepen-008）
- **事实 5：** LoRa 符号时间 Tsym = 2^SF / BW：SF7 BW125 为 1.024 ms，SF12 BW125 为 32.768 ms。（D19-deepen-008）
- **事实 6：** SX1276 频率寄存器 RegFrf（0x06–0x08）满足 freq = Frf × 32 MHz / 2^19，例如 868.1 MHz 对应 Frf=0x6C8CCC 附近（按晶振校准）。（D19-deepen-008）
- **事实 7：** SX1276 RegOpMode（0x01）bit7=1 为 LoRa 模式，典型值 0x80；RegModemConfig1（0x1D）配置 BW 与 CR，RegModemConfig2（0x1E）配置 SF 与 CRC 使能。（D19-deepen-008）
- **事实 8：** LoRaWAN EU868 默认三个上行信道 868.1/868.3/868.5 MHz（BW125），支持 DR0(SF12)–DR5(SF7)；US915 使用 902–928 MHz，8 个下行信道 923.3–927.5 MHz。（D19-deepen-008）
- **事实 9：** 评估不同模型/配置在调试任务上的成本、延迟与质量平衡：本页采用 LoRa/LoRaWAN 入网与距离排错作为落地对象，示例值均标注条件（D19-deepen-008）
- **事实 10：** 种子 14 示例：帧长 22 B、CRC16=0xA7AE、RSSI -54 dBm、退避 16 s、输入约 334 token/输出约 134 token（示例单价折算 USD 0.000261）（D19-deepen-008）

## 问题背景与适用边界：深化：成本/延迟评测——面向LoRaWA…（D19-deepen-008）

把「深化：成本/延迟评测——面向LoRaWAN的操作与验收——MCP 工具权限与数据外发」当作一次可复跑的小工程（D19-deepen-008）：对象 LoRa/LoRaWAN 入网与距离排错，关键约束 EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…，并用 MCP 工具权限与数据外发固定变量。（记录 S0014-7908/1） 把正常与异常现象都转为可判定条目，并保存到 LoRa/LoRaWAN 入网与距离排错的证据目录；参数 EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…。（记录 S0014-7908/2）

在 D19-deepen-008 的证据表中补一行：典型故障现象：OTAA join 一直失败（编号 S0014-7908）。复核清单第 D19-deepen-008 项：典型故障现象：网关收不到 uplink（编号 S0014-7908）。围绕 D19-deepen-008，日志样例：W (6500) lorawan: JoinAccept not received, retry 1；该条对应记录编号 S0014-7908。

另一条可核验信息：日志样例：E (9000) sx1276: SPI read RegOpMode=0x00 (expected 0x80)；它决定 LoRa/LoRaWAN 入网与距离排错的排错顺序与回退点（D19-deepen-008 / S0014-7908）。结合 MCP 工具权限与数据外发，延迟受网络波动未多次采样；若与预期不符，按 S0014-7908 回到原始证据定位（D19-deepen-008）。对 D19-deepen-008 的预算口径（S0014-7908）：输入 334 token、输出 134 token、折算 USD 0.000261；伴随 0xA7AE/22 B/-54 dBm/16 s 的复算参数。

关键参数包括 EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…，寄存器/协议字段涉及 SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）…；任何示例值都写成可复算条件而非“实测”口吻（补充：见「深化：成本/延迟评测——面向LoRaWAN的操作与验收——MCP 工具权限与数据外发」）。（记录 S0014-7908/3） 遗留项须写清影响范围、临时绕过方式与到期复查日；D19-deepen-008 记录不得只留结论。（记录 S0014-7908/4）

记录 D19-deepen-008 的关键前提：记录每次调用输入/输出/缓存 token、费用、首 token 延迟与总耗时。（D19-deepen-008）；对应 S0014-7908 的证据文件。把上述事实落到 LoRa/LoRaWAN 入网与距离排错场景：对比不同上下文裁剪/模型档位/并发的 Pareto 前沿。（D19-deepen-008），最终以 `python3 tools/bench_cost_latency.py --configs configs/*.json -…` 输出复核（D19-deepen-008 / S0014-7908）。复核清单第 D19-deepen-008 项：LoRa 符号时间 Tsym = 2^SF / BW：SF7 BW125 为 1.024 ms，SF12 BW125 为 32.768 ms。（D19-deepen-008）（编号 S0014-7908）。记录 D19-deepen-008/S0014-7908 的示例参数：22 B 帧、0xA7AE 校验、-54 dBm、16 s 退避、334/134 token（USD 0.000261）。

「深化：成本/延迟评测——面向LoRaWAN的操作与验收——MCP 工具权限与数据外发」（D19-deepen-008）不假设读者记住手册细节，先把 LoRa/LoRaWAN 入网与距离排错的寄存器/协议字段与 MCP 工具权限与数据外发的观测点放到同一证据目录。（记录 S0014-7908/5） 本页 D19-deepen-008 的种子算例（S0014-7908）：帧长 22 B、CRC16=0xA7AE、RSSI -54 dBm、退避 16 s、输入约 334 token/输出约 134 token（USD 0.000261）。关联阅读给出基础页/深化页与跨模块入口；需要上板/台架证据时另立任务，不与主机模型结果混写（补充：见「深化：成本/延迟评测——面向LoRaWAN的操作与验收——MCP 工具权限与数据外发」）。（记录 S0014-7908/6）

现场记录要点：SX1276 RegOpMode（0x01）bit7=1 为 LoRa 模式，典型值 0x80；RegModemConfig1（0x1D）配置 BW 与 CR，RegModemConfig2（0x1E）配置 SF 与 CRC 使能（补充：见「深化：成本/延迟评测——面向LoRaWAN的操作与验收——MCP 工具权限与数据外发」）。（D19-deepen-008）；填写时附上 D19-deepen-008 与编号 S0014-7908。在 LoRa/LoRaWAN 入网与距离排错任务里，评估不同模型/配置在调试任务上的成本、延迟与质量平衡：本页采用 LoRa/LoRaWAN 入网与距离排错作为落地对象，示例值均标注条件（D19-deepen-008），随后用 D19-deepen-008/S0014-7908 的记录对照预期。工作底稿里应保留这一条：EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8 symbol；发射功率典型 14 dBm（按地区规范）（D19-deepen-008 / S0014-7908）（补充：见「深化：成本/延迟评测——面向LoRaWAN的操作与验收——MCP 工具权限与数据外发」）。

## 关键结论与口径（8 条）（D19-deepen-008）

1. **范围与完成定义。** 处理「深化：成本/延迟评测——面向LoRaWAN的操作与验收——MCP 工具权限与数据外发」时先固定完成定义：以 `python3 tools/bench_cost_latency.py --configs configs/*.json -…` 复跑并满足「成功任务成本/延迟可算」，改动范围限定在 LoRa/LoRaWAN 入网与距离排错，不顺手修改无关模块。记录 D19-deepen-008：对象 LoRa/LoRaWAN 入网与距离排错，方法 MCP 工具权限与数据外发，验收命令 `python3 tools/bench_cost_latency.py --configs configs/*.json -…`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 eval-cost-latency-mcp-perm，来源锚点 Semtech SX1276 产品页，算例/预算种子 14 示例：帧长 22 B、CRC16=0xA7AE、RSSI -54 dBm、退避 16 s、输入约 334 token/输出约 134 token（示例单价折算 USD 0.000261）。
3. **事实参数与口径。** 引用官方来源 Semtech SX1276 产品页时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D19-deepen-008：EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…；寄存器/字段 SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D19-deepen-008：先执行 `python3 tools/bench_cost_latency.py --configs configs/*.json -…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖成功任务成本/延迟可算与异常路径；保留 `python3 tools/bench_cost_latency.py --configs configs/*.json -…` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D19-deepen-008）：成功任务成本/延迟可算；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：只比较单价不比成功任务成本；次级风险：忽略重试与人工。两者都应写成反例/失败注入并加入回归集。反例记录（D19-deepen-008）：只比较单价不比成功任务成本；次级风险忽略重试与人工。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D19-deepen-008）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D19-deepen-008）：下次重跑 `python3 tools/bench_cost_latency.py --configs configs/*.json -…`，更新来源日期与遗留项清单。

## 复现脚本与模块模板（D19-deepen-008）

以下命令按 LoRa/LoRaWAN 入网与距离排错与 MCP 工具权限与数据外发的路径改写后执行，输出与版本需保存到证据目录（记录 D19-deepen-008）（补充：见「深化：成本/延迟评测——面向LoRaWAN的操作与验收——MCP 工具权限与数据外发」）。

```bash
python3 tools/bench_cost_latency.py --configs configs/*.json --suite eval/network.json
python3 tools/cost_formula.py --ledger ledger.jsonl
curl -w 'ttft=%{time_starttransfer} total=%{time_total}' -o /dev/null -s ...
tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'
mosquitto_sub -h localhost -t 'application/+/device/+/event/up' -v
# 证据保存与校验：种子 14 示例：帧长 22 B、CRC16=0xA7AE、RSSI -54 dBm、退避 16 s、输入约 334 token/输出约 134 token（示例单价折算 USD 0.000261）
sha256sum evidence_D19-deepen-008.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D19-deepen-008）

```json
{
  "topic": "eval-cost-latency",
  "domain": "lorawan",
  "steps": [
    "搭建基准任务与计量埋点。",
    "跑多配置矩阵并记录。"
  ],
  "checks": [
    "成功任务成本/延迟可算",
    "多次采样/分位展示",
    "质量阈值先定"
  ],
  "source": "Semtech SX1276 产品页",
  "verified_at": "2026-12-16"
}
```

## 证据与判定表（D19-deepen-008）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：成本/延迟评测——面向LoRaWAN的操作与验…」核对：OTAA join 失败 | DevEUI/AppEUI/AppKey 不匹配或网关未转发 JoinRequest | 网关日志 + Wireshark udp 1700 | JoinRequest 到达 network server 且 JoinAccept 在… |
| 检查维度 2 | 「深化：成本/延迟评测——面向LoRaWAN的操作与验…」核对：网关收不到 uplink | 频点/带宽/SF/同步字与网络不一致 | 频谱仪 + SX1276 寄存器读回 | VPN 频点误差 <±10 kHz 且 BW/SF 匹配 |
| 检查维度 3 | 「深化：成本/延迟评测——面向LoRaWAN的操作与验…」核对：距离短 | 天线匹配差、PA 配置低或环境遮挡 | 功率计测发射功率 + RSSI/SNR | 传导功率接近配置值，室外视距达到规格 |
| 检查维度 4 | 「深化：成本/延迟评测——面向LoRaWAN的操作与验…」核对：成功任务成本/延迟可算 | 是否满足「成功任务成本/延迟可算」 | 命令 `python3 tools/bench_cost_latency.py… | 通过 / 需复核（D19-deepen-008） |
| 检查维度 5 | 「深化：成本/延迟评测——面向LoRaWAN的操作与验…」核对：多次采样/分位展示 | 是否满足「多次采样/分位展示」 | 命令 `python3 tools/bench_cost_latency.py… | 通过 / 需复核（D19-deepen-008） |

## 预算、重试与时间口径（D19-deepen-008）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 334 token / 输出约 134 token | 按示例单价折算 USD 0.000261；种子 14 示例：帧长 22 B、CRC16=0xA7AE、RSSI -54 dBm、退避 16 s、输入约 334 token/输出约 134 token（示例单价折算 USD 0.000261） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -54 dBm，帧长 22 B，CRC16=0xA7AE | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D19-deepen-008 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 失败样例与纠正（D19-deepen-008）

- **误区 1：** 把「只比较单价不比成功任务成本」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D19-deepen-008）。纠正：忽略重试与人工（记录 D19-deepen-008）。
- **误区 2：** 未核对版本与来源就引用参数：Semtech SX1276 产品页的适用版本/章节需与 LoRa/LoRaWAN 入网与距离排错匹配（D19-deepen-008）。纠正：延迟受网络波动未多次采样（记录 D19-deepen-008）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖忽略重试与人工，必须保留失败输出与 diff（D19-deepen-008）。纠正：配置无版本记录（记录 D19-deepen-008）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 14 示例：帧长 22 B、CRC16=0xA7AE、RSSI -54 dBm、退避 16 s、输入约 334 token/输出约 134 token（示例单价折算 USD 0.000261） 仅作口径说明，上板需仪器与环境记录（D19-deepen-008）。纠正：EU868 频点/占空比与地区参数不匹配（记录 D19-deepen-008）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D19-deepen-008）。纠正：AppKey/DevEUI 使用 LSB/MSB 字节序错误（记录 D19-deepen-008）。

## 交付前自查（D19-deepen-008）

- [ ] 成功任务成本/延迟可算（D19-deepen-008）
- [ ] 多次采样/分位展示（D19-deepen-008）
- [ ] 质量阈值先定（D19-deepen-008）
- [ ] 配置/日期记录（D19-deepen-008）
- [ ] OTAA 3 次内入网成功且 DevAddr 正确（D19-deepen-008）
- [ ] 连续 100 帧上报丢包 <2%（D19-deepen-008）
- [ ] 已保存 `python3 tools/bench_cost_latency.py --configs configs/*.json -…` 的原始输出、退出码与版本/日期（2026-12-16…（D19-deepen-008）
- [ ] 已核对 Semtech SX1276 产品页的适用版本/章节并标注来源（D19-deepen-008）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D19-deepen-008）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D19-deepen-008）

## 参考与互链（D19-deepen-008）

- 基础页：[r05-008-eval-cost-latency.md](r05-008-eval-cost-latency.md)
- 同模块关联：[r05-deepen-004-eval-fix-success-automation.md](r05-deepen-004-eval-fix-success-automation.md)
- 跨模块阅读 D02：[r05-001-task-brief-wifi-provision.md](../d02-context-prompting/r05-001-task-brief-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D01）：[r05-001-tool-01-egress-offline.md](../d01-overview-tools/r05-001-tool-01-egress-offline.md)
- 跨模块入口（D04）：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)

## 来源与核验日期（D19-deepen-008）

以下来源用于「深化：成本/延迟评测——面向LoRaWAN的操作与验收——MCP…」 口径核对（记录 D19-deepen-008），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Semtech SX1276 产品页：[https://www.semtech.com/products/wireless-rf/lora-connect/sx1276](https://www.semtech.com/products/wireless-rf/lora-connect/sx1276)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-008）
- LoRaWAN 规范 1.0.3：[https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/](https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-008）
- ESP-IDF SPI Master 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-008）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-008）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-008）

---

**上一篇**：[BLE GATT/GAP 连接与通知场景下的质量指标体系——抓包/串口命令审批与沙箱](./r05-deepen-007-eval-quality-metrics-capture-perm.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[专题：标注规范与一致性（以太网 PHY）——模型路由、上下文窗口与长日志](./r05-deepen-009-eval-labeling-routing-context.md)
