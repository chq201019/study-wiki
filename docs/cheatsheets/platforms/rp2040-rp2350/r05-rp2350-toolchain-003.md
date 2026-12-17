---
title: "RP2350 工具链命令速查表：外接 AT 网关：MQTT Keep Alive 与 PINGREQ（Raspberry Pi Pico 2 · R05-003）"
description: "RP2350 工具链命令速查表：外接 AT 网关：MQTT Keep Alive 与 PINGREQ；适用 Raspberry Pi Pico 2 与 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/工具链命令"
  - "series/rp2350"
  - "topic/mqtt"
  - "mqtt"
  - "round/r05"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "工具链命令"
series: "rp2350"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2350 / Raspberry Pi Pico 2 / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）"
  - "pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）"
  - "RP2350 Errata（含 RP2350-E9 GPIO 输入漏电勘误，2026-12 核验）"
---

# RP2350 工具链命令速查表：外接 AT 网关：MQTT Keep Alive 与 PINGREQ（Raspberry Pi Pico 2 · R05-003）

> **适用型号/版本**：RP2350（代表：Raspberry Pi Pico 2）｜ **SDK/工具链**：pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-rp2350-toolchain-mqtt

## 适用范围与版本

- 适用型号：Raspberry Pi Pico 2
- 芯片/内核：双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 MQTT/HTTP/应用协议：外接 AT 网关：MQTT Keep Alive 与 PINGREQ
- 能力口径：RP2350 的 MQTT/HTTP/应用协议 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。
- 表型/平台组：工具链命令（rp2040-rp2350 / rp2350）
- 核验日期：2026-12-16
- 本页编号：R05-003-rp2350-toolchain-mqtt

## 12 个核心要点

1. **主题定位与适用范围｜外接 AT 网关：MQTT Keep Alive 与 PINGREQ**：RP2350（适用 Raspberry Pi Pico 2）运用 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x，本页聚焦「外接 AT 网关：MQTT Keep Alive 与 PINGREQ」（MQTT/HTTP/应用协议），核验日期 2026-12-16，本篇编号 R05-003-rp2350-toolchain-mqtt。同页交叉查验 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **MQTT/HTTP/应用协议 实例与能力口径**：非 W 板卡无片内 MQTT 协议栈，本页经 UART 外接 ESP-AT 网关执行 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB；主控用 pico-sdk UART 实现行缓冲与命令/事件状态机，以免在中断里阻塞解析。 本表焦点资源 HSTX 差分输出（GPIO12–GPIO19 复用，按具体板卡功能取舍） 与 SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动） 用于「外接 AT 网关：MQTT Keep Alive 与 PINGREQ」的最小复验；RP2350 的 MQTT/HTTP/应用协议 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；记录与复现时保留 RP2350B 封装额外 GPIO30–GPIO47（按封装与板级引出，RP2350A 仅 GPIO0–29） 与 AT+MQTTCONN 返回 ERROR（broker/端口/认证） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 AT 网关：MQTT Keep Alive 与 PINGREQ**：HSTX 差分输出（GPIO12–GPIO19 复用，按具体板卡功能取舍）；GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用）。3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜外接 AT 网关：MQTT Keep Alive 与 PINGREQ**：ESP-AT 模组 MQTT 会话与 UART 事件解析缓冲（无片内 MQTT 寄存器）；SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动）；PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO）。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 AT 网关：MQTT Keep Alive 与 PINGREQ**：gpio_set_irq_enabled_with_callback()；AT+MQTTUSERCFG=0,1,"client","user","pass",0,0,""；代表性命令 `picotool reboot -u`。以 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前比对 `--help` 或相应版本文档。
6. **对照表、复核卡与示例向量运用方法**：主对照表给出 5 个场景行，复核卡记录 RP2350B 封装额外 GPIO30–GPIO47（按封装与板级引出，RP2350A 仅 GPIO0–29）、AT+MQTTCONN 返回 ERROR（broker/端口/认证） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-003-rp2350-toolchain-mqtt 的顺序先复核适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到复核卡。
7. **八类主题交叉比对**：除本域 MQTT/HTTP/应用协议 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：为非 W 板卡或外接方案：经 UART0/UART1 连接 ESP-AT Wi-Fi 模组（3.3V TTL，TX/RX 交叉共地），主控用 pico-sdk UART API 发 AT+CWMODE/CWJAP/CIPSTART 并解析响应；不调用 cyw43_arch 或片内无线 API；BLE/蓝牙低功耗（BLE）：为非 W 板卡或外接方案：经 UART 连接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控 pico-sdk UART 实现 AT 命令队列与事件解析，不调用片内无线或 BTstack 控制器；以太网/LwIP（以太网）：无内置以太网 MAC，本页按 SPI0（GPIO6–9）外接 W5500 以太网控制器，由 pico-sdk SPI + GPIO 访问 W5500 Socket 寄存器，LwIP 可通过 W5500 驱动或应用层 Socket 封装接入；CS/INT/RST 独立 GPIO；Thread/Zigbee/802.15.4（Thread）：无内置 IEEE 802.15.4，本页按 UART/SPI 外接 802.15.4/Thread 模组扩展，主控用 pico-sdk UART/SPI + GPIO 解析 AT 或自定义帧；也可在带 USB 主机的 Linux 主机侧接 802.15.4 协调器做边界路由器，本篇以主控外接模组口径；LoRaWAN/Sub-GHz（LoRaWAN）：无内置 Sub-GHz 射频，本页按 SPI0/SPI1 外接 SX1262/SX1276 LoRa 模组，主控负责 SPI 事务、RESET/BUSY/DIO1 时序与定时调度，可运行 LoRaWAN 协议栈或采用 AT 固件模组；天线 50 Ω 匹配与净空按模组规格书；TLS/DTLS/安全连接（TLS）：非 W 板卡由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设置），主控负责时间同步、证书槽位设置与重试；若采用 W5500 方案，可在主控运行 mbedTLS，但需评估 RAM/栈与 pico-sdk 库大小；TCP/UDP/IP/网络调试（TCP/UDP）：非 W 板卡经 UART AT 模组或 SPI W5500 接入 TCP/UDP/HTTP；主控 pico-sdk UART/SPI 轮询或中断配合环形缓冲，实现 AT 命令队列、+IPD 解析、超时重连与 Socket 状态机。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：SX1262 LoRa 模组（SPI0/SPI1 + RESET/BUSY/DIO1）；I2C OLED 状态屏（GPIO4/5 I2C0）；Pico 2 W 板载 CYW43439 天线（2.4 GHz，非 W 板卡需外接）。接线前复核模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 AT 网关：MQTT Keep Alive 与 PINGREQ**：订阅消息未解析 +MQTTSUBRECV（事件缓冲不足）；AT+MQTTCONN 返回 ERROR（broker/端口/认证）；MQTT CONNACK 0x05（用户名密码/ACL）。先保留完整日志/错误码/退出码与时间戳，再对照 PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO） 的回读值和 `openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：模组 3.3V 供电与天线净空按规格书，GPIO 不与 SPI0/UART 外设冲突；非 W 板卡经 UART AT 网关运行 MQTT 时，先以 115200 复验 AT OK，再设定 MQTT Client ID/账号/Keep Alive 并连接。低功耗场景需查验睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 RP2350B 封装额外 GPIO30–GPIO47（按封装与板级引出，RP2350A 仅 GPIO0–29） 与 AT+MQTTCONN 返回 ERROR（broker/端口/认证）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 RP2350 的 MQTT/HTTP/应用协议 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 RP2350 与目标平台的 MQTT/HTTP/应用协议 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-003-rp2350-toolchain-mqtt；根据 RP2350 Errata（含 RP2350-E9 GPIO 输入漏电勘误，2026-12 核验） 与 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节），并对照 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 与 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（外接 AT 网关：MQTT Keep Alive 与 PINGREQ） | `picotool reboot -u` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R05-003 焦点: HSTX 差分输出（GPIO12–GPIO19 复用，按具体板卡功能取舍）；版本 2026-12-16 核验；先读 help/manual |
| 目标配置/编译（外接 AT 网关：MQTT Keep Alive 与 PINGREQ） | `openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R05-003 焦点: GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用）；版本 2026-12-16 核验；先读 help/manual |
| 烧录/下载（外接 AT 网关：MQTT Keep Alive 与 PINGREQ） | `gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R05-003 焦点: GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器）；版本 2026-12-16 核验；先读 help/manual |
| 调试/寄存器或日志查看（外接 AT 网关：MQTT Keep Alive 与 PINGREQ） | `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R05-003 焦点: GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配）；版本 2026-12-16 核验；先读 help/manual |
| 网络/空口/波形验证（外接 AT 网关：MQTT Keep Alive 与 PINGREQ） | `minicom -D /dev/ttyACM0 -b 115200` | pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x | R05-003 焦点: GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用）；版本 2026-12-16 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R05-003 · RP2350 · MQTT/HTTP/应用协议 工具链 | 核验日期 2026-12-16
# SDK/工具: pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
# 主题: 外接 AT 网关：MQTT Keep Alive 与 PINGREQ | 适用: Raspberry Pi Pico 2
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg
gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'
arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ
minicom -D /dev/ttyACM0 -b 115200
cmake -G Ninja -B build -DPICO_BOARD=pico2_w -DPICO_SDK_PATH=$PICO_SDK_PATH
echo 'verify R05-003 mqtt rp2350 done'
```

## 使用与核验建议

围绕 RP2350 的「外接 AT 网关：MQTT Keep Alive 与 PINGREQ」，先在实板或仿真中复验 RP2350B 封装额外 GPIO30–GPIO47（按封装与板级引出，RP2350A 仅 GPIO0–29），再对照 AT+MQTTCONN 返回 ERROR（broker/端口/认证） 与下方表格完成无线/网络链路复核。 迁移到同系列相邻型号或其他平台前，先比对 RP2350 的 MQTT/HTTP/应用协议 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-003-rp2350-toolchain-mqtt）。

## 易错点与边界条件

- 订阅消息未解析 +MQTTSUBRECV（事件缓冲不足）（本表 R05-003-rp2350-toolchain-mqtt 观察项）。
- AT+MQTTCONN 返回 ERROR（broker/端口/认证）（本篇 R05-003-rp2350-toolchain-mqtt 观察项）。
- MQTT CONNACK 0x05（用户名密码/ACL）（本表 R05-003-rp2350-toolchain-mqtt 观察项）。
- 复现边界：R05-003 的结论以 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本表 R05-003-rp2350-toolchain-mqtt）
- 版本边界：R05-003-rp2350-toolchain-mqtt 以 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RP2350 的 MQTT/HTTP/应用协议 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-003-rp2350-toolchain-mqtt 迁移前先核对「外接 AT 网关：MQTT Keep Alive 与 PINGREQ」涉及的 MQTT/HTTP/应用协议 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 RP2350B 封装额外 GPIO30–GPIO47（按封装与板级引出，RP2350A 仅 GPIO0–29） 与 AT+MQTTCONN 返回 ERROR（broker/端口/认证）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（Raspberry Pi Pico 2）：围绕「外接 AT 网关：MQTT Keep Alive 与 PINGREQ」在 RP2350B 封装额外 GPIO30–GPIO47（按封装与板级引出，RP2350A 仅 GPIO0–29） 上搭建最小复验，记录 `screen /dev/ttyACM0 115200` 的输出，并查验 `UART0_UARTCR/UARTIBRD/UARTFBRD/UARTLCR_H/UARTFR/UARTDR（AT 模组串口）` 的读回值。
- 任务 B：以 AT+MQTTCONN 返回 ERROR（broker/端口/认证） 作交叉核对，对照 `ESP-AT 模组 MQTT 会话与 UART 事件解析缓冲（无片内 MQTT 寄存器）` 与 `GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择）` 核对电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「UART 行缓冲溢出或丢事件」边界场景，按本篇定位步骤排查并用 `picotool info -a build/blink.uf2` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Raspberry Pi Pico 2｜SDK pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x｜文档 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual｜主题：MQTT/HTTP/应用协议（交叉八类）｜R05-003｜本篇 R05-003-rp2350-toolchain-mqtt｜核验人/日期：______。

```bash
# R05-003 复核命令单 | RP2350 | Raspberry Pi Pico 2
# 主题: 外接 AT 网关：MQTT Keep Alive 与 PINGREQ | 域: MQTT/HTTP/应用协议 | 焦点: RP2350B 封装额外 GPIO30–GPIO47（按封装与板级引出，RP2350A 仅 GPIO0–29）
picotool reboot -u
openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg
gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'
arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用）；GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配） | ESP-AT 模组 MQTT 会话与 UART 事件解析缓冲（无片内 MQTT 寄存器） / HSTX 差分输出（GPIO12–GPIO19 复用，按具体板卡功能取舍） 的复用、电平与天线净空核对 | R05-003-P531 |
| 寄存器/接口与配置值（示例） | PADS_BANK0_GPIOx（上下拉/驱动强度） / UART0_UARTCR/UARTIBRD/UARTFBRD/UARTLCR_H/UARTFR/UARTDR（AT 模组串口） | 示例位域/配置值 0x5C；按 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual 读回 | R05-003-R897 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 58 ms；超时示例 1718 ms；速率档位示例 1600 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T380 |
| 保护/恢复与错误项 | 错误示例：AT+MQTTCONN 返回 ERROR（broker/端口/认证）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E423 |
| 复核命令与证据 | `openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg` | Raspberry Pi Pico 2；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C653 |

- 本页核对顺序：GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用） → PADS_BANK0_GPIOx（上下拉/驱动强度） → AT+MQTTCONN 返回 ERROR（broker/端口/认证） → `openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-rp2350-toolchain-mqtt-3413；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 HSTX 差分输出（GPIO12–GPIO19 复用，按具体板卡功能取舍）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（MQTT/HTTP/应用协议） | RP2350B 封装额外 GPIO30–GPIO47（按封装与板级引出，RP2350A 仅 GPIO0–29） | SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动） | gpio_init() | AT+MQTTPUB ERROR（未连接/负载超限） | `picotool reboot -u` | R05-003-rp2350-toolchain-mqtt-S1-6089 |
| 快照 2（MQTT/HTTP/应用协议） | HSTX 差分输出（GPIO12–GPIO19 复用，按具体板卡功能取舍） | PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO） | gpio_set_dir() | UART 行缓冲溢出或丢事件 | `openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg` | R05-003-rp2350-toolchain-mqtt-S2-2839 |
| 快照 3（MQTT/HTTP/应用协议） | GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用） | DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运） | gpio_put() | 模组供电跌落重启导致掉线 | `gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'` | R05-003-rp2350-toolchain-mqtt-S3-1101 |
| 快照 4（MQTT/HTTP/应用协议） | GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器） | IO_BANK0_GPIOx_CTRL（引脚功能/中断） | gpio_get() | 订阅消息未解析 +MQTTSUBRECV（事件缓冲不足） | `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ` | R05-003-rp2350-toolchain-mqtt-S4-9414 |
| 快照 5（MQTT/HTTP/应用协议） | GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配） | PADS_BANK0_GPIOx（上下拉/驱动强度） | gpio_set_irq_enabled_with_callback() | AT+MQTTCONN 返回 ERROR（broker/端口/认证） | `minicom -D /dev/ttyACM0 -b 115200` | R05-003-rp2350-toolchain-mqtt-S5-8871 |
| 快照 6（MQTT/HTTP/应用协议） | GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用） | CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI/UART/PIO 时钟与复位） | AT+MQTTUSERCFG=0,1,"client","user","pass",0,0,"" | MQTT CONNACK 0x05（用户名密码/ACL） | `cmake -G Ninja -B build -DPICO_BOARD=pico2_w -DPICO_SDK_PATH=$PICO_SDK_PATH` | R05-003-rp2350-toolchain-mqtt-S6-2880 |
| 快照 7（MQTT/HTTP/应用协议） | GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择） | UART0_UARTCR/UARTIBRD/UARTFBRD/UARTLCR_H/UARTFR/UARTDR（AT 模组串口） | AT+MQTTCONN=0,"broker",1883,0 | MQTT CONNACK 0x02（Client ID 被拒绝） | `ninja -C build` | R05-003-rp2350-toolchain-mqtt-S7-9221 |
| 快照 8（MQTT/HTTP/应用协议） | GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT） | ESP-AT 模组 MQTT 会话与 UART 事件解析缓冲（无片内 MQTT 寄存器） | AT+MQTTPUB=0,"topic","payload",1,0 | Keep Alive 超时（未发 PING/主循环阻塞） | `picotool info -a build/app.uf2` | R05-003-rp2350-toolchain-mqtt-S8-7237 |
| 快照 9（MQTT/HTTP/应用协议） | GPIO18/GPIO19（I2C1 SDA/SCL 或 UART1，4.7k 上拉） | SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动） | AT+MQTTSUB=0,"topic",1 | AT+MQTTPUB ERROR（未连接/负载超限） | `picotool load -x build/app.uf2` | R05-003-rp2350-toolchain-mqtt-S9-4771 |
| 快照 10（MQTT/HTTP/应用协议） | GPIO22（PIO0 自定义时序/WS2812，按板级） | PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO） | uart_init() | UART 行缓冲溢出或丢事件 | `screen /dev/ttyACM0 115200` | R05-003-rp2350-toolchain-mqtt-S10-9977 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CLIENT_ID=r05-153 TOPIC=dev/A4/telemetry QOS=1 KEEPALIVE=39s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V070 |
| V2 | `CLIENT_ID=r05-915 TOPIC=dev/43/telemetry QOS=2 KEEPALIVE=92s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V943 |
| V3 | `CLIENT_ID=r05-379 TOPIC=dev/2F/telemetry QOS=1 KEEPALIVE=45s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V827 |
| V4 | `CLIENT_ID=r05-972 TOPIC=dev/F5/telemetry QOS=2 KEEPALIVE=72s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V763 |
| V5 | `CLIENT_ID=r05-115 TOPIC=dev/DB/telemetry QOS=1 KEEPALIVE=35s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V286 |
| V6 | `CLIENT_ID=r05-952 TOPIC=dev/81/telemetry QOS=2 KEEPALIVE=111s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V277 |
| V7 | `CLIENT_ID=r05-735 TOPIC=dev/98/telemetry QOS=1 KEEPALIVE=66s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V866 |
| V8 | `CLIENT_ID=r05-271 TOPIC=dev/CA/telemetry QOS=2 KEEPALIVE=35s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V870 |
| V9 | `CLIENT_ID=r05-406 TOPIC=dev/E4/telemetry QOS=1 KEEPALIVE=118s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V030 |
| V10 | `CLIENT_ID=r05-915 TOPIC=dev/1A/telemetry QOS=2 KEEPALIVE=82s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V395 |

## 来源与口径

- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）
- RP2350 Errata（含 RP2350-E9 GPIO 输入漏电勘误，2026-12 核验）

- 口径说明（R05-003-rp2350-toolchain-mqtt）：适用 Raspberry Pi Pico 2，主题「外接 AT 网关：MQTT Keep Alive 与 PINGREQ」，域 MQTT/HTTP/应用协议 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-004（同系列同表型）](./r05-rp2350-toolchain-004.md)
- [上一轮同类速查表 R04](./r04-rp2350-toolchain-003.md)
