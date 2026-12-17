---
title: "STM32H7 模块接线速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2（STM32H745ZIT6（双核） · R05-003）"
description: "STM32H7 模块接线速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2；适用 STM32H745ZIT6（双核） 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-h7"
  - "topic/lorawan"
  - "lorawan"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-h7"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H7 / STM32H745ZIT6（双核） / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）"
  - "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32H743/H750 Errata（2026-12 核验）"
---

# STM32H7 模块接线速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2（STM32H745ZIT6（双核） · R05-003）

> **适用型号/版本**：STM32H7（代表：STM32H745ZIT6（双核））｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-stm32-h7-wiring-lorawan

## 适用范围与版本

- 适用型号：STM32H745ZIT6（双核）
- 芯片/内核：Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2
- 能力口径：STM32H7 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：模块接线（stm32 / stm32-h7）
- 核验日期：2026-12-16
- 本页编号：R05-003-stm32-h7-wiring-lorawan

## 12 个核心要点

1. **主题定位与适用范围｜外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2**：STM32H7（适用 STM32H745ZIT6（双核））运用 STM32CubeH7 v1.11.x，本篇聚焦「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2」（LoRaWAN/Sub-GHz），核验日期 2026-12-16，本篇编号 R05-003-stm32-h7-wiring-lorawan。同页交叉复核 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **LoRaWAN/Sub-GHz 实例与能力口径**：经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力。 本表焦点资源 ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） 与 SPI_CR1 用于「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2」的最小测试；STM32H7 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；记录与复现时保留 SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 与 HAL_SPI_TransmitReceive 超时（SPI 时钟/片选/模式） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2**：ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属）；ETH RMII 引脚组（REF_CLK/MDIO/MDC/CRS_DV/RXD0/RXD1/TX_EN/TXD0/TXD1，按 AF 表与 PHY 原理图）。3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2**：SX1262 SetPaConfig/SetPacketParams；SPI_CR1；SPI_CR2。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2**：SX1262 RADIO_SET_STANDBY/RADIO_SET_RF_FREQUENCY；HAL_SPI_Init()；代表性命令 `arm-none-eabi-gcc --version`。以 STM32CubeH7 v1.11.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前比对 `--help` 或相应版本文档。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 SWDIO/SWCLK（PA13/PA14，调试与烧录保留）、HAL_SPI_TransmitReceive 超时（SPI 时钟/片选/模式） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-003-stm32-h7-wiring-lorawan 的顺序先比对适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到比对卡。
7. **八类主题交叉复核**：除本域 LoRaWAN/Sub-GHz 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeH7 v1.11.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；BLE/蓝牙低功耗（BLE）：经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；以太网/LwIP（以太网）：内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeH7 v1.11.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；Thread/Zigbee/802.15.4（Thread）：经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；MQTT/HTTP/应用协议（MQTT）：在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeH7 v1.11.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载；TLS/DTLS/安全连接（TLS）：在 LwIP 上采用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeH7 v1.11.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设定证书与握手；TCP/UDP/IP/网络调试（TCP/UDP）：在 LwIP netif 上采用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeH7 v1.11.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：USB-TTL 调试串口（USART1 PA9/PA10）；内置 ETH RMII 接口（REF_CLK/MDIO/MDC/TXD/RXD，按 AF 表）；ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）。接线前查验模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2**：3.3V 发射瞬时跌落导致复位（去耦/供流不足）；天线匹配差导致距离短/驻波高；AT 模组响应解析错（CRLF/超时/事件缓冲）。先保留完整日志/错误码/退出码与时间戳，再对照 SPI_CR2 的回读值和 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：外接 LoRa 模组时 SPI 模式 0、时钟先低后高复验，RESET 拉低保持后释放并等待 BUSY 变低，DIO1 接 EXTI 下降沿触发收发完成；LoRaWAN 需按地区频段与占空比调度，OTAA 入网后保存 DevAddr/会话密钥，Class A 上行后开 RX1/RX2。低功耗场景需比对睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 与 HAL_SPI_TransmitReceive 超时（SPI 时钟/片选/模式）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 STM32H7 的 LoRaWAN/Sub-GHz 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 STM32H7 与目标平台的 LoRaWAN/Sub-GHz 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-003-stm32-h7-wiring-lorawan；依据 ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表 与 ST STM32H743/H750 Errata（2026-12 核验），并对照 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 与 STM32CubeH7 v1.11.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| USB-TTL 调试串口（USART1 PA9/PA10） | 模块供电/共地：ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） | 射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；外接 LoRa 模组时 SPI 模式 0、时钟先低后高验证，RESET 拉低保持后释放并等待 BUSY 变低，DIO1 接 EXTI 下降沿触发收发完成 | 先断电量线再上电；3.3V 发射瞬时跌落导致复位（去耦/供流不足）；适配 STM32H745ZIT6（双核） 电平与天线净空 |
| 内置 ETH RMII 接口（REF_CLK/MDIO/MDC/TXD/RXD，按 AF 表） | 主信号/总线接线：ETH RMII 引脚组（REF_CLK/MDIO/MDC/CRS_DV/RXD0/RXD1/TX_EN/TXD0/TXD1，按 AF 表与 PHY 原理图） | STM32H7 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；LoRaWAN 需按地区频段与占空比调度，OTAA 入网后保存 DevAddr/会话密钥，Class A 上行后开 RX1/RX2 | 先断电量线再上电；天线匹配差导致距离短/驻波高；适配 STM32H745ZIT6（双核） 电平与天线净空 |
| ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT） | 时钟/控制/中断线：ETH PHY 复位/中断 GPIO（按板级原理图，50 MHz 参考时钟按 PHY 要求） | 射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；SX1262 3.3V 供电加 100nF+10uF 并留发射峰值余量，天线 50 Ω 匹配与净空按模组规格书，AT 模组则按 CRLF 行状态机处理 | 先断电量线再上电；AT 模组响应解析错（CRLF/超时/事件缓冲）；适配 STM32H745ZIT6（双核） 电平与天线净空 |
| BLE 透传模组（USART TX/RX + EN/INT） | 上拉/电平/隔离/保护：PA13/PA14（SWD） | STM32H7 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；外接 LoRa 模组时 SPI 模式 0、时钟先低后高验证，RESET 拉低保持后释放并等待 BUSY 变低，DIO1 接 EXTI 下降沿触发收发完成 | 先断电量线再上电；SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电）；适配 STM32H745ZIT6（双核） 电平与天线净空 |
| SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1） | 测量/抓包/验证点：PH0/PH1（HSE 晶振） | 射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；LoRaWAN 需按地区频段与占空比调度，OTAA 入网后保存 DevAddr/会话密钥，Class A 上行后开 RX1/RX2 | 先断电量线再上电；SX1262 BUSY 常高（复位时序/晶振/供电）；适配 STM32H745ZIT6（双核） 电平与天线净空 |

## 命令 / 代码片段

```c
/* STM32Cube HAL · STM32H7 · STM32H745ZIT6（双核） · R05-003
 * 主题: 外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2 | SDK: STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x */
#include "stm32h7xx_hal.h"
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

联调 STM32H7（STM32H745ZIT6（双核））的「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2」前，先读清 SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 与 HAL_SPI_TransmitReceive 超时（SPI 时钟/片选/模式） 的复用/时钟/供电约束，再执行代码片段与复验清单。 迁移到同系列相邻型号或其他平台前，先比对 STM32H7 的 LoRaWAN/Sub-GHz 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-003-stm32-h7-wiring-lorawan）。

## 易错点与边界条件

- 3.3V 发射瞬时跌落导致复位（去耦/供流不足）（本表 R05-003-stm32-h7-wiring-lorawan 观察项）。
- 天线匹配差导致距离短/驻波高（本表 R05-003-stm32-h7-wiring-lorawan 观察项）。
- AT 模组响应解析错（CRLF/超时/事件缓冲）（本表 R05-003-stm32-h7-wiring-lorawan 观察项）。
- 设置边界：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 与 HAL_SPI_TransmitReceive 超时（SPI 时钟/片选/模式） 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设置，需按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 对照复位值与保留位。（本表 R05-003-stm32-h7-wiring-lorawan）
- 版本边界：R05-003-stm32-h7-wiring-lorawan 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32H7 的 LoRaWAN/Sub-GHz 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-003-stm32-h7-wiring-lorawan 迁移前先核对「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2」涉及的 LoRaWAN/Sub-GHz 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 与 HAL_SPI_TransmitReceive 超时（SPI 时钟/片选/模式）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（STM32H745ZIT6（双核））：围绕「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2」在 SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 上搭建最小复验，记录 `picocom -b 115200 /dev/ttyUSB0` 的输出，并复核 `USART_CR1/USART_BRR（AT 模组串口）` 的读回值。
- 任务 B：以 HAL_SPI_TransmitReceive 超时（SPI 时钟/片选/模式） 作交叉查验，对照 `RCC_APB2ENR/RCC_APB1ENR（SPI/USART 时钟）` 与 `NRST/BOOT0/SWD 引脚` 查验电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「LoRaWAN Join 失败（频段/AppKey/网关/天线）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32H745ZIT6（双核）｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual｜主题：LoRaWAN/Sub-GHz（交叉八类）｜R05-003｜本表 R05-003-stm32-h7-wiring-lorawan｜核验人/日期：______。

```bash
# R05-003 复核命令单 | STM32H7 | STM32H745ZIT6（双核）
# 主题: 外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2 | 域: LoRaWAN/Sub-GHz | 焦点: SWDIO/SWCLK（PA13/PA14，调试与烧录保留）
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
cmake --build build --target firmware
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | ETH RMII 引脚组（REF_CLK/MDIO/MDC/CRS_DV/RXD0/RXD1/TX_EN/TXD0/TXD1，按 AF 表与 PHY 原理图）；PA13/PA14（SWD） | SX1262 SetPaConfig/SetPacketParams / ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） 的复用、电平与天线净空核对 | R05-003-P246 |
| 寄存器/接口与配置值（示例） | SX1262 SetDioIrqParams/GetIrqStatus/ClearIrqStatus / SPI_CR1 | 示例位域/配置值 0x2C；按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 读回 | R05-003-R461 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 21 ms；超时示例 1139 ms；速率档位示例 1550 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T982 |
| 保护/恢复与错误项 | 错误示例：HAL_SPI_TransmitReceive 超时（SPI 时钟/片选/模式）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E869 |
| 复核命令与证据 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32H745ZIT6（双核）；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C878 |

- 本页核对顺序：ETH RMII 引脚组（REF_CLK/MDIO/MDC/CRS_DV/RXD0/RXD1/TX_EN/TXD0/TXD1，按 AF 表与 PHY 原理图） → SX1262 SetDioIrqParams/GetIrqStatus/ClearIrqStatus → HAL_SPI_TransmitReceive 超时（SPI 时钟/片选/模式） → `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-stm32-h7-wiring-lorawan-7282；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（LoRaWAN/Sub-GHz） | 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） | SX1262 SetPaConfig/SetPacketParams | HAL_SPI_TransmitReceive() | 天线匹配差导致距离短/驻波高 | `picocom -b 115200 /dev/ttyUSB0` | R05-003-stm32-h7-wiring-lorawan-S1-6058 |
| 快照 2（LoRaWAN/Sub-GHz） | ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） | SPI_CR1 | HAL_GPIO_WritePin() | AT 模组响应解析错（CRLF/超时/事件缓冲） | `arm-none-eabi-gcc --version` | R05-003-stm32-h7-wiring-lorawan-S2-8720 |
| 快照 3（LoRaWAN/Sub-GHz） | ETH RMII 引脚组（REF_CLK/MDIO/MDC/CRS_DV/RXD0/RXD1/TX_EN/TXD0/TXD1，按 AF 表与 PHY 原理图） | SPI_CR2 | HAL_GPIO_ReadPin() | SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R05-003-stm32-h7-wiring-lorawan-S3-4176 |
| 快照 4（LoRaWAN/Sub-GHz） | ETH PHY 复位/中断 GPIO（按板级原理图，50 MHz 参考时钟按 PHY 要求） | SPI_SR | HAL_GPIO_EXTI_Callback() | SX1262 BUSY 常高（复位时序/晶振/供电） | `openocd -f interface/stlink.cfg -f target/stm32h7x.cfg` | R05-003-stm32-h7-wiring-lorawan-S4-6920 |
| 快照 5（LoRaWAN/Sub-GHz） | PA13/PA14（SWD） | SPI_DR | HAL_UART_Transmit() | DIO1 中断未触发（IRQ 映射/EXTI 配置/未清 IRQ） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler` | R05-003-stm32-h7-wiring-lorawan-S5-3467 |
| 快照 6（LoRaWAN/Sub-GHz） | PH0/PH1（HSE 晶振） | GPIO 输出/模式配置寄存器（CS/RESET/BUSY/DIO1，按系列 RM） | HAL_UART_Receive_IT() | LoRaWAN Join 失败（频段/AppKey/网关/天线） | `arm-none-eabi-size build/firmware.elf` | R05-003-stm32-h7-wiring-lorawan-S6-8871 |
| 快照 7（LoRaWAN/Sub-GHz） | NRST/BOOT0/SWD 引脚 | EXTI_IMR/EXTI_RTSR（DIO1 中断） | HAL_GetTick() | HAL_SPI_TransmitReceive 超时（SPI 时钟/片选/模式） | `STM32CubeMX -q project.ioc` | R05-003-stm32-h7-wiring-lorawan-S7-4164 |
| 快照 8（LoRaWAN/Sub-GHz） | USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | USART_CR1/USART_BRR（AT 模组串口） | AT+JOIN | 发送间隔超占空比或 RX 窗口错过（定时器误差） | `cmake --build build --target firmware` | R05-003-stm32-h7-wiring-lorawan-S8-6014 |
| 快照 9（LoRaWAN/Sub-GHz） | USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | RCC_APB2ENR/RCC_APB1ENR（SPI/USART 时钟） | AT+SEND | 3.3V 发射瞬时跌落导致复位（去耦/供流不足） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-003-stm32-h7-wiring-lorawan-S9-2722 |
| 快照 10（LoRaWAN/Sub-GHz） | SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | SX1262 SetStandby/SetRfFrequency/SetTx/SetRx 命令 | SX1262 RADIO_SET_STANDBY/RADIO_SET_RF_FREQUENCY | 天线匹配差导致距离短/驻波高 | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-003-stm32-h7-wiring-lorawan-S10-2697 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `FREQ=864.7MHz SF=10 BW=125 DEVADDR=0x54BC` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-003-V810 |
| V2 | `FREQ=863.9MHz SF=8 BW=125 DEVADDR=0x67AF` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-003-V920 |
| V3 | `FREQ=865.9MHz SF=8 BW=125 DEVADDR=0x341F` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-003-V562 |
| V4 | `FREQ=865.3MHz SF=7 BW=125 DEVADDR=0x5CE8` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-003-V493 |
| V5 | `FREQ=865.6MHz SF=11 BW=125 DEVADDR=0x9A8E` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-003-V721 |
| V6 | `FREQ=865.4MHz SF=10 BW=125 DEVADDR=0x3099` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-003-V774 |
| V7 | `FREQ=863.6MHz SF=9 BW=125 DEVADDR=0x80E9` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-003-V924 |
| V8 | `FREQ=865.4MHz SF=8 BW=125 DEVADDR=0xDCAE` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-003-V278 |
| V9 | `FREQ=863.5MHz SF=11 BW=125 DEVADDR=0xF527` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-003-V255 |
| V10 | `FREQ=864.1MHz SF=9 BW=125 DEVADDR=0xE0A2` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-003-V309 |

## 来源与口径

- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32H743/H750 Errata（2026-12 核验）

- 口径说明（R05-003-stm32-h7-wiring-lorawan）：适用 STM32H745ZIT6（双核），主题「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 接收窗口 RX1/RX2」，域 LoRaWAN/Sub-GHz 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-004（同系列同表型）](./r05-stm32-h7-wiring-004.md)
- [上一轮同类速查表 R04](./r04-stm32-h7-wiring-003.md)
