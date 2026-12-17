---
title: "跨平台错误码对照｜STM32G4 ↔ STM32L4/L4+ 移植/验证速查表：从 STM32G4 迁到 STM32L4/L4+——外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率（R05-008）"
description: "STM32G4 ↔ STM32L4/L4+ 移植/验证速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率；适用 STM32G4 ↔ STM32L4/L4+ 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-error"
  - "topic/lorawan"
  - "lorawan"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-error"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G4 ↔ STM32L4/L4+ / STM32G4 ↔ STM32L4/L4+ / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）"
---

# 跨平台错误码对照｜STM32G4 ↔ STM32L4/L4+ 移植/验证速查表：从 STM32G4 迁到 STM32L4/L4+——外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率（R05-008）

> **适用型号/版本**：STM32G4 ↔ STM32L4/L4+（代表：STM32G4 ↔ STM32L4/L4+）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-008 ｜ **本页**：R05-008-cross-error-porting-lorawan

## 适用范围与版本

- 适用型号：STM32G4 ↔ STM32L4/L4+
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP） / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM） / 128 KB–2 MB Flash，64 KB–640 KB SRAM；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率
- 能力口径A：STM32G4 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 能力口径B：STM32L4/L4+ 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：移植/验证（cross-platform / cross-error）
- 核验日期：2026-12-16
- 本页编号：R05-008-cross-error-porting-lorawan

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32G4 平台迁到 STM32L4/L4+ 平台**：本页比较 STM32G4 与 STM32L4/L4+ 在「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率」（LoRaWAN/Sub-GHz）上的实现差异，核验日期 2026-12-16，本篇编号 R05-008-cross-error-porting-lorawan；源 SDK 基线 STM32CubeG4 v1.6.x，目标 SDK 基线 STM32CubeL4 v1.18.x，源文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual，目标文档 ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：STM32G4：经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力。（STM32G4 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；STM32L4/L4+：经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力。（STM32L4/L4+ 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 SPI_CR2 与 SX1262 BUSY 常高（复位时序/晶振/供电） 分别来自源/目标，逐项核实后再动手改写。
3. **引脚/天线/电平/供电对照**：STM32G4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）；SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）。STM32L4/L4+：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）；SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）。STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；建立逐引脚映射表，比对 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：STM32G4：SX1262 SetDioIrqParams/GetIrqStatus/ClearIrqStatus；SX1262 SetPaConfig/SetPacketParams。STM32L4/L4+：SX1262 SetDioIrqParams/GetIrqStatus/ClearIrqStatus；SX1262 SetPaConfig/SetPacketParams。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：STM32G4：AT+SEND；SX1262 RADIO_SET_STANDBY/RADIO_SET_RF_FREQUENCY；命令 `echo verify`。STM32L4/L4+：AT+SEND；SX1262 RADIO_SET_STANDBY/RADIO_SET_RF_FREQUENCY；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档查验。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：STM32G4：外接 LoRa 模组时 SPI 模式 0、时钟先低后高测试，RESET 拉低保持后释放并等待 BUSY 变低，DIO1 接 EXTI 下降沿触发收发完成；STM32L4/L4+：外接 LoRa 模组时 SPI 模式 0、时钟先低后高测试，RESET 拉低保持后释放并等待 BUSY 变低，DIO1 接 EXTI 下降沿触发收发完成。对照表 5 行给出引脚/控制器/API/错误/测试维度，复核卡与示例向量带 R05-008-cross-error-porting-lorawan 定位码；先按 联调前复核 SPI_CR2 与 SX1262 BUSY 常高（复位时序/晶振/供电） 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉查验**：除本域 LoRaWAN/Sub-GHz 外，迁移还要查验 Wi-Fi/802.11（Wi-Fi）：STM32G4 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeG4 v1.6.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；STM32L4/L4+ 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeL4 v1.18.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；BLE/蓝牙低功耗（BLE）：STM32G4 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；STM32L4/L4+ 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；以太网/LwIP（以太网）：STM32G4 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeG4 v1.6.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；STM32L4/L4+ 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeL4 v1.18.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；Thread/Zigbee/802.15.4（Thread）：STM32G4 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；STM32L4/L4+ 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；MQTT/HTTP/应用协议（MQTT）：STM32G4 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeG4 v1.6.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本页以 AT 状态机为主线；STM32L4/L4+ 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeL4 v1.18.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本页以 AT 状态机为主线；TLS/DTLS/安全连接（TLS）：STM32G4 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设定），主控负责时间同步、证书槽位设定与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；STM32L4/L4+ 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设定），主控负责时间同步、证书槽位设定与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；TCP/UDP/IP/网络调试（TCP/UDP）：STM32G4 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeG4 v1.6.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连；STM32L4/L4+ 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeL4 v1.18.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：STM32G4：ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）；BLE 透传模组（USART TX/RX + EN/INT）。STM32L4/L4+：ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）；BLE 透传模组（USART TX/RX + EN/INT）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：STM32G4：天线匹配差导致距离短/驻波高；AT 模组响应解析错（CRLF/超时/事件缓冲）；SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电）。STM32L4/L4+：天线匹配差导致距离短/驻波高；AT 模组响应解析错（CRLF/超时/事件缓冲）；SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已复验最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：STM32G4：LoRaWAN 需按地区频段与占空比调度，OTAA 入网后保存 DevAddr/会话密钥，Class A 上行后开 RX1/RX2；STM32L4/L4+：LoRaWAN 需按地区频段与占空比调度，OTAA 入网后保存 DevAddr/会话密钥，Class A 上行后开 RX1/RX2。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 与目标 SDK 版本比对勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 STM32L4/L4+ 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 STM32G4 与 STM32L4/L4+ 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-008-cross-error-porting-lorawan；源侧 STM32G4 依据 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR） 与 ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 STM32L4/L4+ 依据 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR） 与 ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 对照维度 | STM32G4 做法/事实 | STM32L4/L4+ 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | STM32G4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | STM32L4/L4+：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | 按「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率」逐项改写并回归；先查 STM32G4 与 STM32L4/L4+ 的协议能力口径，再执行验证步骤（R05-008） |
| 控制器实例/寄存器/接口 | STM32G4：SX1262 SetDioIrqParams/GetIrqStatus/ClearIrqStatus | STM32L4/L4+：SX1262 SetDioIrqParams/GetIrqStatus/ClearIrqStatus | 按「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率」逐项改写并回归；先查 STM32G4 与 STM32L4/L4+ 的协议能力口径，再执行验证步骤（R05-008） |
| API/命令/工具链 | STM32G4：AT+SEND | STM32L4/L4+：AT+SEND | 按「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率」逐项改写并回归；先查 STM32G4 与 STM32L4/L4+ 的协议能力口径，再执行验证步骤（R05-008） |
| 错误码/重试/日志 | STM32G4：天线匹配差导致距离短/驻波高 | STM32L4/L4+：天线匹配差导致距离短/驻波高 | 按「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率」逐项改写并回归；先查 STM32G4 与 STM32L4/L4+ 的协议能力口径，再执行验证步骤（R05-008） |
| 固件/安全/验证与回归 | STM32G4：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | STM32L4/L4+：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | 按「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率」逐项改写并回归；先查 STM32G4 与 STM32L4/L4+ 的协议能力口径，再执行验证步骤（R05-008） |

## 命令 / 代码片段

### STM32G4 侧片段

```c
/* STM32Cube HAL · STM32G4 · STM32G4 · R05-008
 * 主题: 外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率 | SDK: STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x */
#include "stm32g4xx_hal.h"
static uint8_t sx_cmd[2] = {0x80, 0x00};
void r05_lora_spi(SPI_HandleTypeDef *hspi) {
    /* 外接 SX1262：SPI 模式 0，RESET/BUSY/DIO1 独立 GPIO；先验证状态/版本寄存器 */
    HAL_GPIO_WritePin(GPIOB, GPIO_PIN_6, GPIO_PIN_RESET);
    HAL_SPI_Transmit(hspi, sx_cmd, sizeof(sx_cmd), 100);
    HAL_GPIO_WritePin(GPIOB, GPIO_PIN_6, GPIO_PIN_SET);
    /* DIO1 接 EXTI 并清 IRQ；发射前确认 3.3V 峰值电流与 100nF+10uF（SPI_CR1） */
}
```

### STM32L4/L4+ 侧片段

```c
/* STM32Cube HAL · STM32L4/L4+ · STM32L4/L4+ · R05-008
 * 主题: 外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率 | SDK: STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x */
#include "stm32l4xx_hal.h"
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

处理 STM32G4 ↔ STM32L4/L4+（STM32G4 ↔ STM32L4/L4+）的「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率」时，把 STM32L4/L4+：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） 作为入口、STM32L4/L4+：HAL_GPIO_ReadPin() 作为交叉排查项，按对照表与代码片段做最小联调。 本篇给出从 STM32G4 平台迁到 STM32L4/L4+ 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-008-cross-error-porting-lorawan）。

## 易错点与边界条件

- STM32G4：LoRaWAN Join 失败（频段/AppKey/网关/天线）（本表 R05-008-cross-error-porting-lorawan 观察项）。
- STM32L4/L4+：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电）（本篇 R05-008-cross-error-porting-lorawan 观察项）。
- STM32L4/L4+：SX1262 BUSY 常高（复位时序/晶振/供电）（本篇 R05-008-cross-error-porting-lorawan 观察项）。
- 复现边界：R05-008 的结论以 STM32CubeG4 v1.6.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本篇 R05-008-cross-error-porting-lorawan）
- 版本边界：R05-008-cross-error-porting-lorawan 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32G4 平台迁到 STM32L4/L4+ 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 STM32G4 与 STM32L4/L4+ 的 LoRaWAN/Sub-GHz 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 STM32L4/L4+：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） 的目标接口与 stm32-g4→stm32-l4 差异（R05-008-cross-error-porting-lorawan）。
- 步骤 2（控制器/寄存器/接口）：把源侧 SX1262 SetDioIrqParams/GetIrqStatus/ClearIrqStatus 改写为目标侧 SX1262 SetDioIrqParams/GetIrqStatus/ClearIrqStatus，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-008-cross-error-porting-lorawan）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 AT+SEND 改写为目标侧 AT+SEND，重写连接/收发/重试/TLS 证书与 天线匹配差导致距离短/驻波高 的错误恢复（R05-008-cross-error-porting-lorawan）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-008-cross-error-porting-lorawan）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 STM32L4/L4+ 版本、实测数据与遗留差异（R05-008-cross-error-porting-lorawan）。

## R05 无线/网络实作任务单（R05-008）

- 任务 A（STM32G4 ↔ STM32L4/L4+）：围绕「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率」在 STM32L4/L4+：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） 上搭建最小测试，记录 `cmake --build build --target firmware` 的输出，并查验 `STM32L4/L4+：SPI_DR` 的读回值。
- 任务 B：以 STM32L4/L4+：HAL_GPIO_ReadPin() 作交叉核对，对照 `STM32L4/L4+：GPIO 输出/模式设定寄存器（CS/RESET/BUSY/DIO1，按系列 RM）` 与 `STM32G4：USART1 TX/RX（PA9/PA10，按 AF 表与封装比对；AT 模组交叉接线）` 核对电平、天线/射频与协议状态标志，记录 R05-008 实测数据与日志。
- 任务 C：构造「STM32G4：SX1262 BUSY 常高（复位时序/晶振/供电）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32G4 ↔ STM32L4/L4+｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：LoRaWAN/Sub-GHz（交叉八类）｜R05-008｜本篇 R05-008-cross-error-porting-lorawan｜核验人/日期：______。

```bash
# R05-008 复核命令单 | STM32G4 ↔ STM32L4/L4+ | STM32G4 ↔ STM32L4/L4+
# 主题: 外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率 | 域: LoRaWAN/Sub-GHz | 焦点: STM32L4/L4+：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）
arm-none-eabi-gcc --version
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
echo 'verify R05-008 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | STM32G4：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线）；STM32G4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | STM32G4：SPI_CR2 / STM32L4/L4+：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） 的复用、电平与天线净空核对 | R05-008-P743 |
| 寄存器/接口与配置值（示例） | STM32G4：SPI_SR / STM32G4：GPIO 输出/模式配置寄存器（CS/RESET/BUSY/DIO1，按系列 RM） | 示例位域/配置值 0x20；按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 读回 | R05-008-R815 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 60 ms；超时示例 936 ms；速率档位示例 1150 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-008-T888 |
| 保护/恢复与错误项 | 错误示例：STM32L4/L4+：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-008-E323 |
| 复核命令与证据 | `picocom -b 115200 /dev/ttyUSB0` | STM32G4 ↔ STM32L4/L4+；保留日志/抓包/波形/寄存器读回与版本 | R05-008-C952 |

- 本页核对顺序：STM32G4：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） → STM32G4：SPI_SR → STM32L4/L4+：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电） → `picocom -b 115200 /dev/ttyUSB0`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-008-cross-error-porting-lorawan-8047；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 STM32L4/L4+：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（LoRaWAN/Sub-GHz） | STM32G4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | STM32G4：GPIO 输出/模式配置寄存器（CS/RESET/BUSY/DIO1，按系列 RM） | STM32L4/L4+：HAL_SPI_TransmitReceive() | STM32G4：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电） | `cmake --build build --target firmware` | R05-008-cross-error-porting-lorawan-S1-5946 |
| 快照 2（LoRaWAN/Sub-GHz） | STM32G4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | STM32L4/L4+：SPI_CR1 | STM32L4/L4+：HAL_GPIO_WritePin() | STM32G4：SX1262 BUSY 常高（复位时序/晶振/供电） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-008-cross-error-porting-lorawan-S2-3537 |
| 快照 3（LoRaWAN/Sub-GHz） | STM32G4：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | STM32L4/L4+：SPI_CR2 | STM32L4/L4+：HAL_GPIO_ReadPin() | STM32G4：DIO1 中断未触发（IRQ 映射/EXTI 配置/未清 IRQ） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-008-cross-error-porting-lorawan-S3-4536 |
| 快照 4（LoRaWAN/Sub-GHz） | STM32G4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | STM32L4/L4+：SPI_SR | STM32L4/L4+：HAL_GPIO_EXTI_Callback() | STM32G4：LoRaWAN Join 失败（频段/AppKey/网关/天线） | `picocom -b 115200 /dev/ttyUSB0` | R05-008-cross-error-porting-lorawan-S4-4466 |
| 快照 5（LoRaWAN/Sub-GHz） | STM32L4/L4+：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | STM32L4/L4+：SPI_DR | STM32G4：HAL_SPI_Init() | STM32L4/L4+：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电） | `arm-none-eabi-gcc --version` | R05-008-cross-error-porting-lorawan-S5-4130 |
| 快照 6（LoRaWAN/Sub-GHz） | STM32L4/L4+：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | STM32L4/L4+：GPIO 输出/模式配置寄存器（CS/RESET/BUSY/DIO1，按系列 RM） | STM32G4：HAL_SPI_TransmitReceive() | STM32L4/L4+：SX1262 BUSY 常高（复位时序/晶振/供电） | `cmake --build build --target firmware` | R05-008-cross-error-porting-lorawan-S6-1662 |
| 快照 7（LoRaWAN/Sub-GHz） | STM32L4/L4+：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | STM32G4：SPI_CR1 | STM32G4：HAL_GPIO_WritePin() | STM32L4/L4+：DIO1 中断未触发（IRQ 映射/EXTI 配置/未清 IRQ） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-008-cross-error-porting-lorawan-S7-0099 |
| 快照 8（LoRaWAN/Sub-GHz） | STM32L4/L4+：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | STM32G4：SPI_CR2 | STM32G4：HAL_GPIO_ReadPin() | STM32L4/L4+：LoRaWAN Join 失败（频段/AppKey/网关/天线） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-008-cross-error-porting-lorawan-S8-3502 |
| 快照 9（LoRaWAN/Sub-GHz） | STM32L4/L4+：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | STM32G4：SPI_SR | STM32G4：HAL_GPIO_EXTI_Callback() | STM32G4：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电） | `picocom -b 115200 /dev/ttyUSB0` | R05-008-cross-error-porting-lorawan-S9-4967 |
| 快照 10（LoRaWAN/Sub-GHz） | STM32L4/L4+：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | STM32G4：SPI_DR | STM32L4/L4+：HAL_SPI_Init() | STM32G4：SX1262 BUSY 常高（复位时序/晶振/供电） | `arm-none-eabi-gcc --version` | R05-008-cross-error-porting-lorawan-S10-9024 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `FREQ=864.3MHz SF=10 BW=125 DEVADDR=0x4020` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-008-V407 |
| V2 | `FREQ=865.9MHz SF=9 BW=125 DEVADDR=0xCF82` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-008-V054 |
| V3 | `FREQ=865.7MHz SF=7 BW=125 DEVADDR=0x2CFE` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-008-V272 |
| V4 | `FREQ=863.5MHz SF=8 BW=125 DEVADDR=0x8F27` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-008-V683 |
| V5 | `FREQ=864.6MHz SF=7 BW=125 DEVADDR=0x82A6` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-008-V700 |
| V6 | `FREQ=865.8MHz SF=11 BW=125 DEVADDR=0x3A20` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-008-V049 |
| V7 | `FREQ=864.2MHz SF=11 BW=125 DEVADDR=0x270B` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-008-V341 |
| V8 | `FREQ=864.9MHz SF=7 BW=125 DEVADDR=0x1B59` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-008-V803 |
| V9 | `FREQ=865.3MHz SF=11 BW=125 DEVADDR=0xD7FE` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-008-V134 |
| V10 | `FREQ=865.3MHz SF=8 BW=125 DEVADDR=0xBD98` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-008-V308 |

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）

- 口径说明（R05-008-cross-error-porting-lorawan）：适用 STM32G4 ↔ STM32L4/L4+，主题「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 扩频因子 SF/带宽/编码率」，域 LoRaWAN/Sub-GHz 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-009（同系列同表型）](./r05-cross-error-porting-009.md)
- [上一轮同类速查表 R04](./r04-cross-error-porting-008.md)
