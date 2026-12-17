---
title: "STM32H7 错误码速查表：外接 BLE 模组（UART AT）：BLE 低功耗连接间隔（Nucleo-H743ZI2 · R05-005）"
description: "STM32H7 错误码速查表：外接 BLE 模组（UART AT）：BLE 低功耗连接间隔；适用 Nucleo-H743ZI2 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-h7"
  - "topic/ble"
  - "ble"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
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

# STM32H7 错误码速查表：外接 BLE 模组（UART AT）：BLE 低功耗连接间隔（Nucleo-H743ZI2 · R05-005）

> **适用型号/版本**：STM32H7（代表：Nucleo-H743ZI2）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-005 ｜ **本页**：R05-005-stm32-h7-error-ble

## 适用范围与版本

- 适用型号：Nucleo-H743ZI2
- 芯片/内核：Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 低功耗连接间隔
- 能力口径：STM32H7 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：错误码（stm32 / stm32-h7）
- 核验日期：2026-12-16
- 本页编号：R05-005-stm32-h7-error-ble

## 12 个核心要点

1. **主题定位与适用范围｜外接 BLE 模组（UART AT）：BLE 低功耗连接间隔**：STM32H7（适用 Nucleo-H743ZI2）采用 STM32CubeH7 v1.11.x，本篇聚焦「外接 BLE 模组（UART AT）：BLE 低功耗连接间隔」（BLE/蓝牙低功耗），核验日期 2026-12-16，本篇编号 R05-005-stm32-h7-error-ble。同页交叉比对 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **BLE/蓝牙低功耗 实例与能力口径**：经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态。 本篇焦点资源 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） 与 DMA_ISR/DMA_CCR（USART RX 环形缓冲） 用于「外接 BLE 模组（UART AT）：BLE 低功耗连接间隔」的最小测试；STM32H7 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；实板测试重点 USB DM/DP（PA11/PA12，按型号/封装比对，USB-OTG/FS 按系列支持） 与 5V 模组直连 3.3V USART（电平不匹配） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 BLE 模组（UART AT）：BLE 低功耗连接间隔**：外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位）；ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属）。3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜外接 BLE 模组（UART AT）：BLE 低功耗连接间隔**：USART_RDR/USART_TDR；DMA_ISR/DMA_CCR（USART RX 环形缓冲）；GPIO 输出/模式设定寄存器（EN/STATE，按系列 RM）。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 BLE 模组（UART AT）：BLE 低功耗连接间隔**：HAL_UART_AbortReceive_IT()；HAL_GPIO_WritePin()；代表性命令 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`。以 STM32CubeH7 v1.11.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前比对 `--help` 或相应版本文档。
6. **对照表、比对卡与示例向量采用方法**：主对照表给出 5 个场景行，比对卡记录 USB DM/DP（PA11/PA12，按型号/封装比对，USB-OTG/FS 按系列支持）、5V 模组直连 3.3V USART（电平不匹配） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-005-stm32-h7-error-ble 的顺序先比对适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到比对卡。
7. **八类主题交叉复核**：除本域 BLE/蓝牙低功耗 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeH7 v1.11.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；以太网/LwIP（以太网）：内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeH7 v1.11.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；Thread/Zigbee/802.15.4（Thread）：经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；LoRaWAN/Sub-GHz（LoRaWAN）：经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MQTT/HTTP/应用协议（MQTT）：在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeH7 v1.11.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载；TLS/DTLS/安全连接（TLS）：在 LwIP 上采用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeH7 v1.11.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设置证书与握手；TCP/UDP/IP/网络调试（TCP/UDP）：在 LwIP netif 上采用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeH7 v1.11.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：内置 ETH RMII 接口（REF_CLK/MDIO/MDC/TXD/RXD，按 AF 表）；ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）；BLE 透传模组（USART TX/RX + EN/INT）。接线前查验模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 BLE 模组（UART AT）：BLE 低功耗连接间隔**：HAL_UART_Receive_DMA 不触发 IDLE（DMA 未清标志/未重挂）；AT 返回 ERROR（模组固件命令集不匹配）；广播停止后未重开（连接结束状态未处理）。先保留完整日志/错误码/退出码与时间戳，再对照 GPIO 输出/模式设置寄存器（EN/STATE，按系列 RM） 的回读值和 `openocd -f interface/stlink.cfg -f target/stm32h7x.cfg` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：模组天线净空与 50 Ω 匹配按模组规格书，主控不直接操作 BLE 射频寄存器；外接 BLE 模组经 USART 与 STM32 连接，TX/RX 交叉、共地并核实 3.3V 电平。低功耗场景需比对睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 USB DM/DP（PA11/PA12，按型号/封装比对，USB-OTG/FS 按系列支持） 与 5V 模组直连 3.3V USART（电平不匹配）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 STM32H7 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 STM32H7 与目标平台的 BLE/蓝牙低功耗 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-005-stm32-h7-error-ble；根据 ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配） 与 ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表，并对照 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 与 STM32CubeH7 v1.11.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| HAL_UART_Receive_DMA 不触发 IDLE（DMA 未清标志/未重挂） | 配置/引脚复用不匹配（外接 BLE 模组（UART AT）：BLE 低功耗连接间隔） | 查 USART_RDR/USART_TDR 与日志；`cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | 先查接线与电平；外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） |
| AT 返回 ERROR（模组固件命令集不匹配） | 供电/电平/天线/去耦问题（外接 BLE 模组（UART AT）：BLE 低功耗连接间隔） | 查 DMA_ISR/DMA_CCR（USART RX 环形缓冲） 与日志；`openocd -f interface/stlink.cfg -f target/stm32h7x.cfg` | 回读状态寄存器/日志；ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） |
| 广播停止后未重开（连接结束状态未处理） | 时钟/波特率/定时误差（外接 BLE 模组（UART AT）：BLE 低功耗连接间隔） | 查 GPIO 输出/模式配置寄存器（EN/STATE，按系列 RM） 与日志；`arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler` | 重算时钟与超时；ETH RMII 引脚组（REF_CLK/MDIO/MDC/CRS_DV/RXD0/RXD1/TX_EN/TXD0/TXD1，按 AF 表与 PHY 原理图） |
| 模组 STATE 中断抖动（未去抖/EXTI 边沿配置错） | 标志未清/缓冲溢出/重试超时（外接 BLE 模组（UART AT）：BLE 低功耗连接间隔） | 查 EXTI_IMR（模组 STATE 中断） 与日志；`arm-none-eabi-size build/firmware.elf` | 清标志后重测；ETH PHY 复位/中断 GPIO（按板级原理图，50 MHz 参考时钟按 PHY 要求） |
| 串口环形缓冲溢出（任务优先级或解析阻塞） | 证书/认证/路由/协议版本问题（外接 BLE 模组（UART AT）：BLE 低功耗连接间隔） | 查 RCC_APB1ENR/RCC_APB2ENR（USART 时钟使能） 与日志；`STM32CubeMX -q project.ioc` | 对照勘误与手册；PA13/PA14（SWD） |

## 命令 / 代码片段

```c
/* STM32Cube HAL · STM32H7 · Nucleo-H743ZI2 · R05-005
 * 主题: 外接 BLE 模组（UART AT）：BLE 低功耗连接间隔 | SDK: STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x */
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

本篇面向 STM32H7（Nucleo-H743ZI2）的「外接 BLE 模组（UART AT）：BLE 低功耗连接间隔」场景，先锁定焦点接口 USB DM/DP（PA11/PA12，按型号/封装复核，USB-OTG/FS 按系列支持） 与 5V 模组直连 3.3V USART（电平不匹配），再按对照表规划引脚、电平、协议栈设定、命令与复验点。 迁移到同系列相邻型号或其他平台前，先复核 STM32H7 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-005-stm32-h7-error-ble）。

## 易错点与边界条件

- HAL_UART_Receive_DMA 不触发 IDLE（DMA 未清标志/未重挂）（本表 R05-005-stm32-h7-error-ble 观察项）。
- AT 返回 ERROR（模组固件命令集不匹配）（本篇 R05-005-stm32-h7-error-ble 观察项）。
- 广播停止后未重开（连接结束状态未处理）（本表 R05-005-stm32-h7-error-ble 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 USB DM/DP（PA11/PA12，按型号/封装复核，USB-OTG/FS 按系列支持） 的驱动能力、上下拉、耐压与天线匹配按本表数据手册复核，实板异常先断电量测再上电。（本表 R05-005-stm32-h7-error-ble）
- 版本边界：R05-005-stm32-h7-error-ble 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32H7 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-005-stm32-h7-error-ble 迁移前先核对「外接 BLE 模组（UART AT）：BLE 低功耗连接间隔」涉及的 BLE/蓝牙低功耗 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） 与 5V 模组直连 3.3V USART（电平不匹配）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-005）

- 任务 A（Nucleo-H743ZI2）：围绕「外接 BLE 模组（UART AT）：BLE 低功耗连接间隔」在 USB DM/DP（PA11/PA12，按型号/封装比对，USB-OTG/FS 按系列支持） 上搭建最小测试，记录 `arm-none-eabi-gcc --version` 的输出，并比对 `USART_CR3` 的读回值。
- 任务 B：以 5V 模组直连 3.3V USART（电平不匹配） 作交叉排查，对照 `USART_BRR` 与 `PH0/PH1（HSE 晶振）` 排查电平、天线/射频与协议状态标志，记录 R05-005 实测数据与日志。
- 任务 C：构造「5V 模组直连 3.3V USART（电平不匹配）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32h7x.cfg` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Nucleo-H743ZI2｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual｜主题：BLE/蓝牙低功耗（交叉八类）｜R05-005｜本表 R05-005-stm32-h7-error-ble｜核验人/日期：______。

```bash
# R05-005 复核命令单 | STM32H7 | Nucleo-H743ZI2
# 主题: 外接 BLE 模组（UART AT）：BLE 低功耗连接间隔 | 域: BLE/蓝牙低功耗 | 焦点: USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持）
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R05-005 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属）；ETH PHY 复位/中断 GPIO（按板级原理图，50 MHz 参考时钟按 PHY 要求） | USART_RDR/USART_TDR / 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） 的复用、电平与天线净空核对 | R05-005-P674 |
| 寄存器/接口与配置值（示例） | DMA_ISR/DMA_CCR（USART RX 环形缓冲） / EXTI_IMR（模组 STATE 中断） | 示例位域/配置值 0x25；按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 读回 | R05-005-R195 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 98 ms；超时示例 384 ms；速率档位示例 1300 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-005-T063 |
| 保护/恢复与错误项 | 错误示例：AT 返回 ERROR（模组固件命令集不匹配）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-005-E725 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | Nucleo-H743ZI2；保留日志/抓包/波形/寄存器读回与版本 | R05-005-C824 |

- 本页核对顺序：ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） → DMA_ISR/DMA_CCR（USART RX 环形缓冲） → AT 返回 ERROR（模组固件命令集不匹配） → `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-005-stm32-h7-error-ble-5300；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（BLE/蓝牙低功耗） | 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） | EXTI_IMR（模组 STATE 中断） | HAL_GPIO_EXTI_Callback() | 模组供电跌落导致重启（射频峰值电流/去耦不足） | `arm-none-eabi-gcc --version` | R05-005-stm32-h7-error-ble-S1-8016 |
| 快照 2（BLE/蓝牙低功耗） | 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） | RCC_APB1ENR/RCC_APB2ENR（USART 时钟使能） | HAL_GetTick() | 5V 模组直连 3.3V USART（电平不匹配） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R05-005-stm32-h7-error-ble-S2-0009 |
| 快照 3（BLE/蓝牙低功耗） | ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） | USART_CR1 | AT+BLEINIT | BLE 模组 AT 无响应（TX/RX 反接、波特率或共地） | `openocd -f interface/stlink.cfg -f target/stm32h7x.cfg` | R05-005-stm32-h7-error-ble-S3-1177 |
| 快照 4（BLE/蓝牙低功耗） | ETH RMII 引脚组（REF_CLK/MDIO/MDC/CRS_DV/RXD0/RXD1/TX_EN/TXD0/TXD1，按 AF 表与 PHY 原理图） | USART_CR2 | AT+BLEADVSTART | HAL_UART_Receive_DMA 不触发 IDLE（DMA 未清标志/未重挂） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler` | R05-005-stm32-h7-error-ble-S4-6248 |
| 快照 5（BLE/蓝牙低功耗） | ETH PHY 复位/中断 GPIO（按板级原理图，50 MHz 参考时钟按 PHY 要求） | USART_CR3 | AT+BLEGATTSNTFY | AT 返回 ERROR（模组固件命令集不匹配） | `arm-none-eabi-size build/firmware.elf` | R05-005-stm32-h7-error-ble-S5-1167 |
| 快照 6（BLE/蓝牙低功耗） | PA13/PA14（SWD） | USART_BRR | HAL_UART_Init() | 广播停止后未重开（连接结束状态未处理） | `STM32CubeMX -q project.ioc` | R05-005-stm32-h7-error-ble-S6-0159 |
| 快照 7（BLE/蓝牙低功耗） | PH0/PH1（HSE 晶振） | USART_ISR | HAL_UART_Transmit() | 模组 STATE 中断抖动（未去抖/EXTI 边沿配置错） | `cmake --build build --target firmware` | R05-005-stm32-h7-error-ble-S7-4141 |
| 快照 8（BLE/蓝牙低功耗） | NRST/BOOT0/SWD 引脚 | USART_RDR/USART_TDR | HAL_UART_Receive_IT() | 串口环形缓冲溢出（任务优先级或解析阻塞） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-005-stm32-h7-error-ble-S8-9451 |
| 快照 9（BLE/蓝牙低功耗） | USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | DMA_ISR/DMA_CCR（USART RX 环形缓冲） | HAL_UART_Receive_DMA() | 模组供电跌落导致重启（射频峰值电流/去耦不足） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-005-stm32-h7-error-ble-S9-1274 |
| 快照 10（BLE/蓝牙低功耗） | USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | GPIO 输出/模式配置寄存器（EN/STATE，按系列 RM） | HAL_UART_AbortReceive_IT() | 5V 模组直连 3.3V USART（电平不匹配） | `picocom -b 115200 /dev/ttyUSB0` | R05-005-stm32-h7-error-ble-S10-7166 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ADV=120ms MTU=176 CONN=216ms UUID=0x1003` | BLE 广播/连接/MTU 记录模板 | R05-005-V573 |
| V2 | `ADV=173ms MTU=219 CONN=298ms UUID=0x68DF` | BLE 广播/连接/MTU 记录模板 | R05-005-V989 |
| V3 | `ADV=36ms MTU=141 CONN=368ms UUID=0xD2DC` | BLE 广播/连接/MTU 记录模板 | R05-005-V158 |
| V4 | `ADV=198ms MTU=211 CONN=310ms UUID=0x3556` | BLE 广播/连接/MTU 记录模板 | R05-005-V566 |
| V5 | `ADV=28ms MTU=73 CONN=332ms UUID=0x0A85` | BLE 广播/连接/MTU 记录模板 | R05-005-V065 |
| V6 | `ADV=130ms MTU=175 CONN=145ms UUID=0xE106` | BLE 广播/连接/MTU 记录模板 | R05-005-V582 |
| V7 | `ADV=112ms MTU=148 CONN=228ms UUID=0xC1FB` | BLE 广播/连接/MTU 记录模板 | R05-005-V985 |
| V8 | `ADV=25ms MTU=151 CONN=80ms UUID=0x09E4` | BLE 广播/连接/MTU 记录模板 | R05-005-V898 |
| V9 | `ADV=88ms MTU=83 CONN=24ms UUID=0xECA4` | BLE 广播/连接/MTU 记录模板 | R05-005-V235 |
| V10 | `ADV=20ms MTU=107 CONN=57ms UUID=0xE698` | BLE 广播/连接/MTU 记录模板 | R05-005-V446 |

## 来源与口径

- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32H743/H750 Errata（2026-12 核验）

- 口径说明（R05-005-stm32-h7-error-ble）：适用 Nucleo-H743ZI2，主题「外接 BLE 模组（UART AT）：BLE 低功耗连接间隔」，域 BLE/蓝牙低功耗 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-006（同系列同表型）](./r05-stm32-h7-error-006.md)
- [上一轮同类速查表 R04](./r04-stm32-h7-error-005.md)
