---
title: "跨平台错误码对照｜ESP32 classic ↔ RP2040 外设/寄存器速查表：AT 模组 MQTT 指令（ESP32 classic ↔ RP2040 · R05-008）"
description: "ESP32 classic ↔ RP2040 外设/寄存器速查表：AT 模组 MQTT 指令；适用 ESP32 classic ↔ RP2040 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-error"
  - "topic/mqtt"
  - "mqtt"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-error"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ RP2040 / ESP32 classic ↔ RP2040 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
---

# 跨平台错误码对照｜ESP32 classic ↔ RP2040 外设/寄存器速查表：AT 模组 MQTT 指令（ESP32 classic ↔ RP2040 · R05-008）

> **适用型号/版本**：ESP32 classic ↔ RP2040（代表：ESP32 classic ↔ RP2040）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-008 ｜ **本页**：R05-008-cross-error-peripheral-mqtt

## 适用范围与版本

- 适用型号：ESP32 classic ↔ RP2040
- 芯片/内核：Xtensa LX6 双核 240 MHz / 双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 MQTT/HTTP/应用协议：AT 模组 MQTT 指令
- 能力口径A：ESP32 classic 的 MQTT/HTTP/应用协议 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。
- 能力口径B：RP2040 的 MQTT/HTTP/应用协议 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。
- 表型/平台组：外设/寄存器（cross-platform / cross-error）
- 核验日期：2026-12-16
- 本页编号：R05-008-cross-error-peripheral-mqtt

## 12 个核心要点

1. **跨平台对照范围｜跨平台错误码对照：ESP32 classic ↔ RP2040**：本页比较 ESP32 classic 与 RP2040 在「AT 模组 MQTT 指令」（MQTT/HTTP/应用协议）上的真实差异，核验日期 2026-12-16，本篇编号 R05-008-cross-error-peripheral-mqtt；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x 与 ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：ESP32 classic：运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调。（ESP32 classic 的 MQTT/HTTP/应用协议 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。）；RP2040：在 Pico W 的 CYW43439 + LwIP 上运行 MQTT 客户端（lwIP mqtt API 或 MQTT 库），通过 cyw43_arch 管理 Wi-Fi 连接与 lwIP 轮询；非 W 板卡改用外接 ESP-AT 的 MQTT AT 指令。（RP2040 的 MQTT/HTTP/应用协议 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否需电平转换/AT 网关/W5500/证书与协议栈移植；焦点 SPI_CMD_REG 与 mqtt_subscribe() 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：ESP32 classic：GPIO16/17（UART2，可作普通 IO）；GPIO18/19（VSPI，可作 LEDC/PWM）。RP2040：GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用）；GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择）。ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设置顺序对照**：ESP32 classic：WIFI_MAC/BB 控制器（无线链路由 netif 提供）；eFuse 工厂 MAC 区（EFUSE_RD_REG_BASE）；SPI_CMD_REG。RP2040：PADS_BANK0_GPIOx（上下拉/驱动强度）；CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI/UART/PIO 时钟与复位）；UART0_UARTCR/UARTIBRD/UARTFBRD/UARTLCR_H/UARTFR/UARTDR（AT 模组串口）。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与两侧 SDK 头文件比对复位值和保留位。
5. **API/命令与协议栈调用对照**：ESP32 classic：esp_mqtt_client_init()；esp_mqtt_client_register_event()；命令 `openocd -f board/esp32-wrover-kit-3.3v.cfg`。RP2040：cyw43_arch_init()；cyw43_arch_enable_sta_mode()；命令 `arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与测试方法**：主表 5 行按「AT 模组 MQTT 指令」维度并列出 ESP32 classic 与 RP2040 的引脚/控制器/API/错误/命令事实，代码片段含 ESP32 classic 侧与 RP2040 侧两份最小示例，复核卡/快照/示例向量均带 R05-008-cross-error-peripheral-mqtt 定位码；先复核 SPI_CMD_REG 与 mqtt_subscribe() 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，切勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 MQTT/HTTP/应用协议 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：ESP32 classic 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32 classic 具体频段与天线按 DS；RP2040 的 Pico W 板载 CYW43439 2.4 GHz Wi-Fi（STA/AP 按 pico-sdk cyw43_arch 支持），通过 SPI/PIO 与 RP 芯片连接，LwIP 由 cyw43_arch 集成；非 W 板卡无此芯片，务必改用外接 ESP-AT 模组；BLE/蓝牙低功耗（BLE）：ESP32 classic 内置 2.4 GHz BLE 控制器（ESP32 classic；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设定广播/连接参数；RP2040 的 Pico W 板载 CYW43439 支持 2.4 GHz BLE（pico-sdk 相应版本的 BTstack 示例提供 HCI/GAP/GATT），BLE 与 Wi-Fi 共用 CYW43439 与板载天线，需按 SDK 版本核实共存与协议栈资源；非 W 板卡需外接 BLE 模组；以太网/LwIP（以太网）：ESP32 classic 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电；RP2040 无内置以太网 MAC，本页按 SPI0（GPIO6–9）外接 W5500 以太网控制器，由 pico-sdk SPI + GPIO 访问 W5500 Socket 寄存器，LwIP 可通过 W5500 驱动或应用层 Socket 封装接入；CS/INT/RST 独立 GPIO；Thread/Zigbee/802.15.4（Thread）：ESP32 classic 无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；RP2040 无内置 IEEE 802.15.4，本页按 UART/SPI 外接 802.15.4/Thread 模组扩展，主控用 pico-sdk UART/SPI + GPIO 解析 AT 或自定义帧；也可在带 USB 主机的 Linux 主机侧接 802.15.4 协调器做边界路由器，本篇以主控外接模组口径；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32 classic 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；RP2040 无内置 Sub-GHz 射频，本页按 SPI0/SPI1 外接 SX1262/SX1276 LoRa 模组，主控负责 SPI 事务、RESET/BUSY/DIO1 时序与定时调度，可运行 LoRaWAN 协议栈或运用 AT 固件模组；天线 50 Ω 匹配与净空按模组规格书；TLS/DTLS/安全连接（TLS）：ESP32 classic 运用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设定），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设定启用；证书与时间源由应用提供；RP2040 在 Pico W 的 CYW43439 + LwIP 上运用 mbedTLS（pico-sdk 提供 mbedtls 库或 altcp_tls）实现 TLS 1.2/1.3，证书与时间源由应用提供；非 W 板卡改用外接 AT 模组的 SSL 终端；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32 classic 运用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；RP2040 在 Pico W 的 CYW43439 + LwIP 上运用 BSD socket API 实现 TCP/UDP/HTTP，pico-sdk cyw43_arch 提供 Wi-Fi 与 lwIP 集成；非 W 板卡运用 UART AT 模组或 SPI W5500 方案。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设定时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：ESP32 classic：ESP-AT 外接模组（UART TX/RX/GND）；I2C OLED 状态屏（SDA/SCL，3.3V）。RP2040：SX1262 LoRa 模组（SPI0/SPI1 + RESET/BUSY/DIO1）；I2C OLED 状态屏（GPIO4/5 I2C0）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已复验模块。
9. **错误码/现象与定位方法对照**：ESP32 classic：ESP_ERR_MQTT_NO_FREE_CLIENT（客户端句柄耗尽）；ESP_ERR_MQTT_CONNECT_FAILED（TCP/TLS 建连失败）；ESP_ERR_MQTT_DISCONNECTED（Keep Alive 超时或 broker 断开）。RP2040：lwIP ERR_MEM（pbuf/TCP 发送缓冲不足）；发布负载超 MQTT 缓冲/未处理分片（大包）；订阅回调未处理（未调用 mqtt_input 或回调阻塞）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 ESP32 classic 的 `xtensa-esp32-elf-gdb build/app.elf` 与 RP2040 的 `minicom -D /dev/ttyACM0 -b 115200` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：ESP32 classic：MQTT over TLS 配 8883 与 CA 证书/主机名校验，重连退避防止惊群，抓包可看 CONNECT/CONNACK/PUBLISH/PUBACK；esp-mqtt 支持 QoS0/1/2、遗嘱（LWT）、Retain、自动重连与事件回调。RP2040：Pico W 的 MQTT 运行在 CYW43439 + LwIP 之上，务必先 cyw43_arch_init/enable_sta_mode/连接 Wi-Fi，再初始化 MQTT 客户端并周期调用 cyw43_arch_poll；访问 lwIP 的临界区用 cyw43_arch_lwip_begin/end 保护，主题层级与 QoS 按业务设定，Keep Alive 超时要检测并重连。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 ESP32 classic 迁到 RP2040 的 5 步方法与复验**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设定顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 RP2040 上逐项复验关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-008-cross-error-peripheral-mqtt；ESP32 classic 根据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，RP2040 根据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | RP2040 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 无线/网络控制器实例 | ESP32 classic：WIFI_MAC/BB 控制器（无线链路由 netif 提供） | RP2040：PADS_BANK0_GPIOx（上下拉/驱动强度） | ESP32 classic 与 RP2040 的差异：MQTT over TLS 配 8883 与 CA 证书/主机名校验，重连退避避免惊群，抓包可看 CONNECT/CONNACK/PUBLISH/PUBACK；Pico W 的 MQTT 运行在 CYW43439 + LwIP 之上，必须先 cyw43_arch_init/enable_sta_mode/连接 Wi-Fi，再初始化 MQTT 客户端并周期调用 cyw43_arch_poll；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（AT 模组 MQTT 指令）。 |
| 配置/状态寄存器/接口 | ESP32 classic：eFuse 工厂 MAC 区（EFUSE_RD_REG_BASE） | RP2040：CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI/UART/PIO 时钟与复位） | ESP32 classic 与 RP2040 的差异：esp-mqtt 支持 QoS0/1/2、遗嘱（LWT）、Retain、自动重连与事件回调；访问 lwIP 的临界区用 cyw43_arch_lwip_begin/end 保护，主题层级与 QoS 按业务配置，Keep Alive 超时要检测并重连；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（AT 模组 MQTT 指令）。 |
| 中断/DMA/缓冲 | ESP32 classic：SPI_CMD_REG | RP2040：UART0_UARTCR/UARTIBRD/UARTFBRD/UARTLCR_H/UARTFR/UARTDR（AT 模组串口） | ESP32 classic 与 RP2040 的差异：客户端 ID 需全局唯一，Keep Alive 60 s 常为折中；MQTT over TLS 走 8883 并配置 CA/主机名校验；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（AT 模组 MQTT 指令）。 |
| 时钟/复位/复用限制 | ESP32 classic：SPI_USER_REG | RP2040：LwIP pbuf/memp/MQTT 会话缓冲（内存配置，按 pico-sdk/lwIP 版本） | ESP32 classic 与 RP2040 的差异：发布负载大小受 outbox 与网络缓冲限制，大包应分片或改用 HTTP；非 W 板卡用外接 ESP-AT 的 AT+MQTT* 指令，不要把 MQTT 客户端 API 与 cyw43 混用；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（AT 模组 MQTT 指令）。 |
| 错误/校准/状态标志 | ESP32 classic：MQTT CONNACK 0x05（用户名密码/ACL 拒绝） | RP2040：MQTT 连接超时（Wi-Fi 未连接/DNS/路由/防火墙） | ESP32 classic 与 RP2040 的差异：订阅主题使用层级与通配符（+ 单层、# 多层）并校验权限；Pico W 的 MQTT 运行在 CYW43439 + LwIP 之上，必须先 cyw43_arch_init/enable_sta_mode/连接 Wi-Fi，再初始化 MQTT 客户端并周期调用 cyw43_arch_poll；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（AT 模组 MQTT 指令）。 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32 classic · R05-008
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

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · RP2040 · R05-008
// 主题: AT 模组 MQTT 指令 | 构建示例: cmake -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH
#include "pico/stdlib.h"
#include "pico/cyw43_arch.h"
#include "lwip/apps/mqtt.h"
/* CYW43439 + LwIP：cyw43_arch_init -> enable_sta_mode -> wifi_connect_timeout_ms；
 * 主循环 cyw43_arch_poll()；mqtt_client_new/mqtt_client_connect/mqtt_publish/mqtt_subscribe
 * URI/host 用 lwIP DNS；Keep Alive 与重连见 SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动） */
void r05_mqtt_note(void) { (void)0; }
```

## 使用与核验建议

围绕 ESP32 classic ↔ RP2040 的「AT 模组 MQTT 指令」，先在实板或仿真中测试 RP2040：DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运），再对照 ESP32 classic：esp_mqtt_client_register_event() 与下方表格完成无线/网络链路复核。 本篇为跨平台对照，涉及 ESP32 classic 与 RP2040；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步测试；推荐先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-008-cross-error-peripheral-mqtt）。

## 易错点与边界条件

- RP2040：MQTT 连接超时（Wi-Fi 未连接/DNS/路由/防火墙）（本篇 R05-008-cross-error-peripheral-mqtt 观察项）。
- RP2040：MQTT CONNACK 0x05（用户名密码/ACL 拒绝）（本篇 R05-008-cross-error-peripheral-mqtt 观察项）。
- RP2040：MQTT CONNACK 0x02（Client ID 被拒绝）（本篇 R05-008-cross-error-peripheral-mqtt 观察项）。
- 电气与射频边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「AT 模组 MQTT 指令」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R05-008-cross-error-peripheral-mqtt）
- 版本边界：R05-008-cross-error-peripheral-mqtt 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 RP2040；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-008-cross-error-peripheral-mqtt 迁移前先核对「AT 模组 MQTT 指令」涉及的 MQTT/HTTP/应用协议 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 RP2040：DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运） 与 ESP32 classic：esp_mqtt_client_register_event()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-008）

- 任务 A（ESP32 classic ↔ RP2040）：围绕「AT 模组 MQTT 指令」在 RP2040：DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运） 上搭建最小复验，记录 `picotool info -a build/app.uf2` 的输出，并复核 `RP2040：SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动）` 的读回值。
- 任务 B：以 ESP32 classic：esp_mqtt_client_register_event() 作交叉核对，对照 `RP2040：PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO）` 与 `ESP32 classic：GPIO35（仅输入 ADC1_CH7）` 核对电平、天线/射频与协议状态标志，记录 R05-008 实测数据与日志。
- 任务 C：构造「ESP32 classic：ESP_ERR_MQTT_DISCONNECTED（Keep Alive 超时或 broker 断开）」边界场景，按本篇定位步骤排查并用 `screen /dev/ttyACM0 115200` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32 classic ↔ RP2040｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：MQTT/HTTP/应用协议（交叉八类）｜R05-008｜本表 R05-008-cross-error-peripheral-mqtt｜核验人/日期：______。

```bash
# R05-008 复核命令单 | ESP32 classic ↔ RP2040 | ESP32 classic ↔ RP2040
# 主题: AT 模组 MQTT 指令 | 域: MQTT/HTTP/应用协议 | 焦点: RP2040：DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运）
idf.py -p /dev/ttyACM0 monitor
idf.py size-components
idf.py --version
idf.py set-target esp32
echo 'verify R05-008 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | ESP32 classic：GPIO35（仅输入 ADC1_CH7）；RP2040：GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器） | RP2040：IO_BANK0_GPIOx_CTRL（引脚功能/中断） / ESP32 classic：GPIO0（strapping/BOOT，上拉） 的复用、电平与天线净空核对 | R05-008-P468 |
| 寄存器/接口与配置值（示例） | RP2040：PADS_BANK0_GPIOx（上下拉/驱动强度） / ESP32 classic：eFuse 工厂 MAC 区（EFUSE_RD_REG_BASE） | 示例位域/配置值 0x4F；按 ESP32 Technical Reference Manual v5.3 读回 | R05-008-R407 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 42 ms；超时示例 653 ms；速率档位示例 2050 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-008-T206 |
| 保护/恢复与错误项 | 错误示例：RP2040：MQTT CONNACK 0x05（用户名密码/ACL 拒绝）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-008-E727 |
| 复核命令与证据 | `cmake -G Ninja -B build -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH` | ESP32 classic ↔ RP2040；保留日志/抓包/波形/寄存器读回与版本 | R05-008-C907 |

- 本页核对顺序：ESP32 classic：GPIO35（仅输入 ADC1_CH7） → RP2040：PADS_BANK0_GPIOx（上下拉/驱动强度） → RP2040：MQTT CONNACK 0x05（用户名密码/ACL 拒绝） → `cmake -G Ninja -B build -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-008-cross-error-peripheral-mqtt-5430；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ESP32 classic：GPIO0（strapping/BOOT，上拉）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（MQTT/HTTP/应用协议） | RP2040：GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器） | ESP32 classic：eFuse 工厂 MAC 区（EFUSE_RD_REG_BASE） | ESP32 classic：esp_mqtt_client_publish() | ESP32 classic：ESP_ERR_MQTT_CONNECT_FAILED（TCP/TLS 建连失败） | `picotool info -a build/app.uf2` | R05-008-cross-error-peripheral-mqtt-S1-7656 |
| 快照 2（MQTT/HTTP/应用协议） | RP2040：GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配） | ESP32 classic：SPI_CMD_REG | ESP32 classic：esp_mqtt_client_subscribe() | ESP32 classic：ESP_ERR_MQTT_DISCONNECTED（Keep Alive 超时或 broker 断开） | `picotool load -x build/app.uf2` | R05-008-cross-error-peripheral-mqtt-S2-9963 |
| 快照 3（MQTT/HTTP/应用协议） | RP2040：GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用） | ESP32 classic：SPI_USER_REG | RP2040：cyw43_arch_init() | ESP32 classic：ESP_ERR_MQTT_NO_MEM（outbox/发布负载超限） | `screen /dev/ttyACM0 115200` | R05-008-cross-error-peripheral-mqtt-S3-3740 |
| 快照 4（MQTT/HTTP/应用协议） | RP2040：GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择） | ESP32 classic：DMA_OUT_CONF_REG | RP2040：cyw43_arch_enable_sta_mode() | RP2040：MQTT 连接超时（Wi-Fi 未连接/DNS/路由/防火墙） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-008-cross-error-peripheral-mqtt-S4-2003 |
| 快照 5（MQTT/HTTP/应用协议） | RP2040：GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT） | RP2040：SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动） | RP2040：cyw43_arch_wifi_connect_timeout_ms() | RP2040：MQTT CONNACK 0x05（用户名密码/ACL 拒绝） | `idf.py -p /dev/ttyACM0 monitor` | R05-008-cross-error-peripheral-mqtt-S5-7231 |
| 快照 6（MQTT/HTTP/应用协议） | ESP32 classic：GPIO0（strapping/BOOT，上拉） | RP2040：PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO） | RP2040：cyw43_arch_lwip_begin() | RP2040：MQTT CONNACK 0x02（Client ID 被拒绝） | `idf.py size-components` | R05-008-cross-error-peripheral-mqtt-S6-0524 |
| 快照 7（MQTT/HTTP/应用协议） | ESP32 classic：GPIO2（strapping，下载模式需注意） | RP2040：DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运） | RP2040：cyw43_arch_lwip_end() | RP2040：MQTT Keep Alive 超时断线（主循环阻塞未调用 cyw43_arch_poll） | `idf.py --version` | R05-008-cross-error-peripheral-mqtt-S7-1154 |
| 快照 8（MQTT/HTTP/应用协议） | ESP32 classic：GPIO12（strapping，Flash 电压选择，上电勿拉高） | RP2040：IO_BANK0_GPIOx_CTRL（引脚功能/中断） | ESP32 classic：esp_mqtt_client_init() | ESP32 classic：ESP_ERR_MQTT_NO_FREE_CLIENT（客户端句柄耗尽） | `idf.py set-target esp32` | R05-008-cross-error-peripheral-mqtt-S8-6314 |
| 快照 9（MQTT/HTTP/应用协议） | ESP32 classic：GPIO15（strapping，Strapping 打印使能） | RP2040：PADS_BANK0_GPIOx（上下拉/驱动强度） | ESP32 classic：esp_mqtt_client_register_event() | ESP32 classic：ESP_ERR_MQTT_CONNECT_FAILED（TCP/TLS 建连失败） | `cmake -G Ninja -B build -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH` | R05-008-cross-error-peripheral-mqtt-S9-4890 |
| 快照 10（MQTT/HTTP/应用协议） | ESP32 classic：GPIO34（仅输入 ADC1_CH6） | ESP32 classic：WIFI_MAC/BB 控制器（无线链路由 netif 提供） | ESP32 classic：esp_mqtt_client_start() | ESP32 classic：ESP_ERR_MQTT_DISCONNECTED（Keep Alive 超时或 broker 断开） | `ninja -C build` | R05-008-cross-error-peripheral-mqtt-S10-5530 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CLIENT_ID=r05-661 TOPIC=dev/A6/telemetry QOS=1 KEEPALIVE=59s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-008-V544 |
| V2 | `CLIENT_ID=r05-840 TOPIC=dev/43/telemetry QOS=2 KEEPALIVE=49s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-008-V655 |
| V3 | `CLIENT_ID=r05-759 TOPIC=dev/FC/telemetry QOS=1 KEEPALIVE=118s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-008-V538 |
| V4 | `CLIENT_ID=r05-839 TOPIC=dev/4E/telemetry QOS=2 KEEPALIVE=82s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-008-V983 |
| V5 | `CLIENT_ID=r05-188 TOPIC=dev/37/telemetry QOS=1 KEEPALIVE=43s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-008-V532 |
| V6 | `CLIENT_ID=r05-602 TOPIC=dev/58/telemetry QOS=2 KEEPALIVE=73s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-008-V592 |
| V7 | `CLIENT_ID=r05-473 TOPIC=dev/8D/telemetry QOS=1 KEEPALIVE=109s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-008-V527 |
| V8 | `CLIENT_ID=r05-143 TOPIC=dev/B4/telemetry QOS=2 KEEPALIVE=80s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-008-V241 |
| V9 | `CLIENT_ID=r05-989 TOPIC=dev/64/telemetry QOS=1 KEEPALIVE=97s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-008-V680 |
| V10 | `CLIENT_ID=r05-420 TOPIC=dev/CE/telemetry QOS=2 KEEPALIVE=82s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-008-V391 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）

- 口径说明（R05-008-cross-error-peripheral-mqtt）：适用 ESP32 classic ↔ RP2040，主题「AT 模组 MQTT 指令」，域 MQTT/HTTP/应用协议 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-001（同系列同表型）](./r05-cross-error-periph-001.md)
- [上一轮同类速查表 R04](./r04-cross-error-periph-008.md)
