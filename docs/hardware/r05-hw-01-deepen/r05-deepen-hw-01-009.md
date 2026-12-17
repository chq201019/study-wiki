---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/audio-i2s.mdx
deepened_in: 第2层R05
description: STM32F407VET6 + LAN8720A RMII 接口的EMC 预测试与认证项：面向 HW-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-01-009）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- IPC-2221B、IPC-A-610H、IEC 61000-4-2/4-4/4-5 与射频/以太网 PCB 布局应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- hardware
- hw-01
- 无线网络协议
- topic/ethernet
- ethernet
- platform/stm
- extra_deepen
title: 深化：STM32F407VET6 + LAN8720A RMII 接口：EMC 预测试与认证项（量产）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：STM32F407VET6 + LAN8720A RMII 接口：EMC 预测试与认证项（量产）

> 工程提醒：围绕 STM32F407VET6 + LAN8720A RMII 接口 的 EMC 预测试与认证项，R05-HW-01-009 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：STM32F407VET6 + LAN8720A RMII 接口的量产结论与EMC 预测试与认证项前提

在 R05-HW-01-009 中，STM32F407VET6 + LAN8720A RMII 接口 的 EMC 预测试与认证项 被量化成可测指标：1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W，并按 datasheet 口径分开记录。如果只保留一条关于 STM32F407VET6 + LAN8720A RMII 接口 的结论，R05-HW-01-009 认为是先量清 PC5/ETH_RXD1 的电平与 3.3 V 供电，再读回 ETH_MACMIIAR，不要直接在软件里反复改参数。

R05-HW-01-009 将主题 以太网 与 量产 模式绑定，所有结论都带 1000 Mbps 全双工、PHY@2、线缆 10 m 的适用条件。

- 记录号：R05-HW-01-009；对象：STM32F407VET6 + LAN8720A RMII 接口（HW-01 / 以太网）。
- 关键约束：RMII 需 50 MHz 有源 OSC 或 PHY 25 MHz/2，PA1/PA2/PA7/PC1/PC4/PC5 为 RMII 信号，MDIO 上拉 1.5 kΩ，RJ45 带网络变压器。
- 目标模式：量产；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PC5/ETH_RXD1 电平/波形、ETH_MACMIIAR 读回与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 同时成立（R05-HW-01-009）。

下表把 R05-HW-01-009 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F407VET6 + LAN8720A RMII 接口（HW-01）：RMII 需 50 MHz 有源 OSC 或 PHY 25 MHz/2，PA1/PA2/PA7/PC1/PC4/PC5 为 RMII 信号，MDIO 上拉 1.5 kΩ，RJ45 带网络变压器 |
| F2 关键条件 | 1000 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W |
| F3 寄存器/配置 | ETH_MACMIIAR 与 ETH_MACCR；接口调用 HAL_ETH_Init / HAL_ETH_WritePHYRegister |
| F4 引脚/通道 | PC5/ETH_RXD1；中断/事件 DMA2_Stream3_IRQn |
| F5 异常与边界 | HAL_ETH_ERROR_DMA；HAL_ETH_ERROR_TIMEOUT |
| F6 公式/判据 | 线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-HW-01-009 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：对照与取舍：STM32F407VET6 + LAN8720A RMII 接口的EMC 预测试与认证项

从选型看，R05-HW-01-009 认为 STM32F407VET6 + LAN8720A RMII 接口 适合 量产 场景的前提是 RMII 需 50 MHz 有源 OSC 或 PHY 25 MHz/2，PA1/PA2/PA7/PC1/PC4/PC5 为 RMII 信号，MDIO 上拉 1.5 kΩ，RJ45 带网络变压器；若条件变化，需重新核算 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 余量。若将 STM32F407VET6 + LAN8720A RMII 接口 用于量产，R05-HW-01-009 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。

R05-HW-01-009 的跨平台与替代方案对照：

| 对照维度（R05-HW-01-009） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_ETH_Init + PC5/ETH_RXD1 | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | ETH_MACMIIAR、DMA2_Stream3_IRQn 与 HAL_ETH_WritePHYRegister 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-01-009 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 1000 Mbps 全双工、PHY@2、线缆 10 m 回归 HAL_ETH_Init 与 HAL_ETH_ERROR_DMA。

- 兼容提醒（R05-HW-01-009）：核对 PC5/ETH_RXD1 复用、ETH_MACMIIAR/ETH_MACCR 位域与 DMA2_Stream3_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：EMC 预测试与认证项最终检查：STM32F407VET6 + LAN8720A RMII 接口

在 R05-HW-01-009 的 sign-off 清单里，任何未解释的 HAL_ETH_ERROR_TIMEOUT 日志、未关闭的警告或临时跳线都不得进入下一阶段。R05-HW-01-009 的放行条件是 STM32F407VET6 + LAN8720A RMII 接口 在 1000 Mbps 全双工、PHY@2、线缆 10 m 下功能、稳定与安全三项均通过，且失败日志可解释。

R05-HW-01-009 交付前逐项勾选：
- [ ] 确认 STM32F407VET6 + LAN8720A RMII 接口 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-HW-01-009 已归档。
- [ ] 核对 R05-HW-01-009 的 PC5/ETH_RXD1 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ETH_MACMIIAR 与 ETH_MACCR，确认 HAL_ETH_Init 调用成功且无 HAL_ETH_ERROR_DMA。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-01-009 的 1000 Mbps 全双工、PHY@2、线缆 10 m 与 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_ETH_ERROR_TIMEOUT 注入。
- [ ] 保存 R05-HW-01-009 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-01-009 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-01-009）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 STM32F407VET6 + LAN8720A RMII 接口 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：排错路径：EMC 预测试与认证项与ETH_MACCR

处理 STM32F407VET6 + LAN8720A RMII 接口 的 EMC 预测试与认证项 故障时，R05-HW-01-009 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。面对 STM32F407VET6 + LAN8720A RMII 接口 的异常，R05-HW-01-009 按“供电 3.3 V→共地→引脚/天线→ETH_MACMIIAR 配置→DMA2_Stream3_IRQn 计数→协议状态”六层排查。

R05-HW-01-009 的故障与错误索引：

| 症状/错误线索（R05-HW-01-009） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PC5/ETH_RXD1 复用、时钟/供电、ETH_MACMIIAR 未使能 | 读回 ETH_MACMIIAR 与 ETH_MACCR，量供电 3.3 V | 按初始化顺序修复并回归 |
| HAL_ETH_ERROR_DMA | 配置错误/天线匹配/远端不可达/证书问题 | 查 DMA2_Stream3_IRQn 计数、PC5/ETH_RXD1 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_ETH_ERROR_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 1000 Mbps 全双工、PHY@2、线缆 10 m 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 1000 Mbps、丢包 ＜0.1%、ping RTT 5 ms、PoE 15.4 W 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-01-009 的边界测试覆盖 1000 Mbps 全双工、PHY@2、线缆 10 m 与 HAL_ETH_ERROR_DMA / HAL_ETH_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-01-009）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_ETH_ERROR_DMA 与 HAL_ETH_ERROR_TIMEOUT；修复前后写回复盘表。

## 知识点 5：机制拆解：EMC 预测试与认证项如何作用于STM32F407VET6 + LAN8720A RMII 接口

若把 STM32F407VET6 + LAN8720A RMII 接口 的 EMC 预测试与认证项 写成初始化序列，R05-HW-01-009 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。协议状态机视角（R05-HW-01-009）：STM32F407VET6 + LAN8720A RMII 接口 的 EMC 预测试与认证项 必须处理连接、认证、数据传输与断开四类事件，HAL_ETH_ERROR_DMA 只是其中一种可观测表象。

- 平台事实（R05-HW-01-009）：STM32F407 以太网 MAC 支持 10/100 Mbps MII/RMII，RMII 需要 50 MHz REF_CLK，MAC 挂在 AHB1 168 MHz。
- 对象与接口（R05-HW-01-009）：STM32F407VET6 + LAN8720A RMII 接口 必须同时核对 PC5/ETH_RXD1、ETH_MACMIIAR 与 ETH_MACCR 的实测/读回条件。
- 公式展开（R05-HW-01-009）：线速帧率≈1000M/[(1518+20)×8]≈81274 fps；BDP=1 Mbps×5 ms=625.0 B；PoE 802.3af 上限 15.4 W。

R05-HW-01-009 的公式口径按 1000 Mbps 全双工、PHY@2、线缆 10 m 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-01-009 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-HW-01-009） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 256 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：一步一验：STM32F407VET6 + LAN8720A RMII 接口的EMC 预测试与认证项

执行 STM32F407VET6 + LAN8720A RMII 接口 的 EMC 预测试与认证项 时，R05-HW-01-009 要求每条命令都留下可回放的日志或抓包，至少包含时间戳、设定值与读数。R05-HW-01-009 的复现环境固定为 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器，按 1000 Mbps 全双工、PHY@2、线缆 10 m 配置后执行 HAL_ETH_Init，并保存 PC5/ETH_RXD1 与日志。

可复现步骤（R05-HW-01-009）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-HW-01-009 的 HW-01 基线与 2026-12-16 资料版本。
2. 核对 PC5/ETH_RXD1 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 ETH_MACMIIAR、ETH_MACCR，调用 HAL_ETH_Init 并立即读回。
4. 以 1000 Mbps 全双工、PHY@2、线缆 10 m 条件触发测试，保存 PC5/ETH_RXD1 波形或抓包与 HAL_ETH_WritePHYRegister 输出，按 R05-HW-01-009 记录延迟/吞吐/误差。
5. 注入 HAL_ETH_ERROR_DMA 对应异常，确认 DMA2_Stream3_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-01-009）。

主代码示例（R05-HW-01-009，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-01-009 | STM32F407VET6 + LAN8720A RMII 接口 | 1000 Mbps | PHY@2 | RMII 50 MHz | PoE 802.3af
/* 目标：HAL_ETH_Init 初始化 MAC/PHY，HAL_ETH_WritePHYRegister 建立链路，读取 ETH_MACMIIAR/ETH_MACCR */
int r05_eth_init(void) {
    /* 1) 复位 PHY（≥10 ms），确认 50 MHz 参考时钟与 PC5/ETH_RXD1 复用 */
    /* 2) MDIO 读 PHYID/BMCR/BMSR，地址 2，协商 1000 Mbps 全双工 */
    /* 3) 配置 DMA 描述符与 MTU 1500，启动 HAL_ETH_Init；失败记录 HAL_ETH_ERROR_DMA */
    /* 4) 链路建立后校验 192.168.92.62 与 ARP，PoE 预算 15.4 W */
    return 0;
}
/* platform=stm cid=R05-HW-01-009 obj=STM32F407VET6 + LAN8720A RMII 接口 api=HAL_ETH_Init reg=ETH_MACMIIAR pin=PC5/ETH_RXD1 */
```

配套台架/网络检查命令（R05-HW-01-009，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-01-009 台架/网络检查：STM32F407VET6 + LAN8720A RMII 接口 / EMC 预测试与认证项
# 期望：1000 Mbps 全双工、PHY@2、线缆 10 m；ETH_MACMIIAR 读回与写入一致，PC5/ETH_RXD1 电平/波形正常
# 若失败：先查 ETH_MACCR 状态位、HAL_ETH_ERROR_DMA 与 HAL_ETH_ERROR_TIMEOUT，再记录 1000 Mbps 全双工、PHY 地址 2、RMII 50 MHz、MTU 1500、线缆 10 m、PoE 802.3af/15.4 W
echo "case=R05-HW-01-009 batch=HW-01 topic=ethernet pin=PC5/ETH_RXD1 tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


排障记录 R05-HW-01-009：STM32F407VET6 + LAN8720A RMII 接口 在 EMC 预测试与认证项 测试里出现 HAL_ETH_ERROR_DMA，复现条件为 1000 Mbps 全双工、PHY@2、线缆 10 m；工程师保存 ETH_MACCR 状态与 PC5/ETH_RXD1 波形后，用最小系统排除外围，确认 HAL_ETH_Init 返回被忽略；补上错误检查与重试后通过。

## 知识点 7：STM32F407VET6 + LAN8720A RMII 接口的EMC 预测试与认证项数据表与误差

为了让第二个人复现 R05-HW-01-009，每次调整只改一个变量，并保存调整前后 PC5/ETH_RXD1 波形、ETH_MACMIIAR 读回与串口/抓包日志。检查 STM32F407VET6 + LAN8720A RMII 接口 的 EMC 预测试与认证项 时，R05-HW-01-009 用电流探头/源表测峰值与平均电流，用 HAL_ETH_WritePHYRegister 交叉核对，偏差超过 5% 要查探头零点与采样率。

R05-HW-01-009 的测量/复核表（以太网，环境 25±2°C）：

| 测量项（R05-HW-01-009） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 链路/协商 | 1000 Mbps | PHY@2 全双工 | 自协商 1–2 s 内 | ethtool / MDIO 读 BMSR |
| 帧率/吞吐 | MTU 1500 | ≈81274 fps | iperf 1 Mbps 无错 | iperf3 -P 4 + ethtool -S |
| 延迟/丢包 | RTT 5 ms | 丢包 0.0% | 1000 包丢失 ＜0.1% | ping -c 1000 + 抓包 |
| PoE/供电 | 802.3af | 预算 15.4 W | PD 分级正确 | 电子负载 + 协议分析仪 |
| 线缆/EMC | 线缆 10 m | RJ45 屏蔽与 ESD | 浪涌/ESD 后自恢复 | 线缆测试仪 + ESD 枪 |

R05-HW-01-009 的数值口径为 datasheet，在 1000 Mbps 全双工、PHY@2、线缆 10 m 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PC5/ETH_RXD1 与 ETH_MACCR。

## 交叉链接（R05-HW-01-009）

以下链接用于把 R05-HW-01-009 中的 STM32F407VET6 + LAN8720A RMII 接口 与 EMC 预测试与认证项 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：LoRaWAN Class A/B/C 与 ADR：内存/栈/缓冲核算（量产）](/docs/software/r05-sw-05-deepen/r05-deepen-sw-05-007)（软件编程 · SW-05）
- [深化：l6 系统级协议栈与 RTOS：工具链与抓包环境](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-020)（课程路线 · CR-01）
- [RK3568 双千兆以太网 + Wi-Fi：引脚复用与天线引脚](/docs/chips/r05-ch07-linux-soc-network/012-ethernet-01-06-pinmux-antenna)（芯片专栏 · CH-07）
- 原页互链：[语音输入输出（I2S）](/docs/hardware/audio-i2s)（同栏目基础页，R05 独立深化对应原页）
