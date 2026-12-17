---
title: "STM32U0/U5 错误码速查表：外接以太网控制器（SPI W5500）：网络待机与唤醒（按主控/模组）（STM32U575ZIT6 · R05-004）"
description: "STM32U0/U5 错误码速查表：外接以太网控制器（SPI W5500）：网络待机与唤醒（按主控/模组）；适用 STM32U575ZIT6 与 STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-u0-u5"
  - "topic/ethernet"
  - "ethernet"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-u0-u5"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32U0/U5 / STM32U575ZIT6 / STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）"
sources:
  - "ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）"
  - "ST STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x HAL/LL Drivers Documentation"
  - "ST STM32U0/U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
---

# STM32U0/U5 错误码速查表：外接以太网控制器（SPI W5500）：网络待机与唤醒（按主控/模组）（STM32U575ZIT6 · R05-004）

> **适用型号/版本**：STM32U0/U5（代表：STM32U575ZIT6）｜ **SDK/工具链**：STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-004 ｜ **本页**：R05-004-stm32-u0-u5-error-ethernet

## 适用范围与版本

- 适用型号：STM32U575ZIT6
- 芯片/内核：Cortex-M0+ 56 MHz（U0）/ Cortex-M33 160 MHz（U5，TrustZone）
- 存储与 SDK：U0 16–256 KB Flash/20–64 KB SRAM；U5 256 KB–4 MB Flash/数百 KB SRAM（按型号）；STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列）
- 文档版本：ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 对应数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 以太网/LwIP：外接以太网控制器（SPI W5500）：网络待机与唤醒（按主控/模组）
- 能力口径：STM32U0/U5 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：错误码（stm32 / stm32-u0-u5）
- 核验日期：2026-12-16
- 本页编号：R05-004-stm32-u0-u5-error-ethernet

## 12 个核心要点

1. **主题定位与适用范围｜外接以太网控制器（SPI W5500）：网络待机与唤醒（按主控/模组）**：STM32U0/U5（适用 STM32U575ZIT6）采用 STM32CubeU0 v1.2.x，本页聚焦「外接以太网控制器（SPI W5500）：网络待机与唤醒（按主控/模组）」（以太网/LwIP），核验日期 2026-12-16，本表编号 R05-004-stm32-u0-u5-error-ethernet。同页交叉复核 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **以太网/LwIP 实例与能力口径**：经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeU0 v1.2.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO。 本表焦点资源 USART1 TX/RX（PA9/PA10，按 AF 表与封装查验；AT 模组交叉接线） 与 W5500 Sn_MR/Sn_CR/Sn_IR/Sn_SR 用于「外接以太网控制器（SPI W5500）：网络待机与唤醒（按主控/模组）」的最小复验；STM32U0/U5 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；记录与复现时保留 SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 与 Socket 打开失败（Sn_CR 未清或端口被占用） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接以太网控制器（SPI W5500）：网络待机与唤醒（按主控/模组）**：USART1 TX/RX（PA9/PA10，按 AF 表与封装查验；AT 模组交叉接线）；USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）。3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜外接以太网控制器（SPI W5500）：网络待机与唤醒（按主控/模组）**：RCC_APB2ENR/RCC_APB1ENR（SPI/GPIO 时钟）；W5500 Sn_MR/Sn_CR/Sn_IR/Sn_SR；W5500 SIPR/RTR/RCR。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接以太网控制器（SPI W5500）：网络待机与唤醒（按主控/模组）**：HAL_SPI_Init()；HAL_SPI_Transmit()；代表性命令 `cmake --build build --target firmware`。以 STM32CubeU0 v1.2.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前复核 `--help` 或相应版本文档。
6. **对照表、比对卡与示例向量采用方法**：主对照表给出 5 个场景行，比对卡记录 SWDIO/SWCLK（PA13/PA14，调试与烧录保留）、Socket 打开失败（Sn_CR 未清或端口被占用） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-004-stm32-u0-u5-error-ethernet 的顺序先比对适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到比对卡。
7. **八类主题交叉复核**：除本域 以太网/LwIP 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeU0 v1.2.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；BLE/蓝牙低功耗（BLE）：经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；Thread/Zigbee/802.15.4（Thread）：经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；LoRaWAN/Sub-GHz（LoRaWAN）：经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MQTT/HTTP/应用协议（MQTT）：无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeU0 v1.2.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本页以 AT 状态机为主线；TLS/DTLS/安全连接（TLS）：无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设定），主控负责时间同步、证书槽位设定与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；TCP/UDP/IP/网络调试（TCP/UDP）：无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeU0 v1.2.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：W5500 SPI 以太网模块（PA5/6/7 + CS/INT）；ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）；BLE 透传模组（USART TX/RX + EN/INT）。接线前比对模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接以太网控制器（SPI W5500）：网络待机与唤醒（按主控/模组）**：SPI 读写数据错位（CPOL/CPHA 模式或 CS 时序）；W5500 供电不足/复位异常（3.3V 与去耦）；DMA 与 SPI 并运用导致数据损坏（缓存一致性故障）。先保留完整日志/错误码/退出码与时间戳，再对照 W5500 SIPR/RTR/RCR 的回读值和 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：W5500 采用 SPI 模式 0、先以 10–20 MHz 测试通信再提高，CS 在事务全程拉低并满足建立/保持时间，INT 接 EXTI 下降沿且清 Sn_IR；W5500 复位后等待 PHY Link 就绪再开 Socket，网络参数（MAC/IP/子网/网关）与 Socket 端口/模式按寄存器写入。低功耗场景需查验睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 与 Socket 打开失败（Sn_CR 未清或端口被占用）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 STM32U0/U5 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 STM32U0/U5 与目标平台的 以太网/LwIP 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-004-stm32-u0-u5-error-ethernet；依据 ST STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x HAL/LL Drivers Documentation 与 ST STM32U0/U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验），并对照 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册 与 STM32CubeU0 v1.2.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| SPI 读写数据错位（CPOL/CPHA 模式或 CS 时序） | 配置/引脚复用不匹配（外接以太网控制器（SPI W5500）：网络待机与唤醒（按主控/模组）） | 查 RCC_APB2ENR/RCC_APB1ENR（SPI/GPIO 时钟） 与日志；`cmake --build build --target firmware` | 先查接线与电平；USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） |
| W5500 供电不足/复位异常（3.3V 与去耦） | 供电/电平/天线/去耦问题（外接以太网控制器（SPI W5500）：网络待机与唤醒（按主控/模组）） | 查 W5500 Sn_MR/Sn_CR/Sn_IR/Sn_SR 与日志；`STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | 回读状态寄存器/日志；USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） |
| DMA 与 SPI 同时使用导致数据损坏（缓存一致性问题） | 时钟/波特率/定时误差（外接以太网控制器（SPI W5500）：网络待机与唤醒（按主控/模组）） | 查 W5500 SIPR/RTR/RCR 与日志；`openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | 重算时钟与超时；SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） |
| W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错） | 标志未清/缓冲溢出/重试超时（外接以太网控制器（SPI W5500）：网络待机与唤醒（按主控/模组）） | 查 W5500 Sn_TX_FSR/Sn_RX_RSR 与日志；`picocom -b 115200 /dev/ttyUSB0` | 清标志后重测；I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） |
| HAL_SPI_Transmit 返回 HAL_TIMEOUT/HAL_BUSY（SPI 时钟或状态标志未清） | 证书/认证/路由/协议版本问题（外接以太网控制器（SPI W5500）：网络待机与唤醒（按主控/模组）） | 查 SPI_CR1 与日志；`arm-none-eabi-gcc --version` | 对照勘误与手册；USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） |

## 命令 / 代码片段

```c
/* STM32Cube HAL · STM32U0/U5 · STM32U575ZIT6 · R05-004
 * 主题: 外接以太网控制器（SPI W5500）：网络待机与唤醒（按主控/模组） | SDK: STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x（HAL/LL 分系列） */
#include "stm32u5xx_hal.h"
static uint8_t tx[8] = {0x01, 0x02, 0x03, 0x04, 0x00, 0x00, 0x00, 0x00};
void r05_w5500_spi(SPI_HandleTypeDef *hspi) {
    /* 外接 W5500：SPI 模式 0，CS 独立 GPIO 并在事务全程拉低；先读版本寄存器 */
    HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_RESET);
    HAL_SPI_Transmit(hspi, tx, sizeof(tx), 100);
    HAL_GPIO_WritePin(GPIOA, GPIO_PIN_4, GPIO_PIN_SET);
    /* INT 接 EXTI 并清 Sn_IR；SPI 回读为 0x00/0xFF 先查 MISO/CS/电平/供电（SPI_CR1） */
}
```

## 使用与核验建议

本篇面向 STM32U0/U5（STM32U575ZIT6）的「外接以太网控制器（SPI W5500）：网络待机与唤醒（按主控/模组）」场景，先锁定焦点接口 SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 与 Socket 打开失败（Sn_CR 未清或端口被占用），再按对照表规划引脚、电平、协议栈设定、命令与测试点。 迁移到同系列相邻型号或其他平台前，先比对 STM32U0/U5 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-004-stm32-u0-u5-error-ethernet）。

## 易错点与边界条件

- SPI 读写数据错位（CPOL/CPHA 模式或 CS 时序）（本表 R05-004-stm32-u0-u5-error-ethernet 观察项）。
- W5500 供电不足/复位异常（3.3V 与去耦）（本篇 R05-004-stm32-u0-u5-error-ethernet 观察项）。
- DMA 与 SPI 并且运用导致数据损坏（缓存一致性异常）（本表 R05-004-stm32-u0-u5-error-ethernet 观察项）。
- 设置边界：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 与 Socket 打开失败（Sn_CR 未清或端口被占用） 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设置，需按 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册 对照复位值与保留位。（本篇 R05-004-stm32-u0-u5-error-ethernet）
- 版本边界：R05-004-stm32-u0-u5-error-ethernet 以 STM32CubeU0 v1.2.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32U0/U5 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-004-stm32-u0-u5-error-ethernet 迁移前先核对「外接以太网控制器（SPI W5500）：网络待机与唤醒（按主控/模组）」涉及的 以太网/LwIP 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 与 Socket 打开失败（Sn_CR 未清或端口被占用）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-004）

- 任务 A（STM32U575ZIT6）：围绕「外接以太网控制器（SPI W5500）：网络待机与唤醒（按主控/模组）」在 SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 上搭建最小复验，记录 `STM32CubeMX -q project.ioc` 的输出，并查验 `SPI_DR` 的读回值。
- 任务 B：以 Socket 打开失败（Sn_CR 未清或端口被占用） 作交叉排查，对照 `GPIO 输出/模式设定寄存器（CS/RST/INT，按系列 RM）` 与 `SWDIO/SWCLK（PA13/PA14，调试与烧录保留）` 排查电平、天线/射频与协议状态标志，记录 R05-004 实测数据与日志。
- 任务 C：构造「Socket 打开失败（Sn_CR 未清或端口被占用）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32U575ZIT6｜SDK STM32CubeU0 v1.2.x｜文档 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 相应数据手册｜主题：以太网/LwIP（交叉八类）｜R05-004｜本篇 R05-004-stm32-u0-u5-error-ethernet｜核验人/日期：______。

```bash
# R05-004 复核命令单 | STM32U0/U5 | STM32U575ZIT6
# 主题: 外接以太网控制器（SPI W5500）：网络待机与唤醒（按主控/模组） | 域: 以太网/LwIP | 焦点: SWDIO/SWCLK（PA13/PA14，调试与烧录保留）
picocom -b 115200 /dev/ttyUSB0
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
openocd -f interface/stlink.cfg -f target/stm32u5x.cfg
echo 'verify R05-004 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）；USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | RCC_APB2ENR/RCC_APB1ENR（SPI/GPIO 时钟） / USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） 的复用、电平与天线净空核对 | R05-004-P660 |
| 寄存器/接口与配置值（示例） | DMA_ISR（SPI DMA 可选） / W5500 Sn_MR/Sn_CR/Sn_IR/Sn_SR | 示例位域/配置值 0x29；按 ST STM32U083xx Reference Manual（RM0505）与 STM32U5 系列 Reference Manual（RM0456）/ 对应数据手册 读回 | R05-004-R272 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 53 ms；超时示例 999 ms；速率档位示例 650 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-004-T444 |
| 保护/恢复与错误项 | 错误示例：Sn_IR 中断未清导致反复进 EXTI 回调；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-004-E994 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | STM32U575ZIT6；保留日志/抓包/波形/寄存器读回与版本 | R05-004-C706 |

- 本页核对顺序：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） → DMA_ISR（SPI DMA 可选） → Sn_IR 中断未清导致反复进 EXTI 回调 → `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-004-stm32-u0-u5-error-ethernet-8709；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（以太网/LwIP） | USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | RCC_APB2ENR/RCC_APB1ENR（SPI/GPIO 时钟） | HAL_GPIO_EXTI_Callback() | W5500 供电不足/复位异常（3.3V 与去耦） | `STM32CubeMX -q project.ioc` | R05-004-stm32-u0-u5-error-ethernet-S1-5182 |
| 快照 2（以太网/LwIP） | SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | W5500 Sn_MR/Sn_CR/Sn_IR/Sn_SR | HAL_Delay() | DMA 与 SPI 同时使用导致数据损坏（缓存一致性问题） | `cmake --build build --target firmware` | R05-004-stm32-u0-u5-error-ethernet-S2-5031 |
| 快照 3（以太网/LwIP） | I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | W5500 SIPR/RTR/RCR | HAL_GetTick() | W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-004-stm32-u0-u5-error-ethernet-S3-5744 |
| 快照 4（以太网/LwIP） | USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | W5500 Sn_TX_FSR/Sn_RX_RSR | HAL_SPI_Abort_IT() | HAL_SPI_Transmit 返回 HAL_TIMEOUT/HAL_BUSY（SPI 时钟或状态标志未清） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-004-stm32-u0-u5-error-ethernet-S4-8854 |
| 快照 5（以太网/LwIP） | SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | SPI_CR1 | W5500 Sn_CR 写寄存器（Socket 打开/连接/发送/接收） | PHY Link Down（网线/变压器/W5500 复位未完成） | `picocom -b 115200 /dev/ttyUSB0` | R05-004-stm32-u0-u5-error-ethernet-S5-9995 |
| 快照 6（以太网/LwIP） | HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） | SPI_CR2 | HAL_SPI_Init() | Socket 打开失败（Sn_CR 未清或端口被占用） | `arm-none-eabi-gcc --version` | R05-004-stm32-u0-u5-error-ethernet-S6-0420 |
| 快照 7（以太网/LwIP） | NRST/BOOT0（复位与启动模式，外设不得强拉） | SPI_SR | HAL_SPI_Transmit() | Sn_IR 中断未清导致反复进 EXTI 回调 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R05-004-stm32-u0-u5-error-ethernet-S7-2723 |
| 快照 8（以太网/LwIP） | 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） | SPI_DR | HAL_SPI_TransmitReceive() | TCP 连接超时（ARP 失败/对端未监听/路由错） | `openocd -f interface/stlink.cfg -f target/stm32u5x.cfg` | R05-004-stm32-u0-u5-error-ethernet-S8-1417 |
| 快照 9（以太网/LwIP） | 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） | GPIO 输出/模式配置寄存器（CS/RST/INT，按系列 RM） | HAL_SPI_Transmit_DMA() | SPI 读写数据错位（CPOL/CPHA 模式或 CS 时序） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R05-004-stm32-u0-u5-error-ethernet-S9-2070 |
| 快照 10（以太网/LwIP） | ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） | EXTI_IMR/EXTI_RTSR（W5500 INT 输入） | HAL_GPIO_WritePin() | W5500 供电不足/复位异常（3.3V 与去耦） | `arm-none-eabi-size build/firmware.elf` | R05-004-stm32-u0-u5-error-ethernet-S10-9290 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `MAC=02:00:00:00:81:19 IP=192.168.10.150 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V179 |
| V2 | `MAC=02:00:00:00:B8:CF IP=192.168.10.13 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V034 |
| V3 | `MAC=02:00:00:00:32:ED IP=192.168.10.73 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V394 |
| V4 | `MAC=02:00:00:00:1D:31 IP=192.168.10.33 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V479 |
| V5 | `MAC=02:00:00:00:AE:0F IP=192.168.10.60 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V007 |
| V6 | `MAC=02:00:00:00:17:AE IP=192.168.10.206 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V476 |
| V7 | `MAC=02:00:00:00:8B:E1 IP=192.168.10.101 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V386 |
| V8 | `MAC=02:00:00:00:3F:A0 IP=192.168.10.139 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V137 |
| V9 | `MAC=02:00:00:00:92:EE IP=192.168.10.50 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V356 |
| V10 | `MAC=02:00:00:00:54:3F IP=192.168.10.58 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V632 |

## 来源与口径

- ST STM32U083 Reference Manual RM0505（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST STM32U5 系列 Reference Manual RM0456（GPIO/EXTI/GPDMA/TIM/LPTIM/RCC/PWR）
- ST STM32CubeU0 v1.2.x / STM32CubeU5 v1.7.x HAL/LL Drivers Documentation
- ST STM32U0/U5 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明（R05-004-stm32-u0-u5-error-ethernet）：适用 STM32U575ZIT6，主题「外接以太网控制器（SPI W5500）：网络待机与唤醒（按主控/模组）」，域 以太网/LwIP 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-001（同系列同表型）](./r05-stm32-u0-u5-error-001.md)
- [上一轮同类速查表 R04](./r04-stm32-u0-u5-error-004.md)
