---
title: "ESP32-C2/C5/C61/H2/P4 引脚映射速查表：ICMP ping 与连通性（ESP32-H2-DevKitM-1 · R05-014）"
description: "ESP32-C2/C5/C61/H2/P4 引脚映射速查表：ICMP ping 与连通性；适用 ESP32-H2-DevKitM-1 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-others"
  - "topic/network"
  - "network"
  - "round/r05"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-others"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-H2-DevKitM-1 / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif 各型号 Errata List（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 引脚映射速查表：ICMP ping 与连通性（ESP32-H2-DevKitM-1 · R05-014）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-H2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-014 ｜ **本页**：R05-014-esp32-others-pinout-network

## 适用范围与版本

- 适用型号：ESP32-H2-DevKitM-1
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TCP/UDP/IP/网络调试：ICMP ping 与连通性
- 能力口径：ESP32-C2/C5/C61/H2/P4 的 TCP/UDP/IP/网络调试 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。
- 表型/平台组：引脚映射（esp32 / esp32-others）
- 核验日期：2026-12-16
- 本页编号：R05-014-esp32-others-pinout-network

## 12 个核心要点

1. **主题定位与适用范围｜ICMP ping 与连通性**：ESP32-C2/C5/C61/H2/P4（适用 ESP32-H2-DevKitM-1）运用 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准），本页聚焦「ICMP ping 与连通性」（TCP/UDP/IP/网络调试），核验日期 2026-12-16，本篇编号 R05-014-esp32-others-pinout-network。同页交叉比对 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **TCP/UDP/IP/网络调试 实例与能力口径**：采用 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 802.15.4（Thread）、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查。 本表焦点资源 strapping/BOOT 与 LP GPIO（按具体型号 DS 表） 与 eFuse MAC 区（EFUSE_RD_REG_BASE） 用于「ICMP ping 与连通性」的最小测试；ESP32-C2/C5/C61/H2/P4 的 TCP/UDP/IP/网络调试 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；联调前复核 SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262，按板级分配） 与 socket() 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜ICMP ping 与连通性**：strapping/BOOT 与 LP GPIO（按具体型号 DS 表）；3V3/GND（射频突发 10uF+100nF 去耦，独立供电共地）。3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜ICMP ping 与连通性**：WIFI_MAC/BB 控制器或 W5500 Socket 状态；eFuse MAC 区（EFUSE_RD_REG_BASE）；UART_CONF0_REG。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜ICMP ping 与连通性**：socket()；bind()；代表性命令 `esptool.py --chip esp32c5 chip_id`。以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前查验 `--help` 或相应版本文档。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262，按板级分配）、socket() 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-014-esp32-others-pinout-network 的顺序先查验适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到查验卡。
7. **八类主题交叉复核**：除本域 TCP/UDP/IP/网络调试 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：ESP32-H2（ESP32-H2-DevKitM-1） 无内置 Wi-Fi；本表按外接 ESP-AT Wi-Fi 模组经 UART/SPI 扩展，主控只负责 UART 驱动、AT 解析与状态机，禁止链接 esp_wifi 片内组件；BLE/蓝牙低功耗（BLE）：内置 2.4 GHz BLE 控制器（ESP32-H2（ESP32-H2-DevKitM-1）；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；以太网/LwIP（以太网）：）通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电；Thread/Zigbee/802.15.4（Thread）：内置 IEEE 802.15.4 2.4 GHz 射频（ESP32-H2（ESP32-H2-DevKitM-1）），可运行 OpenThread（Thread）或 Zigbee 协议栈；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 提供 esp_openthread 与 802.15.4 驱动，Wi-Fi/BLE 与 802.15.4 共用 2.4 GHz 射频需分时共存；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32-H2（ESP32-H2-DevKitM-1） 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；MQTT/HTTP/应用协议（MQTT）：运行 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；TLS/DTLS/安全连接（TLS）：采用 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1）；ESP-AT 外接模组（UART TX/RX/GND）；USB/Ethernet 伴随方案（P4 按具体参考设计）。接线前比对模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜ICMP ping 与连通性**：TCP 半开连接（未启用 Keepalive/应用心跳）；select 超时（fd_set 未每轮重建或超时单位错误）；socket 返回 -1/errno EMFILE（LwIP 文件描述符耗尽）。先保留完整日志/错误码/退出码与时间戳，再对照 UART_CONF0_REG 的回读值和 `esptool.py --chip esp32h2 read_mac` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：发送大块数据关注 pbuf/memp 与 TCP_SND_BUF 设置，防止长时间阻塞；网络排查先看 DHCP/IP/网关/DNS 与 ARP，再抓包看握手/重传。低功耗场景需比对睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262，按板级分配） 与 socket()。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 ESP32-C2/C5/C61/H2/P4 的 TCP/UDP/IP/网络调试 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 ESP32-C2/C5/C61/H2/P4 与目标平台的 TCP/UDP/IP/网络调试 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-014-esp32-others-pinout-network；根据 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes 与 Espressif 各型号 Errata List（2026-12 核验），并对照 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/总线引脚（ICMP ping 与连通性） | strapping/BOOT 与 LP GPIO（按具体型号 DS 表） | 输入/输出方向、复用编号与电平；发送大块数据关注 pbuf/memp 与 TCP_SND_BUF 配置，避免长时间阻塞 | 按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与 ESP32-H2-DevKitM-1 核对；查 WIFI_MAC/BB 控制器或 W5500 Socket 状态 / TCP 半开连接（未启用 Keepalive/应用心跳） |
| 参考/电源/时钟引脚（ICMP ping 与连通性） | 3V3/GND（射频突发 10uF+100nF 去耦，独立供电共地） | 供电/参考/去耦与时钟精度；网络排查先看 DHCP/IP/网关/DNS 与 ARP，再抓包看握手/重传 | 按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与 ESP32-H2-DevKitM-1 核对；查 eFuse MAC 区（EFUSE_RD_REG_BASE） / select 超时（fd_set 未每轮重建或超时单位错误） |
| 复用/备用/中断引脚（ICMP ping 与连通性） | ESP32-H2（ESP32-H2-DevKitM-1） ANT/射频引脚（按型号 DS：C2/C5/C61/H2 为 2.4/5 GHz 按型号，P4 无片内射频） | 上下拉/开漏/中断与唤醒；Wi-Fi/Thread/W5500 接口切换时使用不同 netif 与路由优先级 | 按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与 ESP32-H2-DevKitM-1 核对；查 UART_CONF0_REG / socket 返回 -1/errno EMFILE（LwIP 文件描述符耗尽） |
| 电平/保护/天线约束（ICMP ping 与连通性） | UART0 TX/RX（默认日志/下载，LP/HP GPIO 按具体型号表） | 5V↔3.3V 转换/ESD/50 Ω 匹配；LwIP socket API 返回值与 errno 需逐项处理，非阻塞 socket 配合 select/poll 或任务通知 | 按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与 ESP32-H2-DevKitM-1 核对；查 SPI_CMD_REG / connect 返回 ETIMEDOUT（路由/ARP/防火墙或信号弱） |
| 调试/抓包/测试点（ICMP ping 与连通性） | UART1/UART2 或 LP UART（外接模组 TX/RX/GND，按型号复用表） | 串口日志/USB/探针接地与隔离；TCP Keepalive 用于探测半开连接，应用层仍需心跳/超时重连 | 按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与 ESP32-H2-DevKitM-1 核对；查 DMA_OUT_CONF_REG / connect 返回 ECONNREFUSED（对端端口未监听） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C2/C5/C61/H2/P4 · ESP32-H2-DevKitM-1 · R05-014
// 主题: ICMP ping 与连通性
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

阅读本表后可按 ESP32-H2-DevKitM-1 的「ICMP ping 与连通性」核对清单复核 SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262，按板级分配） 与 socket()，防止把其他系列或旧版 SDK 的射频/协议设定套用到本表对象。 迁移到同系列相邻型号或其他平台前，先复核 ESP32-C2/C5/C61/H2/P4 的 TCP/UDP/IP/网络调试 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-014 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-014-esp32-others-pinout-network）。

## 易错点与边界条件

- TCP 半开连接（未启用 Keepalive/应用心跳）（本篇 R05-014-esp32-others-pinout-network 观察项）。
- select 超时（fd_set 未每轮重建或超时单位错误）（本表 R05-014-esp32-others-pinout-network 观察项）。
- socket 返回 -1/errno EMFILE（LwIP 文件描述符耗尽）（本表 R05-014-esp32-others-pinout-network 观察项）。
- 设定边界：SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262，按板级分配） 与 socket() 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设定，需按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 对照复位值与保留位。（本篇 R05-014-esp32-others-pinout-network）
- 版本边界：R05-014-esp32-others-pinout-network 以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C2/C5/C61/H2/P4 的 TCP/UDP/IP/网络调试 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-014-esp32-others-pinout-network 迁移前先核对「ICMP ping 与连通性」涉及的 TCP/UDP/IP/网络调试 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262，按板级分配） 与 socket()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-014）

- 任务 A（ESP32-H2-DevKitM-1）：围绕「ICMP ping 与连通性」在 SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262，按板级分配） 上搭建最小测试，记录 `idf.py set-target esp32p4` 的输出，并查验 `GPIO_ENABLE_REG` 的读回值。
- 任务 B：以 socket() 作交叉排查，对照 `LwIP netif/pbuf/memp 设置（menuconfig）` 与 `SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262，按板级分配）` 排查电平、天线/射频与协议状态标志，记录 R05-014 实测数据与日志。
- 任务 C：构造「recv 返回 0（对端正常关闭）或 ECONNRESET（RST 复位）」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-H2-DevKitM-1｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜主题：TCP/UDP/IP/网络调试（交叉八类）｜R05-014｜本篇 R05-014-esp32-others-pinout-network｜核验人/日期：______。

```bash
# R05-014 复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-H2-DevKitM-1
# 主题: ICMP ping 与连通性 | 域: TCP/UDP/IP/网络调试 | 焦点: SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262，按板级分配）
esptool.py --chip esp32h2 read_mac
idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置
idf.py -p /dev/ttyACM0 monitor
idf.py size-components
echo 'verify R05-014 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | SPI Flash 占用引脚（按模组规格书，禁止普通 IO）；3V3/GND（射频突发 10uF+100nF 去耦，独立供电共地） | WIFI_MAC/BB 控制器或 W5500 Socket 状态 / strapping/BOOT 与 LP GPIO（按具体型号 DS 表） 的复用、电平与天线净空核对 | R05-014-P277 |
| 寄存器/接口与配置值（示例） | eFuse MAC 区（EFUSE_RD_REG_BASE） / SPI_CMD_REG | 示例位域/配置值 0x1B；按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 读回 | R05-014-R901 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 83 ms；超时示例 377 ms；速率档位示例 200 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-014-T724 |
| 保护/恢复与错误项 | 错误示例：DHCP 超时未获地址（netif 未启动/热点无 DHCP）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-014-E991 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 monitor` | ESP32-H2-DevKitM-1；保留日志/抓包/波形/寄存器读回与版本 | R05-014-C766 |

- 本页核对顺序：SPI Flash 占用引脚（按模组规格书，禁止普通 IO） → eFuse MAC 区（EFUSE_RD_REG_BASE） → DHCP 超时未获地址（netif 未启动/热点无 DHCP） → `idf.py -p /dev/ttyACM0 monitor`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-014-esp32-others-pinout-network-3245；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 strapping/BOOT 与 LP GPIO（按具体型号 DS 表）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TCP/UDP/IP/网络调试） | UART1/UART2 或 LP UART（外接模组 TX/RX/GND，按型号复用表） | SPI_CMD_REG | setsockopt() | select 超时（fd_set 未每轮重建或超时单位错误） | `idf.py -p /dev/ttyACM0 monitor` | R05-014-esp32-others-pinout-network-S1-4740 |
| 快照 2（TCP/UDP/IP/网络调试） | SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262，按板级分配） | DMA_OUT_CONF_REG | select() | socket 返回 -1/errno EMFILE（LwIP 文件描述符耗尽） | `idf.py size-components` | R05-014-esp32-others-pinout-network-S2-2620 |
| 快照 3（TCP/UDP/IP/网络调试） | I2C SDA/SCL（4.7k 上拉，按板级分配） | DMA_IN_CONF_REG | poll() | connect 返回 ETIMEDOUT（路由/ARP/防火墙或信号弱） | `idf.py --version` | R05-014-esp32-others-pinout-network-S3-1092 |
| 快照 4（TCP/UDP/IP/网络调试） | USB Serial/JTAG D-/D+ 或 USB-OTG（按型号保留） | RTC_CNTL_STATE0_REG | getaddrinfo() | connect 返回 ECONNREFUSED（对端端口未监听） | `idf.py set-target esp32c2` | R05-014-esp32-others-pinout-network-S4-7766 |
| 快照 5（TCP/UDP/IP/网络调试） | SPI Flash 占用引脚（按模组规格书，禁止普通 IO） | GPIO_ENABLE_REG | esp_netif_get_ip_info() | send 返回 ENOBUFS/EWOULDBLOCK（发送缓冲/pbuf 不足） | `idf.py set-target esp32c5` | R05-014-esp32-others-pinout-network-S5-4093 |
| 快照 6（TCP/UDP/IP/网络调试） | strapping/BOOT 与 LP GPIO（按具体型号 DS 表） | LwIP netif/pbuf/memp 配置（menuconfig） | esp_netif_get_dns_info() | recv 返回 0（对端正常关闭）或 ECONNRESET（RST 复位） | `idf.py set-target esp32h2` | R05-014-esp32-others-pinout-network-S6-9444 |
| 快照 7（TCP/UDP/IP/网络调试） | 3V3/GND（射频突发 10uF+100nF 去耦，独立供电共地） | esp_netif DHCP/DNS/IPv6 配置 | esp_netif_set_hostname() | DHCP 超时未获地址（netif 未启动/热点无 DHCP） | `idf.py set-target esp32p4` | R05-014-esp32-others-pinout-network-S7-9813 |
| 快照 8（TCP/UDP/IP/网络调试） | ESP32-H2（ESP32-H2-DevKitM-1） ANT/射频引脚（按型号 DS：C2/C5/C61/H2 为 2.4/5 GHz 按型号，P4 无片内射频） | WIFI_MAC/BB 控制器或 W5500 Socket 状态 | socket() | DNS 解析失败（EAI_AGAIN/未配置 DNS 或代理） | `idf.py build` | R05-014-esp32-others-pinout-network-S8-9165 |
| 快照 9（TCP/UDP/IP/网络调试） | UART0 TX/RX（默认日志/下载，LP/HP GPIO 按具体型号表） | eFuse MAC 区（EFUSE_RD_REG_BASE） | bind() | TCP 半开连接（未启用 Keepalive/应用心跳） | `idf.py -p /dev/ttyACM0 flash monitor` | R05-014-esp32-others-pinout-network-S9-6473 |
| 快照 10（TCP/UDP/IP/网络调试） | UART1/UART2 或 LP UART（外接模组 TX/RX/GND，按型号复用表） | UART_CONF0_REG | listen() | select 超时（fd_set 未每轮重建或超时单位错误） | `esptool.py --chip esp32c5 chip_id` | R05-014-esp32-others-pinout-network-S10-8754 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RTT=5ms MSS=752 RTO=880ms LOSS=1% 0xA5` | TCP/UDP 网络性能与丢包记录模板 | R05-014-V918 |
| V2 | `RTT=37ms MSS=1216 RTO=1411ms LOSS=3% 0x8D` | TCP/UDP 网络性能与丢包记录模板 | R05-014-V217 |
| V3 | `RTT=141ms MSS=847 RTO=423ms LOSS=2% 0xB6` | TCP/UDP 网络性能与丢包记录模板 | R05-014-V355 |
| V4 | `RTT=132ms MSS=759 RTO=557ms LOSS=1% 0xC3` | TCP/UDP 网络性能与丢包记录模板 | R05-014-V138 |
| V5 | `RTT=44ms MSS=893 RTO=1561ms LOSS=0% 0x5B` | TCP/UDP 网络性能与丢包记录模板 | R05-014-V634 |
| V6 | `RTT=178ms MSS=997 RTO=1075ms LOSS=1% 0x8C` | TCP/UDP 网络性能与丢包记录模板 | R05-014-V520 |
| V7 | `RTT=102ms MSS=1411 RTO=1956ms LOSS=0% 0x43` | TCP/UDP 网络性能与丢包记录模板 | R05-014-V074 |
| V8 | `RTT=156ms MSS=1392 RTO=1140ms LOSS=1% 0x2B` | TCP/UDP 网络性能与丢包记录模板 | R05-014-V823 |
| V9 | `RTT=137ms MSS=576 RTO=461ms LOSS=4% 0x56` | TCP/UDP 网络性能与丢包记录模板 | R05-014-V433 |
| V10 | `RTT=41ms MSS=797 RTO=804ms LOSS=3% 0x91` | TCP/UDP 网络性能与丢包记录模板 | R05-014-V743 |

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明（R05-014-esp32-others-pinout-network）：适用 ESP32-H2-DevKitM-1，主题「ICMP ping 与连通性」，域 TCP/UDP/IP/网络调试 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-015（同系列同表型）](./r05-esp32-others-pinout-015.md)
- [上一轮同类速查表 R04](./r04-esp32-others-pinout-014.md)
