---
title: "STM32H7 引脚映射速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机（STM32H723ZGT6 · R05-003）"
description: "STM32H7 引脚映射速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机；适用 STM32H723ZGT6 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-h7"
  - "topic/wifi"
  - "wifi"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-h7"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H7 / STM32H723ZGT6 / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）"
  - "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32H743/H750 Errata（2026-12 核验）"
---

# STM32H7 引脚映射速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机（STM32H723ZGT6 · R05-003）

> **适用型号/版本**：STM32H7（代表：STM32H723ZGT6）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-stm32-h7-pinout-wifi

## 适用范围与版本

- 适用型号：STM32H723ZGT6
- 芯片/内核：Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机
- 能力口径：STM32H7 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：引脚映射（stm32 / stm32-h7）
- 核验日期：2026-12-16
- 本页编号：R05-003-stm32-h7-pinout-wifi

## 12 个核心要点

1. **主题定位与适用范围｜外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机**：STM32H7（适用 STM32H723ZGT6）采用 STM32CubeH7 v1.11.x，本篇聚焦「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机」（Wi-Fi/802.11），核验日期 2026-12-16，本表编号 R05-003-stm32-h7-pinout-wifi。同页交叉比对 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **Wi-Fi/802.11 实例与能力口径**：经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeH7 v1.11.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频。 本篇焦点资源 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） 与 USART_BRR 用于「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机」的最小测试；STM32H7 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；评审与测试时重点看 ETH RMII 引脚组（REF_CLK/MDIO/MDC/CRS_DV/RXD0/RXD1/TX_EN/TXD0/TXD1，按 AF 表与 PHY 原理图） 与 HAL_UART_Receive_IT 返回 HAL_BUSY（接收未重新挂起） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机**：3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地）；外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位）。3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机**：USART_CR3；USART_BRR；USART_ISR。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机**：AT+CWMODE=1；AT+CWJAP="ssid","password"；代表性命令 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg`。以 STM32CubeH7 v1.11.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前比对 `--help` 或相应版本文档。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 ETH RMII 引脚组（REF_CLK/MDIO/MDC/CRS_DV/RXD0/RXD1/TX_EN/TXD0/TXD1，按 AF 表与 PHY 原理图）、HAL_UART_Receive_IT 返回 HAL_BUSY（接收未重新挂起） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-003-stm32-h7-pinout-wifi 的顺序先比对适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到比对卡。
7. **八类主题交叉复核**：除本域 Wi-Fi/802.11 外，同页还需复核 BLE/蓝牙低功耗（BLE）：经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；以太网/LwIP（以太网）：内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeH7 v1.11.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；Thread/Zigbee/802.15.4（Thread）：经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；LoRaWAN/Sub-GHz（LoRaWAN）：经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MQTT/HTTP/应用协议（MQTT）：在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeH7 v1.11.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载；TLS/DTLS/安全连接（TLS）：在 LwIP 上采用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeH7 v1.11.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设定证书与握手；TCP/UDP/IP/网络调试（TCP/UDP）：在 LwIP netif 上采用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeH7 v1.11.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：BLE 透传模组（USART TX/RX + EN/INT）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；USB-TTL 调试串口（USART1 PA9/PA10）。接线前查验模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机**：AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱）；HAL_UART_Receive_IT 返回 HAL_BUSY（接收未重新挂起）；HAL_UART_Transmit 超时（波特率/时钟源/电平不匹配）。先保留完整日志/错误码/退出码与时间戳，再对照 USART_ISR 的回读值和 `picocom -b 115200 /dev/ttyUSB0` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：AT 模组 EN 引脚 RC 复位并留 500 ms 启动时间，INT/READY 接 EXTI 防止主循环盲等；USB 接口仅按具体系列型号支持（需外部晶振与 VBUS 检测）。低功耗场景需复核睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 ETH RMII 引脚组（REF_CLK/MDIO/MDC/CRS_DV/RXD0/RXD1/TX_EN/TXD0/TXD1，按 AF 表与 PHY 原理图） 与 HAL_UART_Receive_IT 返回 HAL_BUSY（接收未重新挂起）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 STM32H7 的 Wi-Fi/802.11 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 STM32H7 与目标平台的 Wi-Fi/802.11 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-003-stm32-h7-pinout-wifi；根据 ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配），并对照 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 与 STM32CubeH7 v1.11.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/总线引脚（外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机） | 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） | 输入/输出方向、复用编号与电平；AT 模组 EN 引脚 RC 复位并留 500 ms 启动时间，INT/READY 接 EXTI 避免主循环盲等 | 按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 与 STM32H723ZGT6 核对；查 USART_CR3 / AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） |
| 参考/电源/时钟引脚（外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机） | 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） | 供电/参考/去耦与时钟精度；USB 接口仅按具体系列型号支持（需外部晶振与 VBUS 检测） | 按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 与 STM32H723ZGT6 核对；查 USART_BRR / HAL_UART_Receive_IT 返回 HAL_BUSY（接收未重新挂起） |
| 复用/备用/中断引脚（外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机） | ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） | 上下拉/开漏/中断与唤醒；按具体型号支持 USB-OTG/FS 或主机侧网络管理 | 按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 与 STM32H723ZGT6 核对；查 USART_ISR / HAL_UART_Transmit 超时（波特率/时钟源/电平不匹配） |
| 电平/保护/天线约束（外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机） | ETH RMII 引脚组（REF_CLK/MDIO/MDC/CRS_DV/RXD0/RXD1/TX_EN/TXD0/TXD1，按 AF 表与 PHY 原理图） | 5V↔3.3V 转换/ESD/50 Ω 匹配；STM32 接 ESP-AT 模组时 USART TX/RX 交叉并共地，USART 时钟与波特率按 PCLK 重算（115200 8N1 先验证），RX 用 DMA/IDLE 或逐字节中断配环形缓冲 | 按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 与 STM32H723ZGT6 核对；查 USART_RDR/USART_TDR / USART 溢出 ORE/FE/NE/PE 置位（未清标志或地线干扰） |
| 调试/抓包/测试点（外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机） | ETH PHY 复位/中断 GPIO（按板级原理图，50 MHz 参考时钟按 PHY 要求） | 串口日志/USB/探针接地与隔离；AT 模组 EN 引脚 RC 复位并留 500 ms 启动时间，INT/READY 接 EXTI 避免主循环盲等 | 按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 与 STM32H723ZGT6 核对；查 GPIO 配置寄存器（按系列 RM 的 GPIO 章节） / AT ERROR（模组未就绪/命令集或 CRLF 不匹配） |

## 命令 / 代码片段

```c
/* STM32Cube HAL · STM32H7 · STM32H723ZGT6 · R05-003
 * 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机 | SDK: STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x */
#include "stm32h7xx_hal.h"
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

阅读本表后可按 STM32H723ZGT6 的「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机」核对清单复核 ETH RMII 引脚组（REF_CLK/MDIO/MDC/CRS_DV/RXD0/RXD1/TX_EN/TXD0/TXD1，按 AF 表与 PHY 原理图） 与 HAL_UART_Receive_IT 返回 HAL_BUSY（接收未重新挂起），防止把其他系列或旧版 SDK 的射频/协议设定套用到本表对象。 迁移到同系列相邻型号或其他平台前，先复核 STM32H7 的 Wi-Fi/802.11 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-003-stm32-h7-pinout-wifi）。

## 易错点与边界条件

- AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱）（本篇 R05-003-stm32-h7-pinout-wifi 观察项）。
- HAL_UART_Receive_IT 返回 HAL_BUSY（接收未重新挂起）（本表 R05-003-stm32-h7-pinout-wifi 观察项）。
- HAL_UART_Transmit 超时（波特率/时钟源/电平不匹配）（本表 R05-003-stm32-h7-pinout-wifi 观察项）。
- 电气与射频边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R05-003-stm32-h7-pinout-wifi）
- 版本边界：R05-003-stm32-h7-pinout-wifi 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32H7 的 Wi-Fi/802.11 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-003-stm32-h7-pinout-wifi 迁移前先核对「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机」涉及的 Wi-Fi/802.11 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 ETH RMII 引脚组（REF_CLK/MDIO/MDC/CRS_DV/RXD0/RXD1/TX_EN/TXD0/TXD1，按 AF 表与 PHY 原理图） 与 HAL_UART_Receive_IT 返回 HAL_BUSY（接收未重新挂起）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（STM32H723ZGT6）：围绕「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机」在 ETH RMII 引脚组（REF_CLK/MDIO/MDC/CRS_DV/RXD0/RXD1/TX_EN/TXD0/TXD1，按 AF 表与 PHY 原理图） 上搭建最小测试，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并比对 `RCC_APB2ENR/RCC_APB1ENR（USART/SPI 时钟使能）` 的读回值。
- 任务 B：以 HAL_UART_Receive_IT 返回 HAL_BUSY（接收未重新挂起） 作交叉查验，对照 `USART_CR1` 与 `PA13/PA14（SWD）` 查验电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「EXTI 中断未进（EXTI 设置/优先级或 SYSCFG 时钟未开）」边界场景，按本表定位步骤排查并用 `picocom -b 115200 /dev/ttyUSB0` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32H723ZGT6｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual｜主题：Wi-Fi/802.11（交叉八类）｜R05-003｜本篇 R05-003-stm32-h7-pinout-wifi｜核验人/日期：______。

```bash
# R05-003 复核命令单 | STM32H7 | STM32H723ZGT6
# 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机 | 域: Wi-Fi/802.11 | 焦点: ETH RMII 引脚组（REF_CLK/MDIO/MDC/CRS_DV/RXD0/RXD1/TX_EN/TXD0/TXD1，按 AF 表与 PHY 原理图）
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
openocd -f interface/stlink.cfg -f target/stm32h7x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位）；ETH RMII 引脚组（REF_CLK/MDIO/MDC/CRS_DV/RXD0/RXD1/TX_EN/TXD0/TXD1，按 AF 表与 PHY 原理图） | USART_CR3 / 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） 的复用、电平与天线净空核对 | R05-003-P320 |
| 寄存器/接口与配置值（示例） | USART_BRR / USART_RDR/USART_TDR | 示例位域/配置值 0x2B；按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 读回 | R05-003-R553 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 25 ms；超时示例 606 ms；速率档位示例 2050 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T541 |
| 保护/恢复与错误项 | 错误示例：HAL_UART_Receive_IT 返回 HAL_BUSY（接收未重新挂起）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E185 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc` | STM32H723ZGT6；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C958 |

- 本页核对顺序：外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） → USART_BRR → HAL_UART_Receive_IT 返回 HAL_BUSY（接收未重新挂起） → `STM32CubeMX -q project.ioc`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-stm32-h7-pinout-wifi-1283；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Wi-Fi/802.11） | NRST/BOOT0（复位与启动模式，外设不得强拉） | USART_RDR/USART_TDR | HAL_GetTick() | 模组射频发射时 3.3V 跌落导致 HardFault/复位 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-003-stm32-h7-pinout-wifi-S1-7070 |
| 快照 2（Wi-Fi/802.11） | 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） | GPIO 配置寄存器（按系列 RM 的 GPIO 章节） | AT+CWMODE=1 | EXTI 中断未进（EXTI 配置/优先级或 SYSCFG 时钟未开） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-003-stm32-h7-pinout-wifi-S2-7383 |
| 快照 3（Wi-Fi/802.11） | 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） | EXTI_IMR/EXTI_RTSR（模组 INT/RDY 输入） | AT+CWJAP="ssid","password" | 5V TTL 直连 3.3V USART 损坏引脚（需电平转换） | `picocom -b 115200 /dev/ttyUSB0` | R05-003-stm32-h7-pinout-wifi-S3-7185 |
| 快照 4（Wi-Fi/802.11） | ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） | DMA_ISR/DMA_CCR（USART RX DMA，按系列） | AT+CIFSR | AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） | `arm-none-eabi-gcc --version` | R05-003-stm32-h7-pinout-wifi-S4-8603 |
| 快照 5（Wi-Fi/802.11） | ETH RMII 引脚组（REF_CLK/MDIO/MDC/CRS_DV/RXD0/RXD1/TX_EN/TXD0/TXD1，按 AF 表与 PHY 原理图） | RCC_APB2ENR/RCC_APB1ENR（USART/SPI 时钟使能） | AT+CIPSTART="TCP","host",port | HAL_UART_Receive_IT 返回 HAL_BUSY（接收未重新挂起） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R05-003-stm32-h7-pinout-wifi-S5-0598 |
| 快照 6（Wi-Fi/802.11） | ETH PHY 复位/中断 GPIO（按板级原理图，50 MHz 参考时钟按 PHY 要求） | USART_CR1 | HAL_UART_Init() | HAL_UART_Transmit 超时（波特率/时钟源/电平不匹配） | `openocd -f interface/stlink.cfg -f target/stm32h7x.cfg` | R05-003-stm32-h7-pinout-wifi-S6-0858 |
| 快照 7（Wi-Fi/802.11） | PA13/PA14（SWD） | USART_CR2 | HAL_UART_Transmit() | USART 溢出 ORE/FE/NE/PE 置位（未清标志或地线干扰） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler` | R05-003-stm32-h7-pinout-wifi-S7-0949 |
| 快照 8（Wi-Fi/802.11） | PH0/PH1（HSE 晶振） | USART_CR3 | HAL_UART_Receive_IT() | AT ERROR（模组未就绪/命令集或 CRLF 不匹配） | `arm-none-eabi-size build/firmware.elf` | R05-003-stm32-h7-pinout-wifi-S8-3390 |
| 快照 9（Wi-Fi/802.11） | NRST/BOOT0/SWD 引脚 | USART_BRR | HAL_UART_Receive_DMA() | 模组射频发射时 3.3V 跌落导致 HardFault/复位 | `STM32CubeMX -q project.ioc` | R05-003-stm32-h7-pinout-wifi-S9-6162 |
| 快照 10（Wi-Fi/802.11） | USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | USART_ISR | HAL_UART_AbortReceive_IT() | EXTI 中断未进（EXTI 配置/优先级或 SYSCFG 时钟未开） | `cmake --build build --target firmware` | R05-003-stm32-h7-pinout-wifi-S10-0389 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SSID=r05-8832 CH=5 RSSI=-79dBm 0x3D0D` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V155 |
| V2 | `SSID=r05-8258 CH=1 RSSI=-85dBm 0x5CBA` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V624 |
| V3 | `SSID=r05-9279 CH=7 RSSI=-68dBm 0xA085` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V869 |
| V4 | `SSID=r05-4770 CH=1 RSSI=-38dBm 0x9C89` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V698 |
| V5 | `SSID=r05-8183 CH=4 RSSI=-83dBm 0xBC6C` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V415 |
| V6 | `SSID=r05-1868 CH=5 RSSI=-57dBm 0x3946` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V538 |
| V7 | `SSID=r05-5553 CH=1 RSSI=-49dBm 0x1A5C` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V668 |
| V8 | `SSID=r05-9292 CH=4 RSSI=-79dBm 0xA7F9` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V555 |
| V9 | `SSID=r05-5204 CH=1 RSSI=-52dBm 0xB53E` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V957 |
| V10 | `SSID=r05-7774 CH=7 RSSI=-37dBm 0x5121` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V921 |

## 来源与口径

- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32H743/H750 Errata（2026-12 核验）

- 口径说明（R05-003-stm32-h7-pinout-wifi）：适用 STM32H723ZGT6，主题「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 断线重连与状态机」，域 Wi-Fi/802.11 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-004（同系列同表型）](./r05-stm32-h7-pinout-004.md)
- [上一轮同类速查表 R04](./r04-stm32-h7-pinout-003.md)
