---
title: "ATmega328P 移植/验证速查表：从 其他 AVR 迁到 ATmega328P——外接 AT 网关：防火墙 nftables/iptables（其他 AVR → ATmega328P · R05-003）"
description: "ATmega328P 移植/验证速查表：外接 AT 网关：防火墙 nftables/iptables；适用 ATmega328P-AU（TQFP-32） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/atmega328p"
  - "topic/network"
  - "network"
  - "round/r05"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "atmega328p"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / ATmega328P-AU（TQFP-32） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061"
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
---

# ATmega328P 移植/验证速查表：从 其他 AVR 迁到 ATmega328P——外接 AT 网关：防火墙 nftables/iptables（其他 AVR → ATmega328P · R05-003）

> **适用型号/版本**：ATmega328P（代表：ATmega328P-AU（TQFP-32））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-atmega328p-porting-network

## 适用范围与版本

- 适用型号：ATmega328P-AU（TQFP-32）
- 芯片/内核：8-bit AVR（经典 megaAVR 与 megaAVR 0-series） / 8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TCP/UDP/IP/网络调试：外接 AT 网关：防火墙 nftables/iptables
- 源平台口径：其他 AVR 的 TCP/UDP/IP/网络调试 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。
- 目标平台口径：ATmega328P 的 TCP/UDP/IP/网络调试 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。
- 表型/平台组：移植/验证（avr / atmega328p）
- 核验日期：2026-12-16
- 本页编号：R05-003-atmega328p-porting-network

## 12 个核心要点

1. **迁移范围与版本基线｜从 其他 AVR 平台迁到 ATmega328P 平台**：本页比较 其他 AVR 与 ATmega328P 在「外接 AT 网关：防火墙 nftables/iptables」（TCP/UDP/IP/网络调试）上的实现差异，核验日期 2026-12-16，本表编号 R05-003-atmega328p-porting-network；源 SDK 基线 avr-gcc 14.2 + avr-libc 2.2.0，目标 SDK 基线 avr-gcc 14.2 + avr-libc 2.2.0，源文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183，目标文档 Microchip ATmega328P Datasheet DS40002061。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：其他 AVR：无片内 LwIP/IP 协议栈，本篇经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控用 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可在 SPI W5500 上实现 Modbus TCP/小 Socket 服务，但需评估 RAM。（其他 AVR 的 TCP/UDP/IP/网络调试 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。）；ATmega328P：） 无片内 LwIP/IP 协议栈，本篇经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控用 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可在 SPI W5500 上实现 Modbus TCP/小 Socket 服务，但需评估 RAM。（ATmega328P 的 TCP/UDP/IP/网络调试 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 SPCR 与 心跳超时未重连（NAT 老化） 分别来自源/目标，逐项校验后再动手改写。
3. **引脚/天线/电平/供电对照**：其他 AVR：ATmega1284P PD0–PD7（UART/GPIO）；ATmega4809 PB0–PB5（UART/SPI/PWM）。ATmega328P：D2（PD2/INT0）；D3（PD3/INT1/OC2B/PWM）。其他 AVR：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；建立逐引脚映射表，比对 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：其他 AVR：EIMSK；SMCR。ATmega328P：EIMSK；SMCR。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：其他 AVR：UCSR0B |= (1 &lt;&lt; RXCIE0)；UBRR0L = 8；命令 `echo verify`。ATmega328P：UCSR0B |= (1 &lt;&lt; RXCIE0)；UBRR0L = 8；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设定与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档比对。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：其他 AVR：命令队列一次只发一条并等待 OK/ERROR，超时重试，长连接加 Keepalive/应用心跳；ATmega328P：命令队列一次只发一条并等待 OK/ERROR，超时重试，长连接加 Keepalive/应用心跳。对照表 5 行给出引脚/控制器/API/错误/测试维度，比对卡与示例向量带 R05-003-atmega328p-porting-network 定位码；先按 设置前查验 SPCR 与 心跳超时未重连（NAT 老化） 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉比对**：除本域 TCP/UDP/IP/网络调试 外，迁移还要比对 Wi-Fi/802.11（Wi-Fi）：其他 AVR 无片内 Wi-Fi，本页经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 寄存器驱动实现环形接收缓冲与 AT 状态机；其他 AVR（经典 megaAVR 与 megaAVR 0-series 等）按具体型号比对 UART/SPI/TWI 数量与寄存器命名；ATmega328P ） 无片内 Wi-Fi，本页经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 寄存器驱动实现环形接收缓冲与 AT 状态机；ATmega328P 有 1 个硬件 USART、SPI 与 TWI，无片内无线/以太网；BLE/蓝牙低功耗（BLE）：其他 AVR 无片内 BLE，本页经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），avr-gcc 14.2 + avr-libc 2.2.0 侧只实现串口行解析、状态机与重试；若采用 tinyAVR 无硬件 UART 的子型号，需软件串行并降低波特率/校验时序；ATmega328P ） 无片内 BLE，本页经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），avr-gcc 14.2 + avr-libc 2.2.0 侧只实现串口行解析、状态机与重试；若采用 tinyAVR 无硬件 UART 的子型号，需软件串行并降低波特率/校验时序；以太网/LwIP（以太网）：其他 AVR 无内置以太网 MAC，本页经 SPI 外接 W5500 以太网控制器，主控采用 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 的 SPCR/SPSR/SPDR 寄存器驱动，通过 GPIO 控制 CS/INT/RST 并访问 W5500 Socket 寄存器；AVR 与 W5500 之间务必做 5V↔3.3V 电平转换；ATmega328P ） 无内置以太网 MAC，本页经 SPI 外接 W5500 以太网控制器，主控采用 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 的 SPCR/SPSR/SPDR 寄存器驱动，通过 GPIO 控制 CS/INT/RST 并访问 W5500 Socket 寄存器；AVR 与 W5500 之间务必做 5V↔3.3V 电平转换；Thread/Zigbee/802.15.4（Thread）：其他 AVR 无内置 802.15.4，本页经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 驱动实现命令/事件解析；Thread 入网参数由边界路由器约定，不声称片内 IEEE 802.15.4 能力；ATmega328P ） 无内置 802.15.4，本页经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 驱动实现命令/事件解析；Thread 入网参数由边界路由器约定，不声称片内 IEEE 802.15.4 能力；LoRaWAN/Sub-GHz（LoRaWAN）：其他 AVR 无内置 Sub-GHz，本页经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器驱动实现 SPI/GPIO 时序与重试；射频与 LoRaWAN 协议栈由模组完成，OTAA/占空比/接收窗口由主控状态机或模组固件管理；ATmega328P ） 无内置 Sub-GHz，本页经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器驱动实现 SPI/GPIO 时序与重试；射频与 LoRaWAN 协议栈由模组完成，OTAA/占空比/接收窗口由主控状态机或模组固件管理；MQTT/HTTP/应用协议（MQTT）：其他 AVR 无片内 TCP/IP 与 MQTT 协议栈，本页经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控用 avr-gcc 14.2 + avr-libc 2.2.0 小缓冲行状态机解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP 或 mbedTLS；ATmega328P ） 无片内 TCP/IP 与 MQTT 协议栈，本页经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控用 avr-gcc 14.2 + avr-libc 2.2.0 小缓冲行状态机解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP 或 mbedTLS；TLS/DTLS/安全连接（TLS）：其他 AVR 不在 8-bit AVR 上原生运行 mbedTLS/TLS 栈（RAM/Flash 预算不适合多证书链握手），本页由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设定、主机名校验参数与握手失败重试；ATmega328P ） 不在 8-bit AVR 上原生运行 mbedTLS/TLS 栈（RAM/Flash 预算不适合多证书链握手），本页由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设定、主机名校验参数与握手失败重试。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：其他 AVR：SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；5V/3.3V LDO 与电平转换板（独立供电共地）。ATmega328P：SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；5V/3.3V LDO 与电平转换板（独立供电共地）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：其他 AVR：AT+CIPSTART ERROR（连接数满/端口错/网络未就绪）；AT+CIPSEND ERROR（长度超限/未连接）；+IPD 长度解析错导致数据错位。ATmega328P：AT+CIPSTART ERROR（连接数满/端口错/网络未就绪）；AT+CIPSEND ERROR（长度超限/未连接）；+IPD 长度解析错导致数据错位。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已复验最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：其他 AVR：RAM 小则限制并发连接与 payload，必要时改用 W5500 分担协议栈；ATmega328P：RAM 小则限制并发连接与 payload，必要时改用 W5500 分担协议栈。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 与目标 SDK 版本查验勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 ATmega328P 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 其他 AVR 与 ATmega328P 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-003-atmega328p-porting-network；源侧 其他 AVR 依据 Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061 与 Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183，目标侧 ATmega328P 依据 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep） 与 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | 其他 AVR 做法/寄存器/API | ATmega328P 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | 其他 AVR：ATmega1284P PD0–PD7（UART/GPIO） | ATmega328P：D2（PD2/INT0） | 按「外接 AT 网关：防火墙 nftables/iptables」逐项改写并回归；先查 其他 AVR 与 ATmega328P 的协议能力口径，再执行验证步骤（R05-003） |
| 控制器实例/寄存器/接口 | 其他 AVR：EIMSK | ATmega328P：EIMSK | 按「外接 AT 网关：防火墙 nftables/iptables」逐项改写并回归；先查 其他 AVR 与 ATmega328P 的协议能力口径，再执行验证步骤（R05-003） |
| API/命令/工具链 | 其他 AVR：UCSR0B /= (1 &lt;&lt; RXCIE0) | ATmega328P：UCSR0B /= (1 &lt;&lt; RXCIE0) | 按「外接 AT 网关：防火墙 nftables/iptables」逐项改写并回归；先查 其他 AVR 与 ATmega328P 的协议能力口径，再执行验证步骤（R05-003） |
| 错误码/重试/日志 | 其他 AVR：AT+CIPSTART ERROR（连接数满/端口错/网络未就绪） | ATmega328P：AT+CIPSTART ERROR（连接数满/端口错/网络未就绪） | 按「外接 AT 网关：防火墙 nftables/iptables」逐项改写并回归；先查 其他 AVR 与 ATmega328P 的协议能力口径，再执行验证步骤（R05-003） |
| 固件/安全/验证与回归 | 其他 AVR：avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c | ATmega328P：avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c | 按「外接 AT 网关：防火墙 nftables/iptables」逐项改写并回归；先查 其他 AVR 与 ATmega328P 的协议能力口径，再执行验证步骤（R05-003） |

## 命令 / 代码片段

### 其他 AVR 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · 其他 AVR · 其他 AVR · R05-003
 * 主题: 外接 AT 网关：防火墙 nftables/iptables | SDK: avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） */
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
    r05_uart_send("AT+CIPSTART=0,\"TCP\",\"broker.local\",1883\r\n");
    /* 接收中断/环形缓冲解析 OK/ERROR；5V 系统接 3.3V 模组必须电平转换并共地（UDR0） */
}
```

### ATmega328P 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · ATmega328P-AU（TQFP-32） · R05-003
 * 主题: 外接 AT 网关：防火墙 nftables/iptables | SDK: avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO */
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
    r05_uart_send("AT+CIPSTART=0,\"TCP\",\"broker.local\",1883\r\n");
    /* 接收中断/环形缓冲解析 OK/ERROR；5V 系统接 3.3V 模组必须电平转换并共地（UDR0） */
}
```

## 使用与核验建议

围绕 ATmega328P 的「外接 AT 网关：防火墙 nftables/iptables」，先在实板或仿真中测试 SPCR，再对照 心跳超时未重连（NAT 老化） 与下方表格完成无线/网络链路复核。 本篇给出从 其他 AVR 平台迁到 ATmega328P 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-003-atmega328p-porting-network）。

## 易错点与边界条件

- AT+CIPSTART ERROR（连接数满/端口错/网络未就绪）（本篇 R05-003-atmega328p-porting-network 观察项）。
- AT+CIPSEND ERROR（长度超限/未连接）（本篇 R05-003-atmega328p-porting-network 观察项）。
- +IPD 长度解析错导致数据错位（本篇 R05-003-atmega328p-porting-network 观察项）。
- 电气与射频边界：其他 AVR：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「外接 AT 网关：防火墙 nftables/iptables」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R05-003-atmega328p-porting-network）
- 版本边界：R05-003-atmega328p-porting-network 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 其他 AVR 平台迁到 ATmega328P 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 其他 AVR 与 ATmega328P 的 TCP/UDP/IP/网络调试 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 SPCR 的目标接口与 avr-other→atmega328p 差异（R05-003-atmega328p-porting-network）。
- 步骤 2（控制器/寄存器/接口）：把源侧 EIMSK 改写为目标侧 EIMSK，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-003-atmega328p-porting-network）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 UCSR0B |= (1 &lt;&lt; RXCIE0) 改写为目标侧 UCSR0B |= (1 &lt;&lt; RXCIE0)，重写连接/收发/重试/TLS 证书与 AT+CIPSTART ERROR（连接数满/端口错/网络未就绪） 的错误恢复（R05-003-atmega328p-porting-network）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-003-atmega328p-porting-network）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 ATmega328P 版本、实测数据与遗留差异（R05-003-atmega328p-porting-network）。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（ATmega328P-AU（TQFP-32））：围绕「外接 AT 网关：防火墙 nftables/iptables」在 SPCR 上搭建最小测试，记录 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 的输出，并比对 `UCSR0B` 的读回值。
- 任务 B：以 心跳超时未重连（NAT 老化） 作交叉核对，对照 `UCSR0C` 与 `I2C SDA/SCL（4.7k 上拉，外接状态屏/传感器，按目标板电平）` 核对电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「UART 环形缓冲溢出（AVR RAM 太小/处理过慢）」边界场景，按本表定位步骤排查并用 `avr-size --format=avr --mcu=atmega328p firmware.elf` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ATmega328P-AU（TQFP-32）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183｜主题：TCP/UDP/IP/网络调试（交叉八类）｜R05-003｜本篇 R05-003-atmega328p-porting-network｜核验人/日期：______。

```bash
# R05-003 复核命令单 | ATmega328P | ATmega328P-AU（TQFP-32）
# 主题: 外接 AT 网关：防火墙 nftables/iptables | 域: TCP/UDP/IP/网络调试 | 焦点: SPCR
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
arduino-cli compile --fqbn arduino:avr:uno
avr-objdump -d firmware.elf | grep -A15 __vector_1
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | UART TXD/RXD（5V TTL；接 3.3V 模组必须分压/电平转换，TX/RX 交叉共地）；I2C SDA/SCL（4.7k 上拉，外接状态屏/传感器，按目标板电平） | EIMSK / D2（PD2/INT0） 的复用、电平与天线净空核对 | R05-003-P923 |
| 寄存器/接口与配置值（示例） | EIMSK / MCUCR | 示例位域/配置值 0x11；按 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183 读回 | R05-003-R593 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 67 ms；超时示例 663 ms；速率档位示例 750 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T083 |
| 保护/恢复与错误项 | 错误示例：AT+CIPSEND ERROR（长度超限/未连接）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E410 |
| 复核命令与证据 | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | ATmega328P-AU（TQFP-32）；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C187 |

- 本页核对顺序：UART TXD/RXD（5V TTL；接 3.3V 模组必须分压/电平转换，TX/RX 交叉共地） → EIMSK → AT+CIPSEND ERROR（长度超限/未连接） → `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-atmega328p-porting-network-3874；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 D2（PD2/INT0）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TCP/UDP/IP/网络调试） | UART TXD/RXD（5V TTL；接 3.3V 模组必须分压/电平转换，TX/RX 交叉共地） | USART_UDRE_vect | UCSR0B /= (1 &lt;&lt; RXEN0) / (1 &lt;&lt; TXEN0) | 心跳超时未重连（NAT 老化） | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | R05-003-atmega328p-porting-network-S1-0128 |
| 快照 2（TCP/UDP/IP/网络调试） | SPI SCK/MISO/MOSI/CS（接 W5500/SX1262，独立片选，5V→3.3V 电平转换） | SPCR | UCSR0B /= (1 &lt;&lt; RXCIE0) | UART 环形缓冲溢出（AVR RAM 太小/处理过慢） | `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` | R05-003-atmega328p-porting-network-S2-8420 |
| 快照 3（TCP/UDP/IP/网络调试） | I2C SDA/SCL（4.7k 上拉，外接状态屏/传感器，按目标板电平） | SPSR | UBRR0L = 8 | 模组供电跌落或电平不匹配导致串口异常 | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R05-003-atmega328p-porting-network-S3-2358 |
| 快照 4（TCP/UDP/IP/网络调试） | 模块 EN/RST/STATE（GPIO 输出与 INT0/INT1/PCINT 外部中断输入） | SPDR | while (!(UCSR0A & (1 &lt;&lt; UDRE0))) | AT+CIPSTART ERROR（连接数满/端口错/网络未就绪） | `arduino-cli compile --fqbn arduino:avr:uno` | R05-003-atmega328p-porting-network-S4-7047 |
| 快照 5（TCP/UDP/IP/网络调试） | 5V→3.3V LDO 或电平转换板（模组独立供电共地，留 500 mA 峰值余量） | TWBR | UDR0 = c | AT+CIPSEND ERROR（长度超限/未连接） | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | R05-003-atmega328p-porting-network-S5-6383 |
| 快照 6（TCP/UDP/IP/网络调试） | ANT 天线净空与 50 Ω 匹配（模组板载天线/IPEX，远离金属与电源） | TWCR | ISR(USART_RX_vect) | +IPD 长度解析错导致数据错位 | `picocom -b 115200 /dev/ttyUSB0` | R05-003-atmega328p-porting-network-S6-6892 |
| 快照 7（TCP/UDP/IP/网络调试） | ISP 下载口 MOSI/MISO/SCK/RESET（6-pin/10-pin，按板卡原理图） | TWDR | SPCR /= (1 &lt;&lt; SPE) / (1 &lt;&lt; MSTR) | 多连接 ID 混用（CIPMUX/连接号不对应） | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R05-003-atmega328p-porting-network-S7-8167 |
| 快照 8（TCP/UDP/IP/网络调试） | 晶振/复位/电源去耦（100nF 靠近 VCC，复位 10k 上拉，按板卡原理图） | TWSR | SPDR = byte; while (!(SPSR & (1 &lt;&lt; SPIF))) | AT 应答超时（模组忙/串口中断阻塞） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R05-003-atmega328p-porting-network-S8-2985 |
| 快照 9（TCP/UDP/IP/网络调试） | USB-TTL 调试串口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 同时驱动） | EICRA | TWCR = (1 &lt;&lt; TWINT) / (1 &lt;&lt; TWEN) | 心跳超时未重连（NAT 老化） | `avr-size --format=avr --mcu=atmega328p firmware.elf` | R05-003-atmega328p-porting-network-S9-7490 |
| 快照 10（TCP/UDP/IP/网络调试） | D0/RX（PD0，串口下载占时勿用） | EIMSK | UCSR0B /= (1 &lt;&lt; RXEN0) / (1 &lt;&lt; TXEN0) | UART 环形缓冲溢出（AVR RAM 太小/处理过慢） | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | R05-003-atmega328p-porting-network-S10-4634 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RTT=117ms MSS=1035 RTO=1239ms LOSS=2% 0x33` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V745 |
| V2 | `RTT=140ms MSS=675 RTO=1247ms LOSS=0% 0xFE` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V321 |
| V3 | `RTT=140ms MSS=683 RTO=580ms LOSS=0% 0x1A` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V082 |
| V4 | `RTT=148ms MSS=916 RTO=1435ms LOSS=0% 0xD2` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V344 |
| V5 | `RTT=21ms MSS=871 RTO=290ms LOSS=0% 0xBB` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V621 |
| V6 | `RTT=156ms MSS=626 RTO=1250ms LOSS=4% 0x6A` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V546 |
| V7 | `RTT=91ms MSS=686 RTO=609ms LOSS=3% 0x29` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V658 |
| V8 | `RTT=151ms MSS=945 RTO=308ms LOSS=3% 0x79` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V321 |
| V9 | `RTT=50ms MSS=644 RTO=828ms LOSS=1% 0xF6` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V641 |
| V10 | `RTT=109ms MSS=1164 RTO=1376ms LOSS=1% 0x05` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V739 |

## 来源与口径

- Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061
- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）

- 口径说明（R05-003-atmega328p-porting-network）：适用 ATmega328P-AU（TQFP-32），主题「外接 AT 网关：防火墙 nftables/iptables」，域 TCP/UDP/IP/网络调试 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-004（同系列同表型）](./r05-atmega328p-porting-004.md)
- [上一轮同类速查表 R04](./r04-atmega328p-porting-003.md)
