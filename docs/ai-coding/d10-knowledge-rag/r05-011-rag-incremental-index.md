---
title: "增量索引与版本更新：LoRaWAN 实战"
description: "手册/日志/错误码更新时增量重建索引并校验一致性；结合 LoRa/LoRaWAN 入网与距离排错（STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关）给出可执行命令…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d10", "知识库与 RAG", "lorawan", "topic/lorawan"]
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

# 增量索引与版本更新：LoRaWAN 实战

「增量索引与版本更新：LoRaWAN 实战」不假设读者已记住手册细节，因此把对象「LoRa/LoRaWAN 入网与距离排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D10-new-011）。本页按增量索引与版本更新组织：验收命令为 `python3 tools/index_update.py --manifest docs.json --out kb_v2`，通过标准为「删除文档后旧块 0 残留」，核验日期 2026-12-16；算例口径种子 1184 示例：帧长 112 B、CRC16=0xD2A0、RSSI -69 dBm、退避 16 s、输入约 1504 token/输出约 344 token（示例单价折算 USD 0.000864）。

## 场景事实卡：增量索引与版本更新：LoRaWAN…（D10-new-011）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | LoRa/LoRaWAN 入网与距离排错 · 记录 D10-new-011 |
| 主题焦点 | 手册/日志/错误码更新时增量重建索引并校验一致性；结合 LoRa/LoRaWAN 入网与距离排错（STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) /… · 记录 D10-new-011 |
| 关键参数/锚点 | EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8… · 记录 D10-new-011 |
| 寄存器/环境/约束 | SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）… · 记录 D10-new-011 |
| 主验证命令 | `python3 tools/index_update.py --manifest docs.json --out kb_v2` · 记录 D10-new-011 |
| 验收指标 | 删除文档后旧块 0 残留 · 记录 D10-new-011 |
| 适用版本/核验日期 | STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关；核验日期：2026-12-16 · 记录 D10-new-011 |

## 协议参数与错误码速查：增量索引与版本更新：LoRaWAN …（D10-new-011）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关 | 页面对象 LoRaWAN（D10-new-011） |
| 关键参数与范围 | EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8 symbol；发射功率典型 14 dBm（按地区规范） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 符号时间 Tsym=2^SF/BW：SF7/BW125=1.024 ms、SF12/BW125=32.768 ms；LoRaWAN RX1=1 s、RX2=2 s；JoinAccept 延迟 5 s/6 s | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | SPI SCK/MISO/MOSI/NSS、DIO0/DIO1 中断、RESET、3.3 V 去耦、ANT 50 Ω π 型匹配、TCXO 供电可选 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700' ; mosquitto_sub -h localhost -t 'application/+/device/+/event/up' -v ; journalctl -u… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) lorawan: JoinRequest DevEUI=... DevNonce=0x1A2B ; W (6500) lorawan: JoinAccept not received, retry 1 ; E (9000) sx1276: SPI read RegOpMode=0x00 (expected 0x80) | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | SX1276 模块 + STM32/ESP32 开发板 + 频谱仪/功率计 + LoRaWAN 网关（EU868/US915）+ ChirpStack | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 1184 示例：帧长 112 B、CRC16=0xD2A0、RSSI -69 dBm、退避 16 s、输入约 1504 token/输出约 344 token（示例单价折算 USD 0.000864） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | sx1276；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D10-new-011 的版本、链接与复查周期 |

## 本页事实清单（D10-new-011）

- **事实 1：** 按文档哈希/更新时间判定增量，记录索引版本与构建时间。（D10-new-011）
- **事实 2：** 删除/替换文档时同步删除旧块，避免新旧版本同时被召回。（D10-new-011）
- **事实 3：** 重建后自动跑评估集回归，指标下降回滚上一索引版本。（D10-new-011）
- **事实 4：** 索引变更写变更日志（文档、版本、块数、评估结果）。（D10-new-011）
- **事实 5：** LoRa 符号时间 Tsym = 2^SF / BW：SF7 BW125 为 1.024 ms，SF12 BW125 为 32.768 ms。（D10-new-011）
- **事实 6：** SX1276 频率寄存器 RegFrf（0x06–0x08）满足 freq = Frf × 32 MHz / 2^19，例如 868.1 MHz 对应 Frf=0x6C8CCC 附近（按晶振校准）。（D10-new-011）
- **事实 7：** SX1276 RegOpMode（0x01）bit7=1 为 LoRa 模式，典型值 0x80；RegModemConfig1（0x1D）配置 BW 与 CR，RegModemConfig2（0x1E）配置 SF 与 CRC 使能。（D10-new-011）
- **事实 8：** LoRaWAN EU868 默认三个上行信道 868.1/868.3/868.5 MHz（BW125），支持 DR0(SF12)–DR5(SF7)；US915 使用 902–928 MHz，8 个下行信道 923.3–927.5 MHz。（D10-new-011）
- **事实 9：** 手册/日志/错误码更新时增量重建索引并校验一致性：本页采用 LoRa/LoRaWAN 入网与距离排错作为落地对象，示例值均标注条件（D10-new-011）
- **事实 10：** 种子 1184 示例：帧长 112 B、CRC16=0xD2A0、RSSI -69 dBm、退避 16 s、输入约 1504 token/输出约 344 token（示例单价折算 USD 0.000864）（D10-new-011）

## 场景拆解与工程边界：增量索引与版本更新：LoRaWAN…（D10-new-011）

页面 D10-new-011 面向需要交付结果的读者：核心是 LoRa/LoRaWAN 入网与距离排错的增量索引与版本更新，参数按 EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8… 核对，种子 1184 示例：帧长 112 B、CRC16=0xD2A0、RSSI -69 dBm、退避 16 s、输入约 1504 token/输出约 344 token（示例单价折算 USD 0.000864）。（记录 S1184-3762/1） 团队复用时把本页的检查清单和模板放入 LoRa/LoRaWAN 入网与距离排错的证据包，并在合并前核对权限、脱敏与成本口径。（记录 S1184-3762/2）

记录 D10-new-011 的关键前提：日志样例：W (6500) lorawan: JoinAccept not received, retry 1；对应 S1184-3762 的证据文件。在 D10-new-011 的证据表中补一行：删除文档后旧块 0 残留（编号 S1184-3762）。记录 D10-new-011 的关键前提：按文档哈希/更新时间判定增量，记录索引版本与构建时间。（D10-new-011）；对应 S1184-3762 的证据文件。

从风险控制角度，删除/替换文档时同步删除旧块，避免新旧版本同时被召回。（D10-new-011）；在 D10-new-011 中把它写成失败注入或回归用例（S1184-3762）。结合 LoRa/LoRaWAN 入网与距离排错的现场条件，索引变更写变更日志（文档、版本、块数、评估结果）。（D10-new-011）；在 D10-new-011 中以 `python3 tools/index_update.py --manifest docs.json --out kb_v2` 复验并登记 S1184-3762。本页 D10-new-011 的种子算例（S1184-3762）：帧长 112 B、CRC16=0xD2A0、RSSI -69 dBm、退避 16 s、输入约 1504 token/输出约 344 token（USD 0.000864）（补充：见「增量索引与版本更新：LoRaWAN 实战」）。

事实依据来自 Semtech SX1276 产品页与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数 EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…（补充：见「增量索引与版本更新：LoRaWAN 实战」）。（记录 S1184-3762/3） 归档时保留成功路径、失败尝试与最终 diff；下次遇到同类 LoRa/LoRaWAN 入网与距离排错故障先读本页清单避免重复踩坑。（记录 S1184-3762/4）

把以下内容写入 D10-new-011 的复现记录：SX1276 频率寄存器 RegFrf（0x06–0x08）满足 freq = Frf × 32 MHz / 2^19，例如 868.1 MHz 对应 Frf=0x6C8CCC 附近（按晶振校准）。（D10-new-011）（S1184-3762）。面向 LoRa/LoRaWAN 入网与距离排错的交叉验证：LoRaWAN EU868 默认三个上行信道 868.1/868.3/868.5 MHz（BW125），支持 DR0(SF12)–DR5(SF7)；US915 使用 902–928 MHz，8 个下行信道 923.3–927.5 MHz。（D10-new-011），与 S1184-3762 对应的日志/抓包时间窗一并归档（D10-new-011）。将种子 1184 示例：帧长 112 B、CRC16=0xD2A0、RSSI -69 dBm、退避 16 s、输入约 1504 token/输出约 344 token（示例单价折算 USD 0.000864）（D10-new-011） 列为 D10-new-011 的必填证据（编号 S1184-3762）。本页 D10-new-011 的种子算例（S1184-3762）：帧长 112 B、CRC16=0xD2A0、RSSI -69 dBm、退避 16 s、输入约 1504 token/输出约 344 token（USD 0.000864）（补充：见「增量索引与版本更新：LoRaWAN 实战」）。

把「增量索引与版本更新：LoRaWAN 实战」当作一次可复跑的小工程（D10-new-011）：对象 LoRa/LoRaWAN 入网与距离排错，关键约束 EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…，并用增量索引与版本更新固定变量。（记录 S1184-3762/5） 对 D10-new-011 的预算口径（S1184-3762）：输入 1504 token、输出 344 token、折算 USD 0.000864；伴随 0xD2A0/112 B/-69 dBm/16 s 的复算参数。复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新（补充：见「增量索引与版本更新：LoRaWAN 实战」）。（记录 S1184-3762/6）

围绕 D10-new-011，SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）、RegPayloadLength 0x22、RegFifo 0x00；该条对应记录编号 S1184-3762。另一条可核验信息：SX1276 模块 + STM32/ESP32 开发板 + 频谱仪/功率计 + LoRaWAN 网关（EU868/US915）+ ChirpStack；它决定 LoRa/LoRaWAN 入网与距离排错的排错顺序与回退点（D10-new-011 / S1184-3762）（补充：见「增量索引与版本更新：LoRaWAN 实战」）。现场记录要点：典型故障现象：上报距离只有 200 m；填写时附上 D10-new-011 与编号 S1184-3762。

## 落地步骤要点（8 条）（D10-new-011）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `python3 tools/index_update.py --manifest docs.json --out kb_v2` 的退出码/摘要，再决定是否修改配置或代码。记录 D10-new-011：对象 LoRa/LoRaWAN 入网与距离排错，方法增量索引与版本更新，验收命令 `python3 tools/index_update.py --manifest docs.json --out kb_v2`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 rag-incremental-index，来源锚点 Semtech SX1276 产品页，算例/预算种子 1184 示例：帧长 112 B、CRC16=0xD2A0、RSSI -69 dBm、退避 16 s、输入约 1504 token/输出约 344 token（示例单价折算 USD 0.000864）。
3. **事实参数与口径。** 参数与寄存器以 SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）… 为准，写清单位、位宽与条件（如 EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…）；涉及写 1 清除/只读位需回读确认。核验口径 D10-new-011：EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…；寄存器/字段 SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `python3 tools/index_update.py --manifest docs.json --out kb_v2` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D10-new-011：先执行 `python3 tools/index_update.py --manifest docs.json --out kb_v2` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖删除文档后旧块 0 残留与异常路径；保留 `python3 tools/index_update.py --manifest docs.json --out kb_v2` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D10-new-011）：删除文档后旧块 0 残留；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D10-new-011）：旧版块残留导致答案混杂；次级风险增量失败无告警。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D10-new-011）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D10-new-011）：下次重跑 `python3 tools/index_update.py --manifest docs.json --out kb_v2`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D10-new-011）

以下命令按 LoRa/LoRaWAN 入网与距离排错与增量索引与版本更新的路径改写后执行，输出与版本需保存到证据目录（记录 D10-new-011）。

```bash
python3 tools/index_update.py --manifest docs.json --out kb_v2
python3 tools/rag_eval.py --index kb_v2 --suite eval.json
sha256sum kb_v2/manifest.json
tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'
mosquitto_sub -h localhost -t 'application/+/device/+/event/up' -v
# 证据保存与校验：种子 1184 示例：帧长 112 B、CRC16=0xD2A0、RSSI -69 dBm、退避 16 s、输入约 1504 token/输出约 344 token（示例单价折算 USD 0.000864）
sha256sum evidence_D10-new-011.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D10-new-011）

```json
{
  "topic": "rag-incremental-index",
  "domain": "lorawan",
  "steps": [
    "建立文档-块与哈希映射。",
    "实现增量更新与删除。"
  ],
  "checks": [
    "删除文档后旧块 0 残留",
    "评估指标不回退",
    "变更日志完整"
  ],
  "source": "Semtech SX1276 产品页",
  "verified_at": "2026-12-16"
}
```

## 核对、判定与证据矩阵（D10-new-011）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「增量索引与版本更新：LoRaWAN 实战」核对：OTAA join 失败 | DevEUI/AppEUI/AppKey 不匹配或网关未转发 JoinRequest | 网关日志 + Wireshark udp 1700 | JoinRequest 到达 network server 且 JoinAccept 在… |
| 检查维度 2 | 「增量索引与版本更新：LoRaWAN 实战」核对：网关收不到 uplink | 频点/带宽/SF/同步字与网络不一致 | 频谱仪 + SX1276 寄存器读回 | VPN 频点误差 <±10 kHz 且 BW/SF 匹配 |
| 检查维度 3 | 「增量索引与版本更新：LoRaWAN 实战」核对：距离短 | 天线匹配差、PA 配置低或环境遮挡 | 功率计测发射功率 + RSSI/SNR | 传导功率接近配置值，室外视距达到规格 |
| 检查维度 4 | 「增量索引与版本更新：LoRaWAN 实战」核对：删除文档后旧块 0 残留 | 是否满足「删除文档后旧块 0 残留」 | 命令 `python3 tools/index_update.py --manifest… | 通过 / 需复核（D10-new-011） |
| 检查维度 5 | 「增量索引与版本更新：LoRaWAN 实战」核对：评估指标不回退 | 是否满足「评估指标不回退」 | 命令 `python3 tools/index_update.py --manifest… | 通过 / 需复核（D10-new-011） |

## 预算与权限边界表（D10-new-011）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1504 token / 输出约 344 token | 按示例单价折算 USD 0.000864；种子 1184 示例：帧长 112 B、CRC16=0xD2A0、RSSI -69 dBm、退避 16 s、输入约 1504 token/输出约 344 token（示例单价折算 USD 0.000864） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -69 dBm，帧长 112 B，CRC16=0xD2A0 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D10-new-011 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 失败样例与纠正（D10-new-011）

- **误区 1：** 把「旧版块残留导致答案混杂」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D10-new-011）。纠正：增量失败无告警（记录 D10-new-011）。
- **误区 2：** 未核对版本与来源就引用参数：Semtech SX1276 产品页的适用版本/章节需与 LoRa/LoRaWAN 入网与距离排错匹配（D10-new-011）。纠正：评估不回滚（记录 D10-new-011）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖增量失败无告警，必须保留失败输出与 diff（D10-new-011）。纠正：版本记录缺失无法追溯（记录 D10-new-011）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 1184 示例：帧长 112 B、CRC16=0xD2A0、RSSI -69 dBm、退避 16 s、输入约 1504 token/输出约 344 token（示例单价折算 USD 0.000864） 仅作口径说明，上板需仪器与环境记录（D10-new-011）。纠正：EU868 频点/占空比与地区参数不匹配（记录 D10-new-011）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D10-new-011）。纠正：AppKey/DevEUI 使用 LSB/MSB 字节序错误（记录 D10-new-011）。

## 验收核对表（D10-new-011）

- [ ] 删除文档后旧块 0 残留（D10-new-011）
- [ ] 评估指标不回退（D10-new-011）
- [ ] 变更日志完整（D10-new-011）
- [ ] 可回滚上一版本（D10-new-011）
- [ ] OTAA 3 次内入网成功且 DevAddr 正确（D10-new-011）
- [ ] 连续 100 帧上报丢包 <2%（D10-new-011）
- [ ] 已保存 `python3 tools/index_update.py --manifest docs.json --out kb_v2` 的原始输出、退出码与版本/日期（2026-12-16）（D10-new-011）
- [ ] 已核对 Semtech SX1276 产品页的适用版本/章节并标注来源（D10-new-011）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D10-new-011）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D10-new-011）

## 关联阅读（D10-new-011）

- 同模块关联：[r05-008-rag-hybrid-search.md](r05-008-rag-hybrid-search.md)
- 跨模块阅读 D13：[r05-001-secret-leak-triage.md](../d13-security-compliance/r05-001-secret-leak-triage.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D12）：[r05-001-token-metering-mqtt.md](../d12-cost-quota/r05-001-token-metering-mqtt.md)
- 跨模块入口（D15）：[r05-001-fw-wifi-provision.md](../d15-embedded-hardware/r05-001-fw-wifi-provision.md)

## 来源与访问日期（D10-new-011）

以下来源用于「增量索引与版本更新：LoRaWAN 实战」 口径核对（记录 D10-new-011），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Semtech SX1276 产品页：[https://www.semtech.com/products/wireless-rf/lora-connect/sx1276](https://www.semtech.com/products/wireless-rf/lora-connect/sx1276)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-011）
- LoRaWAN 规范 1.0.3：[https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/](https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-011）
- ESP-IDF SPI Master 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-011）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-011）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D10-new-011）

---

**上一篇**：[BLE GATT项目知识库权限隔离指南](./r05-010-rag-access-control.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[以太网 PHY/RJ45 链路与 RMII场景下的RAG 评估集与指标](./r05-012-rag-eval-set.md)
