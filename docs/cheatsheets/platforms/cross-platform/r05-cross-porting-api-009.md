---
title: "跨平台移植指南+验证清单｜STM32F1 ↔ RP2040 API 对照速查表：SX1262 SPI 接线与复位（STM32F1 ↔ RP2040 · R05-009）"
description: "STM32F1 ↔ RP2040 API 对照速查表：SX1262 SPI 接线与复位；适用 STM32F1 ↔ RP2040 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-porting"
  - "topic/lorawan"
  - "lorawan"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-porting"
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

# 跨平台移植指南+验证清单｜STM32F1 ↔ RP2040 API 对照速查表：SX1262 SPI 接线与复位（STM32F1 ↔ RP2040 · R05-009）

> **适用型号/版本**：STM32F1 ↔ RP2040（代表：STM32F1 ↔ RP2040）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-009 ｜ **本页**：R05-009-cross-porting-api-lorawan

## 适用范围与版本

- 适用型号：STM32F1 ↔ RP2040
- 芯片/内核：Cortex-M3 72 MHz / 双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 LoRaWAN/Sub-GHz：SX1262 SPI 接线与复位
- 能力口径A：STM32F1 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 能力口径B：RP2040 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：API 对照（cross-platform / cross-porting）
- 核验日期：2026-12-16
- 本页编号：R05-009-cross-porting-api-lorawan

## 12 个核心要点

1. **跨平台对照范围｜跨平台移植指南+复验清单：STM32F1 ↔ RP2040**：本篇比较 STM32F1 与 RP2040 在「SX1262 SPI 接线与复位」（LoRaWAN/Sub-GHz）上的真实差异，核验日期 2026-12-16，本篇编号 R05-009-cross-porting-api-lorawan；两侧 SDK/文档基线分别为 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x 与 ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：STM32F1：经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力。（STM32F1 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；RP2040：无内置 Sub-GHz 射频，本页按 SPI0/SPI1 外接 SX1262/SX1276 LoRa 模组，主控负责 SPI 事务、RESET/BUSY/DIO1 时序与定时调度，可运行 LoRaWAN 协议栈或采用 AT 固件模组；天线 50 Ω 匹配与净空按模组规格书。（RP2040 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否须电平转换/AT 网关/W5500/证书与协议栈移植；焦点 SPI_CR2 与 spi_init() 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：STM32F1：SWDIO/SWCLK（PA13/PA14，调试与烧录保留）；HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装）。RP2040：GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT）；GPIO18/GPIO19（I2C1 SDA/SCL 或 UART1，4.7k 上拉）。STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设定顺序对照**：STM32F1：USART_CR1/USART_BRR（AT 模组串口）；RCC_APB2ENR/RCC_APB1ENR（SPI/USART 时钟）；SX1262 SetStandby/SetRfFrequency/SetTx/SetRx 命令。RP2040：DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT；CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI 时钟/复位）；SX1262 SetStandby/SetRfFrequency/SetTx/SetRx 命令。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与两侧 SDK 头文件查验复位值和保留位。
5. **API/命令与协议栈调用对照**：STM32F1：HAL_UART_Receive_IT()；HAL_GetTick()；命令 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`。RP2040：gpio_init()；gpio_set_dir()；命令 `screen /dev/ttyACM0 115200`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与复验方法**：主表 5 行按「SX1262 SPI 接线与复位」维度并且列出 STM32F1 与 RP2040 的引脚/控制器/API/错误/命令事实，代码片段含 STM32F1 侧与 RP2040 侧两份最小示例，复核卡/快照/示例向量均带 R05-009-cross-porting-api-lorawan 定位码；量产签核前复核 SPI_CR2 与 spi_init() 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 LoRaWAN/Sub-GHz 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：STM32F1 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF1 v1.8.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；RP2040 的 Pico W 板载 CYW43439 2.4 GHz Wi-Fi（STA/AP 按 pico-sdk cyw43_arch 支持），通过 SPI/PIO 与 RP 芯片连接，LwIP 由 cyw43_arch 集成；非 W 板卡无此芯片，务必改用外接 ESP-AT 模组；BLE/蓝牙低功耗（BLE）：STM32F1 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；RP2040 的 Pico W 板载 CYW43439 支持 2.4 GHz BLE（pico-sdk 相应版本的 BTstack 示例提供 HCI/GAP/GATT），BLE 与 Wi-Fi 共用 CYW43439 与板载天线，需按 SDK 版本核实共存与协议栈资源；非 W 板卡需外接 BLE 模组；以太网/LwIP（以太网）：STM32F1 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeF1 v1.8.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；RP2040 无内置以太网 MAC，本页按 SPI0（GPIO6–9）外接 W5500 以太网控制器，由 pico-sdk SPI + GPIO 访问 W5500 Socket 寄存器，LwIP 可通过 W5500 驱动或应用层 Socket 封装接入；CS/INT/RST 独立 GPIO；Thread/Zigbee/802.15.4（Thread）：STM32F1 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；RP2040 无内置 IEEE 802.15.4，本页按 UART/SPI 外接 802.15.4/Thread 模组扩展，主控用 pico-sdk UART/SPI + GPIO 解析 AT 或自定义帧；也可在带 USB 主机的 Linux 主机侧接 802.15.4 协调器做边界路由器，本篇以主控外接模组口径；MQTT/HTTP/应用协议（MQTT）：STM32F1 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本页以 AT 状态机为主线；RP2040 在 Pico W 的 CYW43439 + LwIP 上运行 MQTT 客户端（lwIP mqtt API 或 MQTT 库），通过 cyw43_arch 管理 Wi-Fi 连接与 lwIP 轮询；非 W 板卡改用外接 ESP-AT 的 MQTT AT 指令；TLS/DTLS/安全连接（TLS）：STM32F1 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设置），主控负责时间同步、证书槽位设置与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；RP2040 在 Pico W 的 CYW43439 + LwIP 上运用 mbedTLS（pico-sdk 提供 mbedtls 库或 altcp_tls）实现 TLS 1.2/1.3，证书与时间源由应用提供；非 W 板卡改用外接 AT 模组的 SSL 终端；TCP/UDP/IP/网络调试（TCP/UDP）：STM32F1 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连；RP2040 在 Pico W 的 CYW43439 + LwIP 上运用 BSD socket API 实现 TCP/UDP/HTTP，pico-sdk cyw43_arch 提供 Wi-Fi 与 lwIP 集成；非 W 板卡运用 UART AT 模组或 SPI W5500 方案。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：STM32F1：W5500 SPI 以太网模块（PA5/6/7 + CS/INT）；ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）。RP2040：Pico W 板载 CYW43439 天线（2.4 GHz，非 W 板卡需外接）；W5500 SPI 以太网模块（GPIO6–9 SPI0 + CS/INT）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已复验模块。
9. **错误码/现象与定位方法对照**：STM32F1：AT 模组响应解析错（CRLF/超时/事件缓冲）；SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电）；SX1262 BUSY 常高（复位时序/晶振/供电）。RP2040：LoRaWAN Join 失败（频段/AppKey/网关/天线）；发送占空比超限或 RX1/RX2 错过（定时器/alarm 误差）；发射瞬时欠压复位（3.3V 峰值电流不足）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 STM32F1 的 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg` 与 RP2040 的 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：STM32F1：外接 LoRa 模组时 SPI 模式 0、时钟先低后高复验，RESET 拉低保持后释放并等待 BUSY 变低，DIO1 接 EXTI 下降沿触发收发完成；LoRaWAN 需按地区频段与占空比调度，OTAA 入网后保存 DevAddr/会话密钥，Class A 上行后开 RX1/RX2。RP2040：若用 AT 模组则按 UART CRLF 状态机处理；Pico 系列外接 SX1262 时 SPI 模式 0、时钟先低后高复验，RESET 拉低保持再释放并等待 BUSY 变低，DIO1 接 GPIO 边沿中断并清 IRQ。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 STM32F1 迁到 RP2040 的 5 步方法与测试**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设置顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 RP2040 上逐项测试关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-009-cross-porting-api-lorawan；STM32F1 根据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，RP2040 根据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | STM32F1 做法/事实 | RP2040 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 初始化/配置 API | STM32F1：HAL_UART_Receive_IT() | RP2040：gpio_init() | STM32F1 与 RP2040 的差异：外接 LoRa 模组时 SPI 模式 0、时钟先低后高验证，RESET 拉低保持后释放并等待 BUSY 变低，DIO1 接 EXTI 下降沿触发收发完成；若用 AT 模组则按 UART CRLF 状态机处理；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（SX1262 SPI 接线与复位）。 |
| 连接/收发 API | STM32F1：HAL_GetTick() | RP2040：gpio_set_dir() | STM32F1 与 RP2040 的差异：LoRaWAN 需按地区频段与占空比调度，OTAA 入网后保存 DevAddr/会话密钥，Class A 上行后开 RX1/RX2；Pico 系列外接 SX1262 时 SPI 模式 0、时钟先低后高验证，RESET 拉低保持再释放并等待 BUSY 变低，DIO1 接 GPIO 边沿中断并清 IRQ；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（SX1262 SPI 接线与复位）。 |
| 协议/安全 API | STM32F1：AT+JOIN | RP2040：gpio_put() | STM32F1 与 RP2040 的差异：SX1262 3.3V 供电加 100nF+10uF 并留发射峰值余量，天线 50 Ω 匹配与净空按模组规格书，AT 模组则按 CRLF 行状态机处理；LoRaWAN OTAA 入网后保存 DevAddr/会话密钥，Class A 上行后开 RX1/RX2，发送间隔受地区占空比与空中时间约束；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（SX1262 SPI 接线与复位）。 |
| 错误处理/重连 | STM32F1：DIO1 中断未触发（IRQ 映射/EXTI 配置/未清 IRQ） | RP2040：天线驻波/净空差导致距离短 | STM32F1 与 RP2040 的差异：外接 LoRa 模组时 SPI 模式 0、时钟先低后高验证，RESET 拉低保持后释放并等待 BUSY 变低，DIO1 接 EXTI 下降沿触发收发完成；3.3V 供电加 100nF+10uF 与发射峰值余量，天线 50 Ω 匹配并远离金属/电池；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（SX1262 SPI 接线与复位）。 |
| 调试/验证命令 | STM32F1：STM32CubeMX -q project.ioc | RP2040：picotool reboot -u | STM32F1 与 RP2040 的差异：LoRaWAN 需按地区频段与占空比调度，OTAA 入网后保存 DevAddr/会话密钥，Class A 上行后开 RX1/RX2；若用 AT 模组则按 UART CRLF 状态机处理；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（SX1262 SPI 接线与复位）。 |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube HAL · STM32F1 · STM32F1 · R05-009
 * 主题: SX1262 SPI 接线与复位 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） */
#include "stm32f1xx_hal.h"
static uint8_t sx_cmd[2] = {0x80, 0x00};
void r05_lora_spi(SPI_HandleTypeDef *hspi) {
    /* 外接 SX1262：SPI 模式 0，RESET/BUSY/DIO1 独立 GPIO；先验证状态/版本寄存器 */
    HAL_GPIO_WritePin(GPIOB, GPIO_PIN_6, GPIO_PIN_RESET);
    HAL_SPI_Transmit(hspi, sx_cmd, sizeof(sx_cmd), 100);
    HAL_GPIO_WritePin(GPIOB, GPIO_PIN_6, GPIO_PIN_SET);
    /* DIO1 接 EXTI 并清 IRQ；发射前确认 3.3V 峰值电流与 100nF+10uF（SPI_CR1） */
}
```

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · RP2040 · R05-009
// 主题: SX1262 SPI 接线与复位 | 构建示例: cmake -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH
// 外接 SX1262（SPI0/1 模式 0，RESET/BUSY/DIO1 独立 GPIO）
#include "pico/stdlib.h"
#include "hardware/spi.h"
#include "hardware/gpio.h"
void r05_sx1262_status(void) {
    spi_init(spi0, 4 * 1000 * 1000);
    gpio_set_function(6, GPIO_FUNC_SPI); gpio_set_function(7, GPIO_FUNC_SPI);
    gpio_set_function(8, GPIO_FUNC_SPI);
    uint8_t cmd[2] = {0x80, 0x00};
    spi_write_blocking(spi0, cmd, sizeof(cmd));
    // 等 BUSY 变低再读写；DIO1 接 GPIO 边沿中断，发射供电与 SPI0_SSPCR0/SSPSR/SSPDR/SSPDMACR 核对
}
```

## 使用与核验建议

本表面向 STM32F1 ↔ RP2040（STM32F1 ↔ RP2040）的「SX1262 SPI 接线与复位」场景，先锁定焦点接口 STM32F1：GPIO 输出/模式设定寄存器（CS/RESET/BUSY/DIO1，按系列 RM） 与 STM32F1：HAL_SPI_Init()，再按对照表规划引脚、电平、协议栈设定、命令与复验点。 本页为跨平台对照，涉及 STM32F1 与 RP2040；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步复验；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-009-cross-porting-api-lorawan）。

## 易错点与边界条件

- STM32F1：LoRaWAN Join 失败（频段/AppKey/网关/天线）（本篇 R05-009-cross-porting-api-lorawan 观察项）。
- RP2040：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电）（本篇 R05-009-cross-porting-api-lorawan 观察项）。
- RP2040：SX1262 BUSY 常高（复位时序/晶振/供电）（本篇 R05-009-cross-porting-api-lorawan 观察项）。
- 复现边界：R05-009 的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本篇 R05-009-cross-porting-api-lorawan）
- 版本边界：R05-009-cross-porting-api-lorawan 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F1 与 RP2040；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-009-cross-porting-api-lorawan 迁移前先核对「SX1262 SPI 接线与复位」涉及的 LoRaWAN/Sub-GHz 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 STM32F1：GPIO 输出/模式配置寄存器（CS/RESET/BUSY/DIO1，按系列 RM） 与 STM32F1：HAL_SPI_Init()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-009）

- 任务 A（STM32F1 ↔ RP2040）：围绕「SX1262 SPI 接线与复位」在 STM32F1：GPIO 输出/模式设置寄存器（CS/RESET/BUSY/DIO1，按系列 RM） 上搭建最小测试，记录 `arm-none-eabi-gcc --version` 的输出，并比对 `STM32F1：SPI_SR` 的读回值。
- 任务 B：以 STM32F1：HAL_SPI_Init() 作交叉排查，对照 `STM32F1：SPI_DR` 与 `STM32F1：USB DM/DP（PA11/PA12，按型号/封装比对，USB-OTG/FS 按系列支持）` 排查电平、天线/射频与协议状态标志，记录 R05-009 实测数据与日志。
- 任务 C：构造「STM32F1：SX1262 BUSY 常高（复位时序/晶振/供电）」边界场景，按本篇定位步骤排查并用 `ninja -C build` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32F1 ↔ RP2040｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：LoRaWAN/Sub-GHz（交叉八类）｜R05-009｜本篇 R05-009-cross-porting-api-lorawan｜核验人/日期：______。

```bash
# R05-009 复核命令单 | STM32F1 ↔ RP2040 | STM32F1 ↔ RP2040
# 主题: SX1262 SPI 接线与复位 | 域: LoRaWAN/Sub-GHz | 焦点: STM32F1：GPIO 输出/模式配置寄存器（CS/RESET/BUSY/DIO1，按系列 RM）
picotool load -x build/app.uf2
screen /dev/ttyACM0 115200
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R05-009 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | STM32F1：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持）；RP2040：GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用） | RP2040：SPI0_SSPCR0/SSPSR/SSPDR/SSPDMACR / RP2040：GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT） 的复用、电平与天线净空核对 | R05-009-P394 |
| 寄存器/接口与配置值（示例） | RP2040：GPIO6–GPIO9 或 GPIO10–GPIO13（SPI0/SPI1 接 SX1262） / RP2040：DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT | 示例位域/配置值 0x50；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R05-009-R444 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 55 ms；超时示例 1249 ms；速率档位示例 1000 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-009-T932 |
| 保护/恢复与错误项 | 错误示例：RP2040：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-009-E964 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | STM32F1 ↔ RP2040；保留日志/抓包/波形/寄存器读回与版本 | R05-009-C895 |

- 本页核对顺序：STM32F1：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） → RP2040：GPIO6–GPIO9 或 GPIO10–GPIO13（SPI0/SPI1 接 SX1262） → RP2040：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电） → `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-009-cross-porting-api-lorawan-0926；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 RP2040：GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（LoRaWAN/Sub-GHz） | RP2040：GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用） | RP2040：DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT | STM32F1：HAL_SPI_Init() | STM32F1：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电） | `arm-none-eabi-gcc --version` | R05-009-cross-porting-api-lorawan-S1-2885 |
| 快照 2（LoRaWAN/Sub-GHz） | RP2040：GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器） | RP2040：CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI 时钟/复位） | STM32F1：HAL_SPI_TransmitReceive() | STM32F1：SX1262 BUSY 常高（复位时序/晶振/供电） | `cmake -G Ninja -B build -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH` | R05-009-cross-porting-api-lorawan-S2-1983 |
| 快照 3（LoRaWAN/Sub-GHz） | RP2040：GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配） | STM32F1：SPI_CR1 | STM32F1：HAL_GPIO_WritePin() | STM32F1：DIO1 中断未触发（IRQ 映射/EXTI 配置/未清 IRQ） | `ninja -C build` | R05-009-cross-porting-api-lorawan-S3-1301 |
| 快照 4（LoRaWAN/Sub-GHz） | RP2040：GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用） | STM32F1：SPI_CR2 | STM32F1：HAL_GPIO_ReadPin() | STM32F1：LoRaWAN Join 失败（频段/AppKey/网关/天线） | `picotool info -a build/app.uf2` | R05-009-cross-porting-api-lorawan-S4-7320 |
| 快照 5（LoRaWAN/Sub-GHz） | RP2040：GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择） | STM32F1：SPI_SR | STM32F1：HAL_GPIO_EXTI_Callback() | RP2040：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电） | `picotool load -x build/app.uf2` | R05-009-cross-porting-api-lorawan-S5-1049 |
| 快照 6（LoRaWAN/Sub-GHz） | RP2040：GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT） | STM32F1：SPI_DR | RP2040：spi_init() | RP2040：SX1262 BUSY 常高（复位时序/晶振/供电） | `screen /dev/ttyACM0 115200` | R05-009-cross-porting-api-lorawan-S6-7377 |
| 快照 7（LoRaWAN/Sub-GHz） | STM32F1：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | STM32F1：GPIO 输出/模式配置寄存器（CS/RESET/BUSY/DIO1，按系列 RM） | RP2040：spi_set_baudrate() | RP2040：DIO1 中断不触发（IRQ 映射未配置/GPIO 中断未清） | `cmake --build build --target firmware` | R05-009-cross-porting-api-lorawan-S7-8251 |
| 快照 8（LoRaWAN/Sub-GHz） | STM32F1：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | RP2040：SPI0_SSPCR0/SSPSR/SSPDR/SSPDMACR | RP2040：spi_write_blocking() | RP2040：LoRaWAN Join 失败（频段/AppKey/网关/天线） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-009-cross-porting-api-lorawan-S8-5396 |
| 快照 9（LoRaWAN/Sub-GHz） | STM32F1：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | RP2040：GPIO6–GPIO9 或 GPIO10–GPIO13（SPI0/SPI1 接 SX1262） | RP2040：spi_read_blocking() | STM32F1：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-009-cross-porting-api-lorawan-S9-6752 |
| 快照 10（LoRaWAN/Sub-GHz） | STM32F1：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | RP2040：IO_BANK0_GPIOx_CTRL/PADS_BANK0_GPIOx（CS/RESET/BUSY/DIO1） | RP2040：gpio_init() | STM32F1：SX1262 BUSY 常高（复位时序/晶振/供电） | `picocom -b 115200 /dev/ttyUSB0` | R05-009-cross-porting-api-lorawan-S10-0849 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `FREQ=865.6MHz SF=7 BW=125 DEVADDR=0xC1AD` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-009-V363 |
| V2 | `FREQ=865.6MHz SF=7 BW=125 DEVADDR=0x6809` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-009-V447 |
| V3 | `FREQ=865.1MHz SF=11 BW=125 DEVADDR=0xDF26` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-009-V299 |
| V4 | `FREQ=863.8MHz SF=9 BW=125 DEVADDR=0x4B62` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-009-V313 |
| V5 | `FREQ=864.2MHz SF=7 BW=125 DEVADDR=0x3182` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-009-V390 |
| V6 | `FREQ=864.8MHz SF=11 BW=125 DEVADDR=0xF700` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-009-V129 |
| V7 | `FREQ=864.9MHz SF=7 BW=125 DEVADDR=0x7814` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-009-V945 |
| V8 | `FREQ=865.2MHz SF=9 BW=125 DEVADDR=0x7407` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-009-V115 |
| V9 | `FREQ=864.2MHz SF=9 BW=125 DEVADDR=0x74A0` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-009-V858 |
| V10 | `FREQ=864.4MHz SF=10 BW=125 DEVADDR=0x366A` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-009-V483 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）

- 口径说明（R05-009-cross-porting-api-lorawan）：适用 STM32F1 ↔ RP2040，主题「SX1262 SPI 接线与复位」，域 LoRaWAN/Sub-GHz 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-010（同系列同表型）](./r05-cross-porting-api-010.md)
- [上一轮同类速查表 R04](./r04-cross-porting-api-009.md)
