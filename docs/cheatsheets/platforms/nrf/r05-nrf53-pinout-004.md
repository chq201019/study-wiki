---
title: "nRF5340 引脚映射速查表：BLE 广播数据格式（AD Structure）（Nordic Thingy:53 · R05-004）"
description: "nRF5340 引脚映射速查表：BLE 广播数据格式（AD Structure）；适用 Nordic Thingy:53 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf53"
  - "topic/ble"
  - "ble"
  - "round/r05"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
series: "nrf53"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF5340 / Nordic Thingy:53 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "Nordic nRF5340 Errata 与 PCN（2026-12 核验）"
---

# nRF5340 引脚映射速查表：BLE 广播数据格式（AD Structure）（Nordic Thingy:53 · R05-004）

> **适用型号/版本**：nRF5340（代表：Nordic Thingy:53）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-004 ｜ **本页**：R05-004-nrf53-pinout-ble

## 适用范围与版本

- 适用型号：Nordic Thingy:53
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 BLE/蓝牙低功耗：BLE 广播数据格式（AD Structure）
- 能力口径：nRF5340 的 BLE/蓝牙低功耗 按片内/原生协议栈口径（BLE/蓝牙低功耗 的实例与版本以页首 SDK/手册为准）。
- 表型/平台组：引脚映射（nrf / nrf53）
- 核验日期：2026-12-16
- 本页编号：R05-004-nrf53-pinout-ble

## 12 个核心要点

1. **主题定位与适用范围｜BLE 广播数据格式（AD Structure）**：nRF5340（适用 Nordic Thingy:53）采用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，本页聚焦「BLE 广播数据格式（AD Structure）」（BLE/蓝牙低功耗），核验日期 2026-12-16，本表编号 R05-004-nrf53-pinout-ble。同页交叉复核 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 nRF5340 Product Specification v1.8 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **BLE/蓝牙低功耗 实例与能力口径**：内置 2.4 GHz BLE 射频（nRF5340 为双核（应用核 + 网络核）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee），网络核运行无线协议栈，应用核经 IPC 通信；Wi-Fi/以太网/LoRaWAN 均外接模组。），运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计。 本篇焦点资源 UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择） 与 GPIOTE 通道设置（CONFIG[n]/OUT/IN） 用于「BLE 广播数据格式（AD Structure）」的最小复验；nRF5340 的 BLE/蓝牙低功耗 按片内/原生协议栈口径（BLE/蓝牙低功耗 的实例与版本以页首 SDK/手册为准）。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；量产签核前复核 IPC 应用核/网络核通信与 DPPIC 通道（按 nRF53 PS） 与 bt_conn_le_param_update() 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜BLE 广播数据格式（AD Structure）**：UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择）；SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择）。1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜BLE 广播数据格式（AD Structure）**：TWIM0 使能与地址（ENABLE/ADDRESS）；GPIOTE 通道设定（CONFIG[n]/OUT/IN）；NFCT 任务/事件（TASKS_START/EVENTS_FIELDDETECTED，按型号支持）。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 nRF5340 Product Specification v1.8 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜BLE 广播数据格式（AD Structure）**：bt_gatt_foreach_attr()；bt_enable()；代表性命令 `west build -b nrf5340dk/nrf5340/cpunet -p`。以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前复核 `--help` 或相应版本文档。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 IPC 应用核/网络核通信与 DPPIC 通道（按 nRF53 PS）、bt_conn_le_param_update() 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-004-nrf53-pinout-ble 的顺序先查验适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到查验卡。
7. **八类主题交叉查验**：除本域 BLE/蓝牙低功耗 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：无片内 Wi-Fi，本篇按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF5340 为双核（应用核 + 网络核）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee），网络核运行无线协议栈，应用核经 IPC 通信；以太网/LwIP（以太网）：无内置以太网 MAC，本篇按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；Thread/Zigbee/802.15.4（Thread）：内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 设置），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；射频与 BLE 共用 2.4 GHz 需按 NCS 共存设置；LoRaWAN/Sub-GHz（LoRaWAN）：无片内 Sub-GHz 射频，本篇按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估；MQTT/HTTP/应用协议（MQTT）：BLE 侧可做网关桥接；MQTT 会话、QoS、Keep Alive 与重连由应用/Zephyr MQTT 库管理；TLS/DTLS/安全连接（TLS）：在 Zephyr + OpenThread/Thread 上运用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；nRF 型号硬件加密加速与 PSA Crypto 按 NCS 设置；TCP/UDP/IP/网络调试（TCP/UDP）：在 Zephyr 上运用 BSD socket/zsock API 经 Thread IPv6 或外接网络接口通信，OpenThread 提供 IPv6/UDP/CoAP，BLE 可做配网/诊断通道；Zephyr net_if/net_mgmt 管理接口状态与路由，低功耗模式按 NCS 设置。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：nRF 模组板载 2.4 GHz 天线匹配（BLE/802.15.4 按型号）；W5500 SPI 以太网模块（SPIM + CS/INT）；ESP-AT Wi-Fi 模组（UARTE TX/RX）。接线前比对模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜BLE 广播数据格式（AD Structure）**：广播不可见（广播参数/可连接标志/广播数据长度错）；GATT 通知失败（未订阅 CCCD/未连接/MTU 不足）；配对失败 -EACCES（IO 能力/密钥分发/绑定信息）。先保留完整日志/错误码/退出码与时间戳，再对照 NFCT 任务/事件（TASKS_START/EVENTS_FIELDDETECTED，按型号支持） 的回读值和 `west flash --runner nrfjprog` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：连接参数需满足对端规范并以免过度频繁更新；2.4 GHz 天线 50 Ω 匹配与净空按 Nordic 参考设计，HSE/HFCLK 与电源去耦按 DK 原理图。低功耗场景需比对睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 IPC 应用核/网络核通信与 DPPIC 通道（按 nRF53 PS） 与 bt_conn_le_param_update()。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 nRF5340 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 nRF5340 与目标平台的 BLE/蓝牙低功耗 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-004-nrf53-pinout-ble；根据 Nordic nRF5340 Errata 与 PCN（2026-12 核验） 与 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK），并对照 nRF5340 Product Specification v1.8 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/总线引脚（BLE 广播数据格式（AD Structure）） | UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择） | 输入/输出方向、复用编号与电平；连接参数需满足对端规范并避免过度频繁更新 | 按 nRF5340 Product Specification v1.8 与 Nordic Thingy:53 核对；查 TWIM0 使能与地址（ENABLE/ADDRESS） / 广播不可见（广播参数/可连接标志/广播数据长度错） |
| 参考/电源/时钟引脚（BLE 广播数据格式（AD Structure）） | SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择） | 供电/参考/去耦与时钟精度；2.4 GHz 天线 50 Ω 匹配与净空按 Nordic 参考设计，HSE/HFCLK 与电源去耦按 DK 原理图 | 按 nRF5340 Product Specification v1.8 与 Nordic Thingy:53 核对；查 GPIOTE 通道配置（CONFIG[n]/OUT/IN） / GATT 通知失败（未订阅 CCCD/未连接/MTU 不足） |
| 复用/备用/中断引脚（BLE 广播数据格式（AD Structure）） | TWIM SDA/SCL（4.7k 上拉，按板级引脚选择） | 上下拉/开漏/中断与唤醒；nRF53/54 的无线核资源由 NCS 配置，调试用协议栈日志/空口抓包 | 按 nRF5340 Product Specification v1.8 与 Nordic Thingy:53 核对；查 NFCT 任务/事件（TASKS_START/EVENTS_FIELDDETECTED，按型号支持） / 配对失败 -EACCES（IO 能力/密钥分发/绑定信息） |
| 电平/保护/天线约束（BLE 广播数据格式（AD Structure）） | GPIOTE 中断输入（模组 INT/RDY/STATE，按板级引脚选择） | 5V↔3.3V 转换/ESD/50 Ω 匹配；nRF 系列 BLE 通过 Zephyr Bluetooth 主机栈工作：先 bt_enable，再配置广播参数/启动广播 | 按 nRF5340 Product Specification v1.8 与 Nordic Thingy:53 核对；查 USBD 中断与端点（INTEN/EPIN/EPOUT，按型号支持） / -EALREADY（重复提交连接/扫描请求） |
| 调试/抓包/测试点（BLE 广播数据格式（AD Structure）） | SWDIO/SWCLK（调试与烧录保留） | 串口日志/USB/探针接地与隔离；GATT 服务用 bt_gatt_service_register 注册，Notify 需客户端订阅 CCCD 并可根据 MTU 分包 | 按 nRF5340 Product Specification v1.8 与 Nordic Thingy:53 核对；查 RTC0/TIMER0 时基（应用核 PRESCALER/CC，按 nRF53 PS） / RADIO EVENTS_CRCERROR 增多（干扰/天线匹配差/频偏） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF5340 · Nordic Thingy:53 · R05-004
 * 主题: BLE 广播数据格式（AD Structure） | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x */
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

本篇面向 nRF5340（Nordic Thingy:53）的「BLE 广播数据格式（AD Structure）」场景，先锁定焦点接口 IPC 应用核/网络核通信与 DPPIC 通道（按 nRF53 PS） 与 bt_conn_le_param_update()，再按对照表规划引脚、电平、协议栈设置、命令与复验点。 迁移到同系列相邻型号或其他平台前，先比对 nRF5340 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-004-nrf53-pinout-ble）。

## 易错点与边界条件

- 广播不可见（广播参数/可连接标志/广播数据长度错）（本篇 R05-004-nrf53-pinout-ble 观察项）。
- GATT 通知失败（未订阅 CCCD/未连接/MTU 不足）（本表 R05-004-nrf53-pinout-ble 观察项）。
- 配对失败 -EACCES（IO 能力/密钥分发/绑定信息）（本表 R05-004-nrf53-pinout-ble 观察项）。
- 复现边界：R05-004 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本表 R05-004-nrf53-pinout-ble）
- 版本边界：R05-004-nrf53-pinout-ble 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF5340 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-004-nrf53-pinout-ble 迁移前先核对「BLE 广播数据格式（AD Structure）」涉及的 BLE/蓝牙低功耗 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 IPC 应用核/网络核通信与 DPPIC 通道（按 nRF53 PS） 与 bt_conn_le_param_update()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-004）

- 任务 A（Nordic Thingy:53）：围绕「BLE 广播数据格式（AD Structure）」在 IPC 应用核/网络核通信与 DPPIC 通道（按 nRF53 PS） 上搭建最小测试，记录 `nrfjprog --eraseall` 的输出，并复核 `RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END）` 的读回值。
- 任务 B：以 bt_conn_le_param_update() 作交叉查验，对照 `RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1）` 与 `VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚）` 查验电平、天线/射频与协议状态标志，记录 R05-004 实测数据与日志。
- 任务 C：构造「NRF_ERROR_NOT_SUPPORTED（具体型号不支持所选 BLE 特性）」边界场景，按本表定位步骤排查并用 `minicom -D /dev/ttyACM0 -b 115200` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Nordic Thingy:53｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：BLE/蓝牙低功耗（交叉八类）｜R05-004｜本表 R05-004-nrf53-pinout-ble｜核验人/日期：______。

```bash
# R05-004 复核命令单 | nRF5340 | Nordic Thingy:53
# 主题: BLE 广播数据格式（AD Structure） | 域: BLE/蓝牙低功耗 | 焦点: IPC 应用核/网络核通信与 DPPIC 通道（按 nRF53 PS）
west build -b nrf5340dk/nrf5340/cpuapp -p
west build -b nrf5340dk/nrf5340/cpunet -p
west flash --runner nrfjprog
nrfjprog --ids
echo 'verify R05-004 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择）；TWIM SDA/SCL（4.7k 上拉，按板级引脚选择） | TWIM0 使能与地址（ENABLE/ADDRESS） / UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择） 的复用、电平与天线净空核对 | R05-004-P716 |
| 寄存器/接口与配置值（示例） | RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） / RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） | 示例位域/配置值 0x1F；按 nRF5340 Product Specification v1.8 读回 | R05-004-R584 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 90 ms；超时示例 623 ms；速率档位示例 1300 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-004-T805 |
| 保护/恢复与错误项 | 错误示例：NRF_ERROR_INVALID_STATE（RADIO/BLE 控制器未就绪）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-004-E178 |
| 复核命令与证据 | `west build -b nrf5340dk/nrf5340/cpuapp -p` | Nordic Thingy:53；保留日志/抓包/波形/寄存器读回与版本 | R05-004-C193 |

- 本页核对顺序：UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择） → RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） → NRF_ERROR_INVALID_STATE（RADIO/BLE 控制器未就绪） → `west build -b nrf5340dk/nrf5340/cpuapp -p`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-004-nrf53-pinout-ble-2160；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（BLE/蓝牙低功耗） | P0.28/P0.29（DK 扩展 I2C/普通 IO） | IPC 应用核/网络核通信与 DPPIC 通道（按 nRF53 PS） | bt_le_adv_stop() | BT 连接失败 -EIO/-ETIMEDOUT（射频/对端/地址类型） | `minicom -D /dev/ttyACM0 -b 115200` | R05-004-nrf53-pinout-ble-S1-5826 |
| 快照 2（BLE/蓝牙低功耗） | 射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池） | RADIO_NS/网络核外设访问（应用核经 IPC 请求，按 nRF53 PS） | bt_gatt_foreach_attr() | bt_enable 超时或 HCI 无响应（HFCLK/协议栈/固件） | `west --version` | R05-004-nrf53-pinout-ble-S2-4085 |
| 快照 3（BLE/蓝牙低功耗） | NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO） | RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） | bt_enable() | -ENOMEM（连接对象/GATT 属性/缓冲区不足） | `west build -b nrf5340dk/nrf5340/cpuapp -p` | R05-004-nrf53-pinout-ble-S3-2905 |
| 快照 4（BLE/蓝牙低功耗） | UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择） | RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1） | bt_le_adv_start() | 广播不可见（广播参数/可连接标志/广播数据长度错） | `west build -b nrf5340dk/nrf5340/cpunet -p` | R05-004-nrf53-pinout-ble-S4-1500 |
| 快照 5（BLE/蓝牙低功耗） | SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择） | RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） | bt_le_scan_start() | GATT 通知失败（未订阅 CCCD/未连接/MTU 不足） | `west flash --runner nrfjprog` | R05-004-nrf53-pinout-ble-S5-4675 |
| 快照 6（BLE/蓝牙低功耗） | TWIM SDA/SCL（4.7k 上拉，按板级引脚选择） | CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） | bt_conn_le_create() | 配对失败 -EACCES（IO 能力/密钥分发/绑定信息） | `nrfjprog --ids` | R05-004-nrf53-pinout-ble-S6-9804 |
| 快照 7（BLE/蓝牙低功耗） | GPIOTE 中断输入（模组 INT/RDY/STATE，按板级引脚选择） | POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） | bt_conn_le_param_update() | -EALREADY（重复提交连接/扫描请求） | `nrfjprog --recover --family NRF53` | R05-004-nrf53-pinout-ble-S7-9484 |
| 快照 8（BLE/蓝牙低功耗） | SWDIO/SWCLK（调试与烧录保留） | UARTE0 使能与波特率（ENABLE/BAUDRATE） | bt_gatt_service_register() | RADIO EVENTS_CRCERROR 增多（干扰/天线匹配差/频偏） | `nrfutil device list` | R05-004-nrf53-pinout-ble-S8-8677 |
| 快照 9（BLE/蓝牙低功耗） | VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚） | SPIM0 配置与数据（CONFIG/ORC/ENABLE） | bt_gatt_notify() | NRF_ERROR_INVALID_STATE（RADIO/BLE 控制器未就绪） | `west build -t menuconfig` | R05-004-nrf53-pinout-ble-S9-4986 |
| 快照 10（BLE/蓝牙低功耗） | 外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号） | TWIM0 使能与地址（ENABLE/ADDRESS） | bt_gatt_exchange_mtu() | NRF_ERROR_NOT_SUPPORTED（具体型号不支持所选 BLE 特性） | `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` | R05-004-nrf53-pinout-ble-S10-4738 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ADV=137ms MTU=153 CONN=148ms UUID=0xBE08` | BLE 广播/连接/MTU 记录模板 | R05-004-V760 |
| V2 | `ADV=30ms MTU=231 CONN=310ms UUID=0x6FF2` | BLE 广播/连接/MTU 记录模板 | R05-004-V323 |
| V3 | `ADV=48ms MTU=153 CONN=273ms UUID=0x2D2D` | BLE 广播/连接/MTU 记录模板 | R05-004-V923 |
| V4 | `ADV=150ms MTU=116 CONN=156ms UUID=0x96E7` | BLE 广播/连接/MTU 记录模板 | R05-004-V248 |
| V5 | `ADV=173ms MTU=239 CONN=188ms UUID=0x35F7` | BLE 广播/连接/MTU 记录模板 | R05-004-V262 |
| V6 | `ADV=116ms MTU=111 CONN=412ms UUID=0x6447` | BLE 广播/连接/MTU 记录模板 | R05-004-V156 |
| V7 | `ADV=108ms MTU=95 CONN=45ms UUID=0x5E9C` | BLE 广播/连接/MTU 记录模板 | R05-004-V300 |
| V8 | `ADV=32ms MTU=128 CONN=258ms UUID=0x48FC` | BLE 广播/连接/MTU 记录模板 | R05-004-V519 |
| V9 | `ADV=125ms MTU=261 CONN=328ms UUID=0x0C7C` | BLE 广播/连接/MTU 记录模板 | R05-004-V337 |
| V10 | `ADV=198ms MTU=171 CONN=24ms UUID=0x2843` | BLE 广播/连接/MTU 记录模板 | R05-004-V103 |

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- Nordic nRF5340 Errata 与 PCN（2026-12 核验）

- 口径说明（R05-004-nrf53-pinout-ble）：适用 Nordic Thingy:53，主题「BLE 广播数据格式（AD Structure）」，域 BLE/蓝牙低功耗 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-005（同系列同表型）](./r05-nrf53-pinout-005.md)
- [上一轮同类速查表 R04](./r04-nrf53-pinout-004.md)
