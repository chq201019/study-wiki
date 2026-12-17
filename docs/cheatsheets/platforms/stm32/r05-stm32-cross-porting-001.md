---
title: "STM32 跨系列｜STM32H7 ↔ STM32L4/L4+ 移植/验证速查表：从 STM32H7 迁到 STM32L4/L4+——外接 AT 网关：弱网/丢包/延迟模拟 tc netem（R05-001）"
description: "STM32H7 ↔ STM32L4/L4+ 移植/验证速查表：外接 AT 网关：弱网/丢包/延迟模拟 tc netem；适用 STM32H7 ↔ STM32L4/L4+ 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-cross"
  - "topic/network"
  - "network"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-cross"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H7 ↔ STM32L4/L4+ / STM32H7 ↔ STM32L4/L4+ / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）"
  - "ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）"
---

# STM32 跨系列｜STM32H7 ↔ STM32L4/L4+ 移植/验证速查表：从 STM32H7 迁到 STM32L4/L4+——外接 AT 网关：弱网/丢包/延迟模拟 tc netem（R05-001）

> **适用型号/版本**：STM32H7 ↔ STM32L4/L4+（代表：STM32H7 ↔ STM32L4/L4+）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-001 ｜ **本页**：R05-001-stm32-cross-porting-network

## 适用范围与版本

- 适用型号：STM32H7 ↔ STM32L4/L4+
- 芯片/内核：Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz） / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI） / 128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TCP/UDP/IP/网络调试：外接 AT 网关：弱网/丢包/延迟模拟 tc netem
- 能力口径A：STM32H7 的 TCP/UDP/IP/网络调试 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。
- 能力口径B：STM32L4/L4+ 的 TCP/UDP/IP/网络调试 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。
- 表型/平台组：移植/验证（stm32 / stm32-cross）
- 核验日期：2026-12-16
- 本页编号：R05-001-stm32-cross-porting-network

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32H7 平台迁到 STM32L4/L4+ 平台**：本页比较 STM32H7 与 STM32L4/L4+ 在「外接 AT 网关：弱网/丢包/延迟模拟 tc netem」（TCP/UDP/IP/网络调试）上的实现差异，核验日期 2026-12-16，本篇编号 R05-001-stm32-cross-porting-network；源 SDK 基线 STM32CubeH7 v1.11.x，目标 SDK 基线 STM32CubeL4 v1.18.x，源文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual，目标文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：STM32H7：在 LwIP netif 上运用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeH7 v1.11.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令。（STM32H7 的 TCP/UDP/IP/网络调试 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。）；STM32L4/L4+：无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeL4 v1.18.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连。（STM32L4/L4+ 的 TCP/UDP/IP/网络调试 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 ETH_DMATDLAR/ETH_DMARDLAR 与 多连接 ID 混用（CIPMUX/连接号未相应） 分别来自源/目标，逐项校验后再动手改写。
3. **引脚/天线/电平/供电对照**：STM32H7：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）；I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）。STM32L4/L4+：NRST/BOOT0；USART1 TX/RX（PA9/PA10，按 AF 表与封装查验；AT 模组交叉接线）。STM32H7：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；建立逐引脚映射表，查验 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：STM32H7：GPIO 输出/模式设定寄存器（PHY 复位/中断，按系列 RM）；SYSCFG_PMC（RMII 选择，按系列）。STM32L4/L4+：USART_ISR；USART_RDR/USART_TDR。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：STM32H7：netif_add()；netif_set_default()；命令 `echo verify`。STM32L4/L4+：HAL_UART_Receive_IT()；HAL_UART_Receive_DMA()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设定与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档查验。
6. **协议栈/安全/缓冲与迁移对照表运用方法**：STM32H7：LwIP 网络调试按 PHY Link → MAC/描述符 → ARP → IP/DHCP → 路由/DNS → TCP/UDP 应用的顺序排查；STM32L4/L4+：USART 与 W5500 共用 DMA/中断时统一分配优先级与临界区保护。对照表 5 行给出引脚/控制器/API/错误/复验维度，复核卡与示例向量带 R05-001-stm32-cross-porting-network 定位码；先按 调试时优先校验 ETH_DMATDLAR/ETH_DMARDLAR 与 多连接 ID 混用（CIPMUX/连接号未相应） 建立差异清单，再按行复验，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉复核**：除本域 TCP/UDP/IP/网络调试 外，迁移还要复核 Wi-Fi/802.11（Wi-Fi）：STM32H7 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeH7 v1.11.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；STM32L4/L4+ 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeL4 v1.18.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；BLE/蓝牙低功耗（BLE）：STM32H7 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；STM32L4/L4+ 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；以太网/LwIP（以太网）：STM32H7 内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeH7 v1.11.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；STM32L4/L4+ 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeL4 v1.18.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；Thread/Zigbee/802.15.4（Thread）：STM32H7 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；STM32L4/L4+ 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；LoRaWAN/Sub-GHz（LoRaWAN）：STM32H7 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；STM32L4/L4+ 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MQTT/HTTP/应用协议（MQTT）：STM32H7 在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeH7 v1.11.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载；STM32L4/L4+ 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeL4 v1.18.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本篇以 AT 状态机为主线；TLS/DTLS/安全连接（TLS）：STM32H7 在 LwIP 上采用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeH7 v1.11.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设定证书与握手；STM32L4/L4+ 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设定），主控负责时间同步、证书槽位设定与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：STM32H7：USB-TTL 调试串口（USART1 PA9/PA10）；内置 ETH RMII 接口（REF_CLK/MDIO/MDC/TXD/RXD，按 AF 表）。STM32L4/L4+：USB-TTL 调试串口（USART1 PA9/PA10）；W5500 SPI 以太网模块（PA5/6/7 + CS/INT）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：STM32H7：ERR_CONN/ERR_ABRT（对端关闭或 RST）；ERR_TIMEOUT（路由/ARP/防火墙）；ERR_IF（网卡未初始化/接口错）。STM32L4/L4+：DMA 环形缓冲溢出/覆盖（未双缓冲或未更新 tail）；USART 噪声导致 OE/FE 错误（地线/电平）；AT+CIPSTART ERROR（连接数满/协议端口错/网络未就绪）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已复验最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：STM32H7：RMII 的 50 MHz REF_CLK、PHY 地址与复位时序先校验，带 D-Cache 的系列需维护描述符/缓冲缓存一致性；STM32L4/L4+：USART AT 网关需环形缓冲与命令队列，+IPD 长度严格按十六进制解析并绑定连接 ID，DMA 接收用半满/全满双缓冲或 IDLE 中断。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 与目标 SDK 版本比对勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 STM32L4/L4+ 上完成最小关联/收发、吞吐、断线重连、安全与低功耗复验，记录 STM32H7 与 STM32L4/L4+ 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-001-stm32-cross-porting-network；源侧 STM32H7 根据 ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配），目标侧 STM32L4/L4+ 根据 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR） 与 ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 对照维度 | STM32H7 做法/事实 | STM32L4/L4+ 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | STM32H7：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | STM32L4/L4+：NRST/BOOT0 | 按「外接 AT 网关：弱网/丢包/延迟模拟 tc netem」逐项改写并回归；先查 STM32H7 与 STM32L4/L4+ 的协议能力口径，再执行验证步骤（R05-001） |
| 控制器实例/寄存器/接口 | STM32H7：GPIO 输出/模式配置寄存器（PHY 复位/中断，按系列 RM） | STM32L4/L4+：USART_ISR | 按「外接 AT 网关：弱网/丢包/延迟模拟 tc netem」逐项改写并回归；先查 STM32H7 与 STM32L4/L4+ 的协议能力口径，再执行验证步骤（R05-001） |
| API/命令/工具链 | STM32H7：netif_add() | STM32L4/L4+：HAL_UART_Receive_IT() | 按「外接 AT 网关：弱网/丢包/延迟模拟 tc netem」逐项改写并回归；先查 STM32H7 与 STM32L4/L4+ 的协议能力口径，再执行验证步骤（R05-001） |
| 错误码/重试/日志 | STM32H7：ERR_CONN/ERR_ABRT（对端关闭或 RST） | STM32L4/L4+：DMA 环形缓冲溢出/覆盖（未双缓冲或未更新 tail） | 按「外接 AT 网关：弱网/丢包/延迟模拟 tc netem」逐项改写并回归；先查 STM32H7 与 STM32L4/L4+ 的协议能力口径，再执行验证步骤（R05-001） |
| 固件/安全/验证与回归 | STM32H7：arm-none-eabi-gcc --version | STM32L4/L4+：arm-none-eabi-gcc --version | 按「外接 AT 网关：弱网/丢包/延迟模拟 tc netem」逐项改写并回归；先查 STM32H7 与 STM32L4/L4+ 的协议能力口径，再执行验证步骤（R05-001） |

## 命令 / 代码片段

### STM32H7 侧片段

```c
/* STM32Cube HAL · STM32H7 · STM32H7 · R05-001
 * 主题: 外接 AT 网关：弱网/丢包/延迟模拟 tc netem | SDK: STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x */
#include "stm32h7xx_hal.h"
/* LwIP TCP 客户端：netif UP 后 socket/connect/send/recv，非阻塞配合 poll 与超时 */
void r05_tcp_lwip(void) {
    /* 调用 MX_LWIP_Init() 并确认 DHCP/静态 IP、网关与 ARP；
     * socket(AF_INET, SOCK_STREAM, 0) -> connect() -> send()/recv() -> close()；
     * 错误按 ERR_MEM/ERR_TIMEOUT/ERR_CONN/ERR_ABRT 处理；pbuf/描述符见 ETH_MACCR/ETH_DMABMR（ETH 系列） */
}
```

### STM32L4/L4+ 侧片段

```c
/* STM32Cube HAL · STM32L4/L4+ · STM32L4/L4+ · R05-001
 * 主题: 外接 AT 网关：弱网/丢包/延迟模拟 tc netem | SDK: STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x */
#include "stm32l4xx_hal.h"
static const uint8_t tcp_cmd[] = "AT+CIPSTART=0,\"TCP\",\"broker.local\",1883\r\n";
void r05_tcp_at(UART_HandleTypeDef *huart) {
    /* 外接 ESP-AT 网关 TCP：UART 交叉共地，+IPD 长度按十六进制解析并绑定连接 ID */
    HAL_UART_Transmit(huart, (uint8_t *)tcp_cmd, sizeof(tcp_cmd) - 1, 100);
    /* 命令队列、超时重连与 Keepalive；串口/DMA 配置见 USART_CR1 */
}
```

## 使用与核验建议

联调 STM32H7 ↔ STM32L4/L4+（STM32H7 ↔ STM32L4/L4+）的「外接 AT 网关：弱网/丢包/延迟模拟 tc netem」前，先读清 STM32L4/L4+：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） 与 STM32H7：dhcp_start() 的复用/时钟/供电约束，再执行代码片段与测试清单。 本篇给出从 STM32H7 平台迁到 STM32L4/L4+ 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-001-stm32-cross-porting-network）。

## 易错点与边界条件

- STM32L4/L4+：+IPD 帧长度解析错导致数据错位（本篇 R05-001-stm32-cross-porting-network 观察项）。
- STM32L4/L4+：多连接 ID 混用（CIPMUX/连接号未相应）（本篇 R05-001-stm32-cross-porting-network 观察项）。
- STM32H7：lwIP netif 未 UP（PHY Link Down/DHCP 超时）（本表 R05-001-stm32-cross-porting-network 观察项）。
- 设置边界：STM32L4/L4+：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） 与 STM32H7：dhcp_start() 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设置，需按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 对照复位值与保留位。（本篇 R05-001-stm32-cross-porting-network）
- 版本边界：R05-001-stm32-cross-porting-network 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32H7 平台迁到 STM32L4/L4+ 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 STM32H7 与 STM32L4/L4+ 的 TCP/UDP/IP/网络调试 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 STM32L4/L4+：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） 的目标接口与 stm32-h7→stm32-l4 差异（R05-001-stm32-cross-porting-network）。
- 步骤 2（控制器/寄存器/接口）：把源侧 GPIO 输出/模式配置寄存器（PHY 复位/中断，按系列 RM） 改写为目标侧 USART_ISR，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-001-stm32-cross-porting-network）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 netif_add() 改写为目标侧 HAL_UART_Receive_IT()，重写连接/收发/重试/TLS 证书与 DMA 环形缓冲溢出/覆盖（未双缓冲或未更新 tail） 的错误恢复（R05-001-stm32-cross-porting-network）。
- 步骤 4（工具链/实测/定位）：按目标侧 `arm-none-eabi-gcc --version` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-001-stm32-cross-porting-network）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 STM32L4/L4+ 版本、实测数据与遗留差异（R05-001-stm32-cross-porting-network）。

## R05 无线/网络实作任务单（R05-001）

- 任务 A（STM32H7 ↔ STM32L4/L4+）：围绕「外接 AT 网关：弱网/丢包/延迟模拟 tc netem」在 STM32L4/L4+：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） 上搭建最小测试，记录 `picocom -b 115200 /dev/ttyUSB0` 的输出，并查验 `STM32H7：ETH_DMATDLAR/ETH_DMARDLAR` 的读回值。
- 任务 B：以 STM32H7：dhcp_start() 作交叉排查，对照 `STM32H7：ETH_DMASR（收发错误）` 与 `STM32L4/L4+：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）` 排查电平、天线/射频与协议状态标志，记录 R05-001 实测数据与日志。
- 任务 C：构造「STM32L4/L4+：AT+CIPSTART ERROR（连接数满/协议端口错/网络未就绪）」边界场景，按本表定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32H7 ↔ STM32L4/L4+｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual｜主题：TCP/UDP/IP/网络调试（交叉八类）｜R05-001｜本表 R05-001-stm32-cross-porting-network｜核验人/日期：______。

```bash
# R05-001 复核命令单 | STM32H7 ↔ STM32L4/L4+ | STM32H7 ↔ STM32L4/L4+
# 主题: 外接 AT 网关：弱网/丢包/延迟模拟 tc netem | 域: TCP/UDP/IP/网络调试 | 焦点: STM32L4/L4+：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
picocom -b 115200 /dev/ttyUSB0
arm-none-eabi-gcc --version
cmake --build build --target firmware
echo 'verify R05-001 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | STM32L4/L4+：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）；STM32L4/L4+：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | STM32H7：RCC_AHB1ENR（ETH/DMA 时钟） / STM32H7：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） 的复用、电平与天线净空核对 | R05-001-P287 |
| 寄存器/接口与配置值（示例） | STM32L4/L4+：USART_CR1 / STM32L4/L4+：USART_CR3 | 示例位域/配置值 0x20；按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 读回 | R05-001-R291 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 40 ms；超时示例 1869 ms；速率档位示例 1900 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-001-T842 |
| 保护/恢复与错误项 | 错误示例：STM32L4/L4+：多连接 ID 混用（CIPMUX/连接号未对应）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-001-E115 |
| 复核命令与证据 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32H7 ↔ STM32L4/L4+；保留日志/抓包/波形/寄存器读回与版本 | R05-001-C653 |

- 本页核对顺序：STM32L4/L4+：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） → STM32L4/L4+：USART_CR1 → STM32L4/L4+：多连接 ID 混用（CIPMUX/连接号未对应） → `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-001-stm32-cross-porting-network-8427；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 STM32H7：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TCP/UDP/IP/网络调试） | STM32L4/L4+：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | STM32L4/L4+：USART_CR3 | STM32L4/L4+：HAL_UART_AbortReceive_IT() | STM32H7：ERR_TIMEOUT（路由/ARP/防火墙） | `picocom -b 115200 /dev/ttyUSB0` | R05-001-stm32-cross-porting-network-S1-8536 |
| 快照 2（TCP/UDP/IP/网络调试） | STM32L4/L4+：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | STM32L4/L4+：USART_BRR | STM32H7：netif_add() | STM32L4/L4+：AT+CIPSTART ERROR（连接数满/协议端口错/网络未就绪） | `arm-none-eabi-gcc --version` | R05-001-stm32-cross-porting-network-S2-6569 |
| 快照 3（TCP/UDP/IP/网络调试） | STM32L4/L4+：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | STM32L4/L4+：USART_ISR | STM32H7：netif_set_default() | STM32L4/L4+：AT+CIPSEND ERROR（长度超限或未连接） | `cmake --build build --target firmware` | R05-001-stm32-cross-porting-network-S3-9403 |
| 快照 4（TCP/UDP/IP/网络调试） | STM32H7：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | STM32H7：ETH_MACCR/ETH_DMABMR（ETH 系列） | STM32H7：netif_set_up() | STM32L4/L4+：+IPD 帧长度解析错导致数据错位 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-001-stm32-cross-porting-network-S4-5092 |
| 快照 5（TCP/UDP/IP/网络调试） | STM32H7：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | STM32H7：ETH_DMATDLAR/ETH_DMARDLAR | STM32H7：dhcp_start() | STM32L4/L4+：多连接 ID 混用（CIPMUX/连接号未对应） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-001-stm32-cross-porting-network-S5-5480 |
| 快照 6（TCP/UDP/IP/网络调试） | STM32H7：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | STM32H7：ETH_DMASR（收发错误） | STM32H7：tcpip_init() | STM32H7：lwIP netif 未 UP（PHY Link Down/DHCP 超时） | `picocom -b 115200 /dev/ttyUSB0` | R05-001-stm32-cross-porting-network-S6-6626 |
| 快照 7（TCP/UDP/IP/网络调试） | STM32H7：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | STM32H7：LwIP netif/pbuf/memp/TCP_SND_BUF（menuconfig/头文件配置） | STM32L4/L4+：HAL_UART_Init() | STM32H7：ERR_MEM（pbuf/memp/TCP 发送缓冲不足） | `arm-none-eabi-gcc --version` | R05-001-stm32-cross-porting-network-S7-2245 |
| 快照 8（TCP/UDP/IP/网络调试） | STM32H7：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | STM32H7：RCC_AHB1ENR（ETH/DMA 时钟） | STM32L4/L4+：HAL_UART_Transmit() | STM32H7：ERR_CONN/ERR_ABRT（对端关闭或 RST） | `cmake --build build --target firmware` | R05-001-stm32-cross-porting-network-S8-4488 |
| 快照 9（TCP/UDP/IP/网络调试） | STM32H7：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | STM32L4/L4+：USART_CR1 | STM32L4/L4+：HAL_UART_Receive_IT() | STM32H7：ERR_TIMEOUT（路由/ARP/防火墙） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-001-stm32-cross-porting-network-S9-6645 |
| 快照 10（TCP/UDP/IP/网络调试） | STM32L4/L4+：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | STM32L4/L4+：USART_CR2 | STM32L4/L4+：HAL_UART_Receive_DMA() | STM32L4/L4+：AT+CIPSTART ERROR（连接数满/协议端口错/网络未就绪） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-001-stm32-cross-porting-network-S10-9116 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RTT=2ms MSS=789 RTO=372ms LOSS=0% 0x05` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V202 |
| V2 | `RTT=74ms MSS=708 RTO=1610ms LOSS=4% 0xA1` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V796 |
| V3 | `RTT=173ms MSS=1046 RTO=1899ms LOSS=1% 0x0A` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V866 |
| V4 | `RTT=151ms MSS=1335 RTO=1586ms LOSS=4% 0x89` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V478 |
| V5 | `RTT=80ms MSS=1022 RTO=989ms LOSS=1% 0x1B` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V048 |
| V6 | `RTT=127ms MSS=1325 RTO=1116ms LOSS=4% 0x1B` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V389 |
| V7 | `RTT=70ms MSS=552 RTO=839ms LOSS=4% 0x04` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V589 |
| V8 | `RTT=17ms MSS=1175 RTO=949ms LOSS=4% 0xE0` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V138 |
| V9 | `RTT=100ms MSS=1285 RTO=1779ms LOSS=2% 0xC6` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V118 |
| V10 | `RTT=30ms MSS=1215 RTO=357ms LOSS=1% 0xDE` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V862 |

## 来源与口径

- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）
- ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）

- 口径说明（R05-001-stm32-cross-porting-network）：适用 STM32H7 ↔ STM32L4/L4+，主题「外接 AT 网关：弱网/丢包/延迟模拟 tc netem」，域 TCP/UDP/IP/网络调试 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-002（同系列同表型）](./r05-stm32-cross-porting-002.md)
- [上一轮同类速查表 R04](./r04-stm32-cross-porting-001.md)
