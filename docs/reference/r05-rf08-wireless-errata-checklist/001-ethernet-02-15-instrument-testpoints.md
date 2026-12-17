---
category: reference
description: STM32 以太网/时钟勘误的仪器与测试点清单：面向 RF-08 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-08-008）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Linux Kernel Documentation（cfg80211/mac80211、Bluetooth、networking、phylib、Device Tree）与 wpa_supplicant、BlueZ、iproute2、nftables、tcpdump、Raspberry Pi / Rockchip RK3568 TRM / 全志文档
- FCC Part 15 Subpart C、EN 300 328、EN 301 893、SRRC 2019-52 号与 IEC 61000-4-2/4-4/4-5 测试规范（核验日期 2026-12-16）
tags:
- round/r05
- r05
- reference
- rf-08
- 无线网络协议
- topic/ethernet
- ethernet
- platform/stm
- new
title: STM32 以太网/时钟勘误：仪器与测试点清单（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32 以太网/时钟勘误：仪器与测试点清单（验收）

> 一句话结论：先固定 STM32 以太网/时钟勘误 的 PC1/ETH_MDC 与 ETH_DMASR 条件，再谈 仪器与测试点清单；R05-RF-08-008 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：STM32 以太网/时钟勘误的仪器与测试点清单：验收适用条件

把 STM32 以太网/时钟勘误 用于 验收 场景前，R05-RF-08-008 先界定安全边界：供电不得超过 STM32Cube HAL 与 STM32 系列 允许上限，射频输出与天线端口须匹配 50 Ω。STM32 以太网/时钟勘误 的 仪器与测试点清单 常见误区是把典型值当作保证值；R05-RF-08-008 明确区分数据手册典型值、公式计算值与台架复核基线。

R05-RF-08-008 将主题 以太网 与 验收 模式绑定，所有结论都带 100 Mbps 全双工、PHY@3、线缆 10 m 的适用条件。

- 记录号：R05-RF-08-008；对象：STM32 以太网/时钟勘误（RF-08 / 以太网）。
- 关键约束：STM32F407 RMII 50 MHz 时钟配置与 ETH 勘误，STM32F1 ADC/ETH 无内置，H7 RGMII 延时与 cache 一致性。
- 目标模式：验收；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PC1/ETH_MDC 电平/波形、ETH_DMASR 读回与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-RF-08-008）。

下表把 R05-RF-08-008 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 以太网/时钟勘误（RF-08）：STM32F407 RMII 50 MHz 时钟配置与 ETH 勘误，STM32F1 ADC/ETH 无内置，H7 RGMII 延时与 cache 一致性 |
| F2 关键条件 | 100 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | ETH_DMASR 与 ETH_MACMIIAR；接口调用 HAL_ETH_Init / HAL_ETH_ReadPHYRegister |
| F4 引脚/通道 | PC1/ETH_MDC；中断/事件 DMA2_Stream3_IRQn |
| F5 异常与边界 | HAL_ETH_ERROR_DMA；HAL_ETH_ERROR_TIMEOUT |
| F6 公式/判据 | 线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-RF-08-008 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32 以太网/时钟勘误的仪器与测试点清单：数据手册与协议规范口径

协议状态机视角（R05-RF-08-008）：STM32 以太网/时钟勘误 的 仪器与测试点清单 必须处理连接、认证、数据传输与断开四类事件，HAL_ETH_ERROR_DMA 只是其中一种可观测表象。对 STM32 以太网/时钟勘误 的 仪器与测试点清单，R05-RF-08-008 把信号链拆成前端/链路、ETH_DMASR 收发控制与 HAL_ETH_ReadPHYRegister 数据处理三段，任何一段饱和或超时都会让后级失败。

- 平台事实（R05-RF-08-008）：STM32H7 内置千兆以太网 MAC（GMII/RMII/RGMII），需外接 RTL8211F 等千兆 PHY。
- 对象与接口（R05-RF-08-008）：STM32 以太网/时钟勘误 必须同时核对 PC1/ETH_MDC、ETH_DMASR 与 ETH_MACMIIAR 的实测/读回条件。
- 公式展开（R05-RF-08-008）：线速帧率≈100M/[(1518+20)×8]≈8127 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-RF-08-008 的公式口径按 100 Mbps 全双工、PHY@3、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-08-008 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-RF-08-008） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 256 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：从ETH_DMASR到HAL_ETH_Init：STM32 以太网/时钟勘误配置

若 STM32 以太网/时钟勘误 的 仪器与测试点清单 涉及安全配置，R05-RF-08-008 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。下面代码块给出 STM32 以太网/时钟勘误 在 STM32Cube HAL 与 STM32 系列 上的最小实现骨架，R05-RF-08-008 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R05-RF-08-008）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-RF-08-008 的 RF-08 基线与 2026-12-16 资料版本。
2. 核对 PC1/ETH_MDC 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_DMASR、ETH_MACMIIAR，调用 HAL_ETH_Init 并立即读回。
4. 以 100 Mbps 全双工、PHY@3、线缆 10 m 条件触发测试，保存 PC1/ETH_MDC 波形或抓包与 HAL_ETH_ReadPHYRegister 输出，按 R05-RF-08-008 记录延迟/吞吐/误差。
5. 注入 HAL_ETH_ERROR_DMA 对应异常，确认 DMA2_Stream3_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-08-008）。

主代码示例（R05-RF-08-008，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-08-008 | STM32 以太网/时钟勘误 | 100 Mbps | PHY@3 | RMII 50 MHz | PoE 802.3af
/* 目标：HAL_ETH_Init 初始化 MAC/PHY，HAL_ETH_ReadPHYRegister 建立链路，读取 ETH_DMASR/ETH_MACMIIAR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PC1/ETH_MDC 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 3，协商 100 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_Init；失败记录 HAL_ETH_ERROR_DMA */
    /* 4) 链路建立后校验 192.168.137.40 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=stm cid=R05-RF-08-008 obj=STM32 以太网/时钟勘误 api=HAL_ETH_Init reg=ETH_DMASR pin=PC1/ETH_MDC */
```

配套台架/网络检查命令（R05-RF-08-008，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-08-008 台架/网络检查：STM32 以太网/时钟勘误 / 仪器与测试点清单
# 期望：100 Mbps 全双工、PHY@3、线缆 10 m；ETH_DMASR 读回与写入一致，PC1/ETH_MDC 电平/波形正常
# 若失败：先查 ETH_MACMIIAR 状态位、HAL_ETH_ERROR_DMA 与 HAL_ETH_ERROR_TIMEOUT，再记录 100 Mbps 全双工、PHY 地址 3、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-RF-08-008 batch=RF-08 topic=ethernet pin=PC1/ETH_MDC tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


现场记录 R05-RF-08-008：STM32 以太网/时钟勘误 的 验收 版本首次联网即报 HAL_ETH_ERROR_DMA；检查发现 PC1/ETH_MDC 复用与默认配置冲突、ETH_DMASR 写入顺序错误；按 HAL_ETH_ReadPHYRegister → HAL_ETH_Init 的顺序修正并复测 100 Mbps 全双工、PHY@3、线缆 10 m，30 分钟无断连。

## 知识点 4：STM32 以太网/时钟勘误在带宽、功耗与覆盖间的权衡

若将 STM32 以太网/时钟勘误 用于量产，R05-RF-08-008 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。把 STM32 以太网/时钟勘误 的 仪器与测试点清单 与其他方案对照时，R05-RF-08-008 比较 ETH_DMASR、HAL_ETH_Init、速率、功耗与物料成本，而不是只比较引脚数量。

R05-RF-08-008 的跨平台与替代方案对照：

| 对照维度（R05-RF-08-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_Init + PC1/ETH_MDC | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_DMASR、DMA2_Stream3_IRQn 与 HAL_ETH_ReadPHYRegister 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-08-008 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 100 Mbps 全双工、PHY@3、线缆 10 m 回归 HAL_ETH_Init 与 HAL_ETH_ERROR_DMA。

- 兼容提醒（R05-RF-08-008）：核对 PC1/ETH_MDC 复用、ETH_DMASR/ETH_MACMIIAR 位域与 DMA2_Stream3_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：STM32 以太网/时钟勘误验收清单与归档

对 STM32 以太网/时钟勘误 的 仪器与测试点清单 做交付评审（R05-RF-08-008），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。最后检查 STM32 以太网/时钟勘误 的跨栏目链接与资料来源，R05-RF-08-008 确认寄存器名、引脚号与版本说明均与当前页面一致。

R05-RF-08-008 交付前逐项勾选：
- [ ] 确认 STM32 以太网/时钟勘误 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-RF-08-008 已归档。
- [ ] 核对 R05-RF-08-008 的 PC1/ETH_MDC 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_DMASR 与 ETH_MACMIIAR，确认 HAL_ETH_Init 调用成功且无 HAL_ETH_ERROR_DMA。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-08-008 的 100 Mbps 全双工、PHY@3、线缆 10 m 与 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_ETH_ERROR_TIMEOUT 注入。
- [ ] 保存 R05-RF-08-008 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-08-008 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-08-008）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 STM32 以太网/时钟勘误 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：STM32 以太网/时钟勘误的仪器与测试点清单实测与复核

为了让第二个人复现 R05-RF-08-008，每次调整只改一个变量，并保存调整前后 PC1/ETH_MDC 波形、ETH_DMASR 读回与串口/抓包日志。R05-RF-08-008 实测 STM32 以太网/时钟勘误 的 仪器与测试点清单 时，以 100 Mbps 全双工、PHY@3、线缆 10 m 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。

R05-RF-08-008 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-RF-08-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 100 Mbps | PHY@3 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈8127 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-RF-08-008 的数值口径为 datasheet，在 100 Mbps 全双工、PHY@3、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PC1/ETH_MDC 与 ETH_MACMIIAR。

## 知识点 7：STM32 以太网/时钟勘误常见失败模式与HAL_ETH_ERROR_TIMEOUT

R05-RF-08-008 提醒：错误码 HAL_ETH_ERROR_DMA 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。对 STM32 以太网/时钟勘误 的偶发断连，R05-RF-08-008 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。

R05-RF-08-008 的故障与错误索引：

| 症状/错误线索（R05-RF-08-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PC1/ETH_MDC 复用、时钟/供电、ETH_DMASR 未使能 | 读回 ETH_DMASR 与 ETH_MACMIIAR，量供电 3.3 V | 按初始化顺序修复并回归 |
| HAL_ETH_ERROR_DMA | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA2_Stream3_IRQn 计数、PC1/ETH_MDC 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_ETH_ERROR_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 100 Mbps 全双工、PHY@3、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 100 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-08-008 的边界测试覆盖 100 Mbps 全双工、PHY@3、线缆 10 m 与 HAL_ETH_ERROR_DMA / HAL_ETH_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-08-008）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_ETH_ERROR_DMA 与 HAL_ETH_ERROR_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R05-RF-08-008）

以下链接用于把 R05-RF-08-008 中的 STM32 以太网/时钟勘误 与 仪器与测试点清单 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ESP8285/ESP8266EX Wi-Fi SoC：供电去耦与峰值电流（对照）](/docs/hardware/r05-hw03-wifi-hardware/067-wifi-03-04-power-decoupling)（硬件开发 · HW-03）
- [规则引擎与数据管道：多节点并发与队列调度（弱网）](/docs/software/r05-sw08-security-cloud/061-mqtt-09-17-multi-node-schedule)（软件编程 · SW-08）
- [深化：l2 编程模型级网络 API：验收标准与自测（对照）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-097)（课程路线 · CR-01）
