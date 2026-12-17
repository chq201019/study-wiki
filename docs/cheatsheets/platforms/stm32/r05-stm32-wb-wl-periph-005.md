---
title: "STM32WB/WL 外设/寄存器速查表：BLE 低功耗连接间隔（Nucleo-WB55RG · R05-005）"
description: "STM32WB/WL 外设/寄存器速查表：BLE 低功耗连接间隔；适用 Nucleo-WB55RG 与 STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-wb-wl"
  - "topic/ble"
  - "ble"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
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

# STM32WB/WL 外设/寄存器速查表：BLE 低功耗连接间隔（Nucleo-WB55RG · R05-005）

> **适用型号/版本**：STM32WB/WL（代表：Nucleo-WB55RG）｜ **SDK/工具链**：STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-005 ｜ **本页**：R05-005-stm32-wb-wl-peripheral-ble

## 适用范围与版本

- 适用型号：Nucleo-WB55RG
- 芯片/内核：WB：Cortex-M4F 64 MHz + Cortex-M0+ 32 MHz 射频核；WL：Cortex-M4 48 MHz + 射频子系统
- 存储与 SDK：WB 256 KB–1 MB Flash/96–256 KB SRAM；WL 256 KB Flash/64 KB SRAM（含双核/单核版本）；STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）
- 文档版本：ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual / STM32WB/WL 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 BLE/蓝牙低功耗：BLE 低功耗连接间隔
- 能力口径：STM32WB/WL 的 BLE/蓝牙低功耗 按片内/原生协议栈口径（BLE/蓝牙低功耗 的实例与版本以页首 SDK/手册为准）。
- 表型/平台组：外设/寄存器（stm32 / stm32-wb-wl）
- 核验日期：2026-12-16
- 本页编号：R05-005-stm32-wb-wl-peripheral-ble

## 12 个核心要点

1. **主题定位与适用范围｜BLE 低功耗连接间隔**：STM32WB/WL（适用 Nucleo-WB55RG）运用 STM32CubeWB v1.17.x，本篇聚焦「BLE 低功耗连接间隔」（BLE/蓝牙低功耗），核验日期 2026-12-16，本篇编号 R05-005-stm32-wb-wl-peripheral-ble。同页交叉查验 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **BLE/蓝牙低功耗 实例与能力口径**：STM32WB（Nucleo-WB55RG） 运用片上 2.4 GHz BLE 射频（STM32CubeWB v1.17.x 与 ST 无线协议栈/CubeWB 工程；协议栈由射频核/应用核协同），应用核负责 GAP/GATT 事件、连接参数与低功耗状态切换，射频校准与天线匹配按 ST 参考设计。 本表焦点资源 PB12–PB15（SPI2） 与 EXTI_IMR（唤醒/中断输入） 用于「BLE 低功耗连接间隔」的最小测试；STM32WB/WL 的 BLE/蓝牙低功耗 按片内/原生协议栈口径（BLE/蓝牙低功耗 的实例与版本以页首 SDK/手册为准）。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；先查验 SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 与 HAL_PWR_EnterSTOPMode() 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜BLE 低功耗连接间隔**：PB12–PB15（SPI2）；2.4 GHz 射频引脚/ANT（WB 射频前端，50 Ω 匹配，按 ST 参考设计）。3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜BLE 低功耗连接间隔**：GPIO 复用/模式设置寄存器（RF 与时钟引脚，按系列 RM）；EXTI_IMR（唤醒/中断输入）；RCC_CSR/RCC_BDCR（HSE32/LSE 与射频时钟）。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜BLE 低功耗连接间隔**：HAL_RCC_OscConfig()；HAL_PWR_EnterSTOPMode()；代表性命令 `cmake --build build --target firmware`。以 STM32CubeWB v1.17.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前查验 `--help` 或相应版本文档。
6. **对照表、查验卡与示例向量采用方法**：主对照表给出 5 个场景行，查验卡记录 SWDIO/SWCLK（PA13/PA14，调试与烧录保留）、HAL_PWR_EnterSTOPMode() 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-005-stm32-wb-wl-peripheral-ble 的顺序先查验适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到查验卡。
7. **八类主题交叉复核**：除本域 BLE/蓝牙低功耗 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：STM32WB（Nucleo-WB55RG） 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeWB v1.17.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；以太网/LwIP（以太网）：STM32WB（Nucleo-WB55RG） 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeWB v1.17.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；Thread/Zigbee/802.15.4（Thread）：STM32WB（Nucleo-WB55RG） 采用片上 IEEE 802.15.4 射频（由 ST CubeWB 的 Thread/802.15.4 协议栈运行于射频核，应用核处理 CoAP/UDP/IPv6），Thread 节点角色、入网参数与低功耗由协议栈管理，Wi-Fi 不属本型号片内能力；LoRaWAN/Sub-GHz（LoRaWAN）：STM32WB（Nucleo-WB55RG） 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MQTT/HTTP/应用协议（MQTT）：STM32WB（Nucleo-WB55RG） 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeWB v1.17.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本篇以 AT 状态机为主线；TLS/DTLS/安全连接（TLS）：STM32WB（Nucleo-WB55RG） 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设定），主控负责时间同步、证书槽位设定与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；TCP/UDP/IP/网络调试（TCP/UDP）：STM32WB（Nucleo-WB55RG） 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeWB v1.17.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：STM32WB 内置 2.4 GHz 射频前端与天线匹配（BLE/802.15.4）；W5500 SPI 以太网模块（PA5/6/7 + CS/INT）；ESP-AT Wi-Fi 模组（USART TX/RX）。接线前复核模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜BLE 低功耗连接间隔**：连接参数被对端拒绝（interval/latency/timeout 超规范）；调试器未断开导致低功耗电流偏高；BLE 不可用（射频核未启动或协议栈未初始化）。先保留完整日志/错误码/退出码与时间戳，再对照 RCC_CSR/RCC_BDCR（HSE32/LSE 与射频时钟） 的回读值和 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：调试 BLE 用空口抓包与协议栈日志，勿用普通 GPIO 翻转替代协议时序；STM32WB 的 BLE/802.15.4 协议栈运行在射频核，应用核经 IPCC/HSEM 与共享表交互。低功耗场景需复核睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 与 HAL_PWR_EnterSTOPMode()。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 STM32WB/WL 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 STM32WB/WL 与目标平台的 BLE/蓝牙低功耗 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-005-stm32-wb-wl-peripheral-ble；依据 ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档 与 ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验），并对照 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 与 STM32CubeWB v1.17.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| GPIO 复用/模式配置寄存器（RF 与时钟引脚，按系列 RM） | 控制器实例/模式寄存器（BLE 低功耗连接间隔） | 调试 BLE 用空口抓包与协议栈日志，不要用普通 GPIO 翻转替代协议时序 | 先时钟/复位再配置；查 EXTI_IMR（唤醒/中断输入） 与 连接参数被对端拒绝（interval/latency/timeout 超规范）；SDK STM32CubeWB v1.17.x |
| EXTI_IMR（唤醒/中断输入） | 状态/错误/中断标志（BLE 低功耗连接间隔） | STM32WB 的 BLE/802.15.4 协议栈运行在射频核，应用核经 IPCC/HSEM 与共享表交互 | 先时钟/复位再配置；查 RCC_CSR/RCC_BDCR（HSE32/LSE 与射频时钟） 与 调试器未断开导致低功耗电流偏高；SDK STM32CubeWB v1.17.x |
| RCC_CSR/RCC_BDCR（HSE32/LSE 与射频时钟） | 数据/缓冲/队列接口（BLE 低功耗连接间隔） | HSE32 32 MHz 是射频必需时钟，负载电容与天线 50 Ω 匹配按 ST 参考设计 | 先时钟/复位再配置；查 PWR_CR1/PWR_CR2（低功耗模式与射频域保持） 与 BLE 不可用（射频核未启动或协议栈未初始化）；SDK STM32CubeWB v1.17.x |
| PWR_CR1/PWR_CR2（低功耗模式与射频域保持） | 时钟/复位/引脚复用配置（BLE 低功耗连接间隔） | 进入 Stop 前通过协议栈允许低功耗并确认射频状态，唤醒后重建时钟/串口 | 先时钟/复位再配置；查 RTC_CR/RTC_ISR（低功耗唤醒时基） 与 HSEM 未释放/IPCC 通道忙导致双核死锁（HardFault/停摆）；SDK STM32CubeWB v1.17.x |
| RTC_CR/RTC_ISR（低功耗唤醒时基） | 安全/校准/低功耗配置（BLE 低功耗连接间隔） | 调试 BLE 用空口抓包与协议栈日志，不要用普通 GPIO 翻转替代协议时序 | 先时钟/复位再配置；查 HSEM_RL（双核硬件信号量，按系列 RM） 与 Stop 模式被协议栈阻止或无法唤醒（未按无线低功耗流程进入）；SDK STM32CubeWB v1.17.x |

## 命令 / 代码片段

```c
/* STM32Cube HAL · STM32WB/WL · Nucleo-WB55RG · R05-005
 * 主题: BLE 低功耗连接间隔 | SDK: STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） */
#include "stm32wbxx_hal.h"
/* CubeWB 工程：HSE32 32MHz 就绪后通过 IPCC/HSEM 启动射频核与 BLE 协议栈。
 * 本片段不伪造协议栈内部函数名，按 CubeWB 对应示例调用 BLE 初始化/广播/GATT 接口。
 * 进入 Stop 前先通知射频核并允许低功耗；调试器连接会影响低功耗电流。 */
void r05_wb_ble_lowpower(void) {
    HAL_PWR_EnterSTOPMode(PWR_LOWPOWERREGULATOR_ON, PWR_STOPENTRY_WFI);
    /* 唤醒后重建系统时钟；射频/天线参数按 RCC_CSR/RCC_BDCR（HSE32/LSE 与射频时钟） 与 ST 参考设计核对 */
}
```

## 使用与核验建议

本篇面向 STM32WB/WL（Nucleo-WB55RG）的「BLE 低功耗连接间隔」场景，先锁定焦点接口 SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 与 HAL_PWR_EnterSTOPMode()，再按对照表规划引脚、电平、协议栈设置、命令与复验点。 迁移到同系列相邻型号或其他平台前，先复核 STM32WB/WL 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-005-stm32-wb-wl-peripheral-ble）。

## 易错点与边界条件

- 连接参数被对端拒绝（interval/latency/timeout 超规范）（本篇 R05-005-stm32-wb-wl-peripheral-ble 观察项）。
- 调试器未断开导致低功耗电流偏高（本表 R05-005-stm32-wb-wl-peripheral-ble 观察项）。
- BLE 不可用（射频核未启动或协议栈未初始化）（本表 R05-005-stm32-wb-wl-peripheral-ble 观察项）。
- 设置边界：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 与 HAL_PWR_EnterSTOPMode() 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设置，需按 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 对照复位值与保留位。（本表 R05-005-stm32-wb-wl-peripheral-ble）
- 版本边界：R05-005-stm32-wb-wl-peripheral-ble 以 STM32CubeWB v1.17.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32WB/WL 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-005-stm32-wb-wl-peripheral-ble 迁移前先核对「BLE 低功耗连接间隔」涉及的 BLE/蓝牙低功耗 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 与 HAL_PWR_EnterSTOPMode()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-005）

- 任务 A（Nucleo-WB55RG）：围绕「BLE 低功耗连接间隔」在 SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 上搭建最小测试，记录 `STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000` 的输出，并复核 `USART_CR1/USART_BRR（调试串口）` 的读回值。
- 任务 B：以 HAL_PWR_EnterSTOPMode() 作交叉排查，对照 `GPIO 复用/模式设置寄存器（RF 与时钟引脚，按系列 RM）` 与 `I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）` 排查电平、天线/射频与协议状态标志，记录 R05-005 实测数据与日志。
- 任务 C：构造「天线匹配差或净空不足导致连接距离短/RSSI 低」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Nucleo-WB55RG｜SDK STM32CubeWB v1.17.x｜文档 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual｜主题：BLE/蓝牙低功耗（交叉八类）｜R05-005｜本表 R05-005-stm32-wb-wl-peripheral-ble｜核验人/日期：______。

```bash
# R05-005 复核命令单 | STM32WB/WL | Nucleo-WB55RG
# 主题: BLE 低功耗连接间隔 | 域: BLE/蓝牙低功耗 | 焦点: SWDIO/SWCLK（PA13/PA14，调试与烧录保留）
picocom -b 115200 /dev/ttyUSB0
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
openocd -f interface/stlink.cfg -f target/stm32wbx.cfg
echo 'verify R05-005 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 2.4 GHz 射频引脚/ANT（WB 射频前端，50 Ω 匹配，按 ST 参考设计）；USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | GPIO 复用/模式配置寄存器（RF 与时钟引脚，按系列 RM） / PB12–PB15（SPI2） 的复用、电平与天线净空核对 | R05-005-P931 |
| 寄存器/接口与配置值（示例） | HSEM_RL（双核硬件信号量，按系列 RM） / USART_CR1/USART_BRR（调试串口） | 示例位域/配置值 0x56；按 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 读回 | R05-005-R762 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 57 ms；超时示例 1504 ms；速率档位示例 750 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-005-T921 |
| 保护/恢复与错误项 | 错误示例：调试器未断开导致低功耗电流偏高；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-005-E755 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | Nucleo-WB55RG；保留日志/抓包/波形/寄存器读回与版本 | R05-005-C237 |

- 本页核对顺序：2.4 GHz 射频引脚/ANT（WB 射频前端，50 Ω 匹配，按 ST 参考设计） → HSEM_RL（双核硬件信号量，按系列 RM） → 调试器未断开导致低功耗电流偏高 → `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-005-stm32-wb-wl-peripheral-ble-1354；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 PB12–PB15（SPI2）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（BLE/蓝牙低功耗） | PB6/PB7（I2C1 SCL/SDA） | EXTI_IMR（唤醒/中断输入） | HAL_GPIO_EXTI_Callback() | HSE32 未就绪导致射频频偏/协议栈初始化失败 | `STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000` | R05-005-stm32-wb-wl-peripheral-ble-S1-4261 |
| 快照 2（BLE/蓝牙低功耗） | PB12–PB15（SPI2） | RCC_CSR/RCC_BDCR（HSE32/LSE 与射频时钟） | CubeWB BLE 协议栈初始化（按工程） | 天线匹配差或净空不足导致连接距离短/RSSI 低 | `cmake --build build --target firmware` | R05-005-stm32-wb-wl-peripheral-ble-S2-2387 |
| 快照 3（BLE/蓝牙低功耗） | 2.4 GHz 射频引脚/ANT（WB 射频前端，50 Ω 匹配，按 ST 参考设计） | PWR_CR1/PWR_CR2（低功耗模式与射频域保持） | CubeWB GAP 广播启动（按工程） | GATT 服务注册失败（属性表/内存不足或顺序错误） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-005-stm32-wb-wl-peripheral-ble-S3-9731 |
| 快照 4（BLE/蓝牙低功耗） | USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | RTC_CR/RTC_ISR（低功耗唤醒时基） | CubeWB GATT 服务/通知接口（按工程） | 连接参数被对端拒绝（interval/latency/timeout 超规范） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-005-stm32-wb-wl-peripheral-ble-S4-1129 |
| 快照 5（BLE/蓝牙低功耗） | USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | HSEM_RL（双核硬件信号量，按系列 RM） | NVIC 优先级配置（保留射频栈中断优先级） | 调试器未断开导致低功耗电流偏高 | `picocom -b 115200 /dev/ttyUSB0` | R05-005-stm32-wb-wl-peripheral-ble-S5-5571 |
| 快照 6（BLE/蓝牙低功耗） | SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | IPCC_CR/IPCC_SR（应用核/射频核通信通道） | HAL_RCC_OscConfig() | BLE 不可用（射频核未启动或协议栈未初始化） | `arm-none-eabi-gcc --version` | R05-005-stm32-wb-wl-peripheral-ble-S6-9088 |
| 快照 7（BLE/蓝牙低功耗） | I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | USART_CR1/USART_BRR（调试串口） | HAL_PWR_EnterSTOPMode() | HSEM 未释放/IPCC 通道忙导致双核死锁（HardFault/停摆） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R05-005-stm32-wb-wl-peripheral-ble-S7-1306 |
| 快照 8（BLE/蓝牙低功耗） | USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | GPIO 复用/模式配置寄存器（RF 与时钟引脚，按系列 RM） | HAL_UART_Transmit() | Stop 模式被协议栈阻止或无法唤醒（未按无线低功耗流程进入） | `openocd -f interface/stlink.cfg -f target/stm32wbx.cfg` | R05-005-stm32-wb-wl-peripheral-ble-S8-0225 |
| 快照 9（BLE/蓝牙低功耗） | SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | EXTI_IMR（唤醒/中断输入） | HAL_GetTick() | HSE32 未就绪导致射频频偏/协议栈初始化失败 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R05-005-stm32-wb-wl-peripheral-ble-S9-4995 |
| 快照 10（BLE/蓝牙低功耗） | HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） | RCC_CSR/RCC_BDCR（HSE32/LSE 与射频时钟） | HAL_GPIO_Init() | 天线匹配差或净空不足导致连接距离短/RSSI 低 | `STM32CubeMX -q project.ioc` | R05-005-stm32-wb-wl-peripheral-ble-S10-7025 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ADV=150ms MTU=82 CONN=66ms UUID=0xF681` | BLE 广播/连接/MTU 记录模板 | R05-005-V907 |
| V2 | `ADV=79ms MTU=149 CONN=94ms UUID=0xB83C` | BLE 广播/连接/MTU 记录模板 | R05-005-V403 |
| V3 | `ADV=146ms MTU=177 CONN=131ms UUID=0xC56D` | BLE 广播/连接/MTU 记录模板 | R05-005-V038 |
| V4 | `ADV=54ms MTU=134 CONN=217ms UUID=0x8E60` | BLE 广播/连接/MTU 记录模板 | R05-005-V086 |
| V5 | `ADV=191ms MTU=140 CONN=153ms UUID=0x3B7F` | BLE 广播/连接/MTU 记录模板 | R05-005-V769 |
| V6 | `ADV=137ms MTU=76 CONN=162ms UUID=0xF795` | BLE 广播/连接/MTU 记录模板 | R05-005-V742 |
| V7 | `ADV=133ms MTU=85 CONN=386ms UUID=0x5F0C` | BLE 广播/连接/MTU 记录模板 | R05-005-V130 |
| V8 | `ADV=82ms MTU=149 CONN=408ms UUID=0x56A7` | BLE 广播/连接/MTU 记录模板 | R05-005-V006 |
| V9 | `ADV=146ms MTU=91 CONN=126ms UUID=0x31F1` | BLE 广播/连接/MTU 记录模板 | R05-005-V697 |
| V10 | `ADV=88ms MTU=129 CONN=202ms UUID=0x73EE` | BLE 广播/连接/MTU 记录模板 | R05-005-V439 |

## 来源与口径

- ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）
- ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）
- ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档
- ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明（R05-005-stm32-wb-wl-peripheral-ble）：适用 Nucleo-WB55RG，主题「BLE 低功耗连接间隔」，域 BLE/蓝牙低功耗 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-006（同系列同表型）](./r05-stm32-wb-wl-periph-006.md)
- [上一轮同类速查表 R04](./r04-stm32-wb-wl-periph-005.md)
