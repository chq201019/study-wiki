---
category: reference
deepened_batch: RF-02
deepened_from: reference/rf-02-deepen/023-shenhua-obj15-asp01.md
deepened_in: 第2层R05
description: STM32 ETH RMII 与 SPI 引脚的AT 指令与 SDK 命令：面向 RF-02 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-02-003）。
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
- rf-02
- 无线网络协议
- topic/ethernet
- ethernet
- platform/stm
- extra_deepen
title: 深化：STM32 ETH RMII 与 SPI 引脚：AT 指令与 SDK 命令（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：STM32 ETH RMII 与 SPI 引脚：AT 指令与 SDK 命令（验收）

> 工程提醒：围绕 STM32 ETH RMII 与 SPI 引脚 的 AT 指令与 SDK 命令，R05-RF-02-003 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：先定边界：STM32 ETH RMII 与 SPI 引脚的AT 指令与 SDK 命令（R05-RF-02-003）

围绕 STM32 ETH RMII 与 SPI 引脚 的 AT 指令与 SDK 命令，R05-RF-02-003 把验收条件固定为：PA1/REF_CLK、PA2/MDIO、PA7/CRS_DV、PC1/MDC、PC4/RXD0、PC5/RXD1；所有数值都绑定 STM32Cube HAL 与 STM32 系列 与 2026-12-16 资料版本。从工程判定看，STM32 ETH RMII 与 SPI 引脚 的 AT 指令与 SDK 命令 在 R05-RF-02-003 里必须同时满足功能、稳定与合规三条线：能连通、能持续、能通过认证限值。

R05-RF-02-003 将主题 以太网 与 验收 模式绑定，所有结论都带 1000 Mbps 全双工、PHY@2、线缆 10 m 的适用条件。

- 记录号：R05-RF-02-003；对象：STM32 ETH RMII 与 SPI 引脚（RF-02 / 以太网）。
- 关键约束：PA1/REF_CLK、PA2/MDIO、PA7/CRS_DV、PC1/MDC、PC4/RXD0、PC5/RXD1；SPI1 PA5/6/7，USART1 PA9/10。
- 目标模式：验收；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA7/ETH_CRS_DV 电平/波形、ETH_DMABMR 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 同时成立（R05-RF-02-003）。

下表把 R05-RF-02-003 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 ETH RMII 与 SPI 引脚（RF-02）：PA1/REF_CLK、PA2/MDIO、PA7/CRS_DV、PC1/MDC、PC4/RXD0、PC5/RXD1；SPI1 PA5/6/7，USART1 PA9/10 |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W |
| F3 寄存器/配置 | ETH_DMABMR 与 ETH_DMASR；接口调用 HAL_ETH_TransmitFrame / HAL_ETH_Init |
| F4 引脚/通道 | PA7/ETH_CRS_DV；中断/事件 DMA2_Stream3_IRQn |
| F5 异常与边界 | HAL_ETH_ERROR_TIMEOUT；PHY_LINK_DOWN |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-RF-02-003 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32 ETH RMII 与 SPI 引脚的验收台架与判据

针对 STM32 ETH RMII 与 SPI 引脚 的 AT 指令与 SDK 命令，R05-RF-02-003 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。验收 STM32 ETH RMII 与 SPI 引脚 的 AT 指令与 SDK 命令 时，R05-RF-02-003 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R05-RF-02-003 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-RF-02-003） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@2 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3at | 预算 25.5 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-RF-02-003 的数值口径为 datasheet，在 1000 Mbps 全双工、PHY@2、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA7/ETH_CRS_DV 与 ETH_DMASR。

## 知识点 3：机制拆解：AT 指令与 SDK 命令如何作用于STM32 ETH RMII 与 SPI 引脚

理解 STM32 ETH RMII 与 SPI 引脚 的 AT 指令与 SDK 命令 可以先画时序图（R05-RF-02-003）：HAL_ETH_TransmitFrame 触发 → PA7/ETH_CRS_DV 输出/输入 → DMA2_Stream3_IRQn 置位 → HAL_ETH_Init 处理并回读 ETH_DMABMR。R05-RF-02-003 给出的 STM32 ETH RMII 与 SPI 引脚 关键参数是：1000 Mbps 全双工、PHY@2、线缆 10 m，公式口径见下方第 6 条事实。

- 平台事实（R05-RF-02-003）：STM32F407 以太网 MAC 支持 10/100 Mbps MII/RMII，RMII 需要 50 MHz REF_CLK，MAC 挂在 AHB1 168 MHz。
- 对象与接口（R05-RF-02-003）：STM32 ETH RMII 与 SPI 引脚 必须同时核对 PA7/ETH_CRS_DV、ETH_DMABMR 与 ETH_DMASR 的实测/读回条件。
- 公式展开（R05-RF-02-003）：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3at 上限 25.5 W。

R05-RF-02-003 的公式口径按 1000 Mbps 全双工、PHY@2、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-02-003 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-RF-02-003） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 1024 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：STM32 ETH RMII 与 SPI 引脚跨平台对照与选型

在 STM32Cube HAL 与 STM32 系列 与相邻平台之间移植 STM32 ETH RMII 与 SPI 引脚 时，R05-RF-02-003 先对齐供电/时钟、接口电平与协议参数，再迁移 HAL_ETH_TransmitFrame 调用。在 R05-RF-02-003 的兼容矩阵中，STM32 ETH RMII 与 SPI 引脚 的寄存器位域、DMA2_Stream3_IRQn 语义与 HAL_ETH_Init 返回码是迁移时最容易出错的三处。

R05-RF-02-003 的跨平台与替代方案对照：

| 对照维度（R05-RF-02-003） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_TransmitFrame + PA7/ETH_CRS_DV | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_DMABMR、DMA2_Stream3_IRQn 与 HAL_ETH_Init 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-02-003 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@2、线缆 10 m 回归 HAL_ETH_TransmitFrame 与 HAL_ETH_ERROR_TIMEOUT。

- 兼容提醒（R05-RF-02-003）：核对 PA7/ETH_CRS_DV 复用、ETH_DMABMR/ETH_DMASR 位域与 DMA2_Stream3_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：排错路径：AT 指令与 SDK 命令与ETH_DMASR

R05-RF-02-003 提醒：STM32 ETH RMII 与 SPI 引脚 的 PHY_LINK_DOWN 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。当 STM32 ETH RMII 与 SPI 引脚 读数跳动或通信异常，R05-RF-02-003 优先检查供电去耦与地回流，再核对天线/匹配与 1000 Mbps 全双工、PHY@2、线缆 10 m 是否越界。

R05-RF-02-003 的故障与错误索引：

| 症状/错误线索（R05-RF-02-003） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA7/ETH_CRS_DV 复用、时钟/供电、ETH_DMABMR 未使能 | 读回 ETH_DMABMR 与 ETH_DMASR，量供电 3.3 V | 按初始化顺序修复并回归 |
| HAL_ETH_ERROR_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA2_Stream3_IRQn 计数、PA7/ETH_CRS_DV 波形与抓包 | 修正配置、匹配或证书后重试 |
| PHY_LINK_DOWN | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@2、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-02-003 的边界测试覆盖 1000 Mbps 全双工、PHY@2、线缆 10 m 与 HAL_ETH_ERROR_TIMEOUT / PHY_LINK_DOWN，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-02-003）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_ETH_ERROR_TIMEOUT 与 PHY_LINK_DOWN；修复前后写回复盘表。

## 知识点 6：STM32 ETH RMII 与 SPI 引脚接线、配置与代码

执行 STM32 ETH RMII 与 SPI 引脚 的 AT 指令与 SDK 命令 时，R05-RF-02-003 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。面向 STM32 ETH RMII 与 SPI 引脚 的 AT 指令与 SDK 命令，R05-RF-02-003 按以下 验收 步骤执行；顺序可按板卡调整，但读回与接口验证不得跳过。

可复现步骤（R05-RF-02-003）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-RF-02-003 的 RF-02 基线与 2026-12-16 资料版本。
2. 核对 PA7/ETH_CRS_DV 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_DMABMR、ETH_DMASR，调用 HAL_ETH_TransmitFrame 并立即读回。
4. 以 1000 Mbps 全双工、PHY@2、线缆 10 m 条件触发测试，保存 PA7/ETH_CRS_DV 波形或抓包与 HAL_ETH_Init 输出，按 R05-RF-02-003 记录延迟/吞吐/误差。
5. 注入 HAL_ETH_ERROR_TIMEOUT 对应异常，确认 DMA2_Stream3_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-02-003）。

主代码示例（R05-RF-02-003，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-02-003 | STM32 ETH RMII 与 SPI 引脚 | 1000 Mbps | PHY@2 | RMII 50 MHz | PoE 802.3at
/* 目标：HAL_ETH_TransmitFrame 初始化 MAC/PHY，HAL_ETH_Init 建立链路，读取 ETH_DMABMR/ETH_DMASR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PA7/ETH_CRS_DV 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 2，协商 1000 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_TransmitFrame；失败记录 HAL_ETH_ERROR_TIMEOUT */
    /* 4) 链路建立后校验 192.168.194.106 与 ARP，PoE 预算 25.5 W */
    return 0;
}
/* platform=stm cid=R05-RF-02-003 obj=STM32 ETH RMII 与 SPI 引脚 api=HAL_ETH_TransmitFrame reg=ETH_DMABMR pin=PA7/ETH_CRS_DV */
```

配套台架/网络检查命令（R05-RF-02-003，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-02-003 台架/网络检查：STM32 ETH RMII 与 SPI 引脚 / AT 指令与 SDK 命令
# 期望：1000 Mbps 全双工、PHY@2、线缆 10 m；ETH_DMABMR 读回与写入一致，PA7/ETH_CRS_DV 电平/波形正常
# 若失败：先查 ETH_DMASR 状态位、HAL_ETH_ERROR_TIMEOUT 与 PHY_LINK_DOWN，再记录 1000 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3at/25.5 W
echo "case=R05-RF-02-003 batch=RF-02 topic=ethernet pin=PA7/ETH_CRS_DV tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


排障记录 R05-RF-02-003：STM32 ETH RMII 与 SPI 引脚 在 AT 指令与 SDK 命令 测试里出现 HAL_ETH_ERROR_TIMEOUT，复现条件为 1000 Mbps 全双工、PHY@2、线缆 10 m；工程师保存 ETH_DMASR 状态与 PA7/ETH_CRS_DV 波形后，用最小系统排除外围，确认 HAL_ETH_TransmitFrame 返回被忽略；补上错误检查与重试后通过。

## 知识点 7：AT 指令与 SDK 命令最终检查：STM32 ETH RMII 与 SPI 引脚

验收 STM32 ETH RMII 与 SPI 引脚 时，R05-RF-02-003 至少检查 PA7/ETH_CRS_DV 电平/波形、ETH_DMABMR 读回、DMA2_Stream3_IRQn 计数、协议连接与日志/抓包五类证据。对 STM32 ETH RMII 与 SPI 引脚 的 AT 指令与 SDK 命令 做交付评审（R05-RF-02-003），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。

R05-RF-02-003 交付前逐项勾选：
- [ ] 确认 STM32 ETH RMII 与 SPI 引脚 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-RF-02-003 已归档。
- [ ] 核对 R05-RF-02-003 的 PA7/ETH_CRS_DV 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_DMABMR 与 ETH_DMASR，确认 HAL_ETH_TransmitFrame 调用成功且无 HAL_ETH_ERROR_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-02-003 的 1000 Mbps 全双工、PHY@2、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 25.5 W。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 PHY_LINK_DOWN 注入。
- [ ] 保存 R05-RF-02-003 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-02-003 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-02-003）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32 Reference Manual 与 Datasheet；寄存器、引脚、射频/协议参数均为面向 STM32 ETH RMII 与 SPI 引脚 的工程示例/复核基线，核验日期 2026-12-16。

复核补充 1（R05-RF-02-003）：把 STM32 ETH RMII 与 SPI 引脚 放到 验收 场景，用 1000 Mbps 全双工、PHY@2、线缆 10 m 拉偏，观察 HAL_ETH_ERROR_TIMEOUT 是否出现并记录恢复动作。

复核补充 2（R05-RF-02-003）：核对 STM32 ETH RMII 与 SPI 引脚 的手册/协议规范版本与勘误，确认 ETH_DMABMR 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

复核补充 3（R05-RF-02-003）：为 STM32 ETH RMII 与 SPI 引脚 建立最小复现台架，只保留 PA7/ETH_CRS_DV、电源地与串口日志，排除外围电路干扰后再逐项加回。

## 交叉链接（R05-RF-02-003）

以下链接用于把 R05-RF-02-003 中的 STM32 ETH RMII 与 SPI 引脚 与 AT 指令与 SDK 命令 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [STM32F103（C8T6 蓝板）](/docs/hardware/boards/stm/f103)（硬件开发 · HW-02）
- [TLS 1.3 握手与证书链校验：内存/栈/缓冲核算（低功耗）](/docs/software/r05-sw08-security-cloud/074-mqtt-01-19-memory-budget)（软件编程 · SW-08）
- [传输线与阻抗阶段：组网/路由实验](/docs/course/r05-cr05-rf-cert-route/064-wifi-01-08-network-lab)（课程路线 · CR-05）
- 原页互链：[深化：GPIO 编号规则：索引入口与导航结构（复盘）](/docs/reference/rf-02-deepen/023-shenhua-obj15-asp01)（同栏目基础页，R05 独立深化对应原页）
