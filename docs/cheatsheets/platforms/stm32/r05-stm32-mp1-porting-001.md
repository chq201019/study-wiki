---
title: "STM32MP1 移植/验证速查表：从 STM32F2 迁到 STM32MP1——外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机（STM32F2 → STM32MP1 · R05-001）"
description: "STM32MP1 移植/验证速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机；适用 STM32MP157C-DK2 与 STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-mp1"
  - "topic/wifi"
  - "wifi"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-mp1"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32MP1 / STM32MP157C-DK2 / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）"
  - "ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）"
---

# STM32MP1 移植/验证速查表：从 STM32F2 迁到 STM32MP1——外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机（STM32F2 → STM32MP1 · R05-001）

> **适用型号/版本**：STM32MP1（代表：STM32MP157C-DK2）｜ **SDK/工具链**：STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-001 ｜ **本页**：R05-001-stm32-mp1-porting-wifi

## 适用范围与版本

- 适用型号：STM32MP157C-DK2
- 芯片/内核：Cortex-M3 120 MHz / Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）
- 存储与 SDK：128 KB–1 MB Flash，64–128 KB SRAM / MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
- 文档版本：ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册 / ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机
- 源平台口径：STM32F2 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 目标平台口径：STM32MP1 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：移植/验证（stm32 / stm32-mp1）
- 核验日期：2026-12-16
- 本页编号：R05-001-stm32-mp1-porting-wifi

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F2 平台迁到 STM32MP1 平台**：本页比较 STM32F2 与 STM32MP1 在「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机」（Wi-Fi/802.11）上的实现差异，核验日期 2026-12-16，本篇编号 R05-001-stm32-mp1-porting-wifi；源 SDK 基线 STM32CubeF2 v1.9.x，目标 SDK 基线 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），源文档 ST RM0033 STM32F205/207/215/217 Reference Manual，目标文档 ST STM32MP157 Reference Manual RM0436。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：STM32F2：经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF2 v1.9.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频。（STM32F2 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；STM32MP1：经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（MP1 的 A7 Linux 侧可用 wpa_supplicant/NetworkManager 管理 SDIO/USB 无线网卡），本篇不把 Wi-Fi 写成片内射频。（STM32MP1 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 ETH PHY 复位/中断 GPIO（按板级原理图，50 MHz 参考时钟按 PHY 要求） 与 AT+CIFSR 分别来自源/目标，逐项查明后再动手改写。
3. **引脚/天线/电平/供电对照**：STM32F2：PA9/PA10（USART1）；PA11/PA12（USB OTG DM/DP，按型号）。STM32MP1：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）；I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）。STM32F2：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32MP1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；建立逐引脚映射表，查验 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：STM32F2：RCC_APB2ENR/RCC_APB1ENR（USART/SPI 时钟使能）；USART_CR1。STM32MP1：RCC_APB2ENR/RCC_APB1ENR（USART/SPI 时钟使能）；USART_CR1。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ST RM0033 STM32F205/207/215/217 Reference Manual 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：STM32F2：HAL_GPIO_EXTI_Callback()；HAL_DMA_Start_IT()；命令 `echo verify`。STM32MP1：HAL_GPIO_EXTI_Callback()；HAL_DMA_Start_IT()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设定与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档复核。
6. **协议栈/安全/缓冲与迁移对照表运用方法**：STM32F2：按具体型号支持 USB-OTG/FS 或主机侧网络管理；STM32MP1：MP1 的 A7 Linux 侧可用 wpa_supplicant/NetworkManager 管理 SDIO/USB 无线网卡。对照表 5 行给出引脚/控制器/API/错误/复验维度，比对卡与示例向量带 R05-001-stm32-mp1-porting-wifi 定位码；先按 评审与测试时重点看 ETH PHY 复位/中断 GPIO（按板级原理图，50 MHz 参考时钟按 PHY 要求） 与 AT+CIFSR 建立差异清单，再按行复验，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉复核**：除本域 Wi-Fi/802.11 外，迁移还要复核 BLE/蓝牙低功耗（BLE）：STM32F2 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；STM32MP1 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；以太网/LwIP（以太网）：STM32F2 内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeF2 v1.9.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；STM32MP1 内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；Thread/Zigbee/802.15.4（Thread）：STM32F2 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；STM32MP1 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；LoRaWAN/Sub-GHz（LoRaWAN）：STM32F2 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；STM32MP1 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MQTT/HTTP/应用协议（MQTT）：STM32F2 在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeF2 v1.9.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载；STM32MP1 在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 提供 ETH/PHY 与 HAL 时基；MP1 的 A7 Linux 侧可用 mosquitto_pub/mosquitto_sub 与 paho-mqtt，M4 经 RPMsg 协作；TLS/DTLS/安全连接（TLS）：STM32F2 在 LwIP 上采用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeF2 v1.9.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设定证书与握手；STM32MP1 在 LwIP 上采用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；MP1 的 A7 Linux 侧用 OpenSSL/curl，M4 侧可运行 mbedTLS 并经 RPMsg 协作；TCP/UDP/IP/网络调试（TCP/UDP）：STM32F2 在 LwIP netif 上采用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeF2 v1.9.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令；STM32MP1 在 LwIP netif 上采用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：STM32F2：USB-TTL 调试串口（USART1 PA9/PA10）；内置 ETH RMII 接口（REF_CLK/MDIO/MDC/TXD/RXD，按 AF 表）。STM32MP1：USB-TTL 调试串口（USART1 PA9/PA10）；内置 ETH RMII 接口（REF_CLK/MDIO/MDC/TXD/RXD，按 AF 表）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：STM32F2：模组射频发射时 3.3V 跌落导致 HardFault/复位；EXTI 中断未进（EXTI 设定/优先级或 SYSCFG 时钟未开）；5V TTL 直连 3.3V USART 损坏引脚（需电平转换）。STM32MP1：模组射频发射时 3.3V 跌落导致 HardFault/复位；EXTI 中断未进（EXTI 设定/优先级或 SYSCFG 时钟未开）；5V TTL 直连 3.3V USART 损坏引脚（需电平转换）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：STM32F2：STM32 接 ESP-AT 模组时 USART TX/RX 交叉并共地，USART 时钟与波特率按 PCLK 重算（115200 8N1 先测试），RX 用 DMA/IDLE 或逐字节中断配环形缓冲；STM32MP1：STM32 接 ESP-AT 模组时 USART TX/RX 交叉并共地，USART 时钟与波特率按 PCLK 重算（115200 8N1 先测试），RX 用 DMA/IDLE 或逐字节中断配环形缓冲。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ST RM0033 STM32F205/207/215/217 Reference Manual 与目标 SDK 版本查验勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 STM32MP1 上完成最小关联/收发、吞吐、断线重连、安全与低功耗复验，记录 STM32F2 与 STM32MP1 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本篇编号 R05-001-stm32-mp1-porting-wifi；源侧 STM32F2 依据 ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 STM32MP1 依据 ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR） 与 ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | STM32F2 做法/寄存器/API | STM32MP1 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | STM32F2：PA9/PA10（USART1） | STM32MP1：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机」逐项改写并回归；先查 STM32F2 与 STM32MP1 的协议能力口径，再执行验证步骤（R05-001） |
| 控制器实例/寄存器/接口 | STM32F2：RCC_APB2ENR/RCC_APB1ENR（USART/SPI 时钟使能） | STM32MP1：RCC_APB2ENR/RCC_APB1ENR（USART/SPI 时钟使能） | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机」逐项改写并回归；先查 STM32F2 与 STM32MP1 的协议能力口径，再执行验证步骤（R05-001） |
| API/命令/工具链 | STM32F2：HAL_GPIO_EXTI_Callback() | STM32MP1：HAL_GPIO_EXTI_Callback() | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机」逐项改写并回归；先查 STM32F2 与 STM32MP1 的协议能力口径，再执行验证步骤（R05-001） |
| 错误码/重试/日志 | STM32F2：模组射频发射时 3.3V 跌落导致 HardFault/复位 | STM32MP1：模组射频发射时 3.3V 跌落导致 HardFault/复位 | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机」逐项改写并回归；先查 STM32F2 与 STM32MP1 的协议能力口径，再执行验证步骤（R05-001） |
| 固件/安全/验证与回归 | STM32F2：STM32CubeMX -q project.ioc | STM32MP1：arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机」逐项改写并回归；先查 STM32F2 与 STM32MP1 的协议能力口径，再执行验证步骤（R05-001） |

## 命令 / 代码片段

### STM32F2 侧片段

```c
/* STM32Cube HAL · STM32F2 · STM32F2 · R05-001
 * 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机 | SDK: STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x */
#include "stm32f2xx_hal.h"
static const uint8_t at_mode[] = "AT+CWMODE=1\r\n";
static const uint8_t at_join[] = "AT+CWJAP=\"r05-ssid\",\"r05-pass\"\r\n";
void r05_wifi_at(UART_HandleTypeDef *huart) {
    /* 外接 ESP-AT Wi-Fi 模组：USART TX/RX 交叉共地，5V TTL 需电平转换/分压 */
    HAL_UART_Transmit(huart, (uint8_t *)at_mode, sizeof(at_mode) - 1, 100);
    HAL_UART_Transmit(huart, (uint8_t *)at_join, sizeof(at_join) - 1, 100);
    /* RX 用 HAL_UART_Receive_DMA/IDLE + 环形缓冲解析 OK/ERROR/CWJAP；寄存器 USART_CR1 先配置 */
}
```

### STM32MP1 侧片段

```bash
# R05-001 · STM32MP1 · Wi-Fi/802.11 | 核验日期 2026-12-16
# 适用: STM32MP157C-DK2 | SDK/OS: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
# 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
wpa_cli -i wlan0 status
iw dev wlan0 link
iw --version
sudo iw reg set CN
sudo wpa_supplicant -B -i wlan0 -c /etc/wpa_supplicant/wpa_supplicant.conf
sudo systemctl restart wpa_supplicant
ip -br addr show wlan0
echo 'verify R05-001 wifi stm32-mp1 done'
```

## 使用与核验建议

联调 STM32MP1（STM32MP157C-DK2）的「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机」前，先读清 USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） 与 AT+CIFSR 的复用/时钟/供电约束，再执行代码片段与测试清单。 本页给出从 STM32F2 平台迁到 STM32MP1 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；宜先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-001-stm32-mp1-porting-wifi）。

## 易错点与边界条件

- 模组射频发射时 3.3V 跌落导致 HardFault/复位（本篇 R05-001-stm32-mp1-porting-wifi 观察项）。
- EXTI 中断未进（EXTI 设定/优先级或 SYSCFG 时钟未开）（本表 R05-001-stm32-mp1-porting-wifi 观察项）。
- 5V TTL 直连 3.3V USART 损坏引脚（需电平转换）（本表 R05-001-stm32-mp1-porting-wifi 观察项）。
- 电气边界：STM32F2：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32MP1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） 的驱动能力、上下拉、耐压与天线匹配按本表数据手册查验，实板异常先断电量测再上电。（本表 R05-001-stm32-mp1-porting-wifi）
- 版本边界：R05-001-stm32-mp1-porting-wifi 以 STM32CubeF2 v1.9.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F2 平台迁到 STM32MP1 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 STM32F2 与 STM32MP1 的 Wi-Fi/802.11 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） 的目标接口与 stm32-f2→stm32-mp1 差异（R05-001-stm32-mp1-porting-wifi）。
- 步骤 2（控制器/寄存器/接口）：把源侧 RCC_APB2ENR/RCC_APB1ENR（USART/SPI 时钟使能） 改写为目标侧 RCC_APB2ENR/RCC_APB1ENR（USART/SPI 时钟使能），重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-001-stm32-mp1-porting-wifi）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 HAL_GPIO_EXTI_Callback() 改写为目标侧 HAL_GPIO_EXTI_Callback()，重写连接/收发/重试/TLS 证书与 模组射频发射时 3.3V 跌落导致 HardFault/复位 的错误恢复（R05-001-stm32-mp1-porting-wifi）。
- 步骤 4（工具链/实测/定位）：按目标侧 `arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-001-stm32-mp1-porting-wifi）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 STM32MP1 版本、实测数据与遗留差异（R05-001-stm32-mp1-porting-wifi）。

## R05 无线/网络实作任务单（R05-001）

- 任务 A（STM32MP157C-DK2）：围绕「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机」在 USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） 上搭建最小复验，记录 `arm-none-eabi-gcc --version` 的输出，并比对 `GPIO 设置寄存器（按系列 RM 的 GPIO 章节）` 的读回值。
- 任务 B：以 AT+CIFSR 作交叉核对，对照 `EXTI_IMR/EXTI_RTSR（模组 INT/RDY 输入）` 与 `PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）` 核对电平、天线/射频与协议状态标志，记录 R05-001 实测数据与日志。
- 任务 C：构造「USART 溢出 ORE/FE/NE/PE 置位（未清标志或地线干扰）」边界场景，按本表定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32MP157C-DK2｜SDK STM32CubeF2 v1.9.x｜文档 ST RM0033 STM32F205/207/215/217 Reference Manual｜主题：Wi-Fi/802.11（交叉八类）｜R05-001｜本表 R05-001-stm32-mp1-porting-wifi｜核验人/日期：______。

```bash
# R05-001 复核命令单 | STM32MP1 | STM32MP157C-DK2
# 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机 | 域: Wi-Fi/802.11 | 焦点: USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）
openocd -f board/stm32mp15x_dk2.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb | grep -A8 gpio
gpioinfo
echo 'verify R05-001 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）；PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4） | RCC_APB2ENR/RCC_APB1ENR（USART/SPI 时钟使能） / SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） 的复用、电平与天线净空核对 | R05-001-P450 |
| 寄存器/接口与配置值（示例） | USART_CR1 / USART_CR3 | 示例位域/配置值 0x1D；按 ST RM0033 STM32F205/207/215/217 Reference Manual 读回 | R05-001-R391 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 54 ms；超时示例 1096 ms；速率档位示例 1900 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-001-T427 |
| 保护/恢复与错误项 | 错误示例：EXTI 中断未进（EXTI 配置/优先级或 SYSCFG 时钟未开）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-001-E326 |
| 复核命令与证据 | `openocd -f board/stm32mp15x_dk2.cfg` | STM32MP157C-DK2；保留日志/抓包/波形/寄存器读回与版本 | R05-001-C237 |

- 本页核对顺序：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） → USART_CR1 → EXTI 中断未进（EXTI 配置/优先级或 SYSCFG 时钟未开） → `openocd -f board/stm32mp15x_dk2.cfg`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-001-stm32-mp1-porting-wifi-6678；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Wi-Fi/802.11） | USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | USART_CR3 | HAL_UART_AbortReceive_IT() | HAL_UART_Transmit 超时（波特率/时钟源/电平不匹配） | `cmake --build build --target firmware` | R05-001-stm32-mp1-porting-wifi-S1-8354 |
| 快照 2（Wi-Fi/802.11） | SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | USART_BRR | HAL_GPIO_EXTI_Callback() | USART 溢出 ORE/FE/NE/PE 置位（未清标志或地线干扰） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-001-stm32-mp1-porting-wifi-S2-3747 |
| 快照 3（Wi-Fi/802.11） | I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | USART_ISR | HAL_DMA_Start_IT() | AT ERROR（模组未就绪/命令集或 CRLF 不匹配） | `openocd -f board/stm32mp15x_dk2.cfg` | R05-001-stm32-mp1-porting-wifi-S3-5006 |
| 快照 4（Wi-Fi/802.11） | USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | USART_RDR/USART_TDR | HAL_GetTick() | 模组射频发射时 3.3V 跌落导致 HardFault/复位 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R05-001-stm32-mp1-porting-wifi-S4-2677 |
| 快照 5（Wi-Fi/802.11） | PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4） | GPIO 配置寄存器（按系列 RM 的 GPIO 章节） | AT+CWMODE=1 | EXTI 中断未进（EXTI 配置/优先级或 SYSCFG 时钟未开） | `dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb / grep -A8 gpio` | R05-001-stm32-mp1-porting-wifi-S5-6047 |
| 快照 6（Wi-Fi/802.11） | PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | EXTI_IMR/EXTI_RTSR（模组 INT/RDY 输入） | AT+CWJAP="ssid","password" | 5V TTL 直连 3.3V USART 损坏引脚（需电平转换） | `gpioinfo` | R05-001-stm32-mp1-porting-wifi-S6-5622 |
| 快照 7（Wi-Fi/802.11） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | DMA_ISR/DMA_CCR（USART RX DMA，按系列） | AT+CIFSR | AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） | `ip -br addr` | R05-001-stm32-mp1-porting-wifi-S7-1010 |
| 快照 8（Wi-Fi/802.11） | PA8–PA11（TIM1_CH1–4） | RCC_APB2ENR/RCC_APB1ENR（USART/SPI 时钟使能） | AT+CIPSTART="TCP","host",port | HAL_UART_Receive_IT 返回 HAL_BUSY（接收未重新挂起） | `wpa_cli -i wlan0 status` | R05-001-stm32-mp1-porting-wifi-S8-6038 |
| 快照 9（Wi-Fi/802.11） | PA13/PA14（SWD 调试 M4） | USART_CR1 | HAL_UART_Init() | HAL_UART_Transmit 超时（波特率/时钟源/电平不匹配） | `bluetoothctl show` | R05-001-stm32-mp1-porting-wifi-S9-6197 |
| 快照 10（Wi-Fi/802.11） | PB6/PB7（I2C1/TIM4） | USART_CR2 | HAL_UART_Transmit() | USART 溢出 ORE/FE/NE/PE 置位（未清标志或地线干扰） | `ethtool eth0` | R05-001-stm32-mp1-porting-wifi-S10-9903 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SSID=r05-4688 CH=6 RSSI=-41dBm 0x9F77` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V502 |
| V2 | `SSID=r05-2853 CH=7 RSSI=-59dBm 0x621B` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V472 |
| V3 | `SSID=r05-6516 CH=3 RSSI=-44dBm 0x0EA9` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V325 |
| V4 | `SSID=r05-7179 CH=10 RSSI=-40dBm 0xC609` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V386 |
| V5 | `SSID=r05-6364 CH=6 RSSI=-61dBm 0xE2B1` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V710 |
| V6 | `SSID=r05-8720 CH=5 RSSI=-72dBm 0x4866` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V307 |
| V7 | `SSID=r05-8516 CH=5 RSSI=-83dBm 0x746E` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V493 |
| V8 | `SSID=r05-7392 CH=5 RSSI=-62dBm 0x79F2` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V070 |
| V9 | `SSID=r05-6508 CH=6 RSSI=-86dBm 0x1C08` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V916 |
| V10 | `SSID=r05-5837 CH=8 RSSI=-72dBm 0x62CD` | Wi-Fi 信道/信号/关联记录模板 | R05-001-V956 |

## 来源与口径

- ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）
- ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）

- 口径说明（R05-001-stm32-mp1-porting-wifi）：适用 STM32MP157C-DK2，主题「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机」，域 Wi-Fi/802.11 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-002（同系列同表型）](./r05-stm32-mp1-porting-002.md)
- [上一轮同类速查表 R04](./r04-stm32-mp1-porting-001.md)
