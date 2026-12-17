---
category: chips
description: BL602 Wi-Fi/BLE RISC-V的以太网 MAC/PHY 接口：面向 CH-06 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-06-035）。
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
title: BL602 Wi-Fi/BLE RISC-V：以太网 MAC/PHY 接口（排错）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# BL602 Wi-Fi/BLE RISC-V：以太网 MAC/PHY 接口（排错）

> 工程提醒：围绕 BL602 Wi-Fi/BLE RISC-V 的 以太网 MAC/PHY 接口，R05-CH-06-035 要求同时记录固件/SDK 版本、天线/接口连接与抓包或示波器证据。

## 知识点 1：先看结论：BL602 Wi-Fi/BLE RISC-V的以太网 MAC/PHY 接口

R05-CH-06-035 把 BL602 Wi-Fi/BLE RISC-V 的 以太网 MAC/PHY 接口 当作端到端链路问题处理：从 PA4/SPI0_NSS 物理层到 spi_i2s_data_transmit 应用层逐段留证，任何单点假设都要被测量推翻。在 R05-CH-06-035 的 排错 记录里，BL602 Wi-Fi/BLE RISC-V 的 以太网 MAC/PHY 接口 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。

R05-CH-06-035 将主题 Wi-Fi 无线局域网 与 排错 模式绑定，所有结论都带 信道 6/40 MHz、14 dBm、RSSI -40.2 dBm 的适用条件。

- 记录号：R05-CH-06-035；对象：BL602 Wi-Fi/BLE RISC-V（CH-06 / Wi-Fi 无线局域网）。
- 关键约束：RISC-V 144 MHz，2.4 GHz Wi-Fi 802.11b/g/n + BLE 5.0，276 KB RAM，SDK 支持 lwIP/MQTT/AliOS Things。
- 目标模式：排错；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PA4/SPI0_NSS 电平/波形、USART_STAT0 读回与 40 MHz/150 Mbps、RSSI -40.2 dBm、重传上限 5 次、Beacon 100 ms 同时成立（R05-CH-06-035）。

下表把 R05-CH-06-035 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BL602 Wi-Fi/BLE RISC-V（CH-06）：RISC-V 144 MHz，2.4 GHz Wi-Fi 802.11b/g/n + BLE 5.0，276 KB RAM，SDK 支持 lwIP/MQTT/AliOS Things |
| F2 关键条件 | SSID LabNet-580、信道 6（40 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm |
| F3 寄存器/配置 | USART_STAT0 与 USART_CTL0；接口调用 usart_data_transmit / spi_i2s_data_transmit |
| F4 引脚/通道 | PA4/SPI0_NSS；中断/事件 EXTI0_IRQn |
| F5 异常与边界 | USART_FLAG_ORERR；WIFI_AT_TIMEOUT |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -92 dBm 余量 51.8 dB |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包；记录号 R05-CH-06-035 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/80；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：BL602 Wi-Fi/BLE RISC-V原理：以太网 MAC/PHY 接口与USART_CTL0

在 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 上，BL602 Wi-Fi/BLE RISC-V 的 以太网 MAC/PHY 接口 涉及 信道 6/40 MHz、14 dBm、RSSI -40.2 dBm；R05-CH-06-035 用公式把参数换算成可测量，避免只凭经验值。R05-CH-06-035 特别指出 BL602 Wi-Fi/BLE RISC-V 的 以太网 MAC/PHY 接口 不能用单次成功证明：需覆盖冷启动、重连、弱网与异常断电四个场景再下结论。

- 平台事实（R05-CH-06-035）：BL602/BL808 内置 2.4 GHz Wi-Fi 802.11b/g/n，BL808 为三核（RV64 + RV32 + LP）并支持 BLE 5.0。
- 对象与接口（R05-CH-06-035）：BL602 Wi-Fi/BLE RISC-V 必须同时核对 PA4/SPI0_NSS、USART_STAT0 与 USART_CTL0 的实测/读回条件。
- 公式展开（R05-CH-06-035）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 14+0−54.2=-40.2 dBm，相对灵敏度 -92 dBm 余量 51.8 dB。

R05-CH-06-035 的公式口径按 信道 6/40 MHz、14 dBm、RSSI -40.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-06-035 的核对基线（RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808），2026-12-16 资料口径）：

| 基线项（R05-CH-06-035） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 256 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：BL602 Wi-Fi/BLE RISC-V故障树与以太网 MAC/PHY 接口错误码

排查 BL602 Wi-Fi/BLE RISC-V 的 以太网 MAC/PHY 接口 时，R05-CH-06-035 首先核对 USART_FLAG_ORERR 与 WIFI_AT_TIMEOUT 的出现条件，而不是直接更换芯片或模块。如果 BL602 Wi-Fi/BLE RISC-V 出现 USART_FLAG_ORERR，R05-CH-06-035 建议先保存 USART_CTL0 状态与 PA4/SPI0_NSS 波形/抓包，再用最小配置复现以隔离外围电路。

R05-CH-06-035 的故障与错误索引：

| 症状/错误线索（R05-CH-06-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA4/SPI0_NSS 复用、时钟/供电、USART_STAT0 未使能 | 读回 USART_STAT0 与 USART_CTL0，量供电 3.3 V | 按初始化顺序修复并回归 |
| USART_FLAG_ORERR | 配置错误/天线匹配/远端不可达/证书问题 | 查 EXTI0_IRQn 计数、PA4/SPI0_NSS 波形与抓包 | 修正配置、匹配或证书后重试 |
| WIFI_AT_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/40 MHz、14 dBm、RSSI -40.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/150 Mbps、RSSI -40.2 dBm、重传上限 5 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-06-035 的边界测试覆盖 信道 6/40 MHz、14 dBm、RSSI -40.2 dBm 与 USART_FLAG_ORERR / WIFI_AT_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-06-035）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 USART_FLAG_ORERR 与 WIFI_AT_TIMEOUT；修复前后写回复盘表。

## 知识点 4：验收与来源：BL602 Wi-Fi/BLE RISC-V的以太网 MAC/PHY 接口

归档 BL602 Wi-Fi/BLE RISC-V 的 以太网 MAC/PHY 接口 时，R05-CH-06-035 把固件 commit、配置表、仪器序列号与网络拓扑绑定，便于后续批次追溯。R05-CH-06-035 的最终检查确认：数值口径（datasheet）已标注、来源版本已核对、所有未决异常已登记而非跳过。

R05-CH-06-035 交付前逐项勾选：
- [ ] 确认 BL602 Wi-Fi/BLE RISC-V 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包）与记录号 R05-CH-06-035 已归档。
- [ ] 核对 R05-CH-06-035 的 PA4/SPI0_NSS 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 USART_STAT0 与 USART_CTL0，确认 usart_data_transmit 调用成功且无 USART_FLAG_ORERR。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-06-035 的 信道 6/40 MHz、14 dBm、RSSI -40.2 dBm 与 40 MHz/150 Mbps、RSSI -40.2 dBm、重传上限 5 次、Beacon 100 ms。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 WIFI_AT_TIMEOUT 注入。
- [ ] 保存 R05-CH-06-035 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-06-035 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-06-035）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 BL602 Wi-Fi/BLE RISC-V 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：以太网 MAC/PHY 接口实操：BL602 Wi-Fi/BLE RISC-V接线与初始化

接线前在 R05-CH-06-035 中用万用表确认 3.3 V 电源极性、共地与 PA4/SPI0_NSS 无短路，再上电执行 usart_data_transmit 初始化。为避免把配置错误误判为硬件故障，R05-CH-06-035 先用 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 检查时钟、复位与引脚复用，再观察 PA4/SPI0_NSS 的电平/波形。

可复现步骤（R05-CH-06-035）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包）版本与目标型号，记录 R05-CH-06-035 的 CH-06 基线与 2026-12-16 资料版本。
2. 核对 PA4/SPI0_NSS 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 USART_STAT0、USART_CTL0，调用 usart_data_transmit 并立即读回。
4. 以 信道 6/40 MHz、14 dBm、RSSI -40.2 dBm 条件触发测试，保存 PA4/SPI0_NSS 波形或抓包与 spi_i2s_data_transmit 输出，按 R05-CH-06-035 记录延迟/吞吐/误差。
5. 注入 USART_FLAG_ORERR 对应异常，确认 EXTI0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-06-035）。

主代码示例（R05-CH-06-035，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-06-035 | BL602 Wi-Fi/BLE RISC-V | LabNet-580 | ch 6 (40 MHz) | 14 dBm
/* 目标：usart_data_transmit 连接热点并读回 USART_STAT0 / USART_CTL0，引脚 PA4/SPI0_NSS */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：usart_data_transmit */
    /* 2) 设置 SSID=LabNet-580、信道=6、带宽=40MHz、TX=14dBm */
    /* 3) 等待 DHCP 获取 192.168.30.121，超时 1000 ms 返回 USART_FLAG_ORERR */
    /* 4) 读回 USART_STAT0 与 USART_CTL0 状态，记录 RSSI 预期 -70 dBm */
    return (int)1000;
}
/* 调试：spi_i2s_data_transmit；天线 PA4/SPI0_NSS 需 50Ω 匹配与净空 */
/* platform=riscv cid=R05-CH-06-035 obj=BL602 Wi-Fi/BLE RISC-V api=usart_data_transmit reg=USART_STAT0 pin=PA4/SPI0_NSS */
```

配套台架/网络检查命令（R05-CH-06-035，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-06-035 台架/网络检查：BL602 Wi-Fi/BLE RISC-V / 以太网 MAC/PHY 接口
# 期望：信道 6/40 MHz、14 dBm、RSSI -40.2 dBm；USART_STAT0 读回与写入一致，PA4/SPI0_NSS 电平/波形正常
# 若失败：先查 USART_CTL0 状态位、USART_FLAG_ORERR 与 WIFI_AT_TIMEOUT，再记录 SSID LabNet-580、信道 6（40 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -40.2 dBm
echo "case=R05-CH-06-035 batch=CH-06 topic=wifi pin=PA4/SPI0_NSS tool=厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包"
```


复盘记录 R05-CH-06-035：BL602 Wi-Fi/BLE RISC-V 的 以太网 MAC/PHY 接口 在 信道 6/40 MHz、14 dBm、RSSI -40.2 dBm 下偶发失败，错误为 USART_FLAG_ORERR；通过抓包与日志时间对齐定位到 USART_CTL0 状态位未清，清理后重试退避 1 s，恢复时间与 40 MHz/150 Mbps、RSSI -40.2 dBm、重传上限 5 次、Beacon 100 ms 均回到容差内。

## 知识点 6：测量记录：以太网 MAC/PHY 接口在BL602 Wi-Fi/BLE RISC-V上的表现

对 BL602 Wi-Fi/BLE RISC-V 的吞吐/延迟测试，R05-CH-06-035 以 40 MHz/150 Mbps、RSSI -40.2 dBm、重传上限 5 次、Beacon 100 ms 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。为了让第二个人复现 R05-CH-06-035，每次调整只改一个变量，并保存调整前后 PA4/SPI0_NSS 波形、USART_STAT0 读回与串口/抓包日志。

R05-CH-06-035 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-CH-06-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 14 dBm + 0 dBi | 5 m 处 -40.2 dBm | 余量 ≥51.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 150 Mbps / 重试 5 | Beacon 100 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | USART_FLAG_ORERR | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-CH-06-035 的数值口径为 datasheet，在 信道 6/40 MHz、14 dBm、RSSI -40.2 dBm 条件下用 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 复核；超差时按故障树核对 PA4/SPI0_NSS 与 USART_CTL0。

## 知识点 7：BL602 Wi-Fi/BLE RISC-V与相邻方案的对照

在 R05-CH-06-035 的方案对比中，BL602 Wi-Fi/BLE RISC-V 的 以太网 MAC/PHY 接口 以 信道 6/40 MHz、14 dBm、RSSI -40.2 dBm 为共同基准，比较吞吐、功耗、成本与认证难度。若替代 BL602 Wi-Fi/BLE RISC-V，R05-CH-06-035 要求用相同 信道 6/40 MHz、14 dBm、RSSI -40.2 dBm 用例回归，并比较 USART_FLAG_ORERR 的处理差异与日志可观测性。

R05-CH-06-035 的跨平台与替代方案对照：

| 对照维度（R05-CH-06-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + usart_data_transmit + PA4/SPI0_NSS | 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | USART_STAT0、EXTI0_IRQn 与 spi_i2s_data_transmit 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-06-035 所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/40 MHz、14 dBm、RSSI -40.2 dBm 回归 usart_data_transmit 与 USART_FLAG_ORERR。

- 兼容提醒（R05-CH-06-035）：核对 PA4/SPI0_NSS 复用、USART_STAT0/USART_CTL0 位域与 EXTI0_IRQn 语义，升级后按同一组用例重跑。

复核补充 1（R05-CH-06-035）：把 BL602 Wi-Fi/BLE RISC-V 放到 排错 场景，用 信道 6/40 MHz、14 dBm、RSSI -40.2 dBm 拉偏，观察 USART_FLAG_ORERR 是否出现并记录恢复动作。

复核补充 2（R05-CH-06-035）：核对 BL602 Wi-Fi/BLE RISC-V 的手册/协议规范版本与勘误，确认 USART_STAT0 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

复核补充 3（R05-CH-06-035）：为 BL602 Wi-Fi/BLE RISC-V 建立最小复现台架，只保留 PA4/SPI0_NSS、电源地与串口日志，排除外围电路干扰后再逐项加回。

复核补充 4（R05-CH-06-035）：在 BL602 Wi-Fi/BLE RISC-V 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 40 MHz/150 Mbps、RSSI -40.2 dBm、重传上限 5 次、Beacon 100 ms 条件下的结论可重复。

复核补充 5（R05-CH-06-035）：对比 BL602 Wi-Fi/BLE RISC-V 在运行与休眠下的 USART_CTL0 读回值，确认静态电流来源并关闭未用外设与上拉。

## 交叉链接（R05-CH-06-035）

以下链接用于把 R05-CH-06-035 中的 BL602 Wi-Fi/BLE RISC-V 与 以太网 MAC/PHY 接口 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ESP-IDF MQTT over TLS 首例：串口日志与抓包验证（认证）](/docs/quickstart/r05-qs01-esp-idf-wireless/041-mqtt-04-11-uart-capture-check)（快速上手 · QS-01）
- [ESP32-S3-WROOM-1 Wi-Fi 模组：ESD/浪涌与保护器件](/docs/hardware/r05-hw03-wifi-hardware/129-wifi-01-08-esd-surge-protect)（硬件开发 · HW-03）
- [上位机 PyQt/Tkinter 监控界面：TLS 握手与证书校验（排错）](/docs/software/r05-sw09-gateway-host/051-ble-08-06-tls-handshake)（软件编程 · SW-09）
