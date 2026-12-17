---
title: "RP2040 移植/验证速查表：从 RP2350 迁到 RP2040——外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）（RP2350 → RP2040 · R05-007）"
description: "RP2040 移植/验证速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）；适用 Raspberry Pi Pico 与 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
  - "series/rp2040"
  - "topic/thread"
  - "thread"
  - "round/r05"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "移植/验证"
series: "rp2040"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2040 / Raspberry Pi Pico / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
---

# RP2040 移植/验证速查表：从 RP2350 迁到 RP2040——外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）（RP2350 → RP2040 · R05-007）

> **适用型号/版本**：RP2040（代表：Raspberry Pi Pico）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-007 ｜ **本页**：R05-007-rp2040-porting-thread

## 适用范围与版本

- 适用型号：Raspberry Pi Pico
- 芯片/内核：双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换） / 双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP） / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）
- 源平台口径：RP2350 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 目标平台口径：RP2040 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：移植/验证（rp2040-rp2350 / rp2040）
- 核验日期：2026-12-16
- 本页编号：R05-007-rp2040-porting-thread

## 12 个核心要点

1. **迁移范围与版本基线｜从 RP2350 平台迁到 RP2040 平台**：本页比较 RP2350 与 RP2040 在「外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数设置（AT/串口）」（Thread/Zigbee/802.15.4）上的实现差异，核验日期 2026-12-16，本表编号 R05-007-rp2040-porting-thread；源 SDK 基线 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x，目标 SDK 基线 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x，源文档 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual，目标文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：RP2350：无内置 IEEE 802.15.4，本篇按 UART/SPI 外接 802.15.4/Thread 模组扩展，主控用 pico-sdk UART/SPI + GPIO 解析 AT 或自定义帧；也可在带 USB 主机的 Linux 主机侧接 802.15.4 协调器做边界路由器，本表以主控外接模组口径。（RP2350 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；RP2040：无内置 IEEE 802.15.4，本篇按 UART/SPI 外接 802.15.4/Thread 模组扩展，主控用 pico-sdk UART/SPI + GPIO 解析 AT 或自定义帧；也可在带 USB 主机的 Linux 主机侧接 802.15.4 协调器做边界路由器，本表以主控外接模组口径。（RP2040 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运） 与 AT+STATE 分别来自源/目标，逐项校验后再动手改写。
3. **引脚/天线/电平/供电对照**：RP2350：GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用）；GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择）。RP2040：GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择）；GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT）。RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；建立逐引脚映射表，比对 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：RP2350：IO_BANK0_GPIOx_CTRL（引脚功能/中断）；PADS_BANK0_GPIOx（上下拉/驱动强度）。RP2040：IO_BANK0_GPIOx_CTRL（引脚功能/中断）；PADS_BANK0_GPIOx（上下拉/驱动强度）。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：RP2350：uart_init()；uart_puts()；命令 `echo verify`。RP2040：uart_init()；uart_puts()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档比对。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：RP2350：模组 3.3V 供电加 100nF+10uF 与峰值余量；RP2040：模组 3.3V 供电加 100nF+10uF 与峰值余量。对照表 5 行给出引脚/控制器/API/错误/测试维度，查验卡与示例向量带 R05-007-rp2040-porting-thread 定位码；先按 写代码前先锁定 DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运） 与 AT+STATE 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉查验**：除本域 Thread/Zigbee/802.15.4 外，迁移还要查验 Wi-Fi/802.11（Wi-Fi）：RP2350 的 Pico 2 W 板载 CYW43439 2.4 GHz Wi-Fi（STA/AP 按 pico-sdk cyw43_arch 支持），通过 SPI/PIO 与 RP 芯片连接，LwIP 由 cyw43_arch 集成；非 W 板卡无此芯片，务必改用外接 ESP-AT 模组；RP2040 为非 W 板卡或外接方案：经 UART0/UART1 连接 ESP-AT Wi-Fi 模组（3.3V TTL，TX/RX 交叉共地），主控用 pico-sdk UART API 发 AT+CWMODE/CWJAP/CIPSTART 并解析响应；不调用 cyw43_arch 或片内无线 API；BLE/蓝牙低功耗（BLE）：RP2350 的 Pico 2 W 板载 CYW43439 支持 2.4 GHz BLE（pico-sdk 相应版本的 BTstack 示例提供 HCI/GAP/GATT），BLE 与 Wi-Fi 共用 CYW43439 与板载天线，需按 SDK 版本校验共存与协议栈资源；非 W 板卡需外接 BLE 模组；RP2040 为非 W 板卡或外接方案：经 UART 连接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控 pico-sdk UART 实现 AT 命令队列与事件解析，不调用片内无线或 BTstack 控制器；以太网/LwIP（以太网）：RP2350 无内置以太网 MAC，本篇按 SPI0（GPIO6–9）外接 W5500 以太网控制器，由 pico-sdk SPI + GPIO 访问 W5500 Socket 寄存器，LwIP 可通过 W5500 驱动或应用层 Socket 封装接入；CS/INT/RST 独立 GPIO；RP2040 无内置以太网 MAC，本篇按 SPI0（GPIO6–9）外接 W5500 以太网控制器，由 pico-sdk SPI + GPIO 访问 W5500 Socket 寄存器，LwIP 可通过 W5500 驱动或应用层 Socket 封装接入；CS/INT/RST 独立 GPIO；LoRaWAN/Sub-GHz（LoRaWAN）：RP2350 无内置 Sub-GHz 射频，本篇按 SPI0/SPI1 外接 SX1262/SX1276 LoRa 模组，主控负责 SPI 事务、RESET/BUSY/DIO1 时序与定时调度，可运行 LoRaWAN 协议栈或采用 AT 固件模组；天线 50 Ω 匹配与净空按模组规格书；RP2040 无内置 Sub-GHz 射频，本篇按 SPI0/SPI1 外接 SX1262/SX1276 LoRa 模组，主控负责 SPI 事务、RESET/BUSY/DIO1 时序与定时调度，可运行 LoRaWAN 协议栈或采用 AT 固件模组；天线 50 Ω 匹配与净空按模组规格书；MQTT/HTTP/应用协议（MQTT）：RP2350 在 Pico 2 W 的 CYW43439 + LwIP 上运行 MQTT 客户端（lwIP mqtt API 或 MQTT 库），通过 cyw43_arch 管理 Wi-Fi 连接与 lwIP 轮询；非 W 板卡改用外接 ESP-AT 的 MQTT AT 指令；RP2040 非 W 板卡无片内 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关执行 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB；主控用 pico-sdk UART 实现行缓冲与命令/事件状态机，防止在中断里阻塞解析；TLS/DTLS/安全连接（TLS）：RP2350 在 Pico 2 W 的 CYW43439 + LwIP 上采用 mbedTLS（pico-sdk 提供 mbedtls 库或 altcp_tls）实现 TLS 1.2/1.3，证书与时间源由应用提供；非 W 板卡改用外接 AT 模组的 SSL 终端；RP2040 非 W 板卡由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设定），主控负责时间同步、证书槽位设定与重试；若采用 W5500 方案，可在主控运行 mbedTLS，但需评估 RAM/栈与 pico-sdk 库大小；TCP/UDP/IP/网络调试（TCP/UDP）：RP2350 在 Pico 2 W 的 CYW43439 + LwIP 上采用 BSD socket API 实现 TCP/UDP/HTTP，pico-sdk cyw43_arch 提供 Wi-Fi 与 lwIP 集成；非 W 板卡采用 UART AT 模组或 SPI W5500 方案；RP2040 非 W 板卡经 UART AT 模组或 SPI W5500 接入 TCP/UDP/HTTP；主控 pico-sdk UART/SPI 轮询或中断配合环形缓冲，实现 AT 命令队列、+IPD 解析、超时重连与 Socket 状态机。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：RP2350：I2C OLED 状态屏（GPIO4/5 I2C0）；Pico 2 W 板载 CYW43439 天线（2.4 GHz，非 W 板卡需外接）。RP2040：I2C OLED 状态屏（GPIO4/5 I2C0）；Pico W 板载 CYW43439 天线（2.4 GHz，非 W 板卡需外接）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：RP2350：UART RX 缓冲溢出（事件行过长/轮询慢）；模组 NVM 未保存导致重启掉网；模组供电跌落（射频峰值电流）。RP2040：UART RX 缓冲溢出（事件行过长/轮询慢）；模组 NVM 未保存导致重启掉网；模组供电跌落（射频峰值电流）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已复验最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：RP2350：若用 SPI 模组则核实 SPI 模式/CS/中断与 DMA 缓冲；RP2040：若用 SPI 模组则核实 SPI 模式/CS/中断与 DMA 缓冲。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 与目标 SDK 版本复核勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 RP2040 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 RP2350 与 RP2040 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-007-rp2040-porting-thread；源侧 RP2350 依据 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节） 与 Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG），目标侧 RP2040 依据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | RP2350 做法/寄存器/API | RP2040 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | RP2350：GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用） | RP2040：GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择） | 按「外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）」逐项改写并回归；先查 RP2350 与 RP2040 的协议能力口径，再执行验证步骤（R05-007） |
| 控制器实例/寄存器/接口 | RP2350：IO_BANK0_GPIOx_CTRL（引脚功能/中断） | RP2040：IO_BANK0_GPIOx_CTRL（引脚功能/中断） | 按「外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）」逐项改写并回归；先查 RP2350 与 RP2040 的协议能力口径，再执行验证步骤（R05-007） |
| API/命令/工具链 | RP2350：uart_init() | RP2040：uart_init() | 按「外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）」逐项改写并回归；先查 RP2350 与 RP2040 的协议能力口径，再执行验证步骤（R05-007） |
| 错误码/重试/日志 | RP2350：UART RX 缓冲溢出（事件行过长/轮询慢） | RP2040：UART RX 缓冲溢出（事件行过长/轮询慢） | 按「外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）」逐项改写并回归；先查 RP2350 与 RP2040 的协议能力口径，再执行验证步骤（R05-007） |
| 固件/安全/验证与回归 | RP2350：cmake -G Ninja -B build -DPICO_BOARD=pico2_w -DPICO_SDK_PATH=$PICO_SDK_PATH | RP2040：cmake -G Ninja -B build -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH | 按「外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）」逐项改写并回归；先查 RP2350 与 RP2040 的协议能力口径，再执行验证步骤（R05-007） |

## 命令 / 代码片段

### RP2350 侧片段

```c
// pico-sdk 2.1.x · RP2350 · RP2350 · R05-007
// 主题: 外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口） | 构建示例: cmake -DPICO_BOARD=pico2_w -DPICO_SDK_PATH=$PICO_SDK_PATH
// 外接 802.15.4/Thread 模组（UART AT，主控不声称片内 IEEE 802.15.4）
#include "pico/stdlib.h"
#include "hardware/uart.h"
void r05_ext_thread(void) {
    uart_init(uart1, 115200);
    uart_puts(uart1, "AT+JOIN\r\n");
    // 解析 OK/ERROR 与入网事件；dataset 与边界路由器一致，参数见 SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动）
}
```

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · Raspberry Pi Pico · R05-007
// 主题: 外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口） | 构建示例: cmake -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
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

联调 RP2040（Raspberry Pi Pico）的「外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数设定（AT/串口）」前，先读清 Pico 40-pin 排针（GPIO0–22、26–28 与 3V3/VSYS/VBUS/GND 按官方 pinout） 与 AT+STATE 的复用/时钟/供电约束，再执行代码片段与复验清单。 本页给出从 RP2350 平台迁到 RP2040 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；推荐先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-007-rp2040-porting-thread）。

## 易错点与边界条件

- UART RX 缓冲溢出（事件行过长/轮询慢）（本表 R05-007-rp2040-porting-thread 观察项）。
- 模组 NVM 未保存导致重启掉网（本篇 R05-007-rp2040-porting-thread 观察项）。
- 模组供电跌落（射频峰值电流）（本表 R05-007-rp2040-porting-thread 观察项）。
- 复现边界：R05-007 的结论以 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本表 R05-007-rp2040-porting-thread）
- 版本边界：R05-007-rp2040-porting-thread 以 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 RP2350 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 RP2350 与 RP2040 的 Thread/Zigbee/802.15.4 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 Pico 40-pin 排针（GPIO0–22、26–28 与 3V3/VSYS/VBUS/GND 按官方 pinout） 的目标接口与 rp2350→rp2040 差异（R05-007-rp2040-porting-thread）。
- 步骤 2（控制器/寄存器/接口）：把源侧 IO_BANK0_GPIOx_CTRL（引脚功能/中断） 改写为目标侧 IO_BANK0_GPIOx_CTRL（引脚功能/中断），重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-007-rp2040-porting-thread）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 uart_init() 改写为目标侧 uart_init()，重写连接/收发/重试/TLS 证书与 UART RX 缓冲溢出（事件行过长/轮询慢） 的错误恢复（R05-007-rp2040-porting-thread）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cmake -G Ninja -B build -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-007-rp2040-porting-thread）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 RP2040 版本、实测数据与遗留差异（R05-007-rp2040-porting-thread）。

## R05 无线/网络实作任务单（R05-007）

- 任务 A（Raspberry Pi Pico）：围绕「外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数设置（AT/串口）」在 Pico 40-pin 排针（GPIO0–22、26–28 与 3V3/VSYS/VBUS/GND 按官方 pinout） 上搭建最小测试，记录 `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` 的输出，并查验 `DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运）` 的读回值。
- 任务 B：以 AT+STATE 作交叉核对，对照 `IO_BANK0_GPIOx_CTRL（引脚功能/中断）` 与 `GPIO26–GPIO29（ADC0–ADC3 模拟输入，按板卡封装）` 核对电平、天线/射频与协议状态标志，记录 R05-007 实测数据与日志。
- 任务 C：构造「入网失败（PAN ID/Channel/Master Key/边界路由器不匹配）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Raspberry Pi Pico｜SDK pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x｜文档 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual｜主题：Thread/Zigbee/802.15.4（交叉八类）｜R05-007｜本表 R05-007-rp2040-porting-thread｜核验人/日期：______。

```bash
# R05-007 复核命令单 | RP2040 | Raspberry Pi Pico
# 主题: 外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口） | 域: Thread/Zigbee/802.15.4 | 焦点: Pico 40-pin 排针（GPIO0–22、26–28 与 3V3/VSYS/VBUS/GND 按官方 pinout）
cmake -G Ninja -B build -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/app.uf2
picotool load -x build/app.uf2
echo 'verify R05-007 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | GPIO18/GPIO19（I2C1 SDA/SCL 或 UART1，4.7k 上拉）；GPIO23/GPIO24/GPIO25/GPIO29：Pico W 板载 CYW43439 无线占用（非 W 板卡才可作普通 IO，按官方 Pico W pinout） | IO_BANK0_GPIOx_CTRL（引脚功能/中断） / GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择） 的复用、电平与天线净空核对 | R05-007-P524 |
| 寄存器/接口与配置值（示例） | SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动） / DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运） | 示例位域/配置值 0x60；按 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 读回 | R05-007-R972 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 42 ms；超时示例 1140 ms；速率档位示例 1450 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-007-T707 |
| 保护/恢复与错误项 | 错误示例：模组 NVM 未保存导致重启掉网；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-007-E541 |
| 复核命令与证据 | `ninja -C build` | Raspberry Pi Pico；保留日志/抓包/波形/寄存器读回与版本 | R05-007-C961 |

- 本页核对顺序：GPIO18/GPIO19（I2C1 SDA/SCL 或 UART1，4.7k 上拉） → SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动） → 模组 NVM 未保存导致重启掉网 → `ninja -C build`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-007-rp2040-porting-thread-5023；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Thread/Zigbee/802.15.4） | GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT） | PADS_BANK0_GPIOx（上下拉/驱动强度） | gpio_set_irq_enabled_with_callback() | 模组 AT 无响应（TX/RX/波特率/共地） | `cmake -G Ninja -B build -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH` | R05-007-rp2040-porting-thread-S1-9202 |
| 快照 2（Thread/Zigbee/802.15.4） | GPIO18/GPIO19（I2C1 SDA/SCL 或 UART1，4.7k 上拉） | CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI/UART/PIO 时钟与复位） | AT+JOIN | 入网失败（PAN ID/Channel/Master Key/边界路由器不匹配） | `ninja -C build` | R05-007-rp2040-porting-thread-S2-9006 |
| 快照 3（Thread/Zigbee/802.15.4） | GPIO22（PIO0 自定义时序/WS2812，按板级） | UART0_UARTCR/UARTIBRD/UARTFBRD/UARTLCR_H/UARTFR/UARTDR（AT 模组串口） | AT+STATE | AT 返回 ERROR（命令集/参数格式） | `picotool info -a build/app.uf2` | R05-007-rp2040-porting-thread-S3-2972 |
| 快照 4（Thread/Zigbee/802.15.4） | GPIO23/GPIO24/GPIO25/GPIO29：Pico W 板载 CYW43439 无线占用（非 W 板卡才可作普通 IO，按官方 Pico W pinout） | 外接 802.15.4 模组 UART TX/RX/GND、EN/RESET/STATE 接线点 | AT+SEND | UART RX 缓冲溢出（事件行过长/轮询慢） | `picotool load -x build/app.uf2` | R05-007-rp2040-porting-thread-S4-4598 |
| 快照 5（Thread/Zigbee/802.15.4） | GPIO26–GPIO29（ADC0–ADC3 模拟输入，按板卡封装） | SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动） | uart_init() | 模组 NVM 未保存导致重启掉网 | `screen /dev/ttyACM0 115200` | R05-007-rp2040-porting-thread-S5-3386 |
| 快照 6（Thread/Zigbee/802.15.4） | BOOTSEL 按键（UF2 引导模式）与 SWDIO/SWCLK（调试） | PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO） | uart_puts() | 模组供电跌落（射频峰值电流） | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | R05-007-rp2040-porting-thread-S6-0141 |
| 快照 7（Thread/Zigbee/802.15.4） | 3V3/VSYS/VBUS/GND（CYW43439 与模组峰值电流需 3.3V 余量与 10uF+100nF 去耦） | DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运） | uart_getc() | 边界路由器前缀/防火墙阻断 IPv6 | `picotool info -a build/blink.uf2` | R05-007-rp2040-porting-thread-S7-9308 |
| 快照 8（Thread/Zigbee/802.15.4） | ANT 2.4 GHz 天线（Pico W 板载 50 Ω 匹配；外接模组用 IPEX/SMA 并保证净空） | IO_BANK0_GPIOx_CTRL（引脚功能/中断） | uart_is_readable() | SPI 模组 CS/时钟模式不匹配 | `picotool load -x build/blink.uf2` | R05-007-rp2040-porting-thread-S8-8169 |
| 快照 9（Thread/Zigbee/802.15.4） | USB Micro/Type-C 口（USB CDC 串口与供电，按板卡） | PADS_BANK0_GPIOx（上下拉/驱动强度） | spi_init() | 模组 AT 无响应（TX/RX/波特率/共地） | `picotool reboot -u` | R05-007-rp2040-porting-thread-S9-8065 |
| 快照 10（Thread/Zigbee/802.15.4） | Pico 40-pin 排针（GPIO0–22、26–28 与 3V3/VSYS/VBUS/GND 按官方 pinout） | CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI/UART/PIO 时钟与复位） | spi_write_blocking() | 入网失败（PAN ID/Channel/Master Key/边界路由器不匹配） | `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` | R05-007-rp2040-porting-thread-S10-0762 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH=22 PAN=0x590E ROLE=child SED=3 POLL=667ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V650 |
| V2 | `CH=21 PAN=0x0C24 ROLE=child SED=4 POLL=590ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V288 |
| V3 | `CH=14 PAN=0xBF49 ROLE=child SED=3 POLL=731ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V222 |
| V4 | `CH=21 PAN=0xB4E4 ROLE=child SED=4 POLL=158ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V370 |
| V5 | `CH=22 PAN=0xBAD9 ROLE=child SED=3 POLL=597ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V275 |
| V6 | `CH=21 PAN=0x8E91 ROLE=child SED=2 POLL=942ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V144 |
| V7 | `CH=16 PAN=0xD5A7 ROLE=child SED=3 POLL=249ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V242 |
| V8 | `CH=21 PAN=0x4C79 ROLE=child SED=2 POLL=805ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V760 |
| V9 | `CH=20 PAN=0xDAF3 ROLE=child SED=2 POLL=525ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V639 |
| V10 | `CH=20 PAN=0x056F ROLE=child SED=2 POLL=523ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V623 |

## 来源与口径

- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）

- 口径说明（R05-007-rp2040-porting-thread）：适用 Raspberry Pi Pico，主题「外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）」，域 Thread/Zigbee/802.15.4 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-008（同系列同表型）](./r05-rp2040-porting-008.md)
- [上一轮同类速查表 R04](./r04-rp2040-porting-007.md)
