---
title: "深化：以太网 PHY/RJ45 链路与 RMII的寄存器/配置差异对比：AI 辅助调试实战——失败案例复盘"
description: "失败案例复盘：围绕「以太网 PHY/RJ45 链路与 RMII的寄存器/配置差异对比：AI 辅助调试实战」补充以太网 PHY/RJ45 链路与 RMII 的失败假设复盘、跨工具对照、弱网/并发注入与回归证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "AI辅助调试", "eth-phy", "topic/ethernet"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d05-ai-debugging/r05-079-register-diff-eth-phy.md"
sources:
  - "ESP-IDF Ethernet 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 894 IP over Ethernet · https://www.rfc-editor.org/rfc/rfc894.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 1071 Internet 校验和 · https://www.rfc-editor.org/rfc/rfc1071.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux 内核网络文档 · https://docs.kernel.org/networking/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 以太网 PHY/RJ45 链路与 RMII的寄存器/配置差异对比：AI 辅助调试实战——失败案例复盘

「深化：以太网 PHY/RJ45 链路与 RMII的寄存器/配置差异对比：AI 辅助调试实战——失败案例复盘」不假设读者已记住手册细节，因此把对象「以太网 PHY/RJ45 链路与 RMII」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-deepen-079）。本页按寄存器/配置差异对比组织：验收命令为 `ip link show eth0 && cat /sys/class/net/eth0/carrier`，通过标准为「保存正常与异常场景下的完整寄存器/配置 dump 及时间点（补充：见「深化：以太网 PHY/RJ45 链路与 RMII的寄存器/配置差异对比：AI 辅助调试实战——失败案例复盘」）。」，核验日期 2026-12-16；算例口径种子 2748 示例：帧长 116 B、CRC16=0x47FC、RSSI -93 dBm、退避 8 s、输入约 1668 token/输出约 468 token（示例单价折算 USD 0.001062）。

## 工程锚点表：深化：以太网 PHY/RJ45 链路与…（D05-deepen-079）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 以太网 PHY/RJ45 链路与 RMII · 记录 D05-deepen-079 |
| 主题焦点 | 失败案例复盘：围绕「以太网 PHY/RJ45 链路与 RMII的寄存器/配置差异对比：AI 辅助调试实战」补充以太网 PHY/RJ45 链路与 RMII 的失败假设复盘、跨工具对照、弱网/并发注入与回归证据 · 记录 D05-deepen-079 |
| 关键参数/锚点 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN… · 记录 D05-deepen-079 |
| 寄存器/环境/约束 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… · 记录 D05-deepen-079 |
| 主验证命令 | `ip link show eth0 && cat /sys/class/net/eth0/carrier` · 记录 D05-deepen-079 |
| 验收指标 | 保存正常与异常场景下的完整寄存器/配置 dump 及时间点。· 记录 D05-deepen-079 |
| 适用版本/核验日期 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) /…；核验日期：2026-12-16 · 记录 D05-deepen-079 |

## 协议参数与错误码速查：深化：以太网 PHY/RJ45 链路与…（D05-deepen-079）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) / RTL8211F (RGMII 千兆) | 页面对象以太网 PHY（D05-deepen-079） |
| 关键参数与范围 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522 B） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | RMII REF_CLK 50 MHz±50 ppm；MDC ≤2.5 MHz（IEEE 802.3）；自协商 1–3 s；链路 up 后 1–2 s 稳定；复位保持 ≥10 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | RMII：TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK + MDIO/MDC；RJ45 引脚 1(TX+)/2(TX−)/3(RX+)/6(RX−)；变压器中心抽头 3.3 V 100 nF+10 µF；屏蔽壳 1 nF/2 kV+1 MΩ… | 按板级设计与数据手册检查 |
| 常用命令 | ip link show eth0 && cat /sys/class/net/eth0/carrier ; ethtool eth0 \| grep -E 'Speed\|Duplex\|Link detected\|Auto-negotiation' ; ethtool -S eth0 \| grep… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) esp_eth: link up, speed 100 Mbps, duplex full ; E (3400) eth: phy read timeout addr=0 ; W (5200) lan8720: BMCR=0x3100 BMSR=0x782d | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 2748 示例：帧长 116 B、CRC16=0x47FC、RSSI -93 dBm、退避 8 s、输入约 1668 token/输出约 468 token（示例单价折算 USD 0.001062） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-eth；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-deepen-079 的版本、链接与复查周期 |

## 可核验事实（10 条）（D05-deepen-079）

- **事实 1：** RMII 接口使用 50 MHz 参考时钟，信号包括 TX_EN、TXD0、TXD1、RXD0、RXD1、CRS_DV 以及 MDIO/MDC 管理接口。（D05-deepen-079）
- **事实 2：** 100BASE-TX 使用两对双绞线：RJ45 引脚 1(TX+)、2(TX−)、3(RX+)、6(RX−)；1000BASE-T 使用全部 4 对 8 芯。（D05-deepen-079）
- **事实 3：** PHY 标准寄存器 BMCR 0x00 bit15 软复位（自清除）、bit12 自动协商使能、bit9 重启协商；BMSR 0x01 bit2 链路状态、bit5 协商完成。（D05-deepen-079）
- **事实 4：** 以太网帧最小 64 字节（含 4 字节 FCS），最大 1518 字节（不含 802.1Q 标签），带 VLAN 标签为 1522 字节。（D05-deepen-079）
- **事实 5：** 以太网 FCS 使用 CRC-32 多项式 0x04C11DB7（反射形式 0xEDB88320），初值 0xFFFFFFFF，结果取反并低字节先发送。（D05-deepen-079）
- **事实 6：** 寄存器检查需记录芯片型号、SDK 版本、地址、复位值、当前值与读写属性。（D05-deepen-079）
- **事实 7：** 只读/写 1 清除（W1C）/自清除位不能按普通读写理解，写回读值可能误清中断。（D05-deepen-079）
- **事实 8：** 对比两份配置（正常 vs 异常）时按功能块分组：射频、时钟、GPIO、DMA、协议栈选项。（D05-deepen-079）
- **事实 9：** 读回寄存器后要回读确认，特别是间接寻址/页切换寄存器（如 SPI 屏、射频芯片 bank）。（D05-deepen-079）
- **事实 10：** 种子 2748 示例：帧长 116 B、CRC16=0x47FC、RSSI -93 dBm、退避 8 s、输入约 1668 token/输出约 468 token（示例单价折算 USD 0.001062）（D05-deepen-079）

## 工程场景与边界条件：深化：以太网 PHY/RJ45 链路与…（D05-deepen-079）

本页 D05-deepen-079 处理「深化：以太网 PHY/RJ45 链路与 RMII的寄存器/配置差异对比：AI…」，对象锁定为以太网 PHY/RJ45 链路与 RMII，方法以寄存器/配置差异对比为主线，先固定种子 2748 示例：帧长 116 B、CRC16=0x47FC、RSSI -93 dBm、退避 8 s、输入约 1668 token/输出约 468 token（示例单价折算 USD 0.001062）。（记录 S2748-6300/1） 执行顺序采用单变量：先记录基线 `ip link show eth0 && cat /sys/class/net/eth0/carrier`，再改一个配置/字段，再复跑并对比差异；失败假设逐条记录。（记录 S2748-6300/2）

围绕 D05-deepen-079，以太网 FCS 使用 CRC-32 多项式 0x04C11DB7（反射形式 0xEDB88320），初值 0xFFFFFFFF，结果取反并低字节先发送。（D05-deepen-079）；该条对应记录编号 S2748-6300。本页证据要求写明：只读/写 1 清除（W1C）/自清除位不能按普通读写理解，写回读值可能误清中断。（D05-deepen-079），并据此记录 S2748-6300。检查 D05-deepen-079 时不要漏掉：读回寄存器后要回读确认，特别是间接寻址/页切换寄存器（如 SPI 屏、射频芯片 bank）。（D05-deepen-079）；把它对应到编号 S2748-6300 的命令输出。

在执行记录中补充：种子 2748 示例：帧长 116 B、CRC16=0x47FC、RSSI -93 dBm、退避 8 s、输入约 1668 token/输出约 468 token（示例单价折算 USD 0.001062）（D05-deepen-079），并由 D05-deepen-079 的验收清单核对（S2748-6300）。面向以太网 PHY/RJ45 链路与 RMII，BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03、ANAR 0x04、ANLPAR 0x05；若偏差超阈值，按 D05-deepen-079 的步骤回退（S2748-6300）。本页 D05-deepen-079 的种子算例（S2748-6300）：帧长 116 B、CRC16=0x47FC、RSSI -93 dBm、退避 8 s、输入约 1668 token/输出约 468 token（USD 0.001062）。

验收证据应覆盖正常流、边界值与异常路径：日志关键字、抓包字段、计数与耗时都必须可复查（补充：见「深化：以太网 PHY/RJ45 链路与 RMII的寄存器/配置差异对比：AI 辅助调试实战——失败案例复盘」）。（记录 S2748-6300/3） 记录 D05-deepen-079 的下一步：按 `ip link show eth0 && cat /sys/class/net/eth0/carrier` 复跑并保存输出；若仍失败，把 RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大写成最小反例。（记录 S2748-6300/4）

对 D05-deepen-079 而言，STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3，这是后续判定与回归的依据（S2748-6300）。面向以太网 PHY/RJ45 链路与 RMII，典型故障现象：link up 但 ping 不通；若偏差超阈值，按 D05-deepen-079 的步骤回退（S2748-6300）。把以下内容写入 D05-deepen-079 的复现记录：日志样例：I (1200) esp_eth: link up, speed 100 Mbps, duplex full（S2748-6300）。记录 D05-deepen-079/S2748-6300 的示例参数：116 B 帧、0x47FC 校验、-93 dBm、8 s 退避、1668/468 token（USD 0.001062）。

D05-deepen-079 记录的对象为以太网 PHY/RJ45 链路与 RMII，主验证命令 `ip link show eth0 && cat /sys/class/net/eth0/carrier`；本文用寄存器/配置差异对比组织事实、操作与反例，种子 2748 示例：帧长 116 B、CRC16=0x47FC、RSSI -93 dBm、退避 8 s、输入约 1668 token/输出约 468 token（示例单价折算 USD 0.001062）。（记录 S2748-6300/5） 记录 D05-deepen-079/S2748-6300 的示例参数：116 B 帧、0x47FC 校验、-93 dBm、8 s 退避、1668/468 token（USD 0.001062）。本页算例/预算口径：种子 2748 示例：帧长 116 B、CRC16=0x47FC、RSSI -93 dBm、退避 8 s、输入约 1668 token/输出约 468 token（示例单价折算 USD 0.001062）；这些数字仅用于说明计算与预算方式，实测需附仪器与条件。（记录 S2748-6300/6）

现场核对项（D05-deepen-079）：日志样例：W (5200) lan8720: BMCR=0x3100 BMSR=0x782d，同时保留 S2748-6300 的原始输出。把上述事实落到以太网 PHY/RJ45 链路与 RMII 场景：PHY 地址 strap 冲突，最终以 `ip link show eth0 && cat /sys/class/net/eth0/carrier` 输出复核（D05-deepen-079 / S2748-6300）。复核清单第 D05-deepen-079 项：页切换寄存器未切页读错地址；未区分复位值与运行值；写 1 清除位误操作（编号 S2748-6300）。

## 关键要点（8 条）（D05-deepen-079）

1. **范围与完成定义。** 「深化：以太网 PHY/RJ45 链路与 RMII的寄存器/配置差异对比：AI…」的第一约束是边界：对象以太网 PHY/RJ45 链路与 RMII，方法寄存器/配置差异对比，禁止把示例值当实测，任何范围外优化另立任务。记录 D05-deepen-079：对象以太网 PHY/RJ45 链路与 RMII，方法寄存器/配置差异对比，验收命令 `ip link show eth0 && cat /sys/class/net/eth0/carrier`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 register-diff-eth-phy-failure-postmortem，来源锚点 ESP-IDF Ethernet 文档，算例/预算种子 2748 示例：帧长 116 B、CRC16=0x47FC、RSSI -93 dBm、退避 8 s、输入约 1668 token/输出约 468 token（示例单价折算 USD 0.001062）。
3. **事实参数与口径。** 引用官方来源 ESP-IDF Ethernet 文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D05-deepen-079：10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…；寄存器/字段 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `ip link show eth0 && cat /sys/class/net/eth0/carrier` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D05-deepen-079：先执行 `ip link show eth0 && cat /sys/class/net/eth0/carrier` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖保存正常与异常场景下的完整寄存器/配置 dump 及时间点。与异常路径；保留 `ip link show eth0 && cat /sys/class/net/eth0/carrier` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D05-deepen-079）：保存正常与异常场景下的完整寄存器/配置 dump 及时间点。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 高频失败模式：RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大；次级风险：PHY 地址 strap 冲突。两者都应写成反例/失败注入并加入回归集。反例记录（D05-deepen-079）：RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大；次级风险 PHY 地址 strap 冲突。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 2748 示例：帧长 116 B、CRC16=0x47FC、RSSI -93 dBm、退避 8 s、输入约 1668 token/输出约 468 token（示例单价折算 USD 0.001062） 记录。边界记录（D05-deepen-079）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `ip link show eth0 && cat /sys/class/net/eth0/carrier` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D05-deepen-079）：下次重跑 `ip link show eth0 && cat /sys/class/net/eth0/carrier`，更新来源日期与遗留项清单。

## 命令片段与模板实操（D05-deepen-079）

以下命令按以太网 PHY/RJ45 链路与 RMII 与寄存器/配置差异对比的路径改写后执行，输出与版本需保存到证据目录（记录 D05-deepen-079）（补充：见「深化：以太网 PHY/RJ45 链路与 RMII的寄存器/配置差异对比：AI 辅助调试实战——失败案例复盘」）。

```bash
ip link show eth0 && cat /sys/class/net/eth0/carrier
ethtool eth0 | grep -E 'Speed|Duplex|Link detected|Auto-negotiation'
ethtool -S eth0 | grep -Ei 'err|drop|crc|collision'
ip -s link show eth0
ping -I eth0 -c 100 -i 0.01 192.168.1.1
# 寄存器/配置差异对比 记录：保存正常与异常场景下的完整寄存器/配置 dump 及时间点。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 2748 示例：帧长 116 B、CRC16=0x47FC、RSSI -93 dBm、退避 8 s、输入约 1668 token/输出约 468 token（示例单价折算 USD 0.001062）
sha256sum evidence_D05-deepen-079.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-deepen-079）

```text
# 观测点：STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3
# 假设 1：RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大
# 假设 2：PHY 地址 strap 冲突
# 预期日志样例：I (1200) esp_eth: link up, speed 100 Mbps, duplex full
# 注入/回退：拔网线观察 carrier → 采集证据 → 恢复环境
# 判定：上电 3 s 内 link up 且速率/双工符合预期
# 方法要点：保存正常与异常场景下的完整寄存器/配置 dump 及时间点。；按模块分组 diff，标注地址、字段、期望值与实际值。
```

## 检查维度对照（D05-deepen-079）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：以太网 PHY/RJ45 链路与…」核对：link down | 差分对/变压器/时钟/复位或 PHY 地址错 | 示波器看 50 MHz+MDIO 读 PHYID | PHYID 读回非 0xFFFF 且 BMSR link=1 |
| 检查维度 2 | 「深化：以太网 PHY/RJ45 链路与…」核对：link up 但不通 | IP/网关/ARP 或 MAC 配置错误 | tcpdump arp + ip addr/route | ARP 请求有应答且路由正确 |
| 检查维度 3 | 「深化：以太网 PHY/RJ45 链路与…」核对：丢包/CRC 错 | 阻抗不连续、变压器不良或时钟抖动 | ethtool -S crc + 眼图 | crc 错误 0 增长且 1000 包 ping 丢包 0 |
| 检查维度 4 | 「深化：以太网 PHY/RJ45 链路与…」核对：保存正常与异常场景下的完整寄存器/配置 dump 及时间点。| 是否满足「保存正常与异常场景下的完整寄存器/配置 dump 及时间点。」 | 命令 `ip link show eth0 && cat /sys/class/net/eth0… | 通过 / 需复核（D05-deepen-079） |
| 检查维度 5 | 「深化：以太网 PHY/RJ45 链路与…」核对：按模块分组 diff，标注地址、字段、期望值与实际值。| 是否满足「按模块分组 diff，标注地址、字段、期望值与实际值。」 | 命令 `ip link show eth0 && cat /sys/class/net/eth0… | 通过 / 需复核（D05-deepen-079） |

## 预算、重试与时间口径（D05-deepen-079）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1668 token / 输出约 468 token | 按示例单价折算 USD 0.001062；种子 2748 示例：帧长 116 B、CRC16=0x47FC、RSSI -93 dBm、退避 8 s、输入约 1668 token/输出约 468 token（示例单价折算 USD 0.001062） |
| 重试/退避 | 指数退避示例 8 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -93 dBm，帧长 116 B，CRC16=0x47FC | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-deepen-079 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 常见误区（D05-deepen-079）

- **误区 1：** 把「RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-deepen-079）。纠正：PHY 地址 strap 冲突（记录 D05-deepen-079）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF Ethernet 文档的适用版本/章节需与以太网 PHY/RJ45 链路与 RMII 匹配（D05-deepen-079）。纠正：网络变压器中心抽头未正确去耦或差分对反接（记录 D05-deepen-079）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 PHY 地址 strap 冲突，必须保留失败输出与 diff（D05-deepen-079）。纠正：页切换寄存器未切页读错地址；未区分复位值与运行值；写 1 清除位误操作（记录 D05-deepen-079）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 2748 示例：帧长 116 B、CRC16=0x47FC、RSSI -93 dBm、退避 8 s、输入约 1668 token/输出约 468 token（示例单价折算 USD 0.001062） 仅作口径说明，上板需仪器与环境记录（D05-deepen-079）。纠正：RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大（记录 D05-deepen-079）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-deepen-079）。纠正：PHY 地址 strap 冲突（记录 D05-deepen-079）。

## 核对清单（D05-deepen-079）

- [ ] 保存正常与异常场景下的完整寄存器/配置 dump 及时间点。（D05-deepen-079）
- [ ] 按模块分组 diff，标注地址、字段、期望值与实际值。（D05-deepen-079）
- [ ] 对照数据手册/参考手册确认复位值、位域与副作用。（D05-deepen-079）
- [ ] 修改单个字段验证因果关系并回读确认。（D05-deepen-079）
- [ ] 上电 3 s 内 link up 且速率/双工符合预期（D05-deepen-079）
- [ ] 1000 包 ping 0 丢包、RTT 稳定（D05-deepen-079）
- [ ] 已保存 `ip link show eth0 && cat /sys/class/net/eth0/carrier` 的原始输出、退出码与版本/日期（2026-12-16）（D05-deepen-079）
- [ ] 已核对 ESP-IDF Ethernet 文档的适用版本/章节并标注来源（D05-deepen-079）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-deepen-079）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-deepen-079）

## 延伸阅读（D05-deepen-079）

- 基础页：[r05-079-register-diff-eth-phy.md](r05-079-register-diff-eth-phy.md)
- 同模块关联：[r05-deepen-093-core-dump-at-uart-automation.md](r05-deepen-093-core-dump-at-uart-automation.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 来源与口径核对（D05-deepen-079）

以下来源用于「深化：以太网 PHY/RJ45 链路与 RMII的寄存器…」 口径核对（记录 D05-deepen-079），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF Ethernet 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-079）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-079）
- RFC 894 IP over Ethernet：[https://www.rfc-editor.org/rfc/rfc894.html](https://www.rfc-editor.org/rfc/rfc894.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-079）
- RFC 1071 Internet 校验和：[https://www.rfc-editor.org/rfc/rfc1071.html](https://www.rfc-editor.org/rfc/rfc1071.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-079）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-079）

---

**上一篇**：[面向以太网 PHY的故障注入与边界复现全流程——跨工具同任务对照](./r05-deepen-078-fault-inject-eth-phy-cross-tool.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[以太网 PHY/RJ45 链路与 RMII：修复验证与回归防复发排错手册——弱网与并发压测](./r05-deepen-080-fix-regression-eth-phy-weaknet-stress.md)
