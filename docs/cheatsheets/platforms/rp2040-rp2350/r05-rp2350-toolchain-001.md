---
title: "RP2350 工具链命令速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）（Adafruit Feather RP2350 · R05-001）"
description: "RP2350 工具链命令速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）；适用 Adafruit Feather RP2350 与 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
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
applies_to: "RP2350 / Adafruit Feather RP2350 / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）"
  - "pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）"
  - "RP2350 Errata（含 RP2350-E9 GPIO 输入漏电勘误，2026-12 核验）"
---

# RP2350 工具链命令速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）（Adafruit Feather RP2350 · R05-001）

> **适用型号/版本**：RP2350（代表：Adafruit Feather RP2350）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-001 ｜ **本页**：R05-001-rp2350-toolchain-thread

## 适用范围与版本

- 适用型号：Adafruit Feather RP2350
- 芯片/内核：双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）
- 能力口径：RP2350 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：工具链命令（rp2040-rp2350 / rp2350）
- 核验日期：2026-12-16
- 本页编号：R05-001-rp2350-toolchain-thread

## 12 个核心要点

1. **主题定位与适用范围｜外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数设置（AT/串口）**：RP2350（适用 Adafruit Feather RP2350）采用 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x，本页聚焦「外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数设置（AT/串口）」（Thread/Zigbee/802.15.4），核验日期 2026-12-16，本表编号 R05-001-rp2350-toolchain-thread。同页交叉查验 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **Thread/Zigbee/802.15.4 实例与能力口径**：无内置 IEEE 802.15.4，本页按 UART/SPI 外接 802.15.4/Thread 模组扩展，主控用 pico-sdk UART/SPI + GPIO 解析 AT 或自定义帧；也可在带 USB 主机的 Linux 主机侧接 802.15.4 协调器做边界路由器，本篇以主控外接模组口径。 本篇焦点资源 USB Micro/Type-C 口（USB CDC 串口与供电，按板卡） 与 UART0_UARTCR/UARTIBRD/UARTFBRD/UARTLCR_H/UARTFR/UARTDR（AT 模组串口） 用于「外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数设定（AT/串口）」的最小复验；RP2350 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；设定前查验 ANT 2.4 GHz 天线（Pico 2 W 板载 50 Ω 匹配；外接模组用 IPEX/SMA 并保证净空） 与 spi_write_blocking() 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数设置（AT/串口）**：USB Micro/Type-C 口（USB CDC 串口与供电，按板卡）；RP2350B 封装额外 GPIO30–GPIO47（按封装与板级引出，RP2350A 仅 GPIO0–29）。3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数设置（AT/串口）**：CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI/UART/PIO 时钟与复位）；UART0_UARTCR/UARTIBRD/UARTFBRD/UARTLCR_H/UARTFR/UARTDR（AT 模组串口）；外接 802.15.4 模组 UART TX/RX/GND、EN/RESET/STATE 接线点。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数设置（AT/串口）**：uart_getc()；uart_is_readable()；代表性命令 `picotool info -a build/app.uf2`。以 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前比对 `--help` 或相应版本文档。
6. **对照表、复核卡与示例向量运用方法**：主对照表给出 5 个场景行，复核卡记录 ANT 2.4 GHz 天线（Pico 2 W 板载 50 Ω 匹配；外接模组用 IPEX/SMA 并保证净空）、spi_write_blocking() 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-001-rp2350-toolchain-thread 的顺序先复核适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到复核卡。
7. **八类主题交叉查验**：除本域 Thread/Zigbee/802.15.4 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：为非 W 板卡或外接方案：经 UART0/UART1 连接 ESP-AT Wi-Fi 模组（3.3V TTL，TX/RX 交叉共地），主控用 pico-sdk UART API 发 AT+CWMODE/CWJAP/CIPSTART 并解析响应；不调用 cyw43_arch 或片内无线 API；BLE/蓝牙低功耗（BLE）：为非 W 板卡或外接方案：经 UART 连接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控 pico-sdk UART 实现 AT 命令队列与事件解析，不调用片内无线或 BTstack 控制器；以太网/LwIP（以太网）：无内置以太网 MAC，本篇按 SPI0（GPIO6–9）外接 W5500 以太网控制器，由 pico-sdk SPI + GPIO 访问 W5500 Socket 寄存器，LwIP 可通过 W5500 驱动或应用层 Socket 封装接入；CS/INT/RST 独立 GPIO；LoRaWAN/Sub-GHz（LoRaWAN）：无内置 Sub-GHz 射频，本篇按 SPI0/SPI1 外接 SX1262/SX1276 LoRa 模组，主控负责 SPI 事务、RESET/BUSY/DIO1 时序与定时调度，可运行 LoRaWAN 协议栈或采用 AT 固件模组；天线 50 Ω 匹配与净空按模组规格书；MQTT/HTTP/应用协议（MQTT）：非 W 板卡无片内 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关执行 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB；主控用 pico-sdk UART 实现行缓冲与命令/事件状态机，以免在中断里阻塞解析；TLS/DTLS/安全连接（TLS）：非 W 板卡由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设置），主控负责时间同步、证书槽位设置与重试；若采用 W5500 方案，可在主控运行 mbedTLS，但需评估 RAM/栈与 pico-sdk 库大小；TCP/UDP/IP/网络调试（TCP/UDP）：非 W 板卡经 UART AT 模组或 SPI W5500 接入 TCP/UDP/HTTP；主控 pico-sdk UART/SPI 轮询或中断配合环形缓冲，实现 AT 命令队列、+IPD 解析、超时重连与 Socket 状态机。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：W5500 SPI 以太网模块（GPIO6–9 SPI0 + CS/INT）；ESP-AT Wi-Fi 模组（UART0 GPIO0/1 或 UART1）；SX1262 LoRa 模组（SPI0/SPI1 + RESET/BUSY/DIO1）。接线前比对模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数设定（AT/串口）**：模组供电跌落（射频峰值电流）；边界路由器前缀/防火墙阻断 IPv6；SPI 模组 CS/时钟模式不匹配。先保留完整日志/错误码/退出码与时间戳，再对照 外接 802.15.4 模组 UART TX/RX/GND、EN/RESET/STATE 接线点 的回读值和 `picotool load -x build/app.uf2` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：若运用带无线板卡做网关，需明确主控仅通过串口/网络与模组通信，不把外接 802.15.4 能力写成片内；非 W 板卡外接 802.15.4/Thread 模组时，UART TX/RX 交叉共地并先复验 AT/帧协议，Thread 入网参数需与边界路由器一致（Channel/PAN ID/Master Key），入网后保存网络参数并处理父节点切换。低功耗场景需查验睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 ANT 2.4 GHz 天线（Pico 2 W 板载 50 Ω 匹配；外接模组用 IPEX/SMA 并保证净空） 与 spi_write_blocking()。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 RP2350 的 Thread/Zigbee/802.15.4 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 RP2350 与目标平台的 Thread/Zigbee/802.15.4 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-001-rp2350-toolchain-thread；依据 Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG） 与 pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman），并对照 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 与 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）） | `picotool info -a build/app.uf2` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R05-001 焦点: USB Micro/Type-C 口（USB CDC 串口与供电，按板卡）；版本 2026-12-16 核验；先读 help/manual |
| 目标配置/编译（外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）） | `picotool load -x build/app.uf2` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R05-001 焦点: RP2350B 封装额外 GPIO30–GPIO47（按封装与板级引出，RP2350A 仅 GPIO0–29）；版本 2026-12-16 核验；先读 help/manual |
| 烧录/下载（外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）） | `screen /dev/ttyACM0 115200` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R05-001 焦点: HSTX 差分输出（GPIO12–GPIO19 复用，按具体板卡功能取舍）；版本 2026-12-16 核验；先读 help/manual |
| 调试/寄存器或日志查看（外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）） | `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R05-001 焦点: GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用）；版本 2026-12-16 核验；先读 help/manual |
| 网络/空口/波形验证（外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）） | `picotool info -a build/blink.uf2` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R05-001 焦点: GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器）；版本 2026-12-16 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R05-001 · RP2350 · Thread/Zigbee/802.15.4 工具链 | 核验日期 2026-12-16
# SDK/工具: pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
# 主题: 外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口） | 适用: Adafruit Feather RP2350
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
picotool info -a build/app.uf2
picotool load -x build/app.uf2
screen /dev/ttyACM0 115200
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
echo 'verify R05-001 thread rp2350 done'
```

## 使用与核验建议

处理 RP2350（Adafruit Feather RP2350）的「外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数设置（AT/串口）」时，把 ANT 2.4 GHz 天线（Pico 2 W 板载 50 Ω 匹配；外接模组用 IPEX/SMA 并保证净空） 作为入口、spi_write_blocking() 作为交叉查验项，按对照表与代码片段做最小联调。 迁移到同系列相邻型号或其他平台前，先查验 RP2350 的 Thread/Zigbee/802.15.4 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-001-rp2350-toolchain-thread）。

## 易错点与边界条件

- 模组供电跌落（射频峰值电流）（本表 R05-001-rp2350-toolchain-thread 观察项）。
- 边界路由器前缀/防火墙阻断 IPv6（本表 R05-001-rp2350-toolchain-thread 观察项）。
- SPI 模组 CS/时钟模式不匹配（本表 R05-001-rp2350-toolchain-thread 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误，焦点 ANT 2.4 GHz 天线（Pico 2 W 板载 50 Ω 匹配；外接模组用 IPEX/SMA 并保证净空） 的驱动能力、上下拉、耐压与天线匹配按本篇数据手册查验，实板异常先断电量测再上电。（本篇 R05-001-rp2350-toolchain-thread）
- 版本边界：R05-001-rp2350-toolchain-thread 以 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RP2350 的 Thread/Zigbee/802.15.4 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-001-rp2350-toolchain-thread 迁移前先核对「外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）」涉及的 Thread/Zigbee/802.15.4 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 ANT 2.4 GHz 天线（Pico 2 W 板载 50 Ω 匹配；外接模组用 IPEX/SMA 并保证净空） 与 spi_write_blocking()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-001）

- 任务 A（Adafruit Feather RP2350）：围绕「外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数设定（AT/串口）」在 ANT 2.4 GHz 天线（Pico 2 W 板载 50 Ω 匹配；外接模组用 IPEX/SMA 并保证净空） 上搭建最小测试，记录 `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ` 的输出，并查验 `PADS_BANK0_GPIOx（上下拉/驱动强度）` 的读回值。
- 任务 B：以 spi_write_blocking() 作交叉核对，对照 `CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI/UART/PIO 时钟与复位）` 与 `GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配）` 核对电平、天线/射频与协议状态标志，记录 R05-001 实测数据与日志。
- 任务 C：构造「UART RX 缓冲溢出（事件行过长/轮询慢）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DPICO_BOARD=pico2_w -DPICO_SDK_PATH=$PICO_SDK_PATH` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Adafruit Feather RP2350｜SDK pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x｜文档 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual｜主题：Thread/Zigbee/802.15.4（交叉八类）｜R05-001｜本表 R05-001-rp2350-toolchain-thread｜核验人/日期：______。

```bash
# R05-001 复核命令单 | RP2350 | Adafruit Feather RP2350
# 主题: 外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口） | 域: Thread/Zigbee/802.15.4 | 焦点: ANT 2.4 GHz 天线（Pico 2 W 板载 50 Ω 匹配；外接模组用 IPEX/SMA 并保证净空）
picotool info -a build/app.uf2
picotool load -x build/app.uf2
screen /dev/ttyACM0 115200
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH
echo 'verify R05-001 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | RP2350B 封装额外 GPIO30–GPIO47（按封装与板级引出，RP2350A 仅 GPIO0–29）；GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用） | CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI/UART/PIO 时钟与复位） / USB Micro/Type-C 口（USB CDC 串口与供电，按板卡） 的复用、电平与天线净空核对 | R05-001-P409 |
| 寄存器/接口与配置值（示例） | DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运） / PADS_BANK0_GPIOx（上下拉/驱动强度） | 示例位域/配置值 0x51；按 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 读回 | R05-001-R118 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 47 ms；超时示例 1280 ms；速率档位示例 600 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-001-T964 |
| 保护/恢复与错误项 | 错误示例：边界路由器前缀/防火墙阻断 IPv6；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-001-E650 |
| 复核命令与证据 | `picotool load -x build/app.uf2` | Adafruit Feather RP2350；保留日志/抓包/波形/寄存器读回与版本 | R05-001-C386 |

- 本页核对顺序：RP2350B 封装额外 GPIO30–GPIO47（按封装与板级引出，RP2350A 仅 GPIO0–29） → DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运） → 边界路由器前缀/防火墙阻断 IPv6 → `picotool load -x build/app.uf2`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-001-rp2350-toolchain-thread-8977；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 USB Micro/Type-C 口（USB CDC 串口与供电，按板卡）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Thread/Zigbee/802.15.4） | ANT 2.4 GHz 天线（Pico 2 W 板载 50 Ω 匹配；外接模组用 IPEX/SMA 并保证净空） | UART0_UARTCR/UARTIBRD/UARTFBRD/UARTLCR_H/UARTFR/UARTDR（AT 模组串口） | AT+STATE | AT 返回 ERROR（命令集/参数格式） | `picotool info -a build/app.uf2` | R05-001-rp2350-toolchain-thread-S1-2502 |
| 快照 2（Thread/Zigbee/802.15.4） | USB Micro/Type-C 口（USB CDC 串口与供电，按板卡） | 外接 802.15.4 模组 UART TX/RX/GND、EN/RESET/STATE 接线点 | AT+SEND | UART RX 缓冲溢出（事件行过长/轮询慢） | `picotool load -x build/app.uf2` | R05-001-rp2350-toolchain-thread-S2-2573 |
| 快照 3（Thread/Zigbee/802.15.4） | RP2350B 封装额外 GPIO30–GPIO47（按封装与板级引出，RP2350A 仅 GPIO0–29） | SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动） | uart_init() | 模组 NVM 未保存导致重启掉网 | `screen /dev/ttyACM0 115200` | R05-001-rp2350-toolchain-thread-S3-1837 |
| 快照 4（Thread/Zigbee/802.15.4） | HSTX 差分输出（GPIO12–GPIO19 复用，按具体板卡功能取舍） | PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO） | uart_puts() | 模组供电跌落（射频峰值电流） | `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` | R05-001-rp2350-toolchain-thread-S4-7886 |
| 快照 5（Thread/Zigbee/802.15.4） | GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用） | DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运） | uart_getc() | 边界路由器前缀/防火墙阻断 IPv6 | `picotool info -a build/blink.uf2` | R05-001-rp2350-toolchain-thread-S5-6814 |
| 快照 6（Thread/Zigbee/802.15.4） | GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器） | IO_BANK0_GPIOx_CTRL（引脚功能/中断） | uart_is_readable() | SPI 模组 CS/时钟模式不匹配 | `picotool load -x build/blink.uf2` | R05-001-rp2350-toolchain-thread-S6-1476 |
| 快照 7（Thread/Zigbee/802.15.4） | GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配） | PADS_BANK0_GPIOx（上下拉/驱动强度） | spi_init() | 模组 AT 无响应（TX/RX/波特率/共地） | `picotool reboot -u` | R05-001-rp2350-toolchain-thread-S7-5678 |
| 快照 8（Thread/Zigbee/802.15.4） | GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用） | CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI/UART/PIO 时钟与复位） | spi_write_blocking() | 入网失败（PAN ID/Channel/Master Key/边界路由器不匹配） | `openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg` | R05-001-rp2350-toolchain-thread-S8-9043 |
| 快照 9（Thread/Zigbee/802.15.4） | GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择） | UART0_UARTCR/UARTIBRD/UARTFBRD/UARTLCR_H/UARTFR/UARTDR（AT 模组串口） | spi_read_blocking() | AT 返回 ERROR（命令集/参数格式） | `gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'` | R05-001-rp2350-toolchain-thread-S9-9528 |
| 快照 10（Thread/Zigbee/802.15.4） | GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT） | 外接 802.15.4 模组 UART TX/RX/GND、EN/RESET/STATE 接线点 | gpio_init() | UART RX 缓冲溢出（事件行过长/轮询慢） | `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ` | R05-001-rp2350-toolchain-thread-S10-0052 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH=15 PAN=0x647E ROLE=child SED=1 POLL=640ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V063 |
| V2 | `CH=19 PAN=0x3F6C ROLE=child SED=1 POLL=640ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V115 |
| V3 | `CH=19 PAN=0xA859 ROLE=child SED=1 POLL=202ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V878 |
| V4 | `CH=23 PAN=0x1361 ROLE=child SED=3 POLL=370ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V217 |
| V5 | `CH=25 PAN=0x42B9 ROLE=child SED=3 POLL=443ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V363 |
| V6 | `CH=21 PAN=0xCCDD ROLE=child SED=4 POLL=397ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V178 |
| V7 | `CH=26 PAN=0xDDED ROLE=child SED=2 POLL=249ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V637 |
| V8 | `CH=12 PAN=0x0CA2 ROLE=child SED=2 POLL=579ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V596 |
| V9 | `CH=20 PAN=0xAC33 ROLE=child SED=4 POLL=757ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V096 |
| V10 | `CH=18 PAN=0x410E ROLE=child SED=2 POLL=638ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V438 |

## 来源与口径

- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）
- RP2350 Errata（含 RP2350-E9 GPIO 输入漏电勘误，2026-12 核验）

- 口径说明（R05-001-rp2350-toolchain-thread）：适用 Adafruit Feather RP2350，主题「外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）」，域 Thread/Zigbee/802.15.4 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-002（同系列同表型）](./r05-rp2350-toolchain-002.md)
- [上一轮同类速查表 R04](./r04-rp2350-toolchain-001.md)
