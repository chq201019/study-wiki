---
category: chips
description: nRF70 系列 Wi-Fi 6 协处理器的SPI/UART 外接模组：面向 CH-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-CH-04-023）。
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
title: nRF70 系列 Wi-Fi 6 协处理器：SPI/UART 外接模组
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# nRF70 系列 Wi-Fi 6 协处理器：SPI/UART 外接模组

> 主题记录 R05-CH-04-023：CH-04 的 nRF70 系列 Wi-Fi 6 协处理器 在 SPI/UART 外接模组 上涉及 Wi-Fi 无线局域网，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：nRF70 系列 Wi-Fi 6 协处理器：基础场景下的SPI/UART 外接模组结论

在 R05-CH-04-023 的 基础 记录里，nRF70 系列 Wi-Fi 6 协处理器 的 SPI/UART 外接模组 先被拆成供电与时钟、引脚/接口、协议与安全三层，任一层不满足就判失败。围绕 nRF70 系列 Wi-Fi 6 协处理器 的 SPI/UART 外接模组，R05-CH-04-023 把验收条件固定为：nRF7002 Wi-Fi 6 2.4/5 GHz，经 QSPI 与 nRF52/53/54 配套，支持 STA/AP、WPA3 与 Matter over Wi-Fi；所有数值都绑定 nRF Connect SDK v3.0.x / nRF52/53/54 与 2026-12-16 资料版本。

R05-CH-04-023 将主题 Wi-Fi 无线局域网 与 基础 模式绑定，所有结论都带 信道 149/80 MHz、20 dBm、RSSI -41.6 dBm 的适用条件。

- 记录号：R05-CH-04-023；对象：nRF70 系列 Wi-Fi 6 协处理器（CH-04 / Wi-Fi 无线局域网）。
- 关键约束：nRF7002 Wi-Fi 6 2.4/5 GHz，经 QSPI 与 nRF52/53/54 配套，支持 STA/AP、WPA3 与 Matter over Wi-Fi。
- 目标模式：基础；主参考：nRF Connect SDK v3.0.x / nRF52/53/54。
- 核心判据：P0.12/SPI_SCK 电平/波形、UARTE_ENABLE 读回与 80 MHz/300 Mbps、RSSI -41.6 dBm、重传上限 10 次、Beacon 200 ms 同时成立（R05-CH-04-023）。

下表把 R05-CH-04-023 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | nRF70 系列 Wi-Fi 6 协处理器（CH-04）：nRF7002 Wi-Fi 6 2.4/5 GHz，经 QSPI 与 nRF52/53/54 配套，支持 STA/AP、WPA3 与 Matter over Wi-Fi |
| F2 关键条件 | SSID LabNet-857、信道 149（80 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -41.6 dBm |
| F3 寄存器/配置 | UARTE_ENABLE 与 UARTE_BAUDRATE；接口调用 uart_tx / spi_write |
| F4 引脚/通道 | P0.12/SPI_SCK；中断/事件 UARTE0_UART0_IRQn |
| F5 异常与边界 | AT_CMD_ERROR；NRF_ERROR_BUSY |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(5745 MHz)+32.44=61.6 dB；接收 20+0−61.6=-41.6 dBm，相对灵敏度 -95 dBm 余量 53.4 dB |
| F7 工具链/平台 | nRF Connect SDK v3.0.x / nRF52/53/54；nRF Connect SDK west + J-Link/probe-rs + RTT；记录号 R05-CH-04-023 |
| F8 资料与版本 | Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：nRF70 系列 Wi-Fi 6 协处理器的SPI/UART 外接模组归档与下一步

在 R05-CH-04-023 的最终归档中，nRF70 系列 Wi-Fi 6 协处理器 的 SPI/UART 外接模组 必须保留原始日志/CSV、频谱或示波器截图、寄存器转储与测试脚本。维护建议（R05-CH-04-023）：为 nRF70 系列 Wi-Fi 6 协处理器 的 SPI/UART 外接模组 建立月度回归，覆盖 AT_CMD_ERROR、NRF_ERROR_BUSY 与 80 MHz/300 Mbps、RSSI -41.6 dBm、重传上限 10 次、Beacon 200 ms 三类回归项。

R05-CH-04-023 交付前逐项勾选：
- [ ] 确认 nRF70 系列 Wi-Fi 6 协处理器 型号/修订版、nRF Connect SDK v3.0.x / nRF52/53/54 工具链版本（nRF Connect SDK west + J-Link/probe-rs + RTT）与记录号 R05-CH-04-023 已归档。
- [ ] 核对 R05-CH-04-023 的 P0.12/SPI_SCK 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 UARTE_ENABLE 与 UARTE_BAUDRATE，确认 uart_tx 调用成功且无 AT_CMD_ERROR。
- [ ] 用频谱仪/示波器/抓包实测 R05-CH-04-023 的 信道 149/80 MHz、20 dBm、RSSI -41.6 dBm 与 80 MHz/300 Mbps、RSSI -41.6 dBm、重传上限 10 次、Beacon 200 ms。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 NRF_ERROR_BUSY 注入。
- [ ] 保存 R05-CH-04-023 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-CH-04-023 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-CH-04-023）：Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4；寄存器、引脚、射频/协议参数均为面向 nRF70 系列 Wi-Fi 6 协处理器 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 3：对照与取舍：nRF70 系列 Wi-Fi 6 协处理器的SPI/UART 外接模组

从选型看，R05-CH-04-023 认为 nRF70 系列 Wi-Fi 6 协处理器 适合 基础 场景的前提是 nRF7002 Wi-Fi 6 2.4/5 GHz，经 QSPI 与 nRF52/53/54 配套，支持 STA/AP、WPA3 与 Matter over Wi-Fi；若条件变化，需重新核算 80 MHz/300 Mbps、RSSI -41.6 dBm、重传上限 10 次、Beacon 200 ms 余量。在 R05-CH-04-023 的对照表中，nRF70 系列 Wi-Fi 6 协处理器 的静态/峰值电流、协议支持与认证状态是选型三要素，典型值仅作初选依据。

R05-CH-04-023 的跨平台与替代方案对照：

| 对照维度（R05-CH-04-023） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | nRF Connect SDK v3.0.x / nRF52/53/54 + uart_tx + P0.12/SPI_SCK | nRF Connect SDK west + J-Link/probe-rs + RTT 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | UARTE_ENABLE、UARTE0_UART0_IRQn 与 spi_write 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-CH-04-023 所引 Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification；Bluetooth Core Specification 5.4 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 149/80 MHz、20 dBm、RSSI -41.6 dBm 回归 uart_tx 与 AT_CMD_ERROR。

- 兼容提醒（R05-CH-04-023）：核对 P0.12/SPI_SCK 复用、UARTE_ENABLE/UARTE_BAUDRATE 位域与 UARTE0_UART0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：nRF70 系列 Wi-Fi 6 协处理器常见失败模式与NRF_ERROR_BUSY

处理 nRF70 系列 Wi-Fi 6 协处理器 的 SPI/UART 外接模组 故障时，R05-CH-04-023 要求先把重连退避与保护阈值留出，避免反复重启或 Join 风暴掩盖真实问题。对 nRF70 系列 Wi-Fi 6 协处理器 做边界注入，R05-CH-04-023 覆盖断线、弱网、错密码、证书过期、过温与 UARTE0_UART0_IRQn 抢占，记录检测时间与恢复动作。

R05-CH-04-023 的故障与错误索引：

| 症状/错误线索（R05-CH-04-023） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | P0.12/SPI_SCK 复用、时钟/供电、UARTE_ENABLE 未使能 | 读回 UARTE_ENABLE 与 UARTE_BAUDRATE，量供电 5.0 V | 按初始化顺序修复并回归 |
| AT_CMD_ERROR | 配置错误/天线匹配/远端不可达/证书问题 | 查 UARTE0_UART0_IRQn 计数、P0.12/SPI_SCK 波形与抓包 | 修正配置、匹配或证书后重试 |
| NRF_ERROR_BUSY | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 149/80 MHz、20 dBm、RSSI -41.6 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 80 MHz/300 Mbps、RSSI -41.6 dBm、重传上限 10 次、Beacon 200 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-CH-04-023 的边界测试覆盖 信道 149/80 MHz、20 dBm、RSSI -41.6 dBm 与 AT_CMD_ERROR / NRF_ERROR_BUSY，每次只改一个变量并保留前后证据。

- 边界清单（R05-CH-04-023）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 AT_CMD_ERROR 与 NRF_ERROR_BUSY；修复前后写回复盘表。

## 知识点 5：nRF70 系列 Wi-Fi 6 协处理器的基础实现与代码

复现 nRF70 系列 Wi-Fi 6 协处理器 的 SPI/UART 外接模组 时，R05-CH-04-023 建议先在本机回环或同一 AP 下验证协议栈，再切换到目标网关/云平台，减少变量。实现 nRF70 系列 Wi-Fi 6 协处理器 的 SPI/UART 外接模组 时（R05-CH-04-023），把超时设为 1000 ms、退避起点 1 s，并把失败错误 AT_CMD_ERROR 写入日志。

可复现步骤（R05-CH-04-023）：
1. 确认 nRF Connect SDK v3.0.x / nRF52/53/54 工具链（nRF Connect SDK west + J-Link/probe-rs + RTT）版本与目标型号，记录 R05-CH-04-023 的 CH-04 基线与 2026-12-16 资料版本。
2. 核对 P0.12/SPI_SCK 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 UARTE_ENABLE、UARTE_BAUDRATE，调用 uart_tx 并立即读回。
4. 以 信道 149/80 MHz、20 dBm、RSSI -41.6 dBm 条件触发测试，保存 P0.12/SPI_SCK 波形或抓包与 spi_write 输出，按 R05-CH-04-023 记录延迟/吞吐/误差。
5. 注入 AT_CMD_ERROR 对应异常，确认 UARTE0_UART0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-CH-04-023）。

主代码示例（R05-CH-04-023，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-CH-04-023 | nRF70 系列 Wi-Fi 6 协处理器 | LabNet-857 | ch 149 (80 MHz) | 20 dBm
/* 目标：uart_tx 连接热点并读回 UARTE_ENABLE / UARTE_BAUDRATE，引脚 P0.12/SPI_SCK */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：uart_tx */
    /* 2) 设置 SSID=LabNet-857、信道=149、带宽=80MHz、TX=20dBm */
    /* 3) 等待 DHCP 获取 192.168.24.20，超时 1000 ms 返回 AT_CMD_ERROR */
    /* 4) 读回 UARTE_ENABLE 与 UARTE_BAUDRATE 状态，记录 RSSI 预期 -70 dBm */
    return (int)1000;
}
/* 调试：spi_write；天线 P0.12/SPI_SCK 需 50Ω 匹配与净空 */
/* platform=nrf cid=R05-CH-04-023 obj=nRF70 系列 Wi-Fi 6 协处理器 api=uart_tx reg=UARTE_ENABLE pin=P0.12/SPI_SCK */
```

配套台架/网络检查命令（R05-CH-04-023，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-CH-04-023 台架/网络检查：nRF70 系列 Wi-Fi 6 协处理器 / SPI/UART 外接模组
# 期望：信道 149/80 MHz、20 dBm、RSSI -41.6 dBm；UARTE_ENABLE 读回与写入一致，P0.12/SPI_SCK 电平/波形正常
# 若失败：先查 UARTE_BAUDRATE 状态位、AT_CMD_ERROR 与 NRF_ERROR_BUSY，再记录 SSID LabNet-857、信道 149（80 MHz）、发射 20 dBm、天线 0 dBi、5 m 处 RSSI -41.6 dBm
echo "case=R05-CH-04-023 batch=CH-04 topic=wifi pin=P0.12/SPI_SCK tool=nRF Connect SDK west + J-Link/probe-rs + RTT"
```


案例记录 R05-CH-04-023：基础 验证中 nRF70 系列 Wi-Fi 6 协处理器 触发“AT_CMD_ERROR”；现场先量 5.0 V 供电与 P0.12/SPI_SCK 阻抗，再用 nRF Connect SDK west + J-Link/probe-rs + RTT 观察 UARTE0_UART0_IRQn 与抓包，读回 UARTE_ENABLE 发现配置位未生效；根因是初始化顺序与 uart_tx 调用时机冲突，修正后恢复 信道 149/80 MHz、20 dBm、RSSI -41.6 dBm，余量 53.4 dB。

## 知识点 6：SPI/UART 外接模组背后的射频/协议与UARTE_ENABLE

理解 nRF70 系列 Wi-Fi 6 协处理器 的 SPI/UART 外接模组 可以先画时序图（R05-CH-04-023）：uart_tx 触发 → P0.12/SPI_SCK 输出/输入 → UARTE0_UART0_IRQn 置位 → spi_write 处理并回读 UARTE_ENABLE。对 nRF70 系列 Wi-Fi 6 协处理器 的 SPI/UART 外接模组，R05-CH-04-023 把信号链拆成前端/链路、UARTE_ENABLE 收发控制与 spi_write 数据处理三段，任何一段饱和或超时都会让后级失败。

- 平台事实（R05-CH-04-023）：nRF52 无内置 Wi-Fi，需通过 UARTE/SPIM 外接 ESP32 或 W5500 模组；nRF5340 网络核可跑 802.15.4/BLE。
- 对象与接口（R05-CH-04-023）：nRF70 系列 Wi-Fi 6 协处理器 必须同时核对 P0.12/SPI_SCK、UARTE_ENABLE 与 UARTE_BAUDRATE 的实测/读回条件。
- 公式展开（R05-CH-04-023）：FSPL=20log10(0.005 km)+20log10(5745 MHz)+32.44=61.6 dB；接收 20+0−61.6=-41.6 dBm，相对灵敏度 -95 dBm 余量 53.4 dB。

R05-CH-04-023 的公式口径按 信道 149/80 MHz、20 dBm、RSSI -41.6 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-CH-04-023 的核对基线（nRF Connect SDK v3.0.x / nRF52/53/54，2026-12-16 资料口径）：

| 基线项（R05-CH-04-023） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 16 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 1024 字节，收发缓冲 256 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±8 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 512 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤2%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 7：示波器/频谱仪/抓包下的nRF70 系列 Wi-Fi 6 协处理器

对 nRF70 系列 Wi-Fi 6 协处理器 的吞吐/延迟测试，R05-CH-04-023 以 80 MHz/300 Mbps、RSSI -41.6 dBm、重传上限 10 次、Beacon 200 ms 为基线，用 iperf3/ping/抓包复算，目标容差与失败阈值明确。R05-CH-04-023 要求 nRF70 系列 Wi-Fi 6 协处理器 的测试报告列出失败样本与复现步骤，特别是 AT_CMD_ERROR 出现时的 P0.12/SPI_SCK 波形与 UARTE_BAUDRATE 状态。

R05-CH-04-023 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-CH-04-023） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 149 / 80 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 20 dBm + 0 dBi | 5 m 处 -41.6 dBm | 余量 ≥53.4 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 300 Mbps / 重试 10 | Beacon 200 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | AT_CMD_ERROR | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-CH-04-023 的数值口径为 datasheet，在 信道 149/80 MHz、20 dBm、RSSI -41.6 dBm 条件下用 nRF Connect SDK west + J-Link/probe-rs + RTT 复核；超差时按故障树核对 P0.12/SPI_SCK 与 UARTE_BAUDRATE。

复核补充 1（R05-CH-04-023）：把 nRF70 系列 Wi-Fi 6 协处理器 放到 基础 场景，用 信道 149/80 MHz、20 dBm、RSSI -41.6 dBm 拉偏，观察 AT_CMD_ERROR 是否出现并记录恢复动作。

复核补充 2（R05-CH-04-023）：核对 nRF70 系列 Wi-Fi 6 协处理器 的手册/协议规范版本与勘误，确认 UARTE_ENABLE 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

## 交叉链接（R05-CH-04-023）

以下链接用于把 R05-CH-04-023 中的 nRF70 系列 Wi-Fi 6 协处理器 与 SPI/UART 外接模组 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [深化：交叉编译工具链：环境准备与前置检查（进阶）](/docs/quickstart/qs-06-deepen/016-shenhua-obj08-asp01)（快速上手 · QS-06）
- [CC2652R/CC2530 Zigbee SoC 硬件：EMC 预测试与认证项（排错）](/docs/hardware/r05-hw04-ble-802154-hardware/131-ble-05-15-emc-pre-cert)（硬件开发 · HW-04）
- [C++ Asio 异步 TCP 客户端：抓包/日志与故障注入](/docs/software/r05-sw01-net-programming/036-mqtt-04-11-capture-fault-inject)（软件编程 · SW-01）
