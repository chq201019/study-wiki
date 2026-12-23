---
title: "假设清单与单变量实验：以太网 PHY/RJ45 链路与 RMII场景的操作与验收"
description: "以太网 PHY/RJ45 链路与 RMII 场景下的假设清单与单变量实验：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16）（核验日期 2026-12-16）。"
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

# 假设清单与单变量实验：以太网 PHY/RJ45 链路与 RMII场景的操作与验收

「假设清单与单变量实验：以太网 PHY/RJ45 链路与 RMII场景的操作与验收」不假设读者已记住手册细节，因此把对象「以太网 PHY/RJ45 链路与 RMII」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-new-075）。本页按假设清单与单变量实验组织：验收命令为 `ip link show eth0 && cat /sys/class/net/eth0/carrier`，通过标准为「列出至少 5 个独立假设（无线干扰、路由、认证、内存、时序）（补充：见「假设清单与单变量实验：以太网 PHY/RJ45 链路与 RMII场景的操作与验收」）。」，核验日期 2026-12-16；算例口径种子 2347 示例：帧长 75 B、CRC16=0xA9BB、RSSI -77 dBm、退避 4 s、输入约 1267 token/输出约 547 token（示例单价折算 USD 0.001036）。

## 本页信息卡：假设清单与单变量实验：以太网 PHY…（D05-new-075）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 以太网 PHY/RJ45 链路与 RMII · 记录 D05-new-075 |
| 主题焦点 | 以太网 PHY/RJ45 链路与 RMII 场景下的假设清单与单变量实验：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16） · 记录 D05-new-075 |
| 关键参数/锚点 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN… · 记录 D05-new-075 |
| 寄存器/环境/约束 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… · 记录 D05-new-075 |
| 主验证命令 | `ip link show eth0 && cat /sys/class/net/eth0/carrier` · 记录 D05-new-075 |
| 验收指标 | 列出至少 5 个独立假设（无线干扰、路由、认证、内存、时序）。· 记录 D05-new-075 |
| 适用版本/核验日期 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) /…；核验日期：2026-12-16 · 记录 D05-new-075 |

## 故障现象与参数对照：假设清单与单变量实验：以太网 PHY…（D05-new-075）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) / RTL8211F (RGMII 千兆) | 页面对象以太网 PHY（D05-new-075） |
| 关键参数与范围 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522 B） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | RMII REF_CLK 50 MHz±50 ppm；MDC ≤2.5 MHz（IEEE 802.3）；自协商 1–3 s；链路 up 后 1–2 s 稳定；复位保持 ≥10 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | RMII：TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK + MDIO/MDC；RJ45 引脚 1(TX+)/2(TX−)/3(RX+)/6(RX−)；变压器中心抽头 3.3 V 100 nF+10 µF；屏蔽壳 1 nF/2 kV+1 MΩ… | 按板级设计与数据手册检查 |
| 常用命令 | ip link show eth0 && cat /sys/class/net/eth0/carrier ; ethtool eth0 \| grep -E 'Speed\|Duplex\|Link detected\|Auto-negotiation' ; ethtool -S eth0 \| grep… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) esp_eth: link up, speed 100 Mbps, duplex full ; E (3400) eth: phy read timeout addr=0 ; W (5200) lan8720: BMCR=0x3100 BMSR=0x782d | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 2347 示例：帧长 75 B、CRC16=0xA9BB、RSSI -77 dBm、退避 4 s、输入约 1267 token/输出约 547 token（示例单价折算 USD 0.001036） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-eth；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-new-075 的版本、链接与复查周期 |

## 具体事实（10 项）（D05-new-075）

- **事实 1：** RMII 接口使用 50 MHz 参考时钟，信号包括 TX_EN、TXD0、TXD1、RXD0、RXD1、CRS_DV 以及 MDIO/MDC 管理接口。（D05-new-075）
- **事实 2：** 100BASE-TX 使用两对双绞线：RJ45 引脚 1(TX+)、2(TX−)、3(RX+)、6(RX−)；1000BASE-T 使用全部 4 对 8 芯。（D05-new-075）
- **事实 3：** PHY 标准寄存器 BMCR 0x00 bit15 软复位（自清除）、bit12 自动协商使能、bit9 重启协商；BMSR 0x01 bit2 链路状态、bit5 协商完成。（D05-new-075）
- **事实 4：** 以太网帧最小 64 字节（含 4 字节 FCS），最大 1518 字节（不含 802.1Q 标签），带 VLAN 标签为 1522 字节。（D05-new-075）
- **事实 5：** 以太网 FCS 使用 CRC-32 多项式 0x04C11DB7（反射形式 0xEDB88320），初值 0xFFFFFFFF，结果取反并低字节先发送。（D05-new-075）
- **事实 6：** 每次只验证一个可证伪假设，假设写成「如果 X 则观察 Y 应变化为 Z」的形式。（D05-new-075）
- **事实 7：** 实验前先预测结果并记录，避免事后解释；预测错误也是重要证据。（D05-new-075）
- **事实 8：** 优先级按可能性×验证成本排序，先做 5 分钟内可完成的二分实验。（D05-new-075）
- **事实 9：** 连续两次实验不收敛就回到最小复现或补充观测，而不是继续猜。（D05-new-075）
- **事实 10：** 种子 2347 示例：帧长 75 B、CRC16=0xA9BB、RSSI -77 dBm、退避 4 s、输入约 1267 token/输出约 547 token（示例单价折算 USD 0.001036）（D05-new-075）

## 对象拆解与边界：假设清单与单变量实验：以太网 PHY…（D05-new-075）

「假设清单与单变量实验：以太网 PHY/RJ45 链路与 RMII场景的操作与验收」（D05-new-075）不假设读者记住手册细节，先把以太网 PHY/RJ45 链路与 RMII 的寄存器/协议字段与假设清单与单变量实验的观测点放到同一证据目录。（记录 S2347-2120/1） 风险前置检查：RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大；同时避免 PHY 地址 strap 冲突。两项都要写成失败注入或回归用例（补充：见「假设清单与单变量实验：以太网 PHY/RJ45 链路与 RMII场景的操作与验收」）。（记录 S2347-2120/2）

工作底稿里应保留这一条：同时改多个变量导致无法归因；凭直觉直接改代码不记录假设（D05-new-075 / S2347-2120）。对 D05-new-075 的验收而言，为每个假设设计单变量实验与观测指标（日志/抓包/电流）；核对通过后登记 S2347-2120。对 D05-new-075 的验收而言，收敛到根因后补回归用例，并更新排查手册；核对通过后登记 S2347-2120。

把上述事实落到以太网 PHY/RJ45 链路与 RMII 场景：RMII 接口使用 50 MHz 参考时钟，信号包括 TX_EN、TXD0、TXD1、RXD0、RXD1、CRS_DV 以及 MDIO/MDC 管理接口（补充：见「假设清单与单变量实验：以太网 PHY/RJ45 链路与 RMII场景的操作与验收」）。（D05-new-075），最终以 `ip link show eth0 && cat /sys/class/net/eth0/carrier` 输出复核（D05-new-075 / S2347-2120）。面向以太网 PHY/RJ45 链路与 RMII，PHY 标准寄存器 BMCR 0x00 bit15 软复位（自清除）、bit12 自动协商使能、bit9 重启协商；BMSR 0x01 bit2 链路状态、bit5 协商完成。（D05-new-075）；若偏差超阈值，按 D05-new-075 的步骤回退（S2347-2120）。对 D05-new-075 的预算口径（S2347-2120）：输入 1267 token、输出 547 token、折算 USD 0.001036；伴随 0xA9BB/75 B/-77 dBm/4 s 的复算参数。

复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测（补充：见「假设清单与单变量实验：以太网 PHY/RJ45 链路与 RMII场景的操作与验收」）。（记录 S2347-2120/3） 最终交付包含：证据包、命令记录、种子 2347 示例：帧长 75 B、CRC16=0xA9BB、RSSI -77 dBm、退避 4 s、输入约 1267 token/输出约 547 token（示例单价折算 USD 0.001036） 的预算说明、风险清单与验收签字。（记录 S2347-2120/4）

检查 D05-new-075 时不要漏掉：以太网 FCS 使用 CRC-32 多项式 0x04C11DB7（反射形式 0xEDB88320），初值 0xFFFFFFFF，结果取反并低字节先发送。（D05-new-075）；把它对应到编号 S2347-2120 的命令输出。执行假设清单与单变量实验时注意：实验前先预测结果并记录，避免事后解释；预测错误也是重要证据。（D05-new-075）；最终由 D05-new-075 的清单核验（S2347-2120）。对 D05-new-075 而言，连续两次实验不收敛就回到最小复现或补充观测，而不是继续猜。（D05-new-075），这是后续判定与回归的依据（S2347-2120）。记录 D05-new-075/S2347-2120 的示例参数：75 B 帧、0xA9BB 校验、-77 dBm、4 s 退避、1267/547 token（USD 0.001036）。

「假设清单与单变量实验：以太网 PHY/RJ45 链路与 RMII场景的操作与验收」是 D05-new-075 的核心记录：对象以太网 PHY/RJ45 链路与 RMII，方法假设清单与单变量实验，所有数值均标注来源/测试条件，种子 2347 示例：帧长 75 B、CRC16=0xA9BB、RSSI -77 dBm、退避 4 s、输入约 1267 token/输出约 547 token（示例单价折算 USD 0.001036）。（记录 S2347-2120/5） 本页 S2347-2120 复算样例：0xA9BB（CRC16）、75 B 载荷、-77 dBm、4 s、1267/547 token、USD 0.001036，记录于 D05-new-075。本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期（补充：见「假设清单与单变量实验：以太网 PHY/RJ45 链路与 RMII场景的操作与验收」）。（记录 S2347-2120/6）

围绕 D05-new-075，10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522 B）；该条对应记录编号 S2347-2120。在以太网 PHY/RJ45 链路与 RMII 任务里，RMII REF_CLK 50 MHz±50 ppm；MDC ≤2.5 MHz（IEEE 802.3）；自协商 1–3 s；链路 up 后 1–2 s 稳定；复位保持 ≥10 ms，随后用 D05-new-075/S2347-2120 的记录对照预期。将典型故障现象：link down（carrier=0） 列为 D05-new-075 的必填证据（编号 S2347-2120）。

## 关键结论与口径（8 条）（D05-new-075）

1. **范围与完成定义。** 开始前先确认问题可复现与可验收：记录基线 `ip link show eth0 && cat /sys/class/net/eth0/carrier` 的退出码/摘要，再决定是否修改配置或代码。记录 D05-new-075：对象以太网 PHY/RJ45 链路与 RMII，方法假设清单与单变量实验，验收命令 `ip link show eth0 && cat /sys/class/net/eth0/carrier`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 hypothesis-loop-eth-phy，来源锚点 ESP-IDF Ethernet 文档，算例/预算种子 2347 示例：帧长 75 B、CRC16=0xA9BB、RSSI -77 dBm、退避 4 s、输入约 1267 token/输出约 547 token（示例单价折算 USD 0.001036）。
3. **事实参数与口径。** 引用官方来源 ESP-IDF Ethernet 文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D05-new-075：10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…；寄存器/字段 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `ip link show eth0 && cat /sys/class/net/eth0/carrier` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D05-new-075：先执行 `ip link show eth0 && cat /sys/class/net/eth0/carrier` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D05-new-075）：列出至少 5 个独立假设（无线干扰、路由、认证、内存、时序）。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D05-new-075）：RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大；次级风险 PHY 地址 strap 冲突。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D05-new-075）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D05-new-075）：下次重跑 `ip link show eth0 && cat /sys/class/net/eth0/carrier`，更新来源日期与遗留项清单。

## 取材命令与落地模板（D05-new-075）

以下命令按以太网 PHY/RJ45 链路与 RMII 与假设清单与单变量实验的路径改写后执行，输出与版本需保存到证据目录（记录 D05-new-075）（补充：见「假设清单与单变量实验：以太网 PHY/RJ45 链路与 RMII场景的操作与验收」）。

```bash
ip link show eth0 && cat /sys/class/net/eth0/carrier
ethtool eth0 | grep -E 'Speed|Duplex|Link detected|Auto-negotiation'
ethtool -S eth0 | grep -Ei 'err|drop|crc|collision'
ip -s link show eth0
ping -I eth0 -c 100 -i 0.01 192.168.1.1
# 假设清单与单变量实验 记录：列出至少 5 个独立假设（无线干扰、路由、认证、内存、时序）。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 2347 示例：帧长 75 B、CRC16=0xA9BB、RSSI -77 dBm、退避 4 s、输入约 1267 token/输出约 547 token（示例单价折算 USD 0.001036）
sha256sum evidence_D05-new-075.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-new-075）

```text
# 观测点：STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3
# 假设 1：RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大
# 假设 2：PHY 地址 strap 冲突
# 预期日志样例：I (1200) esp_eth: link up, speed 100 Mbps, duplex full
# 注入/回退：拔网线观察 carrier → 采集证据 → 恢复环境
# 判定：上电 3 s 内 link up 且速率/双工符合预期
# 方法要点：列出至少 5 个独立假设（无线干扰、路由、认证、内存、时序）。；为每个假设设计单变量实验与观测指标（日志/抓包/电流）。
```

## 记录与判定表（D05-new-075）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「假设清单与单变量实验：以太网 PHY/RJ45…」核对：link down | 差分对/变压器/时钟/复位或 PHY 地址错 | 示波器看 50 MHz+MDIO 读 PHYID | PHYID 读回非 0xFFFF 且 BMSR link=1 |
| 检查维度 2 | 「假设清单与单变量实验：以太网 PHY/RJ45…」核对：link up 但不通 | IP/网关/ARP 或 MAC 配置错误 | tcpdump arp + ip addr/route | ARP 请求有应答且路由正确 |
| 检查维度 3 | 「假设清单与单变量实验：以太网 PHY/RJ45…」核对：丢包/CRC 错 | 阻抗不连续、变压器不良或时钟抖动 | ethtool -S crc + 眼图 | crc 错误 0 增长且 1000 包 ping 丢包 0 |
| 检查维度 4 | 「假设清单与单变量实验：以太网 PHY/RJ45…」核对：列出至少 5 个独立假设（无线干扰、路由、认证、内存、时序）。| 是否满足「列出至少 5 个独立假设（无线干扰、路由、认证、内存、时序）。」 | 命令 `ip link show eth0 && cat /sys/class/net/eth0… | 通过 / 需复核（D05-new-075） |
| 检查维度 5 | 「假设清单与单变量实验：以太网 PHY/RJ45…」核对：为每个假设设计单变量实验与观测指标（日志/抓包/电流）。| 是否满足「为每个假设设计单变量实验与观测指标（日志/抓包/电流）。」 | 命令 `ip link show eth0 && cat /sys/class/net/eth0… | 通过 / 需复核（D05-new-075） |

## 资源与成本口径（D05-new-075）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1267 token / 输出约 547 token | 按示例单价折算 USD 0.001036；种子 2347 示例：帧长 75 B、CRC16=0xA9BB、RSSI -77 dBm、退避 4 s、输入约 1267 token/输出约 547 token（示例单价折算 USD 0.001036） |
| 重试/退避 | 指数退避示例 4 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -77 dBm，帧长 75 B，CRC16=0xA9BB | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-new-075 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 常见误区（D05-new-075）

- **误区 1：** 把「RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-new-075）。纠正：PHY 地址 strap 冲突（记录 D05-new-075）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF Ethernet 文档的适用版本/章节需与以太网 PHY/RJ45 链路与 RMII 匹配（D05-new-075）。纠正：网络变压器中心抽头未正确去耦或差分对反接（记录 D05-new-075）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 PHY 地址 strap 冲突，必须保留失败输出与 diff（D05-new-075）。纠正：同时改多个变量导致无法归因；凭直觉直接改代码不记录假设（记录 D05-new-075）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 2347 示例：帧长 75 B、CRC16=0xA9BB、RSSI -77 dBm、退避 4 s、输入约 1267 token/输出约 547 token（示例单价折算 USD 0.001036） 仅作口径说明，上板需仪器与环境记录（D05-new-075）。纠正：RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大（记录 D05-new-075）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-new-075）。纠正：PHY 地址 strap 冲突（记录 D05-new-075）。

## 验收核对表（D05-new-075）

- [ ] 列出至少 5 个独立假设（无线干扰、路由、认证、内存、时序）。（D05-new-075）
- [ ] 为每个假设设计单变量实验与观测指标（日志/抓包/电流）。（D05-new-075）
- [ ] 执行实验并记录预测 vs 实际；淘汰被证伪假设。（D05-new-075）
- [ ] 收敛到根因后补回归用例，并更新排查手册。（D05-new-075）
- [ ] 上电 3 s 内 link up 且速率/双工符合预期（D05-new-075）
- [ ] 1000 包 ping 0 丢包、RTT 稳定（D05-new-075）
- [ ] 已保存 `ip link show eth0 && cat /sys/class/net/eth0/carrier` 的原始输出、退出码与版本/日期（2026-12-16）（D05-new-075）
- [ ] 已核对 ESP-IDF Ethernet 文档的适用版本/章节并标注来源（D05-new-075）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-new-075）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-new-075）

## 延伸阅读（D05-new-075）

- 配套深化页：[r05-deepen-075-hypothesis-loop-eth-phy-team-seat.md](r05-deepen-075-hypothesis-loop-eth-phy-team-seat.md)
- 同模块关联：[r05-077-instrument-capture-eth-phy.md](r05-077-instrument-capture-eth-phy.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 来源与口径核对（D05-new-075）

以下来源用于「假设清单与单变量实验：以太网 PHY/RJ45 链路与…」 口径核对（记录 D05-new-075），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF Ethernet 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-075）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-075）
- RFC 894 IP over Ethernet：[https://www.rfc-editor.org/rfc/rfc894.html](https://www.rfc-editor.org/rfc/rfc894.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-075）
- RFC 1071 Internet 校验和：[https://www.rfc-editor.org/rfc/rfc1071.html](https://www.rfc-editor.org/rfc/rfc1071.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-075）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-075）

---

**上一篇**：[以太网 PHY/RJ45 链路与 RMII：Git Bisect 二分定位排错手册](./r05-074-git-bisect-eth-phy.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[AI 辅助调试——以太网 PHY/RJ45 链路与 RMII×调试上下文打包与脱敏](./r05-076-context-pack-eth-phy.md)
