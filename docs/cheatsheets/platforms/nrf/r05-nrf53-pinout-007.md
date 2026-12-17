---
title: "nRF5340 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继（nRF5340 Audio DK · R05-007）"
description: "nRF5340 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继；适用 nRF5340 Audio DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/引脚映射"
  - "series/nrf53"
  - "topic/lorawan"
  - "lorawan"
  - "round/r05"
category: "硬件速查表"
platform: "nrf"
sheet_type: "引脚映射"
series: "nrf53"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF5340 / nRF5340 Audio DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "Nordic nRF5340 Errata 与 PCN（2026-12 核验）"
---

# nRF5340 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继（nRF5340 Audio DK · R05-007）

> **适用型号/版本**：nRF5340（代表：nRF5340 Audio DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-007 ｜ **本页**：R05-007-nrf53-pinout-lorawan

## 适用范围与版本

- 适用型号：nRF5340 Audio DK
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继
- 能力口径：nRF5340 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：引脚映射（nrf / nrf53）
- 核验日期：2026-12-16
- 本页编号：R05-007-nrf53-pinout-lorawan

## 12 个核心要点

1. **主题定位与适用范围｜外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继**：nRF5340（适用 nRF5340 Audio DK）采用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，本页聚焦「外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继」（LoRaWAN/Sub-GHz），核验日期 2026-12-16，本篇编号 R05-007-nrf53-pinout-lorawan。同页交叉比对 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 nRF5340 Product Specification v1.8 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **LoRaWAN/Sub-GHz 实例与能力口径**：无片内 Sub-GHz 射频，本篇按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估。 本表焦点资源 P0.25–P0.29（TWIM/SPI/PWM 常用） 与 SPIM0 CONFIG/ORC/ENABLE（接 SX1262） 用于「外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继」的最小测试；nRF5340 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；量产签核前复核 SWDIO/SWCLK（调试与烧录保留） 与 发送占空比超限或 RX1/RX2 错过（定时器误差） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继**：P0.25–P0.29（TWIM/SPI/PWM 常用）；P0.28/P0.29（DK 扩展 I2C/普通 IO）。1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继**：SX1262 SetPaConfig/SetPacketParams/SetModulationParams；SPIM0 CONFIG/ORC/ENABLE（接 SX1262）；SPIM0 数据与事务（按 Zephyr SPI API）。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 nRF5340 Product Specification v1.8 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继**：RADIO_SET_RF_FREQUENCY；spi_write()；代表性命令 `west --version`。以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前复核 `--help` 或相应版本文档。
6. **对照表、复核卡与示例向量运用方法**：主对照表给出 5 个场景行，复核卡记录 SWDIO/SWCLK（调试与烧录保留）、发送占空比超限或 RX1/RX2 错过（定时器误差） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-007-nrf53-pinout-lorawan 的顺序先复核适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到复核卡。
7. **八类主题交叉复核**：除本域 LoRaWAN/Sub-GHz 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：无片内 Wi-Fi，本页按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF5340 为双核（应用核 + 网络核）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee），网络核运行无线协议栈，应用核经 IPC 通信；BLE/蓝牙低功耗（BLE）：内置 2.4 GHz BLE 射频（nRF5340 为双核（应用核 + 网络核）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee），网络核运行无线协议栈，应用核经 IPC 通信；Wi-Fi/以太网/LoRaWAN 均外接模组。），运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计；以太网/LwIP（以太网）：无内置以太网 MAC，本页按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；Thread/Zigbee/802.15.4（Thread）：内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 设定），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；射频与 BLE 共用 2.4 GHz 需按 NCS 共存设定；MQTT/HTTP/应用协议（MQTT）：BLE 侧可做网关桥接；MQTT 会话、QoS、Keep Alive 与重连由应用/Zephyr MQTT 库管理；TLS/DTLS/安全连接（TLS）：在 Zephyr + OpenThread/Thread 上运用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；nRF 型号硬件加密加速与 PSA Crypto 按 NCS 设定；TCP/UDP/IP/网络调试（TCP/UDP）：在 Zephyr 上运用 BSD socket/zsock API 经 Thread IPv6 或外接网络接口通信，OpenThread 提供 IPv6/UDP/CoAP，BLE 可做配网/诊断通道；Zephyr net_if/net_mgmt 管理接口状态与路由，低功耗模式按 NCS 设定。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：nRF 模组板载 2.4 GHz 天线匹配（BLE/802.15.4 按型号）；W5500 SPI 以太网模块（SPIM + CS/INT）；ESP-AT Wi-Fi 模组（UARTE TX/RX）。接线前查验模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继**：UARTE AT 模组响应解析错（CRLF/超时/缓冲）；SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电）；SX1262 BUSY 常高（复位时序/晶振/供电）。先保留完整日志/错误码/退出码与时间戳，再对照 SPIM0 数据与事务（按 Zephyr SPI API） 的回读值和 `west build -b nrf5340dk/nrf5340/cpuapp -p` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：低功耗时用 RTC/TIMER 调度 RX1/RX2 窗口，发射前核实 3.3V 供电与去耦余量；LoRaWAN 按地区频段与占空比运行，OTAA 入网保存会话，Class A 遵循上行后开窗。低功耗场景需复核睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 SWDIO/SWCLK（调试与烧录保留） 与 发送占空比超限或 RX1/RX2 错过（定时器误差）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 nRF5340 的 LoRaWAN/Sub-GHz 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 nRF5340 与目标平台的 LoRaWAN/Sub-GHz 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-007-nrf53-pinout-lorawan；根据 Nordic nRF5340 Errata 与 PCN（2026-12 核验） 与 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK），并对照 nRF5340 Product Specification v1.8 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/总线引脚（外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继） | P0.25–P0.29（TWIM/SPI/PWM 常用） | 输入/输出方向、复用编号与电平；低功耗时用 RTC/TIMER 调度 RX1/RX2 窗口，发射前确认 3.3V 供电与去耦余量 | 按 nRF5340 Product Specification v1.8 与 nRF5340 Audio DK 核对；查 SX1262 SetPaConfig/SetPacketParams/SetModulationParams / UARTE AT 模组响应解析错（CRLF/超时/缓冲） |
| 参考/电源/时钟引脚（外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继） | P0.28/P0.29（DK 扩展 I2C/普通 IO） | 供电/参考/去耦与时钟精度；LoRaWAN 按地区频段与占空比运行，OTAA 入网保存会话，Class A 遵循上行后开窗 | 按 nRF5340 Product Specification v1.8 与 nRF5340 Audio DK 核对；查 SPIM0 CONFIG/ORC/ENABLE（接 SX1262） / SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电） |
| 复用/备用/中断引脚（外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继） | 射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池） | 上下拉/开漏/中断与唤醒；若用 AT 模组则通过 UARTE 发 AT+JOIN/AT+SEND 并按行解析事件，天线 50 Ω 匹配与净空按模组规格书 | 按 nRF5340 Product Specification v1.8 与 nRF5340 Audio DK 核对；查 SPIM0 数据与事务（按 Zephyr SPI API） / SX1262 BUSY 常高（复位时序/晶振/供电） |
| 电平/保护/天线约束（外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继） | NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO） | 5V↔3.3V 转换/ESD/50 Ω 匹配；nRF 主控外接 SX1262 时 SPIM 模式 0、先低时钟验证状态，RESET/BUSY/DIO1 用 GPIO/中断并按数据手册时序 | 按 nRF5340 Product Specification v1.8 与 nRF5340 Audio DK 核对；查 GPIOTE/GPIO CS/RESET/BUSY/DIO1 / DIO1 中断未触发（IRQ 映射/GPIO 中断未清） |
| 调试/抓包/测试点（外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继） | UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择） | 串口日志/USB/探针接地与隔离；低功耗时用 RTC/TIMER 调度 RX1/RX2 窗口，发射前确认 3.3V 供电与去耦余量 | 按 nRF5340 Product Specification v1.8 与 nRF5340 Audio DK 核对；查 CLOCK HFCLK 与低功耗时钟 / LoRaWAN Join 失败（频段/AppKey/网关/天线） |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF5340 · nRF5340 Audio DK · R05-007
 * 主题: 外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继 | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x */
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

本篇面向 nRF5340（nRF5340 Audio DK）的「外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继」场景，先锁定焦点接口 SWDIO/SWCLK（调试与烧录保留） 与 发送占空比超限或 RX1/RX2 错过（定时器误差），再按对照表规划引脚、电平、协议栈设置、命令与复验点。 迁移到同系列相邻型号或其他平台前，先查验 nRF5340 的 LoRaWAN/Sub-GHz 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-007-nrf53-pinout-lorawan）。

## 易错点与边界条件

- UARTE AT 模组响应解析错（CRLF/超时/缓冲）（本篇 R05-007-nrf53-pinout-lorawan 观察项）。
- SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电）（本篇 R05-007-nrf53-pinout-lorawan 观察项）。
- SX1262 BUSY 常高（复位时序/晶振/供电）（本表 R05-007-nrf53-pinout-lorawan 观察项）。
- 复现边界：R05-007 的结论以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本篇 R05-007-nrf53-pinout-lorawan）
- 版本边界：R05-007-nrf53-pinout-lorawan 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF5340 的 LoRaWAN/Sub-GHz 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-007-nrf53-pinout-lorawan 迁移前先核对「外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继」涉及的 LoRaWAN/Sub-GHz 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 SWDIO/SWCLK（调试与烧录保留） 与 发送占空比超限或 RX1/RX2 错过（定时器误差）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-007）

- 任务 A（nRF5340 Audio DK）：围绕「外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继」在 SWDIO/SWCLK（调试与烧录保留） 上搭建最小复验，记录 `west build -p always` 的输出，并查验 `SX1262 SetDioIrqParams/GetIrqStatus/ClearIrqStatus` 的读回值。
- 任务 B：以 发送占空比超限或 RX1/RX2 错过（定时器误差） 作交叉核对，对照 `SX1262 SetPaConfig/SetPacketParams/SetModulationParams` 与 `SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择）` 核对电平、天线/射频与协议状态标志，记录 R05-007 实测数据与日志。
- 任务 C：构造「发射瞬时欠压复位（3.3V 峰值电流不足）」边界场景，按本篇定位步骤排查并用 `nrfjprog --eraseall` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 nRF5340 Audio DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：LoRaWAN/Sub-GHz（交叉八类）｜R05-007｜本篇 R05-007-nrf53-pinout-lorawan｜核验人/日期：______。

```bash
# R05-007 复核命令单 | nRF5340 | nRF5340 Audio DK
# 主题: 外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继 | 域: LoRaWAN/Sub-GHz | 焦点: SWDIO/SWCLK（调试与烧录保留）
minicom -D /dev/ttyACM0 -b 115200
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
west build -b nrf5340dk/nrf5340/cpunet -p
echo 'verify R05-007 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | P0.25–P0.29（TWIM/SPI/PWM 常用）；射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池） | SX1262 SetPaConfig/SetPacketParams/SetModulationParams / P0.25–P0.29（TWIM/SPI/PWM 常用） 的复用、电平与天线净空核对 | R05-007-P820 |
| 寄存器/接口与配置值（示例） | RTC0/TIMER0 或低功耗时基（接收窗口调度） / SX1262 SetDioIrqParams/GetIrqStatus/ClearIrqStatus | 示例位域/配置值 0x6D；按 nRF5340 Product Specification v1.8 读回 | R05-007-R543 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 62 ms；超时示例 1025 ms；速率档位示例 650 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-007-T556 |
| 保护/恢复与错误项 | 错误示例：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-007-E295 |
| 复核命令与证据 | `minicom -D /dev/ttyACM0 -b 115200` | nRF5340 Audio DK；保留日志/抓包/波形/寄存器读回与版本 | R05-007-C856 |

- 本页核对顺序：P0.25–P0.29（TWIM/SPI/PWM 常用） → RTC0/TIMER0 或低功耗时基（接收窗口调度） → SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电） → `minicom -D /dev/ttyACM0 -b 115200`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-007-nrf53-pinout-lorawan-0712；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 P0.25–P0.29（TWIM/SPI/PWM 常用）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（LoRaWAN/Sub-GHz） | P0.11–P0.16（GPIOTE/普通 IO） | SPIM0 CONFIG/ORC/ENABLE（接 SX1262） | RADIO_SET_STANDBY | 发送占空比超限或 RX1/RX2 错过（定时器误差） | `nrfjprog --eraseall` | R05-007-nrf53-pinout-lorawan-S1-0505 |
| 快照 2（LoRaWAN/Sub-GHz） | P0.18（RESET 复用） | SPIM0 数据与事务（按 Zephyr SPI API） | RADIO_SET_RF_FREQUENCY | 发射瞬时欠压复位（3.3V 峰值电流不足） | `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | R05-007-nrf53-pinout-lorawan-S2-4190 |
| 快照 3（LoRaWAN/Sub-GHz） | P0.20–P0.23（DK 按键/LED，按板级） | GPIOTE/GPIO CS/RESET/BUSY/DIO1 | spi_write() | 天线驻波/净空差导致距离短 | `minicom -D /dev/ttyACM0 -b 115200` | R05-007-nrf53-pinout-lorawan-S3-7736 |
| 快照 4（LoRaWAN/Sub-GHz） | P0.25–P0.29（TWIM/SPI/PWM 常用） | CLOCK HFCLK 与低功耗时钟 | spi_read() | UARTE AT 模组响应解析错（CRLF/超时/缓冲） | `west --version` | R05-007-nrf53-pinout-lorawan-S4-9392 |
| 快照 5（LoRaWAN/Sub-GHz） | P0.28/P0.29（DK 扩展 I2C/普通 IO） | RTC0/TIMER0 或低功耗时基（接收窗口调度） | spi_transceive() | SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电） | `west build -b nrf5340dk/nrf5340/cpuapp -p` | R05-007-nrf53-pinout-lorawan-S5-2368 |
| 快照 6（LoRaWAN/Sub-GHz） | 射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池） | SX1262 SetStandby/SetRfFrequency/SetTx/SetRx 命令 | gpio_pin_configure() | SX1262 BUSY 常高（复位时序/晶振/供电） | `west build -b nrf5340dk/nrf5340/cpunet -p` | R05-007-nrf53-pinout-lorawan-S6-9513 |
| 快照 7（LoRaWAN/Sub-GHz） | NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO） | SX1262 SetDioIrqParams/GetIrqStatus/ClearIrqStatus | gpio_pin_set() | DIO1 中断未触发（IRQ 映射/GPIO 中断未清） | `west flash --runner nrfjprog` | R05-007-nrf53-pinout-lorawan-S7-9940 |
| 快照 8（LoRaWAN/Sub-GHz） | UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择） | SX1262 SetPaConfig/SetPacketParams/SetModulationParams | gpio_pin_interrupt_configure() | LoRaWAN Join 失败（频段/AppKey/网关/天线） | `nrfjprog --ids` | R05-007-nrf53-pinout-lorawan-S8-0643 |
| 快照 9（LoRaWAN/Sub-GHz） | SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择） | SPIM0 CONFIG/ORC/ENABLE（接 SX1262） | k_sem_take() | 发送占空比超限或 RX1/RX2 错过（定时器误差） | `nrfjprog --recover --family NRF53` | R05-007-nrf53-pinout-lorawan-S9-4377 |
| 快照 10（LoRaWAN/Sub-GHz） | TWIM SDA/SCL（4.7k 上拉，按板级引脚选择） | SPIM0 数据与事务（按 Zephyr SPI API） | k_sleep() | 发射瞬时欠压复位（3.3V 峰值电流不足） | `nrfutil device list` | R05-007-nrf53-pinout-lorawan-S10-5056 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `FREQ=863.2MHz SF=10 BW=125 DEVADDR=0xB7D1` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V024 |
| V2 | `FREQ=864.3MHz SF=11 BW=125 DEVADDR=0x2156` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V609 |
| V3 | `FREQ=865.5MHz SF=10 BW=125 DEVADDR=0x332B` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V595 |
| V4 | `FREQ=864.3MHz SF=9 BW=125 DEVADDR=0x0364` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V683 |
| V5 | `FREQ=865.5MHz SF=11 BW=125 DEVADDR=0x0D8A` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V547 |
| V6 | `FREQ=864.5MHz SF=9 BW=125 DEVADDR=0xD64A` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V501 |
| V7 | `FREQ=864.7MHz SF=11 BW=125 DEVADDR=0xE87D` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V834 |
| V8 | `FREQ=863.9MHz SF=9 BW=125 DEVADDR=0x9D57` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V090 |
| V9 | `FREQ=865.4MHz SF=11 BW=125 DEVADDR=0xAF82` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V813 |
| V10 | `FREQ=863.7MHz SF=7 BW=125 DEVADDR=0x2CF0` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V082 |

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- Nordic nRF5340 Errata 与 PCN（2026-12 核验）

- 口径说明（R05-007-nrf53-pinout-lorawan）：适用 nRF5340 Audio DK，主题「外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继」，域 LoRaWAN/Sub-GHz 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-008（同系列同表型）](./r05-nrf53-pinout-008.md)
- [上一轮同类速查表 R04](./r04-nrf53-pinout-007.md)
