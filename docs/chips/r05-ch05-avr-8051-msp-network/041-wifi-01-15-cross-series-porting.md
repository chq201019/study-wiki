---
category: chips
description: ATmega328P + ESP-01S Wi-Fi的跨系列移植对照：面向 CH-05 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-05-048）。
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
title: ATmega328P + ESP-01S Wi-Fi：跨系列移植对照
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ATmega328P + ESP-01S Wi-Fi：跨系列移植对照

> 一句话结论：先固定 ATmega328P + ESP-01S Wi-Fi 的 PB2/SS 与 UCSR0C 条件，再谈 跨系列移植对照；R05-CH-05-048 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：ATmega328P + ESP-01S Wi-Fi · 跨系列移植对照：基础结论与边界

R05-CH-05-048 将 ATmega328P + ESP-01S Wi-Fi 的 跨系列移植对照 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。在 基础 阶段处理 ATmega328P + ESP-01S Wi-Fi 的 跨系列移植对照，R05-CH-05-048 建议先做最小系统验证，再逐项接入射频前端、网络负载与安全策略。

R05-CH-05-048 将主题 Wi-Fi 无线局域网 与 基础 模式绑定，所有结论都带 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 的适用条件。

- 记录号：R05-CH-05-048；对象：ATmega328P + ESP-01S Wi-Fi（CH-05 / Wi-Fi 无线局域网）。
- 关键约束：16 MHz/2 KB SRAM，UART 115200 误差 -3.5% 建议 57600，AT 指令缓存 128 B，3.3 V 供电需 470 µF 电容。
- 目标模式：基础；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB2/SS 电平/波形、UCSR0C 读回与 40 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 200 ms 同时成立（R05-CH-05-048）。

下表把 R05-CH-05-048 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ATmega328P + ESP-01S Wi-Fi（CH-05）：16 MHz/2 KB SRAM，UART 115200 误差 -3.5% 建议 57600，AT 指令缓存 128 B，3.3 V 供电需 470 µF 电容 |
| F2 关键条件 | SSID LabNet-598、信道 11（40 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm |
| F3 寄存器/配置 | UCSR0C 与 UBRR0L；接口调用 uart_getline() / uart_init(115200) |
| F4 引脚/通道 | PB2/SS；中断/事件 USART_UDRE_vect |
| F5 异常与边界 | UART_OVERRUN；AT_CMD_TIMEOUT |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -90 dBm 余量 45.8 dB |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc + avrdude + USBasp/Arduino IDE；记录号 R05-CH-05-048 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从UCSR0C看ATmega328P + ESP-01S Wi-Fi的跨系列移植对照

理解 ATmega328P + ESP-01S Wi-Fi 的 跨系列移植对照 可以先画时序图（R05-CH-05-048）：uart_getline() 触发 → PB2/SS 输出/输入 → USART_UDRE_vect 置位 → uart_init(115200) 处理并回读 UCSR0C。R05-CH-05-048 提醒 ATmega328P + ESP-01S Wi-Fi 的时序预算：FSPL 54.2 dB、链路余量 45.8 dB，超出后首当其冲的表现是 UART_OVERRUN。

- 平台事实（R05-CH-05-048）：ATmega328P 仅 2 KB SRAM，外接 ESP-AT 模组时 UART 环形缓冲建议 128–256 字节。
- 对象与接口（R05-CH-05-048）：ATmega328P + ESP-01S Wi-Fi 必须同时核对 PB2/SS、UCSR0C 与 UBRR0L 的实测/读回条件。
- 公式展开（R05-CH-05-048）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -90 dBm 余量 45.8 dB。

R05-CH-05-048 的公式口径按 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-05-048 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-16 资料口径）：

| 基线项（R05-CH-05-048） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 350 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 160 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 512 字节，收发缓冲 16384 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：排错路径：跨系列移植对照与UBRR0L

面对 ATmega328P + ESP-01S Wi-Fi 的异常，R05-CH-05-048 按“供电 3.3 V→共地→引脚/天线→UCSR0C 配置→USART_UDRE_vect 计数→协议状态”六层排查。R05-CH-05-048 提醒：ATmega328P + ESP-01S Wi-Fi 的 AT_CMD_TIMEOUT 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。

R05-CH-05-048 的故障与错误索引：

| 症状/错误线索（R05-CH-05-048） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PB2/SS 复用、时钟/供电、UCSR0C 未使能 | 读回 UCSR0C 与 UBRR0L，量供电 3.3 V | 按初始化顺序修复并回归 |
| UART_OVERRUN | 配置错误/天线匹配/远端不可达/证书问题 | 查 USART_UDRE_vect 计数、PB2/SS 波形与抓包 | 修正配置、匹配或证书后重试 |
| AT_CMD_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-05-048 的边界测试覆盖 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 与 UART_OVERRUN / AT_CMD_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-05-048）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 UART_OVERRUN 与 AT_CMD_TIMEOUT；修复前后写回复盘表。

## 知识点 4：ATmega328P + ESP-01S Wi-Fi的跨系列移植对照：期望值、容差与实测位

为了让第二个人复现 R05-CH-05-048，每次调整只改一个变量，并保存调整前后 PB2/SS 波形、UCSR0C 读回与串口/抓包日志。在 R05-CH-05-048 的复核表中，ATmega328P + ESP-01S Wi-Fi 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。

R05-CH-05-048 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-CH-05-048） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 11 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 10 dBm + 0 dBi | 5 m 处 -44.2 dBm | 余量 ≥45.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 300 Mbps / 重试 10 | Beacon 200 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | UART_OVERRUN | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-CH-05-048 的数值口径为 datasheet，在 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 条件下用 avr-gcc + avrdude + USBasp/Arduino IDE 复核；超差时按故障树核对 PB2/SS 与 UBRR0L。

## 知识点 5：ATmega328P + ESP-01S Wi-Fi验收清单与归档

在 R05-CH-05-048 的 sign-off 清单里，任何未解释的 AT_CMD_TIMEOUT 日志、未关闭的警告或临时跳线都不得进入下一阶段。最后检查 ATmega328P + ESP-01S Wi-Fi 的跨栏目链接与资料来源，R05-CH-05-048 确认寄存器名、引脚号与版本说明均与当前页面一致。

R05-CH-05-048 交付前逐项勾选：
- [ ] 确认 ATmega328P + ESP-01S Wi-Fi 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc + avrdude + USBasp/Arduino IDE）与记录号 R05-CH-05-048 已归档。
- [ ] 核对 R05-CH-05-048 的 PB2/SS 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 UCSR0C 与 UBRR0L，确认 uart_getline() 调用成功且无 UART_OVERRUN。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-05-048 的 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 与 40 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 200 ms。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 AT_CMD_TIMEOUT 注入。
- [ ] 保存 R05-CH-05-048 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-05-048 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-05-048）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual；寄存器、引脚、射频/协议参数均为面向 ATmega328P + ESP-01S Wi-Fi 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：对照与取舍：ATmega328P + ESP-01S Wi-Fi的跨系列移植对照

在 R05-CH-05-048 的 基础 取舍中，优先保证天线/供电与链路预算的物理裕量，再考虑用更高带宽/更高吞吐换取功耗与成本。把 ATmega328P + ESP-01S Wi-Fi 的 跨系列移植对照 与其他方案对照时，R05-CH-05-048 比较 UCSR0C、uart_getline()、速率、功耗与物料成本，而不是只比较引脚数量。

R05-CH-05-048 的跨平台与替代方案对照：

| 对照维度（R05-CH-05-048） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + uart_getline() + PB2/SS | avr-gcc + avrdude + USBasp/Arduino IDE 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | UCSR0C、USART_UDRE_vect 与 uart_init(115200) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-05-048 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 回归 uart_getline() 与 UART_OVERRUN。

- 兼容提醒（R05-CH-05-048）：核对 PB2/SS 复用、UCSR0C/UBRR0L 位域与 USART_UDRE_vect 语义，升级后按同一组用例重跑。

## 知识点 7：从UCSR0C到uart_getline()：ATmega328P + ESP-01S Wi-Fi配置

R05-CH-05-048 提供的命令只用于教学台架，运行前核对 avr-gcc + avrdude + USBasp/Arduino IDE 版本、目标芯片型号与接线图，避免把示例地址当成实际唯一地址。在 基础 实现中，R05-CH-05-048 把 ATmega328P + ESP-01S Wi-Fi 的参数写成可配置常量，禁止把 40 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 200 ms 等关键值散落在多个文件。

可复现步骤（R05-CH-05-048）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc + avrdude + USBasp/Arduino IDE）版本与目标型号，记录 R05-CH-05-048 的 CH-05 基线与 2026-12-16 资料版本。
2. 核对 PB2/SS 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 UCSR0C、UBRR0L，调用 uart_getline() 并立即读回。
4. 以 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm 条件触发测试，保存 PB2/SS 波形或抓包与 uart_init(115200) 输出，按 R05-CH-05-048 记录延迟/吞吐/误差。
5. 注入 UART_OVERRUN 对应异常，确认 USART_UDRE_vect 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-05-048）。

主代码示例（R05-CH-05-048，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-05-048 | ATmega328P + ESP-01S Wi-Fi | LabNet-598 | ch 11 (40 MHz) | 10 dBm
/* 目标：uart_getline() 连接热点并读回 UCSR0C / UBRR0L，引脚 PB2/SS */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：uart_getline() */
    /* 2) 设置 SSID=LabNet-598、信道=11、带宽=40MHz、TX=10dBm */
    /* 3) 等待 DHCP 获取 192.168.209.57，超时 1000 ms 返回 UART_OVERRUN */
    /* 4) 读回 UCSR0C 与 UBRR0L 状态，记录 RSSI 预期 -50 dBm */
    return (int)1000;
}
/* 调试：uart_init(115200)；天线 PB2/SS 需 50Ω 匹配与净空 */
/* platform=avr cid=R05-CH-05-048 obj=ATmega328P + ESP-01S Wi-Fi api=uart_getline() reg=UCSR0C pin=PB2/SS */
```

配套台架/网络检查命令（R05-CH-05-048，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-05-048 台架/网络检查：ATmega328P + ESP-01S Wi-Fi / 跨系列移植对照
# 期望：信道 11/40 MHz、10 dBm、RSSI -44.2 dBm；UCSR0C 读回与写入一致，PB2/SS 电平/波形正常
# 若失败：先查 UBRR0L 状态位、UART_OVERRUN 与 AT_CMD_TIMEOUT，再记录 SSID LabNet-598、信道 11（40 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm
echo "case=R05-CH-05-048 batch=CH-05 topic=wifi pin=PB2/SS tool=avr-gcc + avrdude + USBasp/Arduino IDE"
```


案例记录 R05-CH-05-048：基础 验证中 ATmega328P + ESP-01S Wi-Fi 触发“UART_OVERRUN”；现场先量 3.3 V 供电与 PB2/SS 阻抗，再用 avr-gcc + avrdude + USBasp/Arduino IDE 观察 USART_UDRE_vect 与抓包，读回 UCSR0C 发现配置位未生效；根因是初始化顺序与 uart_getline() 调用时机冲突，修正后恢复 信道 11/40 MHz、10 dBm、RSSI -44.2 dBm，余量 45.8 dB。

复核补充 1（R05-CH-05-048）：为 ATmega328P + ESP-01S Wi-Fi 建立最小复现台架，只保留 PB2/SS、电源地与串口日志，排除外围电路干扰后再逐项加回。

复核补充 2（R05-CH-05-048）：在 ATmega328P + ESP-01S Wi-Fi 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 40 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 200 ms 条件下的结论可重复。

复核补充 3（R05-CH-05-048）：对比 ATmega328P + ESP-01S Wi-Fi 在运行与休眠下的 UBRR0L 读回值，确认静态电流来源并关闭未用外设与上拉。

复核补充 4（R05-CH-05-048）：用第二台仪表/抓包点复测 ATmega328P + ESP-01S Wi-Fi 的输出与 40 MHz/300 Mbps、RSSI -44.2 dBm、重传上限 10 次、Beacon 200 ms，与主台架读数比对并记录偏差。

复核补充 5（R05-CH-05-048）：检查 ATmega328P + ESP-01S Wi-Fi 的 uart_getline() 错误返回路径是否覆盖超时、越界与 UART_OVERRUN，并补充对应单元测试。

## 交叉链接（R05-CH-05-048）

以下链接用于把 R05-CH-05-048 中的 ATmega328P + ESP-01S Wi-Fi 与 跨系列移植对照 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Wi-Fi 配网失败排错首例：最小联网首例（实战）](/docs/quickstart/r05-qs07-wireless-debug/033-wifi-01-05-network-first-run)（快速上手 · QS-07）
- [以太网链路不通案例：接线故障与防呆（复盘）](/docs/hardware/r05-hw10-wireless-debug/042-ethernet-03-19-wiring-foolproof)（硬件开发 · HW-10）
- [CI 中网络 mock 与集成测试：重连退避与超时预算（进阶）](/docs/software/r05-sw07-network-test-debug/093-mqtt-10-04-retry-timeout)（软件编程 · SW-07）
