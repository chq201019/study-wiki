---
title: "跨平台模块接线｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——外接 AT 网关 SSL/TLS 配置（mbedTLS 由模组或服务器终止）（R05-002）"
description: "STM32F1 ↔ ATmega328P 移植/验证速查表：外接 AT 网关 SSL/TLS 配置（mbedTLS 由模组或服务器终止）；适用 STM32F1 ↔ ATmega328P 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-wiring"
  - "topic/tls"
  - "tls"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-wiring"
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

# 跨平台模块接线｜STM32F1 ↔ ATmega328P 移植/验证速查表：从 STM32F1 迁到 ATmega328P——外接 AT 网关 SSL/TLS 配置（mbedTLS 由模组或服务器终止）（R05-002）

> **适用型号/版本**：STM32F1 ↔ ATmega328P（代表：STM32F1 ↔ ATmega328P）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-002 ｜ **本页**：R05-002-cross-wiring-porting-tls

## 适用范围与版本

- 适用型号：STM32F1 ↔ ATmega328P
- 芯片/内核：Cortex-M3 72 MHz / 8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TLS/DTLS/安全连接：外接 AT 网关 SSL/TLS 配置（mbedTLS 由模组或服务器终止）
- 能力口径A：STM32F1 的 TLS/DTLS/安全连接 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。
- 能力口径B：ATmega328P 的 TLS/DTLS/安全连接 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。
- 表型/平台组：移植/验证（cross-platform / cross-wiring）
- 核验日期：2026-12-16
- 本页编号：R05-002-cross-wiring-porting-tls

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F1 平台迁到 ATmega328P 平台**：本页比较 STM32F1 与 ATmega328P 在「外接 AT 网关 SSL/TLS 设置（mbedTLS 由模组或服务器终止）」（TLS/DTLS/安全连接）上的实现差异，核验日期 2026-12-16，本篇编号 R05-002-cross-wiring-porting-tls；源 SDK 基线 STM32CubeF1 v1.8.x，目标 SDK 基线 avr-gcc 14.2 + avr-libc 2.2.0，源文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual，目标文档 Microchip ATmega328P Datasheet DS40002061。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：STM32F1：无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设定），主控负责时间同步、证书槽位设定与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手。（STM32F1 的 TLS/DTLS/安全连接 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。）；ATmega328P：不在 8-bit AVR 上原生运行 mbedTLS/TLS 栈（RAM/Flash 预算不适合多证书链握手），本篇由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设定、主机名校验参数与握手失败重试。（ATmega328P 的 TLS/DTLS/安全连接 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 USB DM/DP（PA11/PA12，按型号/封装复核，USB-OTG/FS 按系列支持） 与 SPCR |= (1 &lt;&lt; SPE) | (1 &lt;&lt; MSTR) 分别来自源/目标，逐项校验后再动手改写。
3. **引脚/天线/电平/供电对照**：STM32F1：SWDIO/SWCLK（PA13/PA14，调试与烧录保留）；HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装）。ATmega328P：SPI SCK/MISO/MOSI/CS（接 W5500/SX1262，独立片选，5V→3.3V 电平转换）；I2C SDA/SCL（4.7k 上拉，外接状态屏/传感器，按目标板电平）。STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；建立逐引脚映射表，比对 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：STM32F1：USART_CR1；USART_CR2。ATmega328P：WDTCSR；UDR0。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ST RM0008 STM32F101/102/103/105/107 Reference Manual 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：STM32F1：HAL_UART_Init()；HAL_UART_Transmit()；命令 `echo verify`。ATmega328P：ISR(USART_RX_vect)；SPCR |= (1 &lt;&lt; SPE) | (1 &lt;&lt; MSTR)；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设定与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档比对。
6. **协议栈/安全/缓冲与迁移对照表运用方法**：STM32F1：TLS 会话占用模组内存，按需释放旧证书并限制并发连接；ATmega328P：TLS 会话占用模组内存，限制并发并释放旧证书。对照表 5 行给出引脚/控制器/API/错误/测试维度，复核卡与示例向量带 R05-002-cross-wiring-porting-tls 定位码；先按 评审与测试时重点看 USB DM/DP（PA11/PA12，按型号/封装复核，USB-OTG/FS 按系列支持） 与 SPCR |= (1 &lt;&lt; SPE) | (1 &lt;&lt; MSTR) 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉复核**：除本域 TLS/DTLS/安全连接 外，迁移还要复核 Wi-Fi/802.11（Wi-Fi）：STM32F1 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF1 v1.8.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；ATmega328P 无片内 Wi-Fi，本页经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 寄存器驱动实现环形接收缓冲与 AT 状态机；ATmega328P 有 1 个硬件 USART、SPI 与 TWI，无片内无线/以太网；BLE/蓝牙低功耗（BLE）：STM32F1 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；ATmega328P 无片内 BLE，本页经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），avr-gcc 14.2 + avr-libc 2.2.0 侧只实现串口行解析、状态机与重试；若运用 tinyAVR 无硬件 UART 的子型号，需软件串行并降低波特率/校验时序；以太网/LwIP（以太网）：STM32F1 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeF1 v1.8.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；ATmega328P 无内置以太网 MAC，本页经 SPI 外接 W5500 以太网控制器，主控运用 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 的 SPCR/SPSR/SPDR 寄存器驱动，通过 GPIO 控制 CS/INT/RST 并访问 W5500 Socket 寄存器；AVR 与 W5500 之间务必做 5V↔3.3V 电平转换；Thread/Zigbee/802.15.4（Thread）：STM32F1 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；ATmega328P 无内置 802.15.4，本页经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 驱动实现命令/事件解析；Thread 入网参数由边界路由器约定，不声称片内 IEEE 802.15.4 能力；LoRaWAN/Sub-GHz（LoRaWAN）：STM32F1 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；ATmega328P 无内置 Sub-GHz，本页经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器驱动实现 SPI/GPIO 时序与重试；射频与 LoRaWAN 协议栈由模组完成，OTAA/占空比/接收窗口由主控状态机或模组固件管理；MQTT/HTTP/应用协议（MQTT）：STM32F1 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本页以 AT 状态机为主线；ATmega328P 无片内 TCP/IP 与 MQTT 协议栈，本页经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控用 avr-gcc 14.2 + avr-libc 2.2.0 小缓冲行状态机解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP 或 mbedTLS；TCP/UDP/IP/网络调试（TCP/UDP）：STM32F1 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连；ATmega328P 无片内 LwIP/IP 协议栈，本页经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控用 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可在 SPI W5500 上实现 Modbus TCP/小 Socket 服务，但需评估 RAM。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：STM32F1：W5500 SPI 以太网模块（PA5/6/7 + CS/INT）；ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）。ATmega328P：ESP-AT Wi-Fi 模组（UART TX/RX，5V→3.3V 电平转换）；W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：STM32F1：熵源/时间未就绪导致随机数异常；TLS 会话内存不足导致模组重启；TLS alert handshake_failure（版本/套件不兼容）。ATmega328P：时间未同步导致证书校验失败；TLS 会话内存不足导致模组重启；TLS alert handshake_failure（套件不兼容）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：STM32F1：若使用内置 ETH/W5500 + mbedTLS，则把 CA 证书解析到 mbedtls_x509_crt、设置 SSL 上下文与随机数/时间回调，并注意 RAM/栈占用；ATmega328P：UART 行解析运用小缓冲与超时，模组独立 3.3V 供电去耦，天线净空按规格书。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与目标 SDK 版本复核勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 ATmega328P 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 STM32F1 与 ATmega328P 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本篇编号 R05-002-cross-wiring-porting-tls；源侧 STM32F1 根据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 ATmega328P 根据 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep） 与 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 对照维度 | STM32F1 做法/事实 | ATmega328P 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | STM32F1：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | ATmega328P：SPI SCK/MISO/MOSI/CS（接 W5500/SX1262，独立片选，5V→3.3V 电平转换） | 按「外接 AT 网关 SSL/TLS 配置（mbedTLS 由模组或服务器终止）」逐项改写并回归；先查 STM32F1 与 ATmega328P 的协议能力口径，再执行验证步骤（R05-002） |
| 控制器实例/寄存器/接口 | STM32F1：USART_CR1 | ATmega328P：WDTCSR | 按「外接 AT 网关 SSL/TLS 配置（mbedTLS 由模组或服务器终止）」逐项改写并回归；先查 STM32F1 与 ATmega328P 的协议能力口径，再执行验证步骤（R05-002） |
| API/命令/工具链 | STM32F1：HAL_UART_Init() | ATmega328P：ISR(USART_RX_vect) | 按「外接 AT 网关 SSL/TLS 配置（mbedTLS 由模组或服务器终止）」逐项改写并回归；先查 STM32F1 与 ATmega328P 的协议能力口径，再执行验证步骤（R05-002） |
| 错误码/重试/日志 | STM32F1：熵源/时间未就绪导致随机数异常 | ATmega328P：时间未同步导致证书校验失败 | 按「外接 AT 网关 SSL/TLS 配置（mbedTLS 由模组或服务器终止）」逐项改写并回归；先查 STM32F1 与 ATmega328P 的协议能力口径，再执行验证步骤（R05-002） |
| 固件/安全/验证与回归 | STM32F1：cmake --build build --target firmware | ATmega328P：avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i | 按「外接 AT 网关 SSL/TLS 配置（mbedTLS 由模组或服务器终止）」逐项改写并回归；先查 STM32F1 与 ATmega328P 的协议能力口径，再执行验证步骤（R05-002） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube HAL · STM32F1 · STM32F1 · R05-002
 * 主题: 外接 AT 网关 SSL/TLS 配置（mbedTLS 由模组或服务器终止） | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） */
#include "stm32f1xx_hal.h"
static const uint8_t ssl_cmd[] = "AT+CIPSTART=\"SSL\",\"broker.local\",8883\r\n";
void r05_tls_at(UART_HandleTypeDef *huart) {
    /* 外接 ESP-AT 模组终止 TLS：先同步时间并配置证书槽位/CA/SNI */
    HAL_UART_Transmit(huart, (uint8_t *)ssl_cmd, sizeof(ssl_cmd) - 1, 100);
    /* 等 CONNECT/OK 后再 CIPSEND；失败查证书有效期/CA 链/主机名（USART_CR1） */
}
```

### ATmega328P 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · ATmega328P · R05-002
 * 主题: 外接 AT 网关 SSL/TLS 配置（mbedTLS 由模组或服务器终止） | SDK: avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO */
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
    r05_uart_send("AT+CIPSTART=\"SSL\",\"broker.local\",8883\r\n");
    /* 接收中断/环形缓冲解析 OK/ERROR；5V 系统接 3.3V 模组必须电平转换并共地（UDR0） */
}
```

## 使用与核验建议

本篇面向 STM32F1 ↔ ATmega328P（STM32F1 ↔ ATmega328P）的「外接 AT 网关 SSL/TLS 设置（mbedTLS 由模组或服务器终止）」场景，先锁定焦点接口 STM32F1：USART_CR2 与 ATmega328P：TLS 握手失败（CA 链/主机名/设备时间不同步），再按对照表规划引脚、电平、协议栈设置、命令与测试点。 本页给出从 STM32F1 平台迁到 ATmega328P 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；宜先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-002-cross-wiring-porting-tls）。

## 易错点与边界条件

- ATmega328P：AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存）（本篇 R05-002-cross-wiring-porting-tls 观察项）。
- ATmega328P：TLS 握手失败（CA 链/主机名/设备时间不同步）（本篇 R05-002-cross-wiring-porting-tls 观察项）。
- ATmega328P：证书过期或未设置 SNI（本篇 R05-002-cross-wiring-porting-tls 观察项）。
- 电气与射频边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「外接 AT 网关 SSL/TLS 设定（mbedTLS 由模组或服务器终止）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R05-002-cross-wiring-porting-tls）
- 版本边界：R05-002-cross-wiring-porting-tls 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 ATmega328P 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 STM32F1 与 ATmega328P 的 TLS/DTLS/安全连接 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 STM32F1：USART_CR2 的目标接口与 stm32-f1→atmega328p 差异（R05-002-cross-wiring-porting-tls）。
- 步骤 2（控制器/寄存器/接口）：把源侧 USART_CR1 改写为目标侧 WDTCSR，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-002-cross-wiring-porting-tls）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 HAL_UART_Init() 改写为目标侧 ISR(USART_RX_vect)，重写连接/收发/重试/TLS 证书与 时间未同步导致证书校验失败 的错误恢复（R05-002-cross-wiring-porting-tls）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-002-cross-wiring-porting-tls）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 ATmega328P 版本、实测数据与遗留差异（R05-002-cross-wiring-porting-tls）。

## R05 无线/网络实作任务单（R05-002）

- 任务 A（STM32F1 ↔ ATmega328P）：围绕「外接 AT 网关 SSL/TLS 设定（mbedTLS 由模组或服务器终止）」在 STM32F1：USART_CR2 上搭建最小复验，记录 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 的输出，并比对 `ATmega328P：UCSR0B` 的读回值。
- 任务 B：以 ATmega328P：TLS 握手失败（CA 链/主机名/设备时间不同步） 作交叉查验，对照 `ATmega328P：UCSR0C` 与 `STM32F1：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）` 查验电平、天线/射频与协议状态标志，记录 R05-002 实测数据与日志。
- 任务 C：构造「STM32F1：证书过期或未设定 SNI」边界场景，按本篇定位步骤排查并用 `avr-size --format=avr --mcu=atmega328p firmware.elf` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32F1 ↔ ATmega328P｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：TLS/DTLS/安全连接（交叉八类）｜R05-002｜本表 R05-002-cross-wiring-porting-tls｜核验人/日期：______。

```bash
# R05-002 复核命令单 | STM32F1 ↔ ATmega328P | STM32F1 ↔ ATmega328P
# 主题: 外接 AT 网关 SSL/TLS 配置（mbedTLS 由模组或服务器终止） | 域: TLS/DTLS/安全连接 | 焦点: STM32F1：USART_CR2
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
picocom -b 115200 /dev/ttyUSB0
echo 'verify R05-002 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | STM32F1：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）；STM32F1：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | STM32F1：USART_CR1 / ATmega328P：D2（PD2/INT0） 的复用、电平与天线净空核对 | R05-002-P030 |
| 寄存器/接口与配置值（示例） | STM32F1：USART_CR2 / STM32F1：USART_BRR | 示例位域/配置值 0x1B；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R05-002-R854 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 90 ms；超时示例 1258 ms；速率档位示例 1300 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-002-T374 |
| 保护/恢复与错误项 | 错误示例：ATmega328P：TLS 握手失败（CA 链/主机名/设备时间不同步）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-002-E220 |
| 复核命令与证据 | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | STM32F1 ↔ ATmega328P；保留日志/抓包/波形/寄存器读回与版本 | R05-002-C244 |

- 本页核对顺序：STM32F1：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） → STM32F1：USART_CR2 → ATmega328P：TLS 握手失败（CA 链/主机名/设备时间不同步） → `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-002-cross-wiring-porting-tls-2581；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ATmega328P：D2（PD2/INT0）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TLS/DTLS/安全连接） | STM32F1：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | STM32F1：USART_BRR | ATmega328P：UCSR0B /= (1 &lt;&lt; RXEN0) / (1 &lt;&lt; TXEN0) | STM32F1：TLS 握手失败（CA 链/主机名/设备时间不同步） | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | R05-002-cross-wiring-porting-tls-S1-3004 |
| 快照 2（TLS/DTLS/安全连接） | STM32F1：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | STM32F1：USART_SR | ATmega328P：UCSR0B /= (1 &lt;&lt; RXCIE0) | STM32F1：证书过期或未配置 SNI | `cmake --build build --target firmware` | R05-002-cross-wiring-porting-tls-S2-1607 |
| 快照 3（TLS/DTLS/安全连接） | STM32F1：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | ATmega328P：UDR0 | ATmega328P：UBRR0L = 8 | STM32F1：模组证书槽位不足（旧证书未释放） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-002-cross-wiring-porting-tls-S3-9947 |
| 快照 4（TLS/DTLS/安全连接） | ATmega328P：D0/RX（PD0，串口下载占时勿用） | ATmega328P：UCSR0A | ATmega328P：while (!(UCSR0A & (1 &lt;&lt; UDRE0))) | ATmega328P：AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-002-cross-wiring-porting-tls-S4-8852 |
| 快照 5（TLS/DTLS/安全连接） | ATmega328P：D1/TX（PD1） | ATmega328P：UCSR0B | ATmega328P：UDR0 = c | ATmega328P：TLS 握手失败（CA 链/主机名/设备时间不同步） | `picocom -b 115200 /dev/ttyUSB0` | R05-002-cross-wiring-porting-tls-S5-9834 |
| 快照 6（TLS/DTLS/安全连接） | ATmega328P：D2（PD2/INT0） | ATmega328P：UCSR0C | STM32F1：HAL_UART_Init() | ATmega328P：证书过期或未设置 SNI | `arm-none-eabi-gcc --version` | R05-002-cross-wiring-porting-tls-S6-5292 |
| 快照 7（TLS/DTLS/安全连接） | ATmega328P：D3（PD3/INT1/OC2B/PWM） | ATmega328P：UBRR0L | STM32F1：HAL_UART_Transmit() | ATmega328P：模组证书槽位不足（旧证书未释放） | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R05-002-cross-wiring-porting-tls-S7-8563 |
| 快照 8（TLS/DTLS/安全连接） | ATmega328P：D4（PD4） | STM32F1：USART_CR1 | STM32F1：HAL_UART_Receive_IT() | STM32F1：AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R05-002-cross-wiring-porting-tls-S8-9601 |
| 快照 9（TLS/DTLS/安全连接） | ATmega328P：UART TXD/RXD（5V TTL；接 3.3V 模组必须分压/电平转换，TX/RX 交叉共地） | STM32F1：USART_CR2 | STM32F1：HAL_UART_Receive_DMA() | STM32F1：TLS 握手失败（CA 链/主机名/设备时间不同步） | `avr-size --format=avr --mcu=atmega328p firmware.elf` | R05-002-cross-wiring-porting-tls-S9-3905 |
| 快照 10（TLS/DTLS/安全连接） | STM32F1：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | STM32F1：USART_CR3 | STM32F1：HAL_GetTick() | STM32F1：证书过期或未配置 SNI | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | R05-002-cross-wiring-porting-tls-S10-8801 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-05-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V202 |
| V2 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-EA-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V608 |
| V3 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-6A-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V769 |
| V4 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-A0-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V317 |
| V5 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-00-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V621 |
| V6 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-8C-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V787 |
| V7 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-71-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V065 |
| V8 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-3F-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V318 |
| V9 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-C3-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V834 |
| V10 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-B2-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V414 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）

- 口径说明（R05-002-cross-wiring-porting-tls）：适用 STM32F1 ↔ ATmega328P，主题「外接 AT 网关 SSL/TLS 配置（mbedTLS 由模组或服务器终止）」，域 TLS/DTLS/安全连接 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-003（同系列同表型）](./r05-cross-wiring-porting-003.md)
- [上一轮同类速查表 R04](./r04-cross-wiring-porting-002.md)
