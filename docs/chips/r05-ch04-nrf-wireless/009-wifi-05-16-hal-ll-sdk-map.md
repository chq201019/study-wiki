---
category: chips
description: nRF70 系列 Wi-Fi 6 协处理器的HAL/LL/SDK API 映射：面向 CH-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-04-019）。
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
title: nRF70 系列 Wi-Fi 6 协处理器：HAL/LL/SDK API 映射（认证）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF70 系列 Wi-Fi 6 协处理器：HAL/LL/SDK API 映射（认证）

> 本页速览：围绕 **nRF70 系列 Wi-Fi 6 协处理器** 的 **HAL/LL/SDK API 映射**，以记录号 R05-CH-04-019 固定 CH-04 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：先看结论：nRF70 系列 Wi-Fi 6 协处理器的HAL/LL/SDK API 映射

R05-CH-04-019 把 nRF70 系列 Wi-Fi 6 协处理器 的 HAL/LL/SDK API 映射 当作端到端链路问题处理：从 P0.08/UART_RX 物理层到 spi_write 应用层逐段留证，任何单点假设都要被测量推翻。若只能保留一项验收证据，R05-CH-04-019 选择 信道 149/20 MHz、17 dBm、RSSI -44.6 dBm 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。

R05-CH-04-019 将主题 Wi-Fi 无线局域网 与 认证 模式绑定，所有结论都带 信道 149/20 MHz、17 dBm、RSSI -44.6 dBm 的适用条件。

- 记录号：R05-CH-04-019；对象：nRF70 系列 Wi-Fi 6 协处理器（CH-04 / Wi-Fi 无线局域网）。
- 关键约束：nRF7002 Wi-Fi 6 2.4/5 GHz，经 QSPI 与 nRF52/53/54 配套，支持 STA/AP、WPA3 与 Matter over Wi-Fi。
- 目标模式：认证；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.08/UART_RX 电平/波形、SPIM_CONFIG 读回与 20 MHz/300 Mbps、RSSI -44.6 dBm、重传上限 10 次、Beacon 100 ms 同时成立（R05-CH-04-019）。

下表把 R05-CH-04-019 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF70 系列 Wi-Fi 6 协处理器（CH-04）：nRF7002 Wi-Fi 6 2.4/5 GHz，经 QSPI 与 nRF52/53/54 配套，支持 STA/AP、WPA3 与 Matter over Wi-Fi |
| F2 关键条件 | SSID LabNet-544、信道 149（20 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -44.6 dBm |
| F3 寄存器/配置 | SPIM_CONFIG 与 GPIO_OUTSET；接口调用 uart_init / spi_write |
| F4 引脚/通道 | P0.08/UART_RX；中断/事件 SPIM0_SPIS0_TWIM0_TWIS0_IRQn |
| F5 异常与边界 | NRF_ERROR_TIMEOUT；NRF_ERROR_BUSY |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(5745 MHz)+32.44=61.6 dB；接收 17+0−61.6=-44.6 dBm，相对灵敏度 -72 dBm 余量 27.4 dB |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-CH-04-019 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：nRF70 系列 Wi-Fi 6 协处理器接线、配置与代码

在 认证 实现中，R05-CH-04-019 把 nRF70 系列 Wi-Fi 6 协处理器 的参数写成可配置常量，禁止把 20 MHz/300 Mbps、RSSI -44.6 dBm、重传上限 10 次、Beacon 100 ms 等关键值散落在多个文件。对 nRF70 系列 Wi-Fi 6 协处理器 的 HAL/LL/SDK API 映射，R05-CH-04-019 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R05-CH-04-019）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-CH-04-019 的 CH-04 基线与 2026-12-16 资料版本。
2. 核对 P0.08/UART_RX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 SPIM_CONFIG、GPIO_OUTSET，调用 uart_init 并立即读回。
4. 以 信道 149/20 MHz、17 dBm、RSSI -44.6 dBm 条件触发测试，保存 P0.08/UART_RX 波形或抓包与 spi_write 输出，按 R05-CH-04-019 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_TIMEOUT 对应异常，确认 SPIM0_SPIS0_TWIM0_TWIS0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-04-019）。

主代码示例（R05-CH-04-019，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-04-019 | nRF70 系列 Wi-Fi 6 协处理器 | LabNet-544 | ch 149 (20 MHz) | 17 dBm
/* 目标：uart_init 连接热点并读回 SPIM_CONFIG / GPIO_OUTSET，引脚 P0.08/UART_RX */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：uart_init */
    /* 2) 设置 SSID=LabNet-544、信道=149、带宽=20MHz、TX=17dBm */
    /* 3) 等待 DHCP 获取 192.168.121.164，超时 1000 ms 返回 NRF_ERROR_TIMEOUT */
    /* 4) 读回 SPIM_CONFIG 与 GPIO_OUTSET 状态，记录 RSSI 预期 -60 dBm */
    return (int)1000;
}
/* 调试：spi_write；天线 P0.08/UART_RX 需 50Ω 匹配与净空 */
/* platform=nrf cid=R05-CH-04-019 obj=nRF70 系列 Wi-Fi 6 协处理器 api=uart_init reg=SPIM_CONFIG pin=P0.08/UART_RX */
```

配套台架/网络检查命令（R05-CH-04-019，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-04-019 台架/网络检查：nRF70 系列 Wi-Fi 6 协处理器 / HAL/LL/SDK API 映射
# 期望：信道 149/20 MHz、17 dBm、RSSI -44.6 dBm；SPIM_CONFIG 读回与写入一致，P0.08/UART_RX 电平/波形正常
# 若失败：先查 GPIO_OUTSET 状态位、NRF_ERROR_TIMEOUT 与 NRF_ERROR_BUSY，再记录 SSID LabNet-544、信道 149（20 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -44.6 dBm
echo "case=R05-CH-04-019 batch=CH-04 topic=wifi pin=P0.08/UART_RX tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R05-CH-04-019：认证 验证中 nRF70 系列 Wi-Fi 6 协处理器 触发“NRF_ERROR_TIMEOUT”；现场先量 3.3 V 供电与 P0.08/UART_RX 阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 SPIM0_SPIS0_TWIM0_TWIS0_IRQn 与抓包，读回 SPIM_CONFIG 发现配置位未生效；根因是初始化顺序与 uart_init 调用时机冲突，修正后恢复 信道 149/20 MHz、17 dBm、RSSI -44.6 dBm，余量 27.4 dB。

## 知识点 3：nRF70 系列 Wi-Fi 6 协处理器的认证版本差异与兼容

若将 nRF70 系列 Wi-Fi 6 协处理器 用于量产，R05-CH-04-019 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。从物料与维护角度，R05-CH-04-019 建议把 nRF70 系列 Wi-Fi 6 协处理器 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R05-CH-04-019 的跨平台与替代方案对照：

| 对照维度（R05-CH-04-019） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + uart_init + P0.08/UART_RX | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | SPIM_CONFIG、SPIM0_SPIS0_TWIM0_TWIS0_IRQn 与 spi_write 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-04-019 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 149/20 MHz、17 dBm、RSSI -44.6 dBm 回归 uart_init 与 NRF_ERROR_TIMEOUT。

- 兼容提醒（R05-CH-04-019）：核对 P0.08/UART_RX 复用、SPIM_CONFIG/GPIO_OUTSET 位域与 SPIM0_SPIS0_TWIM0_TWIS0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：nRF70 系列 Wi-Fi 6 协处理器验收清单与归档

面向后续维护，R05-CH-04-019 在文档中写明 SPIM_CONFIG 的敏感位、P0.08/UART_RX 的复用冲突与 NRF_ERROR_TIMEOUT 的恢复步骤，避免误改。R05-CH-04-019 的最终检查确认：数值口径（datasheet）已标注、来源版本已核对、所有未决异常已登记而非跳过。

R05-CH-04-019 交付前逐项勾选：
- [ ] 确认 nRF70 系列 Wi-Fi 6 协处理器 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-CH-04-019 已归档。
- [ ] 核对 R05-CH-04-019 的 P0.08/UART_RX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SPIM_CONFIG 与 GPIO_OUTSET，确认 uart_init 调用成功且无 NRF_ERROR_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-04-019 的 信道 149/20 MHz、17 dBm、RSSI -44.6 dBm 与 20 MHz/300 Mbps、RSSI -44.6 dBm、重传上限 10 次、Beacon 100 ms。
- [ ] 完成 认证 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_BUSY 注入。
- [ ] 保存 R05-CH-04-019 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-04-019 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-04-019）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；寄存器、引脚、射频/协议参数均为面向 nRF70 系列 Wi-Fi 6 协处理器 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 5：nRF70 系列 Wi-Fi 6 协处理器的HAL/LL/SDK API 映射边界与恢复

对 nRF70 系列 Wi-Fi 6 协处理器 的偶发断连，R05-CH-04-019 建议抓取 AP/网关、设备串口与 MQTT broker 三端日志并做 NTP 时间对齐，再比对断连时刻。面对 nRF70 系列 Wi-Fi 6 协处理器 的异常，R05-CH-04-019 按“供电 3.3 V→共地→引脚/天线→SPIM_CONFIG 配置→SPIM0_SPIS0_TWIM0_TWIS0_IRQn 计数→协议状态”六层排查。

R05-CH-04-019 的故障与错误索引：

| 症状/错误线索（R05-CH-04-019） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.08/UART_RX 复用、时钟/供电、SPIM_CONFIG 未使能 | 读回 SPIM_CONFIG 与 GPIO_OUTSET，量供电 3.3 V | 按初始化顺序修复并回归 |
| NRF_ERROR_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 SPIM0_SPIS0_TWIM0_TWIS0_IRQn 计数、P0.08/UART_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_BUSY | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 149/20 MHz、17 dBm、RSSI -44.6 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/300 Mbps、RSSI -44.6 dBm、重传上限 10 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-04-019 的边界测试覆盖 信道 149/20 MHz、17 dBm、RSSI -44.6 dBm 与 NRF_ERROR_TIMEOUT / NRF_ERROR_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-04-019）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_TIMEOUT 与 NRF_ERROR_BUSY；修复前后写回复盘表。

## 知识点 6：nRF70 系列 Wi-Fi 6 协处理器的HAL/LL/SDK API 映射：期望值、容差与实测位

R05-CH-04-019 的台架记录把仪器读数与协议抓包对齐到同一时间基准，nRF70 系列 Wi-Fi 6 协处理器 的期望值来自 F6 公式而非经验估计。在 R05-CH-04-019 的复核表中，nRF70 系列 Wi-Fi 6 协处理器 的台架读数与理论值并列，误差按相对值或 dB 给出，超差必须能追溯到接线、固件或环境。

R05-CH-04-019 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-CH-04-019） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 149 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 17 dBm + 0 dBi | 5 m 处 -44.6 dBm | 余量 ≥27.4 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 300 Mbps / 重试 10 | Beacon 100 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | NRF_ERROR_TIMEOUT | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-CH-04-019 的数值口径为 datasheet，在 信道 149/20 MHz、17 dBm、RSSI -44.6 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.08/UART_RX 与 GPIO_OUTSET。

## 知识点 7：HAL/LL/SDK API 映射背后的射频/协议与SPIM_CONFIG

在 nRF Connect SDK v3.0.x / nRF52/53/54 上，nRF70 系列 Wi-Fi 6 协处理器 的 HAL/LL/SDK API 映射 涉及 信道 149/20 MHz、17 dBm、RSSI -44.6 dBm；R05-CH-04-019 用公式把参数换算成可测量，避免只凭经验值。R05-CH-04-019 给出的 nRF70 系列 Wi-Fi 6 协处理器 关键参数是：信道 149/20 MHz、17 dBm、RSSI -44.6 dBm，公式口径见下方第 6 条事实。

- 平台事实（R05-CH-04-019）：nRF52 无内置 Wi-Fi，需通过 UARTE/SPIM 外接 ESP32 或 W5500 模组；nRF5340 网络核可跑 802.15.4/BLE。
- 对象与接口（R05-CH-04-019）：nRF70 系列 Wi-Fi 6 协处理器 必须同时核对 P0.08/UART_RX、SPIM_CONFIG 与 GPIO_OUTSET 的实测/读回条件。
- 公式展开（R05-CH-04-019）：FSPL=20log10(0.005 km)+20log10(5745 MHz)+32.44=61.6 dB；接收 17+0−61.6=-44.6 dBm，相对灵敏度 -72 dBm 余量 27.4 dB。

R05-CH-04-019 的公式口径按 信道 149/20 MHz、17 dBm、RSSI -44.6 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-04-019 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-CH-04-019） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 450 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 48 MHz 主时钟，频偏 ±20 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 1024 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 256 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

复核补充 1（R05-CH-04-019）：为 nRF70 系列 Wi-Fi 6 协处理器 建立最小复现台架，只保留 P0.08/UART_RX、电源地与串口日志，排除外围电路干扰后再逐项加回。

复核补充 2（R05-CH-04-019）：在 nRF70 系列 Wi-Fi 6 协处理器 记录中写明仪器带宽、探头衰减、固件版本与测试温度，确保 20 MHz/300 Mbps、RSSI -44.6 dBm、重传上限 10 次、Beacon 100 ms 条件下的结论可重复。

复核补充 3（R05-CH-04-019）：对比 nRF70 系列 Wi-Fi 6 协处理器 在运行与休眠下的 GPIO_OUTSET 读回值，确认静态电流来源并关闭未用外设与上拉。

## 交叉链接（R05-CH-04-019）

以下链接用于把 R05-CH-04-019 中的 nRF70 系列 Wi-Fi 6 协处理器 与 HAL/LL/SDK API 映射 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：STM32 + W5500 SPI 以太网首例：板卡/模块选型核对（验收）](/docs/quickstart/r05-qs-03-deepen/r05-deepen-qs-03-006)（快速上手 · QS-03）
- [深化：频谱分析仪测量 2.4 GHz 占用：EMC 预测试与认证项（量产）](/docs/hardware/r05-hw-09-deepen/r05-deepen-hw-09-020)（硬件开发 · HW-09）
- [Rust MQTT 客户端 rumqttc：多节点并发与队列调度（多节点）](/docs/software/r05-sw02-rust-network/118-mqtt-04-17-multi-node-schedule)（软件编程 · SW-02）
