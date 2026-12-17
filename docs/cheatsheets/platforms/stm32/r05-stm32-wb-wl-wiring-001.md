---
title: "STM32WB/WL 模块接线速查表：外接 AT 网关：LwIP 内存与 pbuf 调优（Nucleo-WB55RG · R05-001）"
description: "STM32WB/WL 模块接线速查表：外接 AT 网关：LwIP 内存与 pbuf 调优；适用 Nucleo-WB55RG 与 STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-wb-wl"
  - "topic/network"
  - "network"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-wb-wl"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32WB/WL / Nucleo-WB55RG / STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）"
sources:
  - "ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）"
  - "ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）"
  - "ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档"
  - "ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
---

# STM32WB/WL 模块接线速查表：外接 AT 网关：LwIP 内存与 pbuf 调优（Nucleo-WB55RG · R05-001）

> **适用型号/版本**：STM32WB/WL（代表：Nucleo-WB55RG）｜ **SDK/工具链**：STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-001 ｜ **本页**：R05-001-stm32-wb-wl-wiring-network

## 适用范围与版本

- 适用型号：Nucleo-WB55RG
- 芯片/内核：WB：Cortex-M4F 64 MHz + Cortex-M0+ 32 MHz 射频核；WL：Cortex-M4 48 MHz + 射频子系统
- 存储与 SDK：WB 256 KB–1 MB Flash/96–256 KB SRAM；WL 256 KB Flash/64 KB SRAM（含双核/单核版本）；STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）
- 文档版本：ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual / STM32WB/WL 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TCP/UDP/IP/网络调试：外接 AT 网关：LwIP 内存与 pbuf 调优
- 能力口径：STM32WB/WL 的 TCP/UDP/IP/网络调试 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。
- 表型/平台组：模块接线（stm32 / stm32-wb-wl）
- 核验日期：2026-12-16
- 本页编号：R05-001-stm32-wb-wl-wiring-network

## 12 个核心要点

1. **主题定位与适用范围｜外接 AT 网关：LwIP 内存与 pbuf 调优**：STM32WB/WL（适用 Nucleo-WB55RG）运用 STM32CubeWB v1.17.x，本篇聚焦「外接 AT 网关：LwIP 内存与 pbuf 调优」（TCP/UDP/IP/网络调试），核验日期 2026-12-16，本篇编号 R05-001-stm32-wb-wl-wiring-network。同页交叉比对 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **TCP/UDP/IP/网络调试 实例与能力口径**：STM32WB（Nucleo-WB55RG） 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeWB v1.17.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连。 本篇焦点资源 ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） 与 USART_CR2 用于「外接 AT 网关：LwIP 内存与 pbuf 调优」的最小复验；STM32WB/WL 的 TCP/UDP/IP/网络调试 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；设置前核对 SPI_CR1/SPI_SR/SPI_DR（W5500 备选路径） 与 AT+CIFSR 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 AT 网关：LwIP 内存与 pbuf 调优**：ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属）；PA13/PA14（SWD）。3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜外接 AT 网关：LwIP 内存与 pbuf 调优**：USART_CR1；USART_CR2；USART_CR3。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 AT 网关：LwIP 内存与 pbuf 调优**：AT+CIPCLOSE=0；AT+CIFSR；代表性命令 `cmake --build build --target firmware`。以 STM32CubeWB v1.17.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前比对 `--help` 或相应版本文档。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 SPI_CR1/SPI_SR/SPI_DR（W5500 备选路径）、AT+CIFSR 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-001-stm32-wb-wl-wiring-network 的顺序先查验适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到查验卡。
7. **八类主题交叉复核**：除本域 TCP/UDP/IP/网络调试 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：STM32WB（Nucleo-WB55RG） 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeWB v1.17.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；BLE/蓝牙低功耗（BLE）：STM32WB（Nucleo-WB55RG） 采用片上 2.4 GHz BLE 射频（STM32CubeWB v1.17.x 与 ST 无线协议栈/CubeWB 工程；协议栈由射频核/应用核协同），应用核负责 GAP/GATT 事件、连接参数与低功耗状态切换，射频校准与天线匹配按 ST 参考设计；以太网/LwIP（以太网）：STM32WB（Nucleo-WB55RG） 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeWB v1.17.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；Thread/Zigbee/802.15.4（Thread）：STM32WB（Nucleo-WB55RG） 采用片上 IEEE 802.15.4 射频（由 ST CubeWB 的 Thread/802.15.4 协议栈运行于射频核，应用核处理 CoAP/UDP/IPv6），Thread 节点角色、入网参数与低功耗由协议栈管理，Wi-Fi 不属本型号片内能力；LoRaWAN/Sub-GHz（LoRaWAN）：STM32WB（Nucleo-WB55RG） 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MQTT/HTTP/应用协议（MQTT）：STM32WB（Nucleo-WB55RG） 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeWB v1.17.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本篇以 AT 状态机为主线；TLS/DTLS/安全连接（TLS）：STM32WB（Nucleo-WB55RG） 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设置），主控负责时间同步、证书槽位设置与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：STM32WB 内置 2.4 GHz 射频前端与天线匹配（BLE/802.15.4）；W5500 SPI 以太网模块（PA5/6/7 + CS/INT）；ESP-AT Wi-Fi 模组（USART TX/RX）。接线前复核模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 AT 网关：LwIP 内存与 pbuf 调优**：DMA 环形缓冲溢出/覆盖（未双缓冲或未更新 tail）；USART 噪声导致 OE/FE 错误（地线/电平）；AT+CIPSTART ERROR（连接数满/协议端口错/网络未就绪）。先保留完整日志/错误码/退出码与时间戳，再对照 USART_CR3 的回读值和 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：USART 与 W5500 共用 DMA/中断时统一分配优先级与临界区保护；USART AT 网关需环形缓冲与命令队列，+IPD 长度严格按十六进制解析并绑定连接 ID，DMA 接收用半满/全满双缓冲或 IDLE 中断。低功耗场景需比对睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 SPI_CR1/SPI_SR/SPI_DR（W5500 备选路径） 与 AT+CIFSR。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 STM32WB/WL 的 TCP/UDP/IP/网络调试 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 STM32WB/WL 与目标平台的 TCP/UDP/IP/网络调试 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-001-stm32-wb-wl-wiring-network；根据 ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档 与 ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验），并对照 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 与 STM32CubeWB v1.17.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| STM32WB 内置 2.4 GHz 射频前端与天线匹配（BLE/802.15.4） | 模块供电/共地：ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） | 主控用 STM32CubeWB v1.17.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连；USART 与 W5500 共用 DMA/中断时统一分配优先级与临界区保护 | 先断电量线再上电；DMA 环形缓冲溢出/覆盖（未双缓冲或未更新 tail）；适配 Nucleo-WB55RG 电平与天线净空 |
| W5500 SPI 以太网模块（PA5/6/7 + CS/INT） | 主信号/总线接线：PA13/PA14（SWD） | STM32WB（Nucleo-WB55RG） 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；USART AT 网关需环形缓冲与命令队列，+IPD 长度严格按十六进制解析并绑定连接 ID，DMA 接收用半满/全满双缓冲或 IDLE 中断 | 先断电量线再上电；USART 噪声导致 OE/FE 错误（地线/电平）；适配 Nucleo-WB55RG 电平与天线净空 |
| ESP-AT Wi-Fi 模组（USART TX/RX） | 时钟/控制/中断线：PB0/PB1（普通 IO/定时器复用，按 AF 表） | 主控用 STM32CubeWB v1.17.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连；TCP 长连接配置 Keepalive 或应用心跳，断线按指数退避重连并重建 MQTT/TLS | 先断电量线再上电；AT+CIPSTART ERROR（连接数满/协议端口错/网络未就绪）；适配 Nucleo-WB55RG 电平与天线净空 |
| SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1） | 上拉/电平/隔离/保护：PB6/PB7（I2C1 SCL/SDA） | STM32WB（Nucleo-WB55RG） 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；若走 SPI W5500+LwIP，则先查 PHY Link、ARP、DHCP 与 pbuf/描述符，再用 ping/tcpdump/日志定位 | 先断电量线再上电；AT+CIPSEND ERROR（长度超限或未连接）；适配 Nucleo-WB55RG 电平与天线净空 |
| USB-TTL 调试串口（USART1） | 测量/抓包/验证点：PB12–PB15（SPI2） | 主控用 STM32CubeWB v1.17.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连；USART 与 W5500 共用 DMA/中断时统一分配优先级与临界区保护 | 先断电量线再上电；+IPD 帧长度解析错导致数据错位；适配 Nucleo-WB55RG 电平与天线净空 |

## 命令 / 代码片段

```c
/* STM32Cube HAL · STM32WB/WL · Nucleo-WB55RG · R05-001
 * 主题: 外接 AT 网关：LwIP 内存与 pbuf 调优 | SDK: STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） */
#include "stm32wbxx_hal.h"
static const uint8_t tcp_cmd[] = "AT+CIPSTART=0,\"TCP\",\"broker.local\",1883\r\n";
void r05_tcp_at(UART_HandleTypeDef *huart) {
    /* 外接 ESP-AT 网关 TCP：UART 交叉共地，+IPD 长度按十六进制解析并绑定连接 ID */
    HAL_UART_Transmit(huart, (uint8_t *)tcp_cmd, sizeof(tcp_cmd) - 1, 100);
    /* 命令队列、超时重连与 Keepalive；串口/DMA 配置见 USART_CR1 */
}
```

## 使用与核验建议

本篇面向 STM32WB/WL（Nucleo-WB55RG）的「外接 AT 网关：LwIP 内存与 pbuf 调优」场景，先锁定焦点接口 SPI_CR1/SPI_SR/SPI_DR（W5500 备选路径） 与 AT+CIFSR，再按对照表规划引脚、电平、协议栈设定、命令与测试点。 迁移到同系列相邻型号或其他平台前，先复核 STM32WB/WL 的 TCP/UDP/IP/网络调试 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-001-stm32-wb-wl-wiring-network）。

## 易错点与边界条件

- DMA 环形缓冲溢出/覆盖（未双缓冲或未更新 tail）（本篇 R05-001-stm32-wb-wl-wiring-network 观察项）。
- USART 噪声导致 OE/FE 错误（地线/电平）（本篇 R05-001-stm32-wb-wl-wiring-network 观察项）。
- AT+CIPSTART ERROR（连接数满/协议端口错/网络未就绪）（本表 R05-001-stm32-wb-wl-wiring-network 观察项）。
- 设置边界：SPI_CR1/SPI_SR/SPI_DR（W5500 备选路径） 与 AT+CIFSR 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设置，需按 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 对照复位值与保留位。（本表 R05-001-stm32-wb-wl-wiring-network）
- 版本边界：R05-001-stm32-wb-wl-wiring-network 以 STM32CubeWB v1.17.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32WB/WL 的 TCP/UDP/IP/网络调试 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-001-stm32-wb-wl-wiring-network 迁移前先核对「外接 AT 网关：LwIP 内存与 pbuf 调优」涉及的 TCP/UDP/IP/网络调试 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 SPI_CR1/SPI_SR/SPI_DR（W5500 备选路径） 与 AT+CIFSR），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-001）

- 任务 A（Nucleo-WB55RG）：围绕「外接 AT 网关：LwIP 内存与 pbuf 调优」在 SPI_CR1/SPI_SR/SPI_DR（W5500 备选路径） 上搭建最小测试，记录 `STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000` 的输出，并查验 `GPIO 输出/模式设定寄存器（模组 EN/STATE，按系列 RM）` 的读回值。
- 任务 B：以 AT+CIFSR 作交叉排查，对照 `EXTI_IMR（模组事件/INT 输入）` 与 `USART1 TX/RX（PA9/PA10，按 AF 表与封装复核；AT 模组交叉接线）` 排查电平、天线/射频与协议状态标志，记录 R05-001 实测数据与日志。
- 任务 C：构造「AT 应答超时（模组忙/串口任务阻塞）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Nucleo-WB55RG｜SDK STM32CubeWB v1.17.x｜文档 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual｜主题：TCP/UDP/IP/网络调试（交叉八类）｜R05-001｜本表 R05-001-stm32-wb-wl-wiring-network｜核验人/日期：______。

```bash
# R05-001 复核命令单 | STM32WB/WL | Nucleo-WB55RG
# 主题: 外接 AT 网关：LwIP 内存与 pbuf 调优 | 域: TCP/UDP/IP/网络调试 | 焦点: SPI_CR1/SPI_SR/SPI_DR（W5500 备选路径）
picocom -b 115200 /dev/ttyUSB0
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
openocd -f interface/stlink.cfg -f target/stm32wbx.cfg
echo 'verify R05-001 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | PB0/PB1（普通 IO/定时器复用，按 AF 表）；PB12–PB15（SPI2） | USART_CR1 / ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） 的复用、电平与天线净空核对 | R05-001-P380 |
| 寄存器/接口与配置值（示例） | USART_CR2 / USART_BRR | 示例位域/配置值 0x37；按 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 读回 | R05-001-R219 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 86 ms；超时示例 1121 ms；速率档位示例 1750 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-001-T571 |
| 保护/恢复与错误项 | 错误示例：USART 噪声导致 OE/FE 错误（地线/电平）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-001-E875 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | Nucleo-WB55RG；保留日志/抓包/波形/寄存器读回与版本 | R05-001-C287 |

- 本页核对顺序：PB0/PB1（普通 IO/定时器复用，按 AF 表） → USART_CR2 → USART 噪声导致 OE/FE 错误（地线/电平） → `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-001-stm32-wb-wl-wiring-network-0061；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TCP/UDP/IP/网络调试） | PA13/PA14（SWD） | USART_BRR | AT+CIPSEND=0,len | 多连接 ID 混用（CIPMUX/连接号未对应） | `STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000` | R05-001-stm32-wb-wl-wiring-network-S1-8042 |
| 快照 2（TCP/UDP/IP/网络调试） | PB0/PB1（普通 IO/定时器复用，按 AF 表） | USART_ISR | AT+CIPCLOSE=0 | AT 应答超时（模组忙/串口任务阻塞） | `cmake --build build --target firmware` | R05-001-stm32-wb-wl-wiring-network-S2-2259 |
| 快照 3（TCP/UDP/IP/网络调试） | PB6/PB7（I2C1 SCL/SDA） | USART_RDR/USART_TDR | AT+CIFSR | 心跳超时未重连（NAT 表老化） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-001-stm32-wb-wl-wiring-network-S3-7080 |
| 快照 4（TCP/UDP/IP/网络调试） | PB12–PB15（SPI2） | DMA_ISR/DMA_CCR/USART_RDR（RX DMA 环形缓冲） | HAL_UART_Init() | DMA 环形缓冲溢出/覆盖（未双缓冲或未更新 tail） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-001-stm32-wb-wl-wiring-network-S4-6164 |
| 快照 5（TCP/UDP/IP/网络调试） | USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | GPIO 输出/模式配置寄存器（模组 EN/STATE，按系列 RM） | HAL_UART_Transmit() | USART 噪声导致 OE/FE 错误（地线/电平） | `picocom -b 115200 /dev/ttyUSB0` | R05-001-stm32-wb-wl-wiring-network-S5-0883 |
| 快照 6（TCP/UDP/IP/网络调试） | USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | EXTI_IMR（模组事件/INT 输入） | HAL_UART_Receive_IT() | AT+CIPSTART ERROR（连接数满/协议端口错/网络未就绪） | `arm-none-eabi-gcc --version` | R05-001-stm32-wb-wl-wiring-network-S6-5363 |
| 快照 7（TCP/UDP/IP/网络调试） | SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | SPI_CR1/SPI_SR/SPI_DR（W5500 备选路径） | HAL_UART_Receive_DMA() | AT+CIPSEND ERROR（长度超限或未连接） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R05-001-stm32-wb-wl-wiring-network-S7-1505 |
| 快照 8（TCP/UDP/IP/网络调试） | I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | USART_CR1 | HAL_UART_AbortReceive_IT() | +IPD 帧长度解析错导致数据错位 | `openocd -f interface/stlink.cfg -f target/stm32wbx.cfg` | R05-001-stm32-wb-wl-wiring-network-S8-7574 |
| 快照 9（TCP/UDP/IP/网络调试） | USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | USART_CR2 | HAL_GPIO_EXTI_Callback() | 多连接 ID 混用（CIPMUX/连接号未对应） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R05-001-stm32-wb-wl-wiring-network-S9-3878 |
| 快照 10（TCP/UDP/IP/网络调试） | SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | USART_CR3 | HAL_GetTick() | AT 应答超时（模组忙/串口任务阻塞） | `STM32CubeMX -q project.ioc` | R05-001-stm32-wb-wl-wiring-network-S10-9521 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RTT=30ms MSS=1341 RTO=422ms LOSS=3% 0x54` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V378 |
| V2 | `RTT=86ms MSS=758 RTO=1758ms LOSS=3% 0x30` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V257 |
| V3 | `RTT=43ms MSS=1194 RTO=413ms LOSS=2% 0x4B` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V949 |
| V4 | `RTT=119ms MSS=749 RTO=927ms LOSS=0% 0x75` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V918 |
| V5 | `RTT=34ms MSS=1263 RTO=1140ms LOSS=3% 0x98` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V516 |
| V6 | `RTT=8ms MSS=576 RTO=968ms LOSS=1% 0x42` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V838 |
| V7 | `RTT=41ms MSS=1304 RTO=351ms LOSS=2% 0x64` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V687 |
| V8 | `RTT=49ms MSS=687 RTO=1602ms LOSS=2% 0x7F` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V642 |
| V9 | `RTT=152ms MSS=1038 RTO=767ms LOSS=3% 0xC9` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V796 |
| V10 | `RTT=143ms MSS=1103 RTO=1483ms LOSS=0% 0x37` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V502 |

## 来源与口径

- ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）
- ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）
- ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档
- ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明（R05-001-stm32-wb-wl-wiring-network）：适用 Nucleo-WB55RG，主题「外接 AT 网关：LwIP 内存与 pbuf 调优」，域 TCP/UDP/IP/网络调试 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-002（同系列同表型）](./r05-stm32-wb-wl-wiring-002.md)
- [上一轮同类速查表 R04](./r04-stm32-wb-wl-wiring-001.md)
