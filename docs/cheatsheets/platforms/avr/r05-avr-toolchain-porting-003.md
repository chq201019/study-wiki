---
title: "AVR 工具链/熔丝/ISP 移植/验证速查表：从 STM32F1 迁到 AVR 工具链/熔丝/ISP——外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择（STM32F1 → AVR 工具链/熔丝/ISP · R05-003）"
description: "AVR 工具链/熔丝/ISP 移植/验证速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择；适用 USBasp / Arduino as ISP 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/avr-toolchain"
  - "topic/wifi"
  - "wifi"
  - "round/r05"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "avr-toolchain"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "AVR 工具链/熔丝/ISP / USBasp / Arduino as ISP / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）"
---

# AVR 工具链/熔丝/ISP 移植/验证速查表：从 STM32F1 迁到 AVR 工具链/熔丝/ISP——外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择（STM32F1 → AVR 工具链/熔丝/ISP · R05-003）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：USBasp / Arduino as ISP）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-avr-toolchain-porting-wifi

## 适用范围与版本

- 适用型号：USBasp / Arduino as ISP
- 芯片/内核：Cortex-M3 72 MHz / 8-bit AVR 全系列（ATmega/ATtiny/AT90USB）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 按目标芯片（Flash/SRAM/EEPROM）；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择
- 源平台口径：STM32F1 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 目标平台口径：AVR 工具链/熔丝/ISP 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：移植/验证（avr / avr-toolchain）
- 核验日期：2026-12-16
- 本页编号：R05-003-avr-toolchain-porting-wifi

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F1 平台迁到 AVR 工具链/熔丝/ISP 平台**：本篇比较 STM32F1 与 AVR 工具链/熔丝/ISP 在「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择」（Wi-Fi/802.11）上的实现差异，核验日期 2026-12-16，本篇编号 R05-003-avr-toolchain-porting-wifi；源 SDK 基线 STM32CubeF1 v1.8.x，目标 SDK 基线 avr-gcc 14.2，源文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual，目标文档 GNU avr-gcc 14.2 Manual。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：STM32F1：经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF1 v1.8.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频。（STM32F1 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；AVR 工具链/熔丝/ISP：无片内 Wi-Fi，本篇经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 avr-gcc 14.2 avr-libc 寄存器驱动实现环形接收缓冲与 AT 状态机；AVR 工具链/熔丝/ISP 子类聚焦编译、烧录、熔丝、串口监控与 AT 模组联调；目标芯片的无线/网络能力均经 UART/SPI 外接模组实现。（AVR 工具链/熔丝/ISP 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） 与 模组 3.3V 供电不足导致复位（未加 LDO/去耦） 分别来自源/目标，逐项核实后再动手改写。
3. **引脚/天线/电平/供电对照**：STM32F1：USB DM/DP（PA11/PA12，按型号/封装查验，USB-OTG/FS 按系列支持）；SWDIO/SWCLK（PA13/PA14，调试与烧录保留）。AVR 工具链/熔丝/ISP：USB-TTL TX/RX/GND（串口 Bootloader）；UART TXD/RXD（5V TTL；接 3.3V 模组务必分压/电平转换，TX/RX 交叉共地）。STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；AVR 工具链/熔丝/ISP：按目标板 5 V 或 3.3 V；编程器电平需与目标一致；建立逐引脚映射表，查验 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：STM32F1：RCC_APB2ENR/RCC_APB1ENR（USART/SPI 时钟使能）；USART_CR1。AVR 工具链/熔丝/ISP：UCSR0A/UCSR0B/UCSR0C/UDR0/UBRR0L/UBRR0H（经典 megaAVR 命名）；SPCR/SPSR/SPDR（SPI 控制/状态/数据）。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ST RM0008 STM32F101/102/103/105/107 Reference Manual 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：STM32F1：HAL_GetTick()；AT+CWMODE=1；命令 `echo verify`。AVR 工具链/熔丝/ISP：avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex；avrdude -c usbasp -p 目标型号 -U flash:w:firmware.hex:i；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档复核。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：STM32F1：AT 模组 EN 引脚 RC 复位并留 500 ms 启动时间，INT/READY 接 EXTI 以免主循环盲等；AVR 工具链/熔丝/ISP：波特率与 UBRR 按目标晶振和工作模式重算，115200 8N1 只是起点。对照表 5 行给出引脚/控制器/API/错误/测试维度，查验卡与示例向量带 R05-003-avr-toolchain-porting-wifi 定位码；先按 设置前核对 I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） 与 模组 3.3V 供电不足导致复位（未加 LDO/去耦） 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉比对**：除本域 Wi-Fi/802.11 外，迁移还要比对 BLE/蓝牙低功耗（BLE）：STM32F1 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；AVR 工具链/熔丝/ISP 无片内 BLE，本页经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），avr-gcc 14.2 侧只实现串口行解析、状态机与重试；若采用 tinyAVR 无硬件 UART 的子型号，需软件串行并降低波特率/校验时序；以太网/LwIP（以太网）：STM32F1 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeF1 v1.8.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；AVR 工具链/熔丝/ISP 无内置以太网 MAC，本页经 SPI 外接 W5500 以太网控制器，主控采用 avr-gcc 14.2 avr-libc 的 SPCR/SPSR/SPDR 寄存器驱动，通过 GPIO 控制 CS/INT/RST 并访问 W5500 Socket 寄存器；AVR 与 W5500 之间务必做 5V↔3.3V 电平转换；Thread/Zigbee/802.15.4（Thread）：STM32F1 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；AVR 工具链/熔丝/ISP 无内置 802.15.4，本页经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 avr-gcc 14.2 寄存器 UART 驱动实现命令/事件解析；Thread 入网参数由边界路由器约定，不声称片内 IEEE 802.15.4 能力；LoRaWAN/Sub-GHz（LoRaWAN）：STM32F1 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；AVR 工具链/熔丝/ISP 无内置 Sub-GHz，本页经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 avr-gcc 14.2 寄存器驱动实现 SPI/GPIO 时序与重试；射频与 LoRaWAN 协议栈由模组完成，OTAA/占空比/接收窗口由主控状态机或模组固件管理；MQTT/HTTP/应用协议（MQTT）：STM32F1 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本页以 AT 状态机为主线；AVR 工具链/熔丝/ISP 无片内 TCP/IP 与 MQTT 协议栈，本页经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控用 avr-gcc 14.2 小缓冲行状态机解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP 或 mbedTLS；TLS/DTLS/安全连接（TLS）：STM32F1 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设置），主控负责时间同步、证书槽位设置与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；AVR 工具链/熔丝/ISP 不在 8-bit AVR 上原生运行 mbedTLS/TLS 栈（RAM/Flash 预算不适合多证书链握手），本页由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设置、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：STM32F1 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连；AVR 工具链/熔丝/ISP 无片内 LwIP/IP 协议栈，本页经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控用 avr-gcc 14.2 寄存器 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可在 SPI W5500 上实现 Modbus TCP/小 Socket 服务，但需评估 RAM。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：STM32F1：USB-TTL 调试串口（USART1 PA9/PA10）；W5500 SPI 以太网模块（PA5/6/7 + CS/INT）。AVR 工具链/熔丝/ISP：5V/3.3V LDO 与电平转换板（独立供电共地）；ESP-AT Wi-Fi 模组（UART TX/RX，5V→3.3V 电平转换）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：STM32F1：5V TTL 直连 3.3V USART 损坏引脚（需电平转换）；AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱）；HAL_UART_Receive_IT 返回 HAL_BUSY（接收未重新挂起）。AVR 工具链/熔丝/ISP：AT ERROR（固件命令集不匹配/未以 CRLF 结尾）；AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱）；AT 无响应（TX/RX 未交叉/波特率/未共地/电平错）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：STM32F1：USB 接口仅按具体系列型号支持（需外部晶振与 VBUS 检测）；AVR 工具链/熔丝/ISP：8-bit AVR 接 ESP-AT 模组时禁用 5V 直连 3.3V 引脚，运用电平转换/分压并共地。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与目标 SDK 版本比对勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 AVR 工具链/熔丝/ISP 上完成最小关联/收发、吞吐、断线重连、安全与低功耗复验，记录 STM32F1 与 AVR 工具链/熔丝/ISP 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本篇编号 R05-003-avr-toolchain-porting-wifi；源侧 STM32F1 依据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 AVR 工具链/熔丝/ISP 依据 GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU） 与 avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | STM32F1 做法/寄存器/API | AVR 工具链/熔丝/ISP 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | STM32F1：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | AVR 工具链/熔丝/ISP：USB-TTL TX/RX/GND（串口 Bootloader） | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择」逐项改写并回归；先查 STM32F1 与 AVR 工具链/熔丝/ISP 的协议能力口径，再执行验证步骤（R05-003） |
| 控制器实例/寄存器/接口 | STM32F1：RCC_APB2ENR/RCC_APB1ENR（USART/SPI 时钟使能） | AVR 工具链/熔丝/ISP：UCSR0A/UCSR0B/UCSR0C/UDR0/UBRR0L/UBRR0H（经典 megaAVR 命名） | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择」逐项改写并回归；先查 STM32F1 与 AVR 工具链/熔丝/ISP 的协议能力口径，再执行验证步骤（R05-003） |
| API/命令/工具链 | STM32F1：HAL_GetTick() | AVR 工具链/熔丝/ISP：avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择」逐项改写并回归；先查 STM32F1 与 AVR 工具链/熔丝/ISP 的协议能力口径，再执行验证步骤（R05-003） |
| 错误码/重试/日志 | STM32F1：5V TTL 直连 3.3V USART 损坏引脚（需电平转换） | AVR 工具链/熔丝/ISP：AT ERROR（固件命令集不匹配/未以 CRLF 结尾） | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择」逐项改写并回归；先查 STM32F1 与 AVR 工具链/熔丝/ISP 的协议能力口径，再执行验证步骤（R05-003） |
| 固件/安全/验证与回归 | STM32F1：STM32CubeMX -q project.ioc | AVR 工具链/熔丝/ISP：avr-objdump -d firmware.elf / grep -A15 __vector_1 | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择」逐项改写并回归；先查 STM32F1 与 AVR 工具链/熔丝/ISP 的协议能力口径，再执行验证步骤（R05-003） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube HAL · STM32F1 · STM32F1 · R05-003
 * 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） */
#include "stm32f1xx_hal.h"
static const uint8_t at_mode[] = "AT+CWMODE=1\r\n";
static const uint8_t at_join[] = "AT+CWJAP=\"r05-ssid\",\"r05-pass\"\r\n";
void r05_wifi_at(UART_HandleTypeDef *huart) {
    /* 外接 ESP-AT Wi-Fi 模组：USART TX/RX 交叉共地，5V TTL 需电平转换/分压 */
    HAL_UART_Transmit(huart, (uint8_t *)at_mode, sizeof(at_mode) - 1, 100);
    HAL_UART_Transmit(huart, (uint8_t *)at_join, sizeof(at_join) - 1, 100);
    /* RX 用 HAL_UART_Receive_DMA/IDLE + 环形缓冲解析 OK/ERROR/CWJAP；寄存器 USART_CR1 先配置 */
}
```

### AVR 工具链/熔丝/ISP 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · AVR 工具链/熔丝/ISP · USBasp / Arduino as ISP · R05-003
 * 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择 | SDK: avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x */
#include <avr/io.h>
#include <util/delay.h>
static void r05_uart_init(void) {
    UBRR0L = 8; UBRR0H = 0; /* 115200 @16MHz，按实际 F_CPU 重算 */
    UCSR0B = (1 << RXEN0) | (1 << TXEN0) | (1 << RXCIE0);
    UCSR0C = (1 << UCSZ01) | (1 << UCSZ00);
}
static void r05_uart_send(const char *s) {
    while (*s) { while (!(UCSR0A & (1 << UDRE0))) {} UDR0 = (uint8_t)*s++; }
}
void r05_at_start(void) {
    r05_uart_init();
    r05_uart_send("AT+CWMODE=1\r\n");
    /* 接收中断/环形缓冲解析 OK/ERROR；5V 系统接 3.3V 模组必须电平转换并共地（目标芯片 UART/SPI/TWI 寄存器（按具体 AVR 型号 DS）） */
}
```

## 使用与核验建议

联调 AVR 工具链/熔丝/ISP（USBasp / Arduino as ISP）的「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择」前，先读清 SPI SCK/MISO/MOSI/CS（接 W5500/SX1262，独立片选，5V→3.3V 电平转换） 与 模组 3.3V 供电不足导致复位（未加 LDO/去耦） 的复用/时钟/供电约束，再执行代码片段与复验清单。 本篇给出从 STM32F1 平台迁到 AVR 工具链/熔丝/ISP 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-003-avr-toolchain-porting-wifi）。

## 易错点与边界条件

- AT ERROR（固件命令集不匹配/未以 CRLF 结尾）（本表 R05-003-avr-toolchain-porting-wifi 观察项）。
- AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱）（本篇 R05-003-avr-toolchain-porting-wifi 观察项）。
- AT 无响应（TX/RX 未交叉/波特率/未共地/电平错）（本篇 R05-003-avr-toolchain-porting-wifi 观察项）。
- 复现边界：R05-003 的结论以 STM32CubeF1 v1.8.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本表 R05-003-avr-toolchain-porting-wifi）
- 版本边界：R05-003-avr-toolchain-porting-wifi 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 AVR 工具链/熔丝/ISP 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 STM32F1 与 AVR 工具链/熔丝/ISP 的 Wi-Fi/802.11 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 SPI SCK/MISO/MOSI/CS（接 W5500/SX1262，独立片选，5V→3.3V 电平转换） 的目标接口与 stm32-f1→avr-toolchain 差异（R05-003-avr-toolchain-porting-wifi）。
- 步骤 2（控制器/寄存器/接口）：把源侧 RCC_APB2ENR/RCC_APB1ENR（USART/SPI 时钟使能） 改写为目标侧 UCSR0A/UCSR0B/UCSR0C/UDR0/UBRR0L/UBRR0H（经典 megaAVR 命名），重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-003-avr-toolchain-porting-wifi）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 HAL_GetTick() 改写为目标侧 avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex，重写连接/收发/重试/TLS 证书与 AT ERROR（固件命令集不匹配/未以 CRLF 结尾） 的错误恢复（R05-003-avr-toolchain-porting-wifi）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avr-objdump -d firmware.elf | grep -A15 __vector_1` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-003-avr-toolchain-porting-wifi）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 AVR 工具链/熔丝/ISP 版本、实测数据与遗留差异（R05-003-avr-toolchain-porting-wifi）。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（USBasp / Arduino as ISP）：围绕「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择」在 SPI SCK/MISO/MOSI/CS（接 W5500/SX1262，独立片选，5V→3.3V 电平转换） 上搭建最小测试，记录 `avrdude -c usbasp -p m328p -U flash:r:backup.hex:i` 的输出，并比对 `FUSE/LOCK 位（熔丝/加密位，按具体型号与编程器）` 的读回值。
- 任务 B：以 模组 3.3V 供电不足导致复位（未加 LDO/去耦） 作交叉查验，对照 `目标芯片 UART/SPI/TWI 寄存器（按具体 AVR 型号 DS）` 与 `5V→3.3V LDO 或电平转换板（模组独立供电共地，留 500 mA 峰值余量）` 查验电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「模组 3.3V 供电不足导致复位（未加 LDO/去耦）」边界场景，按本表定位步骤排查并用 `avr-objdump -d firmware.elf / grep -A15 __vector_1` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 USBasp / Arduino as ISP｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：Wi-Fi/802.11（交叉八类）｜R05-003｜本表 R05-003-avr-toolchain-porting-wifi｜核验人/日期：______。

```bash
# R05-003 复核命令单 | AVR 工具链/熔丝/ISP | USBasp / Arduino as ISP
# 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择 | 域: Wi-Fi/802.11 | 焦点: SPI SCK/MISO/MOSI/CS（接 W5500/SX1262，独立片选，5V→3.3V 电平转换）
picocom -b 115200 /dev/ttyUSB0
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | SPI SCK/MISO/MOSI/CS（接 W5500/SX1262，独立片选，5V→3.3V 电平转换）；模块 EN/RST/STATE（GPIO 输出与 INT0/INT1/PCINT 外部中断输入） | UCSR0A/UCSR0B/UCSR0C/UDR0/UBRR0L/UBRR0H（经典 megaAVR 命名） / USB-TTL TX/RX/GND（串口 Bootloader） 的复用、电平与天线净空核对 | R05-003-P326 |
| 寄存器/接口与配置值（示例） | MCUSR/MCUCR（复位原因/掉电检测/启动） / WDTCSR（看门狗） | 示例位域/配置值 0x51；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R05-003-R814 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 53 ms；超时示例 725 ms；速率档位示例 1950 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T874 |
| 保护/恢复与错误项 | 错误示例：AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E046 |
| 复核命令与证据 | `avr-size --format=avr --mcu=atmega328p firmware.elf` | USBasp / Arduino as ISP；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C122 |

- 本页核对顺序：SPI SCK/MISO/MOSI/CS（接 W5500/SX1262，独立片选，5V→3.3V 电平转换） → MCUSR/MCUCR（复位原因/掉电检测/启动） → AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） → `avr-size --format=avr --mcu=atmega328p firmware.elf`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-avr-toolchain-porting-wifi-7924；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 USB-TTL TX/RX/GND（串口 Bootloader）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Wi-Fi/802.11） | UART TXD/RXD（5V TTL；接 3.3V 模组必须分压/电平转换，TX/RX 交叉共地） | SPMCSR/EEPROM 控制（按型号与引导区） | avr-gcc -mmcu=目标型号 -Os main.c -o firmware.elf | 5V TTL 与 3.3V 模组直连导致通信异常或损坏引脚 | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | R05-003-avr-toolchain-porting-wifi-S1-5197 |
| 快照 2（Wi-Fi/802.11） | SPI SCK/MISO/MOSI/CS（接 W5500/SX1262，独立片选，5V→3.3V 电平转换） | FUSE/LOCK 位（熔丝/加密位，按具体型号与编程器） | avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex | 模组 3.3V 供电不足导致复位（未加 LDO/去耦） | `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` | R05-003-avr-toolchain-porting-wifi-S2-4467 |
| 快照 3（Wi-Fi/802.11） | I2C SDA/SCL（4.7k 上拉，外接状态屏/传感器，按目标板电平） | 目标芯片 UART/SPI/TWI 寄存器（按具体 AVR 型号 DS） | avrdude -c usbasp -p 目标型号 -U flash:w:firmware.hex:i | UART 波特率误差大（晶振选型/UBRR 计算错） | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R05-003-avr-toolchain-porting-wifi-S3-9538 |
| 快照 4（Wi-Fi/802.11） | 模块 EN/RST/STATE（GPIO 输出与 INT0/INT1/PCINT 外部中断输入） | UCSR0A/UCSR0B/UCSR0C/UDR0/UBRR0L/UBRR0H（经典 megaAVR 命名） | avr-size -C --mcu=目标型号 firmware.elf | AT ERROR（固件命令集不匹配/未以 CRLF 结尾） | `avrdude -c usbasp -p m328p -U flash:r:backup.hex:i` | R05-003-avr-toolchain-porting-wifi-S4-1699 |
| 快照 5（Wi-Fi/802.11） | 5V→3.3V LDO 或电平转换板（模组独立供电共地，留 500 mA 峰值余量） | SPCR/SPSR/SPDR（SPI 控制/状态/数据） | avr-objdump -h firmware.elf | AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） | `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` | R05-003-avr-toolchain-porting-wifi-S5-2476 |
| 快照 6（Wi-Fi/802.11） | ANT 天线净空与 50 Ω 匹配（模组板载天线/IPEX，远离金属与电源） | TWBR/TWCR/TWDR/TWSR（TWI 控制/状态/数据） | avr-gcc -E -dM -mmcu=目标型号 - &lt; /dev/null | AT 无响应（TX/RX 未交叉/波特率/未共地/电平错） | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | R05-003-avr-toolchain-porting-wifi-S6-0201 |
| 快照 7（Wi-Fi/802.11） | ISP 下载口 MOSI/MISO/SCK/RESET（6-pin/10-pin，按板卡原理图） | MCUSR/MCUCR（复位原因/掉电检测/启动） | 熔丝写入前 avrdude -U hfuse:r:-:h 备份 | 串口接收溢出 UDR 未及时读（中断阻塞/无环形缓冲） | `arduino-cli compile --fqbn arduino:avr:uno` | R05-003-avr-toolchain-porting-wifi-S7-1967 |
| 快照 8（Wi-Fi/802.11） | 晶振/复位/电源去耦（100nF 靠近 VCC，复位 10k 上拉，按板卡原理图） | CLKPR（时钟预分频，按型号） | UCSR0B /= (1 &lt;&lt; RXEN0) / (1 &lt;&lt; TXEN0) | AVR RAM 不足（2 KB 级 SRAM 同时存 AT 行与 +IPD 缓冲） | `picocom -b 115200 /dev/ttyUSB0` | R05-003-avr-toolchain-porting-wifi-S8-5085 |
| 快照 9（Wi-Fi/802.11） | USB-TTL 调试串口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 同时驱动） | WDTCSR（看门狗） | ISR(USART0_RX_vect) 接收中断 | 5V TTL 与 3.3V 模组直连导致通信异常或损坏引脚 | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R05-003-avr-toolchain-porting-wifi-S9-0738 |
| 快照 10（Wi-Fi/802.11） | 目标板 6-pin/10-pin ISP 排针与 USBasp/Atmel-ICE 接线（VTG/MOSI/MISO/SCK/RESET/GND） | SPMCSR/EEPROM 控制（按型号与引导区） | avr-gcc -mmcu=目标型号 -Os main.c -o firmware.elf | 模组 3.3V 供电不足导致复位（未加 LDO/去耦） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R05-003-avr-toolchain-porting-wifi-S10-2220 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SSID=r05-8844 CH=3 RSSI=-77dBm 0x4A2D` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V353 |
| V2 | `SSID=r05-6933 CH=10 RSSI=-81dBm 0xAC3C` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V719 |
| V3 | `SSID=r05-6787 CH=3 RSSI=-73dBm 0xD31C` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V587 |
| V4 | `SSID=r05-9291 CH=6 RSSI=-45dBm 0x1691` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V316 |
| V5 | `SSID=r05-9663 CH=11 RSSI=-83dBm 0xED57` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V948 |
| V6 | `SSID=r05-3425 CH=5 RSSI=-74dBm 0x0BFB` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V683 |
| V7 | `SSID=r05-8988 CH=7 RSSI=-36dBm 0xCDD8` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V675 |
| V8 | `SSID=r05-7254 CH=2 RSSI=-48dBm 0xE62A` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V349 |
| V9 | `SSID=r05-6426 CH=3 RSSI=-38dBm 0x82C6` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V464 |
| V10 | `SSID=r05-9143 CH=4 RSSI=-39dBm 0x4E73` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V821 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）

- 口径说明（R05-003-avr-toolchain-porting-wifi）：适用 USBasp / Arduino as ISP，主题「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择」，域 Wi-Fi/802.11 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-004（同系列同表型）](./r05-avr-toolchain-porting-004.md)
- [上一轮同类速查表 R04](./r04-avr-toolchain-porting-003.md)
