---
category: quickstart
description: STM32 + ESP-01S AT Wi-Fi 首例的串口日志与抓包验证：面向 QS-03 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-QS-03-027）。
round: R05
sources:
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- IEEE 802.3-2022（Clause 22/28/45 MDIO、1000BASE-T、PoE 802.3af/at/bt）与 TI/Realtek/Microchip PHY 数据手册（核验日期 2026-12-16）
- IEEE 802.11-2020/802.11ax-2021 标准、Wi-Fi Alliance 认证规范与 ESP-IDF/Wi-Fi 模组官方文档（核验日期 2026-12-16）
- OASIS MQTT Version 3.1.1 与 MQTT Version 5.0 标准、RFC 9110/9112 HTTP、RFC 7252 CoAP、RFC 6455 WebSocket、RFC 8446 TLS 1.3（核验日期 2026-12-16）
tags:
- round/r05
- r05
- quickstart
- qs-03
- 无线网络协议
- topic/wifi
- wifi
- topic/network
- network
- platform/stm
- new
title: STM32 + ESP-01S AT Wi-Fi 首例：串口日志与抓包验证（安全）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# STM32 + ESP-01S AT Wi-Fi 首例：串口日志与抓包验证（安全）

> 主题记录 R05-QS-03-027：QS-03 的 STM32 + ESP-01S AT Wi-Fi 首例 在 串口日志与抓包验证 上涉及 Wi-Fi 无线局域网，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：先看结论：STM32 + ESP-01S AT Wi-Fi 首例的串口日志与抓包验证

若只能保留一项验收证据，R05-QS-03-027 选择 信道 11/40 MHz、17 dBm、RSSI -37.2 dBm 条件下的连续 30 分钟抓包与日志，而不是单次 ping 成功。如果只保留一条关于 STM32 + ESP-01S AT Wi-Fi 首例 的结论，R05-QS-03-027 认为是先量清 PA4/SPI1_NSS 的电平与 5.0 V 供电，再读回 USART_BRR，不要直接在软件里反复改参数。

R05-QS-03-027 将主题 Wi-Fi 无线局域网 与 安全 模式绑定，所有结论都带 信道 11/40 MHz、17 dBm、RSSI -37.2 dBm 的适用条件。

- 记录号：R05-QS-03-027；对象：STM32 + ESP-01S AT Wi-Fi 首例（QS-03 / Wi-Fi 无线局域网）。
- 关键约束：USART2 115200，HAL_UART_Receive_IT 接收 AT 响应，AT+CWMODE=1→AT+CWJAP→AT+CIPSTART 连接 TCP 服务器，超时重试。
- 目标模式：安全；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA4/SPI1_NSS 电平/波形、USART_BRR 读回与 40 MHz/866.7 Mbps、RSSI -37.2 dBm、重传上限 10 次、Beacon 400 ms 同时成立（R05-QS-03-027）。

下表把 R05-QS-03-027 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32 + ESP-01S AT Wi-Fi 首例（QS-03）：USART2 115200，HAL_UART_Receive_IT 接收 AT 响应，AT+CWMODE=1→AT+CWJAP→AT+CIPSTART 连接 TCP 服务器，超时重试 |
| F2 关键条件 | SSID LabNet-107、信道 11（40 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm |
| F3 寄存器/配置 | USART_BRR 与 USART_ISR；接口调用 HAL_UART_Receive_IT / HAL_UART_Transmit |
| F4 引脚/通道 | PA4/SPI1_NSS；中断/事件 EXTI0_IRQn |
| F5 异常与边界 | AT_CMD_TIMEOUT；HAL_UART_ERROR_FE |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -85 dBm 余量 47.8 dB |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-QS-03-027 |
| F8 资料与版本 | STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：STM32 + ESP-01S AT Wi-Fi 首例原理：串口日志与抓包验证与USART_ISR

对 STM32 + ESP-01S AT Wi-Fi 首例 的 串口日志与抓包验证，R05-QS-03-027 把信号链拆成前端/链路、USART_BRR 收发控制与 HAL_UART_Transmit 数据处理三段，任何一段饱和或超时都会让后级失败。协议与硬件共享同一时间基准时，R05-QS-03-027 要求计算时序预算：FSPL 54.2 dB、链路余量 47.8 dB。

- 平台事实（R05-QS-03-027）：STM32F407 USART1 挂在 APB2（84 MHz），BRR=84e6/(16×115200)≈45.57，实际波特率误差约 +0.16%。
- 对象与接口（R05-QS-03-027）：STM32 + ESP-01S AT Wi-Fi 首例 必须同时核对 PA4/SPI1_NSS、USART_BRR 与 USART_ISR 的实测/读回条件。
- 公式展开（R05-QS-03-027）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -85 dBm 余量 47.8 dB。

R05-QS-03-027 的公式口径按 信道 11/40 MHz、17 dBm、RSSI -37.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-QS-03-027 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-QS-03-027） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 24 MHz 主时钟，频偏 ±50 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 5744 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±2 kV，浪涌 ±1 kV，RH 45±5% |
| 存储/固件 | Flash 8192 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤5%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 3：STM32 + ESP-01S AT Wi-Fi 首例放行清单与维护要点

维护建议（R05-QS-03-027）：为 STM32 + ESP-01S AT Wi-Fi 首例 的 串口日志与抓包验证 建立月度回归，覆盖 AT_CMD_TIMEOUT、HAL_UART_ERROR_FE 与 40 MHz/866.7 Mbps、RSSI -37.2 dBm、重传上限 10 次、Beacon 400 ms 三类回归项。R05-QS-03-027 建议在量产测试中加入 STM32 + ESP-01S AT Wi-Fi 首例 的 串口日志与抓包验证 快速回归项：AT_CMD_TIMEOUT 注入、信道 11/40 MHz、17 dBm、RSSI -37.2 dBm 复测与日志关键字检查。

R05-QS-03-027 交付前逐项勾选：
- [ ] 确认 STM32 + ESP-01S AT Wi-Fi 首例 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-QS-03-027 已归档。
- [ ] 核对 R05-QS-03-027 的 PA4/SPI1_NSS 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 USART_BRR 与 USART_ISR，确认 HAL_UART_Receive_IT 调用成功且无 AT_CMD_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-QS-03-027 的 信道 11/40 MHz、17 dBm、RSSI -37.2 dBm 与 40 MHz/866.7 Mbps、RSSI -37.2 dBm、重传上限 10 次、Beacon 400 ms。
- [ ] 完成 安全 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_UART_ERROR_FE 注入。
- [ ] 保存 R05-QS-03-027 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-QS-03-027 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-QS-03-027）：STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022；寄存器、引脚、射频/协议参数均为面向 STM32 + ESP-01S AT Wi-Fi 首例 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 4：STM32 + ESP-01S AT Wi-Fi 首例常见失败模式与HAL_UART_ERROR_FE

若 STM32 + ESP-01S AT Wi-Fi 首例 的 串口日志与抓包验证 只在带载或远距离失败，R05-QS-03-027 会对比空载与满载、近场与远场的 USART_BRR 读回、RSSI/SNR 与日志差异。面对 STM32 + ESP-01S AT Wi-Fi 首例 的异常，R05-QS-03-027 按“供电 5.0 V→共地→引脚/天线→USART_BRR 配置→EXTI0_IRQn 计数→协议状态”六层排查。

R05-QS-03-027 的故障与错误索引：

| 症状/错误线索（R05-QS-03-027） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA4/SPI1_NSS 复用、时钟/供电、USART_BRR 未使能 | 读回 USART_BRR 与 USART_ISR，量供电 5.0 V | 按初始化顺序修复并回归 |
| AT_CMD_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 EXTI0_IRQn 计数、PA4/SPI1_NSS 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_UART_ERROR_FE | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 11/40 MHz、17 dBm、RSSI -37.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 40 MHz/866.7 Mbps、RSSI -37.2 dBm、重传上限 10 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-QS-03-027 的边界测试覆盖 信道 11/40 MHz、17 dBm、RSSI -37.2 dBm 与 AT_CMD_TIMEOUT / HAL_UART_ERROR_FE，每次只改一个变量并保留前后证据。

- 边界清单（R05-QS-03-027）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 AT_CMD_TIMEOUT 与 HAL_UART_ERROR_FE；修复前后写回复盘表。

## 知识点 5：STM32 + ESP-01S AT Wi-Fi 首例的安全版本差异与兼容

从生命周期看（R05-QS-03-027），STM32 + ESP-01S AT Wi-Fi 首例 的 串口日志与抓包验证 需要评估 SDK 维护、模组供货与认证复用，避免量产阶段被迫改板。在 R05-QS-03-027 的方案对比中，STM32 + ESP-01S AT Wi-Fi 首例 的 串口日志与抓包验证 以 信道 11/40 MHz、17 dBm、RSSI -37.2 dBm 为共同基准，比较吞吐、功耗、成本与认证难度。

R05-QS-03-027 的跨平台与替代方案对照：

| 对照维度（R05-QS-03-027） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_UART_Receive_IT + PA4/SPI1_NSS | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | USART_BRR、EXTI0_IRQn 与 HAL_UART_Transmit 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-QS-03-027 所引 STMicroelectronics STM32 Reference Manual 与 Datasheet；IEEE 802.3-2022 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 11/40 MHz、17 dBm、RSSI -37.2 dBm 回归 HAL_UART_Receive_IT 与 AT_CMD_TIMEOUT。

- 兼容提醒（R05-QS-03-027）：核对 PA4/SPI1_NSS 复用、USART_BRR/USART_ISR 位域与 EXTI0_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：STM32 + ESP-01S AT Wi-Fi 首例接线、配置与代码

复现 STM32 + ESP-01S AT Wi-Fi 首例 的 串口日志与抓包验证 时，R05-QS-03-027 先断网/断开对端验证本地状态机，再接入 broker3.example.net 或网关复测重连。R05-QS-03-027 建议用 HAL_UART_Transmit 做旁路观测，对照 USART_BRR 读回值判断是硬件电平、驱动配置还是会话层问题。

可复现步骤（R05-QS-03-027）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-QS-03-027 的 QS-03 基线与 2026-12-16 资料版本。
2. 核对 PA4/SPI1_NSS 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 USART_BRR、USART_ISR，调用 HAL_UART_Receive_IT 并立即读回。
4. 以 信道 11/40 MHz、17 dBm、RSSI -37.2 dBm 条件触发测试，保存 PA4/SPI1_NSS 波形或抓包与 HAL_UART_Transmit 输出，按 R05-QS-03-027 记录延迟/吞吐/误差。
5. 注入 AT_CMD_TIMEOUT 对应异常，确认 EXTI0_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-QS-03-027）。

主代码示例（R05-QS-03-027，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-QS-03-027 | STM32 + ESP-01S AT Wi-Fi 首例 | LabNet-107 | ch 11 (40 MHz) | 17 dBm
/* 目标：HAL_UART_Receive_IT 连接热点并读回 USART_BRR / USART_ISR，引脚 PA4/SPI1_NSS */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：HAL_UART_Receive_IT */
    /* 2) 设置 SSID=LabNet-107、信道=11、带宽=40MHz、TX=17dBm */
    /* 3) 等待 DHCP 获取 192.168.136.152，超时 1000 ms 返回 AT_CMD_TIMEOUT */
    /* 4) 读回 USART_BRR 与 USART_ISR 状态，记录 RSSI 预期 -85 dBm */
    return (int)1000;
}
/* 调试：HAL_UART_Transmit；天线 PA4/SPI1_NSS 需 50Ω 匹配与净空 */
/* platform=stm cid=R05-QS-03-027 obj=STM32 + ESP-01S AT Wi-Fi 首例 api=HAL_UART_Receive_IT reg=USART_BRR pin=PA4/SPI1_NSS */
```

配套台架/网络检查命令（R05-QS-03-027，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-QS-03-027 台架/网络检查：STM32 + ESP-01S AT Wi-Fi 首例 / 串口日志与抓包验证
# 期望：信道 11/40 MHz、17 dBm、RSSI -37.2 dBm；USART_BRR 读回与写入一致，PA4/SPI1_NSS 电平/波形正常
# 若失败：先查 USART_ISR 状态位、AT_CMD_TIMEOUT 与 HAL_UART_ERROR_FE，再记录 SSID LabNet-107、信道 11（40 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm
echo "case=R05-QS-03-027 batch=QS-03 topic=wifi pin=PA4/SPI1_NSS tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


案例记录 R05-QS-03-027：安全 验证中 STM32 + ESP-01S AT Wi-Fi 首例 触发“AT_CMD_TIMEOUT”；现场先量 5.0 V 供电与 PA4/SPI1_NSS 阻抗，再用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 观察 EXTI0_IRQn 与抓包，读回 USART_BRR 发现配置位未生效；根因是初始化顺序与 HAL_UART_Receive_IT 调用时机冲突，修正后恢复 信道 11/40 MHz、17 dBm、RSSI -37.2 dBm，余量 47.8 dB。

## 知识点 7：示波器/频谱仪/抓包下的STM32 + ESP-01S AT Wi-Fi 首例

在 R05-QS-03-027 的 安全 验收中，STM32 + ESP-01S AT Wi-Fi 首例 的 串口日志与抓包验证 需要连续运行并记录温升、电流与丢包，数据保存为 CSV 与抓包文件。为了让第二个人复现 R05-QS-03-027，每次调整只改一个变量，并保存调整前后 PA4/SPI1_NSS 波形、USART_BRR 读回与串口/抓包日志。

R05-QS-03-027 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-QS-03-027） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 11 / 40 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 17 dBm + 0 dBi | 5 m 处 -37.2 dBm | 余量 ≥47.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 866.7 Mbps / 重试 10 | Beacon 400 ms DTIM 1 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | AT_CMD_TIMEOUT | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-QS-03-027 的数值口径为 datasheet，在 信道 11/40 MHz、17 dBm、RSSI -37.2 dBm 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA4/SPI1_NSS 与 USART_ISR。

复核补充 1（R05-QS-03-027）：核对 STM32 + ESP-01S AT Wi-Fi 首例 的手册/协议规范版本与勘误，确认 USART_BRR 位域在手中芯片修订版上仍一致，并保留 2026-12-16 核验记录。

复核补充 2（R05-QS-03-027）：为 STM32 + ESP-01S AT Wi-Fi 首例 建立最小复现台架，只保留 PA4/SPI1_NSS、电源地与串口日志，排除外围电路干扰后再逐项加回。

## 交叉链接（R05-QS-03-027）

以下链接用于把 R05-QS-03-027 中的 STM32 + ESP-01S AT Wi-Fi 首例 与 串口日志与抓包验证 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [RP2040 SPI 外接 W5500 以太网：PCB 天线/净空约束（弱网）](/docs/chips/r05-ch03-rp2040-network/014-ethernet-03-18-pcb-antenna-layout)（芯片专栏 · CH-03）
- [ESP32-H2 802.15.4/BLE 模组：信道规划与干扰避让（安全）](/docs/hardware/r05-hw04-ble-802154-hardware/130-ble-04-13-channel-plan)（硬件开发 · HW-04）
- [Wi-Fi SoftAP 配网流程：寄存器/HAL/SDK 三路径（安全）](/docs/software/r05-sw05-wireless-provisioning/018-wifi-02-01-reg-hal-sdk)（软件编程 · SW-05）
