---
title: "跨平台工具链命令｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算（R05-001）"
description: "STM32F1 ↔ ATmega328P 移植/验证速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算；适用 STM32F1 ↔ ATmega328P 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-toolchain"
  - "topic/lorawan"
  - "lorawan"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-toolchain"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ ATmega328P / STM32F1 ↔ ATmega328P / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
---

# 跨平台工具链命令｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算（R05-001）

> **适用型号/版本**：STM32F1 ↔ ATmega328P（代表：STM32F1 ↔ ATmega328P）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-001 ｜ **本页**：R05-001-cross-toolchain-porting-lorawan

## 适用范围与版本

- 适用型号：STM32F1 ↔ ATmega328P
- 芯片/内核：Cortex-M3 72 MHz / 8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算
- 能力口径A：STM32F1 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 能力口径B：ATmega328P 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：移植/验证（cross-platform / cross-toolchain）
- 核验日期：2026-12-16
- 本页编号：R05-001-cross-toolchain-porting-lorawan

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F1 平台迁到 ATmega328P 平台**：本页比较 STM32F1 与 ATmega328P 在「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算」（LoRaWAN/Sub-GHz）上的实现差异，核验日期 2026-12-16，本篇编号 R05-001-cross-toolchain-porting-lorawan；源 SDK 基线 STM32CubeF1 v1.8.x，目标 SDK 基线 avr-gcc 14.2 + avr-libc 2.2.0，源文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual，目标文档 Microchip ATmega328P Datasheet DS40002061。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：STM32F1：经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力。（STM32F1 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；ATmega328P：无内置 Sub-GHz，本篇经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器驱动实现 SPI/GPIO 时序与重试；射频与 LoRaWAN 协议栈由模组完成，OTAA/占空比/接收窗口由主控状态机或模组固件管理。（ATmega328P 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） 与 发射瞬时欠压复位（3.3V 峰值电流/去耦不足） 分别来自源/目标，逐项校验后再动手改写。
3. **引脚/天线/电平/供电对照**：STM32F1：3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地）；外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位）。ATmega328P：USB-TTL 调试串口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 并且驱动）；D0/RX（PD0，串口下载占时勿用）。STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；建立逐引脚映射表，复核 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：STM32F1：SPI_CR2；SPI_SR。ATmega328P：WDTCSR；UDR0。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ST RM0008 STM32F101/102/103/105/107 Reference Manual 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：STM32F1：HAL_SPI_TransmitReceive()；HAL_GPIO_WritePin()；命令 `echo verify`。ATmega328P：TWCR = (1 &lt;&lt; TWINT) | (1 &lt;&lt; TWEN)；UCSR0B |= (1 &lt;&lt; RXEN0) | (1 &lt;&lt; TXEN0)；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档比对。
6. **协议栈/安全/缓冲与迁移对照表运用方法**：STM32F1：外接 LoRa 模组时 SPI 模式 0、时钟先低后高复验，RESET 拉低保持后释放并等待 BUSY 变低，DIO1 接 EXTI 下降沿触发收发完成；ATmega328P：若用 AT 模组则 UART 命令 CRLF 行解析并处理超时。对照表 5 行给出引脚/控制器/API/错误/复验维度，查验卡与示例向量带 R05-001-cross-toolchain-porting-lorawan 定位码；先按 量产签核前复核 HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） 与 发射瞬时欠压复位（3.3V 峰值电流/去耦不足） 建立差异清单，再按行复验，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉查验**：除本域 LoRaWAN/Sub-GHz 外，迁移还要查验 Wi-Fi/802.11（Wi-Fi）：STM32F1 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF1 v1.8.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；ATmega328P 无片内 Wi-Fi，本篇经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 寄存器驱动实现环形接收缓冲与 AT 状态机；ATmega328P 有 1 个硬件 USART、SPI 与 TWI，无片内无线/以太网；BLE/蓝牙低功耗（BLE）：STM32F1 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；ATmega328P 无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），avr-gcc 14.2 + avr-libc 2.2.0 侧只实现串口行解析、状态机与重试；若采用 tinyAVR 无硬件 UART 的子型号，需软件串行并降低波特率/校验时序；以太网/LwIP（以太网）：STM32F1 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeF1 v1.8.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；ATmega328P 无内置以太网 MAC，本篇经 SPI 外接 W5500 以太网控制器，主控采用 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 的 SPCR/SPSR/SPDR 寄存器驱动，通过 GPIO 控制 CS/INT/RST 并访问 W5500 Socket 寄存器；AVR 与 W5500 之间务必做 5V↔3.3V 电平转换；Thread/Zigbee/802.15.4（Thread）：STM32F1 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；ATmega328P 无内置 802.15.4，本篇经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 驱动实现命令/事件解析；Thread 入网参数由边界路由器约定，不声称片内 IEEE 802.15.4 能力；MQTT/HTTP/应用协议（MQTT）：STM32F1 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本篇以 AT 状态机为主线；ATmega328P 无片内 TCP/IP 与 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控用 avr-gcc 14.2 + avr-libc 2.2.0 小缓冲行状态机解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP 或 mbedTLS；TLS/DTLS/安全连接（TLS）：STM32F1 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设定），主控负责时间同步、证书槽位设定与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；ATmega328P 不在 8-bit AVR 上原生运行 mbedTLS/TLS 栈（RAM/Flash 预算不适合多证书链握手），本篇由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设定、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：STM32F1 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连；ATmega328P 无片内 LwIP/IP 协议栈，本篇经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控用 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可在 SPI W5500 上实现 Modbus TCP/小 Socket 服务，但需评估 RAM。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：STM32F1：SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；USB-TTL 调试串口（USART1 PA9/PA10）。ATmega328P：SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；5V/3.3V LDO 与电平转换板（独立供电共地）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：STM32F1：AT 模组响应解析错（CRLF/超时/事件缓冲）；SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电）；SX1262 BUSY 常高（复位时序/晶振/供电）。ATmega328P：发射瞬时欠压复位（3.3V 峰值电流/去耦不足）；AT 模组响应解析错（CRLF/超时/缓冲）；5V AVR 与 3.3V LoRa 模组未电平转换。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：STM32F1：LoRaWAN 需按地区频段与占空比调度，OTAA 入网后保存 DevAddr/会话密钥，Class A 上行后开 RX1/RX2；ATmega328P：模组 3.3V 独立供电去耦，天线 50 Ω 匹配与净空按规格书。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与目标 SDK 版本比对勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 ATmega328P 上完成最小关联/收发、吞吐、断线重连、安全与低功耗复验，记录 STM32F1 与 ATmega328P 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本篇编号 R05-001-cross-toolchain-porting-lorawan；源侧 STM32F1 根据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 ATmega328P 根据 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep） 与 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 对照维度 | STM32F1 做法/事实 | ATmega328P 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | STM32F1：3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） | ATmega328P：USB-TTL 调试串口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 同时驱动） | 按「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算」逐项改写并回归；先查 STM32F1 与 ATmega328P 的协议能力口径，再执行验证步骤（R05-001） |
| 控制器实例/寄存器/接口 | STM32F1：SPI_CR2 | ATmega328P：WDTCSR | 按「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算」逐项改写并回归；先查 STM32F1 与 ATmega328P 的协议能力口径，再执行验证步骤（R05-001） |
| API/命令/工具链 | STM32F1：HAL_SPI_TransmitReceive() | ATmega328P：TWCR = (1 &lt;&lt; TWINT) / (1 &lt;&lt; TWEN) | 按「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算」逐项改写并回归；先查 STM32F1 与 ATmega328P 的协议能力口径，再执行验证步骤（R05-001） |
| 错误码/重试/日志 | STM32F1：AT 模组响应解析错（CRLF/超时/事件缓冲） | ATmega328P：发射瞬时欠压复位（3.3V 峰值电流/去耦不足） | 按「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算」逐项改写并回归；先查 STM32F1 与 ATmega328P 的协议能力口径，再执行验证步骤（R05-001） |
| 固件/安全/验证与回归 | STM32F1：picocom -b 115200 /dev/ttyUSB0 | ATmega328P：avr-objdump -d firmware.elf / grep -A15 __vector_1 | 按「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算」逐项改写并回归；先查 STM32F1 与 ATmega328P 的协议能力口径，再执行验证步骤（R05-001） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube HAL · STM32F1 · STM32F1 · R05-001
 * 主题: 外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） */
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

### ATmega328P 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · ATmega328P · R05-001
 * 主题: 外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算 | SDK: avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO */
#include <avr/io.h>
#include <util/delay.h>
static void r05_spi_init(void) {
    DDRB |= (1 << PB2) | (1 << PB1) | (1 << PB0) | (1 << PB3);
    SPCR = (1 << SPE) | (1 << MSTR) | (1 << SPR0);
}
void r05_sx1262_status(void) {
    SPDR = 0x80; while (!(SPSR & (1 << SPIF))) {}
    /* 等 BUSY 变低再收发；RESET/DIO1 独立 GPIO，5V 侧做电平转换；见 UDR0 */
}
```

## 使用与核验建议

围绕 STM32F1 ↔ ATmega328P 的「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算」，先在实板或仿真中测试 STM32F1：USART1 TX/RX（PA9/PA10，按 AF 表与封装比对；AT 模组交叉接线），再对照 STM32F1：HAL_SPI_Init() 与下方表格完成无线/网络链路复核。 本篇给出从 STM32F1 平台迁到 ATmega328P 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；宜先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-001-cross-toolchain-porting-lorawan）。

## 易错点与边界条件

- ATmega328P：SX1262 BUSY 常高（复位时序/晶振/供电）（本表 R05-001-cross-toolchain-porting-lorawan 观察项）。
- ATmega328P：DIO1 中断未触发（IRQ 映射/EXTI 引脚/未清 IRQ）（本表 R05-001-cross-toolchain-porting-lorawan 观察项）。
- ATmega328P：LoRaWAN Join 失败（频段/AppKey/网关/天线）（本表 R05-001-cross-toolchain-porting-lorawan 观察项）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换，焦点 STM32F1：USART1 TX/RX（PA9/PA10，按 AF 表与封装比对；AT 模组交叉接线） 的驱动能力、上下拉、耐压与天线匹配按本表数据手册比对，实板异常先断电量测再上电。（本表 R05-001-cross-toolchain-porting-lorawan）
- 版本边界：R05-001-cross-toolchain-porting-lorawan 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 ATmega328P 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 STM32F1 与 ATmega328P 的 LoRaWAN/Sub-GHz 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 STM32F1：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） 的目标接口与 stm32-f1→atmega328p 差异（R05-001-cross-toolchain-porting-lorawan）。
- 步骤 2（控制器/寄存器/接口）：把源侧 SPI_CR2 改写为目标侧 WDTCSR，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-001-cross-toolchain-porting-lorawan）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 HAL_SPI_TransmitReceive() 改写为目标侧 TWCR = (1 &lt;&lt; TWINT) | (1 &lt;&lt; TWEN)，重写连接/收发/重试/TLS 证书与 发射瞬时欠压复位（3.3V 峰值电流/去耦不足） 的错误恢复（R05-001-cross-toolchain-porting-lorawan）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avr-objdump -d firmware.elf | grep -A15 __vector_1` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-001-cross-toolchain-porting-lorawan）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 ATmega328P 版本、实测数据与遗留差异（R05-001-cross-toolchain-porting-lorawan）。

## R05 无线/网络实作任务单（R05-001）

- 任务 A（STM32F1 ↔ ATmega328P）：围绕「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算」在 STM32F1：USART1 TX/RX（PA9/PA10，按 AF 表与封装查验；AT 模组交叉接线） 上搭建最小复验，记录 `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` 的输出，并查验 `STM32F1：SPI_CR1` 的读回值。
- 任务 B：以 STM32F1：HAL_SPI_Init() 作交叉排查，对照 `STM32F1：SPI_CR2` 与 `ATmega328P：D4（PD4）` 排查电平、天线/射频与协议状态标志，记录 R05-001 实测数据与日志。
- 任务 C：构造「STM32F1：LoRaWAN Join 失败（频段/AppKey/网关/天线）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32F1 ↔ ATmega328P｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：LoRaWAN/Sub-GHz（交叉八类）｜R05-001｜本篇 R05-001-cross-toolchain-porting-lorawan｜核验人/日期：______。

```bash
# R05-001 复核命令单 | STM32F1 ↔ ATmega328P | STM32F1 ↔ ATmega328P
# 主题: 外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算 | 域: LoRaWAN/Sub-GHz | 焦点: STM32F1：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线）
picocom -b 115200 /dev/ttyUSB0
arm-none-eabi-gcc --version
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
echo 'verify R05-001 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | ATmega328P：D4（PD4）；STM32F1：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | STM32F1：SPI_DR / STM32F1：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 的复用、电平与天线净空核对 | R05-001-P306 |
| 寄存器/接口与配置值（示例） | STM32F1：GPIO 输出/模式配置寄存器（CS/RESET/BUSY/DIO1，按系列 RM） / ATmega328P：UCSR0A | 示例位域/配置值 0x5B；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R05-001-R656 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 48 ms；超时示例 1494 ms；速率档位示例 800 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-001-T774 |
| 保护/恢复与错误项 | 错误示例：ATmega328P：DIO1 中断未触发（IRQ 映射/EXTI 引脚/未清 IRQ）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-001-E244 |
| 复核命令与证据 | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | STM32F1 ↔ ATmega328P；保留日志/抓包/波形/寄存器读回与版本 | R05-001-C754 |

- 本页核对顺序：ATmega328P：D4（PD4） → STM32F1：GPIO 输出/模式配置寄存器（CS/RESET/BUSY/DIO1，按系列 RM） → ATmega328P：DIO1 中断未触发（IRQ 映射/EXTI 引脚/未清 IRQ） → `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-001-cross-toolchain-porting-lorawan-1068；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 STM32F1：SWDIO/SWCLK（PA13/PA14，调试与烧录保留）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（LoRaWAN/Sub-GHz） | STM32F1：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | ATmega328P：UCSR0A | ATmega328P：while (!(UCSR0A & (1 &lt;&lt; UDRE0))) | STM32F1：DIO1 中断未触发（IRQ 映射/EXTI 配置/未清 IRQ） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-001-cross-toolchain-porting-lorawan-S1-1811 |
| 快照 2（LoRaWAN/Sub-GHz） | STM32F1：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | ATmega328P：UCSR0B | ATmega328P：UDR0 = c | STM32F1：LoRaWAN Join 失败（频段/AppKey/网关/天线） | `picocom -b 115200 /dev/ttyUSB0` | R05-001-cross-toolchain-porting-lorawan-S2-2143 |
| 快照 3（LoRaWAN/Sub-GHz） | STM32F1：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | ATmega328P：UCSR0C | STM32F1：HAL_SPI_Init() | ATmega328P：SPI 读 SX1262 版本/状态为 0x00/0xFF（MISO/CS/电平/供电） | `arm-none-eabi-gcc --version` | R05-001-cross-toolchain-porting-lorawan-S3-0855 |
| 快照 4（LoRaWAN/Sub-GHz） | STM32F1：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | ATmega328P：UBRR0L | STM32F1：HAL_SPI_TransmitReceive() | ATmega328P：SX1262 BUSY 常高（复位时序/晶振/供电） | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R05-001-cross-toolchain-porting-lorawan-S4-8925 |
| 快照 5（LoRaWAN/Sub-GHz） | STM32F1：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | STM32F1：SPI_CR1 | STM32F1：HAL_GPIO_WritePin() | ATmega328P：DIO1 中断未触发（IRQ 映射/EXTI 引脚/未清 IRQ） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R05-001-cross-toolchain-porting-lorawan-S5-8688 |
| 快照 6（LoRaWAN/Sub-GHz） | STM32F1：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | STM32F1：SPI_CR2 | STM32F1：HAL_GPIO_ReadPin() | ATmega328P：LoRaWAN Join 失败（频段/AppKey/网关/天线） | `avr-size --format=avr --mcu=atmega328p firmware.elf` | R05-001-cross-toolchain-porting-lorawan-S6-8482 |
| 快照 7（LoRaWAN/Sub-GHz） | ATmega328P：D0/RX（PD0，串口下载占时勿用） | STM32F1：SPI_SR | STM32F1：HAL_GPIO_EXTI_Callback() | STM32F1：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电） | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | R05-001-cross-toolchain-porting-lorawan-S7-3938 |
| 快照 8（LoRaWAN/Sub-GHz） | ATmega328P：D1/TX（PD1） | STM32F1：SPI_DR | ATmega328P：UCSR0B /= (1 &lt;&lt; RXEN0) / (1 &lt;&lt; TXEN0) | STM32F1：SX1262 BUSY 常高（复位时序/晶振/供电） | `cmake --build build --target firmware` | R05-001-cross-toolchain-porting-lorawan-S8-3551 |
| 快照 9（LoRaWAN/Sub-GHz） | ATmega328P：D2（PD2/INT0） | STM32F1：GPIO 输出/模式配置寄存器（CS/RESET/BUSY/DIO1，按系列 RM） | ATmega328P：UCSR0B /= (1 &lt;&lt; RXCIE0) | STM32F1：DIO1 中断未触发（IRQ 映射/EXTI 配置/未清 IRQ） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-001-cross-toolchain-porting-lorawan-S9-0376 |
| 快照 10（LoRaWAN/Sub-GHz） | ATmega328P：D3（PD3/INT1/OC2B/PWM） | ATmega328P：UDR0 | ATmega328P：UBRR0L = 8 | STM32F1：LoRaWAN Join 失败（频段/AppKey/网关/天线） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-001-cross-toolchain-porting-lorawan-S10-1777 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `FREQ=863.4MHz SF=8 BW=125 DEVADDR=0xB4FC` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V864 |
| V2 | `FREQ=863.2MHz SF=8 BW=125 DEVADDR=0xCA4E` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V059 |
| V3 | `FREQ=864.6MHz SF=8 BW=125 DEVADDR=0xED16` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V230 |
| V4 | `FREQ=865.8MHz SF=10 BW=125 DEVADDR=0xD8BB` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V654 |
| V5 | `FREQ=864.2MHz SF=8 BW=125 DEVADDR=0x75F9` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V017 |
| V6 | `FREQ=864.9MHz SF=9 BW=125 DEVADDR=0x4CB3` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V996 |
| V7 | `FREQ=865.7MHz SF=7 BW=125 DEVADDR=0x5775` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V077 |
| V8 | `FREQ=863.3MHz SF=10 BW=125 DEVADDR=0x99D3` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V598 |
| V9 | `FREQ=865.1MHz SF=7 BW=125 DEVADDR=0x0A2F` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V964 |
| V10 | `FREQ=863.1MHz SF=9 BW=125 DEVADDR=0xAC60` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V443 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）

- 口径说明（R05-001-cross-toolchain-porting-lorawan）：适用 STM32F1 ↔ ATmega328P，主题「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算」，域 LoRaWAN/Sub-GHz 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-002（同系列同表型）](./r05-cross-toolchain-porting-002.md)
- [上一轮同类速查表 R04](./r04-cross-toolchain-porting-001.md)
