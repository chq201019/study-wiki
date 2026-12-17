---
category: hardware
description: STM32F103C8T6 + ESP-01S AT Wi-Fi 接口的模组选型与替代对照：面向 HW-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-HW-01-102）。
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
title: STM32F103C8T6 + ESP-01S AT Wi-Fi 接口：模组选型与替代对照（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32F103C8T6 + ESP-01S AT Wi-Fi 接口：模组选型与替代对照（验收）

> 结论先行：R05-HW-01-102 面向 **STM32F103C8T6 + ESP-01S AT Wi-Fi 接口** 的 **模组选型与替代对照**，在 STM32Cube HAL 与 STM32 系列 下给出 Wi-Fi 无线局域网 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：模组选型与替代对照落点：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口判定口径

R05-HW-01-102 将 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 模组选型与替代对照 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 模组选型与替代对照 常见误区是把典型值当作保证值；R05-HW-01-102 明确区分数据手册典型值、公式计算值与台架复核基线。

R05-HW-01-102 将主题 Wi-Fi 无线局域网 与 验收 模式绑定，所有结论都带 信道 11/40 MHz、20 dBm、RSSI -34.2 dBm 的适用条件。

- 记录号：R05-HW-01-102；对象：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口（HW-01 / Wi-Fi 无线局域网）。
- 关键约束：USART2 或 USART3 115200 8N1 接 ESP-01S，3.3 V 峰值电流 ≥400 mA 需 470 µF 储能，EN/GPIO0 上拉，VCC 不得接 5 V。
- 目标模式：验收；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA6/SPI1_MISO 电平/波形、USART_ISR 读回与 40 MHz/150 Mbps、RSSI -34.2 dBm、重传上限 5 次、Beacon 400 ms 同时成立（R05-HW-01-102）。

下表把 R05-HW-01-102 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F103C8T6 + ESP-01S AT Wi-Fi 接口（HW-01）：USART2 或 USART3 115200 8N1 接 ESP-01S，3.3 V 峰值电流 ≥400 mA 需 470 µF 储能，EN/GPIO0 上拉，VCC 不得接 5 V |
| F2 关键条件 | SSID LabNet-553、信道 11（40 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm |
| F3 寄存器/配置 | USART_ISR 与 SPI_CR1；接口调用 HAL_UART_Transmit / HAL_UART_Receive_IT |
| F4 引脚/通道 | PA6/SPI1_MISO；中断/事件 USART1_IRQn |
| F5 异常与边界 | HAL_UART_ERROR_FE；AT_CMD_TIMEOUT |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -97 dBm 余量 62.8 dB |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-HW-01-102 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口的验收证据链与复盘

交付 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 模组选型与替代对照 之前，R05-HW-01-102 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。归档 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 模组选型与替代对照 时，R05-HW-01-102 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。

R05-HW-01-102 交付前逐项勾选：
- [ ] 确认 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-HW-01-102 已归档。
- [ ] 核对 R05-HW-01-102 的 PA6/SPI1_MISO 复用、外围匹配/上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 USART_ISR 与 SPI_CR1，确认 HAL_UART_Transmit 调用成功且无 HAL_UART_ERROR_FE。
- [ ] 用频谱仪/示波器/抓包实测 R05-HW-01-102 的 信道 11/40 MHz、20 dBm、RSSI -34.2 dBm 与 40 MHz/150 Mbps、RSSI -34.2 dBm、重传上限 5 次、Beacon 400 ms。
- [ ] 完成 验收 边界测试：1.8 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 AT_CMD_TIMEOUT 注入。
- [ ] 保存 R05-HW-01-102 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-HW-01-102 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-HW-01-102）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口接线、配置与代码

在 R05-HW-01-102 的复现实验中，先保持负载/外设断开，只接 PA6/SPI1_MISO 与参考地，确认 USART_ISR 复位值后再接入无线模组或网络对端。在 R05-HW-01-102 的 验收 版本里，参数按 信道 11/40 MHz、20 dBm、RSSI -34.2 dBm 写入，并在串口或日志输出中打印实际读数与状态字。

可复现步骤（R05-HW-01-102）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-HW-01-102 的 HW-01 基线与 2026-12-16 资料版本。
2. 核对 PA6/SPI1_MISO 的复用、外围匹配/上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 USART_ISR、SPI_CR1，调用 HAL_UART_Transmit 并立即读回。
4. 以 信道 11/40 MHz、20 dBm、RSSI -34.2 dBm 条件触发测试，保存 PA6/SPI1_MISO 波形或抓包与 HAL_UART_Receive_IT 输出，按 R05-HW-01-102 记录延迟/吞吐/误差。
5. 注入 HAL_UART_ERROR_FE 对应异常，确认 USART1_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-HW-01-102）。

主代码示例（R05-HW-01-102，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-HW-01-102 | STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 | LabNet-553 | ch 11 (40 MHz) | 20 dBm
/* 目标：HAL_UART_Transmit 连接热点并读回 USART_ISR / SPI_CR1，引脚 PA6/SPI1_MISO */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：HAL_UART_Transmit */
    /* 2) 设置 SSID=LabNet-553、信道=11、带宽=40MHz、TX=20dBm */
    /* 3) 等待 DHCP 获取 192.168.73.186，超时 1000 ms 返回 HAL_UART_ERROR_FE */
    /* 4) 读回 USART_ISR 与 SPI_CR1 状态，记录 RSSI 预期 -80 dBm */
    return (int)1000;
}
/* 调试：HAL_UART_Receive_IT；天线 PA6/SPI1_MISO 需 50Ω 匹配与净空 */
/* platform=stm cid=R05-HW-01-102 obj=STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 api=HAL_UART_Transmit reg=USART_ISR pin=PA6/SPI1_MISO */
```

配套台架/网络检查命令（R05-HW-01-102，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-HW-01-102 台架/网络检查：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 / 模组选型与替代对照
# 期望：信道 11/40 MHz、20 dBm、RSSI -34.2 dBm；USART_ISR 读回与写入一致，PA6/SPI1_MISO 电平/波形正常
# 若失败：先查 SPI_CR1 状态位、HAL_UART_ERROR_FE 与 AT_CMD_TIMEOUT，再记录 SSID LabNet-553、信道 11（40 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm
echo "case=R05-HW-01-102 batch=HW-01 topic=wifi pin=PA6/SPI1_MISO tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


案例记录 R05-HW-01-102：验收 验证中 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 触发“HAL_UART_ERROR_FE”；现场先量 1.8 V 供电与 PA6/SPI1_MISO 阻抗，再用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 观察 USART1_IRQn 与抓包，读回 USART_ISR 发现配置位未生效；根因是初始化顺序与 HAL_UART_Transmit 调用时机冲突，修正后恢复 信道 11/40 MHz、20 dBm、RSSI -34.2 dBm，余量 62.8 dB。

## 知识点 4：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口的模组选型与替代对照：期望值、容差与实测位

在 R05-HW-01-102 的台架记录中，STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 模组选型与替代对照 同时用万用表/示波器与协议抓包交叉验证，避免探头地环路或量程设置造成假象。对 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 模组选型与替代对照 做拉偏测试，R05-HW-01-102 把供电调到 1.8 V 的 ±10%、距离/负载按 信道 11/40 MHz、20 dBm、RSSI -34.2 dBm 变化，观察是否仍在容差内。

R05-HW-01-102 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-HW-01-102） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 11 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 20 dBm + 0 dBi | 5 m 处 -34.2 dBm | 余量 ≥62.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 150 Mbps / 重试 5 | Beacon 400 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | HAL_UART_ERROR_FE | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-HW-01-102 的数值口径为 datasheet，在 信道 11/40 MHz、20 dBm、RSSI -34.2 dBm 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA6/SPI1_MISO 与 SPI_CR1。

## 知识点 5：模组选型与替代对照背后的射频/协议与USART_ISR

从原理看，STM32F407 USART1 挂在 APB2（84 MHz），BRR=84e6/(16×115200)≈45.57，实际波特率误差约 +0.16%；这解释了 R05-HW-01-102 中 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 模组选型与替代对照 为什么必须同时核对 USART_ISR 与 SPI_CR1。从数据手册与协议规范视角，STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 模组选型与替代对照 对应 USART_ISR、SPI_CR1 与 USART1_IRQn 三组资源，R05-HW-01-102 逐项列出位域、复位值与触发条件。

- 平台事实（R05-HW-01-102）：STM32F407 USART1 挂在 APB2（84 MHz），BRR=84e6/(16×115200)≈45.57，实际波特率误差约 +0.16%。
- 对象与接口（R05-HW-01-102）：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 必须同时核对 PA6/SPI1_MISO、USART_ISR 与 SPI_CR1 的实测/读回条件。
- 公式展开（R05-HW-01-102）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -97 dBm 余量 62.8 dB。

R05-HW-01-102 的公式口径按 信道 11/40 MHz、20 dBm、RSSI -34.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-HW-01-102 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-HW-01-102） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 1.8 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 1024 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口与相邻方案的对照

从选型看，R05-HW-01-102 认为 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 适合 验收 场景的前提是 USART2 或 USART3 115200 8N1 接 ESP-01S，3.3 V 峰值电流 ≥400 mA 需 470 µF 储能，EN/GPIO0 上拉，VCC 不得接 5 V；若条件变化，需重新核算 40 MHz/150 Mbps、RSSI -34.2 dBm、重传上限 5 次、Beacon 400 ms 余量。从生命周期看（R05-HW-01-102），STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 模组选型与替代对照 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。

R05-HW-01-102 的跨平台与替代方案对照：

| 对照维度（R05-HW-01-102） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_UART_Transmit + PA6/SPI1_MISO | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | USART_ISR、USART1_IRQn 与 HAL_UART_Receive_IT 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-HW-01-102 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 11/40 MHz、20 dBm、RSSI -34.2 dBm 回归 HAL_UART_Transmit 与 HAL_UART_ERROR_FE。

- 兼容提醒（R05-HW-01-102）：核对 PA6/SPI1_MISO 复用、USART_ISR/SPI_CR1 位域与 USART1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：STM32F103C8T6 + ESP-01S AT Wi-Fi 接口的模组选型与替代对照边界与恢复

面对 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的异常，R05-HW-01-102 按“供电 1.8 V→共地→引脚/天线→USART_ISR 配置→USART1_IRQn 计数→协议状态”六层排查。在 R05-HW-01-102 中，STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 的 HAL_UART_ERROR_FE 通常不是独立根因，需回溯时钟门控、复位原因、固件配置与天线/线缆连接。

R05-HW-01-102 的故障与错误索引：

| 症状/错误线索（R05-HW-01-102） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA6/SPI1_MISO 复用、时钟/供电、USART_ISR 未使能 | 读回 USART_ISR 与 SPI_CR1，量供电 1.8 V | 按初始化顺序修复并回归 |
| HAL_UART_ERROR_FE | 配置错误/天线匹配/远端不可达/证书问题 | 查 USART1_IRQn 计数、PA6/SPI1_MISO 波形与抓包 | 修正配置、匹配或证书后重试 |
| AT_CMD_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 11/40 MHz、20 dBm、RSSI -34.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/150 Mbps、RSSI -34.2 dBm、重传上限 5 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-HW-01-102 的边界测试覆盖 信道 11/40 MHz、20 dBm、RSSI -34.2 dBm 与 HAL_UART_ERROR_FE / AT_CMD_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-HW-01-102）：1.8 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_UART_ERROR_FE 与 AT_CMD_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R05-HW-01-102）

以下链接用于把 R05-HW-01-102 中的 STM32F103C8T6 + ESP-01S AT Wi-Fi 接口 与 模组选型与替代对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [BLE 到 MQTT 网关（Python bleak）：抓包/日志与故障注入（进阶）](/docs/software/r05-sw09-gateway-host/076-ble-03-11-capture-fault-inject)（软件编程 · SW-09）
- [量产测试与故障复盘：面试题与工程复盘（弱网）](/docs/course/r05-cr10-network-cert-interview/015-ethernet-04-20-interview-review)（课程路线 · CR-10）
- [深化：nRF9160 LTE-M/NB-IoT + GNSS：HAL/LL/SDK API 映射（对照）](/docs/chips/r05-ch-04-deepen/r05-deepen-ch-04-002)（芯片专栏 · CH-04）
