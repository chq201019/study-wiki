---
title: "以太网 PHY项目网络调试培训与上手指南"
description: "新成员/新代理接入项目时的网络调试培训、权限与考核；结合以太网 PHY/RJ45 链路与 RMII（STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) /…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d16", "团队流程与治理", "eth-phy", "topic/ethernet"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
sources:
  - "ESP-IDF Ethernet 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 894 IP over Ethernet · https://www.rfc-editor.org/rfc/rfc894.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 1071 Internet 校验和 · https://www.rfc-editor.org/rfc/rfc1071.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux 内核网络文档 · https://docs.kernel.org/networking/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 以太网 PHY项目网络调试培训与上手指南

「以太网 PHY项目网络调试培训与上手指南」不假设读者已记住手册细节，因此把对象「以太网 PHY/RJ45 链路与 RMII」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D16-new-010）。本页按网络调试培训与上手组织：验收命令为 `python3 tools/sandbox_lab.py --scenario wifi-disconnect`，通过标准为「沙箱任务通过」，核验日期 2026-12-16；算例口径种子 7141 示例：帧长 69 B、CRC16=0x8655、RSSI -86 dBm、退避 2 s、输入约 461 token/输出约 541 token（示例单价折算 USD 0.000788）。

## 事实速查与参数表：以太网 PHY项目网络调试培训与上手指南（D16-new-010）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 以太网 PHY/RJ45 链路与 RMII · 记录 D16-new-010 |
| 主题焦点 | 新成员/新代理接入项目时的网络调试培训、权限与考核；结合以太网 PHY/RJ45 链路与 RMII（STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) /… · 记录 D16-new-010 |
| 关键参数/锚点 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN… · 记录 D16-new-010 |
| 寄存器/环境/约束 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… · 记录 D16-new-010 |
| 主验证命令 | `python3 tools/sandbox_lab.py --scenario wifi-disconnect` · 记录 D16-new-010 |
| 验收指标 | 沙箱任务通过 · 记录 D16-new-010 |
| 适用版本/核验日期 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) /…；核验日期：2026-12-16 · 记录 D16-new-010 |

## 参数、时序与日志速查：以太网 PHY项目网络调试培训与上手指南（D16-new-010）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) / RTL8211F (RGMII 千兆) | 页面对象以太网 PHY（D16-new-010） |
| 关键参数与范围 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522 B） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | RMII REF_CLK 50 MHz±50 ppm；MDC ≤2.5 MHz（IEEE 802.3）；自协商 1–3 s；链路 up 后 1–2 s 稳定；复位保持 ≥10 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | RMII：TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK + MDIO/MDC；RJ45 引脚 1(TX+)/2(TX−)/3(RX+)/6(RX−)；变压器中心抽头 3.3 V 100 nF+10 µF；屏蔽壳 1 nF/2 kV+1 MΩ… | 按板级设计与数据手册检查 |
| 常用命令 | ip link show eth0 && cat /sys/class/net/eth0/carrier ; ethtool eth0 \| grep -E 'Speed\|Duplex\|Link detected\|Auto-negotiation' ; ethtool -S eth0 \| grep… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) esp_eth: link up, speed 100 Mbps, duplex full ; E (3400) eth: phy read timeout addr=0 ; W (5200) lan8720: BMCR=0x3100 BMSR=0x782d | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 7141 示例：帧长 69 B、CRC16=0x8655、RSSI -86 dBm、退避 2 s、输入约 461 token/输出约 541 token（示例单价折算 USD 0.000788） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-eth；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D16-new-010 的版本、链接与复查周期 |

## 10 条具体事实（D16-new-010）

- **事实 1：** 培训路径：协议基础（Wi-Fi/BLE/MQTT/CoAP/LwIP）→ 工具（tcpdump/Wireshark/串口）→ 项目规范与权限。（D16-new-010）
- **事实 2：** 提供沙箱实验：模拟断连、错误证书、抓包分析、最小复现编写。（D16-new-010）
- **事实 3：** 考核以可复现输出为准（提交 debug pack 与根因分析），通过后开通必要权限。（D16-new-010）
- **事实 4：** 代理/AI 工具使用纳入培训：脱敏、权限、证据核验与不得越界。（D16-new-010）
- **事实 5：** RMII 接口使用 50 MHz 参考时钟，信号包括 TX_EN、TXD0、TXD1、RXD0、RXD1、CRS_DV 以及 MDIO/MDC 管理接口。（D16-new-010）
- **事实 6：** 100BASE-TX 使用两对双绞线：RJ45 引脚 1(TX+)、2(TX−)、3(RX+)、6(RX−)；1000BASE-T 使用全部 4 对 8 芯。（D16-new-010）
- **事实 7：** PHY 标准寄存器 BMCR 0x00 bit15 软复位（自清除）、bit12 自动协商使能、bit9 重启协商；BMSR 0x01 bit2 链路状态、bit5 协商完成。（D16-new-010）
- **事实 8：** 以太网帧最小 64 字节（含 4 字节 FCS），最大 1518 字节（不含 802.1Q 标签），带 VLAN 标签为 1522 字节。（D16-new-010）
- **事实 9：** 新成员/新代理接入项目时的网络调试培训、权限与考核：本页采用以太网 PHY/RJ45 链路与 RMII 作为落地对象，示例值均标注条件（D16-new-010）
- **事实 10：** 种子 7141 示例：帧长 69 B、CRC16=0x8655、RSSI -86 dBm、退避 2 s、输入约 461 token/输出约 541 token（示例单价折算 USD 0.000788）（D16-new-010）

## 场景拆解与工程边界：以太网 PHY项目网络调试培训与上手指南（D16-new-010）

D16-new-010 把「以太网 PHY项目网络调试培训与上手指南」当作可验证工程：对象以太网 PHY/RJ45 链路与 RMII，方法网络调试培训与上手，预算口径种子 7141 示例：帧长 69 B、CRC16=0x8655、RSSI -86 dBm、退避 2 s、输入约 461 token/输出约 541 token（示例单价折算 USD 0.000788）。（记录 S7141-6305/1） 团队复用时把本页的检查清单和模板放入以太网 PHY/RJ45 链路与 RMII 的证据包，并在合并前核对权限、脱敏与成本口径。（记录 S7141-6305/2）

现场核对项（D16-new-010）：BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03、ANAR 0x04、ANLPAR 0x05，同时保留 S7141-6305 的原始输出。围绕 D16-new-010，STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3；该条对应记录编号 S7141-6305。围绕 D16-new-010，典型故障现象：link up 但 ping 不通；该条对应记录编号 S7141-6305。

从风险控制角度，典型故障现象：高速丢包/CRC 错误增长；在 D16-new-010 中把它写成失败注入或回归用例（S7141-6305）。在执行记录中补充：日志样例：E (3400) eth: phy read timeout addr=0，并由 D16-new-010 的验收清单核对（S7141-6305）。本页 S7141-6305 复算样例：0x8655（CRC16）、69 B 载荷、-86 dBm、2 s、461/541 token、USD 0.000788，记录于 D16-new-010。

事实依据来自 ESP-IDF Ethernet 文档与本地命令输出，适用范围与版本在核验日期 2026-12-16 固定；参数 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…（补充：见「以太网 PHY项目网络调试培训与上手指南」）。（记录 S7141-6305/3） 本页算例/预算口径：种子 7141 示例：帧长 69 B、CRC16=0x8655、RSSI -86 dBm、退避 2 s、输入约 461 token/输出约 541 token（示例单价折算 USD 0.000788）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S7141-6305/4）

在 D16-new-010 的证据表中补一行：代理/AI 使用规范未覆盖（编号 S7141-6305）。把上述事实落到以太网 PHY/RJ45 链路与 RMII 场景：按最小权限开通账号/设备，最终以 `python3 tools/sandbox_lab.py --scenario wifi-disconnect` 输出复核（D16-new-010 / S7141-6305）。把以下内容写入 D16-new-010 的复现记录：提供沙箱实验：模拟断连、错误证书、抓包分析、最小复现编写。（D16-new-010）（S7141-6305）。编号 S7141-6305（D16-new-010）的算例条件：CRC16=0x8655，帧长 69 B，信号 -86 dBm，重试退避 2 s，预算 461+541 token（USD 0.000788）。

面向以太网 PHY/RJ45 链路与 RMII 的「以太网 PHY项目网络调试培训与上手指南」（D16-new-010）：先列网络调试培训与上手的输入/输出与判定阈值，再运行 `python3 tools/sandbox_lab.py --scenario wifi-disconnect` 对照结果。（记录 S7141-6305/5） 本页 S7141-6305 复算样例：0x8655（CRC16）、69 B 载荷、-86 dBm、2 s、461/541 token、USD 0.000788，记录于 D16-new-010。本页算例/预算口径：种子 7141 示例：帧长 69 B、CRC16=0x8655、RSSI -86 dBm、退避 2 s、输入约 461 token/输出约 541 token（示例单价折算 USD 0.000788）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S7141-6305/6）

现场核对项（D16-new-010）：代理/AI 工具使用纳入培训：脱敏、权限、证据核验与不得越界。（D16-new-010），同时保留 S7141-6305 的原始输出。面向以太网 PHY/RJ45 链路与 RMII 的交叉验证：100BASE-TX 使用两对双绞线：RJ45 引脚 1(TX+)、2(TX−)、3(RX+)、6(RX−)；1000BASE-T 使用全部 4 对 8 芯。（D16-new-010），与 S7141-6305 对应的日志/抓包时间窗一并归档（D16-new-010）。工作底稿里应保留这一条：以太网帧最小 64 字节（含 4 字节 FCS），最大 1518 字节（不含 802.1Q 标签），带 VLAN 标签为 1522 字节（补充：见「以太网 PHY项目网络调试培训与上手指南」）。（D16-new-010）（D16-new-010 / S7141-6305）。

## 实践要点速览（8 条）（D16-new-010）

1. **范围与完成定义。** 「以太网 PHY项目网络调试培训与上手指南」的第一约束是边界：对象以太网 PHY/RJ45 链路与 RMII，方法网络调试培训与上手，禁止把示例值当实测，任何范围外优化另立任务。记录 D16-new-010：对象以太网 PHY/RJ45 链路与 RMII，方法网络调试培训与上手，验收命令 `python3 tools/sandbox_lab.py --scenario wifi-disconnect`。
2. **输入证据与上下文。** 把 ESP-IDF Ethernet 文档的适用版本、章节与本地 `python3 tools/sandbox_lab.py --scenario wifi-disconnect` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 training-onboarding，来源锚点 ESP-IDF Ethernet 文档，算例/预算种子 7141 示例：帧长 69 B、CRC16=0x8655、RSSI -86 dBm、退避 2 s、输入约 461 token/输出约 541 token（示例单价折算 USD 0.000788）。
3. **事实参数与口径。** 参数与寄存器以 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN… 为准，写清单位、位宽与条件（如 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…）；涉及写 1 清除/只读位需回读确认。核验口径 D16-new-010：10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…；寄存器/字段 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D16-new-010：先执行 `python3 tools/sandbox_lab.py --scenario wifi-disconnect` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖沙箱任务通过与异常路径；保留 `python3 tools/sandbox_lab.py --scenario wifi-disconnect` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D16-new-010）：沙箱任务通过；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D16-new-010）：培训只讲概念无实操；次级风险直接给生产权限。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D16-new-010）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D16-new-010）：下次重跑 `python3 tools/sandbox_lab.py --scenario wifi-disconnect`，更新来源日期与遗留项清单。

## 取材命令与落地模板（D16-new-010）

以下命令按以太网 PHY/RJ45 链路与 RMII 与网络调试培训与上手的路径改写后执行，输出与版本需保存到证据目录（记录 D16-new-010）。

```bash
python3 tools/sandbox_lab.py --scenario wifi-disconnect
python3 tools/debug_pack_check.py trainee_pack/
python3 tools/quiz_score.py --trainee new --min 80
ip link show eth0 && cat /sys/class/net/eth0/carrier
ethtool eth0 | grep -E 'Speed|Duplex|Link detected|Auto-negotiation'
# 证据保存与校验：种子 7141 示例：帧长 69 B、CRC16=0x8655、RSSI -86 dBm、退避 2 s、输入约 461 token/输出约 541 token（示例单价折算 USD 0.000788）
sha256sum evidence_D16-new-010.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D16-new-010）

```json
{
  "topic": "training-onboarding",
  "domain": "eth-phy",
  "steps": [
    "编写培训模块与实验环境。",
    "新成员完成沙箱任务与考核。"
  ],
  "checks": [
    "沙箱任务通过",
    "权限按需开通",
    "考核记录留档"
  ],
  "source": "ESP-IDF Ethernet 文档",
  "verified_at": "2026-12-16"
}
```

## 判定矩阵与证据（D16-new-010）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「以太网 PHY项目网络调试培训与上手指南」核对：link down | 差分对/变压器/时钟/复位或 PHY 地址错 | 示波器看 50 MHz+MDIO 读 PHYID | PHYID 读回非 0xFFFF 且 BMSR link=1 |
| 检查维度 2 | 「以太网 PHY项目网络调试培训与上手指南」核对：link up 但不通 | IP/网关/ARP 或 MAC 配置错误 | tcpdump arp + ip addr/route | ARP 请求有应答且路由正确 |
| 检查维度 3 | 「以太网 PHY项目网络调试培训与上手指南」核对：丢包/CRC 错 | 阻抗不连续、变压器不良或时钟抖动 | ethtool -S crc + 眼图 | crc 错误 0 增长且 1000 包 ping 丢包 0 |
| 检查维度 4 | 「以太网 PHY项目网络调试培训与上手指南」核对：沙箱任务通过 | 是否满足「沙箱任务通过」 | 命令 `python3 tools/sandbox_lab.py --scenario… | 通过 / 需复核（D16-new-010） |
| 检查维度 5 | 「以太网 PHY项目网络调试培训与上手指南」核对：权限按需开通 | 是否满足「权限按需开通」 | 命令 `python3 tools/sandbox_lab.py --scenario… | 通过 / 需复核（D16-new-010） |

## 预算、重试与时间口径（D16-new-010）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 461 token / 输出约 541 token | 按示例单价折算 USD 0.000788；种子 7141 示例：帧长 69 B、CRC16=0x8655、RSSI -86 dBm、退避 2 s、输入约 461 token/输出约 541 token（示例单价折算 USD 0.000788） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -86 dBm，帧长 69 B，CRC16=0x8655 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D16-new-010 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反例与修正（D16-new-010）

- **误区 1：** 把「培训只讲概念无实操」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D16-new-010）。纠正：直接给生产权限（记录 D16-new-010）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF Ethernet 文档的适用版本/章节需与以太网 PHY/RJ45 链路与 RMII 匹配（D16-new-010）。纠正：代理/AI 使用规范未覆盖（记录 D16-new-010）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖直接给生产权限，必须保留失败输出与 diff（D16-new-010）。纠正：无考核记录（记录 D16-new-010）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 7141 示例：帧长 69 B、CRC16=0x8655、RSSI -86 dBm、退避 2 s、输入约 461 token/输出约 541 token（示例单价折算 USD 0.000788） 仅作口径说明，上板需仪器与环境记录（D16-new-010）。纠正：RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大（记录 D16-new-010）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D16-new-010）。纠正：PHY 地址 strap 冲突（记录 D16-new-010）。

## 交付前自查（D16-new-010）

- [ ] 沙箱任务通过（D16-new-010）
- [ ] 权限按需开通（D16-new-010）
- [ ] 考核记录留档（D16-new-010）
- [ ] 复训与反馈闭环（D16-new-010）
- [ ] 上电 3 s 内 link up 且速率/双工符合预期（D16-new-010）
- [ ] 1000 包 ping 0 丢包、RTT 稳定（D16-new-010）
- [ ] 已保存 `python3 tools/sandbox_lab.py --scenario wifi-disconnect` 的原始输出、退出码与版本/日期（2026-12-16）（D16-new-010）
- [ ] 已核对 ESP-IDF Ethernet 文档的适用版本/章节并标注来源（D16-new-010）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D16-new-010）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D16-new-010）

## 参考与互链（D16-new-010）

- 同模块关联：[r05-008-incident-postmortem.md](r05-008-incident-postmortem.md)
- 跨模块阅读 D19：[r05-001-eval-set-design.md](../d19-evaluation-improvement/r05-001-eval-set-design.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D18）：[r05-001-checklist-wifi-provision.md](../d18-checklists-templates/r05-001-checklist-wifi-provision.md)
- 跨模块入口（D01）：[r05-001-tool-01-egress-offline.md](../d01-overview-tools/r05-001-tool-01-egress-offline.md)

## 来源与核验日期（D16-new-010）

以下来源用于「以太网 PHY项目网络调试培训与上手指南」 口径核对（记录 D16-new-010），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF Ethernet 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-010）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-010）
- RFC 894 IP over Ethernet：[https://www.rfc-editor.org/rfc/rfc894.html](https://www.rfc-editor.org/rfc/rfc894.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-010）
- RFC 1071 Internet 校验和：[https://www.rfc-editor.org/rfc/rfc1071.html](https://www.rfc-editor.org/rfc/rfc1071.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-010）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D16-new-010）

---

**上一篇**：[专题：工具/供应商评估与采购（LoRaWAN）](./r05-009-vendor-evaluation.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[团队网络调试规范：LoRaWAN 实战——团队席位、成本与退出迁移](./r05-deepen-001-team-network-debug-spec-team-seat.md)
