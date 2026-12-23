---
title: "深化：LoRa/LoRaWAN 入网与距离排错场景下的评测与质量看板——版本升级回归"
description: "版本升级回归：围绕「LoRa/LoRaWAN 入网与距离排错场景下的评测与质量看板」补充 LoRa/LoRaWAN 入网与距离排错场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d19", "评测与持续改进", "lorawan", "topic/lorawan"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d19-evaluation-improvement/r05-012-eval-dashboard.md"
sources:
  - "Semtech SX1276 产品页 · https://www.semtech.com/products/wireless-rf/lora-connect/sx1276 · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "LoRaWAN 规范 1.0.3 · https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF SPI Master 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "tcpdump 手册页 · https://www.tcpdump.org/manpages/tcpdump.1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# LoRa/LoRaWAN 入网与距离排错场景下的评测与质量看板——版本升级回归

「深化：LoRa/LoRaWAN 入网与距离排错场景下的评测与质量看板——版本升级回归」不假设读者已记住手册细节，因此把对象「LoRa/LoRaWAN 入网与距离排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D19-deepen-012）。本页按版本升级回归组织：验收命令为 `python3 tools/dashboard_export.py --since 2026-12-01 --out das…`，通过标准为「指标口径文档化」，核验日期 2026-12-16；算例口径种子 402 示例：帧长 50 B、CRC16=0x17F2、RSSI -57 dBm、退避 4 s、输入约 722 token/输出约 522 token（示例单价折算 USD 0.000843）。

## 对象、参数与验收锚点：深化：LoRa/LoRaWAN…（D19-deepen-012）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | LoRa/LoRaWAN 入网与距离排错 · 记录 D19-deepen-012 |
| 主题焦点 | 版本升级回归：围绕「LoRa/LoRaWAN 入网与距离排错场景下的评测与质量看板」补充 LoRa/LoRaWAN 入网与距离排错场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D19-deepen-012 |
| 关键参数/锚点 | EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8… · 记录 D19-deepen-012 |
| 寄存器/环境/约束 | SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）… · 记录 D19-deepen-012 |
| 主验证命令 | `python3 tools/dashboard_export.py --since 2026-12-01 --out das…` · 记录 D19-deepen-012 |
| 验收指标 | 指标口径文档化 · 记录 D19-deepen-012 |
| 适用版本/核验日期 | STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关；核验日期：2026-12-16 · 记录 D19-deepen-012 |

## 硬件/网络参数速查：深化：LoRa/LoRaWAN…（D19-deepen-012）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关 | 页面对象 LoRaWAN（D19-deepen-012） |
| 关键参数与范围 | EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8 symbol；发射功率典型 14 dBm（按地区规范） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 符号时间 Tsym=2^SF/BW：SF7/BW125=1.024 ms、SF12/BW125=32.768 ms；LoRaWAN RX1=1 s、RX2=2 s；JoinAccept 延迟 5 s/6 s | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | SPI SCK/MISO/MOSI/NSS、DIO0/DIO1 中断、RESET、3.3 V 去耦、ANT 50 Ω π 型匹配、TCXO 供电可选 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700' ; mosquitto_sub -h localhost -t 'application/+/device/+/event/up' -v ; journalctl -u… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) lorawan: JoinRequest DevEUI=... DevNonce=0x1A2B ; W (6500) lorawan: JoinAccept not received, retry 1 ; E (9000) sx1276: SPI read RegOpMode=0x00 (expected 0x80) | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | SX1276 模块 + STM32/ESP32 开发板 + 频谱仪/功率计 + LoRaWAN 网关（EU868/US915）+ ChirpStack | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 402 示例：帧长 50 B、CRC16=0x17F2、RSSI -57 dBm、退避 4 s、输入约 722 token/输出约 522 token（示例单价折算 USD 0.000843） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | sx1276；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D19-deepen-012 的版本、链接与复查周期 |

## 可核验事实清单（D19-deepen-012）

- **事实 1：** 看板展示周/月趋势、按协议/任务分层、p50/p90 与失败 Top 类别。（D19-deepen-012）
- **事实 2：** 异常阈值告警到负责人，支持点击下钻到失败样本与轨迹。（D19-deepen-012）
- **事实 3：** 数据源统一口径并每日校验完整性。（D19-deepen-012）
- **事实 4：** 看板指标定期评审，淘汰无用指标避免噪声。（D19-deepen-012）
- **事实 5：** LoRa 符号时间 Tsym = 2^SF / BW：SF7 BW125 为 1.024 ms，SF12 BW125 为 32.768 ms。（D19-deepen-012）
- **事实 6：** SX1276 频率寄存器 RegFrf（0x06–0x08）满足 freq = Frf × 32 MHz / 2^19，例如 868.1 MHz 对应 Frf=0x6C8CCC 附近（按晶振校准）。（D19-deepen-012）
- **事实 7：** SX1276 RegOpMode（0x01）bit7=1 为 LoRa 模式，典型值 0x80；RegModemConfig1（0x1D）配置 BW 与 CR，RegModemConfig2（0x1E）配置 SF 与 CRC 使能。（D19-deepen-012）
- **事实 8：** LoRaWAN EU868 默认三个上行信道 868.1/868.3/868.5 MHz（BW125），支持 DR0(SF12)–DR5(SF7)；US915 使用 902–928 MHz，8 个下行信道 923.3–927.5 MHz。（D19-deepen-012）
- **事实 9：** 搭建包含成功率、成本、延迟、失败分布与回归趋势的看板：本页采用 LoRa/LoRaWAN 入网与距离排错作为落地对象，示例值均标注条件（D19-deepen-012）
- **事实 10：** 种子 402 示例：帧长 50 B、CRC16=0x17F2、RSSI -57 dBm、退避 4 s、输入约 722 token/输出约 522 token（示例单价折算 USD 0.000843）（D19-deepen-012）

## 对象拆解与边界：深化：LoRa/LoRaWAN…（D19-deepen-012）

本页 D19-deepen-012 的讨论边界限定在 LoRa/LoRaWAN 入网与距离排错：不做无关 refactor，只围绕版本升级回归收集可验证证据，种子 402 示例：帧长 50 B、CRC16=0x17F2、RSSI -57 dBm、退避 4 s、输入约 722 token/输出约 522 token（示例单价折算 USD 0.000843）。（记录 S0402-7392/1） 如果 Semtech SX1276 产品页的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明。（记录 S0402-7392/2）

复核清单第 D19-deepen-012 项：看板指标定期评审，淘汰无用指标避免噪声。（D19-deepen-012）（编号 S0402-7392）（补充：见「深化：LoRa/LoRaWAN 入网与距离排错场景下的评测与质量看板——版本升级回归」）。在 D19-deepen-012 的核查（编号 S0402-7392）中，SX1276 频率寄存器 RegFrf（0x06–0x08）满足 freq = Frf × 32 MHz / 2^19，例如 868.1 MHz 对应 Frf=0x6C8CCC 附近（按晶振校准）。（D19-deepen-012）。复核清单第 D19-deepen-012 项：LoRaWAN EU868 默认三个上行信道 868.1/868.3/868.5 MHz（BW125），支持 DR0(SF12)–DR5(SF7)；US915 使用 902–928 MHz，8 个下行信道 923.3–927.5 MHz。（D19-deepen-012）（编号 S0402-7392）（补充：见「深化：LoRa/LoRaWAN 入网与距离排错场景下的评测与质量看板——版本升级回归」）。

面向 LoRa/LoRaWAN 入网与距离排错，搭建包含成功率、成本、延迟、失败分布与回归趋势的看板：本页采用 LoRa/LoRaWAN 入网与距离排错作为落地对象，示例值均标注条件（D19-deepen-012）；若偏差超阈值，按 D19-deepen-012 的步骤回退（S0402-7392）。针对版本升级回归的落地：EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8 symbol；发射功率典型 14 dBm（按地区规范）；把 D19-deepen-012 的判定结果写入 S0402-7392。本页 D19-deepen-012 的种子算例（S0402-7392）：帧长 50 B、CRC16=0x17F2、RSSI -57 dBm、退避 4 s、输入约 722 token/输出约 522 token（USD 0.000843）。

操作时先读 Semtech SX1276 产品页的版本与章节，再对照本地 `python3 tools/dashboard_export.py --since 2026-12-01 --out das…` 输出；若结果不符，回到 SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）… 检查配置差异（补充：见「深化：LoRa/LoRaWAN 入网与距离排错场景下的评测与质量看板——版本升级回归」）。（记录 S0402-7392/3） 验收以「指标口径文档化」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径。（记录 S0402-7392/4）

工作底稿里应保留这一条：符号时间 Tsym=2^SF/BW：SF7/BW125=1.024 ms、SF12/BW125=32.768 ms；LoRaWAN RX1=1 s、RX2=2 s；JoinAccept 延迟 5 s/6 s（D19-deepen-012 / S0402-7392）。面向 LoRa/LoRaWAN 入网与距离排错，典型故障现象：OTAA join 一直失败；若偏差超阈值，按 D19-deepen-012 的步骤回退（S0402-7392）。将典型故障现象：网关收不到 uplink 列为 D19-deepen-012 的必填证据（编号 S0402-7392）。记录 D19-deepen-012/S0402-7392 的示例参数：50 B 帧、0x17F2 校验、-57 dBm、4 s 退避、722/522 token（USD 0.000843）。

D19-deepen-012 记录的对象为 LoRa/LoRaWAN 入网与距离排错，主验证命令 `python3 tools/dashboard_export.py --since 2026-12-01 --out das…`；本文用版本升级回归组织事实、操作与反例，种子 402 示例：帧长 50 B、CRC16=0x17F2、RSSI -57 dBm、退避 4 s、输入约 722 token/输出约 522 token（示例单价折算 USD 0.000843）。（记录 S0402-7392/5） 本页 D19-deepen-012 的种子算例（S0402-7392）：帧长 50 B、CRC16=0x17F2、RSSI -57 dBm、退避 4 s、输入约 722 token/输出约 522 token（USD 0.000843）。归档时保留成功路径、失败尝试与最终 diff；下次遇到同类 LoRa/LoRaWAN 入网与距离排错故障先读本页清单避免重复踩坑（补充：见「深化：LoRa/LoRaWAN 入网与距离排错场景下的评测与质量看板——版本升级回归」）。（记录 S0402-7392/6）

现场记录要点：日志样例：W (6500) lorawan: JoinAccept not received, retry 1；填写时附上 D19-deepen-012 与编号 S0402-7392。面向 LoRa/LoRaWAN 入网与距离排错的交叉验证：接入评测/调用/CI 数据，与 S0402-7392 对应的日志/抓包时间窗一并归档（D19-deepen-012）。工作底稿里应保留这一条：异常阈值告警到负责人，支持点击下钻到失败样本与轨迹。（D19-deepen-012）（D19-deepen-012 / S0402-7392）。

## 实践要点速览（8 条）（D19-deepen-012）

1. **范围与完成定义。** 处理「深化：LoRa/LoRaWAN 入网与距离排错场景下的评测与质量看板——版本升级回归」时先固定完成定义：以 `python3 tools/dashboard_export.py --since 2026-12-01 --out das…` 复跑并满足「指标口径文档化」，改动范围限定在 LoRa/LoRaWAN 入网与距离排错，不顺手修改无关模块。记录 D19-deepen-012：对象 LoRa/LoRaWAN 入网与距离排错，方法版本升级回归，验收命令 `python3 tools/dashboard_export.py --since 2026-12-01 --out das…`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 eval-dashboard-upgrade-regression，来源锚点 Semtech SX1276 产品页，算例/预算种子 402 示例：帧长 50 B、CRC16=0x17F2、RSSI -57 dBm、退避 4 s、输入约 722 token/输出约 522 token（示例单价折算 USD 0.000843）。
3. **事实参数与口径。** 引用官方来源 Semtech SX1276 产品页时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D19-deepen-012：EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…；寄存器/字段 SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D19-deepen-012：先执行 `python3 tools/dashboard_export.py --since 2026-12-01 --out das…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖指标口径文档化与异常路径；保留 `python3 tools/dashboard_export.py --since 2026-12-01 --out das…` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D19-deepen-012）：指标口径文档化；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D19-deepen-012）：指标口径不一致；次级风险看板无下钻无法定位。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D19-deepen-012）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `python3 tools/dashboard_export.py --since 2026-12-01 --out das…` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D19-deepen-012）：下次重跑 `python3 tools/dashboard_export.py --since 2026-12-01 --out das…`，更新来源日期与遗留项清单。

## 复现脚本与模块模板（D19-deepen-012）

以下命令按 LoRa/LoRaWAN 入网与距离排错与版本升级回归的路径改写后执行，输出与版本需保存到证据目录（记录 D19-deepen-012）（补充：见「深化：LoRa/LoRaWAN 入网与距离排错场景下的评测与质量看板——版本升级回归」）。

```bash
python3 tools/dashboard_export.py --since 2026-12-01 --out dashboard.json
python3 tools/metrics_check.py --completeness
python3 tools/alert_config_check.py
tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'
mosquitto_sub -h localhost -t 'application/+/device/+/event/up' -v
# 证据保存与校验：种子 402 示例：帧长 50 B、CRC16=0x17F2、RSSI -57 dBm、退避 4 s、输入约 722 token/输出约 522 token（示例单价折算 USD 0.000843）
sha256sum evidence_D19-deepen-012.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D19-deepen-012）

```json
{
  "topic": "eval-dashboard",
  "domain": "lorawan",
  "steps": [
    "定义看板布局与指标口径。",
    "接入评测/调用/CI 数据。"
  ],
  "checks": [
    "指标口径文档化",
    "下钻到样本/轨迹",
    "告警阈值/负责人明确"
  ],
  "source": "Semtech SX1276 产品页",
  "verified_at": "2026-12-16"
}
```

## 检查维度对照（D19-deepen-012）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：LoRa/LoRaWAN 入网与距离排错场景下…」核对：OTAA join 失败 | DevEUI/AppEUI/AppKey 不匹配或网关未转发 JoinRequest | 网关日志 + Wireshark udp 1700 | JoinRequest 到达 network server 且 JoinAccept 在… |
| 检查维度 2 | 「深化：LoRa/LoRaWAN 入网与距离排错场景下…」核对：网关收不到 uplink | 频点/带宽/SF/同步字与网络不一致 | 频谱仪 + SX1276 寄存器读回 | VPN 频点误差 <±10 kHz 且 BW/SF 匹配 |
| 检查维度 3 | 「深化：LoRa/LoRaWAN 入网与距离排错场景下…」核对：距离短 | 天线匹配差、PA 配置低或环境遮挡 | 功率计测发射功率 + RSSI/SNR | 传导功率接近配置值，室外视距达到规格 |
| 检查维度 4 | 「深化：LoRa/LoRaWAN 入网与距离排错场景下…」核对：指标口径文档化 | 是否满足「指标口径文档化」 | 命令 `python3 tools/dashboard_export.py --since… | 通过 / 需复核（D19-deepen-012） |
| 检查维度 5 | 「深化：LoRa/LoRaWAN 入网与距离排错场景下…」核对：下钻到样本/轨迹 | 是否满足「下钻到样本/轨迹」 | 命令 `python3 tools/dashboard_export.py --since… | 通过 / 需复核（D19-deepen-012） |

## 资源与成本口径（D19-deepen-012）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 722 token / 输出约 522 token | 按示例单价折算 USD 0.000843；种子 402 示例：帧长 50 B、CRC16=0x17F2、RSSI -57 dBm、退避 4 s、输入约 722 token/输出约 522 token（示例单价折算 USD 0.000843） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -57 dBm，帧长 50 B，CRC16=0x17F2 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D19-deepen-012 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 常见误区（D19-deepen-012）

- **误区 1：** 把「指标口径不一致」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D19-deepen-012）。纠正：看板无下钻无法定位（记录 D19-deepen-012）。
- **误区 2：** 未核对版本与来源就引用参数：Semtech SX1276 产品页的适用版本/章节需与 LoRa/LoRaWAN 入网与距离排错匹配（D19-deepen-012）。纠正：告警过多疲劳（记录 D19-deepen-012）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖看板无下钻无法定位，必须保留失败输出与 diff（D19-deepen-012）。纠正：数据缺失未发现（记录 D19-deepen-012）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 402 示例：帧长 50 B、CRC16=0x17F2、RSSI -57 dBm、退避 4 s、输入约 722 token/输出约 522 token（示例单价折算 USD 0.000843） 仅作口径说明，上板需仪器与环境记录（D19-deepen-012）。纠正：EU868 频点/占空比与地区参数不匹配（记录 D19-deepen-012）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D19-deepen-012）。纠正：AppKey/DevEUI 使用 LSB/MSB 字节序错误（记录 D19-deepen-012）。

## 交付前自查（D19-deepen-012）

- [ ] 指标口径文档化（D19-deepen-012）
- [ ] 下钻到样本/轨迹（D19-deepen-012）
- [ ] 告警阈值/负责人明确（D19-deepen-012）
- [ ] 每日数据完整性校验（D19-deepen-012）
- [ ] OTAA 3 次内入网成功且 DevAddr 正确（D19-deepen-012）
- [ ] 连续 100 帧上报丢包 <2%（D19-deepen-012）
- [ ] 已保存 `python3 tools/dashboard_export.py --since 2026-12-01 --out das…` 的原始输出、退出码与版本/日期（2026-12-16…（D19-deepen-012）
- [ ] 已核对 Semtech SX1276 产品页的适用版本/章节并标注来源（D19-deepen-012）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D19-deepen-012）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D19-deepen-012）

## 延伸阅读（D19-deepen-012）

- 基础页：[r05-012-eval-dashboard.md](r05-012-eval-dashboard.md)
- 同模块关联：[r05-deepen-005-eval-tool-compare-handoff.md](r05-deepen-005-eval-tool-compare-handoff.md)
- 跨模块阅读 D02：[r05-001-task-brief-wifi-provision.md](../d02-context-prompting/r05-001-task-brief-wifi-provision.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D01）：[r05-001-tool-01-egress-offline.md](../d01-overview-tools/r05-001-tool-01-egress-offline.md)
- 跨模块入口（D04）：[r05-001-tool-01-config-rule.md](../d04-editor-cli-agents/r05-001-tool-01-config-rule.md)

## 引用来源与核验（D19-deepen-012）

以下来源用于「深化：LoRa/LoRaWAN 入网与距离排错场景下的评测与质量…」 口径核对（记录 D19-deepen-012），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Semtech SX1276 产品页：[https://www.semtech.com/products/wireless-rf/lora-connect/sx1276](https://www.semtech.com/products/wireless-rf/lora-connect/sx1276)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-012）
- LoRaWAN 规范 1.0.3：[https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/](https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-012）
- ESP-IDF SPI Master 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-012）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-012）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D19-deepen-012）

---

**上一篇**：[A/B 实验与灰度：BLE GATT 实战——审计证据、合规与许可](./r05-deepen-011-eval-ab-experiment-audit-license.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[评测与持续改进：评测任务集设计](./r06-001-eval-set-design.md)
