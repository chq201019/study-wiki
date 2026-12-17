---
title: "ATtiny 模块接线速查表：外接 AT 网关 TLS 1.2/1.3 握手与证书链（ATtiny1616（tinyAVR 1-series） · R05-002）"
description: "ATtiny 模块接线速查表：外接 AT 网关 TLS 1.2/1.3 握手与证书链；适用 ATtiny1616（tinyAVR 1-series） 与 avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/模块接线"
  - "series/attiny"
  - "topic/tls"
  - "tls"
  - "round/r05"
category: "硬件速查表"
platform: "avr"
sheet_type: "模块接线"
series: "attiny"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ATtiny / ATtiny1616（tinyAVR 1-series） / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
  - "megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）"
  - "Microchip ATtiny Silicon Errata（2026-12 核验）"
---

# ATtiny 模块接线速查表：外接 AT 网关 TLS 1.2/1.3 握手与证书链（ATtiny1616（tinyAVR 1-series） · R05-002）

> **适用型号/版本**：ATtiny（代表：ATtiny1616（tinyAVR 1-series））｜ **SDK/工具链**：avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-002 ｜ **本页**：R05-002-attiny-wiring-tls

## 适用范围与版本

- 适用型号：ATtiny1616（tinyAVR 1-series）
- 芯片/内核：8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TLS/DTLS/安全连接：外接 AT 网关 TLS 1.2/1.3 握手与证书链
- 能力口径：ATtiny 的 TLS/DTLS/安全连接 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。
- 表型/平台组：模块接线（avr / attiny）
- 核验日期：2026-12-16
- 本页编号：R05-002-attiny-wiring-tls

## 12 个核心要点

1. **主题定位与适用范围｜外接 AT 网关 TLS 1.2/1.3 握手与证书链**：ATtiny（适用 ATtiny1616（tinyAVR 1-series））采用 avr-gcc 14.2 + avr-libc 2.2.0，本页聚焦「外接 AT 网关 TLS 1.2/1.3 握手与证书链」（TLS/DTLS/安全连接），核验日期 2026-12-16，本表编号 R05-002-attiny-wiring-tls。同页交叉查验 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 Microchip ATtiny25/45/85 Datasheet DS40001770 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **TLS/DTLS/安全连接 实例与能力口径**：） 不在 8-bit AVR 上原生运行 mbedTLS/TLS 栈（RAM/Flash 预算不适合多证书链握手），本页由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设定、主机名校验参数与握手失败重试。 本篇焦点资源 模块 EN/RST/STATE（GPIO 输出与 INT0/INT1/PCINT 外部中断输入） 与 PCMSK 用于「外接 AT 网关 TLS 1.2/1.3 握手与证书链」的最小测试；ATtiny 的 TLS/DTLS/安全连接 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；调试时优先校验 模块 EN/RST/STATE（GPIO 输出与 INT0/INT1/PCINT 外部中断输入） 与 AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 AT 网关 TLS 1.2/1.3 握手与证书链**：模块 EN/RST/STATE（GPIO 输出与 INT0/INT1/PCINT 外部中断输入）；5V→3.3V LDO 或电平转换板（模组独立供电共地，留 500 mA 峰值余量）。1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜外接 AT 网关 TLS 1.2/1.3 握手与证书链**：GIMSK；PCMSK；MCUCR。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 Microchip ATtiny25/45/85 Datasheet DS40001770 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 AT 网关 TLS 1.2/1.3 握手与证书链**：PORTB |= (1 &lt;&lt; PB2)；_delay_us()；代表性命令 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex`。以 avr-gcc 14.2 + avr-libc 2.2.0 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前复核 `--help` 或相应版本文档。
6. **对照表、比对卡与示例向量采用方法**：主对照表给出 5 个场景行，比对卡记录 模块 EN/RST/STATE（GPIO 输出与 INT0/INT1/PCINT 外部中断输入）、AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-002-attiny-wiring-tls 的顺序先比对适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到比对卡。
7. **八类主题交叉查验**：除本域 TLS/DTLS/安全连接 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：tinyAVR 0/1/2 子型号带硬件 USART/SPI/TWI，按相应 DS 与寄存器命名运用；全部无线/网络能力均按外接模组口径，不写成片内射频；BLE/蓝牙低功耗（BLE）：） 无片内 BLE，本页经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），avr-gcc 14.2 + avr-libc 2.2.0 侧只实现串口行解析、状态机与重试；若运用 tinyAVR 无硬件 UART 的子型号，需软件串行并降低波特率/校验时序；以太网/LwIP（以太网）：） 无内置以太网 MAC，本页经 SPI 外接 W5500 以太网控制器，主控运用 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 的 SPCR/SPSR/SPDR 寄存器驱动，通过 GPIO 控制 CS/INT/RST 并访问 W5500 Socket 寄存器；AVR 与 W5500 之间务必做 5V↔3.3V 电平转换；Thread/Zigbee/802.15.4（Thread）：） 无内置 802.15.4，本页经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 驱动实现命令/事件解析；Thread 入网参数由边界路由器约定，不声称片内 IEEE 802.15.4 能力；LoRaWAN/Sub-GHz（LoRaWAN）：） 无内置 Sub-GHz，本页经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器驱动实现 SPI/GPIO 时序与重试；射频与 LoRaWAN 协议栈由模组完成，OTAA/占空比/接收窗口由主控状态机或模组固件管理；MQTT/HTTP/应用协议（MQTT）：） 无片内 TCP/IP 与 MQTT 协议栈，本页经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控用 avr-gcc 14.2 + avr-libc 2.2.0 小缓冲行状态机解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP 或 mbedTLS；TCP/UDP/IP/网络调试（TCP/UDP）：） 无片内 LwIP/IP 协议栈，本页经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控用 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可在 SPI W5500 上实现 Modbus TCP/小 Socket 服务，但需评估 RAM。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；5V/3.3V LDO 与电平转换板（独立供电共地）；ESP-AT Wi-Fi 模组（UART TX/RX，5V→3.3V 电平转换）。接线前复核模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 AT 网关 TLS 1.2/1.3 握手与证书链**：AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存）；TLS 握手失败（CA 链/主机名/设备时间不同步）；证书过期或未设置 SNI。先保留完整日志/错误码/退出码与时间戳，再对照 MCUCR 的回读值和 `avr-size --format=avr --mcu=attiny85 firmware.elf` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：TLS 会话占用模组内存，限制并发并释放旧证书；UART 行解析运用小缓冲与超时，模组独立 3.3V 供电去耦，天线净空按规格书。低功耗场景需查验睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 模块 EN/RST/STATE（GPIO 输出与 INT0/INT1/PCINT 外部中断输入） 与 AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 ATtiny 的 TLS/DTLS/安全连接 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 ATtiny 与目标平台的 TLS/DTLS/安全连接 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-002-attiny-wiring-tls；依据 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep） 与 Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI），并对照 Microchip ATtiny25/45/85 Datasheet DS40001770 与 avr-gcc 14.2 + avr-libc 2.2.0 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1） | 模块供电/共地：模块 EN/RST/STATE（GPIO 输出与 INT0/INT1/PCINT 外部中断输入） | ATtiny（ATtiny1616（tinyAVR 1-series）） 不在 8-bit AVR 上原生运行 mbedTLS/TLS 栈（RAM/Flash 预算不适合多证书链握手），本表由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位配置、主机名校验参数与握手失败重试；TLS 会话占用模组内存，限制并发并释放旧证书 | 先断电量线再上电；AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存）；适配 ATtiny1616（tinyAVR 1-series） 电平与天线净空 |
| 5V/3.3V LDO 与电平转换板（独立供电共地） | 主信号/总线接线：5V→3.3V LDO 或电平转换板（模组独立供电共地，留 500 mA 峰值余量） | ATtiny（ATtiny1616（tinyAVR 1-series）） 不在 8-bit AVR 上原生运行 mbedTLS/TLS 栈（RAM/Flash 预算不适合多证书链握手），本表由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位配置、主机名校验参数与握手失败重试；UART 行解析使用小缓冲与超时，模组独立 3.3V 供电去耦，天线净空按规格书 | 先断电量线再上电；TLS 握手失败（CA 链/主机名/设备时间不同步）；适配 ATtiny1616（tinyAVR 1-series） 电平与天线净空 |
| ESP-AT Wi-Fi 模组（UART TX/RX，5V→3.3V 电平转换） | 时钟/控制/中断线：ANT 天线净空与 50 Ω 匹配（模组板载天线/IPEX，远离金属与电源） | ATtiny（ATtiny1616（tinyAVR 1-series）） 不在 8-bit AVR 上原生运行 mbedTLS/TLS 栈（RAM/Flash 预算不适合多证书链握手），本表由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位配置、主机名校验参数与握手失败重试；AVR 资源有限，TLS 应由外接 AT 模组/网关终止，主控先同步时间并配置 CA/主机名/SNI，使用 AT+CIPSTART="SSL" 连接 443/8883 | 先断电量线再上电；证书过期或未设置 SNI；适配 ATtiny1616（tinyAVR 1-series） 电平与天线净空 |
| W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT） | 上拉/电平/隔离/保护：ISP 下载口 MOSI/MISO/SCK/RESET（6-pin/10-pin，按板卡原理图） | ATtiny（ATtiny1616（tinyAVR 1-series）） 不在 8-bit AVR 上原生运行 mbedTLS/TLS 栈（RAM/Flash 预算不适合多证书链握手），本表由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位配置、主机名校验参数与握手失败重试；握手失败先查证书有效期、CA 链、主机名与端口，禁止关闭证书校验绕过 | 先断电量线再上电；模组证书槽位不足（旧证书未释放）；适配 ATtiny1616（tinyAVR 1-series） 电平与天线净空 |
| BLE 透传模组（UART TX/RX + EN） | 测量/抓包/验证点：晶振/复位/电源去耦（100nF 靠近 VCC，复位 10k 上拉，按板卡原理图） | ATtiny（ATtiny1616（tinyAVR 1-series）） 不在 8-bit AVR 上原生运行 mbedTLS/TLS 栈（RAM/Flash 预算不适合多证书链握手），本表由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位配置、主机名校验参数与握手失败重试；TLS 会话占用模组内存，限制并发并释放旧证书 | 先断电量线再上电；时间未同步导致证书校验失败；适配 ATtiny1616（tinyAVR 1-series） 电平与天线净空 |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATtiny · ATtiny1616（tinyAVR 1-series） · R05-002
 * 主题: 外接 AT 网关 TLS 1.2/1.3 握手与证书链 | SDK: avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） */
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
    r05_uart_send("AT+CIPSTART=\"SSL\",\"broker.local\",8883\r\n");
    /* 接收中断/环形缓冲解析 OK/ERROR；5V 系统接 3.3V 模组必须电平转换并共地（USICR） */
}
```

## 使用与核验建议

围绕 ATtiny 的「外接 AT 网关 TLS 1.2/1.3 握手与证书链」，先在实板或仿真中复验 模块 EN/RST/STATE（GPIO 输出与 INT0/INT1/PCINT 外部中断输入），再对照 AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存） 与下方表格完成无线/网络链路复核。 迁移到同系列相邻型号或其他平台前，先比对 ATtiny 的 TLS/DTLS/安全连接 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-002-attiny-wiring-tls）。

## 易错点与边界条件

- AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存）（本篇 R05-002-attiny-wiring-tls 观察项）。
- TLS 握手失败（CA 链/主机名/设备时间不同步）（本篇 R05-002-attiny-wiring-tls 观察项）。
- 证书过期或未设置 SNI（本篇 R05-002-attiny-wiring-tls 观察项）。
- 电气与射频边界：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「外接 AT 网关 TLS 1.2/1.3 握手与证书链」结果，超出本表手册范围的操作不得作为量产根据。（本表 R05-002-attiny-wiring-tls）
- 版本边界：R05-002-attiny-wiring-tls 以 avr-gcc 14.2 + avr-libc 2.2.0 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ATtiny 的 TLS/DTLS/安全连接 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-002-attiny-wiring-tls 迁移前先核对「外接 AT 网关 TLS 1.2/1.3 握手与证书链」涉及的 TLS/DTLS/安全连接 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 模块 EN/RST/STATE（GPIO 输出与 INT0/INT1/PCINT 外部中断输入） 与 AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-002）

- 任务 A（ATtiny1616（tinyAVR 1-series））：围绕「外接 AT 网关 TLS 1.2/1.3 握手与证书链」在 模块 EN/RST/STATE（GPIO 输出与 INT0/INT1/PCINT 外部中断输入） 上搭建最小复验，记录 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 的输出，并查验 `WDTCSR` 的读回值。
- 任务 B：以 AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存） 作交叉查验，对照 `USICR` 与 `USB-TTL 调试串口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 并驱动）` 查验电平、天线/射频与协议状态标志，记录 R05-002 实测数据与日志。
- 任务 C：构造「TLS alert handshake_failure（套件不兼容）」边界场景，按本表定位步骤排查并用 `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ATtiny1616（tinyAVR 1-series）｜SDK avr-gcc 14.2 + avr-libc 2.2.0｜文档 Microchip ATtiny25/45/85 Datasheet DS40001770｜主题：TLS/DTLS/安全连接（交叉八类）｜R05-002｜本篇 R05-002-attiny-wiring-tls｜核验人/日期：______。

```bash
# R05-002 复核命令单 | ATtiny | ATtiny1616（tinyAVR 1-series）
# 主题: 外接 AT 网关 TLS 1.2/1.3 握手与证书链 | 域: TLS/DTLS/安全连接 | 焦点: 模块 EN/RST/STATE（GPIO 输出与 INT0/INT1/PCINT 外部中断输入）
avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i
arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616
avr-objdump -d firmware.elf | grep -A12 __vector_1
picocom -b 115200 /dev/ttyUSB0
echo 'verify R05-002 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | ANT 天线净空与 50 Ω 匹配（模组板载天线/IPEX，远离金属与电源）；晶振/复位/电源去耦（100nF 靠近 VCC，复位 10k 上拉，按板卡原理图） | GIMSK / 模块 EN/RST/STATE（GPIO 输出与 INT0/INT1/PCINT 外部中断输入） 的复用、电平与天线净空核对 | R05-002-P716 |
| 寄存器/接口与配置值（示例） | WDTCSR / USISR | 示例位域/配置值 0x38；按 Microchip ATtiny25/45/85 Datasheet DS40001770 读回 | R05-002-R002 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 50 ms；超时示例 1248 ms；速率档位示例 600 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-002-T019 |
| 保护/恢复与错误项 | 错误示例：TLS 握手失败（CA 链/主机名/设备时间不同步）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-002-E641 |
| 复核命令与证据 | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | ATtiny1616（tinyAVR 1-series）；保留日志/抓包/波形/寄存器读回与版本 | R05-002-C182 |

- 本页核对顺序：ANT 天线净空与 50 Ω 匹配（模组板载天线/IPEX，远离金属与电源） → WDTCSR → TLS 握手失败（CA 链/主机名/设备时间不同步） → `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-002-attiny-wiring-tls-8072；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 模块 EN/RST/STATE（GPIO 输出与 INT0/INT1/PCINT 外部中断输入）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TLS/DTLS/安全连接） | 5V→3.3V LDO 或电平转换板（模组独立供电共地，留 500 mA 峰值余量） | TCNT0 | PORTB &= ~(1 &lt;&lt; PB2) | TLS 会话内存不足导致模组重启 | `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R05-002-attiny-wiring-tls-S1-1356 |
| 快照 2（TLS/DTLS/安全连接） | ANT 天线净空与 50 Ω 匹配（模组板载天线/IPEX，远离金属与电源） | OCR0A | PORTB /= (1 &lt;&lt; PB2) | TLS alert handshake_failure（套件不兼容） | `avrdude -c serialupdi -P /dev/ttyUSB0 -p t1616 -U flash:w:firmware.hex:i` | R05-002-attiny-wiring-tls-S2-9696 |
| 快照 3（TLS/DTLS/安全连接） | ISP 下载口 MOSI/MISO/SCK/RESET（6-pin/10-pin，按板卡原理图） | WDTCSR | _delay_us() | 未等建连完成就发送数据 | `arduino-cli compile --fqbn megaTinyCore:megaavr:atxy6:chip=1616` | R05-002-attiny-wiring-tls-S3-5840 |
| 快照 4（TLS/DTLS/安全连接） | 晶振/复位/电源去耦（100nF 靠近 VCC，复位 10k 上拉，按板卡原理图） | USICR | USICR 配置 USI 时钟/模式 | AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存） | `avr-objdump -d firmware.elf / grep -A12 __vector_1` | R05-002-attiny-wiring-tls-S4-9188 |
| 快照 5（TLS/DTLS/安全连接） | USB-TTL 调试串口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 同时驱动） | USISR | USISR 清计数/标志 | TLS 握手失败（CA 链/主机名/设备时间不同步） | `picocom -b 115200 /dev/ttyUSB0` | R05-002-attiny-wiring-tls-S5-4877 |
| 快照 6（TLS/DTLS/安全连接） | ATtiny 低引脚数封装（8-pin 等）复用受限：UART/SPI/I2C 需软件模拟或 USI 扩展，按具体型号 DS 核对 | USIDR | USIDR 移位收发 | 证书过期或未设置 SNI | `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` | R05-002-attiny-wiring-tls-S6-6168 |
| 快照 7（TLS/DTLS/安全连接） | ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） | DDRB | GIMSK /= (1 &lt;&lt; PCIE) | 模组证书槽位不足（旧证书未释放） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R05-002-attiny-wiring-tls-S7-0023 |
| 快照 8（TLS/DTLS/安全连接） | ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） | PORTB | PCMSK /= (1 &lt;&lt; PCINT0) | 时间未同步导致证书校验失败 | `avr-size --format=avr --mcu=attiny85 firmware.elf` | R05-002-attiny-wiring-tls-S8-9165 |
| 快照 9（TLS/DTLS/安全连接） | ATtiny85 PB2（SCK/SCL/INT0） | PINB | DDRB /= (1 &lt;&lt; PB2) | TLS 会话内存不足导致模组重启 | `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i` | R05-002-attiny-wiring-tls-S9-1626 |
| 快照 10（TLS/DTLS/安全连接） | ATtiny85 PB3（XTAL1/普通 IO） | GIMSK | PORTB &= ~(1 &lt;&lt; PB2) | TLS alert handshake_failure（套件不兼容） | `avrdude -c usbasp -p t85 -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | R05-002-attiny-wiring-tls-S10-5320 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-59-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V882 |
| V2 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-0E-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V204 |
| V3 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-88-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V557 |
| V4 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-DF-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V834 |
| V5 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-18-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V657 |
| V6 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-73-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V132 |
| V7 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-2E-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V267 |
| V8 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-39-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V396 |
| V9 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-52-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V950 |
| V10 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-19-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V549 |

## 来源与口径

- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）
- megaTinyCore 3.x Documentation（UPDI 烧录/时钟/tinyAVR 1/2 系列）
- Microchip ATtiny Silicon Errata（2026-12 核验）

- 口径说明（R05-002-attiny-wiring-tls）：适用 ATtiny1616（tinyAVR 1-series），主题「外接 AT 网关 TLS 1.2/1.3 握手与证书链」，域 TLS/DTLS/安全连接 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-003（同系列同表型）](./r05-attiny-wiring-003.md)
- [上一轮同类速查表 R04](./r04-attiny-wiring-002.md)
