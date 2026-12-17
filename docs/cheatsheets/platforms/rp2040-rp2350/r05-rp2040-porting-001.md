---
title: "RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——外接 AT 网关：MQTT 网关桥接 BLE/Modbus（nRF52 → RP2040 · R05-001）"
description: "RP2040 移植/验证速查表：外接 AT 网关：MQTT 网关桥接 BLE/Modbus；适用 Raspberry Pi Pico 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
  - "series/rp2040"
  - "topic/mqtt"
  - "mqtt"
  - "round/r05"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "移植/验证"
series: "rp2040"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2040 / Raspberry Pi Pico / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
---

# RP2040 移植/验证速查表：从 nRF52 迁到 RP2040——外接 AT 网关：MQTT 网关桥接 BLE/Modbus（nRF52 → RP2040 · R05-001）

> **适用型号/版本**：RP2040（代表：Raspberry Pi Pico）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-001 ｜ **本页**：R05-001-rp2040-porting-mqtt

## 适用范围与版本

- 适用型号：Raspberry Pi Pico
- 芯片/内核：Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz） / 双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 MQTT/HTTP/应用协议：外接 AT 网关：MQTT 网关桥接 BLE/Modbus
- 源平台口径：nRF52 的 MQTT/HTTP/应用协议 在 Zephyr/OpenThread IPv6 上使用原生 MQTT/mbedTLS/socket 协议栈实现。
- 目标平台口径：RP2040 的 MQTT/HTTP/应用协议 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。
- 表型/平台组：移植/验证（rp2040-rp2350 / rp2040）
- 核验日期：2026-12-16
- 本页编号：R05-001-rp2040-porting-mqtt

## 12 个核心要点

1. **迁移范围与版本基线｜从 nRF52 平台迁到 RP2040 平台**：本篇比较 nRF52 与 RP2040 在「外接 AT 网关：MQTT 网关桥接 BLE/Modbus」（MQTT/HTTP/应用协议）上的实现差异，核验日期 2026-12-16，本篇编号 R05-001-rp2040-porting-mqtt；源 SDK 基线 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，目标 SDK 基线 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x，源文档 nRF52840 Product Specification v1.11，目标文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：nRF52：在 Zephyr + OpenThread/Thread 网络接口上运行 MQTT 客户端（Zephyr mqtt_client API），经边界路由器访问 broker；BLE 侧可做网关桥接。MQTT 会话、QoS、Keep Alive 与重连由应用/Zephyr MQTT 库管理。（nRF52 的 MQTT/HTTP/应用协议 在 Zephyr/OpenThread IPv6 上运用原生 MQTT/mbedTLS/socket 协议栈实现。）；RP2040：非 W 板卡无片内 MQTT 协议栈，本页经 UART 外接 ESP-AT 网关执行 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB；主控用 pico-sdk UART 实现行缓冲与命令/事件状态机，以免在中断里阻塞解析。（RP2040 的 MQTT/HTTP/应用协议 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） 与 AT+MQTTUSERCFG=0,1,"client","user","pass",0,0,"" 分别来自源/目标，逐项校验后再动手改写。
3. **引脚/天线/电平/供电对照**：nRF52：P0.11（按钮/普通 IO 常用）；P0.13–P0.16（LED/按键/DK 外设）。RP2040：GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT）；GPIO18/GPIO19（I2C1 SDA/SCL 或 UART1，4.7k 上拉）。nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；建立逐引脚映射表，复核 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：nRF52：RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS）；CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT）。RP2040：DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运）；IO_BANK0_GPIOx_CTRL（引脚功能/中断）。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 nRF52840 Product Specification v1.11 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：nRF52：mqtt_client_init()；mqtt_connect()；命令 `echo verify`。RP2040：AT+MQTTSUB=0,"topic",1；uart_init()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档比对。
6. **协议栈/安全/缓冲与迁移对照表运用方法**：nRF52：BLE/802.15.4 共存按 NCS 设置分时，内存紧张时限制主题长度与并发会话；RP2040：MQTT over TLS 走 8883 并设置模组 SSL 证书/时间。对照表 5 行给出引脚/控制器/API/错误/复验维度，比对卡与示例向量带 R05-001-rp2040-porting-mqtt 定位码；先按 评审与测试时重点看 POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） 与 AT+MQTTUSERCFG=0,1,"client","user","pass",0,0,"" 建立差异清单，再按行复验，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉查验**：除本域 MQTT/HTTP/应用协议 外，迁移还要查验 Wi-Fi/802.11（Wi-Fi）：nRF52 无片内 Wi-Fi，本篇按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF52 系列内置 2.4 GHz BLE 射频；RP2040 为非 W 板卡或外接方案：经 UART0/UART1 连接 ESP-AT Wi-Fi 模组（3.3V TTL，TX/RX 交叉共地），主控用 pico-sdk UART API 发 AT+CWMODE/CWJAP/CIPSTART 并解析响应；不调用 cyw43_arch 或片内无线 API；BLE/蓝牙低功耗（BLE）：nRF52 内置 2.4 GHz BLE 射频（nRF52 系列内置 2.4 GHz BLE 射频；nRF52840/52833 并支持 802.15.4（Thread/Zigbee），nRF52832/52810 仅 BLE、无 802.15.4；Wi-Fi/以太网/LoRaWAN 均按 UART/SPI 外接模组口径，不写成片内能力。），采用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计；RP2040 为非 W 板卡或外接方案：经 UART 连接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控 pico-sdk UART 实现 AT 命令队列与事件解析，不调用片内无线或 BTstack 控制器；以太网/LwIP（以太网）：nRF52 无内置以太网 MAC，本篇按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；RP2040 无内置以太网 MAC，本篇按 SPI0（GPIO6–9）外接 W5500 以太网控制器，由 pico-sdk SPI + GPIO 访问 W5500 Socket 寄存器，LwIP 可通过 W5500 驱动或应用层 Socket 封装接入；CS/INT/RST 独立 GPIO；Thread/Zigbee/802.15.4（Thread）：nRF52 内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 设定），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；射频与 BLE 共用 2.4 GHz 需按 NCS 共存设定；RP2040 无内置 IEEE 802.15.4，本篇按 UART/SPI 外接 802.15.4/Thread 模组扩展，主控用 pico-sdk UART/SPI + GPIO 解析 AT 或自定义帧；也可在带 USB 主机的 Linux 主机侧接 802.15.4 协调器做边界路由器，本表以主控外接模组口径；LoRaWAN/Sub-GHz（LoRaWAN）：nRF52 无片内 Sub-GHz 射频，本篇按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估；RP2040 无内置 Sub-GHz 射频，本篇按 SPI0/SPI1 外接 SX1262/SX1276 LoRa 模组，主控负责 SPI 事务、RESET/BUSY/DIO1 时序与定时调度，可运行 LoRaWAN 协议栈或采用 AT 固件模组；天线 50 Ω 匹配与净空按模组规格书；TLS/DTLS/安全连接（TLS）：nRF52 在 Zephyr + OpenThread/Thread 上采用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；nRF 型号硬件加密加速与 PSA Crypto 按 NCS 设定；RP2040 非 W 板卡由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设定），主控负责时间同步、证书槽位设定与重试；若采用 W5500 方案，可在主控运行 mbedTLS，但需评估 RAM/栈与 pico-sdk 库大小；TCP/UDP/IP/网络调试（TCP/UDP）：nRF52 在 Zephyr 上采用 BSD socket/zsock API 经 Thread IPv6 或外接网络接口通信，OpenThread 提供 IPv6/UDP/CoAP，BLE 可做配网/诊断通道；Zephyr net_if/net_mgmt 管理接口状态与路由，低功耗模式按 NCS 设定；RP2040 非 W 板卡经 UART AT 模组或 SPI W5500 接入 TCP/UDP/HTTP；主控 pico-sdk UART/SPI 轮询或中断配合环形缓冲，实现 AT 命令队列、+IPD 解析、超时重连与 Socket 状态机。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：nRF52：nRF 模组板载 2.4 GHz 天线匹配（BLE/802.15.4 按型号）；W5500 SPI 以太网模块（SPIM + CS/INT）。RP2040：Pico W 板载 CYW43439 天线（2.4 GHz，非 W 板卡需外接）；W5500 SPI 以太网模块（GPIO6–9 SPI0 + CS/INT）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：nRF52：订阅回调未处理（未调用 mqtt_input 或回调阻塞）；Thread 网络未 UP 导致连接失败（net_if_up/入网未完成）；QoS1 重复发布（PUBACK 丢失未处理）。RP2040：MQTT CONNACK 0x02（Client ID 被拒绝）；Keep Alive 超时（未发 PING/主循环阻塞）；AT+MQTTPUB ERROR（未连接/负载超限）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已复验最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：nRF52：若无 Thread 边界路由器，可采用外接 ESP-AT 网关的 AT+MQTT* 指令作为替代方案；RP2040：模组 3.3V 供电与天线净空按规格书，GPIO 不与 SPI0/UART 外设冲突。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 nRF52840 Product Specification v1.11 与目标 SDK 版本比对勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 RP2040 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 nRF52 与 RP2040 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本篇编号 R05-001-rp2040-porting-mqtt；源侧 nRF52 根据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4，目标侧 RP2040 根据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | nRF52 做法/寄存器/API | RP2040 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | nRF52：P0.11（按钮/普通 IO 常用） | RP2040：GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT） | 按「外接 AT 网关：MQTT 网关桥接 BLE/Modbus」逐项改写并回归；先查 nRF52 与 RP2040 的协议能力口径，再执行验证步骤（R05-001） |
| 控制器实例/寄存器/接口 | nRF52：RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） | RP2040：DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运） | 按「外接 AT 网关：MQTT 网关桥接 BLE/Modbus」逐项改写并回归；先查 nRF52 与 RP2040 的协议能力口径，再执行验证步骤（R05-001） |
| API/命令/工具链 | nRF52：mqtt_client_init() | RP2040：AT+MQTTSUB=0,"topic",1 | 按「外接 AT 网关：MQTT 网关桥接 BLE/Modbus」逐项改写并回归；先查 nRF52 与 RP2040 的协议能力口径，再执行验证步骤（R05-001） |
| 错误码/重试/日志 | nRF52：订阅回调未处理（未调用 mqtt_input 或回调阻塞） | RP2040：MQTT CONNACK 0x02（Client ID 被拒绝） | 按「外接 AT 网关：MQTT 网关桥接 BLE/Modbus」逐项改写并回归；先查 nRF52 与 RP2040 的协议能力口径，再执行验证步骤（R05-001） |
| 固件/安全/验证与回归 | nRF52：west build -t menuconfig | RP2040：minicom -D /dev/ttyACM0 -b 115200 | 按「外接 AT 网关：MQTT 网关桥接 BLE/Modbus」逐项改写并回归；先查 nRF52 与 RP2040 的协议能力口径，再执行验证步骤（R05-001） |

## 命令 / 代码片段

### nRF52 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · nRF52 · R05-001
 * 主题: 外接 AT 网关：MQTT 网关桥接 BLE/Modbus | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） */
#include <zephyr/kernel.h>
#include <zephyr/net/mqtt.h>
void r05_mqtt_native(struct mqtt_client *client) {
    mqtt_client_init(client);
    // mqtt_connect(client) 后周期 mqtt_input(client)/mqtt_live(client)；
    // CONNACK/Keep Alive/QoS1 与重连退避逐项处理，缓冲与主题限制见 RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END）
}
```

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · Raspberry Pi Pico · R05-001
// 主题: 外接 AT 网关：MQTT 网关桥接 BLE/Modbus | 构建示例: cmake -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
// 非 W 板卡：外接 ESP-AT 网关承载 MQTT（UART AT 指令 + 行缓冲）
#include "pico/stdlib.h"
#include "hardware/uart.h"
void r05_mqtt_at(void) {
    uart_init(uart0, 115200);
    uart_puts(uart0, "AT+MQTTUSERCFG=0,1,\"client\",\"user\",\"pass\",0,0,\"\"\r\n");
    // OK 后发 MQTTCONN/MQTTPUB/MQTTSUB；QoS1 处理 PUBACK，配置见 SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动）
}
```

## 使用与核验建议

本篇面向 RP2040（Raspberry Pi Pico）的「外接 AT 网关：MQTT 网关桥接 BLE/Modbus」场景，先锁定焦点接口 GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用） 与 AT+MQTTUSERCFG=0,1,"client","user","pass",0,0,""，再按对照表规划引脚、电平、协议栈设置、命令与测试点。 本页给出从 nRF52 平台迁到 RP2040 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；宜先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-001-rp2040-porting-mqtt）。

## 易错点与边界条件

- MQTT CONNACK 0x02（Client ID 被拒绝）（本篇 R05-001-rp2040-porting-mqtt 观察项）。
- Keep Alive 超时（未发 PING/主循环阻塞）（本篇 R05-001-rp2040-porting-mqtt 观察项）。
- AT+MQTTPUB ERROR（未连接/负载超限）（本篇 R05-001-rp2040-porting-mqtt 观察项）。
- 设定边界：GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用） 与 AT+MQTTUSERCFG=0,1,"client","user","pass",0,0,"" 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设定，需按 nRF52840 Product Specification v1.11 对照复位值与保留位。（本表 R05-001-rp2040-porting-mqtt）
- 版本边界：R05-001-rp2040-porting-mqtt 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 nRF52 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 nRF52 与 RP2040 的 MQTT/HTTP/应用协议 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用） 的目标接口与 nrf52→rp2040 差异（R05-001-rp2040-porting-mqtt）。
- 步骤 2（控制器/寄存器/接口）：把源侧 RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） 改写为目标侧 DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运），重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-001-rp2040-porting-mqtt）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 mqtt_client_init() 改写为目标侧 AT+MQTTSUB=0,"topic",1，重写连接/收发/重试/TLS 证书与 MQTT CONNACK 0x02（Client ID 被拒绝） 的错误恢复（R05-001-rp2040-porting-mqtt）。
- 步骤 4（工具链/实测/定位）：按目标侧 `minicom -D /dev/ttyACM0 -b 115200` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-001-rp2040-porting-mqtt）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 RP2040 版本、实测数据与遗留差异（R05-001-rp2040-porting-mqtt）。

## R05 无线/网络实作任务单（R05-001）

- 任务 A（Raspberry Pi Pico）：围绕「外接 AT 网关：MQTT 网关桥接 BLE/Modbus」在 GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用） 上搭建最小测试，记录 `picotool reboot -u` 的输出，并复核 `PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO）` 的读回值。
- 任务 B：以 AT+MQTTUSERCFG=0,1,"client","user","pass",0,0,"" 作交叉查验，对照 `DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运）` 与 `BOOTSEL 按键（UF2 引导模式）与 SWDIO/SWCLK（调试）` 查验电平、天线/射频与协议状态标志，记录 R05-001 实测数据与日志。
- 任务 C：构造「AT+MQTTCONN 返回 ERROR（broker/端口/认证）」边界场景，按本篇定位步骤排查并用 `gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Raspberry Pi Pico｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF52840 Product Specification v1.11｜主题：MQTT/HTTP/应用协议（交叉八类）｜R05-001｜本篇 R05-001-rp2040-porting-mqtt｜核验人/日期：______。

```bash
# R05-001 复核命令单 | RP2040 | Raspberry Pi Pico
# 主题: 外接 AT 网关：MQTT 网关桥接 BLE/Modbus | 域: MQTT/HTTP/应用协议 | 焦点: GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用）
minicom -D /dev/ttyACM0 -b 115200
cmake -G Ninja -B build -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/app.uf2
echo 'verify R05-001 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | GPIO22（PIO0 自定义时序/WS2812，按板级）；GPIO26–GPIO29（ADC0–ADC3 模拟输入，按板卡封装） | DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运） / GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT） 的复用、电平与天线净空核对 | R05-001-P892 |
| 寄存器/接口与配置值（示例） | ESP-AT 模组 MQTT 会话与 UART 事件解析缓冲（无片内 MQTT 寄存器） / PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO） | 示例位域/配置值 0x27；按 nRF52840 Product Specification v1.11 读回 | R05-001-R028 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 68 ms；超时示例 1018 ms；速率档位示例 1050 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-001-T935 |
| 保护/恢复与错误项 | 错误示例：Keep Alive 超时（未发 PING/主循环阻塞）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-001-E846 |
| 复核命令与证据 | `cmake -G Ninja -B build -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH` | Raspberry Pi Pico；保留日志/抓包/波形/寄存器读回与版本 | R05-001-C372 |

- 本页核对顺序：GPIO22（PIO0 自定义时序/WS2812，按板级） → ESP-AT 模组 MQTT 会话与 UART 事件解析缓冲（无片内 MQTT 寄存器） → Keep Alive 超时（未发 PING/主循环阻塞） → `cmake -G Ninja -B build -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-001-rp2040-porting-mqtt-4464；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（MQTT/HTTP/应用协议） | GPIO18/GPIO19（I2C1 SDA/SCL 或 UART1，4.7k 上拉） | IO_BANK0_GPIOx_CTRL（引脚功能/中断） | gpio_set_irq_enabled_with_callback() | 订阅消息未解析 +MQTTSUBRECV（事件缓冲不足） | `minicom -D /dev/ttyACM0 -b 115200` | R05-001-rp2040-porting-mqtt-S1-6438 |
| 快照 2（MQTT/HTTP/应用协议） | GPIO22（PIO0 自定义时序/WS2812，按板级） | PADS_BANK0_GPIOx（上下拉/驱动强度） | AT+MQTTUSERCFG=0,1,"client","user","pass",0,0,"" | AT+MQTTCONN 返回 ERROR（broker/端口/认证） | `cmake -G Ninja -B build -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH` | R05-001-rp2040-porting-mqtt-S2-0727 |
| 快照 3（MQTT/HTTP/应用协议） | GPIO23/GPIO24/GPIO25/GPIO29：Pico W 板载 CYW43439 无线占用（非 W 板卡才可作普通 IO，按官方 Pico W pinout） | CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI/UART/PIO 时钟与复位） | AT+MQTTCONN=0,"broker",1883,0 | MQTT CONNACK 0x05（用户名密码/ACL） | `ninja -C build` | R05-001-rp2040-porting-mqtt-S3-0735 |
| 快照 4（MQTT/HTTP/应用协议） | GPIO26–GPIO29（ADC0–ADC3 模拟输入，按板卡封装） | UART0_UARTCR/UARTIBRD/UARTFBRD/UARTLCR_H/UARTFR/UARTDR（AT 模组串口） | AT+MQTTPUB=0,"topic","payload",1,0 | MQTT CONNACK 0x02（Client ID 被拒绝） | `picotool info -a build/app.uf2` | R05-001-rp2040-porting-mqtt-S4-1706 |
| 快照 5（MQTT/HTTP/应用协议） | BOOTSEL 按键（UF2 引导模式）与 SWDIO/SWCLK（调试） | ESP-AT 模组 MQTT 会话与 UART 事件解析缓冲（无片内 MQTT 寄存器） | AT+MQTTSUB=0,"topic",1 | Keep Alive 超时（未发 PING/主循环阻塞） | `picotool load -x build/app.uf2` | R05-001-rp2040-porting-mqtt-S5-7084 |
| 快照 6（MQTT/HTTP/应用协议） | 3V3/VSYS/VBUS/GND（CYW43439 与模组峰值电流需 3.3V 余量与 10uF+100nF 去耦） | SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动） | uart_init() | AT+MQTTPUB ERROR（未连接/负载超限） | `screen /dev/ttyACM0 115200` | R05-001-rp2040-porting-mqtt-S6-6731 |
| 快照 7（MQTT/HTTP/应用协议） | ANT 2.4 GHz 天线（Pico W 板载 50 Ω 匹配；外接模组用 IPEX/SMA 并保证净空） | PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO） | uart_puts() | UART 行缓冲溢出或丢事件 | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | R05-001-rp2040-porting-mqtt-S7-3945 |
| 快照 8（MQTT/HTTP/应用协议） | USB Micro/Type-C 口（USB CDC 串口与供电，按板卡） | DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运） | uart_getc() | 模组供电跌落重启导致掉线 | `picotool info -a build/blink.uf2` | R05-001-rp2040-porting-mqtt-S8-4685 |
| 快照 9（MQTT/HTTP/应用协议） | Pico 40-pin 排针（GPIO0–22、26–28 与 3V3/VSYS/VBUS/GND 按官方 pinout） | IO_BANK0_GPIOx_CTRL（引脚功能/中断） | uart_is_readable() | 订阅消息未解析 +MQTTSUBRECV（事件缓冲不足） | `picotool load -x build/blink.uf2` | R05-001-rp2040-porting-mqtt-S9-9416 |
| 快照 10（MQTT/HTTP/应用协议） | GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用） | PADS_BANK0_GPIOx（上下拉/驱动强度） | gpio_init() | AT+MQTTCONN 返回 ERROR（broker/端口/认证） | `picotool reboot -u` | R05-001-rp2040-porting-mqtt-S10-0103 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CLIENT_ID=r05-828 TOPIC=dev/B4/telemetry QOS=1 KEEPALIVE=113s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-001-V020 |
| V2 | `CLIENT_ID=r05-525 TOPIC=dev/6D/telemetry QOS=2 KEEPALIVE=96s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-001-V656 |
| V3 | `CLIENT_ID=r05-993 TOPIC=dev/CC/telemetry QOS=1 KEEPALIVE=86s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-001-V609 |
| V4 | `CLIENT_ID=r05-706 TOPIC=dev/80/telemetry QOS=2 KEEPALIVE=71s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-001-V635 |
| V5 | `CLIENT_ID=r05-246 TOPIC=dev/AC/telemetry QOS=1 KEEPALIVE=69s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-001-V546 |
| V6 | `CLIENT_ID=r05-501 TOPIC=dev/55/telemetry QOS=2 KEEPALIVE=115s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-001-V967 |
| V7 | `CLIENT_ID=r05-229 TOPIC=dev/DE/telemetry QOS=1 KEEPALIVE=30s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-001-V629 |
| V8 | `CLIENT_ID=r05-545 TOPIC=dev/41/telemetry QOS=2 KEEPALIVE=39s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-001-V740 |
| V9 | `CLIENT_ID=r05-100 TOPIC=dev/69/telemetry QOS=1 KEEPALIVE=59s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-001-V617 |
| V10 | `CLIENT_ID=r05-919 TOPIC=dev/46/telemetry QOS=2 KEEPALIVE=38s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-001-V338 |

## 来源与口径

- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）

- 口径说明（R05-001-rp2040-porting-mqtt）：适用 Raspberry Pi Pico，主题「外接 AT 网关：MQTT 网关桥接 BLE/Modbus」，域 MQTT/HTTP/应用协议 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-002（同系列同表型）](./r05-rp2040-porting-002.md)
- [上一轮同类速查表 R04](./r04-rp2040-porting-001.md)
