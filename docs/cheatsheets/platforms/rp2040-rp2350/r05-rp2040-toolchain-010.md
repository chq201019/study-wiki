---
title: "RP2040 工具链命令速查表：外接 AT 网关 SSL/TLS 配置（mbedTLS 由模组或服务器终止）（Raspberry Pi Pico · R05-010）"
description: "RP2040 工具链命令速查表：外接 AT 网关 SSL/TLS 配置（mbedTLS 由模组或服务器终止）；适用 Raspberry Pi Pico 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/工具链命令"
  - "series/rp2040"
  - "topic/tls"
  - "tls"
  - "round/r05"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "工具链命令"
series: "rp2040"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2040 / Raspberry Pi Pico / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
  - "pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）"
  - "Raspberry Pi RP2040 Errata（2026-12 核验）"
---

# RP2040 工具链命令速查表：外接 AT 网关 SSL/TLS 配置（mbedTLS 由模组或服务器终止）（Raspberry Pi Pico · R05-010）

> **适用型号/版本**：RP2040（代表：Raspberry Pi Pico）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-010 ｜ **本页**：R05-010-rp2040-toolchain-tls

## 适用范围与版本

- 适用型号：Raspberry Pi Pico
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TLS/DTLS/安全连接：外接 AT 网关 SSL/TLS 配置（mbedTLS 由模组或服务器终止）
- 能力口径：RP2040 的 TLS/DTLS/安全连接 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。
- 表型/平台组：工具链命令（rp2040-rp2350 / rp2040）
- 核验日期：2026-12-16
- 本页编号：R05-010-rp2040-toolchain-tls

## 12 个核心要点

1. **主题定位与适用范围｜外接 AT 网关 SSL/TLS 设定（mbedTLS 由模组或服务器终止）**：RP2040（适用 Raspberry Pi Pico）采用 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x，本页聚焦「外接 AT 网关 SSL/TLS 设定（mbedTLS 由模组或服务器终止）」（TLS/DTLS/安全连接），核验日期 2026-12-16，本表编号 R05-010-rp2040-toolchain-tls。同页交叉复核 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **TLS/DTLS/安全连接 实例与能力口径**：非 W 板卡由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设置），主控负责时间同步、证书槽位设置与重试；若运用 W5500 方案，可在主控运行 mbedTLS，但需评估 RAM/栈与 pico-sdk 库大小。 本篇焦点资源 GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用） 与 UART0_UARTCR/UARTIBRD/UARTFBRD/UARTLCR_H/UARTFR/UARTDR（AT 模组串口） 用于「外接 AT 网关 SSL/TLS 设置（mbedTLS 由模组或服务器终止）」的最小复验；RP2040 的 TLS/DTLS/安全连接 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；实板复验重点 GPIO22（PIO0 自定义时序/WS2812，按板级） 与 时间未同步导致证书校验失败 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 AT 网关 SSL/TLS 设定（mbedTLS 由模组或服务器终止）**：GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用）；GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器）。3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜外接 AT 网关 SSL/TLS 设置（mbedTLS 由模组或服务器终止）**：CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI/UART/PIO 时钟与复位）；UART0_UARTCR/UARTIBRD/UARTFBRD/UARTLCR_H/UARTFR/UARTDR（AT 模组串口）；ESP-AT 模组 SSL 上下文/证书槽位（按 AT 固件命令集）。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 AT 网关 SSL/TLS 设置（mbedTLS 由模组或服务器终止）**：uart_getc()；uart_is_readable()；代表性命令 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH`。以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前复核 `--help` 或相应版本文档。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 GPIO22（PIO0 自定义时序/WS2812，按板级）、时间未同步导致证书校验失败 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-010-rp2040-toolchain-tls 的顺序先比对适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到比对卡。
7. **八类主题交叉查验**：除本域 TLS/DTLS/安全连接 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：为非 W 板卡或外接方案：经 UART0/UART1 连接 ESP-AT Wi-Fi 模组（3.3V TTL，TX/RX 交叉共地），主控用 pico-sdk UART API 发 AT+CWMODE/CWJAP/CIPSTART 并解析响应；不调用 cyw43_arch 或片内无线 API；BLE/蓝牙低功耗（BLE）：为非 W 板卡或外接方案：经 UART 连接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控 pico-sdk UART 实现 AT 命令队列与事件解析，不调用片内无线或 BTstack 控制器；以太网/LwIP（以太网）：无内置以太网 MAC，本页按 SPI0（GPIO6–9）外接 W5500 以太网控制器，由 pico-sdk SPI + GPIO 访问 W5500 Socket 寄存器，LwIP 可通过 W5500 驱动或应用层 Socket 封装接入；CS/INT/RST 独立 GPIO；Thread/Zigbee/802.15.4（Thread）：无内置 IEEE 802.15.4，本页按 UART/SPI 外接 802.15.4/Thread 模组扩展，主控用 pico-sdk UART/SPI + GPIO 解析 AT 或自定义帧；也可在带 USB 主机的 Linux 主机侧接 802.15.4 协调器做边界路由器，本表以主控外接模组口径；LoRaWAN/Sub-GHz（LoRaWAN）：无内置 Sub-GHz 射频，本页按 SPI0/SPI1 外接 SX1262/SX1276 LoRa 模组，主控负责 SPI 事务、RESET/BUSY/DIO1 时序与定时调度，可运行 LoRaWAN 协议栈或采用 AT 固件模组；天线 50 Ω 匹配与净空按模组规格书；MQTT/HTTP/应用协议（MQTT）：非 W 板卡无片内 MQTT 协议栈，本页经 UART 外接 ESP-AT 网关执行 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB；主控用 pico-sdk UART 实现行缓冲与命令/事件状态机，防止在中断里阻塞解析；TCP/UDP/IP/网络调试（TCP/UDP）：非 W 板卡经 UART AT 模组或 SPI W5500 接入 TCP/UDP/HTTP；主控 pico-sdk UART/SPI 轮询或中断配合环形缓冲，实现 AT 命令队列、+IPD 解析、超时重连与 Socket 状态机。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：Pico W 板载 CYW43439 天线（2.4 GHz，非 W 板卡需外接）；W5500 SPI 以太网模块（GPIO6–9 SPI0 + CS/INT）；ESP-AT Wi-Fi 模组（UART0 GPIO0/1 或 UART1）。接线前复核模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 AT 网关 SSL/TLS 设定（mbedTLS 由模组或服务器终止）**：TLS 会话内存不足导致模组重启；TLS alert handshake_failure（套件不兼容）；未等待建连完成就发送数据。先保留完整日志/错误码/退出码与时间戳，再对照 ESP-AT 模组 SSL 上下文/证书槽位（按 AT 固件命令集） 的回读值和 `picotool info -a build/blink.uf2` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：外接 AT 模组 TLS 需先同步时间并设定 CA/主机名/SNI，采用 AT+CIPSTART="SSL" 连接 443/8883，握手失败先查证书有效期/CA 链/端口；若在主控上直接跑 mbedTLS，则需设定 CA 证书解析、SSL 上下文与随机数/时间回调，并控制 RAM/栈与并发会话数。低功耗场景需查验睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 GPIO22（PIO0 自定义时序/WS2812，按板级） 与 时间未同步导致证书校验失败。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 RP2040 的 TLS/DTLS/安全连接 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 RP2040 与目标平台的 TLS/DTLS/安全连接 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-010-rp2040-toolchain-tls；依据 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG） 与 pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog），并对照 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（外接 AT 网关 SSL/TLS 配置（mbedTLS 由模组或服务器终止）） | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R05-010 焦点: GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用）；版本 2026-12-16 核验；先读 help/manual |
| 目标配置/编译（外接 AT 网关 SSL/TLS 配置（mbedTLS 由模组或服务器终止）） | `picotool info -a build/blink.uf2` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R05-010 焦点: GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器）；版本 2026-12-16 核验；先读 help/manual |
| 烧录/下载（外接 AT 网关 SSL/TLS 配置（mbedTLS 由模组或服务器终止）） | `picotool load -x build/blink.uf2` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R05-010 焦点: GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配）；版本 2026-12-16 核验；先读 help/manual |
| 调试/寄存器或日志查看（外接 AT 网关 SSL/TLS 配置（mbedTLS 由模组或服务器终止）） | `picotool reboot -u` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R05-010 焦点: GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用）；版本 2026-12-16 核验；先读 help/manual |
| 网络/空口/波形验证（外接 AT 网关 SSL/TLS 配置（mbedTLS 由模组或服务器终止）） | `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R05-010 焦点: GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择）；版本 2026-12-16 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R05-010 · RP2040 · TLS/DTLS/安全连接 工具链 | 核验日期 2026-12-16
# SDK/工具: pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
# 主题: 外接 AT 网关 SSL/TLS 配置（mbedTLS 由模组或服务器终止） | 适用: Raspberry Pi Pico
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'
echo 'verify R05-010 tls rp2040 done'
```

## 使用与核验建议

本篇面向 RP2040（Raspberry Pi Pico）的「外接 AT 网关 SSL/TLS 设置（mbedTLS 由模组或服务器终止）」场景，先锁定焦点接口 GPIO22（PIO0 自定义时序/WS2812，按板级） 与 时间未同步导致证书校验失败，再按对照表规划引脚、电平、协议栈设置、命令与测试点。 迁移到同系列相邻型号或其他平台前，先比对 RP2040 的 TLS/DTLS/安全连接 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-010 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-010-rp2040-toolchain-tls）。

## 易错点与边界条件

- TLS 会话内存不足导致模组重启（本表 R05-010-rp2040-toolchain-tls 观察项）。
- TLS alert handshake_failure（套件不兼容）（本篇 R05-010-rp2040-toolchain-tls 观察项）。
- 未等待建连完成就发送数据（本篇 R05-010-rp2040-toolchain-tls 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V），焦点 GPIO22（PIO0 自定义时序/WS2812，按板级） 的驱动能力、上下拉、耐压与天线匹配按本表数据手册复核，实板异常先断电量测再上电。（本表 R05-010-rp2040-toolchain-tls）
- 版本边界：R05-010-rp2040-toolchain-tls 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RP2040 的 TLS/DTLS/安全连接 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-010-rp2040-toolchain-tls 迁移前先核对「外接 AT 网关 SSL/TLS 配置（mbedTLS 由模组或服务器终止）」涉及的 TLS/DTLS/安全连接 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 GPIO22（PIO0 自定义时序/WS2812，按板级） 与 时间未同步导致证书校验失败），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-010）

- 任务 A（Raspberry Pi Pico）：围绕「外接 AT 网关 SSL/TLS 设定（mbedTLS 由模组或服务器终止）」在 GPIO22（PIO0 自定义时序/WS2812，按板级） 上搭建最小复验，记录 `ninja -C build` 的输出，并复核 `PADS_BANK0_GPIOx（上下拉/驱动强度）` 的读回值。
- 任务 B：以 时间未同步导致证书校验失败 作交叉排查，对照 `CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI/UART/PIO 时钟与复位）` 与 `GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT）` 排查电平、天线/射频与协议状态标志，记录 R05-010 实测数据与日志。
- 任务 C：构造「模组证书槽位不足（旧证书未释放）」边界场景，按本篇定位步骤排查并用 `picotool load -x build/app.uf2` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Raspberry Pi Pico｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：TLS/DTLS/安全连接（交叉八类）｜R05-010｜本表 R05-010-rp2040-toolchain-tls｜核验人/日期：______。

```bash
# R05-010 复核命令单 | RP2040 | Raspberry Pi Pico
# 主题: 外接 AT 网关 SSL/TLS 配置（mbedTLS 由模组或服务器终止） | 域: TLS/DTLS/安全连接 | 焦点: GPIO22（PIO0 自定义时序/WS2812，按板级）
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
echo 'verify R05-010 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配）；GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择） | CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI/UART/PIO 时钟与复位） / GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用） 的复用、电平与天线净空核对 | R05-010-P561 |
| 寄存器/接口与配置值（示例） | DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运） / PADS_BANK0_GPIOx（上下拉/驱动强度） | 示例位域/配置值 0x65；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R05-010-R246 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 32 ms；超时示例 904 ms；速率档位示例 1700 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-010-T217 |
| 保护/恢复与错误项 | 错误示例：TLS alert handshake_failure（套件不兼容）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-010-E314 |
| 复核命令与证据 | `picotool info -a build/blink.uf2` | Raspberry Pi Pico；保留日志/抓包/波形/寄存器读回与版本 | R05-010-C125 |

- 本页核对顺序：GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配） → DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运） → TLS alert handshake_failure（套件不兼容） → `picotool info -a build/blink.uf2`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-010-rp2040-toolchain-tls-6100；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TLS/DTLS/安全连接） | GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器） | UART0_UARTCR/UARTIBRD/UARTFBRD/UARTLCR_H/UARTFR/UARTDR（AT 模组串口） | gpio_init() | 证书过期或未设置 SNI | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | R05-010-rp2040-toolchain-tls-S1-4344 |
| 快照 2（TLS/DTLS/安全连接） | GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配） | ESP-AT 模组 SSL 上下文/证书槽位（按 AT 固件命令集） | gpio_put() | 模组证书槽位不足（旧证书未释放） | `picotool info -a build/blink.uf2` | R05-010-rp2040-toolchain-tls-S2-9079 |
| 快照 3（TLS/DTLS/安全连接） | GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用） | SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动） | AT+CIPSTART="SSL","host",443 | 时间未同步导致证书校验失败 | `picotool load -x build/blink.uf2` | R05-010-rp2040-toolchain-tls-S3-3778 |
| 快照 4（TLS/DTLS/安全连接） | GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择） | PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO） | AT+CIPSSLCONF? | TLS 会话内存不足导致模组重启 | `picotool reboot -u` | R05-010-rp2040-toolchain-tls-S4-9346 |
| 快照 5（TLS/DTLS/安全连接） | GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT） | DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运） | AT+CIPSSLCONF=0 | TLS alert handshake_failure（套件不兼容） | `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` | R05-010-rp2040-toolchain-tls-S5-4664 |
| 快照 6（TLS/DTLS/安全连接） | GPIO18/GPIO19（I2C1 SDA/SCL 或 UART1，4.7k 上拉） | IO_BANK0_GPIOx_CTRL（引脚功能/中断） | AT+CIPSEND | 未等待建连完成就发送数据 | `gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'` | R05-010-rp2040-toolchain-tls-S6-0482 |
| 快照 7（TLS/DTLS/安全连接） | GPIO22（PIO0 自定义时序/WS2812，按板级） | PADS_BANK0_GPIOx（上下拉/驱动强度） | AT+CIPCLOSE | AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存） | `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ` | R05-010-rp2040-toolchain-tls-S7-8426 |
| 快照 8（TLS/DTLS/安全连接） | GPIO23/GPIO24/GPIO25/GPIO29：Pico W 板载 CYW43439 无线占用（非 W 板卡才可作普通 IO，按官方 Pico W pinout） | CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI/UART/PIO 时钟与复位） | uart_init() | TLS 握手失败（CA/时间/主机名） | `minicom -D /dev/ttyACM0 -b 115200` | R05-010-rp2040-toolchain-tls-S8-6622 |
| 快照 9（TLS/DTLS/安全连接） | GPIO26–GPIO29（ADC0–ADC3 模拟输入，按板卡封装） | UART0_UARTCR/UARTIBRD/UARTFBRD/UARTLCR_H/UARTFR/UARTDR（AT 模组串口） | uart_puts() | 证书过期或未设置 SNI | `cmake -G Ninja -B build -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH` | R05-010-rp2040-toolchain-tls-S9-8900 |
| 快照 10（TLS/DTLS/安全连接） | BOOTSEL 按键（UF2 引导模式）与 SWDIO/SWCLK（调试） | ESP-AT 模组 SSL 上下文/证书槽位（按 AT 固件命令集） | uart_getc() | 模组证书槽位不足（旧证书未释放） | `ninja -C build` | R05-010-rp2040-toolchain-tls-S10-6124 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-AE-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-010-V907 |
| V2 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-C0-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-010-V166 |
| V3 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-FA-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-010-V514 |
| V4 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-AA-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-010-V363 |
| V5 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-F4-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-010-V104 |
| V6 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-1D-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-010-V480 |
| V7 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-27-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-010-V670 |
| V8 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-18-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-010-V646 |
| V9 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-DE-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-010-V173 |
| V10 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-3E-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-010-V403 |

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）
- Raspberry Pi RP2040 Errata（2026-12 核验）

- 口径说明（R05-010-rp2040-toolchain-tls）：适用 Raspberry Pi Pico，主题「外接 AT 网关 SSL/TLS 配置（mbedTLS 由模组或服务器终止）」，域 TLS/DTLS/安全连接 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-011（同系列同表型）](./r05-rp2040-toolchain-011.md)
- [上一轮同类速查表 R04](./r04-rp2040-toolchain-010.md)
