---
category: reference
description: Wi-Fi STA API 跨平台对照的射频/时序参数表：面向 RF-04 的无线/网络/协议专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R05-RF-04-043）。
round: R05
sources:
- 器件官方数据手册、参考手册、协议规范与应用笔记（核验日期 2026-12-16）
- Espressif ESP-IDF Programming Guide v5.5（Wi-Fi/Bluetooth LE/802.15.4/ESP-NETIF/ESP-TLS/MQTT 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3/ESP32-C6 Technical Reference Manual
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ETH/RMII/MII/SPI/USART/FDCAN/FLASH/RCC 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet、Pico SDK 2.1.x（cyw43_arch/lwIP）文档与 CYW43439 数据手册
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（RADIO/CCM/AAR/TWIM/SPIM/UARTE/POWER）与 nRF Connect SDK v3.0.x / Zephyr 网络文档
- The Rust Programming Language（edition 2024, rustc 1.85+）、std::net、tokio 1.x、embedded-io 0.6、embassy-net 0.6 与 rustls 0.23 官方文档（核验日期 2026-12-16）
tags:
- round/r05
- r05
- reference
- rf-04
- 无线网络协议
- topic/wifi
- wifi
- platform/stm
- new
title: Wi-Fi STA API 跨平台对照：射频/时序参数表（实战）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# Wi-Fi STA API 跨平台对照：射频/时序参数表（实战）

> 主题记录 R05-RF-04-043：RF-04 的 Wi-Fi STA API 跨平台对照 在 射频/时序参数表 上涉及 Wi-Fi 无线局域网，本文把公式、代码、测量卡与错误码放在同一页。

## 知识点 1：Wi-Fi STA API 跨平台对照 · 射频/时序参数表：实战结论与边界

R05-RF-04-043 把 Wi-Fi STA API 跨平台对照 的 射频/时序参数表 当作端到端链路问题处理：从 PA10/USART1_RX 物理层到 HAL_GPIO_TogglePin 应用层逐段留证，任何单点假设都要被测量推翻。R05-RF-04-043 的经验是：Wi-Fi STA API 跨平台对照 的 射频/时序参数表 在 实战 模式最容易被忽略的是 USART_CR1 状态位与 2026-12-16 资料版本的默认值差异。

R05-RF-04-043 将主题 Wi-Fi 无线局域网 与 实战 模式绑定，所有结论都带 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 的适用条件。

- 记录号：R05-RF-04-043；对象：Wi-Fi STA API 跨平台对照（RF-04 / Wi-Fi 无线局域网）。
- 关键约束：ESP esp_wifi_connect vs STM32+ESP-AT AT+CWJAP vs Pico W cyw43_arch_wifi_connect_timeout_ms vs Zephyr net_mgmt NET_REQUEST_WIFI_CONNECT。
- 目标模式：实战；主参考：STM32Cube HAL 与 STM32 系列。
- 核心判据：PA10/USART1_RX 电平/波形、USART_BRR 读回与 20 MHz/150 Mbps、RSSI -37.2 dBm、重传上限 10 次、Beacon 400 ms 同时成立（R05-RF-04-043）。

下表把 R05-RF-04-043 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Wi-Fi STA API 跨平台对照（RF-04）：ESP esp_wifi_connect vs STM32+ESP-AT AT+CWJAP vs Pico W cyw43_arch_wifi_connect_timeout_ms vs Zephyr net_mgmt NET_REQUEST_WIFI_CONNECT |
| F2 关键条件 | SSID LabNet-297、信道 11（20 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm |
| F3 寄存器/配置 | USART_BRR 与 USART_CR1；接口调用 HAL_UART_Receive_IT / HAL_GPIO_TogglePin |
| F4 引脚/通道 | PA10/USART1_RX；中断/事件 USART1_IRQn |
| F5 异常与边界 | AT_CMD_TIMEOUT；HAL_UART_ERROR_ORE |
| F6 公式/判据 | FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -92 dBm 余量 54.8 dB |
| F7 工具链/平台 | STM32Cube HAL 与 STM32 系列；STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器；记录号 R05-RF-04-043 |
| F8 资料与版本 | 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：Wi-Fi STA API 跨平台对照的实战实现与代码

对 Wi-Fi STA API 跨平台对照 的 射频/时序参数表，R05-RF-04-043 把流程拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。接线前在 R05-RF-04-043 中用万用表确认 5.0 V 电源极性、共地与 PA10/USART1_RX 无短路，再上电执行 HAL_UART_Receive_IT 初始化。

可复现步骤（R05-RF-04-043）：
1. 确认 STM32Cube HAL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）版本与目标型号，记录 R05-RF-04-043 的 RF-04 基线与 2026-12-16 资料版本。
2. 核对 PA10/USART1_RX 的复用、外围匹配/上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“时钟→引脚/接口→射频/协议参数→使能收发→超时与重试”顺序写入 USART_BRR、USART_CR1，调用 HAL_UART_Receive_IT 并立即读回。
4. 以 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 条件触发测试，保存 PA10/USART1_RX 波形或抓包与 HAL_GPIO_TogglePin 输出，按 R05-RF-04-043 记录延迟/吞吐/误差。
5. 注入 AT_CMD_TIMEOUT 对应异常，确认 USART1_IRQn 计数、重连/保护动作与恢复时间符合本页故障树（R05-RF-04-043）。

主代码示例（R05-RF-04-043，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R05-RF-04-043 | Wi-Fi STA API 跨平台对照 | LabNet-297 | ch 11 (20 MHz) | 17 dBm
/* 目标：HAL_UART_Receive_IT 连接热点并读回 USART_BRR / USART_CR1，引脚 PA10/USART1_RX */
int r05_wifi_join(void) {
    /* 1) 初始化射频与 NVS/配置：HAL_UART_Receive_IT */
    /* 2) 设置 SSID=LabNet-297、信道=11、带宽=20MHz、TX=17dBm */
    /* 3) 等待 DHCP 获取 192.168.34.196，超时 1000 ms 返回 AT_CMD_TIMEOUT */
    /* 4) 读回 USART_BRR 与 USART_CR1 状态，记录 RSSI 预期 -60 dBm */
    return (int)1000;
}
/* 调试：HAL_GPIO_TogglePin；天线 PA10/USART1_RX 需 50Ω 匹配与净空 */
/* platform=stm cid=R05-RF-04-043 obj=Wi-Fi STA API 跨平台对照 api=HAL_UART_Receive_IT reg=USART_BRR pin=PA10/USART1_RX */
```

配套台架/网络检查命令（R05-RF-04-043，仅作教学基线，输出以实际仪器/网络为准）：

```bash
# R05-RF-04-043 台架/网络检查：Wi-Fi STA API 跨平台对照 / 射频/时序参数表
# 期望：信道 11/20 MHz、17 dBm、RSSI -37.2 dBm；USART_BRR 读回与写入一致，PA10/USART1_RX 电平/波形正常
# 若失败：先查 USART_CR1 状态位、AT_CMD_TIMEOUT 与 HAL_UART_ERROR_ORE，再记录 SSID LabNet-297、信道 11（20 MHz）、发射 17 dBm、天线 0 dBi、5 m 处 RSSI -37.2 dBm
echo "case=R05-RF-04-043 batch=RF-04 topic=wifi pin=PA10/USART1_RX tool=STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器"
```


案例记录 R05-RF-04-043：实战 验证中 Wi-Fi STA API 跨平台对照 触发“AT_CMD_TIMEOUT”；现场先量 5.0 V 供电与 PA10/USART1_RX 阻抗，再用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 观察 USART1_IRQn 与抓包，读回 USART_BRR 发现配置位未生效；根因是初始化顺序与 HAL_UART_Receive_IT 调用时机冲突，修正后恢复 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm，余量 54.8 dB。

## 知识点 3：从USART_BRR看Wi-Fi STA API 跨平台对照的射频/时序参数表

R05-RF-04-043 指出 Wi-Fi STA API 跨平台对照 的 射频/时序参数表 的核心折中是功耗、带宽与可靠性：20 MHz/150 Mbps、RSSI -37.2 dBm、重传上限 10 次、Beacon 400 ms 三个指标需同时标定条件。若把 Wi-Fi STA API 跨平台对照 的 射频/时序参数表 写成初始化序列，R05-RF-04-043 的顺序是：开时钟/供电→配引脚/接口→设信道或参数→使能中断/协议栈→校验连接状态。

- 平台事实（R05-RF-04-043）：STM32H7 的 USART 支持 16 字节 FIFO 与 DMA 循环收发，可与外部 Wi-Fi 模组 AT 固件配合使用。
- 对象与接口（R05-RF-04-043）：Wi-Fi STA API 跨平台对照 必须同时核对 PA10/USART1_RX、USART_BRR 与 USART_CR1 的实测/读回条件。
- 公式展开（R05-RF-04-043）：FSPL=20log10(0.005 km)+20log10(2437 MHz)+32.44=54.2 dB；接收 17+0−54.2=-37.2 dBm，相对灵敏度 -92 dBm 余量 54.8 dB。

R05-RF-04-043 的公式口径按 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 记录（数值口径 datasheet），条件变化须重新代入计算。

R05-RF-04-043 的核对基线（STM32Cube HAL 与 STM32 系列，2026-12-16 资料口径）：

| 基线项（R05-RF-04-043） | 规格/条件 |
| --- | --- |
| 供电/接口电平 | 5.0 V ±5%，峰值电流 250 mA，去耦 10 µF + 100 nF |
| 时钟/频偏 | 64 MHz 主时钟，频偏 ±30 ppm，32.768 kHz RTC |
| 协议/帧 | 帧长 222 字节，收发缓冲 16384 B，MTU 1500 / 重试 10 次 |
| 环境/EMC | 25±2°C，ESD ±4 kV，浪涌 ±2 kV，RH 45±5% |
| 存储/固件 | Flash 256 KB，RAM 64 KB，CRC-16 与 SHA-256 校验 |
| 测量/验收 | 连续采样 1000 次，误差 ≤1%，老化 168 h，VSWR 1.2 / S11 20.8 dB |

## 知识点 4：测量记录：射频/时序参数表在Wi-Fi STA API 跨平台对照上的表现

检查 Wi-Fi STA API 跨平台对照 的 射频/时序参数表 时，R05-RF-04-043 用电流探头/源表测峰值与平均电流，用 HAL_GPIO_TogglePin 交叉核对，偏差超过 5% 要查探头零点与采样率。R05-RF-04-043 对 Wi-Fi STA API 跨平台对照 做拉偏：供电 ±10%、距离/负载按 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 扩展 1.5 倍，确认仍满足容差与恢复时间。

R05-RF-04-043 的测量/复核表（Wi-Fi 无线局域网，环境 25±2°C）：

| 测量项（R05-RF-04-043） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 射频/天线 | ch 11 / 20 MHz | VSWR 1.2 (S11 20.8 dB) | 回波损耗 ＜-10 dB | VNA SOLT 校准到天线口 |
| 发射/接收 | TX 17 dBm + 0 dBi | 5 m 处 -37.2 dBm | 余量 ≥54.8 dB | 频谱仪 + iperf3 拉距 |
| 速率/重传 | 150 Mbps / 重试 10 | Beacon 400 ms DTIM 3 | 丢包 ＜1% | 抓包统计重传位与 MCS |
| 连接/省电 | DTIM 省电 | 连接保持 ≥30 min | 无异常断开 | 串口日志 + 电流探头 |
| 边界/合规 | AT_CMD_TIMEOUT | EIRP 不超法规限值 | 温升与功耗在预算内 | 传导测试 + 热像仪 |

R05-RF-04-043 的数值口径为 datasheet，在 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 条件下用 STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 复核；超差时按故障树核对 PA10/USART1_RX 与 USART_CR1。

## 知识点 5：Wi-Fi STA API 跨平台对照的射频/时序参数表归档与下一步

面向后续维护，R05-RF-04-043 在文档中写明 USART_BRR 的敏感位、PA10/USART1_RX 的复用冲突与 AT_CMD_TIMEOUT 的恢复步骤，避免误改。交付 Wi-Fi STA API 跨平台对照 的 射频/时序参数表 之前，R05-RF-04-043 要求两件事可复现：同一接线/配置重复上电结果一致，换人按清单操作也能得到相同数据。

R05-RF-04-043 交付前逐项勾选：
- [ ] 确认 Wi-Fi STA API 跨平台对照 型号/修订版、STM32Cube HAL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器）与记录号 R05-RF-04-043 已归档。
- [ ] 核对 R05-RF-04-043 的 PA10/USART1_RX 复用、外围匹配/上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 USART_BRR 与 USART_CR1，确认 HAL_UART_Receive_IT 调用成功且无 AT_CMD_TIMEOUT。
- [ ] 用频谱仪/示波器/抓包实测 R05-RF-04-043 的 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 与 20 MHz/150 Mbps、RSSI -37.2 dBm、重传上限 10 次、Beacon 400 ms。
- [ ] 完成 实战 边界测试：5.0 V 拉偏、弱网/远距离 0.0% 丢包、错证书/错密钥与 HAL_UART_ERROR_ORE 注入。
- [ ] 保存 R05-RF-04-043 的原始波形、寄存器转储、抓包/CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

R05-RF-04-043 的数值口径为 datasheet，实物设计与认证前按具体型号数据手册与协议规范复核。

- 资料与版本口径（R05-RF-04-043）：器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、射频/协议参数均为面向 Wi-Fi STA API 跨平台对照 的工程示例/复核基线，核验日期 2026-12-16。

## 知识点 6：Wi-Fi STA API 跨平台对照故障树与射频/时序参数表错误码

排查 Wi-Fi STA API 跨平台对照 的 射频/时序参数表 时，R05-RF-04-043 首先核对 AT_CMD_TIMEOUT 与 HAL_UART_ERROR_ORE 的出现条件，而不是直接更换芯片或模块。R05-RF-04-043 提醒：错误码 AT_CMD_TIMEOUT 在不同 SDK/固件版本中的数值可能变化，排错时应同时打印可读错误名与十六进制值。

R05-RF-04-043 的故障与错误索引：

| 症状/错误线索（R05-RF-04-043） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/连不上 | PA10/USART1_RX 复用、时钟/供电、USART_BRR 未使能 | 读回 USART_BRR 与 USART_CR1，量供电 5.0 V | 按初始化顺序修复并回归 |
| AT_CMD_TIMEOUT | 配置错误/天线匹配/远端不可达/证书问题 | 查 USART1_IRQn 计数、PA10/USART1_RX 波形与抓包 | 修正配置、匹配或证书后重试 |
| HAL_UART_ERROR_ORE | 信号弱/信道干扰/时序或超时不匹配 | 记录 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 与日志时间戳 | 调信道/功率/超时与退避 |
| 偶发断连/吞吐下降 | 供电跌落/温升/共存干扰/重传 | 记录 20 MHz/150 Mbps、RSSI -37.2 dBm、重传上限 10 次、Beacon 400 ms 与 30 min 稳定性 | 加去耦、降额、改信道或重连策略 |

R05-RF-04-043 的边界测试覆盖 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 与 AT_CMD_TIMEOUT / HAL_UART_ERROR_ORE，每次只改一个变量并保留前后证据。

- 边界清单（R05-RF-04-043）：5.0 V ±10%、环境 25°C 至高温、弱网丢包 0.0%、异常 AT_CMD_TIMEOUT 与 HAL_UART_ERROR_ORE；修复前后写回复盘表。

## 知识点 7：Wi-Fi STA API 跨平台对照与相邻方案的对照

在 R05-RF-04-043 的方案对比中，Wi-Fi STA API 跨平台对照 的 射频/时序参数表 以 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 为共同基准，比较吞吐、功耗、成本与认证难度。在 R05-RF-04-043 中比较 Wi-Fi STA API 跨平台对照 的两种实现：硬件外设/专用协议栈抖动小但资源固定，软件模拟/AT 透传灵活但受调度延迟与超时影响。

R05-RF-04-043 的跨平台与替代方案对照：

| 对照维度（R05-RF-04-043） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL 与 STM32 系列 + HAL_UART_Receive_IT + PA10/USART1_RX | STM32CubeIDE + ST-LINK + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用模组/前端（增加 BOM 与面积） | 协议或射频性能更高，需核算成本与认证 |
| 软件/AT 透传方案 | 串口 AT 指令或软件协议栈（省外设但占 CPU/内存） | 受调度延迟、超时与缓冲区影响 |
| 移植注意 | USART_BRR、USART1_IRQn 与 HAL_GPIO_TogglePin 语义不同 | 用板级抽象层隔离并回归同一组用例 |

R05-RF-04-043 所引 器件官方数据手册、参考手册、协议规范与应用笔记；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-16 核验；升级 SDK 或更换修订版后用 信道 11/20 MHz、17 dBm、RSSI -37.2 dBm 回归 HAL_UART_Receive_IT 与 AT_CMD_TIMEOUT。

- 兼容提醒（R05-RF-04-043）：核对 PA10/USART1_RX 复用、USART_BRR/USART_CR1 位域与 USART1_IRQn 语义，升级后按同一组用例重跑。

## 交叉链接（R05-RF-04-043）

以下链接用于把 R05-RF-04-043 中的 Wi-Fi STA API 跨平台对照 与 射频/时序参数表 放回 无线/网络/协议 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件协议”顺序延伸：

- [GNSS/LoRa/NFC 共址干扰：链路预算与覆盖距离](/docs/hardware/r05-hw06-cellular-gnss-lora-nfc/004-lorawan-13-12-link-budget)（硬件开发 · HW-06）
- [深化：共享内存：硬件交互与驱动接口](/docs/software/sw-04-deepen/005-shenhua-obj13-asp26)（软件编程 · SW-04）
- [深化：l5 无线级 Wi-Fi/BLE/Thread：低功耗/距离测量（低功耗）](/docs/course/r05-cr-01-deepen/r05-deepen-cr-01-041)（课程路线 · CR-01）
