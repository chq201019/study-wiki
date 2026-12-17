---
title: "RP2040 移植/验证速查表：从 STM32F4 迁到 RP2040——外接模组 TLS 会话槽位与内存（STM32F4 → RP2040 · R05-010）"
description: "RP2040 移植/验证速查表：外接模组 TLS 会话槽位与内存；适用 RP2040-Zero 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/rp2040-rp2350"
  - "sheet-type/移植/验证"
  - "series/rp2040"
  - "topic/tls"
  - "tls"
  - "round/r05"
category: "硬件速查表"
platform: "rp2040-rp2350"
sheet_type: "移植/验证"
series: "rp2040"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RP2040 / RP2040-Zero / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
---

# RP2040 移植/验证速查表：从 STM32F4 迁到 RP2040——外接模组 TLS 会话槽位与内存（STM32F4 → RP2040 · R05-010）

> **适用型号/版本**：RP2040（代表：RP2040-Zero）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-010 ｜ **本页**：R05-010-rp2040-porting-tls

## 适用范围与版本

- 适用型号：RP2040-Zero
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / 双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TLS/DTLS/安全连接：外接模组 TLS 会话槽位与内存
- 源平台口径：STM32F4 的 TLS/DTLS/安全连接 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。
- 目标平台口径：RP2040 的 TLS/DTLS/安全连接 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。
- 表型/平台组：移植/验证（rp2040-rp2350 / rp2040）
- 核验日期：2026-12-16
- 本页编号：R05-010-rp2040-porting-tls

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F4 平台迁到 RP2040 平台**：本页比较 STM32F4 与 RP2040 在「外接模组 TLS 会话槽位与内存」（TLS/DTLS/安全连接）上的实现差异，核验日期 2026-12-16，本表编号 R05-010-rp2040-porting-tls；源 SDK 基线 STM32CubeF4 v1.28.x，目标 SDK 基线 pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x，源文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual，目标文档 RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：STM32F4：在 LwIP 上采用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeF4 v1.28.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设定证书与握手。（STM32F4 的 TLS/DTLS/安全连接 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。）；RP2040：非 W 板卡由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设定），主控负责时间同步、证书槽位设定与重试；若采用 W5500 方案，可在主控运行 mbedTLS，但需评估 RAM/栈与 pico-sdk 库大小。（RP2040 的 TLS/DTLS/安全连接 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 硬件加密加速（AES/SHA/RSA，按型号与 STM32Cube 设定） 与 AT+CIPCLOSE 分别来自源/目标，逐项校验后再动手改写。
3. **引脚/天线/电平/供电对照**：STM32F4：3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地）；外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位）。RP2040：GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配）；GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用）。STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；建立逐引脚映射表，查验 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：STM32F4：FLASH_ACR/OPTION 字节（读保护/安全启动相关，按系列）；USART_CR1/USART_BRR（调试串口）。RP2040：PADS_BANK0_GPIOx（上下拉/驱动强度）；CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI/UART/PIO 时钟与复位）。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：STM32F4：mbedtls_ssl_write()；mbedtls_ssl_read()；命令 `echo verify`。RP2040：AT+CIPCLOSE；uart_init()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档比对。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：STM32F4：STM32 上 mbedTLS 需提供 CA 证书链、主机名与时间源（RTC 或 SNTP），设置各缓冲后调用 handshake，失败时用 mbedtls_strerror 看具体错误并先查证书/时间/主机名；RP2040：外接 AT 模组 TLS 需先同步时间并设置 CA/主机名/SNI，采用 AT+CIPSTART="SSL" 连接 443/8883，握手失败先查证书有效期/CA 链/端口。对照表 5 行给出引脚/控制器/API/错误/测试维度，比对卡与示例向量带 R05-010-rp2040-porting-tls 定位码；先按 量产签核前复核 硬件加密加速（AES/SHA/RSA，按型号与 STM32Cube 设置） 与 AT+CIPCLOSE 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉比对**：除本域 TLS/DTLS/安全连接 外，迁移还要比对 Wi-Fi/802.11（Wi-Fi）：STM32F4 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF4 v1.28.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；RP2040 为非 W 板卡或外接方案：经 UART0/UART1 连接 ESP-AT Wi-Fi 模组（3.3V TTL，TX/RX 交叉共地），主控用 pico-sdk UART API 发 AT+CWMODE/CWJAP/CIPSTART 并解析响应；不调用 cyw43_arch 或片内无线 API；BLE/蓝牙低功耗（BLE）：STM32F4 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；RP2040 为非 W 板卡或外接方案：经 UART 连接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），主控 pico-sdk UART 实现 AT 命令队列与事件解析，不调用片内无线或 BTstack 控制器；以太网/LwIP（以太网）：STM32F4 内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeF4 v1.28.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；RP2040 无内置以太网 MAC，本篇按 SPI0（GPIO6–9）外接 W5500 以太网控制器，由 pico-sdk SPI + GPIO 访问 W5500 Socket 寄存器，LwIP 可通过 W5500 驱动或应用层 Socket 封装接入；CS/INT/RST 独立 GPIO；Thread/Zigbee/802.15.4（Thread）：STM32F4 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；RP2040 无内置 IEEE 802.15.4，本篇按 UART/SPI 外接 802.15.4/Thread 模组扩展，主控用 pico-sdk UART/SPI + GPIO 解析 AT 或自定义帧；也可在带 USB 主机的 Linux 主机侧接 802.15.4 协调器做边界路由器，本表以主控外接模组口径；LoRaWAN/Sub-GHz（LoRaWAN）：STM32F4 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；RP2040 无内置 Sub-GHz 射频，本篇按 SPI0/SPI1 外接 SX1262/SX1276 LoRa 模组，主控负责 SPI 事务、RESET/BUSY/DIO1 时序与定时调度，可运行 LoRaWAN 协议栈或采用 AT 固件模组；天线 50 Ω 匹配与净空按模组规格书；MQTT/HTTP/应用协议（MQTT）：STM32F4 在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeF4 v1.28.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载；RP2040 非 W 板卡无片内 MQTT 协议栈，本篇经 UART 外接 ESP-AT 网关执行 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB；主控用 pico-sdk UART 实现行缓冲与命令/事件状态机，以免在中断里阻塞解析；TCP/UDP/IP/网络调试（TCP/UDP）：STM32F4 在 LwIP netif 上采用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeF4 v1.28.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令；RP2040 非 W 板卡经 UART AT 模组或 SPI W5500 接入 TCP/UDP/HTTP；主控 pico-sdk UART/SPI 轮询或中断配合环形缓冲，实现 AT 命令队列、+IPD 解析、超时重连与 Socket 状态机。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：STM32F4：BLE 透传模组（USART TX/RX + EN/INT）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）。RP2040：ESP-AT Wi-Fi 模组（UART0 GPIO0/1 或 UART1）；SX1262 LoRa 模组（SPI0/SPI1 + RESET/BUSY/DIO1）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：STM32F4：硬件加密加速未设置导致握手慢（时钟/库设置）；mbedtls_ssl_handshake 返回 -0x2700（证书校验失败/CA 链或时间）；mbedtls_x509_crt_parse 返回 -0x2180（PEM/DER 格式错）。RP2040：时间未同步导致证书校验失败；TLS 会话内存不足导致模组重启；TLS alert handshake_failure（套件不兼容）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已复验最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：STM32F4：生产环境禁止关闭证书校验，双向 mTLS 需客户端证书与私钥并保护密钥；RP2040：若在主控上直接跑 mbedTLS，则需设置 CA 证书解析、SSL 上下文与随机数/时间回调，并控制 RAM/栈与并发会话数。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与目标 SDK 版本比对勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 RP2040 上完成最小关联/收发、吞吐、断线重连、安全与低功耗复验，记录 STM32F4 与 RP2040 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本篇编号 R05-010-rp2040-porting-tls；源侧 STM32F4 根据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，目标侧 RP2040 根据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | RP2040 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | STM32F4：3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） | RP2040：GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配） | 按「外接模组 TLS 会话槽位与内存」逐项改写并回归；先查 STM32F4 与 RP2040 的协议能力口径，再执行验证步骤（R05-010） |
| 控制器实例/寄存器/接口 | STM32F4：FLASH_ACR/OPTION 字节（读保护/安全启动相关，按系列） | RP2040：PADS_BANK0_GPIOx（上下拉/驱动强度） | 按「外接模组 TLS 会话槽位与内存」逐项改写并回归；先查 STM32F4 与 RP2040 的协议能力口径，再执行验证步骤（R05-010） |
| API/命令/工具链 | STM32F4：mbedtls_ssl_write() | RP2040：AT+CIPCLOSE | 按「外接模组 TLS 会话槽位与内存」逐项改写并回归；先查 STM32F4 与 RP2040 的协议能力口径，再执行验证步骤（R05-010） |
| 错误码/重试/日志 | STM32F4：硬件加密加速未配置导致握手慢（时钟/库配置） | RP2040：时间未同步导致证书校验失败 | 按「外接模组 TLS 会话槽位与内存」逐项改写并回归；先查 STM32F4 与 RP2040 的协议能力口径，再执行验证步骤（R05-010） |
| 固件/安全/验证与回归 | STM32F4：STM32CubeMX -q project.ioc | RP2040：cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH | 按「外接模组 TLS 会话槽位与内存」逐项改写并回归；先查 STM32F4 与 RP2040 的协议能力口径，再执行验证步骤（R05-010） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube HAL · STM32F4 · STM32F4 · R05-010
 * 主题: 外接模组 TLS 会话槽位与内存 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x */
#include "stm32f4xx_hal.h"
#include "mbedtls/ssl.h"
#include "mbedtls/x509_crt.h"
void r05_tls_lwip(void) {
    /* mbedTLS 客户端：mbedtls_ssl_init/config_defaults -> x509_crt_parse(CA)
     * -> ssl_setup/set_hostname/set_bio -> ssl_handshake -> ssl_write/ssl_read
     * 握手失败用 mbedtls_strerror 定位；证书/时间/SNI 与缓冲见 ETH_MACCR/ETH_DMABMR（ETH 系列） */
    (void)0;
}
```

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · RP2040-Zero · R05-010
// 主题: 外接模组 TLS 会话槽位与内存 | 构建示例: cmake -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
// 非 W 板卡：外接 ESP-AT 模组终止 TLS（先同步时间并配置 CA/SNI/证书槽位）
#include "pico/stdlib.h"
#include "hardware/uart.h"
void r05_tls_at(void) {
    uart_init(uart0, 115200);
    uart_puts(uart0, "AT+CIPSTART=\"SSL\",\"broker.local\",8883\r\n");
    // 等 CONNECT/OK 后再 CIPSEND；失败查证书有效期/CA/主机名（SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动））
}
```

## 使用与核验建议

阅读本表后可按 RP2040-Zero 的「外接模组 TLS 会话槽位与内存」排查清单复核 GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器） 与 AT+CIPCLOSE，以免把其他系列或旧版 SDK 的射频/协议设定套用到本表对象。 本页给出从 STM32F4 平台迁到 RP2040 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-010 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-010-rp2040-porting-tls）。

## 易错点与边界条件

- 时间未同步导致证书校验失败（本表 R05-010-rp2040-porting-tls 观察项）。
- TLS 会话内存不足导致模组重启（本篇 R05-010-rp2040-porting-tls 观察项）。
- TLS alert handshake_failure（套件不兼容）（本表 R05-010-rp2040-porting-tls 观察项）。
- 电气与射频边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「外接模组 TLS 会话槽位与内存」结果，超出本表手册范围的操作不得作为量产依据。（本表 R05-010-rp2040-porting-tls）
- 版本边界：R05-010-rp2040-porting-tls 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F4 平台迁到 RP2040 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 STM32F4 与 RP2040 的 TLS/DTLS/安全连接 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器） 的目标接口与 stm32-f4→rp2040 差异（R05-010-rp2040-porting-tls）。
- 步骤 2（控制器/寄存器/接口）：把源侧 FLASH_ACR/OPTION 字节（读保护/安全启动相关，按系列） 改写为目标侧 PADS_BANK0_GPIOx（上下拉/驱动强度），重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-010-rp2040-porting-tls）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 mbedtls_ssl_write() 改写为目标侧 AT+CIPCLOSE，重写连接/收发/重试/TLS 证书与 时间未同步导致证书校验失败 的错误恢复（R05-010-rp2040-porting-tls）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-010-rp2040-porting-tls）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 RP2040 版本、实测数据与遗留差异（R05-010-rp2040-porting-tls）。

## R05 无线/网络实作任务单（R05-010）

- 任务 A（RP2040-Zero）：围绕「外接模组 TLS 会话槽位与内存」在 GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器） 上搭建最小测试，记录 `ninja -C build` 的输出，并比对 `IO_BANK0_GPIOx_CTRL（引脚功能/中断）` 的读回值。
- 任务 B：以 AT+CIPCLOSE 作交叉查验，对照 `PADS_BANK0_GPIOx（上下拉/驱动强度）` 与 `GPIO22（PIO0 自定义时序/WS2812，按板级）` 查验电平、天线/射频与协议状态标志，记录 R05-010 实测数据与日志。
- 任务 C：构造「证书过期或未设置 SNI」边界场景，按本篇定位步骤排查并用 `picotool load -x build/app.uf2` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 RP2040-Zero｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：TLS/DTLS/安全连接（交叉八类）｜R05-010｜本表 R05-010-rp2040-porting-tls｜核验人/日期：______。

```bash
# R05-010 复核命令单 | RP2040 | RP2040-Zero
# 主题: 外接模组 TLS 会话槽位与内存 | 域: TLS/DTLS/安全连接 | 焦点: GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器）
cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH
picotool info -a build/blink.uf2
picotool load -x build/blink.uf2
picotool reboot -u
echo 'verify R05-010 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择）；GPIO18/GPIO19（I2C1 SDA/SCL 或 UART1，4.7k 上拉） | PADS_BANK0_GPIOx（上下拉/驱动强度） / GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配） 的复用、电平与天线净空核对 | R05-010-P769 |
| 寄存器/接口与配置值（示例） | PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO） / IO_BANK0_GPIOx_CTRL（引脚功能/中断） | 示例位域/配置值 0x17；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R05-010-R708 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 94 ms；超时示例 1610 ms；速率档位示例 1650 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-010-T752 |
| 保护/恢复与错误项 | 错误示例：TLS 会话内存不足导致模组重启；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-010-E228 |
| 复核命令与证据 | `picotool info -a build/blink.uf2` | RP2040-Zero；保留日志/抓包/波形/寄存器读回与版本 | R05-010-C438 |

- 本页核对顺序：GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择） → PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO） → TLS 会话内存不足导致模组重启 → `picotool info -a build/blink.uf2`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-010-rp2040-porting-tls-2305；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TLS/DTLS/安全连接） | GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用） | CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI/UART/PIO 时钟与复位） | uart_puts() | TLS 握手失败（CA/时间/主机名） | `cmake -G Ninja -B build -DPICO_BOARD=pico -DPICO_SDK_PATH=$PICO_SDK_PATH` | R05-010-rp2040-porting-tls-S1-4753 |
| 快照 2（TLS/DTLS/安全连接） | GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择） | UART0_UARTCR/UARTIBRD/UARTFBRD/UARTLCR_H/UARTFR/UARTDR（AT 模组串口） | uart_getc() | 证书过期或未设置 SNI | `picotool info -a build/blink.uf2` | R05-010-rp2040-porting-tls-S2-8349 |
| 快照 3（TLS/DTLS/安全连接） | GPIO16/GPIO17（普通 GPIO/PWM，外接模组 EN/RST/INT） | ESP-AT 模组 SSL 上下文/证书槽位（按 AT 固件命令集） | uart_is_readable() | 模组证书槽位不足（旧证书未释放） | `picotool load -x build/blink.uf2` | R05-010-rp2040-porting-tls-S3-6824 |
| 快照 4（TLS/DTLS/安全连接） | GPIO18/GPIO19（I2C1 SDA/SCL 或 UART1，4.7k 上拉） | SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动） | gpio_init() | 时间未同步导致证书校验失败 | `picotool reboot -u` | R05-010-rp2040-porting-tls-S4-3704 |
| 快照 5（TLS/DTLS/安全连接） | GPIO22（PIO0 自定义时序/WS2812，按板级） | PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO） | gpio_put() | TLS 会话内存不足导致模组重启 | `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` | R05-010-rp2040-porting-tls-S5-8354 |
| 快照 6（TLS/DTLS/安全连接） | GPIO23/GPIO24/GPIO25/GPIO29：Pico W 板载 CYW43439 无线占用（非 W 板卡才可作普通 IO，按官方 Pico W pinout） | DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运） | AT+CIPSTART="SSL","host",443 | TLS alert handshake_failure（套件不兼容） | `gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'` | R05-010-rp2040-porting-tls-S6-8721 |
| 快照 7（TLS/DTLS/安全连接） | GPIO26–GPIO29（ADC0–ADC3 模拟输入，按板卡封装） | IO_BANK0_GPIOx_CTRL（引脚功能/中断） | AT+CIPSSLCONF? | 未等待建连完成就发送数据 | `arm-none-eabi-objdump -d build/blink.elf / grep -A10 TIMER_IRQ` | R05-010-rp2040-porting-tls-S7-8587 |
| 快照 8（TLS/DTLS/安全连接） | BOOTSEL 按键（UF2 引导模式）与 SWDIO/SWCLK（调试） | PADS_BANK0_GPIOx（上下拉/驱动强度） | AT+CIPSSLCONF=0 | AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存） | `minicom -D /dev/ttyACM0 -b 115200` | R05-010-rp2040-porting-tls-S8-4385 |
| 快照 9（TLS/DTLS/安全连接） | 3V3/VSYS/VBUS/GND（CYW43439 与模组峰值电流需 3.3V 余量与 10uF+100nF 去耦） | CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI/UART/PIO 时钟与复位） | AT+CIPSEND | TLS 握手失败（CA/时间/主机名） | `cmake -G Ninja -B build -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH` | R05-010-rp2040-porting-tls-S9-5549 |
| 快照 10（TLS/DTLS/安全连接） | ANT 2.4 GHz 天线（Pico W 板载 50 Ω 匹配；外接模组用 IPEX/SMA 并保证净空） | UART0_UARTCR/UARTIBRD/UARTFBRD/UARTLCR_H/UARTFR/UARTDR（AT 模组串口） | AT+CIPCLOSE | 证书过期或未设置 SNI | `ninja -C build` | R05-010-rp2040-porting-tls-S10-0283 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-22-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-010-V234 |
| V2 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-88-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-010-V408 |
| V3 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-14-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-010-V623 |
| V4 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-39-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-010-V761 |
| V5 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-B0-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-010-V238 |
| V6 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-16-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-010-V474 |
| V7 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-50-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-010-V084 |
| V8 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-5B-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-010-V335 |
| V9 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-B4-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-010-V224 |
| V10 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-73-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-010-V487 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）

- 口径说明（R05-010-rp2040-porting-tls）：适用 RP2040-Zero，主题「外接模组 TLS 会话槽位与内存」，域 TLS/DTLS/安全连接 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-011（同系列同表型）](./r05-rp2040-porting-011.md)
- [上一轮同类速查表 R04](./r04-rp2040-porting-010.md)
