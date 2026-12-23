---
title: "深化：面向以太网 PHY的故障注入与边界复现全流程——跨工具同任务对照"
description: "跨工具同任务对照：围绕「面向以太网 PHY的故障注入与边界复现全流程」补充以太网 PHY/RJ45 链路与 RMII 的失败假设复盘、跨工具对照、弱网/并发注入与回归证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "AI辅助调试", "eth-phy", "topic/ethernet"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d05-ai-debugging/r05-078-fault-inject-eth-phy.md"
sources:
  - "ESP-IDF Ethernet 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 894 IP over Ethernet · https://www.rfc-editor.org/rfc/rfc894.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 1071 Internet 校验和 · https://www.rfc-editor.org/rfc/rfc1071.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux 内核网络文档 · https://docs.kernel.org/networking/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 面向以太网 PHY的故障注入与边界复现全流程——跨工具同任务对照

「深化：面向以太网 PHY的故障注入与边界复现全流程——跨工具同任务对照」不假设读者已记住手册细节，因此把对象「以太网 PHY/RJ45 链路与 RMII」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-deepen-078）。本页按故障注入与边界复现组织：验收命令为 `ip link show eth0 && cat /sys/class/net/eth0/carrier`，通过标准为「定义注入矩阵：故障类型 × 强度 × 注入时刻（补充：见「深化：面向以太网 PHY的故障注入与边界复现全流程——跨工具同任务对照」）。」，核验日期 2026-12-16；算例口径种子 2651 示例：帧长 19 B、CRC16=0x2BEB、RSSI -51 dBm、退避 2 s、输入约 1571 token/输出约 371 token（示例单价折算 USD 0.000916）。

## 对象、参数与验收锚点：深化：面向以太网 PHY的故障注入与边界…（D05-deepen-078）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 以太网 PHY/RJ45 链路与 RMII · 记录 D05-deepen-078 |
| 主题焦点 | 跨工具同任务对照：围绕「面向以太网 PHY的故障注入与边界复现全流程」补充以太网 PHY/RJ45 链路与 RMII 的失败假设复盘、跨工具对照、弱网/并发注入与回归证据 · 记录 D05-deepen-078 |
| 关键参数/锚点 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN… · 记录 D05-deepen-078 |
| 寄存器/环境/约束 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… · 记录 D05-deepen-078 |
| 主验证命令 | `ip link show eth0 && cat /sys/class/net/eth0/carrier` · 记录 D05-deepen-078 |
| 验收指标 | 定义注入矩阵：故障类型 × 强度 × 注入时刻。· 记录 D05-deepen-078 |
| 适用版本/核验日期 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) /…；核验日期：2026-12-16 · 记录 D05-deepen-078 |

## 关键字段与命令速查表：深化：面向以太网 PHY的故障注入与边界复现…（D05-deepen-078）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) / RTL8211F (RGMII 千兆) | 页面对象以太网 PHY（D05-deepen-078） |
| 关键参数与范围 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522 B） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | RMII REF_CLK 50 MHz±50 ppm；MDC ≤2.5 MHz（IEEE 802.3）；自协商 1–3 s；链路 up 后 1–2 s 稳定；复位保持 ≥10 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | RMII：TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK + MDIO/MDC；RJ45 引脚 1(TX+)/2(TX−)/3(RX+)/6(RX−)；变压器中心抽头 3.3 V 100 nF+10 µF；屏蔽壳 1 nF/2 kV+1 MΩ… | 按板级设计与数据手册检查 |
| 常用命令 | ip link show eth0 && cat /sys/class/net/eth0/carrier ; ethtool eth0 \| grep -E 'Speed\|Duplex\|Link detected\|Auto-negotiation' ; ethtool -S eth0 \| grep… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) esp_eth: link up, speed 100 Mbps, duplex full ; E (3400) eth: phy read timeout addr=0 ; W (5200) lan8720: BMCR=0x3100 BMSR=0x782d | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 2651 示例：帧长 19 B、CRC16=0x2BEB、RSSI -51 dBm、退避 2 s、输入约 1571 token/输出约 371 token（示例单价折算 USD 0.000916） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-eth；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-deepen-078 的版本、链接与复查周期 |

## 具体事实（10 项）（D05-deepen-078）

- **事实 1：** RMII 接口使用 50 MHz 参考时钟，信号包括 TX_EN、TXD0、TXD1、RXD0、RXD1、CRS_DV 以及 MDIO/MDC 管理接口。（D05-deepen-078）
- **事实 2：** 100BASE-TX 使用两对双绞线：RJ45 引脚 1(TX+)、2(TX−)、3(RX+)、6(RX−)；1000BASE-T 使用全部 4 对 8 芯。（D05-deepen-078）
- **事实 3：** PHY 标准寄存器 BMCR 0x00 bit15 软复位（自清除）、bit12 自动协商使能、bit9 重启协商；BMSR 0x01 bit2 链路状态、bit5 协商完成。（D05-deepen-078）
- **事实 4：** 以太网帧最小 64 字节（含 4 字节 FCS），最大 1518 字节（不含 802.1Q 标签），带 VLAN 标签为 1522 字节。（D05-deepen-078）
- **事实 5：** 以太网 FCS 使用 CRC-32 多项式 0x04C11DB7（反射形式 0xEDB88320），初值 0xFFFFFFFF，结果取反并低字节先发送。（D05-deepen-078）
- **事实 6：** 故障注入清单涵盖断网、丢包、延迟、抖动、重复、乱序、断电、弱信号、错误凭据与服务器 5xx。（D05-deepen-078）
- **事实 7：** Linux 用 tc netem 注入弱网，嵌入式用可编程衰减器/屏蔽箱或软件丢包开关。（D05-deepen-078）
- **事实 8：** 注入强度按阶梯递增（丢包 1%→5%→10%），记录首次失效阈值而非只测极限。（D05-deepen-078）
- **事实 9：** 每次注入必须可一键恢复（tc qdisc del dev eth0 root），并确认恢复后功能自愈。（D05-deepen-078）
- **事实 10：** 种子 2651 示例：帧长 19 B、CRC16=0x2BEB、RSSI -51 dBm、退避 2 s、输入约 1571 token/输出约 371 token（示例单价折算 USD 0.000916）（D05-deepen-078）

## 场景说明与限制条件：深化：面向以太网 PHY的故障注入与边界…（D05-deepen-078）

阅读「深化：面向以太网 PHY的故障注入与边界复现全流程——跨工具同任务对照」（D05-deepen-078）前先确认 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…，再按故障注入与边界复现收集证据并运行 `ip link show eth0 && cat /sys/class/net/eth0/carrier`。（记录 S2651-1205/1） 操作时先读 ESP-IDF Ethernet 文档的版本与章节，再对照本地 `ip link show eth0 && cat /sys/class/net/eth0/carrier` 输出；若结果不符，回到 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN… 检查配置差异。（记录 S2651-1205/2）

具体到 D05-deepen-078：日志样例：W (5200) lan8720: BMCR=0x3100 BMSR=0x782d。将 PHY 地址 strap 冲突列为 D05-deepen-078 的必填证据（编号 S2651-1205）。对 D05-deepen-078 的验收而言，注入后未清理 qdisc/路由导致后续结果全部污染；只测单一故障不测叠加；核对通过后登记 S2651-1205。

结合故障注入与边界复现，定义注入矩阵：故障类型 × 强度 × 注入时刻；若与预期不符，按 S2651-1205 回到原始证据定位（D05-deepen-078）。执行故障注入与边界复现时注意：定位失效阈值与错误处理路径，验证超时/重试/回滚；最终由 D05-deepen-078 的清单核验（S2651-1205）。本页 S2651-1205 复算样例：0x2BEB（CRC16）、19 B 载荷、-51 dBm、2 s、1571/371 token、USD 0.000916，记录于 D05-deepen-078。

把正常与异常现象都转为可判定条目，并保存到以太网 PHY/RJ45 链路与 RMII 的证据目录；参数 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…（补充：见「深化：面向以太网 PHY的故障注入与边界复现全流程——跨工具同任务对照」）。（记录 S2651-1205/3） 本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期。（记录 S2651-1205/4）

在 D05-deepen-078 的证据表中补一行：RMII 接口使用 50 MHz 参考时钟，信号包括 TX_EN、TXD0、TXD1、RXD0、RXD1、CRS_DV 以及 MDIO/MDC 管理接口。（D05-deepen-078）（编号 S2651-1205）。执行故障注入与边界复现时注意：PHY 标准寄存器 BMCR 0x00 bit15 软复位（自清除）、bit12 自动协商使能、bit9 重启协商；BMSR 0x01 bit2 链路状态、bit5 协商完成。（D05-deepen-078）；最终由 D05-deepen-078 的清单核验（S2651-1205）。记录 D05-deepen-078 的关键前提：以太网 FCS 使用 CRC-32 多项式 0x04C11DB7（反射形式 0xEDB88320），初值 0xFFFFFFFF，结果取反并低字节先发送。（D05-deepen-078）；对应 S2651-1205 的证据文件。本页 D05-deepen-078 的种子算例（S2651-1205）：帧长 19 B、CRC16=0x2BEB、RSSI -51 dBm、退避 2 s、输入约 1571 token/输出约 371 token（USD 0.000916）。

本页 D05-deepen-078 的讨论边界限定在以太网 PHY/RJ45 链路与 RMII：不做无关 refactor，只围绕故障注入与边界复现收集可验证证据，种子 2651 示例：帧长 19 B、CRC16=0x2BEB、RSSI -51 dBm、退避 2 s、输入约 1571 token/输出约 371 token（示例单价折算 USD 0.000916）。（记录 S2651-1205/5） 示例值核对行（D05-deepen-078 / S2651-1205）：19 B、CRC16=0x2BEB、-51 dBm、退避 2 s、token 1571/371、费用 USD 0.000916。本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期（补充：见「深化：面向以太网 PHY的故障注入与边界复现全流程——跨工具同任务对照」）。（记录 S2651-1205/6）

具体到 D05-deepen-078：Linux 用 tc netem 注入弱网，嵌入式用可编程衰减器/屏蔽箱或软件丢包开关。（D05-deepen-078）。把上述事实落到以太网 PHY/RJ45 链路与 RMII 场景：每次注入必须可一键恢复（tc qdisc del dev eth0 root），并确认恢复后功能自愈。（D05-deepen-078），最终以 `ip link show eth0 && cat /sys/class/net/eth0/carrier` 输出复核（D05-deepen-078 / S2651-1205）。把以下内容写入 D05-deepen-078 的复现记录：10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522 B）（S2651-1205）。

## 方法要点（8 条）（D05-deepen-078）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `ip link show eth0 && cat /sys/class/net/eth0/carrier` 的退出码/摘要，再决定是否修改配置或代码。记录 D05-deepen-078：对象以太网 PHY/RJ45 链路与 RMII，方法故障注入与边界复现，验收命令 `ip link show eth0 && cat /sys/class/net/eth0/carrier`。
2. **输入证据与上下文。** 把 ESP-IDF Ethernet 文档的适用版本、章节与本地 `ip link show eth0 && cat /sys/class/net/eth0/carrier` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 fault-inject-eth-phy-cross-tool，来源锚点 ESP-IDF Ethernet 文档，算例/预算种子 2651 示例：帧长 19 B、CRC16=0x2BEB、RSSI -51 dBm、退避 2 s、输入约 1571 token/输出约 371 token（示例单价折算 USD 0.000916）。
3. **事实参数与口径。** 参数与寄存器以 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN… 为准，写清单位、位宽与条件（如 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…）；涉及写 1 清除/只读位需回读确认。核验口径 D05-deepen-078：10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…；寄存器/字段 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D05-deepen-078：先执行 `ip link show eth0 && cat /sys/class/net/eth0/carrier` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖定义注入矩阵：故障类型 × 强度 × 注入时刻。与异常路径；保留 `ip link show eth0 && cat /sys/class/net/eth0/carrier` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D05-deepen-078）：定义注入矩阵：故障类型 × 强度 × 注入时刻。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D05-deepen-078）：RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大；次级风险 PHY 地址 strap 冲突。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D05-deepen-078）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `ip link show eth0 && cat /sys/class/net/eth0/carrier` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D05-deepen-078）：下次重跑 `ip link show eth0 && cat /sys/class/net/eth0/carrier`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D05-deepen-078）

以下命令按以太网 PHY/RJ45 链路与 RMII 与故障注入与边界复现的路径改写后执行，输出与版本需保存到证据目录（记录 D05-deepen-078）（补充：见「深化：面向以太网 PHY的故障注入与边界复现全流程——跨工具同任务对照」）。

```bash
ip link show eth0 && cat /sys/class/net/eth0/carrier
ethtool eth0 | grep -E 'Speed|Duplex|Link detected|Auto-negotiation'
ethtool -S eth0 | grep -Ei 'err|drop|crc|collision'
ip -s link show eth0
ping -I eth0 -c 100 -i 0.01 192.168.1.1
# 故障注入与边界复现 记录：定义注入矩阵：故障类型 × 强度 × 注入时刻。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 2651 示例：帧长 19 B、CRC16=0x2BEB、RSSI -51 dBm、退避 2 s、输入约 1571 token/输出约 371 token（示例单价折算 USD 0.000916）
sha256sum evidence_D05-deepen-078.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-deepen-078）

```text
# 观测点：STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3
# 假设 1：RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大
# 假设 2：PHY 地址 strap 冲突
# 预期日志样例：I (1200) esp_eth: link up, speed 100 Mbps, duplex full
# 注入/回退：拔网线观察 carrier → 采集证据 → 恢复环境
# 判定：上电 3 s 内 link up 且速率/双工符合预期
# 方法要点：定义注入矩阵：故障类型 × 强度 × 注入时刻。；记录基线指标后逐项注入并保存日志/抓包。
```

## 风险与证据矩阵（D05-deepen-078）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：面向以太网 PHY的故障注入与边界复现全流程—…」核对：link down | 差分对/变压器/时钟/复位或 PHY 地址错 | 示波器看 50 MHz+MDIO 读 PHYID | PHYID 读回非 0xFFFF 且 BMSR link=1 |
| 检查维度 2 | 「深化：面向以太网 PHY的故障注入与边界复现全流程—…」核对：link up 但不通 | IP/网关/ARP 或 MAC 配置错误 | tcpdump arp + ip addr/route | ARP 请求有应答且路由正确 |
| 检查维度 3 | 「深化：面向以太网 PHY的故障注入与边界复现全流程—…」核对：丢包/CRC 错 | 阻抗不连续、变压器不良或时钟抖动 | ethtool -S crc + 眼图 | crc 错误 0 增长且 1000 包 ping 丢包 0 |
| 检查维度 4 | 「深化：面向以太网 PHY的故障注入与边界复现全流程—…」核对：定义注入矩阵：故障类型 × 强度 × 注入时刻。| 是否满足「定义注入矩阵：故障类型 × 强度 × 注入时刻。」 | 命令 `ip link show eth0 && cat /sys/class/net/eth0… | 通过 / 需复核（D05-deepen-078） |
| 检查维度 5 | 「深化：面向以太网 PHY的故障注入与边界复现全流程—…」核对：记录基线指标后逐项注入并保存日志/抓包。| 是否满足「记录基线指标后逐项注入并保存日志/抓包。」 | 命令 `ip link show eth0 && cat /sys/class/net/eth0… | 通过 / 需复核（D05-deepen-078） |

## 资源与成本口径（D05-deepen-078）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1571 token / 输出约 371 token | 按示例单价折算 USD 0.000916；种子 2651 示例：帧长 19 B、CRC16=0x2BEB、RSSI -51 dBm、退避 2 s、输入约 1571 token/输出约 371 token（示例单价折算 USD 0.000916） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -51 dBm，帧长 19 B，CRC16=0x2BEB | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-deepen-078 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 失败样例与纠正（D05-deepen-078）

- **误区 1：** 把「RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-deepen-078）。纠正：PHY 地址 strap 冲突（记录 D05-deepen-078）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF Ethernet 文档的适用版本/章节需与以太网 PHY/RJ45 链路与 RMII 匹配（D05-deepen-078）。纠正：网络变压器中心抽头未正确去耦或差分对反接（记录 D05-deepen-078）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 PHY 地址 strap 冲突，必须保留失败输出与 diff（D05-deepen-078）。纠正：注入后未清理 qdisc/路由导致后续结果全部污染；只测单一故障不测叠加（记录 D05-deepen-078）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 2651 示例：帧长 19 B、CRC16=0x2BEB、RSSI -51 dBm、退避 2 s、输入约 1571 token/输出约 371 token（示例单价折算 USD 0.000916） 仅作口径说明，上板需仪器与环境记录（D05-deepen-078）。纠正：RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大（记录 D05-deepen-078）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-deepen-078）。纠正：PHY 地址 strap 冲突（记录 D05-deepen-078）。

## 放行检查（D05-deepen-078）

- [ ] 定义注入矩阵：故障类型 × 强度 × 注入时刻。（D05-deepen-078）
- [ ] 记录基线指标后逐项注入并保存日志/抓包。（D05-deepen-078）
- [ ] 定位失效阈值与错误处理路径，验证超时/重试/回滚。（D05-deepen-078）
- [ ] 修复后重复注入矩阵，确保全部通过并更新清单。（D05-deepen-078）
- [ ] 上电 3 s 内 link up 且速率/双工符合预期（D05-deepen-078）
- [ ] 1000 包 ping 0 丢包、RTT 稳定（D05-deepen-078）
- [ ] 已保存 `ip link show eth0 && cat /sys/class/net/eth0/carrier` 的原始输出、退出码与版本/日期（2026-12-16）（D05-deepen-078）
- [ ] 已核对 ESP-IDF Ethernet 文档的适用版本/章节并标注来源（D05-deepen-078）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-deepen-078）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-deepen-078）

## 关联页面（D05-deepen-078）

- 基础页：[r05-078-fault-inject-eth-phy.md](r05-078-fault-inject-eth-phy.md)
- 同模块关联：[r05-deepen-090-fix-regression-ota-update-cross-tool.md](r05-deepen-090-fix-regression-ota-update-cross-tool.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 来源与核验日期（D05-deepen-078）

以下来源用于「深化：面向以太网 PHY的故障注入与边界复现全流程——跨工具同任…」 口径核对（记录 D05-deepen-078），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF Ethernet 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-078）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-078）
- RFC 894 IP over Ethernet：[https://www.rfc-editor.org/rfc/rfc894.html](https://www.rfc-editor.org/rfc/rfc894.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-078）
- RFC 1071 Internet 校验和：[https://www.rfc-editor.org/rfc/rfc1071.html](https://www.rfc-editor.org/rfc/rfc1071.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-078）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-078）

---

**上一篇**：[以太网 PHY/RJ45 链路与 RMII 抓包与仪器协作取证：证据、命令与回归——版本升](./r05-deepen-077-instrument-capture-eth-phy-upgrade-regression.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[以太网 PHY/RJ45 链路与 RMII的寄存器/配置差异对比：AI 辅助调试实战——失](./r05-deepen-079-register-diff-eth-phy-failure-postmortem.md)
