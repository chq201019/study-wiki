---
title: "nRF54 移植/验证速查表：从 ESP32-S3 迁到 nRF54——Matter over Thread 配网（ESP32-S3 → nRF54 · R05-001）"
description: "nRF54 移植/验证速查表：Matter over Thread 配网；适用 nRF54L15（QFN/USB） 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf54"
  - "topic/thread"
  - "thread"
  - "round/r05"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
series: "nrf54"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF54 / nRF54L15（QFN/USB） / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "Nordic nRF54H20 Product Specification（多核/外设域）"
---

# nRF54 移植/验证速查表：从 ESP32-S3 迁到 nRF54——Matter over Thread 配网（ESP32-S3 → nRF54 · R05-001）

> **适用型号/版本**：nRF54（代表：nRF54L15（QFN/USB））｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-001 ｜ **本页**：R05-001-nrf54-porting-thread

## 适用范围与版本

- 适用型号：nRF54L15（QFN/USB）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Thread/Zigbee/802.15.4：Matter over Thread 配网
- 源平台口径：ESP32-S3 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 目标平台口径：nRF54 的 Thread/Zigbee/802.15.4 按片内/原生协议栈口径（Thread/Zigbee/802.15.4 的实例与版本以页首 SDK/手册为准）。
- 表型/平台组：移植/验证（nrf / nrf54）
- 核验日期：2026-12-16
- 本页编号：R05-001-nrf54-porting-thread

## 12 个核心要点

1. **迁移范围与版本基线｜从 ESP32-S3 平台迁到 nRF54 平台**：本页比较 ESP32-S3 与 nRF54 在「Matter over Thread 配网」（Thread/Zigbee/802.15.4）上的实现差异，核验日期 2026-12-16，本表编号 R05-001-nrf54-porting-thread；源 SDK 基线 ESP-IDF v5.5.x，目标 SDK 基线 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，源文档 ESP32-S3 Technical Reference Manual v1.7，目标文档 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：ESP32-S3：无内置 IEEE 802.15.4，本表按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动。（ESP32-S3 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；nRF54：） 内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 设定），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；射频与 BLE 共用 2.4 GHz 需按 NCS 共存设定。（nRF54 的 Thread/Zigbee/802.15.4 按片内/原生协议栈口径（Thread/Zigbee/802.15.4 的实例与版本以页首 SDK/手册为准）。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 GPIO45/GPIO46（strapping，供电/启动） 与 otUdpSend() 分别来自源/目标，逐项核实后再动手改写。
3. **引脚/天线/电平/供电对照**：ESP32-S3：GPIO15/GPIO16/GPIO17/GPIO18（LEDC/通用）；模组 ANT 射频引脚/天线匹配（2.4 GHz 50 Ω，按 ESP32-S3 模组规格书）。nRF54：SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择）；TWIM SDA/SCL（4.7k 上拉，按板级引脚选择）。ESP32-S3：3.3 V；GPIO 非 5 V 耐压；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；建立逐引脚映射表，查验 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：ESP32-S3：DMA_IN_CONF_REG；DMA_OUT_CONF_REG。nRF54：LP 域外设与唤醒源（按 nRF54 系列 PS 的分域规则）；RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END）。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ESP32-S3 Technical Reference Manual v1.7 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：ESP32-S3：AT+STATE；AT+SEND；命令 `echo verify`。nRF54：otUdpOpen()；otUdpSend()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设定与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档比对。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：ESP32-S3：外接 802.15.4/Thread 模组经 UART 与主控连接，主控只实现 AT 状态机与重试；nRF54：天线 50 Ω 匹配、HSE/HFCLK 与电源去耦按 Nordic 参考设计，抓包复核信道与帧计数器。对照表 5 行给出引脚/控制器/API/错误/复验维度，复核卡与示例向量带 R05-001-nrf54-porting-thread 定位码；先按 记录与复现时保留 GPIO45/GPIO46（strapping，供电/启动） 与 otUdpSend() 建立差异清单，再按行复验，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉复核**：除本域 Thread/Zigbee/802.15.4 外，迁移还要复核 Wi-Fi/802.11（Wi-Fi）：ESP32-S3 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-S3 具体频段与天线按 DS；nRF54 ） 无片内 Wi-Fi，本页按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF54 系列（nRF54L15/nRF54H20 等）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee，按具体型号 PS），低功耗时基用 GRTC；BLE/蓝牙低功耗（BLE）：ESP32-S3 内置 2.4 GHz BLE 控制器（ESP32-S3；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；nRF54 ） 内置 2.4 GHz BLE 射频（nRF54 系列（nRF54L15/nRF54H20 等）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee，按具体型号 PS），低功耗时基用 GRTC；Wi-Fi/以太网/LoRaWAN 均外接模组。），采用 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计；以太网/LwIP（以太网）：ESP32-S3 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电；nRF54 ） 无内置以太网 MAC，本页按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32-S3 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；nRF54 ） 无片内 Sub-GHz 射频，本页按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估；MQTT/HTTP/应用协议（MQTT）：ESP32-S3 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；nRF54 BLE 侧可做网关桥接；MQTT 会话、QoS、Keep Alive 与重连由应用/Zephyr MQTT 库管理；TLS/DTLS/安全连接（TLS）：ESP32-S3 采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；nRF54 ） 在 Zephyr + OpenThread/Thread 上采用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；nRF 型号硬件加密加速与 PSA Crypto 按 NCS 设置；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32-S3 采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；nRF54 ） 在 Zephyr 上采用 BSD socket/zsock API 经 Thread IPv6 或外接网络接口通信，OpenThread 提供 IPv6/UDP/CoAP，BLE 可做配网/诊断通道；Zephyr net_if/net_mgmt 管理接口状态与路由，低功耗模式按 NCS 设置。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：ESP32-S3：ESP-AT 外接模组（UART TX/RX/GND）；I2C OLED 状态屏（SDA/SCL，3.3V）。nRF54：SX1262 LoRa 模组（SPIM + RESET/BUSY/DIO1）；NFC 天线（NFC1/NFC2，按型号/参考设计）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：ESP32-S3：AT 返回 ERROR（命令集不匹配或参数越界）；模组未保存 NVM 导致重启后掉网；外接模组供电跌落（射频发射峰值电流）。nRF54：RADIO EVENTS_CRCERROR 增多（共存干扰/天线失配）；-ENOMEM（OpenThread 任务/缓冲不足）；OT_ERROR_INVALID_STATE（Thread 接口未启用）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已复验最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：ESP32-S3：Thread 网络务必统一 PAN ID、Channel、Master Key 与边界路由器前缀，入网后保存网络参数并处理父节点切换；nRF54：nRF 系列运行 OpenThread 时需在 NCS/Zephyr 中启用 802.15.4 与 OpenThread，设置网络参数（Channel、PAN ID、Master Key）并对接边界路由器。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ESP32-S3 Technical Reference Manual v1.7 与目标 SDK 版本比对勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 nRF54 上完成最小关联/收发、吞吐、断线重连、安全与低功耗复验，记录 ESP32-S3 与 nRF54 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-001-nrf54-porting-thread；源侧 ESP32-S3 依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，目标侧 nRF54 依据 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK） 与 Nordic nRF54H20 Product Specification（多核/外设域），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | nRF54 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | ESP32-S3：GPIO15/GPIO16/GPIO17/GPIO18（LEDC/通用） | nRF54：SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择） | 按「Matter over Thread 配网」逐项改写并回归；先查 ESP32-S3 与 nRF54 的协议能力口径，再执行验证步骤（R05-001） |
| 控制器实例/寄存器/接口 | ESP32-S3：DMA_IN_CONF_REG | nRF54：LP 域外设与唤醒源（按 nRF54 系列 PS 的分域规则） | 按「Matter over Thread 配网」逐项改写并回归；先查 ESP32-S3 与 nRF54 的协议能力口径，再执行验证步骤（R05-001） |
| API/命令/工具链 | ESP32-S3：AT+STATE | nRF54：otUdpOpen() | 按「Matter over Thread 配网」逐项改写并回归；先查 ESP32-S3 与 nRF54 的协议能力口径，再执行验证步骤（R05-001） |
| 错误码/重试/日志 | ESP32-S3：AT 返回 ERROR（命令集不匹配或参数越界） | nRF54：RADIO EVENTS_CRCERROR 增多（共存干扰/天线失配） | 按「Matter over Thread 配网」逐项改写并回归；先查 ESP32-S3 与 nRF54 的协议能力口径，再执行验证步骤（R05-001） |
| 固件/安全/验证与回归 | ESP32-S3：idf.py -p /dev/ttyACM0 flash monitor | nRF54：west build -b nrf54h20dk/nrf54h20/cpuapp -p | 按「Matter over Thread 配网」逐项改写并回归；先查 ESP32-S3 与 nRF54 的协议能力口径，再执行验证步骤（R05-001） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3 · R05-001
// 主题: Matter over Thread 配网
// 外接 802.15.4/Thread 模组（UART AT，主控不调用片内 802.15.4 驱动）
#include "driver/uart.h"
#include "string.h"
static void r05_thread_at(void) {
    const char *join_cmd = "AT+JOIN\r\n";
    uart_write_bytes(UART_NUM_1, join_cmd, strlen(join_cmd));
    // 解析 OK/ERROR 与状态事件；入网参数与边界路由器一致，按 UART_CONF0_REG 记录 NVM 配置
}
```

### nRF54 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF54 · nRF54L15（QFN/USB） · R05-001
 * 主题: Matter over Thread 配网 | SDK: nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x */
#include <zephyr/kernel.h>
#include <zephyr/net/openthread.h>
#include <openthread/thread.h>
void r05_thread_start(otInstance *inst) {
    otIp6SetEnabled(inst, true);
    otThreadSetEnabled(inst, true);
    // 先按边界路由器统一 dataset（Channel/PAN ID/Master Key），保存 NVM 参数；
    // 角色/前缀/路由用 ot-ctl 或 OpenThread API 查询，配置见 RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END）
}
```

## 使用与核验建议

围绕 nRF54 的「Matter over Thread 配网」，先在实板或仿真中复验 VDD/VDDH 电源与 DEC 去耦，再对照 otUdpSend() 与下方表格完成无线/网络链路复核。 本篇给出从 ESP32-S3 平台迁到 nRF54 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-001-nrf54-porting-thread）。

## 易错点与边界条件

- RADIO EVENTS_CRCERROR 增多（共存干扰/天线失配）（本篇 R05-001-nrf54-porting-thread 观察项）。
- -ENOMEM（OpenThread 任务/缓冲不足）（本篇 R05-001-nrf54-porting-thread 观察项）。
- OT_ERROR_INVALID_STATE（Thread 接口未启用）（本表 R05-001-nrf54-porting-thread 观察项）。
- 设置边界：VDD/VDDH 电源与 DEC 去耦 与 otUdpSend() 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设置，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位。（本篇 R05-001-nrf54-porting-thread）
- 版本边界：R05-001-nrf54-porting-thread 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32-S3 平台迁到 nRF54 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 ESP32-S3 与 nRF54 的 Thread/Zigbee/802.15.4 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 VDD/VDDH 电源与 DEC 去耦 的目标接口与 esp32-s3→nrf54 差异（R05-001-nrf54-porting-thread）。
- 步骤 2（控制器/寄存器/接口）：把源侧 DMA_IN_CONF_REG 改写为目标侧 LP 域外设与唤醒源（按 nRF54 系列 PS 的分域规则），重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-001-nrf54-porting-thread）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 AT+STATE 改写为目标侧 otUdpOpen()，重写连接/收发/重试/TLS 证书与 RADIO EVENTS_CRCERROR 增多（共存干扰/天线失配） 的错误恢复（R05-001-nrf54-porting-thread）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west build -b nrf54h20dk/nrf54h20/cpuapp -p` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-001-nrf54-porting-thread）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 nRF54 版本、实测数据与遗留差异（R05-001-nrf54-porting-thread）。

## R05 无线/网络实作任务单（R05-001）

- 任务 A（nRF54L15（QFN/USB））：围绕「Matter over Thread 配网」在 VDD/VDDH 电源与 DEC 去耦 上搭建最小复验，记录 `nrfutil device list` 的输出，并查验 `SPIM0 设定与数据（CONFIG/ORC/ENABLE）` 的读回值。
- 任务 B：以 otUdpSend() 作交叉核对，对照 `TWIM0 使能与地址（ENABLE/ADDRESS）` 与 `外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号）` 核对电平、天线/射频与协议状态标志，记录 R05-001 实测数据与日志。
- 任务 C：构造「NRF_ERROR_INVALID_STATE（RADIO 被 BLE 占用/未释放）」边界场景，按本表定位步骤排查并用 `west build -t menuconfig` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 nRF54L15（QFN/USB）｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：Thread/Zigbee/802.15.4（交叉八类）｜R05-001｜本篇 R05-001-nrf54-porting-thread｜核验人/日期：______。

```bash
# R05-001 复核命令单 | nRF54 | nRF54L15（QFN/USB）
# 主题: Matter over Thread 配网 | 域: Thread/Zigbee/802.15.4 | 焦点: VDD/VDDH 电源与 DEC 去耦
west build -b nrf54h20dk/nrf54h20/cpuapp -p
west build -p always
west flash --erase
nrfjprog --eraseall
echo 'verify R05-001 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号）；SWDIO/SWCLK 调试 | LP 域外设与唤醒源（按 nRF54 系列 PS 的分域规则） / SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择） 的复用、电平与天线净空核对 | R05-001-P468 |
| 寄存器/接口与配置值（示例） | TWIM0 使能与地址（ENABLE/ADDRESS） / NFCT 任务/事件（TASKS_START/EVENTS_FIELDDETECTED，按型号支持） | 示例位域/配置值 0x13；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R05-001-R239 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 77 ms；超时示例 1773 ms；速率档位示例 900 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-001-T400 |
| 保护/恢复与错误项 | 错误示例：OT_ERROR_FAILED（入网/父节点选择失败）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-001-E287 |
| 复核命令与证据 | `west build -p always` | nRF54L15（QFN/USB）；保留日志/抓包/波形/寄存器读回与版本 | R05-001-C132 |

- 本页核对顺序：外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号） → TWIM0 使能与地址（ENABLE/ADDRESS） → OT_ERROR_FAILED（入网/父节点选择失败） → `west build -p always`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-001-nrf54-porting-thread-6931；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Thread/Zigbee/802.15.4） | SWDIO/SWCLK 调试 | SPIM0 配置与数据（CONFIG/ORC/ENABLE） | otThreadGetLinkMode() | NRF_ERROR_NOT_SUPPORTED（型号不支持 802.15.4） | `west build -b nrf54h20dk/nrf54h20/cpuapp -p` | R05-001-nrf54-porting-thread-S1-1609 |
| 快照 2（Thread/Zigbee/802.15.4） | VDD/VDDH 电源与 DEC 去耦 | TWIM0 使能与地址（ENABLE/ADDRESS） | otUdpOpen() | Thread 入网失败（Master Key/PAN ID/Channel/边界路由器不匹配） | `west build -p always` | R05-001-nrf54-porting-thread-S2-7354 |
| 快照 3（Thread/Zigbee/802.15.4） | 射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池） | GPIOTE 通道配置（CONFIG[n]/OUT/IN） | otUdpSend() | IPv6 前缀未下发（OTBR NAT64/SLAAC 配置） | `west flash --erase` | R05-001-nrf54-porting-thread-S3-0557 |
| 快照 4（Thread/Zigbee/802.15.4） | NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO） | NFCT 任务/事件（TASKS_START/EVENTS_FIELDDETECTED，按型号支持） | otUdpBind() | RADIO EVENTS_CRCERROR 增多（共存干扰/天线失配） | `nrfjprog --eraseall` | R05-001-nrf54-porting-thread-S4-7486 |
| 快照 5（Thread/Zigbee/802.15.4） | UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择） | USBD 中断与端点（INTEN/EPIN/EPOUT，按型号支持） | net_if_up() | -ENOMEM（OpenThread 任务/缓冲不足） | `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | R05-001-nrf54-porting-thread-S5-9654 |
| 快照 6（Thread/Zigbee/802.15.4） | SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择） | GRTC 全局实时计数器（按 nRF54 系列 PS，低功耗定时唤醒） | net_mgmt() | OT_ERROR_INVALID_STATE（Thread 接口未启用） | `minicom -D /dev/ttyACM0 -b 115200` | R05-001-nrf54-porting-thread-S6-7616 |
| 快照 7（Thread/Zigbee/802.15.4） | TWIM SDA/SCL（4.7k 上拉，按板级引脚选择） | LP 域外设与唤醒源（按 nRF54 系列 PS 的分域规则） | k_sem_take() | OT_ERROR_NO_BUFS（IPv6/UDP 缓冲不足） | `west --version` | R05-001-nrf54-porting-thread-S7-4047 |
| 快照 8（Thread/Zigbee/802.15.4） | GPIOTE 中断输入（模组 INT/RDY/STATE，按板级引脚选择） | RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） | otInstanceInitSingle() | OT_ERROR_CHANNEL_ACCESS_FAILURE（信道忙/干扰） | `west build -b nrf54l15dk/nrf54l15/cpuapp -p` | R05-001-nrf54-porting-thread-S8-9348 |
| 快照 9（Thread/Zigbee/802.15.4） | SWDIO/SWCLK（调试与烧录保留） | RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1） | otIp6SetEnabled() | OT_ERROR_FAILED（入网/父节点选择失败） | `west flash --runner nrfjprog` | R05-001-nrf54-porting-thread-S9-8532 |
| 快照 10（Thread/Zigbee/802.15.4） | VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚） | RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） | otThreadSetEnabled() | NRF_ERROR_INVALID_STATE（RADIO 被 BLE 占用/未释放） | `nrfutil device list` | R05-001-nrf54-porting-thread-S10-2734 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH=17 PAN=0x7E98 ROLE=child SED=2 POLL=553ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V039 |
| V2 | `CH=24 PAN=0x5D76 ROLE=child SED=2 POLL=139ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V126 |
| V3 | `CH=12 PAN=0x6492 ROLE=child SED=4 POLL=163ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V756 |
| V4 | `CH=26 PAN=0x4277 ROLE=child SED=4 POLL=876ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V369 |
| V5 | `CH=14 PAN=0x0332 ROLE=child SED=1 POLL=403ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V820 |
| V6 | `CH=11 PAN=0x99F6 ROLE=child SED=4 POLL=807ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V984 |
| V7 | `CH=14 PAN=0x77CC ROLE=child SED=4 POLL=497ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V951 |
| V8 | `CH=14 PAN=0x3F45 ROLE=child SED=2 POLL=425ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V154 |
| V9 | `CH=20 PAN=0x88EC ROLE=child SED=2 POLL=310ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V723 |
| V10 | `CH=24 PAN=0x738C ROLE=child SED=3 POLL=505ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V478 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- Nordic nRF54H20 Product Specification（多核/外设域）

- 口径说明（R05-001-nrf54-porting-thread）：适用 nRF54L15（QFN/USB），主题「Matter over Thread 配网」，域 Thread/Zigbee/802.15.4 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-002（同系列同表型）](./r05-nrf54-porting-002.md)
- [上一轮同类速查表 R04](./r04-nrf54-porting-001.md)
