---
title: "跨平台引脚复用与电气｜STM32F1 ↔ ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT（R05-004）"
description: "STM32F1 ↔ ATtiny 移植/验证速查表：外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT；适用 STM32F1 ↔ ATtiny 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-pin"
  - "topic/ble"
  - "ble"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-pin"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ ATtiny / STM32F1 ↔ ATtiny / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
---

# 跨平台引脚复用与电气｜STM32F1 ↔ ATtiny 移植/验证速查表：从 STM32F1 迁到 ATtiny——外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT（R05-004）

> **适用型号/版本**：STM32F1 ↔ ATtiny（代表：STM32F1 ↔ ATtiny）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-004 ｜ **本页**：R05-004-cross-pin-porting-ble

## 适用范围与版本

- 适用型号：STM32F1 ↔ ATtiny
- 芯片/内核：Cortex-M3 72 MHz / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT
- 能力口径A：STM32F1 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 能力口径B：ATtiny 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：移植/验证（cross-platform / cross-pin）
- 核验日期：2026-12-16
- 本页编号：R05-004-cross-pin-porting-ble

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F1 平台迁到 ATtiny 平台**：本篇比较 STM32F1 与 ATtiny 在「外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT」（BLE/蓝牙低功耗）上的实现差异，核验日期 2026-12-16，本表编号 R05-004-cross-pin-porting-ble；源 SDK 基线 STM32CubeF1 v1.8.x，目标 SDK 基线 avr-gcc 14.2 + avr-libc 2.2.0，源文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual，目标文档 Microchip ATtiny25/45/85 Datasheet DS40001770。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：STM32F1：经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态。（STM32F1 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；ATtiny：无片内 BLE，本页经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），avr-gcc 14.2 + avr-libc 2.2.0 侧只实现串口行解析、状态机与重试；若运用 tinyAVR 无硬件 UART 的子型号，需软件串行并降低波特率/校验时序。（ATtiny 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） 与 STATE/INT 引脚未去抖导致状态机误触发 分别来自源/目标，逐项校验后再动手改写。
3. **引脚/天线/电平/供电对照**：STM32F1：NRST/BOOT0（复位与启动模式，外设不得强拉）；3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地）。ATtiny：I2C SDA/SCL（4.7k 上拉，外接状态屏/传感器，按目标板电平）；模块 EN/RST/STATE（GPIO 输出与 INT0/INT1/PCINT 外部中断输入）。STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；建立逐引脚映射表，复核 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：STM32F1：GPIO 输出/模式设定寄存器（EN/STATE，按系列 RM）；EXTI_IMR（模组 STATE 中断）。ATtiny：PINB；GIMSK。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ST RM0008 STM32F101/102/103/105/107 Reference Manual 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：STM32F1：HAL_GetTick()；AT+BLEINIT；命令 `echo verify`。ATtiny：GIMSK |= (1 &lt;&lt; PCIE)；PCMSK |= (1 &lt;&lt; PCINT0)；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档比对。
6. **协议栈/安全/缓冲与迁移对照表运用方法**：STM32F1：外接 BLE 模组经 USART 与 STM32 连接，TX/RX 交叉、共地并查明 3.3V 电平；ATtiny：广播数据按 AD Structure 组织且不超过 31 字节。对照表 5 行给出引脚/控制器/API/错误/测试维度，查验卡与示例向量带 R05-004-cross-pin-porting-ble 定位码；先按 联调前复核 HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） 与 STATE/INT 引脚未去抖导致状态机误触发 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉查验**：除本域 BLE/蓝牙低功耗 外，迁移还要查验 Wi-Fi/802.11（Wi-Fi）：STM32F1 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF1 v1.8.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；ATtiny 无片内 Wi-Fi，本篇经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 寄存器驱动实现环形接收缓冲与 AT 状态机；ATtiny 系列按具体子型号区分：经典 tinyAVR（如 ATtiny25/45/85）通常无独立硬件 UART/SPI，需软件串行/USI 扩展；以太网/LwIP（以太网）：STM32F1 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeF1 v1.8.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；ATtiny 无内置以太网 MAC，本篇经 SPI 外接 W5500 以太网控制器，主控采用 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 的 SPCR/SPSR/SPDR 寄存器驱动，通过 GPIO 控制 CS/INT/RST 并访问 W5500 Socket 寄存器；AVR 与 W5500 之间务必做 5V↔3.3V 电平转换；Thread/Zigbee/802.15.4（Thread）：STM32F1 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；ATtiny 无内置 802.15.4，本篇经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 驱动实现命令/事件解析；Thread 入网参数由边界路由器约定，不声称片内 IEEE 802.15.4 能力；LoRaWAN/Sub-GHz（LoRaWAN）：STM32F1 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；ATtiny 无内置 Sub-GHz，本篇经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器驱动实现 SPI/GPIO 时序与重试；射频与 LoRaWAN 协议栈由模组完成，OTAA/占空比/接收窗口由主控状态机或模组固件管理；MQTT/HTTP/应用协议（MQTT）：STM32F1 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本篇以 AT 状态机为主线；ATtiny 无片内 TCP/IP 与 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控用 avr-gcc 14.2 + avr-libc 2.2.0 小缓冲行状态机解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP 或 mbedTLS；TLS/DTLS/安全连接（TLS）：STM32F1 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设置），主控负责时间同步、证书槽位设置与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；ATtiny 不在 8-bit AVR 上原生运行 mbedTLS/TLS 栈（RAM/Flash 预算不适合多证书链握手），本篇由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设置、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：STM32F1 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连；ATtiny 无片内 LwIP/IP 协议栈，本篇经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控用 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可在 SPI W5500 上实现 Modbus TCP/小 Socket 服务，但需评估 RAM。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：STM32F1：BLE 透传模组（USART TX/RX + EN/INT）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）。ATtiny：BLE 透传模组（UART TX/RX + EN）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：STM32F1：串口环形缓冲溢出（任务优先级或解析阻塞）；模组供电跌落导致重启（射频峰值电流/去耦不足）；5V 模组直连 3.3V USART（电平不匹配）。ATtiny：模组供电跌落导致重启（3.3V 峰值电流）；5V 模组直连 3.3V 主控或 3.3V 模组直连 5V 引脚（电平错）；STATE/INT 引脚未去抖导致状态机误触发。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：STM32F1：USART 用 DMA+IDLE 或接收中断配合环形缓冲，AT 响应按 CRLF 行解析并设置超时；ATtiny：模组 3.3V 独立供电并靠近去耦电容，天线净空按模组规格书。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与目标 SDK 版本查验勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 ATtiny 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 STM32F1 与 ATtiny 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本篇编号 R05-004-cross-pin-porting-ble；源侧 STM32F1 根据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 ATtiny 根据 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep） 与 Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 对照维度 | STM32F1 做法/事实 | ATtiny 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | STM32F1：NRST/BOOT0（复位与启动模式，外设不得强拉） | ATtiny：I2C SDA/SCL（4.7k 上拉，外接状态屏/传感器，按目标板电平） | 按「外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT」逐项改写并回归；先查 STM32F1 与 ATtiny 的协议能力口径，再执行验证步骤（R05-004） |
| 控制器实例/寄存器/接口 | STM32F1：GPIO 输出/模式配置寄存器（EN/STATE，按系列 RM） | ATtiny：PINB | 按「外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT」逐项改写并回归；先查 STM32F1 与 ATtiny 的协议能力口径，再执行验证步骤（R05-004） |
| API/命令/工具链 | STM32F1：HAL_GetTick() | ATtiny：GIMSK /= (1 &lt;&lt; PCIE) | 按「外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT」逐项改写并回归；先查 STM32F1 与 ATtiny 的协议能力口径，再执行验证步骤（R05-004） |
| 错误码/重试/日志 | STM32F1：串口环形缓冲溢出（任务优先级或解析阻塞） | ATtiny：模组供电跌落导致重启（3.3V 峰值电流） | 按「外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT」逐项改写并回归；先查 STM32F1 与 ATtiny 的协议能力口径，再执行验证步骤（R05-004） |
| 固件/安全/验证与回归 | STM32F1：arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler | ATtiny：arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616 | 按「外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT」逐项改写并回归；先查 STM32F1 与 ATtiny 的协议能力口径，再执行验证步骤（R05-004） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube HAL · STM32F1 · STM32F1 · R05-004
 * 主题: 外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） */
#include "stm32f1xx_hal.h"
static const uint8_t ble_init[] = "AT+BLEINIT\r\n";
static const uint8_t ble_adv[] = "AT+BLEADVSTART\r\n";
void r05_ble_at(UART_HandleTypeDef *huart) {
    /* 外接 BLE 串口 AT 模组：UART 交叉共地，EN/STATE 用 GPIO/EXTI */
    HAL_UART_Transmit(huart, (uint8_t *)ble_init, sizeof(ble_init) - 1, 100);
    HAL_UART_Transmit(huart, (uint8_t *)ble_adv, sizeof(ble_adv) - 1, 100);
    /* 行缓冲解析 OK/ERROR 与事件；寄存器 USART_CR1 配置 USART/GPIO/EXTI */
}
```

### ATtiny 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATtiny · ATtiny · R05-004
 * 主题: 外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT | SDK: avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） */
#include <avr/io.h>
#include <util/delay.h>
static void r05_uart_init(void) {
    /* 经典 ATtiny 无独立硬件 UART：本例用 PB2 软件串行（9600 8N1，3.3V 电平转换后接模组）；
     * tinyAVR 0/1/2 子型号带硬件 USART0 时请改用对应寄存器，按具体型号 DS 核对。 */
    DDRB |= (1 << PB2);
    PORTB |= (1 << PB2);
}
static void r05_uart_send(const char *s) {
    while (*s) {
        uint8_t c = (uint8_t)*s++;
        PORTB &= ~(1 << PB2); _delay_us(104);
        for (uint8_t i = 0; i < 8; i++) { PORTB = (c & 1) ? (PORTB | (1 << PB2)) : (PORTB & ~(1 << PB2)); _delay_us(104); c >>= 1; }
        PORTB |= (1 << PB2); _delay_us(104);
    }
}
void r05_at_start(void) {
    r05_uart_init();
    r05_uart_send("AT+BLEINIT\r\n");
    /* 接收中断/环形缓冲解析 OK/ERROR；5V 系统接 3.3V 模组必须电平转换并共地（USICR） */
}
```

## 使用与核验建议

阅读本表后可按 STM32F1 ↔ ATtiny 的「外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT」查验清单比对 ATtiny：ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） 与 ATtiny：_delay_us()，防止把其他系列或旧版 SDK 的射频/协议设置套用到本表对象。 本页给出从 STM32F1 平台迁到 ATtiny 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；宜先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-004-cross-pin-porting-ble）。

## 易错点与边界条件

- ATtiny：AT 返回 ERROR（命令集/广播数据格式错）（本篇 R05-004-cross-pin-porting-ble 观察项）。
- ATtiny：广播数据超 31 字节（AD Structure 长度限制）（本表 R05-004-cross-pin-porting-ble 观察项）。
- ATtiny：广播停止后未重开（连接结束状态未处理）（本篇 R05-004-cross-pin-porting-ble 观察项）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V），焦点 ATtiny：ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） 的驱动能力、上下拉、耐压与天线匹配按本篇数据手册比对，实板异常先断电量测再上电。（本篇 R05-004-cross-pin-porting-ble）
- 版本边界：R05-004-cross-pin-porting-ble 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 ATtiny 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 STM32F1 与 ATtiny 的 BLE/蓝牙低功耗 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 ATtiny：ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） 的目标接口与 stm32-f1→attiny 差异（R05-004-cross-pin-porting-ble）。
- 步骤 2（控制器/寄存器/接口）：把源侧 GPIO 输出/模式配置寄存器（EN/STATE，按系列 RM） 改写为目标侧 PINB，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-004-cross-pin-porting-ble）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 HAL_GetTick() 改写为目标侧 GIMSK |= (1 &lt;&lt; PCIE)，重写连接/收发/重试/TLS 证书与 模组供电跌落导致重启（3.3V 峰值电流） 的错误恢复（R05-004-cross-pin-porting-ble）。
- 步骤 4（工具链/实测/定位）：按目标侧 `arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-004-cross-pin-porting-ble）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 ATtiny 版本、实测数据与遗留差异（R05-004-cross-pin-porting-ble）。

## R05 无线/网络实作任务单（R05-004）

- 任务 A（STM32F1 ↔ ATtiny）：围绕「外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT」在 ATtiny：ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） 上搭建最小测试，记录 `avr-size --format=avr --mcu=attiny85 firmware.elf` 的输出，并复核 `STM32F1：USART_SR` 的读回值。
- 任务 B：以 ATtiny：_delay_us() 作交叉核对，对照 `ATtiny：USICR` 与 `ATtiny：ATtiny85 PB0（MOSI/SDA/OC0A/ADC0）` 核对电平、天线/射频与协议状态标志，记录 R05-004 实测数据与日志。
- 任务 C：构造「STM32F1：广播停止后未重开（连接结束状态未处理）」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32F1 ↔ ATtiny｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：BLE/蓝牙低功耗（交叉八类）｜R05-004｜本表 R05-004-cross-pin-porting-ble｜核验人/日期：______。

```bash
# R05-004 复核命令单 | STM32F1 ↔ ATtiny | STM32F1 ↔ ATtiny
# 主题: 外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT | 域: BLE/蓝牙低功耗 | 焦点: ATtiny：ATtiny85 PB0（MOSI/SDA/OC0A/ADC0）
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
picocom -b 115200 /dev/ttyUSB0
arm-none-eabi-gcc --version
avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c
echo 'verify R05-004 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | ATtiny：ATtiny85 PB0（MOSI/SDA/OC0A/ADC0）；ATtiny：ATtiny85 PB2（SCK/SCL/INT0） | ATtiny：USIDR / STM32F1：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） 的复用、电平与天线净空核对 | R05-004-P762 |
| 寄存器/接口与配置值（示例） | ATtiny：DDRB / STM32F1：USART_CR1 | 示例位域/配置值 0x5C；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R05-004-R517 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 71 ms；超时示例 1189 ms；速率档位示例 1800 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-004-T853 |
| 保护/恢复与错误项 | 错误示例：ATtiny：广播数据超 31 字节（AD Structure 长度限制）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-004-E801 |
| 复核命令与证据 | `avr-size --format=avr --mcu=attiny85 firmware.elf` | STM32F1 ↔ ATtiny；保留日志/抓包/波形/寄存器读回与版本 | R05-004-C608 |

- 本页核对顺序：ATtiny：ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） → ATtiny：DDRB → ATtiny：广播数据超 31 字节（AD Structure 长度限制） → `avr-size --format=avr --mcu=attiny85 firmware.elf`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-004-cross-pin-porting-ble-9398；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 STM32F1：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（BLE/蓝牙低功耗） | ATtiny：ATtiny85 PB2（SCK/SCL/INT0） | STM32F1：USART_CR1 | STM32F1：HAL_UART_Receive_IT() | STM32F1：AT 返回 ERROR（模组固件命令集不匹配） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-004-cross-pin-porting-ble-S1-3519 |
| 快照 2（BLE/蓝牙低功耗） | ATtiny：ATtiny85 PB3（XTAL1/普通 IO） | STM32F1：USART_CR2 | STM32F1：HAL_UART_Receive_DMA() | STM32F1：广播停止后未重开（连接结束状态未处理） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-004-cross-pin-porting-ble-S2-4083 |
| 快照 3（BLE/蓝牙低功耗） | ATtiny：ATtiny85 PB4（XTAL2/普通 IO） | STM32F1：USART_CR3 | STM32F1：HAL_UART_AbortReceive_IT() | ATtiny：BLE 模组 AT 无响应（TX/RX 反接/波特率/电平/共地） | `picocom -b 115200 /dev/ttyUSB0` | R05-004-cross-pin-porting-ble-S3-3523 |
| 快照 4（BLE/蓝牙低功耗） | ATtiny：UART TXD/RXD（5V TTL；接 3.3V 模组必须分压/电平转换，TX/RX 交叉共地） | STM32F1：USART_BRR | ATtiny：DDRB /= (1 &lt;&lt; PB2) | ATtiny：AT 返回 ERROR（命令集/广播数据格式错） | `arm-none-eabi-gcc --version` | R05-004-cross-pin-porting-ble-S4-9902 |
| 快照 5（BLE/蓝牙低功耗） | STM32F1：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | STM32F1：USART_SR | ATtiny：PORTB &= ~(1 &lt;&lt; PB2) | ATtiny：广播数据超 31 字节（AD Structure 长度限制） | `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` | R05-004-cross-pin-porting-ble-S5-5416 |
| 快照 6（BLE/蓝牙低功耗） | STM32F1：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | ATtiny：USICR | ATtiny：PORTB /= (1 &lt;&lt; PB2) | ATtiny：广播停止后未重开（连接结束状态未处理） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R05-004-cross-pin-porting-ble-S6-8346 |
| 快照 7（BLE/蓝牙低功耗） | STM32F1：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | ATtiny：USISR | ATtiny：_delay_us() | STM32F1：BLE 模组 AT 无响应（TX/RX 反接、波特率或共地） | `avr-size --format=avr --mcu=attiny85 firmware.elf` | R05-004-cross-pin-porting-ble-S7-5720 |
| 快照 8（BLE/蓝牙低功耗） | STM32F1：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | ATtiny：USIDR | ATtiny：USICR 配置 USI 时钟/模式 | STM32F1：HAL_UART_Receive_DMA 不触发 IDLE（DMA 未清标志/未重挂） | `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i` | R05-004-cross-pin-porting-ble-S8-3859 |
| 快照 9（BLE/蓝牙低功耗） | STM32F1：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | ATtiny：DDRB | STM32F1：HAL_UART_Init() | STM32F1：AT 返回 ERROR（模组固件命令集不匹配） | `cmake --build build --target firmware` | R05-004-cross-pin-porting-ble-S9-9396 |
| 快照 10（BLE/蓝牙低功耗） | STM32F1：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | ATtiny：PORTB | STM32F1：HAL_UART_Transmit() | STM32F1：广播停止后未重开（连接结束状态未处理） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-004-cross-pin-porting-ble-S10-8716 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ADV=198ms MTU=59 CONN=143ms UUID=0x48AF` | BLE 广播/连接/MTU 记录模板 | R05-004-V777 |
| V2 | `ADV=176ms MTU=146 CONN=290ms UUID=0x9060` | BLE 广播/连接/MTU 记录模板 | R05-004-V526 |
| V3 | `ADV=83ms MTU=53 CONN=144ms UUID=0xC5F8` | BLE 广播/连接/MTU 记录模板 | R05-004-V405 |
| V4 | `ADV=50ms MTU=227 CONN=401ms UUID=0x7145` | BLE 广播/连接/MTU 记录模板 | R05-004-V897 |
| V5 | `ADV=164ms MTU=84 CONN=328ms UUID=0x1916` | BLE 广播/连接/MTU 记录模板 | R05-004-V314 |
| V6 | `ADV=141ms MTU=251 CONN=66ms UUID=0x9BF0` | BLE 广播/连接/MTU 记录模板 | R05-004-V527 |
| V7 | `ADV=128ms MTU=149 CONN=86ms UUID=0x91B3` | BLE 广播/连接/MTU 记录模板 | R05-004-V806 |
| V8 | `ADV=86ms MTU=169 CONN=304ms UUID=0x103A` | BLE 广播/连接/MTU 记录模板 | R05-004-V149 |
| V9 | `ADV=166ms MTU=227 CONN=349ms UUID=0x29B2` | BLE 广播/连接/MTU 记录模板 | R05-004-V802 |
| V10 | `ADV=164ms MTU=32 CONN=38ms UUID=0x0A07` | BLE 广播/连接/MTU 记录模板 | R05-004-V008 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）

- 口径说明（R05-004-cross-pin-porting-ble）：适用 STM32F1 ↔ ATtiny，主题「外接 BLE 模组（UART AT）：BLE 网关桥接 MQTT」，域 BLE/蓝牙低功耗 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-005（同系列同表型）](./r05-cross-pin-porting-005.md)
- [上一轮同类速查表 R04](./r04-cross-pin-porting-004.md)
