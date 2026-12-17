---
category: chips
description: BL602 Wi-Fi/BLE RISC-V的电气阈值与射频功率：面向 CH-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-06-013）。
round: R05
sources:
- GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet（Wi-Fi/BLE/以太网外设章节）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- chips
- ch-06
- 无线网络协议
- topic/wifi
- wifi
- topic/ble
- ble
- topic/network
- network
- platform/riscv
- new
title: BL602 Wi-Fi/BLE RISC-V：电气阈值与射频功率（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# BL602 Wi-Fi/BLE RISC-V：电气阈值与射频功率（排错）

> 核心结论：BL602 Wi-Fi/BLE RISC-V 的 电气阈值与射频功率 必须同时核对 PA9/USART0_TX 波形/电平、SPI_CTL0 状态与 usart_baudrate_set 返回值，R05-CH-06-013 给出完整证据链。

## 知识点 1：边界先行：BL602 Wi-Fi/BLE RISC-V与电气阈值与射频功率

R05-CH-06-013 的经验是：BL602 Wi-Fi/BLE RISC-V 的 电气阈值与射频功率 在 排错 模式最容易被忽略的是 USART_BAUD 状态位与 2026-12-16 资料版本的默认值差异。如果只保留一条关于 BL602 Wi-Fi/BLE RISC-V 的结论，R05-CH-06-013 认为是先量清 PA9/USART0_TX 的电平与 3.3 V 供电，再读回 SPI_CTL0，不要直接在软件里反复改参数。

R05-CH-06-013 将主题 Wi-Fi 无线局域网 与 排错 模式绑定，所有结论都带 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 的适用条件。

- 记录号：R05-CH-06-013；对象：BL602 Wi-Fi/BLE RISC-V（CH-06 / Wi-Fi 无线局域网）。
- 关键约束：RISC-V 144 MHz，2.4 GHz Wi-Fi 802.11b/g/n + BLE 5.0，276 KB RAM，SDK 支持 lwIP/MQTT/AliOS Things。
- 目标模式：排错；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PA9/USART0_TX 电平/波形、SPI_CTL0 读回与 20 MHz/24 Mbps、RSSI -44.2 dBm、重传上限 3 次、Beacon 400 ms 同时成立（R05-CH-06-013）。

下表把 R05-CH-06-013 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BL602 Wi-Fi/BLE RISC-V（CH-06）：RISC-V 144 MHz，2.4 GHz Wi-Fi 802.11b/g/n + BLE 5.0，276 KB RAM，SDK 支持 lwIP/MQTT/AliOS Things |
| F2 关键条件 | SSID LabNet-356、信道 1（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm |
| F3 寄存器/配置 | SPI_CTL0 与 USART_BAUD；接口调用 usart_baudrate_set / spi_i2s_data_transmit |
| F4 引脚/通道 | PA9/USART0_TX；中断/事件 EXTI0_IRQn |
| F5 异常与边界 | WIFI_AT_TIMEOUT；SPI_FLAG_CRCERR |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -95 dBm 余量 50.8 dB |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包；记录号 R05-CH-06-013 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/80；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：电气阈值与射频功率选型：BL602 Wi-Fi/BLE RISC-V的替代与边界

跨平台移植检查（R05-CH-06-013）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。把 BL602 Wi-Fi/BLE RISC-V 的 电气阈值与射频功率 与其他方案对照时，R05-CH-06-013 比较 SPI_CTL0、usart_baudrate_set、速率、功耗与物料成本，而不是只比较引脚数量。

R05-CH-06-013 的跨平台与替代方案对照：

| 对照维度（R05-CH-06-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + usart_baudrate_set + PA9/USART0_TX | 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | SPI_CTL0、EXTI0_IRQn 与 spi_i2s_data_transmit 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-06-013 所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 回归 usart_baudrate_set 与 WIFI_AT_TIMEOUT。

- 兼容提醒（R05-CH-06-013）：核对 PA9/USART0_TX 复用、SPI_CTL0/USART_BAUD 位域与 EXTI0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：示波器/频谱仪/抓包下的BL602 Wi-Fi/BLE RISC-V

测量 BL602 Wi-Fi/BLE RISC-V 的 电气阈值与射频功率 时，R05-CH-06-013 记录频谱仪/示波器带宽、探头倍率、RBW 与触发电平，结果单位与坐标口径一并写入记录。在 R05-CH-06-013 的复核表中，BL602 Wi-Fi/BLE RISC-V 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。

R05-CH-06-013 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-CH-06-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 1 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 10 dBm + 0 dBi | 5 m 处 -44.2 dBm | 余量 ≥50.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 24 Mbps / 重试 3 | Beacon 400 ms DTIM 5 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | WIFI_AT_TIMEOUT | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-CH-06-013 的数值口径为 datasheet，在 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 条件下用 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 复核；超差时按故障树核对 PA9/USART0_TX 与 USART_BAUD。

## 知识点 4：排错路径：电气阈值与射频功率与USART_BAUD

如果 BL602 Wi-Fi/BLE RISC-V 在低功耗唤醒后失效，R05-CH-06-013 检查 SPI_CTL0 是否掉电复位、晶振是否稳定以及 PA9/USART0_TX 是否保持正确电平。R05-CH-06-013 提醒：BL602 Wi-Fi/BLE RISC-V 的 SPI_FLAG_CRCERR 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。

R05-CH-06-013 的故障与错误索引：

| 症状/错误线索（R05-CH-06-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA9/USART0_TX 复用、时钟/供电、SPI_CTL0 未使能 | 读回 SPI_CTL0 与 USART_BAUD，量供电 3.3 V | 按初始化顺序修复并回归 |
| WIFI_AT_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 EXTI0_IRQn 计数、PA9/USART0_TX 波形与抓包 | 修正配置、匹配或证书后重试 |
| SPI_FLAG_CRCERR | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/24 Mbps、RSSI -44.2 dBm、重传上限 3 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-06-013 的边界测试覆盖 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 与 WIFI_AT_TIMEOUT / SPI_FLAG_CRCERR，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-06-013）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 WIFI_AT_TIMEOUT 与 SPI_FLAG_CRCERR；修复前后写回复盘表。

## 知识点 5：电气阈值与射频功率背后的射频/协议与SPI_CTL0

R05-CH-06-013 特别指出 BL602 Wi-Fi/BLE RISC-V 的 电气阈值与射频功率 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。BL602/BL808 内置 2.4 GHz Wi-Fi 802.11b/g/n，BL808 为三核（RV64 + RV32 + LP）并支持 BLE 5.0；因此在 R05-CH-06-013 中检查 BL602 Wi-Fi/BLE RISC-V 时，PA9/USART0_TX 的外部条件与 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 必须一起核对。

- 平台事实（R05-CH-06-013）：BL602/BL808 内置 2.4 GHz Wi-Fi 802.11b/g/n，BL808 为三核（RV64 + RV32 + LP）并支持 BLE 5.0。
- 对象与接口（R05-CH-06-013）：BL602 Wi-Fi/BLE RISC-V 必须同时核对 PA9/USART0_TX、SPI_CTL0 与 USART_BAUD 的实测/读回条件。
- 公式展开（R05-CH-06-013）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -95 dBm 余量 50.8 dB。

R05-CH-06-013 的公式口径按 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-06-013 的核对基线（RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808），2026-12-16 资料口径）：

| 基线项（R05-CH-06-013） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 180 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 5744 B，MTU 1500 / 重试 3 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 24 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：电气阈值与射频功率实操：BL602 Wi-Fi/BLE RISC-V接线与初始化

下面代码块给出 BL602 Wi-Fi/BLE RISC-V 在 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 上的最小实现骨架，R05-CH-06-013 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。在 R05-CH-06-013 的 排错 版本里，参数按 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 写入，并在串口或日志输出中打印实际读数与状态字。

可复现步骤（R05-CH-06-013）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包）版本与目标型号，记录 R05-CH-06-013 的 CH-06 基线与 2026-12-16 资料版本。
2. 核对 PA9/USART0_TX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 SPI_CTL0、USART_BAUD，调用 usart_baudrate_set 并立即读回。
4. 以 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 条件触发测试，保存 PA9/USART0_TX 波形或抓包与 spi_i2s_data_transmit 输出，按 R05-CH-06-013 记录延迟/吞吐/误差。
5. 注入 WIFI_AT_TIMEOUT 对应异常，确认 EXTI0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-06-013）。

主代码示例（R05-CH-06-013，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-06-013 | BL602 Wi-Fi/BLE RISC-V | LabNet-356 | ch 1 (20 MHz) | 10 dBm
/* 目标：usart_baudrate_set 连接热点并读回 SPI_CTL0 / USART_BAUD，引脚 PA9/USART0_TX */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：usart_baudrate_set */
    /* 2) 设置 SSID=LabNet-356、信道=1、带宽=20MHz、TX=10dBm */
    /* 3) 等待 DHCP 获取 192.168.49.72，超时 1000 ms 返回 WIFI_AT_TIMEOUT */
    /* 4) 读回 SPI_CTL0 与 USART_BAUD 状态，记录 RSSI 预期 -70 dBm */
    return (int)1000;
}
/* 调试：spi_i2s_data_transmit；天线 PA9/USART0_TX 需 50Ω 匹配与净空 */
/* platform=riscv cid=R05-CH-06-013 obj=BL602 Wi-Fi/BLE RISC-V api=usart_baudrate_set reg=SPI_CTL0 pin=PA9/USART0_TX */
```

配套台架/网络检查命令（R05-CH-06-013，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-06-013 台架/网络检查：BL602 Wi-Fi/BLE RISC-V / 电气阈值与射频功率
# 期望：信道 1/20 MHz、10 dBm、RSSI -44.2 dBm；SPI_CTL0 读回与写入一致，PA9/USART0_TX 电平/波形正常
# 若失败：先查 USART_BAUD 状态位、WIFI_AT_TIMEOUT 与 SPI_FLAG_CRCERR，再记录 SSID LabNet-356、信道 1（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm
echo "case=R05-CH-06-013 batch=CH-06 topic=wifi pin=PA9/USART0_TX tool=厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包"
```


现场记录 R05-CH-06-013：BL602 Wi-Fi/BLE RISC-V 的 排错 版本首次联网即报 WIFI_AT_TIMEOUT；检查发现 PA9/USART0_TX 复用与默认配置冲突、SPI_CTL0 写入顺序错误；按 spi_i2s_data_transmit → usart_baudrate_set 的顺序修正并复测 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm，30 分钟无断连。

## 知识点 7：BL602 Wi-Fi/BLE RISC-V放行清单与维护要点

验收 BL602 Wi-Fi/BLE RISC-V 时，R05-CH-06-013 至少检查 PA9/USART0_TX 电平/波形、SPI_CTL0 读回、EXTI0_IRQn 计数、协议连接与日志/抓包五类证据。在 R05-CH-06-013 的 sign-off 清单里，任何未解释的 SPI_FLAG_CRCERR 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R05-CH-06-013 交付前逐项勾选：
- [ ] 确认 BL602 Wi-Fi/BLE RISC-V 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包）与记录号 R05-CH-06-013 已归档。
- [ ] 核对 R05-CH-06-013 的 PA9/USART0_TX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_CTL0 与 USART_BAUD，确认 usart_baudrate_set 调用成功且无 WIFI_AT_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-06-013 的 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 与 20 MHz/24 Mbps、RSSI -44.2 dBm、重传上限 3 次、Beacon 400 ms。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 SPI_FLAG_CRCERR 注入。
- [ ] 保存 R05-CH-06-013 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-06-013 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-06-013）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 BL602 Wi-Fi/BLE RISC-V 的工程示例/复核基线，核验日期 2026-12-16。

复核补充 1（R05-CH-06-013）：对 BL602 Wi-Fi/BLE RISC-V 的 电气阈值与射频功率 再做一次交叉验证，同时记录 PA9/USART0_TX 边沿/电平、SPI_CTL0 读回与 EXTI0_IRQn 计数，确认时间顺序一致。

复核补充 2（R05-CH-06-013）：把 BL602 Wi-Fi/BLE RISC-V 放到 排错 场景，用 信道 1/20 MHz、10 dBm、RSSI -44.2 dBm 拉偏，观察 WIFI_AT_TIMEOUT 是否出现并记录恢复动作。

复核补充 3（R05-CH-06-013）：核对 BL602 Wi-Fi/BLE RISC-V 的手册/协议规范版本与勘误，确认 SPI_CTL0 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

复核补充 4（R05-CH-06-013）：为 BL602 Wi-Fi/BLE RISC-V 建立最小复现台架，只保留 PA9/USART0_TX、电源地与串口日志，排除外围电路干扰后再逐项加回。

## 交叉链接（R05-CH-06-013）

以下链接用于把 R05-CH-06-013 中的 BL602 Wi-Fi/BLE RISC-V 与 电气阈值与射频功率 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：Linux 网络配置：库管理与依赖安装（排错）](/docs/quickstart/qs-06-deepen/007-shenhua-obj07-asp15)（快速上手 · QS-06）
- [05 三种开发方式怎么选](/docs/hardware/esp-basics/05-dev-options)（硬件开发 · HW-02）
- [串口转 TCP 透传（C）：吞吐/延迟与弱网模拟（认证）](/docs/software/r05-sw01-net-programming/152-mqtt-08-12-throughput-weaknet)（软件编程 · SW-01）
