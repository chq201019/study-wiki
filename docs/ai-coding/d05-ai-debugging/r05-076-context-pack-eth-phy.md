---
title: "AI 辅助调试——以太网 PHY/RJ45 链路与 RMII×调试上下文打包与脱敏"
description: "以太网 PHY/RJ45 链路与 RMII 场景下的调试上下文打包与脱敏：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16）（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "AI辅助调试", "eth-phy", "topic/ethernet"]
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

# AI 辅助调试——以太网 PHY/RJ45 链路与 RMII×调试上下文打包与脱敏

「AI 辅助调试——以太网 PHY/RJ45 链路与 RMII×调试上下文打包与脱敏」不假设读者已记住手册细节，因此把对象「以太网 PHY/RJ45 链路与 RMII」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-new-076）。本页按调试上下文打包与脱敏组织：验收命令为 `ip link show eth0 && cat /sys/class/net/eth0/carrier`，通过标准为「按模板整理问题、证据、版本与约束四块内容（补充：见「AI 辅助调试——以太网 PHY/RJ45 链路与 RMII×调试上下文打包与脱敏」）。」，核验日期 2026-12-16；算例口径种子 2444 示例：帧长 52 B、CRC16=0xC5CC、RSSI -64 dBm、退避 16 s、输入约 1364 token/输出约 164 token（示例单价折算 USD 0.000606）。

## 工程锚点表：AI 辅助调试——以太网 PHY…（D05-new-076）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 以太网 PHY/RJ45 链路与 RMII · 记录 D05-new-076 |
| 主题焦点 | 以太网 PHY/RJ45 链路与 RMII 场景下的调试上下文打包与脱敏：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16） · 记录 D05-new-076 |
| 关键参数/锚点 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN… · 记录 D05-new-076 |
| 寄存器/环境/约束 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… · 记录 D05-new-076 |
| 主验证命令 | `ip link show eth0 && cat /sys/class/net/eth0/carrier` · 记录 D05-new-076 |
| 验收指标 | 按模板整理问题、证据、版本与约束四块内容。· 记录 D05-new-076 |
| 适用版本/核验日期 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) /…；核验日期：2026-12-16 · 记录 D05-new-076 |

## 协议参数与错误码速查：AI 辅助调试——以太网 PHY/RJ45…（D05-new-076）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) / RTL8211F (RGMII 千兆) | 页面对象以太网 PHY（D05-new-076） |
| 关键参数与范围 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522 B） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | RMII REF_CLK 50 MHz±50 ppm；MDC ≤2.5 MHz（IEEE 802.3）；自协商 1–3 s；链路 up 后 1–2 s 稳定；复位保持 ≥10 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | RMII：TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK + MDIO/MDC；RJ45 引脚 1(TX+)/2(TX−)/3(RX+)/6(RX−)；变压器中心抽头 3.3 V 100 nF+10 µF；屏蔽壳 1 nF/2 kV+1 MΩ… | 按板级设计与数据手册检查 |
| 常用命令 | ip link show eth0 && cat /sys/class/net/eth0/carrier ; ethtool eth0 \| grep -E 'Speed\|Duplex\|Link detected\|Auto-negotiation' ; ethtool -S eth0 \| grep… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) esp_eth: link up, speed 100 Mbps, duplex full ; E (3400) eth: phy read timeout addr=0 ; W (5200) lan8720: BMCR=0x3100 BMSR=0x782d | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 2444 示例：帧长 52 B、CRC16=0xC5CC、RSSI -64 dBm、退避 16 s、输入约 1364 token/输出约 164 token（示例单价折算 USD 0.000606） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-eth；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-new-076 的版本、链接与复查周期 |

## 本页事实清单（D05-new-076）

- **事实 1：** RMII 接口使用 50 MHz 参考时钟，信号包括 TX_EN、TXD0、TXD1、RXD0、RXD1、CRS_DV 以及 MDIO/MDC 管理接口。（D05-new-076）
- **事实 2：** 100BASE-TX 使用两对双绞线：RJ45 引脚 1(TX+)、2(TX−)、3(RX+)、6(RX−)；1000BASE-T 使用全部 4 对 8 芯。（D05-new-076）
- **事实 3：** PHY 标准寄存器 BMCR 0x00 bit15 软复位（自清除）、bit12 自动协商使能、bit9 重启协商；BMSR 0x01 bit2 链路状态、bit5 协商完成。（D05-new-076）
- **事实 4：** 以太网帧最小 64 字节（含 4 字节 FCS），最大 1518 字节（不含 802.1Q 标签），带 VLAN 标签为 1522 字节。（D05-new-076）
- **事实 5：** 以太网 FCS 使用 CRC-32 多项式 0x04C11DB7（反射形式 0xEDB88320），初值 0xFFFFFFFF，结果取反并低字节先发送。（D05-new-076）
- **事实 6：** 上下文包包含：问题描述、复现命令、版本/commit、配置、最小日志、抓包摘要、硬件接线图与期望结果。（D05-new-076）
- **事实 7：** 日志先按时间窗与关键字裁剪，单次提交给模型的证据建议 ≤4–8 k token 并标注文件名/行号。（D05-new-076）
- **事实 8：** 提交前脱敏：Wi-Fi 密码、MQTT 口令、TLS 私钥、设备 MAC 后 3 字节、公网 IP 与客户数据。（D05-new-076）
- **事实 9：** 抓包只提供关键帧摘要（握手、断连、重传、错误码），完整 pcap 仅本地留存。（D05-new-076）
- **事实 10：** 种子 2444 示例：帧长 52 B、CRC16=0xC5CC、RSSI -64 dBm、退避 16 s、输入约 1364 token/输出约 164 token（示例单价折算 USD 0.000606）（D05-new-076）

## 问题背景与适用边界：AI 辅助调试——以太网 PHY…（D05-new-076）

阅读「AI 辅助调试——以太网 PHY/RJ45 链路与 RMII×调试上下文打包与脱敏」（D05-new-076）前先确认 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…，再按调试上下文打包与脱敏收集证据并运行 `ip link show eth0 && cat /sys/class/net/eth0/carrier`。（记录 S2444-0288/1） 每条结论都对应 ESP-IDF Ethernet 文档的章节/版本与本地命令输出，核验日期 2026-12-16（记录 D05-new-076）。（记录 S2444-0288/2）

检查 D05-new-076 时不要漏掉：抓包只提供关键帧摘要（握手、断连、重传、错误码），完整 pcap 仅本地留存。（D05-new-076）；把它对应到编号 S2444-0288 的命令输出。对 D05-new-076 而言，10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522 B），这是后续判定与回归的依据（S2444-0288）。工作底稿里应保留这一条：RMII REF_CLK 50 MHz±50 ppm；MDC ≤2.5 MHz（IEEE 802.3）；自协商 1–3 s；链路 up 后 1–2 s 稳定；复位保持 ≥10 ms（D05-new-076 / S2444-0288）。

另一条可核验信息：STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3；它决定以太网 PHY/RJ45 链路与 RMII 的排错顺序与回退点（D05-new-076 / S2444-0288）。在以太网 PHY/RJ45 链路与 RMII 任务里，典型故障现象：link up 但 ping 不通，随后用 D05-new-076/S2444-0288 的记录对照预期。编号 S2444-0288（D05-new-076）的算例条件：CRC16=0xC5CC，帧长 52 B，信号 -64 dBm，重试退避 16 s，预算 1364+164 token（USD 0.000606）。

关键参数包括 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…，寄存器/协议字段涉及 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN…；任何示例值都写成可复算条件而非“实测”口吻（补充：见「AI 辅助调试——以太网 PHY/RJ45 链路与 RMII×调试上下文打包与脱敏」）。（记录 S2444-0288/3） 归档时保留成功路径、失败尝试与最终 diff；下次遇到同类以太网 PHY/RJ45 链路与 RMII 故障先读本页清单避免重复踩坑。（记录 S2444-0288/4）

复核 D05-new-076 时逐字确认：日志样例：I (1200) esp_eth: link up, speed 100 Mbps, duplex full（S2444-0288）。从以太网 PHY/RJ45 链路与 RMII 的观测点出发，日志样例：W (5200) lan8720: BMCR=0x3100 BMSR=0x782d；D05-new-076 的复跑结果记入 S2444-0288。检查 D05-new-076 时不要漏掉：PHY 地址 strap 冲突；把它对应到编号 S2444-0288 的命令输出。本页 S2444-0288 复算样例：0xC5CC（CRC16）、52 B 载荷、-64 dBm、16 s、1364/164 token、USD 0.000606，记录于 D05-new-076。

页面 D05-new-076 面向需要交付结果的读者：核心是以太网 PHY/RJ45 链路与 RMII 的调试上下文打包与脱敏，参数按 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522… 核对，种子 2444 示例：帧长 52 B、CRC16=0xC5CC、RSSI -64 dBm、退避 16 s、输入约 1364 token/输出约 164 token（示例单价折算 USD 0.000606）。（记录 S2444-0288/5） 示例值核对行（D05-new-076 / S2444-0288）：52 B、CRC16=0xC5CC、-64 dBm、退避 16 s、token 1364/164、费用 USD 0.000606。复查周期：易变信息（价格/版本/许可/API）按 30–90 天复核，链接与手册版本在变更时同步更新（补充：见「AI 辅助调试——以太网 PHY/RJ45 链路与 RMII×调试上下文打包与脱敏」）。（记录 S2444-0288/6）

具体到 D05-new-076：把含密钥的完整日志/固件直接贴给云端模型；上下文过长淹没关键错误。另一条可核验信息：脱敏脚本扫描 token/password/private key/MAC/IP 并替换为替换标记；它决定以太网 PHY/RJ45 链路与 RMII 的排错顺序与回退点（D05-new-076 / S2444-0288）。工作底稿里应保留这一条：归档原始证据与脱敏上下文包的映射关系（哈希）（D05-new-076 / S2444-0288）。

## 交付要点（8 条）（D05-new-076）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `ip link show eth0 && cat /sys/class/net/eth0/carrier` 的退出码/摘要，再决定是否修改配置或代码。记录 D05-new-076：对象以太网 PHY/RJ45 链路与 RMII，方法调试上下文打包与脱敏，验收命令 `ip link show eth0 && cat /sys/class/net/eth0/carrier`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 context-pack-eth-phy，来源锚点 ESP-IDF Ethernet 文档，算例/预算种子 2444 示例：帧长 52 B、CRC16=0xC5CC、RSSI -64 dBm、退避 16 s、输入约 1364 token/输出约 164 token（示例单价折算 USD 0.000606）。
3. **事实参数与口径。** 参数与寄存器以 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN… 为准，写清单位、位宽与条件（如 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…）；涉及写 1 清除/只读位需回读确认。核验口径 D05-new-076：10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…；寄存器/字段 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D05-new-076：先执行 `ip link show eth0 && cat /sys/class/net/eth0/carrier` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 对每个假设写预测与观测；若结果不符，先检查版本/配置/时间同步，再更新证据表。通过标准（D05-new-076）：按模板整理问题、证据、版本与约束四块内容。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大；次级风险：PHY 地址 strap 冲突。两者都应写成反例/失败注入并加入回归集。反例记录（D05-new-076）：RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大；次级风险 PHY 地址 strap 冲突。
7. **权限数据与成本边界。** 权限按最小授权：仅开放完成任务所需的目录、工具与网络端点；抓包/烧录/外发操作保留审批与审计。边界记录（D05-new-076）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D05-new-076）：下次重跑 `ip link show eth0 && cat /sys/class/net/eth0/carrier`，更新来源日期与遗留项清单。

## 取材命令与落地模板（D05-new-076）

以下命令按以太网 PHY/RJ45 链路与 RMII 与调试上下文打包与脱敏的路径改写后执行，输出与版本需保存到证据目录（记录 D05-new-076）（补充：见「AI 辅助调试——以太网 PHY/RJ45 链路与 RMII×调试上下文打包与脱敏」）。

```bash
ip link show eth0 && cat /sys/class/net/eth0/carrier
ethtool eth0 | grep -E 'Speed|Duplex|Link detected|Auto-negotiation'
ethtool -S eth0 | grep -Ei 'err|drop|crc|collision'
ip -s link show eth0
ping -I eth0 -c 100 -i 0.01 192.168.1.1
# 调试上下文打包与脱敏 记录：按模板整理问题、证据、版本与约束四块内容。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 2444 示例：帧长 52 B、CRC16=0xC5CC、RSSI -64 dBm、退避 16 s、输入约 1364 token/输出约 164 token（示例单价折算 USD 0.000606）
sha256sum evidence_D05-new-076.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-new-076）

```text
# 观测点：STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3
# 假设 1：RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大
# 假设 2：PHY 地址 strap 冲突
# 预期日志样例：I (1200) esp_eth: link up, speed 100 Mbps, duplex full
# 注入/回退：拔网线观察 carrier → 采集证据 → 恢复环境
# 判定：上电 3 s 内 link up 且速率/双工符合预期
# 方法要点：按模板整理问题、证据、版本与约束四块内容。；脱敏脚本扫描 token/password/private key/MAC/IP 并替换为替换标记。
```

## 证据与判定表（D05-new-076）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「AI 辅助调试——以太网 PHY/RJ45 链路与…」核对：link down | 差分对/变压器/时钟/复位或 PHY 地址错 | 示波器看 50 MHz+MDIO 读 PHYID | PHYID 读回非 0xFFFF 且 BMSR link=1 |
| 检查维度 2 | 「AI 辅助调试——以太网 PHY/RJ45 链路与…」核对：link up 但不通 | IP/网关/ARP 或 MAC 配置错误 | tcpdump arp + ip addr/route | ARP 请求有应答且路由正确 |
| 检查维度 3 | 「AI 辅助调试——以太网 PHY/RJ45 链路与…」核对：丢包/CRC 错 | 阻抗不连续、变压器不良或时钟抖动 | ethtool -S crc + 眼图 | crc 错误 0 增长且 1000 包 ping 丢包 0 |
| 检查维度 4 | 「AI 辅助调试——以太网 PHY/RJ45 链路与…」核对：按模板整理问题、证据、版本与约束四块内容。| 是否满足「按模板整理问题、证据、版本与约束四块内容。」 | 命令 `ip link show eth0 && cat /sys/class/net/eth0… | 通过 / 需复核（D05-new-076） |
| 检查维度 5 | 「AI 辅助调试——以太网 PHY/RJ45 链路与…」核对：脱敏脚本扫描 token/password/private key… | 是否满足「脱敏脚本扫描 token/password/private key/MAC/IP…」 | 命令 `ip link show eth0 && cat /sys/class/net/eth0… | 通过 / 需复核（D05-new-076） |

## 预算、重试与时间口径（D05-new-076）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1364 token / 输出约 164 token | 按示例单价折算 USD 0.000606；种子 2444 示例：帧长 52 B、CRC16=0xC5CC、RSSI -64 dBm、退避 16 s、输入约 1364 token/输出约 164 token（示例单价折算 USD 0.000606） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -64 dBm，帧长 52 B，CRC16=0xC5CC | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-new-076 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 反模式提醒（D05-new-076）

- **误区 1：** 把「RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-new-076）。纠正：PHY 地址 strap 冲突（记录 D05-new-076）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF Ethernet 文档的适用版本/章节需与以太网 PHY/RJ45 链路与 RMII 匹配（D05-new-076）。纠正：网络变压器中心抽头未正确去耦或差分对反接（记录 D05-new-076）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 PHY 地址 strap 冲突，必须保留失败输出与 diff（D05-new-076）。纠正：把含密钥的完整日志/固件直接贴给云端模型；上下文过长淹没关键错误（记录 D05-new-076）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 2444 示例：帧长 52 B、CRC16=0xC5CC、RSSI -64 dBm、退避 16 s、输入约 1364 token/输出约 164 token（示例单价折算 USD 0.000606） 仅作口径说明，上板需仪器与环境记录（D05-new-076）。纠正：RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大（记录 D05-new-076）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-new-076）。纠正：PHY 地址 strap 冲突（记录 D05-new-076）。

## 验收检查清单（D05-new-076）

- [ ] 按模板整理问题、证据、版本与约束四块内容。（D05-new-076）
- [ ] 脱敏脚本扫描 token/password/private key/MAC/IP 并替换为替换标记。（D05-new-076）
- [ ] 裁剪日志到故障前后 10 s 窗口并按模块分组。（D05-new-076）
- [ ] 归档原始证据与脱敏上下文包的映射关系（哈希）。（D05-new-076）
- [ ] 上电 3 s 内 link up 且速率/双工符合预期（D05-new-076）
- [ ] 1000 包 ping 0 丢包、RTT 稳定（D05-new-076）
- [ ] 已保存 `ip link show eth0 && cat /sys/class/net/eth0/carrier` 的原始输出、退出码与版本/日期（2026-12-16）（D05-new-076）
- [ ] 已核对 ESP-IDF Ethernet 文档的适用版本/章节并标注来源（D05-new-076）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-new-076）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-new-076）

## 参考与互链（D05-new-076）

- 配套深化页：[r05-deepen-076-context-pack-eth-phy-audit-license.md](r05-deepen-076-context-pack-eth-phy-audit-license.md)
- 同模块关联：[r05-080-fix-regression-eth-phy.md](r05-080-fix-regression-eth-phy.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 来源与核验日期（D05-new-076）

以下来源用于「AI 辅助调试——以太网 PHY/RJ45 链路与…」 口径核对（记录 D05-new-076），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF Ethernet 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-076）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-076）
- RFC 894 IP over Ethernet：[https://www.rfc-editor.org/rfc/rfc894.html](https://www.rfc-editor.org/rfc/rfc894.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-076）
- RFC 1071 Internet 校验和：[https://www.rfc-editor.org/rfc/rfc1071.html](https://www.rfc-editor.org/rfc/rfc1071.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-076）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-076）

---

**上一篇**：[假设清单与单变量实验：以太网 PHY/RJ45 链路与 RMII场景的操作与验收](./r05-075-hypothesis-loop-eth-phy.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[以太网 PHY/RJ45 链路与 RMII 抓包与仪器协作取证：证据、命令与回归](./r05-077-instrument-capture-eth-phy.md)
