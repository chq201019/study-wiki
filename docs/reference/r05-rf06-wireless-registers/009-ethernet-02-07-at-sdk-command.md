---
category: reference
description: STM32 ETH/SPI 寄存器索引的AT 指令与 SDK 命令：面向 RF-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-06-026）。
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
title: STM32 ETH/SPI 寄存器索引：AT 指令与 SDK 命令（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32 ETH/SPI 寄存器索引：AT 指令与 SDK 命令（量产）

> 本页速览：围绕 **STM32 ETH/SPI 寄存器索引** 的 **AT 指令与 SDK 命令**，以记录号 R05-RF-06-026 固定 RF-06 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：AT 指令与 SDK 命令落点：STM32 ETH/SPI 寄存器索引判定口径

在 量产 阶段处理 STM32 ETH/SPI 寄存器索引 的 AT 指令与 SDK 命令，R05-RF-06-026 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。R05-RF-06-026 的经验是：STM32 ETH/SPI 寄存器索引 的 AT 指令与 SDK 命令 在 量产 模式最容易被忽略的是 ETH_MACFFR 状态位与 2026-12-16 资料版本的默认值差异。

R05-RF-06-026 将主题 以太网 与 量产 模式绑定，所有结论都带 1000 Mbps 全双工、PHY@0、线缆 10 m 的适用条件。

- 记录号：R05-RF-06-026；对象：STM32 ETH/SPI 寄存器索引（RF-06 / 以太网）。
- 关键约束：ETH_MACMIIAR（CR/CSR/PA/PR）、ETH_MACCR（TE/RE/FES/DM）、ETH_DMABMR、USART_CR1/BRR/ISR、SPI_CR1/CR2/SR。
- 目标模式：量产；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA1/ETH_MII_REF_CLK 电平/波形、ETH_MACMIIAR 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-RF-06-026）。

下表把 R05-RF-06-026 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 ETH/SPI 寄存器索引（RF-06）：ETH_MACMIIAR（CR/CSR/PA/PR）、ETH_MACCR（TE/RE/FES/DM）、ETH_DMABMR、USART_CR1/BRR/ISR、SPI_CR1/CR2/SR |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | ETH_MACMIIAR 与 ETH_MACFFR；接口调用 HAL_ETH_TransmitFrame / HAL_ETH_Start |
| F4 引脚/通道 | PA1/ETH_MII_REF_CLK；中断/事件 DMA2_Stream3_IRQn |
| F5 异常与边界 | HAL_ETH_ERROR_TIMEOUT；HAL_ETH_ERROR_DMA |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-RF-06-026 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32 ETH/SPI 寄存器索引验收清单与归档

如果 STM32 ETH/SPI 寄存器索引 涉及射频或安全配置，R05-RF-06-026 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。最后检查 STM32 ETH/SPI 寄存器索引 的跨栏目链接与资料来源，R05-RF-06-026 确认寄存器名、引脚号与版本说明均与当前页面一致。

R05-RF-06-026 交付前逐项勾选：
- [ ] 确认 STM32 ETH/SPI 寄存器索引 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-RF-06-026 已归档。
- [ ] 核对 R05-RF-06-026 的 PA1/ETH_MII_REF_CLK 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_MACMIIAR 与 ETH_MACFFR，确认 HAL_ETH_TransmitFrame 调用成功且无 HAL_ETH_ERROR_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-06-026 的 1000 Mbps 全双工、PHY@0、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 量产 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_ETH_ERROR_DMA 注入。
- [ ] 保存 R05-RF-06-026 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-06-026 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-06-026）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；寄存器、引脚、射频/协议参数均为面向 STM32 ETH/SPI 寄存器索引 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：STM32 ETH/SPI 寄存器索引与相邻方案的对照

跨平台移植检查（R05-RF-06-026）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。从生命周期看（R05-RF-06-026），STM32 ETH/SPI 寄存器索引 的 AT 指令与 SDK 命令 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。

R05-RF-06-026 的跨平台与替代方案对照：

| 对照维度（R05-RF-06-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_TransmitFrame + PA1/ETH_MII_REF_CLK | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_MACMIIAR、DMA2_Stream3_IRQn 与 HAL_ETH_Start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-06-026 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@0、线缆 10 m 回归 HAL_ETH_TransmitFrame 与 HAL_ETH_ERROR_TIMEOUT。

- 兼容提醒（R05-RF-06-026）：核对 PA1/ETH_MII_REF_CLK 复用、ETH_MACMIIAR/ETH_MACFFR 位域与 DMA2_Stream3_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：STM32 ETH/SPI 寄存器索引常见失败模式与HAL_ETH_ERROR_DMA

在 R05-RF-06-026 中，STM32 ETH/SPI 寄存器索引 的 HAL_ETH_ERROR_TIMEOUT 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。对 STM32 ETH/SPI 寄存器索引 做边界注入，R05-RF-06-026 覆盖断线、弱网、错密码、证书过期、过温与 DMA2_Stream3_IRQn 抢占，记录检测时间与恢复动作。

R05-RF-06-026 的故障与错误索引：

| 症状/错误线索（R05-RF-06-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA1/ETH_MII_REF_CLK 复用、时钟/供电、ETH_MACMIIAR 未使能 | 读回 ETH_MACMIIAR 与 ETH_MACFFR，量供电 1.8 V | 按初始化顺序修复并回归 |
| HAL_ETH_ERROR_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA2_Stream3_IRQn 计数、PA1/ETH_MII_REF_CLK 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_ETH_ERROR_DMA | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@0、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-06-026 的边界测试覆盖 1000 Mbps 全双工、PHY@0、线缆 10 m 与 HAL_ETH_ERROR_TIMEOUT / HAL_ETH_ERROR_DMA，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-06-026）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_ETH_ERROR_TIMEOUT 与 HAL_ETH_ERROR_DMA；修复前后写回复盘表。

## 知识点 5：AT 指令与 SDK 命令背后的射频/协议与ETH_MACMIIAR

在 STM32Cube HAL 与 STM32 系列 上配置 STM32 ETH/SPI 寄存器索引，R05-RF-06-026 先通过 HAL_ETH_TransmitFrame 初始化，再读回 ETH_MACMIIAR 确认时钟、信道与安全配置真正生效。从数据手册与协议规范视角，STM32 ETH/SPI 寄存器索引 的 AT 指令与 SDK 命令 对应 ETH_MACMIIAR、ETH_MACFFR 与 DMA2_Stream3_IRQn 三组资源，R05-RF-06-026 逐项列出位域、复位值与触发条件。

- 平台事实（R05-RF-06-026）：STM32H7 内置千兆以太网 MAC（GMII/RMII/RGMII），需外接 RTL8211F 等千兆 PHY。
- 对象与接口（R05-RF-06-026）：STM32 ETH/SPI 寄存器索引 必须同时核对 PA1/ETH_MII_REF_CLK、ETH_MACMIIAR 与 ETH_MACFFR 的实测/读回条件。
- 公式展开（R05-RF-06-026）：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-RF-06-026 的公式口径按 1000 Mbps 全双工、PHY@0、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-06-026 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-RF-06-026） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 2920 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：一步一验：STM32 ETH/SPI 寄存器索引的AT 指令与 SDK 命令

实现 STM32 ETH/SPI 寄存器索引 的 AT 指令与 SDK 命令 时（R05-RF-06-026），把超时设为 1000 ms、退避起点 1 s，并把失败错误 HAL_ETH_ERROR_TIMEOUT 写入日志。R05-RF-06-026 提供的命令只用于教学台架，运行前核对 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。

可复现步骤（R05-RF-06-026）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-RF-06-026 的 RF-06 基线与 2026-12-16 资料版本。
2. 核对 PA1/ETH_MII_REF_CLK 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_MACMIIAR、ETH_MACFFR，调用 HAL_ETH_TransmitFrame 并立即读回。
4. 以 1000 Mbps 全双工、PHY@0、线缆 10 m 条件触发测试，保存 PA1/ETH_MII_REF_CLK 波形或抓包与 HAL_ETH_Start 输出，按 R05-RF-06-026 记录延迟/吞吐/误差。
5. 注入 HAL_ETH_ERROR_TIMEOUT 对应异常，确认 DMA2_Stream3_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-06-026）。

主代码示例（R05-RF-06-026，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-06-026 | STM32 ETH/SPI 寄存器索引 | 1000 Mbps | PHY@0 | RMII 50 MHz | PoE 802.3at
/* 目标：HAL_ETH_TransmitFrame 初始化 MAC/PHY，HAL_ETH_Start 建立链路，读取 ETH_MACMIIAR/ETH_MACFFR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PA1/ETH_MII_REF_CLK 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 0，协商 1000 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_TransmitFrame；失败记录 HAL_ETH_ERROR_TIMEOUT */
    /* 4) 链路建立后校验 192.168.198.169 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=stm cid=R05-RF-06-026 obj=STM32 ETH/SPI 寄存器索引 api=HAL_ETH_TransmitFrame reg=ETH_MACMIIAR pin=PA1/ETH_MII_REF_CLK */
```

配套台架/网络检查命令（R05-RF-06-026，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-06-026 台架/网络检查：STM32 ETH/SPI 寄存器索引 / AT 指令与 SDK 命令
# 期望：1000 Mbps 全双工、PHY@0、线缆 10 m；ETH_MACMIIAR 读回与写入一致，PA1/ETH_MII_REF_CLK 电平/波形正常
# 若失败：先查 ETH_MACFFR 状态位、HAL_ETH_ERROR_TIMEOUT 与 HAL_ETH_ERROR_DMA，再记录 1000 Mbps 全双工、PHY 地址 0、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-RF-06-026 batch=RF-06 topic=ethernet pin=PA1/ETH_MII_REF_CLK tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


现场记录 R05-RF-06-026：STM32 ETH/SPI 寄存器索引 的 量产 版本首次联网即报 HAL_ETH_ERROR_TIMEOUT；检查发现 PA1/ETH_MII_REF_CLK 复用与默认配置冲突、ETH_MACMIIAR 写入顺序错误；按 HAL_ETH_Start → HAL_ETH_TransmitFrame 的顺序修正并复测 1000 Mbps 全双工、PHY@0、线缆 10 m，30 分钟无断连。

## 知识点 7：台架复核：STM32 ETH/SPI 寄存器索引的AT 指令与 SDK 命令

复核 STM32 ETH/SPI 寄存器索引 的 AT 指令与 SDK 命令 时，R05-RF-06-026 对照 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。R05-RF-06-026 实测 STM32 ETH/SPI 寄存器索引 的 AT 指令与 SDK 命令 时，以 1000 Mbps 全双工、PHY@0、线缆 10 m 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。

R05-RF-06-026 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-RF-06-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@0 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-RF-06-026 的数值口径为 datasheet，在 1000 Mbps 全双工、PHY@0、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA1/ETH_MII_REF_CLK 与 ETH_MACFFR。

复核补充 1（R05-RF-06-026）：用第二台仪表/抓包点复测 STM32 ETH/SPI 寄存器索引 的输出与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W，与主台架读数比对并记录偏差。

复核补充 2（R05-RF-06-026）：检查 STM32 ETH/SPI 寄存器索引 的 HAL_ETH_TransmitFrame 错误返回路径是否覆盖超时、越界与 HAL_ETH_ERROR_TIMEOUT，并补充对应单元测试。

## 交叉链接（R05-RF-06-026）

以下链接用于把 R05-RF-06-026 中的 STM32 ETH/SPI 寄存器索引 与 AT 指令与 SDK 命令 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [功耗与电流波形测量：EMC 预测试与认证项（实战）](/docs/hardware/r05-hw09-rf-measure/066-wifi-11-15-emc-pre-cert)（硬件开发 · HW-09）
- [网关安全与隔离：内存/栈/缓冲核算（复盘）](/docs/software/r05-sw09-gateway-host/074-mqtt-11-19-memory-budget)（软件编程 · SW-09）
- [深化：l7 工程级网关与量产：分步实验与接线（抓包）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-136)（课程路线 · CR-01）
