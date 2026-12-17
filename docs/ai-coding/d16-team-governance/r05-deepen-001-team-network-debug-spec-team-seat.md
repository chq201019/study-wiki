---
title: "深化：团队网络调试规范：LoRaWAN R05 实战——团队席位、成本与退出迁移"
description: "团队席位、成本与退出迁移：围绕「团队网络调试规范：LoRaWAN R05 实战」补充 LoRa/LoRaWAN 入网与距离排错 场景的失败证据、对比维度、团队清单与可复现记录（第2层 R05，核验日期 2026-12-16）。"
tags: ["ai-coding", "branch/d", "module/d16", "round/r05", "团队流程与治理", "深化", "r05-独立深化", "lorawan", "topic/lorawan"]
category: AI 辅助开发
round: R05
updated: 2026-12-16
verified_at: 2026-12-16
deepened_in: 第2层R05
base_page: "d16-team-governance/r05-001-team-network-debug-spec.md"
sources:
  - "Semtech SX1276 产品页 · https://www.semtech.com/products/wireless-rf/lora-connect/sx1276 · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "LoRaWAN 规范 1.0.3 · https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/ · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "ESP-IDF SPI Master 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "tcpdump 手册页 · https://www.tcpdump.org/manpages/tcpdump.1.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 深化：团队网络调试规范：LoRaWAN R05 实战——团队席位、成本与退出迁移

「深化：团队网络调试规范：LoRaWAN R05 实战——团队席位、成本与退出迁移」不假设读者已记住手册细节，因此把对象「LoRa/LoRaWAN 入网与距离排错」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D16-deepen-001）。 本页按 团队席位、成本与退出迁移 组织：验收命令为 `python3 tools/debug_pack_check.py debug_pack/`，通过标准为「采集模板覆盖四类证据」，核验日期 2026-12-16；算例口径 种子 6281 示例：帧长 49 B、CRC16=0xB7B9、RSSI -51 dBm、退避 2 s、输入约 1001 token/输出约 161 token（示例单价折算 USD 0.000494）。

## 事实速查与参数表：深化：团队网络调试规范：LoRaWAN…（D16-deepen-001）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | LoRa/LoRaWAN 入网与距离排错 · 记录 D16-deepen-001 |
| 主题焦点 | 团队席位、成本与退出迁移：围绕「团队网络调试规范：LoRaWAN R05 实战」补充 LoRa/LoRaWAN 入网与距离排错 场景的失败证据、对比维度、团队清单与可复现记录 · 记录 D16-deepen-001 |
| 关键参数/锚点 | EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8… · 记录 D16-deepen-001 |
| 寄存器/环境/约束 | SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）… · 记录 D16-deepen-001 |
| 主验证命令 | `python3 tools/debug_pack_check.py debug_pack/` · 记录 D16-deepen-001 |
| 验收指标 | 采集模板覆盖四类证据 · 记录 D16-deepen-001 |
| 适用版本/核验日期 | STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关；核验日期：2026-12-16 · 记录 D16-deepen-001 |

## 现场速查卡：深化：团队网络调试规范：LoRaWAN…（D16-deepen-001）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+SX1262 (SPI) / ESP32-S3+SX1276 (SPI) / RP2040+SX1262 / SX1302 网关 | 页面对象 LoRaWAN（D16-deepen-001） |
| 关键参数与范围 | EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8 symbol；发射功率典型 14 dBm（按地区规范） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | 符号时间 Tsym=2^SF/BW：SF7/BW125=1.024 ms、SF12/BW125=32.768 ms；LoRaWAN RX1=1 s、RX2=2 s；JoinAccept 延迟 5 s/6 s | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | SPI SCK/MISO/MOSI/NSS、DIO0/DIO1 中断、RESET、3.3 V 去耦、ANT 50 Ω π 型匹配、TCXO 供电可选 | 按板级设计与数据手册检查 |
| 常用命令 | tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700' ; mosquitto_sub -h localhost -t 'application/+/device/+/event/up' -v ; journalctl -u… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) lorawan: JoinRequest DevEUI=... DevNonce=0x1A2B ; W (6500) lorawan: JoinAccept not received, retry 1 ; E (9000) sx1276: SPI read RegOpMode=0x00 (expected 0x80) | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | SX1276 模块 + STM32/ESP32 开发板 + 频谱仪/功率计 + LoRaWAN 网关（EU868/US915）+ ChirpStack | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 6281 示例：帧长 49 B、CRC16=0xB7B9、RSSI -51 dBm、退避 2 s、输入约 1001 token/输出约 161 token（示例单价折算 USD 0.000494） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | sx1276；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D16-deepen-001 的版本、链接与复查周期 |

## 可核验事实清单（D16-deepen-001）

- **事实 1：** 规定采集清单：问题描述、版本/commit、硬件接线、网络拓扑、日志时间窗、pcap 摘要与复现脚本。（D16-deepen-001）
- **事实 2：** 规定统一工具版本与命令模板（tcpdump/tshark/idf.py monitor/mosquitto_sub）。（D16-deepen-001）
- **事实 3：** 规定敏感数据处理：密码/token/私钥/MAC/IP 脱敏规则与访问审批。（D16-deepen-001）
- **事实 4：** 规定提交给 AI 的上下文包格式与脱敏检查，避免把原始大文件直接贴出。（D16-deepen-001）
- **事实 5：** LoRa 符号时间 Tsym = 2^SF / BW：SF7 BW125 为 1.024 ms，SF12 BW125 为 32.768 ms。（D16-deepen-001）
- **事实 6：** SX1276 频率寄存器 RegFrf（0x06–0x08）满足 freq = Frf × 32 MHz / 2^19，例如 868.1 MHz 对应 Frf=0x6C8CCC 附近（按晶振校准）。（D16-deepen-001）
- **事实 7：** SX1276 RegOpMode（0x01）bit7=1 为 LoRa 模式，典型值 0x80；RegModemConfig1（0x1D）配置 BW 与 CR，RegModemConfig2（0x1E）配置 SF 与 CRC 使能。（D16-deepen-001）
- **事实 8：** LoRaWAN EU868 默认三个上行信道 868.1/868.3/868.5 MHz（BW125），支持 DR0(SF12)–DR5(SF7)；US915 使用 902–928 MHz，8 个下行信道 923.3–927.5 MHz。（D16-deepen-001）
- **事实 9：** 制定抓包/日志/串口采集与提交的统一规范：本页采用 LoRa/LoRaWAN 入网与距离排错 作为落地对象，示例值均标注条件（D16-deepen-001）
- **事实 10：** 种子 6281 示例：帧长 49 B、CRC16=0xB7B9、RSSI -51 dBm、退避 2 s、输入约 1001 token/输出约 161 token（示例单价折算 USD 0.000494）（D16-deepen-001）

## 适用场景与风险边界：深化：团队网络调试规范：LoRaWAN…（D16-deepen-001）

「深化：团队网络调试规范：LoRaWAN R05 实战——团队席位、成本与退出迁移」（D16-deepen-001）不假设读者记住手册细节，先把 LoRa/LoRaWAN 入网与距离排错 的寄存器/协议字段与 团队席位、成本与退出迁移 的观测点放到同一证据目录。（记录 S6281-1855/1） 团队复用时把本页的检查清单和模板放入 LoRa/LoRaWAN 入网与距离排错 的证据包，并在合并前核对权限、脱敏与成本口径。（记录 S6281-1855/2）

检查 D16-deepen-001 时不要漏掉：SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）、RegModemConfig2 0x1E（SF/CRC）、RegPayloadLength 0x22、RegFifo 0x00；把它对应到编号 S6281-1855 的命令输出。 在 D16-deepen-001 的核查（编号 S6281-1855）中，SX1276 模块 + STM32/ESP32 开发板 + 频谱仪/功率计 + LoRaWAN 网关（EU868/US915）+ ChirpStack。 将 典型故障现象：上报距离只有 200 m 列为 D16-deepen-001 的必填证据（编号 S6281-1855）。

另一条可核验信息：典型故障现象：网关收不到 uplink；它决定 LoRa/LoRaWAN 入网与距离排错 的排错顺序与回退点（D16-deepen-001 / S6281-1855）（补充：见「深化：团队网络调试规范：LoRaWAN R05 实战——团队席位、成本与退出迁移」）。 面向 LoRa/LoRaWAN 入网与距离排错 的交叉验证：日志样例：W (6500) lorawan: JoinAccept not received, retry 1，与 S6281-1855 对应的日志/抓包时间窗一并归档（D16-deepen-001）。 本页 D16-deepen-001 的种子算例（S6281-1855）：帧长 49 B、CRC16=0xB7B9、RSSI -51 dBm、退避 2 s、输入约 1001 token/输出约 161 token（USD 0.000494）。

执行顺序采用单变量：先记录基线 `python3 tools/debug_pack_check.py debug_pack/`，再改一个配置/字段，再复跑并对比差异；失败假设逐条记录（补充：见「深化：团队网络调试规范：LoRaWAN R05 实战——团队席位、成本与退出迁移」）。（记录 S6281-1855/3） 完成后把本页 D16-deepen-001 的清单、来源与复查日期归档，供下次同类问题直接引用。（记录 S6281-1855/4）

记录 D16-deepen-001 的关键前提：各人抓包过滤/时间戳不一致；对应 S6281-1855 的证据文件。 从 LoRa/LoRaWAN 入网与距离排错 的观测点出发，规定采集清单：问题描述、版本/commit、硬件接线、网络拓扑、日志时间窗、pcap 摘要与复现脚本。（D16-deepen-001）；D16-deepen-001 的复跑结果记入 S6281-1855。 本页证据要求写明：规定敏感数据处理：密码/token/私钥/MAC/IP 脱敏规则与访问审批。（D16-deepen-001），并据此记录 S6281-1855。 编号 S6281-1855（D16-deepen-001）的算例条件：CRC16=0xB7B9，帧长 49 B，信号 -51 dBm，重试退避 2 s，预算 1001+161 token（USD 0.000494）。

本页 D16-deepen-001 处理「深化：团队网络调试规范：LoRaWAN R05 实战——团队席位、成本与退出迁移」，对象锁定为 LoRa/LoRaWAN 入网与距离排错，方法以 团队席位、成本与退出迁移 为主线，先固定 种子 6281 示例：帧长 49 B、CRC16=0xB7B9、RSSI -51 dBm、退避 2 s、输入约 1001 token/输出约 161 token（示例单价折算 USD 0.000494）。（记录 S6281-1855/5） 对 D16-deepen-001 的预算口径（S6281-1855）：输入 1001 token、输出 161 token、折算 USD 0.000494；伴随 0xB7B9/49 B/-51 dBm/2 s 的复算参数。 复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新（补充：见「深化：团队网络调试规范：LoRaWAN R05 实战——团队席位、成本与退出迁移」）。（记录 S6281-1855/6）

具体到 D16-deepen-001：LoRa 符号时间 Tsym = 2^SF / BW：SF7 BW125 为 1.024 ms，SF12 BW125 为 32.768 ms。（D16-deepen-001）。 结合 LoRa/LoRaWAN 入网与距离排错 的现场条件，SX1276 RegOpMode（0x01）bit7=1 为 LoRa 模式，典型值 0x80；RegModemConfig1（0x1D）配置 BW 与 CR，RegModemConfig2（0x1E）配置 SF 与 CRC 使能（补充：见「深化：团队网络调试规范：LoRaWAN R05 实战——团队席位、成本与退出迁移」）。（D16-deepen-001）；在 D16-deepen-001 中以 `python3 tools/debug_pack_check.py debug_pack/` 复验并登记 S6281-1855。 本页证据要求写明：制定抓包/日志/串口采集与提交的统一规范：本页采用 LoRa/LoRaWAN 入网与距离排错 作为落地对象，示例值均标注条件（D16-deepen-001），并据此记录 S6281-1855。

## 交付要点（8 条）（D16-deepen-001）

1. **范围与完成定义。** 处理「深化：团队网络调试规范：LoRaWAN R05 实战——团队席位、成本与退出迁移」时先固定完成定义：以 `python3 tools/debug_pack_check.py debug_pack/` 复跑并满足「采集模板覆盖四类证据」，改动范围限定在 LoRa/LoRaWAN 入网与距离排错，不顺手修改无关模块。 记录 D16-deepen-001：对象 LoRa/LoRaWAN 入网与距离排错，方法 团队席位、成本与退出迁移，验收命令 `python3 tools/debug_pack_check.py debug_pack/`。
2. **输入证据与上下文。** 把 Semtech SX1276 产品页 的适用版本、章节与本地 `python3 tools/debug_pack_check.py debug_pack/` 输出放在同一证据目录，抓包导出摘要字段并脱敏。 本页输入标识 team-network-debug-spec-team-seat，来源锚点 Semtech SX1276 产品页，算例/预算 种子 6281 示例：帧长 49 B、CRC16=0xB7B9、RSSI -51 dBm、退避 2 s、输入约 1001 token/输出约 161 token（示例单价折算 USD 0.000494）。
3. **事实参数与口径。** 参数与寄存器以 SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）… 为准，写清单位、位宽与条件（如 EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…）；涉及写 1 清除/只读位需回读确认。 核验口径 D16-deepen-001：EU868 863–870 MHz，默认上行 868.1/868.3/868.5 MHz；US915 902–928 MHz；BW 125/250/500 kHz；SF7–SF12；CR 4/5–4/8；前导 8…；寄存器/字段 SX1276：RegOpMode 0x01（LoRa 模式 0x80）、RegFrf 0x06–0x08（freq=Frf×32 MHz/2^19）、RegPaConfig 0x09、RegModemConfig1 0x1D（BW/CR）…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `python3 tools/debug_pack_check.py debug_pack/` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。 步骤记录 D16-deepen-001：先执行 `python3 tools/debug_pack_check.py debug_pack/` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖 采集模板覆盖四类证据 与异常路径；保留 `python3 tools/debug_pack_check.py debug_pack/` 输出、关键日志/抓包字段与截图/文件哈希。 通过标准（D16-deepen-001）：采集模板覆盖四类证据；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：各人抓包过滤/时间戳不一致；次级风险：敏感数据随意上传工单。两者都应写成反例/失败注入并加入回归集。 反例记录（D16-deepen-001）：各人抓包过滤/时间戳不一致；次级风险 敏感数据随意上传工单。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按 种子 6281 示例：帧长 49 B、CRC16=0xB7B9、RSSI -51 dBm、退避 2 s、输入约 1001 token/输出约 161 token（示例单价折算 USD 0.000494） 记录。 边界记录（D16-deepen-001）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。 复查安排（D16-deepen-001）：下次重跑 `python3 tools/debug_pack_check.py debug_pack/`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D16-deepen-001）

以下命令按 LoRa/LoRaWAN 入网与距离排错 与 团队席位、成本与退出迁移 的路径改写后执行，输出与版本需保存到证据目录（记录 D16-deepen-001）（补充：见「深化：团队网络调试规范：LoRaWAN R05 实战——团队席位、成本与退出迁移」）。

```bash
python3 tools/debug_pack_check.py debug_pack/
tshark -r cap.pcap -q -z io,stat,1 | head
git rev-parse HEAD && idf.py --version
tcpdump -i any -nn -s0 -w lorawan.pcap 'udp port 1700'
mosquitto_sub -h localhost -t 'application/+/device/+/event/up' -v
# 证据保存与校验：种子 6281 示例：帧长 49 B、CRC16=0xB7B9、RSSI -51 dBm、退避 2 s、输入约 1001 token/输出约 161 token（示例单价折算 USD 0.000494）
sha256sum evidence_D16-deepen-001.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D16-deepen-001）

```json
{
  "topic": "team-network-debug-spec",
  "domain": "lorawan",
  "steps": [
    "起草规范并与团队评审。",
    "提供脚本模板与检查清单。"
  ],
  "checks": [
    "采集模板覆盖四类证据",
    "脱敏检查可自动执行",
    "新成员按规范可复现"
  ],
  "source": "Semtech SX1276 产品页",
  "verified_at": "2026-12-16"
}
```

## 记录与判定表（D16-deepen-001）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：团队网络调试规范：LoRaWAN R05…」核对：OTAA join 失败 | DevEUI/AppEUI/AppKey 不匹配或网关未转发 JoinRequest | 网关日志 + Wireshark udp 1700 | JoinRequest 到达 network server 且 JoinAccept 在… |
| 检查维度 2 | 「深化：团队网络调试规范：LoRaWAN R05…」核对：网关收不到 uplink | 频点/带宽/SF/同步字与网络不一致 | 频谱仪 + SX1276 寄存器读回 | VPN 频点误差 <±10 kHz 且 BW/SF 匹配 |
| 检查维度 3 | 「深化：团队网络调试规范：LoRaWAN R05…」核对：距离短 | 天线匹配差、PA 配置低或环境遮挡 | 功率计测发射功率 + RSSI/SNR | 传导功率接近配置值，室外视距达到规格 |
| 检查维度 4 | 「深化：团队网络调试规范：LoRaWAN R05…」核对：采集模板覆盖四类证据 | 是否满足「采集模板覆盖四类证据」 | 命令 `python3 tools/debug_pack_check.py debug_pack… | 通过 / 需复核（D16-deepen-001） |
| 检查维度 5 | 「深化：团队网络调试规范：LoRaWAN R05…」核对：脱敏检查可自动执行 | 是否满足「脱敏检查可自动执行」 | 命令 `python3 tools/debug_pack_check.py debug_pack… | 通过 / 需复核（D16-deepen-001） |

## token/重试预算表（D16-deepen-001）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1001 token / 输出约 161 token | 按示例单价折算 USD 0.000494；种子 6281 示例：帧长 49 B、CRC16=0xB7B9、RSSI -51 dBm、退避 2 s、输入约 1001 token/输出约 161 token（示例单价折算 USD 0.000494） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -51 dBm，帧长 49 B，CRC16=0xB7B9 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D16-deepen-001 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D16-deepen-001）

- **误区 1：** 把「各人抓包过滤/时间戳不一致」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D16-deepen-001）。 纠正：敏感数据随意上传工单（记录 D16-deepen-001）。
- **误区 2：** 未核对版本与来源就引用参数：Semtech SX1276 产品页 的适用版本/章节需与 LoRa/LoRaWAN 入网与距离排错 匹配（D16-deepen-001）。 纠正：缺版本信息无法复现（记录 D16-deepen-001）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 敏感数据随意上传工单，必须保留失败输出与 diff（D16-deepen-001）。 纠正：规范文档过期（记录 D16-deepen-001）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 6281 示例：帧长 49 B、CRC16=0xB7B9、RSSI -51 dBm、退避 2 s、输入约 1001 token/输出约 161 token（示例单价折算 USD 0.000494） 仅作口径说明，上板需仪器与环境记录（D16-deepen-001）。 纠正：EU868 频点/占空比与地区参数不匹配（记录 D16-deepen-001）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D16-deepen-001）。 纠正：AppKey/DevEUI 使用 LSB/MSB 字节序错误（记录 D16-deepen-001）。

## 验收核对表（D16-deepen-001）

- [ ] 采集模板覆盖四类证据（D16-deepen-001）
- [ ] 脱敏检查可自动执行（D16-deepen-001）
- [ ] 新成员按规范可复现（D16-deepen-001）
- [ ] 版本化维护（D16-deepen-001）
- [ ] OTAA 3 次内入网成功且 DevAddr 正确（D16-deepen-001）
- [ ] 连续 100 帧上报丢包 <2%（D16-deepen-001）
- [ ] 已保存 `python3 tools/debug_pack_check.py debug_pack/` 的原始输出、退出码与版本/日期（2026-12-16）（D16-deepen-001）
- [ ] 已核对 Semtech SX1276 产品页 的适用版本/章节并标注来源（D16-deepen-001）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D16-deepen-001）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D16-deepen-001）

## 相关页面（D16-deepen-001）

- R05 基础页：[r05-001-team-network-debug-spec.md](r05-001-team-network-debug-spec.md)
- 同模块关联：[r05-deepen-003-review-gates-upgrade-regression.md](r05-deepen-003-review-gates-upgrade-regression.md)
- 跨模块阅读 D19：[r05-001-eval-set-design.md](../d19-evaluation-improvement/r05-001-eval-set-design.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D18）：[r05-001-checklist-wifi-provision.md](../d18-checklists-templates/r05-001-checklist-wifi-provision.md)
- 跨模块入口（D01）：[r05-001-tool-01-egress-offline.md](../d01-overview-tools/r05-001-tool-01-egress-offline.md)

## 引用来源与核验（D16-deepen-001）

以下来源用于「深化：团队网络调试规范：LoRaWAN R05 实战——团队席位…」R05 口径核对（记录 D16-deepen-001），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- Semtech SX1276 产品页：[https://www.semtech.com/products/wireless-rf/lora-connect/sx1276](https://www.semtech.com/products/wireless-rf/lora-connect/sx1276)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-deepen-001）
- LoRaWAN 规范 1.0.3：[https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/](https://lora-alliance.org/resource_hub/lorawan-specification-v1-0-3/)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-deepen-001）
- ESP-IDF SPI Master 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/spi_master.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-deepen-001）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-deepen-001）
- tcpdump 手册页：[https://www.tcpdump.org/manpages/tcpdump.1.html](https://www.tcpdump.org/manpages/tcpdump.1.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-deepen-001）
