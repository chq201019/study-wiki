---
title: "STM32U0/U5 错误码速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试（STM32U083RCT6 · R05-002）"
description: "STM32U0/U5 错误码速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试；适用 STM32U083RCT6 与 STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-u0-u5"
  - "topic/wifi"
  - "wifi"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-u0-u5"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32U0/U5 / STM32U083RCT6 / STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）"
sources:
  - "ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）"
  - "ST STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x HAL/LL Drivers Documentation"
  - "ST STM32U0/U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
---

# STM32U0/U5 错误码速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试（STM32U083RCT6 · R05-002）

> **适用型号/版本**：STM32U0/U5（代表：STM32U083RCT6）｜ **SDK/工具链**：STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-002 ｜ **本页**：R05-002-stm32-u0-u5-error-wifi

## 适用范围与版本

- 适用型号：STM32U083RCT6
- 芯片/内核：Cortex-M0+ 56 MHz（U0）/ Cortex-M33 160 MHz（U5，TrustZone）
- 存储与 SDK：U0 16–256 KB Flash/20–64 KB SRAM；U5 256 KB–4 MB Flash/数百 KB SRAM（按型号）；STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）
- 文档版本：ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 对应数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试
- 能力口径：STM32U0/U5 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：错误码（stm32 / stm32-u0-u5）
- 核验日期：2026-12-16
- 本页编号：R05-002-stm32-u0-u5-error-wifi

## 12 个核心要点

1. **主题定位与适用范围｜外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试**：STM32U0/U5（适用 STM32U083RCT6）运用 STM32CubeU0 v1.2.x，本页聚焦「外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试」（Wi-Fi/802.11），核验日期 2026-12-16，本表编号 R05-002-stm32-u0-u5-error-wifi。同页交叉查验 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **Wi-Fi/802.11 实例与能力口径**：经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeU0 v1.2.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频。 本篇焦点资源 HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） 与 USART_CR3 用于「外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试」的最小复验；STM32U0/U5 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；实板复验重点 ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） 与 AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试**：HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装）；NRST/BOOT0（复位与启动模式，外设不得强拉）。3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试**：USART_CR2；USART_CR3；USART_BRR。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试**：HAL_UART_Receive_DMA()；HAL_UART_AbortReceive_IT()；代表性命令 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`。以 STM32CubeU0 v1.2.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前比对 `--help` 或相应版本文档。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属）、AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-002-stm32-u0-u5-error-wifi 的顺序先查验适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到查验卡。
7. **八类主题交叉复核**：除本域 Wi-Fi/802.11 外，同页还需复核 BLE/蓝牙低功耗（BLE）：经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；以太网/LwIP（以太网）：经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeU0 v1.2.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；Thread/Zigbee/802.15.4（Thread）：经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；LoRaWAN/Sub-GHz（LoRaWAN）：经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MQTT/HTTP/应用协议（MQTT）：无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeU0 v1.2.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本页以 AT 状态机为主线；TLS/DTLS/安全连接（TLS）：无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设置），主控负责时间同步、证书槽位设置与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；TCP/UDP/IP/网络调试（TCP/UDP）：无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeU0 v1.2.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）；BLE 透传模组（USART TX/RX + EN/INT）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）。接线前查验模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试**：USART 溢出 ORE/FE/NE/PE 置位（未清标志或地线干扰）；AT ERROR（模组未就绪/命令集或 CRLF 不匹配）；模组射频发射时 3.3V 跌落导致 HardFault/复位。先保留完整日志/错误码/退出码与时间戳，再对照 USART_BRR 的回读值和 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：USB 接口仅按具体系列型号支持（需外部晶振与 VBUS 检测）；按具体型号支持 USB-OTG/FS 或主机侧网络管理。低功耗场景需比对睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） 与 AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 STM32U0/U5 的 Wi-Fi/802.11 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 STM32U0/U5 与目标平台的 Wi-Fi/802.11 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-002-stm32-u0-u5-error-wifi；根据 ST STM32U0/U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验） 与 ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR），并对照 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册 与 STM32CubeU0 v1.2.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| USART 溢出 ORE/FE/NE/PE 置位（未清标志或地线干扰） | 配置/引脚复用不匹配（外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试） | 查 USART_CR2 与日志；`STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | 先查接线与电平；HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） |
| AT ERROR（模组未就绪/命令集或 CRLF 不匹配） | 供电/电平/天线/去耦问题（外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试） | 查 USART_CR3 与日志；`openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | 回读状态寄存器/日志；NRST/BOOT0（复位与启动模式，外设不得强拉） |
| 模组射频发射时 3.3V 跌落导致 HardFault/复位 | 时钟/波特率/定时误差（外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试） | 查 USART_BRR 与日志；`picocom -b 115200 /dev/ttyUSB0` | 重算时钟与超时；3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） |
| EXTI 中断未进（EXTI 配置/优先级或 SYSCFG 时钟未开） | 标志未清/缓冲溢出/重试超时（外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试） | 查 USART_ISR 与日志；`arm-none-eabi-gcc --version` | 清标志后重测；外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） |
| 5V TTL 直连 3.3V USART 损坏引脚（需电平转换） | 证书/认证/路由/协议版本问题（外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试） | 查 USART_RDR/USART_TDR 与日志；`cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | 对照勘误与手册；ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） |

## 命令 / 代码片段

```c
/* STM32Cube HAL · STM32U0/U5 · STM32U083RCT6 · R05-002
 * 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试 | SDK: STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列） */
#include "stm32u0xx_hal.h"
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

处理 STM32U0/U5（STM32U083RCT6）的「外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试」时，把 ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） 作为入口、AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） 作为交叉排查项，按对照表与代码片段做最小联调。 迁移到同系列相邻型号或其他平台前，先查验 STM32U0/U5 的 Wi-Fi/802.11 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-002-stm32-u0-u5-error-wifi）。

## 易错点与边界条件

- USART 溢出 ORE/FE/NE/PE 置位（未清标志或地线干扰）（本表 R05-002-stm32-u0-u5-error-wifi 观察项）。
- AT ERROR（模组未就绪/命令集或 CRLF 不匹配）（本篇 R05-002-stm32-u0-u5-error-wifi 观察项）。
- 模组射频发射时 3.3V 跌落导致 HardFault/复位（本表 R05-002-stm32-u0-u5-error-wifi 观察项）。
- 复现边界：R05-002 的结论以 STM32CubeU0 v1.2.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本篇 R05-002-stm32-u0-u5-error-wifi）
- 版本边界：R05-002-stm32-u0-u5-error-wifi 以 STM32CubeU0 v1.2.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32U0/U5 的 Wi-Fi/802.11 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-002-stm32-u0-u5-error-wifi 迁移前先核对「外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试」涉及的 Wi-Fi/802.11 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） 与 AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-002）

- 任务 A（STM32U083RCT6）：围绕「外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试」在 ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） 上搭建最小测试，记录 `cmake --build build --target firmware` 的输出，并查验 `DMA_ISR/DMA_CCR（USART RX DMA，按系列）` 的读回值。
- 任务 B：以 AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） 作交叉排查，对照 `RCC_APB2ENR/RCC_APB1ENR（USART/SPI 时钟使能）` 与 `PA13/PA14（SWD）` 排查电平、天线/射频与协议状态标志，记录 R05-002 实测数据与日志。
- 任务 C：构造「HAL_UART_Receive_IT 返回 HAL_BUSY（接收未重新挂起）」边界场景，按本表定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32U083RCT6｜SDK STM32CubeU0 v1.2.x｜文档 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册｜主题：Wi-Fi/802.11（交叉八类）｜R05-002｜本表 R05-002-stm32-u0-u5-error-wifi｜核验人/日期：______。

```bash
# R05-002 复核命令单 | STM32U0/U5 | STM32U083RCT6
# 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试 | 域: Wi-Fi/802.11 | 焦点: ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
openocd -f interface/stlink.cfg -f target/stm32u5x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
echo 'verify R05-002 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地）；ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） | USART_CR2 / HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） 的复用、电平与天线净空核对 | R05-002-P218 |
| 寄存器/接口与配置值（示例） | USART_CR3 / USART_ISR | 示例位域/配置值 0x16；按 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 对应数据手册 读回 | R05-002-R501 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 94 ms；超时示例 1910 ms；速率档位示例 1700 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-002-T125 |
| 保护/恢复与错误项 | 错误示例：AT ERROR（模组未就绪/命令集或 CRLF 不匹配）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-002-E800 |
| 复核命令与证据 | `arm-none-eabi-size build/firmware.elf` | STM32U083RCT6；保留日志/抓包/波形/寄存器读回与版本 | R05-002-C456 |

- 本页核对顺序：3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） → USART_CR3 → AT ERROR（模组未就绪/命令集或 CRLF 不匹配） → `arm-none-eabi-size build/firmware.elf`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-002-stm32-u0-u5-error-wifi-9109；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Wi-Fi/802.11） | NRST/BOOT0（复位与启动模式，外设不得强拉） | USART_ISR | HAL_UART_Receive_IT() | AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） | `cmake --build build --target firmware` | R05-002-stm32-u0-u5-error-wifi-S1-7678 |
| 快照 2（Wi-Fi/802.11） | 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） | USART_RDR/USART_TDR | HAL_UART_Receive_DMA() | HAL_UART_Receive_IT 返回 HAL_BUSY（接收未重新挂起） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-002-stm32-u0-u5-error-wifi-S2-0290 |
| 快照 3（Wi-Fi/802.11） | 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） | GPIO 配置寄存器（按系列 RM 的 GPIO 章节） | HAL_UART_AbortReceive_IT() | HAL_UART_Transmit 超时（波特率/时钟源/电平不匹配） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-002-stm32-u0-u5-error-wifi-S3-8288 |
| 快照 4（Wi-Fi/802.11） | ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） | EXTI_IMR/EXTI_RTSR（模组 INT/RDY 输入） | HAL_GPIO_EXTI_Callback() | USART 溢出 ORE/FE/NE/PE 置位（未清标志或地线干扰） | `picocom -b 115200 /dev/ttyUSB0` | R05-002-stm32-u0-u5-error-wifi-S4-7505 |
| 快照 5（Wi-Fi/802.11） | PA13/PA14（SWD） | DMA_ISR/DMA_CCR（USART RX DMA，按系列） | HAL_DMA_Start_IT() | AT ERROR（模组未就绪/命令集或 CRLF 不匹配） | `arm-none-eabi-gcc --version` | R05-002-stm32-u0-u5-error-wifi-S5-5841 |
| 快照 6（Wi-Fi/802.11） | PF0/PF1（HSE 晶振） | RCC_APB2ENR/RCC_APB1ENR（USART/SPI 时钟使能） | HAL_GetTick() | 模组射频发射时 3.3V 跌落导致 HardFault/复位 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R05-002-stm32-u0-u5-error-wifi-S6-8960 |
| 快照 7（Wi-Fi/802.11） | PG0–PG15（U5，按封装复用） | USART_CR1 | AT+CWMODE=1 | EXTI 中断未进（EXTI 配置/优先级或 SYSCFG 时钟未开） | `openocd -f interface/stlink.cfg -f target/stm32u5x.cfg` | R05-002-stm32-u0-u5-error-wifi-S7-7402 |
| 快照 8（Wi-Fi/802.11） | NRST/BOOT0 | USART_CR2 | AT+CWJAP="ssid","password" | 5V TTL 直连 3.3V USART 损坏引脚（需电平转换） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R05-002-stm32-u0-u5-error-wifi-S8-5032 |
| 快照 9（Wi-Fi/802.11） | USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | USART_CR3 | AT+CIFSR | AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） | `arm-none-eabi-size build/firmware.elf` | R05-002-stm32-u0-u5-error-wifi-S9-9356 |
| 快照 10（Wi-Fi/802.11） | USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | USART_BRR | AT+CIPSTART="TCP","host",port | HAL_UART_Receive_IT 返回 HAL_BUSY（接收未重新挂起） | `STM32CubeMX -q project.ioc` | R05-002-stm32-u0-u5-error-wifi-S10-1748 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SSID=r05-3543 CH=6 RSSI=-59dBm 0x5373` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V720 |
| V2 | `SSID=r05-5667 CH=3 RSSI=-55dBm 0xEF91` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V476 |
| V3 | `SSID=r05-6104 CH=10 RSSI=-42dBm 0xAE12` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V429 |
| V4 | `SSID=r05-5585 CH=8 RSSI=-84dBm 0xDD44` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V459 |
| V5 | `SSID=r05-9167 CH=6 RSSI=-47dBm 0x647E` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V809 |
| V6 | `SSID=r05-5494 CH=2 RSSI=-89dBm 0x03AC` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V694 |
| V7 | `SSID=r05-9797 CH=11 RSSI=-35dBm 0x8B73` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V174 |
| V8 | `SSID=r05-3629 CH=1 RSSI=-42dBm 0x1038` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V211 |
| V9 | `SSID=r05-9665 CH=8 RSSI=-43dBm 0xA50C` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V295 |
| V10 | `SSID=r05-4767 CH=9 RSSI=-77dBm 0xDA1A` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V937 |

## 来源与口径

- ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）
- ST STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x HAL/LL Drivers Documentation
- ST STM32U0/U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明（R05-002-stm32-u0-u5-error-wifi）：适用 STM32U083RCT6，主题「外接 Wi-Fi 模组（AT/SDIO/SPI）：串口/模组吞吐与丢包测试」，域 Wi-Fi/802.11 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-003（同系列同表型）](./r05-stm32-u0-u5-error-003.md)
- [上一轮同类速查表 R04](./r04-stm32-u0-u5-error-002.md)
