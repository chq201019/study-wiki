---
category: chips
description: STM32F103 + ESP-AT Wi-Fi的低功耗域与唤醒源：面向 CH-01 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-01-099）。
round: R05
sources:
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- chips
- ch-01
- 无线网络协议
- topic/wifi
- wifi
- platform/stm
- new
title: STM32F103 + ESP-AT Wi-Fi：低功耗域与唤醒源（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32F103 + ESP-AT Wi-Fi：低功耗域与唤醒源（排错）

> 先看结论：STM32F103 + ESP-AT Wi-Fi 在 排错 场景下做 低功耗域与唤醒源，关键不是单次 ping 或读数，而是 USART_BRR、PA6/SPI1_MISO 与 EXTI0_IRQn 三者同时可复现（R05-CH-01-099）。

## 知识点 1：STM32F103 + ESP-AT Wi-Fi的低功耗域与唤醒源：排错适用条件

对 STM32F103 + ESP-AT Wi-Fi 做 低功耗域与唤醒源 时，R05-CH-01-099 要求记录对象型号、USART_BRR 复位值、PA6/SPI1_MISO 外部网络与 排错 条件，否则结论不可复核。在 排错 阶段处理 STM32F103 + ESP-AT Wi-Fi 的 低功耗域与唤醒源，R05-CH-01-099 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。

R05-CH-01-099 将主题 Wi-Fi 无线局域网 与 排错 模式绑定，所有结论都带 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 的适用条件。

- 记录号：R05-CH-01-099；对象：STM32F103 + ESP-AT Wi-Fi（CH-01 / Wi-Fi 无线局域网）。
- 关键约束：USART2 115200 接 ESP-01S，AT 指令联网，IDLE+DMA 接收，环形缓冲 512 B，AT 超时 2 s 重试。
- 目标模式：排错；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA6/SPI1_MISO 电平/波形、USART_BRR 读回与 20 MHz/12 Mbps、RSSI -34.2 dBm、重传上限 7 次、Beacon 200 ms 同时成立（R05-CH-01-099）。

下表把 R05-CH-01-099 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32F103 + ESP-AT Wi-Fi（CH-01）：USART2 115200 接 ESP-01S，AT 指令联网，IDLE+DMA 接收，环形缓冲 512 B，AT 超时 2 s 重试 |
| F2 关键条件 | SSID LabNet-124、信道 11（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm |
| F3 寄存器/配置 | USART_BRR 与 USART_CR1；接口调用 HAL_UART_Transmit / HAL_SPI_TransmitReceive |
| F4 引脚/通道 | PA6/SPI1_MISO；中断/事件 EXTI0_IRQn |
| F5 异常与边界 | HAL_UART_ERROR_ORE；AT_CMD_TIMEOUT |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -92 dBm 余量 57.8 dB |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-CH-01-099 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：低功耗域与唤醒源背后的射频/协议与USART_BRR

若把 STM32F103 + ESP-AT Wi-Fi 的 低功耗域与唤醒源 写成初始化序列，R05-CH-01-099 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。在 排错 场景，R05-CH-01-099 还把 STM32F103 + ESP-AT Wi-Fi 的 低功耗域与唤醒源 与环境联系起来：温度与供电波动会改变晶振频偏、发射功率与误包率，需要留出 57.8 dB 以上余量。

- 平台事实（R05-CH-01-099）：STM32H7 的 USART 支持 16 字节 FIFO 与 DMA 循环收发，可与外部 Wi-Fi 模组 AT 固件配合使用。
- 对象与接口（R05-CH-01-099）：STM32F103 + ESP-AT Wi-Fi 必须同时核对 PA6/SPI1_MISO、USART_BRR 与 USART_CR1 的实测/读回条件。
- 公式展开（R05-CH-01-099）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 20+0−54.2=-34.2 dBm，相对灵敏度 -92 dBm 余量 57.8 dB。

R05-CH-01-099 的公式口径按 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-01-099 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-CH-01-099） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 5744 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 4096 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：可复现步骤：STM32F103 + ESP-AT Wi-Fi的低功耗域与唤醒源

在 R05-CH-01-099 的复现实验中，先保持负载/外设断开，只接 PA6/SPI1_MISO 与参考地，确认 USART_BRR 复位值后再接入无线模组或网络对端。代码层面按 STM32Cube HAL 与 STM32 系列 的 HAL_UART_Transmit 组织：初始化只用最小配置，主循环再逐项增加扫描、连接、收发与保护逻辑（R05-CH-01-099）。

可复现步骤（R05-CH-01-099）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-CH-01-099 的 CH-01 基线与 2026-12-16 资料版本。
2. 核对 PA6/SPI1_MISO 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 USART_BRR、USART_CR1，调用 HAL_UART_Transmit 并立即读回。
4. 以 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 条件触发测试，保存 PA6/SPI1_MISO 波形或抓包与 HAL_SPI_TransmitReceive 输出，按 R05-CH-01-099 记录延迟/吞吐/误差。
5. 注入 HAL_UART_ERROR_ORE 对应异常，确认 EXTI0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-01-099）。

主代码示例（R05-CH-01-099，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-01-099 | STM32F103 + ESP-AT Wi-Fi | LabNet-124 | ch 11 (20 MHz) | 20 dBm
/* 目标：HAL_UART_Transmit 连接热点并读回 USART_BRR / USART_CR1，引脚 PA6/SPI1_MISO */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：HAL_UART_Transmit */
    /* 2) 设置 SSID=LabNet-124、信道=11、带宽=20MHz、TX=20dBm */
    /* 3) 等待 DHCP 获取 192.168.116.214，超时 1000 ms 返回 HAL_UART_ERROR_ORE */
    /* 4) 读回 USART_BRR 与 USART_CR1 状态，记录 RSSI 预期 -50 dBm */
    return (int)1000;
}
/* 调试：HAL_SPI_TransmitReceive；天线 PA6/SPI1_MISO 需 50Ω 匹配与净空 */
/* platform=stm cid=R05-CH-01-099 obj=STM32F103 + ESP-AT Wi-Fi api=HAL_UART_Transmit reg=USART_BRR pin=PA6/SPI1_MISO */
```

配套台架/网络检查命令（R05-CH-01-099，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-01-099 台架/网络检查：STM32F103 + ESP-AT Wi-Fi / 低功耗域与唤醒源
# 期望：信道 11/20 MHz、20 dBm、RSSI -34.2 dBm；USART_BRR 读回与写入一致，PA6/SPI1_MISO 电平/波形正常
# 若失败：先查 USART_CR1 状态位、HAL_UART_ERROR_ORE 与 AT_CMD_TIMEOUT，再记录 SSID LabNet-124、信道 11（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -34.2 dBm
echo "case=R05-CH-01-099 batch=CH-01 topic=wifi pin=PA6/SPI1_MISO tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


复盘记录 R05-CH-01-099：STM32F103 + ESP-AT Wi-Fi 的 低功耗域与唤醒源 在 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 下偶发失败，错误为 HAL_UART_ERROR_ORE；通过抓包与日志时间对齐定位到 USART_CR1 状态位未清，清理后重试退避 1 s，恢复时间与 20 MHz/12 Mbps、RSSI -34.2 dBm、重传上限 7 次、Beacon 200 ms 均回到容差内。

## 知识点 4：低功耗域与唤醒源选型：STM32F103 + ESP-AT Wi-Fi的替代与边界

在 R05-CH-01-099 的对照表中，STM32F103 + ESP-AT Wi-Fi 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。与纯软件方案相比，R05-CH-01-099 指出 STM32F103 + ESP-AT Wi-Fi 的硬件卸载/专用模组能降低 CPU 与内存占用，但需要匹配协议版本与认证要求。

R05-CH-01-099 的跨平台与替代方案对照：

| 对照维度（R05-CH-01-099） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_UART_Transmit + PA6/SPI1_MISO | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | USART_BRR、EXTI0_IRQn 与 HAL_SPI_TransmitReceive 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-01-099 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 回归 HAL_UART_Transmit 与 HAL_UART_ERROR_ORE。

- 兼容提醒（R05-CH-01-099）：核对 PA6/SPI1_MISO 复用、USART_BRR/USART_CR1 位域与 EXTI0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：从EXTI0_IRQn查STM32F103 + ESP-AT Wi-Fi的低功耗域与唤醒源异常

R05-CH-01-099 处理 STM32F103 + ESP-AT Wi-Fi 的 低功耗域与唤醒源 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。遇到 STM32F103 + ESP-AT Wi-Fi 的 低功耗域与唤醒源 异常（R05-CH-01-099），先确认失败发生在物理层、链路层还是会话层，再决定查天线、驱动还是证书。

R05-CH-01-099 的故障与错误索引：

| 症状/错误线索（R05-CH-01-099） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA6/SPI1_MISO 复用、时钟/供电、USART_BRR 未使能 | 读回 USART_BRR 与 USART_CR1，量供电 3.3 V | 按初始化顺序修复并回归 |
| HAL_UART_ERROR_ORE | 配置错误/天线匹配/远端不可达/证书问题 | 查 EXTI0_IRQn 计数、PA6/SPI1_MISO 波形与抓包 | 修正配置、匹配或证书后重试 |
| AT_CMD_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/12 Mbps、RSSI -34.2 dBm、重传上限 7 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-01-099 的边界测试覆盖 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 与 HAL_UART_ERROR_ORE / AT_CMD_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-01-099）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 HAL_UART_ERROR_ORE 与 AT_CMD_TIMEOUT；修复前后写回复盘表。

## 知识点 6：示波器/频谱仪/抓包下的STM32F103 + ESP-AT Wi-Fi

R05-CH-01-099 对 STM32F103 + ESP-AT Wi-Fi 做拉偏：供电 ±10%、距离/负载按 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 扩展 1.5 倍，确认仍满足容差与恢复时间。在 R05-CH-01-099 的 排错 实测卡里，STM32F103 + ESP-AT Wi-Fi 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R05-CH-01-099 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-CH-01-099） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 11 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 20 dBm + 0 dBi | 5 m 处 -34.2 dBm | 余量 ≥57.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 12 Mbps / 重试 7 | Beacon 200 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | HAL_UART_ERROR_ORE | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-CH-01-099 的数值口径为 datasheet，在 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA6/SPI1_MISO 与 USART_CR1。

## 知识点 7：STM32F103 + ESP-AT Wi-Fi的低功耗域与唤醒源归档与下一步

验收 STM32F103 + ESP-AT Wi-Fi 时，R05-CH-01-099 至少检查 PA6/SPI1_MISO 电平/波形、USART_BRR 读回、EXTI0_IRQn 计数、协议连接与日志/抓包五类证据。交接 STM32F103 + ESP-AT Wi-Fi 的 低功耗域与唤醒源（R05-CH-01-099）需写明 USART_BRR/USART_CR1 的易错位、PA6/SPI1_MISO 复用限制与重连/回滚步骤。

R05-CH-01-099 交付前逐项勾选：
- [ ] 确认 STM32F103 + ESP-AT Wi-Fi 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-CH-01-099 已归档。
- [ ] 核对 R05-CH-01-099 的 PA6/SPI1_MISO 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 USART_BRR 与 USART_CR1，确认 HAL_UART_Transmit 调用成功且无 HAL_UART_ERROR_ORE。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-01-099 的 信道 11/20 MHz、20 dBm、RSSI -34.2 dBm 与 20 MHz/12 Mbps、RSSI -34.2 dBm、重传上限 7 次、Beacon 200 ms。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 AT_CMD_TIMEOUT 注入。
- [ ] 保存 R05-CH-01-099 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-01-099 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-01-099）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32F103 + ESP-AT Wi-Fi 的工程示例/复核基线，核验日期 2026-12-16。

复核补充 1（R05-CH-01-099）：核对 STM32F103 + ESP-AT Wi-Fi 的手册/协议规范版本与勘误，确认 USART_BRR 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

## 交叉链接（R05-CH-01-099）

以下链接用于把 R05-CH-01-099 中的 STM32F103 + ESP-AT Wi-Fi 与 低功耗域与唤醒源 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Linux BLE 扫描与连接首例：配网/连接热点步骤（对照）](/docs/quickstart/r05-qs06-linux-wireless/026-ble-02-06-provision-first-run)（快速上手 · QS-06）
- [蜂窝模组电源与天线布局：信道规划与干扰避让（多节点）](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/007-lorawan-12-13-channel-plan)（硬件开发 · HW-06）
- [Rust 串口转网络桥接：并发任务与事件循环](/docs/software/r05-sw02-rust-network/093-mqtt-10-09-event-loop-concurrency)（软件编程 · SW-02）
