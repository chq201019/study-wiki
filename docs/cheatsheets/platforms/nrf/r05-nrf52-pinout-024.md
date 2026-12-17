---
title: "nRF52 引脚映射速查表：Thread 入网与 Commissioner（Adafruit Feather nRF52840 · R05-024）"
description: "nRF52 引脚映射速查表：Thread 入网与 Commissioner；适用 Adafruit Feather nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf52"
  - "topic/thread"
  - "thread"
  - "round/r05"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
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

# nRF52 引脚映射速查表：Thread 入网与 Commissioner（Adafruit Feather nRF52840 · R05-024）

> **适用型号/版本**：nRF52（代表：Adafruit Feather nRF52840）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-024 ｜ **本页**：R05-024-nrf52-pinout-thread

## 适用范围与版本

- 适用型号：Adafruit Feather nRF52840
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Thread/Zigbee/802.15.4：Thread 入网与 Commissioner
- 能力口径：nRF52 的 Thread/Zigbee/802.15.4 按片内/原生协议栈口径（Thread/Zigbee/802.15.4 的实例与版本以页首 SDK/手册为准）。
- 表型/平台组：引脚映射（nrf / nrf52）
- 核验日期：2026-12-16
- 本页编号：R05-024-nrf52-pinout-thread

## 12 个核心要点

1. **主题定位与适用范围｜Thread 入网与 Commissioner**：nRF52（适用 Adafruit Feather nRF52840）采用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，本页聚焦「Thread 入网与 Commissioner」（Thread/Zigbee/802.15.4），核验日期 2026-12-16，本表编号 R05-024-nrf52-pinout-thread。同页交叉复核 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 nRF52840 Product Specification v1.11 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **Thread/Zigbee/802.15.4 实例与能力口径**：内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 设置），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；射频与 BLE 共用 2.4 GHz 需按 NCS 共存设置。 本篇焦点资源 外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号） 与 SPIM0 设置与数据（CONFIG/ORC/ENABLE） 用于「Thread 入网与 Commissioner」的最小测试；nRF52 的 Thread/Zigbee/802.15.4 按片内/原生协议栈口径（Thread/Zigbee/802.15.4 的实例与版本以页首 SDK/手册为准）。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；调试时优先核实 CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） 与 net_mgmt() 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜Thread 入网与 Commissioner**：外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号）；P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO）。1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜Thread 入网与 Commissioner**：UARTE0 使能与波特率（ENABLE/BAUDRATE）；SPIM0 设定与数据（CONFIG/ORC/ENABLE）；TWIM0 使能与地址（ENABLE/ADDRESS）。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 nRF52840 Product Specification v1.11 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜Thread 入网与 Commissioner**：otThreadGetLinkMode()；otUdpOpen()；代表性命令 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset`。以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前比对 `--help` 或相应版本文档。
6. **对照表、查验卡与示例向量采用方法**：主对照表给出 5 个场景行，查验卡记录 CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT）、net_mgmt() 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-024-nrf52-pinout-thread 的顺序先查验适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到查验卡。
7. **八类主题交叉复核**：除本域 Thread/Zigbee/802.15.4 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：无片内 Wi-Fi，本页按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF52 系列内置 2.4 GHz BLE 射频；BLE/蓝牙低功耗（BLE）：内置 2.4 GHz BLE 射频（nRF52 系列内置 2.4 GHz BLE 射频；nRF52840/52833 并支持 802.15.4（Thread/Zigbee），nRF52832/52810 仅 BLE、无 802.15.4；Wi-Fi/以太网/LoRaWAN 均按 UART/SPI 外接模组口径，不写成片内能力。），采用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计；以太网/LwIP（以太网）：无内置以太网 MAC，本页按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；LoRaWAN/Sub-GHz（LoRaWAN）：无片内 Sub-GHz 射频，本页按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估；MQTT/HTTP/应用协议（MQTT）：BLE 侧可做网关桥接；MQTT 会话、QoS、Keep Alive 与重连由应用/Zephyr MQTT 库管理；TLS/DTLS/安全连接（TLS）：在 Zephyr + OpenThread/Thread 上采用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；nRF 型号硬件加密加速与 PSA Crypto 按 NCS 设置；TCP/UDP/IP/网络调试（TCP/UDP）：在 Zephyr 上采用 BSD socket/zsock API 经 Thread IPv6 或外接网络接口通信，OpenThread 提供 IPv6/UDP/CoAP，BLE 可做配网/诊断通道；Zephyr net_if/net_mgmt 管理接口状态与路由，低功耗模式按 NCS 设置。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：ESP-AT Wi-Fi 模组（UARTE TX/RX）；SX1262 LoRa 模组（SPIM + RESET/BUSY/DIO1）；NFC 天线（NFC1/NFC2，按型号/参考设计）。接线前查验模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜Thread 入网与 Commissioner**：IPv6 前缀未下发（OTBR NAT64/SLAAC 设定）；RADIO EVENTS_CRCERROR 增多（共存干扰/天线失配）；-ENOMEM（OpenThread 任务/缓冲不足）。先保留完整日志/错误码/退出码与时间戳，再对照 TWIM0 使能与地址（ENABLE/ADDRESS） 的回读值和 `nrfutil device list` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：nRF 系列运行 OpenThread 时需在 NCS/Zephyr 中启用 802.15.4 与 OpenThread，设置网络参数（Channel、PAN ID、Master Key）并对接边界路由器；SED 通过父节点轮询与睡眠降低功耗，广播/组播需节流。低功耗场景需查验睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） 与 net_mgmt()。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 nRF52 的 Thread/Zigbee/802.15.4 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 nRF52 与目标平台的 Thread/Zigbee/802.15.4 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-024-nrf52-pinout-thread；依据 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档，并对照 nRF52840 Product Specification v1.11 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/总线引脚（Thread 入网与 Commissioner） | 外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号） | 输入/输出方向、复用编号与电平；nRF 系列运行 OpenThread 时需在 NCS/Zephyr 中启用 802.15.4 与 OpenThread，配置网络参数（Channel、PAN ID、Master Key）并对接边界路由器 | 按 nRF52840 Product Specification v1.11 与 Adafruit Feather nRF52840 核对；查 UARTE0 使能与波特率（ENABLE/BAUDRATE） / IPv6 前缀未下发（OTBR NAT64/SLAAC 配置） |
| 参考/电源/时钟引脚（Thread 入网与 Commissioner） | P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | 供电/参考/去耦与时钟精度；SED 通过父节点轮询与睡眠降低功耗，广播/组播需节流 | 按 nRF52840 Product Specification v1.11 与 Adafruit Feather nRF52840 核对；查 SPIM0 配置与数据（CONFIG/ORC/ENABLE） / RADIO EVENTS_CRCERROR 增多（共存干扰/天线失配） |
| 复用/备用/中断引脚（Thread 入网与 Commissioner） | P0.02（AIN0，SAADC 输入） | 上下拉/开漏/中断与唤醒；BLE 与 802.15.4 共用 2.4 GHz 射频时由 NCS 的 Radio 共存调度分时，应用不要直接抢占 RADIO 外设 | 按 nRF52840 Product Specification v1.11 与 Adafruit Feather nRF52840 核对；查 TWIM0 使能与地址（ENABLE/ADDRESS） / -ENOMEM（OpenThread 任务/缓冲不足） |
| 电平/保护/天线约束（Thread 入网与 Commissioner） | P0.05–P0.08（GPIOTE/普通 IO） | 5V↔3.3V 转换/ESD/50 Ω 匹配；天线 50 Ω 匹配、HSE/HFCLK 与电源去耦按 Nordic 参考设计，抓包核对信道与帧计数器 | 按 nRF52840 Product Specification v1.11 与 Adafruit Feather nRF52840 核对；查 GPIOTE 通道配置（CONFIG[n]/OUT/IN） / OT_ERROR_INVALID_STATE（Thread 接口未启用） |
| 调试/抓包/测试点（Thread 入网与 Commissioner） | P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | 串口日志/USB/探针接地与隔离；nRF 系列运行 OpenThread 时需在 NCS/Zephyr 中启用 802.15.4 与 OpenThread，配置网络参数（Channel、PAN ID、Master Key）并对接边界路由器 | 按 nRF52840 Product Specification v1.11 与 Adafruit Feather nRF52840 核对；查 NFCT 任务/事件（TASKS_START/EVENTS_FIELDDETECTED，按型号支持） / OT_ERROR_NO_BUFS（IPv6/UDP 缓冲不足） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · Adafruit Feather nRF52840 · R05-024
 * 主题: Thread 入网与 Commissioner | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） */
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

阅读本篇后可按 Adafruit Feather nRF52840 的「Thread 入网与 Commissioner」核对清单查验 CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） 与 net_mgmt()，防止把其他系列或旧版 SDK 的射频/协议设置套用到本篇对象。 迁移到同系列相邻型号或其他平台前，先查验 nRF52 的 Thread/Zigbee/802.15.4 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-024 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-024-nrf52-pinout-thread）。

## 易错点与边界条件

- IPv6 前缀未下发（OTBR NAT64/SLAAC 设定）（本表 R05-024-nrf52-pinout-thread 观察项）。
- RADIO EVENTS_CRCERROR 增多（共存干扰/天线失配）（本篇 R05-024-nrf52-pinout-thread 观察项）。
- -ENOMEM（OpenThread 任务/缓冲不足）（本表 R05-024-nrf52-pinout-thread 观察项）。
- 电气边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） 的驱动能力、上下拉、耐压与天线匹配按本篇数据手册复核，实板异常先断电量测再上电。（本篇 R05-024-nrf52-pinout-thread）
- 版本边界：R05-024-nrf52-pinout-thread 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 Thread/Zigbee/802.15.4 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-024-nrf52-pinout-thread 迁移前先核对「Thread 入网与 Commissioner」涉及的 Thread/Zigbee/802.15.4 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） 与 net_mgmt()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-024）

- 任务 A（Adafruit Feather nRF52840）：围绕「Thread 入网与 Commissioner」在 CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） 上搭建最小测试，记录 `west --version` 的输出，并复核 `RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END）` 的读回值。
- 任务 B：以 net_mgmt() 作交叉核对，对照 `RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1）` 与 `P0.11（按钮/普通 IO 常用）` 核对电平、天线/射频与协议状态标志，记录 R05-024 实测数据与日志。
- 任务 C：构造「OT_ERROR_FAILED（入网/父节点选择失败）」边界场景，按本篇定位步骤排查并用 `west flash --runner nrfjprog` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Adafruit Feather nRF52840｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：Thread/Zigbee/802.15.4（交叉八类）｜R05-024｜本篇 R05-024-nrf52-pinout-thread｜核验人/日期：______。

```bash
# R05-024 复核命令单 | nRF52 | Adafruit Feather nRF52840
# 主题: Thread 入网与 Commissioner | 域: Thread/Zigbee/802.15.4 | 焦点: CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT）
nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset
nrfutil device list
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -t menuconfig
echo 'verify R05-024 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号）；P0.02（AIN0，SAADC 输入） | UARTE0 使能与波特率（ENABLE/BAUDRATE） / 外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号） 的复用、电平与天线净空核对 | R05-024-P156 |
| 寄存器/接口与配置值（示例） | RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） / POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） | 示例位域/配置值 0x21；按 nRF52840 Product Specification v1.11 读回 | R05-024-R289 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 99 ms；超时示例 1914 ms；速率档位示例 1350 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-024-T032 |
| 保护/恢复与错误项 | 错误示例：OT_ERROR_CHANNEL_ACCESS_FAILURE（信道忙/干扰）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-024-E965 |
| 复核命令与证据 | `nrfutil device list` | Adafruit Feather nRF52840；保留日志/抓包/波形/寄存器读回与版本 | R05-024-C013 |

- 本页核对顺序：外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号） → RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） → OT_ERROR_CHANNEL_ACCESS_FAILURE（信道忙/干扰） → `nrfutil device list`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-024-nrf52-pinout-thread-8778；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Thread/Zigbee/802.15.4） | GPIOTE 中断输入（模组 INT/RDY/STATE，按板级引脚选择） | RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） | otJoinerStart() | NRF_ERROR_INVALID_STATE（RADIO 被 BLE 占用/未释放） | `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` | R05-024-nrf52-pinout-thread-S1-9261 |
| 快照 2（Thread/Zigbee/802.15.4） | SWDIO/SWCLK（调试与烧录保留） | CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） | otThreadGetLinkMode() | NRF_ERROR_NOT_SUPPORTED（型号不支持 802.15.4） | `nrfutil device list` | R05-024-nrf52-pinout-thread-S2-9913 |
| 快照 3（Thread/Zigbee/802.15.4） | VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚） | POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） | otUdpOpen() | Thread 入网失败（Master Key/PAN ID/Channel/边界路由器不匹配） | `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` | R05-024-nrf52-pinout-thread-S3-8622 |
| 快照 4（Thread/Zigbee/802.15.4） | 外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号） | UARTE0 使能与波特率（ENABLE/BAUDRATE） | otUdpSend() | IPv6 前缀未下发（OTBR NAT64/SLAAC 配置） | `west build -t menuconfig` | R05-024-nrf52-pinout-thread-S4-6940 |
| 快照 5（Thread/Zigbee/802.15.4） | P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | SPIM0 配置与数据（CONFIG/ORC/ENABLE） | otUdpBind() | RADIO EVENTS_CRCERROR 增多（共存干扰/天线失配） | `west build -p always` | R05-024-nrf52-pinout-thread-S5-0247 |
| 快照 6（Thread/Zigbee/802.15.4） | P0.02（AIN0，SAADC 输入） | TWIM0 使能与地址（ENABLE/ADDRESS） | net_if_up() | -ENOMEM（OpenThread 任务/缓冲不足） | `west flash --erase` | R05-024-nrf52-pinout-thread-S6-8751 |
| 快照 7（Thread/Zigbee/802.15.4） | P0.05–P0.08（GPIOTE/普通 IO） | GPIOTE 通道配置（CONFIG[n]/OUT/IN） | net_mgmt() | OT_ERROR_INVALID_STATE（Thread 接口未启用） | `nrfjprog --eraseall` | R05-024-nrf52-pinout-thread-S7-2194 |
| 快照 8（Thread/Zigbee/802.15.4） | P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | NFCT 任务/事件（TASKS_START/EVENTS_FIELDDETECTED，按型号支持） | k_sem_take() | OT_ERROR_NO_BUFS（IPv6/UDP 缓冲不足） | `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | R05-024-nrf52-pinout-thread-S8-4567 |
| 快照 9（Thread/Zigbee/802.15.4） | P0.11（按钮/普通 IO 常用） | USBD 中断与端点（INTEN/EPIN/EPOUT，按型号支持） | otInstanceInitSingle() | OT_ERROR_CHANNEL_ACCESS_FAILURE（信道忙/干扰） | `minicom -D /dev/ttyACM0 -b 115200` | R05-024-nrf52-pinout-thread-S9-6909 |
| 快照 10（Thread/Zigbee/802.15.4） | P0.13–P0.16（LED/按键/DK 外设） | RTC0/TIMER0 时基（PRESCALER/CC，按系列 PS） | otIp6SetEnabled() | OT_ERROR_FAILED（入网/父节点选择失败） | `west --version` | R05-024-nrf52-pinout-thread-S10-6282 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH=17 PAN=0xF484 ROLE=child SED=2 POLL=558ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-024-V405 |
| V2 | `CH=24 PAN=0xE3F1 ROLE=child SED=3 POLL=862ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-024-V329 |
| V3 | `CH=13 PAN=0x17C5 ROLE=child SED=3 POLL=910ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-024-V075 |
| V4 | `CH=25 PAN=0xF8FD ROLE=child SED=3 POLL=208ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-024-V660 |
| V5 | `CH=13 PAN=0xCF67 ROLE=child SED=1 POLL=946ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-024-V521 |
| V6 | `CH=11 PAN=0x96C1 ROLE=child SED=3 POLL=679ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-024-V306 |
| V7 | `CH=17 PAN=0xDCD3 ROLE=child SED=4 POLL=371ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-024-V115 |
| V8 | `CH=22 PAN=0x08EA ROLE=child SED=4 POLL=343ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-024-V473 |
| V9 | `CH=26 PAN=0x9E71 ROLE=child SED=4 POLL=145ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-024-V285 |
| V10 | `CH=22 PAN=0x58F3 ROLE=child SED=2 POLL=609ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-024-V038 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明（R05-024-nrf52-pinout-thread）：适用 Adafruit Feather nRF52840，主题「Thread 入网与 Commissioner」，域 Thread/Zigbee/802.15.4 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-025（同系列同表型）](./r05-nrf52-pinout-025.md)
- [上一轮同类速查表 R04](./r04-nrf52-pinout-024.md)
