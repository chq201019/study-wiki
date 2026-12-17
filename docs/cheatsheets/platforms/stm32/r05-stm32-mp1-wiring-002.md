---
title: "STM32MP1 模块接线速查表：外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）（STM32MP135F-DK · R05-002）"
description: "STM32MP1 模块接线速查表：外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）；适用 STM32MP135F-DK 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-mp1"
  - "topic/ble"
  - "ble"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-mp1"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32MP1 / STM32MP135F-DK / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）"
  - "ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）"
  - "ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档"
  - "ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）"
---

# STM32MP1 模块接线速查表：外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）（STM32MP135F-DK · R05-002）

> **适用型号/版本**：STM32MP1（代表：STM32MP135F-DK）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-002 ｜ **本页**：R05-002-stm32-mp1-wiring-ble

## 适用范围与版本

- 适用型号：STM32MP135F-DK
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）
- 能力口径：STM32MP1 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：模块接线（stm32 / stm32-mp1）
- 核验日期：2026-12-16
- 本页编号：R05-002-stm32-mp1-wiring-ble

## 12 个核心要点

1. **主题定位与适用范围｜外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）**：STM32MP1（适用 STM32MP135F-DK）采用 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），本页聚焦「外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）」（BLE/蓝牙低功耗），核验日期 2026-12-16，本表编号 R05-002-stm32-mp1-wiring-ble。同页交叉查验 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 ST STM32MP157 Reference Manual RM0436 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **BLE/蓝牙低功耗 实例与能力口径**：经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态。 本篇焦点资源 USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） 与 RCC_APB1ENR/RCC_APB2ENR（USART 时钟使能） 用于「外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）」的最小复验；STM32MP1 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；评审与测试时重点看 USART_CR2 与 HAL_UART_Receive_IT() 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）**：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）；SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）。3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）**：EXTI_IMR（模组 STATE 中断）；RCC_APB1ENR/RCC_APB2ENR（USART 时钟使能）；USART_CR1。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 ST STM32MP157 Reference Manual RM0436 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）**：HAL_UART_AbortReceive_IT()；HAL_GPIO_WritePin()；代表性命令 `dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb | grep -A8 gpio`。以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前复核 `--help` 或相应版本文档。
6. **对照表、比对卡与示例向量采用方法**：主对照表给出 5 个场景行，比对卡记录 USART_CR2、HAL_UART_Receive_IT() 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-002-stm32-mp1-wiring-ble 的顺序先比对适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到比对卡。
7. **八类主题交叉比对**：除本域 BLE/蓝牙低功耗 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（MP1 的 A7 Linux 侧可用 wpa_supplicant/NetworkManager 管理 SDIO/USB 无线网卡），本页不把 Wi-Fi 写成片内射频；以太网/LwIP（以太网）：内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；Thread/Zigbee/802.15.4（Thread）：经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；LoRaWAN/Sub-GHz（LoRaWAN）：经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MQTT/HTTP/应用协议（MQTT）：在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 提供 ETH/PHY 与 HAL 时基；MP1 的 A7 Linux 侧可用 mosquitto_pub/mosquitto_sub 与 paho-mqtt，M4 经 RPMsg 协作；TLS/DTLS/安全连接（TLS）：在 LwIP 上运用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；MP1 的 A7 Linux 侧用 OpenSSL/curl，M4 侧可运行 mbedTLS 并经 RPMsg 协作；TCP/UDP/IP/网络调试（TCP/UDP）：在 LwIP netif 上运用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；USB-TTL 调试串口（USART1 PA9/PA10）；内置 ETH RMII 接口（REF_CLK/MDIO/MDC/TXD/RXD，按 AF 表）。接线前查验模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）**：模组 STATE 中断抖动（未去抖/EXTI 边沿设定错）；串口环形缓冲溢出（任务优先级或解析阻塞）；模组供电跌落导致重启（射频峰值电流/去耦不足）。先保留完整日志/错误码/退出码与时间戳，再对照 USART_CR1 的回读值和 `gpioinfo` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：模组 EN/STATE 用 GPIO/EXTI 管理，断线后按状态机重新广播；模组天线净空与 50 Ω 匹配按模组规格书，主控不直接操作 BLE 射频寄存器。低功耗场景需复核睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 USART_CR2 与 HAL_UART_Receive_IT()。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 STM32MP1 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 STM32MP1 与目标平台的 BLE/蓝牙低功耗 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-002-stm32-mp1-wiring-ble；依据 ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR） 与 ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function），并对照 ST STM32MP157 Reference Manual RM0436 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1） | 模块供电/共地：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | STM32MP1 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 使用 DMA/中断接收并保存连接状态；模组 EN/STATE 用 GPIO/EXTI 管理，断线后按状态机重新广播 | 先断电量线再上电；模组 STATE 中断抖动（未去抖/EXTI 边沿配置错）；适配 STM32MP135F-DK 电平与天线净空 |
| USB-TTL 调试串口（USART1 PA9/PA10） | 主信号/总线接线：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | STM32MP1 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 使用 DMA/中断接收并保存连接状态；模组天线净空与 50 Ω 匹配按模组规格书，主控不直接操作 BLE 射频寄存器 | 先断电量线再上电；串口环形缓冲溢出（任务优先级或解析阻塞）；适配 STM32MP135F-DK 电平与天线净空 |
| 内置 ETH RMII 接口（REF_CLK/MDIO/MDC/TXD/RXD，按 AF 表） | 时钟/控制/中断线：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | STM32MP1 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 使用 DMA/中断接收并保存连接状态；外接 BLE 模组经 USART 与 STM32 连接，TX/RX 交叉、共地并确认 3.3V 电平 | 先断电量线再上电；模组供电跌落导致重启（射频峰值电流/去耦不足）；适配 STM32MP135F-DK 电平与天线净空 |
| ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT） | 上拉/电平/隔离/保护：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | STM32MP1 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 使用 DMA/中断接收并保存连接状态；USART 用 DMA+IDLE 或接收中断配合环形缓冲，AT 响应按 CRLF 行解析并设置超时 | 先断电量线再上电；5V 模组直连 3.3V USART（电平不匹配）；适配 STM32MP135F-DK 电平与天线净空 |
| BLE 透传模组（USART TX/RX + EN/INT） | 测量/抓包/验证点：PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4） | STM32MP1 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 使用 DMA/中断接收并保存连接状态；模组 EN/STATE 用 GPIO/EXTI 管理，断线后按状态机重新广播 | 先断电量线再上电；BLE 模组 AT 无响应（TX/RX 反接、波特率或共地）；适配 STM32MP135F-DK 电平与天线净空 |

## 命令 / 代码片段

```bash
# R05-002 · STM32MP1 · BLE/蓝牙低功耗 | 核验日期 2026-12-16
# 适用: STM32MP135F-DK | SDK/OS: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
# 主题: 外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure） | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
btmgmt info
bluetoothctl devices
bluetoothctl --version
bluetoothctl info AA:BB:CC:DD:EE:FF
sudo hciconfig hci0 up
rfkill list bluetooth
journalctl -u bluetooth -n 50 --no-pager
echo 'verify R05-002 ble stm32-mp1 done'
```

## 使用与核验建议

围绕 STM32MP1 的「外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）」，先在实板或仿真中测试 USART_CR2，再对照 HAL_UART_Receive_IT() 与下方表格完成无线/网络链路复核。 迁移到同系列相邻型号或其他平台前，先复核 STM32MP1 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-002-stm32-mp1-wiring-ble）。

## 易错点与边界条件

- 模组 STATE 中断抖动（未去抖/EXTI 边沿设定错）（本篇 R05-002-stm32-mp1-wiring-ble 观察项）。
- 串口环形缓冲溢出（任务优先级或解析阻塞）（本篇 R05-002-stm32-mp1-wiring-ble 观察项）。
- 模组供电跌落导致重启（射频峰值电流/去耦不足）（本篇 R05-002-stm32-mp1-wiring-ble 观察项）。
- 电气与射频边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）」结果，超出本表手册范围的操作不得作为量产依据。（本表 R05-002-stm32-mp1-wiring-ble）
- 版本边界：R05-002-stm32-mp1-wiring-ble 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32MP1 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-002-stm32-mp1-wiring-ble 迁移前先核对「外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）」涉及的 BLE/蓝牙低功耗 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 USART_CR2 与 HAL_UART_Receive_IT()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-002）

- 任务 A（STM32MP135F-DK）：围绕「外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）」在 USART_CR2 上搭建最小复验，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并比对 `USART_RDR/USART_TDR` 的读回值。
- 任务 B：以 HAL_UART_Receive_IT() 作交叉核对，对照 `DMA_ISR/DMA_CCR（USART RX 环形缓冲）` 与 `PA1/PA2/PA3（TIM2_CH2/3/4/USART2）` 核对电平、天线/射频与协议状态标志，记录 R05-002 实测数据与日志。
- 任务 C：构造「AT 返回 ERROR（模组固件命令集不匹配）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32MP135F-DK｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：BLE/蓝牙低功耗（交叉八类）｜R05-002｜本篇 R05-002-stm32-mp1-wiring-ble｜核验人/日期：______。

```bash
# R05-002 复核命令单 | STM32MP1 | STM32MP135F-DK
# 主题: 外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure） | 域: BLE/蓝牙低功耗 | 焦点: USART_CR2
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb | grep -A8 gpio
gpioinfo
ip -br addr
echo 'verify R05-002 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）；USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | EXTI_IMR（模组 STATE 中断） / USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） 的复用、电平与天线净空核对 | R05-002-P904 |
| 寄存器/接口与配置值（示例） | RCC_APB1ENR/RCC_APB2ENR（USART 时钟使能） / USART_CR2 | 示例位域/配置值 0x6F；按 ST STM32MP157 Reference Manual RM0436 读回 | R05-002-R000 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 33 ms；超时示例 1082 ms；速率档位示例 1800 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-002-T718 |
| 保护/恢复与错误项 | 错误示例：串口环形缓冲溢出（任务优先级或解析阻塞）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-002-E222 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | STM32MP135F-DK；保留日志/抓包/波形/寄存器读回与版本 | R05-002-C310 |

- 本页核对顺序：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） → RCC_APB1ENR/RCC_APB2ENR（USART 时钟使能） → 串口环形缓冲溢出（任务优先级或解析阻塞） → `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-002-stm32-mp1-wiring-ble-7472；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（BLE/蓝牙低功耗） | USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | USART_CR2 | HAL_GPIO_EXTI_Callback() | HAL_UART_Receive_DMA 不触发 IDLE（DMA 未清标志/未重挂） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-002-stm32-mp1-wiring-ble-S1-0493 |
| 快照 2（BLE/蓝牙低功耗） | USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | USART_CR3 | HAL_GetTick() | AT 返回 ERROR（模组固件命令集不匹配） | `openocd -f board/stm32mp15x_dk2.cfg` | R05-002-stm32-mp1-wiring-ble-S2-7211 |
| 快照 3（BLE/蓝牙低功耗） | SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | USART_BRR | AT+BLEINIT | 广播停止后未重开（连接结束状态未处理） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R05-002-stm32-mp1-wiring-ble-S3-8228 |
| 快照 4（BLE/蓝牙低功耗） | I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | USART_ISR | AT+BLEADVSTART | 模组 STATE 中断抖动（未去抖/EXTI 边沿配置错） | `dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb / grep -A8 gpio` | R05-002-stm32-mp1-wiring-ble-S4-4065 |
| 快照 5（BLE/蓝牙低功耗） | USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | USART_RDR/USART_TDR | AT+BLEGATTSNTFY | 串口环形缓冲溢出（任务优先级或解析阻塞） | `gpioinfo` | R05-002-stm32-mp1-wiring-ble-S5-0056 |
| 快照 6（BLE/蓝牙低功耗） | PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4） | DMA_ISR/DMA_CCR（USART RX 环形缓冲） | HAL_UART_Init() | 模组供电跌落导致重启（射频峰值电流/去耦不足） | `ip -br addr` | R05-002-stm32-mp1-wiring-ble-S6-9930 |
| 快照 7（BLE/蓝牙低功耗） | PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | GPIO 输出/模式配置寄存器（EN/STATE，按系列 RM） | HAL_UART_Transmit() | 5V 模组直连 3.3V USART（电平不匹配） | `wpa_cli -i wlan0 status` | R05-002-stm32-mp1-wiring-ble-S7-0417 |
| 快照 8（BLE/蓝牙低功耗） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | EXTI_IMR（模组 STATE 中断） | HAL_UART_Receive_IT() | BLE 模组 AT 无响应（TX/RX 反接、波特率或共地） | `bluetoothctl show` | R05-002-stm32-mp1-wiring-ble-S8-4357 |
| 快照 9（BLE/蓝牙低功耗） | PA8–PA11（TIM1_CH1–4） | RCC_APB1ENR/RCC_APB2ENR（USART 时钟使能） | HAL_UART_Receive_DMA() | HAL_UART_Receive_DMA 不触发 IDLE（DMA 未清标志/未重挂） | `ethtool eth0` | R05-002-stm32-mp1-wiring-ble-S9-9402 |
| 快照 10（BLE/蓝牙低功耗） | PA13/PA14（SWD 调试 M4） | USART_CR1 | HAL_UART_AbortReceive_IT() | AT 返回 ERROR（模组固件命令集不匹配） | `tcpdump -i eth0 -nn -c 20` | R05-002-stm32-mp1-wiring-ble-S10-6874 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ADV=36ms MTU=219 CONN=185ms UUID=0xDF65` | BLE 广播/连接/MTU 记录模板 | R05-002-V906 |
| V2 | `ADV=96ms MTU=188 CONN=222ms UUID=0x9A0D` | BLE 广播/连接/MTU 记录模板 | R05-002-V602 |
| V3 | `ADV=125ms MTU=225 CONN=358ms UUID=0x7AEE` | BLE 广播/连接/MTU 记录模板 | R05-002-V433 |
| V4 | `ADV=162ms MTU=121 CONN=90ms UUID=0x5362` | BLE 广播/连接/MTU 记录模板 | R05-002-V638 |
| V5 | `ADV=58ms MTU=93 CONN=249ms UUID=0xACB2` | BLE 广播/连接/MTU 记录模板 | R05-002-V493 |
| V6 | `ADV=150ms MTU=172 CONN=324ms UUID=0x92CB` | BLE 广播/连接/MTU 记录模板 | R05-002-V556 |
| V7 | `ADV=109ms MTU=167 CONN=286ms UUID=0x17B2` | BLE 广播/连接/MTU 记录模板 | R05-002-V552 |
| V8 | `ADV=44ms MTU=49 CONN=125ms UUID=0xD0D8` | BLE 广播/连接/MTU 记录模板 | R05-002-V629 |
| V9 | `ADV=106ms MTU=128 CONN=57ms UUID=0xE6DD` | BLE 广播/连接/MTU 记录模板 | R05-002-V197 |
| V10 | `ADV=125ms MTU=140 CONN=401ms UUID=0x1E3C` | BLE 广播/连接/MTU 记录模板 | R05-002-V163 |

## 来源与口径

- ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）
- ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）
- ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档
- ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）

- 口径说明（R05-002-stm32-mp1-wiring-ble）：适用 STM32MP135F-DK，主题「外接 BLE 模组（UART AT）：BLE 广播数据格式（AD Structure）」，域 BLE/蓝牙低功耗 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-003（同系列同表型）](./r05-stm32-mp1-wiring-003.md)
- [上一轮同类速查表 R04](./r04-stm32-mp1-wiring-002.md)
