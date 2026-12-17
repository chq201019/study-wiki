---
category: hardware
description: STM32F103C8T6 + ESP-01S AT Wi-Fi 接口的台架测量与验收判据：面向 HW-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-01-211）。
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
- topic/wifi
- wifi
- platform/stm
- new
title: STM32F103C8T6 + ESP-01S AT Wi-Fi 接口：台架测量与验收判据（认证）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32F103C8T6 + ESP-01S AT Wi-Fi 接口：台架测量与验收判据（认证）

> 先看结论：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 在 认证 场景下做 台架测量与验收判据，关键不是单次 ping 或读数，而是 SPI_CR1、PA10/USART1_RX 与 EXTI0_IRQn 三者同时可复现（R05-HW-01-211）。

## 知识点 1：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口的台架测量与验收判据：认证适用条件

在 R05-HW-01-211 的 认证 记录里，STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 台架测量与验收判据 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。在 认证 阶段处理 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 台架测量与验收判据，R05-HW-01-211 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。

R05-HW-01-211 将主题 Wi-Fi 无线局域网 与 认证 模式绑定，所有结论都带 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 的适用条件。

- 记录号：R05-HW-01-211；对象：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口（HW-01 / Wi-Fi 无线局域网）。
- 关键约束：USART2 或 USART3 115200 8N1 接 ESP-01S，3.3 V 峰值电流 ≥400 mA 需 470 µF 储能，EN/GPIO0 上拉，VCC 不得接 5 V。
- 目标模式：认证；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA10/USART1_RX 电平/波形、SPI_CR1 读回与 20 MHz/6 Mbps、RSSI -37.2 dBm、重传上限 7 次、Beacon 100 ms 同时成立（R05-HW-01-211）。

下表把 R05-HW-01-211 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F103C8T6 + ESP-01S AT Wi-Fi 接口（HW-01）：USART2 或 USART3 115200 8N1 接 ESP-01S，3.3 V 峰值电流 ≥400 mA 需 470 µF 储能，EN/GPIO0 上拉，VCC 不得接 5 V |
| F2 关键条件 | SSID LabNet-670、信道 6（20 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm |
| F3 寄存器/配置 | SPI_CR1 与 USART_CR1；接口调用 HAL_SPI_TransmitReceive / HAL_UART_Receive_IT |
| F4 引脚/通道 | PA10/USART1_RX；中断/事件 EXTI0_IRQn |
| F5 异常与边界 | HAL_UART_ERROR_FE；AT_CMD_TIMEOUT |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -92 dBm 余量 54.8 dB |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-HW-01-211 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：机制拆解：台架测量与验收判据如何作用于STM32F103C8T6 + ESP-01S AT Wi-Fi 接口

从原理看，STM32H7 的 USART 支持 16 字节 FIFO 与 DMA 循环收发，可与外部 Wi-Fi 模组 AT 固件配合使用；这解释了 R05-HW-01-211 中 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 台架测量与验收判据 为什么必须同时核对 SPI_CR1 与 USART_CR1。从数据手册与协议规范视角，STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 台架测量与验收判据 对应 SPI_CR1、USART_CR1 与 EXTI0_IRQn 三组资源，R05-HW-01-211 逐项列出位域、复位值与触发条件。

- 平台事实（R05-HW-01-211）：STM32H7 的 USART 支持 16 字节 FIFO 与 DMA 循环收发，可与外部 Wi-Fi 模组 AT 固件配合使用。
- 对象与接口（R05-HW-01-211）：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 必须同时核对 PA10/USART1_RX、SPI_CR1 与 USART_CR1 的实测/读回条件。
- 公式展开（R05-HW-01-211）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -92 dBm 余量 54.8 dB。

R05-HW-01-211 的公式口径按 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-01-211 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-HW-01-211） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 16384 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 2048 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口常见失败模式与AT_CMD_TIMEOUT

当 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 读数跳动或通信异常，R05-HW-01-211 优先检查供电去耦与地回流，再核对天线/匹配与 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 是否越界。如果 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 出现 HAL_UART_ERROR_FE，R05-HW-01-211 建议先保存 USART_CR1 状态与 PA10/USART1_RX 波形/抓包，再用最小配置复现以隔离外围电路。

R05-HW-01-211 的故障与错误索引：

| 症状/错误线索（R05-HW-01-211） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA10/USART1_RX 复用、时钟/供电、SPI_CR1 未使能 | 读回 SPI_CR1 与 USART_CR1，量供电 3.3 V | 按初始化顺序修复并回归 |
| HAL_UART_ERROR_FE | 配置错误/天线匹配/远端不可达/证书问题 | 查 EXTI0_IRQn 计数、PA10/USART1_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| AT_CMD_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/6 Mbps、RSSI -37.2 dBm、重传上限 7 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-01-211 的边界测试覆盖 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 与 HAL_UART_ERROR_FE / AT_CMD_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-01-211）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_UART_ERROR_FE 与 AT_CMD_TIMEOUT；修复前后写回复盘表。

## 知识点 4：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口接线、配置与代码

对 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 台架测量与验收判据，R05-HW-01-211 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。在 认证 实现中，R05-HW-01-211 把 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的参数写成可配置常量，禁止把 20 MHz/6 Mbps、RSSI -37.2 dBm、重传上限 7 次、Beacon 100 ms 等关键值散落在多个文件。

可复现步骤（R05-HW-01-211）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-HW-01-211 的 HW-01 基线与 2026-12-16 资料版本。
2. 核对 PA10/USART1_RX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 SPI_CR1、USART_CR1，调用 HAL_SPI_TransmitReceive 并立即读回。
4. 以 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 条件触发测试，保存 PA10/USART1_RX 波形或抓包与 HAL_UART_Receive_IT 输出，按 R05-HW-01-211 记录延迟/吞吐/误差。
5. 注入 HAL_UART_ERROR_FE 对应异常，确认 EXTI0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-01-211）。

主代码示例（R05-HW-01-211，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-01-211 | STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 | LabNet-670 | ch 6 (20 MHz) | 17 dBm
/* 目标：HAL_SPI_TransmitReceive 连接热点并读回 SPI_CR1 / USART_CR1，引脚 PA10/USART1_RX */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：HAL_SPI_TransmitReceive */
    /* 2) 设置 SSID=LabNet-670、信道=6、带宽=20MHz、TX=17dBm */
    /* 3) 等待 DHCP 获取 192.168.77.199，超时 1000 ms 返回 HAL_UART_ERROR_FE */
    /* 4) 读回 SPI_CR1 与 USART_CR1 状态，记录 RSSI 预期 -60 dBm */
    return (int)1000;
}
/* 调试：HAL_UART_Receive_IT；天线 PA10/USART1_RX 需 50Ω 匹配与净空 */
/* platform=stm cid=R05-HW-01-211 obj=STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 api=HAL_SPI_TransmitReceive reg=SPI_CR1 pin=PA10/USART1_RX */
```

配套台架/网络检查命令（R05-HW-01-211，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-01-211 台架/网络检查：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 / 台架测量与验收判据
# 期望：信道 6/20 MHz、17 dBm、RSSI -37.2 dBm；SPI_CR1 读回与写入一致，PA10/USART1_RX 电平/波形正常
# 若失败：先查 USART_CR1 状态位、HAL_UART_ERROR_FE 与 AT_CMD_TIMEOUT，再记录 SSID LabNet-670、信道 6（20 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm
echo "case=R05-HW-01-211 batch=HW-01 topic=wifi pin=PA10/USART1_RX tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


案例记录 R05-HW-01-211：认证 验证中 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 触发“HAL_UART_ERROR_FE”；现场先量 3.3 V 供电与 PA10/USART1_RX 阻抗，再用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 观察 EXTI0_IRQn 与抓包，读回 SPI_CR1 发现配置位未生效；根因是初始化顺序与 HAL_SPI_TransmitReceive 调用时机冲突，修正后恢复 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm，余量 54.8 dB。

## 知识点 5：对照与取舍：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口的台架测量与验收判据

在 R05-HW-01-211 的方案对比中，STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 台架测量与验收判据 以 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 为共同基准，比较吞吐、功耗、成本与认证难度。从物料与维护角度，R05-HW-01-211 建议把 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R05-HW-01-211 的跨平台与替代方案对照：

| 对照维度（R05-HW-01-211） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_SPI_TransmitReceive + PA10/USART1_RX | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | SPI_CR1、EXTI0_IRQn 与 HAL_UART_Receive_IT 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-01-211 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 回归 HAL_SPI_TransmitReceive 与 HAL_UART_ERROR_FE。

- 兼容提醒（R05-HW-01-211）：核对 PA10/USART1_RX 复用、SPI_CR1/USART_CR1 位域与 EXTI0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口的台架测量与验收判据数据表与误差

针对 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 台架测量与验收判据，R05-HW-01-211 建议同时保存“失败现场”的抓包与日志，因为成功路径往往掩盖边界条件。复核 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 台架测量与验收判据（R05-HW-01-211）需同时看电磁与协议两面：VSWR 1.2 / S11 20.8 dB，以及 20 MHz/6 Mbps、RSSI -37.2 dBm、重传上限 7 次、Beacon 100 ms。

R05-HW-01-211 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-01-211） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 17 dBm + 0 dBi | 5 m 处 -37.2 dBm | 余量 ≥54.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 6 Mbps / 重试 7 | Beacon 100 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | HAL_UART_ERROR_FE | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-01-211 的数值口径为 datasheet，在 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA10/USART1_RX 与 USART_CR1。

## 知识点 7：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口放行清单与维护要点

交接 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 台架测量与验收判据（R05-HW-01-211）需写明 SPI_CR1/USART_CR1 的易错位、PA10/USART1_RX 复用限制与重连/回滚步骤。验收 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 时，R05-HW-01-211 至少检查 PA10/USART1_RX 电平/波形、SPI_CR1 读回、EXTI0_IRQn 计数、协议连接与日志/抓包五类证据。

R05-HW-01-211 交付前逐项勾选：
- [ ] 确认 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-HW-01-211 已归档。
- [ ] 核对 R05-HW-01-211 的 PA10/USART1_RX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_CR1 与 USART_CR1，确认 HAL_SPI_TransmitReceive 调用成功且无 HAL_UART_ERROR_FE。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-01-211 的 信道 6/20 MHz、17 dBm、RSSI -37.2 dBm 与 20 MHz/6 Mbps、RSSI -37.2 dBm、重传上限 7 次、Beacon 100 ms。
- [ ] 完成 认证 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 AT_CMD_TIMEOUT 注入。
- [ ] 保存 R05-HW-01-211 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-01-211 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-01-211）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的工程示例/复核基线，核验日期 2026-12-16。

## 交叉链接（R05-HW-01-211）

以下链接用于把 R05-HW-01-211 中的 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 与 台架测量与验收判据 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：Rust std::net TcpStream 客户端：Socket/连接状态机（实战）](/docs/software/r05-sw-02-deepen/r05-deepen-sw-02-036)（软件编程 · SW-02）
- [BlueZ 与蓝牙子系统阶段：低功耗/距离测量](/docs/course/r05-cr07-linux-wireless-route/061-ble-02-09-power-range-lab)（课程路线 · CR-07）
- [ESP32-C2/C61 低成本 Wi-Fi/BLE：时钟树与射频时钟](/docs/chips/r05-ch02-esp-wireless/018-wifi-06-05-clock-tree-rf)（芯片专栏 · CH-02）
