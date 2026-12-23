---
title: "深化：抓包与日志检索——面向LoRaWAN的操作与验收——网络出口、代理与离线回退"
description: "网络出口、代理与离线回退：围绕「抓包与日志检索——面向LoRaWAN的操作与验收」补充 LoRa/LoRaWAN 入网与距离排错场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d10", "知识库与 RAG", "lorawan", "topic/lorawan"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d10-knowledge-rag/r05-003-rag-pcap-log-retrieval.md"
sources:
  - "Semtech SX1276 产品页 · https://www.semtech.com/products/wireless-rf/lora-connect/sx1276 · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "LoRaWAN 规范 1.0.3 · https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF SPI Master 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "tcpdump 手册页 · https://www.tcpdump.org/manpages/tcpdump.1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 抓包与日志检索——面向LoRaWAN的操作与验收——网络出口、代理与离线回退

「深化：抓包与日志检索——面向LoRaWAN的操作与验收——网络出口、代理与离线回退」不假设读者已记住手册细节，因此把对象「LoRa/LoRaWAN 入网与距离排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D10-deepen-003）。本页按网络出口、代理与离线回退组织：验收命令为 `tshark -r cap.pcap -q -z conv,tcp`，通过标准为「查询返回原始文件/行号」，核验日期 2026-12-16；算例口径种子 421 示例：帧长 69 B、CRC16=0x2015、RSSI -76 dBm、退避 2 s、输入约 741 token/输出约 541 token（示例单价折算 USD 0.000872）。

## 对象、参数与验收锚点：深化：抓包与日志检索——面向LoRaWA…（D10-deepen-003）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | LoRa/LoRaWAN 入网与距离排错 · 记录 D10-deepen-003 |
| 主题焦点 | 网络出口、代理与离线回退：围绕「抓包与日志检索——面向LoRaWAN的操作与验收」补充 LoRa/LoRaWAN 入网与距离排错场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D10-deepen-003 |
| 关键参数/锚点 | EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8… · 记录 D10-deepen-003 |
| 寄存器/环境/约束 | SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）… · 记录 D10-deepen-003 |
| 主验证命令 | `tshark -r cap.pcap -q -z conv,tcp` · 记录 D10-deepen-003 |
| 验收指标 | 查询返回原始文件/行号 · 记录 D10-deepen-003 |
| 适用版本/核验日期 | STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关；核验日期：2026-12-16 · 记录 D10-deepen-003 |

## 关键字段与命令速查表：深化：抓包与日志检索——面向LoRaWAN的…（D10-deepen-003）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关 | 页面对象 LoRaWAN（D10-deepen-003） |
| 关键参数与范围 | EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8 symbol；发射功率典型 14 dBm（按地区规范） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 符号时间 Tsym=2^SF/BW：SF7/BW125=1.024 ms、SF12/BW125=32.768 ms；LoRaWAN RX1=1 s、RX2=2 s；JoinAccept 延迟 5 s/6 s | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | SPI SCK/MISO/MOSI/NSS、DIO0/DIO1 中断、RESET、3.3 V 去耦、ANT 50 Ω π 型匹配、TCXO 供电可选 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700' ; mosquitto_sub -h localhost -t 'application/+/device/+/event/up' -v ; journalctl -u… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) lorawan: JoinRequest DevEUI=... DevNonce=0x1A2B ; W (6500) lorawan: JoinAccept not received, retry 1 ; E (9000) sx1276: SPI read RegOpMode=0x00 (expected 0x80) | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | SX1276 模块 + STM32/ESP32 开发板 + 频谱仪/功率计 + LoRaWAN 网关（EU868/US915）+ ChirpStack | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 421 示例：帧长 69 B、CRC16=0x2015、RSSI -76 dBm、退避 2 s、输入约 741 token/输出约 541 token（示例单价折算 USD 0.000872） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | sx1276；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D10-deepen-003 的版本、链接与复查周期 |

## 可核验事实清单（D10-deepen-003）

- **事实 1：** 日志按时间窗与请求 ID 切段，保留原始行号与时间戳，避免无界长文本。（D10-deepen-003）
- **事实 2：** pcap 先提取会话摘要（五次元组、包数、重传、首末时间、关键协议字段）再索引，原始 pcap 留档。（D10-deepen-003）
- **事实 3：** 同一故障的日志/抓包用时间对齐后建立关联键，便于联合检索。（D10-deepen-003）
- **事实 4：** 敏感字段在入库前脱敏，原文访问受限。（D10-deepen-003）
- **事实 5：** LoRa 符号时间 Tsym = 2^SF / BW：SF7 BW125 为 1.024 ms，SF12 BW125 为 32.768 ms。（D10-deepen-003）
- **事实 6：** SX1276 频率寄存器 RegFrf（0x06–0x08）满足 freq = Frf × 32 MHz / 2^19，例如 868.1 MHz 对应 Frf=0x6C8CCC 附近（按晶振校准）。（D10-deepen-003）
- **事实 7：** SX1276 RegOpMode（0x01）bit7=1 为 LoRa 模式，典型值 0x80；RegModemConfig1（0x1D）配置 BW 与 CR，RegModemConfig2（0x1E）配置 SF 与 CRC 使能。（D10-deepen-003）
- **事实 8：** LoRaWAN EU868 默认三个上行信道 868.1/868.3/868.5 MHz（BW125），支持 DR0(SF12)–DR5(SF7)；US915 使用 902–928 MHz，8 个下行信道 923.3–927.5 MHz。（D10-deepen-003）
- **事实 9：** 把 pcap 摘要与串口日志转成可检索片段，支持按时间/错误码/流检索：本页采用 LoRa/LoRaWAN 入网与距离排错作为落地对象，示例值均标注条件（D10-deepen-003）
- **事实 10：** 种子 421 示例：帧长 69 B、CRC16=0x2015、RSSI -76 dBm、退避 2 s、输入约 741 token/输出约 541 token（示例单价折算 USD 0.000872）（D10-deepen-003）

## 场景拆解与工程边界：深化：抓包与日志检索——面向LoRaWA…（D10-deepen-003）

本页 D10-deepen-003 的讨论边界限定在 LoRa/LoRaWAN 入网与距离排错：不做无关 refactor，只围绕网络出口、代理与离线回退收集可验证证据，种子 421 示例：帧长 69 B、CRC16=0x2015、RSSI -76 dBm、退避 2 s、输入约 741 token/输出约 541 token（示例单价折算 USD 0.000872）。（记录 S0421-7013/1） 关键参数包括 EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…，寄存器/协议字段涉及 SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）…；任何示例值都写成可复算条件而非“实测”口吻。（记录 S0421-7013/2）

现场记录要点：SX1276 模块 + STM32/ESP32 开发板 + 频谱仪/功率计 + LoRaWAN 网关（EU868/US915）+ ChirpStack；填写时附上 D10-deepen-003 与编号 S0421-7013。复核清单第 D10-deepen-003 项：典型故障现象：上报距离只有 200 m（编号 S0421-7013）。把以下内容写入 D10-deepen-003 的复现记录：日志样例：I (1200) lorawan: JoinRequest DevEUI=... DevNonce=0x1A2B（S0421-7013）。

在 LoRa/LoRaWAN 入网与距离排错任务里，日志样例：W (6500) lorawan: JoinAccept not received, retry 1，随后用 D10-deepen-003/S0421-7013 的记录对照预期。针对网络出口、代理与离线回退的落地：整份 pcap 二进制入库不可检索；把 D10-deepen-003 的判定结果写入 S0421-7013。本页 D10-deepen-003 的种子算例（S0421-7013）：帧长 69 B、CRC16=0x2015、RSSI -76 dBm、退避 2 s、输入约 741 token/输出约 541 token（USD 0.000872）。

操作时先读 Semtech SX1276 产品页的版本与章节，再对照本地 `tshark -r cap.pcap -q -z conv,tcp` 输出；若结果不符，回到 SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）… 检查配置差异（补充：见「深化：抓包与日志检索——面向LoRaWAN的操作与验收——网络出口、代理与离线回退」）。（记录 S0421-7013/3） 遗留项须写清影响范围、临时绕过方式与到期复查日；D10-deepen-003 记录不得只留结论。（记录 S0421-7013/4）

检查 D10-deepen-003 时不要漏掉：生成会话摘要与错误码标签；把它对应到编号 S0421-7013 的命令输出。从 LoRa/LoRaWAN 入网与距离排错的观测点出发，日志按时间窗与请求 ID 切段，保留原始行号与时间戳，避免无界长文本。（D10-deepen-003）；D10-deepen-003 的复跑结果记入 S0421-7013。复核清单第 D10-deepen-003 项：同一故障的日志/抓包用时间对齐后建立关联键，便于联合检索。（D10-deepen-003）（编号 S0421-7013）。记录 D10-deepen-003/S0421-7013 的示例参数：69 B 帧、0x2015 校验、-76 dBm、2 s 退避、741/541 token（USD 0.000872）。

「深化：抓包与日志检索——面向LoRaWAN的操作与验收——网络出口、代理与离线回退」是 D10-deepen-003 的核心记录：对象 LoRa/LoRaWAN 入网与距离排错，方法网络出口、代理与离线回退，所有数值均标注来源/测试条件，种子 421 示例：帧长 69 B、CRC16=0x2015、RSSI -76 dBm、退避 2 s、输入约 741 token/输出约 541 token（示例单价折算 USD 0.000872）。（记录 S0421-7013/5） 本页 S0421-7013 复算样例：0x2015（CRC16）、69 B 载荷、-76 dBm、2 s、741/541 token、USD 0.000872，记录于 D10-deepen-003。本页 D10-deepen-003 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S0421-7013/6）

本页证据要求写明：LoRa 符号时间 Tsym = 2^SF / BW：SF7 BW125 为 1.024 ms，SF12 BW125 为 32.768 ms（补充：见「深化：抓包与日志检索——面向LoRaWAN的操作与验收——网络出口、代理与离线回退」）。（D10-deepen-003），并据此记录 S0421-7013。针对网络出口、代理与离线回退的落地：SX1276 RegOpMode（0x01）bit7=1 为 LoRa 模式，典型值 0x80；RegModemConfig1（0x1D）配置 BW 与 CR，RegModemConfig2（0x1E）配置 SF 与 CRC 使能。（D10-deepen-003）；把 D10-deepen-003 的判定结果写入 S0421-7013。把以下内容写入 D10-deepen-003 的复现记录：把 pcap 摘要与串口日志转成可检索片段，支持按时间/错误码/流检索：本页采用 LoRa/LoRaWAN 入网与距离排错作为落地对象，示例值均标注条件（D10-deepen-003）（S0421-7013）。

## 落地步骤要点（8 条）（D10-deepen-003）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `tshark -r cap.pcap -q -z conv,tcp` 的退出码/摘要，再决定是否修改配置或代码。记录 D10-deepen-003：对象 LoRa/LoRaWAN 入网与距离排错，方法网络出口、代理与离线回退，验收命令 `tshark -r cap.pcap -q -z conv,tcp`。
2. **输入证据与上下文。** 把 Semtech SX1276 产品页的适用版本、章节与本地 `tshark -r cap.pcap -q -z conv,tcp` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 rag-pcap-log-retrieval-egress-offline，来源锚点 Semtech SX1276 产品页，算例/预算种子 421 示例：帧长 69 B、CRC16=0x2015、RSSI -76 dBm、退避 2 s、输入约 741 token/输出约 541 token（示例单价折算 USD 0.000872）。
3. **事实参数与口径。** 参数与寄存器以 SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）… 为准，写清单位、位宽与条件（如 EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…）；涉及写 1 清除/只读位需回读确认。核验口径 D10-deepen-003：EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…；寄存器/字段 SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `tshark -r cap.pcap -q -z conv,tcp` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D10-deepen-003：先执行 `tshark -r cap.pcap -q -z conv,tcp` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D10-deepen-003）：查询返回原始文件/行号；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：整份 pcap 二进制入库不可检索；次级风险：日志无行号无法定位原文。两者都应写成反例/失败注入并加入回归集。反例记录（D10-deepen-003）：整份 pcap 二进制入库不可检索；次级风险日志无行号无法定位原文。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D10-deepen-003）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `tshark -r cap.pcap -q -z conv,tcp` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D10-deepen-003）：下次重跑 `tshark -r cap.pcap -q -z conv,tcp`，更新来源日期与遗留项清单。

## 取材命令与落地模板（D10-deepen-003）

以下命令按 LoRa/LoRaWAN 入网与距离排错与网络出口、代理与离线回退的路径改写后执行，输出与版本需保存到证据目录（记录 D10-deepen-003）（补充：见「深化：抓包与日志检索——面向LoRaWAN的操作与验收——网络出口、代理与离线回退」）。

```bash
tshark -r cap.pcap -q -z conv,tcp
tshark -r cap.pcap -Y 'tcp.analysis.retransmission' -T fields -e frame.number -e tcp.stream
python3 tools/log_index.py app.log --out index.jsonl
tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'
mosquitto_sub -h localhost -t 'application/+/device/+/event/up' -v
# 证据保存与校验：种子 421 示例：帧长 69 B、CRC16=0x2015、RSSI -76 dBm、退避 2 s、输入约 741 token/输出约 541 token（示例单价折算 USD 0.000872）
sha256sum evidence_D10-deepen-003.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D10-deepen-003）

```json
{
  "topic": "rag-pcap-log-retrieval",
  "domain": "lorawan",
  "steps": [
    "日志/抓包预处理与脱敏。",
    "生成会话摘要与错误码标签。"
  ],
  "checks": [
    "查询返回原始文件/行号",
    "敏感字段已脱敏",
    "会话摘要字段完整"
  ],
  "source": "Semtech SX1276 产品页",
  "verified_at": "2026-12-16"
}
```

## 核对、判定与证据矩阵（D10-deepen-003）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：抓包与日志检索——面向LoRaWAN的操作与验…」核对：OTAA join 失败 | DevEUI/AppEUI/AppKey 不匹配或网关未转发 JoinRequest | 网关日志 + Wireshark udp 1700 | JoinRequest 到达 network server 且 JoinAccept 在… |
| 检查维度 2 | 「深化：抓包与日志检索——面向LoRaWAN的操作与验…」核对：网关收不到 uplink | 频点/带宽/SF/同步字与网络不一致 | 频谱仪 + SX1276 寄存器读回 | VPN 频点误差 <±10 kHz 且 BW/SF 匹配 |
| 检查维度 3 | 「深化：抓包与日志检索——面向LoRaWAN的操作与验…」核对：距离短 | 天线匹配差、PA 配置低或环境遮挡 | 功率计测发射功率 + RSSI/SNR | 传导功率接近配置值，室外视距达到规格 |
| 检查维度 4 | 「深化：抓包与日志检索——面向LoRaWAN的操作与验…」核对：查询返回原始文件/行号 | 是否满足「查询返回原始文件/行号」 | 命令 `tshark -r cap.pcap -q -z conv,tcp` 输出/日志 | 通过 / 需复核（D10-deepen-003） |
| 检查维度 5 | 「深化：抓包与日志检索——面向LoRaWAN的操作与验…」核对：敏感字段已脱敏 | 是否满足「敏感字段已脱敏」 | 命令 `tshark -r cap.pcap -q -z conv,tcp` 输出/日志 | 通过 / 需复核（D10-deepen-003） |

## 资源与成本口径（D10-deepen-003）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 741 token / 输出约 541 token | 按示例单价折算 USD 0.000872；种子 421 示例：帧长 69 B、CRC16=0x2015、RSSI -76 dBm、退避 2 s、输入约 741 token/输出约 541 token（示例单价折算 USD 0.000872） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -76 dBm，帧长 69 B，CRC16=0x2015 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D10-deepen-003 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 失败样例与纠正（D10-deepen-003）

- **误区 1：** 把「整份 pcap 二进制入库不可检索」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D10-deepen-003）。纠正：日志无行号无法定位原文（记录 D10-deepen-003）。
- **误区 2：** 未核对版本与来源就引用参数：Semtech SX1276 产品页的适用版本/章节需与 LoRa/LoRaWAN 入网与距离排错匹配（D10-deepen-003）。纠正：脱敏遗漏凭据（记录 D10-deepen-003）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖日志无行号无法定位原文，必须保留失败输出与 diff（D10-deepen-003）。纠正：时间戳未统一导致对齐失败（记录 D10-deepen-003）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 421 示例：帧长 69 B、CRC16=0x2015、RSSI -76 dBm、退避 2 s、输入约 741 token/输出约 541 token（示例单价折算 USD 0.000872） 仅作口径说明，上板需仪器与环境记录（D10-deepen-003）。纠正：EU868 频点/占空比与地区参数不匹配（记录 D10-deepen-003）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D10-deepen-003）。纠正：AppKey/DevEUI 使用 LSB/MSB 字节序错误（记录 D10-deepen-003）。

## 核对清单（D10-deepen-003）

- [ ] 查询返回原始文件/行号（D10-deepen-003）
- [ ] 敏感字段已脱敏（D10-deepen-003）
- [ ] 会话摘要字段完整（D10-deepen-003）
- [ ] 已知故障定位命中（D10-deepen-003）
- [ ] OTAA 3 次内入网成功且 DevAddr 正确（D10-deepen-003）
- [ ] 连续 100 帧上报丢包 <2%（D10-deepen-003）
- [ ] 已保存 `tshark -r cap.pcap -q -z conv,tcp` 的原始输出、退出码与版本/日期（2026-12-16）（D10-deepen-003）
- [ ] 已核对 Semtech SX1276 产品页的适用版本/章节并标注来源（D10-deepen-003）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D10-deepen-003）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D10-deepen-003）

## 关联页面（D10-deepen-003）

- 基础页：[r05-003-rag-pcap-log-retrieval.md](r05-003-rag-pcap-log-retrieval.md)
- 同模块关联：[r05-deepen-002-rag-register-manual-index-handoff.md](r05-deepen-002-rag-register-manual-index-handoff.md)
- 跨模块阅读 D13：[r05-001-secret-leak-triage.md](../d13-security-compliance/r05-001-secret-leak-triage.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D12）：[r05-001-token-metering-mqtt.md](../d12-cost-quota/r05-001-token-metering-mqtt.md)
- 跨模块入口（D15）：[r05-001-fw-wifi-provision.md](../d15-embedded-hardware/r05-001-fw-wifi-provision.md)

## 来源与访问日期（D10-deepen-003）

以下来源用于「深化：抓包与日志检索——面向LoRaWAN的操作与验收——网络出…」 口径核对（记录 D10-deepen-003），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Semtech SX1276 产品页：[https://www.semtech.com/products/wireless-rf/lora-connect/sx1276](https://www.semtech.com/products/wireless-rf/lora-connect/sx1276)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-deepen-003）
- LoRaWAN 规范 1.0.3：[https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/](https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-deepen-003）
- ESP-IDF SPI Master 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-deepen-003）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-deepen-003）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-deepen-003）

---

**上一篇**：[BLE GATT/GAP 连接与通知场景下的寄存器手册索引——团队交接与知识沉淀](./r05-deepen-002-rag-register-manual-index-handoff.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[专题：错误码知识库（以太网 PHY）——抓包/串口命令审批与沙箱](./r05-deepen-004-rag-error-code-kb-capture-perm.md)
