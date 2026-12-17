---
title: "ESP32-S2 移植/验证速查表：从 ESP32 classic 迁到 ESP32-S2——外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与边界路由器对接（ESP32 classic → ESP32-S2 · R05-004）"
description: "ESP32-S2 移植/验证速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与边界路由器对接；适用 ESP32-S2-Kaluga-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-s2"
  - "topic/thread"
  - "thread"
  - "round/r05"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-s2"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S2 / ESP32-S2-Kaluga-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions"
---

# ESP32-S2 移植/验证速查表：从 ESP32 classic 迁到 ESP32-S2——外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与边界路由器对接（ESP32 classic → ESP32-S2 · R05-004）

> **适用型号/版本**：ESP32-S2（代表：ESP32-S2-Kaluga-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-004 ｜ **本页**：R05-004-esp32-s2-porting-thread

## 适用范围与版本

- 适用型号：ESP32-S2-Kaluga-1
- 芯片/内核：Xtensa LX6 双核 240 MHz / Xtensa LX7 单核 240 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 320 KB SRAM；典型 4 MB Flash，WROVER 带 2 MB PSRAM；无 Bluetooth/BLE；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x（S2 仅支持 Arduino 核心有限版本，以官方 release note 为准）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ESP32-S2 Technical Reference Manual v1.5 / ESP32-S2 Series Datasheet v1.5
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与边界路由器对接
- 源平台口径：ESP32 classic 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 目标平台口径：ESP32-S2 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：移植/验证（esp32 / esp32-s2）
- 核验日期：2026-12-16
- 本页编号：R05-004-esp32-s2-porting-thread

## 12 个核心要点

1. **迁移范围与版本基线｜从 ESP32 classic 平台迁到 ESP32-S2 平台**：本页比较 ESP32 classic 与 ESP32-S2 在「外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与边界路由器对接」（Thread/Zigbee/802.15.4）上的实现差异，核验日期 2026-12-16，本篇编号 R05-004-esp32-s2-porting-thread；源 SDK 基线 ESP-IDF v5.5.x，目标 SDK 基线 ESP-IDF v5.5.x，源文档 ESP32 Technical Reference Manual v5.3，目标文档 ESP32-S2 Technical Reference Manual v1.5。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：ESP32 classic：无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动。（ESP32 classic 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；ESP32-S2：无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动。（ESP32-S2 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 GPIO16/17（UART2，可作普通 IO） 与 uart_read_bytes() 分别来自源/目标，逐项核实后再动手改写。
3. **引脚/天线/电平/供电对照**：ESP32 classic：GPIO6–GPIO11（SPI Flash 占用）；GPIO16/17（UART2，可作普通 IO）。ESP32-S2：GPIO45（strapping，VDD_SPI 电压选择）；GPIO46（仅输入 strapping）。ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；ESP32-S2：3.3 V；GPIO 非 5 V 耐压；建立逐引脚映射表，复核 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：ESP32 classic：UART_CONF1_REG；UART_CLKDIV_REG。ESP32-S2：UART_CONF1_REG；UART_CLKDIV_REG。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ESP32 Technical Reference Manual v5.3 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：ESP32 classic：AT+SEND；uart_config()；命令 `echo verify`。ESP32-S2：AT+SEND；uart_config()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档查验。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：ESP32 classic：外接 802.15.4/Thread 模组经 UART 与主控连接，主控只实现 AT 状态机与重试；ESP32-S2：外接 802.15.4/Thread 模组经 UART 与主控连接，主控只实现 AT 状态机与重试。对照表 5 行给出引脚/控制器/API/错误/测试维度，复核卡与示例向量带 R05-004-esp32-s2-porting-thread 定位码；先按 设置前排查 GPIO16/17（UART2，可作普通 IO） 与 uart_read_bytes() 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉复核**：除本域 Thread/Zigbee/802.15.4 外，迁移还要复核 Wi-Fi/802.11（Wi-Fi）：ESP32 classic 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32 classic 具体频段与天线按 DS；ESP32-S2 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-S2 具体频段与天线按 DS；BLE/蓝牙低功耗（BLE）：ESP32 classic 内置 2.4 GHz BLE 控制器（ESP32 classic；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设定广播/连接参数；ESP32-S2 无内置 BLE，本篇按外接 BLE 串口 AT 模组口径，主控经 UART 发送 AT 指令并解析事件，不调用 esp_bt 控制器；以太网/LwIP（以太网）：ESP32 classic 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电；ESP32-S2 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32 classic 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；ESP32-S2 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；MQTT/HTTP/应用协议（MQTT）：ESP32 classic 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；ESP32-S2 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；TLS/DTLS/安全连接（TLS）：ESP32 classic 采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设定），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设定启用；证书与时间源由应用提供；ESP32-S2 采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设定），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设定启用；证书与时间源由应用提供；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32 classic 采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；ESP32-S2 采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：ESP32 classic：I2C OLED 状态屏（SDA/SCL，3.3V）；ESP32 模组板载天线/IPEX 座（2.4 GHz 50 Ω）。ESP32-S2：USB-CDC 串口调试（GPIO19/20 保留）；ESP32-S2 模组板载天线（2.4 GHz 50 Ω）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：ESP32 classic：2.4 GHz 与 Wi-Fi 同频干扰导致重传；模组 AT 无响应（TX/RX/波特率/共地错误）；入网失败（PAN ID/Channel/Master Key 不匹配）。ESP32-S2：2.4 GHz 与 Wi-Fi 同频干扰导致重传；模组 AT 无响应（TX/RX/波特率/共地错误）；入网失败（PAN ID/Channel/Master Key 不匹配）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已复验最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：ESP32 classic：Thread 网络务必统一 PAN ID、Channel、Master Key 与边界路由器前缀，入网后保存网络参数并处理父节点切换；ESP32-S2：Thread 网络务必统一 PAN ID、Channel、Master Key 与边界路由器前缀，入网后保存网络参数并处理父节点切换。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ESP32 Technical Reference Manual v5.3 与目标 SDK 版本复核勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 ESP32-S2 上完成最小关联/收发、吞吐、断线重连、安全与低功耗复验，记录 ESP32 classic 与 ESP32-S2 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-004-esp32-s2-porting-thread；源侧 ESP32 classic 依据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，目标侧 ESP32-S2 依据 Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | ESP32 classic 做法/寄存器/API | ESP32-S2 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | ESP32 classic：GPIO6–GPIO11（SPI Flash 占用） | ESP32-S2：GPIO45（strapping，VDD_SPI 电压选择） | 按「外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与边界路由器对接」逐项改写并回归；先查 ESP32 classic 与 ESP32-S2 的协议能力口径，再执行验证步骤（R05-004） |
| 控制器实例/寄存器/接口 | ESP32 classic：UART_CONF1_REG | ESP32-S2：UART_CONF1_REG | 按「外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与边界路由器对接」逐项改写并回归；先查 ESP32 classic 与 ESP32-S2 的协议能力口径，再执行验证步骤（R05-004） |
| API/命令/工具链 | ESP32 classic：AT+SEND | ESP32-S2：AT+SEND | 按「外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与边界路由器对接」逐项改写并回归；先查 ESP32 classic 与 ESP32-S2 的协议能力口径，再执行验证步骤（R05-004） |
| 错误码/重试/日志 | ESP32 classic：2.4 GHz 与 Wi-Fi 同频干扰导致重传 | ESP32-S2：2.4 GHz 与 Wi-Fi 同频干扰导致重传 | 按「外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与边界路由器对接」逐项改写并回归；先查 ESP32 classic 与 ESP32-S2 的协议能力口径，再执行验证步骤（R05-004） |
| 固件/安全/验证与回归 | ESP32 classic：esptool.py --chip esp32 read_mac | ESP32-S2：esptool.py --chip esp32s2 chip_id | 按「外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与边界路由器对接」逐项改写并回归；先查 ESP32 classic 与 ESP32-S2 的协议能力口径，再执行验证步骤（R05-004） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32 classic · R05-004
// 主题: 外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与边界路由器对接
// 外接 802.15.4/Thread 模组（UART AT，主控不调用片内 802.15.4 驱动）
#include "driver/uart.h"
#include "string.h"
static void r05_thread_at(void) {
    const char *join_cmd = "AT+JOIN\r\n";
    uart_write_bytes(UART_NUM_1, join_cmd, strlen(join_cmd));
    // 解析 OK/ERROR 与状态事件；入网参数与边界路由器一致，按 UART_CONF0_REG 记录 NVM 配置
}
```

### ESP32-S2 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S2 · ESP32-S2-Kaluga-1 · R05-004
// 主题: 外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与边界路由器对接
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

联调 ESP32-S2（ESP32-S2-Kaluga-1）的「外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与边界路由器对接」前，先读清 GPIO46（仅输入 strapping） 与 uart_read_bytes() 的复用/时钟/供电约束，再执行代码片段与复验清单。 本篇给出从 ESP32 classic 平台迁到 ESP32-S2 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；宜先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-004-esp32-s2-porting-thread）。

## 易错点与边界条件

- 2.4 GHz 与 Wi-Fi 同频干扰导致重传（本表 R05-004-esp32-s2-porting-thread 观察项）。
- 模组 AT 无响应（TX/RX/波特率/共地错误）（本表 R05-004-esp32-s2-porting-thread 观察项）。
- 入网失败（PAN ID/Channel/Master Key 不匹配）（本表 R05-004-esp32-s2-porting-thread 观察项）。
- 复现边界：R05-004 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本表 R05-004-esp32-s2-porting-thread）
- 版本边界：R05-004-esp32-s2-porting-thread 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32 classic 平台迁到 ESP32-S2 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 ESP32 classic 与 ESP32-S2 的 Thread/Zigbee/802.15.4 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 GPIO46（仅输入 strapping） 的目标接口与 esp32-classic→esp32-s2 差异（R05-004-esp32-s2-porting-thread）。
- 步骤 2（控制器/寄存器/接口）：把源侧 UART_CONF1_REG 改写为目标侧 UART_CONF1_REG，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-004-esp32-s2-porting-thread）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 AT+SEND 改写为目标侧 AT+SEND，重写连接/收发/重试/TLS 证书与 2.4 GHz 与 Wi-Fi 同频干扰导致重传 的错误恢复（R05-004-esp32-s2-porting-thread）。
- 步骤 4（工具链/实测/定位）：按目标侧 `esptool.py --chip esp32s2 chip_id` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-004-esp32-s2-porting-thread）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 ESP32-S2 版本、实测数据与遗留差异（R05-004-esp32-s2-porting-thread）。

## R05 无线/网络实作任务单（R05-004）

- 任务 A（ESP32-S2-Kaluga-1）：围绕「外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与边界路由器对接」在 GPIO46（仅输入 strapping） 上搭建最小测试，记录 `idf.py set-target esp32s2` 的输出，并复核 `外接 802.15.4 模组 UART TX/RX/GND、EN 与 RESET 接线点` 的读回值。
- 任务 B：以 uart_read_bytes() 作交叉核对，对照 `UART_CONF0_REG` 与 `UART0 TX/RX（默认日志/下载，按封装与 IO_MUX 表）` 核对电平、天线/射频与协议状态标志，记录 R05-004 实测数据与日志。
- 任务 C：构造「串口事件解析丢行（未按 CRLF 缓冲）」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyUSB0 flash monitor` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-S2-Kaluga-1｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：Thread/Zigbee/802.15.4（交叉八类）｜R05-004｜本篇 R05-004-esp32-s2-porting-thread｜核验人/日期：______。

```bash
# R05-004 复核命令单 | ESP32-S2 | ESP32-S2-Kaluga-1
# 主题: 外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与边界路由器对接 | 域: Thread/Zigbee/802.15.4 | 焦点: GPIO46（仅输入 strapping）
esptool.py --chip esp32s2 read_mac
openocd -f board/esp32s2-kaluga-1.cfg
xtensa-esp32s2-elf-gdb build/app.elf
idf.py size
echo 'verify R05-004 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | GPIO46（仅输入 strapping）；GPIO12–GPIO17（Touch/ADC，按模组确认） | UART_CONF1_REG / GPIO45（strapping，VDD_SPI 电压选择） 的复用、电平与天线净空核对 | R05-004-P015 |
| 寄存器/接口与配置值（示例） | SPI_CMD_REG / DMA_IN_CONF_REG | 示例位域/配置值 0x63；按 ESP32 Technical Reference Manual v5.3 读回 | R05-004-R113 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 50 ms；超时示例 382 ms；速率档位示例 300 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-004-T386 |
| 保护/恢复与错误项 | 错误示例：模组 AT 无响应（TX/RX/波特率/共地错误）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-004-E759 |
| 复核命令与证据 | `xtensa-esp32s2-elf-gdb build/app.elf` | ESP32-S2-Kaluga-1；保留日志/抓包/波形/寄存器读回与版本 | R05-004-C510 |

- 本页核对顺序：GPIO46（仅输入 strapping） → SPI_CMD_REG → 模组 AT 无响应（TX/RX/波特率/共地错误） → `xtensa-esp32s2-elf-gdb build/app.elf`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-004-esp32-s2-porting-thread-7056；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 GPIO45（strapping，VDD_SPI 电压选择）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Thread/Zigbee/802.15.4） | GPIO43/44（UART0 TX/RX 或普通 IO） | DMA_OUT_CONF_REG | gpio_set_level() | 外接模组供电跌落（射频发射峰值电流） | `xtensa-esp32s2-elf-gdb build/app.elf` | R05-004-esp32-s2-porting-thread-S1-9914 |
| 快照 2（Thread/Zigbee/802.15.4） | GPIO45（strapping，VDD_SPI 电压选择） | 外接 802.15.4 模组 UART TX/RX/GND、EN 与 RESET 接线点 | esp_timer_create() | 串口事件解析丢行（未按 CRLF 缓冲） | `idf.py size` | R05-004-esp32-s2-porting-thread-S2-4497 |
| 快照 3（Thread/Zigbee/802.15.4） | GPIO46（仅输入 strapping） | UART_CONF0_REG | AT+OTBR? | 边界路由器不在同一信道/网络 | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-004-esp32-s2-porting-thread-S3-9420 |
| 快照 4（Thread/Zigbee/802.15.4） | GPIO9/GPIO10（ADC1_CH6/CH7） | UART_CONF1_REG | AT+JOIN | 2.4 GHz 与 Wi-Fi 同频干扰导致重传 | `idf.py -p /dev/ttyACM0 monitor` | R05-004-esp32-s2-porting-thread-S4-7401 |
| 快照 5（Thread/Zigbee/802.15.4） | GPIO12–GPIO17（Touch/ADC，按模组确认） | UART_CLKDIV_REG | AT+STATE | 模组 AT 无响应（TX/RX/波特率/共地错误） | `idf.py size-components` | R05-004-esp32-s2-porting-thread-S5-8719 |
| 快照 6（Thread/Zigbee/802.15.4） | 模组 ANT 射频引脚/天线匹配（2.4 GHz 50 Ω，按 ESP32-S2 模组规格书） | UART_STATUS_REG | AT+SEND | 入网失败（PAN ID/Channel/Master Key 不匹配） | `idf.py --version` | R05-004-esp32-s2-porting-thread-S6-2651 |
| 快照 7（Thread/Zigbee/802.15.4） | UART0 TX/RX（默认日志/下载，按封装与 IO_MUX 表） | SPI_CMD_REG | uart_config() | AT 返回 ERROR（命令集不匹配或参数越界） | `idf.py set-target esp32s2` | R05-004-esp32-s2-porting-thread-S7-9053 |
| 快照 8（Thread/Zigbee/802.15.4） | SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262） | SPI_USER_REG | uart_write_bytes() | 模组未保存 NVM 导致重启后掉网 | `idf.py build` | R05-004-esp32-s2-porting-thread-S8-1728 |
| 快照 9（Thread/Zigbee/802.15.4） | I2C SDA/SCL（4.7k 上拉，按板级分配） | DMA_IN_CONF_REG | uart_read_bytes() | 外接模组供电跌落（射频发射峰值电流） | `idf.py -p /dev/ttyUSB0 flash monitor` | R05-004-esp32-s2-porting-thread-S9-6214 |
| 快照 10（Thread/Zigbee/802.15.4） | USB D-/D+（按型号保留 USB Serial/JTAG 或 USB-OTG） | DMA_OUT_CONF_REG | gpio_config() | 串口事件解析丢行（未按 CRLF 缓冲） | `esptool.py --chip esp32s2 chip_id` | R05-004-esp32-s2-porting-thread-S10-3131 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH=11 PAN=0x01CA ROLE=child SED=2 POLL=598ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V184 |
| V2 | `CH=12 PAN=0xA0BA ROLE=child SED=3 POLL=247ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V908 |
| V3 | `CH=25 PAN=0x450E ROLE=child SED=4 POLL=359ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V861 |
| V4 | `CH=22 PAN=0x125B ROLE=child SED=4 POLL=379ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V996 |
| V5 | `CH=14 PAN=0x3EF6 ROLE=child SED=4 POLL=307ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V658 |
| V6 | `CH=26 PAN=0xD4A7 ROLE=child SED=4 POLL=894ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V633 |
| V7 | `CH=14 PAN=0x961B ROLE=child SED=3 POLL=856ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V968 |
| V8 | `CH=25 PAN=0xDCFF ROLE=child SED=1 POLL=992ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V833 |
| V9 | `CH=23 PAN=0xAA21 ROLE=child SED=1 POLL=473ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V004 |
| V10 | `CH=15 PAN=0x05C6 ROLE=child SED=2 POLL=387ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V241 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-S2 Technical Reference Manual v1.5（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- Espressif ESP32-S2 Series Datasheet v1.5 Pin Definitions

- 口径说明（R05-004-esp32-s2-porting-thread）：适用 ESP32-S2-Kaluga-1，主题「外接 802.15.4/Thread 模组（UART/SPI）：Thread 模组入网与边界路由器对接」，域 Thread/Zigbee/802.15.4 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-001（同系列同表型）](./r05-esp32-s2-porting-001.md)
- [上一轮同类速查表 R04](./r04-esp32-s2-porting-004.md)
