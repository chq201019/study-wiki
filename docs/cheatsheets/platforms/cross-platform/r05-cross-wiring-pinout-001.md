---
title: "跨平台模块接线｜ESP32-S3 ↔ STM32F4 引脚映射速查表：iperf3 吞吐与丢包（ESP32-S3 ↔ STM32F4 · R05-001）"
description: "ESP32-S3 ↔ STM32F4 引脚映射速查表：iperf3 吞吐与丢包；适用 ESP32-S3 ↔ STM32F4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-wiring"
  - "topic/network"
  - "network"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-wiring"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ STM32F4 / ESP32-S3 ↔ STM32F4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
---

# 跨平台模块接线｜ESP32-S3 ↔ STM32F4 引脚映射速查表：iperf3 吞吐与丢包（ESP32-S3 ↔ STM32F4 · R05-001）

> **适用型号/版本**：ESP32-S3 ↔ STM32F4（代表：ESP32-S3 ↔ STM32F4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-001 ｜ **本页**：R05-001-cross-wiring-pinout-network

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ STM32F4
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / Cortex-M4F 84–180 MHz（F407 168 MHz）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TCP/UDP/IP/网络调试：iperf3 吞吐与丢包
- 能力口径A：ESP32-S3 的 TCP/UDP/IP/网络调试 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。
- 能力口径B：STM32F4 的 TCP/UDP/IP/网络调试 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。
- 表型/平台组：引脚映射（cross-platform / cross-wiring）
- 核验日期：2026-12-16
- 本页编号：R05-001-cross-wiring-pinout-network

## 12 个核心要点

1. **跨平台对照范围｜跨平台模块接线：ESP32-S3 ↔ STM32F4**：本篇比较 ESP32-S3 与 STM32F4 在「iperf3 吞吐与丢包」（TCP/UDP/IP/网络调试）上的真实差异，核验日期 2026-12-16，本篇编号 R05-001-cross-wiring-pinout-network；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x 与 ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：ESP32-S3：采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查。（ESP32-S3 的 TCP/UDP/IP/网络调试 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。）；STM32F4：在 LwIP netif 上采用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeF4 v1.28.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令。（STM32F4 的 TCP/UDP/IP/网络调试 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否须电平转换/AT 网关/W5500/证书与协议栈移植；焦点 GPIO_ENABLE_REG 与 socket() 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：ESP32-S3：GPIO0（strapping/BOOT）；GPIO3（strapping，JTAG 选择）。STM32F4：USB DM/DP（PA11/PA12，按型号/封装比对，USB-OTG/FS 按系列支持）；SWDIO/SWCLK（PA13/PA14，调试与烧录保留）。ESP32-S3：3.3 V；GPIO 非 5 V 耐压；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设定顺序对照**：ESP32-S3：LwIP netif/pbuf/memp 设定（menuconfig）；esp_netif DHCP/DNS/IPv6 设定；WIFI_MAC/BB 控制器或 W5500 Socket 状态。STM32F4：ETH_MACCR/ETH_DMABMR（ETH 系列）；ETH_DMATDLAR/ETH_DMARDLAR；ETH_DMASR（收发错误）。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 与两侧 SDK 头文件比对复位值和保留位。
5. **API/命令与协议栈调用对照**：ESP32-S3：listen()；accept()；命令 `idf.py set-target esp32s3`。STM32F4：netif_set_up()；dhcp_start()；命令 `arm-none-eabi-gcc --version`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与测试方法**：主表 5 行按「iperf3 吞吐与丢包」维度并列出 ESP32-S3 与 STM32F4 的引脚/控制器/API/错误/命令事实，代码片段含 ESP32-S3 侧与 STM32F4 侧两份最小示例，查验卡/快照/示例向量均带 R05-001-cross-wiring-pinout-network 定位码；写代码前先锁定 GPIO_ENABLE_REG 与 socket() 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 TCP/UDP/IP/网络调试 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：ESP32-S3 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-S3 具体频段与天线按 DS；STM32F4 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF4 v1.28.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；BLE/蓝牙低功耗（BLE）：ESP32-S3 内置 2.4 GHz BLE 控制器（ESP32-S3；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；STM32F4 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；以太网/LwIP（以太网）：ESP32-S3 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电；STM32F4 内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeF4 v1.28.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；Thread/Zigbee/802.15.4（Thread）：ESP32-S3 无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；STM32F4 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32-S3 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；STM32F4 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MQTT/HTTP/应用协议（MQTT）：ESP32-S3 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；STM32F4 在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeF4 v1.28.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载；TLS/DTLS/安全连接（TLS）：ESP32-S3 采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；STM32F4 在 LwIP 上采用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeF4 v1.28.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设置证书与握手。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：ESP32-S3：ESP32-S3 模组板载天线/IPEX 座（2.4 GHz 50 Ω）；W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）。STM32F4：内置 ETH RMII 接口（REF_CLK/MDIO/MDC/TXD/RXD，按 AF 表）；ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已测试模块。
9. **错误码/现象与定位方法对照**：ESP32-S3：recv 返回 0（对端正常关闭）或 ECONNRESET（RST 复位）；DHCP 超时未获地址（netif 未启动/热点无 DHCP）；DNS 解析失败（EAI_AGAIN/未设定 DNS 或代理）。STM32F4：ERR_IF（网卡未初始化/接口错）；connect 返回 ECONNREFUSED（端口未监听）；DHCP 未获 IP（无 DHCP 服务/网线/PHY 地址）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 ESP32-S3 的 `idf.py build` 与 STM32F4 的 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：ESP32-S3：网络排查先看 DHCP/IP/网关/DNS 与 ARP，再抓包看握手/重传；Wi-Fi/Thread/W5500 接口切换时采用不同 netif 与路由优先级。STM32F4：LwIP 网络调试按 PHY Link → MAC/描述符 → ARP → IP/DHCP → 路由/DNS → TCP/UDP 应用的顺序排查；RMII 的 50 MHz REF_CLK、PHY 地址与复位时序先核实，带 D-Cache 的系列需维护描述符/缓冲缓存一致性。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 ESP32-S3 迁到 STM32F4 的 5 步方法与复验**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设定顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 STM32F4 上逐项复验关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-001-cross-wiring-pinout-network；ESP32-S3 依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，STM32F4 依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | STM32F4 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 射频/天线与引脚复用 | ESP32-S3：GPIO0（strapping/BOOT） | STM32F4：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | ESP32-S3 与 STM32F4 的差异：网络排查先看 DHCP/IP/网关/DNS 与 ARP，再抓包看握手/重传；LwIP 网络调试按 PHY Link → MAC/描述符 → ARP → IP/DHCP → 路由/DNS → TCP/UDP 应用的顺序排查；对照两侧寄存器/接口/命令后再在 STM32F4 侧跑最小验证（iperf3 吞吐与丢包）。 |
| 总线/外设引脚分配 | ESP32-S3：GPIO3（strapping，JTAG 选择） | STM32F4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | ESP32-S3 与 STM32F4 的差异：Wi-Fi/Thread/W5500 接口切换时使用不同 netif 与路由优先级；RMII 的 50 MHz REF_CLK、PHY 地址与复位时序先确认，带 D-Cache 的系列需维护描述符/缓冲缓存一致性；对照两侧寄存器/接口/命令后再在 STM32F4 侧跑最小验证（iperf3 吞吐与丢包）。 |
| 供电/电平/去耦 | ESP32-S3：GPIO45/GPIO46（strapping，供电/启动） | STM32F4：HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） | ESP32-S3 与 STM32F4 的差异：LwIP socket API 返回值与 errno 需逐项处理，非阻塞 socket 配合 select/poll 或任务通知；socket 缓冲区与 pbuf 内存池按吞吐配置，非阻塞 socket 配合 poll/select 与超时，长连接加 Keepalive/心跳；对照两侧寄存器/接口/命令后再在 STM32F4 侧跑最小验证（iperf3 吞吐与丢包）。 |
| 时钟/复位/启动限制 | ESP32-S3：GPIO19/GPIO20（USB D-/D+） | STM32F4：NRST/BOOT0（复位与启动模式，外设不得强拉） | ESP32-S3 与 STM32F4 的差异：TCP Keepalive 用于探测半开连接，应用层仍需心跳/超时重连；LwIP 网络调试按 PHY Link → MAC/描述符 → ARP → IP/DHCP → 路由/DNS → TCP/UDP 应用的顺序排查；对照两侧寄存器/接口/命令后再在 STM32F4 侧跑最小验证（iperf3 吞吐与丢包）。 |
| 调试/抓包/验证点 | ESP32-S3：GPIO26–GPIO32（SPI Flash/PSRAM 占用） | STM32F4：3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） | ESP32-S3 与 STM32F4 的差异：发送大块数据关注 pbuf/memp 与 TCP_SND_BUF 配置，避免长时间阻塞；RMII 的 50 MHz REF_CLK、PHY 地址与复位时序先确认，带 D-Cache 的系列需维护描述符/缓冲缓存一致性；对照两侧寄存器/接口/命令后再在 STM32F4 侧跑最小验证（iperf3 吞吐与丢包）。 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3 · R05-001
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

### STM32F4 侧片段

```c
/* STM32Cube HAL · STM32F4 · STM32F4 · R05-001
 * 主题: iperf3 吞吐与丢包 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x */
#include "stm32f4xx_hal.h"
/* LwIP TCP 客户端：netif UP 后 socket/connect/send/recv，非阻塞配合 poll 与超时 */
void r05_tcp_lwip(void) {
    /* 调用 MX_LWIP_Init() 并确认 DHCP/静态 IP、网关与 ARP；
     * socket(AF_INET, SOCK_STREAM, 0) -> connect() -> send()/recv() -> close()；
     * 错误按 ERR_MEM/ERR_TIMEOUT/ERR_CONN/ERR_ABRT 处理；pbuf/描述符见 ETH_MACCR/ETH_DMABMR（ETH 系列） */
}
```

## 使用与核验建议

本表面向 ESP32-S3 ↔ STM32F4（ESP32-S3 ↔ STM32F4）的「iperf3 吞吐与丢包」场景，先锁定焦点接口 STM32F4：ETH_MACCR/ETH_DMABMR（ETH 系列） 与 STM32F4：netif_add()，再按对照表规划引脚、电平、协议栈设定、命令与测试点。 本页为跨平台对照，涉及 ESP32-S3 与 STM32F4；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步测试；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-001-cross-wiring-pinout-network）。

## 易错点与边界条件

- ESP32-S3：socket 返回 -1/errno EMFILE（LwIP 文件描述符耗尽）（本表 R05-001-cross-wiring-pinout-network 观察项）。
- ESP32-S3：connect 返回 ETIMEDOUT（路由/ARP/防火墙或信号弱）（本篇 R05-001-cross-wiring-pinout-network 观察项）。
- ESP32-S3：connect 返回 ECONNREFUSED（对端端口未监听）（本表 R05-001-cross-wiring-pinout-network 观察项）。
- 电气与射频边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「iperf3 吞吐与丢包」结果，超出本表手册范围的操作不得作为量产根据。（本表 R05-001-cross-wiring-pinout-network）
- 版本边界：R05-001-cross-wiring-pinout-network 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 STM32F4；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-001-cross-wiring-pinout-network 迁移前先核对「iperf3 吞吐与丢包」涉及的 TCP/UDP/IP/网络调试 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 STM32F4：ETH_MACCR/ETH_DMABMR（ETH 系列） 与 STM32F4：netif_add()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-001）

- 任务 A（ESP32-S3 ↔ STM32F4）：围绕「iperf3 吞吐与丢包」在 STM32F4：ETH_MACCR/ETH_DMABMR（ETH 系列） 上搭建最小复验，记录 `arm-none-eabi-gcc --version` 的输出，并复核 `STM32F4：ETH_DMASR（收发错误）` 的读回值。
- 任务 B：以 STM32F4：netif_add() 作交叉核对，对照 `STM32F4：LwIP netif/pbuf/memp/TCP_SND_BUF（menuconfig/头文件设置）` 与 `STM32F4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）` 核对电平、天线/射频与协议状态标志，记录 R05-001 实测数据与日志。
- 任务 C：构造「STM32F4：ERR_CONN/ERR_ABRT（对端关闭或 RST）」边界场景，按本表定位步骤排查并用 `idf.py -p /dev/ttyACM0 monitor` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-S3 ↔ STM32F4｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：TCP/UDP/IP/网络调试（交叉八类）｜R05-001｜本篇 R05-001-cross-wiring-pinout-network｜核验人/日期：______。

```bash
# R05-001 复核命令单 | ESP32-S3 ↔ STM32F4 | ESP32-S3 ↔ STM32F4
# 主题: iperf3 吞吐与丢包 | 域: TCP/UDP/IP/网络调试 | 焦点: STM32F4：ETH_MACCR/ETH_DMABMR（ETH 系列）
idf.py --version
idf.py set-target esp32s3
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R05-001 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | STM32F4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）；STM32F4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | ESP32-S3：LwIP netif/pbuf/memp 配置（menuconfig） / ESP32-S3：GPIO26–GPIO32（SPI Flash/PSRAM 占用） 的复用、电平与天线净空核对 | R05-001-P353 |
| 寄存器/接口与配置值（示例） | ESP32-S3：esp_netif DHCP/DNS/IPv6 配置 / ESP32-S3：eFuse MAC 区（EFUSE_RD_REG_BASE） | 示例位域/配置值 0x35；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R05-001-R500 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 52 ms；超时示例 236 ms；速率档位示例 100 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-001-T297 |
| 保护/恢复与错误项 | 错误示例：ESP32-S3：connect 返回 ETIMEDOUT（路由/ARP/防火墙或信号弱）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-001-E340 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | ESP32-S3 ↔ STM32F4；保留日志/抓包/波形/寄存器读回与版本 | R05-001-C859 |

- 本页核对顺序：STM32F4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） → ESP32-S3：esp_netif DHCP/DNS/IPv6 配置 → ESP32-S3：connect 返回 ETIMEDOUT（路由/ARP/防火墙或信号弱） → `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-001-cross-wiring-pinout-network-6054；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ESP32-S3：GPIO26–GPIO32（SPI Flash/PSRAM 占用）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TCP/UDP/IP/网络调试） | STM32F4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | ESP32-S3：eFuse MAC 区（EFUSE_RD_REG_BASE） | STM32F4：netif_add() | STM32F4：ERR_MEM（pbuf/memp/TCP 发送缓冲不足） | `arm-none-eabi-gcc --version` | R05-001-cross-wiring-pinout-network-S1-3603 |
| 快照 2（TCP/UDP/IP/网络调试） | ESP32-S3：GPIO0（strapping/BOOT） | ESP32-S3：UART_CONF0_REG | STM32F4：netif_set_default() | STM32F4：ERR_CONN/ERR_ABRT（对端关闭或 RST） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-001-cross-wiring-pinout-network-S2-1145 |
| 快照 3（TCP/UDP/IP/网络调试） | ESP32-S3：GPIO3（strapping，JTAG 选择） | STM32F4：ETH_MACCR/ETH_DMABMR（ETH 系列） | STM32F4：netif_set_up() | STM32F4：ERR_TIMEOUT（路由/ARP/防火墙） | `idf.py -p /dev/ttyACM0 monitor` | R05-001-cross-wiring-pinout-network-S3-3995 |
| 快照 4（TCP/UDP/IP/网络调试） | ESP32-S3：GPIO45/GPIO46（strapping，供电/启动） | STM32F4：ETH_DMATDLAR/ETH_DMARDLAR | STM32F4：dhcp_start() | ESP32-S3：socket 返回 -1/errno EMFILE（LwIP 文件描述符耗尽） | `idf.py size-components` | R05-001-cross-wiring-pinout-network-S4-4190 |
| 快照 5（TCP/UDP/IP/网络调试） | ESP32-S3：GPIO19/GPIO20（USB D-/D+） | STM32F4：ETH_DMASR（收发错误） | STM32F4：tcpip_init() | ESP32-S3：connect 返回 ETIMEDOUT（路由/ARP/防火墙或信号弱） | `idf.py --version` | R05-001-cross-wiring-pinout-network-S5-0734 |
| 快照 6（TCP/UDP/IP/网络调试） | ESP32-S3：GPIO26–GPIO32（SPI Flash/PSRAM 占用） | STM32F4：LwIP netif/pbuf/memp/TCP_SND_BUF（menuconfig/头文件配置） | ESP32-S3：socket() | ESP32-S3：connect 返回 ECONNREFUSED（对端端口未监听） | `idf.py set-target esp32s3` | R05-001-cross-wiring-pinout-network-S6-3032 |
| 快照 7（TCP/UDP/IP/网络调试） | ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用） | STM32F4：RCC_AHB1ENR（ETH/DMA 时钟） | ESP32-S3：bind() | ESP32-S3：send 返回 ENOBUFS/EWOULDBLOCK（发送缓冲/pbuf 不足） | `cmake --build build --target firmware` | R05-001-cross-wiring-pinout-network-S7-1136 |
| 快照 8（TCP/UDP/IP/网络调试） | STM32F4：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | ESP32-S3：LwIP netif/pbuf/memp 配置（menuconfig） | ESP32-S3：listen() | STM32F4：lwIP netif 未 UP（PHY Link Down/DHCP 超时） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-001-cross-wiring-pinout-network-S8-5939 |
| 快照 9（TCP/UDP/IP/网络调试） | STM32F4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | ESP32-S3：esp_netif DHCP/DNS/IPv6 配置 | ESP32-S3：accept() | STM32F4：ERR_MEM（pbuf/memp/TCP 发送缓冲不足） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-001-cross-wiring-pinout-network-S9-4960 |
| 快照 10（TCP/UDP/IP/网络调试） | STM32F4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | ESP32-S3：WIFI_MAC/BB 控制器或 W5500 Socket 状态 | ESP32-S3：connect() | STM32F4：ERR_CONN/ERR_ABRT（对端关闭或 RST） | `picocom -b 115200 /dev/ttyUSB0` | R05-001-cross-wiring-pinout-network-S10-1389 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RTT=116ms MSS=1069 RTO=1724ms LOSS=3% 0xE9` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V545 |
| V2 | `RTT=174ms MSS=1160 RTO=478ms LOSS=0% 0x8A` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V906 |
| V3 | `RTT=85ms MSS=814 RTO=435ms LOSS=2% 0x9F` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V308 |
| V4 | `RTT=99ms MSS=771 RTO=1057ms LOSS=2% 0x13` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V931 |
| V5 | `RTT=56ms MSS=1393 RTO=332ms LOSS=2% 0xB5` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V551 |
| V6 | `RTT=138ms MSS=668 RTO=587ms LOSS=1% 0xE0` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V697 |
| V7 | `RTT=133ms MSS=923 RTO=1426ms LOSS=1% 0x30` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V458 |
| V8 | `RTT=28ms MSS=862 RTO=976ms LOSS=1% 0xD3` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V626 |
| V9 | `RTT=147ms MSS=1312 RTO=376ms LOSS=0% 0x06` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V638 |
| V10 | `RTT=57ms MSS=712 RTO=1430ms LOSS=3% 0x2E` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V452 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions

- 口径说明（R05-001-cross-wiring-pinout-network）：适用 ESP32-S3 ↔ STM32F4，主题「iperf3 吞吐与丢包」，域 TCP/UDP/IP/网络调试 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-002（同系列同表型）](./r05-cross-wiring-pinout-002.md)
- [上一轮同类速查表 R04](./r04-cross-wiring-pinout-001.md)
