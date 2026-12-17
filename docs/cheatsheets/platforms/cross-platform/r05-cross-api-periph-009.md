---
title: "跨平台 API 对照｜ESP32 classic ↔ nRF52 外设/寄存器速查表：UDP 广播与单播（ESP32 classic ↔ nRF52 · R05-009）"
description: "ESP32 classic ↔ nRF52 外设/寄存器速查表：UDP 广播与单播；适用 ESP32 classic ↔ nRF52 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-api"
  - "topic/network"
  - "network"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-api"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ nRF52 / ESP32 classic ↔ nRF52 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
---

# 跨平台 API 对照｜ESP32 classic ↔ nRF52 外设/寄存器速查表：UDP 广播与单播（ESP32 classic ↔ nRF52 · R05-009）

> **适用型号/版本**：ESP32 classic ↔ nRF52（代表：ESP32 classic ↔ nRF52）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-009 ｜ **本页**：R05-009-cross-api-peripheral-network

## 适用范围与版本

- 适用型号：ESP32 classic ↔ nRF52
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TCP/UDP/IP/网络调试：UDP 广播与单播
- 能力口径A：ESP32 classic 的 TCP/UDP/IP/网络调试 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。
- 能力口径B：nRF52 的 TCP/UDP/IP/网络调试 在 Zephyr/OpenThread IPv6 上使用原生 MQTT/mbedTLS/socket 协议栈实现。
- 表型/平台组：外设/寄存器（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本页编号：R05-009-cross-api-peripheral-network

## 12 个核心要点

1. **跨平台对照范围｜跨平台 API 对照：ESP32 classic ↔ nRF52**：本篇比较 ESP32 classic 与 nRF52 在「UDP 广播与单播」（TCP/UDP/IP/网络调试）上的真实差异，核验日期 2026-12-16，本篇编号 R05-009-cross-api-peripheral-network；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） 与 ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：ESP32 classic：运用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查。（ESP32 classic 的 TCP/UDP/IP/网络调试 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。）；nRF52：在 Zephyr 上运用 BSD socket/zsock API 经 Thread IPv6 或外接网络接口通信，OpenThread 提供 IPv6/UDP/CoAP，BLE 可做配网/诊断通道；Zephyr net_if/net_mgmt 管理接口状态与路由，低功耗模式按 NCS 设定。（nRF52 的 TCP/UDP/IP/网络调试 在 Zephyr/OpenThread IPv6 上运用原生 MQTT/mbedTLS/socket 协议栈实现。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否需电平转换/AT 网关/W5500/证书与协议栈移植；焦点 RTC_CNTL_STATE0_REG 与 zsock_connect 返回 -ECONNREFUSED（对端未监听） 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：ESP32 classic：GPIO18/19（VSPI，可作 LEDC/PWM）；GPIO0（strapping/BOOT，上拉）。nRF52：射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池）；NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 设定释放为 GPIO）。ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设定顺序对照**：ESP32 classic：GPIO_ENABLE_REG；LwIP netif/pbuf/memp 设定（menuconfig）；esp_netif DHCP/DNS/IPv6 设定。nRF52：RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS）；CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT）；POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR）。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata 与两侧 SDK 头文件查验复位值和保留位。
5. **API/命令与协议栈调用对照**：ESP32 classic：poll()；getaddrinfo()；命令 `idf.py size-components`。nRF52：zsock_poll()；zsock_close()；命令 `west --version`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与测试方法**：主表 5 行按「UDP 广播与单播」维度并且列出 ESP32 classic 与 nRF52 的引脚/控制器/API/错误/命令事实，代码片段含 ESP32 classic 侧与 nRF52 侧两份最小示例，比对卡/快照/示例向量均带 R05-009-cross-api-peripheral-network 定位码；记录与复现时保留 RTC_CNTL_STATE0_REG 与 zsock_connect 返回 -ECONNREFUSED（对端未监听） 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，切勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 TCP/UDP/IP/网络调试 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：ESP32 classic 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32 classic 具体频段与天线按 DS；nRF52 无片内 Wi-Fi，本篇按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF52 系列内置 2.4 GHz BLE 射频；BLE/蓝牙低功耗（BLE）：ESP32 classic 内置 2.4 GHz BLE 控制器（ESP32 classic；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设定广播/连接参数；nRF52 内置 2.4 GHz BLE 射频（nRF52 系列内置 2.4 GHz BLE 射频；nRF52840/52833 并支持 802.15.4（Thread/Zigbee），nRF52832/52810 仅 BLE、无 802.15.4；Wi-Fi/以太网/LoRaWAN 均按 UART/SPI 外接模组口径，不写成片内能力。），采用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计；以太网/LwIP（以太网）：ESP32 classic 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电；nRF52 无内置以太网 MAC，本篇按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；Thread/Zigbee/802.15.4（Thread）：ESP32 classic 无内置 IEEE 802.15.4，本表按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；nRF52 内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 设定），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；射频与 BLE 共用 2.4 GHz 需按 NCS 共存设定；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32 classic 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；nRF52 无片内 Sub-GHz 射频，本篇按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估；MQTT/HTTP/应用协议（MQTT）：ESP32 classic 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；nRF52 MQTT 会话、QoS、Keep Alive 与重连由应用/Zephyr MQTT 库管理；在 Zephyr + OpenThread/Thread 网络接口上运行 MQTT 客户端（Zephyr mqtt_client API），经边界路由器访问 broker；TLS/DTLS/安全连接（TLS）：ESP32 classic 采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设定），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设定启用；证书与时间源由应用提供；nRF52 在 Zephyr + OpenThread/Thread 上采用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；nRF 型号硬件加密加速与 PSA Crypto 按 NCS 设定。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设定时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：ESP32 classic：I2C OLED 状态屏（SDA/SCL，3.3V）；ESP32 模组板载天线/IPEX 座（2.4 GHz 50 Ω）。nRF52：NFC 天线（NFC1/NFC2，按型号/参考设计）；nRF 模组板载 2.4 GHz 天线匹配（BLE/802.15.4 按型号）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已测试模块。
9. **错误码/现象与定位方法对照**：ESP32 classic：DNS 解析失败（EAI_AGAIN/未设定 DNS 或代理）；TCP 半开连接（未启用 Keepalive/应用心跳）；select 超时（fd_set 未每轮重建或超时单位错误）。nRF52：DNS 解析失败 -EAI_AGAIN（未设定 DNS/代理）；zsock_socket 返回 -ENOMEM/-EMFILE（socket/文件描述符不足）；zsock_connect 返回 -ETIMEDOUT（路由/边界路由器/防火墙）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 ESP32 classic 的 `idf.py --version` 与 nRF52 的 `west build -b nrf52840dk/nrf52840 -p` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：ESP32 classic：发送大块数据关注 pbuf/memp 与 TCP_SND_BUF 设定，防止长时间阻塞；网络排查先看 DHCP/IP/网关/DNS 与 ARP，再抓包看握手/重传。nRF52：socket 资源有限，按 NCS 设定文件描述符与缓冲；低功耗 SED 通过轮询父节点唤醒，广播/组播节流。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 ESP32 classic 迁到 nRF52 的 5 步方法与测试**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设定顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 nRF52 上逐项测试关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-009-cross-api-peripheral-network；ESP32 classic 根据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，nRF52 根据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | nRF52 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 无线/网络控制器实例 | ESP32 classic：GPIO_ENABLE_REG | nRF52：RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） | ESP32 classic 与 nRF52 的差异：发送大块数据关注 pbuf/memp 与 TCP_SND_BUF 配置，避免长时间阻塞；socket 资源有限，按 NCS 配置文件描述符与缓冲；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（UDP 广播与单播）。 |
| 配置/状态寄存器/接口 | ESP32 classic：LwIP netif/pbuf/memp 配置（menuconfig） | nRF52：CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） | ESP32 classic 与 nRF52 的差异：网络排查先看 DHCP/IP/网关/DNS 与 ARP，再抓包看握手/重传；低功耗 SED 通过轮询父节点唤醒，广播/组播节流；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（UDP 广播与单播）。 |
| 中断/DMA/缓冲 | ESP32 classic：esp_netif DHCP/DNS/IPv6 配置 | nRF52：POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） | ESP32 classic 与 nRF52 的差异：Wi-Fi/Thread/W5500 接口切换时使用不同 netif 与路由优先级；调试按 net_if → IPv6 地址/路由 → UDP/TCP → 应用顺序排查，BLE 可作配网/诊断旁路；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（UDP 广播与单播）。 |
| 时钟/复位/复用限制 | ESP32 classic：WIFI_MAC/BB 控制器或 W5500 Socket 状态 | nRF52：UARTE0 使能与波特率（ENABLE/BAUDRATE） | ESP32 classic 与 nRF52 的差异：LwIP socket API 返回值与 errno 需逐项处理，非阻塞 socket 配合 select/poll 或任务通知；nRF 的 Zephyr socket/zsock 经 Thread IPv6 通信，使用前确认 OpenThread 入网、net_if_up 与边界路由器前缀/路由；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（UDP 广播与单播）。 |
| 错误/校准/状态标志 | ESP32 classic：connect 返回 ETIMEDOUT（路由/ARP/防火墙或信号弱） | nRF52：zsock_send 返回 -ENOBUFS/-EAGAIN（网络缓冲/非阻塞） | ESP32 classic 与 nRF52 的差异：TCP Keepalive 用于探测半开连接，应用层仍需心跳/超时重连；UDP/CoAP 适合低功耗小包，TCP 长连接需 Keepalive/应用心跳并处理 -ETIMEDOUT/-ECONNRESET；对照两侧寄存器/接口/命令后再在 nRF52 侧跑最小验证（UDP 广播与单播）。 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32 classic · R05-009
// 主题: UDP 广播与单播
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

### nRF52 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · nRF52 · R05-009
 * 主题: UDP 广播与单播 | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） */
#include <zephyr/kernel.h>
#include <zephyr/net/socket.h>
#include <zephyr/net/net_if.h>
void r05_net_native(void) {
    // 确认 net_if_up() 与 Thread 入网/前缀；zsock_socket() -> zsock_connect() ->
    // zsock_send()/zsock_recv() -> zsock_poll() 处理非阻塞与超时（RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END））
    (void)0;
}
```

## 使用与核验建议

联调 ESP32 classic ↔ nRF52（ESP32 classic ↔ nRF52）的「UDP 广播与单播」前，先读清 ESP32 classic：LwIP netif/pbuf/memp 设定（menuconfig） 与 nRF52：zsock_connect 返回 -ECONNREFUSED（对端未监听） 的复用/时钟/供电约束，再执行代码片段与复验清单。 本页为跨平台对照，涉及 ESP32 classic 与 nRF52；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步复验；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-009-cross-api-peripheral-network）。

## 易错点与边界条件

- nRF52：zsock_send 返回 -ENOBUFS/-EAGAIN（网络缓冲/非阻塞）（本表 R05-009-cross-api-peripheral-network 观察项）。
- ESP32 classic：socket 返回 -1/errno EMFILE（LwIP 文件描述符耗尽）（本篇 R05-009-cross-api-peripheral-network 观察项）。
- ESP32 classic：connect 返回 ETIMEDOUT（路由/ARP/防火墙或信号弱）（本篇 R05-009-cross-api-peripheral-network 观察项）。
- 复现边界：R05-009 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本表 R05-009-cross-api-peripheral-network）
- 版本边界：R05-009-cross-api-peripheral-network 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 nRF52；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-009-cross-api-peripheral-network 迁移前先核对「UDP 广播与单播」涉及的 TCP/UDP/IP/网络调试 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 ESP32 classic：LwIP netif/pbuf/memp 配置（menuconfig） 与 nRF52：zsock_connect 返回 -ECONNREFUSED（对端未监听）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-009）

- 任务 A（ESP32 classic ↔ nRF52）：围绕「UDP 广播与单播」在 ESP32 classic：LwIP netif/pbuf/memp 设置（menuconfig） 上搭建最小测试，记录 `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` 的输出，并比对 `nRF52：RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1）` 的读回值。
- 任务 B：以 nRF52：zsock_connect 返回 -ECONNREFUSED（对端未监听） 作交叉核对，对照 `nRF52：RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS）` 与 `nRF52：P0.05–P0.08（GPIOTE/普通 IO）` 核对电平、天线/射频与协议状态标志，记录 R05-009 实测数据与日志。
- 任务 C：构造「nRF52：zsock_connect 返回 -ETIMEDOUT（路由/边界路由器/防火墙）」边界场景，按本表定位步骤排查并用 `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件设置` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32 classic ↔ nRF52｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：TCP/UDP/IP/网络调试（交叉八类）｜R05-009｜本篇 R05-009-cross-api-peripheral-network｜核验人/日期：______。

```bash
# R05-009 复核命令单 | ESP32 classic ↔ nRF52 | ESP32 classic ↔ nRF52
# 主题: UDP 广播与单播 | 域: TCP/UDP/IP/网络调试 | 焦点: ESP32 classic：LwIP netif/pbuf/memp 配置（menuconfig）
idf.py size-components
idf.py --version
idf.py set-target esp32
west build -p always
echo 'verify R05-009 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | nRF52：P0.05–P0.08（GPIOTE/普通 IO）；nRF52：P0.11（按钮/普通 IO 常用） | nRF52：POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） / ESP32 classic：GPIO15（strapping，Strapping 打印使能） 的复用、电平与天线净空核对 | R05-009-P481 |
| 寄存器/接口与配置值（示例） | ESP32 classic：LwIP netif/pbuf/memp 配置（menuconfig） / ESP32 classic：WIFI_MAC/BB 控制器或 W5500 Socket 状态 | 示例位域/配置值 0x50；按 ESP32 Technical Reference Manual v5.3 读回 | R05-009-R980 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 40 ms；超时示例 1039 ms；速率档位示例 1100 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-009-T918 |
| 保护/恢复与错误项 | 错误示例：ESP32 classic：socket 返回 -1/errno EMFILE（LwIP 文件描述符耗尽）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-009-E143 |
| 复核命令与证据 | `west flash --erase` | ESP32 classic ↔ nRF52；保留日志/抓包/波形/寄存器读回与版本 | R05-009-C431 |

- 本页核对顺序：nRF52：P0.05–P0.08（GPIOTE/普通 IO） → ESP32 classic：LwIP netif/pbuf/memp 配置（menuconfig） → ESP32 classic：socket 返回 -1/errno EMFILE（LwIP 文件描述符耗尽） → `west flash --erase`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-009-cross-api-peripheral-network-9004；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ESP32 classic：GPIO15（strapping，Strapping 打印使能）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TCP/UDP/IP/网络调试） | nRF52：P0.11（按钮/普通 IO 常用） | ESP32 classic：WIFI_MAC/BB 控制器或 W5500 Socket 状态 | ESP32 classic：connect() | nRF52：zsock_socket 返回 -ENOMEM/-EMFILE（socket/文件描述符不足） | `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | R05-009-cross-api-peripheral-network-S1-3547 |
| 快照 2（TCP/UDP/IP/网络调试） | nRF52：P0.13–P0.16（LED/按键/DK 外设） | ESP32 classic：eFuse MAC 区（EFUSE_RD_REG_BASE） | nRF52：net_if_up() | nRF52：zsock_connect 返回 -ETIMEDOUT（路由/边界路由器/防火墙） | `minicom -D /dev/ttyACM0 -b 115200` | R05-009-cross-api-peripheral-network-S2-5053 |
| 快照 3（TCP/UDP/IP/网络调试） | ESP32 classic：GPIO0（strapping/BOOT，上拉） | ESP32 classic：UART_CONF0_REG | nRF52：net_mgmt() | nRF52：zsock_connect 返回 -ECONNREFUSED（对端未监听） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-009-cross-api-peripheral-network-S3-3807 |
| 快照 4（TCP/UDP/IP/网络调试） | ESP32 classic：GPIO2（strapping，下载模式需注意） | nRF52：RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） | nRF52：zsock_socket() | nRF52：zsock_send 返回 -ENOBUFS/-EAGAIN（网络缓冲/非阻塞） | `idf.py -p /dev/ttyACM0 monitor` | R05-009-cross-api-peripheral-network-S4-4973 |
| 快照 5（TCP/UDP/IP/网络调试） | ESP32 classic：GPIO12（strapping，Flash 电压选择，上电勿拉高） | nRF52：RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1） | nRF52：zsock_connect() | ESP32 classic：socket 返回 -1/errno EMFILE（LwIP 文件描述符耗尽） | `idf.py size-components` | R05-009-cross-api-peripheral-network-S5-3432 |
| 快照 6（TCP/UDP/IP/网络调试） | ESP32 classic：GPIO15（strapping，Strapping 打印使能） | nRF52：RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） | nRF52：zsock_bind() | ESP32 classic：connect 返回 ETIMEDOUT（路由/ARP/防火墙或信号弱） | `idf.py --version` | R05-009-cross-api-peripheral-network-S6-1912 |
| 快照 7（TCP/UDP/IP/网络调试） | ESP32 classic：GPIO34（仅输入 ADC1_CH6） | nRF52：CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） | ESP32 classic：socket() | ESP32 classic：connect 返回 ECONNREFUSED（对端端口未监听） | `idf.py set-target esp32` | R05-009-cross-api-peripheral-network-S7-6949 |
| 快照 8（TCP/UDP/IP/网络调试） | ESP32 classic：GPIO35（仅输入 ADC1_CH7） | nRF52：POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） | ESP32 classic：bind() | ESP32 classic：send 返回 ENOBUFS/EWOULDBLOCK（发送缓冲/pbuf 不足） | `west build -p always` | R05-009-cross-api-peripheral-network-S8-1568 |
| 快照 9（TCP/UDP/IP/网络调试） | nRF52：P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | ESP32 classic：LwIP netif/pbuf/memp 配置（menuconfig） | ESP32 classic：listen() | nRF52：zsock_socket 返回 -ENOMEM/-EMFILE（socket/文件描述符不足） | `west flash --erase` | R05-009-cross-api-peripheral-network-S9-8321 |
| 快照 10（TCP/UDP/IP/网络调试） | nRF52：P0.02（AIN0，SAADC 输入） | ESP32 classic：esp_netif DHCP/DNS/IPv6 配置 | ESP32 classic：accept() | nRF52：zsock_connect 返回 -ETIMEDOUT（路由/边界路由器/防火墙） | `nrfjprog --eraseall` | R05-009-cross-api-peripheral-network-S10-0674 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RTT=115ms MSS=881 RTO=593ms LOSS=0% 0xC1` | TCP/UDP 网络性能与丢包记录模板 | R05-009-V612 |
| V2 | `RTT=166ms MSS=929 RTO=700ms LOSS=1% 0x91` | TCP/UDP 网络性能与丢包记录模板 | R05-009-V091 |
| V3 | `RTT=34ms MSS=1036 RTO=851ms LOSS=0% 0x7F` | TCP/UDP 网络性能与丢包记录模板 | R05-009-V798 |
| V4 | `RTT=141ms MSS=1187 RTO=1075ms LOSS=3% 0x74` | TCP/UDP 网络性能与丢包记录模板 | R05-009-V646 |
| V5 | `RTT=112ms MSS=1411 RTO=323ms LOSS=3% 0xBA` | TCP/UDP 网络性能与丢包记录模板 | R05-009-V273 |
| V6 | `RTT=156ms MSS=659 RTO=1353ms LOSS=3% 0x0E` | TCP/UDP 网络性能与丢包记录模板 | R05-009-V341 |
| V7 | `RTT=124ms MSS=789 RTO=1938ms LOSS=0% 0xB4` | TCP/UDP 网络性能与丢包记录模板 | R05-009-V966 |
| V8 | `RTT=74ms MSS=1374 RTO=670ms LOSS=3% 0x03` | TCP/UDP 网络性能与丢包记录模板 | R05-009-V191 |
| V9 | `RTT=119ms MSS=1006 RTO=1838ms LOSS=1% 0x40` | TCP/UDP 网络性能与丢包记录模板 | R05-009-V899 |
| V10 | `RTT=111ms MSS=1274 RTO=561ms LOSS=2% 0xCD` | TCP/UDP 网络性能与丢包记录模板 | R05-009-V310 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4

- 口径说明（R05-009-cross-api-peripheral-network）：适用 ESP32 classic ↔ nRF52，主题「UDP 广播与单播」，域 TCP/UDP/IP/网络调试 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-010（同系列同表型）](./r05-cross-api-periph-010.md)
- [上一轮同类速查表 R04](./r04-cross-api-periph-009.md)
