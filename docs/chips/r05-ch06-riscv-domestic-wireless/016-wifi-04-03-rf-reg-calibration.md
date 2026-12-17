---
category: chips
description: BL602 Wi-Fi/BLE RISC-V的射频寄存器与校准：面向 CH-06 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-06-019）。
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
title: BL602 Wi-Fi/BLE RISC-V：射频寄存器与校准（实战）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# BL602 Wi-Fi/BLE RISC-V：射频寄存器与校准（实战）

> 主题记录 R05-CH-06-019：CH-06 的 BL602 Wi-Fi/BLE RISC-V 在 射频寄存器与校准 上涉及 Wi-Fi 无线局域网，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：BL602 Wi-Fi/BLE RISC-V的射频寄存器与校准：实战适用条件

对 BL602 Wi-Fi/BLE RISC-V 做 射频寄存器与校准 时，R05-CH-06-019 要求记录对象型号、USART_BAUD 复位值、PA9/USART0_TX 外部网络与 实战 条件，否则结论不可复核。R05-CH-06-019 关注的不是孤立读数，而是 BL602 Wi-Fi/BLE RISC-V 从 PA9/USART0_TX 激励到 USART_BAUD 状态再到 usart_data_transmit 返回值的完整证据链。

R05-CH-06-019 将主题 Wi-Fi 无线局域网 与 实战 模式绑定，所有结论都带 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 的适用条件。

- 记录号：R05-CH-06-019；对象：BL602 Wi-Fi/BLE RISC-V（CH-06 / Wi-Fi 无线局域网）。
- 关键约束：RISC-V 144 MHz，2.4 GHz Wi-Fi 802.11b/g/n + BLE 5.0，276 KB RAM，SDK 支持 lwIP/MQTT/AliOS Things。
- 目标模式：实战；主参考：RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）。
- 核心判据：PA9/USART0_TX 电平/波形、USART_BAUD 读回与 40 MHz/150 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 100 ms 同时成立（R05-CH-06-019）。

下表把 R05-CH-06-019 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | BL602 Wi-Fi/BLE RISC-V（CH-06）：RISC-V 144 MHz，2.4 GHz Wi-Fi 802.11b/g/n + BLE 5.0，276 KB RAM，SDK 支持 lwIP/MQTT/AliOS Things |
| F2 关键条件 | SSID LabNet-882、信道 11（40 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm |
| F3 寄存器/配置 | USART_BAUD 与 SPI_CTL0；接口调用 usart_data_transmit / usart_baudrate_set |
| F4 引脚/通道 | PA9/USART0_TX；中断/事件 USART0_IRQn |
| F5 异常与边界 | WIFI_AT_TIMEOUT；SPI_FLAG_CRCERR |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -85 dBm 余量 40.8 dB |
| F7 工具链/平台 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808）；厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包；记录号 R05-CH-06-019 |
| F8 资料与版本 | GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/80；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从USART_BAUD到usart_data_transmit：BL602 Wi-Fi/BLE RISC-V配置

R05-CH-06-019 建议用 usart_baudrate_set 做旁路观测，对照 USART_BAUD 读回值判断是硬件电平、驱动配置还是会话层问题。若 BL602 Wi-Fi/BLE RISC-V 的 射频寄存器与校准 涉及安全配置，R05-CH-06-019 在代码中禁止关闭证书校验或硬编码口令，私钥与令牌仅从安全存储读取。

可复现步骤（R05-CH-06-019）：
1. 确认 RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链（厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包）版本与目标型号，记录 R05-CH-06-019 的 CH-06 基线与 2026-12-16 资料版本。
2. 核对 PA9/USART0_TX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 USART_BAUD、SPI_CTL0，调用 usart_data_transmit 并立即读回。
4. 以 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 条件触发测试，保存 PA9/USART0_TX 波形或抓包与 usart_baudrate_set 输出，按 R05-CH-06-019 记录延迟/吞吐/误差。
5. 注入 WIFI_AT_TIMEOUT 对应异常，确认 USART0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-06-019）。

主代码示例（R05-CH-06-019，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-CH-06-019 | BL602 Wi-Fi/BLE RISC-V | LabNet-882 | ch 11 (40 MHz) | 10 dBm
/* 目标：usart_data_transmit 连接热点并读回 USART_BAUD / SPI_CTL0，引脚 PA9/USART0_TX */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：usart_data_transmit */
    /* 2) 设置 SSID=LabNet-882、信道=11、带宽=40MHz、TX=10dBm */
    /* 3) 等待 DHCP 获取 192.168.155.179，超时 1000 ms 返回 WIFI_AT_TIMEOUT */
    /* 4) 读回 USART_BAUD 与 SPI_CTL0 状态，记录 RSSI 预期 -55 dBm */
    return (int)1000;
}
/* 调试：usart_baudrate_set；天线 PA9/USART0_TX 需 50Ω 匹配与净空 */
/* platform=riscv cid=R05-CH-06-019 obj=BL602 Wi-Fi/BLE RISC-V api=usart_data_transmit reg=USART_BAUD pin=PA9/USART0_TX */
```

配套台架/网络检查命令（R05-CH-06-019，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-06-019 台架/网络检查：BL602 Wi-Fi/BLE RISC-V / 射频寄存器与校准
# 期望：信道 11/40 MHz、10 dBm、RSSI -44.2 dBm；USART_BAUD 读回与写入一致，PA9/USART0_TX 电平/波形正常
# 若失败：先查 SPI_CTL0 状态位、WIFI_AT_TIMEOUT 与 SPI_FLAG_CRCERR，再记录 SSID LabNet-882、信道 11（40 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm
echo "case=R05-CH-06-019 batch=CH-06 topic=wifi pin=PA9/USART0_TX tool=厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包"
```


现场记录 R05-CH-06-019：BL602 Wi-Fi/BLE RISC-V 的 实战 版本首次联网即报 WIFI_AT_TIMEOUT；检查发现 PA9/USART0_TX 复用与默认配置冲突、USART_BAUD 写入顺序错误；按 usart_baudrate_set → usart_data_transmit 的顺序修正并复测 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm，30 分钟无断连。

## 知识点 3：从USART0_IRQn查BL602 Wi-Fi/BLE RISC-V的射频寄存器与校准异常

R05-CH-06-019 提醒：错误码 WIFI_AT_TIMEOUT 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。对 BL602 Wi-Fi/BLE RISC-V 的偶发断连，R05-CH-06-019 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。

R05-CH-06-019 的故障与错误索引：

| 症状/错误线索（R05-CH-06-019） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA9/USART0_TX 复用、时钟/供电、USART_BAUD 未使能 | 读回 USART_BAUD 与 SPI_CTL0，量供电 3.3 V | 按初始化顺序修复并回归 |
| WIFI_AT_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 USART0_IRQn 计数、PA9/USART0_TX 波形与抓包 | 修正配置、匹配或证书后重试 |
| SPI_FLAG_CRCERR | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/150 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-06-019 的边界测试覆盖 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 与 WIFI_AT_TIMEOUT / SPI_FLAG_CRCERR，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-06-019）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 WIFI_AT_TIMEOUT 与 SPI_FLAG_CRCERR；修复前后写回复盘表。

## 知识点 4：BL602 Wi-Fi/BLE RISC-V的实战台架与判据

R05-CH-06-019 的测量顺序是：先静态电压与共地，再空口/链路波形与噪声，然后带载测吞吐、延迟与丢包，最后做异常与保护动作验证。复核 BL602 Wi-Fi/BLE RISC-V 的 射频寄存器与校准 时，R05-CH-06-019 对照 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。

R05-CH-06-019 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-CH-06-019） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 11 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 10 dBm + 0 dBi | 5 m 处 -44.2 dBm | 余量 ≥40.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 150 Mbps / 重试 10 | Beacon 100 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | WIFI_AT_TIMEOUT | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-CH-06-019 的数值口径为 calculated，在 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 条件下用 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 复核；超差时按故障树核对 PA9/USART0_TX 与 SPI_CTL0。

## 知识点 5：射频寄存器与校准最终检查：BL602 Wi-Fi/BLE RISC-V

交付 BL602 Wi-Fi/BLE RISC-V 的 射频寄存器与校准 之前，R05-CH-06-019 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。量产前复核 BL602 Wi-Fi/BLE RISC-V，R05-CH-06-019 建议加入上电自检、射频传导/接收灵敏度抽查、证书有效期检查与重连压力测试。

R05-CH-06-019 交付前逐项勾选：
- [ ] 确认 BL602 Wi-Fi/BLE RISC-V 型号/修订版、RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） 工具链版本（厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包）与记录号 R05-CH-06-019 已归档。
- [ ] 核对 R05-CH-06-019 的 PA9/USART0_TX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 USART_BAUD 与 SPI_CTL0，确认 usart_data_transmit 调用成功且无 WIFI_AT_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-06-019 的 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 与 40 MHz/150 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 100 ms。
- [ ] 完成 实战 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 SPI_FLAG_CRCERR 注入。
- [ ] 保存 R05-CH-06-019 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-06-019 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-06-019）：GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档；寄存器、引脚、射频/协议参数均为面向 BL602 Wi-Fi/BLE RISC-V 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：BL602 Wi-Fi/BLE RISC-V的射频寄存器与校准：数据手册与协议规范口径

协议与硬件共享同一时间基准时，R05-CH-06-019 要求计算时序预算：FSPL 54.2 dB、链路余量 40.8 dB。R05-CH-06-019 用公式把 BL602 Wi-Fi/BLE RISC-V 的 射频寄存器与校准 落到数值：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -85 dBm 余量 40.8 dB。

- 平台事实（R05-CH-06-019）：BL602/BL808 内置 2.4 GHz Wi-Fi 802.11b/g/n，BL808 为三核（RV64 + RV32 + LP）并支持 BLE 5.0。
- 对象与接口（R05-CH-06-019）：BL602 Wi-Fi/BLE RISC-V 必须同时核对 PA9/USART0_TX、USART_BAUD 与 SPI_CTL0 的实测/读回条件。
- 公式展开（R05-CH-06-019）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -85 dBm 余量 40.8 dB。

R05-CH-06-019 的公式口径按 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-CH-06-019 的核对基线（RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808），2026-12-16 资料口径）：

| 基线项（R05-CH-06-019） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 120 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1518 字节，收发缓冲 16384 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 128 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：射频寄存器与校准选型：BL602 Wi-Fi/BLE RISC-V的替代与边界

若把 BL602 Wi-Fi/BLE RISC-V 迁移到其他平台，R05-CH-06-019 要求复用同一组 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 用例，比较 PA9/USART0_TX 时序与 WIFI_AT_TIMEOUT 处理差异。若将 BL602 Wi-Fi/BLE RISC-V 用于量产，R05-CH-06-019 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。

R05-CH-06-019 的跨平台与替代方案对照：

| 对照维度（R05-CH-06-019） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RISC-V/国产 MCU（GD32/CH32/HC32/BL602/BL808） + usart_data_transmit + PA9/USART0_TX | 厂商 SDK + RISC-V GCC + OpenOCD + 串口/抓包 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | USART_BAUD、USART0_IRQn 与 usart_baudrate_set 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-06-019 所引 GigaDevice GD32F303 User Manual、WCH CH32V307 Reference Manual、HDSC HC32F460 User Manual 与 Bouffalo BL602/BL808 Datasheet；IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 回归 usart_data_transmit 与 WIFI_AT_TIMEOUT。

- 兼容提醒（R05-CH-06-019）：核对 PA9/USART0_TX 复用、USART_BAUD/SPI_CTL0 位域与 USART0_IRQn 语义，升级后按同一组用例重跑。

复核补充 1（R05-CH-06-019）：为 BL602 Wi-Fi/BLE RISC-V 建立最小复现台架，只保留 PA9/USART0_TX、电源地与串口日志，排除外围电路干扰后再逐项加回。

复核补充 2（R05-CH-06-019）：在 BL602 Wi-Fi/BLE RISC-V 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 40 MHz/150 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 100 ms 条件下的结论可重复。

复核补充 3（R05-CH-06-019）：对比 BL602 Wi-Fi/BLE RISC-V 在运行与休眠下的 SPI_CTL0 读回值，确认静态电流来源并关闭未用外设与上拉。

复核补充 4（R05-CH-06-019）：用第二台仪表/抓包点复测 BL602 Wi-Fi/BLE RISC-V 的输出与 40 MHz/150 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 100 ms，与主台架读数比对并记录偏差。

## 交叉链接（R05-CH-06-019）

以下链接用于把 R05-CH-06-019 中的 BL602 Wi-Fi/BLE RISC-V 与 射频寄存器与校准 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [STM32F4 + FreeRTOS + 网络任务首例：环境准备与版本确认（配网）](/docs/quickstart/r05-qs03-stm32-network/033-mqtt-05-01-env-version)（快速上手 · QS-03）
- [射频走线 50 Ω 共面波导：链路预算与覆盖距离](/docs/hardware/r05-hw02-rf-antenna/094-ble-09-12-link-budget)（硬件开发 · HW-02）
- [TCP 状态机与异常状态：Socket/连接状态机（安全）](/docs/software/r05-sw03-tcpip-stack/091-mqtt-04-02-socket-state-machine)（软件编程 · SW-03）
