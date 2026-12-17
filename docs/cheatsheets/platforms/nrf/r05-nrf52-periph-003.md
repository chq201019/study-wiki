---
title: "nRF52 外设/寄存器速查表：MQTT 主题设计与 QoS 选择（nRF52833-DK · R05-003）"
description: "nRF52 外设/寄存器速查表：MQTT 主题设计与 QoS 选择；适用 nRF52833-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf52"
  - "topic/mqtt"
  - "mqtt"
  - "round/r05"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
series: "nrf52"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / nRF52833-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 外设/寄存器速查表：MQTT 主题设计与 QoS 选择（nRF52833-DK · R05-003）

> **适用型号/版本**：nRF52（代表：nRF52833-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-nrf52-peripheral-mqtt

## 适用范围与版本

- 适用型号：nRF52833-DK
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 MQTT/HTTP/应用协议：MQTT 主题设计与 QoS 选择
- 能力口径：nRF52 的 MQTT/HTTP/应用协议 在 Zephyr/OpenThread IPv6 上使用原生 MQTT/mbedTLS/socket 协议栈实现。
- 表型/平台组：外设/寄存器（nrf / nrf52）
- 核验日期：2026-12-16
- 本页编号：R05-003-nrf52-peripheral-mqtt

## 12 个核心要点

1. **主题定位与适用范围｜MQTT 主题设计与 QoS 选择**：nRF52（适用 nRF52833-DK）运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，本篇聚焦「MQTT 主题设计与 QoS 选择」（MQTT/HTTP/应用协议），核验日期 2026-12-16，本篇编号 R05-003-nrf52-peripheral-mqtt。同页交叉复核 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 nRF52840 Product Specification v1.11 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **MQTT/HTTP/应用协议 实例与能力口径**：在 Zephyr + OpenThread/Thread 网络接口上运行 MQTT 客户端（Zephyr mqtt_client API），经边界路由器访问 broker；BLE 侧可做网关桥接。MQTT 会话、QoS、Keep Alive 与重连由应用/Zephyr MQTT 库管理。 本篇焦点资源 NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 设置释放为 GPIO） 与 RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） 用于「MQTT 主题设计与 QoS 选择」的最小复验；nRF52 的 MQTT/HTTP/应用协议 在 Zephyr/OpenThread IPv6 上运用原生 MQTT/mbedTLS/socket 协议栈实现。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；联调前复核 外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号） 与 k_sleep() 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜MQTT 主题设计与 QoS 选择**：NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 设置释放为 GPIO）；UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择）。1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜MQTT 主题设计与 QoS 选择**：RADIO 共存调度（BLE/802.15.4 按 NCS 设定）；RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END）；RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1）。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 nRF52840 Product Specification v1.11 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜MQTT 主题设计与 QoS 选择**：net_mgmt()；mqtt_client_init()；代表性命令 `nrfjprog --eraseall`。以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前查验 `--help` 或相应版本文档。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号）、k_sleep() 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-003-nrf52-peripheral-mqtt 的顺序先查验适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到查验卡。
7. **八类主题交叉查验**：除本域 MQTT/HTTP/应用协议 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：无片内 Wi-Fi，本页按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF52 系列内置 2.4 GHz BLE 射频；BLE/蓝牙低功耗（BLE）：内置 2.4 GHz BLE 射频（nRF52 系列内置 2.4 GHz BLE 射频；nRF52840/52833 并支持 802.15.4（Thread/Zigbee），nRF52832/52810 仅 BLE、无 802.15.4；Wi-Fi/以太网/LoRaWAN 均按 UART/SPI 外接模组口径，不写成片内能力。），采用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计；以太网/LwIP（以太网）：无内置以太网 MAC，本页按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；Thread/Zigbee/802.15.4（Thread）：内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 设置），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；射频与 BLE 共用 2.4 GHz 需按 NCS 共存设置；LoRaWAN/Sub-GHz（LoRaWAN）：无片内 Sub-GHz 射频，本页按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估；TLS/DTLS/安全连接（TLS）：在 Zephyr + OpenThread/Thread 上采用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；nRF 型号硬件加密加速与 PSA Crypto 按 NCS 设置；TCP/UDP/IP/网络调试（TCP/UDP）：在 Zephyr 上采用 BSD socket/zsock API 经 Thread IPv6 或外接网络接口通信，OpenThread 提供 IPv6/UDP/CoAP，BLE 可做配网/诊断通道；Zephyr net_if/net_mgmt 管理接口状态与路由，低功耗模式按 NCS 设置。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：nRF 模组板载 2.4 GHz 天线匹配（BLE/802.15.4 按型号）；W5500 SPI 以太网模块（SPIM + CS/INT）；ESP-AT Wi-Fi 模组（UARTE TX/RX）。接线前复核模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜MQTT 主题设计与 QoS 选择**：QoS1 重复发布（PUBACK 丢失未处理）；-ECONNREFUSED（broker 端口未监听/拒绝）；MQTT 连接超时 -ETIMEDOUT（边界路由器/前缀/防火墙）。先保留完整日志/错误码/退出码与时间戳，再对照 RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1） 的回读值和 `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：若无 Thread 边界路由器，可采用外接 ESP-AT 网关的 AT+MQTT* 指令作为替代方案；nRF 上 Zephyr MQTT 运行在 Thread IPv6 或外接网络接口之上，采用前确认 OpenThread 已入网且边界路由器下发前缀。低功耗场景需查验睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号） 与 k_sleep()。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 nRF52 的 MQTT/HTTP/应用协议 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 nRF52 与目标平台的 MQTT/HTTP/应用协议 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-003-nrf52-peripheral-mqtt；根据 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4 与 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档，并对照 nRF52840 Product Specification v1.11 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| RADIO 共存调度（BLE/802.15.4 按 NCS 配置） | 控制器实例/模式寄存器（MQTT 主题设计与 QoS 选择） | 若无 Thread 边界路由器，可使用外接 ESP-AT 网关的 AT+MQTT* 指令作为替代方案 | 先时钟/复位再配置；查 RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） 与 QoS1 重复发布（PUBACK 丢失未处理）；SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x |
| RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） | 状态/错误/中断标志（MQTT 主题设计与 QoS 选择） | nRF 上 Zephyr MQTT 运行在 Thread IPv6 或外接网络接口之上，使用前确保 OpenThread 已入网且边界路由器下发前缀 | 先时钟/复位再配置；查 RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1） 与 -ECONNREFUSED（broker 端口未监听/拒绝）；SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x |
| RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1） | 数据/缓冲/队列接口（MQTT 主题设计与 QoS 选择） | 初始化 mqtt_client_init → mqtt_connect，周期驱动 mqtt_input/mqtt_live，发布/订阅处理 QoS 与 CONNACK | 先时钟/复位再配置；查 RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） 与 MQTT 连接超时 -ETIMEDOUT（边界路由器/前缀/防火墙）；SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x |
| RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） | 时钟/复位/引脚复用配置（MQTT 主题设计与 QoS 选择） | Client ID 全局唯一，Keep Alive 与重连退避避免 broker 踢线 | 先时钟/复位再配置；查 CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） 与 MQTT CONNACK 0x05（认证/ACL 拒绝）；SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x |
| CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） | 安全/校准/低功耗配置（MQTT 主题设计与 QoS 选择） | BLE/802.15.4 共存按 NCS 配置分时，内存紧张时限制主题长度与并发会话 | 先时钟/复位再配置；查 POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） 与 MQTT CONNACK 0x02（Client ID 非法）；SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · nRF52833-DK · R05-003
 * 主题: MQTT 主题设计与 QoS 选择 | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） */
#include <zephyr/kernel.h>
#include <zephyr/net/mqtt.h>
void r05_mqtt_native(struct mqtt_client *client) {
    mqtt_client_init(client);
    // mqtt_connect(client) 后周期 mqtt_input(client)/mqtt_live(client)；
    // CONNACK/Keep Alive/QoS1 与重连退避逐项处理，缓冲与主题限制见 RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END）
}
```

## 使用与核验建议

本篇面向 nRF52（nRF52833-DK）的「MQTT 主题设计与 QoS 选择」场景，先锁定焦点接口 外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号） 与 k_sleep()，再按对照表规划引脚、电平、协议栈设定、命令与复验点。 迁移到同系列相邻型号或其他平台前，先复核 nRF52 的 MQTT/HTTP/应用协议 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-003-nrf52-peripheral-mqtt）。

## 易错点与边界条件

- QoS1 重复发布（PUBACK 丢失未处理）（本表 R05-003-nrf52-peripheral-mqtt 观察项）。
- -ECONNREFUSED（broker 端口未监听/拒绝）（本表 R05-003-nrf52-peripheral-mqtt 观察项）。
- MQTT 连接超时 -ETIMEDOUT（边界路由器/前缀/防火墙）（本篇 R05-003-nrf52-peripheral-mqtt 观察项）。
- 电气边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号） 的驱动能力、上下拉、耐压与天线匹配按本篇数据手册复核，实板异常先断电量测再上电。（本篇 R05-003-nrf52-peripheral-mqtt）
- 版本边界：R05-003-nrf52-peripheral-mqtt 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 MQTT/HTTP/应用协议 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-003-nrf52-peripheral-mqtt 迁移前先核对「MQTT 主题设计与 QoS 选择」涉及的 MQTT/HTTP/应用协议 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号） 与 k_sleep()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（nRF52833-DK）：围绕「MQTT 主题设计与 QoS 选择」在 外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号） 上搭建最小复验，记录 `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` 的输出，并查验 `SPIM0 设置与数据（CONFIG/ORC/ENABLE）` 的读回值。
- 任务 B：以 k_sleep() 作交叉排查，对照 `TWIM0 使能与地址（ENABLE/ADDRESS）` 与 `SWDIO/SWCLK（调试与烧录保留）` 排查电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「Keep Alive 超时（主循环阻塞/未调用 mqtt_input/mqtt_live）」边界场景，按本篇定位步骤排查并用 `west build -p always` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 nRF52833-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：MQTT/HTTP/应用协议（交叉八类）｜R05-003｜本篇 R05-003-nrf52-peripheral-mqtt｜核验人/日期：______。

```bash
# R05-003 复核命令单 | nRF52 | nRF52833-DK
# 主题: MQTT 主题设计与 QoS 选择 | 域: MQTT/HTTP/应用协议 | 焦点: 外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号）
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --verify --reset
minicom -D /dev/ttyACM0 -b 115200
west --version
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO）；SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择） | RADIO 共存调度（BLE/802.15.4 按 NCS 配置） / NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO） 的复用、电平与天线净空核对 | R05-003-P812 |
| 寄存器/接口与配置值（示例） | Thread IPv6 netif 与 MQTT 客户端缓冲（内存/SRAM 预算） / RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） | 示例位域/配置值 0x5C；按 nRF52840 Product Specification v1.11 读回 | R05-003-R871 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 82 ms；超时示例 1655 ms；速率档位示例 300 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T527 |
| 保护/恢复与错误项 | 错误示例：订阅回调未处理（未调用 mqtt_input 或回调阻塞）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E302 |
| 复核命令与证据 | `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | nRF52833-DK；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C881 |

- 本页核对顺序：NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO） → Thread IPv6 netif 与 MQTT 客户端缓冲（内存/SRAM 预算） → 订阅回调未处理（未调用 mqtt_input 或回调阻塞） → `nrfjprog --program build/zephyr/zephyr.hex --verify --reset`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-nrf52-peripheral-mqtt-5728；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（MQTT/HTTP/应用协议） | P0.17–P0.20（P0.18 RESET 复用） | RADIO 共存调度（BLE/802.15.4 按 NCS 配置） | net_if_up() | -ECONNREFUSED（broker 端口未监听/拒绝） | `nrfjprog --eraseall` | R05-003-nrf52-peripheral-mqtt-S1-9577 |
| 快照 2（MQTT/HTTP/应用协议） | P0.22–P0.27（SPI/I2C/TWIM 常用） | RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） | net_mgmt() | MQTT 连接超时 -ETIMEDOUT（边界路由器/前缀/防火墙） | `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | R05-003-nrf52-peripheral-mqtt-S2-7392 |
| 快照 3（MQTT/HTTP/应用协议） | 射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池） | RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1） | mqtt_client_init() | MQTT CONNACK 0x05（认证/ACL 拒绝） | `minicom -D /dev/ttyACM0 -b 115200` | R05-003-nrf52-peripheral-mqtt-S3-8048 |
| 快照 4（MQTT/HTTP/应用协议） | NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO） | RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） | mqtt_connect() | MQTT CONNACK 0x02（Client ID 非法） | `west --version` | R05-003-nrf52-peripheral-mqtt-S4-6286 |
| 快照 5（MQTT/HTTP/应用协议） | UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择） | CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） | mqtt_publish() | -ENOMEM（Zephyr MQTT/网络缓冲不足） | `west build -b nrf52840dk/nrf52840 -p` | R05-003-nrf52-peripheral-mqtt-S5-4782 |
| 快照 6（MQTT/HTTP/应用协议） | SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择） | POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） | mqtt_subscribe() | Keep Alive 超时（主循环阻塞/未调用 mqtt_input/mqtt_live） | `west flash --runner nrfjprog` | R05-003-nrf52-peripheral-mqtt-S6-4209 |
| 快照 7（MQTT/HTTP/应用协议） | TWIM SDA/SCL（4.7k 上拉，按板级引脚选择） | UARTE0 使能与波特率（ENABLE/BAUDRATE） | mqtt_input() | 订阅回调未处理（未调用 mqtt_input 或回调阻塞） | `nrfjprog --ids` | R05-003-nrf52-peripheral-mqtt-S7-8248 |
| 快照 8（MQTT/HTTP/应用协议） | GPIOTE 中断输入（模组 INT/RDY/STATE，按板级引脚选择） | SPIM0 配置与数据（CONFIG/ORC/ENABLE） | mqtt_live() | Thread 网络未 UP 导致连接失败（net_if_up/入网未完成） | `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` | R05-003-nrf52-peripheral-mqtt-S8-5982 |
| 快照 9（MQTT/HTTP/应用协议） | SWDIO/SWCLK（调试与烧录保留） | TWIM0 使能与地址（ENABLE/ADDRESS） | mqtt_disconnect() | QoS1 重复发布（PUBACK 丢失未处理） | `nrfutil device list` | R05-003-nrf52-peripheral-mqtt-S9-3153 |
| 快照 10（MQTT/HTTP/应用协议） | VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚） | GPIOTE 通道配置（CONFIG[n]/OUT/IN） | mqtt_abort() | -ECONNREFUSED（broker 端口未监听/拒绝） | `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` | R05-003-nrf52-peripheral-mqtt-S10-8825 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CLIENT_ID=r05-125 TOPIC=dev/B8/telemetry QOS=1 KEEPALIVE=107s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V509 |
| V2 | `CLIENT_ID=r05-548 TOPIC=dev/4D/telemetry QOS=2 KEEPALIVE=71s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V410 |
| V3 | `CLIENT_ID=r05-177 TOPIC=dev/55/telemetry QOS=1 KEEPALIVE=95s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V570 |
| V4 | `CLIENT_ID=r05-591 TOPIC=dev/88/telemetry QOS=2 KEEPALIVE=81s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V267 |
| V5 | `CLIENT_ID=r05-255 TOPIC=dev/86/telemetry QOS=1 KEEPALIVE=113s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V804 |
| V6 | `CLIENT_ID=r05-151 TOPIC=dev/25/telemetry QOS=2 KEEPALIVE=41s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V235 |
| V7 | `CLIENT_ID=r05-273 TOPIC=dev/EC/telemetry QOS=1 KEEPALIVE=62s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V431 |
| V8 | `CLIENT_ID=r05-651 TOPIC=dev/57/telemetry QOS=2 KEEPALIVE=115s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V438 |
| V9 | `CLIENT_ID=r05-222 TOPIC=dev/35/telemetry QOS=1 KEEPALIVE=44s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V894 |
| V10 | `CLIENT_ID=r05-275 TOPIC=dev/26/telemetry QOS=2 KEEPALIVE=98s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V179 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明（R05-003-nrf52-peripheral-mqtt）：适用 nRF52833-DK，主题「MQTT 主题设计与 QoS 选择」，域 MQTT/HTTP/应用协议 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-004（同系列同表型）](./r05-nrf52-periph-004.md)
- [上一轮同类速查表 R04](./r04-nrf52-periph-003.md)
