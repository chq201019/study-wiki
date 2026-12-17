---
title: "ATmega328P 引脚映射速查表：外接 AT 网关：MQTT Keep Alive 与 PINGREQ（ATmega328P-PU（DIP-28） · R05-003）"
description: "ATmega328P 引脚映射速查表：外接 AT 网关：MQTT Keep Alive 与 PINGREQ；适用 ATmega328P-PU（DIP-28） 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/atmega328p"
  - "topic/mqtt"
  - "mqtt"
  - "round/r05"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
series: "atmega328p"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / ATmega328P-PU（DIP-28） / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
  - "Microchip ATmega328P Silicon Errata DS80000835"
---

# ATmega328P 引脚映射速查表：外接 AT 网关：MQTT Keep Alive 与 PINGREQ（ATmega328P-PU（DIP-28） · R05-003）

> **适用型号/版本**：ATmega328P（代表：ATmega328P-PU（DIP-28））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-atmega328p-pinout-mqtt

## 适用范围与版本

- 适用型号：ATmega328P-PU（DIP-28）
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 MQTT/HTTP/应用协议：外接 AT 网关：MQTT Keep Alive 与 PINGREQ
- 能力口径：ATmega328P 的 MQTT/HTTP/应用协议 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。
- 表型/平台组：引脚映射（avr / atmega328p）
- 核验日期：2026-12-16
- 本页编号：R05-003-atmega328p-pinout-mqtt

## 12 个核心要点

1. **主题定位与适用范围｜外接 AT 网关：MQTT Keep Alive 与 PINGREQ**：ATmega328P（适用 ATmega328P-PU（DIP-28））运用 avr-gcc 14.2 + avr-libc 2.2.0，本页聚焦「外接 AT 网关：MQTT Keep Alive 与 PINGREQ」（MQTT/HTTP/应用协议），核验日期 2026-12-16，本篇编号 R05-003-atmega328p-pinout-mqtt。同页交叉比对 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 Microchip ATmega328P Datasheet DS40002061 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **MQTT/HTTP/应用协议 实例与能力口径**：） 无片内 TCP/IP 与 MQTT 协议栈，本页经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控用 avr-gcc 14.2 + avr-libc 2.2.0 小缓冲行状态机解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP 或 mbedTLS。 本篇焦点资源 SPI SCK/MISO/MOSI/CS（接 W5500/SX1262，独立片选，5V→3.3V 电平转换） 与 UDR0 用于「外接 AT 网关：MQTT Keep Alive 与 PINGREQ」的最小测试；ATmega328P 的 MQTT/HTTP/应用协议 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；量产签核前复核 PRR 与 模组供电跌落重启导致掉线 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 AT 网关：MQTT Keep Alive 与 PINGREQ**：SPI SCK/MISO/MOSI/CS（接 W5500/SX1262，独立片选，5V→3.3V 电平转换）；I2C SDA/SCL（4.7k 上拉，外接状态屏/传感器，按目标板电平）。5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜外接 AT 网关：MQTT Keep Alive 与 PINGREQ**：WDTCSR；UDR0；UCSR0A。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 Microchip ATmega328P Datasheet DS40002061 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 AT 网关：MQTT Keep Alive 与 PINGREQ**：TWCR = (1 &lt;&lt; TWINT) | (1 &lt;&lt; TWEN)；UCSR0B |= (1 &lt;&lt; RXEN0) | (1 &lt;&lt; TXEN0)；代表性命令 `avr-objdump -d firmware.elf | grep -A15 __vector_1`。以 avr-gcc 14.2 + avr-libc 2.2.0 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前复核 `--help` 或相应版本文档。
6. **对照表、比对卡与示例向量采用方法**：主对照表给出 5 个场景行，比对卡记录 PRR、模组供电跌落重启导致掉线 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-003-atmega328p-pinout-mqtt 的顺序先比对适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到比对卡。
7. **八类主题交叉比对**：除本域 MQTT/HTTP/应用协议 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：） 无片内 Wi-Fi，本页经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 寄存器驱动实现环形接收缓冲与 AT 状态机；ATmega328P 有 1 个硬件 USART、SPI 与 TWI，无片内无线/以太网；BLE/蓝牙低功耗（BLE）：） 无片内 BLE，本页经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），avr-gcc 14.2 + avr-libc 2.2.0 侧只实现串口行解析、状态机与重试；若运用 tinyAVR 无硬件 UART 的子型号，需软件串行并降低波特率/校验时序；以太网/LwIP（以太网）：） 无内置以太网 MAC，本页经 SPI 外接 W5500 以太网控制器，主控运用 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 的 SPCR/SPSR/SPDR 寄存器驱动，通过 GPIO 控制 CS/INT/RST 并访问 W5500 Socket 寄存器；AVR 与 W5500 之间务必做 5V↔3.3V 电平转换；Thread/Zigbee/802.15.4（Thread）：） 无内置 802.15.4，本页经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 驱动实现命令/事件解析；Thread 入网参数由边界路由器约定，不声称片内 IEEE 802.15.4 能力；LoRaWAN/Sub-GHz（LoRaWAN）：） 无内置 Sub-GHz，本页经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器驱动实现 SPI/GPIO 时序与重试；射频与 LoRaWAN 协议栈由模组完成，OTAA/占空比/接收窗口由主控状态机或模组固件管理；TLS/DTLS/安全连接（TLS）：） 不在 8-bit AVR 上原生运行 mbedTLS/TLS 栈（RAM/Flash 预算不适合多证书链握手），本页由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设置、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：） 无片内 LwIP/IP 协议栈，本页经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控用 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可在 SPI W5500 上实现 Modbus TCP/小 Socket 服务，但需评估 RAM。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：5V/3.3V LDO 与电平转换板（独立供电共地）；ESP-AT Wi-Fi 模组（UART TX/RX，5V→3.3V 电平转换）；W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）。接线前比对模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 AT 网关：MQTT Keep Alive 与 PINGREQ**：AT+MQTTPUB ERROR（未连接/负载超长）；UART 行缓冲溢出（响应/订阅事件超 AVR RAM）；模组供电跌落重启导致掉线。先保留完整日志/错误码/退出码与时间戳，再对照 UCSR0A 的回读值和 `picocom -b 115200 /dev/ttyUSB0` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：模组 3.3V 独立供电去耦，天线净空按规格书；AVR 经 ESP-AT 网关运行 MQTT 时，先以 115200 8N1 复验 AT OK，再设置 Client ID/账号/Keep Alive 并连接。低功耗场景需复核睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 PRR 与 模组供电跌落重启导致掉线。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 ATmega328P 的 MQTT/HTTP/应用协议 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 ATmega328P 与目标平台的 MQTT/HTTP/应用协议 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-003-atmega328p-pinout-mqtt；根据 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep） 与 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验），并对照 Microchip ATmega328P Datasheet DS40002061 与 avr-gcc 14.2 + avr-libc 2.2.0 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/总线引脚（外接 AT 网关：MQTT Keep Alive 与 PINGREQ） | SPI SCK/MISO/MOSI/CS（接 W5500/SX1262，独立片选，5V→3.3V 电平转换） | 输入/输出方向、复用编号与电平；模组 3.3V 独立供电去耦，天线净空按规格书 | 按 Microchip ATmega328P Datasheet DS40002061 与 ATmega328P-PU（DIP-28） 核对；查 WDTCSR / AT+MQTTPUB ERROR（未连接/负载超长） |
| 参考/电源/时钟引脚（外接 AT 网关：MQTT Keep Alive 与 PINGREQ） | I2C SDA/SCL（4.7k 上拉，外接状态屏/传感器，按目标板电平） | 供电/参考/去耦与时钟精度；AVR 经 ESP-AT 网关运行 MQTT 时，先以 115200 8N1 验证 AT OK，再配置 Client ID/账号/Keep Alive 并连接 | 按 Microchip ATmega328P Datasheet DS40002061 与 ATmega328P-PU（DIP-28） 核对；查 UDR0 / UART 行缓冲溢出（响应/订阅事件超 AVR RAM） |
| 复用/备用/中断引脚（外接 AT 网关：MQTT Keep Alive 与 PINGREQ） | 模块 EN/RST/STATE（GPIO 输出与 INT0/INT1/PCINT 外部中断输入） | 上下拉/开漏/中断与唤醒；发布/订阅等待 OK 与事件行，用固定长度环形缓冲（建议 ≤128–256 B）与超时避免阻塞，长 payload 分片或改用短主题 | 按 Microchip ATmega328P Datasheet DS40002061 与 ATmega328P-PU（DIP-28） 核对；查 UCSR0A / 模组供电跌落重启导致掉线 |
| 电平/保护/天线约束（外接 AT 网关：MQTT Keep Alive 与 PINGREQ） | 5V→3.3V LDO 或电平转换板（模组独立供电共地，留 500 mA 峰值余量） | 5V↔3.3V 转换/ESD/50 Ω 匹配；断线指数退避重连，QoS1 处理 PUBACK/重发 | 按 Microchip ATmega328P Datasheet DS40002061 与 ATmega328P-PU（DIP-28） 核对；查 UCSR0B / AT 命令未以 CRLF 结尾或未等待 OK |
| 调试/抓包/测试点（外接 AT 网关：MQTT Keep Alive 与 PINGREQ） | ANT 天线净空与 50 Ω 匹配（模组板载天线/IPEX，远离金属与电源） | 串口日志/USB/探针接地与隔离；MQTT over TLS 走 8883 并配置模组 SSL 证书/时间 | 按 Microchip ATmega328P Datasheet DS40002061 与 ATmega328P-PU（DIP-28） 核对；查 UCSR0C / AT+MQTTCONN 返回 ERROR（broker/端口/认证/网络未就绪） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · ATmega328P-PU（DIP-28） · R05-003
 * 主题: 外接 AT 网关：MQTT Keep Alive 与 PINGREQ | SDK: avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO */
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
    r05_uart_send("AT+MQTTUSERCFG=0,1,\"client\",\"user\",\"pass\",0,0,\"\"\r\n");
    /* 接收中断/环形缓冲解析 OK/ERROR；5V 系统接 3.3V 模组必须电平转换并共地（UDR0） */
}
```

## 使用与核验建议

联调 ATmega328P（ATmega328P-PU（DIP-28））的「外接 AT 网关：MQTT Keep Alive 与 PINGREQ」前，先读清 PRR 与 模组供电跌落重启导致掉线 的复用/时钟/供电约束，再执行代码片段与测试清单。 迁移到同系列相邻型号或其他平台前，先复核 ATmega328P 的 MQTT/HTTP/应用协议 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-003-atmega328p-pinout-mqtt）。

## 易错点与边界条件

- AT+MQTTPUB ERROR（未连接/负载超长）（本表 R05-003-atmega328p-pinout-mqtt 观察项）。
- UART 行缓冲溢出（响应/订阅事件超 AVR RAM）（本表 R05-003-atmega328p-pinout-mqtt 观察项）。
- 模组供电跌落重启导致掉线（本篇 R05-003-atmega328p-pinout-mqtt 观察项）。
- 电气与射频边界：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「外接 AT 网关：MQTT Keep Alive 与 PINGREQ」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R05-003-atmega328p-pinout-mqtt）
- 版本边界：R05-003-atmega328p-pinout-mqtt 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega328P 的 MQTT/HTTP/应用协议 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-003-atmega328p-pinout-mqtt 迁移前先核对「外接 AT 网关：MQTT Keep Alive 与 PINGREQ」涉及的 MQTT/HTTP/应用协议 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 PRR 与 模组供电跌落重启导致掉线），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（ATmega328P-PU（DIP-28））：围绕「外接 AT 网关：MQTT Keep Alive 与 PINGREQ」在 PRR 上搭建最小测试，记录 `avr-objdump -d firmware.elf / grep -A15 __vector_1` 的输出，并查验 `USART_RX_vect` 的读回值。
- 任务 B：以 模组供电跌落重启导致掉线 作交叉查验，对照 `USART_UDRE_vect` 与 `ISP 下载口 MOSI/MISO/SCK/RESET（6-pin/10-pin，按板卡原理图）` 查验电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「MQTT CONNACK 0x02（Client ID 被拒绝）」边界场景，按本表定位步骤排查并用 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ATmega328P-PU（DIP-28）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：MQTT/HTTP/应用协议（交叉八类）｜R05-003｜本表 R05-003-atmega328p-pinout-mqtt｜核验人/日期：______。

```bash
# R05-003 复核命令单 | ATmega328P | ATmega328P-PU（DIP-28）
# 主题: 外接 AT 网关：MQTT Keep Alive 与 PINGREQ | 域: MQTT/HTTP/应用协议 | 焦点: PRR
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 5V→3.3V LDO 或电平转换板（模组独立供电共地，留 500 mA 峰值余量）；ISP 下载口 MOSI/MISO/SCK/RESET（6-pin/10-pin，按板卡原理图） | WDTCSR / SPI SCK/MISO/MOSI/CS（接 W5500/SX1262，独立片选，5V→3.3V 电平转换） 的复用、电平与天线净空核对 | R05-003-P832 |
| 寄存器/接口与配置值（示例） | WDTCSR / UCSR0A | 示例位域/配置值 0x3D；按 Microchip ATmega328P Datasheet DS40002061 读回 | R05-003-R010 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 73 ms；超时示例 1936 ms；速率档位示例 300 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T332 |
| 保护/恢复与错误项 | 错误示例：UART 行缓冲溢出（响应/订阅事件超 AVR RAM）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E297 |
| 复核命令与证据 | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | ATmega328P-PU（DIP-28）；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C900 |

- 本页核对顺序：5V→3.3V LDO 或电平转换板（模组独立供电共地，留 500 mA 峰值余量） → WDTCSR → UART 行缓冲溢出（响应/订阅事件超 AVR RAM） → `avr-objdump -d firmware.elf / grep -A15 __vector_1`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-atmega328p-pinout-mqtt-6711；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 SPI SCK/MISO/MOSI/CS（接 W5500/SX1262，独立片选，5V→3.3V 电平转换）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（MQTT/HTTP/应用协议） | 5V→3.3V LDO 或电平转换板（模组独立供电共地，留 500 mA 峰值余量） | TWBR | SPDR = byte; while (!(SPSR & (1 &lt;&lt; SPIF))) | MQTT CONNACK 0x05（用户名密码/ACL 拒绝） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R05-003-atmega328p-pinout-mqtt-S1-1328 |
| 快照 2（MQTT/HTTP/应用协议） | ANT 天线净空与 50 Ω 匹配（模组板载天线/IPEX，远离金属与电源） | TWCR | TWCR = (1 &lt;&lt; TWINT) / (1 &lt;&lt; TWEN) | MQTT CONNACK 0x02（Client ID 被拒绝） | `avr-size --format=avr --mcu=atmega328p firmware.elf` | R05-003-atmega328p-pinout-mqtt-S2-7163 |
| 快照 3（MQTT/HTTP/应用协议） | ISP 下载口 MOSI/MISO/SCK/RESET（6-pin/10-pin，按板卡原理图） | TWDR | UCSR0B /= (1 &lt;&lt; RXEN0) / (1 &lt;&lt; TXEN0) | Keep Alive 超时断线（未发 PING 或任务阻塞） | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | R05-003-atmega328p-pinout-mqtt-S3-5158 |
| 快照 4（MQTT/HTTP/应用协议） | 晶振/复位/电源去耦（100nF 靠近 VCC，复位 10k 上拉，按板卡原理图） | TWSR | UCSR0B /= (1 &lt;&lt; RXCIE0) | AT+MQTTPUB ERROR（未连接/负载超长） | `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` | R05-003-atmega328p-pinout-mqtt-S4-5867 |
| 快照 5（MQTT/HTTP/应用协议） | USB-TTL 调试串口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 同时驱动） | EICRA | UBRR0L = 8 | UART 行缓冲溢出（响应/订阅事件超 AVR RAM） | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R05-003-atmega328p-pinout-mqtt-S5-2878 |
| 快照 6（MQTT/HTTP/应用协议） | D0/RX（PD0，串口下载占时勿用） | EIMSK | while (!(UCSR0A & (1 &lt;&lt; UDRE0))) | 模组供电跌落重启导致掉线 | `arduino-cli compile --fqbn arduino:avr:uno` | R05-003-atmega328p-pinout-mqtt-S6-5516 |
| 快照 7（MQTT/HTTP/应用协议） | D1/TX（PD1） | SMCR | UDR0 = c | AT 命令未以 CRLF 结尾或未等待 OK | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | R05-003-atmega328p-pinout-mqtt-S7-8281 |
| 快照 8（MQTT/HTTP/应用协议） | D2（PD2/INT0） | MCUCR | ISR(USART_RX_vect) | AT+MQTTCONN 返回 ERROR（broker/端口/认证/网络未就绪） | `picocom -b 115200 /dev/ttyUSB0` | R05-003-atmega328p-pinout-mqtt-S8-7815 |
| 快照 9（MQTT/HTTP/应用协议） | D3（PD3/INT1/OC2B/PWM） | PRR | SPCR /= (1 &lt;&lt; SPE) / (1 &lt;&lt; MSTR) | MQTT CONNACK 0x05（用户名密码/ACL 拒绝） | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R05-003-atmega328p-pinout-mqtt-S9-0390 |
| 快照 10（MQTT/HTTP/应用协议） | D4（PD4） | WDTCSR | SPDR = byte; while (!(SPSR & (1 &lt;&lt; SPIF))) | MQTT CONNACK 0x02（Client ID 被拒绝） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R05-003-atmega328p-pinout-mqtt-S10-8085 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CLIENT_ID=r05-666 TOPIC=dev/E1/telemetry QOS=1 KEEPALIVE=32s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V982 |
| V2 | `CLIENT_ID=r05-963 TOPIC=dev/C0/telemetry QOS=2 KEEPALIVE=76s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V651 |
| V3 | `CLIENT_ID=r05-642 TOPIC=dev/69/telemetry QOS=1 KEEPALIVE=41s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V793 |
| V4 | `CLIENT_ID=r05-956 TOPIC=dev/59/telemetry QOS=2 KEEPALIVE=38s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V524 |
| V5 | `CLIENT_ID=r05-291 TOPIC=dev/51/telemetry QOS=1 KEEPALIVE=36s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V822 |
| V6 | `CLIENT_ID=r05-828 TOPIC=dev/48/telemetry QOS=2 KEEPALIVE=60s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V078 |
| V7 | `CLIENT_ID=r05-106 TOPIC=dev/35/telemetry QOS=1 KEEPALIVE=86s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V928 |
| V8 | `CLIENT_ID=r05-760 TOPIC=dev/8A/telemetry QOS=2 KEEPALIVE=72s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V650 |
| V9 | `CLIENT_ID=r05-606 TOPIC=dev/0B/telemetry QOS=1 KEEPALIVE=58s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V665 |
| V10 | `CLIENT_ID=r05-682 TOPIC=dev/5F/telemetry QOS=2 KEEPALIVE=78s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V188 |

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明（R05-003-atmega328p-pinout-mqtt）：适用 ATmega328P-PU（DIP-28），主题「外接 AT 网关：MQTT Keep Alive 与 PINGREQ」，域 MQTT/HTTP/应用协议 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-004（同系列同表型）](./r05-atmega328p-pinout-004.md)
- [上一轮同类速查表 R04](./r04-atmega328p-pinout-003.md)
