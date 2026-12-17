---
title: "RP2040/RP2350 跨代｜RP2040 ↔ RP2350 移植/验证速查表：从 RP2040 迁到 RP2350——外接 802.15.4/Thread 模组（UART/SPI）：模组低功耗与主控休眠（R05-001）"
description: "RP2040 ↔ RP2350 移植/验证速查表：外接 802.15.4/Thread 模组（UART/SPI）：模组低功耗与主控休眠；适用 RP2040 ↔ RP2350 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
  - "series/rp2040-rp2350-cross"
  - "topic/thread"
  - "thread"
  - "round/r05"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "移植/验证"
series: "rp2040-rp2350-cross"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2040 ↔ RP2350 / RP2040 ↔ RP2350 / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
  - "Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）"
---

# RP2040/RP2350 跨代｜RP2040 ↔ RP2350 移植/验证速查表：从 RP2040 迁到 RP2350——外接 802.15.4/Thread 模组（UART/SPI）：模组低功耗与主控休眠（R05-001）

> **适用型号/版本**：RP2040 ↔ RP2350（代表：RP2040 ↔ RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-001 ｜ **本页**：R05-001-rp2040-rp2350-cross-porting-thread

## 适用范围与版本

- 适用型号：RP2040 ↔ RP2350
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：模组低功耗与主控休眠
- 能力口径A：RP2040 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 能力口径B：RP2350 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：移植/验证（rp2040-rp2350 / rp2040-rp2350-cross）
- 核验日期：2026-12-16
- 本页编号：R05-001-rp2040-rp2350-cross-porting-thread

## 12 个核心要点

1. **迁移范围与版本基线｜从 RP2040 平台迁到 RP2350 平台**：本篇比较 RP2040 与 RP2350 在「外接 802.15.4/Thread 模组（UART/SPI）：模组低功耗与主控休眠」（Thread/Zigbee/802.15.4）上的实现差异，核验日期 2026-12-16，本表编号 R05-001-rp2040-rp2350-cross-porting-thread；源 SDK 基线 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x，目标 SDK 基线 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x，源文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual，目标文档 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：RP2040：无内置 IEEE 802.15.4，本页按 UART/SPI 外接 802.15.4/Thread 模组扩展，主控用 pico-sdk UART/SPI + GPIO 解析 AT 或自定义帧；也可在带 USB 主机的 Linux 主机侧接 802.15.4 协调器做边界路由器，本表以主控外接模组口径。（RP2040 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；RP2350：无内置 IEEE 802.15.4，本页按 UART/SPI 外接 802.15.4/Thread 模组扩展，主控用 pico-sdk UART/SPI + GPIO 解析 AT 或自定义帧；也可在带 USB 主机的 Linux 主机侧接 802.15.4 协调器做边界路由器，本表以主控外接模组口径。（RP2350 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器） 与 UART RX 缓冲溢出（事件行过长/轮询慢） 分别来自源/目标，逐项核实后再动手改写。
3. **引脚/天线/电平/供电对照**：RP2040：GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用）；GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择）。RP2350：GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT）；GPIO18/GPIO19（I2C1 SDA/SCL 或 UART1，4.7k 上拉）。RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；建立逐引脚映射表，复核 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：RP2040：CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI/UART/PIO 时钟与复位）；UART0_UARTCR/UARTIBRD/UARTFBRD/UARTLCR_H/UARTFR/UARTDR（AT 模组串口）。RP2350：CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI/UART/PIO 时钟与复位）；UART0_UARTCR/UARTIBRD/UARTFBRD/UARTLCR_H/UARTFR/UARTDR（AT 模组串口）。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：RP2040：gpio_init()；gpio_put()；命令 `echo verify`。RP2350：gpio_init()；gpio_put()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档复核。
6. **协议栈/安全/缓冲与迁移对照表运用方法**：RP2040：若运用带无线板卡做网关，需明确主控仅通过串口/网络与模组通信，不把外接 802.15.4 能力写成片内；RP2350：若运用带无线板卡做网关，需明确主控仅通过串口/网络与模组通信，不把外接 802.15.4 能力写成片内。对照表 5 行给出引脚/控制器/API/错误/复验维度，查验卡与示例向量带 R05-001-rp2040-rp2350-cross-porting-thread 定位码；先按 先查验 GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器） 与 UART RX 缓冲溢出（事件行过长/轮询慢） 建立差异清单，再按行复验，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉查验**：除本域 Thread/Zigbee/802.15.4 外，迁移还要查验 Wi-Fi/802.11（Wi-Fi）：RP2040 的 Pico W 板载 CYW43439 2.4 GHz Wi-Fi（STA/AP 按 pico-sdk cyw43_arch 支持），通过 SPI/PIO 与 RP 芯片连接，LwIP 由 cyw43_arch 集成；非 W 板卡无此芯片，务必改用外接 ESP-AT 模组；RP2350 的 Pico 2 W 板载 CYW43439 2.4 GHz Wi-Fi（STA/AP 按 pico-sdk cyw43_arch 支持），通过 SPI/PIO 与 RP 芯片连接，LwIP 由 cyw43_arch 集成；非 W 板卡无此芯片，务必改用外接 ESP-AT 模组；BLE/蓝牙低功耗（BLE）：RP2040 的 Pico W 板载 CYW43439 支持 2.4 GHz BLE（pico-sdk 相应版本的 BTstack 示例提供 HCI/GAP/GATT），BLE 与 Wi-Fi 共用 CYW43439 与板载天线，需按 SDK 版本校验共存与协议栈资源；非 W 板卡需外接 BLE 模组；RP2350 的 Pico 2 W 板载 CYW43439 支持 2.4 GHz BLE（pico-sdk 相应版本的 BTstack 示例提供 HCI/GAP/GATT），BLE 与 Wi-Fi 共用 CYW43439 与板载天线，需按 SDK 版本校验共存与协议栈资源；非 W 板卡需外接 BLE 模组；以太网/LwIP（以太网）：RP2040 无内置以太网 MAC，本篇按 SPI0（GPIO6–9）外接 W5500 以太网控制器，由 pico-sdk SPI + GPIO 访问 W5500 Socket 寄存器，LwIP 可通过 W5500 驱动或应用层 Socket 封装接入；CS/INT/RST 独立 GPIO；RP2350 无内置以太网 MAC，本篇按 SPI0（GPIO6–9）外接 W5500 以太网控制器，由 pico-sdk SPI + GPIO 访问 W5500 Socket 寄存器，LwIP 可通过 W5500 驱动或应用层 Socket 封装接入；CS/INT/RST 独立 GPIO；LoRaWAN/Sub-GHz（LoRaWAN）：RP2040 无内置 Sub-GHz 射频，本篇按 SPI0/SPI1 外接 SX1262/SX1276 LoRa 模组，主控负责 SPI 事务、RESET/BUSY/DIO1 时序与定时调度，可运行 LoRaWAN 协议栈或运用 AT 固件模组；天线 50 Ω 匹配与净空按模组规格书；RP2350 无内置 Sub-GHz 射频，本篇按 SPI0/SPI1 外接 SX1262/SX1276 LoRa 模组，主控负责 SPI 事务、RESET/BUSY/DIO1 时序与定时调度，可运行 LoRaWAN 协议栈或运用 AT 固件模组；天线 50 Ω 匹配与净空按模组规格书；MQTT/HTTP/应用协议（MQTT）：RP2040 在 Pico W 的 CYW43439 + LwIP 上运行 MQTT 客户端（lwIP mqtt API 或 MQTT 库），通过 cyw43_arch 管理 Wi-Fi 连接与 lwIP 轮询；非 W 板卡改用外接 ESP-AT 的 MQTT AT 指令；RP2350 在 Pico 2 W 的 CYW43439 + LwIP 上运行 MQTT 客户端（lwIP mqtt API 或 MQTT 库），通过 cyw43_arch 管理 Wi-Fi 连接与 lwIP 轮询；非 W 板卡改用外接 ESP-AT 的 MQTT AT 指令；TLS/DTLS/安全连接（TLS）：RP2040 在 Pico W 的 CYW43439 + LwIP 上运用 mbedTLS（pico-sdk 提供 mbedtls 库或 altcp_tls）实现 TLS 1.2/1.3，证书与时间源由应用提供；非 W 板卡改用外接 AT 模组的 SSL 终端；RP2350 在 Pico 2 W 的 CYW43439 + LwIP 上运用 mbedTLS（pico-sdk 提供 mbedtls 库或 altcp_tls）实现 TLS 1.2/1.3，证书与时间源由应用提供；非 W 板卡改用外接 AT 模组的 SSL 终端；TCP/UDP/IP/网络调试（TCP/UDP）：RP2040 在 Pico W 的 CYW43439 + LwIP 上运用 BSD socket API 实现 TCP/UDP/HTTP，pico-sdk cyw43_arch 提供 Wi-Fi 与 lwIP 集成；非 W 板卡运用 UART AT 模组或 SPI W5500 方案；RP2350 在 Pico 2 W 的 CYW43439 + LwIP 上运用 BSD socket API 实现 TCP/UDP/HTTP，pico-sdk cyw43_arch 提供 Wi-Fi 与 lwIP 集成；非 W 板卡运用 UART AT 模组或 SPI W5500 方案。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：RP2040：SX1262 LoRa 模组（SPI0/SPI1 + RESET/BUSY/DIO1）；I2C OLED 状态屏（GPIO4/5 I2C0）。RP2350：SX1262 LoRa 模组（SPI0/SPI1 + RESET/BUSY/DIO1）；I2C OLED 状态屏（GPIO4/5 I2C0）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：RP2040：模组供电跌落（射频峰值电流）；边界路由器前缀/防火墙阻断 IPv6；SPI 模组 CS/时钟模式不匹配。RP2350：模组供电跌落（射频峰值电流）；边界路由器前缀/防火墙阻断 IPv6；SPI 模组 CS/时钟模式不匹配。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：RP2040：非 W 板卡外接 802.15.4/Thread 模组时，UART TX/RX 交叉共地并先测试 AT/帧协议，Thread 入网参数需与边界路由器一致（Channel/PAN ID/Master Key），入网后保存网络参数并处理父节点切换；RP2350：非 W 板卡外接 802.15.4/Thread 模组时，UART TX/RX 交叉共地并先测试 AT/帧协议，Thread 入网参数需与边界路由器一致（Channel/PAN ID/Master Key），入网后保存网络参数并处理父节点切换。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与目标 SDK 版本比对勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 RP2350 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 RP2040 与 RP2350 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-001-rp2040-rp2350-cross-porting-thread；源侧 RP2040 根据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG），目标侧 RP2350 根据 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节） 与 Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 对照维度 | RP2040 做法/事实 | RP2350 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | RP2040：GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用） | RP2350：GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT） | 按「外接 802.15.4/Thread 模组（UART/SPI）：模组低功耗与主控休眠」逐项改写并回归；先查 RP2040 与 RP2350 的协议能力口径，再执行验证步骤（R05-001） |
| 控制器实例/寄存器/接口 | RP2040：CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI/UART/PIO 时钟与复位） | RP2350：CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI/UART/PIO 时钟与复位） | 按「外接 802.15.4/Thread 模组（UART/SPI）：模组低功耗与主控休眠」逐项改写并回归；先查 RP2040 与 RP2350 的协议能力口径，再执行验证步骤（R05-001） |
| API/命令/工具链 | RP2040：gpio_init() | RP2350：gpio_init() | 按「外接 802.15.4/Thread 模组（UART/SPI）：模组低功耗与主控休眠」逐项改写并回归；先查 RP2040 与 RP2350 的协议能力口径，再执行验证步骤（R05-001） |
| 错误码/重试/日志 | RP2040：模组供电跌落（射频峰值电流） | RP2350：模组供电跌落（射频峰值电流） | 按「外接 802.15.4/Thread 模组（UART/SPI）：模组低功耗与主控休眠」逐项改写并回归；先查 RP2040 与 RP2350 的协议能力口径，再执行验证步骤（R05-001） |
| 固件/安全/验证与回归 | RP2040：picotool load -x build/blink.uf2 | RP2350：picotool load -x build/blink.uf2 | 按「外接 802.15.4/Thread 模组（UART/SPI）：模组低功耗与主控休眠」逐项改写并回归；先查 RP2040 与 RP2350 的协议能力口径，再执行验证步骤（R05-001） |

## 命令 / 代码片段

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · RP2040 · R05-001
// 主题: 外接 802.15.4/Thread 模组（UART/SPI）：模组低功耗与主控休眠 | 构建示例: cmake -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH
// 外接 802.15.4/Thread 模组（UART AT，主控不声称片内 IEEE 802.15.4）
#include "pico/stdlib.h"
#include "hardware/uart.h"
void r05_ext_thread(void) {
    uart_init(uart1, 115200);
    uart_puts(uart1, "AT+JOIN\r\n");
    // 解析 OK/ERROR 与入网事件；dataset 与边界路由器一致，参数见 SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动）
}
```

### RP2350 侧片段

```c
// pico-sdk 2.1.x · RP2350 · RP2350 · R05-001
// 主题: 外接 802.15.4/Thread 模组（UART/SPI）：模组低功耗与主控休眠 | 构建示例: cmake -DPICO_BOARD=pico2_w -DPICO_SDK_PATH=$PICO_SDK_PATH
// 外接 802.15.4/Thread 模组（UART AT，主控不声称片内 IEEE 802.15.4）
#include "pico/stdlib.h"
#include "hardware/uart.h"
void r05_ext_thread(void) {
    uart_init(uart1, 115200);
    uart_puts(uart1, "AT+JOIN\r\n");
    // 解析 OK/ERROR 与入网事件；dataset 与边界路由器一致，参数见 SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动）
}
```

## 使用与核验建议

围绕 RP2040 ↔ RP2350 的「外接 802.15.4/Thread 模组（UART/SPI）：模组低功耗与主控休眠」，先在实板或仿真中测试 RP2040：GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用），再对照 RP2040：模组 AT 无响应（TX/RX/波特率/共地） 与下方表格完成无线/网络链路复核。 本页给出从 RP2040 平台迁到 RP2350 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；宜先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-001-rp2040-rp2350-cross-porting-thread）。

## 易错点与边界条件

- RP2350：入网失败（PAN ID/Channel/Master Key/边界路由器不匹配）（本表 R05-001-rp2040-rp2350-cross-porting-thread 观察项）。
- RP2350：AT 返回 ERROR（命令集/参数格式）（本表 R05-001-rp2040-rp2350-cross-porting-thread 观察项）。
- RP2350：UART RX 缓冲溢出（事件行过长/轮询慢）（本表 R05-001-rp2040-rp2350-cross-porting-thread 观察项）。
- 电气边界：RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误，焦点 RP2040：GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用） 的驱动能力、上下拉、耐压与天线匹配按本表数据手册复核，实板异常先断电量测再上电。（本表 R05-001-rp2040-rp2350-cross-porting-thread）
- 版本边界：R05-001-rp2040-rp2350-cross-porting-thread 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 RP2040 平台迁到 RP2350 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 RP2040 与 RP2350 的 Thread/Zigbee/802.15.4 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 RP2040：GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用） 的目标接口与 rp2040→rp2350 差异（R05-001-rp2040-rp2350-cross-porting-thread）。
- 步骤 2（控制器/寄存器/接口）：把源侧 CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI/UART/PIO 时钟与复位） 改写为目标侧 CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI/UART/PIO 时钟与复位），重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-001-rp2040-rp2350-cross-porting-thread）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 gpio_init() 改写为目标侧 gpio_init()，重写连接/收发/重试/TLS 证书与 模组供电跌落（射频峰值电流） 的错误恢复（R05-001-rp2040-rp2350-cross-porting-thread）。
- 步骤 4（工具链/实测/定位）：按目标侧 `picotool load -x build/blink.uf2` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-001-rp2040-rp2350-cross-porting-thread）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 RP2350 版本、实测数据与遗留差异（R05-001-rp2040-rp2350-cross-porting-thread）。

## R05 无线/网络实作任务单（R05-001）

- 任务 A（RP2040 ↔ RP2350）：围绕「外接 802.15.4/Thread 模组（UART/SPI）：模组低功耗与主控休眠」在 RP2040：GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用） 上搭建最小复验，记录 `cmake -G Ninja -B build -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH` 的输出，并比对 `RP2040：SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动）` 的读回值。
- 任务 B：以 RP2040：模组 AT 无响应（TX/RX/波特率/共地） 作交叉排查，对照 `RP2040：PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO）` 与 `RP2040：GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配）` 排查电平、天线/射频与协议状态标志，记录 R05-001 实测数据与日志。
- 任务 C：构造「RP2040：UART RX 缓冲溢出（事件行过长/轮询慢）」边界场景，按本篇定位步骤排查并用 `picotool info -a build/app.uf2` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 RP2040 ↔ RP2350｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：Thread/Zigbee/802.15.4（交叉八类）｜R05-001｜本表 R05-001-rp2040-rp2350-cross-porting-thread｜核验人/日期：______。

```bash
# R05-001 复核命令单 | RP2040 ↔ RP2350 | RP2040 ↔ RP2350
# 主题: 外接 802.15.4/Thread 模组（UART/SPI）：模组低功耗与主控休眠 | 域: Thread/Zigbee/802.15.4 | 焦点: RP2040：GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用）
screen /dev/ttyACM0 115200
cmake -G Ninja -B build -DPICO_BOARD=pico2_w -DPICO_SDK_PATH=$PICO_SDK_PATH
cmake -G Ninja -B build -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
echo 'verify R05-001 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | RP2040：GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配）；RP2040：GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择） | RP2040：IO_BANK0_GPIOx_CTRL（引脚功能/中断） / RP2350：GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用） 的复用、电平与天线净空核对 | R05-001-P964 |
| 寄存器/接口与配置值（示例） | RP2040：PADS_BANK0_GPIOx（上下拉/驱动强度） / RP2350：PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO） | 示例位域/配置值 0x30；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R05-001-R186 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 21 ms；超时示例 516 ms；速率档位示例 600 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-001-T504 |
| 保护/恢复与错误项 | 错误示例：RP2350：AT 返回 ERROR（命令集/参数格式）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-001-E305 |
| 复核命令与证据 | `cmake -G Ninja -B build -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH` | RP2040 ↔ RP2350；保留日志/抓包/波形/寄存器读回与版本 | R05-001-C749 |

- 本页核对顺序：RP2040：GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配） → RP2040：PADS_BANK0_GPIOx（上下拉/驱动强度） → RP2350：AT 返回 ERROR（命令集/参数格式） → `cmake -G Ninja -B build -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-001-rp2040-rp2350-cross-porting-thread-8599；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 RP2350：GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Thread/Zigbee/802.15.4） | RP2040：GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择） | RP2350：PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO） | RP2350：uart_is_readable() | RP2040：AT 返回 ERROR（命令集/参数格式） | `cmake -G Ninja -B build -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH` | R05-001-rp2040-rp2350-cross-porting-thread-S1-5536 |
| 快照 2（Thread/Zigbee/802.15.4） | RP2040：GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT） | RP2350：DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运） | RP2350：spi_init() | RP2040：UART RX 缓冲溢出（事件行过长/轮询慢） | `ninja -C build` | R05-001-rp2040-rp2350-cross-porting-thread-S2-4190 |
| 快照 3（Thread/Zigbee/802.15.4） | RP2350：GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用） | RP2350：IO_BANK0_GPIOx_CTRL（引脚功能/中断） | RP2040：uart_init() | RP2350：模组 AT 无响应（TX/RX/波特率/共地） | `picotool info -a build/app.uf2` | R05-001-rp2040-rp2350-cross-porting-thread-S3-2608 |
| 快照 4（Thread/Zigbee/802.15.4） | RP2350：GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器） | RP2350：PADS_BANK0_GPIOx（上下拉/驱动强度） | RP2040：uart_puts() | RP2350：入网失败（PAN ID/Channel/Master Key/边界路由器不匹配） | `picotool load -x build/app.uf2` | R05-001-rp2040-rp2350-cross-porting-thread-S4-0423 |
| 快照 5（Thread/Zigbee/802.15.4） | RP2350：GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配） | RP2040：SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动） | RP2040：uart_getc() | RP2350：AT 返回 ERROR（命令集/参数格式） | `screen /dev/ttyACM0 115200` | R05-001-rp2040-rp2350-cross-porting-thread-S5-7719 |
| 快照 6（Thread/Zigbee/802.15.4） | RP2350：GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用） | RP2040：PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO） | RP2040：uart_is_readable() | RP2350：UART RX 缓冲溢出（事件行过长/轮询慢） | `cmake -G Ninja -B build -DPICO_BOARD=pico2_w -DPICO_SDK_PATH=$PICO_SDK_PATH` | R05-001-rp2040-rp2350-cross-porting-thread-S6-5273 |
| 快照 7（Thread/Zigbee/802.15.4） | RP2350：GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择） | RP2040：DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运） | RP2040：spi_init() | RP2040：模组 AT 无响应（TX/RX/波特率/共地） | `cmake -G Ninja -B build -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH` | R05-001-rp2040-rp2350-cross-porting-thread-S7-9308 |
| 快照 8（Thread/Zigbee/802.15.4） | RP2350：GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT） | RP2040：IO_BANK0_GPIOx_CTRL（引脚功能/中断） | RP2350：uart_init() | RP2040：入网失败（PAN ID/Channel/Master Key/边界路由器不匹配） | `ninja -C build` | R05-001-rp2040-rp2350-cross-porting-thread-S8-1718 |
| 快照 9（Thread/Zigbee/802.15.4） | RP2040：GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用） | RP2040：PADS_BANK0_GPIOx（上下拉/驱动强度） | RP2350：uart_puts() | RP2040：AT 返回 ERROR（命令集/参数格式） | `picotool info -a build/app.uf2` | R05-001-rp2040-rp2350-cross-porting-thread-S9-6369 |
| 快照 10（Thread/Zigbee/802.15.4） | RP2040：GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器） | RP2350：SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动） | RP2350：uart_getc() | RP2040：UART RX 缓冲溢出（事件行过长/轮询慢） | `picotool load -x build/app.uf2` | R05-001-rp2040-rp2350-cross-porting-thread-S10-3462 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH=12 PAN=0xC38D ROLE=child SED=2 POLL=564ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V821 |
| V2 | `CH=24 PAN=0x50AB ROLE=child SED=1 POLL=450ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V975 |
| V3 | `CH=11 PAN=0x0387 ROLE=child SED=3 POLL=219ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V606 |
| V4 | `CH=13 PAN=0x5A84 ROLE=child SED=4 POLL=329ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V306 |
| V5 | `CH=26 PAN=0x45BB ROLE=child SED=2 POLL=640ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V324 |
| V6 | `CH=20 PAN=0xF990 ROLE=child SED=1 POLL=731ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V468 |
| V7 | `CH=15 PAN=0x6200 ROLE=child SED=4 POLL=303ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V247 |
| V8 | `CH=14 PAN=0x0C58 ROLE=child SED=4 POLL=362ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V431 |
| V9 | `CH=18 PAN=0x2868 ROLE=child SED=3 POLL=975ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V684 |
| V10 | `CH=17 PAN=0x72E2 ROLE=child SED=4 POLL=103ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V957 |

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）
- Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）

- 口径说明（R05-001-rp2040-rp2350-cross-porting-thread）：适用 RP2040 ↔ RP2350，主题「外接 802.15.4/Thread 模组（UART/SPI）：模组低功耗与主控休眠」，域 Thread/Zigbee/802.15.4 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-002（同系列同表型）](./r05-rp2040-rp2350-cross-porting-002.md)
- [上一轮同类速查表 R04](./r04-rp2040-rp2350-cross-porting-001.md)
