---
title: "深化：以太网 PHY/RJ45 链路与 RMII：修复验证与回归防复发排错手册——弱网与并发压测"
description: "弱网与并发压测：围绕「以太网 PHY/RJ45 链路与 RMII：修复验证与回归防复发排错手册」补充以太网 PHY/RJ45 链路与 RMII 的失败假设复盘、跨工具对照、弱网/并发注入与回归证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "AI辅助调试", "eth-phy", "topic/ethernet"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d05-ai-debugging/r05-080-fix-regression-eth-phy.md"
sources:
  - "ESP-IDF Ethernet 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 894 IP over Ethernet · https://www.rfc-editor.org/rfc/rfc894.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 1071 Internet 校验和 · https://www.rfc-editor.org/rfc/rfc1071.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux 内核网络文档 · https://docs.kernel.org/networking/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 以太网 PHY/RJ45 链路与 RMII：修复验证与回归防复发排错手册——弱网与并发压测

「深化：以太网 PHY/RJ45 链路与 RMII：修复验证与回归防复发排错手册——弱网与并发压测」不假设读者已记住手册细节，因此把对象「以太网 PHY/RJ45 链路与 RMII」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-deepen-080）。本页按修复验证与回归防复发组织：验收命令为 `ip link show eth0 && cat /sys/class/net/eth0/carrier`，通过标准为「保存修复前失败日志与基线指标（补充：见「深化：以太网 PHY/RJ45 链路与 RMII：修复验证与回归防复发排错手册——弱网与并发压测」）。」，核验日期 2026-12-16；算例口径种子 2845 示例：帧长 93 B、CRC16=0x640D、RSSI -80 dBm、退避 1 s、输入约 365 token/输出约 565 token（示例单价折算 USD 0.000787）。

## 本页信息卡：深化：以太网 PHY/RJ45 链路与…（D05-deepen-080）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 以太网 PHY/RJ45 链路与 RMII · 记录 D05-deepen-080 |
| 主题焦点 | 弱网与并发压测：围绕「以太网 PHY/RJ45 链路与 RMII：修复验证与回归防复发排错手册」补充以太网 PHY/RJ45 链路与 RMII 的失败假设复盘、跨工具对照、弱网/并发注入与回归证据 · 记录 D05-deepen-080 |
| 关键参数/锚点 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN… · 记录 D05-deepen-080 |
| 寄存器/环境/约束 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… · 记录 D05-deepen-080 |
| 主验证命令 | `ip link show eth0 && cat /sys/class/net/eth0/carrier` · 记录 D05-deepen-080 |
| 验收指标 | 保存修复前失败日志与基线指标。· 记录 D05-deepen-080 |
| 适用版本/核验日期 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) /…；核验日期：2026-12-16 · 记录 D05-deepen-080 |

## 故障现象与参数对照：深化：以太网 PHY/RJ45 链路与…（D05-deepen-080）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) / RTL8211F (RGMII 千兆) | 页面对象以太网 PHY（D05-deepen-080） |
| 关键参数与范围 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522 B） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | RMII REF_CLK 50 MHz±50 ppm；MDC ≤2.5 MHz（IEEE 802.3）；自协商 1–3 s；链路 up 后 1–2 s 稳定；复位保持 ≥10 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | RMII：TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK + MDIO/MDC；RJ45 引脚 1(TX+)/2(TX−)/3(RX+)/6(RX−)；变压器中心抽头 3.3 V 100 nF+10 µF；屏蔽壳 1 nF/2 kV+1 MΩ… | 按板级设计与数据手册检查 |
| 常用命令 | ip link show eth0 && cat /sys/class/net/eth0/carrier ; ethtool eth0 \| grep -E 'Speed\|Duplex\|Link detected\|Auto-negotiation' ; ethtool -S eth0 \| grep… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) esp_eth: link up, speed 100 Mbps, duplex full ; E (3400) eth: phy read timeout addr=0 ; W (5200) lan8720: BMCR=0x3100 BMSR=0x782d | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 2845 示例：帧长 93 B、CRC16=0x640D、RSSI -80 dBm、退避 1 s、输入约 365 token/输出约 565 token（示例单价折算 USD 0.000787） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-eth；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-deepen-080 的版本、链接与复查周期 |

## 本页事实清单（D05-deepen-080）

- **事实 1：** RMII 接口使用 50 MHz 参考时钟，信号包括 TX_EN、TXD0、TXD1、RXD0、RXD1、CRS_DV 以及 MDIO/MDC 管理接口。（D05-deepen-080）
- **事实 2：** 100BASE-TX 使用两对双绞线：RJ45 引脚 1(TX+)、2(TX−)、3(RX+)、6(RX−)；1000BASE-T 使用全部 4 对 8 芯。（D05-deepen-080）
- **事实 3：** PHY 标准寄存器 BMCR 0x00 bit15 软复位（自清除）、bit12 自动协商使能、bit9 重启协商；BMSR 0x01 bit2 链路状态、bit5 协商完成。（D05-deepen-080）
- **事实 4：** 以太网帧最小 64 字节（含 4 字节 FCS），最大 1518 字节（不含 802.1Q 标签），带 VLAN 标签为 1522 字节。（D05-deepen-080）
- **事实 5：** 以太网 FCS 使用 CRC-32 多项式 0x04C11DB7（反射形式 0xEDB88320），初值 0xFFFFFFFF，结果取反并低字节先发送。（D05-deepen-080）
- **事实 6：** 修复前必须先复现失败并保存日志，修复后在同一环境跑同一用例确认由失败变通过。（D05-deepen-080）
- **事实 7：** 改动遵循最小化：只改根因相关代码，不顺手重构无关模块，diff 可逐行解释。（D05-deepen-080）
- **事实 8：** 回归用例应加入自动化测试/CI，覆盖原始故障与至少两个相邻边界。（D05-deepen-080）
- **事实 9：** 验证通过需同时检查错误计数、内存/句柄、功耗或延迟等非功能指标未退化。（D05-deepen-080）
- **事实 10：** 种子 2845 示例：帧长 93 B、CRC16=0x640D、RSSI -80 dBm、退避 1 s、输入约 365 token/输出约 565 token（示例单价折算 USD 0.000787）（D05-deepen-080）

## 工程场景与边界条件：深化：以太网 PHY/RJ45 链路与…（D05-deepen-080）

本页 D05-deepen-080 处理「深化：以太网 PHY/RJ45 链路与 RMII：修复验证与回归防复发排错手册——弱网与并发压测」，对象锁定为以太网 PHY/RJ45 链路与 RMII，方法以修复验证与回归防复发为主线，先固定种子 2845 示例：帧长 93 B、CRC16=0x640D、RSSI -80 dBm、退避 1 s、输入约 365 token/输出约 565 token（示例单价折算 USD 0.000787）。（记录 S2845-5649/1） 风险前置检查：RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大；同时避免 PHY 地址 strap 冲突。两项都要写成失败注入或回归用例（补充：见「深化：以太网 PHY/RJ45 链路与 RMII：修复验证与回归防复发排错手册——弱网与并发压测」）。（记录 S2845-5649/2）

工作底稿里应保留这一条：日志样例：I (1200) esp_eth: link up, speed 100 Mbps, duplex full（D05-deepen-080 / S2845-5649）（补充：见「深化：以太网 PHY/RJ45 链路与 RMII：修复验证与回归防复发排错手册——弱网与并发压测」）。将日志样例：W (5200) lan8720: BMCR=0x3100 BMSR=0x782d 列为 D05-deepen-080 的必填证据（编号 S2845-5649）。对 D05-deepen-080 的验收而言，PHY 地址 strap 冲突；核对通过后登记 S2845-5649。

另一条可核验信息：网络变压器中心抽头未正确去耦或差分对反接；它决定以太网 PHY/RJ45 链路与 RMII 的排错顺序与回退点（D05-deepen-080 / S2845-5649）。针对修复验证与回归防复发的落地：保存修复前失败日志与基线指标；把 D05-deepen-080 的判定结果写入 S2845-5649。本页 S2845-5649 复算样例：0x640D（CRC16）、93 B 载荷、-80 dBm、1 s、365/565 token、USD 0.000787，记录于 D05-deepen-080。

如果 ESP-IDF Ethernet 文档的条目与旧文章冲突，以当前官方文档+可复现实验为准，并在页面追加修订说明（补充：见「深化：以太网 PHY/RJ45 链路与 RMII：修复验证与回归防复发排错手册——弱网与并发压测」）。（记录 S2845-5649/3） 遗留项须写清影响范围、临时绕过方式与到期复查日；D05-deepen-080 记录不得只留结论。（记录 S2845-5649/4）

复核 D05-deepen-080 时逐字确认：运行复现脚本 + 回归套件 + 压力/弱网测试（S2845-5649）。从以太网 PHY/RJ45 链路与 RMII 的观测点出发，RMII 接口使用 50 MHz 参考时钟，信号包括 TX_EN、TXD0、TXD1、RXD0、RXD1、CRS_DV 以及 MDIO/MDC 管理接口。（D05-deepen-080）；D05-deepen-080 的复跑结果记入 S2845-5649。复核清单第 D05-deepen-080 项：PHY 标准寄存器 BMCR 0x00 bit15 软复位（自清除）、bit12 自动协商使能、bit9 重启协商；BMSR 0x01 bit2 链路状态、bit5 协商完成。（D05-deepen-080）（编号 S2845-5649）。对 D05-deepen-080 的预算口径（S2845-5649）：输入 365 token、输出 565 token、折算 USD 0.000787；伴随 0x640D/93 B/-80 dBm/1 s 的复算参数。

把「深化：以太网 PHY/RJ45 链路与 RMII：修复验证与回归防复发排错手册——弱网与并发压测」当作一次可复跑的小工程（D05-deepen-080）：对象以太网 PHY/RJ45 链路与 RMII，关键约束 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…，并用修复验证与回归防复发固定变量。（记录 S2845-5649/5） 对 D05-deepen-080 的预算口径（S2845-5649）：输入 365 token、输出 565 token、折算 USD 0.000787；伴随 0x640D/93 B/-80 dBm/1 s 的复算参数。归档时保留成功路径、失败尝试与最终 diff；下次遇到同类以太网 PHY/RJ45 链路与 RMII 故障先读本页清单避免重复踩坑（补充：见「深化：以太网 PHY/RJ45 链路与 RMII：修复验证与回归防复发排错手册——弱网与并发压测」）。（记录 S2845-5649/6）

检查 D05-deepen-080 时不要漏掉：以太网 FCS 使用 CRC-32 多项式 0x04C11DB7（反射形式 0xEDB88320），初值 0xFFFFFFFF，结果取反并低字节先发送。（D05-deepen-080）；把它对应到编号 S2845-5649 的命令输出。结合以太网 PHY/RJ45 链路与 RMII 的现场条件，改动遵循最小化：只改根因相关代码，不顺手重构无关模块，diff 可逐行解释。（D05-deepen-080）；在 D05-deepen-080 中以 `ip link show eth0 && cat /sys/class/net/eth0/carrier` 复验并登记 S2845-5649。具体到 D05-deepen-080：验证通过需同时检查错误计数、内存/句柄、功耗或延迟等非功能指标未退化。（D05-deepen-080）。

## 核心操作要点（8 条）（D05-deepen-080）

1. **范围与完成定义。** 处理「深化：以太网 PHY/RJ45 链路与 RMII：修复验证与回归防复发排错手册——弱网与并发压测」时先固定完成定义：以 `ip link show eth0 && cat /sys/class/net/eth0/carrier` 复跑并满足「保存修复前失败日志与基线指标。」，改动范围限定在以太网 PHY/RJ45 链路与 RMII，不顺手修改无关模块。记录 D05-deepen-080：对象以太网 PHY/RJ45 链路与 RMII，方法修复验证与回归防复发，验收命令 `ip link show eth0 && cat /sys/class/net/eth0/carrier`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 fix-regression-eth-phy-weaknet-stress，来源锚点 ESP-IDF Ethernet 文档，算例/预算种子 2845 示例：帧长 93 B、CRC16=0x640D、RSSI -80 dBm、退避 1 s、输入约 365 token/输出约 565 token（示例单价折算 USD 0.000787）。
3. **事实参数与口径。** 引用官方来源 ESP-IDF Ethernet 文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D05-deepen-080：10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…；寄存器/字段 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D05-deepen-080：先执行 `ip link show eth0 && cat /sys/class/net/eth0/carrier` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D05-deepen-080）：保存修复前失败日志与基线指标。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大；次级风险：PHY 地址 strap 冲突。两者都应写成反例/失败注入并加入回归集。反例记录（D05-deepen-080）：RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大；次级风险 PHY 地址 strap 冲突。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D05-deepen-080）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 归档包括成功/失败记录、diff、来源与复查日期；团队模板按版本维护并季度复核易变信息。复查安排（D05-deepen-080）：下次重跑 `ip link show eth0 && cat /sys/class/net/eth0/carrier`，更新来源日期与遗留项清单。

## 复现脚本与模块模板（D05-deepen-080）

以下命令按以太网 PHY/RJ45 链路与 RMII 与修复验证与回归防复发的路径改写后执行，输出与版本需保存到证据目录（记录 D05-deepen-080）（补充：见「深化：以太网 PHY/RJ45 链路与 RMII：修复验证与回归防复发排错手册——弱网与并发压测」）。

```bash
ip link show eth0 && cat /sys/class/net/eth0/carrier
ethtool eth0 | grep -E 'Speed|Duplex|Link detected|Auto-negotiation'
ethtool -S eth0 | grep -Ei 'err|drop|crc|collision'
ip -s link show eth0
ping -I eth0 -c 100 -i 0.01 192.168.1.1
# 修复验证与回归防复发 记录：保存修复前失败日志与基线指标。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 2845 示例：帧长 93 B、CRC16=0x640D、RSSI -80 dBm、退避 1 s、输入约 365 token/输出约 565 token（示例单价折算 USD 0.000787）
sha256sum evidence_D05-deepen-080.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-deepen-080）

```text
# 观测点：STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3
# 假设 1：RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大
# 假设 2：PHY 地址 strap 冲突
# 预期日志样例：I (1200) esp_eth: link up, speed 100 Mbps, duplex full
# 注入/回退：拔网线观察 carrier → 采集证据 → 恢复环境
# 判定：上电 3 s 内 link up 且速率/双工符合预期
# 方法要点：保存修复前失败日志与基线指标。；实施最小修复，逐行审查 diff 与副作用。
```

## 风险与证据矩阵（D05-deepen-080）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：以太网 PHY/RJ45 链路与 RMII…」核对：link down | 差分对/变压器/时钟/复位或 PHY 地址错 | 示波器看 50 MHz+MDIO 读 PHYID | PHYID 读回非 0xFFFF 且 BMSR link=1 |
| 检查维度 2 | 「深化：以太网 PHY/RJ45 链路与 RMII…」核对：link up 但不通 | IP/网关/ARP 或 MAC 配置错误 | tcpdump arp + ip addr/route | ARP 请求有应答且路由正确 |
| 检查维度 3 | 「深化：以太网 PHY/RJ45 链路与 RMII…」核对：丢包/CRC 错 | 阻抗不连续、变压器不良或时钟抖动 | ethtool -S crc + 眼图 | crc 错误 0 增长且 1000 包 ping 丢包 0 |
| 检查维度 4 | 「深化：以太网 PHY/RJ45 链路与 RMII…」核对：保存修复前失败日志与基线指标。| 是否满足「保存修复前失败日志与基线指标。」 | 命令 `ip link show eth0 && cat /sys/class/net/eth0… | 通过 / 需复核（D05-deepen-080） |
| 检查维度 5 | 「深化：以太网 PHY/RJ45 链路与 RMII…」核对：实施最小修复，逐行审查 diff 与副作用。| 是否满足「实施最小修复，逐行审查 diff 与副作用。」 | 命令 `ip link show eth0 && cat /sys/class/net/eth0… | 通过 / 需复核（D05-deepen-080） |

## 预算与权限边界表（D05-deepen-080）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 365 token / 输出约 565 token | 按示例单价折算 USD 0.000787；种子 2845 示例：帧长 93 B、CRC16=0x640D、RSSI -80 dBm、退避 1 s、输入约 365 token/输出约 565 token（示例单价折算 USD 0.000787） |
| 重试/退避 | 指数退避示例 1 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -80 dBm，帧长 93 B，CRC16=0x640D | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-deepen-080 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 误区与纠正（D05-deepen-080）

- **误区 1：** 把「RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-deepen-080）。纠正：PHY 地址 strap 冲突（记录 D05-deepen-080）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF Ethernet 文档的适用版本/章节需与以太网 PHY/RJ45 链路与 RMII 匹配（D05-deepen-080）。纠正：网络变压器中心抽头未正确去耦或差分对反接（记录 D05-deepen-080）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 PHY 地址 strap 冲突，必须保留失败输出与 diff（D05-deepen-080）。纠正：只验证成功路径不跑回归；改了配置未同步文档；临时绕过未登记导致复发（记录 D05-deepen-080）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 2845 示例：帧长 93 B、CRC16=0x640D、RSSI -80 dBm、退避 1 s、输入约 365 token/输出约 565 token（示例单价折算 USD 0.000787） 仅作口径说明，上板需仪器与环境记录（D05-deepen-080）。纠正：RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大（记录 D05-deepen-080）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-deepen-080）。纠正：PHY 地址 strap 冲突（记录 D05-deepen-080）。

## 验收核对表（D05-deepen-080）

- [ ] 保存修复前失败日志与基线指标。（D05-deepen-080）
- [ ] 实施最小修复，逐行审查 diff 与副作用。（D05-deepen-080）
- [ ] 运行复现脚本 + 回归套件 + 压力/弱网测试。（D05-deepen-080）
- [ ] 记录根因、修复与复查日期，更新知识库与检查清单。（D05-deepen-080）
- [ ] 上电 3 s 内 link up 且速率/双工符合预期（D05-deepen-080）
- [ ] 1000 包 ping 0 丢包、RTT 稳定（D05-deepen-080）
- [ ] 已保存 `ip link show eth0 && cat /sys/class/net/eth0/carrier` 的原始输出、退出码与版本/日期（2026-12-16）（D05-deepen-080）
- [ ] 已核对 ESP-IDF Ethernet 文档的适用版本/章节并标注来源（D05-deepen-080）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-deepen-080）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-deepen-080）

## 关联阅读（D05-deepen-080）

- 基础页：[r05-080-fix-regression-eth-phy.md](r05-080-fix-regression-eth-phy.md)
- 同模块关联：[r05-deepen-096-context-pack-at-uart-capture-perm.md](r05-deepen-096-context-pack-at-uart-capture-perm.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 引用来源与核验（D05-deepen-080）

以下来源用于「深化：以太网 PHY/RJ45 链路与 RMII…」 口径核对（记录 D05-deepen-080），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认（补充：见「深化：以太网 PHY/RJ45 链路与 RMII：修复验证与回归防复发排错手册——弱网与并发压测」）。

- ESP-IDF Ethernet 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-080）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-080）
- RFC 894 IP over Ethernet：[https://www.rfc-editor.org/rfc/rfc894.html](https://www.rfc-editor.org/rfc/rfc894.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-080）
- RFC 1071 Internet 校验和：[https://www.rfc-editor.org/rfc/rfc1071.html](https://www.rfc-editor.org/rfc/rfc1071.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-080）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-080）

---

**上一篇**：[以太网 PHY/RJ45 链路与 RMII的寄存器/配置差异对比：AI 辅助调试实战——失](./r05-deepen-079-register-diff-eth-phy-failure-postmortem.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[最小可复现构建：无线 OTA 升级、签名与回滚场景的操作与验收——自动化脚本与批处理](./r05-deepen-081-min-repro-ota-update-automation.md)
