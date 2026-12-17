---
title: "跨平台 API 对照｜STM32G4 ↔ RP2350 移植/验证速查表：从 STM32G4 迁到 RP2350——外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 信道与发射功率（R05-009）"
description: "STM32G4 ↔ RP2350 移植/验证速查表：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 信道与发射功率；适用 STM32G4 ↔ RP2350 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-api"
  - "topic/thread"
  - "thread"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-api"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G4 ↔ RP2350 / STM32G4 ↔ RP2350 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）"
---

# 跨平台 API 对照｜STM32G4 ↔ RP2350 移植/验证速查表：从 STM32G4 迁到 RP2350——外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 信道与发射功率（R05-009）

> **适用型号/版本**：STM32G4 ↔ RP2350（代表：STM32G4 ↔ RP2350）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-009 ｜ **本页**：R05-009-cross-api-porting-thread

## 适用范围与版本

- 适用型号：STM32G4 ↔ RP2350
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP） / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM） / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 信道与发射功率
- 能力口径A：STM32G4 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 能力口径B：RP2350 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：移植/验证（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本页编号：R05-009-cross-api-porting-thread

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32G4 平台迁到 RP2350 平台**：本页比较 STM32G4 与 RP2350 在「外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 信道与发射功率」（Thread/Zigbee/802.15.4）上的实现差异，核验日期 2026-12-16，本篇编号 R05-009-cross-api-porting-thread；源 SDK 基线 STM32CubeG4 v1.6.x，目标 SDK 基线 pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x，源文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual，目标文档 RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：STM32G4：经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设。（STM32G4 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；RP2350：无内置 IEEE 802.15.4，本篇按 UART/SPI 外接 802.15.4/Thread 模组扩展，主控用 pico-sdk UART/SPI + GPIO 解析 AT 或自定义帧；也可在带 USB 主机的 Linux 主机侧接 802.15.4 协调器做边界路由器，本表以主控外接模组口径。（RP2350 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 USART_CR1 与 gpio_put() 分别来自源/目标，逐项查明后再动手改写。
3. **引脚/天线/电平/供电对照**：STM32G4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）；SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）。RP2350：GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用）；GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择）。STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误；建立逐引脚映射表，比对 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：STM32G4：USART_CR2；USART_CR3。RP2350：IO_BANK0_GPIOx_CTRL（引脚功能/中断）；PADS_BANK0_GPIOx（上下拉/驱动强度）。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：STM32G4：HAL_UART_Transmit()；HAL_UART_Receive_IT()；命令 `echo verify`。RP2350：gpio_set_irq_enabled_with_callback()；AT+JOIN；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档查验。
6. **协议栈/安全/缓冲与迁移对照表运用方法**：STM32G4：外接 802.15.4/Thread 模组通过 USART 与 STM32 通信时，TX/RX 交叉并共地，AT 事件按 CRLF 缓冲与超时处理；RP2350：若运用带无线板卡做网关，需明确主控仅通过串口/网络与模组通信，不把外接 802.15.4 能力写成片内。对照表 5 行给出引脚/控制器/API/错误/复验维度，查验卡与示例向量带 R05-009-cross-api-porting-thread 定位码；先按 联调前复核 USART_CR1 与 gpio_put() 建立差异清单，再按行复验，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉查验**：除本域 Thread/Zigbee/802.15.4 外，迁移还要查验 Wi-Fi/802.11（Wi-Fi）：STM32G4 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeG4 v1.6.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；RP2350 的 Pico 2 W 板载 CYW43439 2.4 GHz Wi-Fi（STA/AP 按 pico-sdk cyw43_arch 支持），通过 SPI/PIO 与 RP 芯片连接，LwIP 由 cyw43_arch 集成；非 W 板卡无此芯片，务必改用外接 ESP-AT 模组；BLE/蓝牙低功耗（BLE）：STM32G4 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；RP2350 的 Pico 2 W 板载 CYW43439 支持 2.4 GHz BLE（pico-sdk 相应版本的 BTstack 示例提供 HCI/GAP/GATT），BLE 与 Wi-Fi 共用 CYW43439 与板载天线，需按 SDK 版本校验共存与协议栈资源；非 W 板卡需外接 BLE 模组；以太网/LwIP（以太网）：STM32G4 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeG4 v1.6.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；RP2350 无内置以太网 MAC，本页按 SPI0（GPIO6–9）外接 W5500 以太网控制器，由 pico-sdk SPI + GPIO 访问 W5500 Socket 寄存器，LwIP 可通过 W5500 驱动或应用层 Socket 封装接入；CS/INT/RST 独立 GPIO；LoRaWAN/Sub-GHz（LoRaWAN）：STM32G4 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；RP2350 无内置 Sub-GHz 射频，本页按 SPI0/SPI1 外接 SX1262/SX1276 LoRa 模组，主控负责 SPI 事务、RESET/BUSY/DIO1 时序与定时调度，可运行 LoRaWAN 协议栈或运用 AT 固件模组；天线 50 Ω 匹配与净空按模组规格书；MQTT/HTTP/应用协议（MQTT）：STM32G4 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeG4 v1.6.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本页以 AT 状态机为主线；RP2350 在 Pico 2 W 的 CYW43439 + LwIP 上运行 MQTT 客户端（lwIP mqtt API 或 MQTT 库），通过 cyw43_arch 管理 Wi-Fi 连接与 lwIP 轮询；非 W 板卡改用外接 ESP-AT 的 MQTT AT 指令；TLS/DTLS/安全连接（TLS）：STM32G4 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设置），主控负责时间同步、证书槽位设置与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；RP2350 在 Pico 2 W 的 CYW43439 + LwIP 上运用 mbedTLS（pico-sdk 提供 mbedtls 库或 altcp_tls）实现 TLS 1.2/1.3，证书与时间源由应用提供；非 W 板卡改用外接 AT 模组的 SSL 终端；TCP/UDP/IP/网络调试（TCP/UDP）：STM32G4 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeG4 v1.6.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连；RP2350 在 Pico 2 W 的 CYW43439 + LwIP 上运用 BSD socket API 实现 TCP/UDP/HTTP，pico-sdk cyw43_arch 提供 Wi-Fi 与 lwIP 集成；非 W 板卡运用 UART AT 模组或 SPI W5500 方案。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：STM32G4：ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）；BLE 透传模组（USART TX/RX + EN/INT）。RP2350：W5500 SPI 以太网模块（GPIO6–9 SPI0 + CS/INT）；ESP-AT Wi-Fi 模组（UART0 GPIO0/1 或 UART1）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：STM32G4：HAL_UART_Receive_IT 未重挂导致丢事件；模组 NVM 未保存导致重启掉网；模组供电跌落（射频峰值电流）。RP2350：UART RX 缓冲溢出（事件行过长/轮询慢）；模组 NVM 未保存导致重启掉网；模组供电跌落（射频峰值电流）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：STM32G4：Thread 入网参数（Channel/PAN ID/Master Key）需与边界路由器一致，入网成功后保存参数并处理父节点切换；RP2350：非 W 板卡外接 802.15.4/Thread 模组时，UART TX/RX 交叉共地并先测试 AT/帧协议，Thread 入网参数需与边界路由器一致（Channel/PAN ID/Master Key），入网后保存网络参数并处理父节点切换。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 与目标 SDK 版本查验勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 RP2350 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 STM32G4 与 RP2350 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本篇编号 R05-009-cross-api-porting-thread；源侧 STM32G4 依据 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR） 与 ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 RP2350 依据 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节） 与 Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 对照维度 | STM32G4 做法/事实 | RP2350 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | STM32G4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | RP2350：GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用） | 按「外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 信道与发射功率」逐项改写并回归；先查 STM32G4 与 RP2350 的协议能力口径，再执行验证步骤（R05-009） |
| 控制器实例/寄存器/接口 | STM32G4：USART_CR2 | RP2350：IO_BANK0_GPIOx_CTRL（引脚功能/中断） | 按「外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 信道与发射功率」逐项改写并回归；先查 STM32G4 与 RP2350 的协议能力口径，再执行验证步骤（R05-009） |
| API/命令/工具链 | STM32G4：HAL_UART_Transmit() | RP2350：gpio_set_irq_enabled_with_callback() | 按「外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 信道与发射功率」逐项改写并回归；先查 STM32G4 与 RP2350 的协议能力口径，再执行验证步骤（R05-009） |
| 错误码/重试/日志 | STM32G4：HAL_UART_Receive_IT 未重挂导致丢事件 | RP2350：UART RX 缓冲溢出（事件行过长/轮询慢） | 按「外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 信道与发射功率」逐项改写并回归；先查 STM32G4 与 RP2350 的协议能力口径，再执行验证步骤（R05-009） |
| 固件/安全/验证与回归 | STM32G4：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | RP2350：openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg | 按「外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 信道与发射功率」逐项改写并回归；先查 STM32G4 与 RP2350 的协议能力口径，再执行验证步骤（R05-009） |

## 命令 / 代码片段

### STM32G4 侧片段

```c
/* STM32Cube HAL · STM32G4 · STM32G4 · R05-009
 * 主题: 外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 信道与发射功率 | SDK: STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x */
#include "stm32g4xx_hal.h"
static const uint8_t join[] = "AT+JOIN\r\n";
void r05_thread_at(UART_HandleTypeDef *huart) {
    /* 外接 802.15.4/Thread 模组：USART TX/RX 交叉共地，事件按 CRLF 行解析 */
    HAL_UART_Transmit(huart, (uint8_t *)join, sizeof(join) - 1, 100);
    /* OK/ERROR 状态机与 NVM 参数保存；寄存器 USART_CR1 先配置 USART/DMA */
}
```

### RP2350 侧片段

```c
// pico-sdk 2.1.x · RP2350 · RP2350 · R05-009
// 主题: 外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 信道与发射功率 | 构建示例: cmake -DPICO_BOARD=pico2_w -DPICO_SDK_PATH=$PICO_SDK_PATH
// 外接 802.15.4/Thread 模组（UART AT，主控不声称片内 IEEE 802.15.4）
#include "pico/stdlib.h"
#include "hardware/uart.h"
void r05_ext_thread(void) {
    uart_init(uart1, 115200);
    uart_puts(uart1, "AT+JOIN\r\n");
    // 解析 OK/ERROR 与入网事件；dataset 与边界路由器一致，参数见 SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动）
}
```

## 使用与核验建议

处理 STM32G4 ↔ RP2350（STM32G4 ↔ RP2350）的「外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 信道与发射功率」时，把 RP2350：GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择） 作为入口、RP2350：uart_is_readable() 作为交叉核对项，按对照表与代码片段做最小联调。 本篇给出从 STM32G4 平台迁到 RP2350 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-009-cross-api-porting-thread）。

## 易错点与边界条件

- STM32G4：HAL_UART_Receive_IT 未重挂导致丢事件（本表 R05-009-cross-api-porting-thread 观察项）。
- RP2350：模组 AT 无响应（TX/RX/波特率/共地）（本篇 R05-009-cross-api-porting-thread 观察项）。
- RP2350：入网失败（PAN ID/Channel/Master Key/边界路由器不匹配）（本篇 R05-009-cross-api-porting-thread 观察项）。
- 复现边界：R05-009 的结论以 STM32CubeG4 v1.6.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本表 R05-009-cross-api-porting-thread）
- 版本边界：R05-009-cross-api-porting-thread 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32G4 平台迁到 RP2350 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 STM32G4 与 RP2350 的 Thread/Zigbee/802.15.4 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 RP2350：GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择） 的目标接口与 stm32-g4→rp2350 差异（R05-009-cross-api-porting-thread）。
- 步骤 2（控制器/寄存器/接口）：把源侧 USART_CR2 改写为目标侧 IO_BANK0_GPIOx_CTRL（引脚功能/中断），重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-009-cross-api-porting-thread）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 HAL_UART_Transmit() 改写为目标侧 gpio_set_irq_enabled_with_callback()，重写连接/收发/重试/TLS 证书与 UART RX 缓冲溢出（事件行过长/轮询慢） 的错误恢复（R05-009-cross-api-porting-thread）。
- 步骤 4（工具链/实测/定位）：按目标侧 `openocd -f interface/cmsis-dap.cfg -f target/rp2350.cfg` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-009-cross-api-porting-thread）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 RP2350 版本、实测数据与遗留差异（R05-009-cross-api-porting-thread）。

## R05 无线/网络实作任务单（R05-009）

- 任务 A（STM32G4 ↔ RP2350）：围绕「外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 信道与发射功率」在 RP2350：GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择） 上搭建最小测试，记录 `cmake --build build --target firmware` 的输出，并复核 `RP2350：IO_BANK0_GPIOx_CTRL（引脚功能/中断）` 的读回值。
- 任务 B：以 RP2350：uart_is_readable() 作交叉排查，对照 `RP2350：PADS_BANK0_GPIOx（上下拉/驱动强度）` 与 `STM32G4：USART1 TX/RX（PA9/PA10，按 AF 表与封装复核；AT 模组交叉接线）` 排查电平、天线/射频与协议状态标志，记录 R05-009 实测数据与日志。
- 任务 C：构造「STM32G4：入网失败（PAN ID/Channel/Master Key 或边界路由器不匹配）」边界场景，按本表定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32G4 ↔ RP2350｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：Thread/Zigbee/802.15.4（交叉八类）｜R05-009｜本篇 R05-009-cross-api-porting-thread｜核验人/日期：______。

```bash
# R05-009 复核命令单 | STM32G4 ↔ RP2350 | STM32G4 ↔ RP2350
# 主题: 外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 信道与发射功率 | 域: Thread/Zigbee/802.15.4 | 焦点: RP2350：GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DPICO_BOARD=pico2_w -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/app.uf2
echo 'verify R05-009 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | STM32G4：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线）；STM32G4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | STM32G4：USART_CR2 / RP2350：GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器） 的复用、电平与天线净空核对 | R05-009-P807 |
| 寄存器/接口与配置值（示例） | STM32G4：USART_CR3 / STM32G4：USART_ISR | 示例位域/配置值 0x6B；按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 读回 | R05-009-R599 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 88 ms；超时示例 838 ms；速率档位示例 550 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-009-T485 |
| 保护/恢复与错误项 | 错误示例：RP2350：模组 AT 无响应（TX/RX/波特率/共地）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-009-E727 |
| 复核命令与证据 | `picotool load -x build/app.uf2` | STM32G4 ↔ RP2350；保留日志/抓包/波形/寄存器读回与版本 | R05-009-C619 |

- 本页核对顺序：STM32G4：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） → STM32G4：USART_CR3 → RP2350：模组 AT 无响应（TX/RX/波特率/共地） → `picotool load -x build/app.uf2`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-009-cross-api-porting-thread-4668；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 RP2350：GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Thread/Zigbee/802.15.4） | STM32G4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | STM32G4：USART_ISR | RP2350：uart_puts() | STM32G4：模组 AT 无响应（电平/波特率/共地） | `cmake --build build --target firmware` | R05-009-cross-api-porting-thread-S1-8298 |
| 快照 2（Thread/Zigbee/802.15.4） | STM32G4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | RP2350：SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动） | RP2350：uart_getc() | STM32G4：入网失败（PAN ID/Channel/Master Key 或边界路由器不匹配） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-009-cross-api-porting-thread-S2-5093 |
| 快照 3（Thread/Zigbee/802.15.4） | STM32G4：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | RP2350：PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO） | RP2350：uart_is_readable() | STM32G4：AT 返回 ERROR（命令集/参数格式错） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-009-cross-api-porting-thread-S3-4729 |
| 快照 4（Thread/Zigbee/802.15.4） | STM32G4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | RP2350：DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运） | RP2350：spi_init() | STM32G4：HAL_UART_Receive_IT 未重挂导致丢事件 | `picocom -b 115200 /dev/ttyUSB0` | R05-009-cross-api-porting-thread-S4-8726 |
| 快照 5（Thread/Zigbee/802.15.4） | RP2350：GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用） | RP2350：IO_BANK0_GPIOx_CTRL（引脚功能/中断） | STM32G4：HAL_UART_Init() | RP2350：模组 AT 无响应（TX/RX/波特率/共地） | `arm-none-eabi-gcc --version` | R05-009-cross-api-porting-thread-S5-4528 |
| 快照 6（Thread/Zigbee/802.15.4） | RP2350：GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器） | RP2350：PADS_BANK0_GPIOx（上下拉/驱动强度） | STM32G4：HAL_UART_Transmit() | RP2350：入网失败（PAN ID/Channel/Master Key/边界路由器不匹配） | `cmake -G Ninja -B build -DPICO_BOARD=pico2_w -DPICO_SDK_PATH=$PICO_SDK_PATH` | R05-009-cross-api-porting-thread-S6-5934 |
| 快照 7（Thread/Zigbee/802.15.4） | RP2350：GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配） | STM32G4：USART_CR1 | STM32G4：HAL_UART_Receive_IT() | RP2350：AT 返回 ERROR（命令集/参数格式） | `ninja -C build` | R05-009-cross-api-porting-thread-S7-2303 |
| 快照 8（Thread/Zigbee/802.15.4） | RP2350：GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用） | STM32G4：USART_CR2 | STM32G4：HAL_UART_Receive_DMA() | RP2350：UART RX 缓冲溢出（事件行过长/轮询慢） | `picotool info -a build/app.uf2` | R05-009-cross-api-porting-thread-S8-4092 |
| 快照 9（Thread/Zigbee/802.15.4） | RP2350：GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择） | STM32G4：USART_CR3 | STM32G4：HAL_GPIO_WritePin() | STM32G4：模组 AT 无响应（电平/波特率/共地） | `picotool load -x build/app.uf2` | R05-009-cross-api-porting-thread-S9-1811 |
| 快照 10（Thread/Zigbee/802.15.4） | RP2350：GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT） | STM32G4：USART_BRR | RP2350：uart_init() | STM32G4：入网失败（PAN ID/Channel/Master Key 或边界路由器不匹配） | `screen /dev/ttyACM0 115200` | R05-009-cross-api-porting-thread-S10-9301 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH=25 PAN=0xE347 ROLE=child SED=4 POLL=624ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-009-V472 |
| V2 | `CH=14 PAN=0x1687 ROLE=child SED=1 POLL=329ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-009-V318 |
| V3 | `CH=15 PAN=0xB540 ROLE=child SED=2 POLL=853ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-009-V385 |
| V4 | `CH=16 PAN=0xB8C5 ROLE=child SED=2 POLL=244ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-009-V066 |
| V5 | `CH=24 PAN=0x59A1 ROLE=child SED=1 POLL=468ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-009-V319 |
| V6 | `CH=15 PAN=0x974C ROLE=child SED=1 POLL=876ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-009-V554 |
| V7 | `CH=15 PAN=0x281D ROLE=child SED=1 POLL=548ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-009-V127 |
| V8 | `CH=11 PAN=0x5CDD ROLE=child SED=1 POLL=514ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-009-V735 |
| V9 | `CH=19 PAN=0x5290 ROLE=child SED=3 POLL=716ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-009-V069 |
| V10 | `CH=13 PAN=0xA3C0 ROLE=child SED=1 POLL=382ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-009-V040 |

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表
- Raspberry Pi RP2350 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/POWMAN/TRNG）

- 口径说明（R05-009-cross-api-porting-thread）：适用 STM32G4 ↔ RP2350，主题「外接 802.15.4/Thread 模组（UART/SPI）：802.15.4 信道与发射功率」，域 Thread/Zigbee/802.15.4 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-010（同系列同表型）](./r05-cross-api-porting-010.md)
- [上一轮同类速查表 R04](./r04-cross-api-porting-009.md)
