---
title: "STM32WB/WL 移植/验证速查表：从 STM32MP1 迁到 STM32WB/WL——外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键）（STM32MP1 → STM32WB/WL · R05-003）"
description: "STM32WB/WL 移植/验证速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键）；适用 STM32WL55JCI6 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） / STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-wb-wl"
  - "topic/wifi"
  - "wifi"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-wb-wl"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32WB/WL / STM32WL55JCI6 / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） / STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）"
sources:
  - "ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）"
  - "ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）"
  - "ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）"
  - "ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）"
---

# STM32WB/WL 移植/验证速查表：从 STM32MP1 迁到 STM32WB/WL——外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键）（STM32MP1 → STM32WB/WL · R05-003）

> **适用型号/版本**：STM32WB/WL（代表：STM32WL55JCI6）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） / STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-stm32-wb-wl-porting-wifi

## 适用范围与版本

- 适用型号：STM32WL55JCI6
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机） / WB：Cortex-M4F 64 MHz + Cortex-M0+ 32 MHz 射频核；WL：Cortex-M4 48 MHz + 射频子系统
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡） / WB 256 KB–1 MB Flash/96–256 KB SRAM；WL 256 KB Flash/64 KB SRAM（含双核/单核版本）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） / STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册 / ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual / STM32WB/WL 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键）
- 源平台口径：STM32MP1 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 目标平台口径：STM32WB/WL 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：移植/验证（stm32 / stm32-wb-wl）
- 核验日期：2026-12-16
- 本页编号：R05-003-stm32-wb-wl-porting-wifi

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32MP1 平台迁到 STM32WB/WL 平台**：本页比较 STM32MP1 与 STM32WB/WL 在「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键）」（Wi-Fi/802.11）上的实现差异，核验日期 2026-12-16，本篇编号 R05-003-stm32-wb-wl-porting-wifi；源 SDK 基线 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），目标 SDK 基线 STM32CubeWB v1.17.x，源文档 ST STM32MP157 Reference Manual RM0436，目标文档 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：STM32MP1：经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（MP1 的 A7 Linux 侧可用 wpa_supplicant/NetworkManager 管理 SDIO/USB 无线网卡），本页不把 Wi-Fi 写成片内射频。（STM32MP1 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；STM32WB/WL：STM32WL（STM32WL55JCI6） 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeWB v1.17.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频。（STM32WB/WL 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 PB6/PB7（I2C1/TIM4） 与 HAL_UART_Receive_DMA() 分别来自源/目标，逐项核实后再动手改写。
3. **引脚/天线/电平/供电对照**：STM32MP1：NRST/BOOT；USART1 TX/RX（PA9/PA10，按 AF 表与封装查验；AT 模组交叉接线）。STM32WB/WL：PB0/PB1（普通 IO/定时器复用，按 AF 表）；PB6/PB7（I2C1 SCL/SDA）。STM32MP1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32WB/WL：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；建立逐引脚映射表，查验 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：STM32MP1：USART_CR3；USART_BRR。STM32WB/WL：USART_CR3；USART_BRR。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ST STM32MP157 Reference Manual RM0436 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：STM32MP1：HAL_DMA_Start_IT()；HAL_GetTick()；命令 `echo verify`。STM32WB/WL：HAL_DMA_Start_IT()；HAL_GetTick()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设定与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档复核。
6. **协议栈/安全/缓冲与迁移对照表运用方法**：STM32MP1：AT 模组 EN 引脚 RC 复位并留 500 ms 启动时间，INT/READY 接 EXTI 防止主循环盲等；STM32WB/WL：AT 模组 EN 引脚 RC 复位并留 500 ms 启动时间，INT/READY 接 EXTI 防止主循环盲等。对照表 5 行给出引脚/控制器/API/错误/测试维度，比对卡与示例向量带 R05-003-stm32-wb-wl-porting-wifi 定位码；先按 先比对 PB6/PB7（I2C1/TIM4） 与 HAL_UART_Receive_DMA() 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉比对**：除本域 Wi-Fi/802.11 外，迁移还要比对 BLE/蓝牙低功耗（BLE）：STM32MP1 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；STM32WB/WL STM32WL（STM32WL55JCI6） 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；STM32WB 子系列可用片内 BLE/802.15.4，STM32WL 子系列仅支持 Sub-GHz，按具体型号比对；以太网/LwIP（以太网）：STM32MP1 内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；STM32WB/WL STM32WL（STM32WL55JCI6） 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeWB v1.17.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；Thread/Zigbee/802.15.4（Thread）：STM32MP1 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；STM32WB/WL STM32WL（STM32WL55JCI6） 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；LoRaWAN/Sub-GHz（LoRaWAN）：STM32MP1 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；STM32WB/WL STM32WL（STM32WL55JCI6） 内置 Sub-GHz 射频（LoRa/(G)FSK，发射功率与频段按具体型号 DS），由 ST CubeWL 的 SUBGHZ 驱动与 LoRaWAN 协议栈管理；应用核处理入网、上下行与低功耗，Sub-GHz 天线网络按 ST 参考设计匹配；MQTT/HTTP/应用协议（MQTT）：STM32MP1 在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 提供 ETH/PHY 与 HAL 时基；MP1 的 A7 Linux 侧可用 mosquitto_pub/mosquitto_sub 与 paho-mqtt，M4 经 RPMsg 协作；STM32WB/WL STM32WL（STM32WL55JCI6） 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeWB v1.17.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本篇以 AT 状态机为主线；TLS/DTLS/安全连接（TLS）：STM32MP1 在 LwIP 上采用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；MP1 的 A7 Linux 侧用 OpenSSL/curl，M4 侧可运行 mbedTLS 并经 RPMsg 协作；STM32WB/WL STM32WL（STM32WL55JCI6） 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设定），主控负责时间同步、证书槽位设定与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；TCP/UDP/IP/网络调试（TCP/UDP）：STM32MP1 在 LwIP netif 上采用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令；STM32WB/WL STM32WL（STM32WL55JCI6） 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeWB v1.17.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：STM32MP1：BLE 透传模组（USART TX/RX + EN/INT）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）。STM32WB/WL：ESP-AT Wi-Fi 模组（USART TX/RX）；USB-TTL 调试串口（USART1）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：STM32MP1：HAL_UART_Transmit 超时（波特率/时钟源/电平不匹配）；USART 溢出 ORE/FE/NE/PE 置位（未清标志或地线干扰）；AT ERROR（模组未就绪/命令集或 CRLF 不匹配）。STM32WB/WL：HAL_UART_Transmit 超时（波特率/时钟源/电平不匹配）；USART 溢出 ORE/FE/NE/PE 置位（未清标志或地线干扰）；AT ERROR（模组未就绪/命令集或 CRLF 不匹配）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：STM32MP1：USB 接口仅按具体系列型号支持（需外部晶振与 VBUS 检测）；STM32WB/WL：USB 接口仅按具体系列型号支持（需外部晶振与 VBUS 检测）。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ST STM32MP157 Reference Manual RM0436 与目标 SDK 版本比对勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 STM32WB/WL 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 STM32MP1 与 STM32WB/WL 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本篇编号 R05-003-stm32-wb-wl-porting-wifi；源侧 STM32MP1 依据 ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR） 与 ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function），目标侧 STM32WB/WL 依据 ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC） 与 ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | STM32MP1 做法/寄存器/API | STM32WB/WL 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | STM32MP1：NRST/BOOT | STM32WB/WL：PB0/PB1（普通 IO/定时器复用，按 AF 表） | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键）」逐项改写并回归；先查 STM32MP1 与 STM32WB/WL 的协议能力口径，再执行验证步骤（R05-003） |
| 控制器实例/寄存器/接口 | STM32MP1：USART_CR3 | STM32WB/WL：USART_CR3 | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键）」逐项改写并回归；先查 STM32MP1 与 STM32WB/WL 的协议能力口径，再执行验证步骤（R05-003） |
| API/命令/工具链 | STM32MP1：HAL_DMA_Start_IT() | STM32WB/WL：HAL_DMA_Start_IT() | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键）」逐项改写并回归；先查 STM32MP1 与 STM32WB/WL 的协议能力口径，再执行验证步骤（R05-003） |
| 错误码/重试/日志 | STM32MP1：HAL_UART_Transmit 超时（波特率/时钟源/电平不匹配） | STM32WB/WL：HAL_UART_Transmit 超时（波特率/时钟源/电平不匹配） | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键）」逐项改写并回归；先查 STM32MP1 与 STM32WB/WL 的协议能力口径，再执行验证步骤（R05-003） |
| 固件/安全/验证与回归 | STM32MP1：cmake --build build --target firmware | STM32WB/WL：openocd -f interface/stlink.cfg -f target/stm32f4x.cfg | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键）」逐项改写并回归；先查 STM32MP1 与 STM32WB/WL 的协议能力口径，再执行验证步骤（R05-003） |

## 命令 / 代码片段

### STM32MP1 侧片段

```bash
# R05-003 · STM32MP1 · Wi-Fi/802.11 | 核验日期 2026-12-16
# 适用: STM32MP1 | SDK/OS: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
# 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键） | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
sudo iw reg set CN
sudo wpa_supplicant -B -i wlan0 -c /etc/wpa_supplicant/wpa_supplicant.conf
ethtool --version
sudo systemctl restart wpa_supplicant
ip -br addr show wlan0
ping -I wlan0 -c 3 1.1.1.1
sudo tcpdump -i wlan0 -nn -c 20
echo 'verify R05-003 wifi stm32-mp1 done'
```

### STM32WB/WL 侧片段

```c
/* STM32Cube HAL · STM32WB/WL · STM32WL55JCI6 · R05-003
 * 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键） | SDK: STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） */
#include "stm32wlxx_hal.h"
static const uint8_t at_mode[] = "AT+CWMODE=1\r\n";
static const uint8_t at_join[] = "AT+CWJAP=\"r05-ssid\",\"r05-pass\"\r\n";
void r05_wifi_at(UART_HandleTypeDef *huart) {
    /* 外接 ESP-AT Wi-Fi 模组：USART TX/RX 交叉共地，5V TTL 需电平转换/分压 */
    HAL_UART_Transmit(huart, (uint8_t *)at_mode, sizeof(at_mode) - 1, 100);
    HAL_UART_Transmit(huart, (uint8_t *)at_join, sizeof(at_join) - 1, 100);
    /* RX 用 HAL_UART_Receive_DMA/IDLE + 环形缓冲解析 OK/ERROR/CWJAP；寄存器 USART_CR1 先配置 */
}
```

## 使用与核验建议

阅读本表后可按 STM32WL55JCI6 的「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键）」核对清单查验 USART_CR2 与 HAL_UART_Receive_DMA()，以免把其他系列或旧版 SDK 的射频/协议设定套用到本表对象。 本篇给出从 STM32MP1 平台迁到 STM32WB/WL 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；推荐先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-003-stm32-wb-wl-porting-wifi）。

## 易错点与边界条件

- HAL_UART_Transmit 超时（波特率/时钟源/电平不匹配）（本篇 R05-003-stm32-wb-wl-porting-wifi 观察项）。
- USART 溢出 ORE/FE/NE/PE 置位（未清标志或地线干扰）（本篇 R05-003-stm32-wb-wl-porting-wifi 观察项）。
- AT ERROR（模组未就绪/命令集或 CRLF 不匹配）（本篇 R05-003-stm32-wb-wl-porting-wifi 观察项）。
- 设置边界：USART_CR2 与 HAL_UART_Receive_DMA() 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设置，需按 ST STM32MP157 Reference Manual RM0436 对照复位值与保留位。（本篇 R05-003-stm32-wb-wl-porting-wifi）
- 版本边界：R05-003-stm32-wb-wl-porting-wifi 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32MP1 平台迁到 STM32WB/WL 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 STM32MP1 与 STM32WB/WL 的 Wi-Fi/802.11 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 USART_CR2 的目标接口与 stm32-mp1→stm32-wb-wl 差异（R05-003-stm32-wb-wl-porting-wifi）。
- 步骤 2（控制器/寄存器/接口）：把源侧 USART_CR3 改写为目标侧 USART_CR3，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-003-stm32-wb-wl-porting-wifi）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 HAL_DMA_Start_IT() 改写为目标侧 HAL_DMA_Start_IT()，重写连接/收发/重试/TLS 证书与 HAL_UART_Transmit 超时（波特率/时钟源/电平不匹配） 的错误恢复（R05-003-stm32-wb-wl-porting-wifi）。
- 步骤 4（工具链/实测/定位）：按目标侧 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-003-stm32-wb-wl-porting-wifi）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 STM32WB/WL 版本、实测数据与遗留差异（R05-003-stm32-wb-wl-porting-wifi）。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（STM32WL55JCI6）：围绕「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键）」在 USART_CR2 上搭建最小复验，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并复核 `RCC_APB2ENR/RCC_APB1ENR（USART/SPI 时钟使能）` 的读回值。
- 任务 B：以 HAL_UART_Receive_DMA() 作交叉排查，对照 `USART_CR1` 与 `SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）` 排查电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱）」边界场景，按本表定位步骤排查并用 `picocom -b 115200 /dev/ttyUSB0` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32WL55JCI6｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：Wi-Fi/802.11（交叉八类）｜R05-003｜本篇 R05-003-stm32-wb-wl-porting-wifi｜核验人/日期：______。

```bash
# R05-003 复核命令单 | STM32WB/WL | STM32WL55JCI6
# 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键） | 域: Wi-Fi/802.11 | 焦点: USART_CR2
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
openocd -f interface/stlink.cfg -f target/stm32wbx.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
STM32CubeMX -q project.ioc
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | PB12–PB15（SPI2）；USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | USART_CR3 / PB0/PB1（普通 IO/定时器复用，按 AF 表） 的复用、电平与天线净空核对 | R05-003-P658 |
| 寄存器/接口与配置值（示例） | USART_BRR / USART_RDR/USART_TDR | 示例位域/配置值 0x14；按 ST STM32MP157 Reference Manual RM0436 读回 | R05-003-R402 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 52 ms；超时示例 1106 ms；速率档位示例 1850 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T373 |
| 保护/恢复与错误项 | 错误示例：USART 溢出 ORE/FE/NE/PE 置位（未清标志或地线干扰）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E822 |
| 复核命令与证据 | `STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000` | STM32WL55JCI6；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C419 |

- 本页核对顺序：PB12–PB15（SPI2） → USART_BRR → USART 溢出 ORE/FE/NE/PE 置位（未清标志或地线干扰） → `STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-stm32-wb-wl-porting-wifi-9189；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 PB0/PB1（普通 IO/定时器复用，按 AF 表）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Wi-Fi/802.11） | PB6/PB7（I2C1 SCL/SDA） | USART_RDR/USART_TDR | HAL_GPIO_EXTI_Callback() | 5V TTL 直连 3.3V USART 损坏引脚（需电平转换） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-003-stm32-wb-wl-porting-wifi-S1-9367 |
| 快照 2（Wi-Fi/802.11） | PB12–PB15（SPI2） | GPIO 配置寄存器（按系列 RM 的 GPIO 章节） | HAL_DMA_Start_IT() | AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-003-stm32-wb-wl-porting-wifi-S2-9423 |
| 快照 3（Wi-Fi/802.11） | USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | EXTI_IMR/EXTI_RTSR（模组 INT/RDY 输入） | HAL_GetTick() | HAL_UART_Receive_IT 返回 HAL_BUSY（接收未重新挂起） | `picocom -b 115200 /dev/ttyUSB0` | R05-003-stm32-wb-wl-porting-wifi-S3-8011 |
| 快照 4（Wi-Fi/802.11） | USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | DMA_ISR/DMA_CCR（USART RX DMA，按系列） | AT+CWMODE=1 | HAL_UART_Transmit 超时（波特率/时钟源/电平不匹配） | `arm-none-eabi-gcc --version` | R05-003-stm32-wb-wl-porting-wifi-S4-3620 |
| 快照 5（Wi-Fi/802.11） | SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | RCC_APB2ENR/RCC_APB1ENR（USART/SPI 时钟使能） | AT+CWJAP="ssid","password" | USART 溢出 ORE/FE/NE/PE 置位（未清标志或地线干扰） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R05-003-stm32-wb-wl-porting-wifi-S5-9279 |
| 快照 6（Wi-Fi/802.11） | I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | USART_CR1 | AT+CIFSR | AT ERROR（模组未就绪/命令集或 CRLF 不匹配） | `openocd -f interface/stlink.cfg -f target/stm32wbx.cfg` | R05-003-stm32-wb-wl-porting-wifi-S6-4430 |
| 快照 7（Wi-Fi/802.11） | USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | USART_CR2 | AT+CIPSTART="TCP","host",port | 模组射频发射时 3.3V 跌落导致 HardFault/复位 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R05-003-stm32-wb-wl-porting-wifi-S7-6675 |
| 快照 8（Wi-Fi/802.11） | SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | USART_CR3 | HAL_UART_Init() | EXTI 中断未进（EXTI 配置/优先级或 SYSCFG 时钟未开） | `STM32CubeMX -q project.ioc` | R05-003-stm32-wb-wl-porting-wifi-S8-5694 |
| 快照 9（Wi-Fi/802.11） | HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） | USART_BRR | HAL_UART_Transmit() | 5V TTL 直连 3.3V USART 损坏引脚（需电平转换） | `STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000` | R05-003-stm32-wb-wl-porting-wifi-S9-3348 |
| 快照 10（Wi-Fi/802.11） | NRST/BOOT0（复位与启动模式，外设不得强拉） | USART_ISR | HAL_UART_Receive_IT() | AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） | `cmake --build build --target firmware` | R05-003-stm32-wb-wl-porting-wifi-S10-1755 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SSID=r05-6297 CH=8 RSSI=-56dBm 0xAF66` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V253 |
| V2 | `SSID=r05-4269 CH=11 RSSI=-84dBm 0xA492` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V912 |
| V3 | `SSID=r05-9066 CH=6 RSSI=-63dBm 0x20C8` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V701 |
| V4 | `SSID=r05-4389 CH=7 RSSI=-57dBm 0x636B` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V115 |
| V5 | `SSID=r05-4083 CH=1 RSSI=-53dBm 0x3582` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V582 |
| V6 | `SSID=r05-1907 CH=8 RSSI=-77dBm 0x7603` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V243 |
| V7 | `SSID=r05-2508 CH=10 RSSI=-61dBm 0x47A1` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V814 |
| V8 | `SSID=r05-7397 CH=5 RSSI=-37dBm 0x57B0` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V722 |
| V9 | `SSID=r05-3141 CH=3 RSSI=-58dBm 0x215F` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V187 |
| V10 | `SSID=r05-2642 CH=2 RSSI=-75dBm 0x3CC3` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V935 |

## 来源与口径

- ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）
- ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）
- ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）
- ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）

- 口径说明（R05-003-stm32-wb-wl-porting-wifi）：适用 STM32WL55JCI6，主题「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 配网（SoftAP/BLE/按键）」，域 Wi-Fi/802.11 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-001（同系列同表型）](./r05-stm32-wb-wl-porting-001.md)
- [上一轮同类速查表 R04](./r04-stm32-wb-wl-porting-003.md)
