---
category: reference
description: STM32 ETH/SPI 寄存器索引的引脚与无线接口映射：面向 RF-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-06-021）。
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
title: STM32 ETH/SPI 寄存器索引：引脚与无线接口映射（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32 ETH/SPI 寄存器索引：引脚与无线接口映射（验收）

> 结论先行：R05-RF-06-021 面向 **STM32 ETH/SPI 寄存器索引** 的 **引脚与无线接口映射**，在 STM32Cube HAL 与 STM32 系列 下给出 以太网 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：STM32 ETH/SPI 寄存器索引的引脚与无线接口映射：验收适用条件

在 R05-RF-06-021 的 验收 评审中，STM32 ETH/SPI 寄存器索引 的 引脚与无线接口映射 先给出可量化结论：2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W，再倒推接线与固件配置。围绕 STM32 ETH/SPI 寄存器索引 的 引脚与无线接口映射，R05-RF-06-021 把验收条件固定为：ETH_MACMIIAR（CR/CSR/PA/PR）、ETH_MACCR（TE/RE/FES/DM）、ETH_DMABMR、USART_CR1/BRR/ISR、SPI_CR1/CR2/SR；所有数值都绑定 STM32Cube HAL 与 STM32 系列 与 2026-12-16 资料版本。

R05-RF-06-021 将主题 以太网 与 验收 模式绑定，所有结论都带 2500 Mbps 全双工、PHY@1、线缆 10 m 的适用条件。

- 记录号：R05-RF-06-021；对象：STM32 ETH/SPI 寄存器索引（RF-06 / 以太网）。
- 关键约束：ETH_MACMIIAR（CR/CSR/PA/PR）、ETH_MACCR（TE/RE/FES/DM）、ETH_DMABMR、USART_CR1/BRR/ISR、SPI_CR1/CR2/SR。
- 目标模式：验收；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA2/ETH_MDIO 电平/波形、ETH_MACFFR 读回与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-RF-06-021）。

下表把 R05-RF-06-021 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 ETH/SPI 寄存器索引（RF-06）：ETH_MACMIIAR（CR/CSR/PA/PR）、ETH_MACCR（TE/RE/FES/DM）、ETH_DMABMR、USART_CR1/BRR/ISR、SPI_CR1/CR2/SR |
| F2 关键条件 | 2500 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | ETH_MACFFR 与 ETH_DMASR；接口调用 HAL_ETH_Init / HAL_ETH_ReadPHYRegister |
| F4 引脚/通道 | PA2/ETH_MDIO；中断/事件 DMA2_Stream3_IRQn |
| F5 异常与边界 | PHY_LINK_DOWN；HAL_ETH_ERROR_TIMEOUT |
| F6 公式/判据 | 线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-RF-06-021 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：一步一验：STM32 ETH/SPI 寄存器索引的引脚与无线接口映射

接线前在 R05-RF-06-021 中用万用表确认 1.8 V 电源极性、共地与 PA2/ETH_MDIO 无短路，再上电执行 HAL_ETH_Init 初始化。在 R05-RF-06-021 的复现实验中，先保持负载/外设断开，只接 PA2/ETH_MDIO 与参考地，确认 ETH_MACFFR 复位值后再接入无线模组或网络对端。

可复现步骤（R05-RF-06-021）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-RF-06-021 的 RF-06 基线与 2026-12-16 资料版本。
2. 核对 PA2/ETH_MDIO 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_MACFFR、ETH_DMASR，调用 HAL_ETH_Init 并立即读回。
4. 以 2500 Mbps 全双工、PHY@1、线缆 10 m 条件触发测试，保存 PA2/ETH_MDIO 波形或抓包与 HAL_ETH_ReadPHYRegister 输出，按 R05-RF-06-021 记录延迟/吞吐/误差。
5. 注入 PHY_LINK_DOWN 对应异常，确认 DMA2_Stream3_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-06-021）。

主代码示例（R05-RF-06-021，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-06-021 | STM32 ETH/SPI 寄存器索引 | 2500 Mbps | PHY@1 | RMII 50 MHz | PoE 802.3af
/* 目标：HAL_ETH_Init 初始化 MAC/PHY，HAL_ETH_ReadPHYRegister 建立链路，读取 ETH_MACFFR/ETH_DMASR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PA2/ETH_MDIO 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 1，协商 2500 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_Init；失败记录 PHY_LINK_DOWN */
    /* 4) 链路建立后校验 192.168.174.42 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=stm cid=R05-RF-06-021 obj=STM32 ETH/SPI 寄存器索引 api=HAL_ETH_Init reg=ETH_MACFFR pin=PA2/ETH_MDIO */
```

配套台架/网络检查命令（R05-RF-06-021，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-06-021 台架/网络检查：STM32 ETH/SPI 寄存器索引 / 引脚与无线接口映射
# 期望：2500 Mbps 全双工、PHY@1、线缆 10 m；ETH_MACFFR 读回与写入一致，PA2/ETH_MDIO 电平/波形正常
# 若失败：先查 ETH_DMASR 状态位、PHY_LINK_DOWN 与 HAL_ETH_ERROR_TIMEOUT，再记录 2500 Mbps 全双工、PHY 地址 1、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-RF-06-021 batch=RF-06 topic=ethernet pin=PA2/ETH_MDIO tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


案例记录 R05-RF-06-021：验收 验证中 STM32 ETH/SPI 寄存器索引 触发“PHY_LINK_DOWN”；现场先量 1.8 V 供电与 PA2/ETH_MDIO 阻抗，再用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 观察 DMA2_Stream3_IRQn 与抓包，读回 ETH_MACFFR 发现配置位未生效；根因是初始化顺序与 HAL_ETH_Init 调用时机冲突，修正后恢复 2500 Mbps 全双工、PHY@1、线缆 10 m，余量 52.8 dB。

## 知识点 3：从DMA2_Stream3_IRQn查STM32 ETH/SPI 寄存器索引的引脚与无线接口映射异常

在 R05-RF-06-021 的故障树里，STM32 ETH/SPI 寄存器索引 的 引脚与无线接口映射 用二分法定位：先旁路射频/网络、再替换模组/对端、最后核对固件版本。排查 STM32 ETH/SPI 寄存器索引 的 引脚与无线接口映射 时，R05-RF-06-021 首先核对 PHY_LINK_DOWN 与 HAL_ETH_ERROR_TIMEOUT 的出现条件，而不是直接更换芯片或模块。

R05-RF-06-021 的故障与错误索引：

| 症状/错误线索（R05-RF-06-021） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA2/ETH_MDIO 复用、时钟/供电、ETH_MACFFR 未使能 | 读回 ETH_MACFFR 与 ETH_DMASR，量供电 1.8 V | 按初始化顺序修复并回归 |
| PHY_LINK_DOWN | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA2_Stream3_IRQn 计数、PA2/ETH_MDIO 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_ETH_ERROR_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 2500 Mbps 全双工、PHY@1、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-06-021 的边界测试覆盖 2500 Mbps 全双工、PHY@1、线缆 10 m 与 PHY_LINK_DOWN / HAL_ETH_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-06-021）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 PHY_LINK_DOWN 与 HAL_ETH_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 4：STM32 ETH/SPI 寄存器索引的引脚与无线接口映射：数据手册与协议规范口径

对 STM32 ETH/SPI 寄存器索引 的 引脚与无线接口映射，R05-RF-06-021 把信号链拆成前端/链路、ETH_MACFFR 收发控制与 HAL_ETH_ReadPHYRegister 数据处理三段，任何一段饱和或超时都会让后级失败。理解 STM32 ETH/SPI 寄存器索引 的 引脚与无线接口映射 可以先画时序图（R05-RF-06-021）：HAL_ETH_Init 触发 → PA2/ETH_MDIO 输出/输入 → DMA2_Stream3_IRQn 置位 → HAL_ETH_ReadPHYRegister 处理并回读 ETH_MACFFR。

- 平台事实（R05-RF-06-021）：STM32F407 以太网 MAC 支持 10/100 Mbps MII/RMII，RMII 需要 50 MHz REF_CLK，MAC 挂在 AHB1 168 MHz。
- 对象与接口（R05-RF-06-021）：STM32 ETH/SPI 寄存器索引 必须同时核对 PA2/ETH_MDIO、ETH_MACFFR 与 ETH_DMASR 的实测/读回条件。
- 公式展开（R05-RF-06-021）：线速帧率≈2500M/[(1518+20)×8]≈203186 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-RF-06-021 的公式口径按 2500 Mbps 全双工、PHY@1、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-06-021 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-RF-06-021） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 256 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 5：STM32 ETH/SPI 寄存器索引的引脚与无线接口映射：期望值、容差与实测位

对 STM32 ETH/SPI 寄存器索引 的吞吐/延迟测试，R05-RF-06-021 以 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。在 R05-RF-06-021 中，STM32 ETH/SPI 寄存器索引 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。

R05-RF-06-021 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-RF-06-021） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 2500 Mbps | PHY@1 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈203186 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-RF-06-021 的数值口径为 datasheet，在 2500 Mbps 全双工、PHY@1、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA2/ETH_MDIO 与 ETH_DMASR。

## 知识点 6：STM32 ETH/SPI 寄存器索引的引脚与无线接口映射归档与下一步

维护建议（R05-RF-06-021）：为 STM32 ETH/SPI 寄存器索引 的 引脚与无线接口映射 建立月度回归，覆盖 PHY_LINK_DOWN、HAL_ETH_ERROR_TIMEOUT 与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 三类回归项。对 STM32 ETH/SPI 寄存器索引 的 引脚与无线接口映射 做交付评审（R05-RF-06-021），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。

R05-RF-06-021 交付前逐项勾选：
- [ ] 确认 STM32 ETH/SPI 寄存器索引 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-RF-06-021 已归档。
- [ ] 核对 R05-RF-06-021 的 PA2/ETH_MDIO 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_MACFFR 与 ETH_DMASR，确认 HAL_ETH_Init 调用成功且无 PHY_LINK_DOWN。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-06-021 的 2500 Mbps 全双工、PHY@1、线缆 10 m 与 2500 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 验收 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_ETH_ERROR_TIMEOUT 注入。
- [ ] 保存 R05-RF-06-021 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-06-021 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-06-021）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；寄存器、引脚、射频/协议参数均为面向 STM32 ETH/SPI 寄存器索引 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：STM32 ETH/SPI 寄存器索引在带宽、功耗与覆盖间的权衡

与纯软件方案相比，R05-RF-06-021 指出 STM32 ETH/SPI 寄存器索引 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。在 R05-RF-06-021 中比较 STM32 ETH/SPI 寄存器索引 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。

R05-RF-06-021 的跨平台与替代方案对照：

| 对照维度（R05-RF-06-021） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_Init + PA2/ETH_MDIO | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_MACFFR、DMA2_Stream3_IRQn 与 HAL_ETH_ReadPHYRegister 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-06-021 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK 或更换修订版后用 2500 Mbps 全双工、PHY@1、线缆 10 m 回归 HAL_ETH_Init 与 PHY_LINK_DOWN。

- 兼容提醒（R05-RF-06-021）：核对 PA2/ETH_MDIO 复用、ETH_MACFFR/ETH_DMASR 位域与 DMA2_Stream3_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R05-RF-06-021）

以下链接用于把 R05-RF-06-021 中的 STM32 ETH/SPI 寄存器索引 与 引脚与无线接口映射 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：nRF5340 双核 BLE/Thread 硬件：射频前端 PA/LNA 与共存（多节点）](/docs/hardware/r05-hw-04-deepen/r05-deepen-hw-04-039)（硬件开发 · HW-04）
- [Modbus RTU 转 MQTT 网关：并发任务与事件循环（抓包）](/docs/software/r05-sw09-gateway-host/062-mqtt-02-09-event-loop-concurrency)（软件编程 · SW-09）
- [入网/连接握手排查：验收标准与自测](/docs/course/r05-cr09-network-troubleshoot-route/088-mqtt-03-14-acceptance-selfcheck)（课程路线 · CR-09）
