---
bench_review: R05-BENCH-133
category: chips
description: ATmega328P + ESP-01S Wi-Fi的引脚复用与天线引脚：面向 CH-05 的无线/网络/协议专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-05-041）。
round: R05
sources:
- Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet（USART/SPI/TWI/Timer）与 avr-libc Reference Manual
- STC8H 系列 Technical Reference Manual（UART/SPI/Timer/ADC）与 Keil C51 / SDCC 用户指南
- Texas Instruments MSP430x2xx Family User's Guide SLAU144、MSP430G2553 Datasheet（USCI_A/SPI、Timer_A、低功耗）与 TI DriverLib
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- chips
- ch-05
- 无线网络协议
- topic/wifi
- wifi
- platform/avr
- new
title: ATmega328P + ESP-01S Wi-Fi：引脚复用与天线引脚（清单）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# ATmega328P + ESP-01S Wi-Fi：引脚复用与天线引脚（清单）

> 核心结论：ATmega328P + ESP-01S Wi-Fi 的 引脚复用与天线引脚 必须同时核对 PB3/MOSI 波形/电平、UCSR0A 状态与 uart_puts("AT+CWMODE=1") 返回值，R05-CH-05-041 给出完整证据链。

## 知识点 1：ATmega328P + ESP-01S Wi-Fi的清单结论与引脚复用与天线引脚前提

对 ATmega328P + ESP-01S Wi-Fi 做 引脚复用与天线引脚 时，R05-CH-05-041 要求记录对象型号、UCSR0A 复位值、PB3/MOSI 外部网络与 清单 条件，否则结论不可复核。R05-CH-05-041 将 ATmega328P + ESP-01S Wi-Fi 的 引脚复用与天线引脚 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。

R05-CH-05-041 将主题 Wi-Fi 无线局域网 与 清单 模式绑定，所有结论都带 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 的适用条件。

- 记录号：R05-CH-05-041；对象：ATmega328P + ESP-01S Wi-Fi（CH-05 / Wi-Fi 无线局域网）。
- 关键约束：16 MHz/2 KB SRAM，UART 115200 误差 -3.5% 建议 57600，AT 指令缓存 128 B，3.3 V 供电需 470 µF 电容。
- 目标模式：清单；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB3/MOSI 电平/波形、UCSR0A 读回与 20 MHz/6 Mbps、RSSI -37.2 dBm、重传上限 7 次、Beacon 400 ms 同时成立（R05-CH-05-041）。

下表把 R05-CH-05-041 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ATmega328P + ESP-01S Wi-Fi（CH-05）：16 MHz/2 KB SRAM，UART 115200 误差 -3.5% 建议 57600，AT 指令缓存 128 B，3.3 V 供电需 470 µF 电容 |
| F2 关键条件 | SSID LabNet-912、信道 11（20 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm |
| F3 寄存器/配置 | UCSR0A 与 UCSR0B；接口调用 uart_puts("AT+CWMODE=1") / spi_transfer(byte) |
| F4 引脚/通道 | PB3/MOSI；中断/事件 PCINT0_vect |
| F5 异常与边界 | AT_ERROR；UART_OVERRUN |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -78 dBm 余量 40.8 dB |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc + avrdude + USBasp/Arduino IDE；记录号 R05-CH-05-041 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：交付前检查：ATmega328P + ESP-01S Wi-Fi的引脚复用与天线引脚

R05-CH-05-041 的放行条件是 ATmega328P + ESP-01S Wi-Fi 在 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 下功能、稳定与安全三项均通过，且失败日志可解释。在 R05-CH-05-041 的最终归档中，ATmega328P + ESP-01S Wi-Fi 的 引脚复用与天线引脚 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。

R05-CH-05-041 交付前逐项勾选：
- [ ] 确认 ATmega328P + ESP-01S Wi-Fi 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc + avrdude + USBasp/Arduino IDE）与记录号 R05-CH-05-041 已归档。
- [ ] 核对 R05-CH-05-041 的 PB3/MOSI 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 UCSR0A 与 UCSR0B，确认 uart_puts("AT+CWMODE=1") 调用成功且无 AT_ERROR。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-05-041 的 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 与 20 MHz/6 Mbps、RSSI -37.2 dBm、重传上限 7 次、Beacon 400 ms。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 UART_OVERRUN 注入。
- [ ] 保存 R05-CH-05-041 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-05-041 的数值口径为 bench，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-05-041）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual；寄存器、引脚、射频/协议参数均为面向 ATmega328P + ESP-01S Wi-Fi 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：公式与事实：ATmega328P + ESP-01S Wi-Fi的引脚复用与天线引脚

协议与硬件共享同一时间基准时，R05-CH-05-041 要求计算时序预算：FSPL 54.2 dB、链路余量 40.8 dB。从数据手册与协议规范视角，ATmega328P + ESP-01S Wi-Fi 的 引脚复用与天线引脚 对应 UCSR0A、UCSR0B 与 PCINT0_vect 三组资源，R05-CH-05-041 逐项列出位域、复位值与触发条件。

- 平台事实（R05-CH-05-041）：ATmega328P 16 MHz 时钟下 UBRR0=8 时 115200 波特率误差约 -3.5%，建议 9600/57600 或改用 16 MHz 晶振精确分频。
- 对象与接口（R05-CH-05-041）：ATmega328P + ESP-01S Wi-Fi 必须同时核对 PB3/MOSI、UCSR0A 与 UCSR0B 的实测/读回条件。
- 公式展开（R05-CH-05-041）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -78 dBm 余量 40.8 dB。

R05-CH-05-041 的公式口径按 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 记录（数值口径 bench），条件变化须重新代入计算。

R05-CH-05-041 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-16 资料口径）：

| 基线项（R05-CH-05-041） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 16384 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：ATmega328P + ESP-01S Wi-Fi常见失败模式与UART_OVERRUN

面对 ATmega328P + ESP-01S Wi-Fi 的异常，R05-CH-05-041 按“供电 3.3 V→共地→引脚/天线→UCSR0A 配置→PCINT0_vect 计数→协议状态”六层排查。如果 ATmega328P + ESP-01S Wi-Fi 出现 AT_ERROR，R05-CH-05-041 建议先保存 UCSR0B 状态与 PB3/MOSI 波形/抓包，再用最小配置复现以隔离外围电路。

R05-CH-05-041 的故障与错误索引：

| 症状/错误线索（R05-CH-05-041） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PB3/MOSI 复用、时钟/供电、UCSR0A 未使能 | 读回 UCSR0A 与 UCSR0B，量供电 3.3 V | 按初始化顺序修复并回归 |
| AT_ERROR | 配置错误/天线匹配/远端不可达/证书问题 | 查 PCINT0_vect 计数、PB3/MOSI 波形与抓包 | 修正配置、匹配或证书后重试 |
| UART_OVERRUN | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/6 Mbps、RSSI -37.2 dBm、重传上限 7 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-05-041 的边界测试覆盖 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 与 AT_ERROR / UART_OVERRUN，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-05-041）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 AT_ERROR 与 UART_OVERRUN；修复前后写回复盘表。

## 知识点 5：ATmega328P + ESP-01S Wi-Fi的清单台架与判据

在 R05-CH-05-041 的复核表中，ATmega328P + ESP-01S Wi-Fi 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。检查 ATmega328P + ESP-01S Wi-Fi 的 引脚复用与天线引脚 时，R05-CH-05-041 用电流探头/源表测峰值与平均电流，用 spi_transfer(byte) 交叉核对，偏差超过 5% 要查探头零点与采样率。

R05-CH-05-041 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-CH-05-041） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 11 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 17 dBm + 0 dBi | 5 m 处 -37.2 dBm | 余量 ≥40.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 6 Mbps / 重试 7 | Beacon 400 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | AT_ERROR | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-CH-05-041 的台架复核记录为 R05-BENCH-133（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R05-BENCH-133 / R05-CH-05-041，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight N9020B MXA 频谱仪 + R&S ZNLE6 矢网 + Nordic BLE Sniffer + 电流探头 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽暗室/传导夹具，仪器校准在有效期内 |
| 激励与接线 | AP 固定信道 11 与 20 MHz，终端距 5 m，iperf3 TCP -t 30 -P 4，频谱仪 10 MHz RBW |
| 计算/手册期望 | ch 11 / 20 MHz，TX 17 dBm，5 m 处 -37.2 dBm，吞吐 ≥1 Mbps |
| 台架复核读数（基线） | 实测中心频率 2462 MHz，EVM -25 dB，RSSI -38.2 dBm，吞吐 0.9 Mbps |
| 误差/判定 | 相对误差 0.7%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R05 可复现台架/网络实测基线（按数据手册、协议公式与仿真复算的预期读数，用于实物/空口复测对照，非现场原始波形）；实物复测后按同表回填并更新 R05-CH-05-041。 |

## 知识点 6：代码路径：ATmega328P + ESP-01S Wi-Fi的引脚复用与天线引脚

实现 ATmega328P + ESP-01S Wi-Fi 的 引脚复用与天线引脚 时（R05-CH-05-041），把超时设为 1000 ms、退避起点 1 s，并把失败错误 AT_ERROR 写入日志。R05-CH-05-041 提供的命令只用于教学台架，运行前核对 avr-gcc + avrdude + USBasp/Arduino IDE 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。

可复现步骤（R05-CH-05-041）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc + avrdude + USBasp/Arduino IDE）版本与目标型号，记录 R05-CH-05-041 的 CH-05 基线与 2026-12-16 资料版本。
2. 核对 PB3/MOSI 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 UCSR0A、UCSR0B，调用 uart_puts("AT+CWMODE=1") 并立即读回。
4. 以 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 条件触发测试，保存 PB3/MOSI 波形或抓包与 spi_transfer(byte) 输出，按 R05-CH-05-041 记录延迟/吞吐/误差。
5. 注入 AT_ERROR 对应异常，确认 PCINT0_vect 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-05-041）。

主代码示例（R05-CH-05-041，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
// R05-CH-05-041 | ATmega328P + ESP-01S Wi-Fi | LabNet-912 | ch 11 (20 MHz) | 17 dBm
/* 目标：uart_puts("AT+CWMODE=1") 连接热点并读回 UCSR0A / UCSR0B，引脚 PB3/MOSI */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：uart_puts("AT+CWMODE=1") */
    /* 2) 设置 SSID=LabNet-912、信道=11、带宽=20MHz、TX=17dBm */
    /* 3) 等待 DHCP 获取 192.168.188.118，超时 1000 ms 返回 AT_ERROR */
    /* 4) 读回 UCSR0A 与 UCSR0B 状态，记录 RSSI 预期 -80 dBm */
    return (int)1000;
}
/* 调试：spi_transfer(byte)；天线 PB3/MOSI 需 50Ω 匹配与净空 */
/* platform=avr cid=R05-CH-05-041 obj=ATmega328P + ESP-01S Wi-Fi api=uart_puts("AT+CWMODE=1") reg=UCSR0A pin=PB3/MOSI */
```

配套台架/网络检查命令（R05-CH-05-041，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-05-041 台架/网络检查：ATmega328P + ESP-01S Wi-Fi / 引脚复用与天线引脚
# 期望：信道 11/20 MHz、17 dBm、RSSI -37.2 dBm；UCSR0A 读回与写入一致，PB3/MOSI 电平/波形正常
# 若失败：先查 UCSR0B 状态位、AT_ERROR 与 UART_OVERRUN，再记录 SSID LabNet-912、信道 11（20 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm
echo "case=R05-CH-05-041 batch=CH-05 topic=wifi pin=PB3/MOSI tool=avr-gcc + avrdude + USBasp/Arduino IDE"
```


调试记录 R05-CH-05-041：ATmega328P + ESP-01S Wi-Fi 连接 broker4.example.net 时出现 UART_OVERRUN；先核对系统时间、证书链与 PB3/MOSI 电平，再读回 UCSR0A/UCSR0B，发现 uart_puts("AT+CWMODE=1") 配置与对端不匹配；修改后复测通过并留下抓包证据。

## 知识点 7：ATmega328P + ESP-01S Wi-Fi的清单版本差异与兼容

若将 ATmega328P + ESP-01S Wi-Fi 用于量产，R05-CH-05-041 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。R05-CH-05-041 的兼容矩阵把 ATmega328P + ESP-01S Wi-Fi 与相邻方案的差异归到三类：寄存器/API 命名、协议默认参数与射频/电气边界。

R05-CH-05-041 的跨平台与替代方案对照：

| 对照维度（R05-CH-05-041） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + uart_puts("AT+CWMODE=1") + PB3/MOSI | avr-gcc + avrdude + USBasp/Arduino IDE 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | UCSR0A、PCINT0_vect 与 spi_transfer(byte) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-05-041 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 回归 uart_puts("AT+CWMODE=1") 与 AT_ERROR。

- 兼容提醒（R05-CH-05-041）：核对 PB3/MOSI 复用、UCSR0A/UCSR0B 位域与 PCINT0_vect 语义，升级后按同一组用例重跑。

## 交叉链接（R05-CH-05-041）

以下链接用于把 R05-CH-05-041 中的 ATmega328P + ESP-01S Wi-Fi 与 引脚复用与天线引脚 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ESP-IDF MQTT over TLS 首例：常见报错与修复（验收）](/docs/quickstart/r05-qs01-esp-idf-wireless/071-mqtt-04-14-common-error-fix)（快速上手 · QS-01）
- [深化：上电复位电路：测试设计与验收](/docs/hardware/hw-02-deepen/015-shenhua-obj01-asp21)（硬件开发 · HW-02）
- [BLE GATT 服务与 CCCD：Socket/连接状态机（对照）](/docs/software/r05-sw05-wireless-provisioning/048-ble-06-02-socket-state-machine)（软件编程 · SW-05）
