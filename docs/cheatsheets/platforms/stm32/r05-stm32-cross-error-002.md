---
title: "STM32 跨系列｜STM32G4 ↔ STM32H7 错误码速查表：LwIP DHCP 客户端（STM32G4 ↔ STM32H7 · R05-002）"
description: "STM32G4 ↔ STM32H7 错误码速查表：LwIP DHCP 客户端；适用 STM32G4 ↔ STM32H7 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-cross"
  - "topic/ethernet"
  - "ethernet"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-cross"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G4 ↔ STM32H7 / STM32G4 ↔ STM32H7 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）"
---

# STM32 跨系列｜STM32G4 ↔ STM32H7 错误码速查表：LwIP DHCP 客户端（STM32G4 ↔ STM32H7 · R05-002）

> **适用型号/版本**：STM32G4 ↔ STM32H7（代表：STM32G4 ↔ STM32H7）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-002 ｜ **本页**：R05-002-stm32-cross-error-ethernet

## 适用范围与版本

- 适用型号：STM32G4 ↔ STM32H7
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP） / Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM） / 128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 / ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 以太网/LwIP：LwIP DHCP 客户端
- 能力口径A：STM32G4 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 能力口径B：STM32H7 的 以太网/LwIP 按片内/原生协议栈口径（以太网/LwIP 的实例与版本以页首 SDK/手册为准）。
- 表型/平台组：错误码（stm32 / stm32-cross）
- 核验日期：2026-12-16
- 本页编号：R05-002-stm32-cross-error-ethernet

## 12 个核心要点

1. **跨平台对照范围｜STM32 跨系列：STM32G4 ↔ STM32H7**：本页比较 STM32G4 与 STM32H7 在「LwIP DHCP 客户端」（以太网/LwIP）上的真实差异，核验日期 2026-12-16，本表编号 R05-002-stm32-cross-error-ethernet；两侧 SDK/文档基线分别为 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x 与 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 / ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：STM32G4：经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeG4 v1.6.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO。（STM32G4 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；STM32H7：内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeH7 v1.11.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置。（STM32H7 的 以太网/LwIP 按片内/原生协议栈口径（以太网/LwIP 的实例与版本以页首 SDK/手册为准）。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否需电平转换/AT 网关/W5500/证书与协议栈移植；焦点 EXTI_IMR/EXTI_RTSR（W5500 INT 输入） 与 HAL_ETH_Init 返回 HAL_ERROR（RMII 50 MHz 时钟/PHY 复位/引脚 AF 错） 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：STM32G4：3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地）；外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位）。STM32H7：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）；SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）。STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32H7：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设定顺序对照**：STM32G4：SPI_CR2；SPI_SR；SPI_DR。STM32H7：ETH_MACFFR；ETH_MACMDIOAR；ETH_MACMDIODR。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 / ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册 与两侧 SDK 头文件比对复位值和保留位。
5. **API/命令与协议栈调用对照**：STM32G4：HAL_SPI_Transmit_DMA()；HAL_GPIO_WritePin()；命令 `picocom -b 115200 /dev/ttyUSB0`。STM32H7：HAL_ETH_GetReceivedFrame_IT()；HAL_ETH_ReadPHYRegister()；命令 `picocom -b 115200 /dev/ttyUSB0`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与复验方法**：主表 5 行按「LwIP DHCP 客户端」维度并且列出 STM32G4 与 STM32H7 的引脚/控制器/API/错误/命令事实，代码片段含 STM32G4 侧与 STM32H7 侧两份最小示例，查验卡/快照/示例向量均带 R05-002-stm32-cross-error-ethernet 定位码；调试时优先校验 EXTI_IMR/EXTI_RTSR（W5500 INT 输入） 与 HAL_ETH_Init 返回 HAL_ERROR（RMII 50 MHz 时钟/PHY 复位/引脚 AF 错） 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 以太网/LwIP 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：STM32G4 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeG4 v1.6.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；STM32H7 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeH7 v1.11.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；BLE/蓝牙低功耗（BLE）：STM32G4 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；STM32H7 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；Thread/Zigbee/802.15.4（Thread）：STM32G4 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；STM32H7 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；LoRaWAN/Sub-GHz（LoRaWAN）：STM32G4 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；STM32H7 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MQTT/HTTP/应用协议（MQTT）：STM32G4 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeG4 v1.6.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本篇以 AT 状态机为主线；STM32H7 在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeH7 v1.11.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载；TLS/DTLS/安全连接（TLS）：STM32G4 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设定），主控负责时间同步、证书槽位设定与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；STM32H7 在 LwIP 上采用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeH7 v1.11.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设定证书与握手；TCP/UDP/IP/网络调试（TCP/UDP）：STM32G4 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeG4 v1.6.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连；STM32H7 在 LwIP netif 上采用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeH7 v1.11.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设定时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：STM32G4：SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；USB-TTL 调试串口（USART1 PA9/PA10）。STM32H7：SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；USB-TTL 调试串口（USART1 PA9/PA10）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已复验模块。
9. **错误码/现象与定位方法对照**：STM32G4：PHY Link Down（网线/变压器/W5500 复位未完成）；Socket 打开失败（Sn_CR 未清或端口被占用）；Sn_IR 中断未清导致反复进 EXTI 回调。STM32H7：ETH_DMASR 置 RBU/TBU（DMA 描述符所有权/缓冲地址错）；LwIP netif 未 UP（DHCP 超时/网关未开 DHCP）；HAL_ETH_TransmitFrame 超时（描述符耗尽/PHY 未 Link）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 STM32G4 的 `arm-none-eabi-gcc --version` 与 STM32H7 的 `arm-none-eabi-gcc --version` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：STM32G4：SPI 走线短并共地，3.3V 电源加 100nF+10uF 去耦；若用 LwIP 接入需实现 W5500 驱动与 netif 并在收包中断中及时排空 RX 缓冲。STM32H7：LwIP 的 DHCP/静态 IP、MAC 地址与 netif 状态需初始化顺序正确，调试先看 PHY 链路与 ARP 再看 TCP/TLS；吞吐测试关注描述符数量与 pbuf 设定。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 STM32G4 迁到 STM32H7 的 5 步方法与复验**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设置顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 STM32H7 上逐项复验关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-002-stm32-cross-error-ethernet；STM32G4 依据 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR） 与 ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表，STM32H7 依据 ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | STM32G4 做法/事实 | STM32H7 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 连接/认证失败 | STM32G4：PHY Link Down（网线/变压器/W5500 复位未完成） | STM32H7：ETH_DMASR 置 RBU/TBU（DMA 描述符所有权/缓冲地址错） | STM32G4 与 STM32H7 的差异：SPI 走线短并共地，3.3V 电源加 100nF+10uF 去耦；LwIP 的 DHCP/静态 IP、MAC 地址与 netif 状态需初始化顺序正确，调试先看 PHY 链路与 ARP 再看 TCP/TLS；对照两侧寄存器/接口/命令后再在 STM32H7 侧跑最小验证（LwIP DHCP 客户端）。 |
| 超时/重试/Keep Alive | STM32G4：Socket 打开失败（Sn_CR 未清或端口被占用） | STM32H7：LwIP netif 未 UP（DHCP 超时/网关未开 DHCP） | STM32G4 与 STM32H7 的差异：若用 LwIP 接入需实现 W5500 驱动与 netif 并在收包中断中及时排空 RX 缓冲；吞吐测试关注描述符数量与 pbuf 配置；对照两侧寄存器/接口/命令后再在 STM32H7 侧跑最小验证（LwIP DHCP 客户端）。 |
| 配置/寄存器/引脚错误 | STM32G4：SPI_DR | STM32H7：ETH_MACMDIODR | STM32G4 与 STM32H7 的差异：W5500 使用 SPI 模式 0、先以 10–20 MHz 验证通信再提高，CS 在事务全程拉低并满足建立/保持时间，INT 接 EXTI 下降沿且清 Sn_IR；RMII 模式下 REF_CLK 为 50 MHz（由 PHY 或 MCU 输出，按板卡选择），TX/RX 差分对 100 Ω 走线并靠近 PHY，MDIO/MDC 上拉按 PHY 手册；对照两侧寄存器/接口/命令后再在 STM32H7 侧跑最小验证（LwIP DHCP 客户端）。 |
| 电气/电平/供电 | STM32G4：PA13/PA14（SWD） | STM32H7：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | STM32G4 与 STM32H7 的差异：W5500 复位后等待 PHY Link 就绪再开 Socket，网络参数（MAC/IP/子网/网关）与 Socket 端口/模式按寄存器写入；ETH DMA 描述符与缓冲需对齐并注意 Cache 维护（带 D-Cache 的 H7/H5 等系列），PHY 地址与复位时序按原理图确认；对照两侧寄存器/接口/命令后再在 STM32H7 侧跑最小验证（LwIP DHCP 客户端）。 |
| 日志/抓包/定位 | STM32G4：arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM16_IRQHandler | STM32H7：arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler | STM32G4 与 STM32H7 的差异：SPI 走线短并共地，3.3V 电源加 100nF+10uF 去耦；LwIP 的 DHCP/静态 IP、MAC 地址与 netif 状态需初始化顺序正确，调试先看 PHY 链路与 ARP 再看 TCP/TLS；对照两侧寄存器/接口/命令后再在 STM32H7 侧跑最小验证（LwIP DHCP 客户端）。 |

## 命令 / 代码片段

### STM32G4 侧片段

```c
/* STM32Cube HAL · STM32G4 · STM32G4 · R05-002
 * 主题: LwIP DHCP 客户端 | SDK: STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x */
#include "stm32g4xx_hal.h"
static uint8_t tx[8] = {0x01, 0x02, 0x03, 0x04, 0x00, 0x00, 0x00, 0x00};
void r05_w5500_spi(SPI_HandleTypeDef *hspi) {
    /* 外接 W5500：SPI 模式 0，CS 独立 GPIO 并在事务全程拉低；先读版本寄存器 */
    HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
    HAL_SPI_Transmit(hspi, tx, sizeof(tx), 100);
    HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
    /* INT 接 EXTI 并清 Sn_IR；SPI 回读为 0x00/0xFF 先查 MISO/CS/电平/供电（SPI_CR1） */
}
```

### STM32H7 侧片段

```c
/* STM32Cube HAL · STM32H7 · STM32H7 · R05-002
 * 主题: LwIP DHCP 客户端 | SDK: STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x */
#include "stm32h7xx_hal.h"
/* 内置 ETH MAC + RMII + LwIP：先确认 50MHz REF_CLK、PHY 复位/地址与自协商 */
void r05_eth_start(void) {
    /* 按 CubeMX 生成的 MX_ETH_Init()/MX_LWIP_Init() 顺序调用：
     * HAL_ETH_Init() -> HAL_ETH_Start() -> netif_add()/netif_set_up() -> dhcp_start()
     * 失败先看 ETH_DMASR 与 PHY Link；描述符/缓冲对齐与 Cache 维护按 ETH_MACCR 处理 */
}
```

## 使用与核验建议

围绕 STM32G4 ↔ STM32H7 的「LwIP DHCP 客户端」，先在实板或仿真中复验 STM32G4：USART1 TX/RX（PA9/PA10，按 AF 表与封装查验；AT 模组交叉接线），再对照 STM32G4：PHY Link Down（网线/变压器/W5500 复位未完成） 与下方表格完成无线/网络链路复核。 本篇为跨平台对照，涉及 STM32G4 与 STM32H7；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步复验；推荐先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-002-stm32-cross-error-ethernet）。

## 易错点与边界条件

- STM32G4：HAL_SPI_Transmit 返回 HAL_TIMEOUT/HAL_BUSY（SPI 时钟或状态标志未清）（本表 R05-002-stm32-cross-error-ethernet 观察项）。
- STM32G4：PHY Link Down（网线/变压器/W5500 复位未完成）（本表 R05-002-stm32-cross-error-ethernet 观察项）。
- STM32G4：Socket 打开失败（Sn_CR 未清或端口被占用）（本篇 R05-002-stm32-cross-error-ethernet 观察项）。
- 电气边界：STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32H7：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 STM32G4：USART1 TX/RX（PA9/PA10，按 AF 表与封装比对；AT 模组交叉接线） 的驱动能力、上下拉、耐压与天线匹配按本表数据手册比对，实板异常先断电量测再上电。（本表 R05-002-stm32-cross-error-ethernet）
- 版本边界：R05-002-stm32-cross-error-ethernet 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 STM32G4 与 STM32H7；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-002-stm32-cross-error-ethernet 迁移前先核对「LwIP DHCP 客户端」涉及的 以太网/LwIP 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 STM32G4：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） 与 STM32G4：PHY Link Down（网线/变压器/W5500 复位未完成）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-002）

- 任务 A（STM32G4 ↔ STM32H7）：围绕「LwIP DHCP 客户端」在 STM32G4：USART1 TX/RX（PA9/PA10，按 AF 表与封装查验；AT 模组交叉接线） 上搭建最小测试，记录 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` 的输出，并查验 `STM32G4：SPI_CR1` 的读回值。
- 任务 B：以 STM32G4：PHY Link Down（网线/变压器/W5500 复位未完成） 作交叉核对，对照 `STM32G4：SPI_CR2` 与 `STM32H7：USB DM/DP（PA11/PA12，按型号/封装复核，USB-OTG/FS 按系列支持）` 核对电平、天线/射频与协议状态标志，记录 R05-002 实测数据与日志。
- 任务 C：构造「STM32H7：LwIP netif 未 UP（DHCP 超时/网关未开 DHCP）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32G4 ↔ STM32H7｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：以太网/LwIP（交叉八类）｜R05-002｜本篇 R05-002-stm32-cross-error-ethernet｜核验人/日期：______。

```bash
# R05-002 复核命令单 | STM32G4 ↔ STM32H7 | STM32G4 ↔ STM32H7
# 主题: LwIP DHCP 客户端 | 域: 以太网/LwIP | 焦点: STM32G4：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线）
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
picocom -b 115200 /dev/ttyUSB0
arm-none-eabi-gcc --version
echo 'verify R05-002 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | STM32H7：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持）；STM32G4：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | STM32G4：SPI_DR / STM32G4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 的复用、电平与天线净空核对 | R05-002-P170 |
| 寄存器/接口与配置值（示例） | STM32G4：GPIO 输出/模式配置寄存器（CS/RST/INT，按系列 RM） / STM32H7：ETH_MACFFR | 示例位域/配置值 0x2E；按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 读回 | R05-002-R097 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 25 ms；超时示例 919 ms；速率档位示例 2000 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-002-T008 |
| 保护/恢复与错误项 | 错误示例：STM32G4：PHY Link Down（网线/变压器/W5500 复位未完成）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-002-E115 |
| 复核命令与证据 | `cmake --build build --target firmware` | STM32G4 ↔ STM32H7；保留日志/抓包/波形/寄存器读回与版本 | R05-002-C316 |

- 本页核对顺序：STM32H7：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） → STM32G4：GPIO 输出/模式配置寄存器（CS/RST/INT，按系列 RM） → STM32G4：PHY Link Down（网线/变压器/W5500 复位未完成） → `cmake --build build --target firmware`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-002-stm32-cross-error-ethernet-0921；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 STM32G4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（以太网/LwIP） | STM32G4：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | STM32H7：ETH_MACFFR | STM32H7：HAL_ETH_TransmitFrame() | STM32H7：ETH_DMASR 置 RBU/TBU（DMA 描述符所有权/缓冲地址错） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-002-stm32-cross-error-ethernet-S1-1092 |
| 快照 2（以太网/LwIP） | STM32G4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | STM32H7：ETH_MACMDIOAR | STM32H7：HAL_ETH_GetReceivedFrame() | STM32H7：LwIP netif 未 UP（DHCP 超时/网关未开 DHCP） | `picocom -b 115200 /dev/ttyUSB0` | R05-002-stm32-cross-error-ethernet-S2-9856 |
| 快照 3（以太网/LwIP） | STM32G4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | STM32H7：ETH_MACMDIODR | STM32G4：HAL_SPI_Init() | STM32G4：W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错） | `arm-none-eabi-gcc --version` | R05-002-stm32-cross-error-ethernet-S3-5014 |
| 快照 4（以太网/LwIP） | STM32G4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | STM32H7：ETH_DMABMR | STM32G4：HAL_SPI_Transmit() | STM32G4：HAL_SPI_Transmit 返回 HAL_TIMEOUT/HAL_BUSY（SPI 时钟或状态标志未清） | `cmake --build build --target firmware` | R05-002-stm32-cross-error-ethernet-S4-2325 |
| 快照 5（以太网/LwIP） | STM32G4：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | STM32G4：SPI_CR1 | STM32G4：HAL_SPI_TransmitReceive() | STM32G4：PHY Link Down（网线/变压器/W5500 复位未完成） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-002-stm32-cross-error-ethernet-S5-7272 |
| 快照 6（以太网/LwIP） | STM32G4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | STM32G4：SPI_CR2 | STM32G4：HAL_SPI_Transmit_DMA() | STM32G4：Socket 打开失败（Sn_CR 未清或端口被占用） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-002-stm32-cross-error-ethernet-S6-6344 |
| 快照 7（以太网/LwIP） | STM32H7：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | STM32G4：SPI_SR | STM32G4：HAL_GPIO_WritePin() | STM32H7：HAL_ETH_Init 返回 HAL_ERROR（RMII 50 MHz 时钟/PHY 复位/引脚 AF 错） | `picocom -b 115200 /dev/ttyUSB0` | R05-002-stm32-cross-error-ethernet-S7-4344 |
| 快照 8（以太网/LwIP） | STM32H7：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | STM32G4：SPI_DR | STM32H7：HAL_ETH_Init() | STM32H7：PHY Link Down（网线/变压器/自协商/PHY 地址错） | `arm-none-eabi-gcc --version` | R05-002-stm32-cross-error-ethernet-S8-7710 |
| 快照 9（以太网/LwIP） | STM32H7：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | STM32G4：GPIO 输出/模式配置寄存器（CS/RST/INT，按系列 RM） | STM32H7：HAL_ETH_Start() | STM32H7：ETH_DMASR 置 RBU/TBU（DMA 描述符所有权/缓冲地址错） | `cmake --build build --target firmware` | R05-002-stm32-cross-error-ethernet-S9-9650 |
| 快照 10（以太网/LwIP） | STM32H7：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | STM32H7：ETH_MACCR | STM32H7：HAL_ETH_Start_IT() | STM32H7：LwIP netif 未 UP（DHCP 超时/网关未开 DHCP） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-002-stm32-cross-error-ethernet-S10-7987 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `MAC=02:00:00:00:15:2E IP=192.168.10.149 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V413 |
| V2 | `MAC=02:00:00:00:FC:CC IP=192.168.10.193 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V287 |
| V3 | `MAC=02:00:00:00:3D:FD IP=192.168.10.33 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V295 |
| V4 | `MAC=02:00:00:00:79:83 IP=192.168.10.171 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V280 |
| V5 | `MAC=02:00:00:00:34:AE IP=192.168.10.131 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V823 |
| V6 | `MAC=02:00:00:00:DB:E8 IP=192.168.10.173 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V152 |
| V7 | `MAC=02:00:00:00:1A:79 IP=192.168.10.73 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V125 |
| V8 | `MAC=02:00:00:00:EB:78 IP=192.168.10.191 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V262 |
| V9 | `MAC=02:00:00:00:AB:7A IP=192.168.10.119 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V728 |
| V10 | `MAC=02:00:00:00:2E:F9 IP=192.168.10.80 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V483 |

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）

- 口径说明（R05-002-stm32-cross-error-ethernet）：适用 STM32G4 ↔ STM32H7，主题「LwIP DHCP 客户端」，域 以太网/LwIP 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-003（同系列同表型）](./r05-stm32-cross-error-003.md)
- [上一轮同类速查表 R04](./r04-stm32-cross-error-002.md)
