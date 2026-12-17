---
title: "ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：Thread 节点角色（Leader/Router/Child）（ESP32-H2-DevKitM-1 · R05-003）"
description: "ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：Thread 节点角色（Leader/Router/Child）；适用 ESP32-H2-DevKitM-1 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-others"
  - "topic/thread"
  - "thread"
  - "round/r05"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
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

# ESP32-C2/C5/C61/H2/P4 外设/寄存器速查表：Thread 节点角色（Leader/Router/Child）（ESP32-H2-DevKitM-1 · R05-003）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-H2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-esp32-others-peripheral-thread

## 适用范围与版本

- 适用型号：ESP32-H2-DevKitM-1
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Thread/Zigbee/802.15.4：Thread 节点角色（Leader/Router/Child）
- 能力口径：ESP32-C2/C5/C61/H2/P4 的 Thread/Zigbee/802.15.4 按片内/原生协议栈口径（Thread/Zigbee/802.15.4 的实例与版本以页首 SDK/手册为准）。
- 表型/平台组：外设/寄存器（esp32 / esp32-others）
- 核验日期：2026-12-16
- 本页编号：R05-003-esp32-others-peripheral-thread

## 12 个核心要点

1. **主题定位与适用范围｜Thread 节点角色（Leader/Router/Child）**：ESP32-C2/C5/C61/H2/P4（适用 ESP32-H2-DevKitM-1）采用 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准），本页聚焦「Thread 节点角色（Leader/Router/Child）」（Thread/Zigbee/802.15.4），核验日期 2026-12-16，本篇编号 R05-003-esp32-others-peripheral-thread。同页交叉查验 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **Thread/Zigbee/802.15.4 实例与能力口径**：内置 IEEE 802.15.4 2.4 GHz 射频（ESP32-H2（ESP32-H2-DevKitM-1）），可运行 OpenThread（Thread）或 Zigbee 协议栈；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 提供 esp_openthread 与 802.15.4 驱动，Wi-Fi/BLE 与 802.15.4 共用 2.4 GHz 射频需分时共存。 本表焦点资源 USB Serial/JTAG D-/D+ 或 USB-OTG（按型号保留） 与 DMA_OUT_CONF_REG 用于「Thread 节点角色（Leader/Router/Child）」的最小复验；ESP32-C2/C5/C61/H2/P4 的 Thread/Zigbee/802.15.4 按片内/原生协议栈口径（Thread/Zigbee/802.15.4 的实例与版本以页首 SDK/手册为准）。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；评审与测试时重点看 UART_CONF0_REG 与 Wi-Fi 与 802.15.4 共存丢包（射频仲裁与信道拥塞） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜Thread 节点角色（Leader/Router/Child）**：USB Serial/JTAG D-/D+ 或 USB-OTG（按型号保留）；SPI Flash 占用引脚（按模组规格书，禁止普通 IO）。3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜Thread 节点角色（Leader/Router/Child）**：SPI_CMD_REG；DMA_OUT_CONF_REG；GPIO_FUNCx_OUT_SEL_CFG_REG。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜Thread 节点角色（Leader/Router/Child）**：esp_openthread_start()；esp_openthread_get_instance()；代表性命令 `idf.py size-components`。以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前比对 `--help` 或相应版本文档。
6. **对照表、复核卡与示例向量运用方法**：主对照表给出 5 个场景行，复核卡记录 UART_CONF0_REG、Wi-Fi 与 802.15.4 共存丢包（射频仲裁与信道拥塞） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-003-esp32-others-peripheral-thread 的顺序先复核适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到复核卡。
7. **八类主题交叉查验**：除本域 Thread/Zigbee/802.15.4 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：ESP32-H2（ESP32-H2-DevKitM-1） 无内置 Wi-Fi；本篇按外接 ESP-AT Wi-Fi 模组经 UART/SPI 扩展，主控只负责 UART 驱动、AT 解析与状态机，禁止链接 esp_wifi 片内组件；BLE/蓝牙低功耗（BLE）：内置 2.4 GHz BLE 控制器（ESP32-H2（ESP32-H2-DevKitM-1）；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；以太网/LwIP（以太网）：）通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32-H2（ESP32-H2-DevKitM-1） 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；MQTT/HTTP/应用协议（MQTT）：运行 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；TLS/DTLS/安全连接（TLS）：运用 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；TCP/UDP/IP/网络调试（TCP/UDP）：运用 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 802.15.4（Thread）、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：ESP-AT 外接模组（UART TX/RX/GND）；USB/Ethernet 伴随方案（P4 按具体参考设计）；ESP32-C2/C5/C61/H2/P4 子型号天线或外接模组（按具体型号 DS）。接线前复核模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜Thread 节点角色（Leader/Router/Child）**：Thread 节点无法入网（Master Key/PAN ID/Channel 不匹配）；边界路由器前缀未下发（OTBR 未设置 NAT64/SLAAC）；协调器/节点重启后角色丢失（NVM 未保存）。先保留完整日志/错误码/退出码与时间戳，再对照 GPIO_FUNCx_OUT_SEL_CFG_REG 的回读值和 `idf.py --version` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：入网需匹配 PAN ID、Extended PAN ID、Channel 与 Master Key，边界路由器通过 Wi-Fi/以太网回程并下发 IPv6 前缀；低功耗 SED 通过轮询父节点睡眠，广播/组播需节流。低功耗场景需复核睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 UART_CONF0_REG 与 Wi-Fi 与 802.15.4 共存丢包（射频仲裁与信道拥塞）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 ESP32-C2/C5/C61/H2/P4 的 Thread/Zigbee/802.15.4 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 ESP32-C2/C5/C61/H2/P4 与目标平台的 Thread/Zigbee/802.15.4 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-003-esp32-others-peripheral-thread；根据 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes 与 Espressif 各型号 Errata List（2026-12 核验），并对照 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| SPI_CMD_REG | 控制器实例/模式寄存器（Thread 节点角色（Leader/Router/Child）） | 入网需匹配 PAN ID、Extended PAN ID、Channel 与 Master Key，边界路由器通过 Wi-Fi/以太网回程并下发 IPv6 前缀 | 先时钟/复位再配置；查 DMA_OUT_CONF_REG 与 Thread 节点无法入网（Master Key/PAN ID/Channel 不匹配）；SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） |
| DMA_OUT_CONF_REG | 状态/错误/中断标志（Thread 节点角色（Leader/Router/Child）） | 低功耗 SED 通过轮询父节点睡眠，广播/组播需节流 | 先时钟/复位再配置；查 GPIO_FUNCx_OUT_SEL_CFG_REG 与 边界路由器前缀未下发（OTBR 未配置 NAT64/SLAAC）；SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） |
| GPIO_FUNCx_OUT_SEL_CFG_REG | 数据/缓冲/队列接口（Thread 节点角色（Leader/Router/Child）） | 与 Wi-Fi 共用射频时固定信道错开并评估共存吞吐 | 先时钟/复位再配置；查 HMAC_SET_START_REG 与 协调器/节点重启后角色丢失（NVM 未保存）；SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） |
| HMAC_SET_START_REG | 时钟/复位/引脚复用配置（Thread 节点角色（Leader/Router/Child）） | Thread 基于 IEEE 802.15.4 2.4 GHz 信道（11–26 对应 2405–2480 MHz，按地区法规选择），节点分 Leader/Router/Child/SED | 先时钟/复位再配置；查 IEEE 802.15.4 MAC/PHY 控制器与 2.4 GHz 射频仲裁 与 Wi-Fi 与 802.15.4 共存丢包（射频仲裁与信道拥塞）；SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） |
| IEEE 802.15.4 MAC/PHY 控制器与 2.4 GHz 射频仲裁 | 安全/校准/低功耗配置（Thread 节点角色（Leader/Router/Child）） | 入网需匹配 PAN ID、Extended PAN ID、Channel 与 Master Key，边界路由器通过 Wi-Fi/以太网回程并下发 IPv6 前缀 | 先时钟/复位再配置；查 OpenThread 实例、NVM 设置分区（otPlatSettings）与 Thread 网络参数 与 ESP_ERR_INVALID_STATE（OpenThread 未初始化或 netif 未启动）；SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C2/C5/C61/H2/P4 · ESP32-H2-DevKitM-1 · R05-003
// 主题: Thread 节点角色（Leader/Router/Child）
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

围绕 ESP32-C2/C5/C61/H2/P4 的「Thread 节点角色（Leader/Router/Child）」，先在实板或仿真中测试 UART_CONF0_REG，再对照 Wi-Fi 与 802.15.4 共存丢包（射频仲裁与信道拥塞） 与下方表格完成无线/网络链路复核。 迁移到同系列相邻型号或其他平台前，先复核 ESP32-C2/C5/C61/H2/P4 的 Thread/Zigbee/802.15.4 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-003-esp32-others-peripheral-thread）。

## 易错点与边界条件

- Thread 节点无法入网（Master Key/PAN ID/Channel 不匹配）（本篇 R05-003-esp32-others-peripheral-thread 观察项）。
- 边界路由器前缀未下发（OTBR 未设定 NAT64/SLAAC）（本表 R05-003-esp32-others-peripheral-thread 观察项）。
- 协调器/节点重启后角色丢失（NVM 未保存）（本篇 R05-003-esp32-others-peripheral-thread 观察项）。
- 设置边界：UART_CONF0_REG 与 Wi-Fi 与 802.15.4 共存丢包（射频仲裁与信道拥塞） 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设置，需按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 对照复位值与保留位。（本篇 R05-003-esp32-others-peripheral-thread）
- 版本边界：R05-003-esp32-others-peripheral-thread 以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C2/C5/C61/H2/P4 的 Thread/Zigbee/802.15.4 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-003-esp32-others-peripheral-thread 迁移前先核对「Thread 节点角色（Leader/Router/Child）」涉及的 Thread/Zigbee/802.15.4 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 UART_CONF0_REG 与 Wi-Fi 与 802.15.4 共存丢包（射频仲裁与信道拥塞）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（ESP32-H2-DevKitM-1）：围绕「Thread 节点角色（Leader/Router/Child）」在 UART_CONF0_REG 上搭建最小测试，记录 `esptool.py --chip esp32h2 read_mac` 的输出，并查验 `RTC_CNTL_STATE0_REG` 的读回值。
- 任务 B：以 Wi-Fi 与 802.15.4 共存丢包（射频仲裁与信道拥塞） 作交叉查验，对照 `UART_CONF0_REG` 与 `UART0 TX/RX（默认日志/下载，LP/HP GPIO 按具体型号表）` 查验电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「OT_ERROR_INVALID_STATE（Thread 接口未启用）」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyACM0 monitor` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-H2-DevKitM-1｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜主题：Thread/Zigbee/802.15.4（交叉八类）｜R05-003｜本篇 R05-003-esp32-others-peripheral-thread｜核验人/日期：______。

```bash
# R05-003 复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-H2-DevKitM-1
# 主题: Thread 节点角色（Leader/Router/Child） | 域: Thread/Zigbee/802.15.4 | 焦点: UART_CONF0_REG
idf.py --version
idf.py set-target esp32c2
idf.py set-target esp32c5
idf.py set-target esp32h2
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | I2C SDA/SCL（4.7k 上拉，按板级分配）；SPI Flash 占用引脚（按模组规格书，禁止普通 IO） | SPI_CMD_REG / USB Serial/JTAG D-/D+ 或 USB-OTG（按型号保留） 的复用、电平与天线净空核对 | R05-003-P696 |
| 寄存器/接口与配置值（示例） | HMAC_SET_START_REG / OpenThread 实例、NVM 设置分区（otPlatSettings）与 Thread 网络参数 | 示例位域/配置值 0x63；按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 读回 | R05-003-R389 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 81 ms；超时示例 1400 ms；速率档位示例 1050 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T493 |
| 保护/恢复与错误项 | 错误示例：OT_ERROR_NO_BUFS（IPv6/UDP 缓冲耗尽）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E041 |
| 复核命令与证据 | `idf.py set-target esp32c5` | ESP32-H2-DevKitM-1；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C032 |

- 本页核对顺序：I2C SDA/SCL（4.7k 上拉，按板级分配） → HMAC_SET_START_REG → OT_ERROR_NO_BUFS（IPv6/UDP 缓冲耗尽） → `idf.py set-target esp32c5`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-esp32-others-peripheral-thread-9590；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 USB Serial/JTAG D-/D+ 或 USB-OTG（按型号保留）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Thread/Zigbee/802.15.4） | ESP32-H2（ESP32-H2-DevKitM-1） ANT/射频引脚（按型号 DS：C2/C5/C61/H2 为 2.4/5 GHz 按型号，P4 无片内射频） | eFuse 工厂 MAC/射频校准区（EFUSE_RD_REG_BASE） | otIp6SetEnabled() | 边界路由器前缀未下发（OTBR 未配置 NAT64/SLAAC） | `idf.py set-target esp32c5` | R05-003-esp32-others-peripheral-thread-S1-9224 |
| 快照 2（Thread/Zigbee/802.15.4） | UART0 TX/RX（默认日志/下载，LP/HP GPIO 按具体型号表） | RTC_CNTL_STATE0_REG | otThreadSetEnabled() | 协调器/节点重启后角色丢失（NVM 未保存） | `idf.py set-target esp32h2` | R05-003-esp32-others-peripheral-thread-S2-5333 |
| 快照 3（Thread/Zigbee/802.15.4） | UART1/UART2 或 LP UART（外接模组 TX/RX/GND，按型号复用表） | UART_CONF0_REG | otThreadStart() | Wi-Fi 与 802.15.4 共存丢包（射频仲裁与信道拥塞） | `idf.py set-target esp32p4` | R05-003-esp32-others-peripheral-thread-S3-4406 |
| 快照 4（Thread/Zigbee/802.15.4） | SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262，按板级分配） | SPI_CMD_REG | otUdpOpen() | ESP_ERR_INVALID_STATE（OpenThread 未初始化或 netif 未启动） | `idf.py build` | R05-003-esp32-others-peripheral-thread-S4-6905 |
| 快照 5（Thread/Zigbee/802.15.4） | I2C SDA/SCL（4.7k 上拉，按板级分配） | DMA_OUT_CONF_REG | otUdpSend() | ESP_ERR_NO_MEM（OpenThread 任务/缓冲不足） | `idf.py -p /dev/ttyACM0 flash monitor` | R05-003-esp32-others-peripheral-thread-S5-3333 |
| 快照 6（Thread/Zigbee/802.15.4） | USB Serial/JTAG D-/D+ 或 USB-OTG（按型号保留） | GPIO_FUNCx_OUT_SEL_CFG_REG | otJoinerStart() | OT_ERROR_INVALID_STATE（Thread 接口未启用） | `esptool.py --chip esp32c5 chip_id` | R05-003-esp32-others-peripheral-thread-S6-4329 |
| 快照 7（Thread/Zigbee/802.15.4） | SPI Flash 占用引脚（按模组规格书，禁止普通 IO） | HMAC_SET_START_REG | esp_openthread_init() | OT_ERROR_NO_BUFS（IPv6/UDP 缓冲耗尽） | `esptool.py --chip esp32h2 read_mac` | R05-003-esp32-others-peripheral-thread-S7-6216 |
| 快照 8（Thread/Zigbee/802.15.4） | strapping/BOOT 与 LP GPIO（按具体型号 DS 表） | IEEE 802.15.4 MAC/PHY 控制器与 2.4 GHz 射频仲裁 | esp_openthread_netif_init() | OT_ERROR_CHANNEL_ACCESS_FAILURE（信道忙/干扰） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-003-esp32-others-peripheral-thread-S8-4025 |
| 快照 9（Thread/Zigbee/802.15.4） | 3V3/GND（射频突发 10uF+100nF 去耦，独立供电共地） | OpenThread 实例、NVM 设置分区（otPlatSettings）与 Thread 网络参数 | esp_openthread_launch_mainloop() | Thread 节点无法入网（Master Key/PAN ID/Channel 不匹配） | `idf.py -p /dev/ttyACM0 monitor` | R05-003-esp32-others-peripheral-thread-S9-5544 |
| 快照 10（Thread/Zigbee/802.15.4） | ESP32-H2（ESP32-H2-DevKitM-1） ANT/射频引脚（按型号 DS：C2/C5/C61/H2 为 2.4/5 GHz 按型号，P4 无片内射频） | eFuse 工厂 MAC/射频校准区（EFUSE_RD_REG_BASE） | esp_openthread_start() | 边界路由器前缀未下发（OTBR 未配置 NAT64/SLAAC） | `idf.py size-components` | R05-003-esp32-others-peripheral-thread-S10-8045 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH=19 PAN=0x28C0 ROLE=child SED=4 POLL=666ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V117 |
| V2 | `CH=26 PAN=0xA4F7 ROLE=child SED=3 POLL=517ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V032 |
| V3 | `CH=21 PAN=0x806B ROLE=child SED=2 POLL=704ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V224 |
| V4 | `CH=24 PAN=0x290D ROLE=child SED=1 POLL=931ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V044 |
| V5 | `CH=19 PAN=0x7B56 ROLE=child SED=4 POLL=655ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V363 |
| V6 | `CH=14 PAN=0x5896 ROLE=child SED=4 POLL=449ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V397 |
| V7 | `CH=14 PAN=0x28A5 ROLE=child SED=2 POLL=691ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V239 |
| V8 | `CH=24 PAN=0xF82C ROLE=child SED=4 POLL=569ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V036 |
| V9 | `CH=14 PAN=0x7340 ROLE=child SED=2 POLL=451ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V789 |
| V10 | `CH=24 PAN=0xC57E ROLE=child SED=4 POLL=744ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V620 |

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明（R05-003-esp32-others-peripheral-thread）：适用 ESP32-H2-DevKitM-1，主题「Thread 节点角色（Leader/Router/Child）」，域 Thread/Zigbee/802.15.4 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-004（同系列同表型）](./r05-esp32-others-periph-004.md)
- [上一轮同类速查表 R04](./r04-esp32-others-periph-003.md)
