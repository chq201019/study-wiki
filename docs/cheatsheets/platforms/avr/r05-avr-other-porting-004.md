---
title: "其他 AVR 移植/验证速查表：从 ESP32-S3 迁到 其他 AVR——AT 模组 MQTT 指令（ESP32-S3 → 其他 AVR · R05-004）"
description: "其他 AVR 移植/验证速查表：AT 模组 MQTT 指令；适用 AT90USB1286 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/移植/验证"
  - "series/avr-other"
  - "topic/mqtt"
  - "mqtt"
  - "round/r05"
category: "硬件速查表"
platform: "avr"
sheet_type: "移植/验证"
series: "avr-other"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "其他 AVR / AT90USB1286 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183"
---

# 其他 AVR 移植/验证速查表：从 ESP32-S3 迁到 其他 AVR——AT 模组 MQTT 指令（ESP32-S3 → 其他 AVR · R05-004）

> **适用型号/版本**：其他 AVR（代表：AT90USB1286）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-004 ｜ **本页**：R05-004-avr-other-porting-mqtt

## 适用范围与版本

- 适用型号：AT90USB1286
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 8-bit AVR（经典 megaAVR 与 megaAVR 0-series）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / ATmega168PA 16 KB/1 KB/512 B；ATmega1284P 128 KB/16 KB/4 KB；ATmega4809 48 KB/6 KB/256 B；AT90USB1286 128 KB/8 KB/4 KB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 MQTT/HTTP/应用协议：AT 模组 MQTT 指令
- 源平台口径：ESP32-S3 的 MQTT/HTTP/应用协议 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。
- 目标平台口径：其他 AVR 的 MQTT/HTTP/应用协议 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。
- 表型/平台组：移植/验证（avr / avr-other）
- 核验日期：2026-12-16
- 本页编号：R05-004-avr-other-porting-mqtt

## 12 个核心要点

1. **迁移范围与版本基线｜从 ESP32-S3 平台迁到 其他 AVR 平台**：本页比较 ESP32-S3 与 其他 AVR 在「AT 模组 MQTT 指令」（MQTT/HTTP/应用协议）上的实现差异，核验日期 2026-12-16，本表编号 R05-004-avr-other-porting-mqtt；源 SDK 基线 ESP-IDF v5.5.x，目标 SDK 基线 avr-gcc 14.2 + avr-libc 2.2.0，源文档 ESP32-S3 Technical Reference Manual v1.7，目标文档 Microchip ATmega48/88/168/328 Datasheet DS40002061、ATmega1284P DS40002065、ATmega4809 DS40002183。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：ESP32-S3：运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调。（ESP32-S3 的 MQTT/HTTP/应用协议 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。）；其他 AVR：无片内 TCP/IP 与 MQTT 协议栈，本页经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控用 avr-gcc 14.2 + avr-libc 2.2.0 小缓冲行状态机解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP 或 mbedTLS。（其他 AVR 的 MQTT/HTTP/应用协议 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 GPIO33–GPIO37（Octal PSRAM 模组占用） 与 UCSR0B |= (1 &lt;&lt; RXCIE0) 分别来自源/目标，逐项校验后再动手改写。
3. **引脚/天线/电平/供电对照**：ESP32-S3：GPIO45/GPIO46（strapping，供电/启动）；GPIO19/GPIO20（USB D-/D+）。其他 AVR：ATmega1284P PD0–PD7（UART/GPIO）；ATmega4809 PB0–PB5（UART/SPI/PWM）。ESP32-S3：3.3 V；GPIO 非 5 V 耐压；其他 AVR：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；建立逐引脚映射表，查验 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：ESP32-S3：SPI_USER_REG；DMA_OUT_CONF_REG。其他 AVR：SPSR；SPDR。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ESP32-S3 Technical Reference Manual v1.7 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：ESP32-S3：esp_mqtt_client_init()；esp_mqtt_client_register_event()；命令 `echo verify`。其他 AVR：while (!(UCSR0A & (1 &lt;&lt; UDRE0)))；UDR0 = c；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设定与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档比对。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：ESP32-S3：发布负载大小受 outbox 与网络缓冲限制，大包应分片或改用 HTTP；其他 AVR：断线指数退避重连，QoS1 处理 PUBACK/重发。对照表 5 行给出引脚/控制器/API/错误/复验维度，查验卡与示例向量带 R05-004-avr-other-porting-mqtt 定位码；先按 实板复验重点 GPIO33–GPIO37（Octal PSRAM 模组占用） 与 UCSR0B |= (1 &lt;&lt; RXCIE0) 建立差异清单，再按行复验，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉查验**：除本域 MQTT/HTTP/应用协议 外，迁移还要查验 Wi-Fi/802.11（Wi-Fi）：ESP32-S3 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-S3 具体频段与天线按 DS；其他 AVR 无片内 Wi-Fi，本页经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 寄存器驱动实现环形接收缓冲与 AT 状态机；其他 AVR（经典 megaAVR 与 megaAVR 0-series 等）按具体型号查验 UART/SPI/TWI 数量与寄存器命名；BLE/蓝牙低功耗（BLE）：ESP32-S3 内置 2.4 GHz BLE 控制器（ESP32-S3；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设定广播/连接参数；其他 AVR 无片内 BLE，本页经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），avr-gcc 14.2 + avr-libc 2.2.0 侧只实现串口行解析、状态机与重试；若采用 tinyAVR 无硬件 UART 的子型号，需软件串行并降低波特率/校验时序；以太网/LwIP（以太网）：ESP32-S3 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电；其他 AVR 无内置以太网 MAC，本页经 SPI 外接 W5500 以太网控制器，主控采用 avr-gcc 14.2 + avr-libc 2.2.0 avr-libc 的 SPCR/SPSR/SPDR 寄存器驱动，通过 GPIO 控制 CS/INT/RST 并访问 W5500 Socket 寄存器；AVR 与 W5500 之间务必做 5V↔3.3V 电平转换；Thread/Zigbee/802.15.4（Thread）：ESP32-S3 无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；其他 AVR 无内置 802.15.4，本页经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 驱动实现命令/事件解析；Thread 入网参数由边界路由器约定，不声称片内 IEEE 802.15.4 能力；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32-S3 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；其他 AVR 无内置 Sub-GHz，本页经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 avr-gcc 14.2 + avr-libc 2.2.0 寄存器驱动实现 SPI/GPIO 时序与重试；射频与 LoRaWAN 协议栈由模组完成，OTAA/占空比/接收窗口由主控状态机或模组固件管理；TLS/DTLS/安全连接（TLS）：ESP32-S3 采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设定），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设定启用；证书与时间源由应用提供；其他 AVR 不在 8-bit AVR 上原生运行 mbedTLS/TLS 栈（RAM/Flash 预算不适合多证书链握手），本页由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设定、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32-S3 采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；其他 AVR 无片内 LwIP/IP 协议栈，本页经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控用 avr-gcc 14.2 + avr-libc 2.2.0 寄存器 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可在 SPI W5500 上实现 Modbus TCP/小 Socket 服务，但需评估 RAM。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：ESP32-S3：SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1）；ESP-AT 外接模组（UART TX/RX/GND）。其他 AVR：BLE 透传模组（UART TX/RX + EN）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：ESP32-S3：ESP_ERR_MQTT_NO_MEM（outbox/发布负载超限）；MQTT CONNACK 0x05（用户名密码/ACL 拒绝）；MQTT CONNACK 0x02（Client ID 被拒绝）。其他 AVR：AT+MQTTCONN 返回 ERROR（broker/端口/认证/网络未就绪）；MQTT CONNACK 0x05（用户名密码/ACL 拒绝）；MQTT CONNACK 0x02（Client ID 被拒绝）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：ESP32-S3：订阅主题运用层级与通配符（+ 单层、# 多层）并校验权限；其他 AVR：MQTT over TLS 走 8883 并设定模组 SSL 证书/时间。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ESP32-S3 Technical Reference Manual v1.7 与目标 SDK 版本查验勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 其他 AVR 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 ESP32-S3 与 其他 AVR 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本篇编号 R05-004-avr-other-porting-mqtt；源侧 ESP32-S3 依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，目标侧 其他 AVR 依据 Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061 与 Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | 其他 AVR 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | ESP32-S3：GPIO45/GPIO46（strapping，供电/启动） | 其他 AVR：ATmega1284P PD0–PD7（UART/GPIO） | 按「AT 模组 MQTT 指令」逐项改写并回归；先查 ESP32-S3 与 其他 AVR 的协议能力口径，再执行验证步骤（R05-004） |
| 控制器实例/寄存器/接口 | ESP32-S3：SPI_USER_REG | 其他 AVR：SPSR | 按「AT 模组 MQTT 指令」逐项改写并回归；先查 ESP32-S3 与 其他 AVR 的协议能力口径，再执行验证步骤（R05-004） |
| API/命令/工具链 | ESP32-S3：esp_mqtt_client_init() | 其他 AVR：while (!(UCSR0A & (1 &lt;&lt; UDRE0))) | 按「AT 模组 MQTT 指令」逐项改写并回归；先查 ESP32-S3 与 其他 AVR 的协议能力口径，再执行验证步骤（R05-004） |
| 错误码/重试/日志 | ESP32-S3：ESP_ERR_MQTT_NO_MEM（outbox/发布负载超限） | 其他 AVR：AT+MQTTCONN 返回 ERROR（broker/端口/认证/网络未就绪） | 按「AT 模组 MQTT 指令」逐项改写并回归；先查 ESP32-S3 与 其他 AVR 的协议能力口径，再执行验证步骤（R05-004） |
| 固件/安全/验证与回归 | ESP32-S3：idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置 | 其他 AVR：avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex | 按「AT 模组 MQTT 指令」逐项改写并回归；先查 ESP32-S3 与 其他 AVR 的协议能力口径，再执行验证步骤（R05-004） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3 · R05-004
// 主题: AT 模组 MQTT 指令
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

### 其他 AVR 侧片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · 其他 AVR · AT90USB1286 · R05-004
 * 主题: AT 模组 MQTT 指令 | SDK: avr-gcc 14.2 + avr-libc 2.2.0 / Arduino Core-avr / megaAVR Core（ATmega4809） */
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

阅读本篇后可按 AT90USB1286 的「AT 模组 MQTT 指令」核对清单复核 ATmega1284P PC0–PC7（I2C/GPIO） 与 UCSR0B /= (1 &lt;&lt; RXCIE0)，以免把其他系列或旧版 SDK 的射频/协议设定套用到本篇对象。 本页给出从 ESP32-S3 平台迁到 其他 AVR 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-004-avr-other-porting-mqtt）。

## 易错点与边界条件

- AT+MQTTCONN 返回 ERROR（broker/端口/认证/网络未就绪）（本表 R05-004-avr-other-porting-mqtt 观察项）。
- MQTT CONNACK 0x05（用户名密码/ACL 拒绝）（本表 R05-004-avr-other-porting-mqtt 观察项）。
- MQTT CONNACK 0x02（Client ID 被拒绝）（本表 R05-004-avr-other-porting-mqtt 观察项）。
- 电气与射频边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；其他 AVR：5 V（多数经典 megaAVR）；ATmega4809 1.8–5.5 V 按频率降额；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「AT 模组 MQTT 指令」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R05-004-avr-other-porting-mqtt）
- 版本边界：R05-004-avr-other-porting-mqtt 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32-S3 平台迁到 其他 AVR 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 ESP32-S3 与 其他 AVR 的 MQTT/HTTP/应用协议 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 ATmega1284P PC0–PC7（I2C/GPIO） 的目标接口与 esp32-s3→avr-other 差异（R05-004-avr-other-porting-mqtt）。
- 步骤 2（控制器/寄存器/接口）：把源侧 SPI_USER_REG 改写为目标侧 SPSR，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-004-avr-other-porting-mqtt）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 esp_mqtt_client_init() 改写为目标侧 while (!(UCSR0A & (1 &lt;&lt; UDRE0)))，重写连接/收发/重试/TLS 证书与 AT+MQTTCONN 返回 ERROR（broker/端口/认证/网络未就绪） 的错误恢复（R05-004-avr-other-porting-mqtt）。
- 步骤 4（工具链/实测/定位）：按目标侧 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-004-avr-other-porting-mqtt）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 其他 AVR 版本、实测数据与遗留差异（R05-004-avr-other-porting-mqtt）。

## R05 无线/网络实作任务单（R05-004）

- 任务 A（AT90USB1286）：围绕「AT 模组 MQTT 指令」在 ATmega1284P PC0–PC7（I2C/GPIO） 上搭建最小复验，记录 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 的输出，并比对 `EIMSK` 的读回值。
- 任务 B：以 UCSR0B /= (1 &lt;&lt; RXCIE0) 作交叉排查，对照 `SMCR` 与 `I2C SDA/SCL（4.7k 上拉，外接状态屏/传感器，按目标板电平）` 排查电平、天线/射频与协议状态标志，记录 R05-004 实测数据与日志。
- 任务 C：构造「模组供电跌落重启导致掉线」边界场景，按本篇定位步骤排查并用 `avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 AT90USB1286｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：MQTT/HTTP/应用协议（交叉八类）｜R05-004｜本篇 R05-004-avr-other-porting-mqtt｜核验人/日期：______。

```bash
# R05-004 复核命令单 | 其他 AVR | AT90USB1286
# 主题: AT 模组 MQTT 指令 | 域: MQTT/HTTP/应用协议 | 焦点: ATmega1284P PC0–PC7（I2C/GPIO）
avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i
avr-objdump -d firmware.elf | grep -A15 __vector_1
picocom -b 115200 /dev/ttyUSB0
avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c
echo 'verify R05-004 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | UART TXD/RXD（5V TTL；接 3.3V 模组必须分压/电平转换，TX/RX 交叉共地）；I2C SDA/SCL（4.7k 上拉，外接状态屏/传感器，按目标板电平） | SPSR / ATmega1284P PD0–PD7（UART/GPIO） 的复用、电平与天线净空核对 | R05-004-P200 |
| 寄存器/接口与配置值（示例） | SPSR / TWBR | 示例位域/配置值 0x46；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R05-004-R884 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 59 ms；超时示例 1966 ms；速率档位示例 1100 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-004-T086 |
| 保护/恢复与错误项 | 错误示例：MQTT CONNACK 0x05（用户名密码/ACL 拒绝）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-004-E474 |
| 复核命令与证据 | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | AT90USB1286；保留日志/抓包/波形/寄存器读回与版本 | R05-004-C802 |

- 本页核对顺序：UART TXD/RXD（5V TTL；接 3.3V 模组必须分压/电平转换，TX/RX 交叉共地） → SPSR → MQTT CONNACK 0x05（用户名密码/ACL 拒绝） → `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-004-avr-other-porting-mqtt-1206；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ATmega1284P PD0–PD7（UART/GPIO）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（MQTT/HTTP/应用协议） | UART TXD/RXD（5V TTL；接 3.3V 模组必须分压/电平转换，TX/RX 交叉共地） | UDR0 | UBRR0L = 8 | UART 行缓冲溢出（响应/订阅事件超 AVR RAM） | `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` | R05-004-avr-other-porting-mqtt-S1-0719 |
| 快照 2（MQTT/HTTP/应用协议） | SPI SCK/MISO/MOSI/CS（接 W5500/SX1262，独立片选，5V→3.3V 电平转换） | UCSR0A | while (!(UCSR0A & (1 &lt;&lt; UDRE0))) | 模组供电跌落重启导致掉线 | `avrdude -c usbasp -p m168p -U flash:w:firmware.hex:i` | R05-004-avr-other-porting-mqtt-S2-6847 |
| 快照 3（MQTT/HTTP/应用协议） | I2C SDA/SCL（4.7k 上拉，外接状态屏/传感器，按目标板电平） | UCSR0B | UDR0 = c | AT 命令未以 CRLF 结尾或未等待 OK | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | R05-004-avr-other-porting-mqtt-S3-8692 |
| 快照 4（MQTT/HTTP/应用协议） | 模块 EN/RST/STATE（GPIO 输出与 INT0/INT1/PCINT 外部中断输入） | UCSR0C | ISR(USART0_RX_vect) | AT+MQTTCONN 返回 ERROR（broker/端口/认证/网络未就绪） | `picocom -b 115200 /dev/ttyUSB0` | R05-004-avr-other-porting-mqtt-S4-4965 |
| 快照 5（MQTT/HTTP/应用协议） | 5V→3.3V LDO 或电平转换板（模组独立供电共地，留 500 mA 峰值余量） | UBRR0L | SPCR /= (1 &lt;&lt; SPE) / (1 &lt;&lt; MSTR) | MQTT CONNACK 0x05（用户名密码/ACL 拒绝） | `avr-gcc -mmcu=atmega1284p -Os -DF_CPU=16000000UL -o firmware.elf main.c` | R05-004-avr-other-porting-mqtt-S5-6820 |
| 快照 6（MQTT/HTTP/应用协议） | ANT 天线净空与 50 Ω 匹配（模组板载天线/IPEX，远离金属与电源） | UBRR0H | SPDR = byte; while (!(SPSR & (1 &lt;&lt; SPIF))) | MQTT CONNACK 0x02（Client ID 被拒绝） | `avr-gcc -mmcu=atmega4809 -Os -DF_CPU=16000000UL -o firmware.elf main.c` | R05-004-avr-other-porting-mqtt-S6-8879 |
| 快照 7（MQTT/HTTP/应用协议） | ISP 下载口 MOSI/MISO/SCK/RESET（6-pin/10-pin，按板卡原理图） | USART0_RX_vect | TWCR = (1 &lt;&lt; TWINT) / (1 &lt;&lt; TWEN) | Keep Alive 超时断线（未发 PING 或任务阻塞） | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R05-004-avr-other-porting-mqtt-S7-3899 |
| 快照 8（MQTT/HTTP/应用协议） | 晶振/复位/电源去耦（100nF 靠近 VCC，复位 10k 上拉，按板卡原理图） | USART0_UDRE_vect | UCSR0B /= (1 &lt;&lt; RXEN0) / (1 &lt;&lt; TXEN0) | AT+MQTTPUB ERROR（未连接/负载超长） | `avr-size --format=avr --mcu=atmega1284p firmware.elf` | R05-004-avr-other-porting-mqtt-S8-2625 |
| 快照 9（MQTT/HTTP/应用协议） | USB-TTL 调试串口 TX/RX/GND（5V 或 3.3V 按目标板，禁止与 ISP 同时驱动） | SPCR | UCSR0B /= (1 &lt;&lt; RXCIE0) | UART 行缓冲溢出（响应/订阅事件超 AVR RAM） | `avrdude -c usbasp -p m1284p -U flash:w:firmware.hex:i` | R05-004-avr-other-porting-mqtt-S9-0425 |
| 快照 10（MQTT/HTTP/应用协议） | ATmega1284P PB0–PB7（SPI/定时器） | SPSR | UBRR0L = 8 | 模组供电跌落重启导致掉线 | `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` | R05-004-avr-other-porting-mqtt-S10-4896 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CLIENT_ID=r05-380 TOPIC=dev/A0/telemetry QOS=1 KEEPALIVE=107s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-004-V796 |
| V2 | `CLIENT_ID=r05-236 TOPIC=dev/EB/telemetry QOS=2 KEEPALIVE=71s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-004-V954 |
| V3 | `CLIENT_ID=r05-357 TOPIC=dev/A9/telemetry QOS=1 KEEPALIVE=70s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-004-V748 |
| V4 | `CLIENT_ID=r05-591 TOPIC=dev/D3/telemetry QOS=2 KEEPALIVE=102s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-004-V611 |
| V5 | `CLIENT_ID=r05-590 TOPIC=dev/60/telemetry QOS=1 KEEPALIVE=49s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-004-V619 |
| V6 | `CLIENT_ID=r05-442 TOPIC=dev/D0/telemetry QOS=2 KEEPALIVE=119s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-004-V508 |
| V7 | `CLIENT_ID=r05-479 TOPIC=dev/47/telemetry QOS=1 KEEPALIVE=63s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-004-V003 |
| V8 | `CLIENT_ID=r05-999 TOPIC=dev/40/telemetry QOS=2 KEEPALIVE=46s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-004-V728 |
| V9 | `CLIENT_ID=r05-133 TOPIC=dev/8B/telemetry QOS=1 KEEPALIVE=34s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-004-V429 |
| V10 | `CLIENT_ID=r05-296 TOPIC=dev/53/telemetry QOS=2 KEEPALIVE=102s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-004-V198 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Microchip ATmega48A/48PA/88A/88PA/168A/168PA/328/P Datasheet DS40002061
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- Microchip ATmega1284P Datasheet DS40002065 与 ATmega4809 Datasheet DS40002183

- 口径说明（R05-004-avr-other-porting-mqtt）：适用 AT90USB1286，主题「AT 模组 MQTT 指令」，域 MQTT/HTTP/应用协议 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-005（同系列同表型）](./r05-avr-other-porting-005.md)
- [上一轮同类速查表 R04](./r04-avr-other-porting-004.md)
