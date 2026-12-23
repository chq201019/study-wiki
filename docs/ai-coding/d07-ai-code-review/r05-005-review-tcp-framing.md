---
title: "以太网 PHY项目TCP 粘包/半包与长度字段审查指南"
description: "审查 TCP 流式读取的组帧、长度上限与缓冲区边界；结合以太网 PHY/RJ45 链路与 RMII（STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) /…（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d07", "AI 辅助代码审查", "eth-phy", "topic/ethernet"]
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

# 以太网 PHY项目TCP 粘包/半包与长度字段审查指南

「以太网 PHY项目TCP 粘包/半包与长度字段审查指南」不假设读者已记住手册细节，因此把对象「以太网 PHY/RJ45 链路与 RMII」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D07-new-005）。本页按 TCP 粘包/半包与长度字段审查组织：验收命令为 `tshark -r tcp.pcap -Y 'tcp.port == 8080' -T fields -e tcp.seq …`，通过标准为「任意分片下解析结果一致」，核验日期 2026-12-16；算例口径种子 7548 示例：帧长 116 B、CRC16=0xFEBC、RSSI -53 dBm、退避 8 s、输入约 868 token/输出约 468 token（示例单价折算 USD 0.000822）。

## 场景锚点与输入事实：以太网 PHY项目TCP 粘包…（D07-new-005）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 以太网 PHY/RJ45 链路与 RMII · 记录 D07-new-005 |
| 主题焦点 | 审查 TCP 流式读取的组帧、长度上限与缓冲区边界；结合以太网 PHY/RJ45 链路与 RMII（STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) /… · 记录 D07-new-005 |
| 关键参数/锚点 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN… · 记录 D07-new-005 |
| 寄存器/环境/约束 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… · 记录 D07-new-005 |
| 主验证命令 | `tshark -r tcp.pcap -Y 'tcp.port == 8080' -T fields -e tcp.seq …` · 记录 D07-new-005 |
| 验收指标 | 任意分片下解析结果一致 · 记录 D07-new-005 |
| 适用版本/核验日期 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) /…；核验日期：2026-12-16 · 记录 D07-new-005 |

## 现场速查卡：以太网 PHY项目TCP 粘包…（D07-new-005）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) / RTL8211F (RGMII 千兆) | 页面对象以太网 PHY（D07-new-005） |
| 关键参数与范围 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522 B） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | RMII REF_CLK 50 MHz±50 ppm；MDC ≤2.5 MHz（IEEE 802.3）；自协商 1–3 s；链路 up 后 1–2 s 稳定；复位保持 ≥10 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | RMII：TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK + MDIO/MDC；RJ45 引脚 1(TX+)/2(TX−)/3(RX+)/6(RX−)；变压器中心抽头 3.3 V 100 nF+10 µF；屏蔽壳 1 nF/2 kV+1 MΩ… | 按板级设计与数据手册检查 |
| 常用命令 | ip link show eth0 && cat /sys/class/net/eth0/carrier ; ethtool eth0 \| grep -E 'Speed\|Duplex\|Link detected\|Auto-negotiation' ; ethtool -S eth0 \| grep… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) esp_eth: link up, speed 100 Mbps, duplex full ; E (3400) eth: phy read timeout addr=0 ; W (5200) lan8720: BMCR=0x3100 BMSR=0x782d | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 7548 示例：帧长 116 B、CRC16=0xFEBC、RSSI -53 dBm、退避 8 s、输入约 868 token/输出约 468 token（示例单价折算 USD 0.000822） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-eth；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D07-new-005 的版本、链接与复查周期 |

## 本页事实清单（D07-new-005）

- **事实 1：** TCP 是字节流：一次 recv 可能返回半包、多包或 1 字节，必须按长度字段/分隔符循环组帧。（D07-new-005）
- **事实 2：** 长度字段要做上限校验（如 ≤4 KB/64 KB）与剩余长度计算，防止整数溢出与内存放大。（D07-new-005）
- **事实 3：** 解析器必须处理 0 长度、最大长度、分片跨缓冲与非法 magic 并返回错误，不越界读。（D07-new-005）
- **事实 4：** 发送端注意 MSS 1460 分片与部分写（send 返回小于 len 时循环发送）。（D07-new-005）
- **事实 5：** RMII 接口使用 50 MHz 参考时钟，信号包括 TX_EN、TXD0、TXD1、RXD0、RXD1、CRS_DV 以及 MDIO/MDC 管理接口。（D07-new-005）
- **事实 6：** 100BASE-TX 使用两对双绞线：RJ45 引脚 1(TX+)、2(TX−)、3(RX+)、6(RX−)；1000BASE-T 使用全部 4 对 8 芯。（D07-new-005）
- **事实 7：** PHY 标准寄存器 BMCR 0x00 bit15 软复位（自清除）、bit12 自动协商使能、bit9 重启协商；BMSR 0x01 bit2 链路状态、bit5 协商完成。（D07-new-005）
- **事实 8：** 以太网帧最小 64 字节（含 4 字节 FCS），最大 1518 字节（不含 802.1Q 标签），带 VLAN 标签为 1522 字节。（D07-new-005）
- **事实 9：** 审查 TCP 流式读取的组帧、长度上限与缓冲区边界：本页采用以太网 PHY/RJ45 链路与 RMII 作为落地对象，示例值均标注条件（D07-new-005）
- **事实 10：** 种子 7548 示例：帧长 116 B、CRC16=0xFEBC、RSSI -53 dBm、退避 8 s、输入约 868 token/输出约 468 token（示例单价折算 USD 0.000822）（D07-new-005）

## 问题背景与适用边界：以太网 PHY项目TCP 粘包…（D07-new-005）

对「以太网 PHY项目TCP 粘包/半包与长度字段审查指南」而言（D07-new-005），最省时间的顺序是先核对 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…，再按 TCP 粘包/半包与长度字段审查执行并保留 `tshark -r tcp.pcap -Y 'tcp.port == 8080' -T fields -e tcp.seq …` 的原始输出。（记录 S7548-6824/1） 把正常与异常现象都转为可判定条目，并保存到以太网 PHY/RJ45 链路与 RMII 的证据目录；参数 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…。（记录 S7548-6824/2）

本页证据要求写明：构造 1 字节分片、粘包、超长长度与非法 magic 输入，并据此记录 S7548-6824。记录 D07-new-005 的关键前提：TCP 是字节流：一次 recv 可能返回半包、多包或 1 字节，必须按长度字段/分隔符循环组帧。（D07-new-005）；对应 S7548-6824 的证据文件。对 D07-new-005 的验收而言，解析器必须处理 0 长度、最大长度、分片跨缓冲与非法 magic 并返回错误，不越界读。（D07-new-005）；核对通过后登记 S7548-6824（补充：见「以太网 PHY项目TCP 粘包/半包与长度字段审查指南」）。

从风险控制角度，发送端注意 MSS 1460 分片与部分写（send 返回小于 len 时循环发送）。（D07-new-005）；在 D07-new-005 中把它写成失败注入或回归用例（S7548-6824）。针对 TCP 粘包/半包与长度字段审查的落地：100BASE-TX 使用两对双绞线：RJ45 引脚 1(TX+)、2(TX−)、3(RX+)、6(RX−)；1000BASE-T 使用全部 4 对 8 芯。（D07-new-005）；把 D07-new-005 的判定结果写入 S7548-6824。示例值核对行（D07-new-005 / S7548-6824）：116 B、CRC16=0xFEBC、-53 dBm、退避 8 s、token 868/468、费用 USD 0.000822。

把正常与异常现象都转为可判定条目，并保存到以太网 PHY/RJ45 链路与 RMII 的证据目录；参数 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…（补充：见「以太网 PHY项目TCP 粘包/半包与长度字段审查指南」）。（记录 S7548-6824/3） 记录 D07-new-005 的下一步：按 `tshark -r tcp.pcap -Y 'tcp.port == 8080' -T fields -e tcp.seq …` 复跑并保存输出；若仍失败，把按 recv 边界拆包导致半包解析失败写成最小反例。（记录 S7548-6824/4）

对 D07-new-005 的验收而言，以太网帧最小 64 字节（含 4 字节 FCS），最大 1518 字节（不含 802.1Q 标签），带 VLAN 标签为 1522 字节。（D07-new-005）；核对通过后登记 S7548-6824（补充：见「以太网 PHY项目TCP 粘包/半包与长度字段审查指南」）。在以太网 PHY/RJ45 链路与 RMII 任务里，种子 7548 示例：帧长 116 B、CRC16=0xFEBC、RSSI -53 dBm、退避 8 s、输入约 868 token/输出约 468 token（示例单价折算 USD 0.000822）（D07-new-005），随后用 D07-new-005/S7548-6824 的记录对照预期。检查 D07-new-005 时不要漏掉：BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03、ANAR 0x04、ANLPAR 0x05；把它对应到编号 S7548-6824 的命令输出。编号 S7548-6824（D07-new-005）的算例条件：CRC16=0xFEBC，帧长 116 B，信号 -53 dBm，重试退避 8 s，预算 868+468 token（USD 0.000822）。

页面 D07-new-005 以以太网 PHY/RJ45 链路与 RMII 为中心，不做范围外改动；主线 TCP 粘包/半包与长度字段审查，种子 7548 示例：帧长 116 B、CRC16=0xFEBC、RSSI -53 dBm、退避 8 s、输入约 868 token/输出约 468 token（示例单价折算 USD 0.000822）。（记录 S7548-6824/5） 记录 D07-new-005/S7548-6824 的示例参数：116 B 帧、0xFEBC 校验、-53 dBm、8 s 退避、868/468 token（USD 0.000822）。最终交付包含：证据包、命令记录、种子 7548 示例：帧长 116 B、CRC16=0xFEBC、RSSI -53 dBm、退避 8 s、输入约 868 token/输出约 468 token（示例单价折算 USD 0.000822） 的预算说明、风险清单与验收签字。（记录 S7548-6824/6）

在 D07-new-005 的核查（编号 S7548-6824）中，STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3。在执行记录中补充：典型故障现象：link up 但 ping 不通，并由 D07-new-005 的验收清单核对（S7548-6824）。在 D07-new-005 的核查（编号 S7548-6824）中，日志样例：I (1200) esp_eth: link up, speed 100 Mbps, duplex full。

## 落地步骤要点（8 条）（D07-new-005）

1. **范围与完成定义。** 「以太网 PHY项目TCP 粘包/半包与长度字段审查指南」的第一约束是边界：对象以太网 PHY/RJ45 链路与 RMII，方法 TCP 粘包/半包与长度字段审查，禁止把示例值当实测，任何范围外优化另立任务。记录 D07-new-005：对象以太网 PHY/RJ45 链路与 RMII，方法 TCP 粘包/半包与长度字段审查，验收命令 `tshark -r tcp.pcap -Y 'tcp.port == 8080' -T fields -e tcp.seq …`。
2. **输入证据与上下文。** 输入证据按三层整理：常驻规则/版本、任务输入（日志/抓包摘要）、按需手册章节；主来源 ESP-IDF Ethernet 文档，噪声日志先裁剪并保留行号。本页输入标识 review-tcp-framing，来源锚点 ESP-IDF Ethernet 文档，算例/预算种子 7548 示例：帧长 116 B、CRC16=0xFEBC、RSSI -53 dBm、退避 8 s、输入约 868 token/输出约 468 token（示例单价折算 USD 0.000822）。
3. **事实参数与口径。** 引用官方来源 ESP-IDF Ethernet 文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D07-new-005：10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…；寄存器/字段 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D07-new-005：先执行 `tshark -r tcp.pcap -Y 'tcp.port == 8080' -T fields -e tcp.seq …` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D07-new-005）：任意分片下解析结果一致；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：按 recv 边界拆包导致半包解析失败；次级风险：长度字段未校验被超大值分配内存。两者都应写成反例/失败注入并加入回归集。反例记录（D07-new-005）：按 recv 边界拆包导致半包解析失败；次级风险长度字段未校验被超大值分配内存。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D07-new-005）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D07-new-005）：下次重跑 `tshark -r tcp.pcap -Y 'tcp.port == 8080' -T fields -e tcp.seq …`，更新来源日期与遗留项清单。

## 复现脚本与模块模板（D07-new-005）

以下命令按以太网 PHY/RJ45 链路与 RMII 与 TCP 粘包/半包与长度字段审查的路径改写后执行，输出与版本需保存到证据目录（记录 D07-new-005）。

```bash
tshark -r tcp.pcap -Y 'tcp.port == 8080' -T fields -e tcp.seq -e tcp.len -e tcp.payload
tcpdump -i any -nn -s0 'tcp port 8080' -w tcp.pcap
ss -tanp | grep 8080
ip link show eth0 && cat /sys/class/net/eth0/carrier
ethtool eth0 | grep -E 'Speed|Duplex|Link detected|Auto-negotiation'
# 证据保存与校验：种子 7548 示例：帧长 116 B、CRC16=0xFEBC、RSSI -53 dBm、退避 8 s、输入约 868 token/输出约 468 token（示例单价折算 USD 0.000822）
sha256sum evidence_D07-new-005.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 操作模板/证据骨架（D07-new-005）

```json
{
  "topic": "review-tcp-framing",
  "domain": "eth-phy",
  "steps": [
    "审查 recv 循环/缓冲管理与长度解析函数。",
    "构造 1 字节分片、粘包、超长长度与非法 magic 输入。"
  ],
  "checks": [
    "任意分片下解析结果一致",
    "非法长度被拒绝不崩溃",
    "部分写循环完整发送"
  ],
  "source": "ESP-IDF Ethernet 文档",
  "verified_at": "2026-12-16"
}
```

## 记录与判定表（D07-new-005）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「以太网 PHY项目TCP 粘包/半包与长度字段审查指…」核对：link down | 差分对/变压器/时钟/复位或 PHY 地址错 | 示波器看 50 MHz+MDIO 读 PHYID | PHYID 读回非 0xFFFF 且 BMSR link=1 |
| 检查维度 2 | 「以太网 PHY项目TCP 粘包/半包与长度字段审查指…」核对：link up 但不通 | IP/网关/ARP 或 MAC 配置错误 | tcpdump arp + ip addr/route | ARP 请求有应答且路由正确 |
| 检查维度 3 | 「以太网 PHY项目TCP 粘包/半包与长度字段审查指…」核对：丢包/CRC 错 | 阻抗不连续、变压器不良或时钟抖动 | ethtool -S crc + 眼图 | crc 错误 0 增长且 1000 包 ping 丢包 0 |
| 检查维度 4 | 「以太网 PHY项目TCP 粘包/半包与长度字段审查指…」核对：任意分片下解析结果一致 | 是否满足「任意分片下解析结果一致」 | 命令 `tshark -r tcp.pcap -Y 'tcp.port == 8080' -T… | 通过 / 需复核（D07-new-005） |
| 检查维度 5 | 「以太网 PHY项目TCP 粘包/半包与长度字段审查指…」核对：非法长度被拒绝不崩溃 | 是否满足「非法长度被拒绝不崩溃」 | 命令 `tshark -r tcp.pcap -Y 'tcp.port == 8080' -T… | 通过 / 需复核（D07-new-005） |

## token/重试预算表（D07-new-005）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 868 token / 输出约 468 token | 按示例单价折算 USD 0.000822；种子 7548 示例：帧长 116 B、CRC16=0xFEBC、RSSI -53 dBm、退避 8 s、输入约 868 token/输出约 468 token（示例单价折算 USD 0.000822） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -53 dBm，帧长 116 B，CRC16=0xFEBC | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D07-new-005 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D07-new-005）

- **误区 1：** 把「按 recv 边界拆包导致半包解析失败」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D07-new-005）。纠正：长度字段未校验被超大值分配内存（记录 D07-new-005）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF Ethernet 文档的适用版本/章节需与以太网 PHY/RJ45 链路与 RMII 匹配（D07-new-005）。纠正：部分写未处理造成截断（记录 D07-new-005）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖长度字段未校验被超大值分配内存，必须保留失败输出与 diff（D07-new-005）。纠正：断开后半包缓冲泄漏（记录 D07-new-005）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 7548 示例：帧长 116 B、CRC16=0xFEBC、RSSI -53 dBm、退避 8 s、输入约 868 token/输出约 468 token（示例单价折算 USD 0.000822） 仅作口径说明，上板需仪器与环境记录（D07-new-005）。纠正：RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大（记录 D07-new-005）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D07-new-005）。纠正：PHY 地址 strap 冲突（记录 D07-new-005）。

## 交付前自查（D07-new-005）

- [ ] 任意分片下解析结果一致（D07-new-005）
- [ ] 非法长度被拒绝不崩溃（D07-new-005）
- [ ] 部分写循环完整发送（D07-new-005）
- [ ] 连接断开无泄漏（D07-new-005）
- [ ] 上电 3 s 内 link up 且速率/双工符合预期（D07-new-005）
- [ ] 1000 包 ping 0 丢包、RTT 稳定（D07-new-005）
- [ ] 已保存 `tshark -r tcp.pcap -Y 'tcp.port == 8080' -T fields -e tcp.seq …` 的原始输出、退出码与版本/日期（2026-12-16…（D07-new-005）
- [ ] 已核对 ESP-IDF Ethernet 文档的适用版本/章节并标注来源（D07-new-005）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D07-new-005）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D07-new-005）

## 关联页面（D07-new-005）

- 配套深化页：[r05-deepen-005-review-tcp-framing-handoff.md](r05-deepen-005-review-tcp-framing-handoff.md)
- 同模块关联：[r05-012-review-test-coverage.md](r05-012-review-test-coverage.md)
- 跨模块阅读 D10：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D09）：[r05-001-mcp-tcpdump-tool.md](../d09-mcp-agent-skills/r05-001-mcp-tcpdump-tool.md)
- 跨模块入口（D12）：[r05-001-token-metering-mqtt.md](../d12-cost-quota/r05-001-token-metering-mqtt.md)

## 引用来源与核验（D07-new-005）

以下来源用于「以太网 PHY项目TCP 粘包/半包与长度字段审查指南」 口径核对（记录 D07-new-005），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF Ethernet 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-005）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-005）
- RFC 894 IP over Ethernet：[https://www.rfc-editor.org/rfc/rfc894.html](https://www.rfc-editor.org/rfc/rfc894.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-005）
- RFC 1071 Internet 校验和：[https://www.rfc-editor.org/rfc/rfc1071.html](https://www.rfc-editor.org/rfc/rfc1071.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-005）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D07-new-005）

---

**上一篇**：[专题：Wi-Fi 重连退避与事件审查（LoRaWAN）](./r05-004-review-wifi-reconnect.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Socket/句柄/内存泄漏审查：RTOS 网络崩溃实战](./r05-006-review-socket-leak.md)
