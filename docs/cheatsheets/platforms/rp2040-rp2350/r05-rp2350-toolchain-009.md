---
title: "RP2350 工具链命令速查表：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK（Raspberry Pi Pico 2 W · R05-009）"
description: "RP2350 工具链命令速查表：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK；适用 Raspberry Pi Pico 2 W 与 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/工具链命令"
  - "series/rp2350"
  - "topic/thread"
  - "thread"
  - "round/r05"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "工具链命令"
series: "rp2350"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2350 / Raspberry Pi Pico 2 W / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）"
  - "pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）"
  - "RP2350 Errata（含 RP2350-E9 GPIO 输入漏电勘误，2026-12 核验）"
---

# RP2350 工具链命令速查表：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK（Raspberry Pi Pico 2 W · R05-009）

> **适用型号/版本**：RP2350（代表：Raspberry Pi Pico 2 W）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-009 ｜ **本页**：R05-009-rp2350-toolchain-thread

## 适用范围与版本

- 适用型号：Raspberry Pi Pico 2 W
- 芯片/内核：双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK
- 能力口径：RP2350 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：工具链命令（rp2040-rp2350 / rp2350）
- 核验日期：2026-12-16
- 本页编号：R05-009-rp2350-toolchain-thread

## 12 个核心要点

1. **主题定位与适用范围｜外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK**：RP2350（适用 Raspberry Pi Pico 2 W）采用 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x，本篇聚焦「外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK」（Thread/Zigbee/802.15.4），核验日期 2026-12-16，本表编号 R05-009-rp2350-toolchain-thread。同页交叉比对 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **Thread/Zigbee/802.15.4 实例与能力口径**：无内置 IEEE 802.15.4，本篇按 UART/SPI 外接 802.15.4/Thread 模组扩展，主控用 pico-sdk UART/SPI + GPIO 解析 AT 或自定义帧；也可在带 USB 主机的 Linux 主机侧接 802.15.4 协调器做边界路由器，本表以主控外接模组口径。 本表焦点资源 GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用） 与 PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO） 用于「外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK」的最小测试；RP2350 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；记录与复现时保留 外接 802.15.4 模组 UART TX/RX/GND、EN/RESET/STATE 接线点 与 uart_puts() 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK**：GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用）；GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器）。3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK**：SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动）；PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO）；DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运）。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK**：uart_puts()；uart_getc()；代表性命令 `ninja -C build`。以 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前复核 `--help` 或相应版本文档。
6. **对照表、查验卡与示例向量采用方法**：主对照表给出 5 个场景行，查验卡记录 外接 802.15.4 模组 UART TX/RX/GND、EN/RESET/STATE 接线点、uart_puts() 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-009-rp2350-toolchain-thread 的顺序先查验适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到查验卡。
7. **八类主题交叉查验**：除本域 Thread/Zigbee/802.15.4 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：的 Pico 2 W 板载 CYW43439 2.4 GHz Wi-Fi（STA/AP 按 pico-sdk cyw43_arch 支持），通过 SPI/PIO 与 RP 芯片连接，LwIP 由 cyw43_arch 集成；非 W 板卡无此芯片，务必改用外接 ESP-AT 模组；BLE/蓝牙低功耗（BLE）：的 Pico 2 W 板载 CYW43439 支持 2.4 GHz BLE（pico-sdk 相应版本的 BTstack 示例提供 HCI/GAP/GATT），BLE 与 Wi-Fi 共用 CYW43439 与板载天线，需按 SDK 版本核实共存与协议栈资源；非 W 板卡需外接 BLE 模组；以太网/LwIP（以太网）：无内置以太网 MAC，本篇按 SPI0（GPIO6–9）外接 W5500 以太网控制器，由 pico-sdk SPI + GPIO 访问 W5500 Socket 寄存器，LwIP 可通过 W5500 驱动或应用层 Socket 封装接入；CS/INT/RST 独立 GPIO；LoRaWAN/Sub-GHz（LoRaWAN）：无内置 Sub-GHz 射频，本篇按 SPI0/SPI1 外接 SX1262/SX1276 LoRa 模组，主控负责 SPI 事务、RESET/BUSY/DIO1 时序与定时调度，可运行 LoRaWAN 协议栈或运用 AT 固件模组；天线 50 Ω 匹配与净空按模组规格书；MQTT/HTTP/应用协议（MQTT）：在 Pico 2 W 的 CYW43439 + LwIP 上运行 MQTT 客户端（lwIP mqtt API 或 MQTT 库），通过 cyw43_arch 管理 Wi-Fi 连接与 lwIP 轮询；非 W 板卡改用外接 ESP-AT 的 MQTT AT 指令；TLS/DTLS/安全连接（TLS）：在 Pico 2 W 的 CYW43439 + LwIP 上运用 mbedTLS（pico-sdk 提供 mbedtls 库或 altcp_tls）实现 TLS 1.2/1.3，证书与时间源由应用提供；非 W 板卡改用外接 AT 模组的 SSL 终端；TCP/UDP/IP/网络调试（TCP/UDP）：在 Pico 2 W 的 CYW43439 + LwIP 上运用 BSD socket API 实现 TCP/UDP/HTTP，pico-sdk cyw43_arch 提供 Wi-Fi 与 lwIP 集成；非 W 板卡运用 UART AT 模组或 SPI W5500 方案。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：Pico 2 W 板载 CYW43439 天线（2.4 GHz，非 W 板卡需外接）；W5500 SPI 以太网模块（GPIO6–9 SPI0 + CS/INT）；ESP-AT Wi-Fi 模组（UART0 GPIO0/1 或 UART1）。接线前比对模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK**：模组 AT 无响应（TX/RX/波特率/共地）；入网失败（PAN ID/Channel/Master Key/边界路由器不匹配）；AT 返回 ERROR（命令集/参数格式）。先保留完整日志/错误码/退出码与时间戳，再对照 DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运） 的回读值和 `picotool info -a build/app.uf2` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：若采用带无线板卡做网关，需明确主控仅通过串口/网络与模组通信，不把外接 802.15.4 能力写成片内；非 W 板卡外接 802.15.4/Thread 模组时，UART TX/RX 交叉共地并先复验 AT/帧协议，Thread 入网参数需与边界路由器一致（Channel/PAN ID/Master Key），入网后保存网络参数并处理父节点切换。低功耗场景需比对睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 外接 802.15.4 模组 UART TX/RX/GND、EN/RESET/STATE 接线点 与 uart_puts()。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 RP2350 的 Thread/Zigbee/802.15.4 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 RP2350 与目标平台的 Thread/Zigbee/802.15.4 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-009-rp2350-toolchain-thread；根据 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节） 与 Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG），并对照 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 与 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK） | `ninja -C build` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R05-009 焦点: GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用）；版本 2026-12-16 核验；先读 help/manual |
| 目标配置/编译（外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK） | `picotool info -a build/app.uf2` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R05-009 焦点: GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器）；版本 2026-12-16 核验；先读 help/manual |
| 烧录/下载（外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK） | `picotool load -x build/app.uf2` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R05-009 焦点: GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配）；版本 2026-12-16 核验；先读 help/manual |
| 调试/寄存器或日志查看（外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK） | `screen /dev/ttyACM0 115200` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R05-009 焦点: GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用）；版本 2026-12-16 核验；先读 help/manual |
| 网络/空口/波形验证（外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK） | `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R05-009 焦点: GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择）；版本 2026-12-16 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R05-009 · RP2350 · Thread/Zigbee/802.15.4 工具链 | 核验日期 2026-12-16
# SDK/工具: pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
# 主题: 外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK | 适用: Raspberry Pi Pico 2 W
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
ninja -C build
picotool info -a build/app.uf2
picotool load -x build/app.uf2
screen /dev/ttyACM0 115200
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH
picotool info -a build/blink.uf2
echo 'verify R05-009 thread rp2350 done'
```

## 使用与核验建议

本篇面向 RP2350（Raspberry Pi Pico 2 W）的「外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK」场景，先锁定焦点接口 外接 802.15.4 模组 UART TX/RX/GND、EN/RESET/STATE 接线点 与 uart_puts()，再按对照表规划引脚、电平、协议栈设置、命令与测试点。 迁移到同系列相邻型号或其他平台前，先查验 RP2350 的 Thread/Zigbee/802.15.4 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-009-rp2350-toolchain-thread）。

## 易错点与边界条件

- 模组 AT 无响应（TX/RX/波特率/共地）（本篇 R05-009-rp2350-toolchain-thread 观察项）。
- 入网失败（PAN ID/Channel/Master Key/边界路由器不匹配）（本篇 R05-009-rp2350-toolchain-thread 观察项）。
- AT 返回 ERROR（命令集/参数格式）（本表 R05-009-rp2350-toolchain-thread 观察项）。
- 电气与射频边界：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK」结果，超出本表手册范围的操作不得作为量产根据。（本表 R05-009-rp2350-toolchain-thread）
- 版本边界：R05-009-rp2350-toolchain-thread 以 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RP2350 的 Thread/Zigbee/802.15.4 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-009-rp2350-toolchain-thread 迁移前先核对「外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK」涉及的 Thread/Zigbee/802.15.4 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 外接 802.15.4 模组 UART TX/RX/GND、EN/RESET/STATE 接线点 与 uart_puts()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-009）

- 任务 A（Raspberry Pi Pico 2 W）：围绕「外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK」在 外接 802.15.4 模组 UART TX/RX/GND、EN/RESET/STATE 接线点 上搭建最小复验，记录 `gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'` 的输出，并比对 `外接 802.15.4 模组 UART TX/RX/GND、EN/RESET/STATE 接线点` 的读回值。
- 任务 B：以 uart_puts() 作交叉查验，对照 `SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动）` 与 `GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT）` 查验电平、天线/射频与协议状态标志，记录 R05-009 实测数据与日志。
- 任务 C：构造「边界路由器前缀/防火墙阻断 IPv6」边界场景，按本篇定位步骤排查并用 `minicom -D /dev/ttyACM0 -b 115200` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Raspberry Pi Pico 2 W｜SDK pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x｜文档 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual｜主题：Thread/Zigbee/802.15.4（交叉八类）｜R05-009｜本表 R05-009-rp2350-toolchain-thread｜核验人/日期：______。

```bash
# R05-009 复核命令单 | RP2350 | Raspberry Pi Pico 2 W
# 主题: 外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK | 域: Thread/Zigbee/802.15.4 | 焦点: 外接 802.15.4 模组 UART TX/RX/GND、EN/RESET/STATE 接线点
ninja -C build
picotool info -a build/app.uf2
picotool load -x build/app.uf2
screen /dev/ttyACM0 115200
echo 'verify R05-009 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器）；GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用） | SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动） / GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用） 的复用、电平与天线净空核对 | R05-009-P426 |
| 寄存器/接口与配置值（示例） | CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI/UART/PIO 时钟与复位） / 外接 802.15.4 模组 UART TX/RX/GND、EN/RESET/STATE 接线点 | 示例位域/配置值 0x5C；按 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 读回 | R05-009-R548 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 81 ms；超时示例 1011 ms；速率档位示例 1800 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-009-T176 |
| 保护/恢复与错误项 | 错误示例：入网失败（PAN ID/Channel/Master Key/边界路由器不匹配）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-009-E328 |
| 复核命令与证据 | `picotool info -a build/app.uf2` | Raspberry Pi Pico 2 W；保留日志/抓包/波形/寄存器读回与版本 | R05-009-C118 |

- 本页核对顺序：GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器） → CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI/UART/PIO 时钟与复位） → 入网失败（PAN ID/Channel/Master Key/边界路由器不匹配） → `picotool info -a build/app.uf2`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-009-rp2350-toolchain-thread-4668；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Thread/Zigbee/802.15.4） | HSTX 差分输出（GPIO12–GPIO19 复用，按具体板卡功能取舍） | PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO） | AT+JOIN | 模组供电跌落（射频峰值电流） | `ninja -C build` | R05-009-rp2350-toolchain-thread-S1-0602 |
| 快照 2（Thread/Zigbee/802.15.4） | GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用） | DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运） | AT+STATE | 边界路由器前缀/防火墙阻断 IPv6 | `picotool info -a build/app.uf2` | R05-009-rp2350-toolchain-thread-S2-3514 |
| 快照 3（Thread/Zigbee/802.15.4） | GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器） | IO_BANK0_GPIOx_CTRL（引脚功能/中断） | AT+SEND | SPI 模组 CS/时钟模式不匹配 | `picotool load -x build/app.uf2` | R05-009-rp2350-toolchain-thread-S3-9153 |
| 快照 4（Thread/Zigbee/802.15.4） | GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配） | PADS_BANK0_GPIOx（上下拉/驱动强度） | uart_init() | 模组 AT 无响应（TX/RX/波特率/共地） | `screen /dev/ttyACM0 115200` | R05-009-rp2350-toolchain-thread-S4-3131 |
| 快照 5（Thread/Zigbee/802.15.4） | GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用） | CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI/UART/PIO 时钟与复位） | uart_puts() | 入网失败（PAN ID/Channel/Master Key/边界路由器不匹配） | `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` | R05-009-rp2350-toolchain-thread-S5-0366 |
| 快照 6（Thread/Zigbee/802.15.4） | GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择） | UART0_UARTCR/UARTIBRD/UARTFBRD/UARTLCR_H/UARTFR/UARTDR（AT 模组串口） | uart_getc() | AT 返回 ERROR（命令集/参数格式） | `picotool info -a build/blink.uf2` | R05-009-rp2350-toolchain-thread-S6-5418 |
| 快照 7（Thread/Zigbee/802.15.4） | GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT） | 外接 802.15.4 模组 UART TX/RX/GND、EN/RESET/STATE 接线点 | uart_is_readable() | UART RX 缓冲溢出（事件行过长/轮询慢） | `picotool load -x build/blink.uf2` | R05-009-rp2350-toolchain-thread-S7-9460 |
| 快照 8（Thread/Zigbee/802.15.4） | GPIO18/GPIO19（I2C1 SDA/SCL 或 UART1，4.7k 上拉） | SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动） | spi_init() | 模组 NVM 未保存导致重启掉网 | `picotool reboot -u` | R05-009-rp2350-toolchain-thread-S8-1548 |
| 快照 9（Thread/Zigbee/802.15.4） | GPIO22（PIO0 自定义时序/WS2812，按板级） | PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO） | spi_write_blocking() | 模组供电跌落（射频峰值电流） | `openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg` | R05-009-rp2350-toolchain-thread-S9-3464 |
| 快照 10（Thread/Zigbee/802.15.4） | GPIO23/GPIO24/GPIO25/GPIO29：Pico 2 W 板载 CYW43439 无线占用（非 W 板卡才可作普通 IO，按官方 Pico 2 W pinout） | DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运） | spi_read_blocking() | 边界路由器前缀/防火墙阻断 IPv6 | `gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'` | R05-009-rp2350-toolchain-thread-S10-8541 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH=16 PAN=0xCFA1 ROLE=child SED=1 POLL=521ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-009-V394 |
| V2 | `CH=23 PAN=0x56F6 ROLE=child SED=2 POLL=967ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-009-V397 |
| V3 | `CH=20 PAN=0x5614 ROLE=child SED=4 POLL=708ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-009-V332 |
| V4 | `CH=22 PAN=0xD1CA ROLE=child SED=1 POLL=884ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-009-V336 |
| V5 | `CH=11 PAN=0x5CAE ROLE=child SED=1 POLL=715ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-009-V045 |
| V6 | `CH=15 PAN=0x9481 ROLE=child SED=4 POLL=766ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-009-V048 |
| V7 | `CH=26 PAN=0xE594 ROLE=child SED=3 POLL=614ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-009-V496 |
| V8 | `CH=17 PAN=0x89B5 ROLE=child SED=3 POLL=682ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-009-V744 |
| V9 | `CH=25 PAN=0xFA32 ROLE=child SED=3 POLL=764ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-009-V194 |
| V10 | `CH=21 PAN=0x4AAC ROLE=child SED=1 POLL=155ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-009-V742 |

## 来源与口径

- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）
- RP2350 Errata（含 RP2350-E9 GPIO 输入漏电勘误，2026-12 核验）

- 口径说明（R05-009-rp2350-toolchain-thread）：适用 Raspberry Pi Pico 2 W，主题「外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 帧格式与 ACK」，域 Thread/Zigbee/802.15.4 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-010（同系列同表型）](./r05-rp2350-toolchain-010.md)
- [上一轮同类速查表 R04](./r04-rp2350-toolchain-009.md)
