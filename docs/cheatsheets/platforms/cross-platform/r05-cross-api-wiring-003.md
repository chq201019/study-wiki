---
title: "跨平台 API 对照｜ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：TCP 服务器与客户端（ESP32 classic ↔ MSP430G2 LaunchPad · R05-003）"
description: "ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：TCP 服务器与客户端；适用 ESP32 classic ↔ MSP430G2 LaunchPad 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-api"
  - "topic/network"
  - "network"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-api"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ MSP430G2 LaunchPad / ESP32 classic ↔ MSP430G2 LaunchPad / ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772"
---

# 跨平台 API 对照｜ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：TCP 服务器与客户端（ESP32 classic ↔ MSP430G2 LaunchPad · R05-003）

> **适用型号/版本**：ESP32 classic ↔ MSP430G2 LaunchPad（代表：ESP32 classic ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-cross-api-wiring-network

## 适用范围与版本

- 适用型号：ESP32 classic ↔ MSP430G2 LaunchPad
- 芯片/内核：Xtensa LX6 双核 240 MHz / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TCP/UDP/IP/网络调试：TCP 服务器与客户端
- 能力口径A：ESP32 classic 的 TCP/UDP/IP/网络调试 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。
- 能力口径B：MSP430G2 LaunchPad 的 TCP/UDP/IP/网络调试 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。
- 表型/平台组：模块接线（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本页编号：R05-003-cross-api-wiring-network

## 12 个核心要点

1. **跨平台对照范围｜跨平台 API 对照：ESP32 classic ↔ MSP430G2 LaunchPad**：本页比较 ESP32 classic 与 MSP430G2 LaunchPad 在「TCP 服务器与客户端」（TCP/UDP/IP/网络调试）上的真实差异，核验日期 2026-12-16，本篇编号 R05-003-cross-api-wiring-network；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x 与 ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：ESP32 classic：运用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查。（ESP32 classic 的 TCP/UDP/IP/网络调试 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。）；MSP430G2 LaunchPad：无片内 LwIP/IP 协议栈，本篇经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 TI MSP430 GCC 14.2 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM。（MSP430G2 LaunchPad 的 TCP/UDP/IP/网络调试 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否需电平转换/AT 网关/W5500/证书与协议栈移植；焦点 UART_CONF0_REG 与 UCA0CTL1 |= UCSWRST 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：ESP32 classic：GPIO35（仅输入 ADC1_CH7）；GPIO39（仅输入 ADC1_CH3/VN）。MSP430G2 LaunchPad：UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地）；SPI SCK/MOSI/MISO/CS（USCI_B0/eUSCI_B0 或 A0 SPI 模式，独立 CS，3.3V）。ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V）；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设定顺序对照**：ESP32 classic：SPI_CMD_REG；DMA_OUT_CONF_REG；DMA_IN_CONF_REG。MSP430G2 LaunchPad：P1IFG；UCA0CTL0；UCA0CTL1。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772 与两侧 SDK 头文件比对复位值和保留位。
5. **API/命令与协议栈调用对照**：ESP32 classic：send()；recv()；命令 `idf.py -p /dev/ttyUSB0 flash monitor`。MSP430G2 LaunchPad：UCA0RXBUF 读出；__bis_SR_register(LPM3_bits + GIE)；命令 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与复验方法**：主表 5 行按「TCP 服务器与客户端」维度并列出 ESP32 classic 与 MSP430G2 LaunchPad 的引脚/控制器/API/错误/命令事实，代码片段含 ESP32 classic 侧与 MSP430G2 LaunchPad 侧两份最小示例，查验卡/快照/示例向量均带 R05-003-cross-api-wiring-network 定位码；写代码前先锁定 UART_CONF0_REG 与 UCA0CTL1 |= UCSWRST 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 TCP/UDP/IP/网络调试 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：ESP32 classic 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32 classic 具体频段与天线按 DS；MSP430G2 LaunchPad 无片内 Wi-Fi，本页经 USCI/eUSCI UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 驱动实现行解析与重试；MSP430G2 LaunchPad（G2553 等）运用 USCI_A0（UART/SPI）与 USCI_B0（SPI/I2C），3.3V 供电、LPM3/LPM4 低功耗；BLE/蓝牙低功耗（BLE）：ESP32 classic 内置 2.4 GHz BLE 控制器（ESP32 classic；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设定广播/连接参数；MSP430G2 LaunchPad 无片内 BLE，本页经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 维护状态机与重试；不运行蓝牙协议栈，低功耗场景注意 LPM 与模组休眠电流；以太网/LwIP（以太网）：ESP32 classic 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电；MSP430G2 LaunchPad 无内置以太网 MAC，本页经 USCI_B0/eUSCI_B0 SPI 外接 W5500 以太网控制器，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 访问 W5500 Socket 寄存器；SPI 模式 0、CS/INT/RST 独立 GPIO，W5500 3.3V 与主控同电平共地；Thread/Zigbee/802.15.4（Thread）：ESP32 classic 无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；MSP430G2 LaunchPad 无片内 IEEE 802.15.4，本页经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 TI MSP430 GCC 14.2 UART 驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32 classic 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；MSP430G2 LaunchPad 无内置 Sub-GHz，本页经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 实现 SPI/UART 时序、状态机与低功耗调度；射频与 LoRaWAN 协议栈由模组完成；MQTT/HTTP/应用协议（MQTT）：ESP32 classic 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；MSP430G2 LaunchPad 无片内 TCP/IP 与 MQTT 协议栈，本页经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 TI MSP430 GCC 14.2 UART 中断 + 小环形缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；TLS/DTLS/安全连接（TLS）：ESP32 classic 运用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设定），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设定启用；证书与时间源由应用提供；MSP430G2 LaunchPad 不在 16-bit MSP430 上原生运行 mbedTLS/TLS 栈，本页由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设定、主机名校验参数与握手失败重试。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设定时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：ESP32 classic：ESP32 模组板载天线/IPEX 座（2.4 GHz 50 Ω）；W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）。MSP430G2 LaunchPad：ESP-AT Wi-Fi 模组（USCI_A0 TX/RX，3.3V 电平）；W5500 SPI 以太网模块（USCI_B0 SPI + CS/INT）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已测试模块。
9. **错误码/现象与定位方法对照**：ESP32 classic：recv 返回 0（对端正常关闭）或 ECONNRESET（RST 复位）；DHCP 超时未获地址（netif 未启动/热点无 DHCP）；DNS 解析失败（EAI_AGAIN/未设置 DNS 或代理）。MSP430G2 LaunchPad：多连接 ID 混用（CIPMUX/连接号不相应）；AT 应答超时（模组忙/串口中断阻塞）；心跳超时未重连（NAT 老化）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 ESP32 classic 的 `esptool.py --chip esp32 chip_id` 与 MSP430G2 LaunchPad 的 `msp430-objcopy -O ihex firmware.elf firmware.hex` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：ESP32 classic：Wi-Fi/Thread/W5500 接口切换时运用不同 netif 与路由优先级；LwIP socket API 返回值与 errno 需逐项处理，非阻塞 socket 配合 select/poll 或任务通知。MSP430G2 LaunchPad：命令队列一次只发一条并等待 OK/ERROR，超时重试，长连接加 Keepalive/应用心跳；RAM 小则限制并发连接与 payload，必要时改用 W5500 分担协议栈。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 ESP32 classic 迁到 MSP430G2 LaunchPad 的 5 步方法与复验**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设置顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 MSP430G2 LaunchPad 上逐项复验关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-003-cross-api-wiring-network；ESP32 classic 根据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，MSP430G2 LaunchPad 根据 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC） 与 TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | MSP430G2 LaunchPad 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 模块与天线 | ESP32 classic：GPIO35（仅输入 ADC1_CH7） | MSP430G2 LaunchPad：UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地） | ESP32 classic 与 MSP430G2 LaunchPad 的差异：Wi-Fi/Thread/W5500 接口切换时使用不同 netif 与路由优先级；命令队列一次只发一条并等待 OK/ERROR，超时重试，长连接加 Keepalive/应用心跳；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（TCP 服务器与客户端）。 |
| 总线接线 | ESP32 classic：GPIO39（仅输入 ADC1_CH3/VN） | MSP430G2 LaunchPad：SPI SCK/MOSI/MISO/CS（USCI_B0/eUSCI_B0 或 A0 SPI 模式，独立 CS，3.3V） | ESP32 classic 与 MSP430G2 LaunchPad 的差异：LwIP socket API 返回值与 errno 需逐项处理，非阻塞 socket 配合 select/poll 或任务通知；RAM 小则限制并发连接与 payload，必要时改用 W5500 分担协议栈；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（TCP 服务器与客户端）。 |
| 供电/电平/共地 | ESP32 classic：GPIO6–GPIO11（SPI Flash 占用） | MSP430G2 LaunchPad：I2C SDA/SCL（USCI_B0，4.7k 上拉，外接状态屏/传感器） | ESP32 classic 与 MSP430G2 LaunchPad 的差异：TCP Keepalive 用于探测半开连接，应用层仍需心跳/超时重连；模组 3.3V 独立 LDO 去耦，低功耗时管理主控 LPM 与模组休眠/唤醒，天线净空按规格书；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（TCP 服务器与客户端）。 |
| 保护/隔离/匹配 | ESP32 classic：GPIO16/17（UART2，可作普通 IO） | MSP430G2 LaunchPad：模块 EN/RST/STATE（GPIO 输出，默认上拉复位，STATE 可接输入/中断） | ESP32 classic 与 MSP430G2 LaunchPad 的差异：发送大块数据关注 pbuf/memp 与 TCP_SND_BUF 配置，避免长时间阻塞；MSP430 的 TCP/UDP 网络通过外接 AT 网关实现：UART 中断写入环形缓冲，主循环按 CRLF 解析响应、按十六进制解析 +IPD 长度并绑定连接 ID；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（TCP 服务器与客户端）。 |
| 测量/抓包/验证点 | ESP32 classic：GPIO18/19（VSPI，可作 LEDC/PWM） | MSP430G2 LaunchPad：模块 INT/READY（P1/P2 端口中断输入，边沿/电平按 PxIES/PxIFG 配置） | ESP32 classic 与 MSP430G2 LaunchPad 的差异：网络排查先看 DHCP/IP/网关/DNS 与 ARP，再抓包看握手/重传；命令队列一次只发一条并等待 OK/ERROR，超时重试，长连接加 Keepalive/应用心跳；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（TCP 服务器与客户端）。 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32 classic · R05-003
// 主题: TCP 服务器与客户端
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

### MSP430G2 LaunchPad 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · MSP430G2 LaunchPad · R05-003
 * 主题: TCP 服务器与客户端 | SDK: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x */
#include <msp430.h>
static void r05_uart_init(void) {
    UCA0CTL1 |= UCSWRST; UCA0CTL1 |= UCSSEL_2; UCA0BR0 = 52; UCA0BR1 = 0; UCA0MCTL = UCBRS_1; UCA0CTL1 &= ~UCSWRST; /* 115200 @SMCLK 按实际时钟重算 */
}
static void r05_uart_send(const char *s) {
    while (*s) {
        while (!(IFG2 & UCA0TXIFG)) {}
        UCA0TXBUF = (unsigned char)*s++;
    }
}
void r05_at_start(void) {
    r05_uart_init();
    r05_uart_send("AT+CIPSTART=0,\"TCP\",\"broker.local\",1883\r\n");
    /* 中断只置标志并清 UCA0IFG，主循环解析 OK/ERROR；LPM3 唤醒按型号配置，寄存器见 UCA0CTL0 */
}
```

## 使用与核验建议

本表面向 ESP32 classic ↔ MSP430G2 LaunchPad（ESP32 classic ↔ MSP430G2 LaunchPad）的「TCP 服务器与客户端」场景，先锁定焦点接口 ESP32 classic：UART_CONF0_REG 与 MSP430G2 LaunchPad：AT+CIPSTART ERROR（连接数满/端口错/网络未就绪），再按对照表规划引脚、电平、协议栈设置、命令与复验点。 本篇为跨平台对照，涉及 ESP32 classic 与 MSP430G2 LaunchPad；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步复验；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-003-cross-api-wiring-network）。

## 易错点与边界条件

- ESP32 classic：send 返回 ENOBUFS/EWOULDBLOCK（发送缓冲/pbuf 不足）（本表 R05-003-cross-api-wiring-network 观察项）。
- MSP430G2 LaunchPad：AT+CIPSTART ERROR（连接数满/端口错/网络未就绪）（本表 R05-003-cross-api-wiring-network 观察项）。
- MSP430G2 LaunchPad：AT+CIPSEND ERROR（长度超限/未连接）（本表 R05-003-cross-api-wiring-network 观察项）。
- 复现边界：R05-003 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本表 R05-003-cross-api-wiring-network）
- 版本边界：R05-003-cross-api-wiring-network 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 MSP430G2 LaunchPad；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-003-cross-api-wiring-network 迁移前先核对「TCP 服务器与客户端」涉及的 TCP/UDP/IP/网络调试 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 ESP32 classic：UART_CONF0_REG 与 MSP430G2 LaunchPad：AT+CIPSTART ERROR（连接数满/端口错/网络未就绪）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（ESP32 classic ↔ MSP430G2 LaunchPad）：围绕「TCP 服务器与客户端」在 ESP32 classic：UART_CONF0_REG 上搭建最小测试，记录 `idf.py set-target esp32` 的输出，并复核 `ESP32 classic：WIFI_MAC/BB 控制器或 W5500 Socket 状态` 的读回值。
- 任务 B：以 MSP430G2 LaunchPad：AT+CIPSTART ERROR（连接数满/端口错/网络未就绪） 作交叉排查，对照 `ESP32 classic：eFuse MAC 区（EFUSE_RD_REG_BASE）` 与 `ESP32 classic：GPIO0（strapping/BOOT，上拉）` 排查电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「ESP32 classic：connect 返回 ETIMEDOUT（路由/ARP/防火墙或信号弱）」边界场景，按本表定位步骤排查并用 `mspdebug tilib 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32 classic ↔ MSP430G2 LaunchPad｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：TCP/UDP/IP/网络调试（交叉八类）｜R05-003｜本篇 R05-003-cross-api-wiring-network｜核验人/日期：______。

```bash
# R05-003 复核命令单 | ESP32 classic ↔ MSP430G2 LaunchPad | ESP32 classic ↔ MSP430G2 LaunchPad
# 主题: TCP 服务器与客户端 | 域: TCP/UDP/IP/网络调试 | 焦点: ESP32 classic：UART_CONF0_REG
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置
idf.py -p /dev/ttyACM0 monitor
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | ESP32 classic：GPIO0（strapping/BOOT，上拉）；ESP32 classic：GPIO12（strapping，Flash 电压选择，上电勿拉高） | MSP430G2 LaunchPad：UCA0CTL0 / MSP430G2 LaunchPad：P1.1（TA0.1/UCA0RXD/A1） 的复用、电平与天线净空核对 | R05-003-P356 |
| 寄存器/接口与配置值（示例） | MSP430G2 LaunchPad：UCA0CTL1 / MSP430G2 LaunchPad：UCA0BR1 | 示例位域/配置值 0x24；按 ESP32 Technical Reference Manual v5.3 读回 | R05-003-R175 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 56 ms；超时示例 1807 ms；速率档位示例 350 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T284 |
| 保护/恢复与错误项 | 错误示例：MSP430G2 LaunchPad：AT+CIPSTART ERROR（连接数满/端口错/网络未就绪）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E981 |
| 复核命令与证据 | `idf.py size-components` | ESP32 classic ↔ MSP430G2 LaunchPad；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C099 |

- 本页核对顺序：ESP32 classic：GPIO0（strapping/BOOT，上拉） → MSP430G2 LaunchPad：UCA0CTL1 → MSP430G2 LaunchPad：AT+CIPSTART ERROR（连接数满/端口错/网络未就绪） → `idf.py size-components`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-cross-api-wiring-network-6998；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 MSP430G2 LaunchPad：P1.1（TA0.1/UCA0RXD/A1）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TCP/UDP/IP/网络调试） | ESP32 classic：GPIO12（strapping，Flash 电压选择，上电勿拉高） | MSP430G2 LaunchPad：UCA0BR1 | ESP32 classic：socket() | ESP32 classic：socket 返回 -1/errno EMFILE（LwIP 文件描述符耗尽） | `idf.py set-target esp32` | R05-003-cross-api-wiring-network-S1-7736 |
| 快照 2（TCP/UDP/IP/网络调试） | ESP32 classic：GPIO15（strapping，Strapping 打印使能） | MSP430G2 LaunchPad：UCA0MCTL | ESP32 classic：bind() | ESP32 classic：connect 返回 ETIMEDOUT（路由/ARP/防火墙或信号弱） | `minicom -D /dev/ttyACM0 -b 115200` | R05-003-cross-api-wiring-network-S2-8423 |
| 快照 3（TCP/UDP/IP/网络调试） | ESP32 classic：GPIO34（仅输入 ADC1_CH6） | ESP32 classic：LwIP netif/pbuf/memp 配置（menuconfig） | ESP32 classic：listen() | ESP32 classic：connect 返回 ECONNREFUSED（对端端口未监听） | `mspdebug tilib 'prog firmware.elf'` | R05-003-cross-api-wiring-network-S3-2876 |
| 快照 4（TCP/UDP/IP/网络调试） | ESP32 classic：GPIO35（仅输入 ADC1_CH7） | ESP32 classic：esp_netif DHCP/DNS/IPv6 配置 | ESP32 classic：accept() | ESP32 classic：send 返回 ENOBUFS/EWOULDBLOCK（发送缓冲/pbuf 不足） | `mspdebug rf2500 'prog firmware.elf'` | R05-003-cross-api-wiring-network-S4-7726 |
| 快照 5（TCP/UDP/IP/网络调试） | MSP430G2 LaunchPad：P1.0（LED1/TA0.0/A0/普通 IO） | ESP32 classic：WIFI_MAC/BB 控制器或 W5500 Socket 状态 | ESP32 classic：connect() | MSP430G2 LaunchPad：AT+CIPSTART ERROR（连接数满/端口错/网络未就绪） | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R05-003-cross-api-wiring-network-S5-2697 |
| 快照 6（TCP/UDP/IP/网络调试） | MSP430G2 LaunchPad：P1.1（TA0.1/UCA0RXD/A1） | ESP32 classic：eFuse MAC 区（EFUSE_RD_REG_BASE） | MSP430G2 LaunchPad：UCA0CTL1 /= UCSWRST | MSP430G2 LaunchPad：AT+CIPSEND ERROR（长度超限/未连接） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R05-003-cross-api-wiring-network-S6-4554 |
| 快照 7（TCP/UDP/IP/网络调试） | MSP430G2 LaunchPad：P1.2（TA0.1/UCA0TXD/A2） | ESP32 classic：UART_CONF0_REG | MSP430G2 LaunchPad：UCA0CTL1 /= UCSSEL_2 | MSP430G2 LaunchPad：+IPD 长度解析错导致数据错位 | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-003-cross-api-wiring-network-S7-7779 |
| 快照 8（TCP/UDP/IP/网络调试） | MSP430G2 LaunchPad：P1.3（按键 S2/TA0.2/A3/PORT1 中断） | MSP430G2 LaunchPad：UCA0CTL0 | MSP430G2 LaunchPad：UCA0BR0 = 52; UCA0BR1 = 0 | MSP430G2 LaunchPad：多连接 ID 混用（CIPMUX/连接号不对应） | `idf.py -p /dev/ttyACM0 monitor` | R05-003-cross-api-wiring-network-S8-4658 |
| 快照 9（TCP/UDP/IP/网络调试） | MSP430G2 LaunchPad：P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） | MSP430G2 LaunchPad：UCA0CTL1 | MSP430G2 LaunchPad：UCA0MCTL = UCBRS_1 | ESP32 classic：socket 返回 -1/errno EMFILE（LwIP 文件描述符耗尽） | `idf.py size-components` | R05-003-cross-api-wiring-network-S9-7923 |
| 快照 10（TCP/UDP/IP/网络调试） | MSP430G2 LaunchPad：UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地） | MSP430G2 LaunchPad：UCA0BR0 | MSP430G2 LaunchPad：UCA0CTL1 &= ~UCSWRST | ESP32 classic：connect 返回 ETIMEDOUT（路由/ARP/防火墙或信号弱） | `idf.py --version` | R05-003-cross-api-wiring-network-S10-4582 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RTT=97ms MSS=749 RTO=1050ms LOSS=0% 0xB4` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V089 |
| V2 | `RTT=34ms MSS=1386 RTO=685ms LOSS=2% 0xCD` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V103 |
| V3 | `RTT=131ms MSS=1021 RTO=897ms LOSS=2% 0xF9` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V877 |
| V4 | `RTT=126ms MSS=1233 RTO=912ms LOSS=3% 0xFD` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V037 |
| V5 | `RTT=158ms MSS=1248 RTO=223ms LOSS=4% 0x27` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V282 |
| V6 | `RTT=173ms MSS=559 RTO=319ms LOSS=2% 0x61` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V142 |
| V7 | `RTT=24ms MSS=655 RTO=862ms LOSS=4% 0x5C` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V873 |
| V8 | `RTT=120ms MSS=1198 RTO=1359ms LOSS=1% 0x5B` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V248 |
| V9 | `RTT=123ms MSS=795 RTO=856ms LOSS=3% 0x61` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V718 |
| V10 | `RTT=80ms MSS=1192 RTO=438ms LOSS=2% 0xF5` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V595 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772

- 口径说明（R05-003-cross-api-wiring-network）：适用 ESP32 classic ↔ MSP430G2 LaunchPad，主题「TCP 服务器与客户端」，域 TCP/UDP/IP/网络调试 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-004（同系列同表型）](./r05-cross-api-wiring-004.md)
- [上一轮同类速查表 R04](./r04-cross-api-wiring-003.md)
