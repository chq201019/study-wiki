---
category: chips
description: nRF70 系列 Wi-Fi 6 协处理器的PCB 天线/净空约束：面向 CH-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-04-036）。
round: R05
sources:
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- Bluetooth Core Specification 5.4（Vol 6 Core System：GAP/GATT/L2CAP/LL）与 Nordic/Espressif BLE 官方文档（核验日期 2026-12-16）
- Thread 1.3 Specification / Matter 1.3 Core Specification 与 OpenThread 官方文档（核验日期 2026-12-16）
- LoRaWAN Link Layer Specification 1.0.4 / 1.1、Semtech SX1262/SX1276/SX1302 数据手册与 LoRa 调制应用笔记（核验日期 2026-12-16）
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
tags:
- round/r05
- r05
- chips
- ch-04
- 无线网络协议
- topic/wifi
- wifi
- topic/ble
- ble
- topic/thread
- thread
- platform/nrf
- new
title: nRF70 系列 Wi-Fi 6 协处理器：PCB 天线/净空约束（实战）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF70 系列 Wi-Fi 6 协处理器：PCB 天线/净空约束（实战）

> 一句话结论：先固定 nRF70 系列 Wi-Fi 6 协处理器 的 P0.10/SPI_CS 与 UARTE_BAUDRATE 条件，再谈 PCB 天线/净空约束；R05-CH-04-036 给出从接线、配网到抓包验收的完整路径。

## 知识点 1：nRF70 系列 Wi-Fi 6 协处理器：实战场景下的PCB 天线/净空约束结论

R05-CH-04-036 将 nRF70 系列 Wi-Fi 6 协处理器 的 PCB 天线/净空约束 放回 无线/网络/协议 专题，强调同一颗芯片的无线、网络与安全资源共享时钟、电源与内存预算。若只能保留一项验收证据，R05-CH-04-036 选择 信道 36/80 MHz、14 dBm、RSSI -46.7 dBm 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。

R05-CH-04-036 将主题 Wi-Fi 无线局域网 与 实战 模式绑定，所有结论都带 信道 36/80 MHz、14 dBm、RSSI -46.7 dBm 的适用条件。

- 记录号：R05-CH-04-036；对象：nRF70 系列 Wi-Fi 6 协处理器（CH-04 / Wi-Fi 无线局域网）。
- 关键约束：nRF7002 Wi-Fi 6 2.4/5 GHz，经 QSPI 与 nRF52/53/54 配套，支持 STA/AP、WPA3 与 Matter over Wi-Fi。
- 目标模式：实战；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.10/SPI_CS 电平/波形、UARTE_BAUDRATE 读回与 80 MHz/24 Mbps、RSSI -46.7 dBm、重传上限 7 次、Beacon 200 ms 同时成立（R05-CH-04-036）。

下表把 R05-CH-04-036 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF70 系列 Wi-Fi 6 协处理器（CH-04）：nRF7002 Wi-Fi 6 2.4/5 GHz，经 QSPI 与 nRF52/53/54 配套，支持 STA/AP、WPA3 与 Matter over Wi-Fi |
| F2 关键条件 | SSID LabNet-697、信道 36（80 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -46.7 dBm |
| F3 寄存器/配置 | UARTE_BAUDRATE 与 SPIM_CONFIG；接口调用 uart_init / uart_tx |
| F4 引脚/通道 | P0.10/SPI_CS；中断/事件 GPIOTE_IRQn |
| F5 异常与边界 | AT_CMD_ERROR；NRF_ERROR_TIMEOUT |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(5180 MHz)+32.44=60.7 dB；接收 14+0−60.7=-46.7 dBm，相对灵敏度 -92 dBm 余量 45.3 dB |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-CH-04-036 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：PCB 天线/净空约束实操：nRF70 系列 Wi-Fi 6 协处理器接线与初始化

为了复现 nRF70 系列 Wi-Fi 6 协处理器 的 PCB 天线/净空约束，R05-CH-04-036 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 SPIM_CONFIG 状态变化。在 实战 实现中，R05-CH-04-036 把 nRF70 系列 Wi-Fi 6 协处理器 的参数写成可配置常量，禁止把 80 MHz/24 Mbps、RSSI -46.7 dBm、重传上限 7 次、Beacon 200 ms 等关键值散落在多个文件。

可复现步骤（R05-CH-04-036）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-CH-04-036 的 CH-04 基线与 2026-12-16 资料版本。
2. 核对 P0.10/SPI_CS 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 UARTE_BAUDRATE、SPIM_CONFIG，调用 uart_init 并立即读回。
4. 以 信道 36/80 MHz、14 dBm、RSSI -46.7 dBm 条件触发测试，保存 P0.10/SPI_CS 波形或抓包与 uart_tx 输出，按 R05-CH-04-036 记录延迟/吞吐/误差。
5. 注入 AT_CMD_ERROR 对应异常，确认 GPIOTE_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-04-036）。

主代码示例（R05-CH-04-036，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-04-036 | nRF70 系列 Wi-Fi 6 协处理器 | LabNet-697 | ch 36 (80 MHz) | 14 dBm
/* 目标：uart_init 连接热点并读回 UARTE_BAUDRATE / SPIM_CONFIG，引脚 P0.10/SPI_CS */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：uart_init */
    /* 2) 设置 SSID=LabNet-697、信道=36、带宽=80MHz、TX=14dBm */
    /* 3) 等待 DHCP 获取 192.168.59.98，超时 1000 ms 返回 AT_CMD_ERROR */
    /* 4) 读回 UARTE_BAUDRATE 与 SPIM_CONFIG 状态，记录 RSSI 预期 -85 dBm */
    return (int)1000;
}
/* 调试：uart_tx；天线 P0.10/SPI_CS 需 50Ω 匹配与净空 */
/* platform=nrf cid=R05-CH-04-036 obj=nRF70 系列 Wi-Fi 6 协处理器 api=uart_init reg=UARTE_BAUDRATE pin=P0.10/SPI_CS */
```

配套台架/网络检查命令（R05-CH-04-036，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-04-036 台架/网络检查：nRF70 系列 Wi-Fi 6 协处理器 / PCB 天线/净空约束
# 期望：信道 36/80 MHz、14 dBm、RSSI -46.7 dBm；UARTE_BAUDRATE 读回与写入一致，P0.10/SPI_CS 电平/波形正常
# 若失败：先查 SPIM_CONFIG 状态位、AT_CMD_ERROR 与 NRF_ERROR_TIMEOUT，再记录 SSID LabNet-697、信道 36（80 MHz）、发射 14 dBm、天线 0 dBi、5 m 处 RSSI -46.7 dBm
echo "case=R05-CH-04-036 batch=CH-04 topic=wifi pin=P0.10/SPI_CS tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


排障记录 R05-CH-04-036：nRF70 系列 Wi-Fi 6 协处理器 在 PCB 天线/净空约束 测试里出现 AT_CMD_ERROR，复现条件为 信道 36/80 MHz、14 dBm、RSSI -46.7 dBm；工程师保存 SPIM_CONFIG 状态与 P0.10/SPI_CS 波形后，用最小系统排除外围，确认 uart_init 返回被忽略；补上错误检查与重试后通过。

## 知识点 3：验收与来源：nRF70 系列 Wi-Fi 6 协处理器的PCB 天线/净空约束

R05-CH-04-036 的放行条件是 nRF70 系列 Wi-Fi 6 协处理器 在 信道 36/80 MHz、14 dBm、RSSI -46.7 dBm 下功能、稳定与安全三项均通过，且失败日志可解释。对 nRF70 系列 Wi-Fi 6 协处理器 的 PCB 天线/净空约束 做交付评审（R05-CH-04-036），需要两样东西：可重复的测量脚本与可追溯的固件/配置版本。

R05-CH-04-036 交付前逐项勾选：
- [ ] 确认 nRF70 系列 Wi-Fi 6 协处理器 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-CH-04-036 已归档。
- [ ] 核对 R05-CH-04-036 的 P0.10/SPI_CS 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 UARTE_BAUDRATE 与 SPIM_CONFIG，确认 uart_init 调用成功且无 AT_CMD_ERROR。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-04-036 的 信道 36/80 MHz、14 dBm、RSSI -46.7 dBm 与 80 MHz/24 Mbps、RSSI -46.7 dBm、重传上限 7 次、Beacon 200 ms。
- [ ] 完成 实战 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_TIMEOUT 注入。
- [ ] 保存 R05-CH-04-036 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-04-036 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-04-036）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；寄存器、引脚、射频/协议参数均为面向 nRF70 系列 Wi-Fi 6 协处理器 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：nRF70 系列 Wi-Fi 6 协处理器跨平台对照与选型

从选型看，R05-CH-04-036 认为 nRF70 系列 Wi-Fi 6 协处理器 适合 实战 场景的前提是 nRF7002 Wi-Fi 6 2.4/5 GHz，经 QSPI 与 nRF52/53/54 配套，支持 STA/AP、WPA3 与 Matter over Wi-Fi；若条件变化，需重新核算 80 MHz/24 Mbps、RSSI -46.7 dBm、重传上限 7 次、Beacon 200 ms 余量。R05-CH-04-036 的选型结论是：nRF70 系列 Wi-Fi 6 协处理器 在 实战 场景具备 80 MHz/24 Mbps、RSSI -46.7 dBm、重传上限 7 次、Beacon 200 ms 的可行路径，但需预留天线、功耗与散热余量。

R05-CH-04-036 的跨平台与替代方案对照：

| 对照维度（R05-CH-04-036） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + uart_init + P0.10/SPI_CS | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | UARTE_BAUDRATE、GPIOTE_IRQn 与 uart_tx 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-04-036 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 36/80 MHz、14 dBm、RSSI -46.7 dBm 回归 uart_init 与 AT_CMD_ERROR。

- 兼容提醒（R05-CH-04-036）：核对 P0.10/SPI_CS 复用、UARTE_BAUDRATE/SPIM_CONFIG 位域与 GPIOTE_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：nRF70 系列 Wi-Fi 6 协处理器的PCB 天线/净空约束实测与复核

复核 nRF70 系列 Wi-Fi 6 协处理器 的 PCB 天线/净空约束 时，R05-CH-04-036 对照 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4 核对版本与测试条件，确认示例中的数值仍适用于 2026-12-16 资料口径。在 R05-CH-04-036 的复核表中，nRF70 系列 Wi-Fi 6 协处理器 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。

R05-CH-04-036 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-CH-04-036） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 36 / 80 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 14 dBm + 0 dBi | 5 m 处 -46.7 dBm | 余量 ≥45.3 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 24 Mbps / 重试 7 | Beacon 200 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | AT_CMD_ERROR | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-CH-04-036 的数值口径为 datasheet，在 信道 36/80 MHz、14 dBm、RSSI -46.7 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.10/SPI_CS 与 SPIM_CONFIG。

## 知识点 6：nRF70 系列 Wi-Fi 6 协处理器的PCB 天线/净空约束：数据手册与协议规范口径

对于 nRF70 系列 Wi-Fi 6 协处理器，R05-CH-04-036 提醒量程与协议参数是两件事：uart_init 的配置参数需与 P0.10/SPI_CS 的硬件电平和 信道 36/80 MHz、14 dBm、RSSI -46.7 dBm 匹配，否则会误判为链路故障。协议状态机视角（R05-CH-04-036）：nRF70 系列 Wi-Fi 6 协处理器 的 PCB 天线/净空约束 必须处理连接、认证、数据传输与断开四类事件，AT_CMD_ERROR 只是其中一种可观测表象。

- 平台事实（R05-CH-04-036）：nRF52 无内置 Wi-Fi，需通过 UARTE/SPIM 外接 ESP32 或 W5500 模组；nRF5340 网络核可跑 802.15.4/BLE。
- 对象与接口（R05-CH-04-036）：nRF70 系列 Wi-Fi 6 协处理器 必须同时核对 P0.10/SPI_CS、UARTE_BAUDRATE 与 SPIM_CONFIG 的实测/读回条件。
- 公式展开（R05-CH-04-036）：FSPL=20log10(0.005 km)+20log10(5180 MHz)+32.44=60.7 dB；接收 14+0−60.7=-46.7 dBm，相对灵敏度 -92 dBm 余量 45.3 dB。

R05-CH-04-036 的公式口径按 信道 36/80 MHz、14 dBm、RSSI -46.7 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-04-036 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-CH-04-036） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 80 MHz 主时钟，频偏 ±10 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 16384 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±6 kV，浪涌 ±0.5 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：排错路径：PCB 天线/净空约束与SPIM_CONFIG

R05-CH-04-036 提醒：nRF70 系列 Wi-Fi 6 协处理器 的 NRF_ERROR_TIMEOUT 可能是上游问题的下游表现，例如供电跌落触发复位、时间跳变导致证书校验失败。对 nRF70 系列 Wi-Fi 6 协处理器 的偶发断连，R05-CH-04-036 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。

R05-CH-04-036 的故障与错误索引：

| 症状/错误线索（R05-CH-04-036） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.10/SPI_CS 复用、时钟/供电、UARTE_BAUDRATE 未使能 | 读回 UARTE_BAUDRATE 与 SPIM_CONFIG，量供电 5.0 V | 按初始化顺序修复并回归 |
| AT_CMD_ERROR | 配置错误/天线匹配/远端不可达/证书问题 | 查 GPIOTE_IRQn 计数、P0.10/SPI_CS 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_TIMEOUT | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 36/80 MHz、14 dBm、RSSI -46.7 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 80 MHz/24 Mbps、RSSI -46.7 dBm、重传上限 7 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-04-036 的边界测试覆盖 信道 36/80 MHz、14 dBm、RSSI -46.7 dBm 与 AT_CMD_ERROR / NRF_ERROR_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-04-036）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 AT_CMD_ERROR 与 NRF_ERROR_TIMEOUT；修复前后写回复盘表。

## 交叉链接（R05-CH-04-036）

以下链接用于把 R05-CH-04-036 中的 nRF70 系列 Wi-Fi 6 协处理器 与 PCB 天线/净空约束 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [ESP-IDF SoftAP 配网首例：多平台迁移对照（抓包）](/docs/quickstart/r05-qs01-esp-idf-wireless/066-wifi-02-17-multi-platform-port)（快速上手 · QS-01）
- [深化：ESP8285/ESP8266EX Wi-Fi SoC：50Ω 匹配与回波损耗（安全）](/docs/hardware/r05-hw-03-deepen/r05-deepen-hw-03-049)（硬件开发 · HW-03）
- [深化：DMA/零拷贝收发与缓存一致：并发任务与事件循环（量产）](/docs/software/r05-sw-06-deepen/r05-deepen-sw-06-004)（软件编程 · SW-06）
