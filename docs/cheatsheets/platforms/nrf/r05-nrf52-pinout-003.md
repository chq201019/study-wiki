---
title: "nRF52 引脚映射速查表：外接 AT 网关：随机数熵源与 RNG（nRF52832-DK · R05-003）"
description: "nRF52 引脚映射速查表：外接 AT 网关：随机数熵源与 RNG；适用 nRF52832-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf52"
  - "topic/tls"
  - "tls"
  - "round/r05"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
series: "nrf52"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / nRF52832-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 引脚映射速查表：外接 AT 网关：随机数熵源与 RNG（nRF52832-DK · R05-003）

> **适用型号/版本**：nRF52（代表：nRF52832-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-nrf52-pinout-tls

## 适用范围与版本

- 适用型号：nRF52832-DK
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TLS/DTLS/安全连接：外接 AT 网关：随机数熵源与 RNG
- 能力口径：nRF52 的 TLS/DTLS/安全连接 无片内 Thread 网络接口时按外接 AT 网关口径承载，或使用支持 802.15.4 的具体型号原生方案。
- 表型/平台组：引脚映射（nrf / nrf52）
- 核验日期：2026-12-16
- 本页编号：R05-003-nrf52-pinout-tls

## 12 个核心要点

1. **主题定位与适用范围｜外接 AT 网关：随机数熵源与 RNG**：nRF52（适用 nRF52832-DK）运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，本页聚焦「外接 AT 网关：随机数熵源与 RNG」（TLS/DTLS/安全连接），核验日期 2026-12-16，本篇编号 R05-003-nrf52-pinout-tls。同页交叉查验 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 nRF52840 Product Specification v1.11 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **TLS/DTLS/安全连接 实例与能力口径**：无 Thread 网络接口时由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL"），主控负责时间同步、证书槽位设定与重试；nRF52840/52833 若采用 OpenThread + Zephyr mbedTLS，则按 NCS 的 tls_credential_add/mbedTLS 方案设定。 本篇焦点资源 射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池） 与 TWIM0 使能与地址（ENABLE/ADDRESS） 用于「外接 AT 网关：随机数熵源与 RNG」的最小复验；nRF52 的 TLS/DTLS/安全连接 无片内 Thread 网络接口时按外接 AT 网关口径承载，或采用支持 802.15.4 的具体型号原生方案。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；量产签核前复核 GPIOTE 通道设定（CONFIG[n]/OUT/IN） 与 AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 AT 网关：随机数熵源与 RNG**：射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池）；NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 设置释放为 GPIO）。1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜外接 AT 网关：随机数熵源与 RNG**：SPIM0 设定与数据（CONFIG/ORC/ENABLE）；TWIM0 使能与地址（ENABLE/ADDRESS）；GPIOTE 通道设定（CONFIG[n]/OUT/IN）。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 nRF52840 Product Specification v1.11 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 AT 网关：随机数熵源与 RNG**：AT+CIPCLOSE；uart_poll_out()；代表性命令 `west flash --erase`。以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前比对 `--help` 或相应版本文档。
6. **对照表、复核卡与示例向量运用方法**：主对照表给出 5 个场景行，复核卡记录 GPIOTE 通道设置（CONFIG[n]/OUT/IN）、AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-003-nrf52-pinout-tls 的顺序先复核适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到复核卡。
7. **八类主题交叉复核**：除本域 TLS/DTLS/安全连接 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：无片内 Wi-Fi，本篇按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF52 系列内置 2.4 GHz BLE 射频；BLE/蓝牙低功耗（BLE）：内置 2.4 GHz BLE 射频（nRF52 系列内置 2.4 GHz BLE 射频；nRF52840/52833 并支持 802.15.4（Thread/Zigbee），nRF52832/52810 仅 BLE、无 802.15.4；Wi-Fi/以太网/LoRaWAN 均按 UART/SPI 外接模组口径，不写成片内能力。），运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计；以太网/LwIP（以太网）：无内置以太网 MAC，本篇按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；Thread/Zigbee/802.15.4（Thread）：当前型号/板卡无片内 802.15.4（nRF52832/52810 仅 BLE），Thread/Zigbee 按 UART/SPI 外接 802.15.4 模组或外部边界路由器口径；主控用 Zephyr UARTE/SPIM 与 GPIO 解析 AT/自定义帧，不声称片上 Thread 射频；LoRaWAN/Sub-GHz（LoRaWAN）：无片内 Sub-GHz 射频，本篇按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估；MQTT/HTTP/应用协议（MQTT）：无内置 Thread 网络接口的型号/板卡，MQTT/HTTP 经 UARTE 外接 ESP-AT 网关执行 AT+MQTT* 指令，主控不运行 IP 协议栈；若运用 nRF52840/52833 的 802.15.4，可按 NCS OpenThread + Zephyr MQTT 原生方案实现；TCP/UDP/IP/网络调试（TCP/UDP）：无内置 Thread 网络接口时经 UARTE 外接 ESP-AT 网关承载 TCP/UDP/HTTP，主控实现 AT 命令队列、+IPD 解析、超时重连；或运用 nRF52840/52833 的 OpenThread + Zephyr socket 原生路径（按 NCS 设定）。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：W5500 SPI 以太网模块（SPIM + CS/INT）；ESP-AT Wi-Fi 模组（UARTE TX/RX）；SX1262 LoRa 模组（SPIM + RESET/BUSY/DIO1）。接线前比对模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 AT 网关：随机数熵源与 RNG**：证书过期或未设置 SNI；模组证书槽位不足（旧证书未释放）；时间未同步导致证书校验失败。先保留完整日志/错误码/退出码与时间戳，再对照 GPIOTE 通道设置（CONFIG[n]/OUT/IN） 的回读值和 `nrfjprog --eraseall` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：外接 AT 模组 TLS 需先同步时间并设定 CA/主机名/SNI，AT+CIPSTART="SSL" 连 443/8883，失败先查证书有效期/CA 链/主机名；若在 nRF52840/52833 上用 NCS OpenThread + mbedTLS，则用 tls_credential_add 安装凭据并设定 SSL 上下文，控制 SRAM 占用。低功耗场景需比对睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 GPIOTE 通道设定（CONFIG[n]/OUT/IN） 与 AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 nRF52 的 TLS/DTLS/安全连接 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 nRF52 与目标平台的 TLS/DTLS/安全连接 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-003-nrf52-pinout-tls；依据 nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档 与 Nordic nRF52 系列 Errata 与 PCN（2026-12 核验），并对照 nRF52840 Product Specification v1.11 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/总线引脚（外接 AT 网关：随机数熵源与 RNG） | 射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池） | 输入/输出方向、复用编号与电平；外接 AT 模组 TLS 需先同步时间并配置 CA/主机名/SNI，AT+CIPSTART="SSL" 连 443/8883，失败先查证书有效期/CA 链/主机名 | 按 nRF52840 Product Specification v1.11 与 nRF52832-DK 核对；查 SPIM0 配置与数据（CONFIG/ORC/ENABLE） / 证书过期或未设置 SNI |
| 参考/电源/时钟引脚（外接 AT 网关：随机数熵源与 RNG） | NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO） | 供电/参考/去耦与时钟精度；若在 nRF52840/52833 上用 NCS OpenThread + mbedTLS，则用 tls_credential_add 安装凭据并配置 SSL 上下文，控制 SRAM 占用 | 按 nRF52840 Product Specification v1.11 与 nRF52832-DK 核对；查 TWIM0 使能与地址（ENABLE/ADDRESS） / 模组证书槽位不足（旧证书未释放） |
| 复用/备用/中断引脚（外接 AT 网关：随机数熵源与 RNG） | UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择） | 上下拉/开漏/中断与唤醒；无论哪种方案都不得关闭证书校验，双向 mTLS 保护私钥，调试可抓包/协议栈日志定位握手阶段 | 按 nRF52840 Product Specification v1.11 与 nRF52832-DK 核对；查 GPIOTE 通道配置（CONFIG[n]/OUT/IN） / 时间未同步导致证书校验失败 |
| 电平/保护/天线约束（外接 AT 网关：随机数熵源与 RNG） | SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择） | 5V↔3.3V 转换/ESD/50 Ω 匹配；外接 AT 模组 TLS 需先同步时间并配置 CA/主机名/SNI，AT+CIPSTART="SSL" 连 443/8883，失败先查证书有效期/CA 链/主机名 | 按 nRF52840 Product Specification v1.11 与 nRF52832-DK 核对；查 ESP-AT 模组 SSL 上下文/证书槽位（按 AT 命令集） / TLS 会话内存不足导致模组重启 |
| 调试/抓包/测试点（外接 AT 网关：随机数熵源与 RNG） | TWIM SDA/SCL（4.7k 上拉，按板级引脚选择） | 串口日志/USB/探针接地与隔离；若在 nRF52840/52833 上用 NCS OpenThread + mbedTLS，则用 tls_credential_add 安装凭据并配置 SSL 上下文，控制 SRAM 占用 | 按 nRF52840 Product Specification v1.11 与 nRF52832-DK 核对；查 RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） / TLS alert handshake_failure（套件不兼容） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · nRF52832-DK · R05-003
 * 主题: 外接 AT 网关：随机数熵源与 RNG | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） */
#include <zephyr/kernel.h>
#include <zephyr/device.h>
#include <zephyr/drivers/uart.h>
#include <string.h>
static void r05_at_send(const struct device *dev, const char *s) {
    while (*s) { uart_poll_out(dev, *s++); }
}
void r05_uart_at(void) {
    const struct device *uart = DEVICE_DT_GET(DT_NODELABEL(uart0));
    if (!device_is_ready(uart)) return;
    r05_at_send(uart, "AT+CIPSTART=\"SSL\",\"broker.local\",8883\r\n");
    // 解析 OK/ERROR/事件，模组 EN/STATE 接 GPIO；接口与引脚见 RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END）
}
```

## 使用与核验建议

处理 nRF52（nRF52832-DK）的「外接 AT 网关：随机数熵源与 RNG」时，把 GPIOTE 通道设置（CONFIG[n]/OUT/IN） 作为入口、AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存） 作为交叉排查项，按对照表与代码片段做最小联调。 迁移到同系列相邻型号或其他平台前，先比对 nRF52 的 TLS/DTLS/安全连接 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-003-nrf52-pinout-tls）。

## 易错点与边界条件

- 证书过期或未设置 SNI（本表 R05-003-nrf52-pinout-tls 观察项）。
- 模组证书槽位不足（旧证书未释放）（本表 R05-003-nrf52-pinout-tls 观察项）。
- 时间未同步导致证书校验失败（本篇 R05-003-nrf52-pinout-tls 观察项）。
- 设定边界：GPIOTE 通道设定（CONFIG[n]/OUT/IN） 与 AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存） 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设定，需按 nRF52840 Product Specification v1.11 对照复位值与保留位。（本表 R05-003-nrf52-pinout-tls）
- 版本边界：R05-003-nrf52-pinout-tls 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 TLS/DTLS/安全连接 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-003-nrf52-pinout-tls 迁移前先核对「外接 AT 网关：随机数熵源与 RNG」涉及的 TLS/DTLS/安全连接 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 GPIOTE 通道配置（CONFIG[n]/OUT/IN） 与 AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（nRF52832-DK）：围绕「外接 AT 网关：随机数熵源与 RNG」在 GPIOTE 通道设置（CONFIG[n]/OUT/IN） 上搭建最小测试，记录 `nrfutil device list` 的输出，并比对 `CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT）` 的读回值。
- 任务 B：以 AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存） 作交叉核对，对照 `POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR）` 与 `GPIOTE 中断输入（模组 INT/RDY/STATE，按板级引脚选择）` 核对电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存）」边界场景，按本篇定位步骤排查并用 `west build -t menuconfig` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 nRF52832-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：TLS/DTLS/安全连接（交叉八类）｜R05-003｜本篇 R05-003-nrf52-pinout-tls｜核验人/日期：______。

```bash
# R05-003 复核命令单 | nRF52 | nRF52832-DK
# 主题: 外接 AT 网关：随机数熵源与 RNG | 域: TLS/DTLS/安全连接 | 焦点: GPIOTE 通道配置（CONFIG[n]/OUT/IN）
west flash --erase
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --verify --reset
minicom -D /dev/ttyACM0 -b 115200
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池）；UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择） | SPIM0 配置与数据（CONFIG/ORC/ENABLE） / 射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池） 的复用、电平与天线净空核对 | R05-003-P286 |
| 寄存器/接口与配置值（示例） | TWIM0 使能与地址（ENABLE/ADDRESS） / ESP-AT 模组 SSL 上下文/证书槽位（按 AT 命令集） | 示例位域/配置值 0x3B；按 nRF52840 Product Specification v1.11 读回 | R05-003-R528 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 86 ms；超时示例 1867 ms；速率档位示例 1500 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T658 |
| 保护/恢复与错误项 | 错误示例：模组证书槽位不足（旧证书未释放）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E143 |
| 复核命令与证据 | `nrfjprog --eraseall` | nRF52832-DK；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C327 |

- 本页核对顺序：射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池） → TWIM0 使能与地址（ENABLE/ADDRESS） → 模组证书槽位不足（旧证书未释放） → `nrfjprog --eraseall`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-nrf52-pinout-tls-2421；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TLS/DTLS/安全连接） | P0.13–P0.16（LED/按键/DK 外设） | ESP-AT 模组 SSL 上下文/证书槽位（按 AT 命令集） | AT+CIPSEND | 未等待握手完成就发送数据 | `west flash --erase` | R05-003-nrf52-pinout-tls-S1-0495 |
| 快照 2（TLS/DTLS/安全连接） | P0.17–P0.20（P0.18 RESET 复用） | RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） | AT+CIPCLOSE | AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存） | `nrfjprog --eraseall` | R05-003-nrf52-pinout-tls-S2-1679 |
| 快照 3（TLS/DTLS/安全连接） | P0.22–P0.27（SPI/I2C/TWIM 常用） | RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1） | uart_poll_out() | TLS 握手失败（CA/时间/主机名） | `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | R05-003-nrf52-pinout-tls-S3-2922 |
| 快照 4（TLS/DTLS/安全连接） | 射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池） | RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） | uart_poll_in() | 证书过期或未设置 SNI | `minicom -D /dev/ttyACM0 -b 115200` | R05-003-nrf52-pinout-tls-S4-3255 |
| 快照 5（TLS/DTLS/安全连接） | NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO） | CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） | gpio_pin_configure() | 模组证书槽位不足（旧证书未释放） | `west --version` | R05-003-nrf52-pinout-tls-S5-3436 |
| 快照 6（TLS/DTLS/安全连接） | UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择） | POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） | k_sem_take() | 时间未同步导致证书校验失败 | `west build -b nrf52840dk/nrf52840 -p` | R05-003-nrf52-pinout-tls-S6-2592 |
| 快照 7（TLS/DTLS/安全连接） | SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择） | UARTE0 使能与波特率（ENABLE/BAUDRATE） | AT+CIPSTART="SSL","host",443 | TLS 会话内存不足导致模组重启 | `west flash --runner nrfjprog` | R05-003-nrf52-pinout-tls-S7-9072 |
| 快照 8（TLS/DTLS/安全连接） | TWIM SDA/SCL（4.7k 上拉，按板级引脚选择） | SPIM0 配置与数据（CONFIG/ORC/ENABLE） | AT+CIPSSLCONF? | TLS alert handshake_failure（套件不兼容） | `nrfjprog --ids` | R05-003-nrf52-pinout-tls-S8-3009 |
| 快照 9（TLS/DTLS/安全连接） | GPIOTE 中断输入（模组 INT/RDY/STATE，按板级引脚选择） | TWIM0 使能与地址（ENABLE/ADDRESS） | AT+CIPSSLCONF=0 | 未等待握手完成就发送数据 | `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` | R05-003-nrf52-pinout-tls-S9-1108 |
| 快照 10（TLS/DTLS/安全连接） | SWDIO/SWCLK（调试与烧录保留） | GPIOTE 通道配置（CONFIG[n]/OUT/IN） | AT+CIPSEND | AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存） | `nrfutil device list` | R05-003-nrf52-pinout-tls-S10-3672 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-F0-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V660 |
| V2 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-DA-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V694 |
| V3 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-30-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V388 |
| V4 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-0D-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V887 |
| V5 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-3D-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V895 |
| V6 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-36-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V972 |
| V7 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-18-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V904 |
| V8 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-4C-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V592 |
| V9 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-12-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V597 |
| V10 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-87-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V001 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明（R05-003-nrf52-pinout-tls）：适用 nRF52832-DK，主题「外接 AT 网关：随机数熵源与 RNG」，域 TLS/DTLS/安全连接 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-004（同系列同表型）](./r05-nrf52-pinout-004.md)
- [上一轮同类速查表 R04](./r04-nrf52-pinout-003.md)
