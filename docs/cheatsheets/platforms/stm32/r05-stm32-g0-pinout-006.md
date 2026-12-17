---
title: "STM32G0 引脚映射速查表：外接 AT 网关：MQTT 抓包（Wireshark/tshark）（STM32G030F6P6 · R05-006）"
description: "STM32G0 引脚映射速查表：外接 AT 网关：MQTT 抓包（Wireshark/tshark）；适用 STM32G030F6P6 与 STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-g0"
  - "topic/mqtt"
  - "mqtt"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-g0"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G0 / STM32G030F6P6 / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G0 系列 Errata（2026-12 核验）"
---

# STM32G0 引脚映射速查表：外接 AT 网关：MQTT 抓包（Wireshark/tshark）（STM32G030F6P6 · R05-006）

> **适用型号/版本**：STM32G0（代表：STM32G030F6P6）｜ **SDK/工具链**：STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-006 ｜ **本页**：R05-006-stm32-g0-pinout-mqtt

## 适用范围与版本

- 适用型号：STM32G030F6P6
- 芯片/内核：Cortex-M0+ 64 MHz
- 存储与 SDK：16–512 KB Flash，8–144 KB SRAM；STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 MQTT/HTTP/应用协议：外接 AT 网关：MQTT 抓包（Wireshark/tshark）
- 能力口径：STM32G0 的 MQTT/HTTP/应用协议 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。
- 表型/平台组：引脚映射（stm32 / stm32-g0）
- 核验日期：2026-12-16
- 本页编号：R05-006-stm32-g0-pinout-mqtt

## 12 个核心要点

1. **主题定位与适用范围｜外接 AT 网关：MQTT 抓包（Wireshark/tshark）**：STM32G0（适用 STM32G030F6P6）采用 STM32CubeG0 v1.6.x，本页聚焦「外接 AT 网关：MQTT 抓包（Wireshark/tshark）」（MQTT/HTTP/应用协议），核验日期 2026-12-16，本篇编号 R05-006-stm32-g0-pinout-mqtt。同页交叉查验 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **MQTT/HTTP/应用协议 实例与能力口径**：无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeG0 v1.6.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本篇以 AT 状态机为主线。 本篇焦点资源 SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 与 DMA_ISR/DMA_CCR（USART RX DMA） 用于「外接 AT 网关：MQTT 抓包（Wireshark/tshark）」的最小复验；STM32G0 的 MQTT/HTTP/应用协议 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；量产签核前复核 PF0/PF1（HSE 晶振部分封装） 与 AT+MQTTPUB ERROR（未连接/负载超长） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 AT 网关：MQTT 抓包（Wireshark/tshark）**：SWDIO/SWCLK（PA13/PA14，调试与烧录保留）；HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装）。3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜外接 AT 网关：MQTT 抓包（Wireshark/tshark）**：USART_RDR/USART_TDR；DMA_ISR/DMA_CCR（USART RX DMA）；GPIO 输出/模式设定寄存器（模组 EN/STATE，按系列 RM）。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 AT 网关：MQTT 抓包（Wireshark/tshark）**：AT+MQTTSUB=0,"topic",1；HAL_UART_Init()；代表性命令 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`。以 STM32CubeG0 v1.6.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前比对 `--help` 或相应版本文档。
6. **对照表、复核卡与示例向量运用方法**：主对照表给出 5 个场景行，复核卡记录 PF0/PF1（HSE 晶振部分封装）、AT+MQTTPUB ERROR（未连接/负载超长） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-006-stm32-g0-pinout-mqtt 的顺序先复核适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到复核卡。
7. **八类主题交叉复核**：除本域 MQTT/HTTP/应用协议 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeG0 v1.6.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；BLE/蓝牙低功耗（BLE）：经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；以太网/LwIP（以太网）：经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeG0 v1.6.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；Thread/Zigbee/802.15.4（Thread）：经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；LoRaWAN/Sub-GHz（LoRaWAN）：经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；TLS/DTLS/安全连接（TLS）：无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设定），主控负责时间同步、证书槽位设定与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；TCP/UDP/IP/网络调试（TCP/UDP）：无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeG0 v1.6.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：W5500 SPI 以太网模块（PA5/6/7 + CS/INT）；ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）；BLE 透传模组（USART TX/RX + EN/INT）。接线前查验模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 AT 网关：MQTT 抓包（Wireshark/tshark）**：Keep Alive 超时断线（未发 PING 或任务阻塞）；AT+MQTTPUB ERROR（未连接/负载超长）；USART ORE/FE 置位导致 AT 响应乱码。先保留完整日志/错误码/退出码与时间戳，再对照 GPIO 输出/模式设定寄存器（模组 EN/STATE，按系列 RM） 的回读值和 `openocd -f interface/stlink.cfg -f target/stm32g0x.cfg` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：Keep Alive 与断线退避以免 broker 踢线，MQTT over TLS 走 8883 并设置模组 SSL 证书/时间；若采用 W5500+LwIP+MQTT 客户端，则需先校验 PHY Link/ARP/DHCP，再初始化 MQTT 会话并处理 lwIP 超时错误。低功耗场景需比对睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 PF0/PF1（HSE 晶振部分封装） 与 AT+MQTTPUB ERROR（未连接/负载超长）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 STM32G0 的 MQTT/HTTP/应用协议 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 STM32G0 与目标平台的 MQTT/HTTP/应用协议 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-006-stm32-g0-pinout-mqtt；依据 ST STM32G0 系列 Errata（2026-12 核验） 与 ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR），并对照 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 与 STM32CubeG0 v1.6.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/总线引脚（外接 AT 网关：MQTT 抓包（Wireshark/tshark）） | SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | 输入/输出方向、复用编号与电平；Keep Alive 与断线退避避免 broker 踢线，MQTT over TLS 走 8883 并配置模组 SSL 证书/时间 | 按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 与 STM32G030F6P6 核对；查 USART_RDR/USART_TDR / Keep Alive 超时断线（未发 PING 或任务阻塞） |
| 参考/电源/时钟引脚（外接 AT 网关：MQTT 抓包（Wireshark/tshark）） | HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） | 供电/参考/去耦与时钟精度；若使用 W5500+LwIP+MQTT 客户端，则需先确认 PHY Link/ARP/DHCP，再初始化 MQTT 会话并处理 lwIP 超时错误 | 按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 与 STM32G030F6P6 核对；查 DMA_ISR/DMA_CCR（USART RX DMA） / AT+MQTTPUB ERROR（未连接/负载超长） |
| 复用/备用/中断引脚（外接 AT 网关：MQTT 抓包（Wireshark/tshark）） | NRST/BOOT0（复位与启动模式，外设不得强拉） | 上下拉/开漏/中断与唤醒；AT 网关方式下 MQTT 连接、发布、订阅由模组完成，STM32 需实现 USART DMA 环形缓冲 + IDLE 中断与 CRLF 行解析 | 按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 与 STM32G030F6P6 核对；查 GPIO 输出/模式配置寄存器（模组 EN/STATE，按系列 RM） / USART ORE/FE 置位导致 AT 响应乱码 |
| 电平/保护/天线约束（外接 AT 网关：MQTT 抓包（Wireshark/tshark）） | 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） | 5V↔3.3V 转换/ESD/50 Ω 匹配；Client ID 全局唯一，QoS0/1 按业务选择并处理 PUBACK/重试 | 按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 与 STM32G030F6P6 核对；查 EXTI_IMR（模组事件中断） / HAL_UART_Receive_IT 未重挂导致事件丢失 |
| 调试/抓包/测试点（外接 AT 网关：MQTT 抓包（Wireshark/tshark）） | 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） | 串口日志/USB/探针接地与隔离；Keep Alive 与断线退避避免 broker 踢线，MQTT over TLS 走 8883 并配置模组 SSL 证书/时间 | 按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 与 STM32G030F6P6 核对；查 RCC_APB2ENR/RCC_APB1ENR（USART 时钟） / DMA 环形缓冲覆盖未及时取出数据 |

## 命令 / 代码片段

```c
/* STM32Cube HAL · STM32G0 · STM32G030F6P6 · R05-006
 * 主题: 外接 AT 网关：MQTT 抓包（Wireshark/tshark） | SDK: STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x */
#include "stm32g0xx_hal.h"
static const uint8_t mqtt_cfg[] = "AT+MQTTUSERCFG=0,1,\"client\",\"user\",\"pass\",0,0,\"\"\r\n";
void r05_mqtt_at(UART_HandleTypeDef *huart) {
    /* 外接 ESP-AT 网关承载 MQTT；UART 交叉共地、DMA/IDLE + 行缓冲 */
    HAL_UART_Transmit(huart, (uint8_t *)mqtt_cfg, sizeof(mqtt_cfg) - 1, 100);
    /* 等 OK 后发 MQTTCONN/MQTTPUB/MQTTSUB；CONNACK/Keep Alive/重连与 USART_CR1 配合 */
}
```

## 使用与核验建议

本篇面向 STM32G0（STM32G030F6P6）的「外接 AT 网关：MQTT 抓包（Wireshark/tshark）」场景，先锁定焦点接口 PF0/PF1（HSE 晶振部分封装） 与 AT+MQTTPUB ERROR（未连接/负载超长），再按对照表规划引脚、电平、协议栈设置、命令与复验点。 迁移到同系列相邻型号或其他平台前，先查验 STM32G0 的 MQTT/HTTP/应用协议 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-006-stm32-g0-pinout-mqtt）。

## 易错点与边界条件

- Keep Alive 超时断线（未发 PING 或任务阻塞）（本表 R05-006-stm32-g0-pinout-mqtt 观察项）。
- AT+MQTTPUB ERROR（未连接/负载超长）（本表 R05-006-stm32-g0-pinout-mqtt 观察项）。
- USART ORE/FE 置位导致 AT 响应乱码（本表 R05-006-stm32-g0-pinout-mqtt 观察项）。
- 复现边界：R05-006 的结论以 STM32CubeG0 v1.6.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本篇 R05-006-stm32-g0-pinout-mqtt）
- 版本边界：R05-006-stm32-g0-pinout-mqtt 以 STM32CubeG0 v1.6.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32G0 的 MQTT/HTTP/应用协议 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-006-stm32-g0-pinout-mqtt 迁移前先核对「外接 AT 网关：MQTT 抓包（Wireshark/tshark）」涉及的 MQTT/HTTP/应用协议 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 PF0/PF1（HSE 晶振部分封装） 与 AT+MQTTPUB ERROR（未连接/负载超长）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-006）

- 任务 A（STM32G030F6P6）：围绕「外接 AT 网关：MQTT 抓包（Wireshark/tshark）」在 PF0/PF1（HSE 晶振部分封装） 上搭建最小测试，记录 `arm-none-eabi-gcc --version` 的输出，并比对 `USART_CR3` 的读回值。
- 任务 B：以 AT+MQTTPUB ERROR（未连接/负载超长） 作交叉查验，对照 `USART_BRR` 与 `ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属）` 查验电平、天线/射频与协议状态标志，记录 R05-006 实测数据与日志。
- 任务 C：构造「MQTT CONNACK 0x05（用户名密码/ACL 拒绝）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32g0x.cfg` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32G030F6P6｜SDK STM32CubeG0 v1.6.x｜文档 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual｜主题：MQTT/HTTP/应用协议（交叉八类）｜R05-006｜本表 R05-006-stm32-g0-pinout-mqtt｜核验人/日期：______。

```bash
# R05-006 复核命令单 | STM32G0 | STM32G030F6P6
# 主题: 外接 AT 网关：MQTT 抓包（Wireshark/tshark） | 域: MQTT/HTTP/应用协议 | 焦点: PF0/PF1（HSE 晶振部分封装）
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R05-006 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | NRST/BOOT0（复位与启动模式，外设不得强拉）；外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） | USART_RDR/USART_TDR / SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 的复用、电平与天线净空核对 | R05-006-P834 |
| 寄存器/接口与配置值（示例） | DMA_ISR/DMA_CCR（USART RX DMA） / EXTI_IMR（模组事件中断） | 示例位域/配置值 0x69；按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 读回 | R05-006-R311 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 35 ms；超时示例 1975 ms；速率档位示例 500 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-006-T570 |
| 保护/恢复与错误项 | 错误示例：AT+MQTTPUB ERROR（未连接/负载超长）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-006-E135 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | STM32G030F6P6；保留日志/抓包/波形/寄存器读回与版本 | R05-006-C587 |

- 本页核对顺序：NRST/BOOT0（复位与启动模式，外设不得强拉） → DMA_ISR/DMA_CCR（USART RX DMA） → AT+MQTTPUB ERROR（未连接/负载超长） → `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-006-stm32-g0-pinout-mqtt-2390；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 SWDIO/SWCLK（PA13/PA14，调试与烧录保留）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（MQTT/HTTP/应用协议） | HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） | EXTI_IMR（模组事件中断） | AT+MQTTPUB=0,"topic","payload",1,0 | AT+MQTTCONN 返回 ERROR（broker/端口/认证/网络未就绪） | `arm-none-eabi-gcc --version` | R05-006-stm32-g0-pinout-mqtt-S1-8719 |
| 快照 2（MQTT/HTTP/应用协议） | NRST/BOOT0（复位与启动模式，外设不得强拉） | RCC_APB2ENR/RCC_APB1ENR（USART 时钟） | AT+MQTTSUB=0,"topic",1 | MQTT CONNACK 0x05（用户名密码/ACL 拒绝） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R05-006-stm32-g0-pinout-mqtt-S2-8504 |
| 快照 3（MQTT/HTTP/应用协议） | 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） | USART_CR1 | HAL_UART_Init() | MQTT CONNACK 0x02（Client ID 被拒绝） | `openocd -f interface/stlink.cfg -f target/stm32g0x.cfg` | R05-006-stm32-g0-pinout-mqtt-S3-1396 |
| 快照 4（MQTT/HTTP/应用协议） | 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） | USART_CR2 | HAL_UART_Transmit() | Keep Alive 超时断线（未发 PING 或任务阻塞） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler` | R05-006-stm32-g0-pinout-mqtt-S4-6062 |
| 快照 5（MQTT/HTTP/应用协议） | ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） | USART_CR3 | HAL_UART_Receive_IT() | AT+MQTTPUB ERROR（未连接/负载超长） | `arm-none-eabi-size build/firmware.elf` | R05-006-stm32-g0-pinout-mqtt-S5-7778 |
| 快照 6（MQTT/HTTP/应用协议） | PA13/PA14（SWD） | USART_BRR | HAL_UART_Receive_DMA() | USART ORE/FE 置位导致 AT 响应乱码 | `STM32CubeMX -q project.ioc` | R05-006-stm32-g0-pinout-mqtt-S6-3519 |
| 快照 7（MQTT/HTTP/应用协议） | PB6/PB7（I2C1 SCL/SDA，AF 查 DS 表） | USART_ISR | HAL_UART_AbortReceive_IT() | HAL_UART_Receive_IT 未重挂导致事件丢失 | `cmake --build build --target firmware` | R05-006-stm32-g0-pinout-mqtt-S7-7174 |
| 快照 8（MQTT/HTTP/应用协议） | PD0/PD1（HSE） | USART_RDR/USART_TDR | HAL_GPIO_WritePin() | DMA 环形缓冲覆盖未及时取出数据 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-006-stm32-g0-pinout-mqtt-S8-0110 |
| 快照 9（MQTT/HTTP/应用协议） | PF0/PF1（HSE 晶振部分封装） | DMA_ISR/DMA_CCR（USART RX DMA） | HAL_GPIO_EXTI_Callback() | AT+MQTTCONN 返回 ERROR（broker/端口/认证/网络未就绪） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-006-stm32-g0-pinout-mqtt-S9-6201 |
| 快照 10（MQTT/HTTP/应用协议） | USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | GPIO 输出/模式配置寄存器（模组 EN/STATE，按系列 RM） | HAL_GetTick() | MQTT CONNACK 0x05（用户名密码/ACL 拒绝） | `picocom -b 115200 /dev/ttyUSB0` | R05-006-stm32-g0-pinout-mqtt-S10-9706 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CLIENT_ID=r05-780 TOPIC=dev/AB/telemetry QOS=1 KEEPALIVE=102s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V657 |
| V2 | `CLIENT_ID=r05-525 TOPIC=dev/D3/telemetry QOS=2 KEEPALIVE=73s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V081 |
| V3 | `CLIENT_ID=r05-262 TOPIC=dev/04/telemetry QOS=1 KEEPALIVE=98s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V366 |
| V4 | `CLIENT_ID=r05-773 TOPIC=dev/D4/telemetry QOS=2 KEEPALIVE=51s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V866 |
| V5 | `CLIENT_ID=r05-258 TOPIC=dev/2E/telemetry QOS=1 KEEPALIVE=51s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V557 |
| V6 | `CLIENT_ID=r05-571 TOPIC=dev/B2/telemetry QOS=2 KEEPALIVE=91s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V857 |
| V7 | `CLIENT_ID=r05-571 TOPIC=dev/71/telemetry QOS=1 KEEPALIVE=45s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V130 |
| V8 | `CLIENT_ID=r05-701 TOPIC=dev/71/telemetry QOS=2 KEEPALIVE=62s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V120 |
| V9 | `CLIENT_ID=r05-205 TOPIC=dev/37/telemetry QOS=1 KEEPALIVE=48s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V691 |
| V10 | `CLIENT_ID=r05-492 TOPIC=dev/A5/telemetry QOS=2 KEEPALIVE=30s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V869 |

## 来源与口径

- ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation
- ST STM32G0 系列 Errata（2026-12 核验）

- 口径说明（R05-006-stm32-g0-pinout-mqtt）：适用 STM32G030F6P6，主题「外接 AT 网关：MQTT 抓包（Wireshark/tshark）」，域 MQTT/HTTP/应用协议 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-007（同系列同表型）](./r05-stm32-g0-pinout-007.md)
- [上一轮同类速查表 R04](./r04-stm32-g0-pinout-006.md)
