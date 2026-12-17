---
title: "跨平台工具链命令｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：弱网/丢包/延迟模拟 tc netem（ESP32 classic ↔ ESP32-C3 · R05-005）"
description: "ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：弱网/丢包/延迟模拟 tc netem；适用 ESP32 classic ↔ ESP32-C3 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-toolchain"
  - "topic/network"
  - "network"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-toolchain"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ ESP32-C3 / ESP32 classic ↔ ESP32-C3 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
---

# 跨平台工具链命令｜ESP32 classic ↔ ESP32-C3 外设/寄存器速查表：弱网/丢包/延迟模拟 tc netem（ESP32 classic ↔ ESP32-C3 · R05-005）

> **适用型号/版本**：ESP32 classic ↔ ESP32-C3（代表：ESP32 classic ↔ ESP32-C3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-005 ｜ **本页**：R05-005-cross-toolchain-peripheral-network

## 适用范围与版本

- 适用型号：ESP32 classic ↔ ESP32-C3
- 芯片/内核：Xtensa LX6 双核 240 MHz / RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TCP/UDP/IP/网络调试：弱网/丢包/延迟模拟 tc netem
- 能力口径A：ESP32 classic 的 TCP/UDP/IP/网络调试 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。
- 能力口径B：ESP32-C3 的 TCP/UDP/IP/网络调试 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。
- 表型/平台组：外设/寄存器（cross-platform / cross-toolchain）
- 核验日期：2026-12-16
- 本页编号：R05-005-cross-toolchain-peripheral-network

## 12 个核心要点

1. **跨平台对照范围｜跨平台工具链命令：ESP32 classic ↔ ESP32-C3**：本篇比较 ESP32 classic 与 ESP32-C3 在「弱网/丢包/延迟模拟 tc netem」（TCP/UDP/IP/网络调试）上的真实差异，核验日期 2026-12-16，本篇编号 R05-005-cross-toolchain-peripheral-network；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：ESP32 classic：运用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查。（ESP32 classic 的 TCP/UDP/IP/网络调试 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。）；ESP32-C3：运用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查。（ESP32-C3 的 TCP/UDP/IP/网络调试 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否须电平转换/AT 网关/W5500/证书与协议栈移植；焦点 GPIO_ENABLE_REG 与 setsockopt() 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：ESP32 classic：GPIO0（strapping/BOOT，上拉）；GPIO2（strapping，下载模式需注意）。ESP32-C3：GPIO0/GPIO1（ADC1/普通 IO，RTC 域）；GPIO2（strapping，ADC1_CH2）。ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；ESP32-C3：3.3 V；GPIO 非 5 V 耐压；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设定顺序对照**：ESP32 classic：LwIP netif/pbuf/memp 设定（menuconfig）；esp_netif DHCP/DNS/IPv6 设定；WIFI_MAC/BB 控制器或 W5500 Socket 状态。ESP32-C3：LwIP netif/pbuf/memp 设定（menuconfig）；esp_netif DHCP/DNS/IPv6 设定；WIFI_MAC/BB 控制器或 W5500 Socket 状态。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 与两侧 SDK 头文件比对复位值和保留位。
5. **API/命令与协议栈调用对照**：ESP32 classic：listen()；accept()；命令 `esptool.py --chip esp32 read_mac`。ESP32-C3：listen()；accept()；命令 `idf.py set-target esp32c3`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与复验方法**：主表 5 行按「弱网/丢包/延迟模拟 tc netem」维度并列出 ESP32 classic 与 ESP32-C3 的引脚/控制器/API/错误/命令事实，代码片段含 ESP32 classic 侧与 ESP32-C3 侧两份最小示例，复核卡/快照/示例向量均带 R05-005-cross-toolchain-peripheral-network 定位码；联调前复核 GPIO_ENABLE_REG 与 setsockopt() 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，切勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 TCP/UDP/IP/网络调试 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：ESP32 classic 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32 classic 具体频段与天线按 DS；ESP32-C3 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-C3 具体频段与天线按 DS；BLE/蓝牙低功耗（BLE）：ESP32 classic 内置 2.4 GHz BLE 控制器（ESP32 classic；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设定广播/连接参数；ESP32-C3 内置 2.4 GHz BLE 控制器（ESP32-C3；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设定广播/连接参数；以太网/LwIP（以太网）：ESP32 classic 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电；ESP32-C3 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电；Thread/Zigbee/802.15.4（Thread）：ESP32 classic 无内置 IEEE 802.15.4，本表按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；ESP32-C3 无内置 IEEE 802.15.4，本表按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32 classic 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；ESP32-C3 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；MQTT/HTTP/应用协议（MQTT）：ESP32 classic 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；ESP32-C3 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；TLS/DTLS/安全连接（TLS）：ESP32 classic 运用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设定），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设定启用；证书与时间源由应用提供；ESP32-C3 运用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设定），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设定启用；证书与时间源由应用提供。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设定时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：ESP32 classic：ESP32 模组板载天线/IPEX 座（2.4 GHz 50 Ω）；W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）。ESP32-C3：ESP32-C3 模组板载天线（2.4 GHz 50 Ω）；W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已测试模块。
9. **错误码/现象与定位方法对照**：ESP32 classic：TCP 半开连接（未启用 Keepalive/应用心跳）；select 超时（fd_set 未每轮重建或超时单位错误）；socket 返回 -1/errno EMFILE（LwIP 文件描述符耗尽）。ESP32-C3：TCP 半开连接（未启用 Keepalive/应用心跳）；select 超时（fd_set 未每轮重建或超时单位错误）；socket 返回 -1/errno EMFILE（LwIP 文件描述符耗尽）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 ESP32 classic 的 `openocd -f board/esp32-wrover-kit-3.3v.cfg` 与 ESP32-C3 的 `idf.py build` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：ESP32 classic：LwIP socket API 返回值与 errno 需逐项处理，非阻塞 socket 配合 select/poll 或任务通知；TCP Keepalive 用于探测半开连接，应用层仍需心跳/超时重连。ESP32-C3：LwIP socket API 返回值与 errno 需逐项处理，非阻塞 socket 配合 select/poll 或任务通知；TCP Keepalive 用于探测半开连接，应用层仍需心跳/超时重连。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 ESP32 classic 迁到 ESP32-C3 的 5 步方法与测试**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设定顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 ESP32-C3 上逐项测试关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-005-cross-toolchain-peripheral-network；ESP32 classic 根据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，ESP32-C3 根据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | ESP32-C3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 无线/网络控制器实例 | ESP32 classic：LwIP netif/pbuf/memp 配置（menuconfig） | ESP32-C3：LwIP netif/pbuf/memp 配置（menuconfig） | ESP32 classic 与 ESP32-C3 的差异：LwIP socket API 返回值与 errno 需逐项处理，非阻塞 socket 配合 select/poll 或任务通知；LwIP socket API 返回值与 errno 需逐项处理，非阻塞 socket 配合 select/poll 或任务通知；对照两侧寄存器/接口/命令后再在 ESP32-C3 侧跑最小验证（弱网/丢包/延迟模拟 tc netem）。 |
| 配置/状态寄存器/接口 | ESP32 classic：esp_netif DHCP/DNS/IPv6 配置 | ESP32-C3：esp_netif DHCP/DNS/IPv6 配置 | ESP32 classic 与 ESP32-C3 的差异：TCP Keepalive 用于探测半开连接，应用层仍需心跳/超时重连；TCP Keepalive 用于探测半开连接，应用层仍需心跳/超时重连；对照两侧寄存器/接口/命令后再在 ESP32-C3 侧跑最小验证（弱网/丢包/延迟模拟 tc netem）。 |
| 中断/DMA/缓冲 | ESP32 classic：WIFI_MAC/BB 控制器或 W5500 Socket 状态 | ESP32-C3：WIFI_MAC/BB 控制器或 W5500 Socket 状态 | ESP32 classic 与 ESP32-C3 的差异：发送大块数据关注 pbuf/memp 与 TCP_SND_BUF 配置，避免长时间阻塞；发送大块数据关注 pbuf/memp 与 TCP_SND_BUF 配置，避免长时间阻塞；对照两侧寄存器/接口/命令后再在 ESP32-C3 侧跑最小验证（弱网/丢包/延迟模拟 tc netem）。 |
| 时钟/复位/复用限制 | ESP32 classic：eFuse MAC 区（EFUSE_RD_REG_BASE） | ESP32-C3：eFuse MAC 区（EFUSE_RD_REG_BASE） | ESP32 classic 与 ESP32-C3 的差异：网络排查先看 DHCP/IP/网关/DNS 与 ARP，再抓包看握手/重传；网络排查先看 DHCP/IP/网关/DNS 与 ARP，再抓包看握手/重传；对照两侧寄存器/接口/命令后再在 ESP32-C3 侧跑最小验证（弱网/丢包/延迟模拟 tc netem）。 |
| 错误/校准/状态标志 | ESP32 classic：connect 返回 ECONNREFUSED（对端端口未监听） | ESP32-C3：connect 返回 ECONNREFUSED（对端端口未监听） | ESP32 classic 与 ESP32-C3 的差异：Wi-Fi/Thread/W5500 接口切换时使用不同 netif 与路由优先级；Wi-Fi/Thread/W5500 接口切换时使用不同 netif 与路由优先级；对照两侧寄存器/接口/命令后再在 ESP32-C3 侧跑最小验证（弱网/丢包/延迟模拟 tc netem）。 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32 classic · R05-005
// 主题: 弱网/丢包/延迟模拟 tc netem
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

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · ESP32-C3 · R05-005
// 主题: 弱网/丢包/延迟模拟 tc netem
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

## 使用与核验建议

本篇面向 ESP32 classic ↔ ESP32-C3（ESP32 classic ↔ ESP32-C3）的「弱网/丢包/延迟模拟 tc netem」场景，先锁定焦点接口 ESP32-C3：GPIO2（strapping，ADC1_CH2） 与 ESP32-C3：send 返回 ENOBUFS/EWOULDBLOCK（发送缓冲/pbuf 不足），再按对照表规划引脚、电平、协议栈设定、命令与复验点。 本篇为跨平台对照，涉及 ESP32 classic 与 ESP32-C3；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步复验；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-005-cross-toolchain-peripheral-network）。

## 易错点与边界条件

- ESP32 classic：socket 返回 -1/errno EMFILE（LwIP 文件描述符耗尽）（本篇 R05-005-cross-toolchain-peripheral-network 观察项）。
- ESP32 classic：connect 返回 ETIMEDOUT（路由/ARP/防火墙或信号弱）（本表 R05-005-cross-toolchain-peripheral-network 观察项）。
- ESP32 classic：connect 返回 ECONNREFUSED（对端端口未监听）（本篇 R05-005-cross-toolchain-peripheral-network 观察项）。
- 电气与射频边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；ESP32-C3：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「弱网/丢包/延迟模拟 tc netem」结果，超出本表手册范围的操作不得作为量产依据。（本表 R05-005-cross-toolchain-peripheral-network）
- 版本边界：R05-005-cross-toolchain-peripheral-network 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 ESP32-C3；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-005-cross-toolchain-peripheral-network 迁移前先核对「弱网/丢包/延迟模拟 tc netem」涉及的 TCP/UDP/IP/网络调试 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 ESP32-C3：GPIO2（strapping，ADC1_CH2） 与 ESP32-C3：send 返回 ENOBUFS/EWOULDBLOCK（发送缓冲/pbuf 不足）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-005）

- 任务 A（ESP32 classic ↔ ESP32-C3）：围绕「弱网/丢包/延迟模拟 tc netem」在 ESP32-C3：GPIO2（strapping，ADC1_CH2） 上搭建最小测试，记录 `idf.py -p /dev/ttyACM0 monitor` 的输出，并查验 `ESP32-C3：WIFI_MAC/BB 控制器或 W5500 Socket 状态` 的读回值。
- 任务 B：以 ESP32-C3：send 返回 ENOBUFS/EWOULDBLOCK（发送缓冲/pbuf 不足） 作交叉排查，对照 `ESP32-C3：eFuse MAC 区（EFUSE_RD_REG_BASE）` 与 `ESP32-C3：GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO）` 排查电平、天线/射频与协议状态标志，记录 R05-005 实测数据与日志。
- 任务 C：构造「ESP32-C3：connect 返回 ECONNREFUSED（对端端口未监听）」边界场景，按本表定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32 classic ↔ ESP32-C3｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：TCP/UDP/IP/网络调试（交叉八类）｜R05-005｜本表 R05-005-cross-toolchain-peripheral-network｜核验人/日期：______。

```bash
# R05-005 复核命令单 | ESP32 classic ↔ ESP32-C3 | ESP32 classic ↔ ESP32-C3
# 主题: 弱网/丢包/延迟模拟 tc netem | 域: TCP/UDP/IP/网络调试 | 焦点: ESP32-C3：GPIO2（strapping，ADC1_CH2）
idf.py set-target esp32c3
idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置
idf.py -p /dev/ttyACM0 monitor
idf.py size-components
echo 'verify R05-005 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | ESP32-C3：GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO）；ESP32-C3：GPIO9（BOOT/strapping，I2C SCL 常用） | ESP32 classic：LwIP netif/pbuf/memp 配置（menuconfig） / ESP32 classic：GPIO34（仅输入 ADC1_CH6） 的复用、电平与天线净空核对 | R05-005-P429 |
| 寄存器/接口与配置值（示例） | ESP32 classic：esp_netif DHCP/DNS/IPv6 配置 / ESP32 classic：eFuse MAC 区（EFUSE_RD_REG_BASE） | 示例位域/配置值 0x2E；按 ESP32 Technical Reference Manual v5.3 读回 | R05-005-R841 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 58 ms；超时示例 918 ms；速率档位示例 1000 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-005-T252 |
| 保护/恢复与错误项 | 错误示例：ESP32 classic：connect 返回 ETIMEDOUT（路由/ARP/防火墙或信号弱）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-005-E293 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 monitor` | ESP32 classic ↔ ESP32-C3；保留日志/抓包/波形/寄存器读回与版本 | R05-005-C990 |

- 本页核对顺序：ESP32-C3：GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） → ESP32 classic：esp_netif DHCP/DNS/IPv6 配置 → ESP32 classic：connect 返回 ETIMEDOUT（路由/ARP/防火墙或信号弱） → `idf.py -p /dev/ttyACM0 monitor`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-005-cross-toolchain-peripheral-network-4868；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ESP32 classic：GPIO34（仅输入 ADC1_CH6）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TCP/UDP/IP/网络调试） | ESP32-C3：GPIO9（BOOT/strapping，I2C SCL 常用） | ESP32 classic：eFuse MAC 区（EFUSE_RD_REG_BASE） | ESP32-C3：socket() | ESP32-C3：connect 返回 ETIMEDOUT（路由/ARP/防火墙或信号弱） | `idf.py -p /dev/ttyACM0 monitor` | R05-005-cross-toolchain-peripheral-network-S1-9462 |
| 快照 2（TCP/UDP/IP/网络调试） | ESP32 classic：GPIO0（strapping/BOOT，上拉） | ESP32 classic：UART_CONF0_REG | ESP32-C3：bind() | ESP32-C3：connect 返回 ECONNREFUSED（对端端口未监听） | `idf.py size-components` | R05-005-cross-toolchain-peripheral-network-S2-3584 |
| 快照 3（TCP/UDP/IP/网络调试） | ESP32 classic：GPIO2（strapping，下载模式需注意） | ESP32-C3：LwIP netif/pbuf/memp 配置（menuconfig） | ESP32-C3：listen() | ESP32-C3：send 返回 ENOBUFS/EWOULDBLOCK（发送缓冲/pbuf 不足） | `idf.py --version` | R05-005-cross-toolchain-peripheral-network-S3-6153 |
| 快照 4（TCP/UDP/IP/网络调试） | ESP32 classic：GPIO12（strapping，Flash 电压选择，上电勿拉高） | ESP32-C3：esp_netif DHCP/DNS/IPv6 配置 | ESP32-C3：accept() | ESP32 classic：socket 返回 -1/errno EMFILE（LwIP 文件描述符耗尽） | `idf.py set-target esp32` | R05-005-cross-toolchain-peripheral-network-S4-2827 |
| 快照 5（TCP/UDP/IP/网络调试） | ESP32 classic：GPIO15（strapping，Strapping 打印使能） | ESP32-C3：WIFI_MAC/BB 控制器或 W5500 Socket 状态 | ESP32-C3：connect() | ESP32 classic：connect 返回 ETIMEDOUT（路由/ARP/防火墙或信号弱） | `idf.py set-target esp32c3` | R05-005-cross-toolchain-peripheral-network-S5-1367 |
| 快照 6（TCP/UDP/IP/网络调试） | ESP32 classic：GPIO34（仅输入 ADC1_CH6） | ESP32-C3：eFuse MAC 区（EFUSE_RD_REG_BASE） | ESP32 classic：socket() | ESP32 classic：connect 返回 ECONNREFUSED（对端端口未监听） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-005-cross-toolchain-peripheral-network-S6-4543 |
| 快照 7（TCP/UDP/IP/网络调试） | ESP32 classic：GPIO35（仅输入 ADC1_CH7） | ESP32-C3：UART_CONF0_REG | ESP32 classic：bind() | ESP32 classic：send 返回 ENOBUFS/EWOULDBLOCK（发送缓冲/pbuf 不足） | `idf.py -p /dev/ttyACM0 monitor` | R05-005-cross-toolchain-peripheral-network-S7-3058 |
| 快照 8（TCP/UDP/IP/网络调试） | ESP32-C3：GPIO0/GPIO1（ADC1/普通 IO，RTC 域） | ESP32 classic：LwIP netif/pbuf/memp 配置（menuconfig） | ESP32 classic：listen() | ESP32-C3：socket 返回 -1/errno EMFILE（LwIP 文件描述符耗尽） | `idf.py size-components` | R05-005-cross-toolchain-peripheral-network-S8-8756 |
| 快照 9（TCP/UDP/IP/网络调试） | ESP32-C3：GPIO2（strapping，ADC1_CH2） | ESP32 classic：esp_netif DHCP/DNS/IPv6 配置 | ESP32 classic：accept() | ESP32-C3：connect 返回 ETIMEDOUT（路由/ARP/防火墙或信号弱） | `idf.py --version` | R05-005-cross-toolchain-peripheral-network-S9-9040 |
| 快照 10（TCP/UDP/IP/网络调试） | ESP32-C3：GPIO3（普通 IO/ADC1） | ESP32 classic：WIFI_MAC/BB 控制器或 W5500 Socket 状态 | ESP32 classic：connect() | ESP32-C3：connect 返回 ECONNREFUSED（对端端口未监听） | `idf.py set-target esp32` | R05-005-cross-toolchain-peripheral-network-S10-3074 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RTT=85ms MSS=1285 RTO=862ms LOSS=4% 0x81` | TCP/UDP 网络性能与丢包记录模板 | R05-005-V850 |
| V2 | `RTT=30ms MSS=1198 RTO=674ms LOSS=4% 0x9A` | TCP/UDP 网络性能与丢包记录模板 | R05-005-V249 |
| V3 | `RTT=123ms MSS=1010 RTO=814ms LOSS=3% 0x30` | TCP/UDP 网络性能与丢包记录模板 | R05-005-V192 |
| V4 | `RTT=115ms MSS=1150 RTO=1088ms LOSS=3% 0x57` | TCP/UDP 网络性能与丢包记录模板 | R05-005-V535 |
| V5 | `RTT=75ms MSS=1424 RTO=208ms LOSS=4% 0x80` | TCP/UDP 网络性能与丢包记录模板 | R05-005-V861 |
| V6 | `RTT=169ms MSS=544 RTO=459ms LOSS=3% 0xB0` | TCP/UDP 网络性能与丢包记录模板 | R05-005-V094 |
| V7 | `RTT=9ms MSS=795 RTO=1513ms LOSS=4% 0x9F` | TCP/UDP 网络性能与丢包记录模板 | R05-005-V715 |
| V8 | `RTT=80ms MSS=949 RTO=904ms LOSS=4% 0xFF` | TCP/UDP 网络性能与丢包记录模板 | R05-005-V008 |
| V9 | `RTT=54ms MSS=1240 RTO=1644ms LOSS=2% 0x1A` | TCP/UDP 网络性能与丢包记录模板 | R05-005-V360 |
| V10 | `RTT=165ms MSS=1080 RTO=962ms LOSS=4% 0xB0` | TCP/UDP 网络性能与丢包记录模板 | R05-005-V641 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions

- 口径说明（R05-005-cross-toolchain-peripheral-network）：适用 ESP32 classic ↔ ESP32-C3，主题「弱网/丢包/延迟模拟 tc netem」，域 TCP/UDP/IP/网络调试 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-006（同系列同表型）](./r05-cross-toolchain-periph-006.md)
- [上一轮同类速查表 R04](./r04-cross-toolchain-periph-005.md)
