---
title: "深化：以太网 PHY/RJ45 链路与 RMII 抓包与仪器协作取证：证据、命令与回归——版本升级回归"
description: "版本升级回归：围绕「以太网 PHY/RJ45 链路与 RMII 抓包与仪器协作取证：证据、命令与回归」补充以太网 PHY/RJ45 链路与 RMII 的失败假设复盘、跨工具对照、弱网/并发注入与回归证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "AI辅助调试", "eth-phy", "topic/ethernet"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d05-ai-debugging/r05-077-instrument-capture-eth-phy.md"
sources:
  - "ESP-IDF Ethernet 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 894 IP over Ethernet · https://www.rfc-editor.org/rfc/rfc894.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 1071 Internet 校验和 · https://www.rfc-editor.org/rfc/rfc1071.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux 内核网络文档 · https://docs.kernel.org/networking/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 以太网 PHY/RJ45 链路与 RMII 抓包与仪器协作取证：证据、命令与回归——版本升级回归

「深化：以太网 PHY/RJ45 链路与 RMII 抓包与仪器协作取证：证据、命令与回归——版本升级回归」不假设读者已记住手册细节，因此把对象「以太网 PHY/RJ45 链路与 RMII」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-deepen-077）。本页按抓包与仪器协作取证组织：验收命令为 `ip link show eth0 && cat /sys/class/net/eth0/carrier`，通过标准为「确定观测点与触发条件，固定信道/波特率/采样率（补充：见「深化：以太网 PHY/RJ45 链路与 RMII 抓包与仪器协作取证：证据、命令与回归——版本升级回归」）。」，核验日期 2026-12-16；算例口径种子 2554 示例：帧长 42 B、CRC16=0x0FDA、RSSI -64 dBm、退避 16 s、输入约 1474 token/输出约 274 token（示例单价折算 USD 0.000771）。

## 输入与约束锚点：深化：以太网 PHY/RJ45 链路与…（D05-deepen-077）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 以太网 PHY/RJ45 链路与 RMII · 记录 D05-deepen-077 |
| 主题焦点 | 版本升级回归：围绕「以太网 PHY/RJ45 链路与 RMII 抓包与仪器协作取证：证据、命令与回归」补充以太网 PHY/RJ45 链路与 RMII 的失败假设复盘、跨工具对照、弱网/并发注入与回归证据 · 记录 D05-deepen-077 |
| 关键参数/锚点 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN… · 记录 D05-deepen-077 |
| 寄存器/环境/约束 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… · 记录 D05-deepen-077 |
| 主验证命令 | `ip link show eth0 && cat /sys/class/net/eth0/carrier` · 记录 D05-deepen-077 |
| 验收指标 | 确定观测点与触发条件，固定信道/波特率/采样率。· 记录 D05-deepen-077 |
| 适用版本/核验日期 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) /…；核验日期：2026-12-16 · 记录 D05-deepen-077 |

## 故障现象与参数对照：深化：以太网 PHY/RJ45 链路与…（D05-deepen-077）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) / RTL8211F (RGMII 千兆) | 页面对象以太网 PHY（D05-deepen-077） |
| 关键参数与范围 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522 B） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | RMII REF_CLK 50 MHz±50 ppm；MDC ≤2.5 MHz（IEEE 802.3）；自协商 1–3 s；链路 up 后 1–2 s 稳定；复位保持 ≥10 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | RMII：TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK + MDIO/MDC；RJ45 引脚 1(TX+)/2(TX−)/3(RX+)/6(RX−)；变压器中心抽头 3.3 V 100 nF+10 µF；屏蔽壳 1 nF/2 kV+1 MΩ… | 按板级设计与数据手册检查 |
| 常用命令 | ip link show eth0 && cat /sys/class/net/eth0/carrier ; ethtool eth0 \| grep -E 'Speed\|Duplex\|Link detected\|Auto-negotiation' ; ethtool -S eth0 \| grep… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) esp_eth: link up, speed 100 Mbps, duplex full ; E (3400) eth: phy read timeout addr=0 ; W (5200) lan8720: BMCR=0x3100 BMSR=0x782d | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 2554 示例：帧长 42 B、CRC16=0x0FDA、RSSI -64 dBm、退避 16 s、输入约 1474 token/输出约 274 token（示例单价折算 USD 0.000771） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-eth；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-deepen-077 的版本、链接与复查周期 |

## 本页事实清单（D05-deepen-077）

- **事实 1：** RMII 接口使用 50 MHz 参考时钟，信号包括 TX_EN、TXD0、TXD1、RXD0、RXD1、CRS_DV 以及 MDIO/MDC 管理接口。（D05-deepen-077）
- **事实 2：** 100BASE-TX 使用两对双绞线：RJ45 引脚 1(TX+)、2(TX−)、3(RX+)、6(RX−)；1000BASE-T 使用全部 4 对 8 芯。（D05-deepen-077）
- **事实 3：** PHY 标准寄存器 BMCR 0x00 bit15 软复位（自清除）、bit12 自动协商使能、bit9 重启协商；BMSR 0x01 bit2 链路状态、bit5 协商完成。（D05-deepen-077）
- **事实 4：** 以太网帧最小 64 字节（含 4 字节 FCS），最大 1518 字节（不含 802.1Q 标签），带 VLAN 标签为 1522 字节。（D05-deepen-077）
- **事实 5：** 以太网 FCS 使用 CRC-32 多项式 0x04C11DB7（反射形式 0xEDB88320），初值 0xFFFFFFFF，结果取反并低字节先发送。（D05-deepen-077）
- **事实 6：** 抓包点覆盖空口、以太网/回环与串口三处，时间基准统一到同一主机或 NTP。（D05-deepen-077）
- **事实 7：** Wi-Fi 空口需 monitor mode 固定信道；BLE 用 sniffer 跟随连接；以太网用镜像口或 tcpdump -i any。（D05-deepen-077）
- **事实 8：** 逻辑分析仪用于 SPI/UART/I2C 时序与片选帧边界，示波器用于电源纹波与射频使能时序。（D05-deepen-077）
- **事实 9：** 抓包过滤器先宽后窄：先不过滤抓 100 包确认流量存在，再加 host/port/display filter。（D05-deepen-077）
- **事实 10：** 种子 2554 示例：帧长 42 B、CRC16=0x0FDA、RSSI -64 dBm、退避 16 s、输入约 1474 token/输出约 274 token（示例单价折算 USD 0.000771）（D05-deepen-077）

## 工程场景与边界条件：深化：以太网 PHY/RJ45 链路与…（D05-deepen-077）

对「深化：以太网 PHY/RJ45 链路与 RMII 抓包与仪器协作取证：证据、命令与回归——版本升级回归」而言（D05-deepen-077），最省时间的顺序是先核对 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…，再按抓包与仪器协作取证执行并保留 `ip link show eth0 && cat /sys/class/net/eth0/carrier` 的原始输出。（记录 S2554-8569/1） 执行顺序采用单变量：先记录基线 `ip link show eth0 && cat /sys/class/net/eth0/carrier`，再改一个配置/字段，再复跑并对比差异；失败假设逐条记录。（记录 S2554-8569/2）

在 D05-deepen-077 的核查（编号 S2554-8569）中，Wi-Fi 空口需 monitor mode 固定信道；BLE 用 sniffer 跟随连接；以太网用镜像口或 tcpdump -i any。（D05-deepen-077）。将抓包过滤器先宽后窄：先不过滤抓 100 包确认流量存在，再加 host/port/display filter。（D05-deepen-077） 列为 D05-deepen-077 的必填证据（编号 S2554-8569）。现场记录要点：10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522 B）；填写时附上 D05-deepen-077 与编号 S2554-8569。

从以太网 PHY/RJ45 链路与 RMII 的观测点出发，BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03、ANAR 0x04、ANLPAR 0x05；D05-deepen-077 的复跑结果记入 S2554-8569。从以太网 PHY/RJ45 链路与 RMII 的观测点出发，STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3；D05-deepen-077 的复跑结果记入 S2554-8569。本页 D05-deepen-077 的种子算例（S2554-8569）：帧长 42 B、CRC16=0x0FDA、RSSI -64 dBm、退避 16 s、输入约 1474 token/输出约 274 token（USD 0.000771）。

执行顺序采用单变量：先记录基线 `ip link show eth0 && cat /sys/class/net/eth0/carrier`，再改一个配置/字段，再复跑并对比差异；失败假设逐条记录（补充：见「深化：以太网 PHY/RJ45 链路与 RMII 抓包与仪器协作取证：证据、命令与回归——版本升级回归」）。（记录 S2554-8569/3） 本页 D05-deepen-077 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S2554-8569/4）

围绕 D05-deepen-077，典型故障现象：link up 但 ping 不通；该条对应记录编号 S2554-8569。执行抓包与仪器协作取证时注意：日志样例：I (1200) esp_eth: link up, speed 100 Mbps, duplex full；最终由 D05-deepen-077 的清单核验（S2554-8569）。检查 D05-deepen-077 时不要漏掉：日志样例：W (5200) lan8720: BMCR=0x3100 BMSR=0x782d；把它对应到编号 S2554-8569 的命令输出。本页 S2554-8569 复算样例：0x0FDA（CRC16）、42 B 载荷、-64 dBm、16 s、1474/274 token、USD 0.000771，记录于 D05-deepen-077。

「深化：以太网 PHY/RJ45 链路与 RMII 抓包与仪器协作取证：证据、命令与回归——版本升级回归」（D05-deepen-077）不假设读者记住手册细节，先把以太网 PHY/RJ45 链路与 RMII 的寄存器/协议字段与抓包与仪器协作取证的观测点放到同一证据目录。（记录 S2554-8569/5） 记录 D05-deepen-077/S2554-8569 的示例参数：42 B 帧、0x0FDA 校验、-64 dBm、16 s 退避、1474/274 token（USD 0.000771）。本页 D05-deepen-077 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S2554-8569/6）

本页证据要求写明：PHY 地址 strap 冲突，并据此记录 S2554-8569。另一条可核验信息：抓包未开 monitor/选错接口；示波器地线过长引入噪声；大文件未裁剪导致无法复查；它决定以太网 PHY/RJ45 链路与 RMII 的排错顺序与回退点（D05-deepen-077 / S2554-8569）。把以下内容写入 D05-deepen-077 的复现记录：先验证抓包可见性，再执行故障激励并保存原始文件（S2554-8569）。

## 落地步骤要点（8 条）（D05-deepen-077）

1. **范围与完成定义。** 「深化：以太网 PHY/RJ45 链路与 RMII 抓包与仪器协作取证：证据、命令与回归——版本升级回归」的第一约束是边界：对象以太网 PHY/RJ45 链路与 RMII，方法抓包与仪器协作取证，禁止把示例值当实测，任何范围外优化另立任务。记录 D05-deepen-077：对象以太网 PHY/RJ45 链路与 RMII，方法抓包与仪器协作取证，验收命令 `ip link show eth0 && cat /sys/class/net/eth0/carrier`。
2. **输入证据与上下文。** 把 ESP-IDF Ethernet 文档的适用版本、章节与本地 `ip link show eth0 && cat /sys/class/net/eth0/carrier` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 instrument-capture-eth-phy-upgrade-regression，来源锚点 ESP-IDF Ethernet 文档，算例/预算种子 2554 示例：帧长 42 B、CRC16=0x0FDA、RSSI -64 dBm、退避 16 s、输入约 1474 token/输出约 274 token（示例单价折算 USD 0.000771）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 2554 示例：帧长 42 B、CRC16=0x0FDA、RSSI -64 dBm、退避 16 s、输入约 1474 token/输出约 274 token（示例单价折算 USD 0.000771） 仅用于说明计算口径。核验口径 D05-deepen-077：10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…；寄存器/字段 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN…。
4. **执行步骤与复现。** 复现命令写入脚本，固定版本/配置/网络条件；每步保留退出码与原始输出，失败先回退到上一可复现点。步骤记录 D05-deepen-077：先执行 `ip link show eth0 && cat /sys/class/net/eth0/carrier` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D05-deepen-077）：确定观测点与触发条件，固定信道/波特率/采样率。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D05-deepen-077）：RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大；次级风险 PHY 地址 strap 冲突。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 2554 示例：帧长 42 B、CRC16=0x0FDA、RSSI -64 dBm、退避 16 s、输入约 1474 token/输出约 274 token（示例单价折算 USD 0.000771） 记录。边界记录（D05-deepen-077）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `ip link show eth0 && cat /sys/class/net/eth0/carrier` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D05-deepen-077）：下次重跑 `ip link show eth0 && cat /sys/class/net/eth0/carrier`，更新来源日期与遗留项清单。

## 取材命令与落地模板（D05-deepen-077）

以下命令按以太网 PHY/RJ45 链路与 RMII 与抓包与仪器协作取证的路径改写后执行，输出与版本需保存到证据目录（记录 D05-deepen-077）（补充：见「深化：以太网 PHY/RJ45 链路与 RMII 抓包与仪器协作取证：证据、命令与回归——版本升级回归」）。

```bash
ip link show eth0 && cat /sys/class/net/eth0/carrier
ethtool eth0 | grep -E 'Speed|Duplex|Link detected|Auto-negotiation'
ethtool -S eth0 | grep -Ei 'err|drop|crc|collision'
ip -s link show eth0
ping -I eth0 -c 100 -i 0.01 192.168.1.1
# 抓包与仪器协作取证 记录：确定观测点与触发条件，固定信道/波特率/采样率。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 2554 示例：帧长 42 B、CRC16=0x0FDA、RSSI -64 dBm、退避 16 s、输入约 1474 token/输出约 274 token（示例单价折算 USD 0.000771）
sha256sum evidence_D05-deepen-077.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-deepen-077）

```text
# 观测点：STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3
# 假设 1：RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大
# 假设 2：PHY 地址 strap 冲突
# 预期日志样例：I (1200) esp_eth: link up, speed 100 Mbps, duplex full
# 注入/回退：拔网线观察 carrier → 采集证据 → 恢复环境
# 判定：上电 3 s 内 link up 且速率/双工符合预期
# 方法要点：确定观测点与触发条件，固定信道/波特率/采样率。；先验证抓包可见性，再执行故障激励并保存原始文件。
```

## 记录与判定表（D05-deepen-077）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：以太网 PHY/RJ45 链路与 RMII…」核对：link down | 差分对/变压器/时钟/复位或 PHY 地址错 | 示波器看 50 MHz+MDIO 读 PHYID | PHYID 读回非 0xFFFF 且 BMSR link=1 |
| 检查维度 2 | 「深化：以太网 PHY/RJ45 链路与 RMII…」核对：link up 但不通 | IP/网关/ARP 或 MAC 配置错误 | tcpdump arp + ip addr/route | ARP 请求有应答且路由正确 |
| 检查维度 3 | 「深化：以太网 PHY/RJ45 链路与 RMII…」核对：丢包/CRC 错 | 阻抗不连续、变压器不良或时钟抖动 | ethtool -S crc + 眼图 | crc 错误 0 增长且 1000 包 ping 丢包 0 |
| 检查维度 4 | 「深化：以太网 PHY/RJ45 链路与 RMII…」核对：确定观测点与触发条件，固定信道/波特率/采样率。| 是否满足「确定观测点与触发条件，固定信道/波特率/采样率。」 | 命令 `ip link show eth0 && cat /sys/class/net/eth0… | 通过 / 需复核（D05-deepen-077） |
| 检查维度 5 | 「深化：以太网 PHY/RJ45 链路与 RMII…」核对：先验证抓包可见性，再执行故障激励并保存原始文件。| 是否满足「先验证抓包可见性，再执行故障激励并保存原始文件。」 | 命令 `ip link show eth0 && cat /sys/class/net/eth0… | 通过 / 需复核（D05-deepen-077） |

## 预算、重试与时间口径（D05-deepen-077）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 1474 token / 输出约 274 token | 按示例单价折算 USD 0.000771；种子 2554 示例：帧长 42 B、CRC16=0x0FDA、RSSI -64 dBm、退避 16 s、输入约 1474 token/输出约 274 token（示例单价折算 USD 0.000771） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -64 dBm，帧长 42 B，CRC16=0x0FDA | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-deepen-077 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D05-deepen-077）

- **误区 1：** 把「RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-deepen-077）。纠正：PHY 地址 strap 冲突（记录 D05-deepen-077）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF Ethernet 文档的适用版本/章节需与以太网 PHY/RJ45 链路与 RMII 匹配（D05-deepen-077）。纠正：网络变压器中心抽头未正确去耦或差分对反接（记录 D05-deepen-077）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 PHY 地址 strap 冲突，必须保留失败输出与 diff（D05-deepen-077）。纠正：抓包未开 monitor/选错接口；示波器地线过长引入噪声；大文件未裁剪导致无法复查（记录 D05-deepen-077）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 2554 示例：帧长 42 B、CRC16=0x0FDA、RSSI -64 dBm、退避 16 s、输入约 1474 token/输出约 274 token（示例单价折算 USD 0.000771） 仅作口径说明，上板需仪器与环境记录（D05-deepen-077）。纠正：RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大（记录 D05-deepen-077）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-deepen-077）。纠正：PHY 地址 strap 冲突（记录 D05-deepen-077）。

## 放行检查（D05-deepen-077）

- [ ] 确定观测点与触发条件，固定信道/波特率/采样率。（D05-deepen-077）
- [ ] 先验证抓包可见性，再执行故障激励并保存原始文件。（D05-deepen-077）
- [ ] 用 tshark/逻辑分析仪解码，导出关键字段与时间线。（D05-deepen-077）
- [ ] 证据与日志对齐，标注时间偏差与丢包/截断情况。（D05-deepen-077）
- [ ] 上电 3 s 内 link up 且速率/双工符合预期（D05-deepen-077）
- [ ] 1000 包 ping 0 丢包、RTT 稳定（D05-deepen-077）
- [ ] 已保存 `ip link show eth0 && cat /sys/class/net/eth0/carrier` 的原始输出、退出码与版本/日期（2026-12-16）（D05-deepen-077）
- [ ] 已核对 ESP-IDF Ethernet 文档的适用版本/章节并标注来源（D05-deepen-077）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-deepen-077）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-deepen-077）

## 相关页面（D05-deepen-077）

- 基础页：[r05-077-instrument-capture-eth-phy.md](r05-077-instrument-capture-eth-phy.md)
- 同模块关联：[r05-deepen-087-instrument-capture-ota-update-team-seat.md](r05-deepen-087-instrument-capture-ota-update-team-seat.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 来源与口径核对（D05-deepen-077）

以下来源用于「深化：以太网 PHY/RJ45 链路与 RMII…」 口径核对（记录 D05-deepen-077），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认（补充：见「深化：以太网 PHY/RJ45 链路与 RMII 抓包与仪器协作取证：证据、命令与回归——版本升级回归」）。

- ESP-IDF Ethernet 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-077）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-077）
- RFC 894 IP over Ethernet：[https://www.rfc-editor.org/rfc/rfc894.html](https://www.rfc-editor.org/rfc/rfc894.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-077）
- RFC 1071 Internet 校验和：[https://www.rfc-editor.org/rfc/rfc1071.html](https://www.rfc-editor.org/rfc/rfc1071.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-077）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-077）

---

**上一篇**：[AI 辅助调试——以太网 PHY/RJ45 链路与 RMII×调试上下文打包与脱敏——审计](./r05-deepen-076-context-pack-eth-phy-audit-license.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[面向以太网 PHY的故障注入与边界复现全流程——跨工具同任务对照](./r05-deepen-078-fault-inject-eth-phy-cross-tool.md)
