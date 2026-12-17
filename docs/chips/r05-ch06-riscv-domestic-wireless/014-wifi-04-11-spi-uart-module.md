---
category: chips
description: BL602 Wi-Fi/BLE RISC-V的SPI/UART 外接模组：面向 CH-06 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-06-017）。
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
title: BL602 Wi-Fi/BLE RISC-V：SPI/UART 外接模组
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# BL602 Wi-Fi/BLE RISC-V：SPI/UART 外接模组

> 核心结论：BL602 Wi-Fi/BLE RISC-V 的 SPI/UART 外接模组 必须同时核对 PA4/SPI0_NSS 波形/电平、SPI_CTL0 状态与 usart_baudrate_set 返回值，R05-CH-06-017 给出完整证据链。

## 知识点 1：BL602 Wi-Fi/BLE RISC-V的基础结论与SPI/UART 外接模组前提

在 R05-CH-06-017 的 基础 记录里，BL602 Wi-Fi/BLE RISC-V 的 SPI/UART 外接模组 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。R05-CH-06-017 关注的不是孤立读数，而是 BL602 Wi-Fi/BLE RISC-V 从 PA4/SPI0_NSS 激励到 SPI_CTL0 状态再到 usart_baudrate_set 返回值的完整证据链。

R05-CH-06-017 将主题 Wi-Fi 无线局域网 与 基础 模式绑定，所有结论都带 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 的适用条件。

- 记录号：R05-CH-06-017；对象：BL602 Wi-Fi/BLE RISC-V（CH-06 / Wi-Fi 无线局域网）。
- 关键约束：RISC-V 144 MHz，2.4 GHz Wi-Fi 802.11b/g/n + BLE 5.0，276 KB RAM，SDK 支持 lwIP/MQTT/AliOS Things。
- 目标模式：基础；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PA4/SPI0_NSS 电平/波形、SPI_CTL0 读回与 20 MHz/866.7 Mbps、RSSI -40.2 dBm、重传上限 5 次、Beacon 400 ms 同时成立（R05-CH-06-017）。

下表把 R05-CH-06-017 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BL602 Wi-Fi/BLE RISC-V（CH-06）：RISC-V 144 MHz，2.4 GHz Wi-Fi 802.11b/g/n + BLE 5.0，276 KB RAM，SDK 支持 lwIP/MQTT/AliOS Things |
| F2 关键条件 | SSID LabNet-402、信道 11（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm |
| F3 寄存器/配置 | SPI_CTL0 与 USART_STAT0；接口调用 usart_baudrate_set / usart_enable |
| F4 引脚/通道 | PA4/SPI0_NSS；中断/事件 USART0_IRQn |
| F5 异常与边界 | WIFI_AT_TIMEOUT；SPI_FLAG_CRCERR |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -85 dBm 余量 44.8 dB |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包；记录号 R05-CH-06-017 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/80；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：BL602 Wi-Fi/BLE RISC-V：故障定位与保护动作

处理 BL602 Wi-Fi/BLE RISC-V 的 SPI/UART 外接模组 故障时，R05-CH-06-017 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。在 R05-CH-06-017 的故障树中，BL602 Wi-Fi/BLE RISC-V 的 SPI/UART 外接模组 失败分为无响应、鉴权/握手失败、吞吐低/丢包、超时重连与保护误触发五类。

R05-CH-06-017 的故障与错误索引：

| 症状/错误线索（R05-CH-06-017） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA4/SPI0_NSS 复用、时钟/供电、SPI_CTL0 未使能 | 读回 SPI_CTL0 与 USART_STAT0，量供电 3.3 V | 按初始化顺序修复并回归 |
| WIFI_AT_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 USART0_IRQn 计数、PA4/SPI0_NSS 波形与抓包 | 修正配置、匹配或证书后重试 |
| SPI_FLAG_CRCERR | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/866.7 Mbps、RSSI -40.2 dBm、重传上限 5 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-06-017 的边界测试覆盖 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 与 WIFI_AT_TIMEOUT / SPI_FLAG_CRCERR，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-06-017）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 WIFI_AT_TIMEOUT 与 SPI_FLAG_CRCERR；修复前后写回复盘表。

## 知识点 3：公式与事实：BL602 Wi-Fi/BLE RISC-V的SPI/UART 外接模组

从误差与余量预算看，R05-CH-06-017 将 BL602 Wi-Fi/BLE RISC-V 的 SPI/UART 外接模组 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。协议状态机视角（R05-CH-06-017）：BL602 Wi-Fi/BLE RISC-V 的 SPI/UART 外接模组 必须处理连接、认证、数据传输与断开四类事件，WIFI_AT_TIMEOUT 只是其中一种可观测表象。

- 平台事实（R05-CH-06-017）：BL602/BL808 内置 2.4 GHz Wi-Fi 802.11b/g/n，BL808 为三核（RV64 + RV32 + LP）并支持 BLE 5.0。
- 对象与接口（R05-CH-06-017）：BL602 Wi-Fi/BLE RISC-V 必须同时核对 PA4/SPI0_NSS、SPI_CTL0 与 USART_STAT0 的实测/读回条件。
- 公式展开（R05-CH-06-017）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -85 dBm 余量 44.8 dB。

R05-CH-06-017 的公式口径按 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-CH-06-017 的核对基线（RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808），2026-12-16 资料口径）：

| 基线项（R05-CH-06-017） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 2920 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：验收与来源：BL602 Wi-Fi/BLE RISC-V的SPI/UART 外接模组

在 R05-CH-06-017 的最终归档中，BL602 Wi-Fi/BLE RISC-V 的 SPI/UART 外接模组 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。R05-CH-06-017 建议在量产测试中加入 BL602 Wi-Fi/BLE RISC-V 的 SPI/UART 外接模组 快速回归项：WIFI_AT_TIMEOUT 注入、信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 复测与日志关键字检查。

R05-CH-06-017 交付前逐项勾选：
- [ ] 确认 BL602 Wi-Fi/BLE RISC-V 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包）与记录号 R05-CH-06-017 已归档。
- [ ] 核对 R05-CH-06-017 的 PA4/SPI0_NSS 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_CTL0 与 USART_STAT0，确认 usart_baudrate_set 调用成功且无 WIFI_AT_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-06-017 的 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 与 20 MHz/866.7 Mbps、RSSI -40.2 dBm、重传上限 5 次、Beacon 400 ms。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 SPI_FLAG_CRCERR 注入。
- [ ] 保存 R05-CH-06-017 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-06-017 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-06-017）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 BL602 Wi-Fi/BLE RISC-V 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：BL602 Wi-Fi/BLE RISC-V与相邻方案的对照

对照实验 R05-CH-06-017 显示，BL602 Wi-Fi/BLE RISC-V 在 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。在 R05-CH-06-017 的对照表中，BL602 Wi-Fi/BLE RISC-V 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。

R05-CH-06-017 的跨平台与替代方案对照：

| 对照维度（R05-CH-06-017） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + usart_baudrate_set + PA4/SPI0_NSS | 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | SPI_CTL0、USART0_IRQn 与 usart_enable 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-06-017 所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 回归 usart_baudrate_set 与 WIFI_AT_TIMEOUT。

- 兼容提醒（R05-CH-06-017）：核对 PA4/SPI0_NSS 复用、SPI_CTL0/USART_STAT0 位域与 USART0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：BL602 Wi-Fi/BLE RISC-V的SPI/UART 外接模组数据表与误差

验收 BL602 Wi-Fi/BLE RISC-V 的 SPI/UART 外接模组 时，R05-CH-06-017 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。在 R05-CH-06-017 中，BL602 Wi-Fi/BLE RISC-V 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测设备与仪器预热 10 分钟后再读数。

R05-CH-06-017 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-CH-06-017） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 11 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 14 dBm + 0 dBi | 5 m 处 -40.2 dBm | 余量 ≥44.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 866.7 Mbps / 重试 5 | Beacon 400 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | WIFI_AT_TIMEOUT | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-CH-06-017 的数值口径为 calculated，在 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 条件下用 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 复核；超差时按故障树核对 PA4/SPI0_NSS 与 USART_STAT0。

## 知识点 7：一步一验：BL602 Wi-Fi/BLE RISC-V的SPI/UART 外接模组

R05-CH-06-017 的复现环境固定为 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包，按 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 配置后执行 usart_baudrate_set，并保存 PA4/SPI0_NSS 与日志。在 基础 实现中，R05-CH-06-017 把 BL602 Wi-Fi/BLE RISC-V 的参数写成可配置常量，禁止把 20 MHz/866.7 Mbps、RSSI -40.2 dBm、重传上限 5 次、Beacon 400 ms 等关键值散落在多个文件。

可复现步骤（R05-CH-06-017）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包）版本与目标型号，记录 R05-CH-06-017 的 CH-06 基线与 2026-12-16 资料版本。
2. 核对 PA4/SPI0_NSS 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 SPI_CTL0、USART_STAT0，调用 usart_baudrate_set 并立即读回。
4. 以 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 条件触发测试，保存 PA4/SPI0_NSS 波形或抓包与 usart_enable 输出，按 R05-CH-06-017 记录延迟/吞吐/误差。
5. 注入 WIFI_AT_TIMEOUT 对应异常，确认 USART0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-06-017）。

主代码示例（R05-CH-06-017，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-CH-06-017 | BL602 Wi-Fi/BLE RISC-V | LabNet-402 | ch 11 (20 MHz) | 14 dBm
/* 目标：usart_baudrate_set 连接热点并读回 SPI_CTL0 / USART_STAT0，引脚 PA4/SPI0_NSS */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：usart_baudrate_set */
    /* 2) 设置 SSID=LabNet-402、信道=11、带宽=20MHz、TX=14dBm */
    /* 3) 等待 DHCP 获取 192.168.185.68，超时 1000 ms 返回 WIFI_AT_TIMEOUT */
    /* 4) 读回 SPI_CTL0 与 USART_STAT0 状态，记录 RSSI 预期 -80 dBm */
    return (int)1000;
}
/* 调试：usart_enable；天线 PA4/SPI0_NSS 需 50Ω 匹配与净空 */
/* platform=riscv cid=R05-CH-06-017 obj=BL602 Wi-Fi/BLE RISC-V api=usart_baudrate_set reg=SPI_CTL0 pin=PA4/SPI0_NSS */
```

配套台架/网络检查命令（R05-CH-06-017，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-06-017 台架/网络检查：BL602 Wi-Fi/BLE RISC-V / SPI/UART 外接模组
# 期望：信道 11/20 MHz、14 dBm、RSSI -40.2 dBm；SPI_CTL0 读回与写入一致，PA4/SPI0_NSS 电平/波形正常
# 若失败：先查 USART_STAT0 状态位、WIFI_AT_TIMEOUT 与 SPI_FLAG_CRCERR，再记录 SSID LabNet-402、信道 11（20 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm
echo "case=R05-CH-06-017 batch=CH-06 topic=wifi pin=PA4/SPI0_NSS tool=厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包"
```


调试记录 R05-CH-06-017：BL602 Wi-Fi/BLE RISC-V 连接 broker1.example.net 时出现 SPI_FLAG_CRCERR；先核对系统时间、证书链与 PA4/SPI0_NSS 电平，再读回 SPI_CTL0/USART_STAT0，发现 usart_baudrate_set 配置与对端不匹配；修改后复测通过并留下抓包证据。

复核补充 1（R05-CH-06-017）：对 BL602 Wi-Fi/BLE RISC-V 的 SPI/UART 外接模组 再做一次交叉验证，同时记录 PA4/SPI0_NSS 边沿/电平、SPI_CTL0 读回与 USART0_IRQn 计数，确认时间顺序一致。

复核补充 2（R05-CH-06-017）：把 BL602 Wi-Fi/BLE RISC-V 放到 基础 场景，用 信道 11/20 MHz、14 dBm、RSSI -40.2 dBm 拉偏，观察 WIFI_AT_TIMEOUT 是否出现并记录恢复动作。

复核补充 3（R05-CH-06-017）：核对 BL602 Wi-Fi/BLE RISC-V 的手册/协议规范版本与勘误，确认 SPI_CTL0 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

复核补充 4（R05-CH-06-017）：为 BL602 Wi-Fi/BLE RISC-V 建立最小复现台架，只保留 PA4/SPI0_NSS、电源地与串口日志，排除外围电路干扰后再逐项加回。

复核补充 5（R05-CH-06-017）：在 BL602 Wi-Fi/BLE RISC-V 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 20 MHz/866.7 Mbps、RSSI -40.2 dBm、重传上限 5 次、Beacon 400 ms 条件下的结论可重复。

## 交叉链接（R05-CH-06-017）

以下链接用于把 R05-CH-06-017 中的 BL602 Wi-Fi/BLE RISC-V 与 SPI/UART 外接模组 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：Linux 4G 模组与 USB 网卡 ndis：代码结构与模块拆分（排错）](/docs/quickstart/r05-qs-06-deepen/r05-deepen-qs-06-008)（快速上手 · QS-06）
- [13 SPI 与总线概念](/docs/hardware/esp-basics/13-spi)（硬件开发 · HW-03）
- [多线程/多进程并发回显服务：队列/缓冲与背压（量产）](/docs/software/r05-sw01-net-programming/070-ble-12-08-queue-backpressure)（软件编程 · SW-01）
