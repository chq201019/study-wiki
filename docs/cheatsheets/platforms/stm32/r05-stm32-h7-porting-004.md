---
title: "STM32H7 移植/验证速查表：从 STM32WB/WL 迁到 STM32H7——外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择（STM32WB/WL → STM32H7 · R05-004）"
description: "STM32H7 移植/验证速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择；适用 STM32H745ZIT6（双核） 与 STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-h7"
  - "topic/wifi"
  - "wifi"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-h7"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H7 / STM32H745ZIT6（双核） / STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）"
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）"
  - "ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）"
---

# STM32H7 移植/验证速查表：从 STM32WB/WL 迁到 STM32H7——外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择（STM32WB/WL → STM32H7 · R05-004）

> **适用型号/版本**：STM32H7（代表：STM32H745ZIT6（双核））｜ **SDK/工具链**：STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-004 ｜ **本页**：R05-004-stm32-h7-porting-wifi

## 适用范围与版本

- 适用型号：STM32H745ZIT6（双核）
- 芯片/内核：WB：Cortex-M4F 64 MHz + Cortex-M0+ 32 MHz 射频核；WL：Cortex-M4 48 MHz + 射频子系统 / Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）
- 存储与 SDK：WB 256 KB–1 MB Flash/96–256 KB SRAM；WL 256 KB Flash/64 KB SRAM（含双核/单核版本） / 128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual / STM32WB/WL 系列数据手册 / ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择
- 源平台口径：STM32WB/WL 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 目标平台口径：STM32H7 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：移植/验证（stm32 / stm32-h7）
- 核验日期：2026-12-16
- 本页编号：R05-004-stm32-h7-porting-wifi

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32WB/WL 平台迁到 STM32H7 平台**：本篇比较 STM32WB/WL 与 STM32H7 在「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择」（Wi-Fi/802.11）上的实现差异，核验日期 2026-12-16，本表编号 R05-004-stm32-h7-porting-wifi；源 SDK 基线 STM32CubeWB v1.17.x，目标 SDK 基线 STM32CubeH7 v1.11.x，源文档 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual，目标文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：STM32WB/WL：经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeWB v1.17.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频。（STM32WB/WL 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；STM32H7：经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeH7 v1.11.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频。（STM32H7 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） 与 AT+CIFSR 分别来自源/目标，逐项校验后再动手改写。
3. **引脚/天线/电平/供电对照**：STM32WB/WL：外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位）；ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属）。STM32H7：外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位）；ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属）。STM32WB/WL：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32H7：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；建立逐引脚映射表，查验 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：STM32WB/WL：RCC_APB2ENR/RCC_APB1ENR（USART/SPI 时钟使能）；USART_CR1。STM32H7：RCC_APB2ENR/RCC_APB1ENR（USART/SPI 时钟使能）；USART_CR1。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：STM32WB/WL：AT+CWJAP="ssid","password"；AT+CIFSR；命令 `echo verify`。STM32H7：AT+CWJAP="ssid","password"；AT+CIFSR；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设定与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档复核。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：STM32WB/WL：STM32 接 ESP-AT 模组时 USART TX/RX 交叉并共地，USART 时钟与波特率按 PCLK 重算（115200 8N1 先测试），RX 用 DMA/IDLE 或逐字节中断配环形缓冲；STM32H7：STM32 接 ESP-AT 模组时 USART TX/RX 交叉并共地，USART 时钟与波特率按 PCLK 重算（115200 8N1 先测试），RX 用 DMA/IDLE 或逐字节中断配环形缓冲。对照表 5 行给出引脚/控制器/API/错误/测试维度，比对卡与示例向量带 R05-004-stm32-h7-porting-wifi 定位码；先按 先比对 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） 与 AT+CIFSR 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉复核**：除本域 Wi-Fi/802.11 外，迁移还要复核 BLE/蓝牙低功耗（BLE）：STM32WB/WL 采用片上 2.4 GHz BLE 射频（STM32CubeWB v1.17.x 与 ST 无线协议栈/CubeWB 工程；协议栈由射频核/应用核协同），应用核负责 GAP/GATT 事件、连接参数与低功耗状态切换，射频校准与天线匹配按 ST 参考设计；STM32H7 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；以太网/LwIP（以太网）：STM32WB/WL 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeWB v1.17.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；STM32H7 内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeH7 v1.11.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；Thread/Zigbee/802.15.4（Thread）：STM32WB/WL 采用片上 IEEE 802.15.4 射频（由 ST CubeWB 的 Thread/802.15.4 协议栈运行于射频核，应用核处理 CoAP/UDP/IPv6），Thread 节点角色、入网参数与低功耗由协议栈管理，Wi-Fi 不属本型号片内能力；STM32H7 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；LoRaWAN/Sub-GHz（LoRaWAN）：STM32WB/WL 内置 Sub-GHz 射频（LoRa/(G)FSK，发射功率与频段按具体型号 DS），由 ST CubeWL 的 SUBGHZ 驱动与 LoRaWAN 协议栈管理；应用核处理入网、上下行与低功耗，Sub-GHz 天线网络按 ST 参考设计匹配；STM32H7 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MQTT/HTTP/应用协议（MQTT）：STM32WB/WL 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeWB v1.17.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本篇以 AT 状态机为主线；STM32H7 在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeH7 v1.11.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载；TLS/DTLS/安全连接（TLS）：STM32WB/WL 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设置），主控负责时间同步、证书槽位设置与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；STM32H7 在 LwIP 上采用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeH7 v1.11.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设置证书与握手；TCP/UDP/IP/网络调试（TCP/UDP）：STM32WB/WL 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeWB v1.17.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连；STM32H7 在 LwIP netif 上采用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeH7 v1.11.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：STM32WB/WL：USB-TTL 调试串口（USART1）；STM32WB 内置 2.4 GHz 射频前端与天线匹配（BLE/802.15.4）。STM32H7：USB-TTL 调试串口（USART1 PA9/PA10）；内置 ETH RMII 接口（REF_CLK/MDIO/MDC/TXD/RXD，按 AF 表）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：STM32WB/WL：HAL_UART_Receive_IT 返回 HAL_BUSY（接收未重新挂起）；HAL_UART_Transmit 超时（波特率/时钟源/电平不匹配）；USART 溢出 ORE/FE/NE/PE 置位（未清标志或地线干扰）。STM32H7：HAL_UART_Receive_IT 返回 HAL_BUSY（接收未重新挂起）；HAL_UART_Transmit 超时（波特率/时钟源/电平不匹配）；USART 溢出 ORE/FE/NE/PE 置位（未清标志或地线干扰）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已复验最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：STM32WB/WL：AT 模组 EN 引脚 RC 复位并留 500 ms 启动时间，INT/READY 接 EXTI 防止主循环盲等；STM32H7：AT 模组 EN 引脚 RC 复位并留 500 ms 启动时间，INT/READY 接 EXTI 防止主循环盲等。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 与目标 SDK 版本比对勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 STM32H7 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 STM32WB/WL 与 STM32H7 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本篇编号 R05-004-stm32-h7-porting-wifi；源侧 STM32WB/WL 根据 ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC） 与 ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR），目标侧 STM32H7 根据 ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | STM32WB/WL 做法/寄存器/API | STM32H7 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | STM32WB/WL：外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） | STM32H7：外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择」逐项改写并回归；先查 STM32WB/WL 与 STM32H7 的协议能力口径，再执行验证步骤（R05-004） |
| 控制器实例/寄存器/接口 | STM32WB/WL：RCC_APB2ENR/RCC_APB1ENR（USART/SPI 时钟使能） | STM32H7：RCC_APB2ENR/RCC_APB1ENR（USART/SPI 时钟使能） | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择」逐项改写并回归；先查 STM32WB/WL 与 STM32H7 的协议能力口径，再执行验证步骤（R05-004） |
| API/命令/工具链 | STM32WB/WL：AT+CWJAP="ssid","password" | STM32H7：AT+CWJAP="ssid","password" | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择」逐项改写并回归；先查 STM32WB/WL 与 STM32H7 的协议能力口径，再执行验证步骤（R05-004） |
| 错误码/重试/日志 | STM32WB/WL：HAL_UART_Receive_IT 返回 HAL_BUSY（接收未重新挂起） | STM32H7：HAL_UART_Receive_IT 返回 HAL_BUSY（接收未重新挂起） | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择」逐项改写并回归；先查 STM32WB/WL 与 STM32H7 的协议能力口径，再执行验证步骤（R05-004） |
| 固件/安全/验证与回归 | STM32WB/WL：STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000 | STM32H7：STM32CubeMX -q project.ioc | 按「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择」逐项改写并回归；先查 STM32WB/WL 与 STM32H7 的协议能力口径，再执行验证步骤（R05-004） |

## 命令 / 代码片段

### STM32WB/WL 侧片段

```c
/* STM32Cube HAL · STM32WB/WL · STM32WB/WL · R05-004
 * 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择 | SDK: STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） */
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

### STM32H7 侧片段

```c
/* STM32Cube HAL · STM32H7 · STM32H745ZIT6（双核） · R05-004
 * 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择 | SDK: STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x */
#include "stm32h7xx_hal.h"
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

联调 STM32H7（STM32H745ZIT6（双核））的「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择」前，先读清 DMA_ISR/DMA_CCR（USART RX DMA，按系列） 与 AT+CIFSR 的复用/时钟/供电约束，再执行代码片段与复验清单。 本页给出从 STM32WB/WL 平台迁到 STM32H7 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；推荐先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-004-stm32-h7-porting-wifi）。

## 易错点与边界条件

- HAL_UART_Receive_IT 返回 HAL_BUSY（接收未重新挂起）（本表 R05-004-stm32-h7-porting-wifi 观察项）。
- HAL_UART_Transmit 超时（波特率/时钟源/电平不匹配）（本篇 R05-004-stm32-h7-porting-wifi 观察项）。
- USART 溢出 ORE/FE/NE/PE 置位（未清标志或地线干扰）（本篇 R05-004-stm32-h7-porting-wifi 观察项）。
- 电气边界：STM32WB/WL：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32H7：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 DMA_ISR/DMA_CCR（USART RX DMA，按系列） 的驱动能力、上下拉、耐压与天线匹配按本篇数据手册比对，实板异常先断电量测再上电。（本篇 R05-004-stm32-h7-porting-wifi）
- 版本边界：R05-004-stm32-h7-porting-wifi 以 STM32CubeWB v1.17.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32WB/WL 平台迁到 STM32H7 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 STM32WB/WL 与 STM32H7 的 Wi-Fi/802.11 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 DMA_ISR/DMA_CCR（USART RX DMA，按系列） 的目标接口与 stm32-wb-wl→stm32-h7 差异（R05-004-stm32-h7-porting-wifi）。
- 步骤 2（控制器/寄存器/接口）：把源侧 RCC_APB2ENR/RCC_APB1ENR（USART/SPI 时钟使能） 改写为目标侧 RCC_APB2ENR/RCC_APB1ENR（USART/SPI 时钟使能），重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-004-stm32-h7-porting-wifi）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 AT+CWJAP="ssid","password" 改写为目标侧 AT+CWJAP="ssid","password"，重写连接/收发/重试/TLS 证书与 HAL_UART_Receive_IT 返回 HAL_BUSY（接收未重新挂起） 的错误恢复（R05-004-stm32-h7-porting-wifi）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32CubeMX -q project.ioc` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-004-stm32-h7-porting-wifi）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 STM32H7 版本、实测数据与遗留差异（R05-004-stm32-h7-porting-wifi）。

## R05 无线/网络实作任务单（R05-004）

- 任务 A（STM32H745ZIT6（双核））：围绕「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择」在 DMA_ISR/DMA_CCR（USART RX DMA，按系列） 上搭建最小测试，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并比对 `GPIO 设定寄存器（按系列 RM 的 GPIO 章节）` 的读回值。
- 任务 B：以 AT+CIFSR 作交叉查验，对照 `EXTI_IMR/EXTI_RTSR（模组 INT/RDY 输入）` 与 `PH0/PH1（HSE 晶振）` 查验电平、天线/射频与协议状态标志，记录 R05-004 实测数据与日志。
- 任务 C：构造「5V TTL 直连 3.3V USART 损坏引脚（需电平转换）」边界场景，按本表定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32H745ZIT6（双核）｜SDK STM32CubeWB v1.17.x｜文档 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual｜主题：Wi-Fi/802.11（交叉八类）｜R05-004｜本表 R05-004-stm32-h7-porting-wifi｜核验人/日期：______。

```bash
# R05-004 复核命令单 | STM32H7 | STM32H745ZIT6（双核）
# 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择 | 域: Wi-Fi/802.11 | 焦点: DMA_ISR/DMA_CCR（USART RX DMA，按系列）
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
picocom -b 115200 /dev/ttyUSB0
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R05-004 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属）；ETH PHY 复位/中断 GPIO（按板级原理图，50 MHz 参考时钟按 PHY 要求） | RCC_APB2ENR/RCC_APB1ENR（USART/SPI 时钟使能） / 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） 的复用、电平与天线净空核对 | R05-004-P783 |
| 寄存器/接口与配置值（示例） | USART_CR1 / USART_CR3 | 示例位域/配置值 0x2C；按 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 读回 | R05-004-R460 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 53 ms；超时示例 415 ms；速率档位示例 850 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-004-T921 |
| 保护/恢复与错误项 | 错误示例：HAL_UART_Transmit 超时（波特率/时钟源/电平不匹配）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-004-E971 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32h7x.cfg` | STM32H745ZIT6（双核）；保留日志/抓包/波形/寄存器读回与版本 | R05-004-C038 |

- 本页核对顺序：ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） → USART_CR1 → HAL_UART_Transmit 超时（波特率/时钟源/电平不匹配） → `openocd -f interface/stlink.cfg -f target/stm32h7x.cfg`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-004-stm32-h7-porting-wifi-4566；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Wi-Fi/802.11） | 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） | USART_CR3 | AT+CWMODE=1 | EXTI 中断未进（EXTI 配置/优先级或 SYSCFG 时钟未开） | `arm-none-eabi-size build/firmware.elf` | R05-004-stm32-h7-porting-wifi-S1-9294 |
| 快照 2（Wi-Fi/802.11） | 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） | USART_BRR | AT+CWJAP="ssid","password" | 5V TTL 直连 3.3V USART 损坏引脚（需电平转换） | `STM32CubeMX -q project.ioc` | R05-004-stm32-h7-porting-wifi-S2-5001 |
| 快照 3（Wi-Fi/802.11） | ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） | USART_ISR | AT+CIFSR | AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） | `cmake --build build --target firmware` | R05-004-stm32-h7-porting-wifi-S3-2312 |
| 快照 4（Wi-Fi/802.11） | ETH RMII 引脚组（REF_CLK/MDIO/MDC/CRS_DV/RXD0/RXD1/TX_EN/TXD0/TXD1，按 AF 表与 PHY 原理图） | USART_RDR/USART_TDR | AT+CIPSTART="TCP","host",port | HAL_UART_Receive_IT 返回 HAL_BUSY（接收未重新挂起） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-004-stm32-h7-porting-wifi-S4-3639 |
| 快照 5（Wi-Fi/802.11） | ETH PHY 复位/中断 GPIO（按板级原理图，50 MHz 参考时钟按 PHY 要求） | GPIO 配置寄存器（按系列 RM 的 GPIO 章节） | HAL_UART_Init() | HAL_UART_Transmit 超时（波特率/时钟源/电平不匹配） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-004-stm32-h7-porting-wifi-S5-5366 |
| 快照 6（Wi-Fi/802.11） | PA13/PA14（SWD） | EXTI_IMR/EXTI_RTSR（模组 INT/RDY 输入） | HAL_UART_Transmit() | USART 溢出 ORE/FE/NE/PE 置位（未清标志或地线干扰） | `picocom -b 115200 /dev/ttyUSB0` | R05-004-stm32-h7-porting-wifi-S6-6817 |
| 快照 7（Wi-Fi/802.11） | PH0/PH1（HSE 晶振） | DMA_ISR/DMA_CCR（USART RX DMA，按系列） | HAL_UART_Receive_IT() | AT ERROR（模组未就绪/命令集或 CRLF 不匹配） | `arm-none-eabi-gcc --version` | R05-004-stm32-h7-porting-wifi-S7-7507 |
| 快照 8（Wi-Fi/802.11） | NRST/BOOT0/SWD 引脚 | RCC_APB2ENR/RCC_APB1ENR（USART/SPI 时钟使能） | HAL_UART_Receive_DMA() | 模组射频发射时 3.3V 跌落导致 HardFault/复位 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R05-004-stm32-h7-porting-wifi-S8-2619 |
| 快照 9（Wi-Fi/802.11） | USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | USART_CR1 | HAL_UART_AbortReceive_IT() | EXTI 中断未进（EXTI 配置/优先级或 SYSCFG 时钟未开） | `openocd -f interface/stlink.cfg -f target/stm32h7x.cfg` | R05-004-stm32-h7-porting-wifi-S9-0547 |
| 快照 10（Wi-Fi/802.11） | USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | USART_CR2 | HAL_GPIO_EXTI_Callback() | 5V TTL 直连 3.3V USART 损坏引脚（需电平转换） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler` | R05-004-stm32-h7-porting-wifi-S10-9645 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SSID=r05-4091 CH=3 RSSI=-47dBm 0xA351` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V271 |
| V2 | `SSID=r05-1688 CH=2 RSSI=-60dBm 0xDBEC` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V049 |
| V3 | `SSID=r05-3492 CH=4 RSSI=-44dBm 0x8C59` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V894 |
| V4 | `SSID=r05-2695 CH=10 RSSI=-70dBm 0x4F6D` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V807 |
| V5 | `SSID=r05-1184 CH=3 RSSI=-65dBm 0x3FD4` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V914 |
| V6 | `SSID=r05-8440 CH=9 RSSI=-75dBm 0x14BE` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V387 |
| V7 | `SSID=r05-8120 CH=8 RSSI=-51dBm 0x987F` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V558 |
| V8 | `SSID=r05-9195 CH=6 RSSI=-82dBm 0xD6ED` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V319 |
| V9 | `SSID=r05-5416 CH=4 RSSI=-36dBm 0xDD86` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V510 |
| V10 | `SSID=r05-3077 CH=2 RSSI=-73dBm 0x2BD1` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V047 |

## 来源与口径

- ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）
- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）
- ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）

- 口径说明（R05-004-stm32-h7-porting-wifi）：适用 STM32H745ZIT6（双核），主题「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择」，域 Wi-Fi/802.11 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-005（同系列同表型）](./r05-stm32-h7-porting-005.md)
- [上一轮同类速查表 R04](./r04-stm32-h7-porting-004.md)
