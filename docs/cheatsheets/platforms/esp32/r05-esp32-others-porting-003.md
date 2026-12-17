---
title: "ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 ESP32 classic 迁到 ESP32-C2/C5/C61/H2/P4——防火墙 nftables/iptables（ESP32 classic → ESP32-C2/C5/C61/H2/P4 · R05-003）"
description: "ESP32-C2/C5/C61/H2/P4 移植/验证速查表：防火墙 nftables/iptables；适用 ESP32-H2-DevKitM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-others"
  - "topic/network"
  - "network"
  - "round/r05"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-others"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-H2-DevKitM-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 ESP32 classic 迁到 ESP32-C2/C5/C61/H2/P4——防火墙 nftables/iptables（ESP32 classic → ESP32-C2/C5/C61/H2/P4 · R05-003）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-H2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-esp32-others-porting-network

## 适用范围与版本

- 适用型号：ESP32-H2-DevKitM-1
- 芯片/内核：Xtensa LX6 双核 240 MHz / RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TCP/UDP/IP/网络调试：防火墙 nftables/iptables
- 源平台口径：ESP32 classic 的 TCP/UDP/IP/网络调试 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。
- 目标平台口径：ESP32-C2/C5/C61/H2/P4 的 TCP/UDP/IP/网络调试 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。
- 表型/平台组：移植/验证（esp32 / esp32-others）
- 核验日期：2026-12-16
- 本页编号：R05-003-esp32-others-porting-network

## 12 个核心要点

1. **迁移范围与版本基线｜从 ESP32 classic 平台迁到 ESP32-C2/C5/C61/H2/P4 平台**：本篇比较 ESP32 classic 与 ESP32-C2/C5/C61/H2/P4 在「防火墙 nftables/iptables」（TCP/UDP/IP/网络调试）上的实现差异，核验日期 2026-12-16，本表编号 R05-003-esp32-others-porting-network；源 SDK 基线 ESP-IDF v5.5.x，目标 SDK 基线 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准），源文档 ESP32 Technical Reference Manual v5.3，目标文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：ESP32 classic：运用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查。（ESP32 classic 的 TCP/UDP/IP/网络调试 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。）；ESP32-C2/C5/C61/H2/P4：运用 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 802.15.4（Thread）、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查。（ESP32-C2/C5/C61/H2/P4 的 TCP/UDP/IP/网络调试 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 UART_CONF0_REG 与 esp_netif_set_hostname() 分别来自源/目标，逐项查明后再动手改写。
3. **引脚/天线/电平/供电对照**：ESP32 classic：GPIO35（仅输入 ADC1_CH7）；GPIO39（仅输入 ADC1_CH3/VN）。ESP32-C2/C5/C61/H2/P4：USB Serial/JTAG D-/D+ 或 USB-OTG（按型号保留）；SPI Flash 占用引脚（按模组规格书，禁止普通 IO）。ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；ESP32-C2/C5/C61/H2/P4：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；建立逐引脚映射表，复核 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：ESP32 classic：SPI_CMD_REG；DMA_OUT_CONF_REG。ESP32-C2/C5/C61/H2/P4：SPI_CMD_REG；DMA_OUT_CONF_REG。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ESP32 Technical Reference Manual v5.3 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：ESP32 classic：poll()；getaddrinfo()；命令 `echo verify`。ESP32-C2/C5/C61/H2/P4：poll()；getaddrinfo()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设定与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档比对。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：ESP32 classic：Wi-Fi/Thread/W5500 接口切换时采用不同 netif 与路由优先级；ESP32-C2/C5/C61/H2/P4：Wi-Fi/Thread/W5500 接口切换时采用不同 netif 与路由优先级。对照表 5 行给出引脚/控制器/API/错误/测试维度，比对卡与示例向量带 R05-003-esp32-others-porting-network 定位码；先按 评审与测试时重点看 UART_CONF0_REG 与 esp_netif_set_hostname() 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉复核**：除本域 TCP/UDP/IP/网络调试 外，迁移还要复核 Wi-Fi/802.11（Wi-Fi）：ESP32 classic 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32 classic 具体频段与天线按 DS；ESP32-C2/C5/C61/H2/P4 ESP32-H2（ESP32-H2-DevKitM-1） 无内置 Wi-Fi；本表按外接 ESP-AT Wi-Fi 模组经 UART/SPI 扩展，主控只负责 UART 驱动、AT 解析与状态机，禁止链接 esp_wifi 片内组件；BLE/蓝牙低功耗（BLE）：ESP32 classic 内置 2.4 GHz BLE 控制器（ESP32 classic；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；ESP32-C2/C5/C61/H2/P4 内置 2.4 GHz BLE 控制器（ESP32-H2（ESP32-H2-DevKitM-1）；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；以太网/LwIP（以太网）：ESP32 classic 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电；ESP32-C2/C5/C61/H2/P4 ）通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电；Thread/Zigbee/802.15.4（Thread）：ESP32 classic 无内置 IEEE 802.15.4，本表按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；ESP32-C2/C5/C61/H2/P4 内置 IEEE 802.15.4 2.4 GHz 射频（ESP32-H2（ESP32-H2-DevKitM-1）），可运行 OpenThread（Thread）或 Zigbee 协议栈；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 提供 esp_openthread 与 802.15.4 驱动，Wi-Fi/BLE 与 802.15.4 共用 2.4 GHz 射频需分时共存；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32 classic 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；ESP32-C2/C5/C61/H2/P4 ESP32-H2（ESP32-H2-DevKitM-1） 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；MQTT/HTTP/应用协议（MQTT）：ESP32 classic 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；ESP32-C2/C5/C61/H2/P4 运行 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；TLS/DTLS/安全连接（TLS）：ESP32 classic 运用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；ESP32-C2/C5/C61/H2/P4 运用 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：ESP32 classic：ESP32 模组板载天线/IPEX 座（2.4 GHz 50 Ω）；W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）。ESP32-C2/C5/C61/H2/P4：ESP32-C2/C5/C61/H2/P4 子型号天线或外接模组（按具体型号 DS）；W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：ESP32 classic：DHCP 超时未获地址（netif 未启动/热点无 DHCP）；DNS 解析失败（EAI_AGAIN/未设置 DNS 或代理）；TCP 半开连接（未启用 Keepalive/应用心跳）。ESP32-C2/C5/C61/H2/P4：DHCP 超时未获地址（netif 未启动/热点无 DHCP）；DNS 解析失败（EAI_AGAIN/未设置 DNS 或代理）；TCP 半开连接（未启用 Keepalive/应用心跳）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已复验最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：ESP32 classic：LwIP socket API 返回值与 errno 需逐项处理，非阻塞 socket 配合 select/poll 或任务通知；ESP32-C2/C5/C61/H2/P4：LwIP socket API 返回值与 errno 需逐项处理，非阻塞 socket 配合 select/poll 或任务通知。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ESP32 Technical Reference Manual v5.3 与目标 SDK 版本查验勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 ESP32-C2/C5/C61/H2/P4 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 ESP32 classic 与 ESP32-C2/C5/C61/H2/P4 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本篇编号 R05-003-esp32-others-porting-network；源侧 ESP32 classic 根据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，目标侧 ESP32-C2/C5/C61/H2/P4 根据 Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节） 与 Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | ESP32 classic 做法/寄存器/API | ESP32-C2/C5/C61/H2/P4 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | ESP32 classic：GPIO35（仅输入 ADC1_CH7） | ESP32-C2/C5/C61/H2/P4：USB Serial/JTAG D-/D+ 或 USB-OTG（按型号保留） | 按「防火墙 nftables/iptables」逐项改写并回归；先查 ESP32 classic 与 ESP32-C2/C5/C61/H2/P4 的协议能力口径，再执行验证步骤（R05-003） |
| 控制器实例/寄存器/接口 | ESP32 classic：SPI_CMD_REG | ESP32-C2/C5/C61/H2/P4：SPI_CMD_REG | 按「防火墙 nftables/iptables」逐项改写并回归；先查 ESP32 classic 与 ESP32-C2/C5/C61/H2/P4 的协议能力口径，再执行验证步骤（R05-003） |
| API/命令/工具链 | ESP32 classic：poll() | ESP32-C2/C5/C61/H2/P4：poll() | 按「防火墙 nftables/iptables」逐项改写并回归；先查 ESP32 classic 与 ESP32-C2/C5/C61/H2/P4 的协议能力口径，再执行验证步骤（R05-003） |
| 错误码/重试/日志 | ESP32 classic：DHCP 超时未获地址（netif 未启动/热点无 DHCP） | ESP32-C2/C5/C61/H2/P4：DHCP 超时未获地址（netif 未启动/热点无 DHCP） | 按「防火墙 nftables/iptables」逐项改写并回归；先查 ESP32 classic 与 ESP32-C2/C5/C61/H2/P4 的协议能力口径，再执行验证步骤（R05-003） |
| 固件/安全/验证与回归 | ESP32 classic：openocd -f board/esp32-wrover-kit-3.3v.cfg | ESP32-C2/C5/C61/H2/P4：esptool.py --chip esp32h2 read_mac | 按「防火墙 nftables/iptables」逐项改写并回归；先查 ESP32 classic 与 ESP32-C2/C5/C61/H2/P4 的协议能力口径，再执行验证步骤（R05-003） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32 classic · R05-003
// 主题: 防火墙 nftables/iptables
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

### ESP32-C2/C5/C61/H2/P4 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C2/C5/C61/H2/P4 · ESP32-H2-DevKitM-1 · R05-003
// 主题: 防火墙 nftables/iptables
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

本表面向 ESP32-C2/C5/C61/H2/P4（ESP32-H2-DevKitM-1）的「防火墙 nftables/iptables」场景，先锁定焦点接口 GPIO_ENABLE_REG 与 esp_netif_set_hostname()，再按对照表规划引脚、电平、协议栈设定、命令与复验点。 本篇给出从 ESP32 classic 平台迁到 ESP32-C2/C5/C61/H2/P4 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；宜先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-003-esp32-others-porting-network）。

## 易错点与边界条件

- DHCP 超时未获地址（netif 未启动/热点无 DHCP）（本表 R05-003-esp32-others-porting-network 观察项）。
- DNS 解析失败（EAI_AGAIN/未设定 DNS 或代理）（本篇 R05-003-esp32-others-porting-network 观察项）。
- TCP 半开连接（未启用 Keepalive/应用心跳）（本表 R05-003-esp32-others-porting-network 观察项）。
- 复现边界：R05-003 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本表 R05-003-esp32-others-porting-network）
- 版本边界：R05-003-esp32-others-porting-network 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32 classic 平台迁到 ESP32-C2/C5/C61/H2/P4 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 ESP32 classic 与 ESP32-C2/C5/C61/H2/P4 的 TCP/UDP/IP/网络调试 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 GPIO_ENABLE_REG 的目标接口与 esp32-classic→esp32-others 差异（R05-003-esp32-others-porting-network）。
- 步骤 2（控制器/寄存器/接口）：把源侧 SPI_CMD_REG 改写为目标侧 SPI_CMD_REG，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-003-esp32-others-porting-network）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 poll() 改写为目标侧 poll()，重写连接/收发/重试/TLS 证书与 DHCP 超时未获地址（netif 未启动/热点无 DHCP） 的错误恢复（R05-003-esp32-others-porting-network）。
- 步骤 4（工具链/实测/定位）：按目标侧 `esptool.py --chip esp32h2 read_mac` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-003-esp32-others-porting-network）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 ESP32-C2/C5/C61/H2/P4 版本、实测数据与遗留差异（R05-003-esp32-others-porting-network）。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（ESP32-H2-DevKitM-1）：围绕「防火墙 nftables/iptables」在 GPIO_ENABLE_REG 上搭建最小测试，记录 `idf.py build` 的输出，并复核 `WIFI_MAC/BB 控制器或 W5500 Socket 状态` 的读回值。
- 任务 B：以 esp_netif_set_hostname() 作交叉核对，对照 `eFuse MAC 区（EFUSE_RD_REG_BASE）` 与 `UART0 TX/RX（默认日志/下载，LP/HP GPIO 按具体型号表）` 核对电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「connect 返回 ECONNREFUSED（对端端口未监听）」边界场景，按本表定位步骤排查并用 `esptool.py --chip esp32c5 chip_id` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-H2-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：TCP/UDP/IP/网络调试（交叉八类）｜R05-003｜本篇 R05-003-esp32-others-porting-network｜核验人/日期：______。

```bash
# R05-003 复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-H2-DevKitM-1
# 主题: 防火墙 nftables/iptables | 域: TCP/UDP/IP/网络调试 | 焦点: GPIO_ENABLE_REG
idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置
idf.py -p /dev/ttyACM0 monitor
idf.py size-components
idf.py --version
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | I2C SDA/SCL（4.7k 上拉，按板级分配）；SPI Flash 占用引脚（按模组规格书，禁止普通 IO） | SPI_CMD_REG / USB Serial/JTAG D-/D+ 或 USB-OTG（按型号保留） 的复用、电平与天线净空核对 | R05-003-P266 |
| 寄存器/接口与配置值（示例） | DMA_OUT_CONF_REG / RTC_CNTL_STATE0_REG | 示例位域/配置值 0x1B；按 ESP32 Technical Reference Manual v5.3 读回 | R05-003-R922 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 92 ms；超时示例 438 ms；速率档位示例 1800 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T025 |
| 保护/恢复与错误项 | 错误示例：send 返回 ENOBUFS/EWOULDBLOCK（发送缓冲/pbuf 不足）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E652 |
| 复核命令与证据 | `idf.py size-components` | ESP32-H2-DevKitM-1；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C203 |

- 本页核对顺序：I2C SDA/SCL（4.7k 上拉，按板级分配） → DMA_OUT_CONF_REG → send 返回 ENOBUFS/EWOULDBLOCK（发送缓冲/pbuf 不足） → `idf.py size-components`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-esp32-others-porting-network-8647；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 USB Serial/JTAG D-/D+ 或 USB-OTG（按型号保留）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TCP/UDP/IP/网络调试） | ESP32-H2（ESP32-H2-DevKitM-1） ANT/射频引脚（按型号 DS：C2/C5/C61/H2 为 2.4/5 GHz 按型号，P4 无片内射频） | RTC_CNTL_STATE0_REG | listen() | DNS 解析失败（EAI_AGAIN/未配置 DNS 或代理） | `idf.py size-components` | R05-003-esp32-others-porting-network-S1-6904 |
| 快照 2（TCP/UDP/IP/网络调试） | UART0 TX/RX（默认日志/下载，LP/HP GPIO 按具体型号表） | GPIO_ENABLE_REG | accept() | TCP 半开连接（未启用 Keepalive/应用心跳） | `idf.py --version` | R05-003-esp32-others-porting-network-S2-5200 |
| 快照 3（TCP/UDP/IP/网络调试） | UART1/UART2 或 LP UART（外接模组 TX/RX/GND，按型号复用表） | LwIP netif/pbuf/memp 配置（menuconfig） | connect() | select 超时（fd_set 未每轮重建或超时单位错误） | `idf.py set-target esp32c2` | R05-003-esp32-others-porting-network-S3-3404 |
| 快照 4（TCP/UDP/IP/网络调试） | SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262，按板级分配） | esp_netif DHCP/DNS/IPv6 配置 | send() | socket 返回 -1/errno EMFILE（LwIP 文件描述符耗尽） | `idf.py set-target esp32c5` | R05-003-esp32-others-porting-network-S4-6001 |
| 快照 5（TCP/UDP/IP/网络调试） | I2C SDA/SCL（4.7k 上拉，按板级分配） | WIFI_MAC/BB 控制器或 W5500 Socket 状态 | recv() | connect 返回 ETIMEDOUT（路由/ARP/防火墙或信号弱） | `idf.py set-target esp32h2` | R05-003-esp32-others-porting-network-S5-4059 |
| 快照 6（TCP/UDP/IP/网络调试） | USB Serial/JTAG D-/D+ 或 USB-OTG（按型号保留） | eFuse MAC 区（EFUSE_RD_REG_BASE） | setsockopt() | connect 返回 ECONNREFUSED（对端端口未监听） | `idf.py set-target esp32p4` | R05-003-esp32-others-porting-network-S6-5328 |
| 快照 7（TCP/UDP/IP/网络调试） | SPI Flash 占用引脚（按模组规格书，禁止普通 IO） | UART_CONF0_REG | select() | send 返回 ENOBUFS/EWOULDBLOCK（发送缓冲/pbuf 不足） | `idf.py build` | R05-003-esp32-others-porting-network-S7-7100 |
| 快照 8（TCP/UDP/IP/网络调试） | strapping/BOOT 与 LP GPIO（按具体型号 DS 表） | SPI_CMD_REG | poll() | recv 返回 0（对端正常关闭）或 ECONNRESET（RST 复位） | `idf.py -p /dev/ttyACM0 flash monitor` | R05-003-esp32-others-porting-network-S8-9416 |
| 快照 9（TCP/UDP/IP/网络调试） | 3V3/GND（射频突发 10uF+100nF 去耦，独立供电共地） | DMA_OUT_CONF_REG | getaddrinfo() | DHCP 超时未获地址（netif 未启动/热点无 DHCP） | `esptool.py --chip esp32c5 chip_id` | R05-003-esp32-others-porting-network-S9-5111 |
| 快照 10（TCP/UDP/IP/网络调试） | ESP32-H2（ESP32-H2-DevKitM-1） ANT/射频引脚（按型号 DS：C2/C5/C61/H2 为 2.4/5 GHz 按型号，P4 无片内射频） | DMA_IN_CONF_REG | esp_netif_get_ip_info() | DNS 解析失败（EAI_AGAIN/未配置 DNS 或代理） | `esptool.py --chip esp32h2 read_mac` | R05-003-esp32-others-porting-network-S10-5232 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RTT=101ms MSS=1155 RTO=1048ms LOSS=4% 0x8B` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V799 |
| V2 | `RTT=80ms MSS=1384 RTO=334ms LOSS=2% 0x35` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V208 |
| V3 | `RTT=129ms MSS=670 RTO=222ms LOSS=0% 0x9A` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V736 |
| V4 | `RTT=135ms MSS=558 RTO=1080ms LOSS=3% 0x79` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V912 |
| V5 | `RTT=23ms MSS=1416 RTO=1973ms LOSS=0% 0x89` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V664 |
| V6 | `RTT=161ms MSS=1409 RTO=740ms LOSS=1% 0x75` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V526 |
| V7 | `RTT=154ms MSS=1076 RTO=1666ms LOSS=4% 0xC7` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V756 |
| V8 | `RTT=1ms MSS=1102 RTO=219ms LOSS=3% 0xEB` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V407 |
| V9 | `RTT=27ms MSS=555 RTO=603ms LOSS=1% 0x31` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V743 |
| V10 | `RTT=20ms MSS=939 RTO=966ms LOSS=0% 0xF9` | TCP/UDP 网络性能与丢包记录模板 | R05-003-V204 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）

- 口径说明（R05-003-esp32-others-porting-network）：适用 ESP32-H2-DevKitM-1，主题「防火墙 nftables/iptables」，域 TCP/UDP/IP/网络调试 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-004（同系列同表型）](./r05-esp32-others-porting-004.md)
- [上一轮同类速查表 R04](./r04-esp32-others-porting-003.md)
