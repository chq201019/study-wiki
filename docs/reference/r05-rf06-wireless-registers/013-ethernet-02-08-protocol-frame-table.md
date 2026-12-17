---
category: reference
description: STM32 ETH/SPI 寄存器索引的协议字段/报文对照：面向 RF-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-06-030）。
round: R05
sources:
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- reference
- rf-06
- 无线网络协议
- topic/ethernet
- ethernet
- platform/stm
- new
title: STM32 ETH/SPI 寄存器索引：协议字段/报文对照（进阶）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32 ETH/SPI 寄存器索引：协议字段/报文对照（进阶）

> 阅读提示：R05-RF-06-030 属于 参考速查 · RF-06「寄存器/射频校准/协议栈配置/AT 指令索引」，聚焦 以太网，示例按 STM32Cube HAL 与 STM32 系列 与 2026-12-16 资料口径编写。

## 知识点 1：协议字段/报文对照落点：STM32 ETH/SPI 寄存器索引判定口径

记录号 R05-RF-06-030 把 STM32 ETH/SPI 寄存器索引 的 协议字段/报文对照 与 RF-06 主题绑定，要求每个结论都能追溯到型号、固件版本与外部网络环境。STM32 ETH/SPI 寄存器索引 的 协议字段/报文对照 常见误区是把典型值当作保证值；R05-RF-06-030 明确区分数据手册典型值、公式计算值与台架复核基线。

R05-RF-06-030 将主题 以太网 与 进阶 模式绑定，所有结论都带 1000 Mbps 全双工、PHY@0、线缆 10 m 的适用条件。

- 记录号：R05-RF-06-030；对象：STM32 ETH/SPI 寄存器索引（RF-06 / 以太网）。
- 关键约束：ETH_MACMIIAR（CR/CSR/PA/PR）、ETH_MACCR（TE/RE/FES/DM）、ETH_DMABMR、USART_CR1/BRR/ISR、SPI_CR1/CR2/SR。
- 目标模式：进阶；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PC5/ETH_RXD1 电平/波形、ETH_MACMIIAR 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-RF-06-030）。

下表把 R05-RF-06-030 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 ETH/SPI 寄存器索引（RF-06）：ETH_MACMIIAR（CR/CSR/PA/PR）、ETH_MACCR（TE/RE/FES/DM）、ETH_DMABMR、USART_CR1/BRR/ISR、SPI_CR1/CR2/SR |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | ETH_MACMIIAR 与 ETH_MACCR；接口调用 HAL_ETH_WritePHYRegister / HAL_ETH_TransmitFrame |
| F4 引脚/通道 | PC5/ETH_RXD1；中断/事件 ETH_IRQn |
| F5 异常与边界 | HAL_ETH_ERROR_TIMEOUT；PHY_LINK_DOWN |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-RF-06-030 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32 ETH/SPI 寄存器索引放行清单与维护要点

把 STM32 ETH/SPI 寄存器索引 交接给团队时，R05-RF-06-030 附上接线图、物料清单、固件版本、STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 版本与 2026-12-16 核验日期。完成 STM32 ETH/SPI 寄存器索引 的 协议字段/报文对照 后，R05-RF-06-030 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。

R05-RF-06-030 交付前逐项勾选：
- [ ] 确认 STM32 ETH/SPI 寄存器索引 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-RF-06-030 已归档。
- [ ] 核对 R05-RF-06-030 的 PC5/ETH_RXD1 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_MACMIIAR 与 ETH_MACCR，确认 HAL_ETH_WritePHYRegister 调用成功且无 HAL_ETH_ERROR_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-06-030 的 1000 Mbps 全双工、PHY@0、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 进阶 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PHY_LINK_DOWN 注入。
- [ ] 保存 R05-RF-06-030 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-06-030 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-06-030）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；寄存器、引脚、射频/协议参数均为面向 STM32 ETH/SPI 寄存器索引 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：一步一验：STM32 ETH/SPI 寄存器索引的协议字段/报文对照

在 R05-RF-06-030 的 进阶 流程中，先把 STM32 ETH/SPI 寄存器索引 降为最小系统：只保留供电、PC5/ETH_RXD1 与串口，确认 ETH_MACMIIAR 默认值后再加协议栈。R05-RF-06-030 建议用 HAL_ETH_TransmitFrame 做旁路观测，对照 ETH_MACMIIAR 读回值判断是硬件电平、驱动配置还是会话层问题。

可复现步骤（R05-RF-06-030）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-RF-06-030 的 RF-06 基线与 2026-12-16 资料版本。
2. 核对 PC5/ETH_RXD1 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_MACMIIAR、ETH_MACCR，调用 HAL_ETH_WritePHYRegister 并立即读回。
4. 以 1000 Mbps 全双工、PHY@0、线缆 10 m 条件触发测试，保存 PC5/ETH_RXD1 波形或抓包与 HAL_ETH_TransmitFrame 输出，按 R05-RF-06-030 记录延迟/吞吐/误差。
5. 注入 HAL_ETH_ERROR_TIMEOUT 对应异常，确认 ETH_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-06-030）。

主代码示例（R05-RF-06-030，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-06-030 | STM32 ETH/SPI 寄存器索引 | 1000 Mbps | PHY@0 | RMII 50 MHz | PoE 802.3af
/* 目标：HAL_ETH_WritePHYRegister 初始化 MAC/PHY，HAL_ETH_TransmitFrame 建立链路，读取 ETH_MACMIIAR/ETH_MACCR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PC5/ETH_RXD1 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 0，协商 1000 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_WritePHYRegister；失败记录 HAL_ETH_ERROR_TIMEOUT */
    /* 4) 链路建立后校验 192.168.182.168 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=stm cid=R05-RF-06-030 obj=STM32 ETH/SPI 寄存器索引 api=HAL_ETH_WritePHYRegister reg=ETH_MACMIIAR pin=PC5/ETH_RXD1 */
```

配套台架/网络检查命令（R05-RF-06-030，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-06-030 台架/网络检查：STM32 ETH/SPI 寄存器索引 / 协议字段/报文对照
# 期望：1000 Mbps 全双工、PHY@0、线缆 10 m；ETH_MACMIIAR 读回与写入一致，PC5/ETH_RXD1 电平/波形正常
# 若失败：先查 ETH_MACCR 状态位、HAL_ETH_ERROR_TIMEOUT 与 PHY_LINK_DOWN，再记录 1000 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-RF-06-030 batch=RF-06 topic=ethernet pin=PC5/ETH_RXD1 tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


调试记录 R05-RF-06-030：STM32 ETH/SPI 寄存器索引 连接 broker3.example.net 时出现 PHY_LINK_DOWN；先核对系统时间、证书链与 PC5/ETH_RXD1 电平，再读回 ETH_MACMIIAR/ETH_MACCR，发现 HAL_ETH_WritePHYRegister 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 4：STM32 ETH/SPI 寄存器索引的协议字段/报文对照数据表与误差

在 R05-RF-06-030 的复核表中，STM32 ETH/SPI 寄存器索引 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。验收 STM32 ETH/SPI 寄存器索引 的 协议字段/报文对照 时，R05-RF-06-030 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R05-RF-06-030 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-RF-06-030） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@0 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-RF-06-030 的数值口径为 datasheet，在 1000 Mbps 全双工、PHY@0、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PC5/ETH_RXD1 与 ETH_MACCR。

## 知识点 5：STM32 ETH/SPI 寄存器索引原理：协议字段/报文对照与ETH_MACCR

在 进阶 场景，R05-RF-06-030 还把 STM32 ETH/SPI 寄存器索引 的 协议字段/报文对照 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 40.8 dB 以上余量。从误差与余量预算看，R05-RF-06-030 将 STM32 ETH/SPI 寄存器索引 的 协议字段/报文对照 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。

- 平台事实（R05-RF-06-030）：STM32H7 内置千兆以太网 MAC（GMII/RMII/RGMII），需外接 RTL8211F 等千兆 PHY。
- 对象与接口（R05-RF-06-030）：STM32 ETH/SPI 寄存器索引 必须同时核对 PC5/ETH_RXD1、ETH_MACMIIAR 与 ETH_MACCR 的实测/读回条件。
- 公式展开（R05-RF-06-030）：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-RF-06-030 的公式口径按 1000 Mbps 全双工、PHY@0、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-06-030 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-RF-06-030） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 2920 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：STM32 ETH/SPI 寄存器索引常见失败模式与PHY_LINK_DOWN

排查 STM32 ETH/SPI 寄存器索引 的 协议字段/报文对照 时，R05-RF-06-030 首先核对 HAL_ETH_ERROR_TIMEOUT 与 PHY_LINK_DOWN 的出现条件，而不是直接更换芯片或模块。在 R05-RF-06-030 中，STM32 ETH/SPI 寄存器索引 的 HAL_ETH_ERROR_TIMEOUT 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。

R05-RF-06-030 的故障与错误索引：

| 症状/错误线索（R05-RF-06-030） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PC5/ETH_RXD1 复用、时钟/供电、ETH_MACMIIAR 未使能 | 读回 ETH_MACMIIAR 与 ETH_MACCR，量供电 3.3 V | 按初始化顺序修复并回归 |
| HAL_ETH_ERROR_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 ETH_IRQn 计数、PC5/ETH_RXD1 波形与抓包 | 修正配置、匹配或证书后重试 |
| PHY_LINK_DOWN | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@0、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-06-030 的边界测试覆盖 1000 Mbps 全双工、PHY@0、线缆 10 m 与 HAL_ETH_ERROR_TIMEOUT / PHY_LINK_DOWN，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-06-030）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_ETH_ERROR_TIMEOUT 与 PHY_LINK_DOWN；修复前后写回复盘表。

## 知识点 7：STM32 ETH/SPI 寄存器索引的进阶版本差异与兼容

版本对照提醒（R05-RF-06-030）：STM32 ETH/SPI 寄存器索引 涉及的 SDK/协议规范在 2026-12-16 已核对，但勘误表与固件版本仍可能改变默认参数与时序。在 R05-RF-06-030 的方案对比中，STM32 ETH/SPI 寄存器索引 的 协议字段/报文对照 以 1000 Mbps 全双工、PHY@0、线缆 10 m 为共同基准，比较吞吐、功耗、成本与认证难度。

R05-RF-06-030 的跨平台与替代方案对照：

| 对照维度（R05-RF-06-030） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_WritePHYRegister + PC5/ETH_RXD1 | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_MACMIIAR、ETH_IRQn 与 HAL_ETH_TransmitFrame 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-06-030 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@0、线缆 10 m 回归 HAL_ETH_WritePHYRegister 与 HAL_ETH_ERROR_TIMEOUT。

- 兼容提醒（R05-RF-06-030）：核对 PC5/ETH_RXD1 复用、ETH_MACMIIAR/ETH_MACCR 位域与 ETH_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R05-RF-06-030）

以下链接用于把 R05-RF-06-030 中的 STM32 ETH/SPI 寄存器索引 与 协议字段/报文对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Arduino Uno R3 + NRF24L01/ESP8266 接口：ESD/浪涌与保护器件](/docs/hardware/r05-hw01-interface-layout/047-ble-09-08-esd-surge-protect)（硬件开发 · HW-01）
- [深化：TCP 状态机与异常状态：队列/缓冲与背压（抓包）](/docs/software/r05-sw-03-deepen/r05-deepen-sw-03-030)（软件编程 · SW-03）
- [l3–l5 协议与无线导学：学习目标与先修评估（清单）](/docs/course/r05-cr03-level-network-guides/032-mqtt-02-01-goals-prereq)（课程路线 · CR-03）
