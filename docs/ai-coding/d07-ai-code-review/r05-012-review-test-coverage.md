---
title: "LoRa/LoRaWAN 入网与距离排错场景下的网络边界测试覆盖审查"
description: "审查单元/集成/弱网/协议抓包测试是否覆盖关键边界与回归；结合 LoRa/LoRaWAN 入网与距离排错（STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d07", "AI 辅助代码审查", "lorawan", "topic/lorawan"]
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

# LoRa/LoRaWAN 入网与距离排错场景下的网络边界测试覆盖审查

「LoRa/LoRaWAN 入网与距离排错场景下的网络边界测试覆盖审查」不假设读者已记住手册细节，因此把对象「LoRa/LoRaWAN 入网与距离排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D07-new-012）。本页按网络边界测试覆盖审查组织：验收命令为 `pytest -q --cov=src --cov-report=term-missing`，通过标准为「边界/错误分支覆盖达标」，核验日期 2026-12-16；算例口径种子 8227 示例：帧长 75 B、CRC16=0xC333、RSSI -72 dBm、退避 4 s、输入约 1547 token/输出约 187 token（示例单价折算 USD 0.000688）。

## 本页信息卡：LoRa/LoRaWAN 入网与距离排错…（D07-new-012）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | LoRa/LoRaWAN 入网与距离排错 · 记录 D07-new-012 |
| 主题焦点 | 审查单元/集成/弱网/协议抓包测试是否覆盖关键边界与回归；结合 LoRa/LoRaWAN 入网与距离排错（STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) /… · 记录 D07-new-012 |
| 关键参数/锚点 | EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8… · 记录 D07-new-012 |
| 寄存器/环境/约束 | SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）… · 记录 D07-new-012 |
| 主验证命令 | `pytest -q --cov=src --cov-report=term-missing` · 记录 D07-new-012 |
| 验收指标 | 边界/错误分支覆盖达标 · 记录 D07-new-012 |
| 适用版本/核验日期 | STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关；核验日期：2026-12-16 · 记录 D07-new-012 |

## 参数、时序与日志速查：LoRa/LoRaWAN 入网与距离排错场景…（D07-new-012）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关 | 页面对象 LoRaWAN（D07-new-012） |
| 关键参数与范围 | EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8 symbol；发射功率典型 14 dBm（按地区规范） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 符号时间 Tsym=2^SF/BW：SF7/BW125=1.024 ms、SF12/BW125=32.768 ms；LoRaWAN RX1=1 s、RX2=2 s；JoinAccept 延迟 5 s/6 s | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | SPI SCK/MISO/MOSI/NSS、DIO0/DIO1 中断、RESET、3.3 V 去耦、ANT 50 Ω π 型匹配、TCXO 供电可选 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700' ; mosquitto_sub -h localhost -t 'application/+/device/+/event/up' -v ; journalctl -u… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) lorawan: JoinRequest DevEUI=... DevNonce=0x1A2B ; W (6500) lorawan: JoinAccept not received, retry 1 ; E (9000) sx1276: SPI read RegOpMode=0x00 (expected 0x80) | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | SX1276 模块 + STM32/ESP32 开发板 + 频谱仪/功率计 + LoRaWAN 网关（EU868/US915）+ ChirpStack | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 8227 示例：帧长 75 B、CRC16=0xC333、RSSI -72 dBm、退避 4 s、输入约 1547 token/输出约 187 token（示例单价折算 USD 0.000688） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | sx1276；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D07-new-012 的版本、链接与复查周期 |

## 数据与来源事实（D07-new-012）

- **事实 1：** 检查测试覆盖：正常流、边界（最大长度/0 长度/非法魔数）、异常（断连/超时/证书错）、弱网（5% 丢包/200 ms）。（D07-new-012）
- **事实 2：** 协议解析器应有表驱动单测，覆盖分片、粘包、重复/乱序与编码边界。（D07-new-012）
- **事实 3：** 关键业务应有集成回放：固定 pcap/字节序列回放断言解析与状态。（D07-new-012）
- **事实 4：** 统计行/分支覆盖率不够，需看关键状态机与错误分支是否被执行。（D07-new-012）
- **事实 5：** LoRa 符号时间 Tsym = 2^SF / BW：SF7 BW125 为 1.024 ms，SF12 BW125 为 32.768 ms。（D07-new-012）
- **事实 6：** SX1276 频率寄存器 RegFrf（0x06–0x08）满足 freq = Frf × 32 MHz / 2^19，例如 868.1 MHz 对应 Frf=0x6C8CCC 附近（按晶振校准）。（D07-new-012）
- **事实 7：** SX1276 RegOpMode（0x01）bit7=1 为 LoRa 模式，典型值 0x80；RegModemConfig1（0x1D）配置 BW 与 CR，RegModemConfig2（0x1E）配置 SF 与 CRC 使能。（D07-new-012）
- **事实 8：** LoRaWAN EU868 默认三个上行信道 868.1/868.3/868.5 MHz（BW125），支持 DR0(SF12)–DR5(SF7)；US915 使用 902–928 MHz，8 个下行信道 923.3–927.5 MHz。（D07-new-012）
- **事实 9：** 审查单元/集成/弱网/协议抓包测试是否覆盖关键边界与回归：本页采用 LoRa/LoRaWAN 入网与距离排错作为落地对象，示例值均标注条件（D07-new-012）
- **事实 10：** 种子 8227 示例：帧长 75 B、CRC16=0xC333、RSSI -72 dBm、退避 4 s、输入约 1547 token/输出约 187 token（示例单价折算 USD 0.000688）（D07-new-012）

## 适用场景与风险边界：LoRa/LoRaWAN 入网与距离排错…（D07-new-012）

D07-new-012 记录的对象为 LoRa/LoRaWAN 入网与距离排错，主验证命令 `pytest -q --cov=src --cov-report=term-missing`；本文用网络边界测试覆盖审查组织事实、操作与反例，种子 8227 示例：帧长 75 B、CRC16=0xC333、RSSI -72 dBm、退避 4 s、输入约 1547 token/输出约 187 token（示例单价折算 USD 0.000688）。（记录 S8227-1228/1） 把正常与异常现象都转为可判定条目，并保存到 LoRa/LoRaWAN 入网与距离排错的证据目录；参数 EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…。（记录 S8227-1228/2）

检查 D07-new-012 时不要漏掉：SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）、RegPayloadLength 0x22、RegFifo 0x00；把它对应到编号 S8227-1228 的命令输出。围绕 D07-new-012，SX1276 模块 + STM32/ESP32 开发板 + 频谱仪/功率计 + LoRaWAN 网关（EU868/US915）+ ChirpStack；该条对应记录编号 S8227-1228。复核清单第 D07-new-012 项：典型故障现象：上报距离只有 200 m（编号 S8227-1228）。

面向 LoRa/LoRaWAN 入网与距离排错，典型故障现象：网关收不到 uplink；若偏差超阈值，按 D07-new-012 的步骤回退（S8227-1228）。结合网络边界测试覆盖审查，日志样例：W (6500) lorawan: JoinAccept not received, retry 1；若与预期不符，按 S8227-1228 回到原始证据定位（D07-new-012）。编号 S8227-1228（D07-new-012）的算例条件：CRC16=0xC333，帧长 75 B，信号 -72 dBm，重试退避 4 s，预算 1547+187 token（USD 0.000688）。

操作时先读 Semtech SX1276 产品页的版本与章节，再对照本地 `pytest -q --cov=src --cov-report=term-missing` 输出；若结果不符，回到 SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）… 检查配置差异（补充：见「LoRa/LoRaWAN 入网与距离排错场景下的网络边界测试覆盖审查」）。（记录 S8227-1228/3） 记录 D07-new-012 的下一步：按 `pytest -q --cov=src --cov-report=term-missing` 复跑并保存输出；若仍失败，把只测成功路径写成最小反例。（记录 S8227-1228/4）

工作底稿里应保留这一条：mock 过度导致真实协议行为未测（D07-new-012 / S8227-1228）。从 LoRa/LoRaWAN 入网与距离排错的观测点出发，修 bug 未补回归用例；D07-new-012 的复跑结果记入 S8227-1228。现场记录要点：补边界/异常/弱网用例并在 CI 运行；填写时附上 D07-new-012 与编号 S8227-1228。记录 D07-new-012/S8227-1228 的示例参数：75 B 帧、0xC333 校验、-72 dBm、4 s 退避、1547/187 token（USD 0.000688）。

D07-new-012 把「LoRa/LoRaWAN 入网与距离排错场景下的网络边界测试覆盖审查」当作可验证工程：对象 LoRa/LoRaWAN 入网与距离排错，方法网络边界测试覆盖审查，预算口径种子 8227 示例：帧长 75 B、CRC16=0xC333、RSSI -72 dBm、退避 4 s、输入约 1547 token/输出约 187 token（示例单价折算 USD 0.000688）。（记录 S8227-1228/5） 示例值核对行（D07-new-012 / S8227-1228）：75 B、CRC16=0xC333、-72 dBm、退避 4 s、token 1547/187、费用 USD 0.000688。本页 D07-new-012 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S8227-1228/6）

在 D07-new-012 的证据表中补一行：检查测试覆盖：正常流、边界（最大长度/0 长度/非法魔数）、异常（断连/超时/证书错）、弱网（5% 丢包/200 ms）。（D07-new-012）（编号 S8227-1228）（补充：见「LoRa/LoRaWAN 入网与距离排错场景下的网络边界测试覆盖审查」）。从 LoRa/LoRaWAN 入网与距离排错的观测点出发，关键业务应有集成回放：固定 pcap/字节序列回放断言解析与状态。（D07-new-012）；D07-new-012 的复跑结果记入 S8227-1228。复核清单第 D07-new-012 项：LoRa 符号时间 Tsym = 2^SF / BW：SF7 BW125 为 1.024 ms，SF12 BW125 为 32.768 ms。（D07-new-012）（编号 S8227-1228）（补充：见「LoRa/LoRaWAN 入网与距离排错场景下的网络边界测试覆盖审查」）。

## 关键要点（8 条）（D07-new-012）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `pytest -q --cov=src --cov-report=term-missing` 的退出码/摘要，再决定是否修改配置或代码。记录 D07-new-012：对象 LoRa/LoRaWAN 入网与距离排错，方法网络边界测试覆盖审查，验收命令 `pytest -q --cov=src --cov-report=term-missing`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 Semtech SX1276 产品页，噪声日志先裁剪并保留行号。本页输入标识 review-test-coverage，来源锚点 Semtech SX1276 产品页，算例/预算种子 8227 示例：帧长 75 B、CRC16=0xC333、RSSI -72 dBm、退避 4 s、输入约 1547 token/输出约 187 token（示例单价折算 USD 0.000688）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 8227 示例：帧长 75 B、CRC16=0xC333、RSSI -72 dBm、退避 4 s、输入约 1547 token/输出约 187 token（示例单价折算 USD 0.000688） 仅用于说明计算口径。核验口径 D07-new-012：EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…；寄存器/字段 SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D07-new-012：先执行 `pytest -q --cov=src --cov-report=term-missing` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D07-new-012）：边界/错误分支覆盖达标；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D07-new-012）：只测成功路径；次级风险 mock 过度导致真实协议行为未测。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D07-new-012）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `pytest -q --cov=src --cov-report=term-missing` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D07-new-012）：下次重跑 `pytest -q --cov=src --cov-report=term-missing`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D07-new-012）

以下命令按 LoRa/LoRaWAN 入网与距离排错与网络边界测试覆盖审查的路径改写后执行，输出与版本需保存到证据目录（记录 D07-new-012）。

```bash
pytest -q --cov=src --cov-report=term-missing
ctest --output-on-failure
idf.py -T <target> build  # 主机单测可用 linux target
tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'
mosquitto_sub -h localhost -t 'application/+/device/+/event/up' -v
# 证据保存与校验：种子 8227 示例：帧长 75 B、CRC16=0xC333、RSSI -72 dBm、退避 4 s、输入约 1547 token/输出约 187 token（示例单价折算 USD 0.000688）
sha256sum evidence_D07-new-012.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D07-new-012）

```json
{
  "topic": "review-test-coverage",
  "domain": "lorawan",
  "steps": [
    "列出关键模块与未覆盖分支。",
    "补边界/异常/弱网用例并在 CI 运行。"
  ],
  "checks": [
    "边界/错误分支覆盖达标",
    "pcap 回放回归存在",
    "弱网自动化可跑"
  ],
  "source": "Semtech SX1276 产品页",
  "verified_at": "2026-12-16"
}
```

## 风险与证据矩阵（D07-new-012）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「LoRa/LoRaWAN 入网与距离排错场景下的网络…」核对：OTAA join 失败 | DevEUI/AppEUI/AppKey 不匹配或网关未转发 JoinRequest | 网关日志 + Wireshark udp 1700 | JoinRequest 到达 network server 且 JoinAccept 在… |
| 检查维度 2 | 「LoRa/LoRaWAN 入网与距离排错场景下的网络…」核对：网关收不到 uplink | 频点/带宽/SF/同步字与网络不一致 | 频谱仪 + SX1276 寄存器读回 | VPN 频点误差 <±10 kHz 且 BW/SF 匹配 |
| 检查维度 3 | 「LoRa/LoRaWAN 入网与距离排错场景下的网络…」核对：距离短 | 天线匹配差、PA 配置低或环境遮挡 | 功率计测发射功率 + RSSI/SNR | 传导功率接近配置值，室外视距达到规格 |
| 检查维度 4 | 「LoRa/LoRaWAN 入网与距离排错场景下的网络…」核对：边界/错误分支覆盖达标 | 是否满足「边界/错误分支覆盖达标」 | 命令 `pytest -q --cov=src --cov-report=term-missin… | 通过 / 需复核（D07-new-012） |
| 检查维度 5 | 「LoRa/LoRaWAN 入网与距离排错场景下的网络…」核对：pcap 回放回归存在 | 是否满足「pcap 回放回归存在」 | 命令 `pytest -q --cov=src --cov-report=term-missin… | 通过 / 需复核（D07-new-012） |

## token/重试预算表（D07-new-012）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1547 token / 输出约 187 token | 按示例单价折算 USD 0.000688；种子 8227 示例：帧长 75 B、CRC16=0xC333、RSSI -72 dBm、退避 4 s、输入约 1547 token/输出约 187 token（示例单价折算 USD 0.000688） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -72 dBm，帧长 75 B，CRC16=0xC333 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D07-new-012 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D07-new-012）

- **误区 1：** 把「只测成功路径」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D07-new-012）。纠正：mock 过度导致真实协议行为未测（记录 D07-new-012）。
- **误区 2：** 未核对版本与来源就引用参数：Semtech SX1276 产品页的适用版本/章节需与 LoRa/LoRaWAN 入网与距离排错匹配（D07-new-012）。纠正：flaky 测试被重试掩盖（记录 D07-new-012）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 mock 过度导致真实协议行为未测，必须保留失败输出与 diff（D07-new-012）。纠正：修 bug 未补回归用例（记录 D07-new-012）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 8227 示例：帧长 75 B、CRC16=0xC333、RSSI -72 dBm、退避 4 s、输入约 1547 token/输出约 187 token（示例单价折算 USD 0.000688） 仅作口径说明，上板需仪器与环境记录（D07-new-012）。纠正：EU868 频点/占空比与地区参数不匹配（记录 D07-new-012）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D07-new-012）。纠正：AppKey/DevEUI 使用 LSB/MSB 字节序错误（记录 D07-new-012）。

## 验收核对表（D07-new-012）

- [ ] 边界/错误分支覆盖达标（D07-new-012）
- [ ] pcap 回放回归存在（D07-new-012）
- [ ] 弱网自动化可跑（D07-new-012）
- [ ] 回归用例随修复提交（D07-new-012）
- [ ] OTAA 3 次内入网成功且 DevAddr 正确（D07-new-012）
- [ ] 连续 100 帧上报丢包 <2%（D07-new-012）
- [ ] 已保存 `pytest -q --cov=src --cov-report=term-missing` 的原始输出、退出码与版本/日期（2026-12-16）（D07-new-012）
- [ ] 已核对 Semtech SX1276 产品页的适用版本/章节并标注来源（D07-new-012）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D07-new-012）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D07-new-012）

## 参考与互链（D07-new-012）

- 同模块关联：[r05-008-review-ota-signature.md](r05-008-review-ota-signature.md)
- 跨模块阅读 D10：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D09）：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)
- 跨模块入口（D12）：[r05-001-token-metering-mqtt.md](../d12-cost-quota/r05-001-token-metering-mqtt.md)

## 来源与访问日期（D07-new-012）

以下来源用于「LoRa/LoRaWAN 入网与距离排错场景下的网络边界测试覆盖…」 口径核对（记录 D07-new-012），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Semtech SX1276 产品页：[https://www.semtech.com/products/wireless-rf/lora-connect/sx1276](https://www.semtech.com/products/wireless-rf/lora-connect/sx1276)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-012）
- LoRaWAN 规范 1.0.3：[https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/](https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-012）
- ESP-IDF SPI Master 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-012）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-012）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-012）

---

**上一篇**：[错误码/重试/降级审查：BLE GATT 实战](./r05-011-review-error-handling.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[大 diff 拆分与审查清单流程——面向以太网 PHY的操作与验收](./r05-013-review-diff-workflow.md)
