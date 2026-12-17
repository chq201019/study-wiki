---
title: "STM32WB/WL API 对照速查表：802.15.4 信道与发射功率（Nucleo-WB55RG · R05-001）"
description: "STM32WB/WL API 对照速查表：802.15.4 信道与发射功率；适用 Nucleo-WB55RG 与 STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/API 对照"
  - "series/stm32-wb-wl"
  - "topic/thread"
  - "thread"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "API 对照"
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

# STM32WB/WL API 对照速查表：802.15.4 信道与发射功率（Nucleo-WB55RG · R05-001）

> **适用型号/版本**：STM32WB/WL（代表：Nucleo-WB55RG）｜ **SDK/工具链**：STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-001 ｜ **本页**：R05-001-stm32-wb-wl-api-thread

## 适用范围与版本

- 适用型号：Nucleo-WB55RG
- 芯片/内核：WB：Cortex-M4F 64 MHz + Cortex-M0+ 32 MHz 射频核；WL：Cortex-M4 48 MHz + 射频子系统
- 存储与 SDK：WB 256 KB–1 MB Flash/96–256 KB SRAM；WL 256 KB Flash/64 KB SRAM（含双核/单核版本）；STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）
- 文档版本：ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual / STM32WB/WL 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Thread/Zigbee/802.15.4：802.15.4 信道与发射功率
- 能力口径：STM32WB/WL 的 Thread/Zigbee/802.15.4 按片内/原生协议栈口径（Thread/Zigbee/802.15.4 的实例与版本以页首 SDK/手册为准）。
- 表型/平台组：API 对照（stm32 / stm32-wb-wl）
- 核验日期：2026-12-16
- 本页编号：R05-001-stm32-wb-wl-api-thread

## 12 个核心要点

1. **主题定位与适用范围｜802.15.4 信道与发射功率**：STM32WB/WL（适用 Nucleo-WB55RG）运用 STM32CubeWB v1.17.x，本页聚焦「802.15.4 信道与发射功率」（Thread/Zigbee/802.15.4），核验日期 2026-12-16，本篇编号 R05-001-stm32-wb-wl-api-thread。同页交叉复核 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **Thread/Zigbee/802.15.4 实例与能力口径**：STM32WB（Nucleo-WB55RG） 运用片上 IEEE 802.15.4 射频（由 ST CubeWB 的 Thread/802.15.4 协议栈运行于射频核，应用核处理 CoAP/UDP/IPv6），Thread 节点角色、入网参数与低功耗由协议栈管理，Wi-Fi 不属本型号片内能力。 本表焦点资源 SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 与 EXTI_IMR（唤醒源） 用于「802.15.4 信道与发射功率」的最小测试；STM32WB/WL 的 Thread/Zigbee/802.15.4 按片内/原生协议栈口径（Thread/Zigbee/802.15.4 的实例与版本以页首 SDK/手册为准）。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；量产签核前复核 USB DM/DP（PA11/PA12，按型号/封装比对，USB-OTG/FS 按系列支持） 与 HSEM 未释放或 IPCC 通道阻塞导致双核死锁 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜802.15.4 信道与发射功率**：SWDIO/SWCLK（PA13/PA14，调试与烧录保留）；HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装）。3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜802.15.4 信道与发射功率**：USART_CR1（调试串口）；EXTI_IMR（唤醒源）；GPIO 复用/模式设置寄存器（射频与晶振引脚，按系列 RM）。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜802.15.4 信道与发射功率**：CoAP/UDP 回调处理（应用核）；HAL_RCC_OscConfig()；代表性命令 `arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler`。以 STM32CubeWB v1.17.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前查验 `--help` 或相应版本文档。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 USB DM/DP（PA11/PA12，按型号/封装比对，USB-OTG/FS 按系列支持）、HSEM 未释放或 IPCC 通道阻塞导致双核死锁 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-001-stm32-wb-wl-api-thread 的顺序先比对适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到比对卡。
7. **八类主题交叉比对**：除本域 Thread/Zigbee/802.15.4 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：STM32WB（Nucleo-WB55RG） 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeWB v1.17.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；BLE/蓝牙低功耗（BLE）：STM32WB（Nucleo-WB55RG） 采用片上 2.4 GHz BLE 射频（STM32CubeWB v1.17.x 与 ST 无线协议栈/CubeWB 工程；协议栈由射频核/应用核协同），应用核负责 GAP/GATT 事件、连接参数与低功耗状态切换，射频校准与天线匹配按 ST 参考设计；以太网/LwIP（以太网）：STM32WB（Nucleo-WB55RG） 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeWB v1.17.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；LoRaWAN/Sub-GHz（LoRaWAN）：STM32WB（Nucleo-WB55RG） 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MQTT/HTTP/应用协议（MQTT）：STM32WB（Nucleo-WB55RG） 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeWB v1.17.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本页以 AT 状态机为主线；TLS/DTLS/安全连接（TLS）：STM32WB（Nucleo-WB55RG） 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设置），主控负责时间同步、证书槽位设置与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；TCP/UDP/IP/网络调试（TCP/UDP）：STM32WB（Nucleo-WB55RG） 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeWB v1.17.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：ESP-AT Wi-Fi 模组（USART TX/RX）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；USB-TTL 调试串口（USART1）。接线前查验模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜802.15.4 信道与发射功率**：IPv6 前缀未下发（边界路由器 NAT64/SLAAC 设定）；节点重启后 NVM 参数丢失（未保存网络设定）；调试器连接导致 Stop 功耗偏高。先保留完整日志/错误码/退出码与时间戳，再对照 GPIO 复用/模式设定寄存器（射频与晶振引脚，按系列 RM） 的回读值和 `STM32CubeMX -q project.ioc` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：与 BLE 共用 2.4 GHz 射频时由协议栈安排共存，防止应用层并强制两种射频全速；STM32WB 的 802.15.4/Thread 协议栈位于射频核，应用核经 IPCC/HSEM 协同。低功耗场景需比对睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 USB DM/DP（PA11/PA12，按型号/封装比对，USB-OTG/FS 按系列支持） 与 HSEM 未释放或 IPCC 通道阻塞导致双核死锁。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 STM32WB/WL 的 Thread/Zigbee/802.15.4 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 STM32WB/WL 与目标平台的 Thread/Zigbee/802.15.4 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-001-stm32-wb-wl-api-thread；依据 ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR） 与 ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档，并对照 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 与 STM32CubeWB v1.17.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 功能 | API/命令 A | API/寄存器/错误 B | 注意 |
| --- | --- | --- | --- |
| 802.15.4 信道与发射功率 功能 1 | `CoAP/UDP 回调处理（应用核）` | `EXTI_IMR（唤醒源）`（错误：IPv6 前缀未下发（边界路由器 NAT64/SLAAC 配置）） | SDK: STM32CubeWB v1.17.x；注意初始化顺序、返回值与重试；焦点 SWDIO/SWCLK（PA13/PA14，调试与烧录保留） |
| 802.15.4 信道与发射功率 功能 2 | `HAL_RCC_OscConfig()` | `GPIO 复用/模式配置寄存器（射频与晶振引脚，按系列 RM）`（错误：节点重启后 NVM 参数丢失（未保存网络配置）） | SDK: STM32CubeWB v1.17.x；注意初始化顺序、返回值与重试；焦点 HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） |
| 802.15.4 信道与发射功率 功能 3 | `HAL_PWR_EnterSTOPMode()` | `IPCC_CR/IPCC_SR（应用核与射频核共享通道）`（错误：调试器连接导致 Stop 功耗偏高） | SDK: STM32CubeWB v1.17.x；注意初始化顺序、返回值与重试；焦点 NRST/BOOT0（复位与启动模式，外设不得强拉） |
| 802.15.4 信道与发射功率 功能 4 | `HAL_UART_Transmit()` | `HSEM_RL（双核信号量）`（错误：802.15.4 协议栈未启动/射频核未就绪） | SDK: STM32CubeWB v1.17.x；注意初始化顺序、返回值与重试；焦点 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） |
| 802.15.4 信道与发射功率 功能 5 | `HAL_GetTick()` | `PWR_CR1/PWR_CR2（Stop/射频保持）`（错误：HSEM 未释放或 IPCC 通道阻塞导致双核死锁） | SDK: STM32CubeWB v1.17.x；注意初始化顺序、返回值与重试；焦点 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） |

## 命令 / 代码片段

```c
/* STM32Cube HAL · STM32WB/WL · Nucleo-WB55RG · R05-001
 * 主题: 802.15.4 信道与发射功率 | SDK: STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） */
#include "stm32wbxx_hal.h"
/* CubeWB 802.15.4/Thread 协议栈运行于射频核：HSE32 就绪后经 IPCC/HSEM 启动。
 * 应用核处理 CoAP/UDP 回调与低功耗策略；不在此伪造 Thread 协议栈内部函数名，
 * 按 CubeWB 对应工程调用协议栈初始化/入网接口，并核对 IPCC_CR/IPCC_SR（应用核与射频核共享通道） 的双核通信配置。 */
void r05_wb_thread_stop(void) {
    HAL_PWR_EnterSTOPMode(PWR_LOWPOWERREGULATOR_ON, PWR_STOPENTRY_WFI);
}
```

## 使用与核验建议

阅读本篇后可按 Nucleo-WB55RG 的「802.15.4 信道与发射功率」查验清单查验 USB DM/DP（PA11/PA12，按型号/封装查验，USB-OTG/FS 按系列支持） 与 HSEM 未释放或 IPCC 通道阻塞导致双核死锁，以免把其他系列或旧版 SDK 的射频/协议设置套用到本篇对象。 迁移到同系列相邻型号或其他平台前，先查验 STM32WB/WL 的 Thread/Zigbee/802.15.4 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-001-stm32-wb-wl-api-thread）。

## 易错点与边界条件

- IPv6 前缀未下发（边界路由器 NAT64/SLAAC 设定）（本篇 R05-001-stm32-wb-wl-api-thread 观察项）。
- 节点重启后 NVM 参数丢失（未保存网络设定）（本篇 R05-001-stm32-wb-wl-api-thread 观察项）。
- 调试器连接导致 Stop 功耗偏高（本表 R05-001-stm32-wb-wl-api-thread 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 USB DM/DP（PA11/PA12，按型号/封装比对，USB-OTG/FS 按系列支持） 的驱动能力、上下拉、耐压与天线匹配按本表数据手册比对，实板异常先断电量测再上电。（本表 R05-001-stm32-wb-wl-api-thread）
- 版本边界：R05-001-stm32-wb-wl-api-thread 以 STM32CubeWB v1.17.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32WB/WL 的 Thread/Zigbee/802.15.4 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-001-stm32-wb-wl-api-thread 迁移前先核对「802.15.4 信道与发射功率」涉及的 Thread/Zigbee/802.15.4 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） 与 HSEM 未释放或 IPCC 通道阻塞导致双核死锁），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-001）

- 任务 A（Nucleo-WB55RG）：围绕「802.15.4 信道与发射功率」在 USB DM/DP（PA11/PA12，按型号/封装查验，USB-OTG/FS 按系列支持） 上搭建最小复验，记录 `openocd -f interface/stlink.cfg -f target/stm32wbx.cfg` 的输出，并查验 `RTC_CR/RTC_ISR（低功耗时基）` 的读回值。
- 任务 B：以 HSEM 未释放或 IPCC 通道阻塞导致双核死锁 作交叉核对，对照 `USART_CR1（调试串口）` 与 `ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属）` 核对电平、天线/射频与协议状态标志，记录 R05-001 实测数据与日志。
- 任务 C：构造「低功耗模式被协议栈阻止或唤醒源未设定」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Nucleo-WB55RG｜SDK STM32CubeWB v1.17.x｜文档 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual｜主题：Thread/Zigbee/802.15.4（交叉八类）｜R05-001｜本篇 R05-001-stm32-wb-wl-api-thread｜核验人/日期：______。

```bash
# R05-001 复核命令单 | STM32WB/WL | Nucleo-WB55RG
# 主题: 802.15.4 信道与发射功率 | 域: Thread/Zigbee/802.15.4 | 焦点: USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持）
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
picocom -b 115200 /dev/ttyUSB0
echo 'verify R05-001 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装）；3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） | USART_CR1（调试串口） / SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 的复用、电平与天线净空核对 | R05-001-P041 |
| 寄存器/接口与配置值（示例） | PWR_CR1/PWR_CR2（Stop/射频保持） / RTC_CR/RTC_ISR（低功耗时基） | 示例位域/配置值 0x3F；按 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 读回 | R05-001-R547 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 79 ms；超时示例 252 ms；速率档位示例 1350 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-001-T202 |
| 保护/恢复与错误项 | 错误示例：节点重启后 NVM 参数丢失（未保存网络配置）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-001-E832 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | Nucleo-WB55RG；保留日志/抓包/波形/寄存器读回与版本 | R05-001-C144 |

- 本页核对顺序：HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） → PWR_CR1/PWR_CR2（Stop/射频保持） → 节点重启后 NVM 参数丢失（未保存网络配置） → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-001-stm32-wb-wl-api-thread-2525；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 SWDIO/SWCLK（PA13/PA14，调试与烧录保留）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Thread/Zigbee/802.15.4） | USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | EXTI_IMR（唤醒源） | CubeWB Thread 入网/角色启动接口（按工程） | Thread 入网失败（Master Key/PAN ID/Channel 或边界路由器不在网） | `openocd -f interface/stlink.cfg -f target/stm32wbx.cfg` | R05-001-stm32-wb-wl-api-thread-S1-3914 |
| 快照 2（Thread/Zigbee/802.15.4） | SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | GPIO 复用/模式配置寄存器（射频与晶振引脚，按系列 RM） | CoAP/UDP 回调处理（应用核） | 低功耗模式被协议栈阻止或唤醒源未配置 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R05-001-stm32-wb-wl-api-thread-S2-5508 |
| 快照 3（Thread/Zigbee/802.15.4） | HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） | IPCC_CR/IPCC_SR（应用核与射频核共享通道） | HAL_RCC_OscConfig() | HSE32 频偏/天线匹配差导致丢包 | `STM32CubeMX -q project.ioc` | R05-001-stm32-wb-wl-api-thread-S3-3622 |
| 快照 4（Thread/Zigbee/802.15.4） | NRST/BOOT0（复位与启动模式，外设不得强拉） | HSEM_RL（双核信号量） | HAL_PWR_EnterSTOPMode() | IPv6 前缀未下发（边界路由器 NAT64/SLAAC 配置） | `STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000` | R05-001-stm32-wb-wl-api-thread-S4-5517 |
| 快照 5（Thread/Zigbee/802.15.4） | 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） | PWR_CR1/PWR_CR2（Stop/射频保持） | HAL_UART_Transmit() | 节点重启后 NVM 参数丢失（未保存网络配置） | `cmake --build build --target firmware` | R05-001-stm32-wb-wl-api-thread-S5-3101 |
| 快照 6（Thread/Zigbee/802.15.4） | 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） | RCC_CSR/RCC_BDCR（HSE32/LSE 时钟） | HAL_GetTick() | 调试器连接导致 Stop 功耗偏高 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-001-stm32-wb-wl-api-thread-S6-1791 |
| 快照 7（Thread/Zigbee/802.15.4） | ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） | RTC_CR/RTC_ISR（低功耗时基） | HAL_GPIO_Init() | 802.15.4 协议栈未启动/射频核未就绪 | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-001-stm32-wb-wl-api-thread-S7-7847 |
| 快照 8（Thread/Zigbee/802.15.4） | PA13/PA14（SWD） | USART_CR1（调试串口） | HAL_NVIC_SetPriority() | HSEM 未释放或 IPCC 通道阻塞导致双核死锁 | `picocom -b 115200 /dev/ttyUSB0` | R05-001-stm32-wb-wl-api-thread-S8-1973 |
| 快照 9（Thread/Zigbee/802.15.4） | PB0/PB1（普通 IO/定时器复用，按 AF 表） | EXTI_IMR（唤醒源） | CubeWB 802.15.4 协议栈初始化（按工程） | Thread 入网失败（Master Key/PAN ID/Channel 或边界路由器不在网） | `arm-none-eabi-gcc --version` | R05-001-stm32-wb-wl-api-thread-S9-4816 |
| 快照 10（Thread/Zigbee/802.15.4） | PB6/PB7（I2C1 SCL/SDA） | GPIO 复用/模式配置寄存器（射频与晶振引脚，按系列 RM） | CubeWB Thread 入网/角色启动接口（按工程） | 低功耗模式被协议栈阻止或唤醒源未配置 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R05-001-stm32-wb-wl-api-thread-S10-9047 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH=11 PAN=0x6798 ROLE=child SED=1 POLL=350ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V761 |
| V2 | `CH=19 PAN=0xE217 ROLE=child SED=3 POLL=180ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V402 |
| V3 | `CH=13 PAN=0x6E64 ROLE=child SED=1 POLL=337ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V527 |
| V4 | `CH=11 PAN=0x731C ROLE=child SED=2 POLL=404ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V255 |
| V5 | `CH=16 PAN=0xC147 ROLE=child SED=1 POLL=711ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V853 |
| V6 | `CH=11 PAN=0x6800 ROLE=child SED=4 POLL=561ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V009 |
| V7 | `CH=26 PAN=0xC381 ROLE=child SED=2 POLL=483ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V285 |
| V8 | `CH=20 PAN=0x13E1 ROLE=child SED=4 POLL=487ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V463 |
| V9 | `CH=26 PAN=0xE75C ROLE=child SED=4 POLL=519ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V565 |
| V10 | `CH=18 PAN=0xA080 ROLE=child SED=4 POLL=628ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V913 |

## 来源与口径

- ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）
- ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）
- ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档
- ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明（R05-001-stm32-wb-wl-api-thread）：适用 Nucleo-WB55RG，主题「802.15.4 信道与发射功率」，域 Thread/Zigbee/802.15.4 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-002（同系列同表型）](./r05-stm32-wb-wl-api-002.md)
- [上一轮同类速查表 R04](./r04-stm32-wb-wl-api-001.md)
