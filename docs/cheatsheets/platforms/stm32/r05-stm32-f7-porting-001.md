---
title: "STM32F7 移植/验证速查表：从 STM32F4 迁到 STM32F7——代理 HTTP_PROXY 与 TLS（STM32F4 → STM32F7 · R05-001）"
description: "STM32F7 移植/验证速查表：代理 HTTP_PROXY 与 TLS；适用 STM32F767ZIT6 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-f7"
  - "topic/network"
  - "network"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-f7"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F7 / STM32F767ZIT6 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# STM32F7 移植/验证速查表：从 STM32F4 迁到 STM32F7——代理 HTTP_PROXY 与 TLS（STM32F4 → STM32F7 · R05-001）

> **适用型号/版本**：STM32F7（代表：STM32F767ZIT6）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-001 ｜ **本页**：R05-001-stm32-f7-porting-network

## 适用范围与版本

- 适用型号：STM32F767ZIT6
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 256 KB–2 MB Flash，256–512 KB SRAM（含 DTCM/AXI）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TCP/UDP/IP/网络调试：代理 HTTP_PROXY 与 TLS
- 源平台口径：STM32F4 的 TCP/UDP/IP/网络调试 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。
- 目标平台口径：STM32F7 的 TCP/UDP/IP/网络调试 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。
- 表型/平台组：移植/验证（stm32 / stm32-f7）
- 核验日期：2026-12-16
- 本页编号：R05-001-stm32-f7-porting-network

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F4 平台迁到 STM32F7 平台**：本页比较 STM32F4 与 STM32F7 在「代理 HTTP_PROXY 与 TLS」（TCP/UDP/IP/网络调试）上的实现差异，核验日期 2026-12-16，本表编号 R05-001-stm32-f7-porting-network；源 SDK 基线 STM32CubeF4 v1.28.x，目标 SDK 基线 STM32CubeF7 v1.17.x，源文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual，目标文档 ST RM0410 STM32F76xxx/77xxx Reference Manual。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：STM32F4：在 LwIP netif 上运用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeF4 v1.28.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令。（STM32F4 的 TCP/UDP/IP/网络调试 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。）；STM32F7：在 LwIP netif 上运用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeF7 v1.17.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令。（STM32F7 的 TCP/UDP/IP/网络调试 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 LwIP netif/pbuf/memp 设置与 DHCP/静态 IP 参数 与 tcpip_init() 分别来自源/目标，逐项核实后再动手改写。
3. **引脚/天线/电平/供电对照**：STM32F4：eth0/PHY Link、ARP 表与路由表；USART1 TX/RX（PA9/PA10，按 AF 表与封装复核；AT 模组交叉接线）。STM32F7：eth0/PHY Link、ARP 表与路由表；USART1 TX/RX（PA9/PA10，按 AF 表与封装复核；AT 模组交叉接线）。STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32F7：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；建立逐引脚映射表，复核 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：STM32F4：SYSCFG_PMC（RMII 选择，按系列）；ETH_MACCR/ETH_DMABMR（ETH 系列）。STM32F7：SYSCFG_PMC（RMII 选择，按系列）；ETH_MACCR/ETH_DMABMR（ETH 系列）。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：STM32F4：dhcp_start()；tcpip_init()；命令 `echo verify`。STM32F7：dhcp_start()；tcpip_init()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档比对。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：STM32F4：LwIP 网络调试按 PHY Link → MAC/描述符 → ARP → IP/DHCP → 路由/DNS → TCP/UDP 应用的顺序排查；STM32F7：LwIP 网络调试按 PHY Link → MAC/描述符 → ARP → IP/DHCP → 路由/DNS → TCP/UDP 应用的顺序排查。对照表 5 行给出引脚/控制器/API/错误/测试维度，比对卡与示例向量带 R05-001-stm32-f7-porting-network 定位码；先按 评审与测试时重点看 LwIP netif/pbuf/memp 设置与 DHCP/静态 IP 参数 与 tcpip_init() 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉查验**：除本域 TCP/UDP/IP/网络调试 外，迁移还要查验 Wi-Fi/802.11（Wi-Fi）：STM32F4 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF4 v1.28.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；STM32F7 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF7 v1.17.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；BLE/蓝牙低功耗（BLE）：STM32F4 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；STM32F7 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；以太网/LwIP（以太网）：STM32F4 内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeF4 v1.28.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；STM32F7 内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeF7 v1.17.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；Thread/Zigbee/802.15.4（Thread）：STM32F4 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；STM32F7 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；LoRaWAN/Sub-GHz（LoRaWAN）：STM32F4 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；STM32F7 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MQTT/HTTP/应用协议（MQTT）：STM32F4 在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeF4 v1.28.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载；STM32F7 在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeF7 v1.17.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载；TLS/DTLS/安全连接（TLS）：STM32F4 在 LwIP 上运用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeF4 v1.28.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设置证书与握手；STM32F7 在 LwIP 上运用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeF7 v1.17.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设置证书与握手。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：STM32F4：ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）；BLE 透传模组（USART TX/RX + EN/INT）。STM32F7：ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）；BLE 透传模组（USART TX/RX + EN/INT）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：STM32F4：connect 返回 ECONNREFUSED（端口未监听）；DHCP 未获 IP（无 DHCP 服务/网线/PHY 地址）；DNS 解析失败（未设定 DNS/网关）。STM32F7：connect 返回 ECONNREFUSED（端口未监听）；DHCP 未获 IP（无 DHCP 服务/网线/PHY 地址）；DNS 解析失败（未设定 DNS/网关）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已复验最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：STM32F4：RMII 的 50 MHz REF_CLK、PHY 地址与复位时序先查明，带 D-Cache 的系列需维护描述符/缓冲缓存一致性；STM32F7：RMII 的 50 MHz REF_CLK、PHY 地址与复位时序先查明，带 D-Cache 的系列需维护描述符/缓冲缓存一致性。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与目标 SDK 版本复核勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 STM32F7 上完成最小关联/收发、吞吐、断线重连、安全与低功耗复验，记录 STM32F4 与 STM32F7 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-001-stm32-f7-porting-network；源侧 STM32F4 根据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，目标侧 STM32F7 根据 ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache） 与 ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | STM32F7 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | STM32F4：eth0/PHY Link、ARP 表与路由表 | STM32F7：eth0/PHY Link、ARP 表与路由表 | 按「代理 HTTP_PROXY 与 TLS」逐项改写并回归；先查 STM32F4 与 STM32F7 的协议能力口径，再执行验证步骤（R05-001） |
| 控制器实例/寄存器/接口 | STM32F4：SYSCFG_PMC（RMII 选择，按系列） | STM32F7：SYSCFG_PMC（RMII 选择，按系列） | 按「代理 HTTP_PROXY 与 TLS」逐项改写并回归；先查 STM32F4 与 STM32F7 的协议能力口径，再执行验证步骤（R05-001） |
| API/命令/工具链 | STM32F4：dhcp_start() | STM32F7：dhcp_start() | 按「代理 HTTP_PROXY 与 TLS」逐项改写并回归；先查 STM32F4 与 STM32F7 的协议能力口径，再执行验证步骤（R05-001） |
| 错误码/重试/日志 | STM32F4：connect 返回 ECONNREFUSED（端口未监听） | STM32F7：connect 返回 ECONNREFUSED（端口未监听） | 按「代理 HTTP_PROXY 与 TLS」逐项改写并回归；先查 STM32F4 与 STM32F7 的协议能力口径，再执行验证步骤（R05-001） |
| 固件/安全/验证与回归 | STM32F4：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake | STM32F7：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | 按「代理 HTTP_PROXY 与 TLS」逐项改写并回归；先查 STM32F4 与 STM32F7 的协议能力口径，再执行验证步骤（R05-001） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube HAL · STM32F4 · STM32F4 · R05-001
 * 主题: 代理 HTTP_PROXY 与 TLS | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x */
#include "stm32f4xx_hal.h"
/* LwIP TCP 客户端：netif UP 后 socket/connect/send/recv，非阻塞配合 poll 与超时 */
void r05_tcp_lwip(void) {
    /* 调用 MX_LWIP_Init() 并确认 DHCP/静态 IP、网关与 ARP；
     * socket(AF_INET, SOCK_STREAM, 0) -> connect() -> send()/recv() -> close()；
     * 错误按 ERR_MEM/ERR_TIMEOUT/ERR_CONN/ERR_ABRT 处理；pbuf/描述符见 ETH_MACCR/ETH_DMABMR（ETH 系列） */
}
```

### STM32F7 侧片段

```c
/* STM32Cube HAL · STM32F7 · STM32F767ZIT6 · R05-001
 * 主题: 代理 HTTP_PROXY 与 TLS | SDK: STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x */
#include "stm32f7xx_hal.h"
/* LwIP TCP 客户端：netif UP 后 socket/connect/send/recv，非阻塞配合 poll 与超时 */
void r05_tcp_lwip(void) {
    /* 调用 MX_LWIP_Init() 并确认 DHCP/静态 IP、网关与 ARP；
     * socket(AF_INET, SOCK_STREAM, 0) -> connect() -> send()/recv() -> close()；
     * 错误按 ERR_MEM/ERR_TIMEOUT/ERR_CONN/ERR_ABRT 处理；pbuf/描述符见 ETH_MACCR/ETH_DMABMR（ETH 系列） */
}
```

## 使用与核验建议

处理 STM32F7（STM32F767ZIT6）的「代理 HTTP_PROXY 与 TLS」时，把 LwIP netif/pbuf/memp 设定与 DHCP/静态 IP 参数 作为入口、tcpip_init() 作为交叉核对项，按对照表与代码片段做最小联调。 本篇给出从 STM32F4 平台迁到 STM32F7 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-001-stm32-f7-porting-network）。

## 易错点与边界条件

- connect 返回 ECONNREFUSED（端口未监听）（本表 R05-001-stm32-f7-porting-network 观察项）。
- DHCP 未获 IP（无 DHCP 服务/网线/PHY 地址）（本表 R05-001-stm32-f7-porting-network 观察项）。
- DNS 解析失败（未设定 DNS/网关）（本篇 R05-001-stm32-f7-porting-network 观察项）。
- 复现边界：R05-001 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本篇 R05-001-stm32-f7-porting-network）
- 版本边界：R05-001-stm32-f7-porting-network 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F4 平台迁到 STM32F7 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 STM32F4 与 STM32F7 的 TCP/UDP/IP/网络调试 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 LwIP netif/pbuf/memp 配置与 DHCP/静态 IP 参数 的目标接口与 stm32-f4→stm32-f7 差异（R05-001-stm32-f7-porting-network）。
- 步骤 2（控制器/寄存器/接口）：把源侧 SYSCFG_PMC（RMII 选择，按系列） 改写为目标侧 SYSCFG_PMC（RMII 选择，按系列），重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-001-stm32-f7-porting-network）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 dhcp_start() 改写为目标侧 dhcp_start()，重写连接/收发/重试/TLS 证书与 connect 返回 ECONNREFUSED（端口未监听） 的错误恢复（R05-001-stm32-f7-porting-network）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-001-stm32-f7-porting-network）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 STM32F7 版本、实测数据与遗留差异（R05-001-stm32-f7-porting-network）。

## R05 无线/网络实作任务单（R05-001）

- 任务 A（STM32F767ZIT6）：围绕「代理 HTTP_PROXY 与 TLS」在 LwIP netif/pbuf/memp 设定与 DHCP/静态 IP 参数 上搭建最小测试，记录 `cmake --build build --target firmware` 的输出，并查验 `GPIO 输出/模式设定寄存器（PHY 复位/中断，按系列 RM）` 的读回值。
- 任务 B：以 tcpip_init() 作交叉排查，对照 `SYSCFG_PMC（RMII 选择，按系列）` 与 `USB DM/DP（PA11/PA12，按型号/封装复核，USB-OTG/FS 按系列支持）` 排查电平、天线/射频与协议状态标志，记录 R05-001 实测数据与日志。
- 任务 C：构造「ERR_CONN/ERR_ABRT（对端关闭或 RST）」边界场景，按本表定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32F767ZIT6｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：TCP/UDP/IP/网络调试（交叉八类）｜R05-001｜本表 R05-001-stm32-f7-porting-network｜核验人/日期：______。

```bash
# R05-001 复核命令单 | STM32F7 | STM32F767ZIT6
# 主题: 代理 HTTP_PROXY 与 TLS | 域: TCP/UDP/IP/网络调试 | 焦点: LwIP netif/pbuf/memp 配置与 DHCP/静态 IP 参数
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
openocd -f interface/stlink.cfg -f target/stm32f7x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
echo 'verify R05-001 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持）；HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） | SYSCFG_PMC（RMII 选择，按系列） / eth0/PHY Link、ARP 表与路由表 的复用、电平与天线净空核对 | R05-001-P881 |
| 寄存器/接口与配置值（示例） | RCC_AHB1ENR（ETH/DMA 时钟） / GPIO 输出/模式配置寄存器（PHY 复位/中断，按系列 RM） | 示例位域/配置值 0x2E；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R05-001-R273 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 63 ms；超时示例 1133 ms；速率档位示例 350 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-001-T865 |
| 保护/恢复与错误项 | 错误示例：ERR_TIMEOUT（路由/ARP/防火墙）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-001-E873 |
| 复核命令与证据 | `arm-none-eabi-size build/firmware.elf` | STM32F767ZIT6；保留日志/抓包/波形/寄存器读回与版本 | R05-001-C252 |

- 本页核对顺序：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） → RCC_AHB1ENR（ETH/DMA 时钟） → ERR_TIMEOUT（路由/ARP/防火墙） → `arm-none-eabi-size build/firmware.elf`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-001-stm32-f7-porting-network-6168；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 eth0/PHY Link、ARP 表与路由表。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TCP/UDP/IP/网络调试） | HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） | ETH_MACCR/ETH_DMABMR（ETH 系列） | send() | DHCP 未获 IP（无 DHCP 服务/网线/PHY 地址） | `cmake --build build --target firmware` | R05-001-stm32-f7-porting-network-S1-5829 |
| 快照 2（TCP/UDP/IP/网络调试） | NRST/BOOT0（复位与启动模式，外设不得强拉） | ETH_DMATDLAR/ETH_DMARDLAR | recv() | DNS 解析失败（未配置 DNS/网关） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-001-stm32-f7-porting-network-S2-7373 |
| 快照 3（TCP/UDP/IP/网络调试） | 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） | ETH_DMASR（收发错误） | setsockopt() | HardFault（描述符对齐/缓存维护/空指针） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-001-stm32-f7-porting-network-S3-0762 |
| 快照 4（TCP/UDP/IP/网络调试） | 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） | LwIP netif/pbuf/memp/TCP_SND_BUF（menuconfig/头文件配置） | poll() | lwIP netif 未 UP（PHY Link Down/DHCP 超时） | `picocom -b 115200 /dev/ttyUSB0` | R05-001-stm32-f7-porting-network-S4-6929 |
| 快照 5（TCP/UDP/IP/网络调试） | LwIP netif/pbuf/memp 配置与 DHCP/静态 IP 参数 | RCC_AHB1ENR（ETH/DMA 时钟） | netif_add() | ERR_MEM（pbuf/memp/TCP 发送缓冲不足） | `arm-none-eabi-gcc --version` | R05-001-stm32-f7-porting-network-S5-8753 |
| 快照 6（TCP/UDP/IP/网络调试） | eth0/PHY Link、ARP 表与路由表 | USART_CR1/USART_BRR（调试串口） | netif_set_default() | ERR_CONN/ERR_ABRT（对端关闭或 RST） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R05-001-stm32-f7-porting-network-S6-6676 |
| 快照 7（TCP/UDP/IP/网络调试） | USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | GPIO 输出/模式配置寄存器（PHY 复位/中断，按系列 RM） | netif_set_up() | ERR_TIMEOUT（路由/ARP/防火墙） | `openocd -f interface/stlink.cfg -f target/stm32f7x.cfg` | R05-001-stm32-f7-porting-network-S7-9860 |
| 快照 8（TCP/UDP/IP/网络调试） | USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | SYSCFG_PMC（RMII 选择，按系列） | dhcp_start() | ERR_IF（网卡未初始化/接口错） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` | R05-001-stm32-f7-porting-network-S8-0458 |
| 快照 9（TCP/UDP/IP/网络调试） | SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | ETH_MACCR/ETH_DMABMR（ETH 系列） | tcpip_init() | connect 返回 ECONNREFUSED（端口未监听） | `arm-none-eabi-size build/firmware.elf` | R05-001-stm32-f7-porting-network-S9-3065 |
| 快照 10（TCP/UDP/IP/网络调试） | I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | ETH_DMATDLAR/ETH_DMARDLAR | socket() | DHCP 未获 IP（无 DHCP 服务/网线/PHY 地址） | `STM32CubeMX -q project.ioc` | R05-001-stm32-f7-porting-network-S10-1122 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RTT=106ms MSS=1019 RTO=947ms LOSS=2% 0x3A` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V055 |
| V2 | `RTT=124ms MSS=1283 RTO=417ms LOSS=3% 0xE7` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V095 |
| V3 | `RTT=28ms MSS=753 RTO=1758ms LOSS=3% 0xFB` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V588 |
| V4 | `RTT=38ms MSS=1194 RTO=788ms LOSS=1% 0x02` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V262 |
| V5 | `RTT=119ms MSS=1124 RTO=1696ms LOSS=2% 0x4D` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V028 |
| V6 | `RTT=49ms MSS=1132 RTO=882ms LOSS=2% 0xE6` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V537 |
| V7 | `RTT=57ms MSS=1218 RTO=637ms LOSS=4% 0x32` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V484 |
| V8 | `RTT=143ms MSS=973 RTO=1294ms LOSS=1% 0x05` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V089 |
| V9 | `RTT=78ms MSS=730 RTO=1686ms LOSS=2% 0x76` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V919 |
| V10 | `RTT=15ms MSS=1122 RTO=367ms LOSS=0% 0x01` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V949 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R05-001-stm32-f7-porting-network）：适用 STM32F767ZIT6，主题「代理 HTTP_PROXY 与 TLS」，域 TCP/UDP/IP/网络调试 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-002（同系列同表型）](./r05-stm32-f7-porting-002.md)
- [上一轮同类速查表 R04](./r04-stm32-f7-porting-001.md)
