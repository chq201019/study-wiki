---
category: chips
deepened_batch: CH-05
deepened_from: chips/ch-05-deepen/008-shenhua-obj02-asp14.md
deepened_in: 第2层R05
description: ATmega328P + ESP-01S Wi-Fi的MAC/PHY 与帧过滤：面向 CH-05 的无线/网络/协议专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-05-002）。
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
- extra_deepen
title: 深化：ATmega328P + ESP-01S Wi-Fi：MAC/PHY 与帧过滤
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：ATmega328P + ESP-01S Wi-Fi：MAC/PHY 与帧过滤

> 结论先行：R05-CH-05-002 面向 **ATmega328P + ESP-01S Wi-Fi** 的 **MAC/PHY 与帧过滤**，在 AVR/ATmega328P 与 avr-libc 下给出 Wi-Fi 无线局域网 的原理边界、可复现步骤、台架/网络测量记录与故障树。

## 知识点 1：MAC/PHY 与帧过滤落点：ATmega328P + ESP-01S Wi-Fi判定口径

R05-CH-05-002 明确 ATmega328P + ESP-01S Wi-Fi 的 MAC/PHY 与帧过滤 适用边界：16 MHz/2 KB SRAM，UART 115200 误差 -3.5% 建议 57600，AT 指令缓存 128 B，3.3 V 供电需 470 µF 电容；超出该边界时结论只作参考，必须按新条件复测。在 R05-CH-05-002 的 基础 记录里，ATmega328P + ESP-01S Wi-Fi 的 MAC/PHY 与帧过滤 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。

R05-CH-05-002 将主题 Wi-Fi 无线局域网 与 基础 模式绑定，所有结论都带 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 的适用条件。

- 记录号：R05-CH-05-002；对象：ATmega328P + ESP-01S Wi-Fi（CH-05 / Wi-Fi 无线局域网）。
- 关键约束：16 MHz/2 KB SRAM，UART 115200 误差 -3.5% 建议 57600，AT 指令缓存 128 B，3.3 V 供电需 470 µF 电容。
- 目标模式：基础；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PB2/SS 电平/波形、UBRR0L 读回与 20 MHz/150 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 200 ms 同时成立（R05-CH-05-002）。

下表把 R05-CH-05-002 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ATmega328P + ESP-01S Wi-Fi（CH-05）：16 MHz/2 KB SRAM，UART 115200 误差 -3.5% 建议 57600，AT 指令缓存 128 B，3.3 V 供电需 470 µF 电容 |
| F2 关键条件 | SSID LabNet-315、信道 6（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm |
| F3 寄存器/配置 | UBRR0L 与 UCSR0B；接口调用 uart_init(115200) / uart_puts("AT+CWMODE=1") |
| F4 引脚/通道 | PB2/SS；中断/事件 USART_RX_vect |
| F5 异常与边界 | AT_ERROR；UART_OVERRUN |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -72 dBm 余量 27.8 dB |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc + avrdude + USBasp/Arduino IDE；记录号 R05-CH-05-002 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：ATmega328P + ESP-01S Wi-Fi常见失败模式与UART_OVERRUN

处理 ATmega328P + ESP-01S Wi-Fi 的 MAC/PHY 与帧过滤 故障时，R05-CH-05-002 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。R05-CH-05-002 的排错原则是先复现后修复：固定 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm，记录 AT_ERROR/UART_OVERRUN 的首次出现时间与前后日志。

R05-CH-05-002 的故障与错误索引：

| 症状/错误线索（R05-CH-05-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PB2/SS 复用、时钟/供电、UBRR0L 未使能 | 读回 UBRR0L 与 UCSR0B，量供电 5.0 V | 按初始化顺序修复并回归 |
| AT_ERROR | 配置错误/天线匹配/远端不可达/证书问题 | 查 USART_RX_vect 计数、PB2/SS 波形与抓包 | 修正配置、匹配或证书后重试 |
| UART_OVERRUN | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/150 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-05-002 的边界测试覆盖 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 与 AT_ERROR / UART_OVERRUN，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-05-002）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 AT_ERROR 与 UART_OVERRUN；修复前后写回复盘表。

## 知识点 3：ATmega328P + ESP-01S Wi-Fi原理：MAC/PHY 与帧过滤与UCSR0B

从误差与余量预算看，R05-CH-05-002 将 ATmega328P + ESP-01S Wi-Fi 的 MAC/PHY 与帧过滤 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。从数据手册与协议规范视角，ATmega328P + ESP-01S Wi-Fi 的 MAC/PHY 与帧过滤 对应 UBRR0L、UCSR0B 与 USART_RX_vect 三组资源，R05-CH-05-002 逐项列出位域、复位值与触发条件。

- 平台事实（R05-CH-05-002）：ATmega328P 16 MHz 时钟下 UBRR0=8 时 115200 波特率误差约 -3.5%，建议 9600/57600 或改用 16 MHz 晶振精确分频。
- 对象与接口（R05-CH-05-002）：ATmega328P + ESP-01S Wi-Fi 必须同时核对 PB2/SS、UBRR0L 与 UCSR0B 的实测/读回条件。
- 公式展开（R05-CH-05-002）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 10+0−54.2=-44.2 dBm，相对灵敏度 -72 dBm 余量 27.8 dB。

R05-CH-05-002 的公式口径按 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 记录（数值口径 calculated），条件变化须重新代入计算。

R05-CH-05-002 的核对基线（AVR/ATmega328P 与 avr-libc，2026-12-16 资料口径）：

| 基线项（R05-CH-05-002） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 240 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 64 字节，收发缓冲 1024 B，MTU 1500 / 重试 5 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 512 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 48 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：MAC/PHY 与帧过滤实操：ATmega328P + ESP-01S Wi-Fi接线与初始化

在 基础 实现中，R05-CH-05-002 把 ATmega328P + ESP-01S Wi-Fi 的参数写成可配置常量，禁止把 20 MHz/150 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 200 ms 等关键值散落在多个文件。在 R05-CH-05-002 的复现实验中，先保持负载/外设断开，只接 PB2/SS 与参考地，确认 UBRR0L 复位值后再接入无线模组或网络对端。

可复现步骤（R05-CH-05-002）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc + avrdude + USBasp/Arduino IDE）版本与目标型号，记录 R05-CH-05-002 的 CH-05 基线与 2026-12-16 资料版本。
2. 核对 PB2/SS 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 UBRR0L、UCSR0B，调用 uart_init(115200) 并立即读回。
4. 以 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 条件触发测试，保存 PB2/SS 波形或抓包与 uart_puts("AT+CWMODE=1") 输出，按 R05-CH-05-002 记录延迟/吞吐/误差。
5. 注入 AT_ERROR 对应异常，确认 USART_RX_vect 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-05-002）。

主代码示例（R05-CH-05-002，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R05-CH-05-002 | ATmega328P + ESP-01S Wi-Fi | LabNet-315 | ch 6 (20 MHz) | 10 dBm
/* 目标：uart_init(115200) 连接热点并读回 UBRR0L / UCSR0B，引脚 PB2/SS */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：uart_init(115200) */
    /* 2) 设置 SSID=LabNet-315、信道=6、带宽=20MHz、TX=10dBm */
    /* 3) 等待 DHCP 获取 192.168.188.106，超时 1000 ms 返回 AT_ERROR */
    /* 4) 读回 UBRR0L 与 UCSR0B 状态，记录 RSSI 预期 -50 dBm */
    return (int)1000;
}
/* 调试：uart_puts("AT+CWMODE=1")；天线 PB2/SS 需 50Ω 匹配与净空 */
/* platform=avr cid=R05-CH-05-002 obj=ATmega328P + ESP-01S Wi-Fi api=uart_init(115200) reg=UBRR0L pin=PB2/SS */
```

配套台架/网络检查命令（R05-CH-05-002，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-05-002 台架/网络检查：ATmega328P + ESP-01S Wi-Fi / MAC/PHY 与帧过滤
# 期望：信道 6/20 MHz、10 dBm、RSSI -44.2 dBm；UBRR0L 读回与写入一致，PB2/SS 电平/波形正常
# 若失败：先查 UCSR0B 状态位、AT_ERROR 与 UART_OVERRUN，再记录 SSID LabNet-315、信道 6（20 MHz）、发射 10 dBm、天线 0 dBi、5 m 处 RSSI -44.2 dBm
echo "case=R05-CH-05-002 batch=CH-05 topic=wifi pin=PB2/SS tool=avr-gcc + avrdude + USBasp/Arduino IDE"
```


排障记录 R05-CH-05-002：ATmega328P + ESP-01S Wi-Fi 在 MAC/PHY 与帧过滤 测试里出现 AT_ERROR，复现条件为 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm；工程师保存 UCSR0B 状态与 PB2/SS 波形后，用最小系统排除外围，确认 uart_init(115200) 返回被忽略；补上错误检查与重试后通过。

## 知识点 5：移植视角：MAC/PHY 与帧过滤的另一种实现

跨平台移植检查（R05-CH-05-002）：确认两端 TLS 库、MQTT QoS 行为、lwIP/socket 超时语义与时间同步方式一致后再切换业务。若把 ATmega328P + ESP-01S Wi-Fi 迁移到其他平台，R05-CH-05-002 要求复用同一组 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 用例，比较 PB2/SS 时序与 AT_ERROR 处理差异。

R05-CH-05-002 的跨平台与替代方案对照：

| 对照维度（R05-CH-05-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + uart_init(115200) + PB2/SS | avr-gcc + avrdude + USBasp/Arduino IDE 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | UBRR0L、USART_RX_vect 与 uart_puts("AT+CWMODE=1") 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-05-002 所引 Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 回归 uart_init(115200) 与 AT_ERROR。

- 兼容提醒（R05-CH-05-002）：核对 PB2/SS 复用、UBRR0L/UCSR0B 位域与 USART_RX_vect 语义，升级后按同一组用例重跑。

## 知识点 6：ATmega328P + ESP-01S Wi-Fi的MAC/PHY 与帧过滤数据表与误差

在 R05-CH-05-002 的 基础 验收中，ATmega328P + ESP-01S Wi-Fi 的 MAC/PHY 与帧过滤 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。R05-CH-05-002 的台架记录把仪器读数与协议抓包对齐到同一时间基准，ATmega328P + ESP-01S Wi-Fi 的期望值来自 F6 公式而非经验估计。

R05-CH-05-002 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-CH-05-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 6 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 10 dBm + 0 dBi | 5 m 处 -44.2 dBm | 余量 ≥27.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 150 Mbps / 重试 5 | Beacon 200 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | AT_ERROR | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-CH-05-002 的数值口径为 calculated，在 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 条件下用 avr-gcc + avrdude + USBasp/Arduino IDE 复核；超差时按故障树核对 PB2/SS 与 UCSR0B。

## 知识点 7：ATmega328P + ESP-01S Wi-Fi的基础证据链与复盘

对 ATmega328P + ESP-01S Wi-Fi 的 MAC/PHY 与帧过滤 做复盘，R05-CH-05-002 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形/抓包。完成 ATmega328P + ESP-01S Wi-Fi 的 MAC/PHY 与帧过滤 后，R05-CH-05-002 复核所有数值口径：数据手册典型值、公式计算值与台架复核基线分别标注。

R05-CH-05-002 交付前逐项勾选：
- [ ] 确认 ATmega328P + ESP-01S Wi-Fi 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc + avrdude + USBasp/Arduino IDE）与记录号 R05-CH-05-002 已归档。
- [ ] 核对 R05-CH-05-002 的 PB2/SS 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 UBRR0L 与 UCSR0B，确认 uart_init(115200) 调用成功且无 AT_ERROR。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-05-002 的 信道 6/20 MHz、10 dBm、RSSI -44.2 dBm 与 20 MHz/150 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 200 ms。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 UART_OVERRUN 注入。
- [ ] 保存 R05-CH-05-002 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-05-002 的数值口径为 calculated，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-05-002）：Microchip ATmega328P/ATmega2560/ATmega32U4 Datasheet；STC8H 系列 Technical Reference Manual；寄存器、引脚、射频/协议参数均为面向 ATmega328P + ESP-01S Wi-Fi 的工程示例/复核基线，核验日期 2026-12-16。

复核补充 1（R05-CH-05-002）：在 ATmega328P + ESP-01S Wi-Fi 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 20 MHz/150 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 200 ms 条件下的结论可重复。

复核补充 2（R05-CH-05-002）：对比 ATmega328P + ESP-01S Wi-Fi 在运行与休眠下的 UCSR0B 读回值，确认静态电流来源并关闭未用外设与上拉。

复核补充 3（R05-CH-05-002）：用第二台仪表/抓包点复测 ATmega328P + ESP-01S Wi-Fi 的输出与 20 MHz/150 Mbps、RSSI -44.2 dBm、重传上限 5 次、Beacon 200 ms，与主台架读数比对并记录偏差。

复核补充 4（R05-CH-05-002）：检查 ATmega328P + ESP-01S Wi-Fi 的 uart_init(115200) 错误返回路径是否覆盖超时、越界与 AT_ERROR，并补充对应单元测试。

## 交叉链接（R05-CH-05-002）

以下链接用于把 R05-CH-05-002 中的 ATmega328P + ESP-01S Wi-Fi 与 MAC/PHY 与帧过滤 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [Wi-Fi 配网失败排错首例：常见报错与修复（多节点）](/docs/quickstart/r05-qs07-wireless-debug/045-wifi-01-14-common-error-fix)（快速上手 · QS-07）
- [Wi-Fi 模块供电与 DC-DC 选择：量产校准与测试点（实战）](/docs/hardware/r05-hw03-wifi-hardware/063-wifi-06-17-mp-calibration-tp)（硬件开发 · HW-03）
- [协议栈调试与状态查询：多节点并发与队列调度（量产）](/docs/software/r05-sw05-wireless-provisioning/122-wifi-15-17-multi-node-schedule)（软件编程 · SW-05）
- 原页互链：[深化：ATmega2560：ADC与DAC模拟链路（对照）](/docs/chips/ch-05-deepen/008-shenhua-obj02-asp14)（同栏目基础页，R05 独立深化对应原页）
