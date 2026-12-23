---
title: "面向以太网 PHY的日志分级与断点调试全流程"
description: "以太网 PHY/RJ45 链路与 RMII 场景下的日志分级与断点调试：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16）（核验日期 2026-12-16）。"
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

# 面向以太网 PHY的日志分级与断点调试全流程

「面向以太网 PHY的日志分级与断点调试全流程」不假设读者已记住手册细节，因此把对象「以太网 PHY/RJ45 链路与 RMII」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-new-072）。本页按日志分级与断点调试组织：验收命令为 `ip link show eth0 && cat /sys/class/net/eth0/carrier`，通过标准为「在状态入口/出口、错误分支与超时点加结构化日志（键=值）（补充：见「面向以太网 PHY的日志分级与断点调试全流程」）。」，核验日期 2026-12-16；算例口径种子 2056 示例：帧长 24 B、CRC16=0x5588、RSSI -61 dBm、退避 2 s、输入约 976 token/输出约 256 token（示例单价折算 USD 0.0006）。

## 工程锚点表：面向以太网 PHY的日志分级与断点调试全…（D05-new-072）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 以太网 PHY/RJ45 链路与 RMII · 记录 D05-new-072 |
| 主题焦点 | 以太网 PHY/RJ45 链路与 RMII 场景下的日志分级与断点调试：复现步骤、观测命令、日志/抓包证据、假设表、修复验证与回归清单（核验日期 2026-12-16） · 记录 D05-new-072 |
| 关键参数/锚点 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN… · 记录 D05-new-072 |
| 寄存器/环境/约束 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… · 记录 D05-new-072 |
| 主验证命令 | `ip link show eth0 && cat /sys/class/net/eth0/carrier` · 记录 D05-new-072 |
| 验收指标 | 在状态入口/出口、错误分支与超时点加结构化日志（键=值）。· 记录 D05-new-072 |
| 适用版本/核验日期 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) /…；核验日期：2026-12-16 · 记录 D05-new-072 |

## 协议字段与现象速查：面向以太网 PHY的日志分级与断点调试全流程（D05-new-072）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) / RTL8211F (RGMII 千兆) | 页面对象以太网 PHY（D05-new-072） |
| 关键参数与范围 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522 B） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | RMII REF_CLK 50 MHz±50 ppm；MDC ≤2.5 MHz（IEEE 802.3）；自协商 1–3 s；链路 up 后 1–2 s 稳定；复位保持 ≥10 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | RMII：TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK + MDIO/MDC；RJ45 引脚 1(TX+)/2(TX−)/3(RX+)/6(RX−)；变压器中心抽头 3.3 V 100 nF+10 µF；屏蔽壳 1 nF/2 kV+1 MΩ… | 按板级设计与数据手册检查 |
| 常用命令 | ip link show eth0 && cat /sys/class/net/eth0/carrier ; ethtool eth0 \| grep -E 'Speed\|Duplex\|Link detected\|Auto-negotiation' ; ethtool -S eth0 \| grep… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) esp_eth: link up, speed 100 Mbps, duplex full ; E (3400) eth: phy read timeout addr=0 ; W (5200) lan8720: BMCR=0x3100 BMSR=0x782d | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 2056 示例：帧长 24 B、CRC16=0x5588、RSSI -61 dBm、退避 2 s、输入约 976 token/输出约 256 token（示例单价折算 USD 0.0006） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-eth；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-new-072 的版本、链接与复查周期 |

## 数据与来源事实（D05-new-072）

- **事实 1：** RMII 接口使用 50 MHz 参考时钟，信号包括 TX_EN、TXD0、TXD1、RXD0、RXD1、CRS_DV 以及 MDIO/MDC 管理接口。（D05-new-072）
- **事实 2：** 100BASE-TX 使用两对双绞线：RJ45 引脚 1(TX+)、2(TX−)、3(RX+)、6(RX−)；1000BASE-T 使用全部 4 对 8 芯。（D05-new-072）
- **事实 3：** PHY 标准寄存器 BMCR 0x00 bit15 软复位（自清除）、bit12 自动协商使能、bit9 重启协商；BMSR 0x01 bit2 链路状态、bit5 协商完成。（D05-new-072）
- **事实 4：** 以太网帧最小 64 字节（含 4 字节 FCS），最大 1518 字节（不含 802.1Q 标签），带 VLAN 标签为 1522 字节。（D05-new-072）
- **事实 5：** 以太网 FCS 使用 CRC-32 多项式 0x04C11DB7（反射形式 0xEDB88320），初值 0xFFFFFFFF，结果取反并低字节先发送。（D05-new-072）
- **事实 6：** 日志级别按 ERR/WARN/INFO/DEBUG 输出，网络故障定位至少保留 ERR/WARN/INFO 且默认不输出每包 DEBUG。（D05-new-072）
- **事实 7：** 日志必须带单调时间戳（ms）、模块名、任务名与上下文键（如 conn_id/client_id），否则无法对齐多任务。（D05-new-072）
- **事实 8：** 断点优先下在状态转换函数（如 wifi_event_handler、mqtt_event_handler、tcp_err）而不是循环体。（D05-new-072）
- **事实 9：** gdb/lldb 条件断点可按 errno、len 或句柄过滤；嵌入式用 J-Link/ST-Link 或 idf.py monitor 加 backtrace。（D05-new-072）
- **事实 10：** 种子 2056 示例：帧长 24 B、CRC16=0x5588、RSSI -61 dBm、退避 2 s、输入约 976 token/输出约 256 token（示例单价折算 USD 0.0006）（D05-new-072）

## 工程边界与上下文：面向以太网 PHY的日志分级与断点调试全…（D05-new-072）

把「面向以太网 PHY的日志分级与断点调试全流程」当作一次可复跑的小工程（D05-new-072）：对象以太网 PHY/RJ45 链路与 RMII，关键约束 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…，并用日志分级与断点调试固定变量（补充：见「面向以太网 PHY的日志分级与断点调试全流程」）。（记录 S2056-3008/1） 验收证据应覆盖正常流、边界值与异常路径：日志关键字、抓包字段、计数与耗时都必须可复查。（记录 S2056-3008/2）

在 D05-new-072 的证据表中补一行：RMII REF_CLK 50 MHz±50 ppm；MDC ≤2.5 MHz（IEEE 802.3）；自协商 1–3 s；链路 up 后 1–2 s 稳定；复位保持 ≥10 ms（编号 S2056-3008）。本页证据要求写明：典型故障现象：link down（carrier=0），并据此记录 S2056-3008。现场记录要点：典型故障现象：高速丢包/CRC 错误增长；填写时附上 D05-new-072 与编号 S2056-3008。

在执行记录中补充：日志样例：I (1200) esp_eth: link up, speed 100 Mbps, duplex full，并由 D05-new-072 的验收清单核对（S2056-3008）。在以太网 PHY/RJ45 链路与 RMII 任务里，日志样例：W (5200) lan8720: BMCR=0x3100 BMSR=0x782d，随后用 D05-new-072/S2056-3008 的记录对照预期。记录 D05-new-072/S2056-3008 的示例参数：24 B 帧、0x5588 校验、-61 dBm、2 s 退避、976/256 token（USD 0.0006）。

每条结论都对应 ESP-IDF Ethernet 文档的章节/版本与本地命令输出，核验日期 2026-12-16（记录 D05-new-072）（补充：见「面向以太网 PHY的日志分级与断点调试全流程」）。（记录 S2056-3008/3） 本页 D05-new-072 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S2056-3008/4）

对 D05-new-072 而言，PHY 地址 strap 冲突，这是后续判定与回归的依据（S2056-3008）。执行日志分级与断点调试时注意：日志级别过低丢失关键错误，或无时间戳/任务名导致无法关联；最终由 D05-new-072 的清单核验（S2056-3008）。对 D05-new-072 而言，编译时保留符号与 -Og 调试信息，记录 ELF 版本哈希，这是后续判定与回归的依据（S2056-3008）。对 D05-new-072 的预算口径（S2056-3008）：输入 976 token、输出 256 token、折算 USD 0.0006；伴随 0x5588/24 B/-61 dBm/2 s 的复算参数。

把「面向以太网 PHY的日志分级与断点调试全流程」当作一次可复跑的小工程（D05-new-072）：对象以太网 PHY/RJ45 链路与 RMII，关键约束 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…，并用日志分级与断点调试固定变量（补充：见「面向以太网 PHY的日志分级与断点调试全流程」）。（记录 S2056-3008/5） 本页 D05-new-072 的种子算例（S2056-3008）：帧长 24 B、CRC16=0x5588、RSSI -61 dBm、退避 2 s、输入约 976 token/输出约 256 token（USD 0.0006）。本页结论只适用于已核验的版本与条件；升级 SDK/工具/模型后先做小样本回归，再更新事实与日期（补充：见「面向以太网 PHY的日志分级与断点调试全流程」）。（记录 S2056-3008/6）

在 D05-new-072 的核查（编号 S2056-3008）中，把日志、抓包时间线和寄存器快照合并到同一时间轴，标注假设与差异。在执行记录中补充：100BASE-TX 使用两对双绞线：RJ45 引脚 1(TX+)、2(TX−)、3(RX+)、6(RX−)；1000BASE-T 使用全部 4 对 8 芯（补充：见「面向以太网 PHY的日志分级与断点调试全流程」）。（D05-new-072），并由 D05-new-072 的验收清单核对（S2056-3008）。检查 D05-new-072 时不要漏掉：以太网帧最小 64 字节（含 4 字节 FCS），最大 1518 字节（不含 802.1Q 标签），带 VLAN 标签为 1522 字节。（D05-new-072）；把它对应到编号 S2056-3008 的命令输出。

## 落地步骤要点（8 条）（D05-new-072）

1. **范围与完成定义。** 处理「面向以太网 PHY的日志分级与断点调试全流程」时先固定完成定义：以 `ip link show eth0 && cat /sys/class/net/eth0/carrier` 复跑并满足「在状态入口/出口、错误分支与超时点加结构化日志（键=值）。」，改动范围限定在以太网 PHY/RJ45 链路与 RMII，不顺手修改无关模块。记录 D05-new-072：对象以太网 PHY/RJ45 链路与 RMII，方法日志分级与断点调试，验收命令 `ip link show eth0 && cat /sys/class/net/eth0/carrier`。
2. **输入证据与上下文。** 把 ESP-IDF Ethernet 文档的适用版本、章节与本地 `ip link show eth0 && cat /sys/class/net/eth0/carrier` 输出放在同一证据目录，抓包导出摘要字段并脱敏。本页输入标识 logs-breakpoints-eth-phy，来源锚点 ESP-IDF Ethernet 文档，算例/预算种子 2056 示例：帧长 24 B、CRC16=0x5588、RSSI -61 dBm、退避 2 s、输入约 976 token/输出约 256 token（示例单价折算 USD 0.0006）。
3. **事实参数与口径。** 事实层锁定版本前提与核验日期 2026-12-16，示例算例种子 2056 示例：帧长 24 B、CRC16=0x5588、RSSI -61 dBm、退避 2 s、输入约 976 token/输出约 256 token（示例单价折算 USD 0.0006） 仅用于说明计算口径。核验口径 D05-new-072：10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…；寄存器/字段 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN…。
4. **执行步骤与复现。** 抓包/日志/仪器取证前先确认观测点与过滤条件；先抓 100 包验证可见性，再执行故障激励。步骤记录 D05-new-072：先执行 `ip link show eth0 && cat /sys/class/net/eth0/carrier` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 通过标准是可重复：同一命令连续复跑结果一致；主机模型实验需标注 host-model，上板验证另附仪器条件。通过标准（D05-new-072）：在状态入口/出口、错误分支与超时点加结构化日志（键=值）。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 避免把「重启后好了」当根因；保留失败现场与旧日志，修复后验证错误路径不再触发。反例记录（D05-new-072）：RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大；次级风险 PHY 地址 strap 冲突。
7. **权限数据与成本边界。** 成本与配额按任务统计输入/输出/重试；超限先压缩上下文或切小模型，不无上限重试。边界记录（D05-new-072）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 本页结论只适用于已核验版本（2026-12-16）；发现官方文档更新时先修订事实卡与复查日期。复查安排（D05-new-072）：下次重跑 `ip link show eth0 && cat /sys/class/net/eth0/carrier`，更新来源日期与遗留项清单。

## 取材命令与落地模板（D05-new-072）

以下命令按以太网 PHY/RJ45 链路与 RMII 与日志分级与断点调试的路径改写后执行，输出与版本需保存到证据目录（记录 D05-new-072）（补充：见「面向以太网 PHY的日志分级与断点调试全流程」）。

```bash
ip link show eth0 && cat /sys/class/net/eth0/carrier
ethtool eth0 | grep -E 'Speed|Duplex|Link detected|Auto-negotiation'
ethtool -S eth0 | grep -Ei 'err|drop|crc|collision'
ip -s link show eth0
ping -I eth0 -c 100 -i 0.01 192.168.1.1
# 日志分级与断点调试 记录：在状态入口/出口、错误分支与超时点加结构化日志（键=值）。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 2056 示例：帧长 24 B、CRC16=0x5588、RSSI -61 dBm、退避 2 s、输入约 976 token/输出约 256 token（示例单价折算 USD 0.0006）
sha256sum evidence_D05-new-072.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-new-072）

```text
# 观测点：STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3
# 假设 1：RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大
# 假设 2：PHY 地址 strap 冲突
# 预期日志样例：I (1200) esp_eth: link up, speed 100 Mbps, duplex full
# 注入/回退：拔网线观察 carrier → 采集证据 → 恢复环境
# 判定：上电 3 s 内 link up 且速率/双工符合预期
# 方法要点：在状态入口/出口、错误分支与超时点加结构化日志（键=值）。；编译时保留符号与 -Og 调试信息，记录 ELF 版本哈希。
```

## 核对、判定与证据矩阵（D05-new-072）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「面向以太网 PHY的日志分级与断点调试全流程」核对：link down | 差分对/变压器/时钟/复位或 PHY 地址错 | 示波器看 50 MHz+MDIO 读 PHYID | PHYID 读回非 0xFFFF 且 BMSR link=1 |
| 检查维度 2 | 「面向以太网 PHY的日志分级与断点调试全流程」核对：link up 但不通 | IP/网关/ARP 或 MAC 配置错误 | tcpdump arp + ip addr/route | ARP 请求有应答且路由正确 |
| 检查维度 3 | 「面向以太网 PHY的日志分级与断点调试全流程」核对：丢包/CRC 错 | 阻抗不连续、变压器不良或时钟抖动 | ethtool -S crc + 眼图 | crc 错误 0 增长且 1000 包 ping 丢包 0 |
| 检查维度 4 | 「面向以太网 PHY的日志分级与断点调试全流程」核对：在状态入口/出口、错误分支与超时点加结构化日志（键=值）。| 是否满足「在状态入口/出口、错误分支与超时点加结构化日志（键=值）。」 | 命令 `ip link show eth0 && cat /sys/class/net/eth0… | 通过 / 需复核（D05-new-072） |
| 检查维度 5 | 「面向以太网 PHY的日志分级与断点调试全流程」核对：编译时保留符号与 -Og 调试信息，记录 ELF 版本哈希。| 是否满足「编译时保留符号与 -Og 调试信息，记录 ELF 版本哈希。」 | 命令 `ip link show eth0 && cat /sys/class/net/eth0… | 通过 / 需复核（D05-new-072） |

## 预算、重试与时间口径（D05-new-072）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 976 token / 输出约 256 token | 按示例单价折算 USD 0.0006；种子 2056 示例：帧长 24 B、CRC16=0x5588、RSSI -61 dBm、退避 2 s、输入约 976 token/输出约 256 token（示例单价折算 USD 0.0006） |
| 重试/退避 | 指数退避示例 2 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -61 dBm，帧长 24 B，CRC16=0x5588 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-new-072 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 典型失败与修正（D05-new-072）

- **误区 1：** 把「RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-new-072）。纠正：PHY 地址 strap 冲突（记录 D05-new-072）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF Ethernet 文档的适用版本/章节需与以太网 PHY/RJ45 链路与 RMII 匹配（D05-new-072）。纠正：网络变压器中心抽头未正确去耦或差分对反接（记录 D05-new-072）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 PHY 地址 strap 冲突，必须保留失败输出与 diff（D05-new-072）。纠正：日志级别过低丢失关键错误，或无时间戳/任务名导致无法关联（记录 D05-new-072）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 2056 示例：帧长 24 B、CRC16=0x5588、RSSI -61 dBm、退避 2 s、输入约 976 token/输出约 256 token（示例单价折算 USD 0.0006） 仅作口径说明，上板需仪器与环境记录（D05-new-072）。纠正：RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大（记录 D05-new-072）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-new-072）。纠正：PHY 地址 strap 冲突（记录 D05-new-072）。

## 签字前检查（D05-new-072）

- [ ] 在状态入口/出口、错误分支与超时点加结构化日志（键=值）。（D05-new-072）
- [ ] 编译时保留符号与 -Og 调试信息，记录 ELF 版本哈希。（D05-new-072）
- [ ] 用 idf.py monitor / gdb-multiarch / J-Link RTT 实时查看，必要时设置条件断点。（D05-new-072）
- [ ] 把日志、抓包时间线和寄存器快照合并到同一时间轴，标注假设与差异。（D05-new-072）
- [ ] 上电 3 s 内 link up 且速率/双工符合预期（D05-new-072）
- [ ] 1000 包 ping 0 丢包、RTT 稳定（D05-new-072）
- [ ] 已保存 `ip link show eth0 && cat /sys/class/net/eth0/carrier` 的原始输出、退出码与版本/日期（2026-12-16）（D05-new-072）
- [ ] 已核对 ESP-IDF Ethernet 文档的适用版本/章节并标注来源（D05-new-072）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-new-072）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-new-072）

## 关联页面（D05-new-072）

- 配套深化页：[r05-deepen-072-logs-breakpoints-eth-phy-capture-perm.md](r05-deepen-072-logs-breakpoints-eth-phy-capture-perm.md)
- 同模块关联：[r05-067-instrument-capture-packet-capture.md](r05-067-instrument-capture-packet-capture.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 来源与访问日期（D05-new-072）

以下来源用于「面向以太网 PHY的日志分级与断点调试全流程」 口径核对（记录 D05-new-072），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF Ethernet 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-072）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-072）
- RFC 894 IP over Ethernet：[https://www.rfc-editor.org/rfc/rfc894.html](https://www.rfc-editor.org/rfc/rfc894.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-072）
- RFC 1071 Internet 校验和：[https://www.rfc-editor.org/rfc/rfc1071.html](https://www.rfc-editor.org/rfc/rfc1071.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-072）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-new-072）

---

**上一篇**：[以太网 PHY/RJ45 链路与 RMII 最小可复现构建：证据、命令与回归](./r05-071-min-repro-eth-phy.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[以太网 PHY/RJ45 链路与 RMII的Core Dump 与回溯分析：AI 辅助调试实战](./r05-073-core-dump-eth-phy.md)
