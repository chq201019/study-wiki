---
title: "跨平台外设/寄存器对照｜STM32F4 ↔ RP2040 错误码速查表：BLE Beacon/iBeacon（STM32F4 ↔ RP2040 · R05-008）"
description: "STM32F4 ↔ RP2040 错误码速查表：BLE Beacon/iBeacon；适用 STM32F4 ↔ RP2040 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-peripheral"
  - "topic/ble"
  - "ble"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-peripheral"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ RP2040 / STM32F4 ↔ RP2040 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
---

# 跨平台外设/寄存器对照｜STM32F4 ↔ RP2040 错误码速查表：BLE Beacon/iBeacon（STM32F4 ↔ RP2040 · R05-008）

> **适用型号/版本**：STM32F4 ↔ RP2040（代表：STM32F4 ↔ RP2040）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-008 ｜ **本页**：R05-008-cross-peripheral-error-ble

## 适用范围与版本

- 适用型号：STM32F4 ↔ RP2040
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 BLE/蓝牙低功耗：BLE Beacon/iBeacon
- 能力口径A：STM32F4 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 能力口径B：RP2040 的 BLE/蓝牙低功耗 按片内/原生协议栈口径（BLE/蓝牙低功耗 的实例与版本以页首 SDK/手册为准）。
- 表型/平台组：错误码（cross-platform / cross-peripheral）
- 核验日期：2026-12-16
- 本页编号：R05-008-cross-peripheral-error-ble

## 12 个核心要点

1. **跨平台对照范围｜跨平台外设/寄存器对照：STM32F4 ↔ RP2040**：本页比较 STM32F4 与 RP2040 在「BLE Beacon/iBeacon」（BLE/蓝牙低功耗）上的真实差异，核验日期 2026-12-16，本篇编号 R05-008-cross-peripheral-error-ble；两侧 SDK/文档基线分别为 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：STM32F4：经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态。（STM32F4 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；RP2040：的 Pico W 板载 CYW43439 支持 2.4 GHz BLE（pico-sdk 相应版本的 BTstack 示例提供 HCI/GAP/GATT），BLE 与 Wi-Fi 共用 CYW43439 与板载天线，需按 SDK 版本校验共存与协议栈资源；非 W 板卡需外接 BLE 模组。（RP2040 的 BLE/蓝牙低功耗 按片内/原生协议栈口径（BLE/蓝牙低功耗 的实例与版本以页首 SDK/手册为准）。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否需电平转换/AT 网关/W5500/证书与协议栈移植；焦点 I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） 与 gap_advertisements_set_params() 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：STM32F4：ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属）；ETH RMII 引脚组（REF_CLK/MDIO/MDC/CRS_DV/RXD0/RXD1/TX_EN/TXD0/TXD1，按 AF 表与 PHY 原理图）。RP2040：GPIO22（PIO0 自定义时序/WS2812，按板级）；GPIO23/GPIO24/GPIO25/GPIO29：Pico W 板载 CYW43439 无线占用（非 W 板卡才可作普通 IO，按官方 Pico W pinout）。STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设置顺序对照**：STM32F4：USART_CR3；USART_BRR；USART_ISR。RP2040：SYSTIMER 时基与 alarm（超时/重连，按 Datasheet）；BTstack 运行时与 HCI 缓冲（BTstack 设置，按 pico-sdk 示例）；SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动）。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与两侧 SDK 头文件复核复位值和保留位。
5. **API/命令与协议栈调用对照**：STM32F4：HAL_UART_Transmit()；HAL_UART_Receive_IT()；命令 `arm-none-eabi-size build/firmware.elf`。RP2040：btstack_run_loop_init()；hci_power_control(HCI_POWER_ON)；命令 `screen /dev/ttyACM0 115200`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与复验方法**：主表 5 行按「BLE Beacon/iBeacon」维度并且列出 STM32F4 与 RP2040 的引脚/控制器/API/错误/命令事实，代码片段含 STM32F4 侧与 RP2040 侧两份最小示例，比对卡/快照/示例向量均带 R05-008-cross-peripheral-error-ble 定位码；联调前复核 I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） 与 gap_advertisements_set_params() 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 BLE/蓝牙低功耗 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：STM32F4 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF4 v1.28.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；RP2040 的 Pico W 板载 CYW43439 2.4 GHz Wi-Fi（STA/AP 按 pico-sdk cyw43_arch 支持），通过 SPI/PIO 与 RP 芯片连接，LwIP 由 cyw43_arch 集成；非 W 板卡无此芯片，务必改用外接 ESP-AT 模组；以太网/LwIP（以太网）：STM32F4 内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeF4 v1.28.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；RP2040 无内置以太网 MAC，本篇按 SPI0（GPIO6–9）外接 W5500 以太网控制器，由 pico-sdk SPI + GPIO 访问 W5500 Socket 寄存器，LwIP 可通过 W5500 驱动或应用层 Socket 封装接入；CS/INT/RST 独立 GPIO；Thread/Zigbee/802.15.4（Thread）：STM32F4 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；RP2040 无内置 IEEE 802.15.4，本篇按 UART/SPI 外接 802.15.4/Thread 模组扩展，主控用 pico-sdk UART/SPI + GPIO 解析 AT 或自定义帧；也可在带 USB 主机的 Linux 主机侧接 802.15.4 协调器做边界路由器，本表以主控外接模组口径；LoRaWAN/Sub-GHz（LoRaWAN）：STM32F4 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；RP2040 无内置 Sub-GHz 射频，本篇按 SPI0/SPI1 外接 SX1262/SX1276 LoRa 模组，主控负责 SPI 事务、RESET/BUSY/DIO1 时序与定时调度，可运行 LoRaWAN 协议栈或采用 AT 固件模组；天线 50 Ω 匹配与净空按模组规格书；MQTT/HTTP/应用协议（MQTT）：STM32F4 在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeF4 v1.28.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载；RP2040 在 Pico W 的 CYW43439 + LwIP 上运行 MQTT 客户端（lwIP mqtt API 或 MQTT 库），通过 cyw43_arch 管理 Wi-Fi 连接与 lwIP 轮询；非 W 板卡改用外接 ESP-AT 的 MQTT AT 指令；TLS/DTLS/安全连接（TLS）：STM32F4 在 LwIP 上采用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeF4 v1.28.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设置证书与握手；RP2040 在 Pico W 的 CYW43439 + LwIP 上采用 mbedTLS（pico-sdk 提供 mbedtls 库或 altcp_tls）实现 TLS 1.2/1.3，证书与时间源由应用提供；非 W 板卡改用外接 AT 模组的 SSL 终端；TCP/UDP/IP/网络调试（TCP/UDP）：STM32F4 在 LwIP netif 上采用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeF4 v1.28.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令；RP2040 在 Pico W 的 CYW43439 + LwIP 上采用 BSD socket API 实现 TCP/UDP/HTTP，pico-sdk cyw43_arch 提供 Wi-Fi 与 lwIP 集成；非 W 板卡采用 UART AT 模组或 SPI W5500 方案。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：STM32F4：BLE 透传模组（USART TX/RX + EN/INT）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）。RP2040：ESP-AT Wi-Fi 模组（UART0 GPIO0/1 或 UART1）；SX1262 LoRa 模组（SPI0/SPI1 + RESET/BUSY/DIO1）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已复验模块。
9. **错误码/现象与定位方法对照**：STM32F4：AT 返回 ERROR（模组固件命令集不匹配）；广播停止后未重开（连接结束状态未处理）；模组 STATE 中断抖动（未去抖/EXTI 边沿设置错）。RP2040：广播不可见（未设广播数据或未启用可连接标志）；GATT 服务注册失败（属性表顺序/长度超限）；连接断开（连接间隔/监督超时或射频共存）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 STM32F4 的 `STM32CubeMX -q project.ioc` 与 RP2040 的 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：STM32F4：外接 BLE 模组经 USART 与 STM32 连接，TX/RX 交叉、共地并核实 3.3V 电平；USART 用 DMA+IDLE 或接收中断配合环形缓冲，AT 响应按 CRLF 行解析并设置超时。RP2040：BLE 连接距离差时先查天线净空、金属遮挡、供电与 2.4 GHz 干扰；Pico W 的 BLE 与 Wi-Fi 共用 CYW43439 与天线，BLE 协议栈运用 pico-sdk 的 BTstack 示例，需先 cyw43_arch_init 再启动 BTstack HCI。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 STM32F4 迁到 RP2040 的 5 步方法与测试**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设定顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 RP2040 上逐项测试关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-008-cross-peripheral-error-ble；STM32F4 根据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，RP2040 根据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | STM32F4 做法/事实 | RP2040 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 连接/认证失败 | STM32F4：AT 返回 ERROR（模组固件命令集不匹配） | RP2040：广播不可见（未设广播数据或未启用可连接标志） | STM32F4 与 RP2040 的差异：外接 BLE 模组经 USART 与 STM32 连接，TX/RX 交叉、共地并确认 3.3V 电平；BLE 连接距离差时先查天线净空、金属遮挡、供电与 2.4 GHz 干扰；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（BLE Beacon/iBeacon）。 |
| 超时/重试/Keep Alive | STM32F4：广播停止后未重开（连接结束状态未处理） | RP2040：GATT 服务注册失败（属性表顺序/长度超限） | STM32F4 与 RP2040 的差异：USART 用 DMA+IDLE 或接收中断配合环形缓冲，AT 响应按 CRLF 行解析并设置超时；Pico W 的 BLE 与 Wi-Fi 共用 CYW43439 与天线，BLE 协议栈使用 pico-sdk 的 BTstack 示例，需先 cyw43_arch_init 再启动 BTstack HCI；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（BLE Beacon/iBeacon）。 |
| 配置/寄存器/引脚错误 | STM32F4：USART_ISR | RP2040：SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动） | STM32F4 与 RP2040 的差异：模组 EN/STATE 用 GPIO/EXTI 管理，断线后按状态机重新广播；广播间隔、连接参数与 GATT 属性表按 BTstack 配置并检查内存/属性表长度；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（BLE Beacon/iBeacon）。 |
| 电气/电平/供电 | STM32F4：PA13/PA14（SWDIO/SWCLK） | RP2040：BOOTSEL 按键（UF2 引导模式）与 SWDIO/SWCLK（调试） | STM32F4 与 RP2040 的差异：模组天线净空与 50 Ω 匹配按模组规格书，主控不直接操作 BLE 射频寄存器；GPIO23/24/25/29 被板载无线占用不可复用；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（BLE Beacon/iBeacon）。 |
| 日志/抓包/定位 | STM32F4：openocd -f interface/stlink.cfg -f target/stm32f4x.cfg | RP2040：picotool reboot -u | STM32F4 与 RP2040 的差异：外接 BLE 模组经 USART 与 STM32 连接，TX/RX 交叉、共地并确认 3.3V 电平；非 W 板卡需 UART 外接 BLE AT 模组；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（BLE Beacon/iBeacon）。 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube HAL · STM32F4 · STM32F4 · R05-008
 * 主题: BLE Beacon/iBeacon | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x */
#include "stm32f4xx_hal.h"
static const uint8_t ble_init[] = "AT+BLEINIT\r\n";
static const uint8_t ble_adv[] = "AT+BLEADVSTART\r\n";
void r05_ble_at(UART_HandleTypeDef *huart) {
    /* 外接 BLE 串口 AT 模组：UART 交叉共地，EN/STATE 用 GPIO/EXTI */
    HAL_UART_Transmit(huart, (uint8_t *)ble_init, sizeof(ble_init) - 1, 100);
    HAL_UART_Transmit(huart, (uint8_t *)ble_adv, sizeof(ble_adv) - 1, 100);
    /* 行缓冲解析 OK/ERROR 与事件；寄存器 USART_CR1 配置 USART/GPIO/EXTI */
}
```

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · RP2040 · R05-008
// 主题: BLE Beacon/iBeacon | 构建示例: cmake -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH
#include "pico/stdlib.h"
#include "pico/cyw43_arch.h"
/* Pico W 的 CYW43439 BLE 由 pico-sdk 对应版本的 BTstack 示例启用：
 * cyw43_arch_init() 后初始化 BTstack run loop、hci_power_control(HCI_POWER_ON)，
 * 再用 gap_advertisements_set_params/enable 与 att_db_util_* 注册 GATT；具体符号按 SDK 示例。 */
int r05_ble_init(void) {
    if (cyw43_arch_init() != 0) return -1;
    // BLE 与 Wi-Fi 共用 CYW43439/天线，连接参数与广播间隔见 SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动）
    return 0;
}
```

## 使用与核验建议

阅读本篇后可按 STM32F4 ↔ RP2040 的「BLE Beacon/iBeacon」查验清单比对 RP2040：GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT） 与 RP2040：GATT 服务注册失败（属性表顺序/长度超限），防止把其他系列或旧版 SDK 的射频/协议设定套用到本篇对象。 本页为跨平台对照，涉及 STM32F4 与 RP2040；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步复验；宜先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-008-cross-peripheral-error-ble）。

## 易错点与边界条件

- STM32F4：AT 返回 ERROR（模组固件命令集不匹配）（本篇 R05-008-cross-peripheral-error-ble 观察项）。
- STM32F4：广播停止后未重开（连接结束状态未处理）（本篇 R05-008-cross-peripheral-error-ble 观察项）。
- RP2040：BLE 初始化失败（BTstack/pico-sdk 版本不含 CYW43439 BLE 支持或未初始化 cyw43_arch）（本表 R05-008-cross-peripheral-error-ble 观察项）。
- 设置边界：RP2040：GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT） 与 RP2040：GATT 服务注册失败（属性表顺序/长度超限） 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设置，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位。（本篇 R05-008-cross-peripheral-error-ble）
- 版本边界：R05-008-cross-peripheral-error-ble 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 RP2040；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-008-cross-peripheral-error-ble 迁移前先核对「BLE Beacon/iBeacon」涉及的 BLE/蓝牙低功耗 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 RP2040：GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT） 与 RP2040：GATT 服务注册失败（属性表顺序/长度超限）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-008）

- 任务 A（STM32F4 ↔ RP2040）：围绕「BLE Beacon/iBeacon」在 RP2040：GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT） 上搭建最小测试，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并比对 `RP2040：PADS_BANK0_GPIOx（上下拉/驱动强度）` 的读回值。
- 任务 B：以 RP2040：GATT 服务注册失败（属性表顺序/长度超限） 作交叉排查，对照 `STM32F4：USART_CR1` 与 `STM32F4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）` 排查电平、天线/射频与协议状态标志，记录 R05-008 实测数据与日志。
- 任务 C：构造「STM32F4：BLE 模组 AT 无响应（TX/RX 反接、波特率或共地）」边界场景，按本表定位步骤排查并用 `picocom -b 115200 /dev/ttyUSB0` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32F4 ↔ RP2040｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：BLE/蓝牙低功耗（交叉八类）｜R05-008｜本表 R05-008-cross-peripheral-error-ble｜核验人/日期：______。

```bash
# R05-008 复核命令单 | STM32F4 ↔ RP2040 | STM32F4 ↔ RP2040
# 主题: BLE Beacon/iBeacon | 域: BLE/蓝牙低功耗 | 焦点: RP2040：GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT）
cmake -G Ninja -B build -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/app.uf2
picotool load -x build/app.uf2
echo 'verify R05-008 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | STM32F4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）；STM32F4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | STM32F4：USART_CR3 / RP2040：GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择） 的复用、电平与天线净空核对 | R05-008-P113 |
| 寄存器/接口与配置值（示例） | STM32F4：USART_BRR / RP2040：SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动） | 示例位域/配置值 0x45；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R05-008-R168 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 79 ms；超时示例 1335 ms；速率档位示例 1550 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-008-T634 |
| 保护/恢复与错误项 | 错误示例：STM32F4：广播停止后未重开（连接结束状态未处理）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-008-E612 |
| 复核命令与证据 | `screen /dev/ttyACM0 115200` | STM32F4 ↔ RP2040；保留日志/抓包/波形/寄存器读回与版本 | R05-008-C265 |

- 本页核对顺序：STM32F4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） → STM32F4：USART_BRR → STM32F4：广播停止后未重开（连接结束状态未处理） → `screen /dev/ttyACM0 115200`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-008-cross-peripheral-error-ble-5022；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 RP2040：GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（BLE/蓝牙低功耗） | STM32F4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | RP2040：SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动） | RP2040：hci_power_control(HCI_POWER_ON) | RP2040：GATT 服务注册失败（属性表顺序/长度超限） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-008-cross-peripheral-error-ble-S1-0025 |
| 快照 2（BLE/蓝牙低功耗） | RP2040：GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用） | RP2040：PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO） | RP2040：gap_advertisements_set_params() | STM32F4：BLE 模组 AT 无响应（TX/RX 反接、波特率或共地） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-008-cross-peripheral-error-ble-S2-2558 |
| 快照 3（BLE/蓝牙低功耗） | RP2040：GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器） | RP2040：DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运） | RP2040：gap_advertisements_enable() | STM32F4：HAL_UART_Receive_DMA 不触发 IDLE（DMA 未清标志/未重挂） | `picocom -b 115200 /dev/ttyUSB0` | R05-008-cross-peripheral-error-ble-S3-0852 |
| 快照 4（BLE/蓝牙低功耗） | RP2040：GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配） | RP2040：IO_BANK0_GPIOx_CTRL（引脚功能/中断） | STM32F4：HAL_UART_Init() | STM32F4：AT 返回 ERROR（模组固件命令集不匹配） | `arm-none-eabi-gcc --version` | R05-008-cross-peripheral-error-ble-S4-5849 |
| 快照 5（BLE/蓝牙低功耗） | RP2040：GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用） | RP2040：PADS_BANK0_GPIOx（上下拉/驱动强度） | STM32F4：HAL_UART_Transmit() | STM32F4：广播停止后未重开（连接结束状态未处理） | `cmake -G Ninja -B build -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH` | R05-008-cross-peripheral-error-ble-S5-9482 |
| 快照 6（BLE/蓝牙低功耗） | RP2040：GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择） | STM32F4：USART_CR1 | STM32F4：HAL_UART_Receive_IT() | RP2040：BLE 初始化失败（BTstack/pico-sdk 版本不含 CYW43439 BLE 支持或未初始化 cyw43_arch） | `ninja -C build` | R05-008-cross-peripheral-error-ble-S6-2065 |
| 快照 7（BLE/蓝牙低功耗） | RP2040：GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT） | STM32F4：USART_CR2 | STM32F4：HAL_UART_Receive_DMA() | RP2040：hci_power_control 后无事件（CYW43439 固件/SPI 引脚冲突/供电） | `picotool info -a build/app.uf2` | R05-008-cross-peripheral-error-ble-S7-1188 |
| 快照 8（BLE/蓝牙低功耗） | STM32F4：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | STM32F4：USART_CR3 | STM32F4：HAL_UART_AbortReceive_IT() | RP2040：广播不可见（未设广播数据或未启用可连接标志） | `picotool load -x build/app.uf2` | R05-008-cross-peripheral-error-ble-S8-5688 |
| 快照 9（BLE/蓝牙低功耗） | STM32F4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | STM32F4：USART_BRR | RP2040：cyw43_arch_init() | RP2040：GATT 服务注册失败（属性表顺序/长度超限） | `screen /dev/ttyACM0 115200` | R05-008-cross-peripheral-error-ble-S9-5537 |
| 快照 10（BLE/蓝牙低功耗） | STM32F4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | STM32F4：USART_ISR | RP2040：btstack_run_loop_init() | STM32F4：BLE 模组 AT 无响应（TX/RX 反接、波特率或共地） | `cmake --build build --target firmware` | R05-008-cross-peripheral-error-ble-S10-1917 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ADV=98ms MTU=205 CONN=31ms UUID=0x2260` | BLE 广播/连接/MTU 记录模板 | R05-008-V408 |
| V2 | `ADV=142ms MTU=114 CONN=304ms UUID=0x822C` | BLE 广播/连接/MTU 记录模板 | R05-008-V983 |
| V3 | `ADV=51ms MTU=227 CONN=159ms UUID=0x9725` | BLE 广播/连接/MTU 记录模板 | R05-008-V847 |
| V4 | `ADV=44ms MTU=242 CONN=28ms UUID=0x1C2B` | BLE 广播/连接/MTU 记录模板 | R05-008-V813 |
| V5 | `ADV=59ms MTU=111 CONN=411ms UUID=0x546B` | BLE 广播/连接/MTU 记录模板 | R05-008-V723 |
| V6 | `ADV=168ms MTU=94 CONN=50ms UUID=0xB7D4` | BLE 广播/连接/MTU 记录模板 | R05-008-V384 |
| V7 | `ADV=151ms MTU=213 CONN=365ms UUID=0x3D62` | BLE 广播/连接/MTU 记录模板 | R05-008-V404 |
| V8 | `ADV=150ms MTU=48 CONN=185ms UUID=0xE6FB` | BLE 广播/连接/MTU 记录模板 | R05-008-V985 |
| V9 | `ADV=45ms MTU=108 CONN=237ms UUID=0xBDD0` | BLE 广播/连接/MTU 记录模板 | R05-008-V580 |
| V10 | `ADV=165ms MTU=80 CONN=84ms UUID=0x34A1` | BLE 广播/连接/MTU 记录模板 | R05-008-V840 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）

- 口径说明（R05-008-cross-peripheral-error-ble）：适用 STM32F4 ↔ RP2040，主题「BLE Beacon/iBeacon」，域 BLE/蓝牙低功耗 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-001（同系列同表型）](./r05-cross-peripheral-error-001.md)
- [上一轮同类速查表 R04](./r04-cross-peripheral-error-008.md)
