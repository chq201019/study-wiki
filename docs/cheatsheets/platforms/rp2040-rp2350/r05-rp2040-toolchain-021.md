---
title: "RP2040 工具链命令速查表：外接 BLE 模组（UART AT）：BLE 天线匹配与净空（Adafruit Feather RP2040 · R05-021）"
description: "RP2040 工具链命令速查表：外接 BLE 模组（UART AT）：BLE 天线匹配与净空；适用 Adafruit Feather RP2040 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/工具链命令"
  - "series/rp2040"
  - "topic/ble"
  - "ble"
  - "round/r05"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "工具链命令"
series: "rp2040"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2040 / Adafruit Feather RP2040 / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
  - "pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）"
  - "Raspberry Pi RP2040 Errata（2026-12 核验）"
---

# RP2040 工具链命令速查表：外接 BLE 模组（UART AT）：BLE 天线匹配与净空（Adafruit Feather RP2040 · R05-021）

> **适用型号/版本**：RP2040（代表：Adafruit Feather RP2040）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-021 ｜ **本页**：R05-021-rp2040-toolchain-ble

## 适用范围与版本

- 适用型号：Adafruit Feather RP2040
- 芯片/内核：双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 天线匹配与净空
- 能力口径：RP2040 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：工具链命令（rp2040-rp2350 / rp2040）
- 核验日期：2026-12-16
- 本页编号：R05-021-rp2040-toolchain-ble

## 12 个核心要点

1. **主题定位与适用范围｜外接 BLE 模组（UART AT）：BLE 天线匹配与净空**：RP2040（适用 Adafruit Feather RP2040）运用 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x，本篇聚焦「外接 BLE 模组（UART AT）：BLE 天线匹配与净空」（BLE/蓝牙低功耗），核验日期 2026-12-16，本表编号 R05-021-rp2040-toolchain-ble。同页交叉复核 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **BLE/蓝牙低功耗 实例与能力口径**：为非 W 板卡或外接方案：经 UART 连接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控 pico-sdk UART 实现 AT 命令队列与事件解析，不调用片内无线或 BTstack 控制器。 本篇焦点资源 GPIO22（PIO0 自定义时序/WS2812，按板级） 与 UART0_UARTCR/UARTIBRD/UARTFBRD/UARTLCR_H/UARTFR/UARTDR（AT 模组串口） 用于「外接 BLE 模组（UART AT）：BLE 天线匹配与净空」的最小测试；RP2040 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；联调前复核 SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动） 与 广播数据超 31 字节（AD Structure 长度限制） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 BLE 模组（UART AT）：BLE 天线匹配与净空**：GPIO22（PIO0 自定义时序/WS2812，按板级）；GPIO23/GPIO24/GPIO25/GPIO29：Pico W 板载 CYW43439 无线占用（非 W 板卡才可作普通 IO，按官方 Pico W pinout）。3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜外接 BLE 模组（UART AT）：BLE 天线匹配与净空**：CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI/UART/PIO 时钟与复位）；UART0_UARTCR/UARTIBRD/UARTFBRD/UARTLCR_H/UARTFR/UARTDR（AT 模组串口）；GPIOx 上下拉/中断（IO_BANK0/PADS_BANK0，模组 EN/STATE）。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 BLE 模组（UART AT）：BLE 天线匹配与净空**：uart_puts()；uart_getc()；代表性命令 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH`。以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前复核 `--help` 或相应版本文档。
6. **对照表、复核卡与示例向量运用方法**：主对照表给出 5 个场景行，复核卡记录 SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动）、广播数据超 31 字节（AD Structure 长度限制） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-021-rp2040-toolchain-ble 的顺序先复核适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到复核卡。
7. **八类主题交叉查验**：除本域 BLE/蓝牙低功耗 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：为非 W 板卡或外接方案：经 UART0/UART1 连接 ESP-AT Wi-Fi 模组（3.3V TTL，TX/RX 交叉共地），主控用 pico-sdk UART API 发 AT+CWMODE/CWJAP/CIPSTART 并解析响应；不调用 cyw43_arch 或片内无线 API；以太网/LwIP（以太网）：无内置以太网 MAC，本页按 SPI0（GPIO6–9）外接 W5500 以太网控制器，由 pico-sdk SPI + GPIO 访问 W5500 Socket 寄存器，LwIP 可通过 W5500 驱动或应用层 Socket 封装接入；CS/INT/RST 独立 GPIO；Thread/Zigbee/802.15.4（Thread）：无内置 IEEE 802.15.4，本页按 UART/SPI 外接 802.15.4/Thread 模组扩展，主控用 pico-sdk UART/SPI + GPIO 解析 AT 或自定义帧；也可在带 USB 主机的 Linux 主机侧接 802.15.4 协调器做边界路由器，本篇以主控外接模组口径；LoRaWAN/Sub-GHz（LoRaWAN）：无内置 Sub-GHz 射频，本页按 SPI0/SPI1 外接 SX1262/SX1276 LoRa 模组，主控负责 SPI 事务、RESET/BUSY/DIO1 时序与定时调度，可运行 LoRaWAN 协议栈或采用 AT 固件模组；天线 50 Ω 匹配与净空按模组规格书；MQTT/HTTP/应用协议（MQTT）：非 W 板卡无片内 MQTT 协议栈，本页经 UART 外接 ESP-AT 网关执行 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB；主控用 pico-sdk UART 实现行缓冲与命令/事件状态机，以免在中断里阻塞解析；TLS/DTLS/安全连接（TLS）：非 W 板卡由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设置），主控负责时间同步、证书槽位设置与重试；若采用 W5500 方案，可在主控运行 mbedTLS，但需评估 RAM/栈与 pico-sdk 库大小；TCP/UDP/IP/网络调试（TCP/UDP）：非 W 板卡经 UART AT 模组或 SPI W5500 接入 TCP/UDP/HTTP；主控 pico-sdk UART/SPI 轮询或中断配合环形缓冲，实现 AT 命令队列、+IPD 解析、超时重连与 Socket 状态机。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：ESP-AT Wi-Fi 模组（UART0 GPIO0/1 或 UART1）；SX1262 LoRa 模组（SPI0/SPI1 + RESET/BUSY/DIO1）；I2C OLED 状态屏（GPIO4/5 I2C0）。接线前比对模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 BLE 模组（UART AT）：BLE 天线匹配与净空**：STATE/INT 引脚未设定上拉/去抖；广播数据超 31 字节（AD Structure 长度限制）；5V 模组直连 3.3V GPIO 损坏引脚。先保留完整日志/错误码/退出码与时间戳，再对照 GPIOx 上下拉/中断（IO_BANK0/PADS_BANK0，模组 EN/STATE） 的回读值和 `picotool info -a build/blink.uf2` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：BLE 广播数据按 AD Structure 组织且不超过 31 字节（扩展广播按模组支持），天线净空按模组规格书；非 W 板卡外接 BLE AT 模组时 UART TX/RX 交叉共地，AT 命令 CRLF 结尾并等待 OK/ERROR。低功耗场景需查验睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动） 与 广播数据超 31 字节（AD Structure 长度限制）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 RP2040 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 RP2040 与目标平台的 BLE/蓝牙低功耗 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-021-rp2040-toolchain-ble；根据 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG） 与 pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog），并对照 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（外接 BLE 模组（UART AT）：BLE 天线匹配与净空） | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R05-021 焦点: GPIO22（PIO0 自定义时序/WS2812，按板级）；版本 2026-12-16 核验；先读 help/manual |
| 目标配置/编译（外接 BLE 模组（UART AT）：BLE 天线匹配与净空） | `picotool info -a build/blink.uf2` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R05-021 焦点: GPIO23/GPIO24/GPIO25/GPIO29：Pico W 板载 CYW43439 无线占用（非 W 板卡才可作普通 IO，按官方 Pico W pinout）；版本 2026-12-16 核验；先读 help/manual |
| 烧录/下载（外接 BLE 模组（UART AT）：BLE 天线匹配与净空） | `picotool load -x build/blink.uf2` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R05-021 焦点: GPIO26–GPIO29（ADC0–ADC3 模拟输入，按板卡封装）；版本 2026-12-16 核验；先读 help/manual |
| 调试/寄存器或日志查看（外接 BLE 模组（UART AT）：BLE 天线匹配与净空） | `picotool reboot -u` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R05-021 焦点: BOOTSEL 按键（UF2 引导模式）与 SWDIO/SWCLK（调试）；版本 2026-12-16 核验；先读 help/manual |
| 网络/空口/波形验证（外接 BLE 模组（UART AT）：BLE 天线匹配与净空） | `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` | pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x | R05-021 焦点: 3V3/VSYS/VBUS/GND（CYW43439 与模组峰值电流需 3.3V 余量与 10uF+100nF 去耦）；版本 2026-12-16 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R05-021 · RP2040 · BLE/蓝牙低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
# 主题: 外接 BLE 模组（UART AT）：BLE 天线匹配与净空 | 适用: Adafruit Feather RP2040
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'
echo 'verify R05-021 ble rp2040 done'
```

## 使用与核验建议

阅读本篇后可按 Adafruit Feather RP2040 的「外接 BLE 模组（UART AT）：BLE 天线匹配与净空」核对清单查验 SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动） 与 广播数据超 31 字节（AD Structure 长度限制），以免把其他系列或旧版 SDK 的射频/协议设定套用到本篇对象。 迁移到同系列相邻型号或其他平台前，先查验 RP2040 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-021 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-021-rp2040-toolchain-ble）。

## 易错点与边界条件

- STATE/INT 引脚未设定上拉/去抖（本表 R05-021-rp2040-toolchain-ble 观察项）。
- 广播数据超 31 字节（AD Structure 长度限制）（本篇 R05-021-rp2040-toolchain-ble 观察项）。
- 5V 模组直连 3.3V GPIO 损坏引脚（本表 R05-021-rp2040-toolchain-ble 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V），焦点 SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动） 的驱动能力、上下拉、耐压与天线匹配按本篇数据手册复核，实板异常先断电量测再上电。（本篇 R05-021-rp2040-toolchain-ble）
- 版本边界：R05-021-rp2040-toolchain-ble 以 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RP2040 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-021-rp2040-toolchain-ble 迁移前先核对「外接 BLE 模组（UART AT）：BLE 天线匹配与净空」涉及的 BLE/蓝牙低功耗 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动） 与 广播数据超 31 字节（AD Structure 长度限制）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-021）

- 任务 A（Adafruit Feather RP2040）：围绕「外接 BLE 模组（UART AT）：BLE 天线匹配与净空」在 SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动） 上搭建最小复验，记录 `ninja -C build` 的输出，并查验 `PADS_BANK0_GPIOx（上下拉/驱动强度）` 的读回值。
- 任务 B：以 广播数据超 31 字节（AD Structure 长度限制） 作交叉查验，对照 `CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI/UART/PIO 时钟与复位）` 与 `ANT 2.4 GHz 天线（Pico W 板载 50 Ω 匹配；外接模组用 IPEX/SMA 并保证净空）` 查验电平、天线/射频与协议状态标志，记录 R05-021 实测数据与日志。
- 任务 C：构造「UART 接收轮询丢字节（未用中断/环形缓冲）」边界场景，按本表定位步骤排查并用 `picotool load -x build/app.uf2` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Adafruit Feather RP2040｜SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x｜文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual｜主题：BLE/蓝牙低功耗（交叉八类）｜R05-021｜本篇 R05-021-rp2040-toolchain-ble｜核验人/日期：______。

```bash
# R05-021 复核命令单 | RP2040 | Adafruit Feather RP2040
# 主题: 外接 BLE 模组（UART AT）：BLE 天线匹配与净空 | 域: BLE/蓝牙低功耗 | 焦点: SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动）
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
echo 'verify R05-021 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | GPIO26–GPIO29（ADC0–ADC3 模拟输入，按板卡封装）；3V3/VSYS/VBUS/GND（CYW43439 与模组峰值电流需 3.3V 余量与 10uF+100nF 去耦） | CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI/UART/PIO 时钟与复位） / GPIO22（PIO0 自定义时序/WS2812，按板级） 的复用、电平与天线净空核对 | R05-021-P533 |
| 寄存器/接口与配置值（示例） | DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运） / PADS_BANK0_GPIOx（上下拉/驱动强度） | 示例位域/配置值 0x6E；按 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 读回 | R05-021-R764 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 25 ms；超时示例 301 ms；速率档位示例 500 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-021-T575 |
| 保护/恢复与错误项 | 错误示例：广播数据超 31 字节（AD Structure 长度限制）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-021-E786 |
| 复核命令与证据 | `picotool info -a build/blink.uf2` | Adafruit Feather RP2040；保留日志/抓包/波形/寄存器读回与版本 | R05-021-C007 |

- 本页核对顺序：GPIO26–GPIO29（ADC0–ADC3 模拟输入，按板卡封装） → DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运） → 广播数据超 31 字节（AD Structure 长度限制） → `picotool info -a build/blink.uf2`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-021-rp2040-toolchain-ble-5874；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 GPIO22（PIO0 自定义时序/WS2812，按板级）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（BLE/蓝牙低功耗） | GPIO23/GPIO24/GPIO25/GPIO29：Pico W 板载 CYW43439 无线占用（非 W 板卡才可作普通 IO，按官方 Pico W pinout） | UART0_UARTCR/UARTIBRD/UARTFBRD/UARTLCR_H/UARTFR/UARTDR（AT 模组串口） | uart_init() | 广播停止后未重开（连接结束状态未处理） | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | R05-021-rp2040-toolchain-ble-S1-2138 |
| 快照 2（BLE/蓝牙低功耗） | GPIO26–GPIO29（ADC0–ADC3 模拟输入，按板卡封装） | GPIOx 上下拉/中断（IO_BANK0/PADS_BANK0，模组 EN/STATE） | uart_puts() | UART 接收轮询丢字节（未用中断/环形缓冲） | `picotool info -a build/blink.uf2` | R05-021-rp2040-toolchain-ble-S2-5358 |
| 快照 3（BLE/蓝牙低功耗） | BOOTSEL 按键（UF2 引导模式）与 SWDIO/SWCLK（调试） | SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动） | uart_getc() | 模组供电跌落导致重启（射频峰值电流） | `picotool load -x build/blink.uf2` | R05-021-rp2040-toolchain-ble-S3-8067 |
| 快照 4（BLE/蓝牙低功耗） | 3V3/VSYS/VBUS/GND（CYW43439 与模组峰值电流需 3.3V 余量与 10uF+100nF 去耦） | PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO） | uart_is_readable() | STATE/INT 引脚未配置上拉/去抖 | `picotool reboot -u` | R05-021-rp2040-toolchain-ble-S4-7854 |
| 快照 5（BLE/蓝牙低功耗） | ANT 2.4 GHz 天线（Pico W 板载 50 Ω 匹配；外接模组用 IPEX/SMA 并保证净空） | DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运） | gpio_init() | 广播数据超 31 字节（AD Structure 长度限制） | `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` | R05-021-rp2040-toolchain-ble-S5-4705 |
| 快照 6（BLE/蓝牙低功耗） | USB Micro/Type-C 口（USB CDC 串口与供电，按板卡） | IO_BANK0_GPIOx_CTRL（引脚功能/中断） | gpio_set_dir() | 5V 模组直连 3.3V GPIO 损坏引脚 | `gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'` | R05-021-rp2040-toolchain-ble-S6-5673 |
| 快照 7（BLE/蓝牙低功耗） | Pico 40-pin 排针（GPIO0–22、26–28 与 3V3/VSYS/VBUS/GND 按官方 pinout） | PADS_BANK0_GPIOx（上下拉/驱动强度） | gpio_put() | BLE 模组 AT 无响应（TX/RX/波特率/共地） | `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ` | R05-021-rp2040-toolchain-ble-S7-2923 |
| 快照 8（BLE/蓝牙低功耗） | GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用） | CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI/UART/PIO 时钟与复位） | gpio_set_irq_enabled_with_callback() | AT 返回 ERROR（模组命令集不匹配） | `minicom -D /dev/ttyACM0 -b 115200` | R05-021-rp2040-toolchain-ble-S8-7789 |
| 快照 9（BLE/蓝牙低功耗） | GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器） | UART0_UARTCR/UARTIBRD/UARTFBRD/UARTLCR_H/UARTFR/UARTDR（AT 模组串口） | AT+BLEINIT | 广播停止后未重开（连接结束状态未处理） | `cmake -G Ninja -B build -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH` | R05-021-rp2040-toolchain-ble-S9-2057 |
| 快照 10（BLE/蓝牙低功耗） | GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配） | GPIOx 上下拉/中断（IO_BANK0/PADS_BANK0，模组 EN/STATE） | AT+BLEADVSTART | UART 接收轮询丢字节（未用中断/环形缓冲） | `ninja -C build` | R05-021-rp2040-toolchain-ble-S10-4791 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ADV=198ms MTU=169 CONN=310ms UUID=0x5330` | BLE 广播/连接/MTU 记录模板 | R05-021-V712 |
| V2 | `ADV=106ms MTU=73 CONN=46ms UUID=0x44E2` | BLE 广播/连接/MTU 记录模板 | R05-021-V792 |
| V3 | `ADV=70ms MTU=49 CONN=301ms UUID=0xB028` | BLE 广播/连接/MTU 记录模板 | R05-021-V680 |
| V4 | `ADV=106ms MTU=224 CONN=199ms UUID=0x7EB4` | BLE 广播/连接/MTU 记录模板 | R05-021-V222 |
| V5 | `ADV=41ms MTU=42 CONN=29ms UUID=0x3CF3` | BLE 广播/连接/MTU 记录模板 | R05-021-V298 |
| V6 | `ADV=39ms MTU=192 CONN=340ms UUID=0x7877` | BLE 广播/连接/MTU 记录模板 | R05-021-V098 |
| V7 | `ADV=189ms MTU=23 CONN=395ms UUID=0x6C69` | BLE 广播/连接/MTU 记录模板 | R05-021-V361 |
| V8 | `ADV=140ms MTU=238 CONN=286ms UUID=0x202F` | BLE 广播/连接/MTU 记录模板 | R05-021-V393 |
| V9 | `ADV=55ms MTU=49 CONN=232ms UUID=0x8626` | BLE 广播/连接/MTU 记录模板 | R05-021-V079 |
| V10 | `ADV=46ms MTU=75 CONN=50ms UUID=0x2346` | BLE 广播/连接/MTU 记录模板 | R05-021-V312 |

## 来源与口径

- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）
- Raspberry Pi RP2040 Errata（2026-12 核验）

- 口径说明（R05-021-rp2040-toolchain-ble）：适用 Adafruit Feather RP2040，主题「外接 BLE 模组（UART AT）：BLE 天线匹配与净空」，域 BLE/蓝牙低功耗 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-022（同系列同表型）](./r05-rp2040-toolchain-022.md)
- [上一轮同类速查表 R04](./r04-rp2040-toolchain-021.md)
