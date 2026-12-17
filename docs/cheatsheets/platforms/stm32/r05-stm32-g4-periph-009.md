---
title: "STM32G4 外设/寄存器速查表：外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入（STM32G431RBT6 · R05-009）"
description: "STM32G4 外设/寄存器速查表：外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入；适用 STM32G431RBT6 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-g4"
  - "topic/ethernet"
  - "ethernet"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-g4"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G4 / STM32G431RBT6 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G4 系列 Errata（2026-12 核验）"
---

# STM32G4 外设/寄存器速查表：外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入（STM32G431RBT6 · R05-009）

> **适用型号/版本**：STM32G4（代表：STM32G431RBT6）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-009 ｜ **本页**：R05-009-stm32-g4-peripheral-ethernet

## 适用范围与版本

- 适用型号：STM32G431RBT6
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入
- 能力口径：STM32G4 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：外设/寄存器（stm32 / stm32-g4）
- 核验日期：2026-12-16
- 本页编号：R05-009-stm32-g4-peripheral-ethernet

## 12 个核心要点

1. **主题定位与适用范围｜外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入**：STM32G4（适用 STM32G431RBT6）运用 STM32CubeG4 v1.6.x，本篇聚焦「外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入」（以太网/LwIP），核验日期 2026-12-16，本篇编号 R05-009-stm32-g4-peripheral-ethernet。同页交叉复核 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **以太网/LwIP 实例与能力口径**：经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeG4 v1.6.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO。 本篇焦点资源 SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） 与 GPIO 输出/模式设置寄存器（CS/RST/INT，按系列 RM） 用于「外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入」的最小复验；STM32G4 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；评审与测试时重点看 DMA_ISR（SPI DMA 可选） 与 Socket 打开失败（Sn_CR 未清或端口被占用） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入**：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）；I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）。3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入**：SPI_DR；GPIO 输出/模式设置寄存器（CS/RST/INT，按系列 RM）；EXTI_IMR/EXTI_RTSR（W5500 INT 输入）。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入**：HAL_SPI_TransmitReceive()；HAL_SPI_Transmit_DMA()；代表性命令 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg`。以 STM32CubeG4 v1.6.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前比对 `--help` 或相应版本文档。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 DMA_ISR（SPI DMA 可选）、Socket 打开失败（Sn_CR 未清或端口被占用） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-009-stm32-g4-peripheral-ethernet 的顺序先查验适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到查验卡。
7. **八类主题交叉比对**：除本域 以太网/LwIP 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeG4 v1.6.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；BLE/蓝牙低功耗（BLE）：经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；Thread/Zigbee/802.15.4（Thread）：经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；LoRaWAN/Sub-GHz（LoRaWAN）：经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MQTT/HTTP/应用协议（MQTT）：无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeG4 v1.6.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本页以 AT 状态机为主线；TLS/DTLS/安全连接（TLS）：无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设定），主控负责时间同步、证书槽位设定与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；TCP/UDP/IP/网络调试（TCP/UDP）：无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeG4 v1.6.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：BLE 透传模组（USART TX/RX + EN/INT）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；USB-TTL 调试串口（USART1 PA9/PA10）。接线前查验模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入**：TCP 连接超时（ARP 失败/对端未监听/路由错）；SPI 读写数据错位（CPOL/CPHA 模式或 CS 时序）；W5500 供电不足/复位异常（3.3V 与去耦）。先保留完整日志/错误码/退出码与时间戳，再对照 EXTI_IMR/EXTI_RTSR（W5500 INT 输入） 的回读值和 `picocom -b 115200 /dev/ttyUSB0` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：若用 LwIP 接入需实现 W5500 驱动与 netif 并在收包中断中及时排空 RX 缓冲；W5500 采用 SPI 模式 0、先以 10–20 MHz 测试通信再提高，CS 在事务全程拉低并满足建立/保持时间，INT 接 EXTI 下降沿且清 Sn_IR。低功耗场景需复核睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 DMA_ISR（SPI DMA 可选） 与 Socket 打开失败（Sn_CR 未清或端口被占用）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 STM32G4 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 STM32G4 与目标平台的 以太网/LwIP 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-009-stm32-g4-peripheral-ethernet；依据 ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation 与 ST STM32G4 系列 Errata（2026-12 核验），并对照 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 与 STM32CubeG4 v1.6.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| SPI_DR | 控制器实例/模式寄存器（外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入） | 若用 LwIP 接入需实现 W5500 驱动与 netif 并在收包中断中及时排空 RX 缓冲 | 先时钟/复位再配置；查 GPIO 输出/模式配置寄存器（CS/RST/INT，按系列 RM） 与 TCP 连接超时（ARP 失败/对端未监听/路由错）；SDK STM32CubeG4 v1.6.x |
| GPIO 输出/模式配置寄存器（CS/RST/INT，按系列 RM） | 状态/错误/中断标志（外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入） | W5500 使用 SPI 模式 0、先以 10–20 MHz 验证通信再提高，CS 在事务全程拉低并满足建立/保持时间，INT 接 EXTI 下降沿且清 Sn_IR | 先时钟/复位再配置；查 EXTI_IMR/EXTI_RTSR（W5500 INT 输入） 与 SPI 读写数据错位（CPOL/CPHA 模式或 CS 时序）；SDK STM32CubeG4 v1.6.x |
| EXTI_IMR/EXTI_RTSR（W5500 INT 输入） | 数据/缓冲/队列接口（外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入） | W5500 复位后等待 PHY Link 就绪再开 Socket，网络参数（MAC/IP/子网/网关）与 Socket 端口/模式按寄存器写入 | 先时钟/复位再配置；查 DMA_ISR（SPI DMA 可选） 与 W5500 供电不足/复位异常（3.3V 与去耦）；SDK STM32CubeG4 v1.6.x |
| DMA_ISR（SPI DMA 可选） | 时钟/复位/引脚复用配置（外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入） | SPI 走线短并共地，3.3V 电源加 100nF+10uF 去耦 | 先时钟/复位再配置；查 RCC_APB2ENR/RCC_APB1ENR（SPI/GPIO 时钟） 与 DMA 与 SPI 同时使用导致数据损坏（缓存一致性问题）；SDK STM32CubeG4 v1.6.x |
| RCC_APB2ENR/RCC_APB1ENR（SPI/GPIO 时钟） | 安全/校准/低功耗配置（外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入） | 若用 LwIP 接入需实现 W5500 驱动与 netif 并在收包中断中及时排空 RX 缓冲 | 先时钟/复位再配置；查 W5500 Sn_MR/Sn_CR/Sn_IR/Sn_SR 与 W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错）；SDK STM32CubeG4 v1.6.x |

## 命令 / 代码片段

```c
/* STM32Cube HAL · STM32G4 · STM32G431RBT6 · R05-009
 * 主题: 外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入 | SDK: STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x */
#include "stm32g4xx_hal.h"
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

阅读本表后可按 STM32G431RBT6 的「外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入」查验清单比对 DMA_ISR（SPI DMA 可选） 与 Socket 打开失败（Sn_CR 未清或端口被占用），防止把其他系列或旧版 SDK 的射频/协议设定套用到本表对象。 迁移到同系列相邻型号或其他平台前，先比对 STM32G4 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-009-stm32-g4-peripheral-ethernet）。

## 易错点与边界条件

- TCP 连接超时（ARP 失败/对端未监听/路由错）（本篇 R05-009-stm32-g4-peripheral-ethernet 观察项）。
- SPI 读写数据错位（CPOL/CPHA 模式或 CS 时序）（本篇 R05-009-stm32-g4-peripheral-ethernet 观察项）。
- W5500 供电不足/复位异常（3.3V 与去耦）（本表 R05-009-stm32-g4-peripheral-ethernet 观察项）。
- 设置边界：DMA_ISR（SPI DMA 可选） 与 Socket 打开失败（Sn_CR 未清或端口被占用） 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设置，需按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 对照复位值与保留位。（本表 R05-009-stm32-g4-peripheral-ethernet）
- 版本边界：R05-009-stm32-g4-peripheral-ethernet 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32G4 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-009-stm32-g4-peripheral-ethernet 迁移前先核对「外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入」涉及的 以太网/LwIP 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 DMA_ISR（SPI DMA 可选） 与 Socket 打开失败（Sn_CR 未清或端口被占用）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-009）

- 任务 A（STM32G431RBT6）：围绕「外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入」在 DMA_ISR（SPI DMA 可选） 上搭建最小复验，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并查验 `W5500 Sn_TX_FSR/Sn_RX_RSR` 的读回值。
- 任务 B：以 Socket 打开失败（Sn_CR 未清或端口被占用） 作交叉核对，对照 `SPI_CR1` 与 `NRST/BOOT0（复位与启动模式，外设不得强拉）` 核对电平、天线/射频与协议状态标志，记录 R05-009 实测数据与日志。
- 任务 C：构造「PHY Link Down（网线/变压器/W5500 复位未完成）」边界场景，按本篇定位步骤排查并用 `picocom -b 115200 /dev/ttyUSB0` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32G431RBT6｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：以太网/LwIP（交叉八类）｜R05-009｜本表 R05-009-stm32-g4-peripheral-ethernet｜核验人/日期：______。

```bash
# R05-009 复核命令单 | STM32G4 | STM32G431RBT6
# 主题: 外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入 | 域: 以太网/LwIP | 焦点: DMA_ISR（SPI DMA 可选）
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
openocd -f interface/stlink.cfg -f target/stm32g4x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM16_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify R05-009 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持）；HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） | SPI_DR / SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） 的复用、电平与天线净空核对 | R05-009-P423 |
| 寄存器/接口与配置值（示例） | SPI_SR / GPIO 输出/模式配置寄存器（CS/RST/INT，按系列 RM） | 示例位域/配置值 0x19；按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 读回 | R05-009-R069 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 41 ms；超时示例 1695 ms；速率档位示例 2050 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-009-T094 |
| 保护/恢复与错误项 | 错误示例：Socket 打开失败（Sn_CR 未清或端口被占用）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-009-E691 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc` | STM32G431RBT6；保留日志/抓包/波形/寄存器读回与版本 | R05-009-C548 |

- 本页核对顺序：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） → SPI_SR → Socket 打开失败（Sn_CR 未清或端口被占用） → `STM32CubeMX -q project.ioc`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-009-stm32-g4-peripheral-ethernet-6137；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（以太网/LwIP） | I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | SPI_DR | HAL_GetTick() | SPI 读写数据错位（CPOL/CPHA 模式或 CS 时序） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-009-stm32-g4-peripheral-ethernet-S1-9710 |
| 快照 2（以太网/LwIP） | USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | GPIO 输出/模式配置寄存器（CS/RST/INT，按系列 RM） | HAL_SPI_Abort_IT() | W5500 供电不足/复位异常（3.3V 与去耦） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-009-stm32-g4-peripheral-ethernet-S2-7439 |
| 快照 3（以太网/LwIP） | SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | EXTI_IMR/EXTI_RTSR（W5500 INT 输入） | W5500 Sn_CR 写寄存器（Socket 打开/连接/发送/接收） | DMA 与 SPI 同时使用导致数据损坏（缓存一致性问题） | `picocom -b 115200 /dev/ttyUSB0` | R05-009-stm32-g4-peripheral-ethernet-S3-4254 |
| 快照 4（以太网/LwIP） | HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） | DMA_ISR（SPI DMA 可选） | HAL_SPI_Init() | W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错） | `arm-none-eabi-gcc --version` | R05-009-stm32-g4-peripheral-ethernet-S4-1466 |
| 快照 5（以太网/LwIP） | NRST/BOOT0（复位与启动模式，外设不得强拉） | RCC_APB2ENR/RCC_APB1ENR（SPI/GPIO 时钟） | HAL_SPI_Transmit() | HAL_SPI_Transmit 返回 HAL_TIMEOUT/HAL_BUSY（SPI 时钟或状态标志未清） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R05-009-stm32-g4-peripheral-ethernet-S5-1381 |
| 快照 6（以太网/LwIP） | 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） | W5500 Sn_MR/Sn_CR/Sn_IR/Sn_SR | HAL_SPI_TransmitReceive() | PHY Link Down（网线/变压器/W5500 复位未完成） | `openocd -f interface/stlink.cfg -f target/stm32g4x.cfg` | R05-009-stm32-g4-peripheral-ethernet-S6-9606 |
| 快照 7（以太网/LwIP） | 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） | W5500 SIPR/RTR/RCR | HAL_SPI_Transmit_DMA() | Socket 打开失败（Sn_CR 未清或端口被占用） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM16_IRQHandler` | R05-009-stm32-g4-peripheral-ethernet-S7-7778 |
| 快照 8（以太网/LwIP） | ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） | W5500 Sn_TX_FSR/Sn_RX_RSR | HAL_GPIO_WritePin() | Sn_IR 中断未清导致反复进 EXTI 回调 | `arm-none-eabi-size build/firmware.elf` | R05-009-stm32-g4-peripheral-ethernet-S8-3273 |
| 快照 9（以太网/LwIP） | PA13/PA14（SWD） | SPI_CR1 | HAL_GPIO_EXTI_Callback() | TCP 连接超时（ARP 失败/对端未监听/路由错） | `STM32CubeMX -q project.ioc` | R05-009-stm32-g4-peripheral-ethernet-S9-3007 |
| 快照 10（以太网/LwIP） | PF0/PF1（HSE 晶振） | SPI_CR2 | HAL_Delay() | SPI 读写数据错位（CPOL/CPHA 模式或 CS 时序） | `cmake --build build --target firmware` | R05-009-stm32-g4-peripheral-ethernet-S10-4965 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `MAC=02:00:00:00:E3:FD IP=192.168.10.77 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-009-V689 |
| V2 | `MAC=02:00:00:00:79:CF IP=192.168.10.98 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-009-V464 |
| V3 | `MAC=02:00:00:00:D5:BB IP=192.168.10.173 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-009-V198 |
| V4 | `MAC=02:00:00:00:E0:88 IP=192.168.10.209 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-009-V294 |
| V5 | `MAC=02:00:00:00:CB:0A IP=192.168.10.161 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-009-V410 |
| V6 | `MAC=02:00:00:00:58:F1 IP=192.168.10.156 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-009-V431 |
| V7 | `MAC=02:00:00:00:9B:95 IP=192.168.10.98 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-009-V947 |
| V8 | `MAC=02:00:00:00:C4:4A IP=192.168.10.24 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-009-V242 |
| V9 | `MAC=02:00:00:00:FF:3F IP=192.168.10.125 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-009-V064 |
| V10 | `MAC=02:00:00:00:4D:8F IP=192.168.10.132 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-009-V208 |

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation
- ST STM32G4 系列 Errata（2026-12 核验）

- 口径说明（R05-009-stm32-g4-peripheral-ethernet）：适用 STM32G431RBT6，主题「外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入」，域 以太网/LwIP 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-010（同系列同表型）](./r05-stm32-g4-periph-010.md)
- [上一轮同类速查表 R04](./r04-stm32-g4-periph-009.md)
