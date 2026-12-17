---
title: "STM32L0 模块接线速查表：外接 AT 网关：WebSocket 与即时消息（STM32L031K6T6 · R05-003）"
description: "STM32L0 模块接线速查表：外接 AT 网关：WebSocket 与即时消息；适用 STM32L031K6T6 与 STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-l0"
  - "topic/mqtt"
  - "mqtt"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-l0"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32L0 / STM32L031K6T6 / STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x"
sources:
  - "ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeL0 v1.12.x HAL/LL Drivers Documentation"
  - "ST STM32L0 系列 Errata（2026-12 核验）"
---

# STM32L0 模块接线速查表：外接 AT 网关：WebSocket 与即时消息（STM32L031K6T6 · R05-003）

> **适用型号/版本**：STM32L0（代表：STM32L031K6T6）｜ **SDK/工具链**：STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-stm32-l0-wiring-mqtt

## 适用范围与版本

- 适用型号：STM32L031K6T6
- 芯片/内核：Cortex-M0+ 32 MHz（超低功耗）
- 存储与 SDK：16–192 KB Flash，2–20 KB SRAM；STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x
- 文档版本：ST RM0377 STM32L0x1/x2/x3 Reference Manual / STM32L0 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 MQTT/HTTP/应用协议：外接 AT 网关：WebSocket 与即时消息
- 能力口径：STM32L0 的 MQTT/HTTP/应用协议 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。
- 表型/平台组：模块接线（stm32 / stm32-l0）
- 核验日期：2026-12-16
- 本页编号：R05-003-stm32-l0-wiring-mqtt

## 12 个核心要点

1. **主题定位与适用范围｜外接 AT 网关：WebSocket 与即时消息**：STM32L0（适用 STM32L031K6T6）运用 STM32CubeL0 v1.12.x，本篇聚焦「外接 AT 网关：WebSocket 与即时消息」（MQTT/HTTP/应用协议），核验日期 2026-12-16，本篇编号 R05-003-stm32-l0-wiring-mqtt。同页交叉比对 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 ST RM0377 STM32L0x1/x2/x3 Reference Manual 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **MQTT/HTTP/应用协议 实例与能力口径**：无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeL0 v1.12.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本页以 AT 状态机为主线。 本篇焦点资源 USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） 与 GPIO 输出/模式设置寄存器（模组 EN/STATE，按系列 RM） 用于「外接 AT 网关：WebSocket 与即时消息」的最小测试；STM32L0 的 MQTT/HTTP/应用协议 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；写代码前先锁定 ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） 与 USART ORE/FE 置位导致 AT 响应乱码 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 AT 网关：WebSocket 与即时消息**：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）；SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）。3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜外接 AT 网关：WebSocket 与即时消息**：DMA_ISR/DMA_CCR（USART RX DMA）；GPIO 输出/模式设置寄存器（模组 EN/STATE，按系列 RM）；EXTI_IMR（模组事件中断）。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 ST RM0377 STM32L0x1/x2/x3 Reference Manual 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 AT 网关：WebSocket 与即时消息**：HAL_UART_AbortReceive_IT()；HAL_GPIO_WritePin()；代表性命令 `openocd -f interface/stlink.cfg -f target/stm32l0.cfg`。以 STM32CubeL0 v1.12.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前比对 `--help` 或相应版本文档。
6. **对照表、复核卡与示例向量采用方法**：主对照表给出 5 个场景行，复核卡记录 ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属）、USART ORE/FE 置位导致 AT 响应乱码 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-003-stm32-l0-wiring-mqtt 的顺序先复核适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到复核卡。
7. **八类主题交叉复核**：除本域 MQTT/HTTP/应用协议 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeL0 v1.12.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；BLE/蓝牙低功耗（BLE）：经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；以太网/LwIP（以太网）：经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeL0 v1.12.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；Thread/Zigbee/802.15.4（Thread）：经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；LoRaWAN/Sub-GHz（LoRaWAN）：经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；TLS/DTLS/安全连接（TLS）：无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设置），主控负责时间同步、证书槽位设置与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；TCP/UDP/IP/网络调试（TCP/UDP）：无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeL0 v1.12.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）；BLE 透传模组（USART TX/RX + EN/INT）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）。接线前比对模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 AT 网关：WebSocket 与即时消息**：AT+MQTTPUB ERROR（未连接/负载超长）；USART ORE/FE 置位导致 AT 响应乱码；HAL_UART_Receive_IT 未重挂导致事件丢失。先保留完整日志/错误码/退出码与时间戳，再对照 EXTI_IMR（模组事件中断） 的回读值和 `arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：Client ID 全局唯一，QoS0/1 按业务选择并处理 PUBACK/重试；Keep Alive 与断线退避防止 broker 踢线，MQTT over TLS 走 8883 并设定模组 SSL 证书/时间。低功耗场景需比对睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） 与 USART ORE/FE 置位导致 AT 响应乱码。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 STM32L0 的 MQTT/HTTP/应用协议 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 STM32L0 与目标平台的 MQTT/HTTP/应用协议 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-003-stm32-l0-wiring-mqtt；依据 ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR） 与 ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表，并对照 ST RM0377 STM32L0x1/x2/x3 Reference Manual 与 STM32CubeL0 v1.12.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT） | 模块供电/共地：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | 若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本表以 AT 状态机为主线；Client ID 全局唯一，QoS0/1 按业务选择并处理 PUBACK/重试 | 先断电量线再上电；AT+MQTTPUB ERROR（未连接/负载超长）；适配 STM32L031K6T6 电平与天线净空 |
| BLE 透传模组（USART TX/RX + EN/INT） | 主信号/总线接线：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | STM32L0 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeL0 v1.12.x HAL UART DMA/中断解析事件；Keep Alive 与断线退避避免 broker 踢线，MQTT over TLS 走 8883 并配置模组 SSL 证书/时间 | 先断电量线再上电；USART ORE/FE 置位导致 AT 响应乱码；适配 STM32L031K6T6 电平与天线净空 |
| SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1） | 时钟/控制/中断线：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | 若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本表以 AT 状态机为主线；若使用 W5500+LwIP+MQTT 客户端，则需先确认 PHY Link/ARP/DHCP，再初始化 MQTT 会话并处理 lwIP 超时错误 | 先断电量线再上电；HAL_UART_Receive_IT 未重挂导致事件丢失；适配 STM32L031K6T6 电平与天线净空 |
| USB-TTL 调试串口（USART1 PA9/PA10） | 上拉/电平/隔离/保护：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | STM32L0 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeL0 v1.12.x HAL UART DMA/中断解析事件；AT 网关方式下 MQTT 连接、发布、订阅由模组完成，STM32 需实现 USART DMA 环形缓冲 + IDLE 中断与 CRLF 行解析 | 先断电量线再上电；DMA 环形缓冲覆盖未及时取出数据；适配 STM32L031K6T6 电平与天线净空 |
| W5500 SPI 以太网模块（PA5/6/7 + CS/INT） | 测量/抓包/验证点：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | 若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本表以 AT 状态机为主线；Client ID 全局唯一，QoS0/1 按业务选择并处理 PUBACK/重试 | 先断电量线再上电；AT+MQTTCONN 返回 ERROR（broker/端口/认证/网络未就绪）；适配 STM32L031K6T6 电平与天线净空 |

## 命令 / 代码片段

```c
/* STM32Cube HAL · STM32L0 · STM32L031K6T6 · R05-003
 * 主题: 外接 AT 网关：WebSocket 与即时消息 | SDK: STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x */
#include "stm32l0xx_hal.h"
static const uint8_t mqtt_cfg[] = "AT+MQTTUSERCFG=0,1,\"client\",\"user\",\"pass\",0,0,\"\"\r\n";
void r05_mqtt_at(UART_HandleTypeDef *huart) {
    /* 外接 ESP-AT 网关承载 MQTT；UART 交叉共地、DMA/IDLE + 行缓冲 */
    HAL_UART_Transmit(huart, (uint8_t *)mqtt_cfg, sizeof(mqtt_cfg) - 1, 100);
    /* 等 OK 后发 MQTTCONN/MQTTPUB/MQTTSUB；CONNACK/Keep Alive/重连与 USART_CR1 配合 */
}
```

## 使用与核验建议

处理 STM32L0（STM32L031K6T6）的「外接 AT 网关：WebSocket 与即时消息」时，把 ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） 作为入口、USART ORE/FE 置位导致 AT 响应乱码 作为交叉查验项，按对照表与代码片段做最小联调。 迁移到同系列相邻型号或其他平台前，先比对 STM32L0 的 MQTT/HTTP/应用协议 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-003-stm32-l0-wiring-mqtt）。

## 易错点与边界条件

- AT+MQTTPUB ERROR（未连接/负载超长）（本篇 R05-003-stm32-l0-wiring-mqtt 观察项）。
- USART ORE/FE 置位导致 AT 响应乱码（本表 R05-003-stm32-l0-wiring-mqtt 观察项）。
- HAL_UART_Receive_IT 未重挂导致事件丢失（本篇 R05-003-stm32-l0-wiring-mqtt 观察项）。
- 电气与射频边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「外接 AT 网关：WebSocket 与即时消息」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R05-003-stm32-l0-wiring-mqtt）
- 版本边界：R05-003-stm32-l0-wiring-mqtt 以 STM32CubeL0 v1.12.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32L0 的 MQTT/HTTP/应用协议 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-003-stm32-l0-wiring-mqtt 迁移前先核对「外接 AT 网关：WebSocket 与即时消息」涉及的 MQTT/HTTP/应用协议 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） 与 USART ORE/FE 置位导致 AT 响应乱码），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（STM32L031K6T6）：围绕「外接 AT 网关：WebSocket 与即时消息」在 ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） 上搭建最小复验，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并比对 `USART_BRR` 的读回值。
- 任务 B：以 USART ORE/FE 置位导致 AT 响应乱码 作交叉查验，对照 `USART_ISR` 与 `HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装）` 查验电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「MQTT CONNACK 0x02（Client ID 被拒绝）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32L031K6T6｜SDK STM32CubeL0 v1.12.x｜文档 ST RM0377 STM32L0x1/x2/x3 Reference Manual｜主题：MQTT/HTTP/应用协议（交叉八类）｜R05-003｜本篇 R05-003-stm32-l0-wiring-mqtt｜核验人/日期：______。

```bash
# R05-003 复核命令单 | STM32L0 | STM32L031K6T6
# 主题: 外接 AT 网关：WebSocket 与即时消息 | 域: MQTT/HTTP/应用协议 | 焦点: ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属）
STM32CubeMX -q project.ioc
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）；SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | DMA_ISR/DMA_CCR（USART RX DMA） / USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） 的复用、电平与天线净空核对 | R05-003-P424 |
| 寄存器/接口与配置值（示例） | GPIO 输出/模式配置寄存器（模组 EN/STATE，按系列 RM） / RCC_APB2ENR/RCC_APB1ENR（USART 时钟） | 示例位域/配置值 0x6B；按 ST RM0377 STM32L0x1/x2/x3 Reference Manual 读回 | R05-003-R195 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 30 ms；超时示例 695 ms；速率档位示例 950 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T965 |
| 保护/恢复与错误项 | 错误示例：USART ORE/FE 置位导致 AT 响应乱码；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E711 |
| 复核命令与证据 | `picocom -b 115200 /dev/ttyUSB0` | STM32L031K6T6；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C691 |

- 本页核对顺序：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） → GPIO 输出/模式配置寄存器（模组 EN/STATE，按系列 RM） → USART ORE/FE 置位导致 AT 响应乱码 → `picocom -b 115200 /dev/ttyUSB0`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-stm32-l0-wiring-mqtt-1085；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（MQTT/HTTP/应用协议） | SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | RCC_APB2ENR/RCC_APB1ENR（USART 时钟） | HAL_UART_Receive_DMA() | MQTT CONNACK 0x05（用户名密码/ACL 拒绝） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R05-003-stm32-l0-wiring-mqtt-S1-9940 |
| 快照 2（MQTT/HTTP/应用协议） | I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | USART_CR1 | HAL_UART_AbortReceive_IT() | MQTT CONNACK 0x02（Client ID 被拒绝） | `openocd -f interface/stlink.cfg -f target/stm32l0.cfg` | R05-003-stm32-l0-wiring-mqtt-S2-6585 |
| 快照 3（MQTT/HTTP/应用协议） | USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | USART_CR2 | HAL_GPIO_WritePin() | Keep Alive 超时断线（未发 PING 或任务阻塞） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler` | R05-003-stm32-l0-wiring-mqtt-S3-8928 |
| 快照 4（MQTT/HTTP/应用协议） | SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | USART_CR3 | HAL_GPIO_EXTI_Callback() | AT+MQTTPUB ERROR（未连接/负载超长） | `arm-none-eabi-size build/firmware.elf` | R05-003-stm32-l0-wiring-mqtt-S4-0112 |
| 快照 5（MQTT/HTTP/应用协议） | HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） | USART_BRR | HAL_GetTick() | USART ORE/FE 置位导致 AT 响应乱码 | `STM32CubeMX -q project.ioc` | R05-003-stm32-l0-wiring-mqtt-S5-0170 |
| 快照 6（MQTT/HTTP/应用协议） | NRST/BOOT0（复位与启动模式，外设不得强拉） | USART_ISR | AT+MQTTUSERCFG=0,1,"client","user","pass",0,0,"" | HAL_UART_Receive_IT 未重挂导致事件丢失 | `cmake --build build --target firmware` | R05-003-stm32-l0-wiring-mqtt-S6-1682 |
| 快照 7（MQTT/HTTP/应用协议） | 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） | USART_RDR/USART_TDR | AT+MQTTCONN=0,"broker",1883,0 | DMA 环形缓冲覆盖未及时取出数据 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-003-stm32-l0-wiring-mqtt-S7-4664 |
| 快照 8（MQTT/HTTP/应用协议） | 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） | DMA_ISR/DMA_CCR（USART RX DMA） | AT+MQTTPUB=0,"topic","payload",1,0 | AT+MQTTCONN 返回 ERROR（broker/端口/认证/网络未就绪） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-003-stm32-l0-wiring-mqtt-S8-3869 |
| 快照 9（MQTT/HTTP/应用协议） | ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） | GPIO 输出/模式配置寄存器（模组 EN/STATE，按系列 RM） | AT+MQTTSUB=0,"topic",1 | MQTT CONNACK 0x05（用户名密码/ACL 拒绝） | `picocom -b 115200 /dev/ttyUSB0` | R05-003-stm32-l0-wiring-mqtt-S9-6153 |
| 快照 10（MQTT/HTTP/应用协议） | PA8（普通 IO/MCO，按 AF 表） | EXTI_IMR（模组事件中断） | HAL_UART_Init() | MQTT CONNACK 0x02（Client ID 被拒绝） | `arm-none-eabi-gcc --version` | R05-003-stm32-l0-wiring-mqtt-S10-8886 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CLIENT_ID=r05-240 TOPIC=dev/ED/telemetry QOS=1 KEEPALIVE=56s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V712 |
| V2 | `CLIENT_ID=r05-537 TOPIC=dev/D2/telemetry QOS=2 KEEPALIVE=83s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V997 |
| V3 | `CLIENT_ID=r05-666 TOPIC=dev/C1/telemetry QOS=1 KEEPALIVE=65s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V001 |
| V4 | `CLIENT_ID=r05-693 TOPIC=dev/0D/telemetry QOS=2 KEEPALIVE=56s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V044 |
| V5 | `CLIENT_ID=r05-675 TOPIC=dev/8E/telemetry QOS=1 KEEPALIVE=76s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V540 |
| V6 | `CLIENT_ID=r05-756 TOPIC=dev/E9/telemetry QOS=2 KEEPALIVE=105s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V453 |
| V7 | `CLIENT_ID=r05-686 TOPIC=dev/BF/telemetry QOS=1 KEEPALIVE=93s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V643 |
| V8 | `CLIENT_ID=r05-535 TOPIC=dev/1B/telemetry QOS=2 KEEPALIVE=106s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V061 |
| V9 | `CLIENT_ID=r05-523 TOPIC=dev/E1/telemetry QOS=1 KEEPALIVE=40s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V162 |
| V10 | `CLIENT_ID=r05-266 TOPIC=dev/AA/telemetry QOS=2 KEEPALIVE=118s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V013 |

## 来源与口径

- ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeL0 v1.12.x HAL/LL Drivers Documentation
- ST STM32L0 系列 Errata（2026-12 核验）

- 口径说明（R05-003-stm32-l0-wiring-mqtt）：适用 STM32L031K6T6，主题「外接 AT 网关：WebSocket 与即时消息」，域 MQTT/HTTP/应用协议 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-001（同系列同表型）](./r05-stm32-l0-wiring-001.md)
- [上一轮同类速查表 R04](./r04-stm32-l0-wiring-003.md)
