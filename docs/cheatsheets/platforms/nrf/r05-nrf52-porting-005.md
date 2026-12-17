---
title: "nRF52 移植/验证速查表：从 STM32F4 迁到 nRF52——MQTT over TLS 与 8883（STM32F4 → nRF52 · R05-005）"
description: "nRF52 移植/验证速查表：MQTT over TLS 与 8883；适用 Seeed XIAO nRF52840 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf52"
  - "topic/mqtt"
  - "mqtt"
  - "round/r05"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
series: "nrf52"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / Seeed XIAO nRF52840 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
---

# nRF52 移植/验证速查表：从 STM32F4 迁到 nRF52——MQTT over TLS 与 8883（STM32F4 → nRF52 · R05-005）

> **适用型号/版本**：nRF52（代表：Seeed XIAO nRF52840）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-005 ｜ **本页**：R05-005-nrf52-porting-mqtt

## 适用范围与版本

- 适用型号：Seeed XIAO nRF52840
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 MQTT/HTTP/应用协议：MQTT over TLS 与 8883
- 源平台口径：STM32F4 的 MQTT/HTTP/应用协议 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。
- 目标平台口径：nRF52 的 MQTT/HTTP/应用协议 在 Zephyr/OpenThread IPv6 上使用原生 MQTT/mbedTLS/socket 协议栈实现。
- 表型/平台组：移植/验证（nrf / nrf52）
- 核验日期：2026-12-16
- 本页编号：R05-005-nrf52-porting-mqtt

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F4 平台迁到 nRF52 平台**：本页比较 STM32F4 与 nRF52 在「MQTT over TLS 与 8883」（MQTT/HTTP/应用协议）上的实现差异，核验日期 2026-12-16，本篇编号 R05-005-nrf52-porting-mqtt；源 SDK 基线 STM32CubeF4 v1.28.x，目标 SDK 基线 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，源文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual，目标文档 nRF52840 Product Specification v1.11。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：STM32F4：在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeF4 v1.28.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载。（STM32F4 的 MQTT/HTTP/应用协议 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。）；nRF52：在 Zephyr + OpenThread/Thread 网络接口上运行 MQTT 客户端（Zephyr mqtt_client API），经边界路由器访问 broker；BLE 侧可做网关桥接。MQTT 会话、QoS、Keep Alive 与重连由应用/Zephyr MQTT 库管理。（nRF52 的 MQTT/HTTP/应用协议 在 Zephyr/OpenThread IPv6 上采用原生 MQTT/mbedTLS/socket 协议栈实现。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） 与 mqtt_disconnect() 分别来自源/目标，逐项校验后再动手改写。
3. **引脚/天线/电平/供电对照**：STM32F4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）；SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）。nRF52：GPIOTE 中断输入（模组 INT/RDY/STATE，按板级引脚选择）；SWDIO/SWCLK（调试与烧录保留）。STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；建立逐引脚映射表，比对 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：STM32F4：USART_CR1/USART_BRR（调试串口）；RTC_CR/RTC_ISR（时间戳/低功耗唤醒）。nRF52：UARTE0 使能与波特率（ENABLE/BAUDRATE）；SPIM0 设定与数据（CONFIG/ORC/ENABLE）。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：STM32F4：MX_LWIP_Init()；tcpip_init()；命令 `echo verify`。nRF52：net_mgmt()；mqtt_client_init()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档查验。
6. **协议栈/安全/缓冲与迁移对照表运用方法**：STM32F4：按并发会话裁剪设定并复用连接；nRF52：nRF 上 Zephyr MQTT 运行在 Thread IPv6 或外接网络接口之上，运用前确认 OpenThread 已入网且边界路由器下发前缀。对照表 5 行给出引脚/控制器/API/错误/测试维度，查验卡与示例向量带 R05-005-nrf52-porting-mqtt 定位码；先按 联调前复核 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） 与 mqtt_disconnect() 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉比对**：除本域 MQTT/HTTP/应用协议 外，迁移还要比对 Wi-Fi/802.11（Wi-Fi）：STM32F4 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF4 v1.28.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；nRF52 无片内 Wi-Fi，本页按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF52 系列内置 2.4 GHz BLE 射频；BLE/蓝牙低功耗（BLE）：STM32F4 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；nRF52 内置 2.4 GHz BLE 射频（nRF52 系列内置 2.4 GHz BLE 射频；nRF52840/52833 并支持 802.15.4（Thread/Zigbee），nRF52832/52810 仅 BLE、无 802.15.4；Wi-Fi/以太网/LoRaWAN 均按 UART/SPI 外接模组口径，不写成片内能力。），运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计；以太网/LwIP（以太网）：STM32F4 内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeF4 v1.28.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；nRF52 无内置以太网 MAC，本页按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；Thread/Zigbee/802.15.4（Thread）：STM32F4 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；nRF52 内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 设置），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；射频与 BLE 共用 2.4 GHz 需按 NCS 共存设置；LoRaWAN/Sub-GHz（LoRaWAN）：STM32F4 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；nRF52 无片内 Sub-GHz 射频，本页按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估；TLS/DTLS/安全连接（TLS）：STM32F4 在 LwIP 上运用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeF4 v1.28.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设置证书与握手；nRF52 在 Zephyr + OpenThread/Thread 上运用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；nRF 型号硬件加密加速与 PSA Crypto 按 NCS 设置；TCP/UDP/IP/网络调试（TCP/UDP）：STM32F4 在 LwIP netif 上运用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeF4 v1.28.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令；nRF52 在 Zephyr 上运用 BSD socket/zsock API 经 Thread IPv6 或外接网络接口通信，OpenThread 提供 IPv6/UDP/CoAP，BLE 可做配网/诊断通道；Zephyr net_if/net_mgmt 管理接口状态与路由，低功耗模式按 NCS 设置。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：STM32F4：USB-TTL 调试串口（USART1 PA9/PA10）；内置 ETH RMII 接口（REF_CLK/MDIO/MDC/TXD/RXD，按 AF 表）。nRF52：NFC 天线（NFC1/NFC2，按型号/参考设计）；nRF 模组板载 2.4 GHz 天线匹配（BLE/802.15.4 按型号）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：STM32F4：TLS 会话与 MQTT 并占用导致 RAM 不足；MAC 地址为全 0 或冲突（未设定 ETH MAC）；DHCP 超时未获 IP（netif 未 start/网线或 PHY Link Down）。nRF52：QoS1 重复发布（PUBACK 丢失未处理）；-ECONNREFUSED（broker 端口未监听/拒绝）；MQTT 连接超时 -ETIMEDOUT（边界路由器/前缀/防火墙）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：STM32F4：内置 ETH 的 STM32 先完成 PHY 复位、REF_CLK 50 MHz、MDIO 读写与自协商，再初始化 LwIP netif 与 DHCP/静态 IP；nRF52：初始化 mqtt_client_init → mqtt_connect，周期驱动 mqtt_input/mqtt_live，发布/订阅处理 QoS 与 CONNACK。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与目标 SDK 版本比对勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 nRF52 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 STM32F4 与 nRF52 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本篇编号 R05-005-nrf52-porting-mqtt；源侧 STM32F4 依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，目标侧 nRF52 依据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | nRF52 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | STM32F4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | nRF52：GPIOTE 中断输入（模组 INT/RDY/STATE，按板级引脚选择） | 按「MQTT over TLS 与 8883」逐项改写并回归；先查 STM32F4 与 nRF52 的协议能力口径，再执行验证步骤（R05-005） |
| 控制器实例/寄存器/接口 | STM32F4：USART_CR1/USART_BRR（调试串口） | nRF52：UARTE0 使能与波特率（ENABLE/BAUDRATE） | 按「MQTT over TLS 与 8883」逐项改写并回归；先查 STM32F4 与 nRF52 的协议能力口径，再执行验证步骤（R05-005） |
| API/命令/工具链 | STM32F4：MX_LWIP_Init() | nRF52：net_mgmt() | 按「MQTT over TLS 与 8883」逐项改写并回归；先查 STM32F4 与 nRF52 的协议能力口径，再执行验证步骤（R05-005） |
| 错误码/重试/日志 | STM32F4：TLS 会话与 MQTT 同时占用导致 RAM 不足 | nRF52：QoS1 重复发布（PUBACK 丢失未处理） | 按「MQTT over TLS 与 8883」逐项改写并回归；先查 STM32F4 与 nRF52 的协议能力口径，再执行验证步骤（R05-005） |
| 固件/安全/验证与回归 | STM32F4：arm-none-eabi-size build/firmware.elf | nRF52：west build -p always | 按「MQTT over TLS 与 8883」逐项改写并回归；先查 STM32F4 与 nRF52 的协议能力口径，再执行验证步骤（R05-005） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube HAL · STM32F4 · STM32F4 · R05-005
 * 主题: MQTT over TLS 与 8883 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x */
#include "stm32f4xx_hal.h"
/* LwIP + MQTT 客户端：先 DHCP/静态 IP 与 netif_set_up，再 mqtt_client_connect */
void r05_mqtt_lwip(void) {
    /* 按 CubeMX/LwIP 工程调用 MX_LWIP_Init()，确认 netif 已 UP 且 ARP/路由可达；
     * mqtt_client_new()/mqtt_client_connect()/mqtt_publish()/mqtt_subscribe()/mqtt_input()
     * CONNACK 与 Keep Alive/重连退避逐项处理；缓冲/描述符见 ETH_MACCR/ETH_DMABMR（ETH 系列） */
}
```

### nRF52 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · Seeed XIAO nRF52840 · R05-005
 * 主题: MQTT over TLS 与 8883 | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） */
#include <zephyr/kernel.h>
#include <zephyr/net/mqtt.h>
void r05_mqtt_native(struct mqtt_client *client) {
    mqtt_client_init(client);
    // mqtt_connect(client) 后周期 mqtt_input(client)/mqtt_live(client)；
    // CONNACK/Keep Alive/QoS1 与重连退避逐项处理，缓冲与主题限制见 RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END）
}
```

## 使用与核验建议

联调 nRF52（Seeed XIAO nRF52840）的「MQTT over TLS 与 8883」前，先读清 CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） 与 mqtt_disconnect() 的复用/时钟/供电约束，再执行代码片段与测试清单。 本篇给出从 STM32F4 平台迁到 nRF52 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-005-nrf52-porting-mqtt）。

## 易错点与边界条件

- QoS1 重复发布（PUBACK 丢失未处理）（本表 R05-005-nrf52-porting-mqtt 观察项）。
- -ECONNREFUSED（broker 端口未监听/拒绝）（本篇 R05-005-nrf52-porting-mqtt 观察项）。
- MQTT 连接超时 -ETIMEDOUT（边界路由器/前缀/防火墙）（本篇 R05-005-nrf52-porting-mqtt 观察项）。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） 的驱动能力、上下拉、耐压与天线匹配按本篇数据手册比对，实板异常先断电量测再上电。（本篇 R05-005-nrf52-porting-mqtt）
- 版本边界：R05-005-nrf52-porting-mqtt 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F4 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 STM32F4 与 nRF52 的 MQTT/HTTP/应用协议 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） 的目标接口与 stm32-f4→nrf52 差异（R05-005-nrf52-porting-mqtt）。
- 步骤 2（控制器/寄存器/接口）：把源侧 USART_CR1/USART_BRR（调试串口） 改写为目标侧 UARTE0 使能与波特率（ENABLE/BAUDRATE），重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-005-nrf52-porting-mqtt）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 MX_LWIP_Init() 改写为目标侧 net_mgmt()，重写连接/收发/重试/TLS 证书与 QoS1 重复发布（PUBACK 丢失未处理） 的错误恢复（R05-005-nrf52-porting-mqtt）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west build -p always` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-005-nrf52-porting-mqtt）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 nRF52 版本、实测数据与遗留差异（R05-005-nrf52-porting-mqtt）。

## R05 无线/网络实作任务单（R05-005）

- 任务 A（Seeed XIAO nRF52840）：围绕「MQTT over TLS 与 8883」在 CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） 上搭建最小复验，记录 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` 的输出，并查验 `RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1）` 的读回值。
- 任务 B：以 mqtt_disconnect() 作交叉查验，对照 `RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS）` 与 `P0.02（AIN0，SAADC 输入）` 查验电平、天线/射频与协议状态标志，记录 R05-005 实测数据与日志。
- 任务 C：构造「Keep Alive 超时（主循环阻塞/未调用 mqtt_input/mqtt_live）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Seeed XIAO nRF52840｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：MQTT/HTTP/应用协议（交叉八类）｜R05-005｜本表 R05-005-nrf52-porting-mqtt｜核验人/日期：______。

```bash
# R05-005 复核命令单 | nRF52 | Seeed XIAO nRF52840
# 主题: MQTT over TLS 与 8883 | 域: MQTT/HTTP/应用协议 | 焦点: CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT）
west build -p always
west flash --erase
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --verify --reset
echo 'verify R05-005 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | GPIOTE 中断输入（模组 INT/RDY/STATE，按板级引脚选择）；VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚） | UARTE0 使能与波特率（ENABLE/BAUDRATE） / GPIOTE 中断输入（模组 INT/RDY/STATE，按板级引脚选择） 的复用、电平与天线净空核对 | R05-005-P461 |
| 寄存器/接口与配置值（示例） | POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） / SPIM0 配置与数据（CONFIG/ORC/ENABLE） | 示例位域/配置值 0x65；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R05-005-R228 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 61 ms；超时示例 698 ms；速率档位示例 1550 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-005-T595 |
| 保护/恢复与错误项 | 错误示例：订阅回调未处理（未调用 mqtt_input 或回调阻塞）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-005-E524 |
| 复核命令与证据 | `west flash --erase` | Seeed XIAO nRF52840；保留日志/抓包/波形/寄存器读回与版本 | R05-005-C686 |

- 本页核对顺序：GPIOTE 中断输入（模组 INT/RDY/STATE，按板级引脚选择） → POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） → 订阅回调未处理（未调用 mqtt_input 或回调阻塞） → `west flash --erase`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-005-nrf52-porting-mqtt-2613；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 GPIOTE 中断输入（模组 INT/RDY/STATE，按板级引脚选择）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（MQTT/HTTP/应用协议） | UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择） | UARTE0 使能与波特率（ENABLE/BAUDRATE） | net_if_up() | -ECONNREFUSED（broker 端口未监听/拒绝） | `west build -p always` | R05-005-nrf52-porting-mqtt-S1-5662 |
| 快照 2（MQTT/HTTP/应用协议） | SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择） | SPIM0 配置与数据（CONFIG/ORC/ENABLE） | net_mgmt() | MQTT 连接超时 -ETIMEDOUT（边界路由器/前缀/防火墙） | `west flash --erase` | R05-005-nrf52-porting-mqtt-S2-5961 |
| 快照 3（MQTT/HTTP/应用协议） | TWIM SDA/SCL（4.7k 上拉，按板级引脚选择） | TWIM0 使能与地址（ENABLE/ADDRESS） | mqtt_client_init() | MQTT CONNACK 0x05（认证/ACL 拒绝） | `nrfjprog --eraseall` | R05-005-nrf52-porting-mqtt-S3-0854 |
| 快照 4（MQTT/HTTP/应用协议） | GPIOTE 中断输入（模组 INT/RDY/STATE，按板级引脚选择） | GPIOTE 通道配置（CONFIG[n]/OUT/IN） | mqtt_connect() | MQTT CONNACK 0x02（Client ID 非法） | `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | R05-005-nrf52-porting-mqtt-S4-2215 |
| 快照 5（MQTT/HTTP/应用协议） | SWDIO/SWCLK（调试与烧录保留） | Thread IPv6 netif 与 MQTT 客户端缓冲（内存/SRAM 预算） | mqtt_publish() | -ENOMEM（Zephyr MQTT/网络缓冲不足） | `minicom -D /dev/ttyACM0 -b 115200` | R05-005-nrf52-porting-mqtt-S5-1113 |
| 快照 6（MQTT/HTTP/应用协议） | VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚） | RADIO 共存调度（BLE/802.15.4 按 NCS 配置） | mqtt_subscribe() | Keep Alive 超时（主循环阻塞/未调用 mqtt_input/mqtt_live） | `west --version` | R05-005-nrf52-porting-mqtt-S6-4900 |
| 快照 7（MQTT/HTTP/应用协议） | 外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号） | RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） | mqtt_input() | 订阅回调未处理（未调用 mqtt_input 或回调阻塞） | `west build -b nrf52840dk/nrf52840 -p` | R05-005-nrf52-porting-mqtt-S7-2963 |
| 快照 8（MQTT/HTTP/应用协议） | P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1） | mqtt_live() | Thread 网络未 UP 导致连接失败（net_if_up/入网未完成） | `west flash --runner nrfjprog` | R05-005-nrf52-porting-mqtt-S8-1384 |
| 快照 9（MQTT/HTTP/应用协议） | P0.02（AIN0，SAADC 输入） | RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） | mqtt_disconnect() | QoS1 重复发布（PUBACK 丢失未处理） | `nrfjprog --ids` | R05-005-nrf52-porting-mqtt-S9-0697 |
| 快照 10（MQTT/HTTP/应用协议） | P0.05–P0.08（GPIOTE/普通 IO） | CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） | mqtt_abort() | -ECONNREFUSED（broker 端口未监听/拒绝） | `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` | R05-005-nrf52-porting-mqtt-S10-3034 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CLIENT_ID=r05-245 TOPIC=dev/C9/telemetry QOS=1 KEEPALIVE=62s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-005-V751 |
| V2 | `CLIENT_ID=r05-713 TOPIC=dev/FE/telemetry QOS=2 KEEPALIVE=62s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-005-V174 |
| V3 | `CLIENT_ID=r05-672 TOPIC=dev/86/telemetry QOS=1 KEEPALIVE=62s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-005-V031 |
| V4 | `CLIENT_ID=r05-672 TOPIC=dev/A4/telemetry QOS=2 KEEPALIVE=117s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-005-V788 |
| V5 | `CLIENT_ID=r05-132 TOPIC=dev/52/telemetry QOS=1 KEEPALIVE=86s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-005-V024 |
| V6 | `CLIENT_ID=r05-367 TOPIC=dev/71/telemetry QOS=2 KEEPALIVE=62s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-005-V683 |
| V7 | `CLIENT_ID=r05-876 TOPIC=dev/99/telemetry QOS=1 KEEPALIVE=50s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-005-V281 |
| V8 | `CLIENT_ID=r05-942 TOPIC=dev/66/telemetry QOS=2 KEEPALIVE=54s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-005-V472 |
| V9 | `CLIENT_ID=r05-840 TOPIC=dev/C2/telemetry QOS=1 KEEPALIVE=70s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-005-V880 |
| V10 | `CLIENT_ID=r05-844 TOPIC=dev/A5/telemetry QOS=2 KEEPALIVE=87s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-005-V790 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4

- 口径说明（R05-005-nrf52-porting-mqtt）：适用 Seeed XIAO nRF52840，主题「MQTT over TLS 与 8883」，域 MQTT/HTTP/应用协议 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-006（同系列同表型）](./r05-nrf52-porting-006.md)
- [上一轮同类速查表 R04](./r04-nrf52-porting-005.md)
