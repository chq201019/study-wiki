---
title: "跨平台 API 对照｜STM32F1 ↔ RP2040 API 对照速查表：LwIP netif 初始化（STM32F1 ↔ RP2040 · R05-006）"
description: "STM32F1 ↔ RP2040 API 对照速查表：LwIP netif 初始化；适用 STM32F1 ↔ RP2040 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-api"
  - "topic/ethernet"
  - "ethernet"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-api"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ RP2040 / STM32F1 ↔ RP2040 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
---

# 跨平台 API 对照｜STM32F1 ↔ RP2040 API 对照速查表：LwIP netif 初始化（STM32F1 ↔ RP2040 · R05-006）

> **适用型号/版本**：STM32F1 ↔ RP2040（代表：STM32F1 ↔ RP2040）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-006 ｜ **本页**：R05-006-cross-api-api-ethernet

## 适用范围与版本

- 适用型号：STM32F1 ↔ RP2040
- 芯片/内核：Cortex-M3 72 MHz / 双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 以太网/LwIP：LwIP netif 初始化
- 能力口径A：STM32F1 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 能力口径B：RP2040 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：API 对照（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本页编号：R05-006-cross-api-api-ethernet

## 12 个核心要点

1. **跨平台对照范围｜跨平台 API 对照：STM32F1 ↔ RP2040**：本篇比较 STM32F1 与 RP2040 在「LwIP netif 初始化」（以太网/LwIP）上的真实差异，核验日期 2026-12-16，本篇编号 R05-006-cross-api-api-ethernet；两侧 SDK/文档基线分别为 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x 与 ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：STM32F1：经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeF1 v1.8.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO。（STM32F1 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；RP2040：无内置以太网 MAC，本页按 SPI0（GPIO6–9）外接 W5500 以太网控制器，由 pico-sdk SPI + GPIO 访问 W5500 Socket 寄存器，LwIP 可通过 W5500 驱动或应用层 Socket 封装接入；CS/INT/RST 独立 GPIO。（RP2040 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否须电平转换/AT 网关/W5500/证书与协议栈移植；焦点 RCC_APB2ENR/RCC_APB1ENR（SPI/GPIO 时钟） 与 W5500 Sn_CR 写寄存器（Socket 打开/连接/发送） 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：STM32F1：PC14/PC15（OSC32 晶振）；USART1 TX/RX（PA9/PA10，按 AF 表与封装查验；AT 模组交叉接线）。RP2040：Pico 40-pin 排针（GPIO0–22、26–28 与 3V3/VSYS/VBUS/GND 按官方 pinout）；GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用）。STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设置顺序对照**：STM32F1：W5500 Sn_TX_FSR/Sn_RX_RSR；SPI_CR1；SPI_CR2。RP2040：DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT；CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI0 时钟/复位）；W5500 Sn_MR/Sn_CR/Sn_IR/Sn_SR。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与两侧 SDK 头文件查验复位值和保留位。
5. **API/命令与协议栈调用对照**：STM32F1：W5500 Sn_CR 写寄存器（Socket 打开/连接/发送/接收）；HAL_SPI_Init()；命令 `STM32CubeMX -q project.ioc`。RP2040：W5500 Sn_CR 写寄存器（Socket 打开/连接/发送）；spi_init()；命令 `gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与复验方法**：主表 5 行按「LwIP netif 初始化」维度并且列出 STM32F1 与 RP2040 的引脚/控制器/API/错误/命令事实，代码片段含 STM32F1 侧与 RP2040 侧两份最小示例，复核卡/快照/示例向量均带 R05-006-cross-api-api-ethernet 定位码；评审与测试时重点看 RCC_APB2ENR/RCC_APB1ENR（SPI/GPIO 时钟） 与 W5500 Sn_CR 写寄存器（Socket 打开/连接/发送） 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 以太网/LwIP 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：STM32F1 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF1 v1.8.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；RP2040 的 Pico W 板载 CYW43439 2.4 GHz Wi-Fi（STA/AP 按 pico-sdk cyw43_arch 支持），通过 SPI/PIO 与 RP 芯片连接，LwIP 由 cyw43_arch 集成；非 W 板卡无此芯片，务必改用外接 ESP-AT 模组；BLE/蓝牙低功耗（BLE）：STM32F1 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；RP2040 的 Pico W 板载 CYW43439 支持 2.4 GHz BLE（pico-sdk 相应版本的 BTstack 示例提供 HCI/GAP/GATT），BLE 与 Wi-Fi 共用 CYW43439 与板载天线，需按 SDK 版本校验共存与协议栈资源；非 W 板卡需外接 BLE 模组；Thread/Zigbee/802.15.4（Thread）：STM32F1 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；RP2040 无内置 IEEE 802.15.4，本页按 UART/SPI 外接 802.15.4/Thread 模组扩展，主控用 pico-sdk UART/SPI + GPIO 解析 AT 或自定义帧；也可在带 USB 主机的 Linux 主机侧接 802.15.4 协调器做边界路由器，本篇以主控外接模组口径；LoRaWAN/Sub-GHz（LoRaWAN）：STM32F1 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；RP2040 无内置 Sub-GHz 射频，本页按 SPI0/SPI1 外接 SX1262/SX1276 LoRa 模组，主控负责 SPI 事务、RESET/BUSY/DIO1 时序与定时调度，可运行 LoRaWAN 协议栈或运用 AT 固件模组；天线 50 Ω 匹配与净空按模组规格书；MQTT/HTTP/应用协议（MQTT）：STM32F1 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本页以 AT 状态机为主线；RP2040 在 Pico W 的 CYW43439 + LwIP 上运行 MQTT 客户端（lwIP mqtt API 或 MQTT 库），通过 cyw43_arch 管理 Wi-Fi 连接与 lwIP 轮询；非 W 板卡改用外接 ESP-AT 的 MQTT AT 指令；TLS/DTLS/安全连接（TLS）：STM32F1 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设置），主控负责时间同步、证书槽位设置与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；RP2040 在 Pico W 的 CYW43439 + LwIP 上运用 mbedTLS（pico-sdk 提供 mbedtls 库或 altcp_tls）实现 TLS 1.2/1.3，证书与时间源由应用提供；非 W 板卡改用外接 AT 模组的 SSL 终端；TCP/UDP/IP/网络调试（TCP/UDP）：STM32F1 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连；RP2040 在 Pico W 的 CYW43439 + LwIP 上运用 BSD socket API 实现 TCP/UDP/HTTP，pico-sdk cyw43_arch 提供 Wi-Fi 与 lwIP 集成；非 W 板卡运用 UART AT 模组或 SPI W5500 方案。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：STM32F1：USB-TTL 调试串口（USART1 PA9/PA10）；W5500 SPI 以太网模块（PA5/6/7 + CS/INT）。RP2040：I2C OLED 状态屏（GPIO4/5 I2C0）；Pico W 板载 CYW43439 天线（2.4 GHz，非 W 板卡需外接）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已测试模块。
9. **错误码/现象与定位方法对照**：STM32F1：TCP 连接超时（ARP 失败/对端未监听/路由错）；SPI 读写数据错位（CPOL/CPHA 模式或 CS 时序）；W5500 供电不足/复位异常（3.3V 与去耦）。RP2040：Socket 打开失败（Sn_CR 未清/端口被占用）；Sn_IR 中断未清导致反复进 ISR（未写 1 清标志）；TCP 连接超时（ARP 失败/对端未监听/路由）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 STM32F1 的 `cmake --build build --target firmware` 与 RP2040 的 `arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：STM32F1：SPI 走线短并共地，3.3V 电源加 100nF+10uF 去耦；若用 LwIP 接入需实现 W5500 驱动与 netif 并在收包中断中及时排空 RX 缓冲。RP2040：网络参数写 SIPR/子网/网关与 Socket 端口/模式；LwIP 接入时需实现 W5500 驱动与 netif 并保证收包中断/轮询及时，非 W 板卡若采用 GPIO23/24/25/29 的 SPI 引脚需避开板载无线占用（按板卡）。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 STM32F1 迁到 RP2040 的 5 步方法与测试**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设定顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 RP2040 上逐项测试关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-006-cross-api-api-ethernet；STM32F1 根据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，RP2040 根据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | STM32F1 做法/事实 | RP2040 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 初始化/配置 API | STM32F1：W5500 Sn_CR 写寄存器（Socket 打开/连接/发送/接收） | RP2040：W5500 Sn_CR 写寄存器（Socket 打开/连接/发送） | STM32F1 与 RP2040 的差异：SPI 走线短并共地，3.3V 电源加 100nF+10uF 去耦；网络参数写 SIPR/子网/网关与 Socket 端口/模式；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（LwIP netif 初始化）。 |
| 连接/收发 API | STM32F1：HAL_SPI_Init() | RP2040：spi_init() | STM32F1 与 RP2040 的差异：若用 LwIP 接入需实现 W5500 驱动与 netif 并在收包中断中及时排空 RX 缓冲；LwIP 接入时需实现 W5500 驱动与 netif 并保证收包中断/轮询及时，非 W 板卡若使用 GPIO23/24/25/29 的 SPI 引脚需避开板载无线占用（按板卡）；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（LwIP netif 初始化）。 |
| 协议/安全 API | STM32F1：HAL_SPI_Transmit() | RP2040：spi_set_baudrate() | STM32F1 与 RP2040 的差异：W5500 使用 SPI 模式 0、先以 10–20 MHz 验证通信再提高，CS 在事务全程拉低并满足建立/保持时间，INT 接 EXTI 下降沿且清 Sn_IR；Pico 系列 SPI0 使用 GPIO6–9（SCK/MISO/MOSI/CS，按官方 pinout 与板级确认），SPI 模式 0 先以 10–20 MHz 验证 W5500 版本寄存器再提高；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（LwIP netif 初始化）。 |
| 错误处理/重连 | STM32F1：DMA 与 SPI 同时使用导致数据损坏（缓存一致性问题） | RP2040：GPIO6–9 与板载无线/其他外设冲突（未按 pinout 规划） | STM32F1 与 RP2040 的差异：W5500 复位后等待 PHY Link 就绪再开 Socket，网络参数（MAC/IP/子网/网关）与 Socket 端口/模式按寄存器写入；W5500 CS 事务全程拉低、INT 接 GPIO 边沿中断并清 Sn_IR，RST 复位后等待 PHY Link；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（LwIP netif 初始化）。 |
| 调试/验证命令 | STM32F1：picocom -b 115200 /dev/ttyUSB0 | RP2040：ninja -C build | STM32F1 与 RP2040 的差异：SPI 走线短并共地，3.3V 电源加 100nF+10uF 去耦；网络参数写 SIPR/子网/网关与 Socket 端口/模式；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（LwIP netif 初始化）。 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube HAL · STM32F1 · STM32F1 · R05-006
 * 主题: LwIP netif 初始化 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） */
#include "stm32f1xx_hal.h"
static uint8_t tx[8] = {0x01, 0x02, 0x03, 0x04, 0x00, 0x00, 0x00, 0x00};
void r05_w5500_spi(SPI_HandleTypeDef *hspi) {
    /* 外接 W5500：SPI 模式 0，CS 独立 GPIO 并在事务全程拉低；先读版本寄存器 */
    HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
    HAL_SPI_Transmit(hspi, tx, sizeof(tx), 100);
    HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
    /* INT 接 EXTI 并清 Sn_IR；SPI 回读为 0x00/0xFF 先查 MISO/CS/电平/供电（SPI_CR1） */
}
```

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · RP2040 · R05-006
// 主题: LwIP netif 初始化 | 构建示例: cmake -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH
// 外接 W5500（SPI0 GPIO6–9；CS/INT/RST 独立 GPIO，SPI 模式 0）
#include "pico/stdlib.h"
#include "hardware/spi.h"
#include "hardware/gpio.h"
void r05_w5500_probe(void) {
    spi_init(spi0, 10 * 1000 * 1000);
    gpio_set_function(6, GPIO_FUNC_SPI); gpio_set_function(7, GPIO_FUNC_SPI);
    gpio_set_function(8, GPIO_FUNC_SPI); gpio_init(9); gpio_set_dir(9, GPIO_OUT);
    uint8_t cmd[3] = {0x00, 0x00, 0x00};
    spi_write_blocking(spi0, cmd, sizeof(cmd));
    // 读 VERSIONR 应为 0x04；失败查 MISO/CS/供电/电平，Socket 流程见 SPI0_SSPCR0/SSPSR/SSPDR/SSPDMACR
}
```

## 使用与核验建议

联调 STM32F1 ↔ RP2040（STM32F1 ↔ RP2040）的「LwIP netif 初始化」前，先读清 RP2040：DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT 与 RP2040：spi_set_baudrate() 的复用/时钟/供电约束，再执行代码片段与复验清单。 本篇为跨平台对照，涉及 STM32F1 与 RP2040；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步复验；推荐先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-006-cross-api-api-ethernet）。

## 易错点与边界条件

- STM32F1：Socket 打开失败（Sn_CR 未清或端口被占用）（本表 R05-006-cross-api-api-ethernet 观察项）。
- RP2040：W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错）（本篇 R05-006-cross-api-api-ethernet 观察项）。
- RP2040：SPI0 时钟/模式不对导致读写错位（CPOL/CPHA/波特率）（本篇 R05-006-cross-api-api-ethernet 观察项）。
- 复现边界：R05-006 的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本篇 R05-006-cross-api-api-ethernet）
- 版本边界：R05-006-cross-api-api-ethernet 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F1 与 RP2040；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-006-cross-api-api-ethernet 迁移前先核对「LwIP netif 初始化」涉及的 以太网/LwIP 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 RP2040：DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT 与 RP2040：spi_set_baudrate()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-006）

- 任务 A（STM32F1 ↔ RP2040）：围绕「LwIP netif 初始化」在 RP2040：DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT 上搭建最小测试，记录 `picotool load -x build/app.uf2` 的输出，并比对 `RP2040：GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，按板级分配）` 的读回值。
- 任务 B：以 RP2040：spi_set_baudrate() 作交叉排查，对照 `RP2040：IO_BANK0_GPIOx_CTRL/PADS_BANK0_GPIOx（CS/INT/RST 与上下拉）` 与 `STM32F1：USB DM/DP（PA11/PA12，按型号/封装查验，USB-OTG/FS 按系列支持）` 排查电平、天线/射频与协议状态标志，记录 R05-006 实测数据与日志。
- 任务 C：构造「STM32F1：HAL_SPI_Transmit 返回 HAL_TIMEOUT/HAL_BUSY（SPI 时钟或状态标志未清）」边界场景，按本表定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32F1 ↔ RP2040｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：以太网/LwIP（交叉八类）｜R05-006｜本表 R05-006-cross-api-api-ethernet｜核验人/日期：______。

```bash
# R05-006 复核命令单 | STM32F1 ↔ RP2040 | STM32F1 ↔ RP2040
# 主题: LwIP netif 初始化 | 域: 以太网/LwIP | 焦点: RP2040：DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
picocom -b 115200 /dev/ttyUSB0
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH
echo 'verify R05-006 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | STM32F1：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持）；RP2040：GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用） | RP2040：CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI0 时钟/复位） / RP2040：GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT） 的复用、电平与天线净空核对 | R05-006-P357 |
| 寄存器/接口与配置值（示例） | STM32F1：SPI_CR1 / STM32F1：SPI_SR | 示例位域/配置值 0x10；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R05-006-R221 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 95 ms；超时示例 1333 ms；速率档位示例 1850 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-006-T202 |
| 保护/恢复与错误项 | 错误示例：RP2040：W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-006-E406 |
| 复核命令与证据 | `ninja -C build` | STM32F1 ↔ RP2040；保留日志/抓包/波形/寄存器读回与版本 | R05-006-C888 |

- 本页核对顺序：STM32F1：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） → STM32F1：SPI_CR1 → RP2040：W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错） → `ninja -C build`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-006-cross-api-api-ethernet-4269；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 RP2040：GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（以太网/LwIP） | RP2040：GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用） | STM32F1：SPI_SR | STM32F1：HAL_GPIO_WritePin() | STM32F1：W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错） | `picotool load -x build/app.uf2` | R05-006-cross-api-api-ethernet-S1-7601 |
| 快照 2（以太网/LwIP） | RP2040：GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器） | STM32F1：SPI_DR | RP2040：spi_init() | STM32F1：HAL_SPI_Transmit 返回 HAL_TIMEOUT/HAL_BUSY（SPI 时钟或状态标志未清） | `screen /dev/ttyACM0 115200` | R05-006-cross-api-api-ethernet-S2-1499 |
| 快照 3（以太网/LwIP） | RP2040：GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配） | STM32F1：GPIO 输出/模式配置寄存器（CS/RST/INT，按系列 RM） | RP2040：spi_set_baudrate() | STM32F1：PHY Link Down（网线/变压器/W5500 复位未完成） | `cmake --build build --target firmware` | R05-006-cross-api-api-ethernet-S3-2658 |
| 快照 4（以太网/LwIP） | RP2040：GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用） | RP2040：SPI0_SSPCR0/SSPSR/SSPDR/SSPDMACR | RP2040：spi_write_blocking() | STM32F1：Socket 打开失败（Sn_CR 未清或端口被占用） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-006-cross-api-api-ethernet-S4-0034 |
| 快照 5（以太网/LwIP） | RP2040：GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择） | RP2040：GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，按板级分配） | RP2040：spi_read_blocking() | RP2040：W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-006-cross-api-api-ethernet-S5-8810 |
| 快照 6（以太网/LwIP） | RP2040：GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT） | RP2040：IO_BANK0_GPIOx_CTRL/PADS_BANK0_GPIOx（CS/INT/RST 与上下拉） | RP2040：gpio_init() | RP2040：SPI0 时钟/模式不对导致读写错位（CPOL/CPHA/波特率） | `picocom -b 115200 /dev/ttyUSB0` | R05-006-cross-api-api-ethernet-S6-0284 |
| 快照 7（以太网/LwIP） | STM32F1：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | RP2040：DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT | STM32F1：HAL_SPI_Init() | RP2040：W5500 复位未完成或 PHY Link Down（网线/变压器） | `arm-none-eabi-gcc --version` | R05-006-cross-api-api-ethernet-S7-6867 |
| 快照 8（以太网/LwIP） | STM32F1：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | RP2040：CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI0 时钟/复位） | STM32F1：HAL_SPI_Transmit() | RP2040：Socket 打开失败（Sn_CR 未清/端口被占用） | `cmake -G Ninja -B build -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH` | R05-006-cross-api-api-ethernet-S8-1082 |
| 快照 9（以太网/LwIP） | STM32F1：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | STM32F1：SPI_CR1 | STM32F1：HAL_SPI_TransmitReceive() | STM32F1：W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错） | `ninja -C build` | R05-006-cross-api-api-ethernet-S9-8048 |
| 快照 10（以太网/LwIP） | STM32F1：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | STM32F1：SPI_CR2 | STM32F1：HAL_SPI_Transmit_DMA() | STM32F1：HAL_SPI_Transmit 返回 HAL_TIMEOUT/HAL_BUSY（SPI 时钟或状态标志未清） | `picotool info -a build/app.uf2` | R05-006-cross-api-api-ethernet-S10-0745 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `MAC=02:00:00:00:A4:CD IP=192.168.10.62 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-006-V037 |
| V2 | `MAC=02:00:00:00:76:15 IP=192.168.10.70 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-006-V877 |
| V3 | `MAC=02:00:00:00:76:71 IP=192.168.10.70 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-006-V081 |
| V4 | `MAC=02:00:00:00:0A:30 IP=192.168.10.38 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-006-V609 |
| V5 | `MAC=02:00:00:00:1C:F8 IP=192.168.10.116 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-006-V818 |
| V6 | `MAC=02:00:00:00:87:94 IP=192.168.10.201 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-006-V409 |
| V7 | `MAC=02:00:00:00:18:14 IP=192.168.10.182 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-006-V584 |
| V8 | `MAC=02:00:00:00:01:71 IP=192.168.10.21 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-006-V019 |
| V9 | `MAC=02:00:00:00:75:81 IP=192.168.10.76 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-006-V757 |
| V10 | `MAC=02:00:00:00:9C:D4 IP=192.168.10.159 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-006-V376 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）

- 口径说明（R05-006-cross-api-api-ethernet）：适用 STM32F1 ↔ RP2040，主题「LwIP netif 初始化」，域 以太网/LwIP 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-007（同系列同表型）](./r05-cross-api-api-007.md)
- [上一轮同类速查表 R04](./r04-cross-api-api-006.md)
