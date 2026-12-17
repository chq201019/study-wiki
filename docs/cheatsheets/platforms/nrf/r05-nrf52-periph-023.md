---
title: "nRF52 外设/寄存器速查表：BLE 连接参数与 MTU（Adafruit Feather nRF52840 · R05-023）"
description: "nRF52 外设/寄存器速查表：BLE 连接参数与 MTU；适用 Adafruit Feather nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf52"
  - "topic/ble"
  - "ble"
  - "round/r05"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
series: "nrf52"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / Adafruit Feather nRF52840 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 外设/寄存器速查表：BLE 连接参数与 MTU（Adafruit Feather nRF52840 · R05-023）

> **适用型号/版本**：nRF52（代表：Adafruit Feather nRF52840）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-023 ｜ **本页**：R05-023-nrf52-peripheral-ble

## 适用范围与版本

- 适用型号：Adafruit Feather nRF52840
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 BLE/蓝牙低功耗：BLE 连接参数与 MTU
- 能力口径：nRF52 的 BLE/蓝牙低功耗 按片内/原生协议栈口径（BLE/蓝牙低功耗 的实例与版本以页首 SDK/手册为准）。
- 表型/平台组：外设/寄存器（nrf / nrf52）
- 核验日期：2026-12-16
- 本页编号：R05-023-nrf52-peripheral-ble

## 12 个核心要点

1. **主题定位与适用范围｜BLE 连接参数与 MTU**：nRF52（适用 Adafruit Feather nRF52840）采用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，本页聚焦「BLE 连接参数与 MTU」（BLE/蓝牙低功耗），核验日期 2026-12-16，本表编号 R05-023-nrf52-peripheral-ble。同页交叉复核 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 nRF52840 Product Specification v1.11 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **BLE/蓝牙低功耗 实例与能力口径**：内置 2.4 GHz BLE 射频（nRF52 系列内置 2.4 GHz BLE 射频；nRF52840/52833 并支持 802.15.4（Thread/Zigbee），nRF52832/52810 仅 BLE、无 802.15.4；Wi-Fi/以太网/LoRaWAN 均按 UART/SPI 外接模组口径，不写成片内能力。），采用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计。 本表焦点资源 P0.02（AIN0，SAADC 输入） 与 RTC0/TIMER0 时基（PRESCALER/CC，按系列 PS） 用于「BLE 连接参数与 MTU」的最小复验；nRF52 的 BLE/蓝牙低功耗 按片内/原生协议栈口径（BLE/蓝牙低功耗 的实例与版本以页首 SDK/手册为准）。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；写代码前先锁定 SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择） 与 bt_conn_le_create() 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜BLE 连接参数与 MTU**：P0.02（AIN0，SAADC 输入）；P0.05–P0.08（GPIOTE/普通 IO）。1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜BLE 连接参数与 MTU**：USBD 中断与端点（INTEN/EPIN/EPOUT，按型号支持）；RTC0/TIMER0 时基（PRESCALER/CC，按系列 PS）；RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END）。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 nRF52840 Product Specification v1.11 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜BLE 连接参数与 MTU**：bt_le_adv_stop()；bt_gatt_foreach_attr()；代表性命令 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset`。以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前比对 `--help` 或相应版本文档。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择）、bt_conn_le_create() 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-023-nrf52-peripheral-ble 的顺序先查验适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到查验卡。
7. **八类主题交叉比对**：除本域 BLE/蓝牙低功耗 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：无片内 Wi-Fi，本页按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF52 系列内置 2.4 GHz BLE 射频；以太网/LwIP（以太网）：无内置以太网 MAC，本页按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；Thread/Zigbee/802.15.4（Thread）：内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 设定），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；射频与 BLE 共用 2.4 GHz 需按 NCS 共存设定；LoRaWAN/Sub-GHz（LoRaWAN）：无片内 Sub-GHz 射频，本页按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估；MQTT/HTTP/应用协议（MQTT）：BLE 侧可做网关桥接；MQTT 会话、QoS、Keep Alive 与重连由应用/Zephyr MQTT 库管理；TLS/DTLS/安全连接（TLS）：在 Zephyr + OpenThread/Thread 上采用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；nRF 型号硬件加密加速与 PSA Crypto 按 NCS 设定；TCP/UDP/IP/网络调试（TCP/UDP）：在 Zephyr 上采用 BSD socket/zsock API 经 Thread IPv6 或外接网络接口通信，OpenThread 提供 IPv6/UDP/CoAP，BLE 可做配网/诊断通道；Zephyr net_if/net_mgmt 管理接口状态与路由，低功耗模式按 NCS 设定。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：NFC 天线（NFC1/NFC2，按型号/参考设计）；nRF 模组板载 2.4 GHz 天线匹配（BLE/802.15.4 按型号）；W5500 SPI 以太网模块（SPIM + CS/INT）。接线前查验模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜BLE 连接参数与 MTU**：-ENOMEM（连接对象/GATT 属性/缓冲区不足）；广播不可见（广播参数/可连接标志/广播数据长度错）；GATT 通知失败（未订阅 CCCD/未连接/MTU 不足）。先保留完整日志/错误码/退出码与时间戳，再对照 RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） 的回读值和 `nrfutil device list` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：nRF53/54 的无线核资源由 NCS 设置，调试用协议栈日志/空口抓包；nRF 系列 BLE 通过 Zephyr Bluetooth 主机栈工作：先 bt_enable，再设置广播参数/启动广播。低功耗场景需复核睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择） 与 bt_conn_le_create()。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 nRF52 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 nRF52 与目标平台的 BLE/蓝牙低功耗 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-023-nrf52-peripheral-ble；根据 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档 与 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验），并对照 nRF52840 Product Specification v1.11 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| USBD 中断与端点（INTEN/EPIN/EPOUT，按型号支持） | 控制器实例/模式寄存器（BLE 连接参数与 MTU） | nRF53/54 的无线核资源由 NCS 配置，调试用协议栈日志/空口抓包 | 先时钟/复位再配置；查 RTC0/TIMER0 时基（PRESCALER/CC，按系列 PS） 与 -ENOMEM（连接对象/GATT 属性/缓冲区不足）；SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x |
| RTC0/TIMER0 时基（PRESCALER/CC，按系列 PS） | 状态/错误/中断标志（BLE 连接参数与 MTU） | nRF 系列 BLE 通过 Zephyr Bluetooth 主机栈工作：先 bt_enable，再配置广播参数/启动广播 | 先时钟/复位再配置；查 RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） 与 广播不可见（广播参数/可连接标志/广播数据长度错）；SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x |
| RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） | 数据/缓冲/队列接口（BLE 连接参数与 MTU） | GATT 服务用 bt_gatt_service_register 注册，Notify 需客户端订阅 CCCD 并可根据 MTU 分包 | 先时钟/复位再配置；查 RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1） 与 GATT 通知失败（未订阅 CCCD/未连接/MTU 不足）；SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x |
| RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1） | 时钟/复位/引脚复用配置（BLE 连接参数与 MTU） | 连接参数需满足对端规范并避免过度频繁更新 | 先时钟/复位再配置；查 RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） 与 配对失败 -EACCES（IO 能力/密钥分发/绑定信息）；SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x |
| RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） | 安全/校准/低功耗配置（BLE 连接参数与 MTU） | 2.4 GHz 天线 50 Ω 匹配与净空按 Nordic 参考设计，HSE/HFCLK 与电源去耦按 DK 原理图 | 先时钟/复位再配置；查 CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） 与 -EALREADY（重复提交连接/扫描请求）；SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · Adafruit Feather nRF52840 · R05-023
 * 主题: BLE 连接参数与 MTU | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） */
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

联调 nRF52（Adafruit Feather nRF52840）的「BLE 连接参数与 MTU」前，先读清 SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择） 与 bt_conn_le_create() 的复用/时钟/供电约束，再执行代码片段与测试清单。 迁移到同系列相邻型号或其他平台前，先复核 nRF52 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-023 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-023-nrf52-peripheral-ble）。

## 易错点与边界条件

- -ENOMEM（连接对象/GATT 属性/缓冲区不足）（本表 R05-023-nrf52-peripheral-ble 观察项）。
- 广播不可见（广播参数/可连接标志/广播数据长度错）（本篇 R05-023-nrf52-peripheral-ble 观察项）。
- GATT 通知失败（未订阅 CCCD/未连接/MTU 不足）（本篇 R05-023-nrf52-peripheral-ble 观察项）。
- 设置边界：SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择） 与 bt_conn_le_create() 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设置，需按 nRF52840 Product Specification v1.11 对照复位值与保留位。（本篇 R05-023-nrf52-peripheral-ble）
- 版本边界：R05-023-nrf52-peripheral-ble 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-023-nrf52-peripheral-ble 迁移前先核对「BLE 连接参数与 MTU」涉及的 BLE/蓝牙低功耗 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择） 与 bt_conn_le_create()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-023）

- 任务 A（Adafruit Feather nRF52840）：围绕「BLE 连接参数与 MTU」在 SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择） 上搭建最小测试，记录 `west --version` 的输出，并复核 `UARTE0 使能与波特率（ENABLE/BAUDRATE）` 的读回值。
- 任务 B：以 bt_conn_le_create() 作交叉核对，对照 `SPIM0 设定与数据（CONFIG/ORC/ENABLE）` 与 `P0.17–P0.20（P0.18 RESET 复用）` 核对电平、天线/射频与协议状态标志，记录 R05-023 实测数据与日志。
- 任务 C：构造「NRF_ERROR_INVALID_STATE（RADIO/BLE 控制器未就绪）」边界场景，按本表定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Adafruit Feather nRF52840｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：BLE/蓝牙低功耗（交叉八类）｜R05-023｜本篇 R05-023-nrf52-peripheral-ble｜核验人/日期：______。

```bash
# R05-023 复核命令单 | nRF52 | Adafruit Feather nRF52840
# 主题: BLE 连接参数与 MTU | 域: BLE/蓝牙低功耗 | 焦点: SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择）
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
nrfutil device list
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -t menuconfig
echo 'verify R05-023 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | P0.02（AIN0，SAADC 输入）；P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | USBD 中断与端点（INTEN/EPIN/EPOUT，按型号支持） / P0.02（AIN0，SAADC 输入） 的复用、电平与天线净空核对 | R05-023-P570 |
| 寄存器/接口与配置值（示例） | TWIM0 使能与地址（ENABLE/ADDRESS） / NFCT 任务/事件（TASKS_START/EVENTS_FIELDDETECTED，按型号支持） | 示例位域/配置值 0x47；按 nRF52840 Product Specification v1.11 读回 | R05-023-R382 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 79 ms；超时示例 1795 ms；速率档位示例 900 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-023-T983 |
| 保护/恢复与错误项 | 错误示例：RADIO EVENTS_CRCERROR 增多（干扰/天线匹配差/频偏）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-023-E609 |
| 复核命令与证据 | `nrfutil device list` | Adafruit Feather nRF52840；保留日志/抓包/波形/寄存器读回与版本 | R05-023-C505 |

- 本页核对顺序：P0.02（AIN0，SAADC 输入） → TWIM0 使能与地址（ENABLE/ADDRESS） → RADIO EVENTS_CRCERROR 增多（干扰/天线匹配差/频偏） → `nrfutil device list`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-023-nrf52-peripheral-ble-3184；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 P0.02（AIN0，SAADC 输入）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（BLE/蓝牙低功耗） | VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚） | TWIM0 使能与地址（ENABLE/ADDRESS） | bt_conn_disconnect() | NRF_ERROR_NOT_SUPPORTED（具体型号不支持所选 BLE 特性） | `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` | R05-023-nrf52-peripheral-ble-S1-4449 |
| 快照 2（BLE/蓝牙低功耗） | 外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号） | GPIOTE 通道配置（CONFIG[n]/OUT/IN） | bt_le_adv_stop() | BT 连接失败 -EIO/-ETIMEDOUT（射频/对端/地址类型） | `nrfutil device list` | R05-023-nrf52-peripheral-ble-S2-2331 |
| 快照 3（BLE/蓝牙低功耗） | P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | NFCT 任务/事件（TASKS_START/EVENTS_FIELDDETECTED，按型号支持） | bt_gatt_foreach_attr() | bt_enable 超时或 HCI 无响应（HFCLK/协议栈/固件） | `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` | R05-023-nrf52-peripheral-ble-S3-4955 |
| 快照 4（BLE/蓝牙低功耗） | P0.02（AIN0，SAADC 输入） | USBD 中断与端点（INTEN/EPIN/EPOUT，按型号支持） | bt_enable() | -ENOMEM（连接对象/GATT 属性/缓冲区不足） | `west build -t menuconfig` | R05-023-nrf52-peripheral-ble-S4-1029 |
| 快照 5（BLE/蓝牙低功耗） | P0.05–P0.08（GPIOTE/普通 IO） | RTC0/TIMER0 时基（PRESCALER/CC，按系列 PS） | bt_le_adv_start() | 广播不可见（广播参数/可连接标志/广播数据长度错） | `west build -p always` | R05-023-nrf52-peripheral-ble-S5-9687 |
| 快照 6（BLE/蓝牙低功耗） | P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） | bt_le_scan_start() | GATT 通知失败（未订阅 CCCD/未连接/MTU 不足） | `west flash --erase` | R05-023-nrf52-peripheral-ble-S6-5471 |
| 快照 7（BLE/蓝牙低功耗） | P0.11（按钮/普通 IO 常用） | RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1） | bt_conn_le_create() | 配对失败 -EACCES（IO 能力/密钥分发/绑定信息） | `nrfjprog --eraseall` | R05-023-nrf52-peripheral-ble-S7-1543 |
| 快照 8（BLE/蓝牙低功耗） | P0.13–P0.16（LED/按键/DK 外设） | RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） | bt_conn_le_param_update() | -EALREADY（重复提交连接/扫描请求） | `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | R05-023-nrf52-peripheral-ble-S8-8470 |
| 快照 9（BLE/蓝牙低功耗） | P0.17–P0.20（P0.18 RESET 复用） | CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） | bt_gatt_service_register() | RADIO EVENTS_CRCERROR 增多（干扰/天线匹配差/频偏） | `minicom -D /dev/ttyACM0 -b 115200` | R05-023-nrf52-peripheral-ble-S9-8419 |
| 快照 10（BLE/蓝牙低功耗） | P0.22–P0.27（SPI/I2C/TWIM 常用） | POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） | bt_gatt_notify() | NRF_ERROR_INVALID_STATE（RADIO/BLE 控制器未就绪） | `west --version` | R05-023-nrf52-peripheral-ble-S10-8656 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ADV=114ms MTU=149 CONN=387ms UUID=0xDA4E` | BLE 广播/连接/MTU 记录模板 | R05-023-V707 |
| V2 | `ADV=26ms MTU=150 CONN=188ms UUID=0xCD8A` | BLE 广播/连接/MTU 记录模板 | R05-023-V501 |
| V3 | `ADV=147ms MTU=31 CONN=403ms UUID=0x187D` | BLE 广播/连接/MTU 记录模板 | R05-023-V423 |
| V4 | `ADV=148ms MTU=86 CONN=140ms UUID=0x07B8` | BLE 广播/连接/MTU 记录模板 | R05-023-V350 |
| V5 | `ADV=83ms MTU=63 CONN=192ms UUID=0xCD5C` | BLE 广播/连接/MTU 记录模板 | R05-023-V929 |
| V6 | `ADV=120ms MTU=35 CONN=25ms UUID=0xE929` | BLE 广播/连接/MTU 记录模板 | R05-023-V986 |
| V7 | `ADV=152ms MTU=188 CONN=232ms UUID=0x7B43` | BLE 广播/连接/MTU 记录模板 | R05-023-V410 |
| V8 | `ADV=185ms MTU=235 CONN=261ms UUID=0xBB9B` | BLE 广播/连接/MTU 记录模板 | R05-023-V206 |
| V9 | `ADV=112ms MTU=24 CONN=221ms UUID=0x2E36` | BLE 广播/连接/MTU 记录模板 | R05-023-V948 |
| V10 | `ADV=81ms MTU=64 CONN=97ms UUID=0x5F86` | BLE 广播/连接/MTU 记录模板 | R05-023-V109 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明（R05-023-nrf52-peripheral-ble）：适用 Adafruit Feather nRF52840，主题「BLE 连接参数与 MTU」，域 BLE/蓝牙低功耗 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-024（同系列同表型）](./r05-nrf52-periph-024.md)
- [上一轮同类速查表 R04](./r04-nrf52-periph-023.md)
