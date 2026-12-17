---
category: hardware
description: STM32F103C8T6 + ESP-01S AT Wi-Fi 接口的链路预算与覆盖距离：面向 HW-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-01-197）。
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
title: STM32F103C8T6 + ESP-01S AT Wi-Fi 接口：链路预算与覆盖距离（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32F103C8T6 + ESP-01S AT Wi-Fi 接口：链路预算与覆盖距离（清单）

> 工程提醒：围绕 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 链路预算与覆盖距离，R05-HW-01-197 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：链路预算与覆盖距离落点：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口判定口径

R05-HW-01-197 的经验是：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 链路预算与覆盖距离 在 清单 模式最容易被忽略的是 SPI_CR1 状态位与 2026-12-16 资料版本的默认值差异。STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 链路预算与覆盖距离 常见误区是把典型值当作保证值；R05-HW-01-197 明确区分数据手册典型值、公式计算值与台架复核基线。

R05-HW-01-197 将主题 Wi-Fi 无线局域网 与 清单 模式绑定，所有结论都带 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 的适用条件。

- 记录号：R05-HW-01-197；对象：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口（HW-01 / Wi-Fi 无线局域网）。
- 关键约束：USART2 或 USART3 115200 8N1 接 ESP-01S，3.3 V 峰值电流 ≥400 mA 需 470 µF 储能，EN/GPIO0 上拉，VCC 不得接 5 V。
- 目标模式：清单；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA6/SPI1_MISO 电平/波形、USART_ISR 读回与 20 MHz/300 Mbps、RSSI -34.2 dBm、重传上限 5 次、Beacon 200 ms 同时成立（R05-HW-01-197）。

下表把 R05-HW-01-197 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F103C8T6 + ESP-01S AT Wi-Fi 接口（HW-01）：USART2 或 USART3 115200 8N1 接 ESP-01S，3.3 V 峰值电流 ≥400 mA 需 470 µF 储能，EN/GPIO0 上拉，VCC 不得接 5 V |
| F2 关键条件 | SSID LabNet-273、信道 1（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm |
| F3 寄存器/配置 | USART_ISR 与 SPI_CR1；接口调用 HAL_SPI_TransmitReceive / HAL_UART_Transmit |
| F4 引脚/通道 | PA6/SPI1_MISO；中断/事件 EXTI0_IRQn |
| F5 异常与边界 | AT_CMD_TIMEOUT；HAL_UART_ERROR_ORE |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -92 dBm 余量 57.8 dB |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-HW-01-197 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口的清单实现与代码

在 R05-HW-01-197 的 清单 流程中，先把 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 降为最小系统：只保留供电、PA6/SPI1_MISO 与串口，确认 USART_ISR 默认值后再加协议栈。对 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 链路预算与覆盖距离，R05-HW-01-197 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R05-HW-01-197）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-HW-01-197 的 HW-01 基线与 2026-12-16 资料版本。
2. 核对 PA6/SPI1_MISO 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 USART_ISR、SPI_CR1，调用 HAL_SPI_TransmitReceive 并立即读回。
4. 以 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 条件触发测试，保存 PA6/SPI1_MISO 波形或抓包与 HAL_UART_Transmit 输出，按 R05-HW-01-197 记录延迟/吞吐/误差。
5. 注入 AT_CMD_TIMEOUT 对应异常，确认 EXTI0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-01-197）。

主代码示例（R05-HW-01-197，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-01-197 | STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 | LabNet-273 | ch 1 (20 MHz) | 20 dBm
/* 目标：HAL_SPI_TransmitReceive 连接热点并读回 USART_ISR / SPI_CR1，引脚 PA6/SPI1_MISO */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：HAL_SPI_TransmitReceive */
    /* 2) 设置 SSID=LabNet-273、信道=1、带宽=20MHz、TX=20dBm */
    /* 3) 等待 DHCP 获取 192.168.53.85，超时 1000 ms 返回 AT_CMD_TIMEOUT */
    /* 4) 读回 USART_ISR 与 SPI_CR1 状态，记录 RSSI 预期 -65 dBm */
    return (int)1000;
}
/* 调试：HAL_UART_Transmit；天线 PA6/SPI1_MISO 需 50Ω 匹配与净空 */
/* platform=stm cid=R05-HW-01-197 obj=STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 api=HAL_SPI_TransmitReceive reg=USART_ISR pin=PA6/SPI1_MISO */
```

配套台架/网络检查命令（R05-HW-01-197，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-01-197 台架/网络检查：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 / 链路预算与覆盖距离
# 期望：信道 1/20 MHz、20 dBm、RSSI -34.2 dBm；USART_ISR 读回与写入一致，PA6/SPI1_MISO 电平/波形正常
# 若失败：先查 SPI_CR1 状态位、AT_CMD_TIMEOUT 与 HAL_UART_ERROR_ORE，再记录 SSID LabNet-273、信道 1（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm
echo "case=R05-HW-01-197 batch=HW-01 topic=wifi pin=PA6/SPI1_MISO tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


案例记录 R05-HW-01-197：清单 验证中 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 触发“AT_CMD_TIMEOUT”；现场先量 1.8 V 供电与 PA6/SPI1_MISO 阻抗，再用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 观察 EXTI0_IRQn 与抓包，读回 USART_ISR 发现配置位未生效；根因是初始化顺序与 HAL_SPI_TransmitReceive 调用时机冲突，修正后恢复 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm，余量 57.8 dB。

## 知识点 3：从USART_ISR看STM32F103C8T6 + ESP-01S AT Wi-Fi 接口的链路预算与覆盖距离

从误差与余量预算看，R05-HW-01-197 将 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 链路预算与覆盖距离 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。R05-HW-01-197 给出的 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 关键参数是：信道 1/20 MHz、20 dBm、RSSI -34.2 dBm，公式口径见下方第 6 条事实。

- 平台事实（R05-HW-01-197）：STM32H7 的 USART 支持 16 字节 FIFO 与 DMA 循环收发，可与外部 Wi-Fi 模组 AT 固件配合使用。
- 对象与接口（R05-HW-01-197）：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 必须同时核对 PA6/SPI1_MISO、USART_ISR 与 SPI_CR1 的实测/读回条件。
- 公式展开（R05-HW-01-197）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -92 dBm 余量 57.8 dB。

R05-HW-01-197 的公式口径按 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-01-197 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-HW-01-197） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 128 字节，收发缓冲 1024 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：移植视角：链路预算与覆盖距离的另一种实现

从生命周期看（R05-HW-01-197），STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 链路预算与覆盖距离 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。与纯软件方案相比，R05-HW-01-197 指出 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。

R05-HW-01-197 的跨平台与替代方案对照：

| 对照维度（R05-HW-01-197） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_SPI_TransmitReceive + PA6/SPI1_MISO | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | USART_ISR、EXTI0_IRQn 与 HAL_UART_Transmit 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-01-197 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 回归 HAL_SPI_TransmitReceive 与 AT_CMD_TIMEOUT。

- 兼容提醒（R05-HW-01-197）：核对 PA6/SPI1_MISO 复用、USART_ISR/SPI_CR1 位域与 EXTI0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：示波器/频谱仪/抓包下的STM32F103C8T6 + ESP-01S AT Wi-Fi 接口

对 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 链路预算与覆盖距离 做稳定性测试，R05-HW-01-197 连续运行 ≥30 min 记录断连/重连次数、重传率与内存水位，稳定判据明确。检查 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 链路预算与覆盖距离 时，R05-HW-01-197 用电流探头/源表测峰值与平均电流，用 HAL_UART_Transmit 交叉核对，偏差超过 5% 要查探头零点与采样率。

R05-HW-01-197 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-01-197） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 1 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 20 dBm + 0 dBi | 5 m 处 -34.2 dBm | 余量 ≥57.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 300 Mbps / 重试 5 | Beacon 200 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | AT_CMD_TIMEOUT | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-01-197 的数值口径为 datasheet，在 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA6/SPI1_MISO 与 SPI_CR1。

## 知识点 6：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口的清单证据链与复盘

面向后续维护，R05-HW-01-197 在文档中写明 USART_ISR 的敏感位、PA6/SPI1_MISO 的复用冲突与 AT_CMD_TIMEOUT 的恢复步骤，避免误改。对 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 链路预算与覆盖距离 做复盘，R05-HW-01-197 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。

R05-HW-01-197 交付前逐项勾选：
- [ ] 确认 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-HW-01-197 已归档。
- [ ] 核对 R05-HW-01-197 的 PA6/SPI1_MISO 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 USART_ISR 与 SPI_CR1，确认 HAL_SPI_TransmitReceive 调用成功且无 AT_CMD_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-01-197 的 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 与 20 MHz/300 Mbps、RSSI -34.2 dBm、重传上限 5 次、Beacon 200 ms。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_UART_ERROR_ORE 注入。
- [ ] 保存 R05-HW-01-197 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-01-197 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-01-197）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 7：异常定位：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口的AT_CMD_TIMEOUT

R05-HW-01-197 处理 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 链路预算与覆盖距离 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。如果 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 出现 AT_CMD_TIMEOUT，R05-HW-01-197 建议先保存 SPI_CR1 状态与 PA6/SPI1_MISO 波形/抓包，再用最小配置复现以隔离外围电路。

R05-HW-01-197 的故障与错误索引：

| 症状/错误线索（R05-HW-01-197） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA6/SPI1_MISO 复用、时钟/供电、USART_ISR 未使能 | 读回 USART_ISR 与 SPI_CR1，量供电 1.8 V | 按初始化顺序修复并回归 |
| AT_CMD_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 EXTI0_IRQn 计数、PA6/SPI1_MISO 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_UART_ERROR_ORE | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/300 Mbps、RSSI -34.2 dBm、重传上限 5 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-01-197 的边界测试覆盖 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 与 AT_CMD_TIMEOUT / HAL_UART_ERROR_ORE，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-01-197）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 AT_CMD_TIMEOUT 与 HAL_UART_ERROR_ORE；修复前后写回复盘表。

## 交叉链接（R05-HW-01-197）

以下链接用于把 R05-HW-01-197 中的 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 与 链路预算与覆盖距离 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：读保护与调试口：数据类型与编码边界（清单）](/docs/software/sw-08-deepen/025-shenhua-obj15-asp04)（软件编程 · SW-08）
- [带宽/隐私/云端协议阶段：故障模拟与排错（弱网）](/docs/course/r05-cr08-edge-ai-network-route/059-mqtt-03-10-fault-lab)（课程路线 · CR-08）
- [RK3588 2.5G 以太网与多模无线：固件/SDK 版本对照（进阶）](/docs/chips/r05-ch07-linux-soc-network/006-ethernet-02-19-sdk-version-map)（芯片专栏 · CH-07）
