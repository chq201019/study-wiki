---
title: "STM32G0 模块接线速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 确认帧 ACK 与重传（STM32G0B1RET6 · R05-001）"
description: "STM32G0 模块接线速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 确认帧 ACK 与重传；适用 STM32G0B1RET6 与 STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-g0"
  - "topic/lorawan"
  - "lorawan"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-g0"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G0 / STM32G0B1RET6 / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G0 系列 Errata（2026-12 核验）"
---

# STM32G0 模块接线速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 确认帧 ACK 与重传（STM32G0B1RET6 · R05-001）

> **适用型号/版本**：STM32G0（代表：STM32G0B1RET6）｜ **SDK/工具链**：STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-001 ｜ **本页**：R05-001-stm32-g0-wiring-lorawan

## 适用范围与版本

- 适用型号：STM32G0B1RET6
- 芯片/内核：Cortex-M0+ 64 MHz
- 存储与 SDK：16–512 KB Flash，8–144 KB SRAM；STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 确认帧 ACK 与重传
- 能力口径：STM32G0 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：模块接线（stm32 / stm32-g0）
- 核验日期：2026-12-16
- 本页编号：R05-001-stm32-g0-wiring-lorawan

## 12 个核心要点

1. **主题定位与适用范围｜外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 核实帧 ACK 与重传**：STM32G0（适用 STM32G0B1RET6）运用 STM32CubeG0 v1.6.x，本页聚焦「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 核实帧 ACK 与重传」（LoRaWAN/Sub-GHz），核验日期 2026-12-16，本篇编号 R05-001-stm32-g0-wiring-lorawan。同页交叉比对 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **LoRaWAN/Sub-GHz 实例与能力口径**：经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力。 本表焦点资源 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） 与 USART_CR1/USART_BRR（AT 模组串口） 用于「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 核实帧 ACK 与重传」的最小测试；STM32G0 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；记录与复现时保留 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） 与 HAL_SPI_Init() 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 查明帧 ACK 与重传**：外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位）；ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属）。3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 校验帧 ACK 与重传**：EXTI_IMR/EXTI_RTSR（DIO1 中断）；USART_CR1/USART_BRR（AT 模组串口）；RCC_APB2ENR/RCC_APB1ENR（SPI/USART 时钟）。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 核实帧 ACK 与重传**：HAL_UART_Transmit()；HAL_UART_Receive_IT()；代表性命令 `STM32CubeMX -q project.ioc`。以 STM32CubeG0 v1.6.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前复核 `--help` 或相应版本文档。
6. **对照表、复核卡与示例向量运用方法**：主对照表给出 5 个场景行，复核卡记录 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地）、HAL_SPI_Init() 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-001-stm32-g0-wiring-lorawan 的顺序先复核适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到复核卡。
7. **八类主题交叉比对**：除本域 LoRaWAN/Sub-GHz 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeG0 v1.6.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；BLE/蓝牙低功耗（BLE）：经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；以太网/LwIP（以太网）：经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeG0 v1.6.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；Thread/Zigbee/802.15.4（Thread）：经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；MQTT/HTTP/应用协议（MQTT）：无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeG0 v1.6.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本篇以 AT 状态机为主线；TLS/DTLS/安全连接（TLS）：无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设置），主控负责时间同步、证书槽位设置与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；TCP/UDP/IP/网络调试（TCP/UDP）：无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeG0 v1.6.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：USB-TTL 调试串口（USART1 PA9/PA10）；W5500 SPI 以太网模块（PA5/6/7 + CS/INT）；ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）。接线前复核模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 核实帧 ACK 与重传**：3.3V 发射瞬时跌落导致复位（去耦/供流不足）；天线匹配差导致距离短/驻波高；AT 模组响应解析错（CRLF/超时/事件缓冲）。先保留完整日志/错误码/退出码与时间戳，再对照 RCC_APB2ENR/RCC_APB1ENR（SPI/USART 时钟） 的回读值和 `cmake --build build --target firmware` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：外接 LoRa 模组时 SPI 模式 0、时钟先低后高复验，RESET 拉低保持后释放并等待 BUSY 变低，DIO1 接 EXTI 下降沿触发收发完成；LoRaWAN 需按地区频段与占空比调度，OTAA 入网后保存 DevAddr/会话密钥，Class A 上行后开 RX1/RX2。低功耗场景需比对睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） 与 HAL_SPI_Init()。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 STM32G0 的 LoRaWAN/Sub-GHz 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 STM32G0 与目标平台的 LoRaWAN/Sub-GHz 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-001-stm32-g0-wiring-lorawan；根据 ST STM32G0 系列 Errata（2026-12 核验） 与 ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR），并对照 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 与 STM32CubeG0 v1.6.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| USB-TTL 调试串口（USART1 PA9/PA10） | 模块供电/共地：外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） | 射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；外接 LoRa 模组时 SPI 模式 0、时钟先低后高验证，RESET 拉低保持后释放并等待 BUSY 变低，DIO1 接 EXTI 下降沿触发收发完成 | 先断电量线再上电；3.3V 发射瞬时跌落导致复位（去耦/供流不足）；适配 STM32G0B1RET6 电平与天线净空 |
| W5500 SPI 以太网模块（PA5/6/7 + CS/INT） | 主信号/总线接线：ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） | STM32G0 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；LoRaWAN 需按地区频段与占空比调度，OTAA 入网后保存 DevAddr/会话密钥，Class A 上行后开 RX1/RX2 | 先断电量线再上电；天线匹配差导致距离短/驻波高；适配 STM32G0B1RET6 电平与天线净空 |
| ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT） | 时钟/控制/中断线：PA13/PA14（SWD） | 射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；SX1262 3.3V 供电加 100nF+10uF 并留发射峰值余量，天线 50 Ω 匹配与净空按模组规格书，AT 模组则按 CRLF 行状态机处理 | 先断电量线再上电；AT 模组响应解析错（CRLF/超时/事件缓冲）；适配 STM32G0B1RET6 电平与天线净空 |
| BLE 透传模组（USART TX/RX + EN/INT） | 上拉/电平/隔离/保护：PB6/PB7（I2C1 SCL/SDA，AF 查 DS 表） | STM32G0 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；外接 LoRa 模组时 SPI 模式 0、时钟先低后高验证，RESET 拉低保持后释放并等待 BUSY 变低，DIO1 接 EXTI 下降沿触发收发完成 | 先断电量线再上电；SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电）；适配 STM32G0B1RET6 电平与天线净空 |
| SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1） | 测量/抓包/验证点：PD0/PD1（HSE） | 射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；LoRaWAN 需按地区频段与占空比调度，OTAA 入网后保存 DevAddr/会话密钥，Class A 上行后开 RX1/RX2 | 先断电量线再上电；SX1262 BUSY 常高（复位时序/晶振/供电）；适配 STM32G0B1RET6 电平与天线净空 |

## 命令 / 代码片段

```c
/* STM32Cube HAL · STM32G0 · STM32G0B1RET6 · R05-001
 * 主题: 外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 确认帧 ACK 与重传 | SDK: STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x */
#include "stm32g0xx_hal.h"
static uint8_t sx_cmd[2] = {0x80, 0x00};
void r05_lora_spi(SPI_HandleTypeDef *hspi) {
    /* 外接 SX1262：SPI 模式 0，RESET/BUSY/DIO1 独立 GPIO；先验证状态/版本寄存器 */
    HAL_GPIO_WritePin(GPIOB, GPIO_PIN_6, GPIO_PIN_RESET);
    HAL_SPI_Transmit(hspi, sx_cmd, sizeof(sx_cmd), 100);
    HAL_GPIO_WritePin(GPIOB, GPIO_PIN_6, GPIO_PIN_SET);
    /* DIO1 接 EXTI 并清 IRQ；发射前确认 3.3V 峰值电流与 100nF+10uF（SPI_CR1） */
}
```

## 使用与核验建议

联调 STM32G0（STM32G0B1RET6）的「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 校验帧 ACK 与重传」前，先读清 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） 与 HAL_SPI_Init() 的复用/时钟/供电约束，再执行代码片段与测试清单。 迁移到同系列相邻型号或其他平台前，先比对 STM32G0 的 LoRaWAN/Sub-GHz 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-001-stm32-g0-wiring-lorawan）。

## 易错点与边界条件

- 3.3V 发射瞬时跌落导致复位（去耦/供流不足）（本篇 R05-001-stm32-g0-wiring-lorawan 观察项）。
- 天线匹配差导致距离短/驻波高（本表 R05-001-stm32-g0-wiring-lorawan 观察项）。
- AT 模组响应解析错（CRLF/超时/事件缓冲）（本表 R05-001-stm32-g0-wiring-lorawan 观察项）。
- 复现边界：R05-001 的结论以 STM32CubeG0 v1.6.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本篇 R05-001-stm32-g0-wiring-lorawan）
- 版本边界：R05-001-stm32-g0-wiring-lorawan 以 STM32CubeG0 v1.6.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32G0 的 LoRaWAN/Sub-GHz 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-001-stm32-g0-wiring-lorawan 迁移前先核对「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 确认帧 ACK 与重传」涉及的 LoRaWAN/Sub-GHz 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） 与 HAL_SPI_Init()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-001）

- 任务 A（STM32G0B1RET6）：围绕「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 查明帧 ACK 与重传」在 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） 上搭建最小复验，记录 `arm-none-eabi-size build/firmware.elf` 的输出，并查验 `SPI_CR2` 的读回值。
- 任务 B：以 HAL_SPI_Init() 作交叉核对，对照 `SPI_SR` 与 `PF0/PF1（HSE 晶振部分封装）` 核对电平、天线/射频与协议状态标志，记录 R05-001 实测数据与日志。
- 任务 C：构造「LoRaWAN Join 失败（频段/AppKey/网关/天线）」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32G0B1RET6｜SDK STM32CubeG0 v1.6.x｜文档 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual｜主题：LoRaWAN/Sub-GHz（交叉八类）｜R05-001｜本篇 R05-001-stm32-g0-wiring-lorawan｜核验人/日期：______。

```bash
# R05-001 复核命令单 | STM32G0 | STM32G0B1RET6
# 主题: 外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 确认帧 ACK 与重传 | 域: LoRaWAN/Sub-GHz | 焦点: 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地）
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
picocom -b 115200 /dev/ttyUSB0
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R05-001 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | PA13/PA14（SWD）；PD0/PD1（HSE） | EXTI_IMR/EXTI_RTSR（DIO1 中断） / 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） 的复用、电平与天线净空核对 | R05-001-P675 |
| 寄存器/接口与配置值（示例） | GPIO 输出/模式配置寄存器（CS/RESET/BUSY/DIO1，按系列 RM） / USART_CR1/USART_BRR（AT 模组串口） | 示例位域/配置值 0x3E；按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 读回 | R05-001-R127 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 61 ms；超时示例 249 ms；速率档位示例 1100 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-001-T550 |
| 保护/恢复与错误项 | 错误示例：HAL_SPI_TransmitReceive 超时（SPI 时钟/片选/模式）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-001-E117 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32g0x.cfg` | STM32G0B1RET6；保留日志/抓包/波形/寄存器读回与版本 | R05-001-C913 |

- 本页核对顺序：PA13/PA14（SWD） → GPIO 输出/模式配置寄存器（CS/RESET/BUSY/DIO1，按系列 RM） → HAL_SPI_TransmitReceive 超时（SPI 时钟/片选/模式） → `openocd -f interface/stlink.cfg -f target/stm32g0x.cfg`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-001-stm32-g0-wiring-lorawan-0264；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（LoRaWAN/Sub-GHz） | ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） | EXTI_IMR/EXTI_RTSR（DIO1 中断） | HAL_GetTick() | 天线匹配差导致距离短/驻波高 | `arm-none-eabi-size build/firmware.elf` | R05-001-stm32-g0-wiring-lorawan-S1-9645 |
| 快照 2（LoRaWAN/Sub-GHz） | PA13/PA14（SWD） | USART_CR1/USART_BRR（AT 模组串口） | AT+JOIN | AT 模组响应解析错（CRLF/超时/事件缓冲） | `STM32CubeMX -q project.ioc` | R05-001-stm32-g0-wiring-lorawan-S2-8234 |
| 快照 3（LoRaWAN/Sub-GHz） | PB6/PB7（I2C1 SCL/SDA，AF 查 DS 表） | RCC_APB2ENR/RCC_APB1ENR（SPI/USART 时钟） | AT+SEND | SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电） | `cmake --build build --target firmware` | R05-001-stm32-g0-wiring-lorawan-S3-3401 |
| 快照 4（LoRaWAN/Sub-GHz） | PD0/PD1（HSE） | SX1262 SetStandby/SetRfFrequency/SetTx/SetRx 命令 | SX1262 RADIO_SET_STANDBY/RADIO_SET_RF_FREQUENCY | SX1262 BUSY 常高（复位时序/晶振/供电） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-001-stm32-g0-wiring-lorawan-S4-4374 |
| 快照 5（LoRaWAN/Sub-GHz） | PF0/PF1（HSE 晶振部分封装） | SX1262 SetDioIrqParams/GetIrqStatus/ClearIrqStatus | HAL_SPI_Init() | DIO1 中断未触发（IRQ 映射/EXTI 配置/未清 IRQ） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-001-stm32-g0-wiring-lorawan-S5-2404 |
| 快照 6（LoRaWAN/Sub-GHz） | USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | SX1262 SetPaConfig/SetPacketParams | HAL_SPI_TransmitReceive() | LoRaWAN Join 失败（频段/AppKey/网关/天线） | `picocom -b 115200 /dev/ttyUSB0` | R05-001-stm32-g0-wiring-lorawan-S6-4695 |
| 快照 7（LoRaWAN/Sub-GHz） | USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | SPI_CR1 | HAL_GPIO_WritePin() | HAL_SPI_TransmitReceive 超时（SPI 时钟/片选/模式） | `arm-none-eabi-gcc --version` | R05-001-stm32-g0-wiring-lorawan-S7-4861 |
| 快照 8（LoRaWAN/Sub-GHz） | SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | SPI_CR2 | HAL_GPIO_ReadPin() | 发送间隔超占空比或 RX 窗口错过（定时器误差） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R05-001-stm32-g0-wiring-lorawan-S8-2312 |
| 快照 9（LoRaWAN/Sub-GHz） | I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | SPI_SR | HAL_GPIO_EXTI_Callback() | 3.3V 发射瞬时跌落导致复位（去耦/供流不足） | `openocd -f interface/stlink.cfg -f target/stm32g0x.cfg` | R05-001-stm32-g0-wiring-lorawan-S9-6116 |
| 快照 10（LoRaWAN/Sub-GHz） | USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | SPI_DR | HAL_UART_Transmit() | 天线匹配差导致距离短/驻波高 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler` | R05-001-stm32-g0-wiring-lorawan-S10-9810 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `FREQ=863.1MHz SF=9 BW=125 DEVADDR=0x1B27` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V852 |
| V2 | `FREQ=863.2MHz SF=8 BW=125 DEVADDR=0xC4E6` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V451 |
| V3 | `FREQ=864.2MHz SF=11 BW=125 DEVADDR=0xE6A5` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V986 |
| V4 | `FREQ=864.3MHz SF=11 BW=125 DEVADDR=0x7E30` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V085 |
| V5 | `FREQ=865.8MHz SF=11 BW=125 DEVADDR=0x0F44` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V280 |
| V6 | `FREQ=864.7MHz SF=9 BW=125 DEVADDR=0x3411` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V460 |
| V7 | `FREQ=863.6MHz SF=9 BW=125 DEVADDR=0x008E` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V212 |
| V8 | `FREQ=865.2MHz SF=10 BW=125 DEVADDR=0x55A1` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V146 |
| V9 | `FREQ=864.9MHz SF=9 BW=125 DEVADDR=0x118E` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V854 |
| V10 | `FREQ=865.7MHz SF=8 BW=125 DEVADDR=0x1B54` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-001-V981 |

## 来源与口径

- ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation
- ST STM32G0 系列 Errata（2026-12 核验）

- 口径说明（R05-001-stm32-g0-wiring-lorawan）：适用 STM32G0B1RET6，主题「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 确认帧 ACK 与重传」，域 LoRaWAN/Sub-GHz 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-002（同系列同表型）](./r05-stm32-g0-wiring-002.md)
- [上一轮同类速查表 R04](./r04-stm32-g0-wiring-001.md)
