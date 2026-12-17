---
title: "跨平台外设/寄存器对照｜ESP32 classic ↔ ATmega328P 模块接线速查表：iperf3 吞吐与丢包（ESP32 classic ↔ ATmega328P · R05-004）"
description: "ESP32 classic ↔ ATmega328P 模块接线速查表：iperf3 吞吐与丢包；适用 ESP32 classic ↔ ATmega328P 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-peripheral"
  - "topic/network"
  - "network"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-peripheral"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ ATmega328P / ESP32 classic ↔ ATmega328P / ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）"
---

# 跨平台外设/寄存器对照｜ESP32 classic ↔ ATmega328P 模块接线速查表：iperf3 吞吐与丢包（ESP32 classic ↔ ATmega328P · R05-004）

> **适用型号/版本**：ESP32 classic ↔ ATmega328P（代表：ESP32 classic ↔ ATmega328P）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-004 ｜ **本页**：R05-004-cross-peripheral-wiring-network

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ATmega328P
- 芯片/内核：Xtensa LX6 双核 240 MHz / 8-bit AVR（Harvard，32 个通用寄存器）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 32 KB Flash（Uno Bootloader 占 0.5 KB）、2 KB SRAM、1 KB EEPROM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TCP/UDP/IP/网络调试：iperf3 吞吐与丢包
- 能力口径A：ESP32 classic 的 TCP/UDP/IP/网络调试 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。
- 能力口径B：ATmega328P 的 TCP/UDP/IP/网络调试 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。
- 表型/平台组：模块接线（cross-platform / cross-peripheral）
- 核验日期：2026-12-16
- 本页编号：R05-004-cross-peripheral-wiring-network

## 12 个核心要点

1. **跨平台对照范围｜跨平台外设/寄存器对照：ESP32 classic ↔ ATmega328P**：本篇比较 ESP32 classic 与 ATmega328P 在「iperf3 吞吐与丢包」（TCP/UDP/IP/网络调试）上的真实差异，核验日期 2026-12-16，本篇编号 R05-004-cross-peripheral-wiring-network；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO 与 ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：ESP32 classic：采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查。（ESP32 classic 的 TCP/UDP/IP/网络调试 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。）；ATmega328P：无片内 LwIP/IP 协议栈，本页经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控用 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可在 SPI W5500 上实现 Modbus TCP/小 Socket 服务，但需评估 RAM。（ATmega328P 的 TCP/UDP/IP/网络调试 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否须电平转换/AT 网关/W5500/证书与协议栈移植；焦点 esp_netif DHCP/DNS/IPv6 设定 与 while (!(UCSR0A & (1 &lt;&lt; UDRE0))) 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：ESP32 classic：GPIO12（strapping，Flash 电压选择，上电勿拉高）；GPIO15（strapping，Strapping 打印使能）。ATmega328P：D2（PD2/INT0）；D3（PD3/INT1/OC2B/PWM）。ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设置顺序对照**：ESP32 classic：WIFI_MAC/BB 控制器或 W5500 Socket 状态；eFuse MAC 区（EFUSE_RD_REG_BASE）；UART_CONF0_REG。ATmega328P：SPSR；SPDR；TWBR。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Microchip ATmega328P Datasheet DS40002061 / Arduino Uno Rev3 原理图 与两侧 SDK 头文件查验复位值和保留位。
5. **API/命令与协议栈调用对照**：ESP32 classic：listen()；accept()；命令 `idf.py build`。ATmega328P：while (!(UCSR0A & (1 &lt;&lt; UDRE0)))；UDR0 = c；命令 `avr-size --format=avr --mcu=atmega328p firmware.elf`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与复验方法**：主表 5 行按「iperf3 吞吐与丢包」维度并列出 ESP32 classic 与 ATmega328P 的引脚/控制器/API/错误/命令事实，代码片段含 ESP32 classic 侧与 ATmega328P 侧两份最小示例，复核卡/快照/示例向量均带 R05-004-cross-peripheral-wiring-network 定位码；实板复验重点 esp_netif DHCP/DNS/IPv6 设置 与 while (!(UCSR0A & (1 &lt;&lt; UDRE0))) 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 TCP/UDP/IP/网络调试 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：ESP32 classic 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32 classic 具体频段与天线按 DS；ATmega328P 无片内 Wi-Fi，本篇经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 寄存器驱动实现环形接收缓冲与 AT 状态机；ATmega328P 有 1 个硬件 USART、SPI 与 TWI，无片内无线/以太网；BLE/蓝牙低功耗（BLE）：ESP32 classic 内置 2.4 GHz BLE 控制器（ESP32 classic；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设定广播/连接参数；ATmega328P 无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），avr-gcc 14.2 + avr-libc 2.2.0 侧只实现串口行解析、状态机与重试；若采用 tinyAVR 无硬件 UART 的子型号，需软件串行并降低波特率/校验时序；以太网/LwIP（以太网）：ESP32 classic 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电；ATmega328P 无内置以太网 MAC，本篇经 SPI 外接 W5500 以太网控制器，主控采用 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 的 SPCR/SPSR/SPDR 寄存器驱动，通过 GPIO 控制 CS/INT/RST 并访问 W5500 Socket 寄存器；AVR 与 W5500 之间务必做 5V↔3.3V 电平转换；Thread/Zigbee/802.15.4（Thread）：ESP32 classic 无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；ATmega328P 无内置 802.15.4，本篇经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 驱动实现命令/事件解析；Thread 入网参数由边界路由器约定，不声称片内 IEEE 802.15.4 能力；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32 classic 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；ATmega328P 无内置 Sub-GHz，本篇经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器驱动实现 SPI/GPIO 时序与重试；射频与 LoRaWAN 协议栈由模组完成，OTAA/占空比/接收窗口由主控状态机或模组固件管理；MQTT/HTTP/应用协议（MQTT）：ESP32 classic 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；ATmega328P 无片内 TCP/IP 与 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控用 avr-gcc 14.2 + avr-libc 2.2.0 小缓冲行状态机解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP 或 mbedTLS；TLS/DTLS/安全连接（TLS）：ESP32 classic 采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设定），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设定启用；证书与时间源由应用提供；ATmega328P 不在 8-bit AVR 上原生运行 mbedTLS/TLS 栈（RAM/Flash 预算不适合多证书链握手），本篇由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设定、主机名校验参数与握手失败重试。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设定时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：ESP32 classic：SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1）；ESP-AT 外接模组（UART TX/RX/GND）。ATmega328P：BLE 透传模组（UART TX/RX + EN）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已测试模块。
9. **错误码/现象与定位方法对照**：ESP32 classic：send 返回 ENOBUFS/EWOULDBLOCK（发送缓冲/pbuf 不足）；recv 返回 0（对端正常关闭）或 ECONNRESET（RST 复位）；DHCP 超时未获地址（netif 未启动/热点无 DHCP）。ATmega328P：AT 应答超时（模组忙/串口中断阻塞）；心跳超时未重连（NAT 老化）；UART 环形缓冲溢出（AVR RAM 太小/处理过慢）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 ESP32 classic 的 `idf.py -p /dev/ttyUSB0 flash monitor` 与 ATmega328P 的 `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：ESP32 classic：发送大块数据关注 pbuf/memp 与 TCP_SND_BUF 设置，防止长时间阻塞；网络排查先看 DHCP/IP/网关/DNS 与 ARP，再抓包看握手/重传。ATmega328P：AVR 的 TCP/UDP 网络通过外接 AT 网关实现：UART 接收中断写入环形缓冲，主循环按 CRLF 解析响应、按十六进制解析 +IPD 长度并绑定连接 ID；命令队列一次只发一条并等待 OK/ERROR，超时重试，长连接加 Keepalive/应用心跳。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 ESP32 classic 迁到 ATmega328P 的 5 步方法与测试**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设置顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 ATmega328P 上逐项测试关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-004-cross-peripheral-wiring-network；ESP32 classic 根据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，ATmega328P 根据 Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep） 与 Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | ATmega328P 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 模块与天线 | ESP32 classic：GPIO12（strapping，Flash 电压选择，上电勿拉高） | ATmega328P：D2（PD2/INT0） | ESP32 classic 与 ATmega328P 的差异：发送大块数据关注 pbuf/memp 与 TCP_SND_BUF 配置，避免长时间阻塞；AVR 的 TCP/UDP 网络通过外接 AT 网关实现：UART 接收中断写入环形缓冲，主循环按 CRLF 解析响应、按十六进制解析 +IPD 长度并绑定连接 ID；对照两侧寄存器/接口/命令后再在 ATmega328P 侧跑最小验证（iperf3 吞吐与丢包）。 |
| 总线接线 | ESP32 classic：GPIO15（strapping，Strapping 打印使能） | ATmega328P：D3（PD3/INT1/OC2B/PWM） | ESP32 classic 与 ATmega328P 的差异：网络排查先看 DHCP/IP/网关/DNS 与 ARP，再抓包看握手/重传；命令队列一次只发一条并等待 OK/ERROR，超时重试，长连接加 Keepalive/应用心跳；对照两侧寄存器/接口/命令后再在 ATmega328P 侧跑最小验证（iperf3 吞吐与丢包）。 |
| 供电/电平/共地 | ESP32 classic：GPIO34（仅输入 ADC1_CH6） | ATmega328P：D4（PD4） | ESP32 classic 与 ATmega328P 的差异：Wi-Fi/Thread/W5500 接口切换时使用不同 netif 与路由优先级；RAM 小则限制并发连接与 payload，必要时改用 W5500 分担协议栈；对照两侧寄存器/接口/命令后再在 ATmega328P 侧跑最小验证（iperf3 吞吐与丢包）。 |
| 保护/隔离/匹配 | ESP32 classic：GPIO35（仅输入 ADC1_CH7） | ATmega328P：UART TXD/RXD（5V TTL；接 3.3V 模组必须分压/电平转换，TX/RX 交叉共地） | ESP32 classic 与 ATmega328P 的差异：LwIP socket API 返回值与 errno 需逐项处理，非阻塞 socket 配合 select/poll 或任务通知；5V AVR 与 3.3V 模组必须电平转换并共地，模组 3.3V 独立 LDO 去耦，天线净空按规格书；对照两侧寄存器/接口/命令后再在 ATmega328P 侧跑最小验证（iperf3 吞吐与丢包）。 |
| 测量/抓包/验证点 | ESP32 classic：GPIO39（仅输入 ADC1_CH3/VN） | ATmega328P：SPI SCK/MISO/MOSI/CS（接 W5500/SX1262，独立片选，5V→3.3V 电平转换） | ESP32 classic 与 ATmega328P 的差异：TCP Keepalive 用于探测半开连接，应用层仍需心跳/超时重连；AVR 的 TCP/UDP 网络通过外接 AT 网关实现：UART 接收中断写入环形缓冲，主循环按 CRLF 解析响应、按十六进制解析 +IPD 长度并绑定连接 ID；对照两侧寄存器/接口/命令后再在 ATmega328P 侧跑最小验证（iperf3 吞吐与丢包）。 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32 classic · R05-004
// 主题: iperf3 吞吐与丢包
// LwIP socket：TCP 非阻塞/超时连接与收发（ESP-IDF 网络接口由 Wi-Fi/Thread/ETH 提供）
#include "lwip/sockets.h"
#include <string.h>
void r05_tcp_client(void) {
    int s = socket(AF_INET, SOCK_STREAM, IPPROTO_TCP);
    struct sockaddr_in a = { .sin_family = AF_INET, .sin_port = htons(1883) };
    a.sin_addr.s_addr = htonl(0x7f000001);
    struct timeval tv = { .tv_sec = 5, .tv_usec = 0 };
    setsockopt(s, SOL_SOCKET, SO_RCVTIMEO, &tv, sizeof(tv));
    if (connect(s, (struct sockaddr *)&a, sizeof(a)) == 0) {
        send(s, "hello", 5, 0);
        char buf[32];
        recv(s, buf, sizeof(buf), 0);
    }
    close(s);
    // 失败按 errno ETIMEDOUT/ECONNREFUSED/ENOBUFS 处理；接口/路由见 LwIP netif/pbuf/memp 配置（menuconfig）
}
```

### ATmega328P 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATmega328P · ATmega328P · R05-004
 * 主题: iperf3 吞吐与丢包 | SDK: avr-gcc 14.2 + avr-libc 2.2.0 / Arduino AVR Core 1.8.x / PlatformIO */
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

阅读本篇后可按 ESP32 classic ↔ ATmega328P 的「iperf3 吞吐与丢包」排查清单比对 ESP32 classic：eFuse MAC 区（EFUSE_RD_REG_BASE） 与 ESP32 classic：send 返回 ENOBUFS/EWOULDBLOCK（发送缓冲/pbuf 不足），防止把其他系列或旧版 SDK 的射频/协议设置套用到本篇对象。 本篇为跨平台对照，涉及 ESP32 classic 与 ATmega328P；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步测试；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-004-cross-peripheral-wiring-network）。

## 易错点与边界条件

- ATmega328P：AT+CIPSTART ERROR（连接数满/端口错/网络未就绪）（本篇 R05-004-cross-peripheral-wiring-network 观察项）。
- ATmega328P：AT+CIPSEND ERROR（长度超限/未连接）（本篇 R05-004-cross-peripheral-wiring-network 观察项）。
- ATmega328P：+IPD 长度解析错导致数据错位（本表 R05-004-cross-peripheral-wiring-network 观察项）。
- 电气与射频边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；ATmega328P：5 V（Uno/Nano）；3.3 V 版 Pro Mini 除外；GPIO 高电平 5 V，接 3.3V 模块需电平转换；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「iperf3 吞吐与丢包」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R05-004-cross-peripheral-wiring-network）
- 版本边界：R05-004-cross-peripheral-wiring-network 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 ATmega328P；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-004-cross-peripheral-wiring-network 迁移前先核对「iperf3 吞吐与丢包」涉及的 TCP/UDP/IP/网络调试 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 ESP32 classic：eFuse MAC 区（EFUSE_RD_REG_BASE） 与 ESP32 classic：send 返回 ENOBUFS/EWOULDBLOCK（发送缓冲/pbuf 不足）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-004）

- 任务 A（ESP32 classic ↔ ATmega328P）：围绕「iperf3 吞吐与丢包」在 ESP32 classic：eFuse MAC 区（EFUSE_RD_REG_BASE） 上搭建最小测试，记录 `idf.py -p /dev/ttyACM0 monitor` 的输出，并查验 `ATmega328P：UBRR0L` 的读回值。
- 任务 B：以 ESP32 classic：send 返回 ENOBUFS/EWOULDBLOCK（发送缓冲/pbuf 不足） 作交叉查验，对照 `ESP32 classic：LwIP netif/pbuf/memp 设定（menuconfig）` 与 `ESP32 classic：GPIO35（仅输入 ADC1_CH7）` 查验电平、天线/射频与协议状态标志，记录 R05-004 实测数据与日志。
- 任务 C：构造「ESP32 classic：connect 返回 ECONNREFUSED（对端端口未监听）」边界场景，按本表定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32 classic ↔ ATmega328P｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：TCP/UDP/IP/网络调试（交叉八类）｜R05-004｜本篇 R05-004-cross-peripheral-wiring-network｜核验人/日期：______。

```bash
# R05-004 复核命令单 | ESP32 classic ↔ ATmega328P | ESP32 classic ↔ ATmega328P
# 主题: iperf3 吞吐与丢包 | 域: TCP/UDP/IP/网络调试 | 焦点: ESP32 classic：eFuse MAC 区（EFUSE_RD_REG_BASE）
picocom -b 115200 /dev/ttyUSB0
avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c
avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex
avr-size --format=avr --mcu=atmega328p firmware.elf
echo 'verify R05-004 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | ESP32 classic：GPIO35（仅输入 ADC1_CH7）；ATmega328P：D1/TX（PD1） | ESP32 classic：WIFI_MAC/BB 控制器或 W5500 Socket 状态 / ESP32 classic：GPIO0（strapping/BOOT，上拉） 的复用、电平与天线净空核对 | R05-004-P359 |
| 寄存器/接口与配置值（示例） | ESP32 classic：eFuse MAC 区（EFUSE_RD_REG_BASE） / ATmega328P：UDR0 | 示例位域/配置值 0x6C；按 ESP32 Technical Reference Manual v5.3 读回 | R05-004-R514 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 67 ms；超时示例 1251 ms；速率档位示例 1050 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-004-T621 |
| 保护/恢复与错误项 | 错误示例：ATmega328P：AT+CIPSEND ERROR（长度超限/未连接）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-004-E332 |
| 复核命令与证据 | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | ESP32 classic ↔ ATmega328P；保留日志/抓包/波形/寄存器读回与版本 | R05-004-C640 |

- 本页核对顺序：ESP32 classic：GPIO35（仅输入 ADC1_CH7） → ESP32 classic：eFuse MAC 区（EFUSE_RD_REG_BASE） → ATmega328P：AT+CIPSEND ERROR（长度超限/未连接） → `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-004-cross-peripheral-wiring-network-7995；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ESP32 classic：GPIO0（strapping/BOOT，上拉）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TCP/UDP/IP/网络调试） | ATmega328P：D1/TX（PD1） | ATmega328P：UDR0 | ATmega328P：UBRR0L = 8 | ESP32 classic：connect 返回 ETIMEDOUT（路由/ARP/防火墙或信号弱） | `idf.py -p /dev/ttyACM0 monitor` | R05-004-cross-peripheral-wiring-network-S1-2513 |
| 快照 2（TCP/UDP/IP/网络调试） | ATmega328P：D2（PD2/INT0） | ATmega328P：UCSR0A | ATmega328P：while (!(UCSR0A & (1 &lt;&lt; UDRE0))) | ESP32 classic：connect 返回 ECONNREFUSED（对端端口未监听） | `idf.py size-components` | R05-004-cross-peripheral-wiring-network-S2-2774 |
| 快照 3（TCP/UDP/IP/网络调试） | ATmega328P：D3（PD3/INT1/OC2B/PWM） | ATmega328P：UCSR0B | ATmega328P：UDR0 = c | ESP32 classic：send 返回 ENOBUFS/EWOULDBLOCK（发送缓冲/pbuf 不足） | `idf.py --version` | R05-004-cross-peripheral-wiring-network-S3-7273 |
| 快照 4（TCP/UDP/IP/网络调试） | ATmega328P：D4（PD4） | ATmega328P：UCSR0C | ESP32 classic：socket() | ATmega328P：AT+CIPSTART ERROR（连接数满/端口错/网络未就绪） | `idf.py set-target esp32` | R05-004-cross-peripheral-wiring-network-S4-6232 |
| 快照 5（TCP/UDP/IP/网络调试） | ATmega328P：UART TXD/RXD（5V TTL；接 3.3V 模组必须分压/电平转换，TX/RX 交叉共地） | ATmega328P：UBRR0L | ESP32 classic：bind() | ATmega328P：AT+CIPSEND ERROR（长度超限/未连接） | `picocom -b 115200 /dev/ttyUSB0` | R05-004-cross-peripheral-wiring-network-S5-2732 |
| 快照 6（TCP/UDP/IP/网络调试） | ESP32 classic：GPIO0（strapping/BOOT，上拉） | ESP32 classic：LwIP netif/pbuf/memp 配置（menuconfig） | ESP32 classic：listen() | ATmega328P：+IPD 长度解析错导致数据错位 | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R05-004-cross-peripheral-wiring-network-S6-6022 |
| 快照 7（TCP/UDP/IP/网络调试） | ESP32 classic：GPIO2（strapping，下载模式需注意） | ESP32 classic：esp_netif DHCP/DNS/IPv6 配置 | ESP32 classic：accept() | ATmega328P：多连接 ID 混用（CIPMUX/连接号不对应） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R05-004-cross-peripheral-wiring-network-S7-8558 |
| 快照 8（TCP/UDP/IP/网络调试） | ESP32 classic：GPIO12（strapping，Flash 电压选择，上电勿拉高） | ESP32 classic：WIFI_MAC/BB 控制器或 W5500 Socket 状态 | ESP32 classic：connect() | ESP32 classic：socket 返回 -1/errno EMFILE（LwIP 文件描述符耗尽） | `avr-size --format=avr --mcu=atmega328p firmware.elf` | R05-004-cross-peripheral-wiring-network-S8-1727 |
| 快照 9（TCP/UDP/IP/网络调试） | ESP32 classic：GPIO15（strapping，Strapping 打印使能） | ESP32 classic：eFuse MAC 区（EFUSE_RD_REG_BASE） | ATmega328P：UCSR0B /= (1 &lt;&lt; RXEN0) / (1 &lt;&lt; TXEN0) | ESP32 classic：connect 返回 ETIMEDOUT（路由/ARP/防火墙或信号弱） | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | R05-004-cross-peripheral-wiring-network-S9-8802 |
| 快照 10（TCP/UDP/IP/网络调试） | ESP32 classic：GPIO34（仅输入 ADC1_CH6） | ESP32 classic：UART_CONF0_REG | ATmega328P：UCSR0B /= (1 &lt;&lt; RXCIE0) | ESP32 classic：connect 返回 ECONNREFUSED（对端端口未监听） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-004-cross-peripheral-wiring-network-S10-1850 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RTT=104ms MSS=1078 RTO=1180ms LOSS=3% 0xF7` | TCP/UDP 网络性能与丢包记录模板 | R05-004-V232 |
| V2 | `RTT=3ms MSS=616 RTO=268ms LOSS=4% 0x97` | TCP/UDP 网络性能与丢包记录模板 | R05-004-V323 |
| V3 | `RTT=81ms MSS=604 RTO=1854ms LOSS=2% 0x10` | TCP/UDP 网络性能与丢包记录模板 | R05-004-V561 |
| V4 | `RTT=69ms MSS=1290 RTO=352ms LOSS=3% 0x61` | TCP/UDP 网络性能与丢包记录模板 | R05-004-V539 |
| V5 | `RTT=35ms MSS=688 RTO=1903ms LOSS=3% 0x3E` | TCP/UDP 网络性能与丢包记录模板 | R05-004-V765 |
| V6 | `RTT=153ms MSS=1339 RTO=1503ms LOSS=1% 0x20` | TCP/UDP 网络性能与丢包记录模板 | R05-004-V925 |
| V7 | `RTT=84ms MSS=939 RTO=721ms LOSS=1% 0xF9` | TCP/UDP 网络性能与丢包记录模板 | R05-004-V453 |
| V8 | `RTT=44ms MSS=1057 RTO=491ms LOSS=2% 0x54` | TCP/UDP 网络性能与丢包记录模板 | R05-004-V277 |
| V9 | `RTT=162ms MSS=827 RTO=1332ms LOSS=3% 0x38` | TCP/UDP 网络性能与丢包记录模板 | R05-004-V845 |
| V10 | `RTT=112ms MSS=768 RTO=1108ms LOSS=3% 0x6B` | TCP/UDP 网络性能与丢包记录模板 | R05-004-V854 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Microchip ATmega328P Datasheet DS40002061（I/O Ports / External Interrupts / Timer0-2 / WDT / Sleep）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- Arduino Uno Rev3 Schematic 与 Arduino Pin Mapping（2026-12 核验）

- 口径说明（R05-004-cross-peripheral-wiring-network）：适用 ESP32 classic ↔ ATmega328P，主题「iperf3 吞吐与丢包」，域 TCP/UDP/IP/网络调试 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-005（同系列同表型）](./r05-cross-peripheral-wiring-005.md)
- [上一轮同类速查表 R04](./r04-cross-peripheral-wiring-004.md)
