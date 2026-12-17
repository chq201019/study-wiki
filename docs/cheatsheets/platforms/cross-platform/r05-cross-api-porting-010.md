---
title: "跨平台 API 对照｜STM32G4 ↔ nRF52 移植/验证速查表：从 STM32G4 迁到 nRF52——外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继（R05-010）"
description: "STM32G4 ↔ nRF52 移植/验证速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继；适用 STM32G4 ↔ nRF52 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-api"
  - "topic/lorawan"
  - "lorawan"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-api"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G4 ↔ nRF52 / STM32G4 ↔ nRF52 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
---

# 跨平台 API 对照｜STM32G4 ↔ nRF52 移植/验证速查表：从 STM32G4 迁到 nRF52——外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继（R05-010）

> **适用型号/版本**：STM32G4 ↔ nRF52（代表：STM32G4 ↔ nRF52）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-010 ｜ **本页**：R05-010-cross-api-porting-lorawan

## 适用范围与版本

- 适用型号：STM32G4 ↔ nRF52
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP） / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM） / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继
- 能力口径A：STM32G4 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 能力口径B：nRF52 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：移植/验证（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本页编号：R05-010-cross-api-porting-lorawan

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32G4 平台迁到 nRF52 平台**：本篇比较 STM32G4 与 nRF52 在「外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继」（LoRaWAN/Sub-GHz）上的实现差异，核验日期 2026-12-16，本篇编号 R05-010-cross-api-porting-lorawan；源 SDK 基线 STM32CubeG4 v1.6.x，目标 SDK 基线 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，源文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual，目标文档 nRF52840 Product Specification v1.11。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：STM32G4：经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力。（STM32G4 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；nRF52：无片内 Sub-GHz 射频，本篇按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估。（nRF52 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 SPI_SR 与 gpio_pin_configure() 分别来自源/目标，逐项校验后再动手改写。
3. **引脚/天线/电平/供电对照**：STM32G4：NRST/BOOT0（复位与启动模式，外设不得强拉）；3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地）。nRF52：P0.05–P0.08（GPIOTE/普通 IO）；P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭）。STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；建立逐引脚映射表，查验 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：STM32G4：GPIO 输出/模式设置寄存器（CS/RESET/BUSY/DIO1，按系列 RM）；EXTI_IMR/EXTI_RTSR（DIO1 中断）。nRF52：SX1262 SetDioIrqParams/GetIrqStatus/ClearIrqStatus；SX1262 SetPaConfig/SetPacketParams/SetModulationParams。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：STM32G4：HAL_GPIO_EXTI_Callback()；HAL_UART_Transmit()；命令 `echo verify`。nRF52：RADIO_SET_STANDBY；RADIO_SET_RF_FREQUENCY；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档比对。
6. **协议栈/安全/缓冲与迁移对照表运用方法**：STM32G4：外接 LoRa 模组时 SPI 模式 0、时钟先低后高复验，RESET 拉低保持后释放并等待 BUSY 变低，DIO1 接 EXTI 下降沿触发收发完成；nRF52：LoRaWAN 按地区频段与占空比运行，OTAA 入网保存会话，Class A 遵循上行后开窗。对照表 5 行给出引脚/控制器/API/错误/复验维度，查验卡与示例向量带 R05-010-cross-api-porting-lorawan 定位码；先按 联调前复核 SPI_SR 与 gpio_pin_configure() 建立差异清单，再按行复验，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉比对**：除本域 LoRaWAN/Sub-GHz 外，迁移还要比对 Wi-Fi/802.11（Wi-Fi）：STM32G4 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeG4 v1.6.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；nRF52 无片内 Wi-Fi，本篇按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF52 系列内置 2.4 GHz BLE 射频；BLE/蓝牙低功耗（BLE）：STM32G4 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；nRF52 内置 2.4 GHz BLE 射频（nRF52 系列内置 2.4 GHz BLE 射频；nRF52840/52833 并支持 802.15.4（Thread/Zigbee），nRF52832/52810 仅 BLE、无 802.15.4；Wi-Fi/以太网/LoRaWAN 均按 UART/SPI 外接模组口径，不写成片内能力。），运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计；以太网/LwIP（以太网）：STM32G4 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeG4 v1.6.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；nRF52 无内置以太网 MAC，本篇按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；Thread/Zigbee/802.15.4（Thread）：STM32G4 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；nRF52 内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 设定），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；射频与 BLE 共用 2.4 GHz 需按 NCS 共存设定；MQTT/HTTP/应用协议（MQTT）：STM32G4 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeG4 v1.6.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本篇以 AT 状态机为主线；nRF52 BLE 侧可做网关桥接；MQTT 会话、QoS、Keep Alive 与重连由应用/Zephyr MQTT 库管理；TLS/DTLS/安全连接（TLS）：STM32G4 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设定），主控负责时间同步、证书槽位设定与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；nRF52 在 Zephyr + OpenThread/Thread 上运用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；nRF 型号硬件加密加速与 PSA Crypto 按 NCS 设定；TCP/UDP/IP/网络调试（TCP/UDP）：STM32G4 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeG4 v1.6.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连；nRF52 在 Zephyr 上运用 BSD socket/zsock API 经 Thread IPv6 或外接网络接口通信，OpenThread 提供 IPv6/UDP/CoAP，BLE 可做配网/诊断通道；Zephyr net_if/net_mgmt 管理接口状态与路由，低功耗模式按 NCS 设定。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：STM32G4：BLE 透传模组（USART TX/RX + EN/INT）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）。nRF52：ESP-AT Wi-Fi 模组（UARTE TX/RX）；SX1262 LoRa 模组（SPIM + RESET/BUSY/DIO1）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：STM32G4：天线匹配差导致距离短/驻波高；AT 模组响应解析错（CRLF/超时/事件缓冲）；SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电）。nRF52：天线驻波/净空差导致距离短；UARTE AT 模组响应解析错（CRLF/超时/缓冲）；SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：STM32G4：LoRaWAN 需按地区频段与占空比调度，OTAA 入网后保存 DevAddr/会话密钥，Class A 上行后开 RX1/RX2；nRF52：若用 AT 模组则通过 UARTE 发 AT+JOIN/AT+SEND 并按行解析事件，天线 50 Ω 匹配与净空按模组规格书。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 与目标 SDK 版本比对勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 nRF52 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 STM32G4 与 nRF52 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-010-cross-api-porting-lorawan；源侧 STM32G4 根据 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR） 与 ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 nRF52 根据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 对照维度 | STM32G4 做法/事实 | nRF52 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | STM32G4：NRST/BOOT0（复位与启动模式，外设不得强拉） | nRF52：P0.05–P0.08（GPIOTE/普通 IO） | 按「外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继」逐项改写并回归；先查 STM32G4 与 nRF52 的协议能力口径，再执行验证步骤（R05-010） |
| 控制器实例/寄存器/接口 | STM32G4：GPIO 输出/模式配置寄存器（CS/RESET/BUSY/DIO1，按系列 RM） | nRF52：SX1262 SetDioIrqParams/GetIrqStatus/ClearIrqStatus | 按「外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继」逐项改写并回归；先查 STM32G4 与 nRF52 的协议能力口径，再执行验证步骤（R05-010） |
| API/命令/工具链 | STM32G4：HAL_GPIO_EXTI_Callback() | nRF52：RADIO_SET_STANDBY | 按「外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继」逐项改写并回归；先查 STM32G4 与 nRF52 的协议能力口径，再执行验证步骤（R05-010） |
| 错误码/重试/日志 | STM32G4：天线匹配差导致距离短/驻波高 | nRF52：天线驻波/净空差导致距离短 | 按「外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继」逐项改写并回归；先查 STM32G4 与 nRF52 的协议能力口径，再执行验证步骤（R05-010） |
| 固件/安全/验证与回归 | STM32G4：openocd -f interface/stlink.cfg -f target/stm32f4x.cfg | nRF52：west --version | 按「外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继」逐项改写并回归；先查 STM32G4 与 nRF52 的协议能力口径，再执行验证步骤（R05-010） |

## 命令 / 代码片段

### STM32G4 侧片段

```c
/* STM32Cube HAL · STM32G4 · STM32G4 · R05-010
 * 主题: 外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继 | SDK: STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x */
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

### nRF52 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · nRF52 · R05-010
 * 主题: 外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继 | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） */
#include <zephyr/kernel.h>
#include <zephyr/device.h>
#include <zephyr/drivers/uart.h>
#include <string.h>
static void r05_at_send(const struct device *dev, const char *s) {
    while (*s) { uart_poll_out(dev, *s++); }
}
void r05_uart_at(void) {
    const struct device *uart = DEVICE_DT_GET(DT_NODELABEL(uart0));
    if (!device_is_ready(uart)) return;
    r05_at_send(uart, "AT+JOIN\r\n");
    // 解析 OK/ERROR/事件，模组 EN/STATE 接 GPIO；接口与引脚见 SPIM0 CONFIG/ORC/ENABLE（接 SX1262）
}
```

## 使用与核验建议

阅读本篇后可按 STM32G4 ↔ nRF52 的「外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继」查验清单复核 STM32G4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） 与 nRF52：LoRaWAN Join 失败（频段/AppKey/网关/天线），以免把其他系列或旧版 SDK 的射频/协议设定套用到本篇对象。 本页给出从 STM32G4 平台迁到 nRF52 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-010 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-010-cross-api-porting-lorawan）。

## 易错点与边界条件

- nRF52：DIO1 中断未触发（IRQ 映射/GPIO 中断未清）（本表 R05-010-cross-api-porting-lorawan 观察项）。
- nRF52：LoRaWAN Join 失败（频段/AppKey/网关/天线）（本篇 R05-010-cross-api-porting-lorawan 观察项）。
- STM32G4：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电）（本篇 R05-010-cross-api-porting-lorawan 观察项）。
- 设置边界：STM32G4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） 与 nRF52：LoRaWAN Join 失败（频段/AppKey/网关/天线） 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设置，需按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 对照复位值与保留位。（本篇 R05-010-cross-api-porting-lorawan）
- 版本边界：R05-010-cross-api-porting-lorawan 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32G4 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 STM32G4 与 nRF52 的 LoRaWAN/Sub-GHz 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 STM32G4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） 的目标接口与 stm32-g4→nrf52 差异（R05-010-cross-api-porting-lorawan）。
- 步骤 2（控制器/寄存器/接口）：把源侧 GPIO 输出/模式配置寄存器（CS/RESET/BUSY/DIO1，按系列 RM） 改写为目标侧 SX1262 SetDioIrqParams/GetIrqStatus/ClearIrqStatus，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-010-cross-api-porting-lorawan）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 HAL_GPIO_EXTI_Callback() 改写为目标侧 RADIO_SET_STANDBY，重写连接/收发/重试/TLS 证书与 天线驻波/净空差导致距离短 的错误恢复（R05-010-cross-api-porting-lorawan）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west --version` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-010-cross-api-porting-lorawan）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 nRF52 版本、实测数据与遗留差异（R05-010-cross-api-porting-lorawan）。

## R05 无线/网络实作任务单（R05-010）

- 任务 A（STM32G4 ↔ nRF52）：围绕「外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继」在 STM32G4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） 上搭建最小复验，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并复核 `nRF52：RTC0/TIMER0 或低功耗时基（接收窗口调度）` 的读回值。
- 任务 B：以 nRF52：LoRaWAN Join 失败（频段/AppKey/网关/天线） 作交叉核对，对照 `STM32G4：SPI_CR1` 与 `STM32G4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）` 核对电平、天线/射频与协议状态标志，记录 R05-010 实测数据与日志。
- 任务 C：构造「nRF52：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电）」边界场景，按本表定位步骤排查并用 `picocom -b 115200 /dev/ttyUSB0` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32G4 ↔ nRF52｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：LoRaWAN/Sub-GHz（交叉八类）｜R05-010｜本表 R05-010-cross-api-porting-lorawan｜核验人/日期：______。

```bash
# R05-010 复核命令单 | STM32G4 ↔ nRF52 | STM32G4 ↔ nRF52
# 主题: 外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继 | 域: LoRaWAN/Sub-GHz | 焦点: STM32G4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）
west build -p always
west flash --erase
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --verify --reset
echo 'verify R05-010 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | STM32G4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）；STM32G4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | STM32G4：SPI_SR / nRF52：P0.11（按钮/普通 IO 常用） 的复用、电平与天线净空核对 | R05-010-P711 |
| 寄存器/接口与配置值（示例） | STM32G4：SPI_DR / nRF52：SPIM0 CONFIG/ORC/ENABLE（接 SX1262） | 示例位域/配置值 0x28；按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 读回 | R05-010-R604 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 89 ms；超时示例 1817 ms；速率档位示例 1750 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-010-T310 |
| 保护/恢复与错误项 | 错误示例：nRF52：LoRaWAN Join 失败（频段/AppKey/网关/天线）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-010-E387 |
| 复核命令与证据 | `minicom -D /dev/ttyACM0 -b 115200` | STM32G4 ↔ nRF52；保留日志/抓包/波形/寄存器读回与版本 | R05-010-C182 |

- 本页核对顺序：STM32G4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） → STM32G4：SPI_DR → nRF52：LoRaWAN Join 失败（频段/AppKey/网关/天线） → `minicom -D /dev/ttyACM0 -b 115200`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-010-cross-api-porting-lorawan-0738；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 nRF52：P0.11（按钮/普通 IO 常用）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（LoRaWAN/Sub-GHz） | STM32G4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | nRF52：SPIM0 CONFIG/ORC/ENABLE（接 SX1262） | nRF52：spi_transceive() | STM32G4：LoRaWAN Join 失败（频段/AppKey/网关/天线） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-010-cross-api-porting-lorawan-S1-4214 |
| 快照 2（LoRaWAN/Sub-GHz） | nRF52：P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | nRF52：SPIM0 数据与事务（按 Zephyr SPI API） | nRF52：gpio_pin_configure() | nRF52：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-010-cross-api-porting-lorawan-S2-1224 |
| 快照 3（LoRaWAN/Sub-GHz） | nRF52：P0.02（AIN0，SAADC 输入） | nRF52：GPIOTE/GPIO CS/RESET/BUSY/DIO1 | nRF52：gpio_pin_set() | nRF52：SX1262 BUSY 常高（复位时序/晶振/供电） | `picocom -b 115200 /dev/ttyUSB0` | R05-010-cross-api-porting-lorawan-S3-2600 |
| 快照 4（LoRaWAN/Sub-GHz） | nRF52：P0.05–P0.08（GPIOTE/普通 IO） | nRF52：CLOCK HFCLK 与低功耗时钟 | STM32G4：HAL_SPI_Init() | nRF52：DIO1 中断未触发（IRQ 映射/GPIO 中断未清） | `arm-none-eabi-gcc --version` | R05-010-cross-api-porting-lorawan-S4-8754 |
| 快照 5（LoRaWAN/Sub-GHz） | nRF52：P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | nRF52：RTC0/TIMER0 或低功耗时基（接收窗口调度） | STM32G4：HAL_SPI_TransmitReceive() | nRF52：LoRaWAN Join 失败（频段/AppKey/网关/天线） | `west build -p always` | R05-010-cross-api-porting-lorawan-S5-5627 |
| 快照 6（LoRaWAN/Sub-GHz） | nRF52：P0.11（按钮/普通 IO 常用） | STM32G4：SPI_CR1 | STM32G4：HAL_GPIO_WritePin() | STM32G4：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电） | `west flash --erase` | R05-010-cross-api-porting-lorawan-S6-2642 |
| 快照 7（LoRaWAN/Sub-GHz） | nRF52：P0.13–P0.16（LED/按键/DK 外设） | STM32G4：SPI_CR2 | STM32G4：HAL_GPIO_ReadPin() | STM32G4：SX1262 BUSY 常高（复位时序/晶振/供电） | `nrfjprog --eraseall` | R05-010-cross-api-porting-lorawan-S7-8877 |
| 快照 8（LoRaWAN/Sub-GHz） | STM32G4：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | STM32G4：SPI_SR | STM32G4：HAL_GPIO_EXTI_Callback() | STM32G4：DIO1 中断未触发（IRQ 映射/EXTI 配置/未清 IRQ） | `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | R05-010-cross-api-porting-lorawan-S8-4085 |
| 快照 9（LoRaWAN/Sub-GHz） | STM32G4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | STM32G4：SPI_DR | nRF52：spi_write() | STM32G4：LoRaWAN Join 失败（频段/AppKey/网关/天线） | `minicom -D /dev/ttyACM0 -b 115200` | R05-010-cross-api-porting-lorawan-S9-7841 |
| 快照 10（LoRaWAN/Sub-GHz） | STM32G4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | STM32G4：GPIO 输出/模式配置寄存器（CS/RESET/BUSY/DIO1，按系列 RM） | nRF52：spi_read() | nRF52：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电） | `cmake --build build --target firmware` | R05-010-cross-api-porting-lorawan-S10-0114 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `FREQ=863.3MHz SF=8 BW=125 DEVADDR=0x11AF` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-010-V841 |
| V2 | `FREQ=865.5MHz SF=7 BW=125 DEVADDR=0x1CB0` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-010-V926 |
| V3 | `FREQ=864.1MHz SF=7 BW=125 DEVADDR=0x23B5` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-010-V619 |
| V4 | `FREQ=863.1MHz SF=9 BW=125 DEVADDR=0x4BA8` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-010-V443 |
| V5 | `FREQ=863.7MHz SF=10 BW=125 DEVADDR=0x167A` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-010-V750 |
| V6 | `FREQ=863.2MHz SF=7 BW=125 DEVADDR=0x0FA3` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-010-V446 |
| V7 | `FREQ=864.9MHz SF=10 BW=125 DEVADDR=0xC2C1` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-010-V825 |
| V8 | `FREQ=865.5MHz SF=7 BW=125 DEVADDR=0x1D53` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-010-V978 |
| V9 | `FREQ=864.7MHz SF=11 BW=125 DEVADDR=0xFB39` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-010-V618 |
| V10 | `FREQ=863.5MHz SF=11 BW=125 DEVADDR=0xEEFF` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-010-V107 |

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4

- 口径说明（R05-010-cross-api-porting-lorawan）：适用 STM32G4 ↔ nRF52，主题「外接 LoRaWAN 模组（SX1262/AT）：LoRa 点对点/中继」，域 LoRaWAN/Sub-GHz 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-011（同系列同表型）](./r05-cross-api-porting-011.md)
- [上一轮同类速查表 R04](./r04-cross-api-porting-010.md)
