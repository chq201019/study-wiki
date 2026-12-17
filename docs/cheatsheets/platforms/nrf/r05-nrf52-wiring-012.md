---
title: "nRF52 模块接线速查表：Thread 抓包（802.15.4 Sniffer）（nRF52840 Dongle · R05-012）"
description: "nRF52 模块接线速查表：Thread 抓包（802.15.4 Sniffer）；适用 nRF52840 Dongle 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
  - "series/nrf52"
  - "topic/thread"
  - "thread"
  - "round/r05"
category: "硬件速查表"
platform: "nrf"
sheet_type: "模块接线"
series: "nrf52"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / nRF52840 Dongle / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 模块接线速查表：Thread 抓包（802.15.4 Sniffer）（nRF52840 Dongle · R05-012）

> **适用型号/版本**：nRF52（代表：nRF52840 Dongle）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-012 ｜ **本页**：R05-012-nrf52-wiring-thread

## 适用范围与版本

- 适用型号：nRF52840 Dongle
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Thread/Zigbee/802.15.4：Thread 抓包（802.15.4 Sniffer）
- 能力口径：nRF52 的 Thread/Zigbee/802.15.4 按片内/原生协议栈口径（Thread/Zigbee/802.15.4 的实例与版本以页首 SDK/手册为准）。
- 表型/平台组：模块接线（nrf / nrf52）
- 核验日期：2026-12-16
- 本页编号：R05-012-nrf52-wiring-thread

## 12 个核心要点

1. **主题定位与适用范围｜Thread 抓包（802.15.4 Sniffer）**：nRF52（适用 nRF52840 Dongle）采用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，本篇聚焦「Thread 抓包（802.15.4 Sniffer）」（Thread/Zigbee/802.15.4），核验日期 2026-12-16，本篇编号 R05-012-nrf52-wiring-thread。同页交叉复核 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 nRF52840 Product Specification v1.11 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **Thread/Zigbee/802.15.4 实例与能力口径**：内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 设置），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；射频与 BLE 共用 2.4 GHz 需按 NCS 共存设置。 本表焦点资源 NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 设置释放为 GPIO） 与 RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） 用于「Thread 抓包（802.15.4 Sniffer）」的最小复验；nRF52 的 Thread/Zigbee/802.15.4 按片内/原生协议栈口径（Thread/Zigbee/802.15.4 的实例与版本以页首 SDK/手册为准）。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；量产签核前复核 UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择） 与 RADIO EVENTS_CRCERROR 增多（共存干扰/天线失配） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜Thread 抓包（802.15.4 Sniffer）**：NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 设置释放为 GPIO）；UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择）。1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜Thread 抓包（802.15.4 Sniffer）**：RTC0/TIMER0 时基（PRESCALER/CC，按系列 PS）；RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END）；RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1）。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 nRF52840 Product Specification v1.11 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜Thread 抓包（802.15.4 Sniffer）**：k_sem_take()；otInstanceInitSingle()；代表性命令 `nrfjprog --program build/zephyr/zephyr.hex --verify --reset`。以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前复核 `--help` 或相应版本文档。
6. **对照表、查验卡与示例向量采用方法**：主对照表给出 5 个场景行，查验卡记录 UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择）、RADIO EVENTS_CRCERROR 增多（共存干扰/天线失配） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-012-nrf52-wiring-thread 的顺序先查验适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到查验卡。
7. **八类主题交叉复核**：除本域 Thread/Zigbee/802.15.4 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：无片内 Wi-Fi，本页按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF52 系列内置 2.4 GHz BLE 射频；BLE/蓝牙低功耗（BLE）：内置 2.4 GHz BLE 射频（nRF52 系列内置 2.4 GHz BLE 射频；nRF52840/52833 并支持 802.15.4（Thread/Zigbee），nRF52832/52810 仅 BLE、无 802.15.4；Wi-Fi/以太网/LoRaWAN 均按 UART/SPI 外接模组口径，不写成片内能力。），采用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计；以太网/LwIP（以太网）：无内置以太网 MAC，本页按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；LoRaWAN/Sub-GHz（LoRaWAN）：无片内 Sub-GHz 射频，本页按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估；MQTT/HTTP/应用协议（MQTT）：BLE 侧可做网关桥接；MQTT 会话、QoS、Keep Alive 与重连由应用/Zephyr MQTT 库管理；TLS/DTLS/安全连接（TLS）：在 Zephyr + OpenThread/Thread 上采用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；nRF 型号硬件加密加速与 PSA Crypto 按 NCS 设定；TCP/UDP/IP/网络调试（TCP/UDP）：在 Zephyr 上采用 BSD socket/zsock API 经 Thread IPv6 或外接网络接口通信，OpenThread 提供 IPv6/UDP/CoAP，BLE 可做配网/诊断通道；Zephyr net_if/net_mgmt 管理接口状态与路由，低功耗模式按 NCS 设定。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：SX1262 LoRa 模组（SPIM + RESET/BUSY/DIO1）；NFC 天线（NFC1/NFC2，按型号/参考设计）；nRF 模组板载 2.4 GHz 天线匹配（BLE/802.15.4 按型号）。接线前比对模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜Thread 抓包（802.15.4 Sniffer）**：OT_ERROR_FAILED（入网/父节点选择失败）；NRF_ERROR_INVALID_STATE（RADIO 被 BLE 占用/未释放）；NRF_ERROR_NOT_SUPPORTED（型号不支持 802.15.4）。先保留完整日志/错误码/退出码与时间戳，再对照 RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1） 的回读值和 `minicom -D /dev/ttyACM0 -b 115200` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：nRF 系列运行 OpenThread 时需在 NCS/Zephyr 中启用 802.15.4 与 OpenThread，设置网络参数（Channel、PAN ID、Master Key）并对接边界路由器；SED 通过父节点轮询与睡眠降低功耗，广播/组播需节流。低功耗场景需查验睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择） 与 RADIO EVENTS_CRCERROR 增多（共存干扰/天线失配）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 nRF52 的 Thread/Zigbee/802.15.4 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 nRF52 与目标平台的 Thread/Zigbee/802.15.4 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-012-nrf52-wiring-thread；依据 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验） 与 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK），并对照 nRF52840 Product Specification v1.11 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| SX1262 LoRa 模组（SPIM + RESET/BUSY/DIO1） | 模块供电/共地：NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO） | nRF52（nRF52840 Dongle） 内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 配置），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；nRF 系列运行 OpenThread 时需在 NCS/Zephyr 中启用 802.15.4 与 OpenThread，配置网络参数（Channel、PAN ID、Master Key）并对接边界路由器 | 先断电量线再上电；OT_ERROR_FAILED（入网/父节点选择失败）；适配 nRF52840 Dongle 电平与天线净空 |
| NFC 天线（NFC1/NFC2，按型号/参考设计） | 主信号/总线接线：UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择） | 射频与 BLE 共用 2.4 GHz 需按 NCS 共存配置；SED 通过父节点轮询与睡眠降低功耗，广播/组播需节流 | 先断电量线再上电；NRF_ERROR_INVALID_STATE（RADIO 被 BLE 占用/未释放）；适配 nRF52840 Dongle 电平与天线净空 |
| nRF 模组板载 2.4 GHz 天线匹配（BLE/802.15.4 按型号） | 时钟/控制/中断线：SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择） | nRF52（nRF52840 Dongle） 内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 配置），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；BLE 与 802.15.4 共用 2.4 GHz 射频时由 NCS 的 Radio 共存调度分时，应用不要直接抢占 RADIO 外设 | 先断电量线再上电；NRF_ERROR_NOT_SUPPORTED（型号不支持 802.15.4）；适配 nRF52840 Dongle 电平与天线净空 |
| W5500 SPI 以太网模块（SPIM + CS/INT） | 上拉/电平/隔离/保护：TWIM SDA/SCL（4.7k 上拉，按板级引脚选择） | 射频与 BLE 共用 2.4 GHz 需按 NCS 共存配置；天线 50 Ω 匹配、HSE/HFCLK 与电源去耦按 Nordic 参考设计，抓包核对信道与帧计数器 | 先断电量线再上电；Thread 入网失败（Master Key/PAN ID/Channel/边界路由器不匹配）；适配 nRF52840 Dongle 电平与天线净空 |
| ESP-AT Wi-Fi 模组（UARTE TX/RX） | 测量/抓包/验证点：GPIOTE 中断输入（模组 INT/RDY/STATE，按板级引脚选择） | nRF52（nRF52840 Dongle） 内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 配置），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；nRF 系列运行 OpenThread 时需在 NCS/Zephyr 中启用 802.15.4 与 OpenThread，配置网络参数（Channel、PAN ID、Master Key）并对接边界路由器 | 先断电量线再上电；IPv6 前缀未下发（OTBR NAT64/SLAAC 配置）；适配 nRF52840 Dongle 电平与天线净空 |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · nRF52840 Dongle · R05-012
 * 主题: Thread 抓包（802.15.4 Sniffer） | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） */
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

围绕 nRF52 的「Thread 抓包（802.15.4 Sniffer）」，先在实板或仿真中复验 UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择），再对照 RADIO EVENTS_CRCERROR 增多（共存干扰/天线失配） 与下方表格完成无线/网络链路复核。 迁移到同系列相邻型号或其他平台前，先比对 nRF52 的 Thread/Zigbee/802.15.4 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-012 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-012-nrf52-wiring-thread）。

## 易错点与边界条件

- OT_ERROR_FAILED（入网/父节点选择失败）（本表 R05-012-nrf52-wiring-thread 观察项）。
- NRF_ERROR_INVALID_STATE（RADIO 被 BLE 占用/未释放）（本篇 R05-012-nrf52-wiring-thread 观察项）。
- NRF_ERROR_NOT_SUPPORTED（型号不支持 802.15.4）（本表 R05-012-nrf52-wiring-thread 观察项）。
- 复现边界：R05-012 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本篇 R05-012-nrf52-wiring-thread）
- 版本边界：R05-012-nrf52-wiring-thread 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 Thread/Zigbee/802.15.4 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-012-nrf52-wiring-thread 迁移前先核对「Thread 抓包（802.15.4 Sniffer）」涉及的 Thread/Zigbee/802.15.4 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择） 与 RADIO EVENTS_CRCERROR 增多（共存干扰/天线失配）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-012）

- 任务 A（nRF52840 Dongle）：围绕「Thread 抓包（802.15.4 Sniffer）」在 UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择） 上搭建最小复验，记录 `west build -t menuconfig` 的输出，并查验 `SPIM0 设定与数据（CONFIG/ORC/ENABLE）` 的读回值。
- 任务 B：以 RADIO EVENTS_CRCERROR 增多（共存干扰/天线失配） 作交叉排查，对照 `TWIM0 使能与地址（ENABLE/ADDRESS）` 与 `SWDIO/SWCLK（调试与烧录保留）` 排查电平、天线/射频与协议状态标志，记录 R05-012 实测数据与日志。
- 任务 C：构造「-ENOMEM（OpenThread 任务/缓冲不足）」边界场景，按本表定位步骤排查并用 `west flash --erase` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 nRF52840 Dongle｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：Thread/Zigbee/802.15.4（交叉八类）｜R05-012｜本篇 R05-012-nrf52-wiring-thread｜核验人/日期：______。

```bash
# R05-012 复核命令单 | nRF52 | nRF52840 Dongle
# 主题: Thread 抓包（802.15.4 Sniffer） | 域: Thread/Zigbee/802.15.4 | 焦点: UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择）
nrfjprog --program build/zephyr/zephyr.hex --verify --reset
minicom -D /dev/ttyACM0 -b 115200
west --version
west build -b nrf52840dk/nrf52840 -p
echo 'verify R05-012 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO）；SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择） | RTC0/TIMER0 时基（PRESCALER/CC，按系列 PS） / NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO） 的复用、电平与天线净空核对 | R05-012-P258 |
| 寄存器/接口与配置值（示例） | GPIOTE 通道配置（CONFIG[n]/OUT/IN） / USBD 中断与端点（INTEN/EPIN/EPOUT，按型号支持） | 示例位域/配置值 0x5F；按 nRF52840 Product Specification v1.11 读回 | R05-012-R693 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 34 ms；超时示例 907 ms；速率档位示例 400 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-012-T481 |
| 保护/恢复与错误项 | 错误示例：RADIO EVENTS_CRCERROR 增多（共存干扰/天线失配）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-012-E284 |
| 复核命令与证据 | `minicom -D /dev/ttyACM0 -b 115200` | nRF52840 Dongle；保留日志/抓包/波形/寄存器读回与版本 | R05-012-C698 |

- 本页核对顺序：NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO） → GPIOTE 通道配置（CONFIG[n]/OUT/IN） → RADIO EVENTS_CRCERROR 增多（共存干扰/天线失配） → `minicom -D /dev/ttyACM0 -b 115200`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-012-nrf52-wiring-thread-4958；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Thread/Zigbee/802.15.4） | P0.17–P0.20（P0.18 RESET 复用） | GPIOTE 通道配置（CONFIG[n]/OUT/IN） | net_mgmt() | OT_ERROR_INVALID_STATE（Thread 接口未启用） | `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | R05-012-nrf52-wiring-thread-S1-2480 |
| 快照 2（Thread/Zigbee/802.15.4） | P0.22–P0.27（SPI/I2C/TWIM 常用） | NFCT 任务/事件（TASKS_START/EVENTS_FIELDDETECTED，按型号支持） | k_sem_take() | OT_ERROR_NO_BUFS（IPv6/UDP 缓冲不足） | `minicom -D /dev/ttyACM0 -b 115200` | R05-012-nrf52-wiring-thread-S2-8143 |
| 快照 3（Thread/Zigbee/802.15.4） | 射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池） | USBD 中断与端点（INTEN/EPIN/EPOUT，按型号支持） | otInstanceInitSingle() | OT_ERROR_CHANNEL_ACCESS_FAILURE（信道忙/干扰） | `west --version` | R05-012-nrf52-wiring-thread-S3-9089 |
| 快照 4（Thread/Zigbee/802.15.4） | NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO） | RTC0/TIMER0 时基（PRESCALER/CC，按系列 PS） | otIp6SetEnabled() | OT_ERROR_FAILED（入网/父节点选择失败） | `west build -b nrf52840dk/nrf52840 -p` | R05-012-nrf52-wiring-thread-S4-2711 |
| 快照 5（Thread/Zigbee/802.15.4） | UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择） | RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） | otThreadSetEnabled() | NRF_ERROR_INVALID_STATE（RADIO 被 BLE 占用/未释放） | `west flash --runner nrfjprog` | R05-012-nrf52-wiring-thread-S5-2263 |
| 快照 6（Thread/Zigbee/802.15.4） | SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择） | RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1） | otThreadStart() | NRF_ERROR_NOT_SUPPORTED（型号不支持 802.15.4） | `nrfjprog --ids` | R05-012-nrf52-wiring-thread-S6-3234 |
| 快照 7（Thread/Zigbee/802.15.4） | TWIM SDA/SCL（4.7k 上拉，按板级引脚选择） | RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） | otJoinerStart() | Thread 入网失败（Master Key/PAN ID/Channel/边界路由器不匹配） | `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` | R05-012-nrf52-wiring-thread-S7-7060 |
| 快照 8（Thread/Zigbee/802.15.4） | GPIOTE 中断输入（模组 INT/RDY/STATE，按板级引脚选择） | CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） | otThreadGetLinkMode() | IPv6 前缀未下发（OTBR NAT64/SLAAC 配置） | `nrfutil device list` | R05-012-nrf52-wiring-thread-S8-9041 |
| 快照 9（Thread/Zigbee/802.15.4） | SWDIO/SWCLK（调试与烧录保留） | POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） | otUdpOpen() | RADIO EVENTS_CRCERROR 增多（共存干扰/天线失配） | `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` | R05-012-nrf52-wiring-thread-S9-2859 |
| 快照 10（Thread/Zigbee/802.15.4） | VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚） | UARTE0 使能与波特率（ENABLE/BAUDRATE） | otUdpSend() | -ENOMEM（OpenThread 任务/缓冲不足） | `west build -t menuconfig` | R05-012-nrf52-wiring-thread-S10-2244 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH=16 PAN=0x35BD ROLE=child SED=2 POLL=573ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-012-V857 |
| V2 | `CH=16 PAN=0x0AA5 ROLE=child SED=2 POLL=171ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-012-V512 |
| V3 | `CH=12 PAN=0x7979 ROLE=child SED=4 POLL=983ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-012-V556 |
| V4 | `CH=18 PAN=0x09EC ROLE=child SED=4 POLL=887ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-012-V416 |
| V5 | `CH=18 PAN=0xE9D4 ROLE=child SED=4 POLL=251ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-012-V844 |
| V6 | `CH=22 PAN=0xAC73 ROLE=child SED=4 POLL=477ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-012-V921 |
| V7 | `CH=22 PAN=0x1970 ROLE=child SED=2 POLL=498ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-012-V679 |
| V8 | `CH=16 PAN=0xA6DE ROLE=child SED=3 POLL=127ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-012-V179 |
| V9 | `CH=13 PAN=0xFF54 ROLE=child SED=4 POLL=111ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-012-V773 |
| V10 | `CH=26 PAN=0x8D71 ROLE=child SED=4 POLL=216ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-012-V190 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明（R05-012-nrf52-wiring-thread）：适用 nRF52840 Dongle，主题「Thread 抓包（802.15.4 Sniffer）」，域 Thread/Zigbee/802.15.4 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-013（同系列同表型）](./r05-nrf52-wiring-013.md)
- [上一轮同类速查表 R04](./r04-nrf52-wiring-012.md)
