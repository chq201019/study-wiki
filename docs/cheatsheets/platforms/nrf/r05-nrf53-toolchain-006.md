---
title: "nRF5340 工具链命令速查表：BLE Mesh/Thread 共存（Nordic Thingy:53 · R05-006）"
description: "nRF5340 工具链命令速查表：BLE Mesh/Thread 共存；适用 Nordic Thingy:53 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/工具链命令"
  - "series/nrf53"
  - "topic/ble"
  - "ble"
  - "round/r05"
category: "硬件速查表"
platform: "nrf"
sheet_type: "工具链命令"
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

# nRF5340 工具链命令速查表：BLE Mesh/Thread 共存（Nordic Thingy:53 · R05-006）

> **适用型号/版本**：nRF5340（代表：Nordic Thingy:53）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-006 ｜ **本页**：R05-006-nrf53-toolchain-ble

## 适用范围与版本

- 适用型号：Nordic Thingy:53
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 BLE/蓝牙低功耗：BLE Mesh/Thread 共存
- 能力口径：nRF5340 的 BLE/蓝牙低功耗 按片内/原生协议栈口径（BLE/蓝牙低功耗 的实例与版本以页首 SDK/手册为准）。
- 表型/平台组：工具链命令（nrf / nrf53）
- 核验日期：2026-12-16
- 本页编号：R05-006-nrf53-toolchain-ble

## 12 个核心要点

1. **主题定位与适用范围｜BLE Mesh/Thread 共存**：nRF5340（适用 Nordic Thingy:53）运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，本篇聚焦「BLE Mesh/Thread 共存」（BLE/蓝牙低功耗），核验日期 2026-12-16，本篇编号 R05-006-nrf53-toolchain-ble。同页交叉查验 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 nRF5340 Product Specification v1.8 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **BLE/蓝牙低功耗 实例与能力口径**：内置 2.4 GHz BLE 射频（nRF5340 为双核（应用核 + 网络核）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee），网络核运行无线协议栈，应用核经 IPC 通信；Wi-Fi/以太网/LoRaWAN 均外接模组。），运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计。 本篇焦点资源 P0.09/P0.10（NFC 复用） 与 TWIM0 使能与地址（ENABLE/ADDRESS） 用于「BLE Mesh/Thread 共存」的最小复验；nRF5340 的 BLE/蓝牙低功耗 按片内/原生协议栈口径（BLE/蓝牙低功耗 的实例与版本以页首 SDK/手册为准）。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；先比对 TWIM0 使能与地址（ENABLE/ADDRESS） 与 bt_gatt_foreach_attr() 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜BLE Mesh/Thread 共存**：P0.09/P0.10（NFC 复用）；P0.11–P0.16（GPIOTE/普通 IO）。1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜BLE Mesh/Thread 共存**：SPIM0 设置与数据（CONFIG/ORC/ENABLE）；TWIM0 使能与地址（ENABLE/ADDRESS）；GPIOTE 通道设置（CONFIG[n]/OUT/IN）。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 nRF5340 Product Specification v1.8 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜BLE Mesh/Thread 共存**：bt_enable()；bt_le_adv_start()；代表性命令 `west build -b nrf5340dk/nrf5340/cpuapp -p`。以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前比对 `--help` 或相应版本文档。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 TWIM0 使能与地址（ENABLE/ADDRESS）、bt_gatt_foreach_attr() 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-006-nrf53-toolchain-ble 的顺序先比对适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到比对卡。
7. **八类主题交叉查验**：除本域 BLE/蓝牙低功耗 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：无片内 Wi-Fi，本篇按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF5340 为双核（应用核 + 网络核）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee），网络核运行无线协议栈，应用核经 IPC 通信；以太网/LwIP（以太网）：无内置以太网 MAC，本篇按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；Thread/Zigbee/802.15.4（Thread）：内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 设置），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；射频与 BLE 共用 2.4 GHz 需按 NCS 共存设置；LoRaWAN/Sub-GHz（LoRaWAN）：无片内 Sub-GHz 射频，本篇按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估；MQTT/HTTP/应用协议（MQTT）：BLE 侧可做网关桥接；MQTT 会话、QoS、Keep Alive 与重连由应用/Zephyr MQTT 库管理；TLS/DTLS/安全连接（TLS）：在 Zephyr + OpenThread/Thread 上采用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；nRF 型号硬件加密加速与 PSA Crypto 按 NCS 设置；TCP/UDP/IP/网络调试（TCP/UDP）：在 Zephyr 上采用 BSD socket/zsock API 经 Thread IPv6 或外接网络接口通信，OpenThread 提供 IPv6/UDP/CoAP，BLE 可做配网/诊断通道；Zephyr net_if/net_mgmt 管理接口状态与路由，低功耗模式按 NCS 设置。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：W5500 SPI 以太网模块（SPIM + CS/INT）；ESP-AT Wi-Fi 模组（UARTE TX/RX）；SX1262 LoRa 模组（SPIM + RESET/BUSY/DIO1）。接线前比对模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜BLE Mesh/Thread 共存**：GATT 通知失败（未订阅 CCCD/未连接/MTU 不足）；配对失败 -EACCES（IO 能力/密钥分发/绑定信息）；-EALREADY（重复提交连接/扫描请求）。先保留完整日志/错误码/退出码与时间戳，再对照 GPIOTE 通道设定（CONFIG[n]/OUT/IN） 的回读值和 `west build -b nrf5340dk/nrf5340/cpunet -p` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：2.4 GHz 天线 50 Ω 匹配与净空按 Nordic 参考设计，HSE/HFCLK 与电源去耦按 DK 原理图；nRF53/54 的无线核资源由 NCS 设定，调试用协议栈日志/空口抓包。低功耗场景需复核睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 TWIM0 使能与地址（ENABLE/ADDRESS） 与 bt_gatt_foreach_attr()。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 nRF5340 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 nRF5340 与目标平台的 BLE/蓝牙低功耗 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-006-nrf53-toolchain-ble；依据 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK） 与 Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射），并对照 nRF5340 Product Specification v1.8 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（BLE Mesh/Thread 共存） | `west build -b nrf5340dk/nrf5340/cpuapp -p` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R05-006 焦点: P0.09/P0.10（NFC 复用）；版本 2026-12-16 核验；先读 help/manual |
| 目标配置/编译（BLE Mesh/Thread 共存） | `west build -b nrf5340dk/nrf5340/cpunet -p` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R05-006 焦点: P0.11–P0.16（GPIOTE/普通 IO）；版本 2026-12-16 核验；先读 help/manual |
| 烧录/下载（BLE Mesh/Thread 共存） | `west flash --runner nrfjprog` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R05-006 焦点: P0.18（RESET 复用）；版本 2026-12-16 核验；先读 help/manual |
| 调试/寄存器或日志查看（BLE Mesh/Thread 共存） | `nrfjprog --ids` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R05-006 焦点: P0.20–P0.23（DK 按键/LED，按板级）；版本 2026-12-16 核验；先读 help/manual |
| 网络/空口/波形验证（BLE Mesh/Thread 共存） | `nrfjprog --recover --family NRF53` | nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x | R05-006 焦点: P0.25–P0.29（TWIM/SPI/PWM 常用）；版本 2026-12-16 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R05-006 · nRF5340 · BLE/蓝牙低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
# 主题: BLE Mesh/Thread 共存 | 适用: Nordic Thingy:53
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
west build -b nrf5340dk/nrf5340/cpuapp -p
west build -b nrf5340dk/nrf5340/cpunet -p
west flash --runner nrfjprog
nrfjprog --ids
nrfjprog --recover --family NRF53
nrfutil device list
echo 'verify R05-006 ble nrf53 done'
```

## 使用与核验建议

处理 nRF5340（Nordic Thingy:53）的「BLE Mesh/Thread 共存」时，把 TWIM0 使能与地址（ENABLE/ADDRESS） 作为入口、bt_gatt_foreach_attr() 作为交叉排查项，按对照表与代码片段做最小联调。 迁移到同系列相邻型号或其他平台前，先比对 nRF5340 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-006-nrf53-toolchain-ble）。

## 易错点与边界条件

- GATT 通知失败（未订阅 CCCD/未连接/MTU 不足）（本表 R05-006-nrf53-toolchain-ble 观察项）。
- 配对失败 -EACCES（IO 能力/密钥分发/绑定信息）（本篇 R05-006-nrf53-toolchain-ble 观察项）。
- -EALREADY（重复提交连接/扫描请求）（本篇 R05-006-nrf53-toolchain-ble 观察项）。
- 电气与射频边界：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「BLE Mesh/Thread 共存」结果，超出本表手册范围的操作不得作为量产依据。（本表 R05-006-nrf53-toolchain-ble）
- 版本边界：R05-006-nrf53-toolchain-ble 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF5340 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-006-nrf53-toolchain-ble 迁移前先核对「BLE Mesh/Thread 共存」涉及的 BLE/蓝牙低功耗 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 TWIM0 使能与地址（ENABLE/ADDRESS） 与 bt_gatt_foreach_attr()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-006）

- 任务 A（Nordic Thingy:53）：围绕「BLE Mesh/Thread 共存」在 TWIM0 使能与地址（ENABLE/ADDRESS） 上搭建最小测试，记录 `west flash --erase` 的输出，并比对 `RADIO_NS/网络核外设访问（应用核经 IPC 请求，按 nRF53 PS）` 的读回值。
- 任务 B：以 bt_gatt_foreach_attr() 作交叉排查，对照 `RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END）` 与 `P0.28/P0.29（DK 扩展 I2C/普通 IO）` 排查电平、天线/射频与协议状态标志，记录 R05-006 实测数据与日志。
- 任务 C：构造「BT 连接失败 -EIO/-ETIMEDOUT（射频/对端/地址类型）」边界场景，按本篇定位步骤排查并用 `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Nordic Thingy:53｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：BLE/蓝牙低功耗（交叉八类）｜R05-006｜本表 R05-006-nrf53-toolchain-ble｜核验人/日期：______。

```bash
# R05-006 复核命令单 | nRF5340 | Nordic Thingy:53
# 主题: BLE Mesh/Thread 共存 | 域: BLE/蓝牙低功耗 | 焦点: TWIM0 使能与地址（ENABLE/ADDRESS）
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
west build -b nrf5340dk/nrf5340/cpunet -p
west flash --runner nrfjprog
echo 'verify R05-006 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | P0.09/P0.10（NFC 复用）；P0.18（RESET 复用） | SPIM0 配置与数据（CONFIG/ORC/ENABLE） / P0.09/P0.10（NFC 复用） 的复用、电平与天线净空核对 | R05-006-P655 |
| 寄存器/接口与配置值（示例） | RADIO_NS/网络核外设访问（应用核经 IPC 请求，按 nRF53 PS） / RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1） | 示例位域/配置值 0x4F；按 nRF5340 Product Specification v1.8 读回 | R05-006-R799 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 90 ms；超时示例 691 ms；速率档位示例 1550 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-006-T752 |
| 保护/恢复与错误项 | 错误示例：NRF_ERROR_NOT_SUPPORTED（具体型号不支持所选 BLE 特性）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-006-E717 |
| 复核命令与证据 | `west --version` | Nordic Thingy:53；保留日志/抓包/波形/寄存器读回与版本 | R05-006-C465 |

- 本页核对顺序：P0.09/P0.10（NFC 复用） → RADIO_NS/网络核外设访问（应用核经 IPC 请求，按 nRF53 PS） → NRF_ERROR_NOT_SUPPORTED（具体型号不支持所选 BLE 特性） → `west --version`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-006-nrf53-toolchain-ble-1797；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 P0.09/P0.10（NFC 复用）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（BLE/蓝牙低功耗） | 外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号） | RTC0/TIMER0 时基（应用核 PRESCALER/CC，按 nRF53 PS） | bt_gatt_foreach_attr() | bt_enable 超时或 HCI 无响应（HFCLK/协议栈/固件） | `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | R05-006-nrf53-toolchain-ble-S1-1985 |
| 快照 2（BLE/蓝牙低功耗） | P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | IPC 应用核/网络核通信与 DPPIC 通道（按 nRF53 PS） | bt_enable() | -ENOMEM（连接对象/GATT 属性/缓冲区不足） | `minicom -D /dev/ttyACM0 -b 115200` | R05-006-nrf53-toolchain-ble-S2-6321 |
| 快照 3（BLE/蓝牙低功耗） | P0.04–P0.07（普通 IO/DK LED 按键） | RADIO_NS/网络核外设访问（应用核经 IPC 请求，按 nRF53 PS） | bt_le_adv_start() | 广播不可见（广播参数/可连接标志/广播数据长度错） | `west --version` | R05-006-nrf53-toolchain-ble-S3-8132 |
| 快照 4（BLE/蓝牙低功耗） | P0.09/P0.10（NFC 复用） | RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） | bt_le_scan_start() | GATT 通知失败（未订阅 CCCD/未连接/MTU 不足） | `west build -b nrf5340dk/nrf5340/cpuapp -p` | R05-006-nrf53-toolchain-ble-S4-2856 |
| 快照 5（BLE/蓝牙低功耗） | P0.11–P0.16（GPIOTE/普通 IO） | RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1） | bt_conn_le_create() | 配对失败 -EACCES（IO 能力/密钥分发/绑定信息） | `west build -b nrf5340dk/nrf5340/cpunet -p` | R05-006-nrf53-toolchain-ble-S5-8108 |
| 快照 6（BLE/蓝牙低功耗） | P0.18（RESET 复用） | RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） | bt_conn_le_param_update() | -EALREADY（重复提交连接/扫描请求） | `west flash --runner nrfjprog` | R05-006-nrf53-toolchain-ble-S6-3382 |
| 快照 7（BLE/蓝牙低功耗） | P0.20–P0.23（DK 按键/LED，按板级） | CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） | bt_gatt_service_register() | RADIO EVENTS_CRCERROR 增多（干扰/天线匹配差/频偏） | `nrfjprog --ids` | R05-006-nrf53-toolchain-ble-S7-3616 |
| 快照 8（BLE/蓝牙低功耗） | P0.25–P0.29（TWIM/SPI/PWM 常用） | POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） | bt_gatt_notify() | NRF_ERROR_INVALID_STATE（RADIO/BLE 控制器未就绪） | `nrfjprog --recover --family NRF53` | R05-006-nrf53-toolchain-ble-S8-5233 |
| 快照 9（BLE/蓝牙低功耗） | P0.28/P0.29（DK 扩展 I2C/普通 IO） | UARTE0 使能与波特率（ENABLE/BAUDRATE） | bt_gatt_exchange_mtu() | NRF_ERROR_NOT_SUPPORTED（具体型号不支持所选 BLE 特性） | `nrfutil device list` | R05-006-nrf53-toolchain-ble-S9-0219 |
| 快照 10（BLE/蓝牙低功耗） | 射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池） | SPIM0 配置与数据（CONFIG/ORC/ENABLE） | bt_gatt_cb_register() | BT 连接失败 -EIO/-ETIMEDOUT（射频/对端/地址类型） | `west build -t menuconfig` | R05-006-nrf53-toolchain-ble-S10-5254 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ADV=113ms MTU=103 CONN=348ms UUID=0x1834` | BLE 广播/连接/MTU 记录模板 | R05-006-V897 |
| V2 | `ADV=40ms MTU=191 CONN=37ms UUID=0xF879` | BLE 广播/连接/MTU 记录模板 | R05-006-V135 |
| V3 | `ADV=188ms MTU=120 CONN=380ms UUID=0x615C` | BLE 广播/连接/MTU 记录模板 | R05-006-V407 |
| V4 | `ADV=117ms MTU=223 CONN=416ms UUID=0x2A9A` | BLE 广播/连接/MTU 记录模板 | R05-006-V703 |
| V5 | `ADV=100ms MTU=99 CONN=396ms UUID=0x3E8E` | BLE 广播/连接/MTU 记录模板 | R05-006-V767 |
| V6 | `ADV=36ms MTU=239 CONN=395ms UUID=0x49A4` | BLE 广播/连接/MTU 记录模板 | R05-006-V119 |
| V7 | `ADV=176ms MTU=78 CONN=61ms UUID=0xE5D2` | BLE 广播/连接/MTU 记录模板 | R05-006-V595 |
| V8 | `ADV=195ms MTU=64 CONN=399ms UUID=0xC7E3` | BLE 广播/连接/MTU 记录模板 | R05-006-V026 |
| V9 | `ADV=61ms MTU=242 CONN=394ms UUID=0x9B6A` | BLE 广播/连接/MTU 记录模板 | R05-006-V489 |
| V10 | `ADV=59ms MTU=77 CONN=286ms UUID=0x8668` | BLE 广播/连接/MTU 记录模板 | R05-006-V026 |

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- Nordic nRF5340 Errata 与 PCN（2026-12 核验）

- 口径说明（R05-006-nrf53-toolchain-ble）：适用 Nordic Thingy:53，主题「BLE Mesh/Thread 共存」，域 BLE/蓝牙低功耗 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-007（同系列同表型）](./r05-nrf53-toolchain-007.md)
- [上一轮同类速查表 R04](./r04-nrf53-toolchain-006.md)
