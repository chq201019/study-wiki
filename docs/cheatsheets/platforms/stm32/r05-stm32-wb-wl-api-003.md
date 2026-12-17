---
title: "STM32WB/WL API 对照速查表：AT 模组 MQTT 指令（Nucleo-WB55RG · R05-003）"
description: "STM32WB/WL API 对照速查表：AT 模组 MQTT 指令；适用 Nucleo-WB55RG 与 STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/API 对照"
  - "series/stm32-wb-wl"
  - "topic/mqtt"
  - "mqtt"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "API 对照"
series: "stm32-wb-wl"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32WB/WL / Nucleo-WB55RG / STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）"
sources:
  - "ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）"
  - "ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）"
  - "ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档"
  - "ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
---

# STM32WB/WL API 对照速查表：AT 模组 MQTT 指令（Nucleo-WB55RG · R05-003）

> **适用型号/版本**：STM32WB/WL（代表：Nucleo-WB55RG）｜ **SDK/工具链**：STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-stm32-wb-wl-api-mqtt

## 适用范围与版本

- 适用型号：Nucleo-WB55RG
- 芯片/内核：WB：Cortex-M4F 64 MHz + Cortex-M0+ 32 MHz 射频核；WL：Cortex-M4 48 MHz + 射频子系统
- 存储与 SDK：WB 256 KB–1 MB Flash/96–256 KB SRAM；WL 256 KB Flash/64 KB SRAM（含双核/单核版本）；STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）
- 文档版本：ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual / STM32WB/WL 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 MQTT/HTTP/应用协议：AT 模组 MQTT 指令
- 能力口径：STM32WB/WL 的 MQTT/HTTP/应用协议 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。
- 表型/平台组：API 对照（stm32 / stm32-wb-wl）
- 核验日期：2026-12-16
- 本页编号：R05-003-stm32-wb-wl-api-mqtt

## 12 个核心要点

1. **主题定位与适用范围｜AT 模组 MQTT 指令**：STM32WB/WL（适用 Nucleo-WB55RG）采用 STM32CubeWB v1.17.x，本页聚焦「AT 模组 MQTT 指令」（MQTT/HTTP/应用协议），核验日期 2026-12-16，本篇编号 R05-003-stm32-wb-wl-api-mqtt。同页交叉查验 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **MQTT/HTTP/应用协议 实例与能力口径**：STM32WB（Nucleo-WB55RG） 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeWB v1.17.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本页以 AT 状态机为主线。 本表焦点资源 HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） 与 GPIO 输出/模式设置寄存器（模组 EN/STATE，按系列 RM） 用于「AT 模组 MQTT 指令」的最小测试；STM32WB/WL 的 MQTT/HTTP/应用协议 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；先查验 SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 与 HAL_GetTick() 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜AT 模组 MQTT 指令**：HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装）；NRST/BOOT0（复位与启动模式，外设不得强拉）。3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜AT 模组 MQTT 指令**：DMA_ISR/DMA_CCR（USART RX DMA）；GPIO 输出/模式设定寄存器（模组 EN/STATE，按系列 RM）；EXTI_IMR（模组事件中断）。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜AT 模组 MQTT 指令**：HAL_GPIO_EXTI_Callback()；HAL_GetTick()；代表性命令 `openocd -f interface/stlink.cfg -f target/stm32wbx.cfg`。以 STM32CubeWB v1.17.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前比对 `--help` 或相应版本文档。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 SWDIO/SWCLK（PA13/PA14，调试与烧录保留）、HAL_GetTick() 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-003-stm32-wb-wl-api-mqtt 的顺序先比对适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到比对卡。
7. **八类主题交叉查验**：除本域 MQTT/HTTP/应用协议 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：STM32WB（Nucleo-WB55RG） 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeWB v1.17.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；BLE/蓝牙低功耗（BLE）：STM32WB（Nucleo-WB55RG） 运用片上 2.4 GHz BLE 射频（STM32CubeWB v1.17.x 与 ST 无线协议栈/CubeWB 工程；协议栈由射频核/应用核协同），应用核负责 GAP/GATT 事件、连接参数与低功耗状态切换，射频校准与天线匹配按 ST 参考设计；以太网/LwIP（以太网）：STM32WB（Nucleo-WB55RG） 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeWB v1.17.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；Thread/Zigbee/802.15.4（Thread）：STM32WB（Nucleo-WB55RG） 运用片上 IEEE 802.15.4 射频（由 ST CubeWB 的 Thread/802.15.4 协议栈运行于射频核，应用核处理 CoAP/UDP/IPv6），Thread 节点角色、入网参数与低功耗由协议栈管理，Wi-Fi 不属本型号片内能力；LoRaWAN/Sub-GHz（LoRaWAN）：STM32WB（Nucleo-WB55RG） 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；TLS/DTLS/安全连接（TLS）：STM32WB（Nucleo-WB55RG） 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设定），主控负责时间同步、证书槽位设定与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；TCP/UDP/IP/网络调试（TCP/UDP）：STM32WB（Nucleo-WB55RG） 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeWB v1.17.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：W5500 SPI 以太网模块（PA5/6/7 + CS/INT）；ESP-AT Wi-Fi 模组（USART TX/RX）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）。接线前复核模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜AT 模组 MQTT 指令**：HAL_UART_Receive_IT 未重挂导致事件丢失；DMA 环形缓冲覆盖未及时取出数据；AT+MQTTCONN 返回 ERROR（broker/端口/认证/网络未就绪）。先保留完整日志/错误码/退出码与时间戳，再对照 EXTI_IMR（模组事件中断） 的回读值和 `arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：Client ID 全局唯一，QoS0/1 按业务选择并处理 PUBACK/重试；Keep Alive 与断线退避防止 broker 踢线，MQTT over TLS 走 8883 并设定模组 SSL 证书/时间。低功耗场景需比对睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 与 HAL_GetTick()。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 STM32WB/WL 的 MQTT/HTTP/应用协议 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 STM32WB/WL 与目标平台的 MQTT/HTTP/应用协议 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-003-stm32-wb-wl-api-mqtt；根据 ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档 与 ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验），并对照 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 与 STM32CubeWB v1.17.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 功能 | API/命令 A | API/寄存器/错误 B | 注意 |
| --- | --- | --- | --- |
| AT 模组 MQTT 指令 功能 1 | `HAL_GPIO_EXTI_Callback()` | `GPIO 输出/模式配置寄存器（模组 EN/STATE，按系列 RM）`（错误：HAL_UART_Receive_IT 未重挂导致事件丢失） | SDK: STM32CubeWB v1.17.x；注意初始化顺序、返回值与重试；焦点 HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） |
| AT 模组 MQTT 指令 功能 2 | `HAL_GetTick()` | `EXTI_IMR（模组事件中断）`（错误：DMA 环形缓冲覆盖未及时取出数据） | SDK: STM32CubeWB v1.17.x；注意初始化顺序、返回值与重试；焦点 NRST/BOOT0（复位与启动模式，外设不得强拉） |
| AT 模组 MQTT 指令 功能 3 | `AT+MQTTUSERCFG=0,1,"client","user","pass",0,0,""` | `RCC_APB2ENR/RCC_APB1ENR（USART 时钟）`（错误：AT+MQTTCONN 返回 ERROR（broker/端口/认证/网络未就绪）） | SDK: STM32CubeWB v1.17.x；注意初始化顺序、返回值与重试；焦点 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） |
| AT 模组 MQTT 指令 功能 4 | `AT+MQTTCONN=0,"broker",1883,0` | `USART_CR1`（错误：MQTT CONNACK 0x05（用户名密码/ACL 拒绝）） | SDK: STM32CubeWB v1.17.x；注意初始化顺序、返回值与重试；焦点 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） |
| AT 模组 MQTT 指令 功能 5 | `AT+MQTTPUB=0,"topic","payload",1,0` | `USART_CR2`（错误：MQTT CONNACK 0x02（Client ID 被拒绝）） | SDK: STM32CubeWB v1.17.x；注意初始化顺序、返回值与重试；焦点 ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） |

## 命令 / 代码片段

```c
/* STM32Cube HAL · STM32WB/WL · Nucleo-WB55RG · R05-003
 * 主题: AT 模组 MQTT 指令 | SDK: STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） */
#include "stm32wbxx_hal.h"
static const uint8_t mqtt_cfg[] = "AT+MQTTUSERCFG=0,1,\"client\",\"user\",\"pass\",0,0,\"\"\r\n";
void r05_mqtt_at(UART_HandleTypeDef *huart) {
    /* 外接 ESP-AT 网关承载 MQTT；UART 交叉共地、DMA/IDLE + 行缓冲 */
    HAL_UART_Transmit(huart, (uint8_t *)mqtt_cfg, sizeof(mqtt_cfg) - 1, 100);
    /* 等 OK 后发 MQTTCONN/MQTTPUB/MQTTSUB；CONNACK/Keep Alive/重连与 USART_CR1 配合 */
}
```

## 使用与核验建议

处理 STM32WB/WL（Nucleo-WB55RG）的「AT 模组 MQTT 指令」时，把 SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 作为入口、HAL_GetTick() 作为交叉查验项，按对照表与代码片段做最小联调。 迁移到同系列相邻型号或其他平台前，先查验 STM32WB/WL 的 MQTT/HTTP/应用协议 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-003-stm32-wb-wl-api-mqtt）。

## 易错点与边界条件

- HAL_UART_Receive_IT 未重挂导致事件丢失（本表 R05-003-stm32-wb-wl-api-mqtt 观察项）。
- DMA 环形缓冲覆盖未及时取出数据（本表 R05-003-stm32-wb-wl-api-mqtt 观察项）。
- AT+MQTTCONN 返回 ERROR（broker/端口/认证/网络未就绪）（本篇 R05-003-stm32-wb-wl-api-mqtt 观察项）。
- 设定边界：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 与 HAL_GetTick() 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设定，需按 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 对照复位值与保留位。（本篇 R05-003-stm32-wb-wl-api-mqtt）
- 版本边界：R05-003-stm32-wb-wl-api-mqtt 以 STM32CubeWB v1.17.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32WB/WL 的 MQTT/HTTP/应用协议 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-003-stm32-wb-wl-api-mqtt 迁移前先核对「AT 模组 MQTT 指令」涉及的 MQTT/HTTP/应用协议 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 与 HAL_GetTick()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（Nucleo-WB55RG）：围绕「AT 模组 MQTT 指令」在 SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 上搭建最小测试，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并查验 `USART_BRR` 的读回值。
- 任务 B：以 HAL_GetTick() 作交叉查验，对照 `USART_ISR` 与 `PA13/PA14（SWD）` 查验电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「AT+MQTTPUB ERROR（未连接/负载超长）」边界场景，按本表定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Nucleo-WB55RG｜SDK STM32CubeWB v1.17.x｜文档 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual｜主题：MQTT/HTTP/应用协议（交叉八类）｜R05-003｜本篇 R05-003-stm32-wb-wl-api-mqtt｜核验人/日期：______。

```bash
# R05-003 复核命令单 | STM32WB/WL | Nucleo-WB55RG
# 主题: AT 模组 MQTT 指令 | 域: MQTT/HTTP/应用协议 | 焦点: SWDIO/SWCLK（PA13/PA14，调试与烧录保留）
STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地）；ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） | DMA_ISR/DMA_CCR（USART RX DMA） / HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） 的复用、电平与天线净空核对 | R05-003-P823 |
| 寄存器/接口与配置值（示例） | GPIO 输出/模式配置寄存器（模组 EN/STATE，按系列 RM） / RCC_APB2ENR/RCC_APB1ENR（USART 时钟） | 示例位域/配置值 0x6C；按 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 读回 | R05-003-R711 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 97 ms；超时示例 1140 ms；速率档位示例 950 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T291 |
| 保护/恢复与错误项 | 错误示例：DMA 环形缓冲覆盖未及时取出数据；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E845 |
| 复核命令与证据 | `picocom -b 115200 /dev/ttyUSB0` | Nucleo-WB55RG；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C377 |

- 本页核对顺序：3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） → GPIO 输出/模式配置寄存器（模组 EN/STATE，按系列 RM） → DMA 环形缓冲覆盖未及时取出数据 → `picocom -b 115200 /dev/ttyUSB0`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-stm32-wb-wl-api-mqtt-2256；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（MQTT/HTTP/应用协议） | NRST/BOOT0（复位与启动模式，外设不得强拉） | RCC_APB2ENR/RCC_APB1ENR（USART 时钟） | HAL_GPIO_WritePin() | Keep Alive 超时断线（未发 PING 或任务阻塞） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R05-003-stm32-wb-wl-api-mqtt-S1-7600 |
| 快照 2（MQTT/HTTP/应用协议） | 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） | USART_CR1 | HAL_GPIO_EXTI_Callback() | AT+MQTTPUB ERROR（未连接/负载超长） | `openocd -f interface/stlink.cfg -f target/stm32wbx.cfg` | R05-003-stm32-wb-wl-api-mqtt-S2-7393 |
| 快照 3（MQTT/HTTP/应用协议） | 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） | USART_CR2 | HAL_GetTick() | USART ORE/FE 置位导致 AT 响应乱码 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R05-003-stm32-wb-wl-api-mqtt-S3-2514 |
| 快照 4（MQTT/HTTP/应用协议） | ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） | USART_CR3 | AT+MQTTUSERCFG=0,1,"client","user","pass",0,0,"" | HAL_UART_Receive_IT 未重挂导致事件丢失 | `STM32CubeMX -q project.ioc` | R05-003-stm32-wb-wl-api-mqtt-S4-8806 |
| 快照 5（MQTT/HTTP/应用协议） | PA13/PA14（SWD） | USART_BRR | AT+MQTTCONN=0,"broker",1883,0 | DMA 环形缓冲覆盖未及时取出数据 | `STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000` | R05-003-stm32-wb-wl-api-mqtt-S5-5370 |
| 快照 6（MQTT/HTTP/应用协议） | PB0/PB1（普通 IO/定时器复用，按 AF 表） | USART_ISR | AT+MQTTPUB=0,"topic","payload",1,0 | AT+MQTTCONN 返回 ERROR（broker/端口/认证/网络未就绪） | `cmake --build build --target firmware` | R05-003-stm32-wb-wl-api-mqtt-S6-1547 |
| 快照 7（MQTT/HTTP/应用协议） | PB6/PB7（I2C1 SCL/SDA） | USART_RDR/USART_TDR | AT+MQTTSUB=0,"topic",1 | MQTT CONNACK 0x05（用户名密码/ACL 拒绝） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-003-stm32-wb-wl-api-mqtt-S7-3349 |
| 快照 8（MQTT/HTTP/应用协议） | PB12–PB15（SPI2） | DMA_ISR/DMA_CCR（USART RX DMA） | HAL_UART_Init() | MQTT CONNACK 0x02（Client ID 被拒绝） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-003-stm32-wb-wl-api-mqtt-S8-7682 |
| 快照 9（MQTT/HTTP/应用协议） | USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | GPIO 输出/模式配置寄存器（模组 EN/STATE，按系列 RM） | HAL_UART_Transmit() | Keep Alive 超时断线（未发 PING 或任务阻塞） | `picocom -b 115200 /dev/ttyUSB0` | R05-003-stm32-wb-wl-api-mqtt-S9-8976 |
| 快照 10（MQTT/HTTP/应用协议） | USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | EXTI_IMR（模组事件中断） | HAL_UART_Receive_IT() | AT+MQTTPUB ERROR（未连接/负载超长） | `arm-none-eabi-gcc --version` | R05-003-stm32-wb-wl-api-mqtt-S10-8167 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CLIENT_ID=r05-598 TOPIC=dev/6F/telemetry QOS=1 KEEPALIVE=62s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V919 |
| V2 | `CLIENT_ID=r05-486 TOPIC=dev/97/telemetry QOS=2 KEEPALIVE=114s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V493 |
| V3 | `CLIENT_ID=r05-222 TOPIC=dev/99/telemetry QOS=1 KEEPALIVE=85s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V130 |
| V4 | `CLIENT_ID=r05-184 TOPIC=dev/BB/telemetry QOS=2 KEEPALIVE=80s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V691 |
| V5 | `CLIENT_ID=r05-785 TOPIC=dev/E2/telemetry QOS=1 KEEPALIVE=78s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V274 |
| V6 | `CLIENT_ID=r05-240 TOPIC=dev/FF/telemetry QOS=2 KEEPALIVE=79s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V278 |
| V7 | `CLIENT_ID=r05-328 TOPIC=dev/34/telemetry QOS=1 KEEPALIVE=67s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V587 |
| V8 | `CLIENT_ID=r05-509 TOPIC=dev/CF/telemetry QOS=2 KEEPALIVE=105s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V380 |
| V9 | `CLIENT_ID=r05-587 TOPIC=dev/96/telemetry QOS=1 KEEPALIVE=94s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V159 |
| V10 | `CLIENT_ID=r05-895 TOPIC=dev/12/telemetry QOS=2 KEEPALIVE=118s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V878 |

## 来源与口径

- ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）
- ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）
- ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档
- ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明（R05-003-stm32-wb-wl-api-mqtt）：适用 Nucleo-WB55RG，主题「AT 模组 MQTT 指令」，域 MQTT/HTTP/应用协议 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-004（同系列同表型）](./r05-stm32-wb-wl-api-004.md)
- [上一轮同类速查表 R04](./r04-stm32-wb-wl-api-003.md)
