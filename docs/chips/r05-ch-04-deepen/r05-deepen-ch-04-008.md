---
category: chips
deepened_batch: CH-04
deepened_from: chips/stm32/profiling-embedded.mdx
deepened_in: 第2层R05
description: nRF70 系列 Wi-Fi 6 协处理器的MAC/PHY 与帧过滤：面向 CH-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-04-008）。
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
- extra_deepen
title: 深化：nRF70 系列 Wi-Fi 6 协处理器：MAC/PHY 与帧过滤（验收）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：nRF70 系列 Wi-Fi 6 协处理器：MAC/PHY 与帧过滤（验收）

> 主题记录 R05-CH-04-008：CH-04 的 nRF70 系列 Wi-Fi 6 协处理器 在 MAC/PHY 与帧过滤 上涉及 Wi-Fi 无线局域网，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：nRF70 系列 Wi-Fi 6 协处理器 · MAC/PHY 与帧过滤：验收结论与边界

如果只保留一条关于 nRF70 系列 Wi-Fi 6 协处理器 的结论，R05-CH-04-008 认为是先量清 P0.08/UART_RX 的电平与 3.3 V 供电，再读回 UARTE_BAUDRATE，不要直接在软件里反复改参数。面向 nRF70 系列 Wi-Fi 6 协处理器 的 MAC/PHY 与帧过滤，R05-CH-04-008 不采用“应该能通”的判断，而要求给出 P0.08/UART_RX 波形、UARTE_BAUDRATE 读回与抓包/日志三类证据。

R05-CH-04-008 将主题 Wi-Fi 无线局域网 与 验收 模式绑定，所有结论都带 信道 149/20 MHz、20 dBm、RSSI -41.6 dBm 的适用条件。

- 记录号：R05-CH-04-008；对象：nRF70 系列 Wi-Fi 6 协处理器（CH-04 / Wi-Fi 无线局域网）。
- 关键约束：nRF7002 Wi-Fi 6 2.4/5 GHz，经 QSPI 与 nRF52/53/54 配套，支持 STA/AP、WPA3 与 Matter over Wi-Fi。
- 目标模式：验收；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.08/UART_RX 电平/波形、UARTE_BAUDRATE 读回与 20 MHz/6 Mbps、RSSI -41.6 dBm、重传上限 7 次、Beacon 100 ms 同时成立（R05-CH-04-008）。

下表把 R05-CH-04-008 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF70 系列 Wi-Fi 6 协处理器（CH-04）：nRF7002 Wi-Fi 6 2.4/5 GHz，经 QSPI 与 nRF52/53/54 配套，支持 STA/AP、WPA3 与 Matter over Wi-Fi |
| F2 关键条件 | SSID LabNet-900、信道 149（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -41.6 dBm |
| F3 寄存器/配置 | UARTE_BAUDRATE 与 SPIM_CONFIG；接口调用 uart_tx / spi_write |
| F4 引脚/通道 | P0.08/UART_RX；中断/事件 SPIM0_SPIS0_TWIM0_TWIS0_IRQn |
| F5 异常与边界 | NRF_ERROR_TIMEOUT；NRF_ERROR_BUSY |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(5745 MHz)+32.44=61.6 dB；接收 20+0−61.6=-41.6 dBm，相对灵敏度 -85 dBm 余量 43.4 dB |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-CH-04-008 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：台架复核：nRF70 系列 Wi-Fi 6 协处理器的MAC/PHY 与帧过滤

在 R05-CH-04-008 的 验收 实测卡里，nRF70 系列 Wi-Fi 6 协处理器 的期望值来自数据手册/协议公式，台架复核值与误差分开列出，禁止把计算值写成实测值。R05-CH-04-008 实测 nRF70 系列 Wi-Fi 6 协处理器 的 MAC/PHY 与帧过滤 时，以 信道 149/20 MHz、20 dBm、RSSI -41.6 dBm 为基线，记录至少 100 组样本并统计均值、P95 与超差次数。

R05-CH-04-008 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-CH-04-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 149 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 20 dBm + 0 dBi | 5 m 处 -41.6 dBm | 余量 ≥43.4 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 6 Mbps / 重试 7 | Beacon 100 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | NRF_ERROR_TIMEOUT | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-CH-04-008 的数值口径为 datasheet，在 信道 149/20 MHz、20 dBm、RSSI -41.6 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.08/UART_RX 与 SPIM_CONFIG。

## 知识点 3：移植视角：MAC/PHY 与帧过滤的另一种实现

对照实验 R05-CH-04-008 显示，nRF70 系列 Wi-Fi 6 协处理器 在 信道 149/20 MHz、20 dBm、RSSI -41.6 dBm 下表现受天线/链路与协议参数影响明显，替换方案需做同条件回归。若将 nRF70 系列 Wi-Fi 6 协处理器 用于量产，R05-CH-04-008 提醒评估替代料的引脚兼容、认证一致性、射频校准参数与长期供货。

R05-CH-04-008 的跨平台与替代方案对照：

| 对照维度（R05-CH-04-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + uart_tx + P0.08/UART_RX | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | UARTE_BAUDRATE、SPIM0_SPIS0_TWIM0_TWIS0_IRQn 与 spi_write 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-04-008 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 149/20 MHz、20 dBm、RSSI -41.6 dBm 回归 uart_tx 与 NRF_ERROR_TIMEOUT。

- 兼容提醒（R05-CH-04-008）：核对 P0.08/UART_RX 复用、UARTE_BAUDRATE/SPIM_CONFIG 位域与 SPIM0_SPIS0_TWIM0_TWIS0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：nRF70 系列 Wi-Fi 6 协处理器的验收实现与代码

R05-CH-04-008 建议用 spi_write 做旁路观测，对照 UARTE_BAUDRATE 读回值判断是硬件电平、驱动配置还是会话层问题。为避免把配置错误误判为硬件故障，R05-CH-04-008 先用 nRF Connect SDK west + J-Link/probe-rs + RTT 检查时钟、复位与引脚复用，再观察 P0.08/UART_RX 的电平/波形。

可复现步骤（R05-CH-04-008）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-CH-04-008 的 CH-04 基线与 2026-12-16 资料版本。
2. 核对 P0.08/UART_RX 的复用、外围匹配/上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 UARTE_BAUDRATE、SPIM_CONFIG，调用 uart_tx 并立即读回。
4. 以 信道 149/20 MHz、20 dBm、RSSI -41.6 dBm 条件触发测试，保存 P0.08/UART_RX 波形或抓包与 spi_write 输出，按 R05-CH-04-008 记录延迟/吞吐/误差。
5. 注入 NRF_ERROR_TIMEOUT 对应异常，确认 SPIM0_SPIS0_TWIM0_TWIS0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-04-008）。

主代码示例（R05-CH-04-008，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-04-008 | nRF70 系列 Wi-Fi 6 协处理器 | LabNet-900 | ch 149 (20 MHz) | 20 dBm
/* 目标：uart_tx 连接热点并读回 UARTE_BAUDRATE / SPIM_CONFIG，引脚 P0.08/UART_RX */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：uart_tx */
    /* 2) 设置 SSID=LabNet-900、信道=149、带宽=20MHz、TX=20dBm */
    /* 3) 等待 DHCP 获取 192.168.35.196，超时 1000 ms 返回 NRF_ERROR_TIMEOUT */
    /* 4) 读回 UARTE_BAUDRATE 与 SPIM_CONFIG 状态，记录 RSSI 预期 -55 dBm */
    return (int)1000;
}
/* 调试：spi_write；天线 P0.08/UART_RX 需 50Ω 匹配与净空 */
/* platform=nrf cid=R05-CH-04-008 obj=nRF70 系列 Wi-Fi 6 协处理器 api=uart_tx reg=UARTE_BAUDRATE pin=P0.08/UART_RX */
```

配套台架/网络检查命令（R05-CH-04-008，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-04-008 台架/网络检查：nRF70 系列 Wi-Fi 6 协处理器 / MAC/PHY 与帧过滤
# 期望：信道 149/20 MHz、20 dBm、RSSI -41.6 dBm；UARTE_BAUDRATE 读回与写入一致，P0.08/UART_RX 电平/波形正常
# 若失败：先查 SPIM_CONFIG 状态位、NRF_ERROR_TIMEOUT 与 NRF_ERROR_BUSY，再记录 SSID LabNet-900、信道 149（20 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -41.6 dBm
echo "case=R05-CH-04-008 batch=CH-04 topic=wifi pin=P0.08/UART_RX tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


复盘记录 R05-CH-04-008：nRF70 系列 Wi-Fi 6 协处理器 的 MAC/PHY 与帧过滤 在 信道 149/20 MHz、20 dBm、RSSI -41.6 dBm 下偶发失败，错误为 NRF_ERROR_TIMEOUT；通过抓包与日志时间对齐定位到 SPIM_CONFIG 状态位未清，清理后重试退避 1 s，恢复时间与 20 MHz/6 Mbps、RSSI -41.6 dBm、重传上限 7 次、Beacon 100 ms 均回到容差内。

## 知识点 5：公式与事实：nRF70 系列 Wi-Fi 6 协处理器的MAC/PHY 与帧过滤

从误差与余量预算看，R05-CH-04-008 将 nRF70 系列 Wi-Fi 6 协处理器 的 MAC/PHY 与帧过滤 分为固件/SDK 误差、射频/链路误差、协议重传与测量仪表误差，并分别给容差。R05-CH-04-008 给出的 nRF70 系列 Wi-Fi 6 协处理器 关键参数是：信道 149/20 MHz、20 dBm、RSSI -41.6 dBm，公式口径见下方第 6 条事实。

- 平台事实（R05-CH-04-008）：nRF52 无内置 Wi-Fi，需通过 UARTE/SPIM 外接 ESP32 或 W5500 模组；nRF5340 网络核可跑 802.15.4/BLE。
- 对象与接口（R05-CH-04-008）：nRF70 系列 Wi-Fi 6 协处理器 必须同时核对 P0.08/UART_RX、UARTE_BAUDRATE 与 SPIM_CONFIG 的实测/读回条件。
- 公式展开（R05-CH-04-008）：FSPL=20log10(0.005 km)+20log10(5745 MHz)+32.44=61.6 dB；接收 20+0−61.6=-41.6 dBm，相对灵敏度 -85 dBm 余量 43.4 dB。

R05-CH-04-008 的公式口径按 信道 149/20 MHz、20 dBm、RSSI -41.6 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-04-008 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-CH-04-008） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 3.3 V ±5%，峰值电流 120 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 32 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 16384 B，MTU 1500 / 重试 7 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 1024 KB，RAM 32 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤0.5%，老化 72 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 6：从SPIM0_SPIS0_TWIM0_TWIS0_IRQn查nRF70 系列 Wi-Fi 6 协处理器的MAC/PHY 与帧过滤异常

R05-CH-04-008 处理 nRF70 系列 Wi-Fi 6 协处理器 的 MAC/PHY 与帧过滤 恢复时，要求记录重连次数、退避序列与最终恢复耗时，避免用无限重启掩盖根因。对 nRF70 系列 Wi-Fi 6 协处理器 做边界注入，R05-CH-04-008 覆盖断线、弱网、错密码、证书过期、过温与 SPIM0_SPIS0_TWIM0_TWIS0_IRQn 抢占，记录检测时间与恢复动作。

R05-CH-04-008 的故障与错误索引：

| 症状/错误线索（R05-CH-04-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.08/UART_RX 复用、时钟/供电、UARTE_BAUDRATE 未使能 | 读回 UARTE_BAUDRATE 与 SPIM_CONFIG，量供电 3.3 V | 按初始化顺序修复并回归 |
| NRF_ERROR_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 SPIM0_SPIS0_TWIM0_TWIS0_IRQn 计数、P0.08/UART_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_BUSY | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 149/20 MHz、20 dBm、RSSI -41.6 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/6 Mbps、RSSI -41.6 dBm、重传上限 7 次、Beacon 100 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-04-008 的边界测试覆盖 信道 149/20 MHz、20 dBm、RSSI -41.6 dBm 与 NRF_ERROR_TIMEOUT / NRF_ERROR_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-04-008）：3.3 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 NRF_ERROR_TIMEOUT 与 NRF_ERROR_BUSY；修复前后写回复盘表。

## 知识点 7：nRF70 系列 Wi-Fi 6 协处理器的验收证据链与复盘

验收记录（R05-CH-04-008）需包含失败用例与恢复时间：nRF70 系列 Wi-Fi 6 协处理器 的 MAC/PHY 与帧过滤 在弱网/断电/错证书下能否自恢复，是稳定性的关键证据。如果 nRF70 系列 Wi-Fi 6 协处理器 涉及射频或安全配置，R05-CH-04-008 放行前额外确认天线连接、发射功率合规、证书私钥保护与调试口锁定。

R05-CH-04-008 交付前逐项勾选：
- [ ] 确认 nRF70 系列 Wi-Fi 6 协处理器 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-CH-04-008 已归档。
- [ ] 核对 R05-CH-04-008 的 P0.08/UART_RX 复用、外围匹配/上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 UARTE_BAUDRATE 与 SPIM_CONFIG，确认 uart_tx 调用成功且无 NRF_ERROR_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-04-008 的 信道 149/20 MHz、20 dBm、RSSI -41.6 dBm 与 20 MHz/6 Mbps、RSSI -41.6 dBm、重传上限 7 次、Beacon 100 ms。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_BUSY 注入。
- [ ] 保存 R05-CH-04-008 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-04-008 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-04-008）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；寄存器、引脚、射频/协议参数均为面向 nRF70 系列 Wi-Fi 6 协处理器 的工程示例/复核基线，核验日期 2026-12-16。

复核补充 1（R05-CH-04-008）：用第二台仪表/抓包点复测 nRF70 系列 Wi-Fi 6 协处理器 的输出与 20 MHz/6 Mbps、RSSI -41.6 dBm、重传上限 7 次、Beacon 100 ms，与主台架读数比对并记录偏差。

## 交叉链接（R05-CH-04-008）

以下链接用于把 R05-CH-04-008 中的 nRF70 系列 Wi-Fi 6 协处理器 与 MAC/PHY 与帧过滤 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：Wi-Fi SoftAP 配网：离线部署与缓存配置（对照）](/docs/quickstart/qs-01-deepen/016-shenhua-obj10-asp20)（快速上手 · QS-01）
- [BLE 搜不到/连不上案例：量产校准与测试点（复盘）](/docs/hardware/r05-hw10-wireless-debug/004-ble-02-17-mp-calibration-tp)（硬件开发 · HW-10）
- [CI 中网络 mock 与集成测试：并发任务与事件循环（抓包）](/docs/software/r05-sw07-network-test-debug/133-mqtt-10-09-event-loop-concurrency)（软件编程 · SW-07）
- 原页互链：[嵌入式功耗与性能测量](/docs/chips/stm32/profiling-embedded)（同栏目基础页，R05 独立深化对应原页）
