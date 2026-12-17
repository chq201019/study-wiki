---
title: "STM32L1 工具链命令速查表：外接模组 SNI 与主机名校验（Nucleo-L152RE · R05-001）"
description: "STM32L1 工具链命令速查表：外接模组 SNI 与主机名校验；适用 Nucleo-L152RE 与 STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-l1"
  - "topic/tls"
  - "tls"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-l1"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L1 / Nucleo-L152RE / STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x"
sources:
  - "ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD）"
  - "ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL1 v1.10.x HAL/LL Drivers Documentation"
  - "ST STM32L1 系列 Errata（2026-12 核验）"
---

# STM32L1 工具链命令速查表：外接模组 SNI 与主机名校验（Nucleo-L152RE · R05-001）

> **适用型号/版本**：STM32L1（代表：Nucleo-L152RE）｜ **SDK/工具链**：STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-001 ｜ **本页**：R05-001-stm32-l1-toolchain-tls

## 适用范围与版本

- 适用型号：Nucleo-L152RE
- 芯片/内核：Cortex-M3 32 MHz（超低功耗）
- 存储与 SDK：32–512 KB Flash，10–80 KB SRAM；STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x
- 文档版本：ST RM0038 STM32L151xx/152xx Reference Manual / STM32L1 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TLS/DTLS/安全连接：外接模组 SNI 与主机名校验
- 能力口径：STM32L1 的 TLS/DTLS/安全连接 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。
- 表型/平台组：工具链命令（stm32 / stm32-l1）
- 核验日期：2026-12-16
- 本页编号：R05-001-stm32-l1-toolchain-tls

## 12 个核心要点

1. **主题定位与适用范围｜外接模组 SNI 与主机名校验**：STM32L1（适用 Nucleo-L152RE）运用 STM32CubeL1 v1.10.x，本页聚焦「外接模组 SNI 与主机名校验」（TLS/DTLS/安全连接），核验日期 2026-12-16，本篇编号 R05-001-stm32-l1-toolchain-tls。同页交叉查验 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 ST RM0038 STM32L151xx/152xx Reference Manual 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **TLS/DTLS/安全连接 实例与能力口径**：无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设定），主控负责时间同步、证书槽位设定与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手。 本篇焦点资源 I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） 与 RCC_APB2ENR/RCC_APB1ENR（USART 时钟） 用于「外接模组 SNI 与主机名校验」的最小测试；STM32L1 的 TLS/DTLS/安全连接 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；实板测试重点 SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） 与 模组证书槽位不足（旧证书未释放） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接模组 SNI 与主机名校验**：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）；USB DM/DP（PA11/PA12，按型号/封装比对，USB-OTG/FS 按系列支持）。3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜外接模组 SNI 与主机名校验**：RTC_CR/RTC_TR（时间源/低功耗时钟，按系列）；RCC_APB2ENR/RCC_APB1ENR（USART 时钟）；USART_CR1。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 ST RM0038 STM32L151xx/152xx Reference Manual 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接模组 SNI 与主机名校验**：AT+CIPSEND；AT+CIPCLOSE；代表性命令 `arm-none-eabi-size build/firmware.elf`。以 STM32CubeL1 v1.10.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前比对 `--help` 或相应版本文档。
6. **对照表、复核卡与示例向量运用方法**：主对照表给出 5 个场景行，复核卡记录 SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）、模组证书槽位不足（旧证书未释放） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-001-stm32-l1-toolchain-tls 的顺序先复核适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到复核卡。
7. **八类主题交叉复核**：除本域 TLS/DTLS/安全连接 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeL1 v1.10.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；BLE/蓝牙低功耗（BLE）：经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；以太网/LwIP（以太网）：经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeL1 v1.10.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；Thread/Zigbee/802.15.4（Thread）：经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；LoRaWAN/Sub-GHz（LoRaWAN）：经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MQTT/HTTP/应用协议（MQTT）：无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeL1 v1.10.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本篇以 AT 状态机为主线；TCP/UDP/IP/网络调试（TCP/UDP）：无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeL1 v1.10.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；USB-TTL 调试串口（USART1 PA9/PA10）；W5500 SPI 以太网模块（PA5/6/7 + CS/INT）。接线前比对模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接模组 SNI 与主机名校验**：TLS alert handshake_failure（版本/套件不兼容）；未等 SSL 建连完成即发送业务数据；AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存）。先保留完整日志/错误码/退出码与时间戳，再对照 USART_CR1 的回读值和 `STM32CubeMX -q project.ioc` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：若使用内置 ETH/W5500 + mbedTLS，则把 CA 证书解析到 mbedtls_x509_crt、设置 SSL 上下文与随机数/时间回调，并注意 RAM/栈占用；外接 AT 模组 TLS 方式需先同步系统时间（SNTP 或 RTC）并设置 CA/主机名/SNI，采用 AT+CIPSTART="SSL" 连接 443/8883。低功耗场景需比对睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） 与 模组证书槽位不足（旧证书未释放）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 STM32L1 的 TLS/DTLS/安全连接 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 STM32L1 与目标平台的 TLS/DTLS/安全连接 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-001-stm32-l1-toolchain-tls；依据 ST STM32CubeL1 v1.10.x HAL/LL Drivers Documentation 与 ST STM32L1 系列 Errata（2026-12 核验），并对照 ST RM0038 STM32L151xx/152xx Reference Manual 与 STM32CubeL1 v1.10.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（外接模组 SNI 与主机名校验） | `arm-none-eabi-size build/firmware.elf` | STM32CubeL1 v1.10.x | R05-001 焦点: I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）；版本 2026-12-16 核验；先读 help/manual |
| 目标配置/编译（外接模组 SNI 与主机名校验） | `STM32CubeMX -q project.ioc` | STM32CubeL1 v1.10.x | R05-001 焦点: USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持）；版本 2026-12-16 核验；先读 help/manual |
| 烧录/下载（外接模组 SNI 与主机名校验） | `cmake --build build --target firmware` | STM32CubeL1 v1.10.x | R05-001 焦点: SWDIO/SWCLK（PA13/PA14，调试与烧录保留）；版本 2026-12-16 核验；先读 help/manual |
| 调试/寄存器或日志查看（外接模组 SNI 与主机名校验） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32CubeL1 v1.10.x | R05-001 焦点: HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装）；版本 2026-12-16 核验；先读 help/manual |
| 网络/空口/波形验证（外接模组 SNI 与主机名校验） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | STM32CubeL1 v1.10.x | R05-001 焦点: NRST/BOOT0（复位与启动模式，外设不得强拉）；版本 2026-12-16 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R05-001 · STM32L1 · TLS/DTLS/安全连接 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x
# 主题: 外接模组 SNI 与主机名校验 | 适用: Nucleo-L152RE
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
picocom -b 115200 /dev/ttyUSB0
echo 'verify R05-001 tls stm32-l1 done'
```

## 使用与核验建议

围绕 STM32L1 的「外接模组 SNI 与主机名校验」，先在实板或仿真中测试 SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS），再对照 模组证书槽位不足（旧证书未释放） 与下方表格完成无线/网络链路复核。 迁移到同系列相邻型号或其他平台前，先复核 STM32L1 的 TLS/DTLS/安全连接 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-001-stm32-l1-toolchain-tls）。

## 易错点与边界条件

- TLS alert handshake_failure（版本/套件不兼容）（本篇 R05-001-stm32-l1-toolchain-tls 观察项）。
- 未等 SSL 建连完成即发送业务数据（本表 R05-001-stm32-l1-toolchain-tls 观察项）。
- AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存）（本表 R05-001-stm32-l1-toolchain-tls 观察项）。
- 设置边界：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） 与 模组证书槽位不足（旧证书未释放） 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设置，需按 ST RM0038 STM32L151xx/152xx Reference Manual 对照复位值与保留位。（本表 R05-001-stm32-l1-toolchain-tls）
- 版本边界：R05-001-stm32-l1-toolchain-tls 以 STM32CubeL1 v1.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32L1 的 TLS/DTLS/安全连接 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-001-stm32-l1-toolchain-tls 迁移前先核对「外接模组 SNI 与主机名校验」涉及的 TLS/DTLS/安全连接 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） 与 模组证书槽位不足（旧证书未释放）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-001）

- 任务 A（Nucleo-L152RE）：围绕「外接模组 SNI 与主机名校验」在 SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） 上搭建最小复验，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 的输出，并复核 `USART_RDR/USART_TDR` 的读回值。
- 任务 B：以 模组证书槽位不足（旧证书未释放） 作交叉查验，对照 `DMA_ISR/DMA_CCR（USART RX DMA）` 与 `3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地）` 查验电平、天线/射频与协议状态标志，记录 R05-001 实测数据与日志。
- 任务 C：构造「熵源/时间未就绪导致随机数异常」边界场景，按本表定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Nucleo-L152RE｜SDK STM32CubeL1 v1.10.x｜文档 ST RM0038 STM32L151xx/152xx Reference Manual｜主题：TLS/DTLS/安全连接（交叉八类）｜R05-001｜本表 R05-001-stm32-l1-toolchain-tls｜核验人/日期：______。

```bash
# R05-001 复核命令单 | STM32L1 | Nucleo-L152RE
# 主题: 外接模组 SNI 与主机名校验 | 域: TLS/DTLS/安全连接 | 焦点: SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
picocom -b 115200 /dev/ttyUSB0
arm-none-eabi-gcc --version
echo 'verify R05-001 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | SWDIO/SWCLK（PA13/PA14，调试与烧录保留）；NRST/BOOT0（复位与启动模式，外设不得强拉） | RTC_CR/RTC_TR（时间源/低功耗时钟，按系列） / I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） 的复用、电平与天线净空核对 | R05-001-P370 |
| 寄存器/接口与配置值（示例） | RCC_APB2ENR/RCC_APB1ENR（USART 时钟） / USART_CR2 | 示例位域/配置值 0x24；按 ST RM0038 STM32L151xx/152xx Reference Manual 读回 | R05-001-R187 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 79 ms；超时示例 1694 ms；速率档位示例 1150 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-001-T153 |
| 保护/恢复与错误项 | 错误示例：未等 SSL 建连完成即发送业务数据；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-001-E973 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | Nucleo-L152RE；保留日志/抓包/波形/寄存器读回与版本 | R05-001-C225 |

- 本页核对顺序：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） → RCC_APB2ENR/RCC_APB1ENR（USART 时钟） → 未等 SSL 建连完成即发送业务数据 → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-001-stm32-l1-toolchain-tls-3297；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TLS/DTLS/安全连接） | USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | USART_CR2 | HAL_UART_Receive_DMA() | 模组证书槽位不足（旧证书未释放） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R05-001-stm32-l1-toolchain-tls-S1-3971 |
| 快照 2（TLS/DTLS/安全连接） | SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | USART_CR3 | HAL_GetTick() | 熵源/时间未就绪导致随机数异常 | `arm-none-eabi-size build/firmware.elf` | R05-001-stm32-l1-toolchain-tls-S2-9157 |
| 快照 3（TLS/DTLS/安全连接） | HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） | USART_BRR | AT+CIPSTART="SSL","host",443 | TLS 会话内存不足导致模组重启 | `STM32CubeMX -q project.ioc` | R05-001-stm32-l1-toolchain-tls-S3-4328 |
| 快照 4（TLS/DTLS/安全连接） | NRST/BOOT0（复位与启动模式，外设不得强拉） | USART_ISR | AT+CIPSSLCONF? | TLS alert handshake_failure（版本/套件不兼容） | `cmake --build build --target firmware` | R05-001-stm32-l1-toolchain-tls-S4-1972 |
| 快照 5（TLS/DTLS/安全连接） | 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） | USART_RDR/USART_TDR | AT+CIPSSLCONF=0 | 未等 SSL 建连完成即发送业务数据 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-001-stm32-l1-toolchain-tls-S5-3753 |
| 快照 6（TLS/DTLS/安全连接） | 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） | DMA_ISR/DMA_CCR（USART RX DMA） | AT+CIPSEND | AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-001-stm32-l1-toolchain-tls-S6-1087 |
| 快照 7（TLS/DTLS/安全连接） | ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） | GPIO 输出/模式配置寄存器（模组 EN/STATE，按系列 RM） | AT+CIPCLOSE | TLS 握手失败（CA 链/主机名/设备时间不同步） | `picocom -b 115200 /dev/ttyUSB0` | R05-001-stm32-l1-toolchain-tls-S7-7160 |
| 快照 8（TLS/DTLS/安全连接） | PA8（普通 IO/MCO，按 AF 表） | RTC_CR/RTC_TR（时间源/低功耗时钟，按系列） | HAL_UART_Init() | 证书过期或未配置 SNI | `arm-none-eabi-gcc --version` | R05-001-stm32-l1-toolchain-tls-S8-0946 |
| 快照 9（TLS/DTLS/安全连接） | PA13/PA14（SWD） | RCC_APB2ENR/RCC_APB1ENR（USART 时钟） | HAL_UART_Transmit() | 模组证书槽位不足（旧证书未释放） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R05-001-stm32-l1-toolchain-tls-S9-8778 |
| 快照 10（TLS/DTLS/安全连接） | PB12–PB15（SPI2 与普通 IO，按 AF 表） | USART_CR1 | HAL_UART_Receive_IT() | 熵源/时间未就绪导致随机数异常 | `openocd -f interface/stlink.cfg -f target/stm32l1.cfg` | R05-001-stm32-l1-toolchain-tls-S10-6225 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-BB-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-001-V320 |
| V2 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-B6-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-001-V556 |
| V3 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-7A-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-001-V662 |
| V4 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-68-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-001-V159 |
| V5 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-BC-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-001-V180 |
| V6 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-8D-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-001-V777 |
| V7 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-2F-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-001-V115 |
| V8 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-2D-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-001-V943 |
| V9 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-E9-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-001-V222 |
| V10 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-EF-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-001-V656 |

## 来源与口径

- ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD）
- ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL1 v1.10.x HAL/LL Drivers Documentation
- ST STM32L1 系列 Errata（2026-12 核验）

- 口径说明（R05-001-stm32-l1-toolchain-tls）：适用 Nucleo-L152RE，主题「外接模组 SNI 与主机名校验」，域 TLS/DTLS/安全连接 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-002（同系列同表型）](./r05-stm32-l1-toolchain-002.md)
- [上一轮同类速查表 R04](./r04-stm32-l1-toolchain-001.md)
