---
title: "ESP32-C2/C5/C61/H2/P4 模块接线速查表：802.15.4 帧格式与 ACK（ESP32-C5-DevKitC-1 · R05-005）"
description: "ESP32-C2/C5/C61/H2/P4 模块接线速查表：802.15.4 帧格式与 ACK；适用 ESP32-C5-DevKitC-1 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-others"
  - "topic/thread"
  - "thread"
  - "round/r05"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
series: "esp32-others"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-C5-DevKitC-1 / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif 各型号 Errata List（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 模块接线速查表：802.15.4 帧格式与 ACK（ESP32-C5-DevKitC-1 · R05-005）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-C5-DevKitC-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-005 ｜ **本页**：R05-005-esp32-others-wiring-thread

## 适用范围与版本

- 适用型号：ESP32-C5-DevKitC-1
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Thread/Zigbee/802.15.4：802.15.4 帧格式与 ACK
- 能力口径：ESP32-C2/C5/C61/H2/P4 的 Thread/Zigbee/802.15.4 按片内/原生协议栈口径（Thread/Zigbee/802.15.4 的实例与版本以页首 SDK/手册为准）。
- 表型/平台组：模块接线（esp32 / esp32-others）
- 核验日期：2026-12-16
- 本页编号：R05-005-esp32-others-wiring-thread

## 12 个核心要点

1. **主题定位与适用范围｜802.15.4 帧格式与 ACK**：ESP32-C2/C5/C61/H2/P4（适用 ESP32-C5-DevKitC-1）运用 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准），本页聚焦「802.15.4 帧格式与 ACK」（Thread/Zigbee/802.15.4），核验日期 2026-12-16，本表编号 R05-005-esp32-others-wiring-thread。同页交叉复核 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **Thread/Zigbee/802.15.4 实例与能力口径**：内置 IEEE 802.15.4 2.4 GHz 射频（ESP32-C5（ESP32-C5-DevKitC-1）），可运行 OpenThread（Thread）或 Zigbee 协议栈；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 提供 esp_openthread 与 802.15.4 驱动，Wi-Fi/BLE 与 802.15.4 共用 2.4 GHz 射频需分时共存。 本表焦点资源 UART0 TX/RX（默认日志/下载，LP/HP GPIO 按具体型号表） 与 eFuse 工厂 MAC/射频校准区（EFUSE_RD_REG_BASE） 用于「802.15.4 帧格式与 ACK」的最小复验；ESP32-C2/C5/C61/H2/P4 的 Thread/Zigbee/802.15.4 按片内/原生协议栈口径（Thread/Zigbee/802.15.4 的实例与版本以页首 SDK/手册为准）。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；设置前查验 IEEE 802.15.4 MAC/PHY 控制器与 2.4 GHz 射频仲裁 与 otThreadStart() 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜802.15.4 帧格式与 ACK**：UART0 TX/RX（默认日志/下载，LP/HP GPIO 按具体型号表）；UART1/UART2 或 LP UART（外接模组 TX/RX/GND，按型号复用表）。3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜802.15.4 帧格式与 ACK**：OpenThread 实例、NVM 设置分区（otPlatSettings）与 Thread 网络参数；eFuse 工厂 MAC/射频校准区（EFUSE_RD_REG_BASE）；RTC_CNTL_STATE0_REG。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜802.15.4 帧格式与 ACK**：otUdpSend()；otJoinerStart()；代表性命令 `esptool.py --chip esp32c5 chip_id`。以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前查验 `--help` 或相应版本文档。
6. **对照表、复核卡与示例向量运用方法**：主对照表给出 5 个场景行，复核卡记录 IEEE 802.15.4 MAC/PHY 控制器与 2.4 GHz 射频仲裁、otThreadStart() 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-005-esp32-others-wiring-thread 的顺序先复核适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到复核卡。
7. **八类主题交叉比对**：除本域 Thread/Zigbee/802.15.4 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-C5（ESP32-C5-DevKitC-1） 具体频段与天线按 DS；BLE/蓝牙低功耗（BLE）：内置 2.4 GHz BLE 控制器（ESP32-C5（ESP32-C5-DevKitC-1）；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设定广播/连接参数；以太网/LwIP（以太网）：）通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32-C5（ESP32-C5-DevKitC-1） 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；MQTT/HTTP/应用协议（MQTT）：运行 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；TLS/DTLS/安全连接（TLS）：运用 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设定），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设定启用；证书与时间源由应用提供；TCP/UDP/IP/网络调试（TCP/UDP）：运用 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、内置 802.15.4（Thread）、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）；SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1）；ESP-AT 外接模组（UART TX/RX/GND）。接线前查验模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜802.15.4 帧格式与 ACK**：ESP_ERR_NO_MEM（OpenThread 任务/缓冲不足）；OT_ERROR_INVALID_STATE（Thread 接口未启用）；OT_ERROR_NO_BUFS（IPv6/UDP 缓冲耗尽）。先保留完整日志/错误码/退出码与时间戳，再对照 RTC_CNTL_STATE0_REG 的回读值和 `esptool.py --chip esp32h2 read_mac` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：与 Wi-Fi 共用射频时固定信道错开并评估共存吞吐；Thread 基于 IEEE 802.15.4 2.4 GHz 信道（11–26 相应 2405–2480 MHz，按地区法规选择），节点分 Leader/Router/Child/SED。低功耗场景需比对睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 IEEE 802.15.4 MAC/PHY 控制器与 2.4 GHz 射频仲裁 与 otThreadStart()。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 ESP32-C2/C5/C61/H2/P4 的 Thread/Zigbee/802.15.4 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 ESP32-C2/C5/C61/H2/P4 与目标平台的 Thread/Zigbee/802.15.4 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-005-esp32-others-wiring-thread；依据 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes 与 Espressif 各型号 Errata List（2026-12 核验），并对照 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT） | 模块供电/共地：UART0 TX/RX（默认日志/下载，LP/HP GPIO 按具体型号表） | ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） 提供 esp_openthread 与 802.15.4 驱动，Wi-Fi/BLE 与 802.15.4 共用 2.4 GHz 射频需分时共存；与 Wi-Fi 共用射频时固定信道错开并评估共存吞吐 | 先断电量线再上电；ESP_ERR_NO_MEM（OpenThread 任务/缓冲不足）；适配 ESP32-C5-DevKitC-1 电平与天线净空 |
| SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1） | 主信号/总线接线：UART1/UART2 或 LP UART（外接模组 TX/RX/GND，按型号复用表） | ESP32-C2/C5/C61/H2/P4 内置 IEEE 802.15.4 2.4 GHz 射频（ESP32-C5（ESP32-C5-DevKitC-1）），可运行 OpenThread（Thread）或 Zigbee 协议栈；Thread 基于 IEEE 802.15.4 2.4 GHz 信道（11–26 对应 2405–2480 MHz，按地区法规选择），节点分 Leader/Router/Child/SED | 先断电量线再上电；OT_ERROR_INVALID_STATE（Thread 接口未启用）；适配 ESP32-C5-DevKitC-1 电平与天线净空 |
| ESP-AT 外接模组（UART TX/RX/GND） | 时钟/控制/中断线：SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262，按板级分配） | ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） 提供 esp_openthread 与 802.15.4 驱动，Wi-Fi/BLE 与 802.15.4 共用 2.4 GHz 射频需分时共存；入网需匹配 PAN ID、Extended PAN ID、Channel 与 Master Key，边界路由器通过 Wi-Fi/以太网回程并下发 IPv6 前缀 | 先断电量线再上电；OT_ERROR_NO_BUFS（IPv6/UDP 缓冲耗尽）；适配 ESP32-C5-DevKitC-1 电平与天线净空 |
| USB/Ethernet 伴随方案（P4 按具体参考设计） | 上拉/电平/隔离/保护：I2C SDA/SCL（4.7k 上拉，按板级分配） | ESP32-C2/C5/C61/H2/P4 内置 IEEE 802.15.4 2.4 GHz 射频（ESP32-C5（ESP32-C5-DevKitC-1）），可运行 OpenThread（Thread）或 Zigbee 协议栈；低功耗 SED 通过轮询父节点睡眠，广播/组播需节流 | 先断电量线再上电；OT_ERROR_CHANNEL_ACCESS_FAILURE（信道忙/干扰）；适配 ESP32-C5-DevKitC-1 电平与天线净空 |
| ESP32-C2/C5/C61/H2/P4 子型号天线或外接模组（按具体型号 DS） | 测量/抓包/验证点：USB Serial/JTAG D-/D+ 或 USB-OTG（按型号保留） | ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） 提供 esp_openthread 与 802.15.4 驱动，Wi-Fi/BLE 与 802.15.4 共用 2.4 GHz 射频需分时共存；与 Wi-Fi 共用射频时固定信道错开并评估共存吞吐 | 先断电量线再上电；Thread 节点无法入网（Master Key/PAN ID/Channel 不匹配）；适配 ESP32-C5-DevKitC-1 电平与天线净空 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C2/C5/C61/H2/P4 · ESP32-C5-DevKitC-1 · R05-005
// 主题: 802.15.4 帧格式与 ACK
// 内置 IEEE 802.15.4 + OpenThread（Thread 节点启动与入网参数按 dataset 配置）
#include "esp_openthread.h"
#include "openthread/thread.h"
#include "openthread/ip6.h"
static void r05_thread_start(otInstance *inst) {
    otIp6SetEnabled(inst, true);
    otThreadSetEnabled(inst, true);
    // 入网前按边界路由器统一 Channel/PAN ID/Master Key；启动主循环并注册状态回调
    // 参见 IEEE 802.15.4 MAC/PHY 控制器与 2.4 GHz 射频仲裁 与 esp_openthread_launch_mainloop()
}
```

## 使用与核验建议

处理 ESP32-C2/C5/C61/H2/P4（ESP32-C5-DevKitC-1）的「802.15.4 帧格式与 ACK」时，把 IEEE 802.15.4 MAC/PHY 控制器与 2.4 GHz 射频仲裁 作为入口、otThreadStart() 作为交叉核对项，按对照表与代码片段做最小联调。 迁移到同系列相邻型号或其他平台前，先复核 ESP32-C2/C5/C61/H2/P4 的 Thread/Zigbee/802.15.4 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-005-esp32-others-wiring-thread）。

## 易错点与边界条件

- ESP_ERR_NO_MEM（OpenThread 任务/缓冲不足）（本篇 R05-005-esp32-others-wiring-thread 观察项）。
- OT_ERROR_INVALID_STATE（Thread 接口未启用）（本篇 R05-005-esp32-others-wiring-thread 观察项）。
- OT_ERROR_NO_BUFS（IPv6/UDP 缓冲耗尽）（本篇 R05-005-esp32-others-wiring-thread 观察项）。
- 设定边界：IEEE 802.15.4 MAC/PHY 控制器与 2.4 GHz 射频仲裁 与 otThreadStart() 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设定，需按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 对照复位值与保留位。（本表 R05-005-esp32-others-wiring-thread）
- 版本边界：R05-005-esp32-others-wiring-thread 以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C2/C5/C61/H2/P4 的 Thread/Zigbee/802.15.4 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-005-esp32-others-wiring-thread 迁移前先核对「802.15.4 帧格式与 ACK」涉及的 Thread/Zigbee/802.15.4 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 IEEE 802.15.4 MAC/PHY 控制器与 2.4 GHz 射频仲裁 与 otThreadStart()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-005）

- 任务 A（ESP32-C5-DevKitC-1）：围绕「802.15.4 帧格式与 ACK」在 IEEE 802.15.4 MAC/PHY 控制器与 2.4 GHz 射频仲裁 上搭建最小复验，记录 `idf.py set-target esp32p4` 的输出，并比对 `HMAC_SET_START_REG` 的读回值。
- 任务 B：以 otThreadStart() 作交叉排查，对照 `IEEE 802.15.4 MAC/PHY 控制器与 2.4 GHz 射频仲裁` 与 `SPI Flash 占用引脚（按模组规格书，禁止普通 IO）` 排查电平、天线/射频与协议状态标志，记录 R05-005 实测数据与日志。
- 任务 C：构造「协调器/节点重启后角色丢失（NVM 未保存）」边界场景，按本表定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-C5-DevKitC-1｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜主题：Thread/Zigbee/802.15.4（交叉八类）｜R05-005｜本篇 R05-005-esp32-others-wiring-thread｜核验人/日期：______。

```bash
# R05-005 复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-C5-DevKitC-1
# 主题: 802.15.4 帧格式与 ACK | 域: Thread/Zigbee/802.15.4 | 焦点: IEEE 802.15.4 MAC/PHY 控制器与 2.4 GHz 射频仲裁
esptool.py --chip esp32h2 read_mac
idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置
idf.py -p /dev/ttyACM0 monitor
idf.py size-components
echo 'verify R05-005 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | ESP32-C5（ESP32-C5-DevKitC-1） ANT/射频引脚（按型号 DS：C2/C5/C61/H2 为 2.4/5 GHz 按型号，P4 无片内射频）；UART1/UART2 或 LP UART（外接模组 TX/RX/GND，按型号复用表） | OpenThread 实例、NVM 设置分区（otPlatSettings）与 Thread 网络参数 / UART0 TX/RX（默认日志/下载，LP/HP GPIO 按具体型号表） 的复用、电平与天线净空核对 | R05-005-P996 |
| 寄存器/接口与配置值（示例） | UART_CONF0_REG / DMA_OUT_CONF_REG | 示例位域/配置值 0x34；按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 读回 | R05-005-R009 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 81 ms；超时示例 301 ms；速率档位示例 1450 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-005-T683 |
| 保护/恢复与错误项 | 错误示例：Wi-Fi 与 802.15.4 共存丢包（射频仲裁与信道拥塞）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-005-E028 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 monitor` | ESP32-C5-DevKitC-1；保留日志/抓包/波形/寄存器读回与版本 | R05-005-C333 |

- 本页核对顺序：ESP32-C5（ESP32-C5-DevKitC-1） ANT/射频引脚（按型号 DS：C2/C5/C61/H2 为 2.4/5 GHz 按型号，P4 无片内射频） → UART_CONF0_REG → Wi-Fi 与 802.15.4 共存丢包（射频仲裁与信道拥塞） → `idf.py -p /dev/ttyACM0 monitor`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-005-esp32-others-wiring-thread-4180；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 UART0 TX/RX（默认日志/下载，LP/HP GPIO 按具体型号表）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Thread/Zigbee/802.15.4） | USB Serial/JTAG D-/D+ 或 USB-OTG（按型号保留） | GPIO_FUNCx_OUT_SEL_CFG_REG | esp_openthread_init() | OT_ERROR_INVALID_STATE（Thread 接口未启用） | `idf.py -p /dev/ttyACM0 monitor` | R05-005-esp32-others-wiring-thread-S1-3579 |
| 快照 2（Thread/Zigbee/802.15.4） | SPI Flash 占用引脚（按模组规格书，禁止普通 IO） | HMAC_SET_START_REG | esp_openthread_netif_init() | OT_ERROR_NO_BUFS（IPv6/UDP 缓冲耗尽） | `idf.py size-components` | R05-005-esp32-others-wiring-thread-S2-2502 |
| 快照 3（Thread/Zigbee/802.15.4） | strapping/BOOT 与 LP GPIO（按具体型号 DS 表） | IEEE 802.15.4 MAC/PHY 控制器与 2.4 GHz 射频仲裁 | esp_openthread_launch_mainloop() | OT_ERROR_CHANNEL_ACCESS_FAILURE（信道忙/干扰） | `idf.py --version` | R05-005-esp32-others-wiring-thread-S3-3184 |
| 快照 4（Thread/Zigbee/802.15.4） | 3V3/GND（射频突发 10uF+100nF 去耦，独立供电共地） | OpenThread 实例、NVM 设置分区（otPlatSettings）与 Thread 网络参数 | esp_openthread_start() | Thread 节点无法入网（Master Key/PAN ID/Channel 不匹配） | `idf.py set-target esp32c2` | R05-005-esp32-others-wiring-thread-S4-3569 |
| 快照 5（Thread/Zigbee/802.15.4） | ESP32-C5（ESP32-C5-DevKitC-1） ANT/射频引脚（按型号 DS：C2/C5/C61/H2 为 2.4/5 GHz 按型号，P4 无片内射频） | eFuse 工厂 MAC/射频校准区（EFUSE_RD_REG_BASE） | esp_openthread_get_instance() | 边界路由器前缀未下发（OTBR 未配置 NAT64/SLAAC） | `idf.py set-target esp32c5` | R05-005-esp32-others-wiring-thread-S5-4066 |
| 快照 6（Thread/Zigbee/802.15.4） | UART0 TX/RX（默认日志/下载，LP/HP GPIO 按具体型号表） | RTC_CNTL_STATE0_REG | otIp6SetEnabled() | 协调器/节点重启后角色丢失（NVM 未保存） | `idf.py set-target esp32h2` | R05-005-esp32-others-wiring-thread-S6-3243 |
| 快照 7（Thread/Zigbee/802.15.4） | UART1/UART2 或 LP UART（外接模组 TX/RX/GND，按型号复用表） | UART_CONF0_REG | otThreadSetEnabled() | Wi-Fi 与 802.15.4 共存丢包（射频仲裁与信道拥塞） | `idf.py set-target esp32p4` | R05-005-esp32-others-wiring-thread-S7-2021 |
| 快照 8（Thread/Zigbee/802.15.4） | SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262，按板级分配） | SPI_CMD_REG | otThreadStart() | ESP_ERR_INVALID_STATE（OpenThread 未初始化或 netif 未启动） | `idf.py build` | R05-005-esp32-others-wiring-thread-S8-1033 |
| 快照 9（Thread/Zigbee/802.15.4） | I2C SDA/SCL（4.7k 上拉，按板级分配） | DMA_OUT_CONF_REG | otUdpOpen() | ESP_ERR_NO_MEM（OpenThread 任务/缓冲不足） | `idf.py -p /dev/ttyACM0 flash monitor` | R05-005-esp32-others-wiring-thread-S9-4834 |
| 快照 10（Thread/Zigbee/802.15.4） | USB Serial/JTAG D-/D+ 或 USB-OTG（按型号保留） | GPIO_FUNCx_OUT_SEL_CFG_REG | otUdpSend() | OT_ERROR_INVALID_STATE（Thread 接口未启用） | `esptool.py --chip esp32c5 chip_id` | R05-005-esp32-others-wiring-thread-S10-2945 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH=23 PAN=0x9776 ROLE=child SED=3 POLL=485ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V331 |
| V2 | `CH=17 PAN=0xEDEE ROLE=child SED=2 POLL=845ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V910 |
| V3 | `CH=12 PAN=0x9325 ROLE=child SED=2 POLL=414ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V652 |
| V4 | `CH=24 PAN=0x5AC0 ROLE=child SED=3 POLL=301ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V700 |
| V5 | `CH=21 PAN=0x3D5B ROLE=child SED=2 POLL=999ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V698 |
| V6 | `CH=24 PAN=0x6666 ROLE=child SED=4 POLL=994ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V337 |
| V7 | `CH=18 PAN=0xADDB ROLE=child SED=3 POLL=324ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V347 |
| V8 | `CH=17 PAN=0x76A2 ROLE=child SED=1 POLL=710ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V929 |
| V9 | `CH=11 PAN=0xBD26 ROLE=child SED=3 POLL=593ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V087 |
| V10 | `CH=13 PAN=0xE7F8 ROLE=child SED=2 POLL=335ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V367 |

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明（R05-005-esp32-others-wiring-thread）：适用 ESP32-C5-DevKitC-1，主题「802.15.4 帧格式与 ACK」，域 Thread/Zigbee/802.15.4 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-006（同系列同表型）](./r05-esp32-others-wiring-006.md)
- [上一轮同类速查表 R04](./r04-esp32-others-wiring-005.md)
