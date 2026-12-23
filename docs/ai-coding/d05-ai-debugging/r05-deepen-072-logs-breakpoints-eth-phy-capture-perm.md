---
title: "深化：面向以太网 PHY的日志分级与断点调试全流程——抓包/串口命令审批与沙箱"
description: "抓包/串口命令审批与沙箱：围绕「面向以太网 PHY的日志分级与断点调试全流程」补充以太网 PHY/RJ45 链路与 RMII 的失败假设复盘、跨工具对照、弱网/并发注入与回归证据（核验日期 2026-12-16）。"
tags: ["ai-coding", "module/d05", "AI 辅助调试", "AI辅助调试", "eth-phy", "topic/ethernet"]
category: AI 辅助开发
updated: 2026-12-16
verified_at: 2026-12-16
base_page: "d05-ai-debugging/r05-072-logs-breakpoints-eth-phy.md"
sources:
  - "ESP-IDF Ethernet 文档 · https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "STM32G4 参考手册 RM0440 · https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 894 IP over Ethernet · https://www.rfc-editor.org/rfc/rfc894.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "RFC 1071 Internet 校验和 · https://www.rfc-editor.org/rfc/rfc1071.html · 2026-12-16 访问 · 核验日期：2026-12-16"
  - "Linux 内核网络文档 · https://docs.kernel.org/networking/index.html · 2026-12-16 访问 · 核验日期：2026-12-16"
---

# 面向以太网 PHY的日志分级与断点调试全流程——抓包/串口命令审批与沙箱

「深化：面向以太网 PHY的日志分级与断点调试全流程——抓包/串口命令审批与沙箱」不假设读者已记住手册细节，因此把对象「以太网 PHY/RJ45 链路与 RMII」的关键参数、可复现命令、失败样例与来源版本写在本页（记录 D05-deepen-072）。本页按日志分级与断点调试组织：验收命令为 `ip link show eth0 && cat /sys/class/net/eth0/carrier`，通过标准为「在状态入口/出口、错误分支与超时点加结构化日志（键=值）（补充：见「深化：面向以太网 PHY的日志分级与断点调试全流程——抓包/串口命令审批与沙箱」）。」，核验日期 2026-12-16；算例口径种子 2069 示例：帧长 37 B、CRC16=0x8385、RSSI -74 dBm、退避 16 s、输入约 989 token/输出约 269 token（示例单价折算 USD 0.00062）。

## 事实速查与参数表：深化：面向以太网 PHY的日志分级与断点…（D05-deepen-072）

| 字段 | 本页具体内容 |
| --- | --- |
| 页面对象 | 以太网 PHY/RJ45 链路与 RMII · 记录 D05-deepen-072 |
| 主题焦点 | 抓包/串口命令审批与沙箱：围绕「面向以太网 PHY的日志分级与断点调试全流程」补充以太网 PHY/RJ45 链路与 RMII 的失败假设复盘、跨工具对照、弱网/并发注入与回归证据 · 记录 D05-deepen-072 |
| 关键参数/锚点 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN… · 记录 D05-deepen-072 |
| 寄存器/环境/约束 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… · 记录 D05-deepen-072 |
| 主验证命令 | `ip link show eth0 && cat /sys/class/net/eth0/carrier` · 记录 D05-deepen-072 |
| 验收指标 | 在状态入口/出口、错误分支与超时点加结构化日志（键=值）。· 记录 D05-deepen-072 |
| 适用版本/核验日期 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) /…；核验日期：2026-12-16 · 记录 D05-deepen-072 |

## 故障现象与参数对照：深化：面向以太网 PHY的日志分级与断点调试…（D05-deepen-072）

| 项目 | 本页读数/约定 | 记录与边界 |
| --- | --- | --- |
| 协议/芯片对象 | STM32G4+LAN8720A (RMII) / STM32G4+W5500 (SPI) / ESP32-S3+LAN8720 (RMII) / RTL8211F (RGMII 千兆) | 页面对象以太网 PHY（D05-deepen-072） |
| 关键参数与范围 | 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522 B） | 按官方手册与测试条件核对，示例值不冒充实测 |
| 寄存器/字段/事件 | BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN complete；PHYID1 0x02、PHYID2 0x03… | 位域与读写属性以手册章节为准 |
| 时序与窗口 | RMII REF_CLK 50 MHz±50 ppm；MDC ≤2.5 MHz（IEEE 802.3）；自协商 1–3 s；链路 up 后 1–2 s 稳定；复位保持 ≥10 ms | 记录测量条件、时钟与误差 |
| 引脚/电源/射频约束 | RMII：TX_EN/TXD0/TXD1/RXD0/RXD1/CRS_DV/REF_CLK + MDIO/MDC；RJ45 引脚 1(TX+)/2(TX−)/3(RX+)/6(RX−)；变压器中心抽头 3.3 V 100 nF+10 µF；屏蔽壳 1 nF/2 kV+1 MΩ… | 按板级设计与数据手册检查 |
| 常用命令 | ip link show eth0 && cat /sys/class/net/eth0/carrier ; ethtool eth0 \| grep -E 'Speed\|Duplex\|Link detected\|Auto-negotiation' ; ethtool -S eth0 \| grep… | 命令版本、参数与退出码需记录 |
| 日志/故障特征 | I (1200) esp_eth: link up, speed 100 Mbps, duplex full ; E (3400) eth: phy read timeout addr=0 ; W (5200) lan8720: BMCR=0x3100 BMSR=0x782d | 时间戳、错误码与线程/连接标识对齐 |
| 仪器与台架 | STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3 | 上板/实测需附仪器型号、档位与环境 |
| 本页算例与预算 | 种子 2069 示例：帧长 37 B、CRC16=0x8385、RSSI -74 dBm、退避 16 s、输入约 989 token/输出约 269 token（示例单价折算 USD 0.00062） | 仅作口径与复算示例，实测数据需附条件 |
| 来源与复查 | esp-eth；核验日期 2026-12-16；易变信息按 30–90 天复查 | 记录 D05-deepen-072 的版本、链接与复查周期 |

## 具体事实（10 项）（D05-deepen-072）

- **事实 1：** RMII 接口使用 50 MHz 参考时钟，信号包括 TX_EN、TXD0、TXD1、RXD0、RXD1、CRS_DV 以及 MDIO/MDC 管理接口。（D05-deepen-072）
- **事实 2：** 100BASE-TX 使用两对双绞线：RJ45 引脚 1(TX+)、2(TX−)、3(RX+)、6(RX−)；1000BASE-T 使用全部 4 对 8 芯。（D05-deepen-072）
- **事实 3：** PHY 标准寄存器 BMCR 0x00 bit15 软复位（自清除）、bit12 自动协商使能、bit9 重启协商；BMSR 0x01 bit2 链路状态、bit5 协商完成。（D05-deepen-072）
- **事实 4：** 以太网帧最小 64 字节（含 4 字节 FCS），最大 1518 字节（不含 802.1Q 标签），带 VLAN 标签为 1522 字节。（D05-deepen-072）
- **事实 5：** 以太网 FCS 使用 CRC-32 多项式 0x04C11DB7（反射形式 0xEDB88320），初值 0xFFFFFFFF，结果取反并低字节先发送。（D05-deepen-072）
- **事实 6：** 日志级别按 ERR/WARN/INFO/DEBUG 输出，网络故障定位至少保留 ERR/WARN/INFO 且默认不输出每包 DEBUG。（D05-deepen-072）
- **事实 7：** 日志必须带单调时间戳（ms）、模块名、任务名与上下文键（如 conn_id/client_id），否则无法对齐多任务。（D05-deepen-072）
- **事实 8：** 断点优先下在状态转换函数（如 wifi_event_handler、mqtt_event_handler、tcp_err）而不是循环体。（D05-deepen-072）
- **事实 9：** gdb/lldb 条件断点可按 errno、len 或句柄过滤；嵌入式用 J-Link/ST-Link 或 idf.py monitor 加 backtrace。（D05-deepen-072）
- **事实 10：** 种子 2069 示例：帧长 37 B、CRC16=0x8385、RSSI -74 dBm、退避 16 s、输入约 989 token/输出约 269 token（示例单价折算 USD 0.00062）（D05-deepen-072）

## 工程场景与边界条件：深化：面向以太网 PHY的日志分级与断点…（D05-deepen-072）

阅读「深化：面向以太网 PHY的日志分级与断点调试全流程——抓包/串口命令审批与沙箱」（D05-deepen-072）前先确认 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…，再按日志分级与断点调试收集证据并运行 `ip link show eth0 && cat /sys/class/net/eth0/carrier`。（记录 S2069-2611/1） 复现环境写明芯片/SDK/工具版本与连接方式；涉及主机模型实验时明确标注 host-model，不冒充上板实测。（记录 S2069-2611/2）

在 D05-deepen-072 的证据表中补一行：编译时保留符号与 -Og 调试信息，记录 ELF 版本哈希（编号 S2069-2611）。复核 D05-deepen-072 时逐字确认：把日志、抓包时间线和寄存器快照合并到同一时间轴，标注假设与差异（S2069-2611）。具体到 D05-deepen-072：100BASE-TX 使用两对双绞线：RJ45 引脚 1(TX+)、2(TX−)、3(RX+)、6(RX−)；1000BASE-T 使用全部 4 对 8 芯。（D05-deepen-072）。

把上述事实落到以太网 PHY/RJ45 链路与 RMII 场景：PHY 标准寄存器 BMCR 0x00 bit15 软复位（自清除）、bit12 自动协商使能、bit9 重启协商；BMSR 0x01 bit2 链路状态、bit5 协商完成（补充：见「深化：面向以太网 PHY的日志分级与断点调试全流程——抓包/串口命令审批与沙箱」）。（D05-deepen-072），最终以 `ip link show eth0 && cat /sys/class/net/eth0/carrier` 输出复核（D05-deepen-072 / S2069-2611）。结合以太网 PHY/RJ45 链路与 RMII 的现场条件，以太网 FCS 使用 CRC-32 多项式 0x04C11DB7（反射形式 0xEDB88320），初值 0xFFFFFFFF，结果取反并低字节先发送。（D05-deepen-072）；在 D05-deepen-072 中以 `ip link show eth0 && cat /sys/class/net/eth0/carrier` 复验并登记 S2069-2611。对 D05-deepen-072 的预算口径（S2069-2611）：输入 989 token、输出 269 token、折算 USD 0.00062；伴随 0x8385/37 B/-74 dBm/16 s 的复算参数。

关键参数包括 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…，寄存器/协议字段涉及 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN…；任何示例值都写成可复算条件而非“实测”口吻（补充：见「深化：面向以太网 PHY的日志分级与断点调试全流程——抓包/串口命令审批与沙箱」）。（记录 S2069-2611/3） 归档时保留成功路径、失败尝试与最终 diff；下次遇到同类以太网 PHY/RJ45 链路与 RMII 故障先读本页清单避免重复踩坑。（记录 S2069-2611/4）

对 D05-deepen-072 的验收而言，日志必须带单调时间戳（ms）、模块名、任务名与上下文键（如 conn_id/client_id），否则无法对齐多任务。（D05-deepen-072）；核对通过后登记 S2069-2611。针对日志分级与断点调试的落地：gdb/lldb 条件断点可按 errno、len 或句柄过滤；嵌入式用 J-Link/ST-Link 或 idf.py monitor 加 backtrace（补充：见「深化：面向以太网 PHY的日志分级与断点调试全流程——抓包/串口命令审批与沙箱」）。（D05-deepen-072）；把 D05-deepen-072 的判定结果写入 S2069-2611。在 D05-deepen-072 的核查（编号 S2069-2611）中，10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522 B）。编号 S2069-2611（D05-deepen-072）的算例条件：CRC16=0x8385，帧长 37 B，信号 -74 dBm，重试退避 16 s，预算 989+269 token（USD 0.00062）。

围绕「深化：面向以太网 PHY的日志分级与断点调试全流程——抓包/串口命令审批与沙箱」（记录 D05-deepen-072），工程对象是以太网 PHY/RJ45 链路与 RMII，本轮用日志分级与断点调试把现象、证据与验收拆成可复跑步骤，种子 2069 示例：帧长 37 B、CRC16=0x8385、RSSI -74 dBm、退避 16 s、输入约 989 token/输出约 269 token（示例单价折算 USD 0.00062）。（记录 S2069-2611/5） 本页 S2069-2611 复算样例：0x8385（CRC16）、37 B 载荷、-74 dBm、16 s、989/269 token、USD 0.00062，记录于 D05-deepen-072。本页 D05-deepen-072 的示例与阈值均需按实际版本复跑；升级后先更新证据再修改结论。（记录 S2069-2611/6）

复核 D05-deepen-072 时逐字确认：RMII REF_CLK 50 MHz±50 ppm；MDC ≤2.5 MHz（IEEE 802.3）；自协商 1–3 s；链路 up 后 1–2 s 稳定；复位保持 ≥10 ms（S2069-2611）。面向以太网 PHY/RJ45 链路与 RMII，典型故障现象：link down（carrier=0）；若偏差超阈值，按 D05-deepen-072 的步骤回退（S2069-2611）。检查 D05-deepen-072 时不要漏掉：典型故障现象：高速丢包/CRC 错误增长；把它对应到编号 S2069-2611 的命令输出。

## 方法要点（8 条）（D05-deepen-072）

1. **范围与完成定义。** 「深化：面向以太网 PHY的日志分级与断点调试全流程——抓包/串口命令审批与沙箱」的第一约束是边界：对象以太网 PHY/RJ45 链路与 RMII，方法日志分级与断点调试，禁止把示例值当实测，任何范围外优化另立任务。记录 D05-deepen-072：对象以太网 PHY/RJ45 链路与 RMII，方法日志分级与断点调试，验收命令 `ip link show eth0 && cat /sys/class/net/eth0/carrier`。
2. **输入证据与上下文。** 给模型或同事的上下文用路径+行号+时间窗，附 10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522… 的最小事实集；缺失信息先澄清，不凭记忆猜寄存器。本页输入标识 logs-breakpoints-eth-phy-capture-perm，来源锚点 ESP-IDF Ethernet 文档，算例/预算种子 2069 示例：帧长 37 B、CRC16=0x8385、RSSI -74 dBm、退避 16 s、输入约 989 token/输出约 269 token（示例单价折算 USD 0.00062）。
3. **事实参数与口径。** 引用官方来源 ESP-IDF Ethernet 文档时保留章节/URL 与访问日期；无法核验的项标注待复核，不写成确定结论。核验口径 D05-deepen-072：10/100BASE-TX 两对差分；1000BASE-T 四对；RMII 50 MHz 参考时钟；PHY 地址 0–31；自动协商 10/100/1000M 全/半双工；以太网帧 64–1518 B（VLAN 1522…；寄存器/字段 BMCR 0x00：bit15 reset、bit12 AN enable、bit9 restart AN、bit13 speed 100、bit8 duplex；BMSR 0x01：bit2 Link Status（latch low）、bit5 AN…。
4. **执行步骤与复现。** 执行按单变量推进：保存基线 `ip link show eth0 && cat /sys/class/net/eth0/carrier` → 应用最小改动 → 复跑并对比 → 记录耗时与差异。步骤记录 D05-deepen-072：先执行 `ip link show eth0 && cat /sys/class/net/eth0/carrier` 保存基线，再逐项修改与复跑。
5. **验证方法与通过标准。** 验收证据必须覆盖在状态入口/出口、错误分支与超时点加结构化日志（键=值）。与异常路径；保留 `ip link show eth0 && cat /sys/class/net/eth0/carrier` 输出、关键日志/抓包字段与截图/文件哈希。通过标准（D05-deepen-072）：在状态入口/出口、错误分支与超时点加结构化日志（键=值）。；证据需含原始输出与核验日期 2026-12-16。
6. **失败模式与纠偏。** 失败排查按现象→证据→假设→修复→回归五栏记录；连续两轮假设不收敛就回到最小复现。反例记录（D05-deepen-072）：RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大；次级风险 PHY 地址 strap 冲突。
7. **权限数据与成本边界。** 数据侧脱敏：密码、token、私钥、完整 MAC/IP 与客户数据不进日志与云端上下文；预算按种子 2069 示例：帧长 37 B、CRC16=0x8385、RSSI -74 dBm、退避 16 s、输入约 989 token/输出约 269 token（示例单价折算 USD 0.00062） 记录。边界记录（D05-deepen-072）：只读/写入分级、脱敏检查与 token 预算均需留痕。
8. **归档复查与迁移。** 跨芯片/SDK/模型迁移前先重跑 `ip link show eth0 && cat /sys/class/net/eth0/carrier` 与关键边界样例，确认指标未退化再切换并保留回滚路径。复查安排（D05-deepen-072）：下次重跑 `ip link show eth0 && cat /sys/class/net/eth0/carrier`，更新来源日期与遗留项清单。

## 复现命令与模块模板（D05-deepen-072）

以下命令按以太网 PHY/RJ45 链路与 RMII 与日志分级与断点调试的路径改写后执行，输出与版本需保存到证据目录（记录 D05-deepen-072）（补充：见「深化：面向以太网 PHY的日志分级与断点调试全流程——抓包/串口命令审批与沙箱」）。

```bash
ip link show eth0 && cat /sys/class/net/eth0/carrier
ethtool eth0 | grep -E 'Speed|Duplex|Link detected|Auto-negotiation'
ethtool -S eth0 | grep -Ei 'err|drop|crc|collision'
ip -s link show eth0
ping -I eth0 -c 100 -i 0.01 192.168.1.1
# 日志分级与断点调试 记录：在状态入口/出口、错误分支与超时点加结构化日志（键=值）。
git diff --stat && git rev-parse --short HEAD
# 证据保存与校验：种子 2069 示例：帧长 37 B、CRC16=0x8385、RSSI -74 dBm、退避 16 s、输入约 989 token/输出约 269 token（示例单价折算 USD 0.00062）
sha256sum evidence_D05-deepen-072.log 2>/dev/null || true
git diff --stat && git diff --check
```

### 现场证据采集骨架（D05-deepen-072）

```text
# 观测点：STM32/ESP32 开发板 + LAN8720 模块 + 网线 + 交换机 + 示波器（50 MHz 时钟/眼图）+ 网络测试仪/iperf3
# 假设 1：RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大
# 假设 2：PHY 地址 strap 冲突
# 预期日志样例：I (1200) esp_eth: link up, speed 100 Mbps, duplex full
# 注入/回退：拔网线观察 carrier → 采集证据 → 恢复环境
# 判定：上电 3 s 内 link up 且速率/双工符合预期
# 方法要点：在状态入口/出口、错误分支与超时点加结构化日志（键=值）。；编译时保留符号与 -Og 调试信息，记录 ELF 版本哈希。
```

## 判定矩阵与证据（D05-deepen-072）

| 序号 | 检查维度 | 核对问题/现象 | 证据形式 | 判定/结论 |
| --- | --- | --- | --- | --- |
| 检查维度 1 | 「深化：面向以太网 PHY的日志分级与断点调试全流程—…」核对：link down | 差分对/变压器/时钟/复位或 PHY 地址错 | 示波器看 50 MHz+MDIO 读 PHYID | PHYID 读回非 0xFFFF 且 BMSR link=1 |
| 检查维度 2 | 「深化：面向以太网 PHY的日志分级与断点调试全流程—…」核对：link up 但不通 | IP/网关/ARP 或 MAC 配置错误 | tcpdump arp + ip addr/route | ARP 请求有应答且路由正确 |
| 检查维度 3 | 「深化：面向以太网 PHY的日志分级与断点调试全流程—…」核对：丢包/CRC 错 | 阻抗不连续、变压器不良或时钟抖动 | ethtool -S crc + 眼图 | crc 错误 0 增长且 1000 包 ping 丢包 0 |
| 检查维度 4 | 「深化：面向以太网 PHY的日志分级与断点调试全流程—…」核对：在状态入口/出口、错误分支与超时点加结构化日志（键=值）。| 是否满足「在状态入口/出口、错误分支与超时点加结构化日志（键=值）。」 | 命令 `ip link show eth0 && cat /sys/class/net/eth0… | 通过 / 需复核（D05-deepen-072） |
| 检查维度 5 | 「深化：面向以太网 PHY的日志分级与断点调试全流程—…」核对：编译时保留符号与 -Og 调试信息，记录 ELF 版本哈希。| 是否满足「编译时保留符号与 -Og 调试信息，记录 ELF 版本哈希。」 | 命令 `ip link show eth0 && cat /sys/class/net/eth0… | 通过 / 需复核（D05-deepen-072） |

## 预算、重试与时间口径（D05-deepen-072）

| 口径项 | 本页示例/条件 | 说明 |
| --- | --- | --- |
| Token 预算 | 输入约 989 token / 输出约 269 token | 按示例单价折算 USD 0.00062；种子 2069 示例：帧长 37 B、CRC16=0x8385、RSSI -74 dBm、退避 16 s、输入约 989 token/输出约 269 token（示例单价折算 USD 0.00062） |
| 重试/退避 | 指数退避示例 16 s，最多 3 次 | 仅对超时/5xx/临时网络错误重试；认证/证书/参数错误不重试 |
| 弱信号/链路示例 | RSSI/质量示例 -74 dBm，帧长 37 B，CRC16=0x8385 | 数值来自本页种子算例，仅用于说明记录格式；实测需附仪器与条件 |
| 时间窗口 | 日志采集故障前后各 10 s，抓包 max 5000 包/30 s | 时间戳需对齐到同一主机或 NTP，记录 D05-deepen-072 |
| 权限边界 | 只读命令自动放行；烧录/写寄存器/外发需审批 | 密钥、完整固件、客户数据不进入外部模型上下文 |

## 常见误区（D05-deepen-072）

- **误区 1：** 把「RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大」当作偶发问题忽略：应先补复现条件与失败注入，再改代码（D05-deepen-072）。纠正：PHY 地址 strap 冲突（记录 D05-deepen-072）。
- **误区 2：** 未核对版本与来源就引用参数：ESP-IDF Ethernet 文档的适用版本/章节需与以太网 PHY/RJ45 链路与 RMII 匹配（D05-deepen-072）。纠正：网络变压器中心抽头未正确去耦或差分对反接（记录 D05-deepen-072）。
- **误区 3：** 只保留成功日志或删测试换“变绿”：会掩盖 PHY 地址 strap 冲突，必须保留失败输出与 diff（D05-deepen-072）。纠正：日志级别过低丢失关键错误，或无时间戳/任务名导致无法关联（记录 D05-deepen-072）。
- **误区 4：** 把示例/主机模型数据冒充实测：种子 2069 示例：帧长 37 B、CRC16=0x8385、RSSI -74 dBm、退避 16 s、输入约 989 token/输出约 269 token（示例单价折算 USD 0.00062） 仅作口径说明，上板需仪器与环境记录（D05-deepen-072）。纠正：RMII 50 MHz 时钟未由 PHY/外部提供或频率偏差大（记录 D05-deepen-072）。
- **误区 5：** 权限/脱敏图省事：直接外发完整日志、pcap 或固件，或关闭证书校验，都会造成不可接受的越权风险（D05-deepen-072）。纠正：PHY 地址 strap 冲突（记录 D05-deepen-072）。

## 验收核对表（D05-deepen-072）

- [ ] 在状态入口/出口、错误分支与超时点加结构化日志（键=值）。（D05-deepen-072）
- [ ] 编译时保留符号与 -Og 调试信息，记录 ELF 版本哈希。（D05-deepen-072）
- [ ] 用 idf.py monitor / gdb-multiarch / J-Link RTT 实时查看，必要时设置条件断点。（D05-deepen-072）
- [ ] 把日志、抓包时间线和寄存器快照合并到同一时间轴，标注假设与差异。（D05-deepen-072）
- [ ] 上电 3 s 内 link up 且速率/双工符合预期（D05-deepen-072）
- [ ] 1000 包 ping 0 丢包、RTT 稳定（D05-deepen-072）
- [ ] 已保存 `ip link show eth0 && cat /sys/class/net/eth0/carrier` 的原始输出、退出码与版本/日期（2026-12-16）（D05-deepen-072）
- [ ] 已核对 ESP-IDF Ethernet 文档的适用版本/章节并标注来源（D05-deepen-072）
- [ ] 已做失败路径/边界注入并验证恢复或明确报错（D05-deepen-072）
- [ ] 已执行脱敏检查（password/token/private key/MAC/IP）（D05-deepen-072）

## 相关页面（D05-deepen-072）

- 基础页：[r05-072-logs-breakpoints-eth-phy.md](r05-072-logs-breakpoints-eth-phy.md)
- 同模块关联：[r05-deepen-071-min-repro-eth-phy-egress-offline.md](r05-deepen-071-min-repro-eth-phy-egress-offline.md)
- 跨模块阅读 D08：[r05-001-migrate-at-to-sdk.md](../d08-ai-refactoring/r05-001-migrate-at-to-sdk.md)
- 专栏入口：[index.mdx](../index.mdx)
- 跨模块入口（D07）：[r05-001-review-mqtt-qos.md](../d07-ai-code-review/r05-001-review-mqtt-qos.md)
- 跨模块入口（D10）：[r05-001-rag-protocol-spec-chunking.md](../d10-knowledge-rag/r05-001-rag-protocol-spec-chunking.md)

## 来源与口径核对（D05-deepen-072）

以下来源用于「深化：面向以太网 PHY的日志分级与断点调试全流程——抓包…」 口径核对（记录 D05-deepen-072），核验日期统一为 2026-12-16；价格、许可、版本、API 与寄存器等易变信息使用前请再次打开官方页面确认。

- ESP-IDF Ethernet 文档：[https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/network/esp_eth.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-072）
- STM32G4 参考手册 RM0440：[https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf](https://www.st.com/resource/en/reference_manual/rm0440-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-072）
- RFC 894 IP over Ethernet：[https://www.rfc-editor.org/rfc/rfc894.html](https://www.rfc-editor.org/rfc/rfc894.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-072）
- RFC 1071 Internet 校验和：[https://www.rfc-editor.org/rfc/rfc1071.html](https://www.rfc-editor.org/rfc/rfc1071.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-072）
- Linux 内核网络文档：[https://docs.kernel.org/networking/index.html](https://docs.kernel.org/networking/index.html)（2026-12-16 访问；核验日期：2026-12-16；记录 D05-deepen-072）

---

**上一篇**：[以太网 PHY/RJ45 链路与 RMII 最小可复现构建：证据、命令与回归——网络出口、](./r05-deepen-071-min-repro-eth-phy-egress-offline.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[以太网 PHY/RJ45 链路与 RMII的Core Dump 与回溯分析：AI 辅助调试](./r05-deepen-073-core-dump-eth-phy-mcp-perm.md)
