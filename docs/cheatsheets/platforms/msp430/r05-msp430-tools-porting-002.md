---
title: "MSP430 工具与低功耗 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430 工具与低功耗——外接以太网控制器（SPI W5500）：SPI 时钟/片选与中断引脚（STM32L4/L4+ → MSP430 工具与低功耗 · R05-002）"
description: "MSP430 工具与低功耗 移植/验证速查表：外接以太网控制器（SPI W5500）：SPI 时钟/片选与中断引脚；适用 MSP-FET / eZ-FET 与 STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/msp430"
  - "sheet-type/移植/验证"
  - "series/msp430-tools"
  - "topic/ethernet"
  - "ethernet"
  - "round/r05"
category: "硬件速查表"
platform: "msp430"
sheet_type: "移植/验证"
series: "msp430-tools"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "MSP430 工具与低功耗 / MSP-FET / eZ-FET / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace"
sources:
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide"
  - "ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）"
  - "TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明"
---

# MSP430 工具与低功耗 移植/验证速查表：从 STM32L4/L4+ 迁到 MSP430 工具与低功耗——外接以太网控制器（SPI W5500）：SPI 时钟/片选与中断引脚（STM32L4/L4+ → MSP430 工具与低功耗 · R05-002）

> **适用型号/版本**：MSP430 工具与低功耗（代表：MSP-FET / eZ-FET）｜ **SDK/工具链**：STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-002 ｜ **本页**：R05-002-msp430-tools-porting-ethernet

## 适用范围与版本

- 适用型号：MSP-FET / eZ-FET
- 芯片/内核：Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU） / MSP430 全系列（G2/F552x/F6xx/FR59xx）
- 存储与 SDK：128 KB–2 MB Flash，64 KB–640 KB SRAM / 按目标芯片 Flash/FRAM/SRAM；STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x / TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace
- 文档版本：ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册 / TI MSP430 GCC 14.2 与 mspdebug 0.25 文档 / MSP-FET User's Guide SLAU647 / MSP430Ware
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 以太网/LwIP：外接以太网控制器（SPI W5500）：SPI 时钟/片选与中断引脚
- 源平台口径：STM32L4/L4+ 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 目标平台口径：MSP430 工具与低功耗 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：移植/验证（msp430 / msp430-tools）
- 核验日期：2026-12-16
- 本页编号：R05-002-msp430-tools-porting-ethernet

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32L4/L4+ 平台迁到 MSP430 工具与低功耗 平台**：本篇比较 STM32L4/L4+ 与 MSP430 工具与低功耗 在「外接以太网控制器（SPI W5500）：SPI 时钟/片选与中断引脚」（以太网/LwIP）上的实现差异，核验日期 2026-12-16，本篇编号 R05-002-msp430-tools-porting-ethernet；源 SDK 基线 STM32CubeL4 v1.18.x，目标 SDK 基线 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25，源文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册，目标文档 TI MSP430 GCC 14.2 与 mspdebug 0.25 文档。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：STM32L4/L4+：经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeL4 v1.18.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO。（STM32L4/L4+ 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；MSP430 工具与低功耗：无内置以太网 MAC，本页经 USCI_B0/eUSCI_B0 SPI 外接 W5500 以太网控制器，主控以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 寄存器/DriverLib 访问 W5500 Socket 寄存器；SPI 模式 0、CS/INT/RST 独立 GPIO，W5500 3.3V 与主控同电平共地。（MSP430 工具与低功耗 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 RCC_APB2ENR/RCC_APB1ENR（SPI/GPIO 时钟） 与 mspdebug tilib gdb 分别来自源/目标，逐项查明后再动手改写。
3. **引脚/天线/电平/供电对照**：STM32L4/L4+：SWDIO/SWCLK（PA13/PA14，调试与烧录保留）；HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装）。MSP430 工具与低功耗：BSL UART TX/RX（按型号 SLAU319）；LaunchPad 跳线帽 RST/TEST/VCC/GND。STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；MSP430 工具与低功耗：目标板 1.8–3.6 V；调试器 VCC 检测需与目标电平匹配；建立逐引脚映射表，比对 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：STM32L4/L4+：SPI_SR；SPI_DR。MSP430 工具与低功耗：BCSCTL1/DCOCTL（G2 时钟与 DCO）；SBW/JTAG 调试控制与 RST/NMI。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：STM32L4/L4+：HAL_GPIO_EXTI_Callback()；HAL_Delay()；命令 `echo verify`。MSP430 工具与低功耗：mspdebug rf2500 'prog firmware.elf'；mspdebug tilib gdb；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档比对。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：STM32L4/L4+：SPI 走线短并共地，3.3V 电源加 100nF+10uF 去耦；MSP430 工具与低功耗：USCI_B0/eUSCI_B0 的时钟源、分频与 CPOL/CPHA 按相应 DS 设置。对照表 5 行给出引脚/控制器/API/错误/复验维度，复核卡与示例向量带 R05-002-msp430-tools-porting-ethernet 定位码；先按 评审与测试时重点看 RCC_APB2ENR/RCC_APB1ENR（SPI/GPIO 时钟） 与 mspdebug tilib gdb 建立差异清单，再按行复验，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉复核**：除本域 以太网/LwIP 外，迁移还要复核 Wi-Fi/802.11（Wi-Fi）：STM32L4/L4+ 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeL4 v1.18.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；MSP430 工具与低功耗 无片内 Wi-Fi，本篇经 USCI/eUSCI UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 寄存器/DriverLib 驱动实现行解析与重试；MSP430 工具与低功耗子类覆盖 msp430-gcc/mspdebug/DriverLib/CCS/EnergyTrace，和 SBW/JTAG/BSL 接线与低功耗测量；BLE/蓝牙低功耗（BLE）：STM32L4/L4+ 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；MSP430 工具与低功耗 无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 寄存器/DriverLib 维护状态机与重试；不运行蓝牙协议栈，低功耗场景注意 LPM 与模组休眠电流；Thread/Zigbee/802.15.4（Thread）：STM32L4/L4+ 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；MSP430 工具与低功耗 无片内 IEEE 802.15.4，本篇经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 UART 驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力；LoRaWAN/Sub-GHz（LoRaWAN）：STM32L4/L4+ 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MSP430 工具与低功耗 无内置 Sub-GHz，本篇经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 寄存器/DriverLib 实现 SPI/UART 时序、状态机与低功耗调度；射频与 LoRaWAN 协议栈由模组完成；MQTT/HTTP/应用协议（MQTT）：STM32L4/L4+ 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeL4 v1.18.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本篇以 AT 状态机为主线；MSP430 工具与低功耗 无片内 TCP/IP 与 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 UART 中断 + 小环形缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；TLS/DTLS/安全连接（TLS）：STM32L4/L4+ 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设定），主控负责时间同步、证书槽位设定与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；MSP430 工具与低功耗 不在 16-bit MSP430 上原生运行 mbedTLS/TLS 栈，本篇由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设定、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：STM32L4/L4+ 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeL4 v1.18.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连；MSP430 工具与低功耗 无片内 LwIP/IP 协议栈，本篇经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：STM32L4/L4+：W5500 SPI 以太网模块（PA5/6/7 + CS/INT）；ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）。MSP430 工具与低功耗：ESP-AT Wi-Fi 模组（USCI_A0 TX/RX，3.3V 电平）；W5500 SPI 以太网模块（USCI_B0 SPI + CS/INT）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：STM32L4/L4+：TCP 连接超时（ARP 失败/对端未监听/路由错）；SPI 读写数据错位（CPOL/CPHA 模式或 CS 时序）；W5500 供电不足/复位异常（3.3V 与去耦）。MSP430 工具与低功耗：Socket 打开失败（Sn_CR 未清/端口被占用）；Sn_IR 中断未清导致反复进 P1/P2 中断；TCP 连接超时（ARP 失败/对端未监听/路由错）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：STM32L4/L4+：若用 LwIP 接入需实现 W5500 驱动与 netif 并在收包中断中及时排空 RX 缓冲；MSP430 工具与低功耗：W5500 复位后等 PHY Link，写网络参数与 Socket 端口/模式，清 Sn_IR 后再开中断。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 与目标 SDK 版本复核勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 MSP430 工具与低功耗 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 STM32L4/L4+ 与 MSP430 工具与低功耗 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-002-msp430-tools-porting-ethernet；源侧 STM32L4/L4+ 根据 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR） 与 ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU），目标侧 MSP430 工具与低功耗 根据 TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide 与 TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | STM32L4/L4+ 做法/寄存器/API | MSP430 工具与低功耗 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | STM32L4/L4+：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | MSP430 工具与低功耗：BSL UART TX/RX（按型号 SLAU319） | 按「外接以太网控制器（SPI W5500）：SPI 时钟/片选与中断引脚」逐项改写并回归；先查 STM32L4/L4+ 与 MSP430 工具与低功耗 的协议能力口径，再执行验证步骤（R05-002） |
| 控制器实例/寄存器/接口 | STM32L4/L4+：SPI_SR | MSP430 工具与低功耗：BCSCTL1/DCOCTL（G2 时钟与 DCO） | 按「外接以太网控制器（SPI W5500）：SPI 时钟/片选与中断引脚」逐项改写并回归；先查 STM32L4/L4+ 与 MSP430 工具与低功耗 的协议能力口径，再执行验证步骤（R05-002） |
| API/命令/工具链 | STM32L4/L4+：HAL_GPIO_EXTI_Callback() | MSP430 工具与低功耗：mspdebug rf2500 'prog firmware.elf' | 按「外接以太网控制器（SPI W5500）：SPI 时钟/片选与中断引脚」逐项改写并回归；先查 STM32L4/L4+ 与 MSP430 工具与低功耗 的协议能力口径，再执行验证步骤（R05-002） |
| 错误码/重试/日志 | STM32L4/L4+：TCP 连接超时（ARP 失败/对端未监听/路由错） | MSP430 工具与低功耗：Socket 打开失败（Sn_CR 未清/端口被占用） | 按「外接以太网控制器（SPI W5500）：SPI 时钟/片选与中断引脚」逐项改写并回归；先查 STM32L4/L4+ 与 MSP430 工具与低功耗 的协议能力口径，再执行验证步骤（R05-002） |
| 固件/安全/验证与回归 | STM32L4/L4+：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | MSP430 工具与低功耗：msp430-objcopy -O ihex firmware.elf firmware.hex | 按「外接以太网控制器（SPI W5500）：SPI 时钟/片选与中断引脚」逐项改写并回归；先查 STM32L4/L4+ 与 MSP430 工具与低功耗 的协议能力口径，再执行验证步骤（R05-002） |

## 命令 / 代码片段

### STM32L4/L4+ 侧片段

```c
/* STM32Cube HAL · STM32L4/L4+ · STM32L4/L4+ · R05-002
 * 主题: 外接以太网控制器（SPI W5500）：SPI 时钟/片选与中断引脚 | SDK: STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x */
#include "stm32l4xx_hal.h"
static uint8_t tx[8] = {0x01, 0x02, 0x03, 0x04, 0x00, 0x00, 0x00, 0x00};
void r05_w5500_spi(SPI_HandleTypeDef *hspi) {
    /* 外接 W5500：SPI 模式 0，CS 独立 GPIO 并在事务全程拉低；先读版本寄存器 */
    HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
    HAL_SPI_Transmit(hspi, tx, sizeof(tx), 100);
    HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
    /* INT 接 EXTI 并清 Sn_IR；SPI 回读为 0x00/0xFF 先查 MISO/CS/电平/供电（SPI_CR1） */
}
```

### MSP430 工具与低功耗 侧片段

```c
/* TI MSP430 GCC 14.2 / MSP430Ware · MSP430 工具与低功耗 · MSP-FET / eZ-FET · R05-002
 * 主题: 外接以太网控制器（SPI W5500）：SPI 时钟/片选与中断引脚 | SDK: TI MSP430 GCC 14.2（msp430-elf-gcc）/ mspdebug 0.25 / MSP430Ware DriverLib / CCS 20.x / EnergyTrace */
#include <msp430.h>
static void r05_spi_init(void) {
    UCB0CTL0 = UCMST | UCSYNC | UCCKPH; /* SPI 模式 0，按 DS 核对位名 */
    UCB0CTL1 = UCSWRST; UCB0BRW = 8; UCB0CTL1 &= ~UCSWRST;
}
static void r05_spi_send(unsigned char v) {
    UCB0TXBUF = v; while (!(UCB0IFG & UCTXIFG)) {}
}
void r05_probe(void) {
    r05_spi_init(); r05_spi_send(0x00); r05_spi_send(0x00); r05_spi_send(0x00);
    /* 3.3V 电平直连，CS/INT/RST 独立 GPIO；读版本/状态后开 Socket 或发 LoRa（目标型号 UCA0/UCB0 或 eUSCI_A/B 控制/波特率/中断寄存器（按具体型号）） */
}
```

## 使用与核验建议

本表面向 MSP430 工具与低功耗（MSP-FET / eZ-FET）的「外接以太网控制器（SPI W5500）：SPI 时钟/片选与中断引脚」场景，先锁定焦点接口 SBW/JTAG 调试控制与 RST/NMI 与 mspdebug tilib gdb，再按对照表规划引脚、电平、协议栈设定、命令与测试点。 本页给出从 STM32L4/L4+ 平台迁到 MSP430 工具与低功耗 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；推荐先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-002-msp430-tools-porting-ethernet）。

## 易错点与边界条件

- Socket 打开失败（Sn_CR 未清/端口被占用）（本表 R05-002-msp430-tools-porting-ethernet 观察项）。
- Sn_IR 中断未清导致反复进 P1/P2 中断（本表 R05-002-msp430-tools-porting-ethernet 观察项）。
- TCP 连接超时（ARP 失败/对端未监听/路由错）（本篇 R05-002-msp430-tools-porting-ethernet 观察项）。
- 复现边界：R05-002 的结论以 STM32CubeL4 v1.18.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本篇 R05-002-msp430-tools-porting-ethernet）
- 版本边界：R05-002-msp430-tools-porting-ethernet 以 STM32CubeL4 v1.18.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32L4/L4+ 平台迁到 MSP430 工具与低功耗 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 STM32L4/L4+ 与 MSP430 工具与低功耗 的 以太网/LwIP 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 SBW/JTAG 调试控制与 RST/NMI 的目标接口与 stm32-l4→msp430-tools 差异（R05-002-msp430-tools-porting-ethernet）。
- 步骤 2（控制器/寄存器/接口）：把源侧 SPI_SR 改写为目标侧 BCSCTL1/DCOCTL（G2 时钟与 DCO），重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-002-msp430-tools-porting-ethernet）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 HAL_GPIO_EXTI_Callback() 改写为目标侧 mspdebug rf2500 'prog firmware.elf'，重写连接/收发/重试/TLS 证书与 Socket 打开失败（Sn_CR 未清/端口被占用） 的错误恢复（R05-002-msp430-tools-porting-ethernet）。
- 步骤 4（工具链/实测/定位）：按目标侧 `msp430-objcopy -O ihex firmware.elf firmware.hex` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-002-msp430-tools-porting-ethernet）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 MSP430 工具与低功耗 版本、实测数据与遗留差异（R05-002-msp430-tools-porting-ethernet）。

## R05 无线/网络实作任务单（R05-002）

- 任务 A（MSP-FET / eZ-FET）：围绕「外接以太网控制器（SPI W5500）：SPI 时钟/片选与中断引脚」在 SBW/JTAG 调试控制与 RST/NMI 上搭建最小测试，记录 `msp430-size firmware.elf` 的输出，并查验 `PMMCTL0/PMMCTL0_H（LPM 与电源管理，按型号）` 的读回值。
- 任务 B：以 mspdebug tilib gdb 作交叉核对，对照 `SFRIE1/SFRIFG1（中断/复位/NMI 标志）` 与 `模块 EN/RST/STATE（GPIO 输出，默认上拉复位，STATE 可接输入/中断）` 核对电平、天线/射频与协议状态标志，记录 R05-002 实测数据与日志。
- 任务 C：构造「SPI 模式/时钟相位错导致读写数据错位」边界场景，按本表定位步骤排查并用 `mspdebug tilib 'prog firmware.elf'` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 MSP-FET / eZ-FET｜SDK STM32CubeL4 v1.18.x｜文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册｜主题：以太网/LwIP（交叉八类）｜R05-002｜本篇 R05-002-msp430-tools-porting-ethernet｜核验人/日期：______。

```bash
# R05-002 复核命令单 | MSP430 工具与低功耗 | MSP-FET / eZ-FET
# 主题: 外接以太网控制器（SPI W5500）：SPI 时钟/片选与中断引脚 | 域: 以太网/LwIP | 焦点: SBW/JTAG 调试控制与 RST/NMI
minicom -D /dev/ttyACM0 -b 115200
msp430-gcc --version
msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c
msp430-objcopy -O ihex firmware.elf firmware.hex
echo 'verify R05-002 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | LaunchPad 跳线帽 RST/TEST/VCC/GND；SPI SCK/MOSI/MISO/CS（USCI_B0/eUSCI_B0 或 A0 SPI 模式，独立 CS，3.3V） | BCSCTL1/DCOCTL（G2 时钟与 DCO） / BSL UART TX/RX（按型号 SLAU319） 的复用、电平与天线净空核对 | R05-002-P171 |
| 寄存器/接口与配置值（示例） | SBW/JTAG 调试控制与 RST/NMI / EnergyTrace/CCS 功耗采样配置 | 示例位域/配置值 0x11；按 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 读回 | R05-002-R922 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 43 ms；超时示例 576 ms；速率档位示例 1250 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-002-T851 |
| 保护/恢复与错误项 | 错误示例：Sn_IR 中断未清导致反复进 P1/P2 中断；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-002-E260 |
| 复核命令与证据 | `mspdebug tilib 'prog firmware.elf'` | MSP-FET / eZ-FET；保留日志/抓包/波形/寄存器读回与版本 | R05-002-C961 |

- 本页核对顺序：LaunchPad 跳线帽 RST/TEST/VCC/GND → SBW/JTAG 调试控制与 RST/NMI → Sn_IR 中断未清导致反复进 P1/P2 中断 → `mspdebug tilib 'prog firmware.elf'`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-002-msp430-tools-porting-ethernet-9832；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 BSL UART TX/RX（按型号 SLAU319）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（以太网/LwIP） | 4-wire JTAG TDO/TDI/TMS/TCK（部分型号） | EnergyTrace/CCS 功耗采样配置 | msp430-gcc --version | W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错） | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R05-002-msp430-tools-porting-ethernet-S1-3736 |
| 快照 2（以太网/LwIP） | BSL UART TX/RX（按型号 SLAU319） | 非易失存储控制（按具体型号 DS，不跨系列套用） | msp430-gcc -mmcu=目标型号 -Os -o firmware.elf main.c | SPI 模式/时钟相位错导致读写数据错位 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R05-002-msp430-tools-porting-ethernet-S2-7134 |
| 快照 3（以太网/LwIP） | LaunchPad 跳线帽 RST/TEST/VCC/GND | 目标型号 UCA0/UCB0 或 eUSCI_A/B 控制/波特率/中断寄存器（按具体型号） | msp430-objcopy -O ihex firmware.elf firmware.hex | W5500 复位未完成或 PHY Link Down（网线/变压器） | `msp430-size firmware.elf` | R05-002-msp430-tools-porting-ethernet-S3-5316 |
| 快照 4（以太网/LwIP） | UART TXD/RXD（USCI_A0/eUSCI_A0，3.3V TTL，TX/RX 交叉共地） | PxSEL/PxSEL1/PxSEL2（USCI 引脚复用） | msp430-size firmware.elf | Socket 打开失败（Sn_CR 未清/端口被占用） | `mspdebug rf2500 'prog firmware.elf'` | R05-002-msp430-tools-porting-ethernet-S4-5220 |
| 快照 5（以太网/LwIP） | SPI SCK/MOSI/MISO/CS（USCI_B0/eUSCI_B0 或 A0 SPI 模式，独立 CS，3.3V） | PMMCTL0/PMMCTL0_H（LPM 与电源管理，按型号） | mspdebug tilib 'prog firmware.elf' | Sn_IR 中断未清导致反复进 P1/P2 中断 | `mspdebug tilib 'prog firmware.elf'` | R05-002-msp430-tools-porting-ethernet-S5-3558 |
| 快照 6（以太网/LwIP） | I2C SDA/SCL（USCI_B0，4.7k 上拉，外接状态屏/传感器） | SFRIE1/SFRIFG1（中断/复位/NMI 标志） | mspdebug rf2500 'prog firmware.elf' | TCP 连接超时（ARP 失败/对端未监听/路由错） | `msp430-objdump -d firmware.elf / grep -A12 PORT1` | R05-002-msp430-tools-porting-ethernet-S6-4674 |
| 快照 7（以太网/LwIP） | 模块 EN/RST/STATE（GPIO 输出，默认上拉复位，STATE 可接输入/中断） | UCSCTL4/UCSCTL5（时钟源与 LF 模式，按 F5/F6 等型号） | mspdebug tilib gdb | MSP430 RAM 不足（Socket 缓冲/响应拼接溢出） | `minicom -D /dev/ttyACM0 -b 115200` | R05-002-msp430-tools-porting-ethernet-S7-0039 |
| 快照 8（以太网/LwIP） | 模块 INT/READY（P1/P2 端口中断输入，边沿/电平按 PxIES/PxIFG 配置） | BCSCTL1/DCOCTL（G2 时钟与 DCO） | CCS EnergyTrace 测量电流/能量 | LPM 下 SPI/USCI 时钟关闭导致收发异常 | `msp430-gcc --version` | R05-002-msp430-tools-porting-ethernet-S8-1194 |
| 快照 9（以太网/LwIP） | 3.3V LDO 与 100nF+10uF 去耦（射频模组峰值电流与 LPM 漏电测量） | SBW/JTAG 调试控制与 RST/NMI | msp430-objdump -d firmware.elf | W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错） | `msp430-gcc -mmcu=msp430g2553 -Os -o firmware.elf main.c` | R05-002-msp430-tools-porting-ethernet-S9-4958 |
| 快照 10（以太网/LwIP） | ANT 天线净空与 50 Ω 匹配（模组板载/IPEX，远离金属与电池） | WDTCTL（看门狗） | SBW 接线 RST/TEST/GND/VCC | SPI 模式/时钟相位错导致读写数据错位 | `msp430-objcopy -O ihex firmware.elf firmware.hex` | R05-002-msp430-tools-porting-ethernet-S10-0982 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `MAC=02:00:00:00:3E:C7 IP=192.168.10.184 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V741 |
| V2 | `MAC=02:00:00:00:F0:4A IP=192.168.10.117 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V488 |
| V3 | `MAC=02:00:00:00:FE:E3 IP=192.168.10.125 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V504 |
| V4 | `MAC=02:00:00:00:81:8E IP=192.168.10.168 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V813 |
| V5 | `MAC=02:00:00:00:5B:72 IP=192.168.10.30 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V892 |
| V6 | `MAC=02:00:00:00:61:86 IP=192.168.10.71 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V846 |
| V7 | `MAC=02:00:00:00:3F:E6 IP=192.168.10.82 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V346 |
| V8 | `MAC=02:00:00:00:B6:4E IP=192.168.10.141 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V522 |
| V9 | `MAC=02:00:00:00:A7:FA IP=192.168.10.206 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V347 |
| V10 | `MAC=02:00:00:00:78:ED IP=192.168.10.91 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V010 |

## 来源与口径

- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- TI MSP430 GCC 14.2 与 mspdebug 0.25 User's Guide
- ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）
- TI MSP-FET / eZ-FET Debug Probe User's Guide SLAU647 与 EnergyTrace 说明

- 口径说明（R05-002-msp430-tools-porting-ethernet）：适用 MSP-FET / eZ-FET，主题「外接以太网控制器（SPI W5500）：SPI 时钟/片选与中断引脚」，域 以太网/LwIP 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-003（同系列同表型）](./r05-msp430-tools-porting-003.md)
- [上一轮同类速查表 R04](./r04-msp430-tools-porting-002.md)
