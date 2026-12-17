---
title: "STM32WB/WL 移植/验证速查表：从 STM32L1 迁到 STM32WB/WL——外接 AT 网关：DNS 解析与缓存（STM32L1 → STM32WB/WL · R05-002）"
description: "STM32WB/WL 移植/验证速查表：外接 AT 网关：DNS 解析与缓存；适用 Nucleo-WB55RG 与 STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x / STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-wb-wl"
  - "topic/network"
  - "network"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-wb-wl"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32WB/WL / Nucleo-WB55RG / STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x / STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）"
sources:
  - "ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD）"
  - "ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）"
  - "ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）"
---

# STM32WB/WL 移植/验证速查表：从 STM32L1 迁到 STM32WB/WL——外接 AT 网关：DNS 解析与缓存（STM32L1 → STM32WB/WL · R05-002）

> **适用型号/版本**：STM32WB/WL（代表：Nucleo-WB55RG）｜ **SDK/工具链**：STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x / STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-002 ｜ **本页**：R05-002-stm32-wb-wl-porting-network

## 适用范围与版本

- 适用型号：Nucleo-WB55RG
- 芯片/内核：Cortex-M3 32 MHz（超低功耗） / WB：Cortex-M4F 64 MHz + Cortex-M0+ 32 MHz 射频核；WL：Cortex-M4 48 MHz + 射频子系统
- 存储与 SDK：32–512 KB Flash，10–80 KB SRAM / WB 256 KB–1 MB Flash/96–256 KB SRAM；WL 256 KB Flash/64 KB SRAM（含双核/单核版本）；STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x / STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）
- 文档版本：ST RM0038 STM32L151xx/152xx Reference Manual / STM32L1 系列数据手册 / ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual / STM32WB/WL 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TCP/UDP/IP/网络调试：外接 AT 网关：DNS 解析与缓存
- 源平台口径：STM32L1 的 TCP/UDP/IP/网络调试 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。
- 目标平台口径：STM32WB/WL 的 TCP/UDP/IP/网络调试 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。
- 表型/平台组：移植/验证（stm32 / stm32-wb-wl）
- 核验日期：2026-12-16
- 本页编号：R05-002-stm32-wb-wl-porting-network

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32L1 平台迁到 STM32WB/WL 平台**：本页比较 STM32L1 与 STM32WB/WL 在「外接 AT 网关：DNS 解析与缓存」（TCP/UDP/IP/网络调试）上的实现差异，核验日期 2026-12-16，本篇编号 R05-002-stm32-wb-wl-porting-network；源 SDK 基线 STM32CubeL1 v1.10.x，目标 SDK 基线 STM32CubeWB v1.17.x，源文档 ST RM0038 STM32L151xx/152xx Reference Manual，目标文档 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：STM32L1：无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeL1 v1.10.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连。（STM32L1 的 TCP/UDP/IP/网络调试 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。）；STM32WB/WL：STM32WB（Nucleo-WB55RG） 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeWB v1.17.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连。（STM32WB/WL 的 TCP/UDP/IP/网络调试 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 与 AT+CIPMUX=1 分别来自源/目标，逐项核实后再动手改写。
3. **引脚/天线/电平/供电对照**：STM32L1：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）；SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）。STM32WB/WL：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）；SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）。STM32L1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32WB/WL：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；建立逐引脚映射表，比对 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：STM32L1：DMA_ISR/DMA_CCR/USART_RDR（RX DMA 环形缓冲）；GPIO 输出/模式设置寄存器（模组 EN/STATE，按系列 RM）。STM32WB/WL：DMA_ISR/DMA_CCR/USART_RDR（RX DMA 环形缓冲）；GPIO 输出/模式设置寄存器（模组 EN/STATE，按系列 RM）。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ST RM0038 STM32L151xx/152xx Reference Manual 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：STM32L1：AT+CIPCLOSE=0；AT+CIFSR；命令 `echo verify`。STM32WB/WL：AT+CIPCLOSE=0；AT+CIFSR；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档比对。
6. **协议栈/安全/缓冲与迁移对照表运用方法**：STM32L1：若走 SPI W5500+LwIP，则先查 PHY Link、ARP、DHCP 与 pbuf/描述符，再用 ping/tcpdump/日志定位；STM32WB/WL：若走 SPI W5500+LwIP，则先查 PHY Link、ARP、DHCP 与 pbuf/描述符，再用 ping/tcpdump/日志定位。对照表 5 行给出引脚/控制器/API/错误/复验维度，比对卡与示例向量带 R05-002-stm32-wb-wl-porting-network 定位码；先按 设定前查验 SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 与 AT+CIPMUX=1 建立差异清单，再按行复验，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉比对**：除本域 TCP/UDP/IP/网络调试 外，迁移还要比对 Wi-Fi/802.11（Wi-Fi）：STM32L1 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeL1 v1.10.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；STM32WB/WL STM32WB（Nucleo-WB55RG） 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeWB v1.17.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；BLE/蓝牙低功耗（BLE）：STM32L1 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；STM32WB/WL STM32WB（Nucleo-WB55RG） 采用片上 2.4 GHz BLE 射频（STM32CubeWB v1.17.x 与 ST 无线协议栈/CubeWB 工程；协议栈由射频核/应用核协同），应用核负责 GAP/GATT 事件、连接参数与低功耗状态切换，射频校准与天线匹配按 ST 参考设计；以太网/LwIP（以太网）：STM32L1 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeL1 v1.10.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；STM32WB/WL STM32WB（Nucleo-WB55RG） 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeWB v1.17.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；Thread/Zigbee/802.15.4（Thread）：STM32L1 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；STM32WB/WL STM32WB（Nucleo-WB55RG） 采用片上 IEEE 802.15.4 射频（由 ST CubeWB 的 Thread/802.15.4 协议栈运行于射频核，应用核处理 CoAP/UDP/IPv6），Thread 节点角色、入网参数与低功耗由协议栈管理，Wi-Fi 不属本型号片内能力；LoRaWAN/Sub-GHz（LoRaWAN）：STM32L1 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；STM32WB/WL STM32WB（Nucleo-WB55RG） 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MQTT/HTTP/应用协议（MQTT）：STM32L1 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeL1 v1.10.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本篇以 AT 状态机为主线；STM32WB/WL STM32WB（Nucleo-WB55RG） 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeWB v1.17.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本篇以 AT 状态机为主线；TLS/DTLS/安全连接（TLS）：STM32L1 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设定），主控负责时间同步、证书槽位设定与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；STM32WB/WL STM32WB（Nucleo-WB55RG） 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设定），主控负责时间同步、证书槽位设定与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：STM32L1：ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）；BLE 透传模组（USART TX/RX + EN/INT）。STM32WB/WL：W5500 SPI 以太网模块（PA5/6/7 + CS/INT）；ESP-AT Wi-Fi 模组（USART TX/RX）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：STM32L1：DMA 环形缓冲溢出/覆盖（未双缓冲或未更新 tail）；USART 噪声导致 OE/FE 错误（地线/电平）；AT+CIPSTART ERROR（连接数满/协议端口错/网络未就绪）。STM32WB/WL：DMA 环形缓冲溢出/覆盖（未双缓冲或未更新 tail）；USART 噪声导致 OE/FE 错误（地线/电平）；AT+CIPSTART ERROR（连接数满/协议端口错/网络未就绪）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已复验最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：STM32L1：USART 与 W5500 共用 DMA/中断时统一分配优先级与临界区保护；STM32WB/WL：USART 与 W5500 共用 DMA/中断时统一分配优先级与临界区保护。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ST RM0038 STM32L151xx/152xx Reference Manual 与目标 SDK 版本复核勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 STM32WB/WL 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 STM32L1 与 STM32WB/WL 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-002-stm32-wb-wl-porting-network；源侧 STM32L1 根据 ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD） 与 ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 STM32WB/WL 根据 ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC） 与 ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | STM32L1 做法/寄存器/API | STM32WB/WL 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | STM32L1：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | STM32WB/WL：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | 按「外接 AT 网关：DNS 解析与缓存」逐项改写并回归；先查 STM32L1 与 STM32WB/WL 的协议能力口径，再执行验证步骤（R05-002） |
| 控制器实例/寄存器/接口 | STM32L1：DMA_ISR/DMA_CCR/USART_RDR（RX DMA 环形缓冲） | STM32WB/WL：DMA_ISR/DMA_CCR/USART_RDR（RX DMA 环形缓冲） | 按「外接 AT 网关：DNS 解析与缓存」逐项改写并回归；先查 STM32L1 与 STM32WB/WL 的协议能力口径，再执行验证步骤（R05-002） |
| API/命令/工具链 | STM32L1：AT+CIPCLOSE=0 | STM32WB/WL：AT+CIPCLOSE=0 | 按「外接 AT 网关：DNS 解析与缓存」逐项改写并回归；先查 STM32L1 与 STM32WB/WL 的协议能力口径，再执行验证步骤（R05-002） |
| 错误码/重试/日志 | STM32L1：DMA 环形缓冲溢出/覆盖（未双缓冲或未更新 tail） | STM32WB/WL：DMA 环形缓冲溢出/覆盖（未双缓冲或未更新 tail） | 按「外接 AT 网关：DNS 解析与缓存」逐项改写并回归；先查 STM32L1 与 STM32WB/WL 的协议能力口径，再执行验证步骤（R05-002） |
| 固件/安全/验证与回归 | STM32L1：openocd -f interface/stlink.cfg -f target/stm32l1.cfg | STM32WB/WL：openocd -f interface/stlink.cfg -f target/stm32wbx.cfg | 按「外接 AT 网关：DNS 解析与缓存」逐项改写并回归；先查 STM32L1 与 STM32WB/WL 的协议能力口径，再执行验证步骤（R05-002） |

## 命令 / 代码片段

### STM32L1 侧片段

```c
/* STM32Cube HAL · STM32L1 · STM32L1 · R05-002
 * 主题: 外接 AT 网关：DNS 解析与缓存 | SDK: STM32CubeL1 v1.10.x / HAL v1.10.x / LL v1.10.x */
#include "stm32l1xx_hal.h"
static const uint8_t tcp_cmd[] = "AT+CIPSTART=0,\"TCP\",\"broker.local\",1883\r\n";
void r05_tcp_at(UART_HandleTypeDef *huart) {
    /* 外接 ESP-AT 网关 TCP：UART 交叉共地，+IPD 长度按十六进制解析并绑定连接 ID */
    HAL_UART_Transmit(huart, (uint8_t *)tcp_cmd, sizeof(tcp_cmd) - 1, 100);
    /* 命令队列、超时重连与 Keepalive；串口/DMA 配置见 USART_CR1 */
}
```

### STM32WB/WL 侧片段

```c
/* STM32Cube HAL · STM32WB/WL · Nucleo-WB55RG · R05-002
 * 主题: 外接 AT 网关：DNS 解析与缓存 | SDK: STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） */
#include "stm32wbxx_hal.h"
static const uint8_t tcp_cmd[] = "AT+CIPSTART=0,\"TCP\",\"broker.local\",1883\r\n";
void r05_tcp_at(UART_HandleTypeDef *huart) {
    /* 外接 ESP-AT 网关 TCP：UART 交叉共地，+IPD 长度按十六进制解析并绑定连接 ID */
    HAL_UART_Transmit(huart, (uint8_t *)tcp_cmd, sizeof(tcp_cmd) - 1, 100);
    /* 命令队列、超时重连与 Keepalive；串口/DMA 配置见 USART_CR1 */
}
```

## 使用与核验建议

处理 STM32WB/WL（Nucleo-WB55RG）的「外接 AT 网关：DNS 解析与缓存」时，把 SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 作为入口、AT+CIPMUX=1 作为交叉核对项，按对照表与代码片段做最小联调。 本页给出从 STM32L1 平台迁到 STM32WB/WL 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-002-stm32-wb-wl-porting-network）。

## 易错点与边界条件

- DMA 环形缓冲溢出/覆盖（未双缓冲或未更新 tail）（本表 R05-002-stm32-wb-wl-porting-network 观察项）。
- USART 噪声导致 OE/FE 错误（地线/电平）（本表 R05-002-stm32-wb-wl-porting-network 观察项）。
- AT+CIPSTART ERROR（连接数满/协议端口错/网络未就绪）（本篇 R05-002-stm32-wb-wl-porting-network 观察项）。
- 设定边界：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 与 AT+CIPMUX=1 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设定，需按 ST RM0038 STM32L151xx/152xx Reference Manual 对照复位值与保留位。（本表 R05-002-stm32-wb-wl-porting-network）
- 版本边界：R05-002-stm32-wb-wl-porting-network 以 STM32CubeL1 v1.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32L1 平台迁到 STM32WB/WL 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 STM32L1 与 STM32WB/WL 的 TCP/UDP/IP/网络调试 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 的目标接口与 stm32-l1→stm32-wb-wl 差异（R05-002-stm32-wb-wl-porting-network）。
- 步骤 2（控制器/寄存器/接口）：把源侧 DMA_ISR/DMA_CCR/USART_RDR（RX DMA 环形缓冲） 改写为目标侧 DMA_ISR/DMA_CCR/USART_RDR（RX DMA 环形缓冲），重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-002-stm32-wb-wl-porting-network）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 AT+CIPCLOSE=0 改写为目标侧 AT+CIPCLOSE=0，重写连接/收发/重试/TLS 证书与 DMA 环形缓冲溢出/覆盖（未双缓冲或未更新 tail） 的错误恢复（R05-002-stm32-wb-wl-porting-network）。
- 步骤 4（工具链/实测/定位）：按目标侧 `openocd -f interface/stlink.cfg -f target/stm32wbx.cfg` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-002-stm32-wb-wl-porting-network）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 STM32WB/WL 版本、实测数据与遗留差异（R05-002-stm32-wb-wl-porting-network）。

## R05 无线/网络实作任务单（R05-002）

- 任务 A（Nucleo-WB55RG）：围绕「外接 AT 网关：DNS 解析与缓存」在 SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 上搭建最小测试，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并复核 `USART_BRR` 的读回值。
- 任务 B：以 AT+CIPMUX=1 作交叉核对，对照 `USART_ISR` 与 `HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装）` 核对电平、天线/射频与协议状态标志，记录 R05-002 实测数据与日志。
- 任务 C：构造「AT 应答超时（模组忙/串口任务阻塞）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Nucleo-WB55RG｜SDK STM32CubeL1 v1.10.x｜文档 ST RM0038 STM32L151xx/152xx Reference Manual｜主题：TCP/UDP/IP/网络调试（交叉八类）｜R05-002｜本表 R05-002-stm32-wb-wl-porting-network｜核验人/日期：______。

```bash
# R05-002 复核命令单 | STM32WB/WL | Nucleo-WB55RG
# 主题: 外接 AT 网关：DNS 解析与缓存 | 域: TCP/UDP/IP/网络调试 | 焦点: SWDIO/SWCLK（PA13/PA14，调试与烧录保留）
STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
echo 'verify R05-002 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）；SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | DMA_ISR/DMA_CCR/USART_RDR（RX DMA 环形缓冲） / USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） 的复用、电平与天线净空核对 | R05-002-P631 |
| 寄存器/接口与配置值（示例） | GPIO 输出/模式配置寄存器（模组 EN/STATE，按系列 RM） / SPI_CR1/SPI_SR/SPI_DR（W5500 备选路径） | 示例位域/配置值 0x60；按 ST RM0038 STM32L151xx/152xx Reference Manual 读回 | R05-002-R009 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 56 ms；超时示例 788 ms；速率档位示例 500 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-002-T046 |
| 保护/恢复与错误项 | 错误示例：USART 噪声导致 OE/FE 错误（地线/电平）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-002-E746 |
| 复核命令与证据 | `picocom -b 115200 /dev/ttyUSB0` | Nucleo-WB55RG；保留日志/抓包/波形/寄存器读回与版本 | R05-002-C462 |

- 本页核对顺序：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） → GPIO 输出/模式配置寄存器（模组 EN/STATE，按系列 RM） → USART 噪声导致 OE/FE 错误（地线/电平） → `picocom -b 115200 /dev/ttyUSB0`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-002-stm32-wb-wl-porting-network-9890；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TCP/UDP/IP/网络调试） | SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | SPI_CR1/SPI_SR/SPI_DR（W5500 备选路径） | AT+CIPSEND=0,len | 多连接 ID 混用（CIPMUX/连接号未对应） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R05-002-stm32-wb-wl-porting-network-S1-6241 |
| 快照 2（TCP/UDP/IP/网络调试） | I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | USART_CR1 | AT+CIPCLOSE=0 | AT 应答超时（模组忙/串口任务阻塞） | `openocd -f interface/stlink.cfg -f target/stm32wbx.cfg` | R05-002-stm32-wb-wl-porting-network-S2-9281 |
| 快照 3（TCP/UDP/IP/网络调试） | USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | USART_CR2 | AT+CIFSR | 心跳超时未重连（NAT 表老化） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R05-002-stm32-wb-wl-porting-network-S3-6395 |
| 快照 4（TCP/UDP/IP/网络调试） | SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | USART_CR3 | HAL_UART_Init() | DMA 环形缓冲溢出/覆盖（未双缓冲或未更新 tail） | `STM32CubeMX -q project.ioc` | R05-002-stm32-wb-wl-porting-network-S4-7979 |
| 快照 5（TCP/UDP/IP/网络调试） | HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） | USART_BRR | HAL_UART_Transmit() | USART 噪声导致 OE/FE 错误（地线/电平） | `STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000` | R05-002-stm32-wb-wl-porting-network-S5-1217 |
| 快照 6（TCP/UDP/IP/网络调试） | NRST/BOOT0（复位与启动模式，外设不得强拉） | USART_ISR | HAL_UART_Receive_IT() | AT+CIPSTART ERROR（连接数满/协议端口错/网络未就绪） | `cmake --build build --target firmware` | R05-002-stm32-wb-wl-porting-network-S6-5558 |
| 快照 7（TCP/UDP/IP/网络调试） | 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） | USART_RDR/USART_TDR | HAL_UART_Receive_DMA() | AT+CIPSEND ERROR（长度超限或未连接） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-002-stm32-wb-wl-porting-network-S7-5053 |
| 快照 8（TCP/UDP/IP/网络调试） | 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） | DMA_ISR/DMA_CCR/USART_RDR（RX DMA 环形缓冲） | HAL_UART_AbortReceive_IT() | +IPD 帧长度解析错导致数据错位 | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-002-stm32-wb-wl-porting-network-S8-6108 |
| 快照 9（TCP/UDP/IP/网络调试） | ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） | GPIO 输出/模式配置寄存器（模组 EN/STATE，按系列 RM） | HAL_GPIO_EXTI_Callback() | 多连接 ID 混用（CIPMUX/连接号未对应） | `picocom -b 115200 /dev/ttyUSB0` | R05-002-stm32-wb-wl-porting-network-S9-6200 |
| 快照 10（TCP/UDP/IP/网络调试） | PA13/PA14（SWD） | EXTI_IMR（模组事件/INT 输入） | HAL_GetTick() | AT 应答超时（模组忙/串口任务阻塞） | `arm-none-eabi-gcc --version` | R05-002-stm32-wb-wl-porting-network-S10-1045 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RTT=150ms MSS=1363 RTO=1425ms LOSS=1% 0x72` | TCP/UDP 网络性能与丢包记录模板 | R05-002-V909 |
| V2 | `RTT=108ms MSS=861 RTO=1706ms LOSS=0% 0x9B` | TCP/UDP 网络性能与丢包记录模板 | R05-002-V853 |
| V3 | `RTT=146ms MSS=1142 RTO=1810ms LOSS=3% 0x8B` | TCP/UDP 网络性能与丢包记录模板 | R05-002-V287 |
| V4 | `RTT=67ms MSS=1246 RTO=1063ms LOSS=3% 0x2B` | TCP/UDP 网络性能与丢包记录模板 | R05-002-V859 |
| V5 | `RTT=171ms MSS=1399 RTO=1868ms LOSS=1% 0x76` | TCP/UDP 网络性能与丢包记录模板 | R05-002-V224 |
| V6 | `RTT=144ms MSS=1304 RTO=1341ms LOSS=2% 0x27` | TCP/UDP 网络性能与丢包记录模板 | R05-002-V156 |
| V7 | `RTT=49ms MSS=777 RTO=227ms LOSS=1% 0x95` | TCP/UDP 网络性能与丢包记录模板 | R05-002-V607 |
| V8 | `RTT=62ms MSS=563 RTO=1841ms LOSS=1% 0x6D` | TCP/UDP 网络性能与丢包记录模板 | R05-002-V219 |
| V9 | `RTT=28ms MSS=1277 RTO=911ms LOSS=2% 0x6C` | TCP/UDP 网络性能与丢包记录模板 | R05-002-V076 |
| V10 | `RTT=22ms MSS=1247 RTO=207ms LOSS=3% 0x5C` | TCP/UDP 网络性能与丢包记录模板 | R05-002-V441 |

## 来源与口径

- ST RM0038 STM32L151xx/152xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/LCD）
- ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）
- ST STM32L1 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）

- 口径说明（R05-002-stm32-wb-wl-porting-network）：适用 Nucleo-WB55RG，主题「外接 AT 网关：DNS 解析与缓存」，域 TCP/UDP/IP/网络调试 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-003（同系列同表型）](./r05-stm32-wb-wl-porting-003.md)
- [上一轮同类速查表 R04](./r04-stm32-wb-wl-porting-002.md)
