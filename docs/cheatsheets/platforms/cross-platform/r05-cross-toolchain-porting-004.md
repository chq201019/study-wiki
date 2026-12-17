---
title: "跨平台工具链命令｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——外接 AT 网关：LwIP 内存与 pbuf 调优（R05-004）"
description: "STM32F1 ↔ STC8 移植/验证速查表：外接 AT 网关：LwIP 内存与 pbuf 调优；适用 STM32F1 ↔ STC8 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-toolchain"
  - "topic/network"
  - "network"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-toolchain"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ STC8 / STM32F1 ↔ STC8 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "STC8H 定时器/互补 PWM/ADC/DMA/USB 章节"
---

# 跨平台工具链命令｜STM32F1 ↔ STC8 移植/验证速查表：从 STM32F1 迁到 STC8——外接 AT 网关：LwIP 内存与 pbuf 调优（R05-004）

> **适用型号/版本**：STM32F1 ↔ STC8（代表：STM32F1 ↔ STC8）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-004 ｜ **本页**：R05-004-cross-toolchain-porting-network

## 适用范围与版本

- 适用型号：STM32F1 ↔ STC8
- 芯片/内核：Cortex-M3 72 MHz / 1T 增强型 8051（现代 STC8 内核，48 MHz 级）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / STC8H8K64U：8 KB SRAM + 64 KB Flash + 内部 EEPROM（IAP）；STC8A8K64D4：8 KB SRAM + 64 KB Flash；STC8G1K08A：1 KB SRAM + 8 KB Flash；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TCP/UDP/IP/网络调试：外接 AT 网关：LwIP 内存与 pbuf 调优
- 能力口径A：STM32F1 的 TCP/UDP/IP/网络调试 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。
- 能力口径B：STC8 的 TCP/UDP/IP/网络调试 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。
- 表型/平台组：移植/验证（cross-platform / cross-toolchain）
- 核验日期：2026-12-16
- 本页编号：R05-004-cross-toolchain-porting-network

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F1 平台迁到 STC8 平台**：本篇比较 STM32F1 与 STC8 在「外接 AT 网关：LwIP 内存与 pbuf 调优」（TCP/UDP/IP/网络调试）上的实现差异，核验日期 2026-12-16，本篇编号 R05-004-cross-toolchain-porting-network；源 SDK 基线 STM32CubeF1 v1.8.x，目标 SDK 基线 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0，源文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual，目标文档 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：STM32F1：无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连。（STM32F1 的 TCP/UDP/IP/网络调试 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。）；STC8：无片内 LwIP/IP 协议栈，本页经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 串口中断 + 环形缓冲解析 +IPD 与连接状态；也可经 W5500 实现 Modbus TCP/小 Socket 服务，但需评估 RAM。（STC8 的 TCP/UDP/IP/网络调试 按外接 AT 网关/模组（UART/SPI）承载，主控仅做行状态机与重试。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 USART_CR1 与 SPDAT = byte; while (!(SPSTAT & 0x80)) 分别来自源/目标，逐项核实后再动手改写。
3. **引脚/天线/电平/供电对照**：STM32F1：HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装）；NRST/BOOT0（复位与启动模式，外设不得强拉）。STC8：模块 EN/RST/STATE（GPIO 推挽/准双向输出与 INT0/INT1/Px 中断输入）；3.3V LDO 与 5V↔3.3V 电平转换（模组独立供电共地，留 500 mA 峰值余量）。STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STC8：1.9–5.5 V（按 STC8 子型号；高发 3.3/5 V）；建立逐引脚映射表，复核 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：STM32F1：DMA_ISR/DMA_CCR/USART_RDR（RX DMA 环形缓冲）；GPIO 输出/模式设置寄存器（模组 EN/STATE，按系列 RM）。STC8：S2BUF；S3CON。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ST RM0008 STM32F101/102/103/105/107 Reference Manual 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：STM32F1：HAL_UART_Init()；HAL_UART_Transmit()；命令 `echo verify`。STC8：SPDAT = byte; while (!(SPSTAT & 0x80))；I2CCFG/I2CMSCR/I2CMSST 发起 I2C START/发送；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设定与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档比对。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：STM32F1：USART AT 网关需环形缓冲与命令队列，+IPD 长度严格按十六进制解析并绑定连接 ID，DMA 接收用半满/全满双缓冲或 IDLE 中断；STC8：8051 的 TCP/UDP 网络通过外接 AT 网关实现：UART 中断写入小环形缓冲，主循环按 CRLF 解析响应、按十六进制解析 +IPD 长度并绑定连接 ID。对照表 5 行给出引脚/控制器/API/错误/测试维度，比对卡与示例向量带 R05-004-cross-toolchain-porting-network 定位码；先按 记录与复现时保留 USART_CR1 与 SPDAT = byte; while (!(SPSTAT & 0x80)) 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉复核**：除本域 TCP/UDP/IP/网络调试 外，迁移还要复核 Wi-Fi/802.11（Wi-Fi）：STM32F1 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF1 v1.8.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；STC8 无片内 Wi-Fi，本篇经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 的 SFR 串口驱动 + 行缓冲状态机运行；STC8 为 1T 增强型 8051，带硬件 SPI、I2C 与多 UART（S2/S3/S4CON，按具体型号）、GPIO 推挽/开漏可配；BLE/蓝牙低功耗（BLE）：STM32F1 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；STC8 无片内 BLE，本篇经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 SFR 串口驱动维护状态机与重试；8051 只做 AT 行解析与 GPIO 控制，不运行蓝牙协议栈；以太网/LwIP（以太网）：STM32F1 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeF1 v1.8.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；STC8 无内置以太网 MAC，本篇经 硬件 SPI（SPCTL/SPSTAT/SPDAT，按 P_SW 切脚） 外接 W5500 以太网控制器，主控访问 W5500 Socket 寄存器并通过 GPIO 控制 CS/INT/RST；8051 与 3.3V W5500 之间务必 5V↔3.3V 电平转换；Thread/Zigbee/802.15.4（Thread）：STM32F1 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；STC8 无片内 IEEE 802.15.4，本篇经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 串口驱动解析事件并维护入网状态；Thread 入网参数与边界路由器由外部约定，不声称片内 Thread/Zigbee 能力；LoRaWAN/Sub-GHz（LoRaWAN）：STM32F1 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；STC8 无内置 Sub-GHz，本篇经 硬件 SPI（SPCTL/SPSTAT/SPDAT，按 P_SW 切脚） 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 实现 SPI/UART 时序、状态机与重试；射频与 LoRaWAN 协议栈由模组完成，8051 仅处理命令/事件与低功耗调度；MQTT/HTTP/应用协议（MQTT）：STM32F1 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本篇以 AT 状态机为主线；STC8 无片内 TCP/IP 与 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控以 STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 串口中断 + 固定行缓冲解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP/mbedTLS；TLS/DTLS/安全连接（TLS）：STM32F1 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设置），主控负责时间同步、证书槽位设置与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；STC8 不在 8-bit 8051 上原生运行 mbedTLS/TLS 栈，本篇由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设置、主机名校验参数与握手失败重试。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：STM32F1：ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）；BLE 透传模组（USART TX/RX + EN/INT）。STC8：W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）；BLE 透传模组（UART TX/RX + EN）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：STM32F1：AT 应答超时（模组忙/串口任务阻塞）；心跳超时未重连（NAT 表老化）；DMA 环形缓冲溢出/覆盖（未双缓冲或未更新 tail）。STC8：AT 应答超时（模组忙/串口中断阻塞）；心跳超时未重连（NAT 老化）；串口环形缓冲溢出（8051 RAM 太小/处理过慢）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：STM32F1：TCP 长连接设定 Keepalive 或应用心跳，断线按指数退避重连并重建 MQTT/TLS；STC8：命令队列一次只发一条并等待 OK/ERROR，超时重试，长连接加 Keepalive/应用心跳。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与目标 SDK 版本复核勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 STC8 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 STM32F1 与 STC8 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-004-cross-toolchain-porting-network；源侧 STM32F1 依据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 STC8 依据 STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验） 与 STC8H 定时器/互补 PWM/ADC/DMA/USB 章节，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 对照维度 | STM32F1 做法/事实 | STC8 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | STM32F1：HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） | STC8：模块 EN/RST/STATE（GPIO 推挽/准双向输出与 INT0/INT1/Px 中断输入） | 按「外接 AT 网关：LwIP 内存与 pbuf 调优」逐项改写并回归；先查 STM32F1 与 STC8 的协议能力口径，再执行验证步骤（R05-004） |
| 控制器实例/寄存器/接口 | STM32F1：DMA_ISR/DMA_CCR/USART_RDR（RX DMA 环形缓冲） | STC8：S2BUF | 按「外接 AT 网关：LwIP 内存与 pbuf 调优」逐项改写并回归；先查 STM32F1 与 STC8 的协议能力口径，再执行验证步骤（R05-004） |
| API/命令/工具链 | STM32F1：HAL_UART_Init() | STC8：SPDAT = byte; while (!(SPSTAT & 0x80)) | 按「外接 AT 网关：LwIP 内存与 pbuf 调优」逐项改写并回归；先查 STM32F1 与 STC8 的协议能力口径，再执行验证步骤（R05-004） |
| 错误码/重试/日志 | STM32F1：AT 应答超时（模组忙/串口任务阻塞） | STC8：AT 应答超时（模组忙/串口中断阻塞） | 按「外接 AT 网关：LwIP 内存与 pbuf 调优」逐项改写并回归；先查 STM32F1 与 STC8 的协议能力口径，再执行验证步骤（R05-004） |
| 固件/安全/验证与回归 | STM32F1：openocd -f interface/stlink.cfg -f target/stm32f1x.cfg | STC8：STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动 | 按「外接 AT 网关：LwIP 内存与 pbuf 调优」逐项改写并回归；先查 STM32F1 与 STC8 的协议能力口径，再执行验证步骤（R05-004） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube HAL · STM32F1 · STM32F1 · R05-004
 * 主题: 外接 AT 网关：LwIP 内存与 pbuf 调优 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） */
#include "stm32f1xx_hal.h"
static const uint8_t tcp_cmd[] = "AT+CIPSTART=0,\"TCP\",\"broker.local\",1883\r\n";
void r05_tcp_at(UART_HandleTypeDef *huart) {
    /* 外接 ESP-AT 网关 TCP：UART 交叉共地，+IPD 长度按十六进制解析并绑定连接 ID */
    HAL_UART_Transmit(huart, (uint8_t *)tcp_cmd, sizeof(tcp_cmd) - 1, 100);
    /* 命令队列、超时重连与 Keepalive；串口/DMA 配置见 USART_CR1 */
}
```

### STC8 侧片段

```c
/* SDCC 4.4.0 / Keil C51 · STC8 · STC8 · R05-004
 * 主题: 外接 AT 网关：LwIP 内存与 pbuf 调优 | SDK: STC-ISP v6.9x（UART/USB 下载）/ SDCC 4.4.0 / Keil C51 9.61 / stcgal 1.6 */
#include "stc8h.h"
static void r05_uart_init(void) {
    SCON = 0x50; TMOD = (TMOD & 0x0F) | 0x20;
    TH1 = 0xFD; TL1 = 0xFD; TR1 = 1; ES = 1; EA = 1; /* 11.0592MHz 115200，按时钟重算 */
}
static void r05_uart_send(const char *s) {
    while (*s) { SBUF = (unsigned char)*s++; while (!TI) {} TI = 0; }
}
void r05_at_start(void) {
    r05_uart_init();
    r05_uart_send("AT+CIPSTART=0,\"TCP\",\"broker.local\",1883\r\n");
    /* 中断只收发字节，主循环解析 OK/ERROR；5V 与 3.3V 模组必须电平转换共地（P_SW1） */
}
```

## 使用与核验建议

处理 STM32F1 ↔ STC8（STM32F1 ↔ STC8）的「外接 AT 网关：LwIP 内存与 pbuf 调优」时，把 STC8：P_SW1 作为入口、STC8：SBUF = c; while (!TI); TI = 0 作为交叉查验项，按对照表与代码片段做最小联调。 本页给出从 STM32F1 平台迁到 STC8 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-004-cross-toolchain-porting-network）。

## 易错点与边界条件

- STC8：AT+CIPSTART ERROR（连接数满/端口错/网络未就绪）（本篇 R05-004-cross-toolchain-porting-network 观察项）。
- STC8：AT+CIPSEND ERROR（长度超限/未连接）（本表 R05-004-cross-toolchain-porting-network 观察项）。
- STC8：+IPD 长度解析错导致数据错位（本篇 R05-004-cross-toolchain-porting-network 观察项）。
- 电气与射频边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STC8：1.9–5.5 V（按 STC8 子型号；高发 3.3/5 V）；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「外接 AT 网关：LwIP 内存与 pbuf 调优」结果，超出本表手册范围的操作不得作为量产根据。（本表 R05-004-cross-toolchain-porting-network）
- 版本边界：R05-004-cross-toolchain-porting-network 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 STC8 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 STM32F1 与 STC8 的 TCP/UDP/IP/网络调试 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 STC8：P_SW1 的目标接口与 stm32-f1→stc8 差异（R05-004-cross-toolchain-porting-network）。
- 步骤 2（控制器/寄存器/接口）：把源侧 DMA_ISR/DMA_CCR/USART_RDR（RX DMA 环形缓冲） 改写为目标侧 S2BUF，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-004-cross-toolchain-porting-network）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 HAL_UART_Init() 改写为目标侧 SPDAT = byte; while (!(SPSTAT & 0x80))，重写连接/收发/重试/TLS 证书与 AT 应答超时（模组忙/串口中断阻塞） 的错误恢复（R05-004-cross-toolchain-porting-network）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STC-ISP GUI：选择 STC8H 型号/IRC 频率/USB 或串口下载/冷启动` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-004-cross-toolchain-porting-network）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 STC8 版本、实测数据与遗留差异（R05-004-cross-toolchain-porting-network）。

## R05 无线/网络实作任务单（R05-004）

- 任务 A（STM32F1 ↔ STC8）：围绕「外接 AT 网关：LwIP 内存与 pbuf 调优」在 STC8：P_SW1 上搭建最小复验，记录 `sdcc -mmcs51 --model-large -o firmware.ihx main.c` 的输出，并查验 `STM32F1：USART_BRR` 的读回值。
- 任务 B：以 STC8：SBUF = c; while (!TI); TI = 0 作交叉排查，对照 `STM32F1：USART_SR` 与 `STM32F1：SWDIO/SWCLK（PA13/PA14，调试与烧录保留）` 排查电平、天线/射频与协议状态标志，记录 R05-004 实测数据与日志。
- 任务 C：构造「STM32F1：+IPD 帧长度解析错导致数据错位」边界场景，按本篇定位步骤排查并用 `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32F1 ↔ STC8｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：TCP/UDP/IP/网络调试（交叉八类）｜R05-004｜本表 R05-004-cross-toolchain-porting-network｜核验人/日期：______。

```bash
# R05-004 复核命令单 | STM32F1 ↔ STC8 | STM32F1 ↔ STC8
# 主题: 外接 AT 网关：LwIP 内存与 pbuf 调优 | 域: TCP/UDP/IP/网络调试 | 焦点: STC8：P_SW1
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
picocom -b 115200 /dev/ttyUSB0
arm-none-eabi-gcc --version
echo 'verify R05-004 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | STM32F1：SWDIO/SWCLK（PA13/PA14，调试与烧录保留）；STC8：P1.0–P1.7（PWM/ADC/GPIO 复用） | STC8：P_SW2 / STM32F1：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） 的复用、电平与天线净空核对 | R05-004-P082 |
| 寄存器/接口与配置值（示例） | STC8：P_SW3 / STC8：SBUF | 示例位域/配置值 0x3D；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R05-004-R804 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 39 ms；超时示例 1192 ms；速率档位示例 300 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-004-T936 |
| 保护/恢复与错误项 | 错误示例：STC8：AT+CIPSEND ERROR（长度超限/未连接）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-004-E199 |
| 复核命令与证据 | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | STM32F1 ↔ STC8；保留日志/抓包/波形/寄存器读回与版本 | R05-004-C986 |

- 本页核对顺序：STM32F1：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） → STC8：P_SW3 → STC8：AT+CIPSEND ERROR（长度超限/未连接） → `sdcc -mmcs51 --model-large -o firmware.ihx main.c`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-004-cross-toolchain-porting-network-8102；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 STM32F1：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TCP/UDP/IP/网络调试） | STC8：P1.0–P1.7（PWM/ADC/GPIO 复用） | STC8：SBUF | STM32F1：HAL_UART_Transmit() | STM32F1：AT+CIPSEND ERROR（长度超限或未连接） | `cmake --build build --target firmware` | R05-004-cross-toolchain-porting-network-S1-0370 |
| 快照 2（TCP/UDP/IP/网络调试） | STC8：P2.0–P2.7（PWM/GPIO/外设复用） | STM32F1：USART_CR1 | STM32F1：HAL_UART_Receive_IT() | STM32F1：+IPD 帧长度解析错导致数据错位 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-004-cross-toolchain-porting-network-S2-6204 |
| 快照 3（TCP/UDP/IP/网络调试） | STC8：P3.0/RXD/USB D-（STC8H8K64U） | STM32F1：USART_CR2 | STM32F1：HAL_UART_Receive_DMA() | STM32F1：多连接 ID 混用（CIPMUX/连接号未对应） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-004-cross-toolchain-porting-network-S3-3643 |
| 快照 4（TCP/UDP/IP/网络调试） | STC8：P3.1/TXD/USB D+（STC8H8K64U） | STM32F1：USART_CR3 | STM32F1：HAL_UART_AbortReceive_IT() | STC8：AT+CIPSTART ERROR（连接数满/端口错/网络未就绪） | `picocom -b 115200 /dev/ttyUSB0` | R05-004-cross-toolchain-porting-network-S4-3558 |
| 快照 5（TCP/UDP/IP/网络调试） | STC8：UART TXD/RXD（P3.1/P3.0，接 3.3V 模组必须 5V↔3.3V 电平转换/分压，TX/RX 交叉共地） | STM32F1：USART_BRR | STC8：P_SW2 /= 0x80（使能扩展 SFR 访问） | STC8：AT+CIPSEND ERROR（长度超限/未连接） | `arm-none-eabi-gcc --version` | R05-004-cross-toolchain-porting-network-S5-9569 |
| 快照 6（TCP/UDP/IP/网络调试） | STM32F1：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | STM32F1：USART_SR | STC8：SCON = 0x50 | STC8：+IPD 长度解析错导致数据错位 | `sdcc --version` | R05-004-cross-toolchain-porting-network-S6-7354 |
| 快照 7（TCP/UDP/IP/网络调试） | STM32F1：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | STC8：P_SW1 | STC8：SBUF = c; while (!TI); TI = 0 | STC8：多连接 ID 混用（CIPMUX/连接号不对应） | `sdcc -mmcs51 --model-large -o firmware.ihx main.c` | R05-004-cross-toolchain-porting-network-S7-8128 |
| 快照 8（TCP/UDP/IP/网络调试） | STM32F1：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | STC8：P_SW2 | STC8：void uart_isr(void) interrupt 4 | STM32F1：AT+CIPSTART ERROR（连接数满/协议端口错/网络未就绪） | `packihx firmware.ihx > firmware.hex` | R05-004-cross-toolchain-porting-network-S8-8654 |
| 快照 9（TCP/UDP/IP/网络调试） | STM32F1：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | STC8：P_SW3 | STC8：S4CON/S4BUF 操作第 4 串口（按具体型号） | STM32F1：AT+CIPSEND ERROR（长度超限或未连接） | `stcgal -P stc8 -p /dev/ttyUSB0 firmware.hex` | R05-004-cross-toolchain-porting-network-S9-1636 |
| 快照 10（TCP/UDP/IP/网络调试） | STM32F1：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | STC8：SCON | STM32F1：HAL_UART_Init() | STM32F1：+IPD 帧长度解析错导致数据错位 | `cmake --build build --target firmware` | R05-004-cross-toolchain-porting-network-S10-7103 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RTT=65ms MSS=1042 RTO=1670ms LOSS=2% 0xC7` | TCP/UDP 网络性能与丢包记录模板 | R05-004-V641 |
| V2 | `RTT=147ms MSS=1106 RTO=1462ms LOSS=0% 0x80` | TCP/UDP 网络性能与丢包记录模板 | R05-004-V717 |
| V3 | `RTT=31ms MSS=898 RTO=730ms LOSS=4% 0xA3` | TCP/UDP 网络性能与丢包记录模板 | R05-004-V183 |
| V4 | `RTT=3ms MSS=1066 RTO=1769ms LOSS=4% 0xE8` | TCP/UDP 网络性能与丢包记录模板 | R05-004-V035 |
| V5 | `RTT=171ms MSS=1205 RTO=849ms LOSS=1% 0xEF` | TCP/UDP 网络性能与丢包记录模板 | R05-004-V107 |
| V6 | `RTT=130ms MSS=1185 RTO=941ms LOSS=4% 0xBE` | TCP/UDP 网络性能与丢包记录模板 | R05-004-V945 |
| V7 | `RTT=110ms MSS=1277 RTO=539ms LOSS=0% 0x18` | TCP/UDP 网络性能与丢包记录模板 | R05-004-V852 |
| V8 | `RTT=22ms MSS=875 RTO=265ms LOSS=2% 0x1A` | TCP/UDP 网络性能与丢包记录模板 | R05-004-V322 |
| V9 | `RTT=160ms MSS=601 RTO=607ms LOSS=1% 0xDF` | TCP/UDP 网络性能与丢包记录模板 | R05-004-V035 |
| V10 | `RTT=66ms MSS=943 RTO=1781ms LOSS=3% 0x53` | TCP/UDP 网络性能与丢包记录模板 | R05-004-V004 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- STC8H8K64U/STC8A8K64D4 系列数据手册（宏晶科技，2026-12 核验）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- STC8H 定时器/互补 PWM/ADC/DMA/USB 章节

- 口径说明（R05-004-cross-toolchain-porting-network）：适用 STM32F1 ↔ STC8，主题「外接 AT 网关：LwIP 内存与 pbuf 调优」，域 TCP/UDP/IP/网络调试 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-005（同系列同表型）](./r05-cross-toolchain-porting-005.md)
- [上一轮同类速查表 R04](./r04-cross-toolchain-porting-004.md)
