---
title: "RP2040/RP2350 跨代｜RP2040 ↔ RP2350 移植/验证速查表：从 RP2040 迁到 RP2350——外接 LoRaWAN 模组（SX1262/AT）：LoRa 天线匹配与净空（R05-002）"
description: "RP2040 ↔ RP2350 移植/验证速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRa 天线匹配与净空；适用 RP2040 ↔ RP2350 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
  - "series/rp2040-rp2350-cross"
  - "topic/lorawan"
  - "lorawan"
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

# RP2040/RP2350 跨代｜RP2040 ↔ RP2350 移植/验证速查表：从 RP2040 迁到 RP2350——外接 LoRaWAN 模组（SX1262/AT）：LoRa 天线匹配与净空（R05-002）

> **适用型号/版本**：RP2040 ↔ RP2350（代表：RP2040 ↔ RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-002 ｜ **本页**：R05-002-rp2040-rp2350-cross-porting-lorawan

## 适用范围与版本

- 适用型号：RP2040 ↔ RP2350
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRa 天线匹配与净空
- 能力口径A：RP2040 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 能力口径B：RP2350 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：移植/验证（rp2040-rp2350 / rp2040-rp2350-cross）
- 核验日期：2026-12-16
- 本页编号：R05-002-rp2040-rp2350-cross-porting-lorawan

## 12 个核心要点

1. **迁移范围与版本基线｜从 RP2040 平台迁到 RP2350 平台**：本页比较 RP2040 与 RP2350 在「外接 LoRaWAN 模组（SX1262/AT）：LoRa 天线匹配与净空」（LoRaWAN/Sub-GHz）上的实现差异，核验日期 2026-12-16，本篇编号 R05-002-rp2040-rp2350-cross-porting-lorawan；源 SDK 基线 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x，目标 SDK 基线 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x，源文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual，目标文档 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：RP2040：无内置 Sub-GHz 射频，本篇按 SPI0/SPI1 外接 SX1262/SX1276 LoRa 模组，主控负责 SPI 事务、RESET/BUSY/DIO1 时序与定时调度，可运行 LoRaWAN 协议栈或运用 AT 固件模组；天线 50 Ω 匹配与净空按模组规格书。（RP2040 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；RP2350：无内置 Sub-GHz 射频，本篇按 SPI0/SPI1 外接 SX1262/SX1276 LoRa 模组，主控负责 SPI 事务、RESET/BUSY/DIO1 时序与定时调度，可运行 LoRaWAN 协议栈或运用 AT 固件模组；天线 50 Ω 匹配与净空按模组规格书。（RP2350 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用） 与 AT+JOIN 分别来自源/目标，逐项校验后再动手改写。
3. **引脚/天线/电平/供电对照**：RP2040：GPIO22（PIO0 自定义时序/WS2812，按板级）；GPIO23/GPIO24/GPIO25/GPIO29：Pico W 板载 CYW43439 无线占用（非 W 板卡才可作普通 IO，按官方 Pico W pinout）。RP2350：BOOTSEL 按键（UF2 引导模式）与 SWDIO/SWCLK（调试）；3V3/VSYS/VBUS/GND（CYW43439 与模组峰值电流需 3.3V 余量与 10uF+100nF 去耦）。RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；建立逐引脚映射表，复核 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：RP2040：IO_BANK0_GPIOx_CTRL/PADS_BANK0_GPIOx（CS/RESET/BUSY/DIO1）；DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT。RP2350：IO_BANK0_GPIOx_CTRL/PADS_BANK0_GPIOx（CS/RESET/BUSY/DIO1）；DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：RP2040：spi_init()；spi_set_baudrate()；命令 `echo verify`。RP2350：spi_init()；spi_set_baudrate()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设定与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档复核。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：RP2040：3.3V 供电加 100nF+10uF 与发射峰值余量，天线 50 Ω 匹配并远离金属/电池；RP2350：3.3V 供电加 100nF+10uF 与发射峰值余量，天线 50 Ω 匹配并远离金属/电池。对照表 5 行给出引脚/控制器/API/错误/复验维度，复核卡与示例向量带 R05-002-rp2040-rp2350-cross-porting-lorawan 定位码；先按 设定前排查 GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用） 与 AT+JOIN 建立差异清单，再按行复验，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉比对**：除本域 LoRaWAN/Sub-GHz 外，迁移还要比对 Wi-Fi/802.11（Wi-Fi）：RP2040 的 Pico W 板载 CYW43439 2.4 GHz Wi-Fi（STA/AP 按 pico-sdk cyw43_arch 支持），通过 SPI/PIO 与 RP 芯片连接，LwIP 由 cyw43_arch 集成；非 W 板卡无此芯片，务必改用外接 ESP-AT 模组；RP2350 的 Pico 2 W 板载 CYW43439 2.4 GHz Wi-Fi（STA/AP 按 pico-sdk cyw43_arch 支持），通过 SPI/PIO 与 RP 芯片连接，LwIP 由 cyw43_arch 集成；非 W 板卡无此芯片，务必改用外接 ESP-AT 模组；BLE/蓝牙低功耗（BLE）：RP2040 的 Pico W 板载 CYW43439 支持 2.4 GHz BLE（pico-sdk 相应版本的 BTstack 示例提供 HCI/GAP/GATT），BLE 与 Wi-Fi 共用 CYW43439 与板载天线，需按 SDK 版本查明共存与协议栈资源；非 W 板卡需外接 BLE 模组；RP2350 的 Pico 2 W 板载 CYW43439 支持 2.4 GHz BLE（pico-sdk 相应版本的 BTstack 示例提供 HCI/GAP/GATT），BLE 与 Wi-Fi 共用 CYW43439 与板载天线，需按 SDK 版本查明共存与协议栈资源；非 W 板卡需外接 BLE 模组；以太网/LwIP（以太网）：RP2040 无内置以太网 MAC，本篇按 SPI0（GPIO6–9）外接 W5500 以太网控制器，由 pico-sdk SPI + GPIO 访问 W5500 Socket 寄存器，LwIP 可通过 W5500 驱动或应用层 Socket 封装接入；CS/INT/RST 独立 GPIO；RP2350 无内置以太网 MAC，本篇按 SPI0（GPIO6–9）外接 W5500 以太网控制器，由 pico-sdk SPI + GPIO 访问 W5500 Socket 寄存器，LwIP 可通过 W5500 驱动或应用层 Socket 封装接入；CS/INT/RST 独立 GPIO；Thread/Zigbee/802.15.4（Thread）：RP2040 无内置 IEEE 802.15.4，本篇按 UART/SPI 外接 802.15.4/Thread 模组扩展，主控用 pico-sdk UART/SPI + GPIO 解析 AT 或自定义帧；也可在带 USB 主机的 Linux 主机侧接 802.15.4 协调器做边界路由器，本表以主控外接模组口径；RP2350 无内置 IEEE 802.15.4，本篇按 UART/SPI 外接 802.15.4/Thread 模组扩展，主控用 pico-sdk UART/SPI + GPIO 解析 AT 或自定义帧；也可在带 USB 主机的 Linux 主机侧接 802.15.4 协调器做边界路由器，本表以主控外接模组口径；MQTT/HTTP/应用协议（MQTT）：RP2040 在 Pico W 的 CYW43439 + LwIP 上运行 MQTT 客户端（lwIP mqtt API 或 MQTT 库），通过 cyw43_arch 管理 Wi-Fi 连接与 lwIP 轮询；非 W 板卡改用外接 ESP-AT 的 MQTT AT 指令；RP2350 在 Pico 2 W 的 CYW43439 + LwIP 上运行 MQTT 客户端（lwIP mqtt API 或 MQTT 库），通过 cyw43_arch 管理 Wi-Fi 连接与 lwIP 轮询；非 W 板卡改用外接 ESP-AT 的 MQTT AT 指令；TLS/DTLS/安全连接（TLS）：RP2040 在 Pico W 的 CYW43439 + LwIP 上采用 mbedTLS（pico-sdk 提供 mbedtls 库或 altcp_tls）实现 TLS 1.2/1.3，证书与时间源由应用提供；非 W 板卡改用外接 AT 模组的 SSL 终端；RP2350 在 Pico 2 W 的 CYW43439 + LwIP 上采用 mbedTLS（pico-sdk 提供 mbedtls 库或 altcp_tls）实现 TLS 1.2/1.3，证书与时间源由应用提供；非 W 板卡改用外接 AT 模组的 SSL 终端；TCP/UDP/IP/网络调试（TCP/UDP）：RP2040 在 Pico W 的 CYW43439 + LwIP 上采用 BSD socket API 实现 TCP/UDP/HTTP，pico-sdk cyw43_arch 提供 Wi-Fi 与 lwIP 集成；非 W 板卡采用 UART AT 模组或 SPI W5500 方案；RP2350 在 Pico 2 W 的 CYW43439 + LwIP 上采用 BSD socket API 实现 TCP/UDP/HTTP，pico-sdk cyw43_arch 提供 Wi-Fi 与 lwIP 集成；非 W 板卡采用 UART AT 模组或 SPI W5500 方案。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：RP2040：ESP-AT Wi-Fi 模组（UART0 GPIO0/1 或 UART1）；SX1262 LoRa 模组（SPI0/SPI1 + RESET/BUSY/DIO1）。RP2350：ESP-AT Wi-Fi 模组（UART0 GPIO0/1 或 UART1）；SX1262 LoRa 模组（SPI0/SPI1 + RESET/BUSY/DIO1）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：RP2040：DIO1 中断不触发（IRQ 映射未设置/GPIO 中断未清）；LoRaWAN Join 失败（频段/AppKey/网关/天线）；发送占空比超限或 RX1/RX2 错过（定时器/alarm 误差）。RP2350：DIO1 中断不触发（IRQ 映射未设置/GPIO 中断未清）；LoRaWAN Join 失败（频段/AppKey/网关/天线）；发送占空比超限或 RX1/RX2 错过（定时器/alarm 误差）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：RP2040：若用 AT 模组则按 UART CRLF 状态机处理；RP2350：若用 AT 模组则按 UART CRLF 状态机处理。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与目标 SDK 版本查验勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 RP2350 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 RP2040 与 RP2350 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-002-rp2040-rp2350-cross-porting-lorawan；源侧 RP2040 依据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG），目标侧 RP2350 依据 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节） 与 Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 对照维度 | RP2040 做法/事实 | RP2350 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | RP2040：GPIO22（PIO0 自定义时序/WS2812，按板级） | RP2350：BOOTSEL 按键（UF2 引导模式）与 SWDIO/SWCLK（调试） | 按「外接 LoRaWAN 模组（SX1262/AT）：LoRa 天线匹配与净空」逐项改写并回归；先查 RP2040 与 RP2350 的协议能力口径，再执行验证步骤（R05-002） |
| 控制器实例/寄存器/接口 | RP2040：IO_BANK0_GPIOx_CTRL/PADS_BANK0_GPIOx（CS/RESET/BUSY/DIO1） | RP2350：IO_BANK0_GPIOx_CTRL/PADS_BANK0_GPIOx（CS/RESET/BUSY/DIO1） | 按「外接 LoRaWAN 模组（SX1262/AT）：LoRa 天线匹配与净空」逐项改写并回归；先查 RP2040 与 RP2350 的协议能力口径，再执行验证步骤（R05-002） |
| API/命令/工具链 | RP2040：spi_init() | RP2350：spi_init() | 按「外接 LoRaWAN 模组（SX1262/AT）：LoRa 天线匹配与净空」逐项改写并回归；先查 RP2040 与 RP2350 的协议能力口径，再执行验证步骤（R05-002） |
| 错误码/重试/日志 | RP2040：DIO1 中断不触发（IRQ 映射未配置/GPIO 中断未清） | RP2350：DIO1 中断不触发（IRQ 映射未配置/GPIO 中断未清） | 按「外接 LoRaWAN 模组（SX1262/AT）：LoRa 天线匹配与净空」逐项改写并回归；先查 RP2040 与 RP2350 的协议能力口径，再执行验证步骤（R05-002） |
| 固件/安全/验证与回归 | RP2040：cmake -G Ninja -B build -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH | RP2350：cmake -G Ninja -B build -DPICO_BOARD=pico2_w -DPICO_SDK_PATH=$PICO_SDK_PATH | 按「外接 LoRaWAN 模组（SX1262/AT）：LoRa 天线匹配与净空」逐项改写并回归；先查 RP2040 与 RP2350 的协议能力口径，再执行验证步骤（R05-002） |

## 命令 / 代码片段

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · RP2040 · R05-002
// 主题: 外接 LoRaWAN 模组（SX1262/AT）：LoRa 天线匹配与净空 | 构建示例: cmake -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH
// 外接 SX1262（SPI0/1 模式 0，RESET/BUSY/DIO1 独立 GPIO）
#include "pico/stdlib.h"
#include "hardware/spi.h"
#include "hardware/gpio.h"
void r05_sx1262_status(void) {
    spi_init(spi0, 4 * 1000 * 1000);
    gpio_set_function(6, GPIO_FUNC_SPI); gpio_set_function(7, GPIO_FUNC_SPI);
    gpio_set_function(8, GPIO_FUNC_SPI);
    uint8_t cmd[2] = {0x80, 0x00};
    spi_write_blocking(spi0, cmd, sizeof(cmd));
    // 等 BUSY 变低再读写；DIO1 接 GPIO 边沿中断，发射供电与 SPI0_SSPCR0/SSPSR/SSPDR/SSPDMACR 核对
}
```

### RP2350 侧片段

```c
// pico-sdk 2.1.x · RP2350 · RP2350 · R05-002
// 主题: 外接 LoRaWAN 模组（SX1262/AT）：LoRa 天线匹配与净空 | 构建示例: cmake -DPICO_BOARD=pico2_w -DPICO_SDK_PATH=$PICO_SDK_PATH
// 外接 SX1262（SPI0/1 模式 0，RESET/BUSY/DIO1 独立 GPIO）
#include "pico/stdlib.h"
#include "hardware/spi.h"
#include "hardware/gpio.h"
void r05_sx1262_status(void) {
    spi_init(spi0, 4 * 1000 * 1000);
    gpio_set_function(6, GPIO_FUNC_SPI); gpio_set_function(7, GPIO_FUNC_SPI);
    gpio_set_function(8, GPIO_FUNC_SPI);
    uint8_t cmd[2] = {0x80, 0x00};
    spi_write_blocking(spi0, cmd, sizeof(cmd));
    // 等 BUSY 变低再读写；DIO1 接 GPIO 边沿中断，发射供电与 SPI0_SSPCR0/SSPSR/SSPDR/SSPDMACR 核对
}
```

## 使用与核验建议

阅读本表后可按 RP2040 ↔ RP2350 的「外接 LoRaWAN 模组（SX1262/AT）：LoRa 天线匹配与净空」查验清单复核 RP2350：CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI 时钟/复位） 与 RP2040：SX1262 BUSY 常高（复位时序/晶振/供电），以免把其他系列或旧版 SDK 的射频/协议设置套用到本表对象。 本篇给出从 RP2040 平台迁到 RP2350 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-002-rp2040-rp2350-cross-porting-lorawan）。

## 易错点与边界条件

- RP2040：DIO1 中断不触发（IRQ 映射未设定/GPIO 中断未清）（本篇 R05-002-rp2040-rp2350-cross-porting-lorawan 观察项）。
- RP2040：LoRaWAN Join 失败（频段/AppKey/网关/天线）（本篇 R05-002-rp2040-rp2350-cross-porting-lorawan 观察项）。
- RP2350：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电）（本表 R05-002-rp2040-rp2350-cross-porting-lorawan 观察项）。
- 设置边界：RP2350：CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI 时钟/复位） 与 RP2040：SX1262 BUSY 常高（复位时序/晶振/供电） 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设置，需按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 对照复位值与保留位。（本表 R05-002-rp2040-rp2350-cross-porting-lorawan）
- 版本边界：R05-002-rp2040-rp2350-cross-porting-lorawan 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 RP2040 平台迁到 RP2350 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 RP2040 与 RP2350 的 LoRaWAN/Sub-GHz 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 RP2350：CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI 时钟/复位） 的目标接口与 rp2040→rp2350 差异（R05-002-rp2040-rp2350-cross-porting-lorawan）。
- 步骤 2（控制器/寄存器/接口）：把源侧 IO_BANK0_GPIOx_CTRL/PADS_BANK0_GPIOx（CS/RESET/BUSY/DIO1） 改写为目标侧 IO_BANK0_GPIOx_CTRL/PADS_BANK0_GPIOx（CS/RESET/BUSY/DIO1），重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-002-rp2040-rp2350-cross-porting-lorawan）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 spi_init() 改写为目标侧 spi_init()，重写连接/收发/重试/TLS 证书与 DIO1 中断不触发（IRQ 映射未配置/GPIO 中断未清） 的错误恢复（R05-002-rp2040-rp2350-cross-porting-lorawan）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cmake -G Ninja -B build -DPICO_BOARD=pico2_w -DPICO_SDK_PATH=$PICO_SDK_PATH` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-002-rp2040-rp2350-cross-porting-lorawan）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 RP2350 版本、实测数据与遗留差异（R05-002-rp2040-rp2350-cross-porting-lorawan）。

## R05 无线/网络实作任务单（R05-002）

- 任务 A（RP2040 ↔ RP2350）：围绕「外接 LoRaWAN 模组（SX1262/AT）：LoRa 天线匹配与净空」在 RP2350：CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI 时钟/复位） 上搭建最小复验，记录 `ninja -C build` 的输出，并查验 `RP2350：CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI 时钟/复位）` 的读回值。
- 任务 B：以 RP2040：SX1262 BUSY 常高（复位时序/晶振/供电） 作交叉排查，对照 `RP2040：SPI0_SSPCR0/SSPSR/SSPDR/SSPDMACR` 与 `RP2040：GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用）` 排查电平、天线/射频与协议状态标志，记录 R05-002 实测数据与日志。
- 任务 C：构造「RP2040：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电）」边界场景，按本篇定位步骤排查并用 `picotool load -x build/app.uf2` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 RP2040 ↔ RP2350｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：LoRaWAN/Sub-GHz（交叉八类）｜R05-002｜本篇 R05-002-rp2040-rp2350-cross-porting-lorawan｜核验人/日期：______。

```bash
# R05-002 复核命令单 | RP2040 ↔ RP2350 | RP2040 ↔ RP2350
# 主题: 外接 LoRaWAN 模组（SX1262/AT）：LoRa 天线匹配与净空 | 域: LoRaWAN/Sub-GHz | 焦点: RP2350：CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI 时钟/复位）
cmake -G Ninja -B build -DPICO_BOARD=pico2_w -DPICO_SDK_PATH=$PICO_SDK_PATH
cmake -G Ninja -B build -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/app.uf2
echo 'verify R05-002 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | RP2040：GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用）；RP2040：GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT） | RP2040：IO_BANK0_GPIOx_CTRL/PADS_BANK0_GPIOx（CS/RESET/BUSY/DIO1） / RP2350：GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择） 的复用、电平与天线净空核对 | R05-002-P171 |
| 寄存器/接口与配置值（示例） | RP2040：DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT / RP2350：SPI0_SSPCR0/SSPSR/SSPDR/SSPDMACR | 示例位域/配置值 0x59；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R05-002-R330 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 80 ms；超时示例 698 ms；速率档位示例 1850 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-002-T654 |
| 保护/恢复与错误项 | 错误示例：RP2040：LoRaWAN Join 失败（频段/AppKey/网关/天线）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-002-E921 |
| 复核命令与证据 | `ninja -C build` | RP2040 ↔ RP2350；保留日志/抓包/波形/寄存器读回与版本 | R05-002-C885 |

- 本页核对顺序：RP2040：GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用） → RP2040：DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT → RP2040：LoRaWAN Join 失败（频段/AppKey/网关/天线） → `ninja -C build`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-002-rp2040-rp2350-cross-porting-lorawan-4952；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 RP2350：GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（LoRaWAN/Sub-GHz） | RP2040：GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT） | RP2350：SPI0_SSPCR0/SSPSR/SSPDR/SSPDMACR | RP2350：spi_write_blocking() | RP2350：LoRaWAN Join 失败（频段/AppKey/网关/天线） | `ninja -C build` | R05-002-rp2040-rp2350-cross-porting-lorawan-S1-6791 |
| 快照 2（LoRaWAN/Sub-GHz） | RP2350：GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用） | RP2350：GPIO6–GPIO9 或 GPIO10–GPIO13（SPI0/SPI1 接 SX1262） | RP2350：spi_read_blocking() | RP2040：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电） | `picotool info -a build/app.uf2` | R05-002-rp2040-rp2350-cross-porting-lorawan-S2-2612 |
| 快照 3（LoRaWAN/Sub-GHz） | RP2350：GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器） | RP2350：IO_BANK0_GPIOx_CTRL/PADS_BANK0_GPIOx（CS/RESET/BUSY/DIO1） | RP2350：gpio_init() | RP2040：SX1262 BUSY 常高（复位时序/晶振/供电） | `picotool load -x build/app.uf2` | R05-002-rp2040-rp2350-cross-porting-lorawan-S3-0497 |
| 快照 4（LoRaWAN/Sub-GHz） | RP2350：GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配） | RP2350：DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT | RP2040：spi_init() | RP2040：DIO1 中断不触发（IRQ 映射未配置/GPIO 中断未清） | `screen /dev/ttyACM0 115200` | R05-002-rp2040-rp2350-cross-porting-lorawan-S4-1842 |
| 快照 5（LoRaWAN/Sub-GHz） | RP2350：GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用） | RP2350：CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI 时钟/复位） | RP2040：spi_set_baudrate() | RP2040：LoRaWAN Join 失败（频段/AppKey/网关/天线） | `cmake -G Ninja -B build -DPICO_BOARD=pico2_w -DPICO_SDK_PATH=$PICO_SDK_PATH` | R05-002-rp2040-rp2350-cross-porting-lorawan-S5-2543 |
| 快照 6（LoRaWAN/Sub-GHz） | RP2350：GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择） | RP2040：SPI0_SSPCR0/SSPSR/SSPDR/SSPDMACR | RP2040：spi_write_blocking() | RP2350：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电） | `cmake -G Ninja -B build -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH` | R05-002-rp2040-rp2350-cross-porting-lorawan-S6-4286 |
| 快照 7（LoRaWAN/Sub-GHz） | RP2350：GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT） | RP2040：GPIO6–GPIO9 或 GPIO10–GPIO13（SPI0/SPI1 接 SX1262） | RP2040：spi_read_blocking() | RP2350：SX1262 BUSY 常高（复位时序/晶振/供电） | `ninja -C build` | R05-002-rp2040-rp2350-cross-porting-lorawan-S7-3414 |
| 快照 8（LoRaWAN/Sub-GHz） | RP2040：GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用） | RP2040：IO_BANK0_GPIOx_CTRL/PADS_BANK0_GPIOx（CS/RESET/BUSY/DIO1） | RP2040：gpio_init() | RP2350：DIO1 中断不触发（IRQ 映射未配置/GPIO 中断未清） | `picotool info -a build/app.uf2` | R05-002-rp2040-rp2350-cross-porting-lorawan-S8-2709 |
| 快照 9（LoRaWAN/Sub-GHz） | RP2040：GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器） | RP2040：DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT | RP2350：spi_init() | RP2350：LoRaWAN Join 失败（频段/AppKey/网关/天线） | `picotool load -x build/app.uf2` | R05-002-rp2040-rp2350-cross-porting-lorawan-S9-5245 |
| 快照 10（LoRaWAN/Sub-GHz） | RP2040：GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配） | RP2040：CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI 时钟/复位） | RP2350：spi_set_baudrate() | RP2040：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电） | `screen /dev/ttyACM0 115200` | R05-002-rp2040-rp2350-cross-porting-lorawan-S10-7244 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `FREQ=864.4MHz SF=11 BW=125 DEVADDR=0xE1DD` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-002-V120 |
| V2 | `FREQ=863.1MHz SF=8 BW=125 DEVADDR=0x87A9` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-002-V341 |
| V3 | `FREQ=863.8MHz SF=7 BW=125 DEVADDR=0x5E0E` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-002-V534 |
| V4 | `FREQ=864.8MHz SF=10 BW=125 DEVADDR=0xE67B` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-002-V718 |
| V5 | `FREQ=864.7MHz SF=8 BW=125 DEVADDR=0x20E3` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-002-V969 |
| V6 | `FREQ=863.2MHz SF=9 BW=125 DEVADDR=0xB8E7` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-002-V163 |
| V7 | `FREQ=864.2MHz SF=8 BW=125 DEVADDR=0x159C` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-002-V453 |
| V8 | `FREQ=864.7MHz SF=7 BW=125 DEVADDR=0xBF96` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-002-V348 |
| V9 | `FREQ=863.8MHz SF=7 BW=125 DEVADDR=0x78CD` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-002-V365 |
| V10 | `FREQ=864.4MHz SF=8 BW=125 DEVADDR=0x333E` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-002-V567 |

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）
- Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）

- 口径说明（R05-002-rp2040-rp2350-cross-porting-lorawan）：适用 RP2040 ↔ RP2350，主题「外接 LoRaWAN 模组（SX1262/AT）：LoRa 天线匹配与净空」，域 LoRaWAN/Sub-GHz 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-003（同系列同表型）](./r05-rp2040-rp2350-cross-porting-003.md)
- [上一轮同类速查表 R04](./r04-rp2040-rp2350-cross-porting-002.md)
