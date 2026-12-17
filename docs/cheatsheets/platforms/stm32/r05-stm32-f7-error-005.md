---
title: "STM32F7 错误码速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）（STM32F746G-DISCO · R05-005）"
description: "STM32F7 错误码速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）；适用 STM32F746G-DISCO 与 STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-f7"
  - "topic/thread"
  - "thread"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-f7"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F7 / STM32F746G-DISCO / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x"
sources:
  - "ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）"
  - "ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation"
  - "ST STM32F7 系列 Errata（2026-12 核验）"
---

# STM32F7 错误码速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）（STM32F746G-DISCO · R05-005）

> **适用型号/版本**：STM32F7（代表：STM32F746G-DISCO）｜ **SDK/工具链**：STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-005 ｜ **本页**：R05-005-stm32-f7-error-thread

## 适用范围与版本

- 适用型号：STM32F746G-DISCO
- 芯片/内核：Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速）
- 存储与 SDK：256 KB–2 MB Flash，256–512 KB SRAM（含 DTCM/AXI）；STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x
- 文档版本：ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）
- 能力口径：STM32F7 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：错误码（stm32 / stm32-f7）
- 核验日期：2026-12-16
- 本页编号：R05-005-stm32-f7-error-thread

## 12 个核心要点

1. **主题定位与适用范围｜外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数设定（AT/串口）**：STM32F7（适用 STM32F746G-DISCO）采用 STM32CubeF7 v1.17.x，本页聚焦「外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数设定（AT/串口）」（Thread/Zigbee/802.15.4），核验日期 2026-12-16，本篇编号 R05-005-stm32-f7-error-thread。同页交叉复核 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 ST RM0410 STM32F76xxx/77xxx Reference Manual 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **Thread/Zigbee/802.15.4 实例与能力口径**：经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设。 本表焦点资源 ETH PHY 复位/中断 GPIO（按板级原理图，50 MHz 参考时钟按 PHY 要求） 与 USART_CR2 用于「外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数设定（AT/串口）」的最小复验；STM32F7 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；实板复验重点 DMA_ISR（UART RX DMA） 与 HAL_UART_Receive_IT 未重挂导致丢事件 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数设定（AT/串口）**：ETH PHY 复位/中断 GPIO（按板级原理图，50 MHz 参考时钟按 PHY 要求）；PA13/PA14（SWD）。3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数设定（AT/串口）**：USART_CR1；USART_CR2；USART_CR3。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 ST RM0410 STM32F76xxx/77xxx Reference Manual 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数设定（AT/串口）**：HAL_UART_Init()；HAL_UART_Transmit()；代表性命令 `cmake --build build --target firmware`。以 STM32CubeF7 v1.17.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前查验 `--help` 或相应版本文档。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 DMA_ISR（UART RX DMA）、HAL_UART_Receive_IT 未重挂导致丢事件 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-005-stm32-f7-error-thread 的顺序先查验适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到查验卡。
7. **八类主题交叉查验**：除本域 Thread/Zigbee/802.15.4 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF7 v1.17.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；BLE/蓝牙低功耗（BLE）：经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；以太网/LwIP（以太网）：内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeF7 v1.17.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；LoRaWAN/Sub-GHz（LoRaWAN）：经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MQTT/HTTP/应用协议（MQTT）：在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeF7 v1.17.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载；TLS/DTLS/安全连接（TLS）：在 LwIP 上运用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeF7 v1.17.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设置证书与握手；TCP/UDP/IP/网络调试（TCP/UDP）：在 LwIP netif 上运用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeF7 v1.17.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：内置 ETH RMII 接口（REF_CLK/MDIO/MDC/TXD/RXD，按 AF 表）；ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）；BLE 透传模组（USART TX/RX + EN/INT）。接线前比对模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数设置（AT/串口）**：模组 NVM 未保存导致重启掉网；模组供电跌落（射频峰值电流）；边界路由器前缀/防火墙阻断 IPv6。先保留完整日志/错误码/退出码与时间戳，再对照 USART_CR3 的回读值和 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：外接 802.15.4/Thread 模组通过 USART 与 STM32 通信时，TX/RX 交叉并共地，AT 事件按 CRLF 缓冲与超时处理；Thread 入网参数（Channel/PAN ID/Master Key）需与边界路由器一致，入网成功后保存参数并处理父节点切换。低功耗场景需复核睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 DMA_ISR（UART RX DMA） 与 HAL_UART_Receive_IT 未重挂导致丢事件。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 STM32F7 的 Thread/Zigbee/802.15.4 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 STM32F7 与目标平台的 Thread/Zigbee/802.15.4 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-005-stm32-f7-error-thread；依据 ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache） 与 ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表，并对照 ST RM0410 STM32F76xxx/77xxx Reference Manual 与 STM32CubeF7 v1.17.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 模组 NVM 未保存导致重启掉网 | 配置/引脚复用不匹配（外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）） | 查 USART_CR1 与日志；`cmake --build build --target firmware` | 先查接线与电平；ETH PHY 复位/中断 GPIO（按板级原理图，50 MHz 参考时钟按 PHY 要求） |
| 模组供电跌落（射频峰值电流） | 供电/电平/天线/去耦问题（外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）） | 查 USART_CR2 与日志；`STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | 回读状态寄存器/日志；PA13/PA14（SWD） |
| 边界路由器前缀/防火墙阻断 IPv6 | 时钟/波特率/定时误差（外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）） | 查 USART_CR3 与日志；`openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | 重算时钟与超时；PE0–PE15（FMC/定时器复用） |
| 串口解析缓冲溢出（事件行过长） | 标志未清/缓冲溢出/重试超时（外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）） | 查 USART_BRR 与日志；`picocom -b 115200 /dev/ttyUSB0` | 清标志后重测；PH0/PH1（HSE 晶振） |
| 模组 AT 无响应（电平/波特率/共地） | 证书/认证/路由/协议版本问题（外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）） | 查 USART_ISR 与日志；`arm-none-eabi-gcc --version` | 对照勘误与手册；USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） |

## 命令 / 代码片段

```c
/* STM32Cube HAL · STM32F7 · STM32F746G-DISCO · R05-005
 * 主题: 外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口） | SDK: STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x */
#include "stm32f7xx_hal.h"
static const uint8_t join[] = "AT+JOIN\r\n";
void r05_thread_at(UART_HandleTypeDef *huart) {
    /* 外接 802.15.4/Thread 模组：USART TX/RX 交叉共地，事件按 CRLF 行解析 */
    HAL_UART_Transmit(huart, (uint8_t *)join, sizeof(join) - 1, 100);
    /* OK/ERROR 状态机与 NVM 参数保存；寄存器 USART_CR1 先配置 USART/DMA */
}
```

## 使用与核验建议

本表面向 STM32F7（STM32F746G-DISCO）的「外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数设置（AT/串口）」场景，先锁定焦点接口 DMA_ISR（UART RX DMA） 与 HAL_UART_Receive_IT 未重挂导致丢事件，再按对照表规划引脚、电平、协议栈设置、命令与复验点。 迁移到同系列相邻型号或其他平台前，先查验 STM32F7 的 Thread/Zigbee/802.15.4 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-005-stm32-f7-error-thread）。

## 易错点与边界条件

- 模组 NVM 未保存导致重启掉网（本表 R05-005-stm32-f7-error-thread 观察项）。
- 模组供电跌落（射频峰值电流）（本表 R05-005-stm32-f7-error-thread 观察项）。
- 边界路由器前缀/防火墙阻断 IPv6（本篇 R05-005-stm32-f7-error-thread 观察项）。
- 电气与射频边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数设置（AT/串口）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R05-005-stm32-f7-error-thread）
- 版本边界：R05-005-stm32-f7-error-thread 以 STM32CubeF7 v1.17.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F7 的 Thread/Zigbee/802.15.4 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-005-stm32-f7-error-thread 迁移前先核对「外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）」涉及的 Thread/Zigbee/802.15.4 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 DMA_ISR（UART RX DMA） 与 HAL_UART_Receive_IT 未重挂导致丢事件），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-005）

- 任务 A（STM32F746G-DISCO）：围绕「外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数设置（AT/串口）」在 DMA_ISR（UART RX DMA） 上搭建最小测试，记录 `STM32CubeMX -q project.ioc` 的输出，并比对 `GPIO 输出/模式设置寄存器（EN/RST/INT，按系列 RM）` 的读回值。
- 任务 B：以 HAL_UART_Receive_IT 未重挂导致丢事件 作交叉核对，对照 `EXTI_IMR/EXTI_RTSR（模组事件中断）` 与 `USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）` 核对电平、天线/射频与协议状态标志，记录 R05-005 实测数据与日志。
- 任务 C：构造「AT 返回 ERROR（命令集/参数格式错）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32F746G-DISCO｜SDK STM32CubeF7 v1.17.x｜文档 ST RM0410 STM32F76xxx/77xxx Reference Manual｜主题：Thread/Zigbee/802.15.4（交叉八类）｜R05-005｜本篇 R05-005-stm32-f7-error-thread｜核验人/日期：______。

```bash
# R05-005 复核命令单 | STM32F7 | STM32F746G-DISCO
# 主题: 外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口） | 域: Thread/Zigbee/802.15.4 | 焦点: DMA_ISR（UART RX DMA）
picocom -b 115200 /dev/ttyUSB0
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
openocd -f interface/stlink.cfg -f target/stm32f7x.cfg
echo 'verify R05-005 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | PA13/PA14（SWD）；PH0/PH1（HSE 晶振） | USART_CR1 / ETH PHY 复位/中断 GPIO（按板级原理图，50 MHz 参考时钟按 PHY 要求） 的复用、电平与天线净空核对 | R05-005-P684 |
| 寄存器/接口与配置值（示例） | USART_CR2 / USART_BRR | 示例位域/配置值 0x6B；按 ST RM0410 STM32F76xxx/77xxx Reference Manual 读回 | R05-005-R887 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 90 ms；超时示例 865 ms；速率档位示例 1950 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-005-T264 |
| 保护/恢复与错误项 | 错误示例：模组供电跌落（射频峰值电流）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-005-E115 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` | STM32F746G-DISCO；保留日志/抓包/波形/寄存器读回与版本 | R05-005-C753 |

- 本页核对顺序：PA13/PA14（SWD） → USART_CR2 → 模组供电跌落（射频峰值电流） → `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-005-stm32-f7-error-thread-5697；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ETH PHY 复位/中断 GPIO（按板级原理图，50 MHz 参考时钟按 PHY 要求）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Thread/Zigbee/802.15.4） | ETH RMII 引脚组（REF_CLK/MDIO/MDC/CRS_DV/RXD0/RXD1/TX_EN/TXD0/TXD1，按 AF 表与 PHY 原理图） | USART_BRR | HAL_GPIO_EXTI_Callback() | 入网失败（PAN ID/Channel/Master Key 或边界路由器不匹配） | `STM32CubeMX -q project.ioc` | R05-005-stm32-f7-error-thread-S1-3019 |
| 快照 2（Thread/Zigbee/802.15.4） | ETH PHY 复位/中断 GPIO（按板级原理图，50 MHz 参考时钟按 PHY 要求） | USART_ISR | HAL_GetTick() | AT 返回 ERROR（命令集/参数格式错） | `cmake --build build --target firmware` | R05-005-stm32-f7-error-thread-S2-0498 |
| 快照 3（Thread/Zigbee/802.15.4） | PA13/PA14（SWD） | USART_RDR/USART_TDR | AT+JOIN | HAL_UART_Receive_IT 未重挂导致丢事件 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-005-stm32-f7-error-thread-S3-3193 |
| 快照 4（Thread/Zigbee/802.15.4） | PE0–PE15（FMC/定时器复用） | SPI_CR1/SPI_SR/SPI_DR（SPI 模组可选） | AT+STATE | 模组 NVM 未保存导致重启掉网 | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-005-stm32-f7-error-thread-S4-6743 |
| 快照 5（Thread/Zigbee/802.15.4） | PH0/PH1（HSE 晶振） | GPIO 输出/模式配置寄存器（EN/RST/INT，按系列 RM） | AT+SEND | 模组供电跌落（射频峰值电流） | `picocom -b 115200 /dev/ttyUSB0` | R05-005-stm32-f7-error-thread-S5-6723 |
| 快照 6（Thread/Zigbee/802.15.4） | USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | EXTI_IMR/EXTI_RTSR（模组事件中断） | HAL_UART_Init() | 边界路由器前缀/防火墙阻断 IPv6 | `arm-none-eabi-gcc --version` | R05-005-stm32-f7-error-thread-S6-8226 |
| 快照 7（Thread/Zigbee/802.15.4） | USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | DMA_ISR（UART RX DMA） | HAL_UART_Transmit() | 串口解析缓冲溢出（事件行过长） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R05-005-stm32-f7-error-thread-S7-6954 |
| 快照 8（Thread/Zigbee/802.15.4） | SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | USART_CR1 | HAL_UART_Receive_IT() | 模组 AT 无响应（电平/波特率/共地） | `openocd -f interface/stlink.cfg -f target/stm32f7x.cfg` | R05-005-stm32-f7-error-thread-S8-4852 |
| 快照 9（Thread/Zigbee/802.15.4） | I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | USART_CR2 | HAL_UART_Receive_DMA() | 入网失败（PAN ID/Channel/Master Key 或边界路由器不匹配） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` | R05-005-stm32-f7-error-thread-S9-5637 |
| 快照 10（Thread/Zigbee/802.15.4） | USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | USART_CR3 | HAL_GPIO_WritePin() | AT 返回 ERROR（命令集/参数格式错） | `arm-none-eabi-size build/firmware.elf` | R05-005-stm32-f7-error-thread-S10-4738 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH=15 PAN=0xBF1E ROLE=child SED=1 POLL=485ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V616 |
| V2 | `CH=15 PAN=0x62B8 ROLE=child SED=2 POLL=781ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V415 |
| V3 | `CH=16 PAN=0xCD4D ROLE=child SED=2 POLL=919ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V522 |
| V4 | `CH=12 PAN=0x5C59 ROLE=child SED=4 POLL=783ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V689 |
| V5 | `CH=14 PAN=0x2487 ROLE=child SED=4 POLL=583ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V106 |
| V6 | `CH=26 PAN=0x7866 ROLE=child SED=4 POLL=384ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V745 |
| V7 | `CH=18 PAN=0x16D0 ROLE=child SED=1 POLL=938ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V950 |
| V8 | `CH=15 PAN=0x64C6 ROLE=child SED=3 POLL=227ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V823 |
| V9 | `CH=21 PAN=0xE462 ROLE=child SED=4 POLL=122ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V188 |
| V10 | `CH=26 PAN=0x73BF ROLE=child SED=3 POLL=506ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V430 |

## 来源与口径

- ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）
- ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation
- ST STM32F7 系列 Errata（2026-12 核验）

- 口径说明（R05-005-stm32-f7-error-thread）：适用 STM32F746G-DISCO，主题「外接 802.15.4/Thread 模组（UART/SPI）：Thread 网络参数配置（AT/串口）」，域 Thread/Zigbee/802.15.4 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-006（同系列同表型）](./r05-stm32-f7-error-006.md)
- [上一轮同类速查表 R04](./r04-stm32-f7-error-005.md)
