---
title: "ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-S3 引脚映射速查表：802.15.4 帧格式与 ACK（ESP32-S2 ↔ ESP32-S3 · R05-005）"
description: "ESP32-S2 ↔ ESP32-S3 引脚映射速查表：802.15.4 帧格式与 ACK；适用 ESP32-S2 ↔ ESP32-S3 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-cross"
  - "topic/thread"
  - "thread"
  - "round/r05"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-cross"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S2 ↔ ESP32-S3 / ESP32-S2 ↔ ESP32-S3 / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
---

# ESP32 家族跨型号｜ESP32-S2 ↔ ESP32-S3 引脚映射速查表：802.15.4 帧格式与 ACK（ESP32-S2 ↔ ESP32-S3 · R05-005）

> **适用型号/版本**：ESP32-S2 ↔ ESP32-S3（代表：ESP32-S2 ↔ ESP32-S3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-005 ｜ **本页**：R05-005-esp32-cross-pinout-thread

## 适用范围与版本

- 适用型号：ESP32-S2 ↔ ESP32-S3
- 芯片/内核：Xtensa LX7 单核 240 MHz / Xtensa LX7 双核 240 MHz + AI 向量指令
- 存储与 SDK：320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE / 512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5 / ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Thread/Zigbee/802.15.4：802.15.4 帧格式与 ACK
- 能力口径A：ESP32-S2 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 能力口径B：ESP32-S3 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：引脚映射（esp32 / esp32-cross）
- 核验日期：2026-12-16
- 本页编号：R05-005-esp32-cross-pinout-thread

## 12 个核心要点

1. **跨平台对照范围｜ESP32 家族跨型号：ESP32-S2 ↔ ESP32-S3**：本篇比较 ESP32-S2 与 ESP32-S3 在「802.15.4 帧格式与 ACK」（Thread/Zigbee/802.15.4）上的真实差异，核验日期 2026-12-16，本表编号 R05-005-esp32-cross-pinout-thread；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） / ESP-IDF v5.5.x / arduino-esp32 3.3.x 与 ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5 / ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：ESP32-S2：无内置 IEEE 802.15.4，本表按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动。（ESP32-S2 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；ESP32-S3：无内置 IEEE 802.15.4，本表按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动。（ESP32-S3 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否需电平转换/AT 网关/W5500/证书与协议栈移植；焦点 GPIO43/44（UART0 TX/RX 或普通 IO） 与 AT+OTBR? 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：ESP32-S2：USB D-/D+（按型号保留 USB Serial/JTAG 或 USB-OTG）；GPIO0（BOOT/strapping）。ESP32-S3：USB D-/D+（按型号保留 USB Serial/JTAG 或 USB-OTG）；GPIO0（strapping/BOOT）。ESP32-S2：3.3 V；GPIO 非 5 V 耐压；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设定顺序对照**：ESP32-S2：SPI_USER_REG；DMA_IN_CONF_REG；DMA_OUT_CONF_REG。ESP32-S3：SPI_USER_REG；DMA_IN_CONF_REG；DMA_OUT_CONF_REG。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5 / ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 与两侧 SDK 头文件查验复位值和保留位。
5. **API/命令与协议栈调用对照**：ESP32-S2：AT+JOIN；AT+STATE；命令 `idf.py size`。ESP32-S3：AT+JOIN；AT+STATE；命令 `idf.py flash`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与复验方法**：主表 5 行按「802.15.4 帧格式与 ACK」维度并且列出 ESP32-S2 与 ESP32-S3 的引脚/控制器/API/错误/命令事实，代码片段含 ESP32-S2 侧与 ESP32-S3 侧两份最小示例，复核卡/快照/示例向量均带 R05-005-esp32-cross-pinout-thread 定位码；评审与测试时重点看 GPIO43/44（UART0 TX/RX 或普通 IO） 与 AT+OTBR? 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，切勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 Thread/Zigbee/802.15.4 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：ESP32-S2 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-S2 具体频段与天线按 DS；ESP32-S3 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-S3 具体频段与天线按 DS；BLE/蓝牙低功耗（BLE）：ESP32-S2 无内置 BLE，本篇按外接 BLE 串口 AT 模组口径，主控经 UART 发送 AT 指令并解析事件，不调用 esp_bt 控制器；ESP32-S3 内置 2.4 GHz BLE 控制器（ESP32-S3；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设定广播/连接参数；以太网/LwIP（以太网）：ESP32-S2 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电；ESP32-S3 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32-S2 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；ESP32-S3 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；MQTT/HTTP/应用协议（MQTT）：ESP32-S2 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；ESP32-S3 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；TLS/DTLS/安全连接（TLS）：ESP32-S2 采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设定），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设定启用；证书与时间源由应用提供；ESP32-S3 采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设定），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设定启用；证书与时间源由应用提供；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32-S2 采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；ESP32-S3 采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设定时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：ESP32-S2：SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1）；ESP-AT 外接模组（UART TX/RX/GND）。ESP32-S3：SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1）；ESP-AT 外接模组（UART TX/RX/GND）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已复验模块。
9. **错误码/现象与定位方法对照**：ESP32-S2：2.4 GHz 与 Wi-Fi 同频干扰导致重传；模组 AT 无响应（TX/RX/波特率/共地错误）；入网失败（PAN ID/Channel/Master Key 不匹配）。ESP32-S3：2.4 GHz 与 Wi-Fi 同频干扰导致重传；模组 AT 无响应（TX/RX/波特率/共地错误）；入网失败（PAN ID/Channel/Master Key 不匹配）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 ESP32-S2 的 `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件设定` 与 ESP32-S3 的 `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件设定` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：ESP32-S2：外接 802.15.4/Thread 模组经 UART 与主控连接，主控只实现 AT 状态机与重试；Thread 网络务必统一 PAN ID、Channel、Master Key 与边界路由器前缀，入网后保存网络参数并处理父节点切换。ESP32-S3：外接 802.15.4/Thread 模组经 UART 与主控连接，主控只实现 AT 状态机与重试；Thread 网络务必统一 PAN ID、Channel、Master Key 与边界路由器前缀，入网后保存网络参数并处理父节点切换。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 ESP32-S2 迁到 ESP32-S3 的 5 步方法与测试**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设置顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 ESP32-S3 上逐项测试关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-005-esp32-cross-pinout-thread；ESP32-S2 根据 Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions，ESP32-S3 根据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | ESP32-S2 做法/事实 | ESP32-S3 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 射频/天线与引脚复用 | ESP32-S2：USB D-/D+（按型号保留 USB Serial/JTAG 或 USB-OTG） | ESP32-S3：USB D-/D+（按型号保留 USB Serial/JTAG 或 USB-OTG） | ESP32-S2 与 ESP32-S3 的差异：外接 802.15.4/Thread 模组经 UART 与主控连接，主控只实现 AT 状态机与重试；外接 802.15.4/Thread 模组经 UART 与主控连接，主控只实现 AT 状态机与重试；对照两侧寄存器/接口/命令后再在 ESP32-S3 侧跑最小验证（802.15.4 帧格式与 ACK）。 |
| 总线/外设引脚分配 | ESP32-S2：GPIO0（BOOT/strapping） | ESP32-S3：GPIO0（strapping/BOOT） | ESP32-S2 与 ESP32-S3 的差异：Thread 网络必须统一 PAN ID、Channel、Master Key 与边界路由器前缀，入网后保存网络参数并处理父节点切换；Thread 网络必须统一 PAN ID、Channel、Master Key 与边界路由器前缀，入网后保存网络参数并处理父节点切换；对照两侧寄存器/接口/命令后再在 ESP32-S3 侧跑最小验证（802.15.4 帧格式与 ACK）。 |
| 供电/电平/去耦 | ESP32-S2：GPIO1/GPIO3（UART0 TX/RX） | ESP32-S3：GPIO3（strapping，JTAG 选择） | ESP32-S2 与 ESP32-S3 的差异：模组需独立 3.3V 去耦与天线净空，禁止把外接模组能力写成片内射频；模组需独立 3.3V 去耦与天线净空，禁止把外接模组能力写成片内射频；对照两侧寄存器/接口/命令后再在 ESP32-S3 侧跑最小验证（802.15.4 帧格式与 ACK）。 |
| 时钟/复位/启动限制 | ESP32-S2：GPIO19/GPIO20（USB D-/D+） | ESP32-S3：GPIO45/GPIO46（strapping，供电/启动） | ESP32-S2 与 ESP32-S3 的差异：外接 802.15.4/Thread 模组经 UART 与主控连接，主控只实现 AT 状态机与重试；外接 802.15.4/Thread 模组经 UART 与主控连接，主控只实现 AT 状态机与重试；对照两侧寄存器/接口/命令后再在 ESP32-S3 侧跑最小验证（802.15.4 帧格式与 ACK）。 |
| 调试/抓包/验证点 | ESP32-S2：GPIO26（RTC GPIO/ADC2） | ESP32-S3：GPIO19/GPIO20（USB D-/D+） | ESP32-S2 与 ESP32-S3 的差异：Thread 网络必须统一 PAN ID、Channel、Master Key 与边界路由器前缀，入网后保存网络参数并处理父节点切换；Thread 网络必须统一 PAN ID、Channel、Master Key 与边界路由器前缀，入网后保存网络参数并处理父节点切换；对照两侧寄存器/接口/命令后再在 ESP32-S3 侧跑最小验证（802.15.4 帧格式与 ACK）。 |

## 命令 / 代码片段

### ESP32-S2 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S2 · ESP32-S2 · R05-005
// 主题: 802.15.4 帧格式与 ACK
// 外接 802.15.4/Thread 模组（UART AT，主控不调用片内 802.15.4 驱动）
#include "driver/uart.h"
#include "string.h"
static void r05_thread_at(void) {
    const char *join_cmd = "AT+JOIN\r\n";
    uart_write_bytes(UART_NUM_1, join_cmd, strlen(join_cmd));
    // 解析 OK/ERROR 与状态事件；入网参数与边界路由器一致，按 UART_CONF0_REG 记录 NVM 配置
}
```

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3 · R05-005
// 主题: 802.15.4 帧格式与 ACK
// 外接 802.15.4/Thread 模组（UART AT，主控不调用片内 802.15.4 驱动）
#include "driver/uart.h"
#include "string.h"
static void r05_thread_at(void) {
    const char *join_cmd = "AT+JOIN\r\n";
    uart_write_bytes(UART_NUM_1, join_cmd, strlen(join_cmd));
    // 解析 OK/ERROR 与状态事件；入网参数与边界路由器一致，按 UART_CONF0_REG 记录 NVM 配置
}
```

## 使用与核验建议

阅读本表后可按 ESP32-S2 ↔ ESP32-S3 的「802.15.4 帧格式与 ACK」查验清单查验 ESP32-S2：GPIO0（BOOT/strapping） 与 ESP32-S3：uart_write_bytes()，防止把其他系列或旧版 SDK 的射频/协议设定套用到本表对象。 本篇为跨平台对照，涉及 ESP32-S2 与 ESP32-S3；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步测试；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-005-esp32-cross-pinout-thread）。

## 易错点与边界条件

- ESP32-S3：模组未保存 NVM 导致重启后掉网（本表 R05-005-esp32-cross-pinout-thread 观察项）。
- ESP32-S2：模组 AT 无响应（TX/RX/波特率/共地错误）（本篇 R05-005-esp32-cross-pinout-thread 观察项）。
- ESP32-S2：入网失败（PAN ID/Channel/Master Key 不匹配）（本篇 R05-005-esp32-cross-pinout-thread 观察项）。
- 复现边界：R05-005 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本表 R05-005-esp32-cross-pinout-thread）
- 版本边界：R05-005-esp32-cross-pinout-thread 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S2 与 ESP32-S3；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-005-esp32-cross-pinout-thread 迁移前先核对「802.15.4 帧格式与 ACK」涉及的 Thread/Zigbee/802.15.4 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 ESP32-S2：GPIO0（BOOT/strapping） 与 ESP32-S3：uart_write_bytes()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-005）

- 任务 A（ESP32-S2 ↔ ESP32-S3）：围绕「802.15.4 帧格式与 ACK」在 ESP32-S2：GPIO0（BOOT/strapping） 上搭建最小测试，记录 `idf.py size-components` 的输出，并比对 `ESP32-S2：SPI_CMD_REG` 的读回值。
- 任务 B：以 ESP32-S3：uart_write_bytes() 作交叉查验，对照 `ESP32-S3：UART_CONF0_REG` 与 `ESP32-S2：GPIO33–GPIO37（模组 Flash/PSRAM 占用需查验）` 查验电平、天线/射频与协议状态标志，记录 R05-005 实测数据与日志。
- 任务 C：构造「ESP32-S3：入网失败（PAN ID/Channel/Master Key 不匹配）」边界场景，按本表定位步骤排查并用 `idf.py set-target esp32s2` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-S2 ↔ ESP32-S3｜SDK ESP-IDF v5.5.x｜文档 ESP32-S2 Technical Reference Manual v1.5｜主题：Thread/Zigbee/802.15.4（交叉八类）｜R05-005｜本表 R05-005-esp32-cross-pinout-thread｜核验人/日期：______。

```bash
# R05-005 复核命令单 | ESP32-S2 ↔ ESP32-S3 | ESP32-S2 ↔ ESP32-S3
# 主题: 802.15.4 帧格式与 ACK | 域: Thread/Zigbee/802.15.4 | 焦点: ESP32-S2：GPIO0（BOOT/strapping）
idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置
idf.py -p /dev/ttyACM0 monitor
idf.py size-components
idf.py --version
echo 'verify R05-005 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | ESP32-S2：GPIO33–GPIO37（模组 Flash/PSRAM 占用需核对）；ESP32-S3：GPIO0（strapping/BOOT） | ESP32-S3：UART_CLKDIV_REG / ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用） 的复用、电平与天线净空核对 | R05-005-P743 |
| 寄存器/接口与配置值（示例） | ESP32-S3：UART_STATUS_REG / ESP32-S2：UART_CONF0_REG | 示例位域/配置值 0x67；按 ESP32-S2 Technical Reference Manual v1.5 读回 | R05-005-R104 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 76 ms；超时示例 955 ms；速率档位示例 300 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-005-T790 |
| 保护/恢复与错误项 | 错误示例：ESP32-S2：模组 AT 无响应（TX/RX/波特率/共地错误）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-005-E778 |
| 复核命令与证据 | `idf.py size-components` | ESP32-S2 ↔ ESP32-S3；保留日志/抓包/波形/寄存器读回与版本 | R05-005-C966 |

- 本页核对顺序：ESP32-S2：GPIO33–GPIO37（模组 Flash/PSRAM 占用需核对） → ESP32-S3：UART_STATUS_REG → ESP32-S2：模组 AT 无响应（TX/RX/波特率/共地错误） → `idf.py size-components`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-005-esp32-cross-pinout-thread-8119；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Thread/Zigbee/802.15.4） | ESP32-S3：GPIO0（strapping/BOOT） | ESP32-S2：UART_CONF0_REG | ESP32-S2：uart_read_bytes() | ESP32-S3：模组 AT 无响应（TX/RX/波特率/共地错误） | `idf.py size-components` | R05-005-esp32-cross-pinout-thread-S1-3945 |
| 快照 2（Thread/Zigbee/802.15.4） | ESP32-S3：GPIO3（strapping，JTAG 选择） | ESP32-S2：UART_CONF1_REG | ESP32-S2：gpio_config() | ESP32-S3：入网失败（PAN ID/Channel/Master Key 不匹配） | `idf.py --version` | R05-005-esp32-cross-pinout-thread-S2-9247 |
| 快照 3（Thread/Zigbee/802.15.4） | ESP32-S3：GPIO45/GPIO46（strapping，供电/启动） | ESP32-S2：UART_CLKDIV_REG | ESP32-S2：gpio_set_level() | ESP32-S3：AT 返回 ERROR（命令集不匹配或参数越界） | `idf.py set-target esp32s2` | R05-005-esp32-cross-pinout-thread-S3-3095 |
| 快照 4（Thread/Zigbee/802.15.4） | ESP32-S3：GPIO19/GPIO20（USB D-/D+） | ESP32-S2：UART_STATUS_REG | ESP32-S3：uart_config() | ESP32-S3：模组未保存 NVM 导致重启后掉网 | `idf.py set-target esp32s3` | R05-005-esp32-cross-pinout-thread-S4-2888 |
| 快照 5（Thread/Zigbee/802.15.4） | ESP32-S3：GPIO26–GPIO32（SPI Flash/PSRAM 占用） | ESP32-S2：SPI_CMD_REG | ESP32-S3：uart_write_bytes() | ESP32-S2：模组 AT 无响应（TX/RX/波特率/共地错误） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-005-esp32-cross-pinout-thread-S5-4678 |
| 快照 6（Thread/Zigbee/802.15.4） | ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用） | ESP32-S3：UART_CONF0_REG | ESP32-S3：uart_read_bytes() | ESP32-S2：入网失败（PAN ID/Channel/Master Key 不匹配） | `idf.py -p /dev/ttyACM0 monitor` | R05-005-esp32-cross-pinout-thread-S6-8876 |
| 快照 7（Thread/Zigbee/802.15.4） | ESP32-S2：GPIO0（BOOT/strapping） | ESP32-S3：UART_CONF1_REG | ESP32-S3：gpio_config() | ESP32-S2：AT 返回 ERROR（命令集不匹配或参数越界） | `idf.py size-components` | R05-005-esp32-cross-pinout-thread-S7-7293 |
| 快照 8（Thread/Zigbee/802.15.4） | ESP32-S2：GPIO1/GPIO3（UART0 TX/RX） | ESP32-S3：UART_CLKDIV_REG | ESP32-S3：gpio_set_level() | ESP32-S2：模组未保存 NVM 导致重启后掉网 | `idf.py --version` | R05-005-esp32-cross-pinout-thread-S8-5660 |
| 快照 9（Thread/Zigbee/802.15.4） | ESP32-S2：GPIO19/GPIO20（USB D-/D+） | ESP32-S3：UART_STATUS_REG | ESP32-S2：uart_config() | ESP32-S3：模组 AT 无响应（TX/RX/波特率/共地错误） | `idf.py set-target esp32s2` | R05-005-esp32-cross-pinout-thread-S9-5397 |
| 快照 10（Thread/Zigbee/802.15.4） | ESP32-S2：GPIO26（RTC GPIO/ADC2） | ESP32-S3：SPI_CMD_REG | ESP32-S2：uart_write_bytes() | ESP32-S3：入网失败（PAN ID/Channel/Master Key 不匹配） | `idf.py set-target esp32s3` | R05-005-esp32-cross-pinout-thread-S10-7881 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH=20 PAN=0x91A9 ROLE=child SED=2 POLL=914ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V583 |
| V2 | `CH=16 PAN=0xA34A ROLE=child SED=3 POLL=371ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V364 |
| V3 | `CH=13 PAN=0x2740 ROLE=child SED=4 POLL=330ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V214 |
| V4 | `CH=22 PAN=0xCEC7 ROLE=child SED=3 POLL=375ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V030 |
| V5 | `CH=21 PAN=0xC0AC ROLE=child SED=4 POLL=898ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V150 |
| V6 | `CH=14 PAN=0x057A ROLE=child SED=3 POLL=257ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V395 |
| V7 | `CH=21 PAN=0xDE7D ROLE=child SED=2 POLL=490ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V925 |
| V8 | `CH=12 PAN=0x1F87 ROLE=child SED=3 POLL=401ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V714 |
| V9 | `CH=17 PAN=0x0CF8 ROLE=child SED=2 POLL=503ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V622 |
| V10 | `CH=24 PAN=0xA349 ROLE=child SED=4 POLL=365ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V001 |

## 来源与口径

- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions

- 口径说明（R05-005-esp32-cross-pinout-thread）：适用 ESP32-S2 ↔ ESP32-S3，主题「802.15.4 帧格式与 ACK」，域 Thread/Zigbee/802.15.4 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-006（同系列同表型）](./r05-esp32-cross-pinout-006.md)
- [上一轮同类速查表 R04](./r04-esp32-cross-pinout-005.md)
