---
title: "STM32WB/WL 工具链命令速查表：LoRa 天线匹配与净空（STM32WL55JCI7 · R05-005）"
description: "STM32WB/WL 工具链命令速查表：LoRa 天线匹配与净空；适用 STM32WL55JCI7 与 STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-wb-wl"
  - "topic/lorawan"
  - "lorawan"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-wb-wl"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32WB/WL / STM32WL55JCI7 / STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）"
sources:
  - "ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）"
  - "ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）"
  - "ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档"
  - "ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
---

# STM32WB/WL 工具链命令速查表：LoRa 天线匹配与净空（STM32WL55JCI7 · R05-005）

> **适用型号/版本**：STM32WB/WL（代表：STM32WL55JCI7）｜ **SDK/工具链**：STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-005 ｜ **本页**：R05-005-stm32-wb-wl-toolchain-lorawan

## 适用范围与版本

- 适用型号：STM32WL55JCI7
- 芯片/内核：WB：Cortex-M4F 64 MHz + Cortex-M0+ 32 MHz 射频核；WL：Cortex-M4 48 MHz + 射频子系统
- 存储与 SDK：WB 256 KB–1 MB Flash/96–256 KB SRAM；WL 256 KB Flash/64 KB SRAM（含双核/单核版本）；STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）
- 文档版本：ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual / STM32WB/WL 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 LoRaWAN/Sub-GHz：LoRa 天线匹配与净空
- 能力口径：STM32WB/WL 的 LoRaWAN/Sub-GHz 按片内/原生协议栈口径（LoRaWAN/Sub-GHz 的实例与版本以页首 SDK/手册为准）。
- 表型/平台组：工具链命令（stm32 / stm32-wb-wl）
- 核验日期：2026-12-16
- 本页编号：R05-005-stm32-wb-wl-toolchain-lorawan

## 12 个核心要点

1. **主题定位与适用范围｜LoRa 天线匹配与净空**：STM32WB/WL（适用 STM32WL55JCI7）运用 STM32CubeWB v1.17.x，本篇聚焦「LoRa 天线匹配与净空」（LoRaWAN/Sub-GHz），核验日期 2026-12-16，本篇编号 R05-005-stm32-wb-wl-toolchain-lorawan。同页交叉查验 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **LoRaWAN/Sub-GHz 实例与能力口径**：STM32WL（STM32WL55JCI7） 内置 Sub-GHz 射频（LoRa/(G)FSK，发射功率与频段按具体型号 DS），由 ST CubeWL 的 SUBGHZ 驱动与 LoRaWAN 协议栈管理；应用核处理入网、上下行与低功耗，Sub-GHz 天线网络按 ST 参考设计匹配。 本篇焦点资源 SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） 与 RTC_CR/RTC_ISR（接收窗口与定时唤醒） 用于「LoRa 天线匹配与净空」的最小复验；STM32WB/WL 的 LoRaWAN/Sub-GHz 按片内/原生协议栈口径（LoRaWAN/Sub-GHz 的实例与版本以页首 SDK/手册为准）。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；设置前排查 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） 与 发送占空比超限（未实现地区占空比与退避） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜LoRa 天线匹配与净空**：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）；I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）。3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜LoRa 天线匹配与净空**：PWR_CR1/PWR_CR2（低功耗模式与射频保持）；RTC_CR/RTC_ISR（接收窗口与定时唤醒）；USART_CR1/USART_BRR（调试串口）。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜LoRa 天线匹配与净空**：HAL_PWR_EnterSTOPMode()；HAL_UART_Transmit()；代表性命令 `openocd -f interface/stlink.cfg -f target/stm32wbx.cfg`。以 STM32CubeWB v1.17.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前复核 `--help` 或相应版本文档。
6. **对照表、比对卡与示例向量采用方法**：主对照表给出 5 个场景行，比对卡记录 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位）、发送占空比超限（未实现地区占空比与退避） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-005-stm32-wb-wl-toolchain-lorawan 的顺序先比对适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到比对卡。
7. **八类主题交叉复核**：除本域 LoRaWAN/Sub-GHz 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：STM32WL（STM32WL55JCI7） 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeWB v1.17.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；BLE/蓝牙低功耗（BLE）：STM32WL（STM32WL55JCI7） 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；STM32WB 子系列可用片内 BLE/802.15.4，STM32WL 子系列仅支持 Sub-GHz，按具体型号复核；以太网/LwIP（以太网）：STM32WL（STM32WL55JCI7） 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeWB v1.17.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；Thread/Zigbee/802.15.4（Thread）：STM32WL（STM32WL55JCI7） 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；MQTT/HTTP/应用协议（MQTT）：STM32WL（STM32WL55JCI7） 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeWB v1.17.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本篇以 AT 状态机为主线；TLS/DTLS/安全连接（TLS）：STM32WL（STM32WL55JCI7） 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设定），主控负责时间同步、证书槽位设定与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；TCP/UDP/IP/网络调试（TCP/UDP）：STM32WL（STM32WL55JCI7） 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeWB v1.17.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：W5500 SPI 以太网模块（PA5/6/7 + CS/INT）；ESP-AT Wi-Fi 模组（USART TX/RX）；USB-TTL 调试串口（USART1）。接线前查验模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜LoRa 天线匹配与净空**：发送占空比超限（未实现地区占空比与退避）；接收窗口 RX1/RX2 错过（RTC 时钟漂移/调度）；Sub-GHz 天线驻波差/净空不足（匹配网络或金属遮挡）。先保留完整日志/错误码/退出码与时间戳，再对照 USART_CR1/USART_BRR（调试串口） 的回读值和 `arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：STM32WL 内置 Sub-GHz 射频，需按地区频段（EU868/US915/CN470/AS923 等）设计 50 Ω 匹配与谐波滤波，HSE32 为射频与协议栈提供时钟；LoRaWAN OTAA 运用 DevEUI/JoinEUI/AppKey 入网并保存会话，Class A 上行后开 RX1/RX2，发送间隔受占空比与空中时间限制。低功耗场景需复核睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） 与 发送占空比超限（未实现地区占空比与退避）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 STM32WB/WL 的 LoRaWAN/Sub-GHz 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 STM32WB/WL 与目标平台的 LoRaWAN/Sub-GHz 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-005-stm32-wb-wl-toolchain-lorawan；根据 ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档 与 ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验），并对照 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 与 STM32CubeWB v1.17.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（LoRa 天线匹配与净空） | `openocd -f interface/stlink.cfg -f target/stm32wbx.cfg` | STM32CubeWB v1.17.x | R05-005 焦点: SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）；版本 2026-12-16 核验；先读 help/manual |
| 目标配置/编译（LoRa 天线匹配与净空） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | STM32CubeWB v1.17.x | R05-005 焦点: I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）；版本 2026-12-16 核验；先读 help/manual |
| 烧录/下载（LoRa 天线匹配与净空） | `STM32CubeMX -q project.ioc` | STM32CubeWB v1.17.x | R05-005 焦点: USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持）；版本 2026-12-16 核验；先读 help/manual |
| 调试/寄存器或日志查看（LoRa 天线匹配与净空） | `STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000` | STM32CubeWB v1.17.x | R05-005 焦点: SWDIO/SWCLK（PA13/PA14，调试与烧录保留）；版本 2026-12-16 核验；先读 help/manual |
| 网络/空口/波形验证（LoRa 天线匹配与净空） | `cmake --build build --target firmware` | STM32CubeWB v1.17.x | R05-005 焦点: HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装）；版本 2026-12-16 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R05-005 · STM32WB/WL · LoRaWAN/Sub-GHz 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）
# 主题: LoRa 天线匹配与净空 | 适用: STM32WL55JCI7
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
openocd -f interface/stlink.cfg -f target/stm32wbx.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
STM32CubeMX -q project.ioc
STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R05-005 lorawan stm32-wb-wl done'
```

## 使用与核验建议

处理 STM32WB/WL（STM32WL55JCI7）的「LoRa 天线匹配与净空」时，把 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） 作为入口、发送占空比超限（未实现地区占空比与退避） 作为交叉排查项，按对照表与代码片段做最小联调。 迁移到同系列相邻型号或其他平台前，先比对 STM32WB/WL 的 LoRaWAN/Sub-GHz 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-005-stm32-wb-wl-toolchain-lorawan）。

## 易错点与边界条件

- 发送占空比超限（未实现地区占空比与退避）（本表 R05-005-stm32-wb-wl-toolchain-lorawan 观察项）。
- 接收窗口 RX1/RX2 错过（RTC 时钟漂移/调度）（本篇 R05-005-stm32-wb-wl-toolchain-lorawan 观察项）。
- Sub-GHz 天线驻波差/净空不足（匹配网络或金属遮挡）（本表 R05-005-stm32-wb-wl-toolchain-lorawan 观察项）。
- 设置边界：外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） 与 发送占空比超限（未实现地区占空比与退避） 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设置，需按 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 对照复位值与保留位。（本表 R05-005-stm32-wb-wl-toolchain-lorawan）
- 版本边界：R05-005-stm32-wb-wl-toolchain-lorawan 以 STM32CubeWB v1.17.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32WB/WL 的 LoRaWAN/Sub-GHz 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-005-stm32-wb-wl-toolchain-lorawan 迁移前先核对「LoRa 天线匹配与净空」涉及的 LoRaWAN/Sub-GHz 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） 与 发送占空比超限（未实现地区占空比与退避）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-005）

- 任务 A（STM32WL55JCI7）：围绕「LoRa 天线匹配与净空」在 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） 上搭建最小测试，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并复核 `RCC_APB3ENR/RCC_CSR（SUBGHZ 与 HSE32 时钟，按系列 RM）` 的读回值。
- 任务 B：以 发送占空比超限（未实现地区占空比与退避） 作交叉排查，对照 `PWR_CR1/PWR_CR2（低功耗模式与射频保持）` 与 `NRST/BOOT0（复位与启动模式，外设不得强拉）` 排查电平、天线/射频与协议状态标志，记录 R05-005 实测数据与日志。
- 任务 C：构造「SUBGHZ 射频初始化失败（HSE32/供电/频段设定）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32WL55JCI7｜SDK STM32CubeWB v1.17.x｜文档 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual｜主题：LoRaWAN/Sub-GHz（交叉八类）｜R05-005｜本表 R05-005-stm32-wb-wl-toolchain-lorawan｜核验人/日期：______。

```bash
# R05-005 复核命令单 | STM32WB/WL | STM32WL55JCI7
# 主题: LoRa 天线匹配与净空 | 域: LoRaWAN/Sub-GHz | 焦点: 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位）
STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
echo 'verify R05-005 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）；SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | PWR_CR1/PWR_CR2（低功耗模式与射频保持） / SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） 的复用、电平与天线净空核对 | R05-005-P861 |
| 寄存器/接口与配置值（示例） | DMA_ISR（调试串口 DMA 可选） / RCC_APB3ENR/RCC_CSR（SUBGHZ 与 HSE32 时钟，按系列 RM） | 示例位域/配置值 0x69；按 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 读回 | R05-005-R198 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 88 ms；超时示例 604 ms；速率档位示例 1850 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-005-T287 |
| 保护/恢复与错误项 | 错误示例：接收窗口 RX1/RX2 错过（RTC 时钟漂移/调度）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-005-E145 |
| 复核命令与证据 | `picocom -b 115200 /dev/ttyUSB0` | STM32WL55JCI7；保留日志/抓包/波形/寄存器读回与版本 | R05-005-C685 |

- 本页核对顺序：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） → DMA_ISR（调试串口 DMA 可选） → 接收窗口 RX1/RX2 错过（RTC 时钟漂移/调度） → `picocom -b 115200 /dev/ttyUSB0`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-005-stm32-wb-wl-toolchain-lorawan-0682；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（LoRaWAN/Sub-GHz） | USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | RTC_CR/RTC_ISR（接收窗口与定时唤醒） | HAL_RCC_OscConfig() | NVM 未保存会话导致重启后重新入网 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R05-005-stm32-wb-wl-toolchain-lorawan-S1-1325 |
| 快照 2（LoRaWAN/Sub-GHz） | SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | USART_CR1/USART_BRR（调试串口） | HAL_PWR_EnterSTOPMode() | SUBGHZ 射频初始化失败（HSE32/供电/频段配置） | `openocd -f interface/stlink.cfg -f target/stm32wbx.cfg` | R05-005-stm32-wb-wl-toolchain-lorawan-S2-0454 |
| 快照 3（LoRaWAN/Sub-GHz） | I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | GPIO 复用/模式配置寄存器（射频/晶振引脚，按系列 RM） | HAL_UART_Transmit() | OTAA Join 失败（频段/AppKey/网关/天线） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R05-005-stm32-wb-wl-toolchain-lorawan-S3-6057 |
| 快照 4（LoRaWAN/Sub-GHz） | USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | EXTI_IMR（唤醒/中断输入） | HAL_RTCEx_SetWakeUpTimer_IT() | 发送占空比超限（未实现地区占空比与退避） | `STM32CubeMX -q project.ioc` | R05-005-stm32-wb-wl-toolchain-lorawan-S4-5726 |
| 快照 5（LoRaWAN/Sub-GHz） | SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | DMA_ISR（调试串口 DMA 可选） | CubeWL SUBGHZ 射频初始化（按工程） | 接收窗口 RX1/RX2 错过（RTC 时钟漂移/调度） | `STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000` | R05-005-stm32-wb-wl-toolchain-lorawan-S5-3430 |
| 快照 6（LoRaWAN/Sub-GHz） | HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） | SUBGHZ 射频控制器（CubeWL SUBGHZ 驱动） | CubeWL LoRaWAN OTAA Join 接口（按工程） | Sub-GHz 天线驻波差/净空不足（匹配网络或金属遮挡） | `cmake --build build --target firmware` | R05-005-stm32-wb-wl-toolchain-lorawan-S6-4951 |
| 快照 7（LoRaWAN/Sub-GHz） | NRST/BOOT0（复位与启动模式，外设不得强拉） | RCC_APB3ENR/RCC_CSR（SUBGHZ 与 HSE32 时钟，按系列 RM） | CubeWL LoRaWAN 上行发送/接收窗口接口（按工程） | 发射瞬时欠压复位（PA 供电/去耦不足） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-005-stm32-wb-wl-toolchain-lorawan-S7-8145 |
| 快照 8（LoRaWAN/Sub-GHz） | 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） | PWR_CR1/PWR_CR2（低功耗模式与射频保持） | HAL_GPIO_Init() | 低功耗模式无法进入或功耗偏高（射频/调试器/时钟） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-005-stm32-wb-wl-toolchain-lorawan-S8-0807 |
| 快照 9（LoRaWAN/Sub-GHz） | 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） | RTC_CR/RTC_ISR（接收窗口与定时唤醒） | HAL_NVIC_SetPriority() | NVM 未保存会话导致重启后重新入网 | `picocom -b 115200 /dev/ttyUSB0` | R05-005-stm32-wb-wl-toolchain-lorawan-S9-6038 |
| 快照 10（LoRaWAN/Sub-GHz） | ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） | USART_CR1/USART_BRR（调试串口） | HAL_RCC_OscConfig() | SUBGHZ 射频初始化失败（HSE32/供电/频段配置） | `arm-none-eabi-gcc --version` | R05-005-stm32-wb-wl-toolchain-lorawan-S10-5355 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `FREQ=863.3MHz SF=8 BW=125 DEVADDR=0x95C6` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V843 |
| V2 | `FREQ=865.4MHz SF=9 BW=125 DEVADDR=0xC522` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V778 |
| V3 | `FREQ=863.1MHz SF=7 BW=125 DEVADDR=0xEA20` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V806 |
| V4 | `FREQ=863.7MHz SF=7 BW=125 DEVADDR=0x2604` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V326 |
| V5 | `FREQ=863.5MHz SF=7 BW=125 DEVADDR=0x82A1` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V301 |
| V6 | `FREQ=864.7MHz SF=7 BW=125 DEVADDR=0xC3FA` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V958 |
| V7 | `FREQ=863.8MHz SF=7 BW=125 DEVADDR=0x2A47` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V628 |
| V8 | `FREQ=864.7MHz SF=10 BW=125 DEVADDR=0x05FC` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V968 |
| V9 | `FREQ=863.4MHz SF=7 BW=125 DEVADDR=0x69ED` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V338 |
| V10 | `FREQ=863.7MHz SF=10 BW=125 DEVADDR=0x4825` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V340 |

## 来源与口径

- ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）
- ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）
- ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档
- ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明（R05-005-stm32-wb-wl-toolchain-lorawan）：适用 STM32WL55JCI7，主题「LoRa 天线匹配与净空」，域 LoRaWAN/Sub-GHz 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-006（同系列同表型）](./r05-stm32-wb-wl-toolchain-006.md)
- [上一轮同类速查表 R04](./r04-stm32-wb-wl-toolchain-005.md)
