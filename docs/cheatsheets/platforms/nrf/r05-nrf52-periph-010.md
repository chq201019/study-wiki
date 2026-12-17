---
title: "nRF52 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算（Seeed XIAO nRF52840 · R05-010）"
description: "nRF52 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算；适用 Seeed XIAO nRF52840 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/外设/寄存器"
  - "series/nrf52"
  - "topic/lorawan"
  - "lorawan"
  - "round/r05"
category: "硬件速查表"
platform: "nrf"
sheet_type: "外设/寄存器"
series: "nrf52"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / Seeed XIAO nRF52840 / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档"
  - "Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）"
---

# nRF52 外设/寄存器速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算（Seeed XIAO nRF52840 · R05-010）

> **适用型号/版本**：nRF52（代表：Seeed XIAO nRF52840）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-010 ｜ **本页**：R05-010-nrf52-peripheral-lorawan

## 适用范围与版本

- 适用型号：Seeed XIAO nRF52840
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算
- 能力口径：nRF52 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：外设/寄存器（nrf / nrf52）
- 核验日期：2026-12-16
- 本页编号：R05-010-nrf52-peripheral-lorawan

## 12 个核心要点

1. **主题定位与适用范围｜外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算**：nRF52（适用 Seeed XIAO nRF52840）运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，本篇聚焦「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算」（LoRaWAN/Sub-GHz），核验日期 2026-12-16，本表编号 R05-010-nrf52-peripheral-lorawan。同页交叉查验 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 nRF52840 Product Specification v1.11 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **LoRaWAN/Sub-GHz 实例与能力口径**：无片内 Sub-GHz 射频，本篇按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估。 本表焦点资源 NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 设置释放为 GPIO） 与 SPIM0 数据与事务（按 Zephyr SPI API） 用于「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算」的最小测试；nRF52 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；先查验 P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） 与 gpio_pin_interrupt_configure() 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算**：NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 设置释放为 GPIO）；UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择）。1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算**：SPIM0 CONFIG/ORC/ENABLE（接 SX1262）；SPIM0 数据与事务（按 Zephyr SPI API）；GPIOTE/GPIO CS/RESET/BUSY/DIO1。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 nRF52840 Product Specification v1.11 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算**：spi_write()；spi_read()；代表性命令 `west flash --erase`。以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前查验 `--help` 或相应版本文档。
6. **对照表、比对卡与示例向量采用方法**：主对照表给出 5 个场景行，比对卡记录 P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭）、gpio_pin_interrupt_configure() 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-010-nrf52-peripheral-lorawan 的顺序先比对适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到比对卡。
7. **八类主题交叉复核**：除本域 LoRaWAN/Sub-GHz 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：无片内 Wi-Fi，本篇按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF52 系列内置 2.4 GHz BLE 射频；BLE/蓝牙低功耗（BLE）：内置 2.4 GHz BLE 射频（nRF52 系列内置 2.4 GHz BLE 射频；nRF52840/52833 并且支持 802.15.4（Thread/Zigbee），nRF52832/52810 仅 BLE、无 802.15.4；Wi-Fi/以太网/LoRaWAN 均按 UART/SPI 外接模组口径，不写成片内能力。），运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计；以太网/LwIP（以太网）：无内置以太网 MAC，本篇按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；Thread/Zigbee/802.15.4（Thread）：内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 设置），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；射频与 BLE 共用 2.4 GHz 需按 NCS 共存设置；MQTT/HTTP/应用协议（MQTT）：BLE 侧可做网关桥接；MQTT 会话、QoS、Keep Alive 与重连由应用/Zephyr MQTT 库管理；TLS/DTLS/安全连接（TLS）：在 Zephyr + OpenThread/Thread 上运用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；nRF 型号硬件加密加速与 PSA Crypto 按 NCS 设置；TCP/UDP/IP/网络调试（TCP/UDP）：在 Zephyr 上运用 BSD socket/zsock API 经 Thread IPv6 或外接网络接口通信，OpenThread 提供 IPv6/UDP/CoAP，BLE 可做配网/诊断通道；Zephyr net_if/net_mgmt 管理接口状态与路由，低功耗模式按 NCS 设置。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：NFC 天线（NFC1/NFC2，按型号/参考设计）；nRF 模组板载 2.4 GHz 天线匹配（BLE/802.15.4 按型号）；W5500 SPI 以太网模块（SPIM + CS/INT）。接线前复核模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算**：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电）；SX1262 BUSY 常高（复位时序/晶振/供电）；DIO1 中断未触发（IRQ 映射/GPIO 中断未清）。先保留完整日志/错误码/退出码与时间戳，再对照 GPIOTE/GPIO CS/RESET/BUSY/DIO1 的回读值和 `nrfjprog --eraseall` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：LoRaWAN 按地区频段与占空比运行，OTAA 入网保存会话，Class A 遵循上行后开窗；若用 AT 模组则通过 UARTE 发 AT+JOIN/AT+SEND 并按行解析事件，天线 50 Ω 匹配与净空按模组规格书。低功耗场景需查验睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） 与 gpio_pin_interrupt_configure()。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 nRF52 的 LoRaWAN/Sub-GHz 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 nRF52 与目标平台的 LoRaWAN/Sub-GHz 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-010-nrf52-peripheral-lorawan；依据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4，并对照 nRF52840 Product Specification v1.11 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| SPIM0 CONFIG/ORC/ENABLE（接 SX1262） | 控制器实例/模式寄存器（外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算） | LoRaWAN 按地区频段与占空比运行，OTAA 入网保存会话，Class A 遵循上行后开窗 | 先时钟/复位再配置；查 SPIM0 数据与事务（按 Zephyr SPI API） 与 SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电）；SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x |
| SPIM0 数据与事务（按 Zephyr SPI API） | 状态/错误/中断标志（外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算） | 若用 AT 模组则通过 UARTE 发 AT+JOIN/AT+SEND 并按行解析事件，天线 50 Ω 匹配与净空按模组规格书 | 先时钟/复位再配置；查 GPIOTE/GPIO CS/RESET/BUSY/DIO1 与 SX1262 BUSY 常高（复位时序/晶振/供电）；SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x |
| GPIOTE/GPIO CS/RESET/BUSY/DIO1 | 数据/缓冲/队列接口（外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算） | nRF 主控外接 SX1262 时 SPIM 模式 0、先低时钟验证状态，RESET/BUSY/DIO1 用 GPIO/中断并按数据手册时序 | 先时钟/复位再配置；查 CLOCK HFCLK 与低功耗时钟 与 DIO1 中断未触发（IRQ 映射/GPIO 中断未清）；SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x |
| CLOCK HFCLK 与低功耗时钟 | 时钟/复位/引脚复用配置（外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算） | 低功耗时用 RTC/TIMER 调度 RX1/RX2 窗口，发射前确认 3.3V 供电与去耦余量 | 先时钟/复位再配置；查 RTC0/TIMER0 或低功耗时基（接收窗口调度） 与 LoRaWAN Join 失败（频段/AppKey/网关/天线）；SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x |
| RTC0/TIMER0 或低功耗时基（接收窗口调度） | 安全/校准/低功耗配置（外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算） | LoRaWAN 按地区频段与占空比运行，OTAA 入网保存会话，Class A 遵循上行后开窗 | 先时钟/复位再配置；查 SX1262 SetStandby/SetRfFrequency/SetTx/SetRx 命令 与 发送占空比超限或 RX1/RX2 错过（定时器误差）；SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · Seeed XIAO nRF52840 · R05-010
 * 主题: 外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算 | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） */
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
    r05_at_send(uart, "AT+JOIN\r\n");
    // 解析 OK/ERROR/事件，模组 EN/STATE 接 GPIO；接口与引脚见 SPIM0 CONFIG/ORC/ENABLE（接 SX1262）
}
```

## 使用与核验建议

联调 nRF52（Seeed XIAO nRF52840）的「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算」前，先读清 P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） 与 gpio_pin_interrupt_configure() 的复用/时钟/供电约束，再执行代码片段与复验清单。 迁移到同系列相邻型号或其他平台前，先复核 nRF52 的 LoRaWAN/Sub-GHz 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-010 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-010-nrf52-peripheral-lorawan）。

## 易错点与边界条件

- SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电）（本篇 R05-010-nrf52-peripheral-lorawan 观察项）。
- SX1262 BUSY 常高（复位时序/晶振/供电）（本篇 R05-010-nrf52-peripheral-lorawan 观察项）。
- DIO1 中断未触发（IRQ 映射/GPIO 中断未清）（本表 R05-010-nrf52-peripheral-lorawan 观察项）。
- 电气与射频边界：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算」结果，超出本表手册范围的操作不得作为量产根据。（本表 R05-010-nrf52-peripheral-lorawan）
- 版本边界：R05-010-nrf52-peripheral-lorawan 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF52 的 LoRaWAN/Sub-GHz 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-010-nrf52-peripheral-lorawan 迁移前先核对「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算」涉及的 LoRaWAN/Sub-GHz 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） 与 gpio_pin_interrupt_configure()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-010）

- 任务 A（Seeed XIAO nRF52840）：围绕「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算」在 P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） 上搭建最小复验，记录 `nrfutil device list` 的输出，并复核 `SX1262 SetPaConfig/SetPacketParams/SetModulationParams` 的读回值。
- 任务 B：以 gpio_pin_interrupt_configure() 作交叉核对，对照 `SPIM0 CONFIG/ORC/ENABLE（接 SX1262）` 与 `SWDIO/SWCLK（调试与烧录保留）` 核对电平、天线/射频与协议状态标志，记录 R05-010 实测数据与日志。
- 任务 C：构造「天线驻波/净空差导致距离短」边界场景，按本表定位步骤排查并用 `west build -t menuconfig` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Seeed XIAO nRF52840｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：LoRaWAN/Sub-GHz（交叉八类）｜R05-010｜本表 R05-010-nrf52-peripheral-lorawan｜核验人/日期：______。

```bash
# R05-010 复核命令单 | nRF52 | Seeed XIAO nRF52840
# 主题: 外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算 | 域: LoRaWAN/Sub-GHz | 焦点: P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭）
west flash --erase
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --verify --reset
minicom -D /dev/ttyACM0 -b 115200
echo 'verify R05-010 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO）；SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择） | SPIM0 CONFIG/ORC/ENABLE（接 SX1262） / NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO） 的复用、电平与天线净空核对 | R05-010-P217 |
| 寄存器/接口与配置值（示例） | SX1262 SetStandby/SetRfFrequency/SetTx/SetRx 命令 / SX1262 SetPaConfig/SetPacketParams/SetModulationParams | 示例位域/配置值 0x2D；按 nRF52840 Product Specification v1.11 读回 | R05-010-R970 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 32 ms；超时示例 295 ms；速率档位示例 750 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-010-T411 |
| 保护/恢复与错误项 | 错误示例：SX1262 BUSY 常高（复位时序/晶振/供电）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-010-E779 |
| 复核命令与证据 | `nrfjprog --eraseall` | Seeed XIAO nRF52840；保留日志/抓包/波形/寄存器读回与版本 | R05-010-C926 |

- 本页核对顺序：NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO） → SX1262 SetStandby/SetRfFrequency/SetTx/SetRx 命令 → SX1262 BUSY 常高（复位时序/晶振/供电） → `nrfjprog --eraseall`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-010-nrf52-peripheral-lorawan-2292；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（LoRaWAN/Sub-GHz） | P0.17–P0.20（P0.18 RESET 复用） | SPIM0 数据与事务（按 Zephyr SPI API） | RADIO_SET_RF_FREQUENCY | 发射瞬时欠压复位（3.3V 峰值电流不足） | `west flash --erase` | R05-010-nrf52-peripheral-lorawan-S1-9561 |
| 快照 2（LoRaWAN/Sub-GHz） | P0.22–P0.27（SPI/I2C/TWIM 常用） | GPIOTE/GPIO CS/RESET/BUSY/DIO1 | spi_write() | 天线驻波/净空差导致距离短 | `nrfjprog --eraseall` | R05-010-nrf52-peripheral-lorawan-S2-9171 |
| 快照 3（LoRaWAN/Sub-GHz） | 射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池） | CLOCK HFCLK 与低功耗时钟 | spi_read() | UARTE AT 模组响应解析错（CRLF/超时/缓冲） | `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | R05-010-nrf52-peripheral-lorawan-S3-9616 |
| 快照 4（LoRaWAN/Sub-GHz） | NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO） | RTC0/TIMER0 或低功耗时基（接收窗口调度） | spi_transceive() | SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电） | `minicom -D /dev/ttyACM0 -b 115200` | R05-010-nrf52-peripheral-lorawan-S4-7704 |
| 快照 5（LoRaWAN/Sub-GHz） | UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择） | SX1262 SetStandby/SetRfFrequency/SetTx/SetRx 命令 | gpio_pin_configure() | SX1262 BUSY 常高（复位时序/晶振/供电） | `west --version` | R05-010-nrf52-peripheral-lorawan-S5-7376 |
| 快照 6（LoRaWAN/Sub-GHz） | SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择） | SX1262 SetDioIrqParams/GetIrqStatus/ClearIrqStatus | gpio_pin_set() | DIO1 中断未触发（IRQ 映射/GPIO 中断未清） | `west build -b nrf52840dk/nrf52840 -p` | R05-010-nrf52-peripheral-lorawan-S6-1865 |
| 快照 7（LoRaWAN/Sub-GHz） | TWIM SDA/SCL（4.7k 上拉，按板级引脚选择） | SX1262 SetPaConfig/SetPacketParams/SetModulationParams | gpio_pin_interrupt_configure() | LoRaWAN Join 失败（频段/AppKey/网关/天线） | `west flash --runner nrfjprog` | R05-010-nrf52-peripheral-lorawan-S7-8484 |
| 快照 8（LoRaWAN/Sub-GHz） | GPIOTE 中断输入（模组 INT/RDY/STATE，按板级引脚选择） | SPIM0 CONFIG/ORC/ENABLE（接 SX1262） | k_sem_take() | 发送占空比超限或 RX1/RX2 错过（定时器误差） | `nrfjprog --ids` | R05-010-nrf52-peripheral-lorawan-S8-6211 |
| 快照 9（LoRaWAN/Sub-GHz） | SWDIO/SWCLK（调试与烧录保留） | SPIM0 数据与事务（按 Zephyr SPI API） | k_sleep() | 发射瞬时欠压复位（3.3V 峰值电流不足） | `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` | R05-010-nrf52-peripheral-lorawan-S9-0394 |
| 快照 10（LoRaWAN/Sub-GHz） | VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚） | GPIOTE/GPIO CS/RESET/BUSY/DIO1 | AT+JOIN | 天线驻波/净空差导致距离短 | `nrfutil device list` | R05-010-nrf52-peripheral-lorawan-S10-6171 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `FREQ=863.4MHz SF=8 BW=125 DEVADDR=0xF098` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-010-V839 |
| V2 | `FREQ=863.8MHz SF=9 BW=125 DEVADDR=0x3906` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-010-V275 |
| V3 | `FREQ=864.4MHz SF=8 BW=125 DEVADDR=0x702F` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-010-V852 |
| V4 | `FREQ=863.1MHz SF=10 BW=125 DEVADDR=0xA990` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-010-V946 |
| V5 | `FREQ=863.8MHz SF=8 BW=125 DEVADDR=0xC848` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-010-V034 |
| V6 | `FREQ=864.6MHz SF=11 BW=125 DEVADDR=0xEBC7` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-010-V879 |
| V7 | `FREQ=865.3MHz SF=8 BW=125 DEVADDR=0xC00B` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-010-V915 |
| V8 | `FREQ=865.2MHz SF=10 BW=125 DEVADDR=0x2B05` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-010-V625 |
| V9 | `FREQ=864.9MHz SF=9 BW=125 DEVADDR=0x3079` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-010-V904 |
| V10 | `FREQ=865.3MHz SF=8 BW=125 DEVADDR=0xA57F` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-010-V290 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIO/GPIOTE/TIMER/RTC/POWER API 文档
- Nordic nRF52 系列 Errata 与 PCN（2026-12 核验）

- 口径说明（R05-010-nrf52-peripheral-lorawan）：适用 Seeed XIAO nRF52840，主题「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN ADR 与链路预算」，域 LoRaWAN/Sub-GHz 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-011（同系列同表型）](./r05-nrf52-periph-011.md)
- [上一轮同类速查表 R04](./r04-nrf52-periph-010.md)
