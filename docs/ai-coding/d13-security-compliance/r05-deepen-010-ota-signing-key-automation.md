---
title: "深化：LoRaWAN项目OTA 签名密钥管理指南——自动化脚本与批处理"
description: "自动化脚本与批处理：围绕「LoRaWAN项目OTA 签名密钥管理指南」补充 LoRa/LoRaWAN 入网与距离排错场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d13", "安全、隐私与合规许可", "lorawan", "topic/lorawan"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d13-security-compliance/r05-010-ota-signing-key.md"
sources:
  - "Semtech SX1276 产品页 · https://www.semtech.com/products/wireless-rf/lora-connect/sx1276 · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "LoRaWAN 规范 1.0.3 · https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF SPI Master 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "tcpdump 手册页 · https://www.tcpdump.org/manpages/tcpdump.1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# LoRaWAN项目OTA 签名密钥管理指南——自动化脚本与批处理

「深化：LoRaWAN项目OTA 签名密钥管理指南——自动化脚本与批处理」不假设读者已记住手册细节，因此把对象「LoRa/LoRaWAN 入网与距离排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D13-deepen-010）。本页按自动化脚本与批处理组织：验收命令为 `openssl dgst -sha256 -verify pub.pem -signature app.sig app.bin`，通过标准为「私钥不在仓库/CI 明文」，核验日期 2026-12-16；算例口径种子 4127 示例：帧长 55 B、CRC16=0xCC6F、RSSI -42 dBm、退避 4 s、输入约 1647 token/输出约 407 token（示例单价折算 USD 0.000983）。

## 输入与约束锚点：深化：LoRaWAN项目OTA…（D13-deepen-010）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | LoRa/LoRaWAN 入网与距离排错 · 记录 D13-deepen-010 |
| 主题焦点 | 自动化脚本与批处理：围绕「LoRaWAN项目OTA 签名密钥管理指南」补充 LoRa/LoRaWAN 入网与距离排错场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D13-deepen-010 |
| 关键参数/锚点 | EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8… · 记录 D13-deepen-010 |
| 寄存器/环境/约束 | SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）… · 记录 D13-deepen-010 |
| 主验证命令 | `openssl dgst -sha256 -verify pub.pem -signature app.sig app.bin` · 记录 D13-deepen-010 |
| 验收指标 | 私钥不在仓库/CI 明文 · 记录 D13-deepen-010 |
| 适用版本/核验日期 | STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关；核验日期：2026-12-16 · 记录 D13-deepen-010 |

## 协议字段与现象速查：深化：LoRaWAN项目OTA…（D13-deepen-010）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关 | 页面对象 LoRaWAN（D13-deepen-010） |
| 关键参数与范围 | EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8 symbol；发射功率典型 14 dBm（按地区规范） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 符号时间 Tsym=2^SF/BW：SF7/BW125=1.024 ms、SF12/BW125=32.768 ms；LoRaWAN RX1=1 s、RX2=2 s；JoinAccept 延迟 5 s/6 s | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | SPI SCK/MISO/MOSI/NSS、DIO0/DIO1 中断、RESET、3.3 V 去耦、ANT 50 Ω π 型匹配、TCXO 供电可选 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700' ; mosquitto_sub -h localhost -t 'application/+/device/+/event/up' -v ; journalctl -u… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) lorawan: JoinRequest DevEUI=... DevNonce=0x1A2B ; W (6500) lorawan: JoinAccept not received, retry 1 ; E (9000) sx1276: SPI read RegOpMode=0x00 (expected 0x80) | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | SX1276 模块 + STM32/ESP32 开发板 + 频谱仪/功率计 + LoRaWAN 网关（EU868/US915）+ ChirpStack | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 4127 示例：帧长 55 B、CRC16=0xCC6F、RSSI -42 dBm、退避 4 s、输入约 1647 token/输出约 407 token（示例单价折算 USD 0.000983） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | sx1276；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D13-deepen-010 的版本、链接与复查周期 |

## 10 条具体事实（D13-deepen-010）

- **事实 1：** 签名私钥不进入源码仓库、CI 明文变量或开发机共享目录；使用 HSM/离线签名机。（D13-deepen-010）
- **事实 2：** 签名与构建分离：构建产出待签镜像，签名后校验签名并生成 SBOM/版本记录。（D13-deepen-010）
- **事实 3：** 访问需双人审批与审计，密钥轮换有预案（安全启动 v2 多公钥槽位/吊销）。（D13-deepen-010）
- **事实 4：** 禁止在调试固件与量产固件共用密钥。（D13-deepen-010）
- **事实 5：** LoRa 符号时间 Tsym = 2^SF / BW：SF7 BW125 为 1.024 ms，SF12 BW125 为 32.768 ms。（D13-deepen-010）
- **事实 6：** SX1276 频率寄存器 RegFrf（0x06–0x08）满足 freq = Frf × 32 MHz / 2^19，例如 868.1 MHz 对应 Frf=0x6C8CCC 附近（按晶振校准）。（D13-deepen-010）
- **事实 7：** SX1276 RegOpMode（0x01）bit7=1 为 LoRa 模式，典型值 0x80；RegModemConfig1（0x1D）配置 BW 与 CR，RegModemConfig2（0x1E）配置 SF 与 CRC 使能。（D13-deepen-010）
- **事实 8：** LoRaWAN EU868 默认三个上行信道 868.1/868.3/868.5 MHz（BW125），支持 DR0(SF12)–DR5(SF7)；US915 使用 902–928 MHz，8 个下行信道 923.3–927.5 MHz。（D13-deepen-010）
- **事实 9：** 保护 OTA/安全启动签名私钥，分离构建与签名环境：本页采用 LoRa/LoRaWAN 入网与距离排错作为落地对象，示例值均标注条件（D13-deepen-010）
- **事实 10：** 种子 4127 示例：帧长 55 B、CRC16=0xCC6F、RSSI -42 dBm、退避 4 s、输入约 1647 token/输出约 407 token（示例单价折算 USD 0.000983）（D13-deepen-010）

## 场景说明与限制条件：深化：LoRaWAN项目OTA…（D13-deepen-010）

「深化：LoRaWAN项目OTA 签名密钥管理指南——自动化脚本与批处理」（D13-deepen-010）不假设读者记住手册细节，先把 LoRa/LoRaWAN 入网与距离排错的寄存器/协议字段与自动化脚本与批处理的观测点放到同一证据目录。（记录 S4127-5216/1） 证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 Semtech SX1276 产品页的版本与访问日期。（记录 S4127-5216/2）

具体到 D13-deepen-010：迁移到离线/HSM 签名与审计。现场记录要点：签名与构建分离：构建产出待签镜像，签名后校验签名并生成 SBOM/版本记录。（D13-deepen-010）；填写时附上 D13-deepen-010 与编号 S4127-5216。将禁止在调试固件与量产固件共用密钥。（D13-deepen-010） 列为 D13-deepen-010 的必填证据（编号 S4127-5216）。

执行自动化脚本与批处理时注意：LoRa 符号时间 Tsym = 2^SF / BW：SF7 BW125 为 1.024 ms，SF12 BW125 为 32.768 ms。（D13-deepen-010）；最终由 D13-deepen-010 的清单核验（S4127-5216）。在执行记录中补充：SX1276 RegOpMode（0x01）bit7=1 为 LoRa 模式，典型值 0x80；RegModemConfig1（0x1D）配置 BW 与 CR，RegModemConfig2（0x1E）配置 SF 与 CRC 使能。（D13-deepen-010），并由 D13-deepen-010 的验收清单核对（S4127-5216）。对 D13-deepen-010 的预算口径（S4127-5216）：输入 1647 token、输出 407 token、折算 USD 0.000983；伴随 0xCC6F/55 B/-42 dBm/4 s 的复算参数。

把正常与异常现象都转为可判定条目，并保存到 LoRa/LoRaWAN 入网与距离排错的证据目录；参数 EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…（补充：见「深化：LoRaWAN项目OTA 签名密钥管理指南——自动化脚本与批处理」）。（记录 S4127-5216/3） 最终交付包含：证据包、命令记录、种子 4127 示例：帧长 55 B、CRC16=0xCC6F、RSSI -42 dBm、退避 4 s、输入约 1647 token/输出约 407 token（示例单价折算 USD 0.000983） 的预算说明、风险清单与验收签字。（记录 S4127-5216/4）

复核清单第 D13-deepen-010 项：保护 OTA/安全启动签名私钥，分离构建与签名环境：本页采用 LoRa/LoRaWAN 入网与距离排错作为落地对象，示例值均标注条件（D13-deepen-010）（编号 S4127-5216）。在执行记录中补充：EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8 symbol；发射功率典型 14 dBm（按地区规范），并由 D13-deepen-010 的验收清单核对（S4127-5216）。将符号时间 Tsym=2^SF/BW：SF7/BW125=1.024 ms、SF12/BW125=32.768 ms；LoRaWAN RX1=1 s、RX2=2 s；JoinAccept 延迟 5 s/6 s 列为 D13-deepen-010 的必填证据（编号 S4127-5216）。记录 D13-deepen-010/S4127-5216 的示例参数：55 B 帧、0xCC6F 校验、-42 dBm、4 s 退避、1647/407 token（USD 0.000983）。

本页 D13-deepen-010 的讨论边界限定在 LoRa/LoRaWAN 入网与距离排错：不做无关 refactor，只围绕自动化脚本与批处理收集可验证证据，种子 4127 示例：帧长 55 B、CRC16=0xCC6F、RSSI -42 dBm、退避 4 s、输入约 1647 token/输出约 407 token（示例单价折算 USD 0.000983）。（记录 S4127-5216/5） 对 D13-deepen-010 的预算口径（S4127-5216）：输入 1647 token、输出 407 token、折算 USD 0.000983；伴随 0xCC6F/55 B/-42 dBm/4 s 的复算参数。完成后把本页 D13-deepen-010 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S4127-5216/6）

对 D13-deepen-010 的验收而言，典型故障现象：OTAA join 一直失败；核对通过后登记 S4127-5216。针对自动化脚本与批处理的落地：典型故障现象：网关收不到 uplink；把 D13-deepen-010 的判定结果写入 S4127-5216。复核 D13-deepen-010 时逐字确认：日志样例：W (6500) lorawan: JoinAccept not received, retry 1（S4127-5216）。

## 落地步骤要点（8 条）（D13-deepen-010）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `openssl dgst -sha256 -verify pub.pem -signature app.sig app.bin` 的退出码/摘要，再决定是否修改配置或代码。记录 D13-deepen-010：对象 LoRa/LoRaWAN 入网与距离排错，方法自动化脚本与批处理，验收命令 `openssl dgst -sha256 -verify pub.pem -signature app.sig app.bin`。
2. **输入证据与上下文。** 把 Semtech SX1276 产品页的适用版本、章节与本地 `openssl dgst -sha256 -verify pub.pem -signature app.sig app.bin` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 ota-signing-key-automation，来源锚点 Semtech SX1276 产品页，算例/预算种子 4127 示例：帧长 55 B、CRC16=0xCC6F、RSSI -42 dBm、退避 4 s、输入约 1647 token/输出约 407 token（示例单价折算 USD 0.000983）。
3. **事实参数与口径。** 引用官方来源 Semtech SX1276 产品页时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D13-deepen-010：EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…；寄存器/字段 SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `openssl dgst -sha256 -verify pub.pem -signature app.sig app.bin` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D13-deepen-010：先执行 `openssl dgst -sha256 -verify pub.pem -signature app.sig app.bin` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D13-deepen-010）：私钥不在仓库/CI 明文；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：私钥提交到 git 或被 CI 打印；次级风险：调试/量产共用密钥。两者都应写成反例/失败注入并加入回归集。反例记录（D13-deepen-010）：私钥提交到 git 或被 CI 打印；次级风险调试/量产共用密钥。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D13-deepen-010）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D13-deepen-010）：下次重跑 `openssl dgst -sha256 -verify pub.pem -signature app.sig app.bin`，更新来源日期与遗留项清单。

## 可执行示例与模板（D13-deepen-010）

以下命令按 LoRa/LoRaWAN 入网与距离排错与自动化脚本与批处理的路径改写后执行，输出与版本需保存到证据目录（记录 D13-deepen-010）（补充：见「深化：LoRaWAN项目OTA 签名密钥管理指南——自动化脚本与批处理」）。

```bash
openssl dgst -sha256 -verify pub.pem -signature app.sig app.bin
ls -l keys/  # 应无明文私钥入库
git log --all -- '**/*.pem' | head
tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'
mosquitto_sub -h localhost -t 'application/+/device/+/event/up' -v
# 证据保存与校验：种子 4127 示例：帧长 55 B、CRC16=0xCC6F、RSSI -42 dBm、退避 4 s、输入约 1647 token/输出约 407 token（示例单价折算 USD 0.000983）
sha256sum evidence_D13-deepen-010.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D13-deepen-010）

```json
{
  "topic": "ota-signing-key",
  "domain": "lorawan",
  "steps": [
    "梳理签名流程与密钥持有人。",
    "迁移到离线/HSM 签名与审计。"
  ],
  "checks": [
    "私钥不在仓库/CI 明文",
    "签名校验可复现",
    "双人审批/审计"
  ],
  "source": "Semtech SX1276 产品页",
  "verified_at": "2026-12-16"
}
```

## 证据与判定表（D13-deepen-010）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：LoRaWAN项目OTA 签名密钥管理指南——…」核对：OTAA join 失败 | DevEUI/AppEUI/AppKey 不匹配或网关未转发 JoinRequest | 网关日志 + Wireshark udp 1700 | JoinRequest 到达 network server 且 JoinAccept 在… |
| 检查维度 2 | 「深化：LoRaWAN项目OTA 签名密钥管理指南——…」核对：网关收不到 uplink | 频点/带宽/SF/同步字与网络不一致 | 频谱仪 + SX1276 寄存器读回 | VPN 频点误差 <±10 kHz 且 BW/SF 匹配 |
| 检查维度 3 | 「深化：LoRaWAN项目OTA 签名密钥管理指南——…」核对：距离短 | 天线匹配差、PA 配置低或环境遮挡 | 功率计测发射功率 + RSSI/SNR | 传导功率接近配置值，室外视距达到规格 |
| 检查维度 4 | 「深化：LoRaWAN项目OTA 签名密钥管理指南——…」核对：私钥不在仓库/CI 明文 | 是否满足「私钥不在仓库/CI 明文」 | 命令 `openssl dgst -sha256 -verify pub.pem… | 通过 / 需复核（D13-deepen-010） |
| 检查维度 5 | 「深化：LoRaWAN项目OTA 签名密钥管理指南——…」核对：签名校验可复现 | 是否满足「签名校验可复现」 | 命令 `openssl dgst -sha256 -verify pub.pem… | 通过 / 需复核（D13-deepen-010） |

## 资源与成本口径（D13-deepen-010）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1647 token / 输出约 407 token | 按示例单价折算 USD 0.000983；种子 4127 示例：帧长 55 B、CRC16=0xCC6F、RSSI -42 dBm、退避 4 s、输入约 1647 token/输出约 407 token（示例单价折算 USD 0.000983） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -42 dBm，帧长 55 B，CRC16=0xCC6F | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D13-deepen-010 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 失败样例与纠正（D13-deepen-010）

- **误区 1：** 把「私钥提交到 git 或被 CI 打印」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D13-deepen-010）。纠正：调试/量产共用密钥（记录 D13-deepen-010）。
- **误区 2：** 未核对版本与来源就引用参数：Semtech SX1276 产品页的适用版本/章节需与 LoRa/LoRaWAN 入网与距离排错匹配（D13-deepen-010）。纠正：无轮换/吊销预案（记录 D13-deepen-010）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖调试/量产共用密钥，必须保留失败输出与 diff（D13-deepen-010）。纠正：签名记录缺失（记录 D13-deepen-010）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 4127 示例：帧长 55 B、CRC16=0xCC6F、RSSI -42 dBm、退避 4 s、输入约 1647 token/输出约 407 token（示例单价折算 USD 0.000983） 仅作口径说明，上板需仪器与环境记录（D13-deepen-010）。纠正：EU868 频点/占空比与地区参数不匹配（记录 D13-deepen-010）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D13-deepen-010）。纠正：AppKey/DevEUI 使用 LSB/MSB 字节序错误（记录 D13-deepen-010）。

## 验收检查清单（D13-deepen-010）

- [ ] 私钥不在仓库/CI 明文（D13-deepen-010）
- [ ] 签名校验可复现（D13-deepen-010）
- [ ] 双人审批/审计（D13-deepen-010）
- [ ] 轮换演练通过（D13-deepen-010）
- [ ] OTAA 3 次内入网成功且 DevAddr 正确（D13-deepen-010）
- [ ] 连续 100 帧上报丢包 <2%（D13-deepen-010）
- [ ] 已保存 `openssl dgst -sha256 -verify pub.pem -signature app.sig app.bin` 的原始输出、退出码与版本/日期（2026-12-16…（D13-deepen-010）
- [ ] 已核对 Semtech SX1276 产品页的适用版本/章节并标注来源（D13-deepen-010）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D13-deepen-010）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D13-deepen-010）

## 关联阅读（D13-deepen-010）

- 基础页：[r05-010-ota-signing-key.md](r05-010-ota-signing-key.md)
- 同模块关联：[r05-deepen-004-license-audit-network-team-seat.md](r05-deepen-004-license-audit-network-team-seat.md)
- 跨模块阅读 D16：[r05-001-team-network-debug-spec.md](../d16-team-governance/r05-001-team-network-debug-spec.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D15）：[r05-001-fw-wifi-provision.md](../d15-embedded-hardware/r05-001-fw-wifi-provision.md)
- 跨模块入口（D18）：[r05-001-checklist-wifi-provision.md](../d18-checklists-templates/r05-001-checklist-wifi-provision.md)

## 来源与口径核对（D13-deepen-010）

以下来源用于「深化：LoRaWAN项目OTA 签名密钥管理指南——自动化脚本与…」 口径核对（记录 D13-deepen-010），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Semtech SX1276 产品页：[https://www.semtech.com/products/wireless-rf/lora-connect/sx1276](https://www.semtech.com/products/wireless-rf/lora-connect/sx1276)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-deepen-010）
- LoRaWAN 规范 1.0.3：[https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/](https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-deepen-010）
- ESP-IDF SPI Master 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-deepen-010）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-deepen-010）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-deepen-010）

---

**上一篇**：[专题：云模型数据条款与 DPA（BLE GATT）——弱网与并发压测](./r05-deepen-009-cloud-dpa-terms-weaknet-stress.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[抓包合规与告知：以太网 PHY 实战——团队交接与知识沉淀](./r05-deepen-011-capture-compliance-handoff.md)
