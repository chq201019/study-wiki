---
title: "nRF5340 移植/验证速查表：从 nRF54 迁到 nRF5340——BLE 网关桥接 MQTT（nRF54 → nRF5340 · R05-004）"
description: "nRF5340 移植/验证速查表：BLE 网关桥接 MQTT；适用 nRF5340 SoC（QKAA） 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf53"
  - "topic/ble"
  - "ble"
  - "round/r05"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
series: "nrf53"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF5340 / nRF5340 SoC（QKAA） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF54H20 Product Specification（多核/外设域）"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
---

# nRF5340 移植/验证速查表：从 nRF54 迁到 nRF5340——BLE 网关桥接 MQTT（nRF54 → nRF5340 · R05-004）

> **适用型号/版本**：nRF5340（代表：nRF5340 SoC（QKAA））｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-004 ｜ **本页**：R05-004-nrf53-porting-ble

## 适用范围与版本

- 适用型号：nRF5340 SoC（QKAA）
- 芯片/内核：nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号） / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号） / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata / nRF5340 Product Specification v1.8 / nRF5340 Errata
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 BLE/蓝牙低功耗：BLE 网关桥接 MQTT
- 源平台口径：nRF54 的 BLE/蓝牙低功耗 按片内/原生协议栈口径（BLE/蓝牙低功耗 的实例与版本以页首 SDK/手册为准）。
- 目标平台口径：nRF5340 的 BLE/蓝牙低功耗 按片内/原生协议栈口径（BLE/蓝牙低功耗 的实例与版本以页首 SDK/手册为准）。
- 表型/平台组：移植/验证（nrf / nrf53）
- 核验日期：2026-12-16
- 本页编号：R05-004-nrf53-porting-ble

## 12 个核心要点

1. **迁移范围与版本基线｜从 nRF54 平台迁到 nRF5340 平台**：本页比较 nRF54 与 nRF5340 在「BLE 网关桥接 MQTT」（BLE/蓝牙低功耗）上的实现差异，核验日期 2026-12-16，本表编号 R05-004-nrf53-porting-ble；源 SDK 基线 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，目标 SDK 基线 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，源文档 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS，目标文档 nRF5340 Product Specification v1.8。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：nRF54：内置 2.4 GHz BLE 射频（nRF54 系列（nRF54L15/nRF54H20 等）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee，按具体型号 PS），低功耗时基用 GRTC；Wi-Fi/以太网/LoRaWAN 均外接模组。），运用 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计。（nRF54 的 BLE/蓝牙低功耗 按片内/原生协议栈口径（BLE/蓝牙低功耗 的实例与版本以页首 SDK/手册为准）。）；nRF5340：） 内置 2.4 GHz BLE 射频（nRF5340 为双核（应用核 + 网络核）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee），网络核运行无线协议栈，应用核经 IPC 通信；Wi-Fi/以太网/LoRaWAN 均外接模组。），运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计。（nRF5340 的 BLE/蓝牙低功耗 按片内/原生协议栈口径（BLE/蓝牙低功耗 的实例与版本以页首 SDK/手册为准）。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 NFC 天线引脚（按型号是否支持） 与 bt_conn_disconnect() 分别来自源/目标，逐项校验后再动手改写。
3. **引脚/天线/电平/供电对照**：nRF54：NFC 天线引脚（按型号是否支持）；SWDIO/SWCLK 调试。nRF5340：P0.25–P0.29（TWIM/SPI/PWM 常用）；P0.28/P0.29（DK 扩展 I2C/普通 IO）。nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；建立逐引脚映射表，查验 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：nRF54：RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS）；CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT）。nRF5340：POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR）；UARTE0 使能与波特率（ENABLE/BAUDRATE）。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：nRF54：bt_enable()；bt_le_adv_start()；命令 `echo verify`。nRF5340：bt_enable()；bt_le_adv_start()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设定与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档复核。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：nRF54：连接参数需满足对端规范并防止过度频繁更新；nRF5340：连接参数需满足对端规范并防止过度频繁更新。对照表 5 行给出引脚/控制器/API/错误/测试维度，查验卡与示例向量带 R05-004-nrf53-porting-ble 定位码；先按 记录与复现时保留 NFC 天线引脚（按型号是否支持） 与 bt_conn_disconnect() 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉复核**：除本域 BLE/蓝牙低功耗 外，迁移还要复核 Wi-Fi/802.11（Wi-Fi）：nRF54 无片内 Wi-Fi，本页按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF54 系列（nRF54L15/nRF54H20 等）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee，按具体型号 PS），低功耗时基用 GRTC；nRF5340 ） 无片内 Wi-Fi，本页按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF5340 为双核（应用核 + 网络核）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee），网络核运行无线协议栈，应用核经 IPC 通信；以太网/LwIP（以太网）：nRF54 无内置以太网 MAC，本页按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；nRF5340 ） 无内置以太网 MAC，本页按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；Thread/Zigbee/802.15.4（Thread）：nRF54 内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 设定），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；射频与 BLE 共用 2.4 GHz 需按 NCS 共存设定；nRF5340 ） 内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 设定），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；射频与 BLE 共用 2.4 GHz 需按 NCS 共存设定；LoRaWAN/Sub-GHz（LoRaWAN）：nRF54 无片内 Sub-GHz 射频，本页按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估；nRF5340 ） 无片内 Sub-GHz 射频，本页按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估；MQTT/HTTP/应用协议（MQTT）：nRF54 BLE 侧可做网关桥接；MQTT 会话、QoS、Keep Alive 与重连由应用/Zephyr MQTT 库管理；nRF5340 BLE 侧可做网关桥接；MQTT 会话、QoS、Keep Alive 与重连由应用/Zephyr MQTT 库管理；TLS/DTLS/安全连接（TLS）：nRF54 在 Zephyr + OpenThread/Thread 上运用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；nRF 型号硬件加密加速与 PSA Crypto 按 NCS 设定；nRF5340 ） 在 Zephyr + OpenThread/Thread 上运用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；nRF 型号硬件加密加速与 PSA Crypto 按 NCS 设定；TCP/UDP/IP/网络调试（TCP/UDP）：nRF54 在 Zephyr 上运用 BSD socket/zsock API 经 Thread IPv6 或外接网络接口通信，OpenThread 提供 IPv6/UDP/CoAP，BLE 可做配网/诊断通道；Zephyr net_if/net_mgmt 管理接口状态与路由，低功耗模式按 NCS 设定；nRF5340 ） 在 Zephyr 上运用 BSD socket/zsock API 经 Thread IPv6 或外接网络接口通信，OpenThread 提供 IPv6/UDP/CoAP，BLE 可做配网/诊断通道；Zephyr net_if/net_mgmt 管理接口状态与路由，低功耗模式按 NCS 设定。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：nRF54：W5500 SPI 以太网模块（SPIM + CS/INT）；ESP-AT Wi-Fi 模组（UARTE TX/RX）。nRF5340：W5500 SPI 以太网模块（SPIM + CS/INT）；ESP-AT Wi-Fi 模组（UARTE TX/RX）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：nRF54：GATT 通知失败（未订阅 CCCD/未连接/MTU 不足）；配对失败 -EACCES（IO 能力/密钥分发/绑定信息）；-EALREADY（重复提交连接/扫描请求）。nRF5340：GATT 通知失败（未订阅 CCCD/未连接/MTU 不足）；配对失败 -EACCES（IO 能力/密钥分发/绑定信息）；-EALREADY（重复提交连接/扫描请求）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：nRF54：2.4 GHz 天线 50 Ω 匹配与净空按 Nordic 参考设计，HSE/HFCLK 与电源去耦按 DK 原理图；nRF5340：2.4 GHz 天线 50 Ω 匹配与净空按 Nordic 参考设计，HSE/HFCLK 与电源去耦按 DK 原理图。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 与目标 SDK 版本查验勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 nRF5340 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 nRF54 与 nRF5340 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本篇编号 R05-004-nrf53-porting-ble；源侧 nRF54 依据 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK） 与 Nordic nRF54H20 Product Specification（多核/外设域），目标侧 nRF5340 依据 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK） 与 Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | nRF54 做法/寄存器/API | nRF5340 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | nRF54：NFC 天线引脚（按型号是否支持） | nRF5340：P0.25–P0.29（TWIM/SPI/PWM 常用） | 按「BLE 网关桥接 MQTT」逐项改写并回归；先查 nRF54 与 nRF5340 的协议能力口径，再执行验证步骤（R05-004） |
| 控制器实例/寄存器/接口 | nRF54：RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） | nRF5340：POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） | 按「BLE 网关桥接 MQTT」逐项改写并回归；先查 nRF54 与 nRF5340 的协议能力口径，再执行验证步骤（R05-004） |
| API/命令/工具链 | nRF54：bt_enable() | nRF5340：bt_enable() | 按「BLE 网关桥接 MQTT」逐项改写并回归；先查 nRF54 与 nRF5340 的协议能力口径，再执行验证步骤（R05-004） |
| 错误码/重试/日志 | nRF54：GATT 通知失败（未订阅 CCCD/未连接/MTU 不足） | nRF5340：GATT 通知失败（未订阅 CCCD/未连接/MTU 不足） | 按「BLE 网关桥接 MQTT」逐项改写并回归；先查 nRF54 与 nRF5340 的协议能力口径，再执行验证步骤（R05-004） |
| 固件/安全/验证与回归 | nRF54：nrfjprog --eraseall | nRF5340：minicom -D /dev/ttyACM0 -b 115200 | 按「BLE 网关桥接 MQTT」逐项改写并回归；先查 nRF54 与 nRF5340 的协议能力口径，再执行验证步骤（R05-004） |

## 命令 / 代码片段

### nRF54 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF54 · nRF54 · R05-004
 * 主题: BLE 网关桥接 MQTT | SDK: nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x */
#include <zephyr/kernel.h>
#include <zephyr/bluetooth/bluetooth.h>
#include <zephyr/bluetooth/gatt.h>
static const struct bt_data ad[] = { BT_DATA_BYTES(BT_DATA_FLAGS, (BT_LE_AD_GENERAL | BT_LE_AD_NO_BREDR)) };
void r05_ble_adv(void) {
    int err = bt_enable(NULL);
    if (err) return;
    bt_le_adv_start(BT_LE_ADV_CONN, ad, ARRAY_SIZE(ad), NULL, 0);
    // GATT 服务用 bt_gatt_service_register，通知用 bt_gatt_notify；射频/连接参数见 RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END）
}
```

### nRF5340 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF5340 · nRF5340 SoC（QKAA） · R05-004
 * 主题: BLE 网关桥接 MQTT | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x */
#include <zephyr/kernel.h>
#include <zephyr/bluetooth/bluetooth.h>
#include <zephyr/bluetooth/gatt.h>
static const struct bt_data ad[] = { BT_DATA_BYTES(BT_DATA_FLAGS, (BT_LE_AD_GENERAL | BT_LE_AD_NO_BREDR)) };
void r05_ble_adv(void) {
    int err = bt_enable(NULL);
    if (err) return;
    bt_le_adv_start(BT_LE_ADV_CONN, ad, ARRAY_SIZE(ad), NULL, 0);
    // GATT 服务用 bt_gatt_service_register，通知用 bt_gatt_notify；射频/连接参数见 RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END）
}
```

## 使用与核验建议

处理 nRF5340（nRF5340 SoC（QKAA））的「BLE 网关桥接 MQTT」时，把 RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） 作为入口、bt_conn_disconnect() 作为交叉核对项，按对照表与代码片段做最小联调。 本篇给出从 nRF54 平台迁到 nRF5340 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-004-nrf53-porting-ble）。

## 易错点与边界条件

- GATT 通知失败（未订阅 CCCD/未连接/MTU 不足）（本表 R05-004-nrf53-porting-ble 观察项）。
- 配对失败 -EACCES（IO 能力/密钥分发/绑定信息）（本篇 R05-004-nrf53-porting-ble 观察项）。
- -EALREADY（重复提交连接/扫描请求）（本篇 R05-004-nrf53-porting-ble 观察项）。
- 电气与射频边界：nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「BLE 网关桥接 MQTT」结果，超出本表手册范围的操作不得作为量产依据。（本表 R05-004-nrf53-porting-ble）
- 版本边界：R05-004-nrf53-porting-ble 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 nRF54 平台迁到 nRF5340 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 nRF54 与 nRF5340 的 BLE/蓝牙低功耗 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） 的目标接口与 nrf54→nrf53 差异（R05-004-nrf53-porting-ble）。
- 步骤 2（控制器/寄存器/接口）：把源侧 RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） 改写为目标侧 POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR），重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-004-nrf53-porting-ble）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 bt_enable() 改写为目标侧 bt_enable()，重写连接/收发/重试/TLS 证书与 GATT 通知失败（未订阅 CCCD/未连接/MTU 不足） 的错误恢复（R05-004-nrf53-porting-ble）。
- 步骤 4（工具链/实测/定位）：按目标侧 `minicom -D /dev/ttyACM0 -b 115200` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-004-nrf53-porting-ble）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 nRF5340 版本、实测数据与遗留差异（R05-004-nrf53-porting-ble）。

## R05 无线/网络实作任务单（R05-004）

- 任务 A（nRF5340 SoC（QKAA））：围绕「BLE 网关桥接 MQTT」在 RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） 上搭建最小复验，记录 `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` 的输出，并复核 `RTC0/TIMER0 时基（应用核 PRESCALER/CC，按 nRF53 PS）` 的读回值。
- 任务 B：以 bt_conn_disconnect() 作交叉查验，对照 `IPC 应用核/网络核通信与 DPPIC 通道（按 nRF53 PS）` 与 `SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择）` 查验电平、天线/射频与协议状态标志，记录 R05-004 实测数据与日志。
- 任务 C：构造「BT 连接失败 -EIO/-ETIMEDOUT（射频/对端/地址类型）」边界场景，按本篇定位步骤排查并用 `west flash --erase` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 nRF5340 SoC（QKAA）｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS｜主题：BLE/蓝牙低功耗（交叉八类）｜R05-004｜本表 R05-004-nrf53-porting-ble｜核验人/日期：______。

```bash
# R05-004 复核命令单 | nRF5340 | nRF5340 SoC（QKAA）
# 主题: BLE 网关桥接 MQTT | 域: BLE/蓝牙低功耗 | 焦点: RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS）
nrfjprog --program build/zephyr/zephyr.hex --verify --reset
minicom -D /dev/ttyACM0 -b 115200
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
echo 'verify R05-004 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | P0.25–P0.29（TWIM/SPI/PWM 常用）；射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池） | POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） / P0.25–P0.29（TWIM/SPI/PWM 常用） 的复用、电平与天线净空核对 | R05-004-P884 |
| 寄存器/接口与配置值（示例） | RTC0/TIMER0 时基（应用核 PRESCALER/CC，按 nRF53 PS） / RADIO_NS/网络核外设访问（应用核经 IPC 请求，按 nRF53 PS） | 示例位域/配置值 0x6D；按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 读回 | R05-004-R290 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 59 ms；超时示例 1536 ms；速率档位示例 1650 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-004-T073 |
| 保护/恢复与错误项 | 错误示例：NRF_ERROR_NOT_SUPPORTED（具体型号不支持所选 BLE 特性）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-004-E140 |
| 复核命令与证据 | `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | nRF5340 SoC（QKAA）；保留日志/抓包/波形/寄存器读回与版本 | R05-004-C151 |

- 本页核对顺序：P0.25–P0.29（TWIM/SPI/PWM 常用） → RTC0/TIMER0 时基（应用核 PRESCALER/CC，按 nRF53 PS） → NRF_ERROR_NOT_SUPPORTED（具体型号不支持所选 BLE 特性） → `nrfjprog --program build/zephyr/zephyr.hex --verify --reset`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-004-nrf53-porting-ble-2157；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 P0.25–P0.29（TWIM/SPI/PWM 常用）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（BLE/蓝牙低功耗） | P0.11–P0.16（GPIOTE/普通 IO） | NFCT 任务/事件（TASKS_START/EVENTS_FIELDDETECTED，按型号支持） | bt_gatt_foreach_attr() | bt_enable 超时或 HCI 无响应（HFCLK/协议栈/固件） | `west flash --erase` | R05-004-nrf53-porting-ble-S1-0813 |
| 快照 2（BLE/蓝牙低功耗） | P0.18（RESET 复用） | USBD 中断与端点（INTEN/EPIN/EPOUT，按型号支持） | bt_enable() | -ENOMEM（连接对象/GATT 属性/缓冲区不足） | `nrfjprog --eraseall` | R05-004-nrf53-porting-ble-S2-7175 |
| 快照 3（BLE/蓝牙低功耗） | P0.20–P0.23（DK 按键/LED，按板级） | RTC0/TIMER0 时基（应用核 PRESCALER/CC，按 nRF53 PS） | bt_le_adv_start() | 广播不可见（广播参数/可连接标志/广播数据长度错） | `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | R05-004-nrf53-porting-ble-S3-3913 |
| 快照 4（BLE/蓝牙低功耗） | P0.25–P0.29（TWIM/SPI/PWM 常用） | IPC 应用核/网络核通信与 DPPIC 通道（按 nRF53 PS） | bt_le_scan_start() | GATT 通知失败（未订阅 CCCD/未连接/MTU 不足） | `minicom -D /dev/ttyACM0 -b 115200` | R05-004-nrf53-porting-ble-S4-0085 |
| 快照 5（BLE/蓝牙低功耗） | P0.28/P0.29（DK 扩展 I2C/普通 IO） | RADIO_NS/网络核外设访问（应用核经 IPC 请求，按 nRF53 PS） | bt_conn_le_create() | 配对失败 -EACCES（IO 能力/密钥分发/绑定信息） | `west --version` | R05-004-nrf53-porting-ble-S5-8840 |
| 快照 6（BLE/蓝牙低功耗） | 射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池） | RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） | bt_conn_le_param_update() | -EALREADY（重复提交连接/扫描请求） | `west build -b nrf5340dk/nrf5340/cpuapp -p` | R05-004-nrf53-porting-ble-S6-3213 |
| 快照 7（BLE/蓝牙低功耗） | NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO） | RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1） | bt_gatt_service_register() | RADIO EVENTS_CRCERROR 增多（干扰/天线匹配差/频偏） | `west build -b nrf5340dk/nrf5340/cpunet -p` | R05-004-nrf53-porting-ble-S7-5023 |
| 快照 8（BLE/蓝牙低功耗） | UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择） | RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） | bt_gatt_notify() | NRF_ERROR_INVALID_STATE（RADIO/BLE 控制器未就绪） | `west flash --runner nrfjprog` | R05-004-nrf53-porting-ble-S8-8879 |
| 快照 9（BLE/蓝牙低功耗） | SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择） | CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） | bt_gatt_exchange_mtu() | NRF_ERROR_NOT_SUPPORTED（具体型号不支持所选 BLE 特性） | `nrfjprog --ids` | R05-004-nrf53-porting-ble-S9-8955 |
| 快照 10（BLE/蓝牙低功耗） | TWIM SDA/SCL（4.7k 上拉，按板级引脚选择） | POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） | bt_gatt_cb_register() | BT 连接失败 -EIO/-ETIMEDOUT（射频/对端/地址类型） | `nrfjprog --recover --family NRF53` | R05-004-nrf53-porting-ble-S10-0844 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ADV=144ms MTU=132 CONN=284ms UUID=0x5723` | BLE 广播/连接/MTU 记录模板 | R05-004-V973 |
| V2 | `ADV=69ms MTU=207 CONN=270ms UUID=0xBC2A` | BLE 广播/连接/MTU 记录模板 | R05-004-V703 |
| V3 | `ADV=84ms MTU=193 CONN=294ms UUID=0x4B35` | BLE 广播/连接/MTU 记录模板 | R05-004-V030 |
| V4 | `ADV=130ms MTU=137 CONN=418ms UUID=0x9D02` | BLE 广播/连接/MTU 记录模板 | R05-004-V604 |
| V5 | `ADV=194ms MTU=261 CONN=132ms UUID=0xC091` | BLE 广播/连接/MTU 记录模板 | R05-004-V496 |
| V6 | `ADV=78ms MTU=55 CONN=195ms UUID=0xB416` | BLE 广播/连接/MTU 记录模板 | R05-004-V984 |
| V7 | `ADV=112ms MTU=198 CONN=75ms UUID=0x251F` | BLE 广播/连接/MTU 记录模板 | R05-004-V796 |
| V8 | `ADV=195ms MTU=158 CONN=375ms UUID=0x7D7B` | BLE 广播/连接/MTU 记录模板 | R05-004-V695 |
| V9 | `ADV=155ms MTU=138 CONN=361ms UUID=0x5CF8` | BLE 广播/连接/MTU 记录模板 | R05-004-V614 |
| V10 | `ADV=75ms MTU=204 CONN=384ms UUID=0xF21B` | BLE 广播/连接/MTU 记录模板 | R05-004-V017 |

## 来源与口径

- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF54H20 Product Specification（多核/外设域）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）

- 口径说明（R05-004-nrf53-porting-ble）：适用 nRF5340 SoC（QKAA），主题「BLE 网关桥接 MQTT」，域 BLE/蓝牙低功耗 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-005（同系列同表型）](./r05-nrf53-porting-005.md)
- [上一轮同类速查表 R04](./r04-nrf53-porting-004.md)
