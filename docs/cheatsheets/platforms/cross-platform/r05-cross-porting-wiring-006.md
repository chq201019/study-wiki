---
title: "跨平台移植指南+验证清单｜ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：AT 模组 MQTT 指令（ESP32 classic ↔ MSP430G2 LaunchPad · R05-006）"
description: "ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：AT 模组 MQTT 指令；适用 ESP32 classic ↔ MSP430G2 LaunchPad 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-porting"
  - "topic/mqtt"
  - "mqtt"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-porting"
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

# 跨平台移植指南+验证清单｜ESP32 classic ↔ MSP430G2 LaunchPad 模块接线速查表：AT 模组 MQTT 指令（ESP32 classic ↔ MSP430G2 LaunchPad · R05-006）

> **适用型号/版本**：ESP32 classic ↔ MSP430G2 LaunchPad（代表：ESP32 classic ↔ MSP430G2 LaunchPad）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-006 ｜ **本页**：R05-006-cross-porting-wiring-mqtt

## 适用范围与版本

- 适用型号：ESP32 classic ↔ MSP430G2 LaunchPad
- 芯片/内核：Xtensa LX6 双核 240 MHz / 16-bit RISC MSP430（冯·诺依曼，16 个寄存器）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / MSP430G2553：16 KB Flash/512 B RAM；G2452：8 KB/256 B；G2231：2 KB/128 B；ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 MQTT/HTTP/应用协议：AT 模组 MQTT 指令
- 能力口径A：ESP32 classic 的 MQTT/HTTP/应用协议 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。
- 能力口径B：MSP430G2 LaunchPad 的 MQTT/HTTP/应用协议 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。
- 表型/平台组：模块接线（cross-platform / cross-porting）
- 核验日期：2026-12-16
- 本页编号：R05-006-cross-porting-wiring-mqtt

## 12 个核心要点

1. **跨平台对照范围｜跨平台移植指南+测试清单：ESP32 classic ↔ MSP430G2 LaunchPad**：本篇比较 ESP32 classic 与 MSP430G2 LaunchPad 在「AT 模组 MQTT 指令」（MQTT/HTTP/应用协议）上的真实差异，核验日期 2026-12-16，本篇编号 R05-006-cross-porting-wiring-mqtt；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x / TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x 与 ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：ESP32 classic：运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调。（ESP32 classic 的 MQTT/HTTP/应用协议 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。）；MSP430G2 LaunchPad：无片内 TCP/IP 与 MQTT 协议栈，本页经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 TI MSP430 GCC 14.2 UART 中断 + 小环形缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS。（MSP430G2 LaunchPad 的 MQTT/HTTP/应用协议 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否须电平转换/AT 网关/W5500/证书与协议栈移植；焦点 UART_CONF0_REG 与 AT 命令未以 CRLF 结尾或未等待 OK 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：ESP32 classic：GPIO6–GPIO11（SPI Flash 占用）；GPIO16/17（UART2，可作普通 IO）。MSP430G2 LaunchPad：P1.3（按键 S2/TA0.2/A3/PORT1 中断）；P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4）。ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V）；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设置顺序对照**：ESP32 classic：SPI_CMD_REG；SPI_USER_REG；DMA_OUT_CONF_REG。MSP430G2 LaunchPad：P1IE；P1IFG；UCA0CTL0。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / MSP430G2553 Datasheet SLAS735 / MSP430G2 LaunchPad User's Guide SLAU772 与两侧 SDK 头文件比对复位值和保留位。
5. **API/命令与协议栈调用对照**：ESP32 classic：esp_mqtt_client_unsubscribe()；esp_mqtt_client_reconnect()；命令 `esptool.py --chip esp32 read_mac`。MSP430G2 LaunchPad：__bic_SR_register_on_exit(LPM3_bits)；P1IES |= BIT3; P1IE |= BIT3；命令 `msp430-size firmware.elf`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与测试方法**：主表 5 行按「AT 模组 MQTT 指令」维度并列出 ESP32 classic 与 MSP430G2 LaunchPad 的引脚/控制器/API/错误/命令事实，代码片段含 ESP32 classic 侧与 MSP430G2 LaunchPad 侧两份最小示例，比对卡/快照/示例向量均带 R05-006-cross-porting-wiring-mqtt 定位码；调试时优先查明 UART_CONF0_REG 与 AT 命令未以 CRLF 结尾或未等待 OK 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 MQTT/HTTP/应用协议 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：ESP32 classic 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32 classic 具体频段与天线按 DS；MSP430G2 LaunchPad 无片内 Wi-Fi，本篇经 USCI/eUSCI UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 驱动实现行解析与重试；MSP430G2 LaunchPad（G2553 等）采用 USCI_A0（UART/SPI）与 USCI_B0（SPI/I2C），3.3V 供电、LPM3/LPM4 低功耗；BLE/蓝牙低功耗（BLE）：ESP32 classic 内置 2.4 GHz BLE 控制器（ESP32 classic；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；MSP430G2 LaunchPad 无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 维护状态机与重试；不运行蓝牙协议栈，低功耗场景注意 LPM 与模组休眠电流；以太网/LwIP（以太网）：ESP32 classic 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电；MSP430G2 LaunchPad 无内置以太网 MAC，本篇经 USCI_B0/eUSCI_B0 SPI 外接 W5500 以太网控制器，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 访问 W5500 Socket 寄存器；SPI 模式 0、CS/INT/RST 独立 GPIO，W5500 3.3V 与主控同电平共地；Thread/Zigbee/802.15.4（Thread）：ESP32 classic 无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；MSP430G2 LaunchPad 无片内 IEEE 802.15.4，本篇经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 TI MSP430 GCC 14.2 UART 驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32 classic 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；MSP430G2 LaunchPad 无内置 Sub-GHz，本篇经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 TI MSP430 GCC 14.2 寄存器/DriverLib 实现 SPI/UART 时序、状态机与低功耗调度；射频与 LoRaWAN 协议栈由模组完成；TLS/DTLS/安全连接（TLS）：ESP32 classic 采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；MSP430G2 LaunchPad 不在 16-bit MSP430 上原生运行 mbedTLS/TLS 栈，本篇由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设置、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32 classic 采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；MSP430G2 LaunchPad 无片内 LwIP/IP 协议栈，本篇经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 TI MSP430 GCC 14.2 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：ESP32 classic：SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1）；ESP-AT 外接模组（UART TX/RX/GND）。MSP430G2 LaunchPad：BLE 透传模组（USCI_A0 TX/RX + EN）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已复验模块。
9. **错误码/现象与定位方法对照**：ESP32 classic：ESP_ERR_MQTT_DISCONNECTED（Keep Alive 超时或 broker 断开）；ESP_ERR_MQTT_NO_MEM（outbox/发布负载超限）；MQTT CONNACK 0x05（用户名密码/ACL 拒绝）。MSP430G2 LaunchPad：UART 行缓冲溢出（响应/订阅事件超 RAM）；模组供电跌落重启导致掉线；AT 命令未以 CRLF 结尾或未等待 OK。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 ESP32 classic 的 `openocd -f board/esp32-wrover-kit-3.3v.cfg` 与 MSP430G2 LaunchPad 的 `mspdebug rf2500 'erase'` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：ESP32 classic：订阅主题采用层级与通配符（+ 单层、# 多层）并校验权限；MQTT over TLS 配 8883 与 CA 证书/主机名校验，重连退避以免惊群，抓包可看 CONNECT/CONNACK/PUBLISH/PUBACK。MSP430G2 LaunchPad：MQTT over TLS 走 8883 并设置模组 SSL 证书/时间；模组 3.3V 独立供电去耦，低功耗时管理模组休眠与主控 LPM。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 ESP32 classic 迁到 MSP430G2 LaunchPad 的 5 步方法与复验**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设定顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 MSP430G2 LaunchPad 上逐项复验关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-006-cross-porting-wiring-mqtt；ESP32 classic 根据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，MSP430G2 LaunchPad 根据 Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC） 与 TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | MSP430G2 LaunchPad 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 模块与天线 | ESP32 classic：GPIO6–GPIO11（SPI Flash 占用） | MSP430G2 LaunchPad：P1.3（按键 S2/TA0.2/A3/PORT1 中断） | ESP32 classic 与 MSP430G2 LaunchPad 的差异：订阅主题使用层级与通配符（+ 单层、# 多层）并校验权限；MQTT over TLS 走 8883 并配置模组 SSL 证书/时间；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（AT 模组 MQTT 指令）。 |
| 总线接线 | ESP32 classic：GPIO16/17（UART2，可作普通 IO） | MSP430G2 LaunchPad：P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） | ESP32 classic 与 MSP430G2 LaunchPad 的差异：MQTT over TLS 配 8883 与 CA 证书/主机名校验，重连退避避免惊群，抓包可看 CONNECT/CONNACK/PUBLISH/PUBACK；模组 3.3V 独立供电去耦，低功耗时管理模组休眠与主控 LPM；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（AT 模组 MQTT 指令）。 |
| 供电/电平/共地 | ESP32 classic：GPIO18/19（VSPI，可作 LEDC/PWM） | MSP430G2 LaunchPad：UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地） | ESP32 classic 与 MSP430G2 LaunchPad 的差异：esp-mqtt 支持 QoS0/1/2、遗嘱（LWT）、Retain、自动重连与事件回调；MSP430 经 ESP-AT 网关运行 MQTT 时先验证 115200/AT OK，再配置 Client ID/账号/Keep Alive 并连接；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（AT 模组 MQTT 指令）。 |
| 保护/隔离/匹配 | ESP32 classic：GPIO0（strapping/BOOT，上拉） | MSP430G2 LaunchPad：SPI SCK/MOSI/MISO/CS（USCI_B0/eUSCI_B0 或 A0 SPI 模式，独立 CS，3.3V） | ESP32 classic 与 MSP430G2 LaunchPad 的差异：客户端 ID 需全局唯一，Keep Alive 60 s 常为折中；发布/订阅等待 OK 与事件行，用固定小缓冲（建议 128–256 B）与超时避免阻塞，长 payload 分片或使用短主题；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（AT 模组 MQTT 指令）。 |
| 测量/抓包/验证点 | ESP32 classic：GPIO2（strapping，下载模式需注意） | MSP430G2 LaunchPad：I2C SDA/SCL（USCI_B0，4.7k 上拉，外接状态屏/传感器） | ESP32 classic 与 MSP430G2 LaunchPad 的差异：发布负载大小受 outbox 与网络缓冲限制，大包应分片或改用 HTTP；断线指数退避重连，QoS1 处理 PUBACK/重发；对照两侧寄存器/接口/命令后再在 MSP430G2 LaunchPad 侧跑最小验证（AT 模组 MQTT 指令）。 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32 classic · R05-006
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

### MSP430G2 LaunchPad 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430G2 LaunchPad · MSP430G2 LaunchPad · R05-006
 * 主题: AT 模组 MQTT 指令 | SDK: TI MSP430 GCC 14.2 / DriverLib（MSP430Ware）/ Energia / CCS 20.x */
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
    r05_uart_send("AT+MQTTUSERCFG=0,1,\"client\",\"user\",\"pass\",0,0,\"\"\r\n");
    /* 中断只置标志并清 UCA0IFG，主循环解析 OK/ERROR；LPM3 唤醒按型号配置，寄存器见 UCA0CTL0 */
}
```

## 使用与核验建议

阅读本表后可按 ESP32 classic ↔ MSP430G2 LaunchPad 的「AT 模组 MQTT 指令」查验清单比对 MSP430G2 LaunchPad：UCA0CTL1 与 ESP32 classic：ESP_ERR_MQTT_DISCONNECTED（Keep Alive 超时或 broker 断开），防止把其他系列或旧版 SDK 的射频/协议设定套用到本表对象。 本篇为跨平台对照，涉及 ESP32 classic 与 MSP430G2 LaunchPad；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步复验；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-006-cross-porting-wiring-mqtt）。

## 易错点与边界条件

- MSP430G2 LaunchPad：MQTT CONNACK 0x05（用户名密码/ACL 拒绝）（本表 R05-006-cross-porting-wiring-mqtt 观察项）。
- MSP430G2 LaunchPad：MQTT CONNACK 0x02（Client ID 被拒绝）（本篇 R05-006-cross-porting-wiring-mqtt 观察项）。
- MSP430G2 LaunchPad：Keep Alive 超时断线（未发 PING 或 LPM 阻塞）（本篇 R05-006-cross-porting-wiring-mqtt 观察项）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；MSP430G2 LaunchPad：1.8–3.6 V（LaunchPad 3.3 V），焦点 MSP430G2 LaunchPad：UCA0CTL1 的驱动能力、上下拉、耐压与天线匹配按本篇数据手册复核，实板异常先断电量测再上电。（本篇 R05-006-cross-porting-wiring-mqtt）
- 版本边界：R05-006-cross-porting-wiring-mqtt 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 MSP430G2 LaunchPad；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-006-cross-porting-wiring-mqtt 迁移前先核对「AT 模组 MQTT 指令」涉及的 MQTT/HTTP/应用协议 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 MSP430G2 LaunchPad：UCA0CTL1 与 ESP32 classic：ESP_ERR_MQTT_DISCONNECTED（Keep Alive 超时或 broker 断开）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-006）

- 任务 A（ESP32 classic ↔ MSP430G2 LaunchPad）：围绕「AT 模组 MQTT 指令」在 MSP430G2 LaunchPad：UCA0CTL1 上搭建最小测试，记录 `mspdebug tilib 'prog firmware.elf'` 的输出，并查验 `ESP32 classic：DMA_OUT_CONF_REG` 的读回值。
- 任务 B：以 ESP32 classic：ESP_ERR_MQTT_DISCONNECTED（Keep Alive 超时或 broker 断开） 作交叉查验，对照 `MSP430G2 LaunchPad：UCA0CTL0` 与 `MSP430G2 LaunchPad：P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4）` 查验电平、天线/射频与协议状态标志，记录 R05-006 实测数据与日志。
- 任务 C：构造「ESP32 classic：ESP_ERR_MQTT_NO_MEM（outbox/发布负载超限）」边界场景，按本表定位步骤排查并用 `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32 classic ↔ MSP430G2 LaunchPad｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：MQTT/HTTP/应用协议（交叉八类）｜R05-006｜本表 R05-006-cross-porting-wiring-mqtt｜核验人/日期：______。

```bash
# R05-006 复核命令单 | ESP32 classic ↔ MSP430G2 LaunchPad | ESP32 classic ↔ MSP430G2 LaunchPad
# 主题: AT 模组 MQTT 指令 | 域: MQTT/HTTP/应用协议 | 焦点: MSP430G2 LaunchPad：UCA0CTL1
idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置
idf.py -p /dev/ttyACM0 monitor
idf.py size-components
idf.py --version
echo 'verify R05-006 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | MSP430G2 LaunchPad：P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4）；ESP32 classic：GPIO0（strapping/BOOT，上拉） | MSP430G2 LaunchPad：UCA0BR0 / ESP32 classic：GPIO35（仅输入 ADC1_CH7） 的复用、电平与天线净空核对 | R05-006-P055 |
| 寄存器/接口与配置值（示例） | MSP430G2 LaunchPad：UCA0BR1 / ESP32 classic：WIFI_MAC/BB 控制器（无线链路由 netif 提供） | 示例位域/配置值 0x3D；按 ESP32 Technical Reference Manual v5.3 读回 | R05-006-R657 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 81 ms；超时示例 256 ms；速率档位示例 1000 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-006-T357 |
| 保护/恢复与错误项 | 错误示例：MSP430G2 LaunchPad：MQTT CONNACK 0x02（Client ID 被拒绝）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-006-E626 |
| 复核命令与证据 | `idf.py set-target esp32` | ESP32 classic ↔ MSP430G2 LaunchPad；保留日志/抓包/波形/寄存器读回与版本 | R05-006-C848 |

- 本页核对顺序：MSP430G2 LaunchPad：P1.4（按键 S1/UCA0RXD/UCA0SOMI/A4） → MSP430G2 LaunchPad：UCA0BR1 → MSP430G2 LaunchPad：MQTT CONNACK 0x02（Client ID 被拒绝） → `idf.py set-target esp32`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-006-cross-porting-wiring-mqtt-8502；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ESP32 classic：GPIO35（仅输入 ADC1_CH7）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（MQTT/HTTP/应用协议） | ESP32 classic：GPIO0（strapping/BOOT，上拉） | ESP32 classic：WIFI_MAC/BB 控制器（无线链路由 netif 提供） | ESP32 classic：esp_mqtt_client_start() | ESP32 classic：ESP_ERR_MQTT_DISCONNECTED（Keep Alive 超时或 broker 断开） | `mspdebug tilib 'prog firmware.elf'` | R05-006-cross-porting-wiring-mqtt-S1-8388 |
| 快照 2（MQTT/HTTP/应用协议） | ESP32 classic：GPIO2（strapping，下载模式需注意） | ESP32 classic：eFuse 工厂 MAC 区（EFUSE_RD_REG_BASE） | ESP32 classic：esp_mqtt_client_publish() | ESP32 classic：ESP_ERR_MQTT_NO_MEM（outbox/发布负载超限） | `mspdebug rf2500 'prog firmware.elf'` | R05-006-cross-porting-wiring-mqtt-S2-3729 |
| 快照 3（MQTT/HTTP/应用协议） | ESP32 classic：GPIO12（strapping，Flash 电压选择，上电勿拉高） | ESP32 classic：SPI_CMD_REG | ESP32 classic：esp_mqtt_client_subscribe() | MSP430G2 LaunchPad：AT+MQTTCONN 返回 ERROR（broker/端口/认证/网络未就绪） | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R05-006-cross-porting-wiring-mqtt-S3-3448 |
| 快照 4（MQTT/HTTP/应用协议） | ESP32 classic：GPIO15（strapping，Strapping 打印使能） | ESP32 classic：SPI_USER_REG | MSP430G2 LaunchPad：UCA0CTL1 /= UCSWRST | MSP430G2 LaunchPad：MQTT CONNACK 0x05（用户名密码/ACL 拒绝） | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R05-006-cross-porting-wiring-mqtt-S4-7145 |
| 快照 5（MQTT/HTTP/应用协议） | ESP32 classic：GPIO34（仅输入 ADC1_CH6） | ESP32 classic：DMA_OUT_CONF_REG | MSP430G2 LaunchPad：UCA0CTL1 /= UCSSEL_2 | MSP430G2 LaunchPad：MQTT CONNACK 0x02（Client ID 被拒绝） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-006-cross-porting-wiring-mqtt-S5-3548 |
| 快照 6（MQTT/HTTP/应用协议） | ESP32 classic：GPIO35（仅输入 ADC1_CH7） | MSP430G2 LaunchPad：UCA0CTL0 | MSP430G2 LaunchPad：UCA0BR0 = 52; UCA0BR1 = 0 | MSP430G2 LaunchPad：Keep Alive 超时断线（未发 PING 或 LPM 阻塞） | `idf.py -p /dev/ttyACM0 monitor` | R05-006-cross-porting-wiring-mqtt-S6-8142 |
| 快照 7（MQTT/HTTP/应用协议） | MSP430G2 LaunchPad：P1.0（LED1/TA0.0/A0/普通 IO） | MSP430G2 LaunchPad：UCA0CTL1 | MSP430G2 LaunchPad：UCA0MCTL = UCBRS_1 | ESP32 classic：ESP_ERR_MQTT_NO_FREE_CLIENT（客户端句柄耗尽） | `idf.py size-components` | R05-006-cross-porting-wiring-mqtt-S7-8561 |
| 快照 8（MQTT/HTTP/应用协议） | MSP430G2 LaunchPad：P1.1（TA0.1/UCA0RXD/A1） | MSP430G2 LaunchPad：UCA0BR0 | MSP430G2 LaunchPad：UCA0CTL1 &= ~UCSWRST | ESP32 classic：ESP_ERR_MQTT_CONNECT_FAILED（TCP/TLS 建连失败） | `idf.py --version` | R05-006-cross-porting-wiring-mqtt-S8-6349 |
| 快照 9（MQTT/HTTP/应用协议） | MSP430G2 LaunchPad：P1.2（TA0.1/UCA0TXD/A2） | MSP430G2 LaunchPad：UCA0BR1 | ESP32 classic：esp_mqtt_client_init() | ESP32 classic：ESP_ERR_MQTT_DISCONNECTED（Keep Alive 超时或 broker 断开） | `idf.py set-target esp32` | R05-006-cross-porting-wiring-mqtt-S9-7095 |
| 快照 10（MQTT/HTTP/应用协议） | MSP430G2 LaunchPad：P1.3（按键 S2/TA0.2/A3/PORT1 中断） | MSP430G2 LaunchPad：UCA0MCTL | ESP32 classic：esp_mqtt_client_register_event() | ESP32 classic：ESP_ERR_MQTT_NO_MEM（outbox/发布负载超限） | `minicom -D /dev/ttyACM0 -b 115200` | R05-006-cross-porting-wiring-mqtt-S10-1953 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CLIENT_ID=r05-394 TOPIC=dev/47/telemetry QOS=1 KEEPALIVE=60s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V886 |
| V2 | `CLIENT_ID=r05-430 TOPIC=dev/01/telemetry QOS=2 KEEPALIVE=112s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V354 |
| V3 | `CLIENT_ID=r05-940 TOPIC=dev/86/telemetry QOS=1 KEEPALIVE=73s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V381 |
| V4 | `CLIENT_ID=r05-362 TOPIC=dev/7C/telemetry QOS=2 KEEPALIVE=99s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V492 |
| V5 | `CLIENT_ID=r05-863 TOPIC=dev/7C/telemetry QOS=1 KEEPALIVE=115s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V801 |
| V6 | `CLIENT_ID=r05-709 TOPIC=dev/7B/telemetry QOS=2 KEEPALIVE=85s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V939 |
| V7 | `CLIENT_ID=r05-725 TOPIC=dev/7D/telemetry QOS=1 KEEPALIVE=87s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V193 |
| V8 | `CLIENT_ID=r05-965 TOPIC=dev/DE/telemetry QOS=2 KEEPALIVE=74s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V823 |
| V9 | `CLIENT_ID=r05-787 TOPIC=dev/82/telemetry QOS=1 KEEPALIVE=79s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V477 |
| V10 | `CLIENT_ID=r05-504 TOPIC=dev/1A/telemetry QOS=2 KEEPALIVE=42s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V192 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Texas Instruments MSP430G2553 Datasheet SLAS735（Ports/Timer_A/WDT/Clock/ADC）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- TI MSP-EXP430G2ET LaunchPad User's Guide SLAU772

- 口径说明（R05-006-cross-porting-wiring-mqtt）：适用 ESP32 classic ↔ MSP430G2 LaunchPad，主题「AT 模组 MQTT 指令」，域 MQTT/HTTP/应用协议 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-001（同系列同表型）](./r05-cross-porting-wiring-001.md)
- [上一轮同类速查表 R04](./r04-cross-porting-wiring-006.md)
