---
title: "依赖供应链与完整性校验：LoRaWAN 实战"
description: "固定网络 SDK/库版本、校验哈希/签名，防供应链投毒；结合 LoRa/LoRaWAN 入网与距离排错（STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关…（核验日期 2026-12-16）。"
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

# 依赖供应链与完整性校验：LoRaWAN 实战

「依赖供应链与完整性校验：LoRaWAN 实战」不假设读者已记住手册细节，因此把对象「LoRa/LoRaWAN 入网与距离排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D13-new-006）。本页按依赖供应链与完整性校验组织：验收命令为 `pip freeze > requirements.lock`，通过标准为「锁文件与哈希齐全」，核验日期 2026-12-16；算例口径种子 3726 示例：帧长 14 B、CRC16=0x2E2E、RSSI -81 dBm、退避 2 s、输入约 1246 token/输出约 486 token（示例单价折算 USD 0.000957）。

## 事实与参数锚点：依赖供应链与完整性校验：LoRaWAN…（D13-new-006）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | LoRa/LoRaWAN 入网与距离排错 · 记录 D13-new-006 |
| 主题焦点 | 固定网络 SDK/库版本、校验哈希/签名，防供应链投毒；结合 LoRa/LoRaWAN 入网与距离排错（STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) /… · 记录 D13-new-006 |
| 关键参数/锚点 | EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8… · 记录 D13-new-006 |
| 寄存器/环境/约束 | SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）… · 记录 D13-new-006 |
| 主验证命令 | `pip freeze > requirements.lock` · 记录 D13-new-006 |
| 验收指标 | 锁文件与哈希齐全 · 记录 D13-new-006 |
| 适用版本/核验日期 | STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关；核验日期：2026-12-16 · 记录 D13-new-006 |

## 故障现象与参数对照：依赖供应链与完整性校验：LoRaWAN…（D13-new-006）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关 | 页面对象 LoRaWAN（D13-new-006） |
| 关键参数与范围 | EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8 symbol；发射功率典型 14 dBm（按地区规范） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 符号时间 Tsym=2^SF/BW：SF7/BW125=1.024 ms、SF12/BW125=32.768 ms；LoRaWAN RX1=1 s、RX2=2 s；JoinAccept 延迟 5 s/6 s | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | SPI SCK/MISO/MOSI/NSS、DIO0/DIO1 中断、RESET、3.3 V 去耦、ANT 50 Ω π 型匹配、TCXO 供电可选 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700' ; mosquitto_sub -h localhost -t 'application/+/device/+/event/up' -v ; journalctl -u… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) lorawan: JoinRequest DevEUI=... DevNonce=0x1A2B ; W (6500) lorawan: JoinAccept not received, retry 1 ; E (9000) sx1276: SPI read RegOpMode=0x00 (expected 0x80) | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | SX1276 模块 + STM32/ESP32 开发板 + 频谱仪/功率计 + LoRaWAN 网关（EU868/US915）+ ChirpStack | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 3726 示例：帧长 14 B、CRC16=0x2E2E、RSSI -81 dBm、退避 2 s、输入约 1246 token/输出约 486 token（示例单价折算 USD 0.000957） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | sx1276；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D13-new-006 的版本、链接与复查周期 |

## 具体事实（10 项）（D13-new-006）

- **事实 1：** 锁定依赖版本（lockfile/manifest）并记录来源 URL 与 SHA-256。（D13-new-006）
- **事实 2：** 优先官方仓库/签名发布，禁止随机镜像；更新前审查 diff 与许可证。（D13-new-006）
- **事实 3：** 构建可复现：固定工具链版本与容器镜像摘要。（D13-new-006）
- **事实 4：** 关注 CVE 通报，建立组件清单与升级窗口。（D13-new-006）
- **事实 5：** LoRa 符号时间 Tsym = 2^SF / BW：SF7 BW125 为 1.024 ms，SF12 BW125 为 32.768 ms。（D13-new-006）
- **事实 6：** SX1276 频率寄存器 RegFrf（0x06–0x08）满足 freq = Frf × 32 MHz / 2^19，例如 868.1 MHz 对应 Frf=0x6C8CCC 附近（按晶振校准）。（D13-new-006）
- **事实 7：** SX1276 RegOpMode（0x01）bit7=1 为 LoRa 模式，典型值 0x80；RegModemConfig1（0x1D）配置 BW 与 CR，RegModemConfig2（0x1E）配置 SF 与 CRC 使能。（D13-new-006）
- **事实 8：** LoRaWAN EU868 默认三个上行信道 868.1/868.3/868.5 MHz（BW125），支持 DR0(SF12)–DR5(SF7)；US915 使用 902–928 MHz，8 个下行信道 923.3–927.5 MHz。（D13-new-006）
- **事实 9：** 固定网络 SDK/库版本、校验哈希/签名，防供应链投毒：本页采用 LoRa/LoRaWAN 入网与距离排错作为落地对象，示例值均标注条件（D13-new-006）
- **事实 10：** 种子 3726 示例：帧长 14 B、CRC16=0x2E2E、RSSI -81 dBm、退避 2 s、输入约 1246 token/输出约 486 token（示例单价折算 USD 0.000957）（D13-new-006）

## 适用场景与风险边界：依赖供应链与完整性校验：LoRaWAN…（D13-new-006）

页面 D13-new-006 以 LoRa/LoRaWAN 入网与距离排错为中心，不做范围外改动；主线依赖供应链与完整性校验，种子 3726 示例：帧长 14 B、CRC16=0x2E2E、RSSI -81 dBm、退避 2 s、输入约 1246 token/输出约 486 token（示例单价折算 USD 0.000957）。（记录 S3726-1050/1） 证据链要求同时保留命令退出码、日志时间戳与抓包/读数摘要，并注明 Semtech SX1276 产品页的版本与访问日期。（记录 S3726-1050/2）

记录 D13-new-006 的关键前提：锁定依赖版本（lockfile/manifest）并记录来源 URL 与 SHA-256。（D13-new-006）；对应 S3726-1050 的证据文件。对 D13-new-006 而言，构建可复现：固定工具链版本与容器镜像摘要。（D13-new-006），这是后续判定与回归的依据（S3726-1050）。复核清单第 D13-new-006 项：LoRa 符号时间 Tsym = 2^SF / BW：SF7 BW125 为 1.024 ms，SF12 BW125 为 32.768 ms。（D13-new-006）（编号 S3726-1050）。

在执行记录中补充：SX1276 频率寄存器 RegFrf（0x06–0x08）满足 freq = Frf × 32 MHz / 2^19，例如 868.1 MHz 对应 Frf=0x6C8CCC 附近（按晶振校准）（补充：见「依赖供应链与完整性校验：LoRaWAN 实战」）。（D13-new-006），并由 D13-new-006 的验收清单核对（S3726-1050）。面向 LoRa/LoRaWAN 入网与距离排错，LoRaWAN EU868 默认三个上行信道 868.1/868.3/868.5 MHz（BW125），支持 DR0(SF12)–DR5(SF7)；US915 使用 902–928 MHz，8 个下行信道 923.3–927.5 MHz。（D13-new-006）；若偏差超阈值，按 D13-new-006 的步骤回退（S3726-1050）。本页 D13-new-006 的种子算例（S3726-1050）：帧长 14 B、CRC16=0x2E2E、RSSI -81 dBm、退避 2 s、输入约 1246 token/输出约 486 token（USD 0.000957）。

若日志或抓包与预期不符，先复核 SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）… 与版本信息，再调整假设（D13-new-006）（补充：见「依赖供应链与完整性校验：LoRaWAN 实战」）。（记录 S3726-1050/3） 遗留项须写清影响范围、临时绕过方式与到期复查日；D13-new-006 记录不得只留结论。（记录 S3726-1050/4）

对 D13-new-006 而言，种子 3726 示例：帧长 14 B、CRC16=0x2E2E、RSSI -81 dBm、退避 2 s、输入约 1246 token/输出约 486 token（示例单价折算 USD 0.000957）（D13-new-006），这是后续判定与回归的依据（S3726-1050）。另一条可核验信息：SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）、RegPayloadLength 0x22、RegFifo 0x00；它决定 LoRa/LoRaWAN 入网与距离排错的排错顺序与回退点（D13-new-006 / S3726-1050）（补充：见「依赖供应链与完整性校验：LoRaWAN 实战」）。将 SX1276 模块 + STM32/ESP32 开发板 + 频谱仪/功率计 + LoRaWAN 网关（EU868/US915）+ ChirpStack 列为 D13-new-006 的必填证据（编号 S3726-1050）。示例值核对行（D13-new-006 / S3726-1050）：14 B、CRC16=0x2E2E、-81 dBm、退避 2 s、token 1246/486、费用 USD 0.000957。

面向 LoRa/LoRaWAN 入网与距离排错的「依赖供应链与完整性校验：LoRaWAN 实战」（D13-new-006）：先列依赖供应链与完整性校验的输入/输出与判定阈值，再运行 `pip freeze > requirements.lock` 对照结果。（记录 S3726-1050/5） 本页 D13-new-006 的种子算例（S3726-1050）：帧长 14 B、CRC16=0x2E2E、RSSI -81 dBm、退避 2 s、输入约 1246 token/输出约 486 token（USD 0.000957）。最终交付包含：证据包、命令记录、种子 3726 示例：帧长 14 B、CRC16=0x2E2E、RSSI -81 dBm、退避 2 s、输入约 1246 token/输出约 486 token（示例单价折算 USD 0.000957） 的预算说明、风险清单与验收签字。（记录 S3726-1050/6）

在 D13-new-006 的证据表中补一行：典型故障现象：上报距离只有 200 m（编号 S3726-1050）。从 LoRa/LoRaWAN 入网与距离排错的观测点出发，日志样例：I (1200) lorawan: JoinRequest DevEUI=... DevNonce=0x1A2B；D13-new-006 的复跑结果记入 S3726-1050。在 D13-new-006 的证据表中补一行：日志样例：E (9000) sx1276: SPI read RegOpMode=0x00 (expected 0x80)（编号 S3726-1050）。

## 实践要点速览（8 条）（D13-new-006）

1. **范围与完成定义。** 「依赖供应链与完整性校验：LoRaWAN 实战」的第一约束是边界：对象 LoRa/LoRaWAN 入网与距离排错，方法依赖供应链与完整性校验，禁止把示例值当实测，任何范围外优化另立任务。记录 D13-new-006：对象 LoRa/LoRaWAN 入网与距离排错，方法依赖供应链与完整性校验，验收命令 `pip freeze > requirements.lock`。
2. **输入证据与上下文。** 把 Semtech SX1276 产品页的适用版本、章节与本地 `pip freeze > requirements.lock` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 dependency-supply-chain，来源锚点 Semtech SX1276 产品页，算例/预算种子 3726 示例：帧长 14 B、CRC16=0x2E2E、RSSI -81 dBm、退避 2 s、输入约 1246 token/输出约 486 token（示例单价折算 USD 0.000957）。
3. **事实参数与口径。** 参数与寄存器以 SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）… 为准，写清单位、位宽与条件（如 EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…）；涉及写 1 清除/只读位需回读确认。核验口径 D13-new-006：EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…；寄存器/字段 SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D13-new-006：先执行 `pip freeze > requirements.lock` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D13-new-006）：锁文件与哈希齐全；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D13-new-006）：直接从 master 拉取未锁定依赖；次级风险使用来路不明二进制/模型。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 3726 示例：帧长 14 B、CRC16=0x2E2E、RSSI -81 dBm、退避 2 s、输入约 1246 token/输出约 486 token（示例单价折算 USD 0.000957） 记录。边界记录（D13-new-006）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D13-new-006）：下次重跑 `pip freeze > requirements.lock`，更新来源日期与遗留项清单。

## 取材命令与落地模板（D13-new-006）

以下命令按 LoRa/LoRaWAN 入网与距离排错与依赖供应链与完整性校验的路径改写后执行，输出与版本需保存到证据目录（记录 D13-new-006）。

```bash
pip freeze > requirements.lock
idf.py reconfigure && cat dependencies.lock 2>/dev/null || true
sha256sum -c checksums.txt
tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'
mosquitto_sub -h localhost -t 'application/+/device/+/event/up' -v
# 证据保存与校验：种子 3726 示例：帧长 14 B、CRC16=0x2E2E、RSSI -81 dBm、退避 2 s、输入约 1246 token/输出约 486 token（示例单价折算 USD 0.000957）
sha256sum evidence_D13-new-006.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D13-new-006）

```json
{
  "topic": "dependency-supply-chain",
  "domain": "lorawan",
  "steps": [
    "生成依赖清单与哈希锁定。",
    "配置构建仅允许批准源。"
  ],
  "checks": [
    "锁文件与哈希齐全",
    "来源白名单生效",
    "可复现构建验证"
  ],
  "source": "Semtech SX1276 产品页",
  "verified_at": "2026-12-16"
}
```

## 核对、判定与证据矩阵（D13-new-006）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「依赖供应链与完整性校验：LoRaWAN 实战」核对：OTAA join 失败 | DevEUI/AppEUI/AppKey 不匹配或网关未转发 JoinRequest | 网关日志 + Wireshark udp 1700 | JoinRequest 到达 network server 且 JoinAccept 在… |
| 检查维度 2 | 「依赖供应链与完整性校验：LoRaWAN 实战」核对：网关收不到 uplink | 频点/带宽/SF/同步字与网络不一致 | 频谱仪 + SX1276 寄存器读回 | VPN 频点误差 <±10 kHz 且 BW/SF 匹配 |
| 检查维度 3 | 「依赖供应链与完整性校验：LoRaWAN 实战」核对：距离短 | 天线匹配差、PA 配置低或环境遮挡 | 功率计测发射功率 + RSSI/SNR | 传导功率接近配置值，室外视距达到规格 |
| 检查维度 4 | 「依赖供应链与完整性校验：LoRaWAN 实战」核对：锁文件与哈希齐全 | 是否满足「锁文件与哈希齐全」 | 命令 `pip freeze > requirements.lock` 输出/日志 | 通过 / 需复核（D13-new-006） |
| 检查维度 5 | 「依赖供应链与完整性校验：LoRaWAN 实战」核对：来源白名单生效 | 是否满足「来源白名单生效」 | 命令 `pip freeze > requirements.lock` 输出/日志 | 通过 / 需复核（D13-new-006） |

## 时间窗口与预算（D13-new-006）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1246 token / 输出约 486 token | 按示例单价折算 USD 0.000957；种子 3726 示例：帧长 14 B、CRC16=0x2E2E、RSSI -81 dBm、退避 2 s、输入约 1246 token/输出约 486 token（示例单价折算 USD 0.000957） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -81 dBm，帧长 14 B，CRC16=0x2E2E | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D13-new-006 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D13-new-006）

- **误区 1：** 把「直接从 master 拉取未锁定依赖」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D13-new-006）。纠正：使用来路不明二进制/模型（记录 D13-new-006）。
- **误区 2：** 未核对版本与来源就引用参数：Semtech SX1276 产品页的适用版本/章节需与 LoRa/LoRaWAN 入网与距离排错匹配（D13-new-006）。纠正：构建环境不固定不可复现（记录 D13-new-006）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖使用来路不明二进制/模型，必须保留失败输出与 diff（D13-new-006）。纠正：忽略 CVE 通报（记录 D13-new-006）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 3726 示例：帧长 14 B、CRC16=0x2E2E、RSSI -81 dBm、退避 2 s、输入约 1246 token/输出约 486 token（示例单价折算 USD 0.000957） 仅作口径说明，上板需仪器与环境记录（D13-new-006）。纠正：EU868 频点/占空比与地区参数不匹配（记录 D13-new-006）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D13-new-006）。纠正：AppKey/DevEUI 使用 LSB/MSB 字节序错误（记录 D13-new-006）。

## 验收核对表（D13-new-006）

- [ ] 锁文件与哈希齐全（D13-new-006）
- [ ] 来源白名单生效（D13-new-006）
- [ ] 可复现构建验证（D13-new-006）
- [ ] 漏洞扫描有记录（D13-new-006）
- [ ] OTAA 3 次内入网成功且 DevAddr 正确（D13-new-006）
- [ ] 连续 100 帧上报丢包 <2%（D13-new-006）
- [ ] 已保存 `pip freeze > requirements.lock` 的原始输出、退出码与版本/日期（2026-12-16）（D13-new-006）
- [ ] 已核对 Semtech SX1276 产品页的适用版本/章节并标注来源（D13-new-006）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D13-new-006）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D13-new-006）

## 参考与互链（D13-new-006）

- 配套深化页：[r05-deepen-006-dependency-supply-chain-upgrade-regression.md](r05-deepen-006-dependency-supply-chain-upgrade-regression.md)
- 同模块关联：[r05-003-firmware-egress-control.md](r05-003-firmware-egress-control.md)
- 跨模块阅读 D16：[r05-001-team-network-debug-spec.md](../d16-team-governance/r05-001-team-network-debug-spec.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D15）：[r05-001-fw-wifi-provision.md](../d15-embedded-hardware/r05-001-fw-wifi-provision.md)
- 跨模块入口（D18）：[r05-001-checklist-wifi-provision.md](../d18-checklists-templates/r05-001-checklist-wifi-provision.md)

## 来源与访问日期（D13-new-006）

以下来源用于「依赖供应链与完整性校验：LoRaWAN 实战」 口径核对（记录 D13-new-006），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Semtech SX1276 产品页：[https://www.semtech.com/products/wireless-rf/lora-connect/sx1276](https://www.semtech.com/products/wireless-rf/lora-connect/sx1276)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-new-006）
- LoRaWAN 规范 1.0.3：[https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/](https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-new-006）
- ESP-IDF SPI Master 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-new-006）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-new-006）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D13-new-006）

---

**上一篇**：[BLE GATT项目MCP 工具权限最小化指南](./r05-005-mcp-tool-permissions.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[以太网 PHY/RJ45 链路与 RMII场景下的日志留存与清理策略](./r05-007-log-retention-policy.md)
