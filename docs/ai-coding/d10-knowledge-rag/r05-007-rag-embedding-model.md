---
title: "LoRa/LoRaWAN 入网与距离排错场景下的嵌入模型选型"
description: "按中英混合、协议术语与硬件文档选择嵌入模型并实测；结合 LoRa/LoRaWAN 入网与距离排错（STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关）给出可执行命令…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d10", "知识库与 RAG", "lorawan", "topic/lorawan"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "Semtech SX1276 产品页 · https://www.semtech.com/products/wireless-rf/lora-connect/sx1276 · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "LoRaWAN 规范 1.0.3 · https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF SPI Master 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "tcpdump 手册页 · https://www.tcpdump.org/manpages/tcpdump.1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# LoRa/LoRaWAN 入网与距离排错场景下的嵌入模型选型

「LoRa/LoRaWAN 入网与距离排错场景下的嵌入模型选型」不假设读者已记住手册细节，因此把对象「LoRa/LoRaWAN 入网与距离排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D10-new-007）。本页按嵌入模型选型组织：验收命令为 `python3 tools/embed_eval.py --model bge-m3 --suite protocol_ev…`，通过标准为「领域 Recall@5 达标」，核验日期 2026-12-16；算例口径种子 796 示例：帧长 84 B、CRC16=0x625C、RSSI -66 dBm、退避 2 s、输入约 1116 token/输出约 436 token（示例单价折算 USD 0.000858）。

## 本页信息卡：LoRa/LoRaWAN 入网与距离排错…（D10-new-007）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | LoRa/LoRaWAN 入网与距离排错 · 记录 D10-new-007 |
| 主题焦点 | 按中英混合、协议术语与硬件文档选择嵌入模型并实测；结合 LoRa/LoRaWAN 入网与距离排错（STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) /… · 记录 D10-new-007 |
| 关键参数/锚点 | EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8… · 记录 D10-new-007 |
| 寄存器/环境/约束 | SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）… · 记录 D10-new-007 |
| 主验证命令 | `python3 tools/embed_eval.py --model bge-m3 --suite protocol_ev…` · 记录 D10-new-007 |
| 验收指标 | 领域 Recall@5 达标 · 记录 D10-new-007 |
| 适用版本/核验日期 | STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关；核验日期：2026-12-16 · 记录 D10-new-007 |

## 硬件/网络参数速查：LoRa/LoRaWAN 入网与距离排错场景…（D10-new-007）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关 | 页面对象 LoRaWAN（D10-new-007） |
| 关键参数与范围 | EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8 symbol；发射功率典型 14 dBm（按地区规范） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 符号时间 Tsym=2^SF/BW：SF7/BW125=1.024 ms、SF12/BW125=32.768 ms；LoRaWAN RX1=1 s、RX2=2 s；JoinAccept 延迟 5 s/6 s | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | SPI SCK/MISO/MOSI/NSS、DIO0/DIO1 中断、RESET、3.3 V 去耦、ANT 50 Ω π 型匹配、TCXO 供电可选 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700' ; mosquitto_sub -h localhost -t 'application/+/device/+/event/up' -v ; journalctl -u… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) lorawan: JoinRequest DevEUI=... DevNonce=0x1A2B ; W (6500) lorawan: JoinAccept not received, retry 1 ; E (9000) sx1276: SPI read RegOpMode=0x00 (expected 0x80) | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | SX1276 模块 + STM32/ESP32 开发板 + 频谱仪/功率计 + LoRaWAN 网关（EU868/US915）+ ChirpStack | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 796 示例：帧长 84 B、CRC16=0x625C、RSSI -66 dBm、退避 2 s、输入约 1116 token/输出约 436 token（示例单价折算 USD 0.000858） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | sx1276；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D10-new-007 的版本、链接与复查周期 |

## 事实与参数记录（D10-new-007）

- **事实 1：** 评估维度：中文/英文/缩写（GATT、LwIP、CoAP）召回、上下文长度、向量维度、部署资源与许可。（D10-new-007）
- **事实 2：** 构建 30–50 条查询的领域评估集，测 Recall@k/MRR，而不是只看通用榜单。（D10-new-007）
- **事实 3：** 嵌入长度需与切块大小匹配（如 512 token 块配 512+ 上下文模型）。（D10-new-007）
- **事实 4：** 本地部署需核算内存/延迟/许可证；变更模型要重建索引并回归。（D10-new-007）
- **事实 5：** LoRa 符号时间 Tsym = 2^SF / BW：SF7 BW125 为 1.024 ms，SF12 BW125 为 32.768 ms。（D10-new-007）
- **事实 6：** SX1276 频率寄存器 RegFrf（0x06–0x08）满足 freq = Frf × 32 MHz / 2^19，例如 868.1 MHz 对应 Frf=0x6C8CCC 附近（按晶振校准）。（D10-new-007）
- **事实 7：** SX1276 RegOpMode（0x01）bit7=1 为 LoRa 模式，典型值 0x80；RegModemConfig1（0x1D）配置 BW 与 CR，RegModemConfig2（0x1E）配置 SF 与 CRC 使能。（D10-new-007）
- **事实 8：** LoRaWAN EU868 默认三个上行信道 868.1/868.3/868.5 MHz（BW125），支持 DR0(SF12)–DR5(SF7)；US915 使用 902–928 MHz，8 个下行信道 923.3–927.5 MHz。（D10-new-007）
- **事实 9：** 按中英混合、协议术语与硬件文档选择嵌入模型并实测：本页采用 LoRa/LoRaWAN 入网与距离排错作为落地对象，示例值均标注条件（D10-new-007）
- **事实 10：** 种子 796 示例：帧长 84 B、CRC16=0x625C、RSSI -66 dBm、退避 2 s、输入约 1116 token/输出约 436 token（示例单价折算 USD 0.000858）（D10-new-007）

## 工程场景与边界条件：LoRa/LoRaWAN 入网与距离排错…（D10-new-007）

面向 LoRa/LoRaWAN 入网与距离排错的「LoRa/LoRaWAN 入网与距离排错场景下的嵌入模型选型」（D10-new-007）：先列嵌入模型选型的输入/输出与判定阈值，再运行 `python3 tools/embed_eval.py --model bge-m3 --suite protocol_ev…` 对照结果。（记录 S0796-2982/1） 事实依据来自 Semtech SX1276 产品页与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数 EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…。（记录 S0796-2982/2）

将领域 Recall@5 达标列为 D10-new-007 的必填证据（编号 S0796-2982）。对 D10-new-007 而言，候选 2–3 个模型离线编码+检索对比，这是后续判定与回归的依据（S0796-2982）。对 D10-new-007 的验收而言，评估维度：中文/英文/缩写（GATT、LwIP、CoAP）召回、上下文长度、向量维度、部署资源与许可。（D10-new-007）；核对通过后登记 S0796-2982。

面向 LoRa/LoRaWAN 入网与距离排错，构建 30–50 条查询的领域评估集，测 Recall@k/MRR，而不是只看通用榜单。（D10-new-007）；若偏差超阈值，按 D10-new-007 的步骤回退（S0796-2982）。在执行记录中补充：本地部署需核算内存/延迟/许可证；变更模型要重建索引并回归。（D10-new-007），并由 D10-new-007 的验收清单核对（S0796-2982）。记录 D10-new-007/S0796-2982 的示例参数：84 B 帧、0x625C 校验、-66 dBm、2 s 退避、1116/436 token（USD 0.000858）。

操作时先读 Semtech SX1276 产品页的版本与章节，再对照本地 `python3 tools/embed_eval.py --model bge-m3 --suite protocol_ev…` 输出；若结果不符，回到 SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）… 检查配置差异（补充：见「LoRa/LoRaWAN 入网与距离排错场景下的嵌入模型选型」）。（记录 S0796-2982/3） 本页 D10-new-007 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S0796-2982/4）

检查 D10-new-007 时不要漏掉：SX1276 频率寄存器 RegFrf（0x06–0x08）满足 freq = Frf × 32 MHz / 2^19，例如 868.1 MHz 对应 Frf=0x6C8CCC 附近（按晶振校准）。（D10-new-007）；把它对应到编号 S0796-2982 的命令输出。从 LoRa/LoRaWAN 入网与距离排错的观测点出发，LoRaWAN EU868 默认三个上行信道 868.1/868.3/868.5 MHz（BW125），支持 DR0(SF12)–DR5(SF7)；US915 使用 902–928 MHz，8 个下行信道 923.3–927.5 MHz（补充：见「LoRa/LoRaWAN 入网与距离排错场景下的嵌入模型选型」）。（D10-new-007）；D10-new-007 的复跑结果记入 S0796-2982。现场核对项（D10-new-007）：种子 796 示例：帧长 84 B、CRC16=0x625C、RSSI -66 dBm、退避 2 s、输入约 1116 token/输出约 436 token（示例单价折算 USD 0.000858）（D10-new-007），同时保留 S0796-2982 的原始输出。编号 S0796-2982（D10-new-007）的算例条件：CRC16=0x625C，帧长 84 B，信号 -66 dBm，重试退避 2 s，预算 1116+436 token（USD 0.000858）。

D10-new-007 记录的对象为 LoRa/LoRaWAN 入网与距离排错，主验证命令 `python3 tools/embed_eval.py --model bge-m3 --suite protocol_ev…`；本文用嵌入模型选型组织事实、操作与反例，种子 796 示例：帧长 84 B、CRC16=0x625C、RSSI -66 dBm、退避 2 s、输入约 1116 token/输出约 436 token（示例单价折算 USD 0.000858）。（记录 S0796-2982/5） 记录 D10-new-007/S0796-2982 的示例参数：84 B 帧、0x625C 校验、-66 dBm、2 s 退避、1116/436 token（USD 0.000858）。复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新（补充：见「LoRa/LoRaWAN 入网与距离排错场景下的嵌入模型选型」）。（记录 S0796-2982/6）

检查 D10-new-007 时不要漏掉：SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）、RegPayloadLength 0x22、RegFifo 0x00；把它对应到编号 S0796-2982 的命令输出。从 LoRa/LoRaWAN 入网与距离排错的观测点出发，SX1276 模块 + STM32/ESP32 开发板 + 频谱仪/功率计 + LoRaWAN 网关（EU868/US915）+ ChirpStack；D10-new-007 的复跑结果记入 S0796-2982。对 D10-new-007 而言，典型故障现象：上报距离只有 200 m，这是后续判定与回归的依据（S0796-2982）。

## 实践要点速览（8 条）（D10-new-007）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `python3 tools/embed_eval.py --model bge-m3 --suite protocol_ev…` 的退出码/摘要，再决定是否修改配置或代码。记录 D10-new-007：对象 LoRa/LoRaWAN 入网与距离排错，方法嵌入模型选型，验收命令 `python3 tools/embed_eval.py --model bge-m3 --suite protocol_ev…`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 rag-embedding-model，来源锚点 Semtech SX1276 产品页，算例/预算种子 796 示例：帧长 84 B、CRC16=0x625C、RSSI -66 dBm、退避 2 s、输入约 1116 token/输出约 436 token（示例单价折算 USD 0.000858）。
3. **事实参数与口径。** 参数与寄存器以 SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）… 为准，写清单位、位宽与条件（如 EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…）；涉及写 1 清除/只读位需回读确认。核验口径 D10-new-007：EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…；寄存器/字段 SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D10-new-007：先执行 `python3 tools/embed_eval.py --model bge-m3 --suite protocol_ev…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D10-new-007）：领域 Recall@5 达标；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D10-new-007）：只看通用榜单不测领域；次级风险缩写/型号切词差导致召回低。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D10-new-007）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D10-new-007）：下次重跑 `python3 tools/embed_eval.py --model bge-m3 --suite protocol_ev…`，更新来源日期与遗留项清单。

## 取材命令与落地模板（D10-new-007）

以下命令按 LoRa/LoRaWAN 入网与距离排错与嵌入模型选型的路径改写后执行，输出与版本需保存到证据目录（记录 D10-new-007）。

```bash
python3 tools/embed_eval.py --model bge-m3 --suite protocol_eval.json
python3 tools/embed_eval.py --model text-embedding-3-small --suite protocol_eval.json
nvidia-smi || lscpu | grep 'Model name'
tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'
mosquitto_sub -h localhost -t 'application/+/device/+/event/up' -v
# 证据保存与校验：种子 796 示例：帧长 84 B、CRC16=0x625C、RSSI -66 dBm、退避 2 s、输入约 1116 token/输出约 436 token（示例单价折算 USD 0.000858）
sha256sum evidence_D10-new-007.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D10-new-007）

```json
{
  "topic": "rag-embedding-model",
  "domain": "lorawan",
  "steps": [
    "准备领域查询集与标注片段。",
    "候选 2–3 个模型离线编码+检索对比。"
  ],
  "checks": [
    "领域 Recall@5 达标",
    "中英文查询均有效",
    "资源/许可已评估"
  ],
  "source": "Semtech SX1276 产品页",
  "verified_at": "2026-12-16"
}
```

## 检查维度对照（D10-new-007）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「LoRa/LoRaWAN 入网与距离排错场景下的嵌入…」核对：OTAA join 失败 | DevEUI/AppEUI/AppKey 不匹配或网关未转发 JoinRequest | 网关日志 + Wireshark udp 1700 | JoinRequest 到达 network server 且 JoinAccept 在… |
| 检查维度 2 | 「LoRa/LoRaWAN 入网与距离排错场景下的嵌入…」核对：网关收不到 uplink | 频点/带宽/SF/同步字与网络不一致 | 频谱仪 + SX1276 寄存器读回 | VPN 频点误差 <±10 kHz 且 BW/SF 匹配 |
| 检查维度 3 | 「LoRa/LoRaWAN 入网与距离排错场景下的嵌入…」核对：距离短 | 天线匹配差、PA 配置低或环境遮挡 | 功率计测发射功率 + RSSI/SNR | 传导功率接近配置值，室外视距达到规格 |
| 检查维度 4 | 「LoRa/LoRaWAN 入网与距离排错场景下的嵌入…」核对：领域 Recall@5 达标 | 是否满足「领域 Recall@5 达标」 | 命令 `python3 tools/embed_eval.py --model bge-m3… | 通过 / 需复核（D10-new-007） |
| 检查维度 5 | 「LoRa/LoRaWAN 入网与距离排错场景下的嵌入…」核对：中英文查询均有效 | 是否满足「中英文查询均有效」 | 命令 `python3 tools/embed_eval.py --model bge-m3… | 通过 / 需复核（D10-new-007） |

## 时间窗口与预算（D10-new-007）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1116 token / 输出约 436 token | 按示例单价折算 USD 0.000858；种子 796 示例：帧长 84 B、CRC16=0x625C、RSSI -66 dBm、退避 2 s、输入约 1116 token/输出约 436 token（示例单价折算 USD 0.000858） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -66 dBm，帧长 84 B，CRC16=0x625C | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D10-new-007 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 误区与纠正（D10-new-007）

- **误区 1：** 把「只看通用榜单不测领域」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D10-new-007）。纠正：缩写/型号切词差导致召回低（记录 D10-new-007）。
- **误区 2：** 未核对版本与来源就引用参数：Semtech SX1276 产品页的适用版本/章节需与 LoRa/LoRaWAN 入网与距离排错匹配（D10-new-007）。纠正：忽略许可证限制（记录 D10-new-007）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖缩写/型号切词差导致召回低，必须保留失败输出与 diff（D10-new-007）。纠正：换模型未重建索引（记录 D10-new-007）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 796 示例：帧长 84 B、CRC16=0x625C、RSSI -66 dBm、退避 2 s、输入约 1116 token/输出约 436 token（示例单价折算 USD 0.000858） 仅作口径说明，上板需仪器与环境记录（D10-new-007）。纠正：EU868 频点/占空比与地区参数不匹配（记录 D10-new-007）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D10-new-007）。纠正：AppKey/DevEUI 使用 LSB/MSB 字节序错误（记录 D10-new-007）。

## 交付前自查（D10-new-007）

- [ ] 领域 Recall@5 达标（D10-new-007）
- [ ] 中英文查询均有效（D10-new-007）
- [ ] 资源/许可已评估（D10-new-007）
- [ ] 版本固定可复现（D10-new-007）
- [ ] OTAA 3 次内入网成功且 DevAddr 正确（D10-new-007）
- [ ] 连续 100 帧上报丢包 <2%（D10-new-007）
- [ ] 已保存 `python3 tools/embed_eval.py --model bge-m3 --suite protocol_ev…` 的原始输出、退出码与版本/日期（2026-12-16…（D10-new-007）
- [ ] 已核对 Semtech SX1276 产品页的适用版本/章节并标注来源（D10-new-007）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D10-new-007）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D10-new-007）

## 参考与互链（D10-new-007）

- 配套深化页：[r05-deepen-007-rag-embedding-model-team-seat.md](r05-deepen-007-rag-embedding-model-team-seat.md)
- 同模块关联：[r05-009-rag-rerank.md](r05-009-rag-rerank.md)
- 跨模块阅读 D13：[r05-001-secret-leak-triage.md](../d13-security-compliance/r05-001-secret-leak-triage.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D12）：[r05-001-token-metering-mqtt.md](../d12-cost-quota/r05-001-token-metering-mqtt.md)
- 跨模块入口（D15）：[r05-001-fw-wifi-provision.md](../d15-embedded-hardware/r05-001-fw-wifi-provision.md)

## 来源与口径核对（D10-new-007）

以下来源用于「LoRa/LoRaWAN 入网与距离排错场景下的嵌入模型选型」 口径核对（记录 D10-new-007），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Semtech SX1276 产品页：[https://www.semtech.com/products/wireless-rf/lora-connect/sx1276](https://www.semtech.com/products/wireless-rf/lora-connect/sx1276)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-007）
- LoRaWAN 规范 1.0.3：[https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/](https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-007）
- ESP-IDF SPI Master 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-007）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-007）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-007）

---

**上一篇**：[引用落地与拒绝机制：BLE GATT 实战](./r05-006-rag-citation-grounding.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[混合检索（BM25+向量）——面向以太网 PHY的操作与验收](./r05-008-rag-hybrid-search.md)
