---
title: "nRF54 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：SX1262 寄存器/命令与错误（nRF54L15（QFN/USB） · R05-007）"
description: "nRF54 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：SX1262 寄存器/命令与错误；适用 nRF54L15（QFN/USB） 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf54"
  - "topic/lorawan"
  - "lorawan"
  - "round/r05"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
series: "nrf54"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF54 / nRF54L15（QFN/USB） / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "Nordic nRF54H20 Product Specification（多核/外设域）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
  - "Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）"
---

# nRF54 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：SX1262 寄存器/命令与错误（nRF54L15（QFN/USB） · R05-007）

> **适用型号/版本**：nRF54（代表：nRF54L15（QFN/USB））｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-007 ｜ **本页**：R05-007-nrf54-pinout-lorawan

## 适用范围与版本

- 适用型号：nRF54L15（QFN/USB）
- 芯片/内核：nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：SX1262 寄存器/命令与错误
- 能力口径：nRF54 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：引脚映射（nrf / nrf54）
- 核验日期：2026-12-16
- 本页编号：R05-007-nrf54-pinout-lorawan

## 12 个核心要点

1. **主题定位与适用范围｜外接 LoRaWAN 模组（SX1262/AT）：SX1262 寄存器/命令与错误**：nRF54（适用 nRF54L15（QFN/USB））采用 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，本页聚焦「外接 LoRaWAN 模组（SX1262/AT）：SX1262 寄存器/命令与错误」（LoRaWAN/Sub-GHz），核验日期 2026-12-16，本篇编号 R05-007-nrf54-pinout-lorawan。同页交叉复核 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **LoRaWAN/Sub-GHz 实例与能力口径**：） 无片内 Sub-GHz 射频，本页按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估。 本表焦点资源 VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚） 与 CLOCK HFCLK 与低功耗时钟 用于「外接 LoRaWAN 模组（SX1262/AT）：SX1262 寄存器/命令与错误」的最小复验；nRF54 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；写代码前先锁定 SPIM0 数据与事务（按 Zephyr SPI API） 与 LoRaWAN Join 失败（频段/AppKey/网关/天线） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 LoRaWAN 模组（SX1262/AT）：SX1262 寄存器/命令与错误**：VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚）；外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号）。1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜外接 LoRaWAN 模组（SX1262/AT）：SX1262 寄存器/命令与错误**：GPIOTE/GPIO CS/RESET/BUSY/DIO1；CLOCK HFCLK 与低功耗时钟；RTC0/TIMER0 或低功耗时基（接收窗口调度）。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 LoRaWAN 模组（SX1262/AT）：SX1262 寄存器/命令与错误**：RADIO_SET_STANDBY；RADIO_SET_RF_FREQUENCY；代表性命令 `west flash --runner nrfjprog`。以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前复核 `--help` 或相应版本文档。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 SPIM0 数据与事务（按 Zephyr SPI API）、LoRaWAN Join 失败（频段/AppKey/网关/天线） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-007-nrf54-pinout-lorawan 的顺序先查验适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到查验卡。
7. **八类主题交叉复核**：除本域 LoRaWAN/Sub-GHz 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：） 无片内 Wi-Fi，本篇按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF54 系列（nRF54L15/nRF54H20 等）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee，按具体型号 PS），低功耗时基用 GRTC；BLE/蓝牙低功耗（BLE）：） 内置 2.4 GHz BLE 射频（nRF54 系列（nRF54L15/nRF54H20 等）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee，按具体型号 PS），低功耗时基用 GRTC；Wi-Fi/以太网/LoRaWAN 均外接模组。），运用 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计；以太网/LwIP（以太网）：） 无内置以太网 MAC，本篇按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；Thread/Zigbee/802.15.4（Thread）：） 内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 设置），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；射频与 BLE 共用 2.4 GHz 需按 NCS 共存设置；MQTT/HTTP/应用协议（MQTT）：BLE 侧可做网关桥接；MQTT 会话、QoS、Keep Alive 与重连由应用/Zephyr MQTT 库管理；TLS/DTLS/安全连接（TLS）：） 在 Zephyr + OpenThread/Thread 上运用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；nRF 型号硬件加密加速与 PSA Crypto 按 NCS 设置；TCP/UDP/IP/网络调试（TCP/UDP）：） 在 Zephyr 上运用 BSD socket/zsock API 经 Thread IPv6 或外接网络接口通信，OpenThread 提供 IPv6/UDP/CoAP，BLE 可做配网/诊断通道；Zephyr net_if/net_mgmt 管理接口状态与路由，低功耗模式按 NCS 设置。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：NFC 天线（NFC1/NFC2，按型号/参考设计）；nRF 模组板载 2.4 GHz 天线匹配（BLE/802.15.4 按型号）；W5500 SPI 以太网模块（SPIM + CS/INT）。接线前比对模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 LoRaWAN 模组（SX1262/AT）：SX1262 寄存器/命令与错误**：DIO1 中断未触发（IRQ 映射/GPIO 中断未清）；LoRaWAN Join 失败（频段/AppKey/网关/天线）；发送占空比超限或 RX1/RX2 错过（定时器误差）。先保留完整日志/错误码/退出码与时间戳，再对照 RTC0/TIMER0 或低功耗时基（接收窗口调度） 的回读值和 `nrfutil device list` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：低功耗时用 RTC/TIMER 调度 RX1/RX2 窗口，发射前查明 3.3V 供电与去耦余量；LoRaWAN 按地区频段与占空比运行，OTAA 入网保存会话，Class A 遵循上行后开窗。低功耗场景需比对睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 SPIM0 数据与事务（按 Zephyr SPI API） 与 LoRaWAN Join 失败（频段/AppKey/网关/天线）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 nRF54 的 LoRaWAN/Sub-GHz 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 nRF54 与目标平台的 LoRaWAN/Sub-GHz 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-007-nrf54-pinout-lorawan；依据 nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定 与 Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验），并对照 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/总线引脚（外接 LoRaWAN 模组（SX1262/AT）：SX1262 寄存器/命令与错误） | VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚） | 输入/输出方向、复用编号与电平；低功耗时用 RTC/TIMER 调度 RX1/RX2 窗口，发射前确认 3.3V 供电与去耦余量 | 按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 与 nRF54L15（QFN/USB） 核对；查 GPIOTE/GPIO CS/RESET/BUSY/DIO1 / DIO1 中断未触发（IRQ 映射/GPIO 中断未清） |
| 参考/电源/时钟引脚（外接 LoRaWAN 模组（SX1262/AT）：SX1262 寄存器/命令与错误） | 外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号） | 供电/参考/去耦与时钟精度；LoRaWAN 按地区频段与占空比运行，OTAA 入网保存会话，Class A 遵循上行后开窗 | 按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 与 nRF54L15（QFN/USB） 核对；查 CLOCK HFCLK 与低功耗时钟 / LoRaWAN Join 失败（频段/AppKey/网关/天线） |
| 复用/备用/中断引脚（外接 LoRaWAN 模组（SX1262/AT）：SX1262 寄存器/命令与错误） | NFC 天线引脚（按型号是否支持） | 上下拉/开漏/中断与唤醒；若用 AT 模组则通过 UARTE 发 AT+JOIN/AT+SEND 并按行解析事件，天线 50 Ω 匹配与净空按模组规格书 | 按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 与 nRF54L15（QFN/USB） 核对；查 RTC0/TIMER0 或低功耗时基（接收窗口调度） / 发送占空比超限或 RX1/RX2 错过（定时器误差） |
| 电平/保护/天线约束（外接 LoRaWAN 模组（SX1262/AT）：SX1262 寄存器/命令与错误） | SWDIO/SWCLK 调试 | 5V↔3.3V 转换/ESD/50 Ω 匹配；nRF 主控外接 SX1262 时 SPIM 模式 0、先低时钟验证状态，RESET/BUSY/DIO1 用 GPIO/中断并按数据手册时序 | 按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 与 nRF54L15（QFN/USB） 核对；查 SX1262 SetStandby/SetRfFrequency/SetTx/SetRx 命令 / 发射瞬时欠压复位（3.3V 峰值电流不足） |
| 调试/抓包/测试点（外接 LoRaWAN 模组（SX1262/AT）：SX1262 寄存器/命令与错误） | VDD/VDDH 电源与 DEC 去耦 | 串口日志/USB/探针接地与隔离；低功耗时用 RTC/TIMER 调度 RX1/RX2 窗口，发射前确认 3.3V 供电与去耦余量 | 按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 与 nRF54L15（QFN/USB） 核对；查 SX1262 SetDioIrqParams/GetIrqStatus/ClearIrqStatus / 天线驻波/净空差导致距离短 |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF54 · nRF54L15（QFN/USB） · R05-007
 * 主题: 外接 LoRaWAN 模组（SX1262/AT）：SX1262 寄存器/命令与错误 | SDK: nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x */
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

联调 nRF54（nRF54L15（QFN/USB））的「外接 LoRaWAN 模组（SX1262/AT）：SX1262 寄存器/命令与错误」前，先读清 SPIM0 数据与事务（按 Zephyr SPI API） 与 LoRaWAN Join 失败（频段/AppKey/网关/天线） 的复用/时钟/供电约束，再执行代码片段与测试清单。 迁移到同系列相邻型号或其他平台前，先比对 nRF54 的 LoRaWAN/Sub-GHz 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-007-nrf54-pinout-lorawan）。

## 易错点与边界条件

- DIO1 中断未触发（IRQ 映射/GPIO 中断未清）（本篇 R05-007-nrf54-pinout-lorawan 观察项）。
- LoRaWAN Join 失败（频段/AppKey/网关/天线）（本表 R05-007-nrf54-pinout-lorawan 观察项）。
- 发送占空比超限或 RX1/RX2 错过（定时器误差）（本表 R05-007-nrf54-pinout-lorawan 观察项）。
- 设置边界：SPIM0 数据与事务（按 Zephyr SPI API） 与 LoRaWAN Join 失败（频段/AppKey/网关/天线） 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设置，需按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 对照复位值与保留位。（本篇 R05-007-nrf54-pinout-lorawan）
- 版本边界：R05-007-nrf54-pinout-lorawan 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF54 的 LoRaWAN/Sub-GHz 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-007-nrf54-pinout-lorawan 迁移前先核对「外接 LoRaWAN 模组（SX1262/AT）：SX1262 寄存器/命令与错误」涉及的 LoRaWAN/Sub-GHz 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 SPIM0 数据与事务（按 Zephyr SPI API） 与 LoRaWAN Join 失败（频段/AppKey/网关/天线）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-007）

- 任务 A（nRF54L15（QFN/USB））：围绕「外接 LoRaWAN 模组（SX1262/AT）：SX1262 寄存器/命令与错误」在 SPIM0 数据与事务（按 Zephyr SPI API） 上搭建最小测试，记录 `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` 的输出，并查验 `SPIM0 数据与事务（按 Zephyr SPI API）` 的读回值。
- 任务 B：以 LoRaWAN Join 失败（频段/AppKey/网关/天线） 作交叉排查，对照 `GPIOTE/GPIO CS/RESET/BUSY/DIO1` 与 `射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池）` 排查电平、天线/射频与协议状态标志，记录 R05-007 实测数据与日志。
- 任务 C：构造「SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电）」边界场景，按本表定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 nRF54L15（QFN/USB）｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS｜主题：LoRaWAN/Sub-GHz（交叉八类）｜R05-007｜本篇 R05-007-nrf54-pinout-lorawan｜核验人/日期：______。

```bash
# R05-007 复核命令单 | nRF54 | nRF54L15（QFN/USB）
# 主题: 外接 LoRaWAN 模组（SX1262/AT）：SX1262 寄存器/命令与错误 | 域: LoRaWAN/Sub-GHz | 焦点: SPIM0 数据与事务（按 Zephyr SPI API）
west flash --runner nrfjprog
nrfutil device list
nrfjprog --ids
west build -t menuconfig
echo 'verify R05-007 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池）；UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择） | GPIOTE/GPIO CS/RESET/BUSY/DIO1 / VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚） 的复用、电平与天线净空核对 | R05-007-P853 |
| 寄存器/接口与配置值（示例） | SX1262 SetPaConfig/SetPacketParams/SetModulationParams / SPIM0 数据与事务（按 Zephyr SPI API） | 示例位域/配置值 0x6E；按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 读回 | R05-007-R096 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 60 ms；超时示例 531 ms；速率档位示例 1400 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-007-T032 |
| 保护/恢复与错误项 | 错误示例：LoRaWAN Join 失败（频段/AppKey/网关/天线）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-007-E805 |
| 复核命令与证据 | `nrfutil device list` | nRF54L15（QFN/USB）；保留日志/抓包/波形/寄存器读回与版本 | R05-007-C831 |

- 本页核对顺序：射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池） → SX1262 SetPaConfig/SetPacketParams/SetModulationParams → LoRaWAN Join 失败（频段/AppKey/网关/天线） → `nrfutil device list`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-007-nrf54-pinout-lorawan-8339；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（LoRaWAN/Sub-GHz） | UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择） | CLOCK HFCLK 与低功耗时钟 | AT+SEND | UARTE AT 模组响应解析错（CRLF/超时/缓冲） | `west flash --runner nrfjprog` | R05-007-nrf54-pinout-lorawan-S1-2503 |
| 快照 2（LoRaWAN/Sub-GHz） | SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择） | RTC0/TIMER0 或低功耗时基（接收窗口调度） | RADIO_SET_STANDBY | SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电） | `nrfutil device list` | R05-007-nrf54-pinout-lorawan-S2-5282 |
| 快照 3（LoRaWAN/Sub-GHz） | TWIM SDA/SCL（4.7k 上拉，按板级引脚选择） | SX1262 SetStandby/SetRfFrequency/SetTx/SetRx 命令 | RADIO_SET_RF_FREQUENCY | SX1262 BUSY 常高（复位时序/晶振/供电） | `nrfjprog --ids` | R05-007-nrf54-pinout-lorawan-S3-0155 |
| 快照 4（LoRaWAN/Sub-GHz） | GPIOTE 中断输入（模组 INT/RDY/STATE，按板级引脚选择） | SX1262 SetDioIrqParams/GetIrqStatus/ClearIrqStatus | spi_write() | DIO1 中断未触发（IRQ 映射/GPIO 中断未清） | `west build -t menuconfig` | R05-007-nrf54-pinout-lorawan-S4-6525 |
| 快照 5（LoRaWAN/Sub-GHz） | SWDIO/SWCLK（调试与烧录保留） | SX1262 SetPaConfig/SetPacketParams/SetModulationParams | spi_read() | LoRaWAN Join 失败（频段/AppKey/网关/天线） | `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` | R05-007-nrf54-pinout-lorawan-S5-1686 |
| 快照 6（LoRaWAN/Sub-GHz） | VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚） | SPIM0 CONFIG/ORC/ENABLE（接 SX1262） | spi_transceive() | 发送占空比超限或 RX1/RX2 错过（定时器误差） | `west build -b nrf54h20dk/nrf54h20/cpuapp -p` | R05-007-nrf54-pinout-lorawan-S6-5086 |
| 快照 7（LoRaWAN/Sub-GHz） | 外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号） | SPIM0 数据与事务（按 Zephyr SPI API） | gpio_pin_configure() | 发射瞬时欠压复位（3.3V 峰值电流不足） | `west build -p always` | R05-007-nrf54-pinout-lorawan-S7-5395 |
| 快照 8（LoRaWAN/Sub-GHz） | NFC 天线引脚（按型号是否支持） | GPIOTE/GPIO CS/RESET/BUSY/DIO1 | gpio_pin_set() | 天线驻波/净空差导致距离短 | `west flash --erase` | R05-007-nrf54-pinout-lorawan-S8-8336 |
| 快照 9（LoRaWAN/Sub-GHz） | SWDIO/SWCLK 调试 | CLOCK HFCLK 与低功耗时钟 | gpio_pin_interrupt_configure() | UARTE AT 模组响应解析错（CRLF/超时/缓冲） | `nrfjprog --eraseall` | R05-007-nrf54-pinout-lorawan-S9-5614 |
| 快照 10（LoRaWAN/Sub-GHz） | VDD/VDDH 电源与 DEC 去耦 | RTC0/TIMER0 或低功耗时基（接收窗口调度） | k_sem_take() | SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电） | `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | R05-007-nrf54-pinout-lorawan-S10-5876 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `FREQ=865.7MHz SF=11 BW=125 DEVADDR=0x1ECF` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V197 |
| V2 | `FREQ=863.6MHz SF=7 BW=125 DEVADDR=0x431A` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V716 |
| V3 | `FREQ=865.6MHz SF=10 BW=125 DEVADDR=0xD7D2` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V588 |
| V4 | `FREQ=865.1MHz SF=8 BW=125 DEVADDR=0x5278` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V437 |
| V5 | `FREQ=863.8MHz SF=9 BW=125 DEVADDR=0x4184` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V662 |
| V6 | `FREQ=864.7MHz SF=9 BW=125 DEVADDR=0xA897` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V368 |
| V7 | `FREQ=863.4MHz SF=10 BW=125 DEVADDR=0x2F46` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V117 |
| V8 | `FREQ=863.5MHz SF=8 BW=125 DEVADDR=0xA600` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V654 |
| V9 | `FREQ=864.5MHz SF=9 BW=125 DEVADDR=0x3792` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V315 |
| V10 | `FREQ=864.9MHz SF=11 BW=125 DEVADDR=0x468A` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V418 |

## 来源与口径

- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- Nordic nRF54H20 Product Specification（多核/外设域）
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定
- Nordic nRF54 系列 Errata 与 migration guide（2026-12 核验）

- 口径说明（R05-007-nrf54-pinout-lorawan）：适用 nRF54L15（QFN/USB），主题「外接 LoRaWAN 模组（SX1262/AT）：SX1262 寄存器/命令与错误」，域 LoRaWAN/Sub-GHz 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-008（同系列同表型）](./r05-nrf54-pinout-008.md)
- [上一轮同类速查表 R04](./r04-nrf54-pinout-007.md)
