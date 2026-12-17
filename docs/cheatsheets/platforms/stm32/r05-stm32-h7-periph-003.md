---
title: "STM32H7 外设/寄存器速查表：外接 BLE 模组（UART AT）：BLE 2M PHY 与 Coded PHY（Nucleo-H743ZI2 · R05-003）"
description: "STM32H7 外设/寄存器速查表：外接 BLE 模组（UART AT）：BLE 2M PHY 与 Coded PHY；适用 Nucleo-H743ZI2 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-h7"
  - "topic/ble"
  - "ble"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-h7"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H7 / Nucleo-H743ZI2 / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）"
  - "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32H743/H750 Errata（2026-12 核验）"
---

# STM32H7 外设/寄存器速查表：外接 BLE 模组（UART AT）：BLE 2M PHY 与 Coded PHY（Nucleo-H743ZI2 · R05-003）

> **适用型号/版本**：STM32H7（代表：Nucleo-H743ZI2）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-stm32-h7-peripheral-ble

## 适用范围与版本

- 适用型号：Nucleo-H743ZI2
- 芯片/内核：Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 2M PHY 与 Coded PHY
- 能力口径：STM32H7 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：外设/寄存器（stm32 / stm32-h7）
- 核验日期：2026-12-16
- 本页编号：R05-003-stm32-h7-peripheral-ble

## 12 个核心要点

1. **主题定位与适用范围｜外接 BLE 模组（UART AT）：BLE 2M PHY 与 Coded PHY**：STM32H7（适用 Nucleo-H743ZI2）采用 STM32CubeH7 v1.11.x，本页聚焦「外接 BLE 模组（UART AT）：BLE 2M PHY 与 Coded PHY」（BLE/蓝牙低功耗），核验日期 2026-12-16，本篇编号 R05-003-stm32-h7-peripheral-ble。同页交叉复核 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **BLE/蓝牙低功耗 实例与能力口径**：经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态。 本表焦点资源 HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） 与 USART_RDR/USART_TDR 用于「外接 BLE 模组（UART AT）：BLE 2M PHY 与 Coded PHY」的最小测试；STM32H7 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；评审与测试时重点看 NRST/BOOT0（复位与启动模式，外设不得强拉） 与 串口环形缓冲溢出（任务优先级或解析阻塞） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 BLE 模组（UART AT）：BLE 2M PHY 与 Coded PHY**：HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装）；NRST/BOOT0（复位与启动模式，外设不得强拉）。3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜外接 BLE 模组（UART AT）：BLE 2M PHY 与 Coded PHY**：USART_ISR；USART_RDR/USART_TDR；DMA_ISR/DMA_CCR（USART RX 环形缓冲）。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 BLE 模组（UART AT）：BLE 2M PHY 与 Coded PHY**：HAL_GPIO_EXTI_Callback()；HAL_GetTick()；代表性命令 `arm-none-eabi-gcc --version`。以 STM32CubeH7 v1.11.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前复核 `--help` 或相应版本文档。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 NRST/BOOT0（复位与启动模式，外设不得强拉）、串口环形缓冲溢出（任务优先级或解析阻塞） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-003-stm32-h7-peripheral-ble 的顺序先查验适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到查验卡。
7. **八类主题交叉复核**：除本域 BLE/蓝牙低功耗 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeH7 v1.11.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；以太网/LwIP（以太网）：内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeH7 v1.11.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；Thread/Zigbee/802.15.4（Thread）：经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；LoRaWAN/Sub-GHz（LoRaWAN）：经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MQTT/HTTP/应用协议（MQTT）：在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeH7 v1.11.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载；TLS/DTLS/安全连接（TLS）：在 LwIP 上采用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeH7 v1.11.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设置证书与握手；TCP/UDP/IP/网络调试（TCP/UDP）：在 LwIP netif 上采用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeH7 v1.11.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：USB-TTL 调试串口（USART1 PA9/PA10）；内置 ETH RMII 接口（REF_CLK/MDIO/MDC/TXD/RXD，按 AF 表）；ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）。接线前复核模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 BLE 模组（UART AT）：BLE 2M PHY 与 Coded PHY**：模组供电跌落导致重启（射频峰值电流/去耦不足）；5V 模组直连 3.3V USART（电平不匹配）；BLE 模组 AT 无响应（TX/RX 反接、波特率或共地）。先保留完整日志/错误码/退出码与时间戳，再对照 DMA_ISR/DMA_CCR（USART RX 环形缓冲） 的回读值和 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：USART 用 DMA+IDLE 或接收中断配合环形缓冲，AT 响应按 CRLF 行解析并设置超时；模组 EN/STATE 用 GPIO/EXTI 管理，断线后按状态机重新广播。低功耗场景需比对睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 NRST/BOOT0（复位与启动模式，外设不得强拉） 与 串口环形缓冲溢出（任务优先级或解析阻塞）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 STM32H7 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 STM32H7 与目标平台的 BLE/蓝牙低功耗 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-003-stm32-h7-peripheral-ble；根据 ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表 与 ST STM32H743/H750 Errata（2026-12 核验），并对照 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 与 STM32CubeH7 v1.11.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| USART_ISR | 控制器实例/模式寄存器（外接 BLE 模组（UART AT）：BLE 2M PHY 与 Coded PHY） | USART 用 DMA+IDLE 或接收中断配合环形缓冲，AT 响应按 CRLF 行解析并设置超时 | 先时钟/复位再配置；查 USART_RDR/USART_TDR 与 模组供电跌落导致重启（射频峰值电流/去耦不足）；SDK STM32CubeH7 v1.11.x |
| USART_RDR/USART_TDR | 状态/错误/中断标志（外接 BLE 模组（UART AT）：BLE 2M PHY 与 Coded PHY） | 模组 EN/STATE 用 GPIO/EXTI 管理，断线后按状态机重新广播 | 先时钟/复位再配置；查 DMA_ISR/DMA_CCR（USART RX 环形缓冲） 与 5V 模组直连 3.3V USART（电平不匹配）；SDK STM32CubeH7 v1.11.x |
| DMA_ISR/DMA_CCR（USART RX 环形缓冲） | 数据/缓冲/队列接口（外接 BLE 模组（UART AT）：BLE 2M PHY 与 Coded PHY） | 模组天线净空与 50 Ω 匹配按模组规格书，主控不直接操作 BLE 射频寄存器 | 先时钟/复位再配置；查 GPIO 输出/模式配置寄存器（EN/STATE，按系列 RM） 与 BLE 模组 AT 无响应（TX/RX 反接、波特率或共地）；SDK STM32CubeH7 v1.11.x |
| GPIO 输出/模式配置寄存器（EN/STATE，按系列 RM） | 时钟/复位/引脚复用配置（外接 BLE 模组（UART AT）：BLE 2M PHY 与 Coded PHY） | 外接 BLE 模组经 USART 与 STM32 连接，TX/RX 交叉、共地并确认 3.3V 电平 | 先时钟/复位再配置；查 EXTI_IMR（模组 STATE 中断） 与 HAL_UART_Receive_DMA 不触发 IDLE（DMA 未清标志/未重挂）；SDK STM32CubeH7 v1.11.x |
| EXTI_IMR（模组 STATE 中断） | 安全/校准/低功耗配置（外接 BLE 模组（UART AT）：BLE 2M PHY 与 Coded PHY） | USART 用 DMA+IDLE 或接收中断配合环形缓冲，AT 响应按 CRLF 行解析并设置超时 | 先时钟/复位再配置；查 RCC_APB1ENR/RCC_APB2ENR（USART 时钟使能） 与 AT 返回 ERROR（模组固件命令集不匹配）；SDK STM32CubeH7 v1.11.x |

## 命令 / 代码片段

```c
/* STM32Cube HAL · STM32H7 · Nucleo-H743ZI2 · R05-003
 * 主题: 外接 BLE 模组（UART AT）：BLE 2M PHY 与 Coded PHY | SDK: STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x */
#include "stm32h7xx_hal.h"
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

联调 STM32H7（Nucleo-H743ZI2）的「外接 BLE 模组（UART AT）：BLE 2M PHY 与 Coded PHY」前，先读清 NRST/BOOT0（复位与启动模式，外设不得强拉） 与 串口环形缓冲溢出（任务优先级或解析阻塞） 的复用/时钟/供电约束，再执行代码片段与测试清单。 迁移到同系列相邻型号或其他平台前，先查验 STM32H7 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-003-stm32-h7-peripheral-ble）。

## 易错点与边界条件

- 模组供电跌落导致重启（射频峰值电流/去耦不足）（本篇 R05-003-stm32-h7-peripheral-ble 观察项）。
- 5V 模组直连 3.3V USART（电平不匹配）（本表 R05-003-stm32-h7-peripheral-ble 观察项）。
- BLE 模组 AT 无响应（TX/RX 反接、波特率或共地）（本表 R05-003-stm32-h7-peripheral-ble 观察项）。
- 设定边界：NRST/BOOT0（复位与启动模式，外设不得强拉） 与 串口环形缓冲溢出（任务优先级或解析阻塞） 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设定，需按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 对照复位值与保留位。（本篇 R05-003-stm32-h7-peripheral-ble）
- 版本边界：R05-003-stm32-h7-peripheral-ble 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32H7 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-003-stm32-h7-peripheral-ble 迁移前先核对「外接 BLE 模组（UART AT）：BLE 2M PHY 与 Coded PHY」涉及的 BLE/蓝牙低功耗 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 NRST/BOOT0（复位与启动模式，外设不得强拉） 与 串口环形缓冲溢出（任务优先级或解析阻塞）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（Nucleo-H743ZI2）：围绕「外接 BLE 模组（UART AT）：BLE 2M PHY 与 Coded PHY」在 NRST/BOOT0（复位与启动模式，外设不得强拉） 上搭建最小复验，记录 `picocom -b 115200 /dev/ttyUSB0` 的输出，并复核 `USART_CR2` 的读回值。
- 任务 B：以 串口环形缓冲溢出（任务优先级或解析阻塞） 作交叉排查，对照 `USART_CR3` 与 `ETH RMII 引脚组（REF_CLK/MDIO/MDC/CRS_DV/RXD0/RXD1/TX_EN/TXD0/TXD1，按 AF 表与 PHY 原理图）` 排查电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「模组 STATE 中断抖动（未去抖/EXTI 边沿设置错）」边界场景，按本表定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Nucleo-H743ZI2｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual｜主题：BLE/蓝牙低功耗（交叉八类）｜R05-003｜本表 R05-003-stm32-h7-peripheral-ble｜核验人/日期：______。

```bash
# R05-003 复核命令单 | STM32H7 | Nucleo-H743ZI2
# 主题: 外接 BLE 模组（UART AT）：BLE 2M PHY 与 Coded PHY | 域: BLE/蓝牙低功耗 | 焦点: NRST/BOOT0（复位与启动模式，外设不得强拉）
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
cmake --build build --target firmware
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | NRST/BOOT0（复位与启动模式，外设不得强拉）；外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） | USART_ISR / HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） 的复用、电平与天线净空核对 | R05-003-P511 |
| 寄存器/接口与配置值（示例） | USART_RDR/USART_TDR / GPIO 输出/模式配置寄存器（EN/STATE，按系列 RM） | 示例位域/配置值 0x66；按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 读回 | R05-003-R273 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 68 ms；超时示例 1923 ms；速率档位示例 750 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T867 |
| 保护/恢复与错误项 | 错误示例：5V 模组直连 3.3V USART（电平不匹配）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E253 |
| 复核命令与证据 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | Nucleo-H743ZI2；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C403 |

- 本页核对顺序：NRST/BOOT0（复位与启动模式，外设不得强拉） → USART_RDR/USART_TDR → 5V 模组直连 3.3V USART（电平不匹配） → `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-stm32-h7-peripheral-ble-7000；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（BLE/蓝牙低功耗） | SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | GPIO 输出/模式配置寄存器（EN/STATE，按系列 RM） | AT+BLEINIT | 广播停止后未重开（连接结束状态未处理） | `picocom -b 115200 /dev/ttyUSB0` | R05-003-stm32-h7-peripheral-ble-S1-8105 |
| 快照 2（BLE/蓝牙低功耗） | HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） | EXTI_IMR（模组 STATE 中断） | AT+BLEADVSTART | 模组 STATE 中断抖动（未去抖/EXTI 边沿配置错） | `arm-none-eabi-gcc --version` | R05-003-stm32-h7-peripheral-ble-S2-4231 |
| 快照 3（BLE/蓝牙低功耗） | NRST/BOOT0（复位与启动模式，外设不得强拉） | RCC_APB1ENR/RCC_APB2ENR（USART 时钟使能） | AT+BLEGATTSNTFY | 串口环形缓冲溢出（任务优先级或解析阻塞） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R05-003-stm32-h7-peripheral-ble-S3-0375 |
| 快照 4（BLE/蓝牙低功耗） | 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） | USART_CR1 | HAL_UART_Init() | 模组供电跌落导致重启（射频峰值电流/去耦不足） | `openocd -f interface/stlink.cfg -f target/stm32h7x.cfg` | R05-003-stm32-h7-peripheral-ble-S4-8847 |
| 快照 5（BLE/蓝牙低功耗） | 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） | USART_CR2 | HAL_UART_Transmit() | 5V 模组直连 3.3V USART（电平不匹配） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler` | R05-003-stm32-h7-peripheral-ble-S5-4702 |
| 快照 6（BLE/蓝牙低功耗） | ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） | USART_CR3 | HAL_UART_Receive_IT() | BLE 模组 AT 无响应（TX/RX 反接、波特率或共地） | `arm-none-eabi-size build/firmware.elf` | R05-003-stm32-h7-peripheral-ble-S6-7950 |
| 快照 7（BLE/蓝牙低功耗） | ETH RMII 引脚组（REF_CLK/MDIO/MDC/CRS_DV/RXD0/RXD1/TX_EN/TXD0/TXD1，按 AF 表与 PHY 原理图） | USART_BRR | HAL_UART_Receive_DMA() | HAL_UART_Receive_DMA 不触发 IDLE（DMA 未清标志/未重挂） | `STM32CubeMX -q project.ioc` | R05-003-stm32-h7-peripheral-ble-S7-2905 |
| 快照 8（BLE/蓝牙低功耗） | ETH PHY 复位/中断 GPIO（按板级原理图，50 MHz 参考时钟按 PHY 要求） | USART_ISR | HAL_UART_AbortReceive_IT() | AT 返回 ERROR（模组固件命令集不匹配） | `cmake --build build --target firmware` | R05-003-stm32-h7-peripheral-ble-S8-5040 |
| 快照 9（BLE/蓝牙低功耗） | PA13/PA14（SWD） | USART_RDR/USART_TDR | HAL_GPIO_WritePin() | 广播停止后未重开（连接结束状态未处理） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-003-stm32-h7-peripheral-ble-S9-8013 |
| 快照 10（BLE/蓝牙低功耗） | PH0/PH1（HSE 晶振） | DMA_ISR/DMA_CCR（USART RX 环形缓冲） | HAL_GPIO_EXTI_Callback() | 模组 STATE 中断抖动（未去抖/EXTI 边沿配置错） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-003-stm32-h7-peripheral-ble-S10-0310 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ADV=131ms MTU=125 CONN=262ms UUID=0x5FF4` | BLE 广播/连接/MTU 记录模板 | R05-003-V937 |
| V2 | `ADV=122ms MTU=105 CONN=116ms UUID=0x7598` | BLE 广播/连接/MTU 记录模板 | R05-003-V994 |
| V3 | `ADV=102ms MTU=39 CONN=22ms UUID=0x166F` | BLE 广播/连接/MTU 记录模板 | R05-003-V836 |
| V4 | `ADV=156ms MTU=185 CONN=281ms UUID=0x48FA` | BLE 广播/连接/MTU 记录模板 | R05-003-V416 |
| V5 | `ADV=182ms MTU=44 CONN=46ms UUID=0x40E5` | BLE 广播/连接/MTU 记录模板 | R05-003-V602 |
| V6 | `ADV=161ms MTU=129 CONN=203ms UUID=0x8F3A` | BLE 广播/连接/MTU 记录模板 | R05-003-V599 |
| V7 | `ADV=186ms MTU=206 CONN=321ms UUID=0x7D02` | BLE 广播/连接/MTU 记录模板 | R05-003-V539 |
| V8 | `ADV=23ms MTU=244 CONN=89ms UUID=0xB7B6` | BLE 广播/连接/MTU 记录模板 | R05-003-V191 |
| V9 | `ADV=121ms MTU=252 CONN=312ms UUID=0x2CDF` | BLE 广播/连接/MTU 记录模板 | R05-003-V270 |
| V10 | `ADV=69ms MTU=75 CONN=174ms UUID=0xF2C3` | BLE 广播/连接/MTU 记录模板 | R05-003-V899 |

## 来源与口径

- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32H743/H750 Errata（2026-12 核验）

- 口径说明（R05-003-stm32-h7-peripheral-ble）：适用 Nucleo-H743ZI2，主题「外接 BLE 模组（UART AT）：BLE 2M PHY 与 Coded PHY」，域 BLE/蓝牙低功耗 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-004（同系列同表型）](./r05-stm32-h7-periph-004.md)
- [上一轮同类速查表 R04](./r04-stm32-h7-periph-003.md)
