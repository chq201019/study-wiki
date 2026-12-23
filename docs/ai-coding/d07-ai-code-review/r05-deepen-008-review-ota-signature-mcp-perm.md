---
title: "深化：OTA 签名/回滚/分区审查——面向LoRaWAN的操作与验收——MCP 工具权限与数据外发"
description: "MCP 工具权限与数据外发：围绕「OTA 签名/回滚/分区审查——面向LoRaWAN的操作与验收」补充 LoRa/LoRaWAN 入网与距离排错场景的失败证据、对比维度、团队清单与可复现记录（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d07", "AI 辅助代码审查", "lorawan", "topic/lorawan"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d07-ai-code-review/r05-008-review-ota-signature.md"
sources:
  - "Semtech SX1276 产品页 · https://www.semtech.com/products/wireless-rf/lora-connect/sx1276 · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "LoRaWAN 规范 1.0.3 · https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF SPI Master 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "tcpdump 手册页 · https://www.tcpdump.org/manpages/tcpdump.1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# OTA 签名/回滚/分区审查——面向LoRaWAN的操作与验收——MCP 工具权限与数据外发

「深化：OTA 签名/回滚/分区审查——面向LoRaWAN的操作与验收——MCP 工具权限与数据外发」不假设读者已记住手册细节，因此把对象「LoRa/LoRaWAN 入网与距离排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D07-deepen-008）。本页按 MCP 工具权限与数据外发组织：验收命令为 `idf.py partition-table`，通过标准为「坏签名/截断镜像被拒绝」，核验日期 2026-12-16；算例口径种子 7852 示例：帧长 60 B、CRC16=0x80EC、RSSI -82 dBm、退避 4 s、输入约 1172 token/输出约 292 token（示例单价折算 USD 0.000702）。

## 事实速查与参数表：深化：OTA 签名/回滚/分区审查——面…（D07-deepen-008）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | LoRa/LoRaWAN 入网与距离排错 · 记录 D07-deepen-008 |
| 主题焦点 | MCP 工具权限与数据外发：围绕「OTA 签名/回滚/分区审查——面向LoRaWAN的操作与验收」补充 LoRa/LoRaWAN 入网与距离排错场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D07-deepen-008 |
| 关键参数/锚点 | EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8… · 记录 D07-deepen-008 |
| 寄存器/环境/约束 | SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）… · 记录 D07-deepen-008 |
| 主验证命令 | `idf.py partition-table` · 记录 D07-deepen-008 |
| 验收指标 | 坏签名/截断镜像被拒绝 · 记录 D07-deepen-008 |
| 适用版本/核验日期 | STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关；核验日期：2026-12-16 · 记录 D07-deepen-008 |

## 协议参数与错误码速查：深化：OTA 签名/回滚/分区审查——面向L…（D07-deepen-008）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关 | 页面对象 LoRaWAN（D07-deepen-008） |
| 关键参数与范围 | EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8 symbol；发射功率典型 14 dBm（按地区规范） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 符号时间 Tsym=2^SF/BW：SF7/BW125=1.024 ms、SF12/BW125=32.768 ms；LoRaWAN RX1=1 s、RX2=2 s；JoinAccept 延迟 5 s/6 s | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | SPI SCK/MISO/MOSI/NSS、DIO0/DIO1 中断、RESET、3.3 V 去耦、ANT 50 Ω π 型匹配、TCXO 供电可选 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700' ; mosquitto_sub -h localhost -t 'application/+/device/+/event/up' -v ; journalctl -u… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) lorawan: JoinRequest DevEUI=... DevNonce=0x1A2B ; W (6500) lorawan: JoinAccept not received, retry 1 ; E (9000) sx1276: SPI read RegOpMode=0x00 (expected 0x80) | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | SX1276 模块 + STM32/ESP32 开发板 + 频谱仪/功率计 + LoRaWAN 网关（EU868/US915）+ ChirpStack | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 7852 示例：帧长 60 B、CRC16=0x80EC、RSSI -82 dBm、退避 4 s、输入约 1172 token/输出约 292 token（示例单价折算 USD 0.000702） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | sx1276；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D07-deepen-008 的版本、链接与复查周期 |

## 事实与参数记录（D07-deepen-008）

- **事实 1：** 确认启用安全启动/签名校验并且公钥与签名私钥匹配；不能只校验 SHA-256 不验签。（D07-deepen-008）
- **事实 2：** 新固件启动后调用 esp_ota_mark_app_valid_cancel_rollback 前必须完成自检（网络、外设、配置）。（D07-deepen-008）
- **事实 3：** 分区表 ota_0/ota_1 大小足够且 otadata 状态机在异常断电后可恢复。（D07-deepen-008）
- **事实 4：** HTTPS OTA 服务器证书与系统时间校验不可关闭；下载长度与 SHA-256/签名要核对。（D07-deepen-008）
- **事实 5：** LoRa 符号时间 Tsym = 2^SF / BW：SF7 BW125 为 1.024 ms，SF12 BW125 为 32.768 ms。（D07-deepen-008）
- **事实 6：** SX1276 频率寄存器 RegFrf（0x06–0x08）满足 freq = Frf × 32 MHz / 2^19，例如 868.1 MHz 对应 Frf=0x6C8CCC 附近（按晶振校准）。（D07-deepen-008）
- **事实 7：** SX1276 RegOpMode（0x01）bit7=1 为 LoRa 模式，典型值 0x80；RegModemConfig1（0x1D）配置 BW 与 CR，RegModemConfig2（0x1E）配置 SF 与 CRC 使能。（D07-deepen-008）
- **事实 8：** LoRaWAN EU868 默认三个上行信道 868.1/868.3/868.5 MHz（BW125），支持 DR0(SF12)–DR5(SF7)；US915 使用 902–928 MHz，8 个下行信道 923.3–927.5 MHz。（D07-deepen-008）
- **事实 9：** 审查 OTA 镜像签名校验、分区切换、回滚确认与断电恢复：本页采用 LoRa/LoRaWAN 入网与距离排错作为落地对象，示例值均标注条件（D07-deepen-008）
- **事实 10：** 种子 7852 示例：帧长 60 B、CRC16=0x80EC、RSSI -82 dBm、退避 4 s、输入约 1172 token/输出约 292 token（示例单价折算 USD 0.000702）（D07-deepen-008）

## 对象拆解与边界：深化：OTA 签名/回滚/分区审查——面…（D07-deepen-008）

对「深化：OTA 签名/回滚/分区审查——面向LoRaWAN的操作与验收——MCP 工具权限与数据外发」而言（D07-deepen-008），最省时间的顺序是先核对 EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…，再按 MCP 工具权限与数据外发执行并保留 `idf.py partition-table` 的原始输出。（记录 S7852-7646/1） 风险前置检查：关闭签名校验仅靠 CRC；同时避免未确认有效导致健康固件也被回滚。两项都要写成失败注入或回归用例（补充：见「深化：OTA 签名/回滚/分区审查——面向LoRaWAN的操作与验收——MCP 工具权限与数据外发」）。（记录 S7852-7646/2）

现场核对项（D07-deepen-008）：ota 分区过小升级失败，同时保留 S7852-7646 的原始输出。复核 D07-deepen-008 时逐字确认：检查分区表 CSV 与 sdkconfig 回滚选项（S7852-7646）。将在新固件启动 3 s 内断电，重启验证自动回滚列为 D07-deepen-008 的必填证据（编号 S7852-7646）。

结合 MCP 工具权限与数据外发，确认启用安全启动/签名校验并且公钥与签名私钥匹配；不能只校验 SHA-256 不验签。（D07-deepen-008）；若与预期不符，按 S7852-7646 回到原始证据定位（D07-deepen-008）（补充：见「深化：OTA 签名/回滚/分区审查——面向LoRaWAN的操作与验收——MCP 工具权限与数据外发」）。结合 MCP 工具权限与数据外发，分区表 ota_0/ota_1 大小足够且 otadata 状态机在异常断电后可恢复。（D07-deepen-008）；若与预期不符，按 S7852-7646 回到原始证据定位（D07-deepen-008）（补充：见「深化：OTA 签名/回滚/分区审查——面向LoRaWAN的操作与验收——MCP 工具权限与数据外发」）。编号 S7852-7646（D07-deepen-008）的算例条件：CRC16=0x80EC，帧长 60 B，信号 -82 dBm，重试退避 4 s，预算 1172+292 token（USD 0.000702）（补充：见「深化：OTA 签名/回滚/分区审查——面向LoRaWAN的操作与验收——MCP 工具权限与数据外发」）。

若日志或抓包与预期不符，先复核 SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）… 与版本信息，再调整假设（D07-deepen-008）（补充：见「深化：OTA 签名/回滚/分区审查——面向LoRaWAN的操作与验收——MCP 工具权限与数据外发」）。（记录 S7852-7646/3） 记录 D07-deepen-008 的下一步：按 `idf.py partition-table` 复跑并保存输出；若仍失败，把关闭签名校验仅靠 CRC 写成最小反例。（记录 S7852-7646/4）

具体到 D07-deepen-008：LoRa 符号时间 Tsym = 2^SF / BW：SF7 BW125 为 1.024 ms，SF12 BW125 为 32.768 ms。（D07-deepen-008）。面向 LoRa/LoRaWAN 入网与距离排错，SX1276 RegOpMode（0x01）bit7=1 为 LoRa 模式，典型值 0x80；RegModemConfig1（0x1D）配置 BW 与 CR，RegModemConfig2（0x1E）配置 SF 与 CRC 使能（补充：见「深化：OTA 签名/回滚/分区审查——面向LoRaWAN的操作与验收——MCP 工具权限与数据外发」）。（D07-deepen-008）；若偏差超阈值，按 D07-deepen-008 的步骤回退（S7852-7646）。在 D07-deepen-008 的证据表中补一行：审查 OTA 镜像签名校验、分区切换、回滚确认与断电恢复：本页采用 LoRa/LoRaWAN 入网与距离排错作为落地对象，示例值均标注条件（D07-deepen-008）（编号 S7852-7646）。编号 S7852-7646（D07-deepen-008）的算例条件：CRC16=0x80EC，帧长 60 B，信号 -82 dBm，重试退避 4 s，预算 1172+292 token（USD 0.000702）（补充：见「深化：OTA 签名/回滚/分区审查——面向LoRaWAN的操作与验收——MCP 工具权限与数据外发」）。

面向 LoRa/LoRaWAN 入网与距离排错的「深化：OTA 签名/回滚/分区审查——面向LoRaWAN的操作与验收——MCP 工具权限与数据外发」（D07-deepen-008）：先列 MCP 工具权限与数据外发的输入/输出与判定阈值，再运行 `idf.py partition-table` 对照结果。（记录 S7852-7646/5） 编号 S7852-7646（D07-deepen-008）的算例条件：CRC16=0x80EC，帧长 60 B，信号 -82 dBm，重试退避 4 s，预算 1172+292 token（USD 0.000702）。本页 D07-deepen-008 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S7852-7646/6）

复核 D07-deepen-008 时逐字确认：EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8 symbol；发射功率典型 14 dBm（按地区规范）（S7852-7646）。面向 LoRa/LoRaWAN 入网与距离排错的交叉验证：符号时间 Tsym=2^SF/BW：SF7/BW125=1.024 ms、SF12/BW125=32.768 ms；LoRaWAN RX1=1 s、RX2=2 s；JoinAccept 延迟 5 s/6 s，与 S7852-7646 对应的日志/抓包时间窗一并归档（D07-deepen-008）。检查 D07-deepen-008 时不要漏掉：典型故障现象：OTAA join 一直失败；把它对应到编号 S7852-7646 的命令输出。

## 关键结论与口径（8 条）（D07-deepen-008）

1. **范围与完成定义。** 处理「深化：OTA 签名/回滚/分区审查——面向LoRaWAN的操作与验收——MCP 工具权限与数据外发」时先固定完成定义：以 `idf.py partition-table` 复跑并满足「坏签名/截断镜像被拒绝」，改动范围限定在 LoRa/LoRaWAN 入网与距离排错，不顺手修改无关模块。记录 D07-deepen-008：对象 LoRa/LoRaWAN 入网与距离排错，方法 MCP 工具权限与数据外发，验收命令 `idf.py partition-table`。
2. **输入证据与上下文。** 把 Semtech SX1276 产品页的适用版本、章节与本地 `idf.py partition-table` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 review-ota-signature-mcp-perm，来源锚点 Semtech SX1276 产品页，算例/预算种子 7852 示例：帧长 60 B、CRC16=0x80EC、RSSI -82 dBm、退避 4 s、输入约 1172 token/输出约 292 token（示例单价折算 USD 0.000702）。
3. **事实参数与口径。** 引用官方来源 Semtech SX1276 产品页时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D07-deepen-008：EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…；寄存器/字段 SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D07-deepen-008：先执行 `idf.py partition-table` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D07-deepen-008）：坏签名/截断镜像被拒绝；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D07-deepen-008）：关闭签名校验仅靠 CRC；次级风险未确认有效导致健康固件也被回滚。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D07-deepen-008）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D07-deepen-008）：下次重跑 `idf.py partition-table`，更新来源日期与遗留项清单。

## 复现脚本与模块模板（D07-deepen-008）

以下命令按 LoRa/LoRaWAN 入网与距离排错与 MCP 工具权限与数据外发的路径改写后执行，输出与版本需保存到证据目录（记录 D07-deepen-008）（补充：见「深化：OTA 签名/回滚/分区审查——面向LoRaWAN的操作与验收——MCP 工具权限与数据外发」）。

```bash
idf.py partition-table
esp_ota_get_state_partition 日志检查
openssl dgst -sha256 build/app.bin
curl -I https://ota.example/fw.bin
tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'
mosquitto_sub -h localhost -t 'application/+/device/+/event/up' -v
# 证据保存与校验：种子 7852 示例：帧长 60 B、CRC16=0x80EC、RSSI -82 dBm、退避 4 s、输入约 1172 token/输出约 292 token（示例单价折算 USD 0.000702）
sha256sum evidence_D07-deepen-008.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D07-deepen-008）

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

## 判定矩阵与证据（D07-deepen-008）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：OTA 签名/回滚/分区审查——面向LoRaW…」核对：OTAA join 失败 | DevEUI/AppEUI/AppKey 不匹配或网关未转发 JoinRequest | 网关日志 + Wireshark udp 1700 | JoinRequest 到达 network server 且 JoinAccept 在… |
| 检查维度 2 | 「深化：OTA 签名/回滚/分区审查——面向LoRaW…」核对：网关收不到 uplink | 频点/带宽/SF/同步字与网络不一致 | 频谱仪 + SX1276 寄存器读回 | VPN 频点误差 <±10 kHz 且 BW/SF 匹配 |
| 检查维度 3 | 「深化：OTA 签名/回滚/分区审查——面向LoRaW…」核对：距离短 | 天线匹配差、PA 配置低或环境遮挡 | 功率计测发射功率 + RSSI/SNR | 传导功率接近配置值，室外视距达到规格 |
| 检查维度 4 | 「深化：OTA 签名/回滚/分区审查——面向LoRaW…」核对：坏签名/截断镜像被拒绝 | 是否满足「坏签名/截断镜像被拒绝」 | 命令 `idf.py partition-table` 输出/日志 | 通过 / 需复核（D07-deepen-008） |
| 检查维度 5 | 「深化：OTA 签名/回滚/分区审查——面向LoRaW…」核对：启动自检失败自动回滚 | 是否满足「启动自检失败自动回滚」 | 命令 `idf.py partition-table` 输出/日志 | 通过 / 需复核（D07-deepen-008） |

## 成本与时间口径（D07-deepen-008）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1172 token / 输出约 292 token | 按示例单价折算 USD 0.000702；种子 7852 示例：帧长 60 B、CRC16=0x80EC、RSSI -82 dBm、退避 4 s、输入约 1172 token/输出约 292 token（示例单价折算 USD 0.000702） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -82 dBm，帧长 60 B，CRC16=0x80EC | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D07-deepen-008 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D07-deepen-008）

- **误区 1：** 把「关闭签名校验仅靠 CRC」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D07-deepen-008）。纠正：未确认有效导致健康固件也被回滚（记录 D07-deepen-008）。
- **误区 2：** 未核对版本与来源就引用参数：Semtech SX1276 产品页的适用版本/章节需与 LoRa/LoRaWAN 入网与距离排错匹配（D07-deepen-008）。纠正：ota 分区过小升级失败（记录 D07-deepen-008）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖未确认有效导致健康固件也被回滚，必须保留失败输出与 diff（D07-deepen-008）。纠正：回滚后未上报导致重复下载坏包（记录 D07-deepen-008）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 7852 示例：帧长 60 B、CRC16=0x80EC、RSSI -82 dBm、退避 4 s、输入约 1172 token/输出约 292 token（示例单价折算 USD 0.000702） 仅作口径说明，上板需仪器与环境记录（D07-deepen-008）。纠正：EU868 频点/占空比与地区参数不匹配（记录 D07-deepen-008）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D07-deepen-008）。纠正：AppKey/DevEUI 使用 LSB/MSB 字节序错误（记录 D07-deepen-008）。

## 核对清单（D07-deepen-008）

- [ ] 坏签名/截断镜像被拒绝（D07-deepen-008）
- [ ] 启动自检失败自动回滚（D07-deepen-008）
- [ ] 断电任意时刻不死机（D07-deepen-008）
- [ ] 版本上报与分区状态一致（D07-deepen-008）
- [ ] OTAA 3 次内入网成功且 DevAddr 正确（D07-deepen-008）
- [ ] 连续 100 帧上报丢包 <2%（D07-deepen-008）
- [ ] 已保存 `idf.py partition-table` 的原始输出、退出码与版本/日期（2026-12-16）（D07-deepen-008）
- [ ] 已核对 Semtech SX1276 产品页的适用版本/章节并标注来源（D07-deepen-008）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D07-deepen-008）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D07-deepen-008）

## 关联页面（D07-deepen-008）

- 基础页：[r05-008-review-ota-signature.md](r05-008-review-ota-signature.md)
- 同模块关联：[r05-deepen-002-review-tls-config-failure-postmortem.md](r05-deepen-002-review-tls-config-failure-postmortem.md)
- 跨模块阅读 D10：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D09）：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)
- 跨模块入口（D12）：[r05-001-token-metering-mqtt.md](../d12-cost-quota/r05-001-token-metering-mqtt.md)

## 来源与口径核对（D07-deepen-008）

以下来源用于「深化：OTA 签名/回滚/分区审查——面向LoRaWAN的操作与…」 口径核对（记录 D07-deepen-008），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Semtech SX1276 产品页：[https://www.semtech.com/products/wireless-rf/lora-connect/sx1276](https://www.semtech.com/products/wireless-rf/lora-connect/sx1276)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-deepen-008）
- LoRaWAN 规范 1.0.3：[https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/](https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-deepen-008）
- ESP-IDF SPI Master 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-deepen-008）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-deepen-008）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-deepen-008）

---

**上一篇**：[BLE GATT/GAP 连接与通知场景下的日志与抓包中的凭据泄漏审查——抓包/串口命令审](./r05-deepen-007-review-log-secrets-capture-perm.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[专题：中断/DMA/共享缓冲竞态审查（以太网 PHY）——模型路由、上下文窗口与长](./r05-deepen-009-review-isr-dma-race-routing-context.md)
