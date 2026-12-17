---
title: "跨平台错误码对照｜ESP32 classic ↔ ATtiny 模块接线速查表：MQTT CONNECT 与 Clean Session（ESP32 classic ↔ ATtiny · R05-001）"
description: "ESP32 classic ↔ ATtiny 模块接线速查表：MQTT CONNECT 与 Clean Session；适用 ESP32 classic ↔ ATtiny 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-error"
  - "topic/mqtt"
  - "mqtt"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-error"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ ATtiny / ESP32 classic ↔ ATtiny / ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）"
---

# 跨平台错误码对照｜ESP32 classic ↔ ATtiny 模块接线速查表：MQTT CONNECT 与 Clean Session（ESP32 classic ↔ ATtiny · R05-001）

> **适用型号/版本**：ESP32 classic ↔ ATtiny（代表：ESP32 classic ↔ ATtiny）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-001 ｜ **本页**：R05-001-cross-error-wiring-mqtt

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ATtiny
- 芯片/内核：Xtensa LX6 双核 240 MHz / 8-bit AVR（经典 tinyAVR 与 tinyAVR 0/1/2 系列）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / ATtiny85：8 KB Flash/512 B SRAM/512 B EEPROM；ATtiny1616：16 KB Flash/2 KB SRAM/256 B EEPROM；ATtiny3216：32 KB Flash/2 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 MQTT/HTTP/应用协议：MQTT CONNECT 与 Clean Session
- 能力口径A：ESP32 classic 的 MQTT/HTTP/应用协议 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。
- 能力口径B：ATtiny 的 MQTT/HTTP/应用协议 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。
- 表型/平台组：模块接线（cross-platform / cross-error）
- 核验日期：2026-12-16
- 本页编号：R05-001-cross-error-wiring-mqtt

## 12 个核心要点

1. **跨平台对照范围｜跨平台错误码对照：ESP32 classic ↔ ATtiny**：本页比较 ESP32 classic 与 ATtiny 在「MQTT CONNECT 与 Clean Session」（MQTT/HTTP/应用协议）上的真实差异，核验日期 2026-12-16，本篇编号 R05-001-cross-error-wiring-mqtt；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） 与 ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：ESP32 classic：运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调。（ESP32 classic 的 MQTT/HTTP/应用协议 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。）；ATtiny：无片内 TCP/IP 与 MQTT 协议栈，本页经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控用 avr-gcc 14.2 + avr-libc 2.2.0 小缓冲行状态机解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP 或 mbedTLS。（ATtiny 的 MQTT/HTTP/应用协议 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否需电平转换/AT 网关/W5500/证书与协议栈移植；焦点 eFuse 工厂 MAC 区（EFUSE_RD_REG_BASE） 与 USIDR 移位收发 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：ESP32 classic：GPIO35（仅输入 ADC1_CH7）；GPIO39（仅输入 ADC1_CH3/VN）。ATtiny：UART TXD/RXD（5V TTL；接 3.3V 模组务必分压/电平转换，TX/RX 交叉共地）；SPI SCK/MISO/MOSI/CS（接 W5500/SX1262，独立片选，5V→3.3V 电平转换）。ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V）；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设置顺序对照**：ESP32 classic：SPI_CMD_REG；SPI_USER_REG；DMA_OUT_CONF_REG。ATtiny：USISR；USIDR；DDRB。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Microchip ATtiny25/45/85 Datasheet DS40001770 / ATtiny1616/3216 Datasheet DS40001999 与两侧 SDK 头文件复核复位值和保留位。
5. **API/命令与协议栈调用对照**：ESP32 classic：esp_mqtt_client_unsubscribe()；esp_mqtt_client_reconnect()；命令 `idf.py size-components`。ATtiny：PORTB |= (1 &lt;&lt; PB2)；_delay_us()；命令 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与测试方法**：主表 5 行按「MQTT CONNECT 与 Clean Session」维度并列出 ESP32 classic 与 ATtiny 的引脚/控制器/API/错误/命令事实，代码片段含 ESP32 classic 侧与 ATtiny 侧两份最小示例，复核卡/快照/示例向量均带 R05-001-cross-error-wiring-mqtt 定位码；调试时优先查明 eFuse 工厂 MAC 区（EFUSE_RD_REG_BASE） 与 USIDR 移位收发 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，切勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 MQTT/HTTP/应用协议 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：ESP32 classic 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32 classic 具体频段与天线按 DS；ATtiny 全部无线/网络能力均按外接模组口径，不写成片内射频；无片内 Wi-Fi，本篇经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 寄存器驱动实现环形接收缓冲与 AT 状态机；BLE/蓝牙低功耗（BLE）：ESP32 classic 内置 2.4 GHz BLE 控制器（ESP32 classic；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；ATtiny 无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），avr-gcc 14.2 + avr-libc 2.2.0 侧只实现串口行解析、状态机与重试；若采用 tinyAVR 无硬件 UART 的子型号，需软件串行并降低波特率/校验时序；以太网/LwIP（以太网）：ESP32 classic 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电；ATtiny 无内置以太网 MAC，本篇经 SPI 外接 W5500 以太网控制器，主控采用 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 的 SPCR/SPSR/SPDR 寄存器驱动，通过 GPIO 控制 CS/INT/RST 并访问 W5500 Socket 寄存器；AVR 与 W5500 之间务必做 5V↔3.3V 电平转换；Thread/Zigbee/802.15.4（Thread）：ESP32 classic 无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；ATtiny 无内置 802.15.4，本篇经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 驱动实现命令/事件解析；Thread 入网参数由边界路由器约定，不声称片内 IEEE 802.15.4 能力；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32 classic 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；ATtiny 无内置 Sub-GHz，本篇经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器驱动实现 SPI/GPIO 时序与重试；射频与 LoRaWAN 协议栈由模组完成，OTAA/占空比/接收窗口由主控状态机或模组固件管理；TLS/DTLS/安全连接（TLS）：ESP32 classic 采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；ATtiny 不在 8-bit AVR 上原生运行 mbedTLS/TLS 栈（RAM/Flash 预算不适合多证书链握手），本篇由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设置、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32 classic 采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；ATtiny 无片内 LwIP/IP 协议栈，本篇经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控用 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可在 SPI W5500 上实现 Modbus TCP/小 Socket 服务，但需评估 RAM。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：ESP32 classic：ESP32 模组板载天线/IPEX 座（2.4 GHz 50 Ω）；W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）。ATtiny：ESP-AT Wi-Fi 模组（UART TX/RX，5V→3.3V 电平转换）；W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已测试模块。
9. **错误码/现象与定位方法对照**：ESP32 classic：ESP_ERR_MQTT_DISCONNECTED（Keep Alive 超时或 broker 断开）；ESP_ERR_MQTT_NO_MEM（outbox/发布负载超限）；MQTT CONNACK 0x05（用户名密码/ACL 拒绝）。ATtiny：UART 行缓冲溢出（响应/订阅事件超 AVR RAM）；模组供电跌落重启导致掉线；AT 命令未以 CRLF 结尾或未等待 OK。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 ESP32 classic 的 `idf.py --version` 与 ATtiny 的 `avr-size --format=avr --mcu=attiny85 firmware.elf` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：ESP32 classic：订阅主题采用层级与通配符（+ 单层、# 多层）并校验权限；MQTT over TLS 配 8883 与 CA 证书/主机名校验，重连退避防止惊群，抓包可看 CONNECT/CONNACK/PUBLISH/PUBACK。ATtiny：MQTT over TLS 走 8883 并设置模组 SSL 证书/时间；模组 3.3V 独立供电去耦，天线净空按规格书。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 ESP32 classic 迁到 ATtiny 的 5 步方法与复验**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设置顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 ATtiny 上逐项复验关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-001-cross-error-wiring-mqtt；ESP32 classic 依据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，ATtiny 依据 Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep） 与 Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | ATtiny 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 模块与天线 | ESP32 classic：GPIO35（仅输入 ADC1_CH7） | ATtiny：UART TXD/RXD（5V TTL；接 3.3V 模组必须分压/电平转换，TX/RX 交叉共地） | ESP32 classic 与 ATtiny 的差异：订阅主题使用层级与通配符（+ 单层、# 多层）并校验权限；MQTT over TLS 走 8883 并配置模组 SSL 证书/时间；对照两侧寄存器/接口/命令后再在 ATtiny 侧跑最小验证（MQTT CONNECT 与 Clean Session）。 |
| 总线接线 | ESP32 classic：GPIO39（仅输入 ADC1_CH3/VN） | ATtiny：SPI SCK/MISO/MOSI/CS（接 W5500/SX1262，独立片选，5V→3.3V 电平转换） | ESP32 classic 与 ATtiny 的差异：MQTT over TLS 配 8883 与 CA 证书/主机名校验，重连退避避免惊群，抓包可看 CONNECT/CONNACK/PUBLISH/PUBACK；模组 3.3V 独立供电去耦，天线净空按规格书；对照两侧寄存器/接口/命令后再在 ATtiny 侧跑最小验证（MQTT CONNECT 与 Clean Session）。 |
| 供电/电平/共地 | ESP32 classic：GPIO6–GPIO11（SPI Flash 占用） | ATtiny：I2C SDA/SCL（4.7k 上拉，外接状态屏/传感器，按目标板电平） | ESP32 classic 与 ATtiny 的差异：esp-mqtt 支持 QoS0/1/2、遗嘱（LWT）、Retain、自动重连与事件回调；AVR 经 ESP-AT 网关运行 MQTT 时，先以 115200 8N1 验证 AT OK，再配置 Client ID/账号/Keep Alive 并连接；对照两侧寄存器/接口/命令后再在 ATtiny 侧跑最小验证（MQTT CONNECT 与 Clean Session）。 |
| 保护/隔离/匹配 | ESP32 classic：GPIO16/17（UART2，可作普通 IO） | ATtiny：模块 EN/RST/STATE（GPIO 输出与 INT0/INT1/PCINT 外部中断输入） | ESP32 classic 与 ATtiny 的差异：客户端 ID 需全局唯一，Keep Alive 60 s 常为折中；发布/订阅等待 OK 与事件行，用固定长度环形缓冲（建议 ≤128–256 B）与超时避免阻塞，长 payload 分片或改用短主题；对照两侧寄存器/接口/命令后再在 ATtiny 侧跑最小验证（MQTT CONNECT 与 Clean Session）。 |
| 测量/抓包/验证点 | ESP32 classic：GPIO18/19（VSPI，可作 LEDC/PWM） | ATtiny：5V→3.3V LDO 或电平转换板（模组独立供电共地，留 500 mA 峰值余量） | ESP32 classic 与 ATtiny 的差异：发布负载大小受 outbox 与网络缓冲限制，大包应分片或改用 HTTP；断线指数退避重连，QoS1 处理 PUBACK/重发；对照两侧寄存器/接口/命令后再在 ATtiny 侧跑最小验证（MQTT CONNECT 与 Clean Session）。 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32 classic · R05-001
// 主题: MQTT CONNECT 与 Clean Session
// esp-mqtt 客户端：初始化、事件回调、连接后发布 QoS1 消息
#include "mqtt_client.h"
static void mqtt_event(void *h, esp_event_base_t b, int32_t id, void *data) { (void)h; (void)b; (void)id; (void)data; }
void r05_mqtt_start(void) {
    esp_mqtt_client_config_t cfg = { .broker.address.uri = "mqtt://broker.local:1883",
        .credentials.client_id = "r05-client", .session.keepalive = 60 };
    esp_mqtt_client_handle_t c = esp_mqtt_client_init(&cfg);
    esp_mqtt_client_register_event(c, ESP_EVENT_ANY_ID, mqtt_event, NULL);
    esp_mqtt_client_start(c);
    esp_mqtt_client_publish(c, "dev/telemetry", "hello", 5, 1, 0);
    // 订阅回调里处理 PUBLISH，注意 outbox/缓冲与重连退避；寄存器/接口见 WIFI_MAC/BB 控制器（无线链路由 netif 提供）
}
```

### ATtiny 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · ATtiny · ATtiny · R05-001
 * 主题: MQTT CONNECT 与 Clean Session | SDK: avr-gcc 14.2 + avr-libc 2.2.0 / megaTinyCore 3.x / Arduino IDE（ATTinyCore） */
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
    r05_uart_send("AT+MQTTUSERCFG=0,1,\"client\",\"user\",\"pass\",0,0,\"\"\r\n");
    /* 接收中断/环形缓冲解析 OK/ERROR；5V 系统接 3.3V 模组必须电平转换并共地（USICR） */
}
```

## 使用与核验建议

本表面向 ESP32 classic ↔ ATtiny（ESP32 classic ↔ ATtiny）的「MQTT CONNECT 与 Clean Session」场景，先锁定焦点接口 ESP32 classic：WIFI_MAC/BB 控制器（无线链路由 netif 提供） 与 ESP32 classic：ESP_ERR_MQTT_DISCONNECTED（Keep Alive 超时或 broker 断开），再按对照表规划引脚、电平、协议栈设置、命令与复验点。 本页为跨平台对照，涉及 ESP32 classic 与 ATtiny；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步复验；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-001-cross-error-wiring-mqtt）。

## 易错点与边界条件

- ATtiny：MQTT CONNACK 0x05（用户名密码/ACL 拒绝）（本篇 R05-001-cross-error-wiring-mqtt 观察项）。
- ATtiny：MQTT CONNACK 0x02（Client ID 被拒绝）（本篇 R05-001-cross-error-wiring-mqtt 观察项）。
- ATtiny：Keep Alive 超时断线（未发 PING 或任务阻塞）（本篇 R05-001-cross-error-wiring-mqtt 观察项）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；ATtiny：1.8–5.5 V（按频率降额；ATtiny85 20 MHz 需 4.5–5.5 V），焦点 ESP32 classic：WIFI_MAC/BB 控制器（无线链路由 netif 提供） 的驱动能力、上下拉、耐压与天线匹配按本表数据手册复核，实板异常先断电量测再上电。（本表 R05-001-cross-error-wiring-mqtt）
- 版本边界：R05-001-cross-error-wiring-mqtt 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 ATtiny；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-001-cross-error-wiring-mqtt 迁移前先核对「MQTT CONNECT 与 Clean Session」涉及的 MQTT/HTTP/应用协议 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 ESP32 classic：WIFI_MAC/BB 控制器（无线链路由 netif 提供） 与 ESP32 classic：ESP_ERR_MQTT_DISCONNECTED（Keep Alive 超时或 broker 断开）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-001）

- 任务 A（ESP32 classic ↔ ATtiny）：围绕「MQTT CONNECT 与 Clean Session」在 ESP32 classic：WIFI_MAC/BB 控制器（无线链路由 netif 提供） 上搭建最小测试，记录 `idf.py set-target esp32` 的输出，并比对 `ESP32 classic：SPI_CMD_REG` 的读回值。
- 任务 B：以 ESP32 classic：ESP_ERR_MQTT_DISCONNECTED（Keep Alive 超时或 broker 断开） 作交叉查验，对照 `ESP32 classic：SPI_USER_REG` 与 `ATtiny：ATtiny85 PB4（XTAL2/普通 IO）` 查验电平、天线/射频与协议状态标志，记录 R05-001 实测数据与日志。
- 任务 C：构造「ESP32 classic：ESP_ERR_MQTT_NO_MEM（outbox/发布负载超限）」边界场景，按本篇定位步骤排查并用 `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32 classic ↔ ATtiny｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：MQTT/HTTP/应用协议（交叉八类）｜R05-001｜本表 R05-001-cross-error-wiring-mqtt｜核验人/日期：______。

```bash
# R05-001 复核命令单 | ESP32 classic ↔ ATtiny | ESP32 classic ↔ ATtiny
# 主题: MQTT CONNECT 与 Clean Session | 域: MQTT/HTTP/应用协议 | 焦点: ESP32 classic：WIFI_MAC/BB 控制器（无线链路由 netif 提供）
avr-size --format=avr --mcu=attiny85 firmware.elf
avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i
idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置
idf.py -p /dev/ttyACM0 monitor
echo 'verify R05-001 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | ATtiny：ATtiny85 PB4（XTAL2/普通 IO）；ESP32 classic：GPIO0（strapping/BOOT，上拉） | ATtiny：USICR / ESP32 classic：GPIO35（仅输入 ADC1_CH7） 的复用、电平与天线净空核对 | R05-001-P091 |
| 寄存器/接口与配置值（示例） | ATtiny：USISR / ATtiny：DDRB | 示例位域/配置值 0x56；按 ESP32 Technical Reference Manual v5.3 读回 | R05-001-R310 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 80 ms；超时示例 963 ms；速率档位示例 1650 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-001-T493 |
| 保护/恢复与错误项 | 错误示例：ATtiny：MQTT CONNACK 0x02（Client ID 被拒绝）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-001-E755 |
| 复核命令与证据 | `idf.py size-components` | ESP32 classic ↔ ATtiny；保留日志/抓包/波形/寄存器读回与版本 | R05-001-C144 |

- 本页核对顺序：ATtiny：ATtiny85 PB4（XTAL2/普通 IO） → ATtiny：USISR → ATtiny：MQTT CONNACK 0x02（Client ID 被拒绝） → `idf.py size-components`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-001-cross-error-wiring-mqtt-3343；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ESP32 classic：GPIO35（仅输入 ADC1_CH7）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（MQTT/HTTP/应用协议） | ESP32 classic：GPIO0（strapping/BOOT，上拉） | ATtiny：DDRB | ESP32 classic：esp_mqtt_client_init() | ESP32 classic：ESP_ERR_MQTT_DISCONNECTED（Keep Alive 超时或 broker 断开） | `idf.py set-target esp32` | R05-001-cross-error-wiring-mqtt-S1-5903 |
| 快照 2（MQTT/HTTP/应用协议） | ESP32 classic：GPIO2（strapping，下载模式需注意） | ATtiny：PORTB | ESP32 classic：esp_mqtt_client_register_event() | ESP32 classic：ESP_ERR_MQTT_NO_MEM（outbox/发布负载超限） | `picocom -b 115200 /dev/ttyUSB0` | R05-001-cross-error-wiring-mqtt-S2-9530 |
| 快照 3（MQTT/HTTP/应用协议） | ESP32 classic：GPIO12（strapping，Flash 电压选择，上电勿拉高） | ESP32 classic：WIFI_MAC/BB 控制器（无线链路由 netif 提供） | ESP32 classic：esp_mqtt_client_start() | ATtiny：AT+MQTTCONN 返回 ERROR（broker/端口/认证/网络未就绪） | `avr-gcc -mmcu=attiny85 -Os -DF_CPU=8000000UL -o firmware.elf main.c` | R05-001-cross-error-wiring-mqtt-S3-3839 |
| 快照 4（MQTT/HTTP/应用协议） | ESP32 classic：GPIO15（strapping，Strapping 打印使能） | ESP32 classic：eFuse 工厂 MAC 区（EFUSE_RD_REG_BASE） | ESP32 classic：esp_mqtt_client_publish() | ATtiny：MQTT CONNACK 0x05（用户名密码/ACL 拒绝） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R05-001-cross-error-wiring-mqtt-S4-1841 |
| 快照 5（MQTT/HTTP/应用协议） | ESP32 classic：GPIO34（仅输入 ADC1_CH6） | ESP32 classic：SPI_CMD_REG | ESP32 classic：esp_mqtt_client_subscribe() | ATtiny：MQTT CONNACK 0x02（Client ID 被拒绝） | `avr-size --format=avr --mcu=attiny85 firmware.elf` | R05-001-cross-error-wiring-mqtt-S5-8045 |
| 快照 6（MQTT/HTTP/应用协议） | ESP32 classic：GPIO35（仅输入 ADC1_CH7） | ESP32 classic：SPI_USER_REG | ATtiny：DDRB /= (1 &lt;&lt; PB2) | ATtiny：Keep Alive 超时断线（未发 PING 或任务阻塞） | `avrdude -c usbasp -p t85 -U flash:w:firmware.hex:i` | R05-001-cross-error-wiring-mqtt-S6-5931 |
| 快照 7（MQTT/HTTP/应用协议） | ATtiny：ATtiny85 PB0（MOSI/SDA/OC0A/ADC0） | ESP32 classic：DMA_OUT_CONF_REG | ATtiny：PORTB &= ~(1 &lt;&lt; PB2) | ESP32 classic：ESP_ERR_MQTT_NO_FREE_CLIENT（客户端句柄耗尽） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-001-cross-error-wiring-mqtt-S7-1390 |
| 快照 8（MQTT/HTTP/应用协议） | ATtiny：ATtiny85 PB1（MISO/OC0B/OC1A/ADC1） | ATtiny：USICR | ATtiny：PORTB /= (1 &lt;&lt; PB2) | ESP32 classic：ESP_ERR_MQTT_CONNECT_FAILED（TCP/TLS 建连失败） | `idf.py -p /dev/ttyACM0 monitor` | R05-001-cross-error-wiring-mqtt-S8-9017 |
| 快照 9（MQTT/HTTP/应用协议） | ATtiny：ATtiny85 PB2（SCK/SCL/INT0） | ATtiny：USISR | ATtiny：_delay_us() | ESP32 classic：ESP_ERR_MQTT_DISCONNECTED（Keep Alive 超时或 broker 断开） | `idf.py size-components` | R05-001-cross-error-wiring-mqtt-S9-9257 |
| 快照 10（MQTT/HTTP/应用协议） | ATtiny：ATtiny85 PB3（XTAL1/普通 IO） | ATtiny：USIDR | ATtiny：USICR 配置 USI 时钟/模式 | ESP32 classic：ESP_ERR_MQTT_NO_MEM（outbox/发布负载超限） | `idf.py --version` | R05-001-cross-error-wiring-mqtt-S10-6271 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CLIENT_ID=r05-491 TOPIC=dev/B2/telemetry QOS=1 KEEPALIVE=49s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-001-V856 |
| V2 | `CLIENT_ID=r05-426 TOPIC=dev/6B/telemetry QOS=2 KEEPALIVE=105s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-001-V011 |
| V3 | `CLIENT_ID=r05-209 TOPIC=dev/4D/telemetry QOS=1 KEEPALIVE=55s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-001-V629 |
| V4 | `CLIENT_ID=r05-355 TOPIC=dev/57/telemetry QOS=2 KEEPALIVE=45s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-001-V216 |
| V5 | `CLIENT_ID=r05-755 TOPIC=dev/91/telemetry QOS=1 KEEPALIVE=97s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-001-V959 |
| V6 | `CLIENT_ID=r05-205 TOPIC=dev/A3/telemetry QOS=2 KEEPALIVE=104s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-001-V385 |
| V7 | `CLIENT_ID=r05-527 TOPIC=dev/F4/telemetry QOS=1 KEEPALIVE=77s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-001-V706 |
| V8 | `CLIENT_ID=r05-354 TOPIC=dev/17/telemetry QOS=2 KEEPALIVE=33s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-001-V320 |
| V9 | `CLIENT_ID=r05-147 TOPIC=dev/F2/telemetry QOS=1 KEEPALIVE=94s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-001-V446 |
| V10 | `CLIENT_ID=r05-193 TOPIC=dev/09/telemetry QOS=2 KEEPALIVE=59s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-001-V572 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Microchip ATtiny25/45/85 Datasheet DS40001770（Ports/Interrupts/Timer0,1/WDT/Sleep）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- Microchip ATtiny1616/3216 Datasheet DS40001999（Ports/Interrupts/TCA/TCB/UPDI）

- 口径说明（R05-001-cross-error-wiring-mqtt）：适用 ESP32 classic ↔ ATtiny，主题「MQTT CONNECT 与 Clean Session」，域 MQTT/HTTP/应用协议 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-002（同系列同表型）](./r05-cross-error-wiring-002.md)
- [上一轮同类速查表 R04](./r04-cross-error-wiring-001.md)
