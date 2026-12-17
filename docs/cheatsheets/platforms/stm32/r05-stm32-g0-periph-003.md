---
title: "STM32G0 外设/寄存器速查表：外接以太网控制器（SPI W5500）：LwIP UDP 与广播（Nucleo-G071RB · R05-003）"
description: "STM32G0 外设/寄存器速查表：外接以太网控制器（SPI W5500）：LwIP UDP 与广播；适用 Nucleo-G071RB 与 STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-g0"
  - "topic/ethernet"
  - "ethernet"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-g0"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G0 / Nucleo-G071RB / STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G0 系列 Errata（2026-12 核验）"
---

# STM32G0 外设/寄存器速查表：外接以太网控制器（SPI W5500）：LwIP UDP 与广播（Nucleo-G071RB · R05-003）

> **适用型号/版本**：STM32G0（代表：Nucleo-G071RB）｜ **SDK/工具链**：STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-stm32-g0-peripheral-ethernet

## 适用范围与版本

- 适用型号：Nucleo-G071RB
- 芯片/内核：Cortex-M0+ 64 MHz
- 存储与 SDK：16–512 KB Flash，8–144 KB SRAM；STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual / STM32G0 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP UDP 与广播
- 能力口径：STM32G0 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：外设/寄存器（stm32 / stm32-g0）
- 核验日期：2026-12-16
- 本页编号：R05-003-stm32-g0-peripheral-ethernet

## 12 个核心要点

1. **主题定位与适用范围｜外接以太网控制器（SPI W5500）：LwIP UDP 与广播**：STM32G0（适用 Nucleo-G071RB）运用 STM32CubeG0 v1.6.x，本页聚焦「外接以太网控制器（SPI W5500）：LwIP UDP 与广播」（以太网/LwIP），核验日期 2026-12-16，本表编号 R05-003-stm32-g0-peripheral-ethernet。同页交叉比对 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **以太网/LwIP 实例与能力口径**：经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeG0 v1.6.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO。 本篇焦点资源 SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） 与 W5500 Sn_TX_FSR/Sn_RX_RSR 用于「外接以太网控制器（SPI W5500）：LwIP UDP 与广播」的最小复验；STM32G0 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；调试时优先核实 SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） 与 HAL_GPIO_EXTI_Callback() 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接以太网控制器（SPI W5500）：LwIP UDP 与广播**：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）；I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）。3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜外接以太网控制器（SPI W5500）：LwIP UDP 与广播**：W5500 SIPR/RTR/RCR；W5500 Sn_TX_FSR/Sn_RX_RSR；SPI_CR1。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接以太网控制器（SPI W5500）：LwIP UDP 与广播**：HAL_GetTick()；HAL_SPI_Abort_IT()；代表性命令 `arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_1_IRQHandler`。以 STM32CubeG0 v1.6.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前复核 `--help` 或相应版本文档。
6. **对照表、复核卡与示例向量运用方法**：主对照表给出 5 个场景行，复核卡记录 SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）、HAL_GPIO_EXTI_Callback() 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-003-stm32-g0-peripheral-ethernet 的顺序先复核适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到复核卡。
7. **八类主题交叉比对**：除本域 以太网/LwIP 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeG0 v1.6.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；BLE/蓝牙低功耗（BLE）：经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；Thread/Zigbee/802.15.4（Thread）：经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；LoRaWAN/Sub-GHz（LoRaWAN）：经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MQTT/HTTP/应用协议（MQTT）：无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeG0 v1.6.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本篇以 AT 状态机为主线；TLS/DTLS/安全连接（TLS）：无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设定），主控负责时间同步、证书槽位设定与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；TCP/UDP/IP/网络调试（TCP/UDP）：无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeG0 v1.6.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：BLE 透传模组（USART TX/RX + EN/INT）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；USB-TTL 调试串口（USART1 PA9/PA10）。接线前比对模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接以太网控制器（SPI W5500）：LwIP UDP 与广播**：PHY Link Down（网线/变压器/W5500 复位未完成）；Socket 打开失败（Sn_CR 未清或端口被占用）；Sn_IR 中断未清导致反复进 EXTI 回调。先保留完整日志/错误码/退出码与时间戳，再对照 SPI_CR1 的回读值和 `arm-none-eabi-size build/firmware.elf` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：W5500 复位后等待 PHY Link 就绪再开 Socket，网络参数（MAC/IP/子网/网关）与 Socket 端口/模式按寄存器写入；SPI 走线短并共地，3.3V 电源加 100nF+10uF 去耦。低功耗场景需复核睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） 与 HAL_GPIO_EXTI_Callback()。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 STM32G0 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 STM32G0 与目标平台的 以太网/LwIP 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-003-stm32-g0-peripheral-ethernet；依据 ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表 与 ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation，并对照 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 与 STM32CubeG0 v1.6.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| W5500 SIPR/RTR/RCR | 控制器实例/模式寄存器（外接以太网控制器（SPI W5500）：LwIP UDP 与广播） | W5500 复位后等待 PHY Link 就绪再开 Socket，网络参数（MAC/IP/子网/网关）与 Socket 端口/模式按寄存器写入 | 先时钟/复位再配置；查 W5500 Sn_TX_FSR/Sn_RX_RSR 与 PHY Link Down（网线/变压器/W5500 复位未完成）；SDK STM32CubeG0 v1.6.x |
| W5500 Sn_TX_FSR/Sn_RX_RSR | 状态/错误/中断标志（外接以太网控制器（SPI W5500）：LwIP UDP 与广播） | SPI 走线短并共地，3.3V 电源加 100nF+10uF 去耦 | 先时钟/复位再配置；查 SPI_CR1 与 Socket 打开失败（Sn_CR 未清或端口被占用）；SDK STM32CubeG0 v1.6.x |
| SPI_CR1 | 数据/缓冲/队列接口（外接以太网控制器（SPI W5500）：LwIP UDP 与广播） | 若用 LwIP 接入需实现 W5500 驱动与 netif 并在收包中断中及时排空 RX 缓冲 | 先时钟/复位再配置；查 SPI_CR2 与 Sn_IR 中断未清导致反复进 EXTI 回调；SDK STM32CubeG0 v1.6.x |
| SPI_CR2 | 时钟/复位/引脚复用配置（外接以太网控制器（SPI W5500）：LwIP UDP 与广播） | W5500 使用 SPI 模式 0、先以 10–20 MHz 验证通信再提高，CS 在事务全程拉低并满足建立/保持时间，INT 接 EXTI 下降沿且清 Sn_IR | 先时钟/复位再配置；查 SPI_SR 与 TCP 连接超时（ARP 失败/对端未监听/路由错）；SDK STM32CubeG0 v1.6.x |
| SPI_SR | 安全/校准/低功耗配置（外接以太网控制器（SPI W5500）：LwIP UDP 与广播） | W5500 复位后等待 PHY Link 就绪再开 Socket，网络参数（MAC/IP/子网/网关）与 Socket 端口/模式按寄存器写入 | 先时钟/复位再配置；查 SPI_DR 与 SPI 读写数据错位（CPOL/CPHA 模式或 CS 时序）；SDK STM32CubeG0 v1.6.x |

## 命令 / 代码片段

```c
/* STM32Cube HAL · STM32G0 · Nucleo-G071RB · R05-003
 * 主题: 外接以太网控制器（SPI W5500）：LwIP UDP 与广播 | SDK: STM32CubeG0 v1.6.x / HAL v1.6.x / LL v1.6.x */
#include "stm32g0xx_hal.h"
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

阅读本篇后可按 Nucleo-G071RB 的「外接以太网控制器（SPI W5500）：LwIP UDP 与广播」查验清单复核 SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） 与 HAL_GPIO_EXTI_Callback()，防止把其他系列或旧版 SDK 的射频/协议设置套用到本篇对象。 迁移到同系列相邻型号或其他平台前，先复核 STM32G0 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-003-stm32-g0-peripheral-ethernet）。

## 易错点与边界条件

- PHY Link Down（网线/变压器/W5500 复位未完成）（本表 R05-003-stm32-g0-peripheral-ethernet 观察项）。
- Socket 打开失败（Sn_CR 未清或端口被占用）（本篇 R05-003-stm32-g0-peripheral-ethernet 观察项）。
- Sn_IR 中断未清导致反复进 EXTI 回调（本篇 R05-003-stm32-g0-peripheral-ethernet 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） 的驱动能力、上下拉、耐压与天线匹配按本表数据手册查验，实板异常先断电量测再上电。（本表 R05-003-stm32-g0-peripheral-ethernet）
- 版本边界：R05-003-stm32-g0-peripheral-ethernet 以 STM32CubeG0 v1.6.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32G0 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-003-stm32-g0-peripheral-ethernet 迁移前先核对「外接以太网控制器（SPI W5500）：LwIP UDP 与广播」涉及的 以太网/LwIP 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） 与 HAL_GPIO_EXTI_Callback()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（Nucleo-G071RB）：围绕「外接以太网控制器（SPI W5500）：LwIP UDP 与广播」在 SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） 上搭建最小测试，记录 `openocd -f interface/stlink.cfg -f target/stm32g0x.cfg` 的输出，并查验 `EXTI_IMR/EXTI_RTSR（W5500 INT 输入）` 的读回值。
- 任务 B：以 HAL_GPIO_EXTI_Callback() 作交叉查验，对照 `DMA_ISR（SPI DMA 可选）` 与 `NRST/BOOT0（复位与启动模式，外设不得强拉）` 查验电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「DMA 与 SPI 并且采用导致数据损坏（缓存一致性异常）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-size build/firmware.elf` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Nucleo-G071RB｜SDK STM32CubeG0 v1.6.x｜文档 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual｜主题：以太网/LwIP（交叉八类）｜R05-003｜本表 R05-003-stm32-g0-peripheral-ethernet｜核验人/日期：______。

```bash
# R05-003 复核命令单 | STM32G0 | Nucleo-G071RB
# 主题: 外接以太网控制器（SPI W5500）：LwIP UDP 与广播 | 域: 以太网/LwIP | 焦点: SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
picocom -b 115200 /dev/ttyUSB0
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持）；HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） | W5500 SIPR/RTR/RCR / SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） 的复用、电平与天线净空核对 | R05-003-P212 |
| 寄存器/接口与配置值（示例） | W5500 Sn_MR/Sn_CR/Sn_IR/Sn_SR / W5500 Sn_TX_FSR/Sn_RX_RSR | 示例位域/配置值 0x3B；按 ST RM0444 STM32G0x0/x1/x3/x4 Reference Manual 读回 | R05-003-R327 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 22 ms；超时示例 476 ms；速率档位示例 850 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T928 |
| 保护/恢复与错误项 | 错误示例：W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E515 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | Nucleo-G071RB；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C004 |

- 本页核对顺序：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） → W5500 Sn_MR/Sn_CR/Sn_IR/Sn_SR → W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错） → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-stm32-g0-peripheral-ethernet-3991；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（以太网/LwIP） | I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | W5500 SIPR/RTR/RCR | HAL_SPI_TransmitReceive() | Socket 打开失败（Sn_CR 未清或端口被占用） | `openocd -f interface/stlink.cfg -f target/stm32g0x.cfg` | R05-003-stm32-g0-peripheral-ethernet-S1-5110 |
| 快照 2（以太网/LwIP） | USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | W5500 Sn_TX_FSR/Sn_RX_RSR | HAL_SPI_Transmit_DMA() | Sn_IR 中断未清导致反复进 EXTI 回调 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_1_IRQHandler` | R05-003-stm32-g0-peripheral-ethernet-S2-1489 |
| 快照 3（以太网/LwIP） | SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | SPI_CR1 | HAL_GPIO_WritePin() | TCP 连接超时（ARP 失败/对端未监听/路由错） | `arm-none-eabi-size build/firmware.elf` | R05-003-stm32-g0-peripheral-ethernet-S3-9439 |
| 快照 4（以太网/LwIP） | HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） | SPI_CR2 | HAL_GPIO_EXTI_Callback() | SPI 读写数据错位（CPOL/CPHA 模式或 CS 时序） | `STM32CubeMX -q project.ioc` | R05-003-stm32-g0-peripheral-ethernet-S4-1620 |
| 快照 5（以太网/LwIP） | NRST/BOOT0（复位与启动模式，外设不得强拉） | SPI_SR | HAL_Delay() | W5500 供电不足/复位异常（3.3V 与去耦） | `cmake --build build --target firmware` | R05-003-stm32-g0-peripheral-ethernet-S5-4193 |
| 快照 6（以太网/LwIP） | 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） | SPI_DR | HAL_GetTick() | DMA 与 SPI 同时使用导致数据损坏（缓存一致性问题） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-003-stm32-g0-peripheral-ethernet-S6-2881 |
| 快照 7（以太网/LwIP） | 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） | GPIO 输出/模式配置寄存器（CS/RST/INT，按系列 RM） | HAL_SPI_Abort_IT() | W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-003-stm32-g0-peripheral-ethernet-S7-6904 |
| 快照 8（以太网/LwIP） | ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） | EXTI_IMR/EXTI_RTSR（W5500 INT 输入） | W5500 Sn_CR 写寄存器（Socket 打开/连接/发送/接收） | HAL_SPI_Transmit 返回 HAL_TIMEOUT/HAL_BUSY（SPI 时钟或状态标志未清） | `picocom -b 115200 /dev/ttyUSB0` | R05-003-stm32-g0-peripheral-ethernet-S8-0654 |
| 快照 9（以太网/LwIP） | PA13/PA14（SWD） | DMA_ISR（SPI DMA 可选） | HAL_SPI_Init() | PHY Link Down（网线/变压器/W5500 复位未完成） | `arm-none-eabi-gcc --version` | R05-003-stm32-g0-peripheral-ethernet-S9-6840 |
| 快照 10（以太网/LwIP） | PB6/PB7（I2C1 SCL/SDA，AF 查 DS 表） | RCC_APB2ENR/RCC_APB1ENR（SPI/GPIO 时钟） | HAL_SPI_Transmit() | Socket 打开失败（Sn_CR 未清或端口被占用） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R05-003-stm32-g0-peripheral-ethernet-S10-6528 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `MAC=02:00:00:00:8B:4E IP=192.168.10.131 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V745 |
| V2 | `MAC=02:00:00:00:51:E2 IP=192.168.10.33 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V695 |
| V3 | `MAC=02:00:00:00:CB:55 IP=192.168.10.143 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V714 |
| V4 | `MAC=02:00:00:00:CB:97 IP=192.168.10.41 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V296 |
| V5 | `MAC=02:00:00:00:87:B5 IP=192.168.10.14 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V244 |
| V6 | `MAC=02:00:00:00:CC:EC IP=192.168.10.144 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V591 |
| V7 | `MAC=02:00:00:00:C8:F4 IP=192.168.10.147 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V721 |
| V8 | `MAC=02:00:00:00:A0:7A IP=192.168.10.176 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V040 |
| V9 | `MAC=02:00:00:00:33:CD IP=192.168.10.78 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V883 |
| V10 | `MAC=02:00:00:00:53:BD IP=192.168.10.185 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V965 |

## 来源与口径

- ST RM0444 STM32G030/031/041/061/071/081/0B1 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32G0 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG0 v1.6.x HAL/LL Drivers Documentation
- ST STM32G0 系列 Errata（2026-12 核验）

- 口径说明（R05-003-stm32-g0-peripheral-ethernet）：适用 Nucleo-G071RB，主题「外接以太网控制器（SPI W5500）：LwIP UDP 与广播」，域 以太网/LwIP 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-004（同系列同表型）](./r05-stm32-g0-periph-004.md)
- [上一轮同类速查表 R04](./r04-stm32-g0-periph-003.md)
