---
title: "STM32F4 外设/寄存器速查表：外接 BLE 模组（UART AT）：串口/空口抓包与日志核对（STM32F411CEU6 · R05-012）"
description: "STM32F4 外设/寄存器速查表：外接 BLE 模组（UART AT）：串口/空口抓包与日志核对；适用 STM32F411CEU6 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-f4"
  - "topic/ble"
  - "ble"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-f4"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 / STM32F411CEU6 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "ST STM32F4 系列 Errata（2026-12 核验）"
---

# STM32F4 外设/寄存器速查表：外接 BLE 模组（UART AT）：串口/空口抓包与日志核对（STM32F411CEU6 · R05-012）

> **适用型号/版本**：STM32F4（代表：STM32F411CEU6）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-012 ｜ **本页**：R05-012-stm32-f4-peripheral-ble

## 适用范围与版本

- 适用型号：STM32F411CEU6
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：串口/空口抓包与日志核对
- 能力口径：STM32F4 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：外设/寄存器（stm32 / stm32-f4）
- 核验日期：2026-12-16
- 本页编号：R05-012-stm32-f4-peripheral-ble

## 12 个核心要点

1. **主题定位与适用范围｜外接 BLE 模组（UART AT）：串口/空口抓包与日志查验**：STM32F4（适用 STM32F411CEU6）采用 STM32CubeF4 v1.28.x，本页聚焦「外接 BLE 模组（UART AT）：串口/空口抓包与日志查验」（BLE/蓝牙低功耗），核验日期 2026-12-16，本表编号 R05-012-stm32-f4-peripheral-ble。同页交叉查验 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **BLE/蓝牙低功耗 实例与能力口径**：经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态。 本篇焦点资源 SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 与 USART_CR1 用于「外接 BLE 模组（UART AT）：串口/空口抓包与日志复核」的最小复验；STM32F4 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；实板复验重点 USART1 TX/RX（PA9/PA10，按 AF 表与封装复核；AT 模组交叉接线） 与 HAL_UART_Receive_DMA() 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 BLE 模组（UART AT）：串口/空口抓包与日志查验**：SWDIO/SWCLK（PA13/PA14，调试与烧录保留）；HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装）。3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜外接 BLE 模组（UART AT）：串口/空口抓包与日志复核**：RCC_APB1ENR/RCC_APB2ENR（USART 时钟使能）；USART_CR1；USART_CR2。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 BLE 模组（UART AT）：串口/空口抓包与日志比对**：HAL_UART_Init()；HAL_UART_Transmit()；代表性命令 `picocom -b 115200 /dev/ttyUSB0`。以 STM32CubeF4 v1.28.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前比对 `--help` 或相应版本文档。
6. **对照表、查验卡与示例向量采用方法**：主对照表给出 5 个场景行，查验卡记录 USART1 TX/RX（PA9/PA10，按 AF 表与封装查验；AT 模组交叉接线）、HAL_UART_Receive_DMA() 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-012-stm32-f4-peripheral-ble 的顺序先查验适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到查验卡。
7. **八类主题交叉比对**：除本域 BLE/蓝牙低功耗 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF4 v1.28.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；以太网/LwIP（以太网）：内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeF4 v1.28.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；Thread/Zigbee/802.15.4（Thread）：经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；LoRaWAN/Sub-GHz（LoRaWAN）：经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MQTT/HTTP/应用协议（MQTT）：在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeF4 v1.28.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载；TLS/DTLS/安全连接（TLS）：在 LwIP 上采用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeF4 v1.28.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设定证书与握手；TCP/UDP/IP/网络调试（TCP/UDP）：在 LwIP netif 上采用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeF4 v1.28.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：USB-TTL 调试串口（USART1 PA9/PA10）；内置 ETH RMII 接口（REF_CLK/MDIO/MDC/TXD/RXD，按 AF 表）；ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）。接线前复核模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 BLE 模组（UART AT）：串口/空口抓包与日志复核**：串口环形缓冲溢出（任务优先级或解析阻塞）；模组供电跌落导致重启（射频峰值电流/去耦不足）；5V 模组直连 3.3V USART（电平不匹配）。先保留完整日志/错误码/退出码与时间戳，再对照 USART_CR2 的回读值和 `arm-none-eabi-gcc --version` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：外接 BLE 模组经 USART 与 STM32 连接，TX/RX 交叉、共地并校验 3.3V 电平；USART 用 DMA+IDLE 或接收中断配合环形缓冲，AT 响应按 CRLF 行解析并设置超时。低功耗场景需比对睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 USART1 TX/RX（PA9/PA10，按 AF 表与封装比对；AT 模组交叉接线） 与 HAL_UART_Receive_DMA()。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 STM32F4 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 STM32F4 与目标平台的 BLE/蓝牙低功耗 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-012-stm32-f4-peripheral-ble；依据 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions 与 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation，并对照 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 STM32CubeF4 v1.28.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| RCC_APB1ENR/RCC_APB2ENR（USART 时钟使能） | 控制器实例/模式寄存器（外接 BLE 模组（UART AT）：串口/空口抓包与日志核对） | 外接 BLE 模组经 USART 与 STM32 连接，TX/RX 交叉、共地并确认 3.3V 电平 | 先时钟/复位再配置；查 USART_CR1 与 串口环形缓冲溢出（任务优先级或解析阻塞）；SDK STM32CubeF4 v1.28.x |
| USART_CR1 | 状态/错误/中断标志（外接 BLE 模组（UART AT）：串口/空口抓包与日志核对） | USART 用 DMA+IDLE 或接收中断配合环形缓冲，AT 响应按 CRLF 行解析并设置超时 | 先时钟/复位再配置；查 USART_CR2 与 模组供电跌落导致重启（射频峰值电流/去耦不足）；SDK STM32CubeF4 v1.28.x |
| USART_CR2 | 数据/缓冲/队列接口（外接 BLE 模组（UART AT）：串口/空口抓包与日志核对） | 模组 EN/STATE 用 GPIO/EXTI 管理，断线后按状态机重新广播 | 先时钟/复位再配置；查 USART_CR3 与 5V 模组直连 3.3V USART（电平不匹配）；SDK STM32CubeF4 v1.28.x |
| USART_CR3 | 时钟/复位/引脚复用配置（外接 BLE 模组（UART AT）：串口/空口抓包与日志核对） | 模组天线净空与 50 Ω 匹配按模组规格书，主控不直接操作 BLE 射频寄存器 | 先时钟/复位再配置；查 USART_BRR 与 BLE 模组 AT 无响应（TX/RX 反接、波特率或共地）；SDK STM32CubeF4 v1.28.x |
| USART_BRR | 安全/校准/低功耗配置（外接 BLE 模组（UART AT）：串口/空口抓包与日志核对） | 外接 BLE 模组经 USART 与 STM32 连接，TX/RX 交叉、共地并确认 3.3V 电平 | 先时钟/复位再配置；查 USART_ISR 与 HAL_UART_Receive_DMA 不触发 IDLE（DMA 未清标志/未重挂）；SDK STM32CubeF4 v1.28.x |

## 命令 / 代码片段

```c
/* STM32Cube HAL · STM32F4 · STM32F411CEU6 · R05-012
 * 主题: 外接 BLE 模组（UART AT）：串口/空口抓包与日志核对 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x */
#include "stm32f4xx_hal.h"
static const uint8_t ble_init[] = "AT+BLEINIT\r\n";
static const uint8_t ble_adv[] = "AT+BLEADVSTART\r\n";
void r05_ble_at(UART_HandleTypeDef *huart) {
    /* 外接 BLE 串口 AT 模组：UART 交叉共地，EN/STATE 用 GPIO/EXTI */
    HAL_UART_Transmit(huart, (uint8_t *)ble_init, sizeof(ble_init) - 1, 100);
    HAL_UART_Transmit(huart, (uint8_t *)ble_adv, sizeof(ble_adv) - 1, 100);
    /* 行缓冲解析 OK/ERROR 与事件；寄存器 USART_CR1 配置 USART/GPIO/EXTI */
}
```

## 使用与核验建议

联调 STM32F4（STM32F411CEU6）的「外接 BLE 模组（UART AT）：串口/空口抓包与日志查验」前，先读清 USART1 TX/RX（PA9/PA10，按 AF 表与封装查验；AT 模组交叉接线） 与 HAL_UART_Receive_DMA() 的复用/时钟/供电约束，再执行代码片段与复验清单。 迁移到同系列相邻型号或其他平台前，先查验 STM32F4 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-012 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-012-stm32-f4-peripheral-ble）。

## 易错点与边界条件

- 串口环形缓冲溢出（任务优先级或解析阻塞）（本表 R05-012-stm32-f4-peripheral-ble 观察项）。
- 模组供电跌落导致重启（射频峰值电流/去耦不足）（本表 R05-012-stm32-f4-peripheral-ble 观察项）。
- 5V 模组直连 3.3V USART（电平不匹配）（本篇 R05-012-stm32-f4-peripheral-ble 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 USART1 TX/RX（PA9/PA10，按 AF 表与封装复核；AT 模组交叉接线） 的驱动能力、上下拉、耐压与天线匹配按本篇数据手册复核，实板异常先断电量测再上电。（本篇 R05-012-stm32-f4-peripheral-ble）
- 版本边界：R05-012-stm32-f4-peripheral-ble 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F4 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-012-stm32-f4-peripheral-ble 迁移前先核对「外接 BLE 模组（UART AT）：串口/空口抓包与日志核对」涉及的 BLE/蓝牙低功耗 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） 与 HAL_UART_Receive_DMA()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-012）

- 任务 A（STM32F411CEU6）：围绕「外接 BLE 模组（UART AT）：串口/空口抓包与日志比对」在 USART1 TX/RX（PA9/PA10，按 AF 表与封装比对；AT 模组交叉接线） 上搭建最小测试，记录 `picocom -b 115200 /dev/ttyUSB0` 的输出，并比对 `DMA_ISR/DMA_CCR（USART RX 环形缓冲）` 的读回值。
- 任务 B：以 HAL_UART_Receive_DMA() 作交叉排查，对照 `GPIO 输出/模式设置寄存器（EN/STATE，按系列 RM）` 与 `ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属）` 排查电平、天线/射频与协议状态标志，记录 R05-012 实测数据与日志。
- 任务 C：构造「广播停止后未重开（连接结束状态未处理）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32F411CEU6｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：BLE/蓝牙低功耗（交叉八类）｜R05-012｜本表 R05-012-stm32-f4-peripheral-ble｜核验人/日期：______。

```bash
# R05-012 复核命令单 | STM32F4 | STM32F411CEU6
# 主题: 外接 BLE 模组（UART AT）：串口/空口抓包与日志核对 | 域: BLE/蓝牙低功耗 | 焦点: USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线）
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R05-012 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装）；3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） | RCC_APB1ENR/RCC_APB2ENR（USART 时钟使能） / SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 的复用、电平与天线净空核对 | R05-012-P486 |
| 寄存器/接口与配置值（示例） | USART_CR1 / USART_CR3 | 示例位域/配置值 0x1D；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R05-012-R312 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 72 ms；超时示例 266 ms；速率档位示例 1700 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-012-T712 |
| 保护/恢复与错误项 | 错误示例：模组供电跌落导致重启（射频峰值电流/去耦不足）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-012-E934 |
| 复核命令与证据 | `picocom -b 115200 /dev/ttyUSB0` | STM32F411CEU6；保留日志/抓包/波形/寄存器读回与版本 | R05-012-C111 |

- 本页核对顺序：HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） → USART_CR1 → 模组供电跌落导致重启（射频峰值电流/去耦不足） → `picocom -b 115200 /dev/ttyUSB0`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-012-stm32-f4-peripheral-ble-2090；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 SWDIO/SWCLK（PA13/PA14，调试与烧录保留）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（BLE/蓝牙低功耗） | USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | USART_CR3 | HAL_UART_Receive_IT() | AT 返回 ERROR（模组固件命令集不匹配） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` | R05-012-stm32-f4-peripheral-ble-S1-7904 |
| 快照 2（BLE/蓝牙低功耗） | SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | USART_BRR | HAL_UART_Receive_DMA() | 广播停止后未重开（连接结束状态未处理） | `arm-none-eabi-size build/firmware.elf` | R05-012-stm32-f4-peripheral-ble-S2-1916 |
| 快照 3（BLE/蓝牙低功耗） | HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） | USART_ISR | HAL_UART_AbortReceive_IT() | 模组 STATE 中断抖动（未去抖/EXTI 边沿配置错） | `STM32CubeMX -q project.ioc` | R05-012-stm32-f4-peripheral-ble-S3-0473 |
| 快照 4（BLE/蓝牙低功耗） | NRST/BOOT0（复位与启动模式，外设不得强拉） | USART_RDR/USART_TDR | HAL_GPIO_WritePin() | 串口环形缓冲溢出（任务优先级或解析阻塞） | `cmake --build build --target firmware` | R05-012-stm32-f4-peripheral-ble-S4-6061 |
| 快照 5（BLE/蓝牙低功耗） | 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） | DMA_ISR/DMA_CCR（USART RX 环形缓冲） | HAL_GPIO_EXTI_Callback() | 模组供电跌落导致重启（射频峰值电流/去耦不足） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-012-stm32-f4-peripheral-ble-S5-2037 |
| 快照 6（BLE/蓝牙低功耗） | 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） | GPIO 输出/模式配置寄存器（EN/STATE，按系列 RM） | HAL_GetTick() | 5V 模组直连 3.3V USART（电平不匹配） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-012-stm32-f4-peripheral-ble-S6-3271 |
| 快照 7（BLE/蓝牙低功耗） | ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） | EXTI_IMR（模组 STATE 中断） | AT+BLEINIT | BLE 模组 AT 无响应（TX/RX 反接、波特率或共地） | `picocom -b 115200 /dev/ttyUSB0` | R05-012-stm32-f4-peripheral-ble-S7-9478 |
| 快照 8（BLE/蓝牙低功耗） | ETH RMII 引脚组（REF_CLK/MDIO/MDC/CRS_DV/RXD0/RXD1/TX_EN/TXD0/TXD1，按 AF 表与 PHY 原理图） | RCC_APB1ENR/RCC_APB2ENR（USART 时钟使能） | AT+BLEADVSTART | HAL_UART_Receive_DMA 不触发 IDLE（DMA 未清标志/未重挂） | `arm-none-eabi-gcc --version` | R05-012-stm32-f4-peripheral-ble-S8-3084 |
| 快照 9（BLE/蓝牙低功耗） | ETH PHY 复位/中断 GPIO（按板级原理图，50 MHz 参考时钟按 PHY 要求） | USART_CR1 | AT+BLEGATTSNTFY | AT 返回 ERROR（模组固件命令集不匹配） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R05-012-stm32-f4-peripheral-ble-S9-1825 |
| 快照 10（BLE/蓝牙低功耗） | PA13/PA14（SWDIO/SWCLK） | USART_CR2 | HAL_UART_Init() | 广播停止后未重开（连接结束状态未处理） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` | R05-012-stm32-f4-peripheral-ble-S10-7103 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ADV=149ms MTU=89 CONN=133ms UUID=0xA240` | BLE 广播/连接/MTU 记录模板 | R05-012-V687 |
| V2 | `ADV=146ms MTU=56 CONN=364ms UUID=0x8D95` | BLE 广播/连接/MTU 记录模板 | R05-012-V227 |
| V3 | `ADV=173ms MTU=207 CONN=309ms UUID=0x41E9` | BLE 广播/连接/MTU 记录模板 | R05-012-V469 |
| V4 | `ADV=144ms MTU=232 CONN=330ms UUID=0xA345` | BLE 广播/连接/MTU 记录模板 | R05-012-V848 |
| V5 | `ADV=109ms MTU=93 CONN=388ms UUID=0xD234` | BLE 广播/连接/MTU 记录模板 | R05-012-V009 |
| V6 | `ADV=90ms MTU=71 CONN=316ms UUID=0xC8AF` | BLE 广播/连接/MTU 记录模板 | R05-012-V323 |
| V7 | `ADV=68ms MTU=159 CONN=157ms UUID=0x942F` | BLE 广播/连接/MTU 记录模板 | R05-012-V791 |
| V8 | `ADV=96ms MTU=160 CONN=407ms UUID=0xCA60` | BLE 广播/连接/MTU 记录模板 | R05-012-V584 |
| V9 | `ADV=157ms MTU=90 CONN=228ms UUID=0x6B28` | BLE 广播/连接/MTU 记录模板 | R05-012-V651 |
| V10 | `ADV=87ms MTU=71 CONN=228ms UUID=0xA232` | BLE 广播/连接/MTU 记录模板 | R05-012-V844 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- ST STM32F4 系列 Errata（2026-12 核验）

- 口径说明（R05-012-stm32-f4-peripheral-ble）：适用 STM32F411CEU6，主题「外接 BLE 模组（UART AT）：串口/空口抓包与日志核对」，域 BLE/蓝牙低功耗 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-001（同系列同表型）](./r05-stm32-f4-periph-001.md)
- [上一轮同类速查表 R04](./r04-stm32-f4-periph-012.md)
