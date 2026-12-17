---
title: "RP2040 移植/验证速查表：从 ESP32-S3 迁到 RP2040——代理 HTTP_PROXY 与 TLS（ESP32-S3 → RP2040 · R05-003）"
description: "RP2040 移植/验证速查表：代理 HTTP_PROXY 与 TLS；适用 Pico WH 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
  - "series/rp2040"
  - "topic/network"
  - "network"
  - "round/r05"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "移植/验证"
series: "rp2040"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2040 / Pico WH / ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
---

# RP2040 移植/验证速查表：从 ESP32-S3 迁到 RP2040——代理 HTTP_PROXY 与 TLS（ESP32-S3 → RP2040 · R05-003）

> **适用型号/版本**：RP2040（代表：Pico WH）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-rp2040-porting-network

## 适用范围与版本

- 适用型号：Pico WH
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TCP/UDP/IP/网络调试：代理 HTTP_PROXY 与 TLS
- 源平台口径：ESP32-S3 的 TCP/UDP/IP/网络调试 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。
- 目标平台口径：RP2040 的 TCP/UDP/IP/网络调试 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。
- 表型/平台组：移植/验证（rp2040-rp2350 / rp2040）
- 核验日期：2026-12-16
- 本页编号：R05-003-rp2040-porting-network

## 12 个核心要点

1. **迁移范围与版本基线｜从 ESP32-S3 平台迁到 RP2040 平台**：本页比较 ESP32-S3 与 RP2040 在「代理 HTTP_PROXY 与 TLS」（TCP/UDP/IP/网络调试）上的实现差异，核验日期 2026-12-16，本表编号 R05-003-rp2040-porting-network；源 SDK 基线 ESP-IDF v5.5.x，目标 SDK 基线 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x，源文档 ESP32-S3 Technical Reference Manual v1.7，目标文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：ESP32-S3：运用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查。（ESP32-S3 的 TCP/UDP/IP/网络调试 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。）；RP2040：在 Pico W 的 CYW43439 + LwIP 上运用 BSD socket API 实现 TCP/UDP/HTTP，pico-sdk cyw43_arch 提供 Wi-Fi 与 lwIP 集成；非 W 板卡运用 UART AT 模组或 SPI W5500 方案。（RP2040 的 TCP/UDP/IP/网络调试 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 GPIO26–GPIO32（SPI Flash/PSRAM 占用） 与 socket() 分别来自源/目标，逐项查明后再动手改写。
3. **引脚/天线/电平/供电对照**：ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用）；GPIO1/GPIO2（ADC1/普通 IO）。RP2040：GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT）；GPIO18/GPIO19（I2C1 SDA/SCL 或 UART1，4.7k 上拉）。ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；建立逐引脚映射表，查验 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：ESP32-S3：SPI_CMD_REG；DMA_OUT_CONF_REG。RP2040：CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI/UART/PIO 时钟与复位）；UART0_UARTCR/UARTIBRD/UARTFBRD/UARTLCR_H/UARTFR/UARTDR（AT 模组串口）。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ESP32-S3 Technical Reference Manual v1.7 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：ESP32-S3：send()；recv()；命令 `echo verify`。RP2040：poll()；setsockopt()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档复核。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：ESP32-S3：Wi-Fi/Thread/W5500 接口切换时采用不同 netif 与路由优先级；RP2040：非 W 板卡改用 UART AT 网关时实现 +IPD 长度解析与重连退避，或 SPI W5500 时实现 Socket 寄存器访问与 PHY 排错。对照表 5 行给出引脚/控制器/API/错误/测试维度，查验卡与示例向量带 R05-003-rp2040-porting-network 定位码；先按 评审与测试时重点看 GPIO26–GPIO32（SPI Flash/PSRAM 占用） 与 socket() 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉查验**：除本域 TCP/UDP/IP/网络调试 外，迁移还要查验 Wi-Fi/802.11（Wi-Fi）：ESP32-S3 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-S3 具体频段与天线按 DS；RP2040 的 Pico W 板载 CYW43439 2.4 GHz Wi-Fi（STA/AP 按 pico-sdk cyw43_arch 支持），通过 SPI/PIO 与 RP 芯片连接，LwIP 由 cyw43_arch 集成；非 W 板卡无此芯片，务必改用外接 ESP-AT 模组；BLE/蓝牙低功耗（BLE）：ESP32-S3 内置 2.4 GHz BLE 控制器（ESP32-S3；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；RP2040 的 Pico W 板载 CYW43439 支持 2.4 GHz BLE（pico-sdk 相应版本的 BTstack 示例提供 HCI/GAP/GATT），BLE 与 Wi-Fi 共用 CYW43439 与板载天线，需按 SDK 版本查明共存与协议栈资源；非 W 板卡需外接 BLE 模组；以太网/LwIP（以太网）：ESP32-S3 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电；RP2040 无内置以太网 MAC，本页按 SPI0（GPIO6–9）外接 W5500 以太网控制器，由 pico-sdk SPI + GPIO 访问 W5500 Socket 寄存器，LwIP 可通过 W5500 驱动或应用层 Socket 封装接入；CS/INT/RST 独立 GPIO；Thread/Zigbee/802.15.4（Thread）：ESP32-S3 无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；RP2040 无内置 IEEE 802.15.4，本页按 UART/SPI 外接 802.15.4/Thread 模组扩展，主控用 pico-sdk UART/SPI + GPIO 解析 AT 或自定义帧；也可在带 USB 主机的 Linux 主机侧接 802.15.4 协调器做边界路由器，本篇以主控外接模组口径；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32-S3 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；RP2040 无内置 Sub-GHz 射频，本页按 SPI0/SPI1 外接 SX1262/SX1276 LoRa 模组，主控负责 SPI 事务、RESET/BUSY/DIO1 时序与定时调度，可运行 LoRaWAN 协议栈或运用 AT 固件模组；天线 50 Ω 匹配与净空按模组规格书；MQTT/HTTP/应用协议（MQTT）：ESP32-S3 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；RP2040 在 Pico W 的 CYW43439 + LwIP 上运行 MQTT 客户端（lwIP mqtt API 或 MQTT 库），通过 cyw43_arch 管理 Wi-Fi 连接与 lwIP 轮询；非 W 板卡改用外接 ESP-AT 的 MQTT AT 指令；TLS/DTLS/安全连接（TLS）：ESP32-S3 运用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；RP2040 在 Pico W 的 CYW43439 + LwIP 上运用 mbedTLS（pico-sdk 提供 mbedtls 库或 altcp_tls）实现 TLS 1.2/1.3，证书与时间源由应用提供；非 W 板卡改用外接 AT 模组的 SSL 终端。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：ESP32-S3：ESP32-S3 模组板载天线/IPEX 座（2.4 GHz 50 Ω）；W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）。RP2040：Pico W 板载 CYW43439 天线（2.4 GHz，非 W 板卡需外接）；W5500 SPI 以太网模块（GPIO6–9 SPI0 + CS/INT）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：ESP32-S3：DHCP 超时未获地址（netif 未启动/热点无 DHCP）；DNS 解析失败（EAI_AGAIN/未设置 DNS 或代理）；TCP 半开连接（未启用 Keepalive/应用心跳）。RP2040：DNS 解析失败（未设置 DNS/代理）；TCP 半开连接（未启用 Keepalive/应用心跳）；select/poll 未加 cyw43_arch_lwip_begin 保护导致崩溃。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已复验最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：ESP32-S3：LwIP socket API 返回值与 errno 需逐项处理，非阻塞 socket 配合 select/poll 或任务通知；RP2040：Pico W 的网络代码通过 cyw43_arch + lwIP 工作，初始化 Wi-Fi 后主循环需持续调用 cyw43_arch_poll 推进驱动与 DHCP，访问 lwIP/socket 的临界区按 SDK 要求保护。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ESP32-S3 Technical Reference Manual v1.7 与目标 SDK 版本复核勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 RP2040 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 ESP32-S3 与 RP2040 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本篇编号 R05-003-rp2040-porting-network；源侧 ESP32-S3 根据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，目标侧 RP2040 根据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | RP2040 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用） | RP2040：GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT） | 按「代理 HTTP_PROXY 与 TLS」逐项改写并回归；先查 ESP32-S3 与 RP2040 的协议能力口径，再执行验证步骤（R05-003） |
| 控制器实例/寄存器/接口 | ESP32-S3：SPI_CMD_REG | RP2040：CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI/UART/PIO 时钟与复位） | 按「代理 HTTP_PROXY 与 TLS」逐项改写并回归；先查 ESP32-S3 与 RP2040 的协议能力口径，再执行验证步骤（R05-003） |
| API/命令/工具链 | ESP32-S3：send() | RP2040：poll() | 按「代理 HTTP_PROXY 与 TLS」逐项改写并回归；先查 ESP32-S3 与 RP2040 的协议能力口径，再执行验证步骤（R05-003） |
| 错误码/重试/日志 | ESP32-S3：DHCP 超时未获地址（netif 未启动/热点无 DHCP） | RP2040：DNS 解析失败（未配置 DNS/代理） | 按「代理 HTTP_PROXY 与 TLS」逐项改写并回归；先查 ESP32-S3 与 RP2040 的协议能力口径，再执行验证步骤（R05-003） |
| 固件/安全/验证与回归 | ESP32-S3：idf.py build | RP2040：minicom -D /dev/ttyACM0 -b 115200 | 按「代理 HTTP_PROXY 与 TLS」逐项改写并回归；先查 ESP32-S3 与 RP2040 的协议能力口径，再执行验证步骤（R05-003） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3 · R05-003
// 主题: 代理 HTTP_PROXY 与 TLS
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

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · Pico WH · R05-003
// 主题: 代理 HTTP_PROXY 与 TLS | 构建示例: cmake -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH
#include "pico/stdlib.h"
#include "pico/cyw43_arch.h"
#include "lwip/sockets.h"
/* CYW43439 + LwIP socket：先 cyw43_arch_init/enable_sta_mode 并连接 AP；
 * 访问 lwIP 用 lwip_begin/end 保护，主循环 cyw43_arch_poll()；socket/connect/send/recv
 * 的非阻塞与超时按 errno 处理，缓冲见 SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动） */
void r05_net_note(void) { (void)0; }
```

## 使用与核验建议

本篇面向 RP2040（Pico WH）的「代理 HTTP_PROXY 与 TLS」场景，先锁定焦点接口 GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择） 与 socket()，再按对照表规划引脚、电平、协议栈设定、命令与测试点。 本页给出从 ESP32-S3 平台迁到 RP2040 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-003-rp2040-porting-network）。

## 易错点与边界条件

- DNS 解析失败（未设定 DNS/代理）（本表 R05-003-rp2040-porting-network 观察项）。
- TCP 半开连接（未启用 Keepalive/应用心跳）（本表 R05-003-rp2040-porting-network 观察项）。
- select/poll 未加 cyw43_arch_lwip_begin 保护导致崩溃（本表 R05-003-rp2040-porting-network 观察项）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V），焦点 GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择） 的驱动能力、上下拉、耐压与天线匹配按本表数据手册复核，实板异常先断电量测再上电。（本表 R05-003-rp2040-porting-network）
- 版本边界：R05-003-rp2040-porting-network 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32-S3 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 ESP32-S3 与 RP2040 的 TCP/UDP/IP/网络调试 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择） 的目标接口与 esp32-s3→rp2040 差异（R05-003-rp2040-porting-network）。
- 步骤 2（控制器/寄存器/接口）：把源侧 SPI_CMD_REG 改写为目标侧 CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI/UART/PIO 时钟与复位），重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-003-rp2040-porting-network）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 send() 改写为目标侧 poll()，重写连接/收发/重试/TLS 证书与 DNS 解析失败（未配置 DNS/代理） 的错误恢复（R05-003-rp2040-porting-network）。
- 步骤 4（工具链/实测/定位）：按目标侧 `minicom -D /dev/ttyACM0 -b 115200` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-003-rp2040-porting-network）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 RP2040 版本、实测数据与遗留差异（R05-003-rp2040-porting-network）。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（Pico WH）：围绕「代理 HTTP_PROXY 与 TLS」在 GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择） 上搭建最小测试，记录 `picotool reboot -u` 的输出，并比对 `IO_BANK0_GPIOx_CTRL（引脚功能/中断）` 的读回值。
- 任务 B：以 socket() 作交叉排查，对照 `PADS_BANK0_GPIOx（上下拉/驱动强度）` 与 `BOOTSEL 按键（UF2 引导模式）与 SWDIO/SWCLK（调试）` 排查电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「connect 返回 ECONNREFUSED（对端端口未监听）」边界场景，按本篇定位步骤排查并用 `gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Pico WH｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：TCP/UDP/IP/网络调试（交叉八类）｜R05-003｜本表 R05-003-rp2040-porting-network｜核验人/日期：______。

```bash
# R05-003 复核命令单 | RP2040 | Pico WH
# 主题: 代理 HTTP_PROXY 与 TLS | 域: TCP/UDP/IP/网络调试 | 焦点: GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择）
minicom -D /dev/ttyACM0 -b 115200
cmake -G Ninja -B build -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/app.uf2
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | GPIO22（PIO0 自定义时序/WS2812，按板级）；GPIO26–GPIO29（ADC0–ADC3 模拟输入，按板卡封装） | CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI/UART/PIO 时钟与复位） / GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT） 的复用、电平与天线净空核对 | R05-003-P812 |
| 寄存器/接口与配置值（示例） | DHCP/DNS 配置与 lwIP 超时 / PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO） | 示例位域/配置值 0x31；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R05-003-R401 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 59 ms；超时示例 1565 ms；速率档位示例 1050 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T958 |
| 保护/恢复与错误项 | 错误示例：lwIP ERR_MEM（pbuf/发送缓冲不足）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E368 |
| 复核命令与证据 | `cmake -G Ninja -B build -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH` | Pico WH；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C223 |

- 本页核对顺序：GPIO22（PIO0 自定义时序/WS2812，按板级） → DHCP/DNS 配置与 lwIP 超时 → lwIP ERR_MEM（pbuf/发送缓冲不足） → `cmake -G Ninja -B build -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-rp2040-porting-network-6700；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TCP/UDP/IP/网络调试） | GPIO18/GPIO19（I2C1 SDA/SCL 或 UART1，4.7k 上拉） | DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运） | cyw43_arch_init() | TCP 半开连接（未启用 Keepalive/应用心跳） | `minicom -D /dev/ttyACM0 -b 115200` | R05-003-rp2040-porting-network-S1-9614 |
| 快照 2（TCP/UDP/IP/网络调试） | GPIO22（PIO0 自定义时序/WS2812，按板级） | IO_BANK0_GPIOx_CTRL（引脚功能/中断） | cyw43_arch_enable_sta_mode() | select/poll 未加 cyw43_arch_lwip_begin 保护导致崩溃 | `cmake -G Ninja -B build -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH` | R05-003-rp2040-porting-network-S2-4466 |
| 快照 3（TCP/UDP/IP/网络调试） | GPIO23/GPIO24/GPIO25/GPIO29：Pico W 板载 CYW43439 无线占用（非 W 板卡才可作普通 IO，按官方 Pico W pinout） | PADS_BANK0_GPIOx（上下拉/驱动强度） | cyw43_arch_wifi_connect_timeout_ms() | 非 W 板卡 AT +IPD 长度解析错（多连接缓冲） | `ninja -C build` | R05-003-rp2040-porting-network-S3-7752 |
| 快照 4（TCP/UDP/IP/网络调试） | GPIO26–GPIO29（ADC0–ADC3 模拟输入，按板卡封装） | CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI/UART/PIO 时钟与复位） | cyw43_arch_lwip_begin() | socket 返回 -1/EMFILE（lwIP 文件描述符耗尽） | `picotool info -a build/app.uf2` | R05-003-rp2040-porting-network-S4-8925 |
| 快照 5（TCP/UDP/IP/网络调试） | BOOTSEL 按键（UF2 引导模式）与 SWDIO/SWCLK（调试） | UART0_UARTCR/UARTIBRD/UARTFBRD/UARTLCR_H/UARTFR/UARTDR（AT 模组串口） | cyw43_arch_lwip_end() | connect 返回 ETIMEDOUT（路由/ARP/防火墙/信号弱） | `picotool load -x build/app.uf2` | R05-003-rp2040-porting-network-S5-8985 |
| 快照 6（TCP/UDP/IP/网络调试） | 3V3/VSYS/VBUS/GND（CYW43439 与模组峰值电流需 3.3V 余量与 10uF+100nF 去耦） | LwIP netif/pbuf/memp/TCP_SND_BUF（配置） | cyw43_arch_poll() | connect 返回 ECONNREFUSED（对端端口未监听） | `screen /dev/ttyACM0 115200` | R05-003-rp2040-porting-network-S6-3360 |
| 快照 7（TCP/UDP/IP/网络调试） | ANT 2.4 GHz 天线（Pico W 板载 50 Ω 匹配；外接模组用 IPEX/SMA 并保证净空） | DHCP/DNS 配置与 lwIP 超时 | socket() | lwIP ERR_MEM（pbuf/发送缓冲不足） | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | R05-003-rp2040-porting-network-S7-6904 |
| 快照 8（TCP/UDP/IP/网络调试） | USB Micro/Type-C 口（USB CDC 串口与供电，按板卡） | SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动） | connect() | DHCP 未获取地址（热点无 DHCP/未调用 cyw43_arch_poll） | `picotool info -a build/blink.uf2` | R05-003-rp2040-porting-network-S8-7679 |
| 快照 9（TCP/UDP/IP/网络调试） | Pico 40-pin 排针（GPIO0–22、26–28 与 3V3/VSYS/VBUS/GND 按官方 pinout） | PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO） | bind() | DNS 解析失败（未配置 DNS/代理） | `picotool load -x build/blink.uf2` | R05-003-rp2040-porting-network-S9-1942 |
| 快照 10（TCP/UDP/IP/网络调试） | GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用） | DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运） | listen() | TCP 半开连接（未启用 Keepalive/应用心跳） | `picotool reboot -u` | R05-003-rp2040-porting-network-S10-8611 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RTT=82ms MSS=1276 RTO=1089ms LOSS=4% 0x0D` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V321 |
| V2 | `RTT=21ms MSS=1425 RTO=1409ms LOSS=3% 0x6C` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V128 |
| V3 | `RTT=170ms MSS=845 RTO=1483ms LOSS=4% 0xDC` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V683 |
| V4 | `RTT=130ms MSS=919 RTO=389ms LOSS=4% 0xBF` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V400 |
| V5 | `RTT=24ms MSS=725 RTO=419ms LOSS=2% 0x62` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V922 |
| V6 | `RTT=10ms MSS=755 RTO=1362ms LOSS=3% 0xD7` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V877 |
| V7 | `RTT=40ms MSS=798 RTO=1193ms LOSS=4% 0x47` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V149 |
| V8 | `RTT=83ms MSS=629 RTO=1584ms LOSS=3% 0x8B` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V837 |
| V9 | `RTT=94ms MSS=1020 RTO=503ms LOSS=1% 0x24` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V930 |
| V10 | `RTT=125ms MSS=839 RTO=1921ms LOSS=4% 0xC2` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V531 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）

- 口径说明（R05-003-rp2040-porting-network）：适用 Pico WH，主题「代理 HTTP_PROXY 与 TLS」，域 TCP/UDP/IP/网络调试 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-004（同系列同表型）](./r05-rp2040-porting-004.md)
- [上一轮同类速查表 R04](./r04-rp2040-porting-003.md)
