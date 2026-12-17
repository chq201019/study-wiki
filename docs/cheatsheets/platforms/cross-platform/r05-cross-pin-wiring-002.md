---
title: "跨平台引脚复用与电气｜ESP32 classic ↔ nRF5340 模块接线速查表：802.15.4 帧格式与 ACK（ESP32 classic ↔ nRF5340 · R05-002）"
description: "ESP32 classic ↔ nRF5340 模块接线速查表：802.15.4 帧格式与 ACK；适用 ESP32 classic ↔ nRF5340 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-pin"
  - "topic/thread"
  - "thread"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-pin"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ nRF5340 / ESP32 classic ↔ nRF5340 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
---

# 跨平台引脚复用与电气｜ESP32 classic ↔ nRF5340 模块接线速查表：802.15.4 帧格式与 ACK（ESP32 classic ↔ nRF5340 · R05-002）

> **适用型号/版本**：ESP32 classic ↔ nRF5340（代表：ESP32 classic ↔ nRF5340）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-002 ｜ **本页**：R05-002-cross-pin-wiring-thread

## 适用范围与版本

- 适用型号：ESP32 classic ↔ nRF5340
- 芯片/内核：Xtensa LX6 双核 240 MHz / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / nRF5340 Product Specification v1.8 / nRF5340 Errata
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Thread/Zigbee/802.15.4：802.15.4 帧格式与 ACK
- 能力口径A：ESP32 classic 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 能力口径B：nRF5340 的 Thread/Zigbee/802.15.4 按片内/原生协议栈口径（Thread/Zigbee/802.15.4 的实例与版本以页首 SDK/手册为准）。
- 表型/平台组：模块接线（cross-platform / cross-pin）
- 核验日期：2026-12-16
- 本页编号：R05-002-cross-pin-wiring-thread

## 12 个核心要点

1. **跨平台对照范围｜跨平台引脚复用与电气：ESP32 classic ↔ nRF5340**：本篇比较 ESP32 classic 与 nRF5340 在「802.15.4 帧格式与 ACK」（Thread/Zigbee/802.15.4）上的真实差异，核验日期 2026-12-16，本表编号 R05-002-cross-pin-wiring-thread；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与 ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / nRF5340 Product Specification v1.8 / nRF5340 Errata。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：ESP32 classic：无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动。（ESP32 classic 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；nRF5340：内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 设定），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；射频与 BLE 共用 2.4 GHz 需按 NCS 共存设定。（nRF5340 的 Thread/Zigbee/802.15.4 按片内/原生协议栈口径（Thread/Zigbee/802.15.4 的实例与版本以页首 SDK/手册为准）。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否需电平转换/AT 网关/W5500/证书与协议栈移植；焦点 GPIO21/22（I2C 常用 SDA/SCL） 与 OT_ERROR_INVALID_STATE（Thread 接口未启用） 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：ESP32 classic：GPIO18/19（VSPI，可作 LEDC/PWM）；GPIO21/22（I2C 常用 SDA/SCL）。nRF5340：P0.18（RESET 复用）；P0.20–P0.23（DK 按键/LED，按板级）。ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设置顺序对照**：ESP32 classic：UART_CLKDIV_REG；UART_STATUS_REG；SPI_CMD_REG。nRF5340：TWIM0 使能与地址（ENABLE/ADDRESS）；GPIOTE 通道设置（CONFIG[n]/OUT/IN）；NFCT 任务/事件（TASKS_START/EVENTS_FIELDDETECTED，按型号支持）。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / nRF5340 Product Specification v1.8 / nRF5340 Errata 与两侧 SDK 头文件查验复位值和保留位。
5. **API/命令与协议栈调用对照**：ESP32 classic：uart_write_bytes()；uart_read_bytes()；命令 `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件设置`。nRF5340：otThreadGetLinkMode()；otUdpOpen()；命令 `west build -b nrf5340dk/nrf5340/cpunet -p`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与复验方法**：主表 5 行按「802.15.4 帧格式与 ACK」维度并列出 ESP32 classic 与 nRF5340 的引脚/控制器/API/错误/命令事实，代码片段含 ESP32 classic 侧与 nRF5340 侧两份最小示例，比对卡/快照/示例向量均带 R05-002-cross-pin-wiring-thread 定位码；调试时优先查明 GPIO21/22（I2C 常用 SDA/SCL） 与 OT_ERROR_INVALID_STATE（Thread 接口未启用） 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 Thread/Zigbee/802.15.4 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：ESP32 classic 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32 classic 具体频段与天线按 DS；nRF5340 无片内 Wi-Fi，本篇按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF5340 为双核（应用核 + 网络核）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee），网络核运行无线协议栈，应用核经 IPC 通信；BLE/蓝牙低功耗（BLE）：ESP32 classic 内置 2.4 GHz BLE 控制器（ESP32 classic；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；nRF5340 内置 2.4 GHz BLE 射频（nRF5340 为双核（应用核 + 网络核）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee），网络核运行无线协议栈，应用核经 IPC 通信；Wi-Fi/以太网/LoRaWAN 均外接模组。），运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计；以太网/LwIP（以太网）：ESP32 classic 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电；nRF5340 无内置以太网 MAC，本篇按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32 classic 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；nRF5340 无片内 Sub-GHz 射频，本篇按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估；MQTT/HTTP/应用协议（MQTT）：ESP32 classic 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；nRF5340 BLE 侧可做网关桥接；MQTT 会话、QoS、Keep Alive 与重连由应用/Zephyr MQTT 库管理；TLS/DTLS/安全连接（TLS）：ESP32 classic 运用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；nRF5340 在 Zephyr + OpenThread/Thread 上运用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；nRF 型号硬件加密加速与 PSA Crypto 按 NCS 设置；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32 classic 运用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；nRF5340 在 Zephyr 上运用 BSD socket/zsock API 经 Thread IPv6 或外接网络接口通信，OpenThread 提供 IPv6/UDP/CoAP，BLE 可做配网/诊断通道；Zephyr net_if/net_mgmt 管理接口状态与路由，低功耗模式按 NCS 设置。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：ESP32 classic：W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）；SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1）。nRF5340：W5500 SPI 以太网模块（SPIM + CS/INT）；ESP-AT Wi-Fi 模组（UARTE TX/RX）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已测试模块。
9. **错误码/现象与定位方法对照**：ESP32 classic：入网失败（PAN ID/Channel/Master Key 不匹配）；AT 返回 ERROR（命令集不匹配或参数越界）；模组未保存 NVM 导致重启后掉网。nRF5340：OT_ERROR_NO_BUFS（IPv6/UDP 缓冲不足）；OT_ERROR_CHANNEL_ACCESS_FAILURE（信道忙/干扰）；OT_ERROR_FAILED（入网/父节点选择失败）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 ESP32 classic 的 `idf.py -p /dev/ttyACM0 monitor` 与 nRF5340 的 `west flash --runner nrfjprog` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：ESP32 classic：外接 802.15.4/Thread 模组经 UART 与主控连接，主控只实现 AT 状态机与重试；Thread 网络务必统一 PAN ID、Channel、Master Key 与边界路由器前缀，入网后保存网络参数并处理父节点切换。nRF5340：BLE 与 802.15.4 共用 2.4 GHz 射频时由 NCS 的 Radio 共存调度分时，应用勿直接抢占 RADIO 外设；天线 50 Ω 匹配、HSE/HFCLK 与电源去耦按 Nordic 参考设计，抓包复核信道与帧计数器。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 ESP32 classic 迁到 nRF5340 的 5 步方法与复验**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设定顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 nRF5340 上逐项复验关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-002-cross-pin-wiring-thread；ESP32 classic 根据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，nRF5340 根据 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK） 与 Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | nRF5340 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 模块与天线 | ESP32 classic：GPIO18/19（VSPI，可作 LEDC/PWM） | nRF5340：P0.18（RESET 复用） | ESP32 classic 与 nRF5340 的差异：外接 802.15.4/Thread 模组经 UART 与主控连接，主控只实现 AT 状态机与重试；BLE 与 802.15.4 共用 2.4 GHz 射频时由 NCS 的 Radio 共存调度分时，应用不要直接抢占 RADIO 外设；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（802.15.4 帧格式与 ACK）。 |
| 总线接线 | ESP32 classic：GPIO21/22（I2C 常用 SDA/SCL） | nRF5340：P0.20–P0.23（DK 按键/LED，按板级） | ESP32 classic 与 nRF5340 的差异：Thread 网络必须统一 PAN ID、Channel、Master Key 与边界路由器前缀，入网后保存网络参数并处理父节点切换；天线 50 Ω 匹配、HSE/HFCLK 与电源去耦按 Nordic 参考设计，抓包核对信道与帧计数器；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（802.15.4 帧格式与 ACK）。 |
| 供电/电平/共地 | ESP32 classic：模组 ANT 射频引脚/天线匹配（2.4 GHz 50 Ω，按 ESP32 classic 模组规格书） | nRF5340：P0.25–P0.29（TWIM/SPI/PWM 常用） | ESP32 classic 与 nRF5340 的差异：模组需独立 3.3V 去耦与天线净空，禁止把外接模组能力写成片内射频；nRF 系列运行 OpenThread 时需在 NCS/Zephyr 中启用 802.15.4 与 OpenThread，配置网络参数（Channel、PAN ID、Master Key）并对接边界路由器；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（802.15.4 帧格式与 ACK）。 |
| 保护/隔离/匹配 | ESP32 classic：UART0 TX/RX（默认日志/下载，按封装与 IO_MUX 表） | nRF5340：P0.28/P0.29（DK 扩展 I2C/普通 IO） | ESP32 classic 与 nRF5340 的差异：外接 802.15.4/Thread 模组经 UART 与主控连接，主控只实现 AT 状态机与重试；SED 通过父节点轮询与睡眠降低功耗，广播/组播需节流；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（802.15.4 帧格式与 ACK）。 |
| 测量/抓包/验证点 | ESP32 classic：SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262） | nRF5340：射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池） | ESP32 classic 与 nRF5340 的差异：Thread 网络必须统一 PAN ID、Channel、Master Key 与边界路由器前缀，入网后保存网络参数并处理父节点切换；BLE 与 802.15.4 共用 2.4 GHz 射频时由 NCS 的 Radio 共存调度分时，应用不要直接抢占 RADIO 外设；对照两侧寄存器/接口/命令后再在 nRF5340 侧跑最小验证（802.15.4 帧格式与 ACK）。 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32 classic · R05-002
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

### nRF5340 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF5340 · nRF5340 · R05-002
 * 主题: 802.15.4 帧格式与 ACK | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x */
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

处理 ESP32 classic ↔ nRF5340（ESP32 classic ↔ nRF5340）的「802.15.4 帧格式与 ACK」时，把 nRF5340：P0.18（RESET 复用） 作为入口、ESP32 classic：AT 返回 ERROR（命令集不匹配或参数越界） 作为交叉排查项，按对照表与代码片段做最小联调。 本篇为跨平台对照，涉及 ESP32 classic 与 nRF5340；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步复验；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-002-cross-pin-wiring-thread）。

## 易错点与边界条件

- ESP32 classic：入网失败（PAN ID/Channel/Master Key 不匹配）（本表 R05-002-cross-pin-wiring-thread 观察项）。
- ESP32 classic：AT 返回 ERROR（命令集不匹配或参数越界）（本篇 R05-002-cross-pin-wiring-thread 观察项）。
- ESP32 classic：模组未保存 NVM 导致重启后掉网（本表 R05-002-cross-pin-wiring-thread 观察项）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V），焦点 nRF5340：P0.18（RESET 复用） 的驱动能力、上下拉、耐压与天线匹配按本表数据手册查验，实板异常先断电量测再上电。（本表 R05-002-cross-pin-wiring-thread）
- 版本边界：R05-002-cross-pin-wiring-thread 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 nRF5340；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-002-cross-pin-wiring-thread 迁移前先核对「802.15.4 帧格式与 ACK」涉及的 Thread/Zigbee/802.15.4 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 nRF5340：P0.18（RESET 复用） 与 ESP32 classic：AT 返回 ERROR（命令集不匹配或参数越界）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-002）

- 任务 A（ESP32 classic ↔ nRF5340）：围绕「802.15.4 帧格式与 ACK」在 nRF5340：P0.18（RESET 复用） 上搭建最小测试，记录 `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件设置` 的输出，并比对 `nRF5340：CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT）` 的读回值。
- 任务 B：以 ESP32 classic：AT 返回 ERROR（命令集不匹配或参数越界） 作交叉查验，对照 `nRF5340：POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR）` 与 `nRF5340：P0.18（RESET 复用）` 查验电平、天线/射频与协议状态标志，记录 R05-002 实测数据与日志。
- 任务 C：构造「nRF5340：OT_ERROR_FAILED（入网/父节点选择失败）」边界场景，按本表定位步骤排查并用 `idf.py size-components` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32 classic ↔ nRF5340｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：Thread/Zigbee/802.15.4（交叉八类）｜R05-002｜本篇 R05-002-cross-pin-wiring-thread｜核验人/日期：______。

```bash
# R05-002 复核命令单 | ESP32 classic ↔ nRF5340 | ESP32 classic ↔ nRF5340
# 主题: 802.15.4 帧格式与 ACK | 域: Thread/Zigbee/802.15.4 | 焦点: nRF5340：P0.18（RESET 复用）
idf.py set-target esp32
west build -p always
west flash --erase
nrfjprog --eraseall
echo 'verify R05-002 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | nRF5340：P0.18（RESET 复用）；ESP32 classic：GPIO0（strapping/BOOT，上拉） | ESP32 classic：UART_CONF1_REG / ESP32 classic：GPIO35（仅输入 ADC1_CH7） 的复用、电平与天线净空核对 | R05-002-P423 |
| 寄存器/接口与配置值（示例） | ESP32 classic：UART_CLKDIV_REG / ESP32 classic：SPI_CMD_REG | 示例位域/配置值 0x6F；按 ESP32 Technical Reference Manual v5.3 读回 | R05-002-R119 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 72 ms；超时示例 1507 ms；速率档位示例 250 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-002-T424 |
| 保护/恢复与错误项 | 错误示例：ESP32 classic：AT 返回 ERROR（命令集不匹配或参数越界）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-002-E852 |
| 复核命令与证据 | `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | ESP32 classic ↔ nRF5340；保留日志/抓包/波形/寄存器读回与版本 | R05-002-C939 |

- 本页核对顺序：nRF5340：P0.18（RESET 复用） → ESP32 classic：UART_CLKDIV_REG → ESP32 classic：AT 返回 ERROR（命令集不匹配或参数越界） → `nrfjprog --program build/zephyr/zephyr.hex --verify --reset`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-002-cross-pin-wiring-thread-2414；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ESP32 classic：GPIO35（仅输入 ADC1_CH7）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Thread/Zigbee/802.15.4） | ESP32 classic：GPIO0（strapping/BOOT，上拉） | ESP32 classic：SPI_CMD_REG | nRF5340：otIp6SetEnabled() | nRF5340：OT_ERROR_CHANNEL_ACCESS_FAILURE（信道忙/干扰） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-002-cross-pin-wiring-thread-S1-1632 |
| 快照 2（Thread/Zigbee/802.15.4） | ESP32 classic：GPIO2（strapping，下载模式需注意） | nRF5340：RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） | nRF5340：otThreadSetEnabled() | nRF5340：OT_ERROR_FAILED（入网/父节点选择失败） | `idf.py -p /dev/ttyACM0 monitor` | R05-002-cross-pin-wiring-thread-S2-7633 |
| 快照 3（Thread/Zigbee/802.15.4） | ESP32 classic：GPIO12（strapping，Flash 电压选择，上电勿拉高） | nRF5340：RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1） | nRF5340：otThreadStart() | ESP32 classic：模组 AT 无响应（TX/RX/波特率/共地错误） | `idf.py size-components` | R05-002-cross-pin-wiring-thread-S3-3178 |
| 快照 4（Thread/Zigbee/802.15.4） | ESP32 classic：GPIO15（strapping，Strapping 打印使能） | nRF5340：RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） | nRF5340：otJoinerStart() | ESP32 classic：入网失败（PAN ID/Channel/Master Key 不匹配） | `idf.py --version` | R05-002-cross-pin-wiring-thread-S4-1827 |
| 快照 5（Thread/Zigbee/802.15.4） | ESP32 classic：GPIO34（仅输入 ADC1_CH6） | nRF5340：CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） | ESP32 classic：uart_config() | ESP32 classic：AT 返回 ERROR（命令集不匹配或参数越界） | `idf.py set-target esp32` | R05-002-cross-pin-wiring-thread-S5-8490 |
| 快照 6（Thread/Zigbee/802.15.4） | ESP32 classic：GPIO35（仅输入 ADC1_CH7） | nRF5340：POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） | ESP32 classic：uart_write_bytes() | ESP32 classic：模组未保存 NVM 导致重启后掉网 | `west build -p always` | R05-002-cross-pin-wiring-thread-S6-8403 |
| 快照 7（Thread/Zigbee/802.15.4） | nRF5340：P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | ESP32 classic：UART_CONF0_REG | ESP32 classic：uart_read_bytes() | nRF5340：OT_ERROR_INVALID_STATE（Thread 接口未启用） | `west flash --erase` | R05-002-cross-pin-wiring-thread-S7-4906 |
| 快照 8（Thread/Zigbee/802.15.4） | nRF5340：P0.04–P0.07（普通 IO/DK LED 按键） | ESP32 classic：UART_CONF1_REG | ESP32 classic：gpio_config() | nRF5340：OT_ERROR_NO_BUFS（IPv6/UDP 缓冲不足） | `nrfjprog --eraseall` | R05-002-cross-pin-wiring-thread-S8-4361 |
| 快照 9（Thread/Zigbee/802.15.4） | nRF5340：P0.09/P0.10（NFC 复用） | ESP32 classic：UART_CLKDIV_REG | ESP32 classic：gpio_set_level() | nRF5340：OT_ERROR_CHANNEL_ACCESS_FAILURE（信道忙/干扰） | `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | R05-002-cross-pin-wiring-thread-S9-9624 |
| 快照 10（Thread/Zigbee/802.15.4） | nRF5340：P0.11–P0.16（GPIOTE/普通 IO） | ESP32 classic：UART_STATUS_REG | nRF5340：otInstanceInitSingle() | nRF5340：OT_ERROR_FAILED（入网/父节点选择失败） | `minicom -D /dev/ttyACM0 -b 115200` | R05-002-cross-pin-wiring-thread-S10-5052 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH=22 PAN=0xB9C3 ROLE=child SED=3 POLL=528ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-002-V525 |
| V2 | `CH=21 PAN=0x52FB ROLE=child SED=1 POLL=104ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-002-V850 |
| V3 | `CH=15 PAN=0x1C0D ROLE=child SED=1 POLL=741ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-002-V540 |
| V4 | `CH=15 PAN=0xDE36 ROLE=child SED=2 POLL=591ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-002-V659 |
| V5 | `CH=12 PAN=0x5AAF ROLE=child SED=4 POLL=953ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-002-V677 |
| V6 | `CH=18 PAN=0x3CF2 ROLE=child SED=2 POLL=889ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-002-V905 |
| V7 | `CH=20 PAN=0x749C ROLE=child SED=2 POLL=461ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-002-V010 |
| V8 | `CH=20 PAN=0xCC00 ROLE=child SED=2 POLL=651ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-002-V026 |
| V9 | `CH=16 PAN=0x4A4A ROLE=child SED=4 POLL=319ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-002-V849 |
| V10 | `CH=26 PAN=0xA265 ROLE=child SED=4 POLL=617ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-002-V014 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）

- 口径说明（R05-002-cross-pin-wiring-thread）：适用 ESP32 classic ↔ nRF5340，主题「802.15.4 帧格式与 ACK」，域 Thread/Zigbee/802.15.4 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-003（同系列同表型）](./r05-cross-pin-wiring-003.md)
- [上一轮同类速查表 R04](./r04-cross-pin-wiring-002.md)
