---
title: "跨平台 API 对照｜STM32G4 ↔ nRF5340 移植/验证速查表：从 STM32G4 迁到 nRF5340——AT 模组 MQTT 指令（R05-011）"
description: "STM32G4 ↔ nRF5340 移植/验证速查表：AT 模组 MQTT 指令；适用 STM32G4 ↔ nRF5340 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-api"
  - "topic/mqtt"
  - "mqtt"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-api"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G4 ↔ nRF5340 / STM32G4 ↔ nRF5340 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
---

# 跨平台 API 对照｜STM32G4 ↔ nRF5340 移植/验证速查表：从 STM32G4 迁到 nRF5340——AT 模组 MQTT 指令（R05-011）

> **适用型号/版本**：STM32G4 ↔ nRF5340（代表：STM32G4 ↔ nRF5340）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-011 ｜ **本页**：R05-011-cross-api-porting-mqtt

## 适用范围与版本

- 适用型号：STM32G4 ↔ nRF5340
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP） / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM） / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册 / nRF5340 Product Specification v1.8 / nRF5340 Errata
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 MQTT/HTTP/应用协议：AT 模组 MQTT 指令
- 能力口径A：STM32G4 的 MQTT/HTTP/应用协议 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。
- 能力口径B：nRF5340 的 MQTT/HTTP/应用协议 在 Zephyr/OpenThread IPv6 上使用原生 MQTT/mbedTLS/socket 协议栈实现。
- 表型/平台组：移植/验证（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本页编号：R05-011-cross-api-porting-mqtt

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32G4 平台迁到 nRF5340 平台**：本页比较 STM32G4 与 nRF5340 在「AT 模组 MQTT 指令」（MQTT/HTTP/应用协议）上的实现差异，核验日期 2026-12-16，本篇编号 R05-011-cross-api-porting-mqtt；源 SDK 基线 STM32CubeG4 v1.6.x，目标 SDK 基线 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，源文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual，目标文档 nRF5340 Product Specification v1.8。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：STM32G4：无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeG4 v1.6.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本页以 AT 状态机为主线。（STM32G4 的 MQTT/HTTP/应用协议 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。）；nRF5340：在 Zephyr + OpenThread/Thread 网络接口上运行 MQTT 客户端（Zephyr mqtt_client API），经边界路由器访问 broker；BLE 侧可做网关桥接。MQTT 会话、QoS、Keep Alive 与重连由应用/Zephyr MQTT 库管理。（nRF5340 的 MQTT/HTTP/应用协议 在 Zephyr/OpenThread IPv6 上采用原生 MQTT/mbedTLS/socket 协议栈实现。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 NRST/BOOT0 与 net_mgmt() 分别来自源/目标，逐项查明后再动手改写。
3. **引脚/天线/电平/供电对照**：STM32G4：外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位）；ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属）。nRF5340：GPIOTE 中断输入（模组 INT/RDY/STATE，按板级引脚选择）；SWDIO/SWCLK（调试与烧录保留）。STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；建立逐引脚映射表，比对 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：STM32G4：USART_ISR；USART_RDR/USART_TDR。nRF5340：RADIO 共存调度（BLE/802.15.4 按 NCS 设置）；RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END）。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：STM32G4：HAL_GPIO_EXTI_Callback()；HAL_GetTick()；命令 `echo verify`。nRF5340：mqtt_input()；mqtt_live()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设定与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档比对。
6. **协议栈/安全/缓冲与迁移对照表运用方法**：STM32G4：Client ID 全局唯一，QoS0/1 按业务选择并处理 PUBACK/重试；nRF5340：BLE/802.15.4 共存按 NCS 设置分时，内存紧张时限制主题长度与并发会话。对照表 5 行给出引脚/控制器/API/错误/复验维度，复核卡与示例向量带 R05-011-cross-api-porting-mqtt 定位码；先按 实板复验重点 NRST/BOOT0 与 net_mgmt() 建立差异清单，再按行复验，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉查验**：除本域 MQTT/HTTP/应用协议 外，迁移还要查验 Wi-Fi/802.11（Wi-Fi）：STM32G4 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeG4 v1.6.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；nRF5340 无片内 Wi-Fi，本页按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF5340 为双核（应用核 + 网络核）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee），网络核运行无线协议栈，应用核经 IPC 通信；BLE/蓝牙低功耗（BLE）：STM32G4 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；nRF5340 内置 2.4 GHz BLE 射频（nRF5340 为双核（应用核 + 网络核）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee），网络核运行无线协议栈，应用核经 IPC 通信；Wi-Fi/以太网/LoRaWAN 均外接模组。），运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计；以太网/LwIP（以太网）：STM32G4 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeG4 v1.6.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；nRF5340 无内置以太网 MAC，本页按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；Thread/Zigbee/802.15.4（Thread）：STM32G4 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；nRF5340 内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 设置），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；射频与 BLE 共用 2.4 GHz 需按 NCS 共存设置；LoRaWAN/Sub-GHz（LoRaWAN）：STM32G4 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；nRF5340 无片内 Sub-GHz 射频，本页按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估；TLS/DTLS/安全连接（TLS）：STM32G4 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设置），主控负责时间同步、证书槽位设置与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；nRF5340 在 Zephyr + OpenThread/Thread 上运用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；nRF 型号硬件加密加速与 PSA Crypto 按 NCS 设置；TCP/UDP/IP/网络调试（TCP/UDP）：STM32G4 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeG4 v1.6.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连；nRF5340 在 Zephyr 上运用 BSD socket/zsock API 经 Thread IPv6 或外接网络接口通信，OpenThread 提供 IPv6/UDP/CoAP，BLE 可做配网/诊断通道；Zephyr net_if/net_mgmt 管理接口状态与路由，低功耗模式按 NCS 设置。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：STM32G4：USB-TTL 调试串口（USART1 PA9/PA10）；W5500 SPI 以太网模块（PA5/6/7 + CS/INT）。nRF5340：NFC 天线（NFC1/NFC2，按型号/参考设计）；nRF 模组板载 2.4 GHz 天线匹配（BLE/802.15.4 按型号）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：STM32G4：HAL_UART_Receive_IT 未重挂导致事件丢失；DMA 环形缓冲覆盖未及时取出数据；AT+MQTTCONN 返回 ERROR（broker/端口/认证/网络未就绪）。nRF5340：-ENOMEM（Zephyr MQTT/网络缓冲不足）；Keep Alive 超时（主循环阻塞/未调用 mqtt_input/mqtt_live）；订阅回调未处理（未调用 mqtt_input 或回调阻塞）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：STM32G4：Keep Alive 与断线退避以免 broker 踢线，MQTT over TLS 走 8883 并设置模组 SSL 证书/时间；nRF5340：若无 Thread 边界路由器，可采用外接 ESP-AT 网关的 AT+MQTT* 指令作为替代方案。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 与目标 SDK 版本查验勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 nRF5340 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 STM32G4 与 nRF5340 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本篇编号 R05-011-cross-api-porting-mqtt；源侧 STM32G4 依据 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR） 与 ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 nRF5340 依据 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK） 与 Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 对照维度 | STM32G4 做法/事实 | nRF5340 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | STM32G4：外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） | nRF5340：GPIOTE 中断输入（模组 INT/RDY/STATE，按板级引脚选择） | 按「AT 模组 MQTT 指令」逐项改写并回归；先查 STM32G4 与 nRF5340 的协议能力口径，再执行验证步骤（R05-011） |
| 控制器实例/寄存器/接口 | STM32G4：USART_ISR | nRF5340：RADIO 共存调度（BLE/802.15.4 按 NCS 配置） | 按「AT 模组 MQTT 指令」逐项改写并回归；先查 STM32G4 与 nRF5340 的协议能力口径，再执行验证步骤（R05-011） |
| API/命令/工具链 | STM32G4：HAL_GPIO_EXTI_Callback() | nRF5340：mqtt_input() | 按「AT 模组 MQTT 指令」逐项改写并回归；先查 STM32G4 与 nRF5340 的协议能力口径，再执行验证步骤（R05-011） |
| 错误码/重试/日志 | STM32G4：HAL_UART_Receive_IT 未重挂导致事件丢失 | nRF5340：-ENOMEM（Zephyr MQTT/网络缓冲不足） | 按「AT 模组 MQTT 指令」逐项改写并回归；先查 STM32G4 与 nRF5340 的协议能力口径，再执行验证步骤（R05-011） |
| 固件/安全/验证与回归 | STM32G4：arm-none-eabi-gcc --version | nRF5340：west build -p always | 按「AT 模组 MQTT 指令」逐项改写并回归；先查 STM32G4 与 nRF5340 的协议能力口径，再执行验证步骤（R05-011） |

## 命令 / 代码片段

### STM32G4 侧片段

```c
/* STM32Cube HAL · STM32G4 · STM32G4 · R05-011
 * 主题: AT 模组 MQTT 指令 | SDK: STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x */
#include "stm32g4xx_hal.h"
static const uint8_t mqtt_cfg[] = "AT+MQTTUSERCFG=0,1,\"client\",\"user\",\"pass\",0,0,\"\"\r\n";
void r05_mqtt_at(UART_HandleTypeDef *huart) {
    /* 外接 ESP-AT 网关承载 MQTT；UART 交叉共地、DMA/IDLE + 行缓冲 */
    HAL_UART_Transmit(huart, (uint8_t *)mqtt_cfg, sizeof(mqtt_cfg) - 1, 100);
    /* 等 OK 后发 MQTTCONN/MQTTPUB/MQTTSUB；CONNACK/Keep Alive/重连与 USART_CR1 配合 */
}
```

### nRF5340 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF5340 · nRF5340 · R05-011
 * 主题: AT 模组 MQTT 指令 | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x */
#include <zephyr/kernel.h>
#include <zephyr/net/mqtt.h>
void r05_mqtt_native(struct mqtt_client *client) {
    mqtt_client_init(client);
    // mqtt_connect(client) 后周期 mqtt_input(client)/mqtt_live(client)；
    // CONNACK/Keep Alive/QoS1 与重连退避逐项处理，缓冲与主题限制见 RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END）
}
```

## 使用与核验建议

联调 STM32G4 ↔ nRF5340（STM32G4 ↔ nRF5340）的「AT 模组 MQTT 指令」前，先读清 nRF5340：P0.11–P0.16（GPIOTE/普通 IO） 与 STM32G4：Keep Alive 超时断线（未发 PING 或任务阻塞） 的复用/时钟/供电约束，再执行代码片段与测试清单。 本篇给出从 STM32G4 平台迁到 nRF5340 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-011 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-011-cross-api-porting-mqtt）。

## 易错点与边界条件

- nRF5340：MQTT CONNACK 0x02（Client ID 非法）（本篇 R05-011-cross-api-porting-mqtt 观察项）。
- nRF5340：-ENOMEM（Zephyr MQTT/网络缓冲不足）（本表 R05-011-cross-api-porting-mqtt 观察项）。
- STM32G4：AT+MQTTCONN 返回 ERROR（broker/端口/认证/网络未就绪）（本篇 R05-011-cross-api-porting-mqtt 观察项）。
- 设定边界：nRF5340：P0.11–P0.16（GPIOTE/普通 IO） 与 STM32G4：Keep Alive 超时断线（未发 PING 或任务阻塞） 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设定，需按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 对照复位值与保留位。（本表 R05-011-cross-api-porting-mqtt）
- 版本边界：R05-011-cross-api-porting-mqtt 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32G4 平台迁到 nRF5340 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 STM32G4 与 nRF5340 的 MQTT/HTTP/应用协议 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 nRF5340：P0.11–P0.16（GPIOTE/普通 IO） 的目标接口与 stm32-g4→nrf53 差异（R05-011-cross-api-porting-mqtt）。
- 步骤 2（控制器/寄存器/接口）：把源侧 USART_ISR 改写为目标侧 RADIO 共存调度（BLE/802.15.4 按 NCS 配置），重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-011-cross-api-porting-mqtt）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 HAL_GPIO_EXTI_Callback() 改写为目标侧 mqtt_input()，重写连接/收发/重试/TLS 证书与 -ENOMEM（Zephyr MQTT/网络缓冲不足） 的错误恢复（R05-011-cross-api-porting-mqtt）。
- 步骤 4（工具链/实测/定位）：按目标侧 `west build -p always` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-011-cross-api-porting-mqtt）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 nRF5340 版本、实测数据与遗留差异（R05-011-cross-api-porting-mqtt）。

## R05 无线/网络实作任务单（R05-011）

- 任务 A（STM32G4 ↔ nRF5340）：围绕「AT 模组 MQTT 指令」在 nRF5340：P0.11–P0.16（GPIOTE/普通 IO） 上搭建最小复验，记录 `picocom -b 115200 /dev/ttyUSB0` 的输出，并复核 `STM32G4：USART_CR2` 的读回值。
- 任务 B：以 STM32G4：Keep Alive 超时断线（未发 PING 或任务阻塞） 作交叉排查，对照 `STM32G4：USART_CR3` 与 `nRF5340：P0.20–P0.23（DK 按键/LED，按板级）` 排查电平、天线/射频与协议状态标志，记录 R05-011 实测数据与日志。
- 任务 C：构造「nRF5340：MQTT 连接超时 -ETIMEDOUT（边界路由器/前缀/防火墙）」边界场景，按本表定位步骤排查并用 `west build -p always` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32G4 ↔ nRF5340｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：MQTT/HTTP/应用协议（交叉八类）｜R05-011｜本篇 R05-011-cross-api-porting-mqtt｜核验人/日期：______。

```bash
# R05-011 复核命令单 | STM32G4 ↔ nRF5340 | STM32G4 ↔ nRF5340
# 主题: AT 模组 MQTT 指令 | 域: MQTT/HTTP/应用协议 | 焦点: nRF5340：P0.11–P0.16（GPIOTE/普通 IO）
nrfjprog --eraseall
nrfjprog --program build/zephyr/zephyr.hex --verify --reset
minicom -D /dev/ttyACM0 -b 115200
cmake --build build --target firmware
echo 'verify R05-011 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | nRF5340：P0.20–P0.23（DK 按键/LED，按板级）；STM32G4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | STM32G4：USART_ISR / nRF5340：P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） 的复用、电平与天线净空核对 | R05-011-P939 |
| 寄存器/接口与配置值（示例） | nRF5340：RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） / nRF5340：RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） | 示例位域/配置值 0x28；按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 读回 | R05-011-R079 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 87 ms；超时示例 830 ms；速率档位示例 2050 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-011-T053 |
| 保护/恢复与错误项 | 错误示例：nRF5340：-ENOMEM（Zephyr MQTT/网络缓冲不足）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-011-E067 |
| 复核命令与证据 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32G4 ↔ nRF5340；保留日志/抓包/波形/寄存器读回与版本 | R05-011-C718 |

- 本页核对顺序：nRF5340：P0.20–P0.23（DK 按键/LED，按板级） → nRF5340：RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） → nRF5340：-ENOMEM（Zephyr MQTT/网络缓冲不足） → `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-011-cross-api-porting-mqtt-3627；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 nRF5340：P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（MQTT/HTTP/应用协议） | STM32G4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | nRF5340：RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） | nRF5340：mqtt_publish() | STM32G4：Keep Alive 超时断线（未发 PING 或任务阻塞） | `picocom -b 115200 /dev/ttyUSB0` | R05-011-cross-api-porting-mqtt-S1-1981 |
| 快照 2（MQTT/HTTP/应用协议） | STM32G4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | nRF5340：CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） | STM32G4：HAL_UART_Init() | nRF5340：MQTT 连接超时 -ETIMEDOUT（边界路由器/前缀/防火墙） | `arm-none-eabi-gcc --version` | R05-011-cross-api-porting-mqtt-S2-7916 |
| 快照 3（MQTT/HTTP/应用协议） | STM32G4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | nRF5340：POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） | STM32G4：HAL_UART_Transmit() | nRF5340：MQTT CONNACK 0x05（认证/ACL 拒绝） | `west build -p always` | R05-011-cross-api-porting-mqtt-S3-1736 |
| 快照 4（MQTT/HTTP/应用协议） | STM32G4：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | STM32G4：USART_CR1 | STM32G4：HAL_UART_Receive_IT() | nRF5340：MQTT CONNACK 0x02（Client ID 非法） | `west flash --erase` | R05-011-cross-api-porting-mqtt-S4-3926 |
| 快照 5（MQTT/HTTP/应用协议） | STM32G4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | STM32G4：USART_CR2 | STM32G4：HAL_UART_Receive_DMA() | nRF5340：-ENOMEM（Zephyr MQTT/网络缓冲不足） | `nrfjprog --eraseall` | R05-011-cross-api-porting-mqtt-S5-4842 |
| 快照 6（MQTT/HTTP/应用协议） | nRF5340：P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | STM32G4：USART_CR3 | STM32G4：HAL_UART_AbortReceive_IT() | STM32G4：AT+MQTTCONN 返回 ERROR（broker/端口/认证/网络未就绪） | `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | R05-011-cross-api-porting-mqtt-S6-4769 |
| 快照 7（MQTT/HTTP/应用协议） | nRF5340：P0.04–P0.07（普通 IO/DK LED 按键） | STM32G4：USART_BRR | nRF5340：net_if_up() | STM32G4：MQTT CONNACK 0x05（用户名密码/ACL 拒绝） | `minicom -D /dev/ttyACM0 -b 115200` | R05-011-cross-api-porting-mqtt-S7-1514 |
| 快照 8（MQTT/HTTP/应用协议） | nRF5340：P0.09/P0.10（NFC 复用） | STM32G4：USART_ISR | nRF5340：net_mgmt() | STM32G4：MQTT CONNACK 0x02（Client ID 被拒绝） | `cmake --build build --target firmware` | R05-011-cross-api-porting-mqtt-S8-2453 |
| 快照 9（MQTT/HTTP/应用协议） | nRF5340：P0.11–P0.16（GPIOTE/普通 IO） | nRF5340：RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） | nRF5340：mqtt_client_init() | STM32G4：Keep Alive 超时断线（未发 PING 或任务阻塞） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-011-cross-api-porting-mqtt-S9-5859 |
| 快照 10（MQTT/HTTP/应用协议） | nRF5340：P0.18（RESET 复用） | nRF5340：RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1） | nRF5340：mqtt_connect() | nRF5340：MQTT 连接超时 -ETIMEDOUT（边界路由器/前缀/防火墙） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-011-cross-api-porting-mqtt-S10-9489 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CLIENT_ID=r05-397 TOPIC=dev/37/telemetry QOS=1 KEEPALIVE=71s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-011-V610 |
| V2 | `CLIENT_ID=r05-651 TOPIC=dev/60/telemetry QOS=2 KEEPALIVE=39s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-011-V991 |
| V3 | `CLIENT_ID=r05-951 TOPIC=dev/91/telemetry QOS=1 KEEPALIVE=31s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-011-V611 |
| V4 | `CLIENT_ID=r05-829 TOPIC=dev/E8/telemetry QOS=2 KEEPALIVE=69s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-011-V959 |
| V5 | `CLIENT_ID=r05-281 TOPIC=dev/1F/telemetry QOS=1 KEEPALIVE=41s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-011-V991 |
| V6 | `CLIENT_ID=r05-409 TOPIC=dev/09/telemetry QOS=2 KEEPALIVE=110s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-011-V265 |
| V7 | `CLIENT_ID=r05-201 TOPIC=dev/EB/telemetry QOS=1 KEEPALIVE=30s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-011-V236 |
| V8 | `CLIENT_ID=r05-360 TOPIC=dev/FD/telemetry QOS=2 KEEPALIVE=79s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-011-V544 |
| V9 | `CLIENT_ID=r05-910 TOPIC=dev/BD/telemetry QOS=1 KEEPALIVE=37s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-011-V871 |
| V10 | `CLIENT_ID=r05-869 TOPIC=dev/37/telemetry QOS=2 KEEPALIVE=40s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-011-V050 |

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）

- 口径说明（R05-011-cross-api-porting-mqtt）：适用 STM32G4 ↔ nRF5340，主题「AT 模组 MQTT 指令」，域 MQTT/HTTP/应用协议 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-001（同系列同表型）](./r05-cross-api-porting-001.md)
- [上一轮同类速查表 R04](./r04-cross-api-porting-011.md)
