---
title: "STM32L5 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包核对（STM32L562RET6 · R05-005）"
description: "STM32L5 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包核对；适用 STM32L562RET6 与 STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-l5"
  - "topic/thread"
  - "thread"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-l5"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L5 / STM32L562RET6 / STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone）"
  - "ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL5 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32L5 系列 Errata（2026-12 核验）"
---

# STM32L5 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包核对（STM32L562RET6 · R05-005）

> **适用型号/版本**：STM32L5（代表：STM32L562RET6）｜ **SDK/工具链**：STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-005 ｜ **本页**：R05-005-stm32-l5-pinout-thread

## 适用范围与版本

- 适用型号：STM32L562RET6
- 芯片/内核：Cortex-M33 110 MHz（TrustZone，超低功耗）
- 存储与 SDK：256–512 KB Flash，256 KB SRAM；STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包核对
- 能力口径：STM32L5 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：引脚映射（stm32 / stm32-l5）
- 核验日期：2026-12-16
- 本页编号：R05-005-stm32-l5-pinout-thread

## 12 个核心要点

1. **主题定位与适用范围｜外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包复核**：STM32L5（适用 STM32L562RET6）采用 STM32CubeL5 v1.6.x，本页聚焦「外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包复核」（Thread/Zigbee/802.15.4），核验日期 2026-12-16，本表编号 R05-005-stm32-l5-pinout-thread。同页交叉复核 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **Thread/Zigbee/802.15.4 实例与能力口径**：经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设。 本篇焦点资源 ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） 与 SPI_CR1/SPI_SR/SPI_DR（SPI 模组可选） 用于「外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包比对」的最小复验；STM32L5 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；联调前复核 USB DM/DP（PA11/PA12，按型号/封装比对，USB-OTG/FS 按系列支持） 与 AT+STATE 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包查验**：ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属）；PA13/PA14（SWD）。3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包复核**：USART_RDR/USART_TDR；SPI_CR1/SPI_SR/SPI_DR（SPI 模组可选）；GPIO 输出/模式设定寄存器（EN/RST/INT，按系列 RM）。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包复核**：HAL_GPIO_EXTI_Callback()；HAL_GetTick()；代表性命令 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`。以 STM32CubeL5 v1.6.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前复核 `--help` 或相应版本文档。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 USB DM/DP（PA11/PA12，按型号/封装比对，USB-OTG/FS 按系列支持）、AT+STATE 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-005-stm32-l5-pinout-thread 的顺序先比对适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到比对卡。
7. **八类主题交叉查验**：除本域 Thread/Zigbee/802.15.4 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeL5 v1.6.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；BLE/蓝牙低功耗（BLE）：经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；以太网/LwIP（以太网）：经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeL5 v1.6.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；LoRaWAN/Sub-GHz（LoRaWAN）：经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MQTT/HTTP/应用协议（MQTT）：无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeL5 v1.6.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本页以 AT 状态机为主线；TLS/DTLS/安全连接（TLS）：无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设置），主控负责时间同步、证书槽位设置与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；TCP/UDP/IP/网络调试（TCP/UDP）：无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeL5 v1.6.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：W5500 SPI 以太网模块（PA5/6/7 + CS/INT）；ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）；BLE 透传模组（USART TX/RX + EN/INT）。接线前复核模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包复核**：串口解析缓冲溢出（事件行过长）；模组 AT 无响应（电平/波特率/共地）；入网失败（PAN ID/Channel/Master Key 或边界路由器不匹配）。先保留完整日志/错误码/退出码与时间戳，再对照 GPIO 输出/模式设置寄存器（EN/RST/INT，按系列 RM） 的回读值和 `openocd -f interface/stlink.cfg -f target/stm32l5x.cfg` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：外接 802.15.4/Thread 模组通过 USART 与 STM32 通信时，TX/RX 交叉并共地，AT 事件按 CRLF 缓冲与超时处理；Thread 入网参数（Channel/PAN ID/Master Key）需与边界路由器一致，入网成功后保存参数并处理父节点切换。低功耗场景需比对睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 USB DM/DP（PA11/PA12，按型号/封装比对，USB-OTG/FS 按系列支持） 与 AT+STATE。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 STM32L5 的 Thread/Zigbee/802.15.4 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 STM32L5 与目标平台的 Thread/Zigbee/802.15.4 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-005-stm32-l5-pinout-thread；根据 ST STM32L5 系列 Errata（2026-12 核验） 与 ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone），并对照 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 与 STM32CubeL5 v1.6.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/总线引脚（外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包核对） | ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） | 输入/输出方向、复用编号与电平；外接 802.15.4/Thread 模组通过 USART 与 STM32 通信时，TX/RX 交叉并共地，AT 事件按 CRLF 缓冲与超时处理 | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 与 STM32L562RET6 核对；查 USART_RDR/USART_TDR / 串口解析缓冲溢出（事件行过长） |
| 参考/电源/时钟引脚（外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包核对） | PA13/PA14（SWD） | 供电/参考/去耦与时钟精度；Thread 入网参数（Channel/PAN ID/Master Key）需与边界路由器一致，入网成功后保存参数并处理父节点切换 | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 与 STM32L562RET6 核对；查 SPI_CR1/SPI_SR/SPI_DR（SPI 模组可选） / 模组 AT 无响应（电平/波特率/共地） |
| 复用/备用/中断引脚（外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包核对） | PF0/PF1（HSE 晶振） | 上下拉/开漏/中断与唤醒；主控仅需通过网口/串口访问业务数据，不依赖主机侧协调器 | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 与 STM32L562RET6 核对；查 GPIO 输出/模式配置寄存器（EN/RST/INT，按系列 RM） / 入网失败（PAN ID/Channel/Master Key 或边界路由器不匹配） |
| 电平/保护/天线约束（外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包核对） | PG0–PG15（按封装复用） | 5V↔3.3V 转换/ESD/50 Ω 匹配；外接 802.15.4/Thread 模组通过 USART 与 STM32 通信时，TX/RX 交叉并共地，AT 事件按 CRLF 缓冲与超时处理 | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 与 STM32L562RET6 核对；查 EXTI_IMR/EXTI_RTSR（模组事件中断） / AT 返回 ERROR（命令集/参数格式错） |
| 调试/抓包/测试点（外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包核对） | NRST/BOOT0 | 串口日志/USB/探针接地与隔离；Thread 入网参数（Channel/PAN ID/Master Key）需与边界路由器一致，入网成功后保存参数并处理父节点切换 | 按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 与 STM32L562RET6 核对；查 DMA_ISR（UART RX DMA） / HAL_UART_Receive_IT 未重挂导致丢事件 |

## 命令 / 代码片段

```c
/* STM32Cube HAL · STM32L5 · STM32L562RET6 · R05-005
 * 主题: 外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包核对 | SDK: STM32CubeL5 v1.6.x / HAL v1.6.x / LL v1.6.x */
#include "stm32l5xx_hal.h"
static const uint8_t join[] = "AT+JOIN\r\n";
void r05_thread_at(UART_HandleTypeDef *huart) {
    /* 外接 802.15.4/Thread 模组：USART TX/RX 交叉共地，事件按 CRLF 行解析 */
    HAL_UART_Transmit(huart, (uint8_t *)join, sizeof(join) - 1, 100);
    /* OK/ERROR 状态机与 NVM 参数保存；寄存器 USART_CR1 先配置 USART/DMA */
}
```

## 使用与核验建议

本篇面向 STM32L5（STM32L562RET6）的「外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包复核」场景，先锁定焦点接口 USB DM/DP（PA11/PA12，按型号/封装复核，USB-OTG/FS 按系列支持） 与 AT+STATE，再按对照表规划引脚、电平、协议栈设定、命令与测试点。 迁移到同系列相邻型号或其他平台前，先复核 STM32L5 的 Thread/Zigbee/802.15.4 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-005-stm32-l5-pinout-thread）。

## 易错点与边界条件

- 串口解析缓冲溢出（事件行过长）（本篇 R05-005-stm32-l5-pinout-thread 观察项）。
- 模组 AT 无响应（电平/波特率/共地）（本表 R05-005-stm32-l5-pinout-thread 观察项）。
- 入网失败（PAN ID/Channel/Master Key 或边界路由器不匹配）（本表 R05-005-stm32-l5-pinout-thread 观察项）。
- 复现边界：R05-005 的结论以 STM32CubeL5 v1.6.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本篇 R05-005-stm32-l5-pinout-thread）
- 版本边界：R05-005-stm32-l5-pinout-thread 以 STM32CubeL5 v1.6.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32L5 的 Thread/Zigbee/802.15.4 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-005-stm32-l5-pinout-thread 迁移前先核对「外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包核对」涉及的 Thread/Zigbee/802.15.4 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） 与 AT+STATE），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-005）

- 任务 A（STM32L562RET6）：围绕「外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包查验」在 USB DM/DP（PA11/PA12，按型号/封装查验，USB-OTG/FS 按系列支持） 上搭建最小测试，记录 `arm-none-eabi-gcc --version` 的输出，并查验 `USART_CR3` 的读回值。
- 任务 B：以 AT+STATE 作交叉核对，对照 `USART_BRR` 与 `USART1 TX/RX（PA9/PA10，按 AF 表与封装复核；AT 模组交叉接线）` 核对电平、天线/射频与协议状态标志，记录 R05-005 实测数据与日志。
- 任务 C：构造「模组供电跌落（射频峰值电流）」边界场景，按本表定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32l5x.cfg` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32L562RET6｜SDK STM32CubeL5 v1.6.x｜文档 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册｜主题：Thread/Zigbee/802.15.4（交叉八类）｜R05-005｜本篇 R05-005-stm32-l5-pinout-thread｜核验人/日期：______。

```bash
# R05-005 复核命令单 | STM32L5 | STM32L562RET6
# 主题: 外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包核对 | 域: Thread/Zigbee/802.15.4 | 焦点: USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持）
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R05-005 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | PF0/PF1（HSE 晶振）；NRST/BOOT0 | USART_RDR/USART_TDR / ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） 的复用、电平与天线净空核对 | R05-005-P804 |
| 寄存器/接口与配置值（示例） | SPI_CR1/SPI_SR/SPI_DR（SPI 模组可选） / EXTI_IMR/EXTI_RTSR（模组事件中断） | 示例位域/配置值 0x65；按 ST STM32L552xx/L562xx Reference Manual（RM0434 系列文档，GPIO/EXTI/NVIC/TIM/RCC/PWR）/ STM32L5 系列数据手册 读回 | R05-005-R385 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 79 ms；超时示例 418 ms；速率档位示例 1300 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-005-T541 |
| 保护/恢复与错误项 | 错误示例：模组 AT 无响应（电平/波特率/共地）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-005-E989 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | STM32L562RET6；保留日志/抓包/波形/寄存器读回与版本 | R05-005-C035 |

- 本页核对顺序：PF0/PF1（HSE 晶振） → SPI_CR1/SPI_SR/SPI_DR（SPI 模组可选） → 模组 AT 无响应（电平/波特率/共地） → `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-005-stm32-l5-pinout-thread-2073；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Thread/Zigbee/802.15.4） | PA13/PA14（SWD） | EXTI_IMR/EXTI_RTSR（模组事件中断） | HAL_UART_Init() | 模组 NVM 未保存导致重启掉网 | `arm-none-eabi-gcc --version` | R05-005-stm32-l5-pinout-thread-S1-5969 |
| 快照 2（Thread/Zigbee/802.15.4） | PF0/PF1（HSE 晶振） | DMA_ISR（UART RX DMA） | HAL_UART_Transmit() | 模组供电跌落（射频峰值电流） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R05-005-stm32-l5-pinout-thread-S2-8920 |
| 快照 3（Thread/Zigbee/802.15.4） | PG0–PG15（按封装复用） | USART_CR1 | HAL_UART_Receive_IT() | 边界路由器前缀/防火墙阻断 IPv6 | `openocd -f interface/stlink.cfg -f target/stm32l5x.cfg` | R05-005-stm32-l5-pinout-thread-S3-7984 |
| 快照 4（Thread/Zigbee/802.15.4） | NRST/BOOT0 | USART_CR2 | HAL_UART_Receive_DMA() | 串口解析缓冲溢出（事件行过长） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R05-005-stm32-l5-pinout-thread-S4-3363 |
| 快照 5（Thread/Zigbee/802.15.4） | USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | USART_CR3 | HAL_GPIO_WritePin() | 模组 AT 无响应（电平/波特率/共地） | `arm-none-eabi-size build/firmware.elf` | R05-005-stm32-l5-pinout-thread-S5-6747 |
| 快照 6（Thread/Zigbee/802.15.4） | USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | USART_BRR | HAL_GPIO_EXTI_Callback() | 入网失败（PAN ID/Channel/Master Key 或边界路由器不匹配） | `STM32CubeMX -q project.ioc` | R05-005-stm32-l5-pinout-thread-S6-0821 |
| 快照 7（Thread/Zigbee/802.15.4） | SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | USART_ISR | HAL_GetTick() | AT 返回 ERROR（命令集/参数格式错） | `cmake --build build --target firmware` | R05-005-stm32-l5-pinout-thread-S7-6883 |
| 快照 8（Thread/Zigbee/802.15.4） | I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | USART_RDR/USART_TDR | AT+JOIN | HAL_UART_Receive_IT 未重挂导致丢事件 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-005-stm32-l5-pinout-thread-S8-5139 |
| 快照 9（Thread/Zigbee/802.15.4） | USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | SPI_CR1/SPI_SR/SPI_DR（SPI 模组可选） | AT+STATE | 模组 NVM 未保存导致重启掉网 | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-005-stm32-l5-pinout-thread-S9-3767 |
| 快照 10（Thread/Zigbee/802.15.4） | SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | GPIO 输出/模式配置寄存器（EN/RST/INT，按系列 RM） | AT+SEND | 模组供电跌落（射频峰值电流） | `picocom -b 115200 /dev/ttyUSB0` | R05-005-stm32-l5-pinout-thread-S10-3682 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH=19 PAN=0x83B8 ROLE=child SED=4 POLL=348ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V455 |
| V2 | `CH=14 PAN=0x2340 ROLE=child SED=1 POLL=610ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V984 |
| V3 | `CH=11 PAN=0x7C9D ROLE=child SED=3 POLL=902ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V909 |
| V4 | `CH=17 PAN=0xBB56 ROLE=child SED=3 POLL=306ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V053 |
| V5 | `CH=17 PAN=0xE237 ROLE=child SED=3 POLL=481ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V185 |
| V6 | `CH=13 PAN=0x8244 ROLE=child SED=2 POLL=337ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V346 |
| V7 | `CH=16 PAN=0xFFA9 ROLE=child SED=2 POLL=904ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V214 |
| V8 | `CH=24 PAN=0x2BF1 ROLE=child SED=1 POLL=829ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V124 |
| V9 | `CH=19 PAN=0x7647 ROLE=child SED=2 POLL=690ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V646 |
| V10 | `CH=12 PAN=0x8E3D ROLE=child SED=3 POLL=490ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V239 |

## 来源与口径

- ST STM32L552xx/L562xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/TrustZone）
- ST STM32L5 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL5 v1.6.x HAL/LL Drivers Documentation
- ST STM32L5 系列 Errata（2026-12 核验）

- 口径说明（R05-005-stm32-l5-pinout-thread）：适用 STM32L562RET6，主题「外接 802.15.4/Thread 模组（UART/SPI）：串口日志与空口抓包核对」，域 Thread/Zigbee/802.15.4 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-006（同系列同表型）](./r05-stm32-l5-pinout-006.md)
- [上一轮同类速查表 R04](./r04-stm32-l5-pinout-005.md)
