---
title: "LoRaWAN项目AI 使用政策指南"
description: "明确允许的数据、工具、模型、审批与披露要求；结合 LoRa/LoRaWAN 入网与距离排错（STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关）给出可执行命令、模板…（核验日期 2026-12-16）。"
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

# LoRaWAN项目AI 使用政策指南

「LoRaWAN项目AI 使用政策指南」不假设读者已记住手册细节，因此把对象「LoRa/LoRaWAN 入网与距离排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D16-new-005）。本页按 AI 使用政策组织：验收命令为 `python3 tools/egress_test.py --expect-blocked secret.txt`，通过标准为「数据分级与禁止项明确」，核验日期 2026-12-16；算例口径种子 6656 示例：帧长 64 B、CRC16=0xFA00、RSSI -41 dBm、退避 2 s、输入约 1376 token/输出约 536 token（示例单价折算 USD 0.001056）。

## 工程锚点表：LoRaWAN项目AI 使用政策指南（D16-new-005）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | LoRa/LoRaWAN 入网与距离排错 · 记录 D16-new-005 |
| 主题焦点 | 明确允许的数据、工具、模型、审批与披露要求；结合 LoRa/LoRaWAN 入网与距离排错（STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 /… · 记录 D16-new-005 |
| 关键参数/锚点 | EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8… · 记录 D16-new-005 |
| 寄存器/环境/约束 | SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）… · 记录 D16-new-005 |
| 主验证命令 | `python3 tools/egress_test.py --expect-blocked secret.txt` · 记录 D16-new-005 |
| 验收指标 | 数据分级与禁止项明确 · 记录 D16-new-005 |
| 适用版本/核验日期 | STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关；核验日期：2026-12-16 · 记录 D16-new-005 |

## 故障现象与参数对照：LoRaWAN项目AI 使用政策指南（D16-new-005）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关 | 页面对象 LoRaWAN（D16-new-005） |
| 关键参数与范围 | EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8 symbol；发射功率典型 14 dBm（按地区规范） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 符号时间 Tsym=2^SF/BW：SF7/BW125=1.024 ms、SF12/BW125=32.768 ms；LoRaWAN RX1=1 s、RX2=2 s；JoinAccept 延迟 5 s/6 s | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | SPI SCK/MISO/MOSI/NSS、DIO0/DIO1 中断、RESET、3.3 V 去耦、ANT 50 Ω π 型匹配、TCXO 供电可选 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700' ; mosquitto_sub -h localhost -t 'application/+/device/+/event/up' -v ; journalctl -u… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) lorawan: JoinRequest DevEUI=... DevNonce=0x1A2B ; W (6500) lorawan: JoinAccept not received, retry 1 ; E (9000) sx1276: SPI read RegOpMode=0x00 (expected 0x80) | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | SX1276 模块 + STM32/ESP32 开发板 + 频谱仪/功率计 + LoRaWAN 网关（EU868/US915）+ ChirpStack | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 6656 示例：帧长 64 B、CRC16=0xFA00、RSSI -41 dBm、退避 2 s、输入约 1376 token/输出约 536 token（示例单价折算 USD 0.001056） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | sx1276；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D16-new-005 的版本、链接与复查周期 |

## 数据与来源事实（D16-new-005）

- **事实 1：** 明确禁止输入：签名私钥、客户数据、未公开固件完整镜像、生产凭据。（D16-new-005）
- **事实 2：** 允许输入前脱敏的最小片段（日志摘要/代码片段/寄存器表），并标注 AI 生成内容需人工复核。（D16-new-005）
- **事实 3：** 工具/模型白名单与账号统一管理，禁止个人账号接入公司代码。（D16-new-005）
- **事实 4：** 违规处理与审计抽查机制，政策随法规/供应商条款更新。（D16-new-005）
- **事实 5：** LoRa 符号时间 Tsym = 2^SF / BW：SF7 BW125 为 1.024 ms，SF12 BW125 为 32.768 ms。（D16-new-005）
- **事实 6：** SX1276 频率寄存器 RegFrf（0x06–0x08）满足 freq = Frf × 32 MHz / 2^19，例如 868.1 MHz 对应 Frf=0x6C8CCC 附近（按晶振校准）。（D16-new-005）
- **事实 7：** SX1276 RegOpMode（0x01）bit7=1 为 LoRa 模式，典型值 0x80；RegModemConfig1（0x1D）配置 BW 与 CR，RegModemConfig2（0x1E）配置 SF 与 CRC 使能。（D16-new-005）
- **事实 8：** LoRaWAN EU868 默认三个上行信道 868.1/868.3/868.5 MHz（BW125），支持 DR0(SF12)–DR5(SF7)；US915 使用 902–928 MHz，8 个下行信道 923.3–927.5 MHz。（D16-new-005）
- **事实 9：** 明确允许的数据、工具、模型、审批与披露要求：本页采用 LoRa/LoRaWAN 入网与距离排错作为落地对象，示例值均标注条件（D16-new-005）
- **事实 10：** 种子 6656 示例：帧长 64 B、CRC16=0xFA00、RSSI -41 dBm、退避 2 s、输入约 1376 token/输出约 536 token（示例单价折算 USD 0.001056）（D16-new-005）

## 对象拆解与边界：LoRaWAN项目AI 使用政策指南（D16-new-005）

D16-new-005 把「LoRaWAN项目AI 使用政策指南」当作可验证工程：对象 LoRa/LoRaWAN 入网与距离排错，方法 AI 使用政策，预算口径种子 6656 示例：帧长 64 B、CRC16=0xFA00、RSSI -41 dBm、退避 2 s、输入约 1376 token/输出约 536 token（示例单价折算 USD 0.001056）（补充：见「LoRaWAN项目AI 使用政策指南」）。（记录 S6656-7206/1） 复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测。（记录 S6656-7206/2）

对 D16-new-005 的验收而言，培训与抽检测试（故意发送敏感样例被阻断）；核对通过后登记 S6656-7206。复核 D16-new-005 时逐字确认：允许输入前脱敏的最小片段（日志摘要/代码片段/寄存器表），并标注 AI 生成内容需人工复核。（D16-new-005）（S6656-7206）。把以下内容写入 D16-new-005 的复现记录：违规处理与审计抽查机制，政策随法规/供应商条款更新。（D16-new-005）（S6656-7206）。

把上述事实落到 LoRa/LoRaWAN 入网与距离排错场景：LoRa 符号时间 Tsym = 2^SF / BW：SF7 BW125 为 1.024 ms，SF12 BW125 为 32.768 ms。（D16-new-005），最终以 `python3 tools/egress_test.py --expect-blocked secret.txt` 输出复核（D16-new-005 / S6656-7206）。从风险控制角度，SX1276 RegOpMode（0x01）bit7=1 为 LoRa 模式，典型值 0x80；RegModemConfig1（0x1D）配置 BW 与 CR，RegModemConfig2（0x1E）配置 SF 与 CRC 使能。（D16-new-005）；在 D16-new-005 中把它写成失败注入或回归用例（S6656-7206）。本页 D16-new-005 的种子算例（S6656-7206）：帧长 64 B、CRC16=0xFA00、RSSI -41 dBm、退避 2 s、输入约 1376 token/输出约 536 token（USD 0.001056）。

操作时先读 Semtech SX1276 产品页的版本与章节，再对照本地 `python3 tools/egress_test.py --expect-blocked secret.txt` 输出；若结果不符，回到 SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）… 检查配置差异（补充：见「LoRaWAN项目AI 使用政策指南」）。（记录 S6656-7206/3） 记录 D16-new-005 的下一步：按 `python3 tools/egress_test.py --expect-blocked secret.txt` 复跑并保存输出；若仍失败，把政策只挂在文档无人执行写成最小反例。（记录 S6656-7206/4）

现场记录要点：明确允许的数据、工具、模型、审批与披露要求：本页采用 LoRa/LoRaWAN 入网与距离排错作为落地对象，示例值均标注条件（D16-new-005）；填写时附上 D16-new-005 与编号 S6656-7206。面向 LoRa/LoRaWAN 入网与距离排错的交叉验证：EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8 symbol；发射功率典型 14 dBm（按地区规范），与 S6656-7206 对应的日志/抓包时间窗一并归档（D16-new-005）。把以下内容写入 D16-new-005 的复现记录：符号时间 Tsym=2^SF/BW：SF7/BW125=1.024 ms、SF12/BW125=32.768 ms；LoRaWAN RX1=1 s、RX2=2 s；JoinAccept 延迟 5 s/6 s（S6656-7206）。编号 S6656-7206（D16-new-005）的算例条件：CRC16=0xFA00，帧长 64 B，信号 -41 dBm，重试退避 2 s，预算 1376+536 token（USD 0.001056）。

D16-new-005 把「LoRaWAN项目AI 使用政策指南」当作可验证工程：对象 LoRa/LoRaWAN 入网与距离排错，方法 AI 使用政策，预算口径种子 6656 示例：帧长 64 B、CRC16=0xFA00、RSSI -41 dBm、退避 2 s、输入约 1376 token/输出约 536 token（示例单价折算 USD 0.001056）（补充：见「LoRaWAN项目AI 使用政策指南」）。（记录 S6656-7206/5） 本页 D16-new-005 的种子算例（S6656-7206）：帧长 64 B、CRC16=0xFA00、RSSI -41 dBm、退避 2 s、输入约 1376 token/输出约 536 token（USD 0.001056）。验收以「数据分级与禁止项明确」为硬条件，未通过不得标记完成；遗留项写清负责人、复查日期与回退路径。（记录 S6656-7206/6）

记录 D16-new-005 的关键前提：典型故障现象：OTAA join 一直失败；对应 S6656-7206 的证据文件。针对 AI 使用政策的落地：典型故障现象：网关收不到 uplink；把 D16-new-005 的判定结果写入 S6656-7206。现场记录要点：日志样例：W (6500) lorawan: JoinAccept not received, retry 1；填写时附上 D16-new-005 与编号 S6656-7206。

## 操作要点（8 条）（D16-new-005）

1. **范围与完成定义。** 处理「LoRaWAN项目AI 使用政策指南」时先固定完成定义：以 `python3 tools/egress_test.py --expect-blocked secret.txt` 复跑并满足「数据分级与禁止项明确」，改动范围限定在 LoRa/LoRaWAN 入网与距离排错，不顺手修改无关模块。记录 D16-new-005：对象 LoRa/LoRaWAN 入网与距离排错，方法 AI 使用政策，验收命令 `python3 tools/egress_test.py --expect-blocked secret.txt`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 ai-usage-policy，来源锚点 Semtech SX1276 产品页，算例/预算种子 6656 示例：帧长 64 B、CRC16=0xFA00、RSSI -41 dBm、退避 2 s、输入约 1376 token/输出约 536 token（示例单价折算 USD 0.001056）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 6656 示例：帧长 64 B、CRC16=0xFA00、RSSI -41 dBm、退避 2 s、输入约 1376 token/输出约 536 token（示例单价折算 USD 0.001056） 仅用于说明计算口径。核验口径 D16-new-005：EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…；寄存器/字段 SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `python3 tools/egress_test.py --expect-blocked secret.txt` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D16-new-005：先执行 `python3 tools/egress_test.py --expect-blocked secret.txt` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D16-new-005）：数据分级与禁止项明确；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D16-new-005）：政策只挂在文档无人执行；次级风险个人账号绕过审计。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D16-new-005）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `python3 tools/egress_test.py --expect-blocked secret.txt` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D16-new-005）：下次重跑 `python3 tools/egress_test.py --expect-blocked secret.txt`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D16-new-005）

以下命令按 LoRa/LoRaWAN 入网与距离排错与 AI 使用政策的路径改写后执行，输出与版本需保存到证据目录（记录 D16-new-005）。

```bash
python3 tools/egress_test.py --expect-blocked secret.txt
grep -n 'allowed_models\|deny' ai_policy.yaml
python3 tools/audit_usage.py --since 2026-12-01
tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'
mosquitto_sub -h localhost -t 'application/+/device/+/event/up' -v
# 证据保存与校验：种子 6656 示例：帧长 64 B、CRC16=0xFA00、RSSI -41 dBm、退避 2 s、输入约 1376 token/输出约 536 token（示例单价折算 USD 0.001056）
sha256sum evidence_D16-new-005.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D16-new-005）

```json
{
  "topic": "ai-usage-policy",
  "domain": "lorawan",
  "steps": [
    "起草政策与数据分级表。",
    "白名单与账号/工具配置。"
  ],
  "checks": [
    "数据分级与禁止项明确",
    "白名单/阻断生效",
    "培训与抽查记录"
  ],
  "source": "Semtech SX1276 产品页",
  "verified_at": "2026-12-16"
}
```

## 核对、判定与证据矩阵（D16-new-005）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「LoRaWAN项目AI 使用政策指南」核对：OTAA join 失败 | DevEUI/AppEUI/AppKey 不匹配或网关未转发 JoinRequest | 网关日志 + Wireshark udp 1700 | JoinRequest 到达 network server 且 JoinAccept 在… |
| 检查维度 2 | 「LoRaWAN项目AI 使用政策指南」核对：网关收不到 uplink | 频点/带宽/SF/同步字与网络不一致 | 频谱仪 + SX1276 寄存器读回 | VPN 频点误差 <±10 kHz 且 BW/SF 匹配 |
| 检查维度 3 | 「LoRaWAN项目AI 使用政策指南」核对：距离短 | 天线匹配差、PA 配置低或环境遮挡 | 功率计测发射功率 + RSSI/SNR | 传导功率接近配置值，室外视距达到规格 |
| 检查维度 4 | 「LoRaWAN项目AI 使用政策指南」核对：数据分级与禁止项明确 | 是否满足「数据分级与禁止项明确」 | 命令 `python3 tools/egress_test.py… | 通过 / 需复核（D16-new-005） |
| 检查维度 5 | 「LoRaWAN项目AI 使用政策指南」核对：白名单/阻断生效 | 是否满足「白名单/阻断生效」 | 命令 `python3 tools/egress_test.py… | 通过 / 需复核（D16-new-005） |

## 预算与权限边界表（D16-new-005）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1376 token / 输出约 536 token | 按示例单价折算 USD 0.001056；种子 6656 示例：帧长 64 B、CRC16=0xFA00、RSSI -41 dBm、退避 2 s、输入约 1376 token/输出约 536 token（示例单价折算 USD 0.001056） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -41 dBm，帧长 64 B，CRC16=0xFA00 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D16-new-005 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反模式提醒（D16-new-005）

- **误区 1：** 把「政策只挂在文档无人执行」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D16-new-005）。纠正：个人账号绕过审计（记录 D16-new-005）。
- **误区 2：** 未核对版本与来源就引用参数：Semtech SX1276 产品页的适用版本/章节需与 LoRa/LoRaWAN 入网与距离排错匹配（D16-new-005）。纠正：脱敏要求模糊（记录 D16-new-005）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖个人账号绕过审计，必须保留失败输出与 diff（D16-new-005）。纠正：生成内容无复核直接上线（记录 D16-new-005）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 6656 示例：帧长 64 B、CRC16=0xFA00、RSSI -41 dBm、退避 2 s、输入约 1376 token/输出约 536 token（示例单价折算 USD 0.001056） 仅作口径说明，上板需仪器与环境记录（D16-new-005）。纠正：EU868 频点/占空比与地区参数不匹配（记录 D16-new-005）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D16-new-005）。纠正：AppKey/DevEUI 使用 LSB/MSB 字节序错误（记录 D16-new-005）。

## 验收检查清单（D16-new-005）

- [ ] 数据分级与禁止项明确（D16-new-005）
- [ ] 白名单/阻断生效（D16-new-005）
- [ ] 培训与抽查记录（D16-new-005）
- [ ] 政策版本化（D16-new-005）
- [ ] OTAA 3 次内入网成功且 DevAddr 正确（D16-new-005）
- [ ] 连续 100 帧上报丢包 <2%（D16-new-005）
- [ ] 已保存 `python3 tools/egress_test.py --expect-blocked secret.txt` 的原始输出、退出码与版本/日期（2026-12-16）（D16-new-005）
- [ ] 已核对 Semtech SX1276 产品页的适用版本/章节并标注来源（D16-new-005）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D16-new-005）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D16-new-005）

## 相关条目（D16-new-005）

- 配套深化页：[r05-deepen-005-ai-usage-policy-failure-postmortem.md](r05-deepen-005-ai-usage-policy-failure-postmortem.md)
- 同模块关联：[r05-002-pcap-data-management.md](r05-002-pcap-data-management.md)
- 跨模块阅读 D19：[r05-001-eval-set-design.md](../d19-evaluation-improvement/r05-001-eval-set-design.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D18）：[r05-001-checklist-wifi-provision.md](../d18-checklists-templates/r05-001-checklist-wifi-provision.md)
- 跨模块入口（D01）：[r05-001-tool-01-egress-offline.md](../d01-overview-tools/r05-001-tool-01-egress-offline.md)

## 引用来源与核验（D16-new-005）

以下来源用于「LoRaWAN项目AI 使用政策指南」 口径核对（记录 D16-new-005），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Semtech SX1276 产品页：[https://www.semtech.com/products/wireless-rf/lora-connect/sx1276](https://www.semtech.com/products/wireless-rf/lora-connect/sx1276)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-005）
- LoRaWAN 规范 1.0.3：[https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/](https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-005）
- ESP-IDF SPI Master 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-005）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-005）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-005）

---

**上一篇**：[专题：分支与 Worktree 协作策略（BLE GATT）](./r05-004-branch-worktree-policy.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[调试任务分派与上下文交付：以太网 PHY 实战](./r05-006-task-assignment.md)
