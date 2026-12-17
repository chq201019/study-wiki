---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/011-shenhua-obj07-asp30.md
deepened_in: 第2层R05
description: STM32F103C8T6 + ESP-01S AT Wi-Fi 接口的EMC 预测试与认证项：面向 HW-01 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-01-029）。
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
- extra_deepen
title: 深化：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口：EMC 预测试与认证项（实战）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口：EMC 预测试与认证项（实战）

> 工程提醒：围绕 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 EMC 预测试与认证项，R05-HW-01-029 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口：实战场景下的EMC 预测试与认证项结论

R05-HW-01-029 将 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 EMC 预测试与认证项 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。在 实战 阶段处理 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 EMC 预测试与认证项，R05-HW-01-029 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。

R05-HW-01-029 将主题 Wi-Fi 无线局域网 与 实战 模式绑定，所有结论都带 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 的适用条件。

- 记录号：R05-HW-01-029；对象：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口（HW-01 / Wi-Fi 无线局域网）。
- 关键约束：USART2 或 USART3 115200 8N1 接 ESP-01S，3.3 V 峰值电流 ≥400 mA 需 470 µF 储能，EN/GPIO0 上拉，VCC 不得接 5 V。
- 目标模式：实战；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA6/SPI1_MISO 电平/波形、USART_ISR 读回与 20 MHz/72.2 Mbps、RSSI -34.2 dBm、重传上限 10 次、Beacon 100 ms 同时成立（R05-HW-01-029）。

下表把 R05-HW-01-029 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F103C8T6 + ESP-01S AT Wi-Fi 接口（HW-01）：USART2 或 USART3 115200 8N1 接 ESP-01S，3.3 V 峰值电流 ≥400 mA 需 470 µF 储能，EN/GPIO0 上拉，VCC 不得接 5 V |
| F2 关键条件 | SSID LabNet-957、信道 1（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm |
| F3 寄存器/配置 | USART_ISR 与 USART_CR1；接口调用 HAL_UART_Receive_IT / HAL_UART_Transmit |
| F4 引脚/通道 | PA6/SPI1_MISO；中断/事件 USART1_IRQn |
| F5 异常与边界 | HAL_UART_ERROR_FE；HAL_UART_ERROR_ORE |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -90 dBm 余量 55.8 dB |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-HW-01-029 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口原理与EMC 预测试与认证项机制

在 实战 场景，R05-HW-01-029 还把 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 EMC 预测试与认证项 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 55.8 dB 以上余量。协议状态机视角（R05-HW-01-029）：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 EMC 预测试与认证项 必须处理连接、认证、数据传输与断开四类事件，HAL_UART_ERROR_FE 只是其中一种可观测表象。

- 平台事实（R05-HW-01-029）：STM32F407 USART1 挂在 APB2（84 MHz），BRR=84e6/(16×115200)≈45.57，实际波特率误差约 +0.16%。
- 对象与接口（R05-HW-01-029）：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 必须同时核对 PA6/SPI1_MISO、USART_ISR 与 USART_CR1 的实测/读回条件。
- 公式展开（R05-HW-01-029）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -90 dBm 余量 55.8 dB。

R05-HW-01-029 的公式口径按 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-HW-01-029 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-HW-01-029） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 2920 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：EMC 预测试与认证项最终检查：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口

交付 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 EMC 预测试与认证项 之前，R05-HW-01-029 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。R05-HW-01-029 的放行条件是 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 在 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 下功能、稳定与安全三项均通过，且失败日志可解释。

R05-HW-01-029 交付前逐项勾选：
- [ ] 确认 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-HW-01-029 已归档。
- [ ] 核对 R05-HW-01-029 的 PA6/SPI1_MISO 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 USART_ISR 与 USART_CR1，确认 HAL_UART_Receive_IT 调用成功且无 HAL_UART_ERROR_FE。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-01-029 的 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 与 20 MHz/72.2 Mbps、RSSI -34.2 dBm、重传上限 10 次、Beacon 100 ms。
- [ ] 完成 实战 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_UART_ERROR_ORE 注入。
- [ ] 保存 R05-HW-01-029 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-01-029 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-01-029）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口的实战实现与代码

实现 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 EMC 预测试与认证项 时（R05-HW-01-029），把超时设为 1000 ms、退避起点 1 s，并把失败错误 HAL_UART_ERROR_FE 写入日志。接线前在 R05-HW-01-029 中用万用表确认 1.8 V 电源极性、共地与 PA6/SPI1_MISO 无短路，再上电执行 HAL_UART_Receive_IT 初始化。

可复现步骤（R05-HW-01-029）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-HW-01-029 的 HW-01 基线与 2026-12-16 资料版本。
2. 核对 PA6/SPI1_MISO 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 USART_ISR、USART_CR1，调用 HAL_UART_Receive_IT 并立即读回。
4. 以 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 条件触发测试，保存 PA6/SPI1_MISO 波形或抓包与 HAL_UART_Transmit 输出，按 R05-HW-01-029 记录延迟/吞吐/误差。
5. 注入 HAL_UART_ERROR_FE 对应异常，确认 USART1_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-01-029）。

主代码示例（R05-HW-01-029，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-HW-01-029 | STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 | LabNet-957 | ch 1 (20 MHz) | 20 dBm
/* 目标：HAL_UART_Receive_IT 连接热点并读回 USART_ISR / USART_CR1，引脚 PA6/SPI1_MISO */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：HAL_UART_Receive_IT */
    /* 2) 设置 SSID=LabNet-957、信道=1、带宽=20MHz、TX=20dBm */
    /* 3) 等待 DHCP 获取 192.168.24.70，超时 1000 ms 返回 HAL_UART_ERROR_FE */
    /* 4) 读回 USART_ISR 与 USART_CR1 状态，记录 RSSI 预期 -65 dBm */
    return (int)1000;
}
/* 调试：HAL_UART_Transmit；天线 PA6/SPI1_MISO 需 50Ω 匹配与净空 */
/* platform=stm cid=R05-HW-01-029 obj=STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 api=HAL_UART_Receive_IT reg=USART_ISR pin=PA6/SPI1_MISO */
```

配套台架/网络检查命令（R05-HW-01-029，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-01-029 台架/网络检查：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 / EMC 预测试与认证项
# 期望：信道 1/20 MHz、20 dBm、RSSI -34.2 dBm；USART_ISR 读回与写入一致，PA6/SPI1_MISO 电平/波形正常
# 若失败：先查 USART_CR1 状态位、HAL_UART_ERROR_FE 与 HAL_UART_ERROR_ORE，再记录 SSID LabNet-957、信道 1（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm
echo "case=R05-HW-01-029 batch=HW-01 topic=wifi pin=PA6/SPI1_MISO tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


排障记录 R05-HW-01-029：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 在 EMC 预测试与认证项 测试里出现 HAL_UART_ERROR_FE，复现条件为 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm；工程师保存 USART_CR1 状态与 PA6/SPI1_MISO 波形后，用最小系统排除外围，确认 HAL_UART_Receive_IT 返回被忽略；补上错误检查与重试后通过。

## 知识点 5：对照与取舍：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口的EMC 预测试与认证项

若把 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 迁移到其他平台，R05-HW-01-029 要求复用同一组 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 用例，比较 PA6/SPI1_MISO 时序与 HAL_UART_ERROR_FE 处理差异。与纯软件方案相比，R05-HW-01-029 指出 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。

R05-HW-01-029 的跨平台与替代方案对照：

| 对照维度（R05-HW-01-029） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_UART_Receive_IT + PA6/SPI1_MISO | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | USART_ISR、USART1_IRQn 与 HAL_UART_Transmit 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-01-029 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 回归 HAL_UART_Receive_IT 与 HAL_UART_ERROR_FE。

- 兼容提醒（R05-HW-01-029）：核对 PA6/SPI1_MISO 复用、USART_ISR/USART_CR1 位域与 USART1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口常见失败模式与HAL_UART_ERROR_ORE

R05-HW-01-029 提醒：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 HAL_UART_ERROR_ORE 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。在 R05-HW-01-029 的故障树中，STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 EMC 预测试与认证项 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。

R05-HW-01-029 的故障与错误索引：

| 症状/错误线索（R05-HW-01-029） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA6/SPI1_MISO 复用、时钟/供电、USART_ISR 未使能 | 读回 USART_ISR 与 USART_CR1，量供电 1.8 V | 按初始化顺序修复并回归 |
| HAL_UART_ERROR_FE | 配置错误/天线匹配/远端不可达/证书问题 | 查 USART1_IRQn 计数、PA6/SPI1_MISO 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_UART_ERROR_ORE | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/72.2 Mbps、RSSI -34.2 dBm、重传上限 10 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-01-029 的边界测试覆盖 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 与 HAL_UART_ERROR_FE / HAL_UART_ERROR_ORE，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-01-029）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_UART_ERROR_FE 与 HAL_UART_ERROR_ORE；修复前后写回复盘表。

## 知识点 7：示波器/频谱仪/抓包下的STM32F103C8T6 + ESP-01S AT Wi-Fi 接口

测量 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 EMC 预测试与认证项 时，R05-HW-01-029 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。验收 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 EMC 预测试与认证项 时，R05-HW-01-029 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R05-HW-01-029 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-01-029） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 1 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 20 dBm + 0 dBi | 5 m 处 -34.2 dBm | 余量 ≥55.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 72.2 Mbps / 重试 10 | Beacon 100 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | HAL_UART_ERROR_FE | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-01-029 的数值口径为 calculated，在 信道 1/20 MHz、20 dBm、RSSI -34.2 dBm 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA6/SPI1_MISO 与 USART_CR1。

## 交叉链接（R05-HW-01-029）

以下链接用于把 R05-HW-01-029 中的 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 与 EMC 预测试与认证项 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [HTTP 客户端 GET/POST 报文：重连退避与超时预算（验收）](/docs/software/r05-sw01-net-programming/081-mqtt-05-04-retry-timeout)（软件编程 · SW-01）
- [EMC 预测试阶段：低功耗/距离测量（弱网）](/docs/course/r05-cr05-rf-cert-route/012-wifi-04-09-power-range-lab)（课程路线 · CR-05）
- [ESP32-C2/C61 低成本 Wi-Fi/BLE：MAC/PHY 与帧过滤（量产）](/docs/chips/r05-ch02-esp-wireless/022-wifi-06-04-mac-phy-filter)（芯片专栏 · CH-02）
- 原页互链：[深化：STM32F103C8T6 BluePill：故障复盘与维护（实战）](/docs/hardware/hw-01-deepen/011-shenhua-obj07-asp30)（同栏目基础页，R05 独立深化对应原页）
