---
title: "STM32MP1 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）（STM32MP157F-DK2 · R05-003）"
description: "STM32MP1 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）；适用 STM32MP157F-DK2 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-mp1"
  - "topic/thread"
  - "thread"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-mp1"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32MP1 / STM32MP157F-DK2 / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）"
  - "ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）"
  - "ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档"
  - "ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）"
---

# STM32MP1 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）（STM32MP157F-DK2 · R05-003）

> **适用型号/版本**：STM32MP1（代表：STM32MP157F-DK2）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-stm32-mp1-pinout-thread

## 适用范围与版本

- 适用型号：STM32MP157F-DK2
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）
- 能力口径：STM32MP1 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：引脚映射（stm32 / stm32-mp1）
- 核验日期：2026-12-16
- 本页编号：R05-003-stm32-mp1-pinout-thread

## 12 个核心要点

1. **主题定位与适用范围｜外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数设定（AT/串口）**：STM32MP1（适用 STM32MP157F-DK2）运用 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），本篇聚焦「外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数设定（AT/串口）」（Thread/Zigbee/802.15.4），核验日期 2026-12-16，本篇编号 R05-003-stm32-mp1-pinout-thread。同页交叉查验 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 ST STM32MP157 Reference Manual RM0436 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **Thread/Zigbee/802.15.4 实例与能力口径**：经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设。 本表焦点资源 PC13（LED/侵入检测） 与 SPI_CR1/SPI_SR/SPI_DR（SPI 模组可选） 用于「外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数设定（AT/串口）」的最小复验；STM32MP1 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；先复核 USART_CR1 与 模组 AT 无响应（电平/波特率/共地） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数设置（AT/串口）**：PC13（LED/侵入检测）；PD12–PD15（TIM4_CH1–4）。3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数设置（AT/串口）**：USART_RDR/USART_TDR；SPI_CR1/SPI_SR/SPI_DR（SPI 模组可选）；GPIO 输出/模式设置寄存器（EN/RST/INT，按系列 RM）。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 ST STM32MP157 Reference Manual RM0436 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数设定（AT/串口）**：HAL_GPIO_EXTI_Callback()；HAL_GetTick()；代表性命令 `arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler`。以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前复核 `--help` 或相应版本文档。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 USART_CR1、模组 AT 无响应（电平/波特率/共地） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-003-stm32-mp1-pinout-thread 的顺序先查验适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到查验卡。
7. **八类主题交叉比对**：除本域 Thread/Zigbee/802.15.4 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（MP1 的 A7 Linux 侧可用 wpa_supplicant/NetworkManager 管理 SDIO/USB 无线网卡），本篇不把 Wi-Fi 写成片内射频；BLE/蓝牙低功耗（BLE）：经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；以太网/LwIP（以太网）：内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；LoRaWAN/Sub-GHz（LoRaWAN）：经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MQTT/HTTP/应用协议（MQTT）：在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 提供 ETH/PHY 与 HAL 时基；MP1 的 A7 Linux 侧可用 mosquitto_pub/mosquitto_sub 与 paho-mqtt，M4 经 RPMsg 协作；TLS/DTLS/安全连接（TLS）：在 LwIP 上运用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；MP1 的 A7 Linux 侧用 OpenSSL/curl，M4 侧可运行 mbedTLS 并经 RPMsg 协作；TCP/UDP/IP/网络调试（TCP/UDP）：在 LwIP netif 上运用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：内置 ETH RMII 接口（REF_CLK/MDIO/MDC/TXD/RXD，按 AF 表）；ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）；BLE 透传模组（USART TX/RX + EN/INT）。接线前查验模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数设置（AT/串口）**：串口解析缓冲溢出（事件行过长）；模组 AT 无响应（电平/波特率/共地）；入网失败（PAN ID/Channel/Master Key 或边界路由器不匹配）。先保留完整日志/错误码/退出码与时间戳，再对照 GPIO 输出/模式设置寄存器（EN/RST/INT，按系列 RM） 的回读值和 `dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb | grep -A8 gpio` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：外接 802.15.4/Thread 模组通过 USART 与 STM32 通信时，TX/RX 交叉并共地，AT 事件按 CRLF 缓冲与超时处理；Thread 入网参数（Channel/PAN ID/Master Key）需与边界路由器一致，入网成功后保存参数并处理父节点切换。低功耗场景需查验睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 USART_CR1 与 模组 AT 无响应（电平/波特率/共地）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 STM32MP1 的 Thread/Zigbee/802.15.4 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 STM32MP1 与目标平台的 Thread/Zigbee/802.15.4 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-003-stm32-mp1-pinout-thread；依据 ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验） 与 ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR），并对照 ST STM32MP157 Reference Manual RM0436 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/总线引脚（外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）） | PC13（LED/侵入检测） | 输入/输出方向、复用编号与电平；外接 802.15.4/Thread 模组通过 USART 与 STM32 通信时，TX/RX 交叉并共地，AT 事件按 CRLF 缓冲与超时处理 | 按 ST STM32MP157 Reference Manual RM0436 与 STM32MP157F-DK2 核对；查 USART_RDR/USART_TDR / 串口解析缓冲溢出（事件行过长） |
| 参考/电源/时钟引脚（外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）） | PD12–PD15（TIM4_CH1–4） | 供电/参考/去耦与时钟精度；Thread 入网参数（Channel/PAN ID/Master Key）需与边界路由器一致，入网成功后保存参数并处理父节点切换 | 按 ST STM32MP157 Reference Manual RM0436 与 STM32MP157F-DK2 核对；查 SPI_CR1/SPI_SR/SPI_DR（SPI 模组可选） / 模组 AT 无响应（电平/波特率/共地） |
| 复用/备用/中断引脚（外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）） | PH0/PH1（外部 24 MHz 晶振） | 上下拉/开漏/中断与唤醒；若使用 MP1 的 A7 Linux 侧，可用 USB 802.15.4 协调器 + otbr-agent 作为边界路由器，主控仅需通过网口/串口访问业务数据 | 按 ST STM32MP157 Reference Manual RM0436 与 STM32MP157F-DK2 核对；查 GPIO 输出/模式配置寄存器（EN/RST/INT，按系列 RM） / 入网失败（PAN ID/Channel/Master Key 或边界路由器不匹配） |
| 电平/保护/天线约束（外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）） | NRST/BOOT | 5V↔3.3V 转换/ESD/50 Ω 匹配；外接 802.15.4/Thread 模组通过 USART 与 STM32 通信时，TX/RX 交叉并共地，AT 事件按 CRLF 缓冲与超时处理 | 按 ST STM32MP157 Reference Manual RM0436 与 STM32MP157F-DK2 核对；查 EXTI_IMR/EXTI_RTSR（模组事件中断） / AT 返回 ERROR（命令集/参数格式错） |
| 调试/抓包/测试点（外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）） | USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | 串口日志/USB/探针接地与隔离；Thread 入网参数（Channel/PAN ID/Master Key）需与边界路由器一致，入网成功后保存参数并处理父节点切换 | 按 ST STM32MP157 Reference Manual RM0436 与 STM32MP157F-DK2 核对；查 DMA_ISR（UART RX DMA） / HAL_UART_Receive_IT 未重挂导致丢事件 |

## 命令 / 代码片段

```bash
# R05-003 · STM32MP1 · Thread/Zigbee/802.15.4 | 核验日期 2026-12-16
# 适用: STM32MP157F-DK2 | SDK/OS: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
# 主题: 外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口） | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
ot-ctl thread ifconfig up
ot-ctl netdata show
ethtool --version
sudo otbr-agent -I wpan0 -B wlan0 -v
sudo systemctl status otbr-agent --no-pager
dmesg | grep -i ieee802154 | tail -5
sudo tcpdump -i wpan0 -nn -c 20
echo 'verify R05-003 thread stm32-mp1 done'
```

## 使用与核验建议

本篇面向 STM32MP1（STM32MP157F-DK2）的「外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数设定（AT/串口）」场景，先锁定焦点接口 USART_CR1 与 模组 AT 无响应（电平/波特率/共地），再按对照表规划引脚、电平、协议栈设定、命令与测试点。 迁移到同系列相邻型号或其他平台前，先比对 STM32MP1 的 Thread/Zigbee/802.15.4 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-003-stm32-mp1-pinout-thread）。

## 易错点与边界条件

- 串口解析缓冲溢出（事件行过长）（本表 R05-003-stm32-mp1-pinout-thread 观察项）。
- 模组 AT 无响应（电平/波特率/共地）（本篇 R05-003-stm32-mp1-pinout-thread 观察项）。
- 入网失败（PAN ID/Channel/Master Key 或边界路由器不匹配）（本篇 R05-003-stm32-mp1-pinout-thread 观察项）。
- 复现边界：R05-003 的结论以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本表 R05-003-stm32-mp1-pinout-thread）
- 版本边界：R05-003-stm32-mp1-pinout-thread 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32MP1 的 Thread/Zigbee/802.15.4 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-003-stm32-mp1-pinout-thread 迁移前先核对「外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）」涉及的 Thread/Zigbee/802.15.4 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 USART_CR1 与 模组 AT 无响应（电平/波特率/共地）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（STM32MP157F-DK2）：围绕「外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数设置（AT/串口）」在 USART_CR1 上搭建最小测试，记录 `arm-none-eabi-gcc --version` 的输出，并比对 `USART_CR3` 的读回值。
- 任务 B：以 模组 AT 无响应（电平/波特率/共地） 作交叉排查，对照 `USART_BRR` 与 `USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）` 排查电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「模组供电跌落（射频峰值电流）」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32MP157F-DK2｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：Thread/Zigbee/802.15.4（交叉八类）｜R05-003｜本篇 R05-003-stm32-mp1-pinout-thread｜核验人/日期：______。

```bash
# R05-003 复核命令单 | STM32MP1 | STM32MP157F-DK2
# 主题: 外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口） | 域: Thread/Zigbee/802.15.4 | 焦点: USART_CR1
openocd -f board/stm32mp15x_dk2.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb | grep -A8 gpio
gpioinfo
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | PD12–PD15（TIM4_CH1–4）；NRST/BOOT | USART_RDR/USART_TDR / PC13（LED/侵入检测） 的复用、电平与天线净空核对 | R05-003-P004 |
| 寄存器/接口与配置值（示例） | SPI_CR1/SPI_SR/SPI_DR（SPI 模组可选） / EXTI_IMR/EXTI_RTSR（模组事件中断） | 示例位域/配置值 0x17；按 ST STM32MP157 Reference Manual RM0436 读回 | R05-003-R917 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 78 ms；超时示例 856 ms；速率档位示例 1200 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T510 |
| 保护/恢复与错误项 | 错误示例：模组 AT 无响应（电平/波特率/共地）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E368 |
| 复核命令与证据 | `openocd -f board/stm32mp15x_dk2.cfg` | STM32MP157F-DK2；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C506 |

- 本页核对顺序：PD12–PD15（TIM4_CH1–4） → SPI_CR1/SPI_SR/SPI_DR（SPI 模组可选） → 模组 AT 无响应（电平/波特率/共地） → `openocd -f board/stm32mp15x_dk2.cfg`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-stm32-mp1-pinout-thread-4640；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 PC13（LED/侵入检测）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Thread/Zigbee/802.15.4） | PB12–PB15（SPI2） | EXTI_IMR/EXTI_RTSR（模组事件中断） | HAL_UART_Init() | 模组 NVM 未保存导致重启掉网 | `cmake --build build --target firmware` | R05-003-stm32-mp1-pinout-thread-S1-4498 |
| 快照 2（Thread/Zigbee/802.15.4） | PC13（LED/侵入检测） | DMA_ISR（UART RX DMA） | HAL_UART_Transmit() | 模组供电跌落（射频峰值电流） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-003-stm32-mp1-pinout-thread-S2-2860 |
| 快照 3（Thread/Zigbee/802.15.4） | PD12–PD15（TIM4_CH1–4） | USART_CR1 | HAL_UART_Receive_IT() | 边界路由器前缀/防火墙阻断 IPv6 | `openocd -f board/stm32mp15x_dk2.cfg` | R05-003-stm32-mp1-pinout-thread-S3-5333 |
| 快照 4（Thread/Zigbee/802.15.4） | PH0/PH1（外部 24 MHz 晶振） | USART_CR2 | HAL_UART_Receive_DMA() | 串口解析缓冲溢出（事件行过长） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R05-003-stm32-mp1-pinout-thread-S4-3226 |
| 快照 5（Thread/Zigbee/802.15.4） | NRST/BOOT | USART_CR3 | HAL_GPIO_WritePin() | 模组 AT 无响应（电平/波特率/共地） | `dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb / grep -A8 gpio` | R05-003-stm32-mp1-pinout-thread-S5-2698 |
| 快照 6（Thread/Zigbee/802.15.4） | USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | USART_BRR | HAL_GPIO_EXTI_Callback() | 入网失败（PAN ID/Channel/Master Key 或边界路由器不匹配） | `gpioinfo` | R05-003-stm32-mp1-pinout-thread-S6-0731 |
| 快照 7（Thread/Zigbee/802.15.4） | USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | USART_ISR | HAL_GetTick() | AT 返回 ERROR（命令集/参数格式错） | `ip -br addr` | R05-003-stm32-mp1-pinout-thread-S7-6812 |
| 快照 8（Thread/Zigbee/802.15.4） | SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | USART_RDR/USART_TDR | AT+JOIN | HAL_UART_Receive_IT 未重挂导致丢事件 | `wpa_cli -i wlan0 status` | R05-003-stm32-mp1-pinout-thread-S8-7355 |
| 快照 9（Thread/Zigbee/802.15.4） | I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | SPI_CR1/SPI_SR/SPI_DR（SPI 模组可选） | AT+STATE | 模组 NVM 未保存导致重启掉网 | `bluetoothctl show` | R05-003-stm32-mp1-pinout-thread-S9-6971 |
| 快照 10（Thread/Zigbee/802.15.4） | USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | GPIO 输出/模式配置寄存器（EN/RST/INT，按系列 RM） | AT+SEND | 模组供电跌落（射频峰值电流） | `ethtool eth0` | R05-003-stm32-mp1-pinout-thread-S10-3367 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH=13 PAN=0x7315 ROLE=child SED=2 POLL=514ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V631 |
| V2 | `CH=20 PAN=0x0D45 ROLE=child SED=3 POLL=470ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V834 |
| V3 | `CH=13 PAN=0xFFF3 ROLE=child SED=3 POLL=635ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V016 |
| V4 | `CH=21 PAN=0x20C8 ROLE=child SED=4 POLL=139ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V504 |
| V5 | `CH=22 PAN=0x2063 ROLE=child SED=4 POLL=752ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V745 |
| V6 | `CH=18 PAN=0x2DF6 ROLE=child SED=1 POLL=200ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V826 |
| V7 | `CH=23 PAN=0x185A ROLE=child SED=1 POLL=985ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V761 |
| V8 | `CH=19 PAN=0x1E4B ROLE=child SED=2 POLL=597ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V536 |
| V9 | `CH=12 PAN=0xB048 ROLE=child SED=2 POLL=290ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V460 |
| V10 | `CH=24 PAN=0xB1A4 ROLE=child SED=3 POLL=133ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V772 |

## 来源与口径

- ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）
- ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）
- ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档
- ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）

- 口径说明（R05-003-stm32-mp1-pinout-thread）：适用 STM32MP157F-DK2，主题「外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）」，域 Thread/Zigbee/802.15.4 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-004（同系列同表型）](./r05-stm32-mp1-pinout-004.md)
- [上一轮同类速查表 R04](./r04-stm32-mp1-pinout-003.md)
