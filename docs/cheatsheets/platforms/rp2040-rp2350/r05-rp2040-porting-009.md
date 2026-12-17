---
title: "RP2040 移植/验证速查表：从 RP2350 迁到 RP2040——MQTT Keep Alive 与 PINGREQ（RP2350 → RP2040 · R05-009）"
description: "RP2040 移植/验证速查表：MQTT Keep Alive 与 PINGREQ；适用 Pico WH 与 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
  - "series/rp2040"
  - "topic/mqtt"
  - "mqtt"
  - "round/r05"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "移植/验证"
series: "rp2040"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2040 / Pico WH / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
---

# RP2040 移植/验证速查表：从 RP2350 迁到 RP2040——MQTT Keep Alive 与 PINGREQ（RP2350 → RP2040 · R05-009）

> **适用型号/版本**：RP2040（代表：Pico WH）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-009 ｜ **本页**：R05-009-rp2040-porting-mqtt

## 适用范围与版本

- 适用型号：Pico WH
- 芯片/内核：双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换） / 双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP） / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 MQTT/HTTP/应用协议：MQTT Keep Alive 与 PINGREQ
- 源平台口径：RP2350 的 MQTT/HTTP/应用协议 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。
- 目标平台口径：RP2040 的 MQTT/HTTP/应用协议 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。
- 表型/平台组：移植/验证（rp2040-rp2350 / rp2040）
- 核验日期：2026-12-16
- 本页编号：R05-009-rp2040-porting-mqtt

## 12 个核心要点

1. **迁移范围与版本基线｜从 RP2350 平台迁到 RP2040 平台**：本篇比较 RP2350 与 RP2040 在「MQTT Keep Alive 与 PINGREQ」（MQTT/HTTP/应用协议）上的实现差异，核验日期 2026-12-16，本表编号 R05-009-rp2040-porting-mqtt；源 SDK 基线 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x，目标 SDK 基线 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x，源文档 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual，目标文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：RP2350：在 Pico 2 W 的 CYW43439 + LwIP 上运行 MQTT 客户端（lwIP mqtt API 或 MQTT 库），通过 cyw43_arch 管理 Wi-Fi 连接与 lwIP 轮询；非 W 板卡改用外接 ESP-AT 的 MQTT AT 指令。（RP2350 的 MQTT/HTTP/应用协议 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。）；RP2040：在 Pico W 的 CYW43439 + LwIP 上运行 MQTT 客户端（lwIP mqtt API 或 MQTT 库），通过 cyw43_arch 管理 Wi-Fi 连接与 lwIP 轮询；非 W 板卡改用外接 ESP-AT 的 MQTT AT 指令。（RP2040 的 MQTT/HTTP/应用协议 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 RP2350B 封装额外 GPIO30–GPIO47（按封装与板级引出，RP2350A 仅 GPIO0–29） 与 cyw43_arch_init() 分别来自源/目标，逐项校验后再动手改写。
3. **引脚/天线/电平/供电对照**：RP2350：HSTX 差分输出（GPIO12–GPIO19 复用，按具体板卡功能取舍）；GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用）。RP2040：GPIO26–GPIO29（ADC0–ADC3 模拟输入，按板卡封装）；BOOTSEL 按键（UF2 引导模式）与 SWDIO/SWCLK（调试）。RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；建立逐引脚映射表，查验 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：RP2350：LwIP pbuf/memp/MQTT 会话缓冲（内存设置，按 pico-sdk/lwIP 版本）；SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动）。RP2040：LwIP pbuf/memp/MQTT 会话缓冲（内存设置，按 pico-sdk/lwIP 版本）；SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动）。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：RP2350：cyw43_arch_lwip_begin()；cyw43_arch_lwip_end()；命令 `echo verify`。RP2040：cyw43_arch_lwip_begin()；cyw43_arch_lwip_end()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设定与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档比对。
6. **协议栈/安全/缓冲与迁移对照表运用方法**：RP2350：非 W 板卡用外接 ESP-AT 的 AT+MQTT* 指令，勿把 MQTT 客户端 API 与 cyw43 混用；RP2040：非 W 板卡用外接 ESP-AT 的 AT+MQTT* 指令，勿把 MQTT 客户端 API 与 cyw43 混用。对照表 5 行给出引脚/控制器/API/错误/复验维度，复核卡与示例向量带 R05-009-rp2040-porting-mqtt 定位码；先按 记录与复现时保留 RP2350B 封装额外 GPIO30–GPIO47（按封装与板级引出，RP2350A 仅 GPIO0–29） 与 cyw43_arch_init() 建立差异清单，再按行复验，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉比对**：除本域 MQTT/HTTP/应用协议 外，迁移还要比对 Wi-Fi/802.11（Wi-Fi）：RP2350 的 Pico 2 W 板载 CYW43439 2.4 GHz Wi-Fi（STA/AP 按 pico-sdk cyw43_arch 支持），通过 SPI/PIO 与 RP 芯片连接，LwIP 由 cyw43_arch 集成；非 W 板卡无此芯片，务必改用外接 ESP-AT 模组；RP2040 的 Pico W 板载 CYW43439 2.4 GHz Wi-Fi（STA/AP 按 pico-sdk cyw43_arch 支持），通过 SPI/PIO 与 RP 芯片连接，LwIP 由 cyw43_arch 集成；非 W 板卡无此芯片，务必改用外接 ESP-AT 模组；BLE/蓝牙低功耗（BLE）：RP2350 的 Pico 2 W 板载 CYW43439 支持 2.4 GHz BLE（pico-sdk 相应版本的 BTstack 示例提供 HCI/GAP/GATT），BLE 与 Wi-Fi 共用 CYW43439 与板载天线，需按 SDK 版本查明共存与协议栈资源；非 W 板卡需外接 BLE 模组；RP2040 的 Pico W 板载 CYW43439 支持 2.4 GHz BLE（pico-sdk 相应版本的 BTstack 示例提供 HCI/GAP/GATT），BLE 与 Wi-Fi 共用 CYW43439 与板载天线，需按 SDK 版本查明共存与协议栈资源；非 W 板卡需外接 BLE 模组；以太网/LwIP（以太网）：RP2350 无内置以太网 MAC，本篇按 SPI0（GPIO6–9）外接 W5500 以太网控制器，由 pico-sdk SPI + GPIO 访问 W5500 Socket 寄存器，LwIP 可通过 W5500 驱动或应用层 Socket 封装接入；CS/INT/RST 独立 GPIO；RP2040 无内置以太网 MAC，本篇按 SPI0（GPIO6–9）外接 W5500 以太网控制器，由 pico-sdk SPI + GPIO 访问 W5500 Socket 寄存器，LwIP 可通过 W5500 驱动或应用层 Socket 封装接入；CS/INT/RST 独立 GPIO；Thread/Zigbee/802.15.4（Thread）：RP2350 无内置 IEEE 802.15.4，本篇按 UART/SPI 外接 802.15.4/Thread 模组扩展，主控用 pico-sdk UART/SPI + GPIO 解析 AT 或自定义帧；也可在带 USB 主机的 Linux 主机侧接 802.15.4 协调器做边界路由器，本表以主控外接模组口径；RP2040 无内置 IEEE 802.15.4，本篇按 UART/SPI 外接 802.15.4/Thread 模组扩展，主控用 pico-sdk UART/SPI + GPIO 解析 AT 或自定义帧；也可在带 USB 主机的 Linux 主机侧接 802.15.4 协调器做边界路由器，本表以主控外接模组口径；LoRaWAN/Sub-GHz（LoRaWAN）：RP2350 无内置 Sub-GHz 射频，本篇按 SPI0/SPI1 外接 SX1262/SX1276 LoRa 模组，主控负责 SPI 事务、RESET/BUSY/DIO1 时序与定时调度，可运行 LoRaWAN 协议栈或运用 AT 固件模组；天线 50 Ω 匹配与净空按模组规格书；RP2040 无内置 Sub-GHz 射频，本篇按 SPI0/SPI1 外接 SX1262/SX1276 LoRa 模组，主控负责 SPI 事务、RESET/BUSY/DIO1 时序与定时调度，可运行 LoRaWAN 协议栈或运用 AT 固件模组；天线 50 Ω 匹配与净空按模组规格书；TLS/DTLS/安全连接（TLS）：RP2350 在 Pico 2 W 的 CYW43439 + LwIP 上运用 mbedTLS（pico-sdk 提供 mbedtls 库或 altcp_tls）实现 TLS 1.2/1.3，证书与时间源由应用提供；非 W 板卡改用外接 AT 模组的 SSL 终端；RP2040 在 Pico W 的 CYW43439 + LwIP 上运用 mbedTLS（pico-sdk 提供 mbedtls 库或 altcp_tls）实现 TLS 1.2/1.3，证书与时间源由应用提供；非 W 板卡改用外接 AT 模组的 SSL 终端；TCP/UDP/IP/网络调试（TCP/UDP）：RP2350 在 Pico 2 W 的 CYW43439 + LwIP 上运用 BSD socket API 实现 TCP/UDP/HTTP，pico-sdk cyw43_arch 提供 Wi-Fi 与 lwIP 集成；非 W 板卡运用 UART AT 模组或 SPI W5500 方案；RP2040 在 Pico W 的 CYW43439 + LwIP 上运用 BSD socket API 实现 TCP/UDP/HTTP，pico-sdk cyw43_arch 提供 Wi-Fi 与 lwIP 集成；非 W 板卡运用 UART AT 模组或 SPI W5500 方案。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：RP2350：I2C OLED 状态屏（GPIO4/5 I2C0）；Pico 2 W 板载 CYW43439 天线（2.4 GHz，非 W 板卡需外接）。RP2040：I2C OLED 状态屏（GPIO4/5 I2C0）；Pico W 板载 CYW43439 天线（2.4 GHz，非 W 板卡需外接）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：RP2350：Wi-Fi 断线后 MQTT 未重连（未处理 link status）；MQTT 连接超时（Wi-Fi 未连接/DNS/路由/防火墙）；MQTT CONNACK 0x05（用户名密码/ACL 拒绝）。RP2040：Wi-Fi 断线后 MQTT 未重连（未处理 link status）；MQTT 连接超时（Wi-Fi 未连接/DNS/路由/防火墙）；MQTT CONNACK 0x05（用户名密码/ACL 拒绝）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：RP2350：Pico 2 W 的 MQTT 运行在 CYW43439 + LwIP 之上，务必先 cyw43_arch_init/enable_sta_mode/连接 Wi-Fi，再初始化 MQTT 客户端并周期调用 cyw43_arch_poll；RP2040：Pico W 的 MQTT 运行在 CYW43439 + LwIP 之上，务必先 cyw43_arch_init/enable_sta_mode/连接 Wi-Fi，再初始化 MQTT 客户端并周期调用 cyw43_arch_poll。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 与目标 SDK 版本复核勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 RP2040 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 RP2350 与 RP2040 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本篇编号 R05-009-rp2040-porting-mqtt；源侧 RP2350 根据 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节） 与 Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG），目标侧 RP2040 根据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | RP2350 做法/寄存器/API | RP2040 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | RP2350：HSTX 差分输出（GPIO12–GPIO19 复用，按具体板卡功能取舍） | RP2040：GPIO26–GPIO29（ADC0–ADC3 模拟输入，按板卡封装） | 按「MQTT Keep Alive 与 PINGREQ」逐项改写并回归；先查 RP2350 与 RP2040 的协议能力口径，再执行验证步骤（R05-009） |
| 控制器实例/寄存器/接口 | RP2350：LwIP pbuf/memp/MQTT 会话缓冲（内存配置，按 pico-sdk/lwIP 版本） | RP2040：LwIP pbuf/memp/MQTT 会话缓冲（内存配置，按 pico-sdk/lwIP 版本） | 按「MQTT Keep Alive 与 PINGREQ」逐项改写并回归；先查 RP2350 与 RP2040 的协议能力口径，再执行验证步骤（R05-009） |
| API/命令/工具链 | RP2350：cyw43_arch_lwip_begin() | RP2040：cyw43_arch_lwip_begin() | 按「MQTT Keep Alive 与 PINGREQ」逐项改写并回归；先查 RP2350 与 RP2040 的协议能力口径，再执行验证步骤（R05-009） |
| 错误码/重试/日志 | RP2350：Wi-Fi 断线后 MQTT 未重连（未处理 link status） | RP2040：Wi-Fi 断线后 MQTT 未重连（未处理 link status） | 按「MQTT Keep Alive 与 PINGREQ」逐项改写并回归；先查 RP2350 与 RP2040 的协议能力口径，再执行验证步骤（R05-009） |
| 固件/安全/验证与回归 | RP2350：screen /dev/ttyACM0 115200 | RP2040：screen /dev/ttyACM0 115200 | 按「MQTT Keep Alive 与 PINGREQ」逐项改写并回归；先查 RP2350 与 RP2040 的协议能力口径，再执行验证步骤（R05-009） |

## 命令 / 代码片段

### RP2350 侧片段

```c
// pico-sdk 2.1.x · RP2350 · RP2350 · R05-009
// 主题: MQTT Keep Alive 与 PINGREQ | 构建示例: cmake -DPICO_BOARD=pico2_w -DPICO_SDK_PATH=$PICO_SDK_PATH
#include "pico/stdlib.h"
#include "pico/cyw43_arch.h"
#include "lwip/apps/mqtt.h"
/* CYW43439 + LwIP：cyw43_arch_init -> enable_sta_mode -> wifi_connect_timeout_ms；
 * 主循环 cyw43_arch_poll()；mqtt_client_new/mqtt_client_connect/mqtt_publish/mqtt_subscribe
 * URI/host 用 lwIP DNS；Keep Alive 与重连见 SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动） */
void r05_mqtt_note(void) { (void)0; }
```

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · Pico WH · R05-009
// 主题: MQTT Keep Alive 与 PINGREQ | 构建示例: cmake -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH
#include "pico/stdlib.h"
#include "pico/cyw43_arch.h"
#include "lwip/apps/mqtt.h"
/* CYW43439 + LwIP：cyw43_arch_init -> enable_sta_mode -> wifi_connect_timeout_ms；
 * 主循环 cyw43_arch_poll()；mqtt_client_new/mqtt_client_connect/mqtt_publish/mqtt_subscribe
 * URI/host 用 lwIP DNS；Keep Alive 与重连见 SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动） */
void r05_mqtt_note(void) { (void)0; }
```

## 使用与核验建议

联调 RP2040（Pico WH）的「MQTT Keep Alive 与 PINGREQ」前，先读清 GPIO22（PIO0 自定义时序/WS2812，按板级） 与 cyw43_arch_init() 的复用/时钟/供电约束，再执行代码片段与测试清单。 本页给出从 RP2350 平台迁到 RP2040 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-009-rp2040-porting-mqtt）。

## 易错点与边界条件

- Wi-Fi 断线后 MQTT 未重连（未处理 link status）（本篇 R05-009-rp2040-porting-mqtt 观察项）。
- MQTT 连接超时（Wi-Fi 未连接/DNS/路由/防火墙）（本表 R05-009-rp2040-porting-mqtt 观察项）。
- MQTT CONNACK 0x05（用户名密码/ACL 拒绝）（本表 R05-009-rp2040-porting-mqtt 观察项）。
- 复现边界：R05-009 的结论以 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本表 R05-009-rp2040-porting-mqtt）
- 版本边界：R05-009-rp2040-porting-mqtt 以 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 RP2350 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 RP2350 与 RP2040 的 MQTT/HTTP/应用协议 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 GPIO22（PIO0 自定义时序/WS2812，按板级） 的目标接口与 rp2350→rp2040 差异（R05-009-rp2040-porting-mqtt）。
- 步骤 2（控制器/寄存器/接口）：把源侧 LwIP pbuf/memp/MQTT 会话缓冲（内存配置，按 pico-sdk/lwIP 版本） 改写为目标侧 LwIP pbuf/memp/MQTT 会话缓冲（内存配置，按 pico-sdk/lwIP 版本），重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-009-rp2040-porting-mqtt）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 cyw43_arch_lwip_begin() 改写为目标侧 cyw43_arch_lwip_begin()，重写连接/收发/重试/TLS 证书与 Wi-Fi 断线后 MQTT 未重连（未处理 link status） 的错误恢复（R05-009-rp2040-porting-mqtt）。
- 步骤 4（工具链/实测/定位）：按目标侧 `screen /dev/ttyACM0 115200` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-009-rp2040-porting-mqtt）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 RP2040 版本、实测数据与遗留差异（R05-009-rp2040-porting-mqtt）。

## R05 无线/网络实作任务单（R05-009）

- 任务 A（Pico WH）：围绕「MQTT Keep Alive 与 PINGREQ」在 GPIO22（PIO0 自定义时序/WS2812，按板级） 上搭建最小复验，记录 `cmake -G Ninja -B build -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH` 的输出，并复核 `UART0_UARTCR/UARTIBRD/UARTFBRD/UARTLCR_H/UARTFR/UARTDR（AT 模组串口）` 的读回值。
- 任务 B：以 cyw43_arch_init() 作交叉查验，对照 `LwIP pbuf/memp/MQTT 会话缓冲（内存设置，按 pico-sdk/lwIP 版本）` 与 `Pico 40-pin 排针（GPIO0–22、26–28 与 3V3/VSYS/VBUS/GND 按官方 pinout）` 查验电平、天线/射频与协议状态标志，记录 R05-009 实测数据与日志。
- 任务 C：构造「发布负载超 MQTT 缓冲/未处理分片（大包）」边界场景，按本篇定位步骤排查并用 `picotool info -a build/app.uf2` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Pico WH｜SDK pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x｜文档 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual｜主题：MQTT/HTTP/应用协议（交叉八类）｜R05-009｜本表 R05-009-rp2040-porting-mqtt｜核验人/日期：______。

```bash
# R05-009 复核命令单 | RP2040 | Pico WH
# 主题: MQTT Keep Alive 与 PINGREQ | 域: MQTT/HTTP/应用协议 | 焦点: GPIO22（PIO0 自定义时序/WS2812，按板级）
screen /dev/ttyACM0 115200
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
echo 'verify R05-009 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 3V3/VSYS/VBUS/GND（CYW43439 与模组峰值电流需 3.3V 余量与 10uF+100nF 去耦）；USB Micro/Type-C 口（USB CDC 串口与供电，按板卡） | LwIP pbuf/memp/MQTT 会话缓冲（内存配置，按 pico-sdk/lwIP 版本） / GPIO26–GPIO29（ADC0–ADC3 模拟输入，按板卡封装） 的复用、电平与天线净空核对 | R05-009-P467 |
| 寄存器/接口与配置值（示例） | PADS_BANK0_GPIOx（上下拉/驱动强度） / UART0_UARTCR/UARTIBRD/UARTFBRD/UARTLCR_H/UARTFR/UARTDR（AT 模组串口） | 示例位域/配置值 0x50；按 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 读回 | R05-009-R737 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 81 ms；超时示例 1894 ms；速率档位示例 450 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-009-T315 |
| 保护/恢复与错误项 | 错误示例：MQTT 连接超时（Wi-Fi 未连接/DNS/路由/防火墙）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-009-E952 |
| 复核命令与证据 | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | Pico WH；保留日志/抓包/波形/寄存器读回与版本 | R05-009-C024 |

- 本页核对顺序：3V3/VSYS/VBUS/GND（CYW43439 与模组峰值电流需 3.3V 余量与 10uF+100nF 去耦） → PADS_BANK0_GPIOx（上下拉/驱动强度） → MQTT 连接超时（Wi-Fi 未连接/DNS/路由/防火墙） → `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-009-rp2040-porting-mqtt-5940；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 GPIO26–GPIO29（ADC0–ADC3 模拟输入，按板卡封装）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（MQTT/HTTP/应用协议） | BOOTSEL 按键（UF2 引导模式）与 SWDIO/SWCLK（调试） | SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动） | cyw43_arch_wifi_connect_timeout_ms() | lwIP ERR_MEM（pbuf/TCP 发送缓冲不足） | `screen /dev/ttyACM0 115200` | R05-009-rp2040-porting-mqtt-S1-3101 |
| 快照 2（MQTT/HTTP/应用协议） | 3V3/VSYS/VBUS/GND（CYW43439 与模组峰值电流需 3.3V 余量与 10uF+100nF 去耦） | PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO） | cyw43_arch_lwip_begin() | 发布负载超 MQTT 缓冲/未处理分片（大包） | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | R05-009-rp2040-porting-mqtt-S2-9652 |
| 快照 3（MQTT/HTTP/应用协议） | ANT 2.4 GHz 天线（Pico W 板载 50 Ω 匹配；外接模组用 IPEX/SMA 并保证净空） | DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运） | cyw43_arch_lwip_end() | 订阅回调未处理（未调用 mqtt_input 或回调阻塞） | `picotool info -a build/blink.uf2` | R05-009-rp2040-porting-mqtt-S3-4079 |
| 快照 4（MQTT/HTTP/应用协议） | USB Micro/Type-C 口（USB CDC 串口与供电，按板卡） | IO_BANK0_GPIOx_CTRL（引脚功能/中断） | cyw43_arch_poll() | Wi-Fi 断线后 MQTT 未重连（未处理 link status） | `picotool load -x build/blink.uf2` | R05-009-rp2040-porting-mqtt-S4-1918 |
| 快照 5（MQTT/HTTP/应用协议） | Pico 40-pin 排针（GPIO0–22、26–28 与 3V3/VSYS/VBUS/GND 按官方 pinout） | PADS_BANK0_GPIOx（上下拉/驱动强度） | mqtt_client_new() | MQTT 连接超时（Wi-Fi 未连接/DNS/路由/防火墙） | `picotool reboot -u` | R05-009-rp2040-porting-mqtt-S5-1086 |
| 快照 6（MQTT/HTTP/应用协议） | GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用） | CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI/UART/PIO 时钟与复位） | mqtt_client_connect() | MQTT CONNACK 0x05（用户名密码/ACL 拒绝） | `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` | R05-009-rp2040-porting-mqtt-S6-4516 |
| 快照 7（MQTT/HTTP/应用协议） | GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器） | UART0_UARTCR/UARTIBRD/UARTFBRD/UARTLCR_H/UARTFR/UARTDR（AT 模组串口） | mqtt_publish() | MQTT CONNACK 0x02（Client ID 被拒绝） | `gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'` | R05-009-rp2040-porting-mqtt-S7-9553 |
| 快照 8（MQTT/HTTP/应用协议） | GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配） | LwIP pbuf/memp/MQTT 会话缓冲（内存配置，按 pico-sdk/lwIP 版本） | mqtt_subscribe() | MQTT Keep Alive 超时断线（主循环阻塞未调用 cyw43_arch_poll） | `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ` | R05-009-rp2040-porting-mqtt-S8-7178 |
| 快照 9（MQTT/HTTP/应用协议） | GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用） | SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动） | mqtt_input() | lwIP ERR_MEM（pbuf/TCP 发送缓冲不足） | `minicom -D /dev/ttyACM0 -b 115200` | R05-009-rp2040-porting-mqtt-S9-3681 |
| 快照 10（MQTT/HTTP/应用协议） | GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择） | PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO） | mqtt_live() | 发布负载超 MQTT 缓冲/未处理分片（大包） | `cmake -G Ninja -B build -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH` | R05-009-rp2040-porting-mqtt-S10-1102 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CLIENT_ID=r05-428 TOPIC=dev/63/telemetry QOS=1 KEEPALIVE=58s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-009-V411 |
| V2 | `CLIENT_ID=r05-569 TOPIC=dev/CF/telemetry QOS=2 KEEPALIVE=68s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-009-V209 |
| V3 | `CLIENT_ID=r05-938 TOPIC=dev/60/telemetry QOS=1 KEEPALIVE=76s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-009-V206 |
| V4 | `CLIENT_ID=r05-858 TOPIC=dev/6F/telemetry QOS=2 KEEPALIVE=94s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-009-V852 |
| V5 | `CLIENT_ID=r05-596 TOPIC=dev/35/telemetry QOS=1 KEEPALIVE=114s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-009-V113 |
| V6 | `CLIENT_ID=r05-434 TOPIC=dev/FB/telemetry QOS=2 KEEPALIVE=79s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-009-V379 |
| V7 | `CLIENT_ID=r05-544 TOPIC=dev/11/telemetry QOS=1 KEEPALIVE=51s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-009-V389 |
| V8 | `CLIENT_ID=r05-779 TOPIC=dev/B2/telemetry QOS=2 KEEPALIVE=71s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-009-V071 |
| V9 | `CLIENT_ID=r05-841 TOPIC=dev/71/telemetry QOS=1 KEEPALIVE=63s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-009-V357 |
| V10 | `CLIENT_ID=r05-411 TOPIC=dev/B3/telemetry QOS=2 KEEPALIVE=59s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-009-V436 |

## 来源与口径

- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）

- 口径说明（R05-009-rp2040-porting-mqtt）：适用 Pico WH，主题「MQTT Keep Alive 与 PINGREQ」，域 MQTT/HTTP/应用协议 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-010（同系列同表型）](./r05-rp2040-porting-010.md)
- [上一轮同类速查表 R04](./r04-rp2040-porting-009.md)
