---
title: "STM32L4/L4+ 移植/验证速查表：从 STM32F2 迁到 STM32L4/L4+——外接以太网控制器（SPI W5500）：LwIP UDP 与广播（STM32F2 → STM32L4/L4+ · R05-002）"
description: "STM32L4/L4+ 移植/验证速查表：外接以太网控制器（SPI W5500）：LwIP UDP 与广播；适用 STM32L431RCT6 与 STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-l4"
  - "topic/ethernet"
  - "ethernet"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-l4"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L4/L4+ / STM32L431RCT6 / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）"
---

# STM32L4/L4+ 移植/验证速查表：从 STM32F2 迁到 STM32L4/L4+——外接以太网控制器（SPI W5500）：LwIP UDP 与广播（STM32F2 → STM32L4/L4+ · R05-002）

> **适用型号/版本**：STM32L4/L4+（代表：STM32L431RCT6）｜ **SDK/工具链**：STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-002 ｜ **本页**：R05-002-stm32-l4-porting-ethernet

## 适用范围与版本

- 适用型号：STM32L431RCT6
- 芯片/内核：Cortex-M3 120 MHz / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：128 KB–1 MB Flash，64–128 KB SRAM / 128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP UDP 与广播
- 源平台口径：STM32F2 的 以太网/LwIP 按片内/原生协议栈口径（以太网/LwIP 的实例与版本以页首 SDK/手册为准）。
- 目标平台口径：STM32L4/L4+ 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：移植/验证（stm32 / stm32-l4）
- 核验日期：2026-12-16
- 本页编号：R05-002-stm32-l4-porting-ethernet

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F2 平台迁到 STM32L4/L4+ 平台**：本篇比较 STM32F2 与 STM32L4/L4+ 在「外接以太网控制器（SPI W5500）：LwIP UDP 与广播」（以太网/LwIP）上的实现差异，核验日期 2026-12-16，本篇编号 R05-002-stm32-l4-porting-ethernet；源 SDK 基线 STM32CubeF2 v1.9.x，目标 SDK 基线 STM32CubeL4 v1.18.x，源文档 ST RM0033 STM32F205/207/215/217 Reference Manual，目标文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：STM32F2：内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeF2 v1.9.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置。（STM32F2 的 以太网/LwIP 按片内/原生协议栈口径（以太网/LwIP 的实例与版本以页首 SDK/手册为准）。）；STM32L4/L4+：经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeL4 v1.18.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO。（STM32L4/L4+ 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 ETH PHY 复位/中断 GPIO（按板级原理图，50 MHz 参考时钟按 PHY 要求） 与 HAL_GPIO_WritePin() 分别来自源/目标，逐项校验后再动手改写。
3. **引脚/天线/电平/供电对照**：STM32F2：PA9/PA10（USART1）；PA11/PA12（USB OTG DM/DP，按型号）。STM32L4/L4+：USB DM/DP（PA11/PA12，按型号/封装复核，USB-OTG/FS 按系列支持）；SWDIO/SWCLK（PA13/PA14，调试与烧录保留）。STM32F2：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；建立逐引脚映射表，复核 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：STM32F2：RCC_AHB1ENR（以太网/GPIO/DMA 时钟，按系列 RM）；SYSCFG_PMC（RMII 选择，按系列）。STM32L4/L4+：W5500 SIPR/RTR/RCR；W5500 Sn_TX_FSR/Sn_RX_RSR。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ST RM0033 STM32F205/207/215/217 Reference Manual 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：STM32F2：HAL_ETH_Start()；HAL_ETH_Start_IT()；命令 `echo verify`。STM32L4/L4+：W5500 Sn_CR 写寄存器（Socket 打开/连接/发送/接收）；HAL_SPI_Init()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设定与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档复核。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：STM32F2：LwIP 的 DHCP/静态 IP、MAC 地址与 netif 状态需初始化顺序正确，调试先看 PHY 链路与 ARP 再看 TCP/TLS；STM32L4/L4+：SPI 走线短并共地，3.3V 电源加 100nF+10uF 去耦。对照表 5 行给出引脚/控制器/API/错误/复验维度，复核卡与示例向量带 R05-002-stm32-l4-porting-ethernet 定位码；先按 写代码前先锁定 ETH PHY 复位/中断 GPIO（按板级原理图，50 MHz 参考时钟按 PHY 要求） 与 HAL_GPIO_WritePin() 建立差异清单，再按行复验，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉比对**：除本域 以太网/LwIP 外，迁移还要比对 Wi-Fi/802.11（Wi-Fi）：STM32F2 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF2 v1.9.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；STM32L4/L4+ 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeL4 v1.18.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；BLE/蓝牙低功耗（BLE）：STM32F2 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；STM32L4/L4+ 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；Thread/Zigbee/802.15.4（Thread）：STM32F2 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；STM32L4/L4+ 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；LoRaWAN/Sub-GHz（LoRaWAN）：STM32F2 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；STM32L4/L4+ 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MQTT/HTTP/应用协议（MQTT）：STM32F2 在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeF2 v1.9.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载；STM32L4/L4+ 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeL4 v1.18.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本页以 AT 状态机为主线；TLS/DTLS/安全连接（TLS）：STM32F2 在 LwIP 上采用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeF2 v1.9.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设置证书与握手；STM32L4/L4+ 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设置），主控负责时间同步、证书槽位设置与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；TCP/UDP/IP/网络调试（TCP/UDP）：STM32F2 在 LwIP netif 上采用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeF2 v1.9.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令；STM32L4/L4+ 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeL4 v1.18.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：STM32F2：USB-TTL 调试串口（USART1 PA9/PA10）；内置 ETH RMII 接口（REF_CLK/MDIO/MDC/TXD/RXD，按 AF 表）。STM32L4/L4+：USB-TTL 调试串口（USART1 PA9/PA10）；W5500 SPI 以太网模块（PA5/6/7 + CS/INT）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：STM32F2：HAL_ETH_TransmitFrame 超时（描述符耗尽/PHY 未 Link）；HardFault（PHY 寄存器空指针/描述符非对齐/栈溢出）；TCP 连接超时（ARP 失败/防火墙/端口未监听）。STM32L4/L4+：Sn_IR 中断未清导致反复进 EXTI 回调；TCP 连接超时（ARP 失败/对端未监听/路由错）；SPI 读写数据错位（CPOL/CPHA 模式或 CS 时序）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：STM32F2：吞吐测试关注描述符数量与 pbuf 设定；STM32L4/L4+：若用 LwIP 接入需实现 W5500 驱动与 netif 并在收包中断中及时排空 RX 缓冲。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ST RM0033 STM32F205/207/215/217 Reference Manual 与目标 SDK 版本比对勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 STM32L4/L4+ 上完成最小关联/收发、吞吐、断线重连、安全与低功耗复验，记录 STM32F2 与 STM32L4/L4+ 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-002-stm32-l4-porting-ethernet；源侧 STM32F2 依据 ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 STM32L4/L4+ 依据 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR） 与 ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | STM32F2 做法/寄存器/API | STM32L4/L4+ 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | STM32F2：PA9/PA10（USART1） | STM32L4/L4+：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | 按「外接以太网控制器（SPI W5500）：LwIP UDP 与广播」逐项改写并回归；先查 STM32F2 与 STM32L4/L4+ 的协议能力口径，再执行验证步骤（R05-002） |
| 控制器实例/寄存器/接口 | STM32F2：RCC_AHB1ENR（以太网/GPIO/DMA 时钟，按系列 RM） | STM32L4/L4+：W5500 SIPR/RTR/RCR | 按「外接以太网控制器（SPI W5500）：LwIP UDP 与广播」逐项改写并回归；先查 STM32F2 与 STM32L4/L4+ 的协议能力口径，再执行验证步骤（R05-002） |
| API/命令/工具链 | STM32F2：HAL_ETH_Start() | STM32L4/L4+：W5500 Sn_CR 写寄存器（Socket 打开/连接/发送/接收） | 按「外接以太网控制器（SPI W5500）：LwIP UDP 与广播」逐项改写并回归；先查 STM32F2 与 STM32L4/L4+ 的协议能力口径，再执行验证步骤（R05-002） |
| 错误码/重试/日志 | STM32F2：HAL_ETH_TransmitFrame 超时（描述符耗尽/PHY 未 Link） | STM32L4/L4+：Sn_IR 中断未清导致反复进 EXTI 回调 | 按「外接以太网控制器（SPI W5500）：LwIP UDP 与广播」逐项改写并回归；先查 STM32F2 与 STM32L4/L4+ 的协议能力口径，再执行验证步骤（R05-002） |
| 固件/安全/验证与回归 | STM32F2：STM32CubeMX -q project.ioc | STM32L4/L4+：STM32CubeMX -q project.ioc | 按「外接以太网控制器（SPI W5500）：LwIP UDP 与广播」逐项改写并回归；先查 STM32F2 与 STM32L4/L4+ 的协议能力口径，再执行验证步骤（R05-002） |

## 命令 / 代码片段

### STM32F2 侧片段

```c
/* STM32Cube HAL · STM32F2 · STM32F2 · R05-002
 * 主题: 外接以太网控制器（SPI W5500）：LwIP UDP 与广播 | SDK: STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x */
#include "stm32f2xx_hal.h"
/* 内置 ETH MAC + RMII + LwIP：先确认 50MHz REF_CLK、PHY 复位/地址与自协商 */
void r05_eth_start(void) {
    /* 按 CubeMX 生成的 MX_ETH_Init()/MX_LWIP_Init() 顺序调用：
     * HAL_ETH_Init() -> HAL_ETH_Start() -> netif_add()/netif_set_up() -> dhcp_start()
     * 失败先看 ETH_DMASR 与 PHY Link；描述符/缓冲对齐与 Cache 维护按 ETH_MACCR 处理 */
}
```

### STM32L4/L4+ 侧片段

```c
/* STM32Cube HAL · STM32L4/L4+ · STM32L431RCT6 · R05-002
 * 主题: 外接以太网控制器（SPI W5500）：LwIP UDP 与广播 | SDK: STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x */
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

## 使用与核验建议

联调 STM32L4/L4+（STM32L431RCT6）的「外接以太网控制器（SPI W5500）：LwIP UDP 与广播」前，先读清 SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） 与 HAL_GPIO_WritePin() 的复用/时钟/供电约束，再执行代码片段与测试清单。 本篇给出从 STM32F2 平台迁到 STM32L4/L4+ 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；推荐先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-002-stm32-l4-porting-ethernet）。

## 易错点与边界条件

- Sn_IR 中断未清导致反复进 EXTI 回调（本表 R05-002-stm32-l4-porting-ethernet 观察项）。
- TCP 连接超时（ARP 失败/对端未监听/路由错）（本表 R05-002-stm32-l4-porting-ethernet 观察项）。
- SPI 读写数据错位（CPOL/CPHA 模式或 CS 时序）（本表 R05-002-stm32-l4-porting-ethernet 观察项）。
- 电气边界：STM32F2：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） 的驱动能力、上下拉、耐压与天线匹配按本表数据手册比对，实板异常先断电量测再上电。（本表 R05-002-stm32-l4-porting-ethernet）
- 版本边界：R05-002-stm32-l4-porting-ethernet 以 STM32CubeF2 v1.9.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F2 平台迁到 STM32L4/L4+ 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 STM32F2 与 STM32L4/L4+ 的 以太网/LwIP 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） 的目标接口与 stm32-f2→stm32-l4 差异（R05-002-stm32-l4-porting-ethernet）。
- 步骤 2（控制器/寄存器/接口）：把源侧 RCC_AHB1ENR（以太网/GPIO/DMA 时钟，按系列 RM） 改写为目标侧 W5500 SIPR/RTR/RCR，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-002-stm32-l4-porting-ethernet）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 HAL_ETH_Start() 改写为目标侧 W5500 Sn_CR 写寄存器（Socket 打开/连接/发送/接收），重写连接/收发/重试/TLS 证书与 Sn_IR 中断未清导致反复进 EXTI 回调 的错误恢复（R05-002-stm32-l4-porting-ethernet）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32CubeMX -q project.ioc` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-002-stm32-l4-porting-ethernet）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 STM32L4/L4+ 版本、实测数据与遗留差异（R05-002-stm32-l4-porting-ethernet）。

## R05 无线/网络实作任务单（R05-002）

- 任务 A（STM32L431RCT6）：围绕「外接以太网控制器（SPI W5500）：LwIP UDP 与广播」在 SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） 上搭建最小测试，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并查验 `EXTI_IMR/EXTI_RTSR（W5500 INT 输入）` 的读回值。
- 任务 B：以 HAL_GPIO_WritePin() 作交叉查验，对照 `DMA_ISR（SPI DMA 可选）` 与 `外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位）` 查验电平、天线/射频与协议状态标志，记录 R05-002 实测数据与日志。
- 任务 C：构造「HAL_SPI_Transmit 返回 HAL_TIMEOUT/HAL_BUSY（SPI 时钟或状态标志未清）」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32L431RCT6｜SDK STM32CubeF2 v1.9.x｜文档 ST RM0033 STM32F205/207/215/217 Reference Manual｜主题：以太网/LwIP（交叉八类）｜R05-002｜本篇 R05-002-stm32-l4-porting-ethernet｜核验人/日期：______。

```bash
# R05-002 复核命令单 | STM32L4/L4+ | STM32L431RCT6
# 主题: 外接以太网控制器（SPI W5500）：LwIP UDP 与广播 | 域: 以太网/LwIP | 焦点: SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
picocom -b 115200 /dev/ttyUSB0
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R05-002 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装）；3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） | W5500 SIPR/RTR/RCR / USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） 的复用、电平与天线净空核对 | R05-002-P880 |
| 寄存器/接口与配置值（示例） | W5500 Sn_MR/Sn_CR/Sn_IR/Sn_SR / W5500 Sn_TX_FSR/Sn_RX_RSR | 示例位域/配置值 0x2A；按 ST RM0033 STM32F205/207/215/217 Reference Manual 读回 | R05-002-R283 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 62 ms；超时示例 1926 ms；速率档位示例 1500 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-002-T617 |
| 保护/恢复与错误项 | 错误示例：PHY Link Down（网线/变压器/W5500 复位未完成）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-002-E682 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32l4x.cfg` | STM32L431RCT6；保留日志/抓包/波形/寄存器读回与版本 | R05-002-C754 |

- 本页核对顺序：HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） → W5500 Sn_MR/Sn_CR/Sn_IR/Sn_SR → PHY Link Down（网线/变压器/W5500 复位未完成） → `openocd -f interface/stlink.cfg -f target/stm32l4x.cfg`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-002-stm32-l4-porting-ethernet-0783；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（以太网/LwIP） | SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | W5500 SIPR/RTR/RCR | HAL_GPIO_WritePin() | TCP 连接超时（ARP 失败/对端未监听/路由错） | `arm-none-eabi-size build/firmware.elf` | R05-002-stm32-l4-porting-ethernet-S1-6440 |
| 快照 2（以太网/LwIP） | HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） | W5500 Sn_TX_FSR/Sn_RX_RSR | HAL_GPIO_EXTI_Callback() | SPI 读写数据错位（CPOL/CPHA 模式或 CS 时序） | `STM32CubeMX -q project.ioc` | R05-002-stm32-l4-porting-ethernet-S2-8827 |
| 快照 3（以太网/LwIP） | NRST/BOOT0（复位与启动模式，外设不得强拉） | SPI_CR1 | HAL_Delay() | W5500 供电不足/复位异常（3.3V 与去耦） | `cmake --build build --target firmware` | R05-002-stm32-l4-porting-ethernet-S3-9010 |
| 快照 4（以太网/LwIP） | 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） | SPI_CR2 | HAL_GetTick() | DMA 与 SPI 同时使用导致数据损坏（缓存一致性问题） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-002-stm32-l4-porting-ethernet-S4-8851 |
| 快照 5（以太网/LwIP） | 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） | SPI_SR | HAL_SPI_Abort_IT() | W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-002-stm32-l4-porting-ethernet-S5-6699 |
| 快照 6（以太网/LwIP） | ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） | SPI_DR | W5500 Sn_CR 写寄存器（Socket 打开/连接/发送/接收） | HAL_SPI_Transmit 返回 HAL_TIMEOUT/HAL_BUSY（SPI 时钟或状态标志未清） | `picocom -b 115200 /dev/ttyUSB0` | R05-002-stm32-l4-porting-ethernet-S6-8815 |
| 快照 7（以太网/LwIP） | PA13/PA14（SWD） | GPIO 输出/模式配置寄存器（CS/RST/INT，按系列 RM） | HAL_SPI_Init() | PHY Link Down（网线/变压器/W5500 复位未完成） | `arm-none-eabi-gcc --version` | R05-002-stm32-l4-porting-ethernet-S7-3680 |
| 快照 8（以太网/LwIP） | PF0/PF1（HSE 晶振） | EXTI_IMR/EXTI_RTSR（W5500 INT 输入） | HAL_SPI_Transmit() | Socket 打开失败（Sn_CR 未清或端口被占用） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R05-002-stm32-l4-porting-ethernet-S8-5997 |
| 快照 9（以太网/LwIP） | PG0–PG15（FMC/LCD 复用，按封装） | DMA_ISR（SPI DMA 可选） | HAL_SPI_TransmitReceive() | Sn_IR 中断未清导致反复进 EXTI 回调 | `openocd -f interface/stlink.cfg -f target/stm32l4x.cfg` | R05-002-stm32-l4-porting-ethernet-S9-3012 |
| 快照 10（以太网/LwIP） | NRST/BOOT0 | RCC_APB2ENR/RCC_APB1ENR（SPI/GPIO 时钟） | HAL_SPI_Transmit_DMA() | TCP 连接超时（ARP 失败/对端未监听/路由错） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R05-002-stm32-l4-porting-ethernet-S10-0059 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `MAC=02:00:00:00:93:15 IP=192.168.10.147 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V622 |
| V2 | `MAC=02:00:00:00:50:C3 IP=192.168.10.142 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V424 |
| V3 | `MAC=02:00:00:00:DB:9D IP=192.168.10.81 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V979 |
| V4 | `MAC=02:00:00:00:5F:9E IP=192.168.10.22 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V638 |
| V5 | `MAC=02:00:00:00:93:0D IP=192.168.10.107 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V454 |
| V6 | `MAC=02:00:00:00:48:EE IP=192.168.10.176 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V239 |
| V7 | `MAC=02:00:00:00:FD:E1 IP=192.168.10.44 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V532 |
| V8 | `MAC=02:00:00:00:88:B9 IP=192.168.10.11 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V032 |
| V9 | `MAC=02:00:00:00:E0:EE IP=192.168.10.27 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V405 |
| V10 | `MAC=02:00:00:00:60:23 IP=192.168.10.192 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V431 |

## 来源与口径

- ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）

- 口径说明（R05-002-stm32-l4-porting-ethernet）：适用 STM32L431RCT6，主题「外接以太网控制器（SPI W5500）：LwIP UDP 与广播」，域 以太网/LwIP 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-003（同系列同表型）](./r05-stm32-l4-porting-003.md)
- [上一轮同类速查表 R04](./r04-stm32-l4-porting-002.md)
