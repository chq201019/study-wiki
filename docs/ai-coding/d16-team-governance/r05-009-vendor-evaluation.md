---
title: " 专题：工具/供应商评估与采购（LoRaWAN）"
description: "评估 AI 编码工具/云模型/网络组件的功能、安全、成本与退出；结合 LoRa/LoRaWAN 入网与距离排错（STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d16", "团队流程与治理", "lorawan", "topic/lorawan"]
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

# 专题：工具/供应商评估与采购（LoRaWAN）

「 专题：工具/供应商评估与采购（LoRaWAN）」不假设读者已记住手册细节，因此把对象「LoRa/LoRaWAN 入网与距离排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D16-new-009）。本页按工具/供应商评估与采购组织：验收命令为 `python3 tools/vendor_score.py --sheet vendor_eval.csv`，通过标准为「评分表含量化指标」，核验日期 2026-12-16；算例口径种子 7044 示例：帧长 92 B、CRC16=0x6A44、RSSI -44 dBm、退避 16 s、输入约 364 token/输出约 444 token（示例单价折算 USD 0.000642）。

## 输入与约束锚点：专题：工具/供应商评估与采购…（D16-new-009）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | LoRa/LoRaWAN 入网与距离排错 · 记录 D16-new-009 |
| 主题焦点 | 评估 AI 编码工具/云模型/网络组件的功能、安全、成本与退出；结合 LoRa/LoRaWAN 入网与距离排错（STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) /… · 记录 D16-new-009 |
| 关键参数/锚点 | EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8… · 记录 D16-new-009 |
| 寄存器/环境/约束 | SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）… · 记录 D16-new-009 |
| 主验证命令 | `python3 tools/vendor_score.py --sheet vendor_eval.csv` · 记录 D16-new-009 |
| 验收指标 | 评分表含量化指标 · 记录 D16-new-009 |
| 适用版本/核验日期 | STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关；核验日期：2026-12-16 · 记录 D16-new-009 |

## 现场速查卡：专题：工具/供应商评估与采购…（D16-new-009）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关 | 页面对象 LoRaWAN（D16-new-009） |
| 关键参数与范围 | EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8 symbol；发射功率典型 14 dBm（按地区规范） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 符号时间 Tsym=2^SF/BW：SF7/BW125=1.024 ms、SF12/BW125=32.768 ms；LoRaWAN RX1=1 s、RX2=2 s；JoinAccept 延迟 5 s/6 s | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | SPI SCK/MISO/MOSI/NSS、DIO0/DIO1 中断、RESET、3.3 V 去耦、ANT 50 Ω π 型匹配、TCXO 供电可选 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700' ; mosquitto_sub -h localhost -t 'application/+/device/+/event/up' -v ; journalctl -u… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) lorawan: JoinRequest DevEUI=... DevNonce=0x1A2B ; W (6500) lorawan: JoinAccept not received, retry 1 ; E (9000) sx1276: SPI read RegOpMode=0x00 (expected 0x80) | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | SX1276 模块 + STM32/ESP32 开发板 + 频谱仪/功率计 + LoRaWAN 网关（EU868/US915）+ ChirpStack | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 7044 示例：帧长 92 B、CRC16=0x6A44、RSSI -44 dBm、退避 16 s、输入约 364 token/输出约 444 token（示例单价折算 USD 0.000642） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | sx1276；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D16-new-009 的版本、链接与复查周期 |

## 可核验事实（10 条）（D16-new-009）

- **事实 1：** 评估维度：协议调试适配、数据条款/合规、权限审计、价格/席位、稳定性、生态与退出可移植性。（D16-new-009）
- **事实 2：** 用团队真实任务做试用评分（准确率/耗时/人工返工/成本），而非只看演示。（D16-new-009）
- **事实 3：** 采购前法务/安全评审合同、DPA、许可与数据处理区域。（D16-new-009）
- **事实 4：** 保留退出预案：数据/规则/测试可导出，避免绑定。（D16-new-009）
- **事实 5：** LoRa 符号时间 Tsym = 2^SF / BW：SF7 BW125 为 1.024 ms，SF12 BW125 为 32.768 ms。（D16-new-009）
- **事实 6：** SX1276 频率寄存器 RegFrf（0x06–0x08）满足 freq = Frf × 32 MHz / 2^19，例如 868.1 MHz 对应 Frf=0x6C8CCC 附近（按晶振校准）。（D16-new-009）
- **事实 7：** SX1276 RegOpMode（0x01）bit7=1 为 LoRa 模式，典型值 0x80；RegModemConfig1（0x1D）配置 BW 与 CR，RegModemConfig2（0x1E）配置 SF 与 CRC 使能。（D16-new-009）
- **事实 8：** LoRaWAN EU868 默认三个上行信道 868.1/868.3/868.5 MHz（BW125），支持 DR0(SF12)–DR5(SF7)；US915 使用 902–928 MHz，8 个下行信道 923.3–927.5 MHz。（D16-new-009）
- **事实 9：** 评估 AI 编码工具/云模型/网络组件的功能、安全、成本与退出：本页采用 LoRa/LoRaWAN 入网与距离排错作为落地对象，示例值均标注条件（D16-new-009）
- **事实 10：** 种子 7044 示例：帧长 92 B、CRC16=0x6A44、RSSI -44 dBm、退避 16 s、输入约 364 token/输出约 444 token（示例单价折算 USD 0.000642）（D16-new-009）

## 工程边界与上下文：专题：工具/供应商评估与采购…（D16-new-009）

「 专题：工具/供应商评估与采购（LoRaWAN）」是 D16-new-009 的核心记录：对象 LoRa/LoRaWAN 入网与距离排错，方法工具/供应商评估与采购，所有数值均标注来源/测试条件，种子 7044 示例：帧长 92 B、CRC16=0x6A44、RSSI -44 dBm、退避 16 s、输入约 364 token/输出约 444 token（示例单价折算 USD 0.000642）。（记录 S7044-2043/1） 若日志或抓包与预期不符，先复核 SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）… 与版本信息，再调整假设（D16-new-009）。（记录 S7044-2043/2）

在 D16-new-009 的核查（编号 S7044-2043）中，LoRa 符号时间 Tsym = 2^SF / BW：SF7 BW125 为 1.024 ms，SF12 BW125 为 32.768 ms。（D16-new-009）。现场核对项（D16-new-009）：SX1276 RegOpMode（0x01）bit7=1 为 LoRa 模式，典型值 0x80；RegModemConfig1（0x1D）配置 BW 与 CR，RegModemConfig2（0x1E）配置 SF 与 CRC 使能。（D16-new-009），同时保留 S7044-2043 的原始输出。记录 D16-new-009 的关键前提：评估 AI 编码工具/云模型/网络组件的功能、安全、成本与退出：本页采用 LoRa/LoRaWAN 入网与距离排错作为落地对象，示例值均标注条件（D16-new-009）；对应 S7044-2043 的证据文件。

把上述事实落到 LoRa/LoRaWAN 入网与距离排错场景：种子 7044 示例：帧长 92 B、CRC16=0x6A44、RSSI -44 dBm、退避 16 s、输入约 364 token/输出约 444 token（示例单价折算 USD 0.000642）（D16-new-009），最终以 `python3 tools/vendor_score.py --sheet vendor_eval.csv` 输出复核（D16-new-009 / S7044-2043）。针对工具/供应商评估与采购的落地：SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）、RegPayloadLength 0x22、RegFifo 0x00；把 D16-new-009 的判定结果写入 S7044-2043。编号 S7044-2043（D16-new-009）的算例条件：CRC16=0x6A44，帧长 92 B，信号 -44 dBm，重试退避 16 s，预算 364+444 token（USD 0.000642）。

如果 Semtech SX1276 产品页的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明（补充：见「 专题：工具/供应商评估与采购（LoRaWAN）」）。（记录 S7044-2043/3） 完成后把本页 D16-new-009 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S7044-2043/4）

现场核对项（D16-new-009）：SX1276 模块 + STM32/ESP32 开发板 + 频谱仪/功率计 + LoRaWAN 网关（EU868/US915）+ ChirpStack，同时保留 S7044-2043 的原始输出。面向 LoRa/LoRaWAN 入网与距离排错，典型故障现象：上报距离只有 200 m；若偏差超阈值，按 D16-new-009 的步骤回退（S7044-2043）。工作底稿里应保留这一条：日志样例：I (1200) lorawan: JoinRequest DevEUI=... DevNonce=0x1A2B（D16-new-009 / S7044-2043）（补充：见「 专题：工具/供应商评估与采购（LoRaWAN）」）。示例值核对行（D16-new-009 / S7044-2043）：92 B、CRC16=0x6A44、-44 dBm、退避 16 s、token 364/444、费用 USD 0.000642。

D16-new-009 把「 专题：工具/供应商评估与采购（LoRaWAN）」当作可验证工程：对象 LoRa/LoRaWAN 入网与距离排错，方法工具/供应商评估与采购，预算口径种子 7044 示例：帧长 92 B、CRC16=0x6A44、RSSI -44 dBm、退避 16 s、输入约 364 token/输出约 444 token（示例单价折算 USD 0.000642）。（记录 S7044-2043/5） 编号 S7044-2043（D16-new-009）的算例条件：CRC16=0x6A44，帧长 92 B，信号 -44 dBm，重试退避 16 s，预算 364+444 token（USD 0.000642）。本页 D16-new-009 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S7044-2043/6）

对 D16-new-009 的验收而言，日志样例：E (9000) sx1276: SPI read RegOpMode=0x00 (expected 0x80)；核对通过后登记 S7044-2043。在执行记录中补充：安全/法务评审与成本测算，并由 D16-new-009 的验收清单核对（S7044-2043）。在 D16-new-009 的核查（编号 S7044-2043）中，用团队真实任务做试用评分（准确率/耗时/人工返工/成本），而非只看演示。（D16-new-009）。

## 核心操作要点（8 条）（D16-new-009）

1. **范围与完成定义。** 「 专题：工具/供应商评估与采购（LoRaWAN）」的第一约束是边界：对象 LoRa/LoRaWAN 入网与距离排错，方法工具/供应商评估与采购，禁止把示例值当实测，任何范围外优化另立任务。记录 D16-new-009：对象 LoRa/LoRaWAN 入网与距离排错，方法工具/供应商评估与采购，验收命令 `python3 tools/vendor_score.py --sheet vendor_eval.csv`。
2. **输入证据与上下文。** 把 Semtech SX1276 产品页的适用版本、章节与本地 `python3 tools/vendor_score.py --sheet vendor_eval.csv` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 vendor-evaluation，来源锚点 Semtech SX1276 产品页，算例/预算种子 7044 示例：帧长 92 B、CRC16=0x6A44、RSSI -44 dBm、退避 16 s、输入约 364 token/输出约 444 token（示例单价折算 USD 0.000642）。
3. **事实参数与口径。** 引用官方来源 Semtech SX1276 产品页时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D16-new-009：EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…；寄存器/字段 SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D16-new-009：先执行 `python3 tools/vendor_score.py --sheet vendor_eval.csv` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D16-new-009）：评分表含量化指标；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D16-new-009）：只凭演示/口碑决策；次级风险忽略数据条款/许可。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D16-new-009）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D16-new-009）：下次重跑 `python3 tools/vendor_score.py --sheet vendor_eval.csv`，更新来源日期与遗留项清单。

## 复现脚本与模块模板（D16-new-009）

以下命令按 LoRa/LoRaWAN 入网与距离排错与工具/供应商评估与采购的路径改写后执行，输出与版本需保存到证据目录（记录 D16-new-009）。

```bash
python3 tools/vendor_score.py --sheet vendor_eval.csv
grep -n 'DPA\|license\|price' vendor_terms.md
python3 tools/cost_model.py --mix 80,20
tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'
mosquitto_sub -h localhost -t 'application/+/device/+/event/up' -v
# 证据保存与校验：种子 7044 示例：帧长 92 B、CRC16=0x6A44、RSSI -44 dBm、退避 16 s、输入约 364 token/输出约 444 token（示例单价折算 USD 0.000642）
sha256sum evidence_D16-new-009.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D16-new-009）

```json
{
  "topic": "vendor-evaluation",
  "domain": "lorawan",
  "steps": [
    "收集需求与候选清单。",
    "2 周试用并记录量化评分。"
  ],
  "checks": [
    "评分表含量化指标",
    "安全/法务签字",
    "成本/续约条款明确"
  ],
  "source": "Semtech SX1276 产品页",
  "verified_at": "2026-12-16"
}
```

## 风险与证据矩阵（D16-new-009）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「 专题：工具/供应商评估与采购（LoRaWAN…」核对：OTAA join 失败 | DevEUI/AppEUI/AppKey 不匹配或网关未转发 JoinRequest | 网关日志 + Wireshark udp 1700 | JoinRequest 到达 network server 且 JoinAccept 在… |
| 检查维度 2 | 「 专题：工具/供应商评估与采购（LoRaWAN…」核对：网关收不到 uplink | 频点/带宽/SF/同步字与网络不一致 | 频谱仪 + SX1276 寄存器读回 | VPN 频点误差 <±10 kHz 且 BW/SF 匹配 |
| 检查维度 3 | 「 专题：工具/供应商评估与采购（LoRaWAN…」核对：距离短 | 天线匹配差、PA 配置低或环境遮挡 | 功率计测发射功率 + RSSI/SNR | 传导功率接近配置值，室外视距达到规格 |
| 检查维度 4 | 「 专题：工具/供应商评估与采购（LoRaWAN…」核对：评分表含量化指标 | 是否满足「评分表含量化指标」 | 命令 `python3 tools/vendor_score.py --sheet… | 通过 / 需复核（D16-new-009） |
| 检查维度 5 | 「 专题：工具/供应商评估与采购（LoRaWAN…」核对：安全/法务签字 | 是否满足「安全/法务签字」 | 命令 `python3 tools/vendor_score.py --sheet… | 通过 / 需复核（D16-new-009） |

## token/重试预算表（D16-new-009）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 364 token / 输出约 444 token | 按示例单价折算 USD 0.000642；种子 7044 示例：帧长 92 B、CRC16=0x6A44、RSSI -44 dBm、退避 16 s、输入约 364 token/输出约 444 token（示例单价折算 USD 0.000642） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -44 dBm，帧长 92 B，CRC16=0x6A44 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D16-new-009 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D16-new-009）

- **误区 1：** 把「只凭演示/口碑决策」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D16-new-009）。纠正：忽略数据条款/许可（记录 D16-new-009）。
- **误区 2：** 未核对版本与来源就引用参数：Semtech SX1276 产品页的适用版本/章节需与 LoRa/LoRaWAN 入网与距离排错匹配（D16-new-009）。纠正：试用无量化指标（记录 D16-new-009）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖忽略数据条款/许可，必须保留失败输出与 diff（D16-new-009）。纠正：无退出方案被锁定（记录 D16-new-009）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 7044 示例：帧长 92 B、CRC16=0x6A44、RSSI -44 dBm、退避 16 s、输入约 364 token/输出约 444 token（示例单价折算 USD 0.000642） 仅作口径说明，上板需仪器与环境记录（D16-new-009）。纠正：EU868 频点/占空比与地区参数不匹配（记录 D16-new-009）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D16-new-009）。纠正：AppKey/DevEUI 使用 LSB/MSB 字节序错误（记录 D16-new-009）。

## 交付前自查（D16-new-009）

- [ ] 评分表含量化指标（D16-new-009）
- [ ] 安全/法务签字（D16-new-009）
- [ ] 成本/续约条款明确（D16-new-009）
- [ ] 退出方案可演练（D16-new-009）
- [ ] OTAA 3 次内入网成功且 DevAddr 正确（D16-new-009）
- [ ] 连续 100 帧上报丢包 <2%（D16-new-009）
- [ ] 已保存 `python3 tools/vendor_score.py --sheet vendor_eval.csv` 的原始输出、退出码与版本/日期（2026-12-16）（D16-new-009）
- [ ] 已核对 Semtech SX1276 产品页的适用版本/章节并标注来源（D16-new-009）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D16-new-009）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D16-new-009）

## 关联页面（D16-new-009）

- 配套深化页：[r05-deepen-009-vendor-evaluation-egress-offline.md](r05-deepen-009-vendor-evaluation-egress-offline.md)
- 同模块关联：[r05-005-ai-usage-policy.md](r05-005-ai-usage-policy.md)
- 跨模块阅读 D19：[r05-001-eval-set-design.md](../d19-evaluation-improvement/r05-001-eval-set-design.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D18）：[r05-001-checklist-wifi-provision.md](../d18-checklists-templates/r05-001-checklist-wifi-provision.md)
- 跨模块入口（D01）：[r05-001-tool-01-egress-offline.md](../d01-overview-tools/r05-001-tool-01-egress-offline.md)

## 引用来源与核验（D16-new-009）

以下来源用于「 专题：工具/供应商评估与采购（LoRaWAN）」 口径核对（记录 D16-new-009），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Semtech SX1276 产品页：[https://www.semtech.com/products/wireless-rf/lora-connect/sx1276](https://www.semtech.com/products/wireless-rf/lora-connect/sx1276)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-009）
- LoRaWAN 规范 1.0.3：[https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/](https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-009）
- ESP-IDF SPI Master 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-009）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-009）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-009）

---

**上一篇**：[联网事故复盘——面向BLE GATT的操作与验收](./r05-008-incident-postmortem.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[以太网 PHY项目网络调试培训与上手指南](./r05-010-training-onboarding.md)
