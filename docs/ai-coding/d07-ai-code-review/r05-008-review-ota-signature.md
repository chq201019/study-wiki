---
title: "OTA 签名/回滚/分区审查——面向LoRaWAN的操作与验收"
description: "审查 OTA 镜像签名校验、分区切换、回滚确认与断电恢复；结合 LoRa/LoRaWAN 入网与距离排错（STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关…（核验日期 2026-12-16）。"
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

# OTA 签名/回滚/分区审查——面向LoRaWAN的操作与验收

「OTA 签名/回滚/分区审查——面向LoRaWAN的操作与验收」不假设读者已记住手册细节，因此把对象「LoRa/LoRaWAN 入网与距离排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D07-new-008）。本页按 OTA 签名/回滚/分区审查组织：验收命令为 `idf.py partition-table`，通过标准为「坏签名/截断镜像被拒绝」，核验日期 2026-12-16；算例口径种子 7839 示例：帧长 47 B、CRC16=0x52EF、RSSI -69 dBm、退避 16 s、输入约 1159 token/输出约 279 token（示例单价折算 USD 0.000682）。

## 场景锚点与输入事实：OTA 签名/回滚/分区审查——面向Lo…（D07-new-008）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | LoRa/LoRaWAN 入网与距离排错 · 记录 D07-new-008 |
| 主题焦点 | 审查 OTA 镜像签名校验、分区切换、回滚确认与断电恢复；结合 LoRa/LoRaWAN 入网与距离排错（STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) /… · 记录 D07-new-008 |
| 关键参数/锚点 | EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8… · 记录 D07-new-008 |
| 寄存器/环境/约束 | SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）… · 记录 D07-new-008 |
| 主验证命令 | `idf.py partition-table` · 记录 D07-new-008 |
| 验收指标 | 坏签名/截断镜像被拒绝 · 记录 D07-new-008 |
| 适用版本/核验日期 | STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关；核验日期：2026-12-16 · 记录 D07-new-008 |

## 参数、时序与日志速查：OTA 签名/回滚/分区审查——面向LoRa…（D07-new-008）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关 | 页面对象 LoRaWAN（D07-new-008） |
| 关键参数与范围 | EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8 symbol；发射功率典型 14 dBm（按地区规范） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 符号时间 Tsym=2^SF/BW：SF7/BW125=1.024 ms、SF12/BW125=32.768 ms；LoRaWAN RX1=1 s、RX2=2 s；JoinAccept 延迟 5 s/6 s | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | SPI SCK/MISO/MOSI/NSS、DIO0/DIO1 中断、RESET、3.3 V 去耦、ANT 50 Ω π 型匹配、TCXO 供电可选 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700' ; mosquitto_sub -h localhost -t 'application/+/device/+/event/up' -v ; journalctl -u… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) lorawan: JoinRequest DevEUI=... DevNonce=0x1A2B ; W (6500) lorawan: JoinAccept not received, retry 1 ; E (9000) sx1276: SPI read RegOpMode=0x00 (expected 0x80) | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | SX1276 模块 + STM32/ESP32 开发板 + 频谱仪/功率计 + LoRaWAN 网关（EU868/US915）+ ChirpStack | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 7839 示例：帧长 47 B、CRC16=0x52EF、RSSI -69 dBm、退避 16 s、输入约 1159 token/输出约 279 token（示例单价折算 USD 0.000682） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | sx1276；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D07-new-008 的版本、链接与复查周期 |

## 核验事实列表（D07-new-008）

- **事实 1：** 确认启用安全启动/签名校验并且公钥与签名私钥匹配；不能只校验 SHA-256 不验签。（D07-new-008）
- **事实 2：** 新固件启动后调用 esp_ota_mark_app_valid_cancel_rollback 前必须完成自检（网络、外设、配置）。（D07-new-008）
- **事实 3：** 分区表 ota_0/ota_1 大小足够且 otadata 状态机在异常断电后可恢复。（D07-new-008）
- **事实 4：** HTTPS OTA 服务器证书与系统时间校验不可关闭；下载长度与 SHA-256/签名要核对。（D07-new-008）
- **事实 5：** LoRa 符号时间 Tsym = 2^SF / BW：SF7 BW125 为 1.024 ms，SF12 BW125 为 32.768 ms。（D07-new-008）
- **事实 6：** SX1276 频率寄存器 RegFrf（0x06–0x08）满足 freq = Frf × 32 MHz / 2^19，例如 868.1 MHz 对应 Frf=0x6C8CCC 附近（按晶振校准）。（D07-new-008）
- **事实 7：** SX1276 RegOpMode（0x01）bit7=1 为 LoRa 模式，典型值 0x80；RegModemConfig1（0x1D）配置 BW 与 CR，RegModemConfig2（0x1E）配置 SF 与 CRC 使能。（D07-new-008）
- **事实 8：** LoRaWAN EU868 默认三个上行信道 868.1/868.3/868.5 MHz（BW125），支持 DR0(SF12)–DR5(SF7)；US915 使用 902–928 MHz，8 个下行信道 923.3–927.5 MHz。（D07-new-008）
- **事实 9：** 审查 OTA 镜像签名校验、分区切换、回滚确认与断电恢复：本页采用 LoRa/LoRaWAN 入网与距离排错作为落地对象，示例值均标注条件（D07-new-008）
- **事实 10：** 种子 7839 示例：帧长 47 B、CRC16=0x52EF、RSSI -69 dBm、退避 16 s、输入约 1159 token/输出约 279 token（示例单价折算 USD 0.000682）（D07-new-008）

## 对象拆解与边界：OTA 签名/回滚/分区审查——面向Lo…（D07-new-008）

页面 D07-new-008 面向需要交付结果的读者：核心是 LoRa/LoRaWAN 入网与距离排错的 OTA 签名/回滚/分区审查，参数按 EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8… 核对，种子 7839 示例：帧长 47 B、CRC16=0x52EF、RSSI -69 dBm、退避 16 s、输入约 1159 token/输出约 279 token（示例单价折算 USD 0.000682）。（记录 S7839-7674/1） 风险前置检查：关闭签名校验仅靠 CRC；同时避免未确认有效导致健康固件也被回滚。两项都要写成失败注入或回归用例（补充：见「OTA 签名/回滚/分区审查——面向LoRaWAN的操作与验收」）。（记录 S7839-7674/2）

现场核对项（D07-new-008）：种子 7839 示例：帧长 47 B、CRC16=0x52EF、RSSI -69 dBm、退避 16 s、输入约 1159 token/输出约 279 token（示例单价折算 USD 0.000682）（D07-new-008），同时保留 S7839-7674 的原始输出。把以下内容写入 D07-new-008 的复现记录：SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）、RegPayloadLength 0x22、RegFifo 0x00（S7839-7674）。对 D07-new-008 的验收而言，SX1276 模块 + STM32/ESP32 开发板 + 频谱仪/功率计 + LoRaWAN 网关（EU868/US915）+ ChirpStack；核对通过后登记 S7839-7674。

结合 LoRa/LoRaWAN 入网与距离排错的现场条件，典型故障现象：OTAA join 一直失败；在 D07-new-008 中以 `idf.py partition-table` 复验并登记 S7839-7674。从风险控制角度，典型故障现象：网关收不到 uplink；在 D07-new-008 中把它写成失败注入或回归用例（S7839-7674）。本页 D07-new-008 的种子算例（S7839-7674）：帧长 47 B、CRC16=0x52EF、RSSI -69 dBm、退避 16 s、输入约 1159 token/输出约 279 token（USD 0.000682）。

关键参数包括 EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…，寄存器/协议字段涉及 SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）…；任何示例值都写成可复算条件而非“实测”口吻（补充：见「OTA 签名/回滚/分区审查——面向LoRaWAN的操作与验收」）。（记录 S7839-7674/3） 本页算例/预算口径：种子 7839 示例：帧长 47 B、CRC16=0x52EF、RSSI -69 dBm、退避 16 s、输入约 1159 token/输出约 279 token（示例单价折算 USD 0.000682）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S7839-7674/4）

本页证据要求写明：日志样例：W (6500) lorawan: JoinAccept not received, retry 1，并据此记录 S7839-7674。面向 LoRa/LoRaWAN 入网与距离排错的交叉验证：关闭签名校验仅靠 CRC，与 S7839-7674 对应的日志/抓包时间窗一并归档（D07-new-008）。在 D07-new-008 的核查（编号 S7839-7674）中，ota 分区过小升级失败。编号 S7839-7674（D07-new-008）的算例条件：CRC16=0x52EF，帧长 47 B，信号 -69 dBm，重试退避 16 s，预算 1159+279 token（USD 0.000682）。

「OTA 签名/回滚/分区审查——面向LoRaWAN的操作与验收」（D07-new-008）不假设读者记住手册细节，先把 LoRa/LoRaWAN 入网与距离排错的寄存器/协议字段与 OTA 签名/回滚/分区审查的观测点放到同一证据目录。（记录 S7839-7674/5） 记录 D07-new-008/S7839-7674 的示例参数：47 B 帧、0x52EF 校验、-69 dBm、16 s 退避、1159/279 token（USD 0.000682）。本页算例/预算口径：种子 7839 示例：帧长 47 B、CRC16=0x52EF、RSSI -69 dBm、退避 16 s、输入约 1159 token/输出约 279 token（示例单价折算 USD 0.000682）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S7839-7674/6）

复核 D07-new-008 时逐字确认：检查分区表 CSV 与 sdkconfig 回滚选项（S7839-7674）。结合 OTA 签名/回滚/分区审查，在新固件启动 3 s 内断电，重启验证自动回滚；若与预期不符，按 S7839-7674 回到原始证据定位（D07-new-008）。记录 D07-new-008 的关键前提：新固件启动后调用 esp_ota_mark_app_valid_cancel_rollback 前必须完成自检（网络、外设、配置）。（D07-new-008）；对应 S7839-7674 的证据文件。

## 方法要点（8 条）（D07-new-008）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `idf.py partition-table` 的退出码/摘要，再决定是否修改配置或代码。记录 D07-new-008：对象 LoRa/LoRaWAN 入网与距离排错，方法 OTA 签名/回滚/分区审查，验收命令 `idf.py partition-table`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 Semtech SX1276 产品页，噪声日志先裁剪并保留行号。本页输入标识 review-ota-signature，来源锚点 Semtech SX1276 产品页，算例/预算种子 7839 示例：帧长 47 B、CRC16=0x52EF、RSSI -69 dBm、退避 16 s、输入约 1159 token/输出约 279 token（示例单价折算 USD 0.000682）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 7839 示例：帧长 47 B、CRC16=0x52EF、RSSI -69 dBm、退避 16 s、输入约 1159 token/输出约 279 token（示例单价折算 USD 0.000682） 仅用于说明计算口径。核验口径 D07-new-008：EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…；寄存器/字段 SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D07-new-008：先执行 `idf.py partition-table` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖坏签名/截断镜像被拒绝与异常路径；保留 `idf.py partition-table` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D07-new-008）：坏签名/截断镜像被拒绝；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D07-new-008）：关闭签名校验仅靠 CRC；次级风险未确认有效导致健康固件也被回滚。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 7839 示例：帧长 47 B、CRC16=0x52EF、RSSI -69 dBm、退避 16 s、输入约 1159 token/输出约 279 token（示例单价折算 USD 0.000682） 记录。边界记录（D07-new-008）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D07-new-008）：下次重跑 `idf.py partition-table`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D07-new-008）

以下命令按 LoRa/LoRaWAN 入网与距离排错与 OTA 签名/回滚/分区审查的路径改写后执行，输出与版本需保存到证据目录（记录 D07-new-008）。

```bash
idf.py partition-table
esp_ota_get_state_partition 日志检查
openssl dgst -sha256 build/app.bin
curl -I https://ota.example/fw.bin
tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'
mosquitto_sub -h localhost -t 'application/+/device/+/event/up' -v
# 证据保存与校验：种子 7839 示例：帧长 47 B、CRC16=0x52EF、RSSI -69 dBm、退避 16 s、输入约 1159 token/输出约 279 token（示例单价折算 USD 0.000682）
sha256sum evidence_D07-new-008.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D07-new-008）

```json
{
  "topic": "review-ota-signature",
  "domain": "lorawan",
  "steps": [
    "检查分区表 CSV 与 sdkconfig 回滚选项。",
    "构建错误签名/截断镜像验证拒绝。"
  ],
  "checks": [
    "坏签名/截断镜像被拒绝",
    "启动自检失败自动回滚",
    "断电任意时刻不死机"
  ],
  "source": "Semtech SX1276 产品页",
  "verified_at": "2026-12-16"
}
```

## 风险与证据矩阵（D07-new-008）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「OTA 签名/回滚/分区审查——面向LoRaWAN的…」核对：OTAA join 失败 | DevEUI/AppEUI/AppKey 不匹配或网关未转发 JoinRequest | 网关日志 + Wireshark udp 1700 | JoinRequest 到达 network server 且 JoinAccept 在… |
| 检查维度 2 | 「OTA 签名/回滚/分区审查——面向LoRaWAN的…」核对：网关收不到 uplink | 频点/带宽/SF/同步字与网络不一致 | 频谱仪 + SX1276 寄存器读回 | VPN 频点误差 <±10 kHz 且 BW/SF 匹配 |
| 检查维度 3 | 「OTA 签名/回滚/分区审查——面向LoRaWAN的…」核对：距离短 | 天线匹配差、PA 配置低或环境遮挡 | 功率计测发射功率 + RSSI/SNR | 传导功率接近配置值，室外视距达到规格 |
| 检查维度 4 | 「OTA 签名/回滚/分区审查——面向LoRaWAN的…」核对：坏签名/截断镜像被拒绝 | 是否满足「坏签名/截断镜像被拒绝」 | 命令 `idf.py partition-table` 输出/日志 | 通过 / 需复核（D07-new-008） |
| 检查维度 5 | 「OTA 签名/回滚/分区审查——面向LoRaWAN的…」核对：启动自检失败自动回滚 | 是否满足「启动自检失败自动回滚」 | 命令 `idf.py partition-table` 输出/日志 | 通过 / 需复核（D07-new-008） |

## 预算与权限边界表（D07-new-008）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1159 token / 输出约 279 token | 按示例单价折算 USD 0.000682；种子 7839 示例：帧长 47 B、CRC16=0x52EF、RSSI -69 dBm、退避 16 s、输入约 1159 token/输出约 279 token（示例单价折算 USD 0.000682） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -69 dBm，帧长 47 B，CRC16=0x52EF | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D07-new-008 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 失败样例与纠正（D07-new-008）

- **误区 1：** 把「关闭签名校验仅靠 CRC」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D07-new-008）。纠正：未确认有效导致健康固件也被回滚（记录 D07-new-008）。
- **误区 2：** 未核对版本与来源就引用参数：Semtech SX1276 产品页的适用版本/章节需与 LoRa/LoRaWAN 入网与距离排错匹配（D07-new-008）。纠正：ota 分区过小升级失败（记录 D07-new-008）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖未确认有效导致健康固件也被回滚，必须保留失败输出与 diff（D07-new-008）。纠正：回滚后未上报导致重复下载坏包（记录 D07-new-008）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 7839 示例：帧长 47 B、CRC16=0x52EF、RSSI -69 dBm、退避 16 s、输入约 1159 token/输出约 279 token（示例单价折算 USD 0.000682） 仅作口径说明，上板需仪器与环境记录（D07-new-008）。纠正：EU868 频点/占空比与地区参数不匹配（记录 D07-new-008）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D07-new-008）。纠正：AppKey/DevEUI 使用 LSB/MSB 字节序错误（记录 D07-new-008）。

## 放行检查（D07-new-008）

- [ ] 坏签名/截断镜像被拒绝（D07-new-008）
- [ ] 启动自检失败自动回滚（D07-new-008）
- [ ] 断电任意时刻不死机（D07-new-008）
- [ ] 版本上报与分区状态一致（D07-new-008）
- [ ] OTAA 3 次内入网成功且 DevAddr 正确（D07-new-008）
- [ ] 连续 100 帧上报丢包 <2%（D07-new-008）
- [ ] 已保存 `idf.py partition-table` 的原始输出、退出码与版本/日期（2026-12-16）（D07-new-008）
- [ ] 已核对 Semtech SX1276 产品页的适用版本/章节并标注来源（D07-new-008）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D07-new-008）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D07-new-008）

## 相关页面（D07-new-008）

- 配套深化页：[r05-deepen-008-review-ota-signature-mcp-perm.md](r05-deepen-008-review-ota-signature-mcp-perm.md)
- 同模块关联：[r05-009-review-isr-dma-race.md](r05-009-review-isr-dma-race.md)
- 跨模块阅读 D10：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D09）：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)
- 跨模块入口（D12）：[r05-001-token-metering-mqtt.md](../d12-cost-quota/r05-001-token-metering-mqtt.md)

## 来源与口径核对（D07-new-008）

以下来源用于「OTA 签名/回滚/分区审查——面向LoRaWAN的操作与验收」 口径核对（记录 D07-new-008），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Semtech SX1276 产品页：[https://www.semtech.com/products/wireless-rf/lora-connect/sx1276](https://www.semtech.com/products/wireless-rf/lora-connect/sx1276)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-008）
- LoRaWAN 规范 1.0.3：[https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/](https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-008）
- ESP-IDF SPI Master 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-008）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-008）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-008）

---

**上一篇**：[BLE GATT/GAP 连接与通知场景下的日志与抓包中的凭据泄漏审查](./r05-007-review-log-secrets.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[专题：中断/DMA/共享缓冲竞态审查（以太网 PHY）](./r05-009-review-isr-dma-race.md)
