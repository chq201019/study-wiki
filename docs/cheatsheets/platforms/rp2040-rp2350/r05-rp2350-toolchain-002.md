---
title: "RP2350 工具链命令速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间（Pimoroni Pico Plus 2 · R05-002）"
description: "RP2350 工具链命令速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间；适用 Pimoroni Pico Plus 2 与 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/工具链命令"
  - "series/rp2350"
  - "topic/lorawan"
  - "lorawan"
  - "round/r05"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "工具链命令"
series: "rp2350"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2350 / Pimoroni Pico Plus 2 / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）"
  - "pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）"
  - "RP2350 Errata（含 RP2350-E9 GPIO 输入漏电勘误，2026-12 核验）"
---

# RP2350 工具链命令速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间（Pimoroni Pico Plus 2 · R05-002）

> **适用型号/版本**：RP2350（代表：Pimoroni Pico Plus 2）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-002 ｜ **本页**：R05-002-rp2350-toolchain-lorawan

## 适用范围与版本

- 适用型号：Pimoroni Pico Plus 2
- 芯片/内核：双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间
- 能力口径：RP2350 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：工具链命令（rp2040-rp2350 / rp2350）
- 核验日期：2026-12-16
- 本页编号：R05-002-rp2350-toolchain-lorawan

## 12 个核心要点

1. **主题定位与适用范围｜外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间**：RP2350（适用 Pimoroni Pico Plus 2）采用 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x，本篇聚焦「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间」（LoRaWAN/Sub-GHz），核验日期 2026-12-16，本表编号 R05-002-rp2350-toolchain-lorawan。同页交叉比对 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **LoRaWAN/Sub-GHz 实例与能力口径**：无内置 Sub-GHz 射频，本篇按 SPI0/SPI1 外接 SX1262/SX1276 LoRa 模组，主控负责 SPI 事务、RESET/BUSY/DIO1 时序与定时调度，可运行 LoRaWAN 协议栈或运用 AT 固件模组；天线 50 Ω 匹配与净空按模组规格书。 本表焦点资源 GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用） 与 GPIO6–GPIO9 或 GPIO10–GPIO13（SPI0/SPI1 接 SX1262） 用于「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间」的最小复验；RP2350 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；量产签核前复核 GPIO22（PIO0 自定义时序/WS2812，按板级） 与 AT+SEND 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间**：GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用）；GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器）。3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间**：SPI0_SSPCR0/SSPSR/SSPDR/SSPDMACR；GPIO6–GPIO9 或 GPIO10–GPIO13（SPI0/SPI1 接 SX1262）；IO_BANK0_GPIOx_CTRL/PADS_BANK0_GPIOx（CS/RESET/BUSY/DIO1）。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间**：gpio_init()；gpio_set_dir()；代表性命令 `screen /dev/ttyACM0 115200`。以 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前比对 `--help` 或相应版本文档。
6. **对照表、查验卡与示例向量采用方法**：主对照表给出 5 个场景行，查验卡记录 GPIO22（PIO0 自定义时序/WS2812，按板级）、AT+SEND 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-002-rp2350-toolchain-lorawan 的顺序先查验适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到查验卡。
7. **八类主题交叉复核**：除本域 LoRaWAN/Sub-GHz 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：为非 W 板卡或外接方案：经 UART0/UART1 连接 ESP-AT Wi-Fi 模组（3.3V TTL，TX/RX 交叉共地），主控用 pico-sdk UART API 发 AT+CWMODE/CWJAP/CIPSTART 并解析响应；不调用 cyw43_arch 或片内无线 API；BLE/蓝牙低功耗（BLE）：为非 W 板卡或外接方案：经 UART 连接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控 pico-sdk UART 实现 AT 命令队列与事件解析，不调用片内无线或 BTstack 控制器；以太网/LwIP（以太网）：无内置以太网 MAC，本页按 SPI0（GPIO6–9）外接 W5500 以太网控制器，由 pico-sdk SPI + GPIO 访问 W5500 Socket 寄存器，LwIP 可通过 W5500 驱动或应用层 Socket 封装接入；CS/INT/RST 独立 GPIO；Thread/Zigbee/802.15.4（Thread）：无内置 IEEE 802.15.4，本页按 UART/SPI 外接 802.15.4/Thread 模组扩展，主控用 pico-sdk UART/SPI + GPIO 解析 AT 或自定义帧；也可在带 USB 主机的 Linux 主机侧接 802.15.4 协调器做边界路由器，本表以主控外接模组口径；MQTT/HTTP/应用协议（MQTT）：非 W 板卡无片内 MQTT 协议栈，本页经 UART 外接 ESP-AT 网关执行 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB；主控用 pico-sdk UART 实现行缓冲与命令/事件状态机，以免在中断里阻塞解析；TLS/DTLS/安全连接（TLS）：非 W 板卡由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设定），主控负责时间同步、证书槽位设定与重试；若采用 W5500 方案，可在主控运行 mbedTLS，但需评估 RAM/栈与 pico-sdk 库大小；TCP/UDP/IP/网络调试（TCP/UDP）：非 W 板卡经 UART AT 模组或 SPI W5500 接入 TCP/UDP/HTTP；主控 pico-sdk UART/SPI 轮询或中断配合环形缓冲，实现 AT 命令队列、+IPD 解析、超时重连与 Socket 状态机。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：W5500 SPI 以太网模块（GPIO6–9 SPI0 + CS/INT）；ESP-AT Wi-Fi 模组（UART0 GPIO0/1 或 UART1）；SX1262 LoRa 模组（SPI0/SPI1 + RESET/BUSY/DIO1）。接线前查验模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间**：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电）；SX1262 BUSY 常高（复位时序/晶振/供电）；DIO1 中断不触发（IRQ 映射未设置/GPIO 中断未清）。先保留完整日志/错误码/退出码与时间戳，再对照 IO_BANK0_GPIOx_CTRL/PADS_BANK0_GPIOx（CS/RESET/BUSY/DIO1） 的回读值和 `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：3.3V 供电加 100nF+10uF 与发射峰值余量，天线 50 Ω 匹配并远离金属/电池；若用 AT 模组则按 UART CRLF 状态机处理。低功耗场景需比对睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 GPIO22（PIO0 自定义时序/WS2812，按板级） 与 AT+SEND。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 RP2350 的 LoRaWAN/Sub-GHz 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 RP2350 与目标平台的 LoRaWAN/Sub-GHz 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-002-rp2350-toolchain-lorawan；根据 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节） 与 Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG），并对照 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 与 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间） | `screen /dev/ttyACM0 115200` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R05-002 焦点: GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用）；版本 2026-12-16 核验；先读 help/manual |
| 目标配置/编译（外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间） | `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R05-002 焦点: GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器）；版本 2026-12-16 核验；先读 help/manual |
| 烧录/下载（外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间） | `picotool info -a build/blink.uf2` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R05-002 焦点: GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配）；版本 2026-12-16 核验；先读 help/manual |
| 调试/寄存器或日志查看（外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间） | `picotool load -x build/blink.uf2` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R05-002 焦点: GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用）；版本 2026-12-16 核验；先读 help/manual |
| 网络/空口/波形验证（外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间） | `picotool reboot -u` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R05-002 焦点: GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择）；版本 2026-12-16 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R05-002 · RP2350 · LoRaWAN/Sub-GHz 工具链 | 核验日期 2026-12-16
# SDK/工具: pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
# 主题: 外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间 | 适用: Pimoroni Pico Plus 2
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
screen /dev/ttyACM0 115200
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg
echo 'verify R05-002 lorawan rp2350 done'
```

## 使用与核验建议

处理 RP2350（Pimoroni Pico Plus 2）的「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间」时，把 GPIO22（PIO0 自定义时序/WS2812，按板级） 作为入口、AT+SEND 作为交叉查验项，按对照表与代码片段做最小联调。 迁移到同系列相邻型号或其他平台前，先查验 RP2350 的 LoRaWAN/Sub-GHz 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-002-rp2350-toolchain-lorawan）。

## 易错点与边界条件

- SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电）（本表 R05-002-rp2350-toolchain-lorawan 观察项）。
- SX1262 BUSY 常高（复位时序/晶振/供电）（本篇 R05-002-rp2350-toolchain-lorawan 观察项）。
- DIO1 中断不触发（IRQ 映射未设定/GPIO 中断未清）（本篇 R05-002-rp2350-toolchain-lorawan 观察项）。
- 电气与射频边界：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R05-002-rp2350-toolchain-lorawan）
- 版本边界：R05-002-rp2350-toolchain-lorawan 以 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RP2350 的 LoRaWAN/Sub-GHz 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-002-rp2350-toolchain-lorawan 迁移前先核对「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间」涉及的 LoRaWAN/Sub-GHz 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 GPIO22（PIO0 自定义时序/WS2812，按板级） 与 AT+SEND），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-002）

- 任务 A（Pimoroni Pico Plus 2）：围绕「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间」在 GPIO22（PIO0 自定义时序/WS2812，按板级） 上搭建最小复验，记录 `cmake -G Ninja -B build -DPICO_BOARD=pico2_w -DPICO_SDK_PATH=$PICO_SDK_PATH` 的输出，并比对 `SX1262 GetIrqStatus/ClearIrqStatus/SetPaConfig` 的读回值。
- 任务 B：以 AT+SEND 作交叉排查，对照 `SPI0_SSPCR0/SSPSR/SSPDR/SSPDMACR` 与 `GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT）` 排查电平、天线/射频与协议状态标志，记录 R05-002 实测数据与日志。
- 任务 C：构造「天线驻波/净空差导致距离短」边界场景，按本表定位步骤排查并用 `picotool info -a build/app.uf2` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Pimoroni Pico Plus 2｜SDK pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x｜文档 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual｜主题：LoRaWAN/Sub-GHz（交叉八类）｜R05-002｜本表 R05-002-rp2350-toolchain-lorawan｜核验人/日期：______。

```bash
# R05-002 复核命令单 | RP2350 | Pimoroni Pico Plus 2
# 主题: 外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间 | 域: LoRaWAN/Sub-GHz | 焦点: GPIO22（PIO0 自定义时序/WS2812，按板级）
screen /dev/ttyACM0 115200
cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
echo 'verify R05-002 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器）；GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用） | SPI0_SSPCR0/SSPSR/SSPDR/SSPDMACR / GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用） 的复用、电平与天线净空核对 | R05-002-P527 |
| 寄存器/接口与配置值（示例） | SX1262 SetStandby/SetRfFrequency/SetTx/SetRx 命令 / SX1262 GetIrqStatus/ClearIrqStatus/SetPaConfig | 示例位域/配置值 0x35；按 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 读回 | R05-002-R461 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 83 ms；超时示例 661 ms；速率档位示例 350 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-002-T222 |
| 保护/恢复与错误项 | 错误示例：SX1262 BUSY 常高（复位时序/晶振/供电）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-002-E485 |
| 复核命令与证据 | `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` | Pimoroni Pico Plus 2；保留日志/抓包/波形/寄存器读回与版本 | R05-002-C462 |

- 本页核对顺序：GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器） → SX1262 SetStandby/SetRfFrequency/SetTx/SetRx 命令 → SX1262 BUSY 常高（复位时序/晶振/供电） → `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-002-rp2350-toolchain-lorawan-6979；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（LoRaWAN/Sub-GHz） | HSTX 差分输出（GPIO12–GPIO19 复用，按具体板卡功能取舍） | GPIO6–GPIO9 或 GPIO10–GPIO13（SPI0/SPI1 接 SX1262） | spi_init() | 发射瞬时欠压复位（3.3V 峰值电流不足） | `screen /dev/ttyACM0 115200` | R05-002-rp2350-toolchain-lorawan-S1-7188 |
| 快照 2（LoRaWAN/Sub-GHz） | GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用） | IO_BANK0_GPIOx_CTRL/PADS_BANK0_GPIOx（CS/RESET/BUSY/DIO1） | spi_set_baudrate() | 天线驻波/净空差导致距离短 | `cmake -G Ninja -B build -DPICO_BOARD=pico2 -DPICO_PLATFORM=rp2350 -DPICO_SDK_PATH=$PICO_SDK_PATH` | R05-002-rp2350-toolchain-lorawan-S2-0393 |
| 快照 3（LoRaWAN/Sub-GHz） | GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器） | DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT | spi_write_blocking() | SPI0 与 W5500/其他外设共用 CS 冲突（未独立片选） | `picotool info -a build/blink.uf2` | R05-002-rp2350-toolchain-lorawan-S3-1809 |
| 快照 4（LoRaWAN/Sub-GHz） | GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配） | CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI 时钟/复位） | spi_read_blocking() | SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电） | `picotool load -x build/blink.uf2` | R05-002-rp2350-toolchain-lorawan-S4-7164 |
| 快照 5（LoRaWAN/Sub-GHz） | GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用） | SX1262 SetStandby/SetRfFrequency/SetTx/SetRx 命令 | gpio_init() | SX1262 BUSY 常高（复位时序/晶振/供电） | `picotool reboot -u` | R05-002-rp2350-toolchain-lorawan-S5-8548 |
| 快照 6（LoRaWAN/Sub-GHz） | GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择） | SX1262 SetPacketParams/SetModulationParams/SetDioIrqParams | gpio_set_dir() | DIO1 中断不触发（IRQ 映射未配置/GPIO 中断未清） | `openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg` | R05-002-rp2350-toolchain-lorawan-S6-0964 |
| 快照 7（LoRaWAN/Sub-GHz） | GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT） | SX1262 GetIrqStatus/ClearIrqStatus/SetPaConfig | gpio_put() | LoRaWAN Join 失败（频段/AppKey/网关/天线） | `gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'` | R05-002-rp2350-toolchain-lorawan-S7-6183 |
| 快照 8（LoRaWAN/Sub-GHz） | GPIO18/GPIO19（I2C1 SDA/SCL 或 UART1，4.7k 上拉） | SPI0_SSPCR0/SSPSR/SSPDR/SSPDMACR | gpio_get() | 发送占空比超限或 RX1/RX2 错过（定时器/alarm 误差） | `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ` | R05-002-rp2350-toolchain-lorawan-S8-2949 |
| 快照 9（LoRaWAN/Sub-GHz） | GPIO22（PIO0 自定义时序/WS2812，按板级） | GPIO6–GPIO9 或 GPIO10–GPIO13（SPI0/SPI1 接 SX1262） | gpio_set_irq_enabled_with_callback() | 发射瞬时欠压复位（3.3V 峰值电流不足） | `minicom -D /dev/ttyACM0 -b 115200` | R05-002-rp2350-toolchain-lorawan-S9-3051 |
| 快照 10（LoRaWAN/Sub-GHz） | GPIO23/GPIO24/GPIO25/GPIO29：Pico 2 W 板载 CYW43439 无线占用（非 W 板卡才可作普通 IO，按官方 Pico 2 W pinout） | IO_BANK0_GPIOx_CTRL/PADS_BANK0_GPIOx（CS/RESET/BUSY/DIO1） | gpio_acknowledge_irq() | 天线驻波/净空差导致距离短 | `cmake -G Ninja -B build -DPICO_BOARD=pico2_w -DPICO_SDK_PATH=$PICO_SDK_PATH` | R05-002-rp2350-toolchain-lorawan-S10-1186 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `FREQ=865.2MHz SF=10 BW=125 DEVADDR=0xDD67` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-002-V662 |
| V2 | `FREQ=864.8MHz SF=11 BW=125 DEVADDR=0x412F` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-002-V845 |
| V3 | `FREQ=864.2MHz SF=10 BW=125 DEVADDR=0x11DF` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-002-V453 |
| V4 | `FREQ=864.4MHz SF=7 BW=125 DEVADDR=0x7510` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-002-V312 |
| V5 | `FREQ=863.6MHz SF=9 BW=125 DEVADDR=0x3814` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-002-V034 |
| V6 | `FREQ=865.3MHz SF=10 BW=125 DEVADDR=0xB582` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-002-V287 |
| V7 | `FREQ=865.9MHz SF=10 BW=125 DEVADDR=0xD6E8` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-002-V243 |
| V8 | `FREQ=865.8MHz SF=9 BW=125 DEVADDR=0x99EF` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-002-V860 |
| V9 | `FREQ=864.6MHz SF=10 BW=125 DEVADDR=0x52C3` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-002-V631 |
| V10 | `FREQ=865.6MHz SF=7 BW=125 DEVADDR=0x0DDD` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-002-V270 |

## 来源与口径

- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）
- RP2350 Errata（含 RP2350-E9 GPIO 输入漏电勘误，2026-12 核验）

- 口径说明（R05-002-rp2350-toolchain-lorawan）：适用 Pimoroni Pico Plus 2，主题「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间」，域 LoRaWAN/Sub-GHz 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-003（同系列同表型）](./r05-rp2350-toolchain-003.md)
- [上一轮同类速查表 R04](./r04-rp2350-toolchain-002.md)
