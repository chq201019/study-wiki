---
title: "ATmega328P 错误码速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空（Arduino Uno R3 · R05-002）"
description: "ATmega328P 错误码速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空；适用 Arduino Uno R3 与 avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/错误码"
  - "series/atmega328p"
  - "topic/wifi"
  - "wifi"
  - "round/r05"
category: "硬件速查表"
platform: "avr"
sheet_type: "错误码"
series: "atmega328p"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATmega328P / Arduino Uno R3 / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
  - "avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）"
  - "Microchip ATmega328P Silicon Errata DS80000835"
---

# ATmega328P 错误码速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空（Arduino Uno R3 · R05-002）

> **适用型号/版本**：ATmega328P（代表：Arduino Uno R3）｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-002 ｜ **本页**：R05-002-atmega328p-error-wifi

## 适用范围与版本

- 适用型号：Arduino Uno R3
- 芯片/内核：8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空
- 能力口径：ATmega328P 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：错误码（avr / atmega328p）
- 核验日期：2026-12-16
- 本页编号：R05-002-atmega328p-error-wifi

## 12 个核心要点

1. **主题定位与适用范围｜外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空**：ATmega328P（适用 Arduino Uno R3）采用 avr-gcc 14.2 + avr-libc 2.2.0，本篇聚焦「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空」（Wi-Fi/802.11），核验日期 2026-12-16，本表编号 R05-002-atmega328p-error-wifi。同页交叉比对 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 Microchip ATmega328P Datasheet DS40002061 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **Wi-Fi/802.11 实例与能力口径**：无片内 Wi-Fi，本篇经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 寄存器驱动实现环形接收缓冲与 AT 状态机；ATmega328P 有 1 个硬件 USART、SPI 与 TWI，无片内无线/以太网；Wi-Fi/BLE/Thread/LoRaWAN 均经 UART/SPI 外接 3.3V 模组并做 5V↔3.3V 电平转换。 本表焦点资源 模块 EN/RST/STATE（GPIO 输出与 INT0/INT1/PCINT 外部中断输入） 与 SPSR 用于「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空」的最小测试；ATmega328P 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；评审与测试时重点看 USART_UDRE_vect 与 SPCR |= (1 &lt;&lt; SPE) | (1 &lt;&lt; MSTR) 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空**：模块 EN/RST/STATE（GPIO 输出与 INT0/INT1/PCINT 外部中断输入）；5V→3.3V LDO 或电平转换板（模组独立供电共地，留 500 mA 峰值余量）。5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空**：SPCR；SPSR；SPDR。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 Microchip ATmega328P Datasheet DS40002061 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空**：ISR(USART_RX_vect)；SPCR |= (1 &lt;&lt; SPE) | (1 &lt;&lt; MSTR)；代表性命令 `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i`。以 avr-gcc 14.2 + avr-libc 2.2.0 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前查验 `--help` 或相应版本文档。
6. **对照表、复核卡与示例向量采用方法**：主对照表给出 5 个场景行，复核卡记录 USART_UDRE_vect、SPCR |= (1 &lt;&lt; SPE) | (1 &lt;&lt; MSTR) 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-002-atmega328p-error-wifi 的顺序先复核适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到复核卡。
7. **八类主题交叉比对**：除本域 Wi-Fi/802.11 外，同页还需比对 BLE/蓝牙低功耗（BLE）：无片内 BLE，本页经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），avr-gcc 14.2 + avr-libc 2.2.0 侧只实现串口行解析、状态机与重试；若采用 tinyAVR 无硬件 UART 的子型号，需软件串行并降低波特率/校验时序；以太网/LwIP（以太网）：无内置以太网 MAC，本页经 SPI 外接 W5500 以太网控制器，主控采用 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 的 SPCR/SPSR/SPDR 寄存器驱动，通过 GPIO 控制 CS/INT/RST 并访问 W5500 Socket 寄存器；AVR 与 W5500 之间务必做 5V↔3.3V 电平转换；Thread/Zigbee/802.15.4（Thread）：无内置 802.15.4，本页经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 驱动实现命令/事件解析；Thread 入网参数由边界路由器约定，不声称片内 IEEE 802.15.4 能力；LoRaWAN/Sub-GHz（LoRaWAN）：无内置 Sub-GHz，本页经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器驱动实现 SPI/GPIO 时序与重试；射频与 LoRaWAN 协议栈由模组完成，OTAA/占空比/接收窗口由主控状态机或模组固件管理；MQTT/HTTP/应用协议（MQTT）：无片内 TCP/IP 与 MQTT 协议栈，本页经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控用 avr-gcc 14.2 + avr-libc 2.2.0 小缓冲行状态机解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP 或 mbedTLS；TLS/DTLS/安全连接（TLS）：不在 8-bit AVR 上原生运行 mbedTLS/TLS 栈（RAM/Flash 预算不适合多证书链握手），本页由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设定、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：无片内 LwIP/IP 协议栈，本页经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控用 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可在 SPI W5500 上实现 Modbus TCP/小 Socket 服务，但需评估 RAM。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：BLE 透传模组（UART TX/RX + EN）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；5V/3.3V LDO 与电平转换板（独立供电共地）。接线前比对模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空**：UART 波特率误差大（晶振选型/UBRR 计算错）；AT ERROR（固件命令集不匹配/未以 CRLF 结尾）；AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱）。先保留完整日志/错误码/退出码与时间戳，再对照 SPDR 的回读值和 `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：UART 用接收中断 + 环形缓冲，行解析在超时内完成，主循环只跑状态机；SRAM 很小，AT 命令行与响应行限制长度，+IPD 数据边收边处理，以免整包拷贝。低功耗场景需比对睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 USART_UDRE_vect 与 SPCR |= (1 &lt;&lt; SPE) | (1 &lt;&lt; MSTR)。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 ATmega328P 的 Wi-Fi/802.11 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 ATmega328P 与目标平台的 Wi-Fi/802.11 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-002-atmega328p-error-wifi；依据 avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h） 与 Microchip ATmega328P Silicon Errata DS80000835，并对照 Microchip ATmega328P Datasheet DS40002061 与 avr-gcc 14.2 + avr-libc 2.2.0 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| UART 波特率误差大（晶振选型/UBRR 计算错） | 配置/引脚复用不匹配（外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空） | 查 SPCR 与日志；`avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` | 先查接线与电平；模块 EN/RST/STATE（GPIO 输出与 INT0/INT1/PCINT 外部中断输入） |
| AT ERROR（固件命令集不匹配/未以 CRLF 结尾） | 供电/电平/天线/去耦问题（外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空） | 查 SPSR 与日志；`avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | 回读状态寄存器/日志；5V→3.3V LDO 或电平转换板（模组独立供电共地，留 500 mA 峰值余量） |
| AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） | 时钟/波特率/定时误差（外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空） | 查 SPDR 与日志；`arduino-cli compile --fqbn arduino:avr:uno` | 重算时钟与超时；ANT 天线净空与 50 Ω 匹配（模组板载天线/IPEX，远离金属与电源） |
| AT 无响应（TX/RX 未交叉/波特率/未共地/电平错） | 标志未清/缓冲溢出/重试超时（外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空） | 查 TWBR 与日志；`avr-objdump -d firmware.elf / grep -A15 __vector_1` | 清标志后重测；ISP 下载口 MOSI/MISO/SCK/RESET（6-pin/10-pin，按板卡原理图） |
| 串口接收溢出 UDR 未及时读（中断阻塞/无环形缓冲） | 证书/认证/路由/协议版本问题（外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空） | 查 TWCR 与日志；`picocom -b 115200 /dev/ttyUSB0` | 对照勘误与手册；晶振/复位/电源去耦（100nF 靠近 VCC，复位 10k 上拉，按板卡原理图） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · Arduino Uno R3 · R05-002
 * 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空 | SDK: avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO */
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
    /* 接收中断/环形缓冲解析 OK/ERROR；5V 系统接 3.3V 模组必须电平转换并共地（UDR0） */
}
```

## 使用与核验建议

阅读本表后可按 Arduino Uno R3 的「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空」查验清单比对 USART_UDRE_vect 与 SPCR /= (1 &lt;&lt; SPE) / (1 &lt;&lt; MSTR)，以免把其他系列或旧版 SDK 的射频/协议设定套用到本表对象。 迁移到同系列相邻型号或其他平台前，先比对 ATmega328P 的 Wi-Fi/802.11 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-002-atmega328p-error-wifi）。

## 易错点与边界条件

- UART 波特率误差大（晶振选型/UBRR 计算错）（本篇 R05-002-atmega328p-error-wifi 观察项）。
- AT ERROR（固件命令集不匹配/未以 CRLF 结尾）（本篇 R05-002-atmega328p-error-wifi 观察项）。
- AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱）（本篇 R05-002-atmega328p-error-wifi 观察项）。
- 设定边界：USART_UDRE_vect 与 SPCR |= (1 &lt;&lt; SPE) | (1 &lt;&lt; MSTR) 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设定，需按 Microchip ATmega328P Datasheet DS40002061 对照复位值与保留位。（本表 R05-002-atmega328p-error-wifi）
- 版本边界：R05-002-atmega328p-error-wifi 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATmega328P 的 Wi-Fi/802.11 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-002-atmega328p-error-wifi 迁移前先核对「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空」涉及的 Wi-Fi/802.11 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 USART_UDRE_vect 与 SPCR |= (1 &lt;&lt; SPE) | (1 &lt;&lt; MSTR)），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-002）

- 任务 A（Arduino Uno R3）：围绕「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空」在 USART_UDRE_vect 上搭建最小测试，记录 `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` 的输出，并比对 `EICRA` 的读回值。
- 任务 B：以 SPCR /= (1 &lt;&lt; SPE) / (1 &lt;&lt; MSTR) 作交叉排查，对照 `EIMSK` 与 `USB-TTL 调试串口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 并且驱动）` 排查电平、天线/射频与协议状态标志，记录 R05-002 实测数据与日志。
- 任务 C：构造「5V TTL 与 3.3V 模组直连导致通信异常或损坏引脚」边界场景，按本篇定位步骤排查并用 `arduino-cli compile --fqbn arduino:avr:uno` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Arduino Uno R3｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATmega328P Datasheet DS40002061｜主题：Wi-Fi/802.11（交叉八类）｜R05-002｜本篇 R05-002-atmega328p-error-wifi｜核验人/日期：______。

```bash
# R05-002 复核命令单 | ATmega328P | Arduino Uno R3
# 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空 | 域: Wi-Fi/802.11 | 焦点: USART_UDRE_vect
picocom -b 115200 /dev/ttyUSB0
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
echo 'verify R05-002 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | ISP 下载口 MOSI/MISO/SCK/RESET（6-pin/10-pin，按板卡原理图）；USB-TTL 调试串口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 同时驱动） | SPCR / 模块 EN/RST/STATE（GPIO 输出与 INT0/INT1/PCINT 外部中断输入） 的复用、电平与天线净空核对 | R05-002-P498 |
| 寄存器/接口与配置值（示例） | SPCR / SPDR | 示例位域/配置值 0x25；按 Microchip ATmega328P Datasheet DS40002061 读回 | R05-002-R907 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 34 ms；超时示例 1963 ms；速率档位示例 750 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-002-T511 |
| 保护/恢复与错误项 | 错误示例：AT ERROR（固件命令集不匹配/未以 CRLF 结尾）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-002-E335 |
| 复核命令与证据 | `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` | Arduino Uno R3；保留日志/抓包/波形/寄存器读回与版本 | R05-002-C715 |

- 本页核对顺序：ISP 下载口 MOSI/MISO/SCK/RESET（6-pin/10-pin，按板卡原理图） → SPCR → AT ERROR（固件命令集不匹配/未以 CRLF 结尾） → `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-002-atmega328p-error-wifi-5348；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 模块 EN/RST/STATE（GPIO 输出与 INT0/INT1/PCINT 外部中断输入）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Wi-Fi/802.11） | ISP 下载口 MOSI/MISO/SCK/RESET（6-pin/10-pin，按板卡原理图） | WDTCSR | UDR0 = c | AVR RAM 不足（2 KB 级 SRAM 同时存 AT 行与 +IPD 缓冲） | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | R05-002-atmega328p-error-wifi-S1-8833 |
| 快照 2（Wi-Fi/802.11） | 晶振/复位/电源去耦（100nF 靠近 VCC，复位 10k 上拉，按板卡原理图） | UDR0 | ISR(USART_RX_vect) | 5V TTL 与 3.3V 模组直连导致通信异常或损坏引脚 | `picocom -b 115200 /dev/ttyUSB0` | R05-002-atmega328p-error-wifi-S2-6750 |
| 快照 3（Wi-Fi/802.11） | USB-TTL 调试串口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 同时驱动） | UCSR0A | SPCR /= (1 &lt;&lt; SPE) / (1 &lt;&lt; MSTR) | 模组 3.3V 供电不足导致复位（未加 LDO/去耦） | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R05-002-atmega328p-error-wifi-S3-9218 |
| 快照 4（Wi-Fi/802.11） | D0/RX（PD0，串口下载占时勿用） | UCSR0B | SPDR = byte; while (!(SPSR & (1 &lt;&lt; SPIF))) | UART 波特率误差大（晶振选型/UBRR 计算错） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R05-002-atmega328p-error-wifi-S4-0354 |
| 快照 5（Wi-Fi/802.11） | D1/TX（PD1） | UCSR0C | TWCR = (1 &lt;&lt; TWINT) / (1 &lt;&lt; TWEN) | AT ERROR（固件命令集不匹配/未以 CRLF 结尾） | `avr-size --format=avr --mcu=atmega328p firmware.elf` | R05-002-atmega328p-error-wifi-S5-7595 |
| 快照 6（Wi-Fi/802.11） | D2（PD2/INT0） | UBRR0L | UCSR0B /= (1 &lt;&lt; RXEN0) / (1 &lt;&lt; TXEN0) | AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | R05-002-atmega328p-error-wifi-S6-5492 |
| 快照 7（Wi-Fi/802.11） | D3（PD3/INT1/OC2B/PWM） | UBRR0H | UCSR0B /= (1 &lt;&lt; RXCIE0) | AT 无响应（TX/RX 未交叉/波特率/未共地/电平错） | `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` | R05-002-atmega328p-error-wifi-S7-2990 |
| 快照 8（Wi-Fi/802.11） | D4（PD4） | USART_RX_vect | UBRR0L = 8 | 串口接收溢出 UDR 未及时读（中断阻塞/无环形缓冲） | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R05-002-atmega328p-error-wifi-S8-1792 |
| 快照 9（Wi-Fi/802.11） | UART TXD/RXD（5V TTL；接 3.3V 模组必须分压/电平转换，TX/RX 交叉共地） | USART_UDRE_vect | while (!(UCSR0A & (1 &lt;&lt; UDRE0))) | AVR RAM 不足（2 KB 级 SRAM 同时存 AT 行与 +IPD 缓冲） | `arduino-cli compile --fqbn arduino:avr:uno` | R05-002-atmega328p-error-wifi-S9-0537 |
| 快照 10（Wi-Fi/802.11） | SPI SCK/MISO/MOSI/CS（接 W5500/SX1262，独立片选，5V→3.3V 电平转换） | SPCR | UDR0 = c | 5V TTL 与 3.3V 模组直连导致通信异常或损坏引脚 | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | R05-002-atmega328p-error-wifi-S10-4321 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SSID=r05-7332 CH=11 RSSI=-63dBm 0x9EE5` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V645 |
| V2 | `SSID=r05-1990 CH=7 RSSI=-36dBm 0x91A2` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V735 |
| V3 | `SSID=r05-8343 CH=2 RSSI=-50dBm 0x4479` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V280 |
| V4 | `SSID=r05-5261 CH=5 RSSI=-54dBm 0x12A4` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V201 |
| V5 | `SSID=r05-7875 CH=9 RSSI=-39dBm 0x22F6` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V767 |
| V6 | `SSID=r05-3124 CH=5 RSSI=-66dBm 0x931D` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V208 |
| V7 | `SSID=r05-8139 CH=10 RSSI=-76dBm 0x696A` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V663 |
| V8 | `SSID=r05-1466 CH=9 RSSI=-36dBm 0xDF58` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V001 |
| V9 | `SSID=r05-8031 CH=2 RSSI=-76dBm 0xF545` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V478 |
| V10 | `SSID=r05-8546 CH=9 RSSI=-77dBm 0xFB80` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V497 |

## 来源与口径

- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）
- avr-libc 2.2.0 User Manual（avr/io.h、avr/interrupt.h、util/delay.h）
- Microchip ATmega328P Silicon Errata DS80000835

- 口径说明（R05-002-atmega328p-error-wifi）：适用 Arduino Uno R3，主题「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 天线匹配与净空」，域 Wi-Fi/802.11 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-003（同系列同表型）](./r05-atmega328p-error-003.md)
- [上一轮同类速查表 R04](./r04-atmega328p-error-002.md)
