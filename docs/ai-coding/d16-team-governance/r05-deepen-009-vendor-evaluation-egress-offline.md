---
title: "深化：R05 专题：工具/供应商评估与采购（LoRaWAN）——网络出口、代理与离线回退"
description: "网络出口、代理与离线回退：围绕「R05 专题：工具/供应商评估与采购（LoRaWAN）」补充 LoRa/LoRaWAN 入网与距离排错 场景的失败证据、对比维度、团队清单与可复现记录（第2层 R05，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d16", "round/r05", "团队流程与治理", "深化", "r05-独立深化", "lorawan", "topic/lorawan"]
category: AI 辅助开发
round: R05
updated: 2026-12-16
verified_at: 2026-12-16
deepened_in: 第2层R05
base_page: "d16-team-governance/r05-009-vendor-evaluation.md"
sources:
  - "Semtech SX1276 产品页 · https://www.semtech.com/products/wireless-rf/lora-connect/sx1276 · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "LoRaWAN 规范 1.0.3 · https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF SPI Master 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "tcpdump 手册页 · https://www.tcpdump.org/manpages/tcpdump.1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化：R05 专题：工具/供应商评估与采购（LoRaWAN）——网络出口、代理与离线回退

「深化：R05 专题：工具/供应商评估与采购（LoRaWAN）——网络出口、代理与离线回退」不假设读者已记住手册细节，因此把对象「LoRa/LoRaWAN 入网与距离排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D16-deepen-009）。 本页按 网络出口、代理与离线回退 组织：验收命令为 `python3 tools/vendor_score.py --sheet vendor_eval.csv`，通过标准为「评分表含量化指标」，核验日期 2026-12-16；算例口径 种子 7057 示例：帧长 105 B、CRC16=0x9841、RSSI -57 dBm、退避 4 s、输入约 377 token/输出约 457 token（示例单价折算 USD 0.000661）。

## 工程锚点表：深化：R05 专题：工具/供应商评估与采…（D16-deepen-009）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | LoRa/LoRaWAN 入网与距离排错 · 记录 D16-deepen-009 |
| 主题焦点 | 网络出口、代理与离线回退：围绕「R05 专题：工具/供应商评估与采购（LoRaWAN）」补充 LoRa/LoRaWAN 入网与距离排错 场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D16-deepen-009 |
| 关键参数/锚点 | EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8… · 记录 D16-deepen-009 |
| 寄存器/环境/约束 | SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）… · 记录 D16-deepen-009 |
| 主验证命令 | `python3 tools/vendor_score.py --sheet vendor_eval.csv` · 记录 D16-deepen-009 |
| 验收指标 | 评分表含量化指标 · 记录 D16-deepen-009 |
| 适用版本/核验日期 | STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关；核验日期：2026-12-16 · 记录 D16-deepen-009 |

## 现场速查卡：深化：R05 专题：工具/供应商评估与采购…（D16-deepen-009）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关 | 页面对象 LoRaWAN（D16-deepen-009） |
| 关键参数与范围 | EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8 symbol；发射功率典型 14 dBm（按地区规范） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 符号时间 Tsym=2^SF/BW：SF7/BW125=1.024 ms、SF12/BW125=32.768 ms；LoRaWAN RX1=1 s、RX2=2 s；JoinAccept 延迟 5 s/6 s | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | SPI SCK/MISO/MOSI/NSS、DIO0/DIO1 中断、RESET、3.3 V 去耦、ANT 50 Ω π 型匹配、TCXO 供电可选 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700' ; mosquitto_sub -h localhost -t 'application/+/device/+/event/up' -v ; journalctl -u… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) lorawan: JoinRequest DevEUI=... DevNonce=0x1A2B ; W (6500) lorawan: JoinAccept not received, retry 1 ; E (9000) sx1276: SPI read RegOpMode=0x00 (expected 0x80) | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | SX1276 模块 + STM32/ESP32 开发板 + 频谱仪/功率计 + LoRaWAN 网关（EU868/US915）+ ChirpStack | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 7057 示例：帧长 105 B、CRC16=0x9841、RSSI -57 dBm、退避 4 s、输入约 377 token/输出约 457 token（示例单价折算 USD 0.000661） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | sx1276；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D16-deepen-009 的版本、链接与复查周期 |

## 可核验事实清单（D16-deepen-009）

- **事实 1：** 评估维度：协议调试适配、数据条款/合规、权限审计、价格/席位、稳定性、生态与退出可移植性。（D16-deepen-009）
- **事实 2：** 用团队真实任务做试用评分（准确率/耗时/人工返工/成本），而非只看演示。（D16-deepen-009）
- **事实 3：** 采购前法务/安全评审合同、DPA、许可与数据处理区域。（D16-deepen-009）
- **事实 4：** 保留退出预案：数据/规则/测试可导出，避免绑定。（D16-deepen-009）
- **事实 5：** LoRa 符号时间 Tsym = 2^SF / BW：SF7 BW125 为 1.024 ms，SF12 BW125 为 32.768 ms。（D16-deepen-009）
- **事实 6：** SX1276 频率寄存器 RegFrf（0x06–0x08）满足 freq = Frf × 32 MHz / 2^19，例如 868.1 MHz 对应 Frf=0x6C8CCC 附近（按晶振校准）。（D16-deepen-009）
- **事实 7：** SX1276 RegOpMode（0x01）bit7=1 为 LoRa 模式，典型值 0x80；RegModemConfig1（0x1D）配置 BW 与 CR，RegModemConfig2（0x1E）配置 SF 与 CRC 使能。（D16-deepen-009）
- **事实 8：** LoRaWAN EU868 默认三个上行信道 868.1/868.3/868.5 MHz（BW125），支持 DR0(SF12)–DR5(SF7)；US915 使用 902–928 MHz，8 个下行信道 923.3–927.5 MHz。（D16-deepen-009）
- **事实 9：** 评估 AI 编码工具/云模型/网络组件的功能、安全、成本与退出：本页采用 LoRa/LoRaWAN 入网与距离排错 作为落地对象，示例值均标注条件（D16-deepen-009）
- **事实 10：** 种子 7057 示例：帧长 105 B、CRC16=0x9841、RSSI -57 dBm、退避 4 s、输入约 377 token/输出约 457 token（示例单价折算 USD 0.000661）（D16-deepen-009）

## 场景说明与限制条件：深化：R05 专题：工具/供应商评估与采…（D16-deepen-009）

本页 D16-deepen-009 的讨论边界限定在 LoRa/LoRaWAN 入网与距离排错：不做无关 refactor，只围绕 网络出口、代理与离线回退 收集可验证证据，种子 7057 示例：帧长 105 B、CRC16=0x9841、RSSI -57 dBm、退避 4 s、输入约 377 token/输出约 457 token（示例单价折算 USD 0.000661）。（记录 S7057-8812/1） 验收证据应覆盖正常流、边界值与异常路径：日志关键字、抓包字段、计数与耗时都必须可复查。（记录 S7057-8812/2）

对 D16-deepen-009 而言，日志样例：I (1200) lorawan: JoinRequest DevEUI=... DevNonce=0x1A2B，这是后续判定与回归的依据（S7057-8812）。 检查 D16-deepen-009 时不要漏掉：日志样例：E (9000) sx1276: SPI read RegOpMode=0x00 (expected 0x80)；把它对应到编号 S7057-8812 的命令输出。 对 D16-deepen-009 而言，安全/法务评审与成本测算，这是后续判定与回归的依据（S7057-8812）。

另一条可核验信息：评估维度：协议调试适配、数据条款/合规、权限审计、价格/席位、稳定性、生态与退出可移植性。（D16-deepen-009）；它决定 LoRa/LoRaWAN 入网与距离排错 的排错顺序与回退点（D16-deepen-009 / S7057-8812）（补充：见「深化：R05 专题：工具/供应商评估与采购（LoRaWAN）——网络出口、代理与离线回退」）。 从风险控制角度，采购前法务/安全评审合同、DPA、许可与数据处理区域。（D16-deepen-009）；在 D16-deepen-009 中把它写成失败注入或回归用例（S7057-8812）。 编号 S7057-8812（D16-deepen-009）的算例条件：CRC16=0x9841，帧长 105 B，信号 -57 dBm，重试退避 4 s，预算 377+457 token（USD 0.000661）。

每条结论都对应 Semtech SX1276 产品页 的章节/版本与本地命令输出，核验日期 2026-12-16（记录 D16-deepen-009）（补充：见「深化：R05 专题：工具/供应商评估与采购（LoRaWAN）——网络出口、代理与离线回退」）。（记录 S7057-8812/3） 遗留项须写清影响范围、临时绕过方式与到期复查日；D16-deepen-009 记录不得只留结论。（记录 S7057-8812/4）

把以下内容写入 D16-deepen-009 的复现记录：LoRa 符号时间 Tsym = 2^SF / BW：SF7 BW125 为 1.024 ms，SF12 BW125 为 32.768 ms。（D16-deepen-009）（S7057-8812）。 面向 LoRa/LoRaWAN 入网与距离排错 的交叉验证：SX1276 RegOpMode（0x01）bit7=1 为 LoRa 模式，典型值 0x80；RegModemConfig1（0x1D）配置 BW 与 CR，RegModemConfig2（0x1E）配置 SF 与 CRC 使能（补充：见「深化：R05 专题：工具/供应商评估与采购（LoRaWAN）——网络出口、代理与离线回退」）。（D16-deepen-009），与 S7057-8812 对应的日志/抓包时间窗一并归档（D16-deepen-009）。 将 评估 AI 编码工具/云模型/网络组件的功能、安全、成本与退出：本页采用 LoRa/LoRaWAN 入网与距离排错 作为落地对象，示例值均标注条件（D16-deepen-009） 列为 D16-deepen-009 的必填证据（编号 S7057-8812）。 本页 S7057-8812 复算样例：0x9841（CRC16）、105 B 载荷、-57 dBm、4 s、377/457 token、USD 0.000661，记录于 D16-deepen-009。

本页 D16-deepen-009 处理「深化：R05 专题：工具/供应商评估与采购（LoRaWAN）——网络出口、代理与离线回退」，对象锁定为 LoRa/LoRaWAN 入网与距离排错，方法以 网络出口、代理与离线回退 为主线，先固定 种子 7057 示例：帧长 105 B、CRC16=0x9841、RSSI -57 dBm、退避 4 s、输入约 377 token/输出约 457 token（示例单价折算 USD 0.000661）。（记录 S7057-8812/5） 本页 S7057-8812 复算样例：0x9841（CRC16）、105 B 载荷、-57 dBm、4 s、377/457 token、USD 0.000661，记录于 D16-deepen-009。 本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期（补充：见「深化：R05 专题：工具/供应商评估与采购（LoRaWAN）——网络出口、代理与离线回退」）。（记录 S7057-8812/6）

复核清单第 D16-deepen-009 项：EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8 symbol；发射功率典型 14 dBm（按地区规范）（编号 S7057-8812）。 结合 网络出口、代理与离线回退，符号时间 Tsym=2^SF/BW：SF7/BW125=1.024 ms、SF12/BW125=32.768 ms；LoRaWAN RX1=1 s、RX2=2 s；JoinAccept 延迟 5 s/6 s；若与预期不符，按 S7057-8812 回到原始证据定位（D16-deepen-009）。 工作底稿里应保留这一条：典型故障现象：OTAA join 一直失败（D16-deepen-009 / S7057-8812）。

## 交付要点（8 条）（D16-deepen-009）

1. **范围与完成定义。** 处理「深化：R05 专题：工具/供应商评估与采购（LoRaWAN）——网络出口、代理与离线回退」时先固定完成定义：以 `python3 tools/vendor_score.py --sheet vendor_eval.csv` 复跑并满足「评分表含量化指标」，改动范围限定在 LoRa/LoRaWAN 入网与距离排错，不顺手修改无关模块。 记录 D16-deepen-009：对象 LoRa/LoRaWAN 入网与距离排错，方法 网络出口、代理与离线回退，验收命令 `python3 tools/vendor_score.py --sheet vendor_eval.csv`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。 本页输入标识 vendor-evaluation-egress-offline，来源锚点 Semtech SX1276 产品页，算例/预算 种子 7057 示例：帧长 105 B、CRC16=0x9841、RSSI -57 dBm、退避 4 s、输入约 377 token/输出约 457 token（示例单价折算 USD 0.000661）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例 种子 7057 示例：帧长 105 B、CRC16=0x9841、RSSI -57 dBm、退避 4 s、输入约 377 token/输出约 457 token（示例单价折算 USD 0.000661） 仅用于说明计算口径。 核验口径 D16-deepen-009：EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…；寄存器/字段 SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `python3 tools/vendor_score.py --sheet vendor_eval.csv` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。 步骤记录 D16-deepen-009：先执行 `python3 tools/vendor_score.py --sheet vendor_eval.csv` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖 评分表含量化指标 与异常路径；保留 `python3 tools/vendor_score.py --sheet vendor_eval.csv` 输出、关键日志/抓包字段与截图/文件哈希。 通过标准（D16-deepen-009）：评分表含量化指标；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：只凭演示/口碑决策；次级风险：忽略数据条款/许可。两者都应写成反例/失败注入并加入回归集。 反例记录（D16-deepen-009）：只凭演示/口碑决策；次级风险 忽略数据条款/许可。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。 边界记录（D16-deepen-009）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。 复查安排（D16-deepen-009）：下次重跑 `python3 tools/vendor_score.py --sheet vendor_eval.csv`，更新来源日期与遗留项清单。

## 命令与模板实操记录（D16-deepen-009）

以下命令按 LoRa/LoRaWAN 入网与距离排错 与 网络出口、代理与离线回退 的路径改写后执行，输出与版本需保存到证据目录（记录 D16-deepen-009）（补充：见「深化：R05 专题：工具/供应商评估与采购（LoRaWAN）——网络出口、代理与离线回退」）。

```bash
python3 tools/vendor_score.py --sheet vendor_eval.csv
grep -n 'DPA\|license\|price' vendor_terms.md
python3 tools/cost_model.py --mix 80,20
tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'
mosquitto_sub -h localhost -t 'application/+/device/+/event/up' -v
# 证据保存与校验：种子 7057 示例：帧长 105 B、CRC16=0x9841、RSSI -57 dBm、退避 4 s、输入约 377 token/输出约 457 token（示例单价折算 USD 0.000661）
sha256sum evidence_D16-deepen-009.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D16-deepen-009）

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

## 记录与判定表（D16-deepen-009）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：R05 专题：工具/供应商评估与采购…」核对：OTAA join 失败 | DevEUI/AppEUI/AppKey 不匹配或网关未转发 JoinRequest | 网关日志 + Wireshark udp 1700 | JoinRequest 到达 network server 且 JoinAccept 在… |
| 检查维度 2 | 「深化：R05 专题：工具/供应商评估与采购…」核对：网关收不到 uplink | 频点/带宽/SF/同步字与网络不一致 | 频谱仪 + SX1276 寄存器读回 | VPN 频点误差 <±10 kHz 且 BW/SF 匹配 |
| 检查维度 3 | 「深化：R05 专题：工具/供应商评估与采购…」核对：距离短 | 天线匹配差、PA 配置低或环境遮挡 | 功率计测发射功率 + RSSI/SNR | 传导功率接近配置值，室外视距达到规格 |
| 检查维度 4 | 「深化：R05 专题：工具/供应商评估与采购…」核对：评分表含量化指标 | 是否满足「评分表含量化指标」 | 命令 `python3 tools/vendor_score.py --sheet… | 通过 / 需复核（D16-deepen-009） |
| 检查维度 5 | 「深化：R05 专题：工具/供应商评估与采购…」核对：安全/法务签字 | 是否满足「安全/法务签字」 | 命令 `python3 tools/vendor_score.py --sheet… | 通过 / 需复核（D16-deepen-009） |

## 时间窗口与预算（D16-deepen-009）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 377 token / 输出约 457 token | 按示例单价折算 USD 0.000661；种子 7057 示例：帧长 105 B、CRC16=0x9841、RSSI -57 dBm、退避 4 s、输入约 377 token/输出约 457 token（示例单价折算 USD 0.000661） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -57 dBm，帧长 105 B，CRC16=0x9841 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D16-deepen-009 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D16-deepen-009）

- **误区 1：** 把「只凭演示/口碑决策」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D16-deepen-009）。 纠正：忽略数据条款/许可（记录 D16-deepen-009）。
- **误区 2：** 未核对版本与来源就引用参数：Semtech SX1276 产品页 的适用版本/章节需与 LoRa/LoRaWAN 入网与距离排错 匹配（D16-deepen-009）。 纠正：试用无量化指标（记录 D16-deepen-009）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 忽略数据条款/许可，必须保留失败输出与 diff（D16-deepen-009）。 纠正：无退出方案被锁定（记录 D16-deepen-009）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 7057 示例：帧长 105 B、CRC16=0x9841、RSSI -57 dBm、退避 4 s、输入约 377 token/输出约 457 token（示例单价折算 USD 0.000661） 仅作口径说明，上板需仪器与环境记录（D16-deepen-009）。 纠正：EU868 频点/占空比与地区参数不匹配（记录 D16-deepen-009）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D16-deepen-009）。 纠正：AppKey/DevEUI 使用 LSB/MSB 字节序错误（记录 D16-deepen-009）。

## 交付前自查（D16-deepen-009）

- [ ] 评分表含量化指标（D16-deepen-009）
- [ ] 安全/法务签字（D16-deepen-009）
- [ ] 成本/续约条款明确（D16-deepen-009）
- [ ] 退出方案可演练（D16-deepen-009）
- [ ] OTAA 3 次内入网成功且 DevAddr 正确（D16-deepen-009）
- [ ] 连续 100 帧上报丢包 <2%（D16-deepen-009）
- [ ] 已保存 `python3 tools/vendor_score.py --sheet vendor_eval.csv` 的原始输出、退出码与版本/日期（2026-12-16）（D16-deepen-009）
- [ ] 已核对 Semtech SX1276 产品页 的适用版本/章节并标注来源（D16-deepen-009）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D16-deepen-009）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D16-deepen-009）

## 相关页面（D16-deepen-009）

- R05 基础页：[r05-009-vendor-evaluation.md](r05-009-vendor-evaluation.md)
- 同模块关联：[r05-deepen-002-pcap-data-management-audit-license.md](r05-deepen-002-pcap-data-management-audit-license.md)
- 跨模块阅读 D19：[r05-001-eval-set-design.md](../d19-evaluation-improvement/r05-001-eval-set-design.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D18）：[r05-001-checklist-wifi-provision.md](../d18-checklists-templates/r05-001-checklist-wifi-provision.md)
- 跨模块入口（D01）：[r05-001-tool-01-egress-offline.md](../d01-overview-tools/r05-001-tool-01-egress-offline.md)

## 来源与口径核对（D16-deepen-009）

以下来源用于「深化：R05 专题：工具/供应商评估与采购（LoRaWAN…」R05 口径核对（记录 D16-deepen-009），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Semtech SX1276 产品页：[https://www.semtech.com/products/wireless-rf/lora-connect/sx1276](https://www.semtech.com/products/wireless-rf/lora-connect/sx1276)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-deepen-009）
- LoRaWAN 规范 1.0.3：[https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/](https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-deepen-009）
- ESP-IDF SPI Master 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-deepen-009）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-deepen-009）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-deepen-009）
