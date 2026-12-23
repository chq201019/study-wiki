---
title: "LoRa/LoRaWAN 入网与距离排错场景下的抓包脱敏与保存"
description: "抓包文件中的凭据、MAC、IP、载荷脱敏与访问控制；结合 LoRa/LoRaWAN 入网与距离排错（STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关）给出可执行命令…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d13", "安全、隐私与合规许可", "lorawan", "topic/lorawan"]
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

# LoRa/LoRaWAN 入网与距离排错场景下的抓包脱敏与保存

「LoRa/LoRaWAN 入网与距离排错场景下的抓包脱敏与保存」不假设读者已记住手册细节，因此把对象「LoRa/LoRaWAN 入网与距离排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D13-new-002）。本页按抓包脱敏与保存组织：验收命令为 `tshark -r in.pcap -Y 'mqtt.msgtype == 1 || http.authorization'…`，通过标准为「脱敏副本 0 命中敏感模式」，核验日期 2026-12-16；算例口径种子 3338 示例：帧长 106 B、CRC16=0xBDEA、RSSI -78 dBm、退避 8 s、输入约 858 token/输出约 578 token（示例单价折算 USD 0.000951）。

## 输入与约束锚点：LoRa/LoRaWAN 入网与距离排错…（D13-new-002）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | LoRa/LoRaWAN 入网与距离排错 · 记录 D13-new-002 |
| 主题焦点 | 抓包文件中的凭据、MAC、IP、载荷脱敏与访问控制；结合 LoRa/LoRaWAN 入网与距离排错（STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) /… · 记录 D13-new-002 |
| 关键参数/锚点 | EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8… · 记录 D13-new-002 |
| 寄存器/环境/约束 | SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）… · 记录 D13-new-002 |
| 主验证命令 | `tshark -r in.pcap -Y 'mqtt.msgtype == 1 \|\| http.authorization'…` · 记录 D13-new-002 |
| 验收指标 | 脱敏副本 0 命中敏感模式 · 记录 D13-new-002 |
| 适用版本/核验日期 | STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关；核验日期：2026-12-16 · 记录 D13-new-002 |

## 参数、时序与日志速查：LoRa/LoRaWAN 入网与距离排错场景…（D13-new-002）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关 | 页面对象 LoRaWAN（D13-new-002） |
| 关键参数与范围 | EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8 symbol；发射功率典型 14 dBm（按地区规范） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 符号时间 Tsym=2^SF/BW：SF7/BW125=1.024 ms、SF12/BW125=32.768 ms；LoRaWAN RX1=1 s、RX2=2 s；JoinAccept 延迟 5 s/6 s | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | SPI SCK/MISO/MOSI/NSS、DIO0/DIO1 中断、RESET、3.3 V 去耦、ANT 50 Ω π 型匹配、TCXO 供电可选 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700' ; mosquitto_sub -h localhost -t 'application/+/device/+/event/up' -v ; journalctl -u… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) lorawan: JoinRequest DevEUI=... DevNonce=0x1A2B ; W (6500) lorawan: JoinAccept not received, retry 1 ; E (9000) sx1276: SPI read RegOpMode=0x00 (expected 0x80) | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | SX1276 模块 + STM32/ESP32 开发板 + 频谱仪/功率计 + LoRaWAN 网关（EU868/US915）+ ChirpStack | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 3338 示例：帧长 106 B、CRC16=0xBDEA、RSSI -78 dBm、退避 8 s、输入约 858 token/输出约 578 token（示例单价折算 USD 0.000951） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | sx1276；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D13-new-002 的版本、链接与复查周期 |

## 具体事实（10 项）（D13-new-002）

- **事实 1：** pcap 可能在 EAPOL/HTTP Basic/MQTT CONNECT/CoAP 中包含凭据或设备标识。（D13-new-002）
- **事实 2：** 对外共享前用 editcap/tshark 裁剪字段或脚本替换敏感值，保留协议头用于分析。（D13-new-002）
- **事实 3：** 原文件加密存储、限期保存，访问需审批并记录。（D13-new-002）
- **事实 4：** BLE 配对抓包可能含 LTK，禁止外传。（D13-new-002）
- **事实 5：** LoRa 符号时间 Tsym = 2^SF / BW：SF7 BW125 为 1.024 ms，SF12 BW125 为 32.768 ms。（D13-new-002）
- **事实 6：** SX1276 频率寄存器 RegFrf（0x06–0x08）满足 freq = Frf × 32 MHz / 2^19，例如 868.1 MHz 对应 Frf=0x6C8CCC 附近（按晶振校准）。（D13-new-002）
- **事实 7：** SX1276 RegOpMode（0x01）bit7=1 为 LoRa 模式，典型值 0x80；RegModemConfig1（0x1D）配置 BW 与 CR，RegModemConfig2（0x1E）配置 SF 与 CRC 使能。（D13-new-002）
- **事实 8：** LoRaWAN EU868 默认三个上行信道 868.1/868.3/868.5 MHz（BW125），支持 DR0(SF12)–DR5(SF7)；US915 使用 902–928 MHz，8 个下行信道 923.3–927.5 MHz。（D13-new-002）
- **事实 9：** 抓包文件中的凭据、MAC、IP、载荷脱敏与访问控制：本页采用 LoRa/LoRaWAN 入网与距离排错作为落地对象，示例值均标注条件（D13-new-002）
- **事实 10：** 种子 3338 示例：帧长 106 B、CRC16=0xBDEA、RSSI -78 dBm、退避 8 s、输入约 858 token/输出约 578 token（示例单价折算 USD 0.000951）（D13-new-002）

## 工程边界与上下文：LoRa/LoRaWAN 入网与距离排错…（D13-new-002）

D13-new-002 记录的对象为 LoRa/LoRaWAN 入网与距离排错，主验证命令 `tshark -r in.pcap -Y 'mqtt.msgtype == 1 || http.authorization'…`；本文用抓包脱敏与保存组织事实、操作与反例，种子 3338 示例：帧长 106 B、CRC16=0xBDEA、RSSI -78 dBm、退避 8 s、输入约 858 token/输出约 578 token（示例单价折算 USD 0.000951）。（记录 S3338-3520/1） 操作时先读 Semtech SX1276 产品页的版本与章节，再对照本地 `tshark -r in.pcap -Y 'mqtt.msgtype == 1 || http.authorization'…` 输出；若结果不符，回到 SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）… 检查配置差异。（记录 S3338-3520/2）

记录 D13-new-002 的关键前提：原文件加密存储、限期保存，访问需审批并记录。（D13-new-002）；对应 S3338-3520 的证据文件。在 D13-new-002 的核查（编号 S3338-3520）中，LoRa 符号时间 Tsym = 2^SF / BW：SF7 BW125 为 1.024 ms，SF12 BW125 为 32.768 ms。（D13-new-002）。现场记录要点：SX1276 RegOpMode（0x01）bit7=1 为 LoRa 模式，典型值 0x80；RegModemConfig1（0x1D）配置 BW 与 CR，RegModemConfig2（0x1E）配置 SF 与 CRC 使能（补充：见「LoRa/LoRaWAN 入网与距离排错场景下的抓包脱敏与保存」）。（D13-new-002）；填写时附上 D13-new-002 与编号 S3338-3520。

另一条可核验信息：LoRaWAN EU868 默认三个上行信道 868.1/868.3/868.5 MHz（BW125），支持 DR0(SF12)–DR5(SF7)；US915 使用 902–928 MHz，8 个下行信道 923.3–927.5 MHz。（D13-new-002）；它决定 LoRa/LoRaWAN 入网与距离排错的排错顺序与回退点（D13-new-002 / S3338-3520）（补充：见「LoRa/LoRaWAN 入网与距离排错场景下的抓包脱敏与保存」）。结合 LoRa/LoRaWAN 入网与距离排错的现场条件，种子 3338 示例：帧长 106 B、CRC16=0xBDEA、RSSI -78 dBm、退避 8 s、输入约 858 token/输出约 578 token（示例单价折算 USD 0.000951）（D13-new-002）；在 D13-new-002 中以 `tshark -r in.pcap -Y 'mqtt.msgtype == 1 || http.authorization'…` 复验并登记 S3338-3520。本页 S3338-3520 复算样例：0xBDEA（CRC16）、106 B 载荷、-78 dBm、8 s、858/578 token、USD 0.000951，记录于 D13-new-002。

事实依据来自 Semtech SX1276 产品页与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数 EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…（补充：见「LoRa/LoRaWAN 入网与距离排错场景下的抓包脱敏与保存」）。（记录 S3338-3520/3） 本页算例/预算口径：种子 3338 示例：帧长 106 B、CRC16=0xBDEA、RSSI -78 dBm、退避 8 s、输入约 858 token/输出约 578 token（示例单价折算 USD 0.000951）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S3338-3520/4）

复核 D13-new-002 时逐字确认：SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）、RegPayloadLength 0x22、RegFifo 0x00（S3338-3520）。结合抓包脱敏与保存，SX1276 模块 + STM32/ESP32 开发板 + 频谱仪/功率计 + LoRaWAN 网关（EU868/US915）+ ChirpStack；若与预期不符，按 S3338-3520 回到原始证据定位（D13-new-002）。对 D13-new-002 而言，典型故障现象：上报距离只有 200 m，这是后续判定与回归的依据（S3338-3520）。示例值核对行（D13-new-002 / S3338-3520）：106 B、CRC16=0xBDEA、-78 dBm、退避 8 s、token 858/578、费用 USD 0.000951。

本页 D13-new-002 的讨论边界限定在 LoRa/LoRaWAN 入网与距离排错：不做无关 refactor，只围绕抓包脱敏与保存收集可验证证据，种子 3338 示例：帧长 106 B、CRC16=0xBDEA、RSSI -78 dBm、退避 8 s、输入约 858 token/输出约 578 token（示例单价折算 USD 0.000951）。（记录 S3338-3520/5） 示例值核对行（D13-new-002 / S3338-3520）：106 B、CRC16=0xBDEA、-78 dBm、退避 8 s、token 858/578、费用 USD 0.000951。本页 D13-new-002 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S3338-3520/6）

在 D13-new-002 的核查（编号 S3338-3520）中，日志样例：I (1200) lorawan: JoinRequest DevEUI=... DevNonce=0x1A2B。针对抓包脱敏与保存的落地：日志样例：E (9000) sx1276: SPI read RegOpMode=0x00 (expected 0x80)；把 D13-new-002 的判定结果写入 S3338-3520。现场记录要点：BLE 配对 LTK 外泄；填写时附上 D13-new-002 与编号 S3338-3520。

## 方法要点（8 条）（D13-new-002）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `tshark -r in.pcap -Y 'mqtt.msgtype == 1 || http.authorization'…` 的退出码/摘要，再决定是否修改配置或代码。记录 D13-new-002：对象 LoRa/LoRaWAN 入网与距离排错，方法抓包脱敏与保存，验收命令 `tshark -r in.pcap -Y 'mqtt.msgtype == 1 || http.authorization'…`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 Semtech SX1276 产品页，噪声日志先裁剪并保留行号。本页输入标识 pcap-redaction，来源锚点 Semtech SX1276 产品页，算例/预算种子 3338 示例：帧长 106 B、CRC16=0xBDEA、RSSI -78 dBm、退避 8 s、输入约 858 token/输出约 578 token（示例单价折算 USD 0.000951）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 3338 示例：帧长 106 B、CRC16=0xBDEA、RSSI -78 dBm、退避 8 s、输入约 858 token/输出约 578 token（示例单价折算 USD 0.000951） 仅用于说明计算口径。核验口径 D13-new-002：EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…；寄存器/字段 SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `tshark -r in.pcap -Y 'mqtt.msgtype == 1 || http.authorization'…` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D13-new-002：先执行 `tshark -r in.pcap -Y 'mqtt.msgtype == 1 || http.authorization'…` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖脱敏副本 0 命中敏感模式与异常路径；保留 `tshark -r in.pcap -Y 'mqtt.msgtype == 1 || http.authorization'…` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D13-new-002）：脱敏副本 0 命中敏感模式；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D13-new-002）：直接把含凭据 pcap 发群/工单；次级风险脱敏只改文件名。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 3338 示例：帧长 106 B、CRC16=0xBDEA、RSSI -78 dBm、退避 8 s、输入约 858 token/输出约 578 token（示例单价折算 USD 0.000951） 记录。边界记录（D13-new-002）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D13-new-002）：下次重跑 `tshark -r in.pcap -Y 'mqtt.msgtype == 1 || http.authorization'…`，更新来源日期与遗留项清单。

## 可执行示例与模板（D13-new-002）

以下命令按 LoRa/LoRaWAN 入网与距离排错与抓包脱敏与保存的路径改写后执行，输出与版本需保存到证据目录（记录 D13-new-002）（补充：见「LoRa/LoRaWAN 入网与距离排错场景下的抓包脱敏与保存」）。

```bash
tshark -r in.pcap -Y 'mqtt.msgtype == 1 || http.authorization' -V | head -40
editcap -r in.pcap out.pcap 1-1000  # 按范围裁剪
grep -aE 'password|token|Authorization' out.pcap | head
tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'
mosquitto_sub -h localhost -t 'application/+/device/+/event/up' -v
# 证据保存与校验：种子 3338 示例：帧长 106 B、CRC16=0xBDEA、RSSI -78 dBm、退避 8 s、输入约 858 token/输出约 578 token（示例单价折算 USD 0.000951）
sha256sum evidence_D13-new-002.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D13-new-002）

```json
{
  "topic": "pcap-redaction",
  "domain": "lorawan",
  "steps": [
    "分类抓包内容敏感字段。",
    "生成脱敏副本并校验 0 命中。"
  ],
  "checks": [
    "脱敏副本 0 命中敏感模式",
    "原文件加密受限",
    "保存期限与审批"
  ],
  "source": "Semtech SX1276 产品页",
  "verified_at": "2026-12-16"
}
```

## 检查维度对照（D13-new-002）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「LoRa/LoRaWAN 入网与距离排错场景下的抓包…」核对：OTAA join 失败 | DevEUI/AppEUI/AppKey 不匹配或网关未转发 JoinRequest | 网关日志 + Wireshark udp 1700 | JoinRequest 到达 network server 且 JoinAccept 在… |
| 检查维度 2 | 「LoRa/LoRaWAN 入网与距离排错场景下的抓包…」核对：网关收不到 uplink | 频点/带宽/SF/同步字与网络不一致 | 频谱仪 + SX1276 寄存器读回 | VPN 频点误差 <±10 kHz 且 BW/SF 匹配 |
| 检查维度 3 | 「LoRa/LoRaWAN 入网与距离排错场景下的抓包…」核对：距离短 | 天线匹配差、PA 配置低或环境遮挡 | 功率计测发射功率 + RSSI/SNR | 传导功率接近配置值，室外视距达到规格 |
| 检查维度 4 | 「LoRa/LoRaWAN 入网与距离排错场景下的抓包…」核对：脱敏副本 0 命中敏感模式 | 是否满足「脱敏副本 0 命中敏感模式」 | 命令 `tshark -r in.pcap -Y 'mqtt.msgtype == 1 \|\|… | 通过 / 需复核（D13-new-002） |
| 检查维度 5 | 「LoRa/LoRaWAN 入网与距离排错场景下的抓包…」核对：原文件加密受限 | 是否满足「原文件加密受限」 | 命令 `tshark -r in.pcap -Y 'mqtt.msgtype == 1 \|\|… | 通过 / 需复核（D13-new-002） |

## 资源与成本口径（D13-new-002）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 858 token / 输出约 578 token | 按示例单价折算 USD 0.000951；种子 3338 示例：帧长 106 B、CRC16=0xBDEA、RSSI -78 dBm、退避 8 s、输入约 858 token/输出约 578 token（示例单价折算 USD 0.000951） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -78 dBm，帧长 106 B，CRC16=0xBDEA | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D13-new-002 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 常见误区（D13-new-002）

- **误区 1：** 把「直接把含凭据 pcap 发群/工单」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D13-new-002）。纠正：脱敏只改文件名（记录 D13-new-002）。
- **误区 2：** 未核对版本与来源就引用参数：Semtech SX1276 产品页的适用版本/章节需与 LoRa/LoRaWAN 入网与距离排错匹配（D13-new-002）。纠正：未设置保留期限（记录 D13-new-002）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖脱敏只改文件名，必须保留失败输出与 diff（D13-new-002）。纠正：BLE 配对 LTK 外泄（记录 D13-new-002）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 3338 示例：帧长 106 B、CRC16=0xBDEA、RSSI -78 dBm、退避 8 s、输入约 858 token/输出约 578 token（示例单价折算 USD 0.000951） 仅作口径说明，上板需仪器与环境记录（D13-new-002）。纠正：EU868 频点/占空比与地区参数不匹配（记录 D13-new-002）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D13-new-002）。纠正：AppKey/DevEUI 使用 LSB/MSB 字节序错误（记录 D13-new-002）。

## 验收检查清单（D13-new-002）

- [ ] 脱敏副本 0 命中敏感模式（D13-new-002）
- [ ] 原文件加密受限（D13-new-002）
- [ ] 保存期限与审批（D13-new-002）
- [ ] 共享记录可查（D13-new-002）
- [ ] OTAA 3 次内入网成功且 DevAddr 正确（D13-new-002）
- [ ] 连续 100 帧上报丢包 <2%（D13-new-002）
- [ ] 已保存 `tshark -r in.pcap -Y 'mqtt.msgtype == 1 || http.authorization'…` 的原始输出、退出码与版本/日期（2026-12-16…（D13-new-002）
- [ ] 已核对 Semtech SX1276 产品页的适用版本/章节并标注来源（D13-new-002）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D13-new-002）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D13-new-002）

## 参考与互链（D13-new-002）

- 配套深化页：[r05-deepen-002-pcap-redaction-mcp-perm.md](r05-deepen-002-pcap-redaction-mcp-perm.md)
- 同模块关联：[r05-003-firmware-egress-control.md](r05-003-firmware-egress-control.md)
- 跨模块阅读 D16：[r05-001-team-network-debug-spec.md](../d16-team-governance/r05-001-team-network-debug-spec.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D15）：[r05-001-fw-wifi-provision.md](../d15-embedded-hardware/r05-001-fw-wifi-provision.md)
- 跨模块入口（D18）：[r05-001-checklist-wifi-provision.md](../d18-checklists-templates/r05-001-checklist-wifi-provision.md)

## 来源与口径核对（D13-new-002）

以下来源用于「LoRa/LoRaWAN 入网与距离排错场景下的抓包脱敏与保存」 口径核对（记录 D13-new-002），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Semtech SX1276 产品页：[https://www.semtech.com/products/wireless-rf/lora-connect/sx1276](https://www.semtech.com/products/wireless-rf/lora-connect/sx1276)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-new-002）
- LoRaWAN 规范 1.0.3：[https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/](https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-new-002）
- ESP-IDF SPI Master 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-new-002）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-new-002）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-new-002）

---

**上一篇**：[密钥泄露应急分诊：BLE GATT 实战](./r05-001-secret-leak-triage.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[固件/原理图外发控制——面向以太网 PHY的操作与验收](./r05-003-firmware-egress-control.md)
