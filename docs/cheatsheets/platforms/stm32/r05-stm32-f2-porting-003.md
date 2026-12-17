---
title: "STM32F2 移植/验证速查表：从 STM32L0 迁到 STM32F2——HTTPS OTA 签名与防回滚（STM32L0 → STM32F2 · R05-003）"
description: "STM32F2 移植/验证速查表：HTTPS OTA 签名与防回滚；适用 STM32F205RBT6 与 STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-f2"
  - "topic/tls"
  - "tls"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-f2"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F2 / STM32F205RBT6 / STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x"
sources:
  - "ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# STM32F2 移植/验证速查表：从 STM32L0 迁到 STM32F2——HTTPS OTA 签名与防回滚（STM32L0 → STM32F2 · R05-003）

> **适用型号/版本**：STM32F2（代表：STM32F205RBT6）｜ **SDK/工具链**：STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-stm32-f2-porting-tls

## 适用范围与版本

- 适用型号：STM32F205RBT6
- 芯片/内核：Cortex-M0+ 32 MHz（超低功耗） / Cortex-M3 120 MHz
- 存储与 SDK：16–192 KB Flash，2–20 KB SRAM / 128 KB–1 MB Flash，64–128 KB SRAM；STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x
- 文档版本：ST RM0377 STM32L0x1/x2/x3 Reference Manual / STM32L0 系列数据手册 / ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TLS/DTLS/安全连接：HTTPS OTA 签名与防回滚
- 源平台口径：STM32L0 的 TLS/DTLS/安全连接 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。
- 目标平台口径：STM32F2 的 TLS/DTLS/安全连接 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。
- 表型/平台组：移植/验证（stm32 / stm32-f2）
- 核验日期：2026-12-16
- 本页编号：R05-003-stm32-f2-porting-tls

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32L0 平台迁到 STM32F2 平台**：本篇比较 STM32L0 与 STM32F2 在「HTTPS OTA 签名与防回滚」（TLS/DTLS/安全连接）上的实现差异，核验日期 2026-12-16，本表编号 R05-003-stm32-f2-porting-tls；源 SDK 基线 STM32CubeL0 v1.12.x，目标 SDK 基线 STM32CubeF2 v1.9.x，源文档 ST RM0377 STM32L0x1/x2/x3 Reference Manual，目标文档 ST RM0033 STM32F205/207/215/217 Reference Manual。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：STM32L0：无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设置），主控负责时间同步、证书槽位设置与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手。（STM32L0 的 TLS/DTLS/安全连接 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。）；STM32F2：在 LwIP 上运用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeF2 v1.9.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设置证书与握手。（STM32F2 的 TLS/DTLS/安全连接 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 USB DM/DP（PA11/PA12，按型号/封装复核，USB-OTG/FS 按系列支持） 与 mbedtls_x509_crt_parse 返回 -0x2180（PEM/DER 格式错） 分别来自源/目标，逐项查明后再动手改写。
3. **引脚/天线/电平/供电对照**：STM32L0：USART1 TX/RX（PA9/PA10，按 AF 表与封装复核；AT 模组交叉接线）；USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）。STM32F2：USART1 TX/RX（PA9/PA10，按 AF 表与封装复核；AT 模组交叉接线）；USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）。STM32L0：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32F2：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；建立逐引脚映射表，复核 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：STM32L0：USART_CR1；USART_CR2。STM32F2：FLASH_ACR/OPTION 字节（读保护/安全启动相关，按系列）；USART_CR1/USART_BRR（调试串口）。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ST RM0377 STM32L0x1/x2/x3 Reference Manual 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：STM32L0：HAL_UART_Init()；HAL_UART_Transmit()；命令 `echo verify`。STM32F2：mbedtls_ssl_init()；mbedtls_ssl_config_init()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设定与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档比对。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：STM32L0：握手失败优先比对证书有效期、CA 链、主机名与 broker 端口，勿关闭证书校验绕过；STM32F2：按 RTOS/主机资源评估 TLS 并发。对照表 5 行给出引脚/控制器/API/错误/复验维度，比对卡与示例向量带 R05-003-stm32-f2-porting-tls 定位码；先按 记录与复现时保留 USB DM/DP（PA11/PA12，按型号/封装比对，USB-OTG/FS 按系列支持） 与 mbedtls_x509_crt_parse 返回 -0x2180（PEM/DER 格式错） 建立差异清单，再按行复验，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉查验**：除本域 TLS/DTLS/安全连接 外，迁移还要查验 Wi-Fi/802.11（Wi-Fi）：STM32L0 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeL0 v1.12.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；STM32F2 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF2 v1.9.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；BLE/蓝牙低功耗（BLE）：STM32L0 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；STM32F2 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；以太网/LwIP（以太网）：STM32L0 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeL0 v1.12.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；STM32F2 内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeF2 v1.9.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；Thread/Zigbee/802.15.4（Thread）：STM32L0 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；STM32F2 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；LoRaWAN/Sub-GHz（LoRaWAN）：STM32L0 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；STM32F2 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MQTT/HTTP/应用协议（MQTT）：STM32L0 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeL0 v1.12.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本页以 AT 状态机为主线；STM32F2 在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeF2 v1.9.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载；TCP/UDP/IP/网络调试（TCP/UDP）：STM32L0 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeL0 v1.12.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连；STM32F2 在 LwIP netif 上采用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeF2 v1.9.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：STM32L0：W5500 SPI 以太网模块（PA5/6/7 + CS/INT）；ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）。STM32F2：内置 ETH RMII 接口（REF_CLK/MDIO/MDC/TXD/RXD，按 AF 表）；ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：STM32L0：熵源/时间未就绪导致随机数异常；TLS 会话内存不足导致模组重启；TLS alert handshake_failure（版本/套件不兼容）。STM32F2：DTLS 超时重传（UDP 丢包/MTU 分片）；TLS 版本/套件与 broker 不兼容（仅 1.2/1.3）；硬件加密加速未设置导致握手慢（时钟/库设置）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：STM32L0：TLS 会话占用模组内存，按需释放旧证书并限制并发连接；STM32F2：STM32 上 mbedTLS 需提供 CA 证书链、主机名与时间源（RTC 或 SNTP），设置各缓冲后调用 handshake，失败时用 mbedtls_strerror 看具体错误并先查证书/时间/主机名。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ST RM0377 STM32L0x1/x2/x3 Reference Manual 与目标 SDK 版本比对勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 STM32F2 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 STM32L0 与 STM32F2 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-003-stm32-f2-porting-tls；源侧 STM32L0 根据 ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR） 与 ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 STM32F2 根据 ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | STM32L0 做法/寄存器/API | STM32F2 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | STM32L0：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | STM32F2：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | 按「HTTPS OTA 签名与防回滚」逐项改写并回归；先查 STM32L0 与 STM32F2 的协议能力口径，再执行验证步骤（R05-003） |
| 控制器实例/寄存器/接口 | STM32L0：USART_CR1 | STM32F2：FLASH_ACR/OPTION 字节（读保护/安全启动相关，按系列） | 按「HTTPS OTA 签名与防回滚」逐项改写并回归；先查 STM32L0 与 STM32F2 的协议能力口径，再执行验证步骤（R05-003） |
| API/命令/工具链 | STM32L0：HAL_UART_Init() | STM32F2：mbedtls_ssl_init() | 按「HTTPS OTA 签名与防回滚」逐项改写并回归；先查 STM32L0 与 STM32F2 的协议能力口径，再执行验证步骤（R05-003） |
| 错误码/重试/日志 | STM32L0：熵源/时间未就绪导致随机数异常 | STM32F2：DTLS 超时重传（UDP 丢包/MTU 分片） | 按「HTTPS OTA 签名与防回滚」逐项改写并回归；先查 STM32L0 与 STM32F2 的协议能力口径，再执行验证步骤（R05-003） |
| 固件/安全/验证与回归 | STM32L0：cmake --build build --target firmware | STM32F2：cmake --build build --target firmware | 按「HTTPS OTA 签名与防回滚」逐项改写并回归；先查 STM32L0 与 STM32F2 的协议能力口径，再执行验证步骤（R05-003） |

## 命令 / 代码片段

### STM32L0 侧片段

```c
/* STM32Cube HAL · STM32L0 · STM32L0 · R05-003
 * 主题: HTTPS OTA 签名与防回滚 | SDK: STM32CubeL0 v1.12.x / HAL v1.12.x / LL v1.12.x */
#include "stm32l0xx_hal.h"
static const uint8_t ssl_cmd[] = "AT+CIPSTART=\"SSL\",\"broker.local\",8883\r\n";
void r05_tls_at(UART_HandleTypeDef *huart) {
    /* 外接 ESP-AT 模组终止 TLS：先同步时间并配置证书槽位/CA/SNI */
    HAL_UART_Transmit(huart, (uint8_t *)ssl_cmd, sizeof(ssl_cmd) - 1, 100);
    /* 等 CONNECT/OK 后再 CIPSEND；失败查证书有效期/CA 链/主机名（USART_CR1） */
}
```

### STM32F2 侧片段

```c
/* STM32Cube HAL · STM32F2 · STM32F205RBT6 · R05-003
 * 主题: HTTPS OTA 签名与防回滚 | SDK: STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x */
#include "stm32f2xx_hal.h"
#include "mbedtls/ssl.h"
#include "mbedtls/x509_crt.h"
void r05_tls_lwip(void) {
    /* mbedTLS 客户端：mbedtls_ssl_init/config_defaults -> x509_crt_parse(CA)
     * -> ssl_setup/set_hostname/set_bio -> ssl_handshake -> ssl_write/ssl_read
     * 握手失败用 mbedtls_strerror 定位；证书/时间/SNI 与缓冲见 ETH_MACCR/ETH_DMABMR（ETH 系列） */
    (void)0;
}
```

## 使用与核验建议

本表面向 STM32F2（STM32F205RBT6）的「HTTPS OTA 签名与防回滚」场景，先锁定焦点接口 GPIO 输出/模式设定寄存器（PHY 复位/中断，按系列 RM） 与 mbedtls_x509_crt_parse 返回 -0x2180（PEM/DER 格式错），再按对照表规划引脚、电平、协议栈设定、命令与复验点。 本页给出从 STM32L0 平台迁到 STM32F2 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；宜先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-003-stm32-f2-porting-tls）。

## 易错点与边界条件

- DTLS 超时重传（UDP 丢包/MTU 分片）（本篇 R05-003-stm32-f2-porting-tls 观察项）。
- TLS 版本/套件与 broker 不兼容（仅 1.2/1.3）（本篇 R05-003-stm32-f2-porting-tls 观察项）。
- 硬件加密加速未设定导致握手慢（时钟/库设定）（本篇 R05-003-stm32-f2-porting-tls 观察项）。
- 电气与射频边界：STM32L0：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32F2：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「HTTPS OTA 签名与防回滚」结果，超出本表手册范围的操作不得作为量产依据。（本表 R05-003-stm32-f2-porting-tls）
- 版本边界：R05-003-stm32-f2-porting-tls 以 STM32CubeL0 v1.12.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32L0 平台迁到 STM32F2 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 STM32L0 与 STM32F2 的 TLS/DTLS/安全连接 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 GPIO 输出/模式配置寄存器（PHY 复位/中断，按系列 RM） 的目标接口与 stm32-l0→stm32-f2 差异（R05-003-stm32-f2-porting-tls）。
- 步骤 2（控制器/寄存器/接口）：把源侧 USART_CR1 改写为目标侧 FLASH_ACR/OPTION 字节（读保护/安全启动相关，按系列），重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-003-stm32-f2-porting-tls）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 HAL_UART_Init() 改写为目标侧 mbedtls_ssl_init()，重写连接/收发/重试/TLS 证书与 DTLS 超时重传（UDP 丢包/MTU 分片） 的错误恢复（R05-003-stm32-f2-porting-tls）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cmake --build build --target firmware` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-003-stm32-f2-porting-tls）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 STM32F2 版本、实测数据与遗留差异（R05-003-stm32-f2-porting-tls）。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（STM32F205RBT6）：围绕「HTTPS OTA 签名与防回滚」在 GPIO 输出/模式设定寄存器（PHY 复位/中断，按系列 RM） 上搭建最小测试，记录 `STM32CubeMX -q project.ioc` 的输出，并查验 `CRYP/AES/SHA 寄存器（按系列与 ST 加密库设定）` 的读回值。
- 任务 B：以 mbedtls_x509_crt_parse 返回 -0x2180（PEM/DER 格式错） 作交叉查验，对照 `FLASH_ACR/OPTION 字节（读保护/安全启动相关，按系列）` 与 `SWDIO/SWCLK（PA13/PA14，调试与烧录保留）` 查验电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「主机名不匹配（未设 hostname/SNI 或 SAN 不一致）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32F205RBT6｜SDK STM32CubeL0 v1.12.x｜文档 ST RM0377 STM32L0x1/x2/x3 Reference Manual｜主题：TLS/DTLS/安全连接（交叉八类）｜R05-003｜本表 R05-003-stm32-f2-porting-tls｜核验人/日期：______。

```bash
# R05-003 复核命令单 | STM32F2 | STM32F205RBT6
# 主题: HTTPS OTA 签名与防回滚 | 域: TLS/DTLS/安全连接 | 焦点: GPIO 输出/模式配置寄存器（PHY 复位/中断，按系列 RM）
picocom -b 115200 /dev/ttyUSB0
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
openocd -f interface/stlink.cfg -f target/stm32f2x.cfg
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | SWDIO/SWCLK（PA13/PA14，调试与烧录保留）；NRST/BOOT0（复位与启动模式，外设不得强拉） | FLASH_ACR/OPTION 字节（读保护/安全启动相关，按系列） / USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） 的复用、电平与天线净空核对 | R05-003-P015 |
| 寄存器/接口与配置值（示例） | ETH_DMASR（收发状态） / CRYP/AES/SHA 寄存器（按系列与 ST 加密库配置） | 示例位域/配置值 0x25；按 ST RM0377 STM32L0x1/x2/x3 Reference Manual 读回 | R05-003-R632 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 20 ms；超时示例 1911 ms；速率档位示例 700 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T205 |
| 保护/恢复与错误项 | 错误示例：RAM/栈不足导致握手失败（mbedTLS 缓冲/并发会话过多）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E482 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` | STM32F205RBT6；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C895 |

- 本页核对顺序：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） → ETH_DMASR（收发状态） → RAM/栈不足导致握手失败（mbedTLS 缓冲/并发会话过多） → `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-stm32-f2-porting-tls-0680；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TLS/DTLS/安全连接） | NRST/BOOT0（复位与启动模式，外设不得强拉） | USART_CR1/USART_BRR（调试串口） | tcpip_init()/netif_add()（LwIP 侧） | TLS 版本/套件与 broker 不兼容（仅 1.2/1.3） | `STM32CubeMX -q project.ioc` | R05-003-stm32-f2-porting-tls-S1-2003 |
| 快照 2（TLS/DTLS/安全连接） | 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） | RTC_CR/RTC_TR（时间戳/HTTPS 证书校验时间） | mbedtls_ssl_init() | 硬件加密加速未配置导致握手慢（时钟/库配置） | `cmake --build build --target firmware` | R05-003-stm32-f2-porting-tls-S2-2518 |
| 快照 3（TLS/DTLS/安全连接） | 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） | GPIO 输出/模式配置寄存器（PHY 复位/中断，按系列 RM） | mbedtls_ssl_config_init() | mbedtls_ssl_handshake 返回 -0x2700（证书校验失败/CA 链或时间） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-003-stm32-f2-porting-tls-S3-4531 |
| 快照 4（TLS/DTLS/安全连接） | mbedTLS SSL 配置/证书链/熵源（RAM 预算） | ETH_MACCR/ETH_DMABMR（ETH 系列） | mbedtls_ssl_config_defaults() | mbedtls_x509_crt_parse 返回 -0x2180（PEM/DER 格式错） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-003-stm32-f2-porting-tls-S4-0231 |
| 快照 5（TLS/DTLS/安全连接） | 硬件加密加速（AES/SHA/RSA，按型号与 STM32Cube 配置） | ETH_DMASR（收发状态） | mbedtls_x509_crt_parse() | 证书过期或 RTC 时间未同步（NotBefore/NotAfter） | `picocom -b 115200 /dev/ttyUSB0` | R05-003-stm32-f2-porting-tls-S5-9375 |
| 快照 6（TLS/DTLS/安全连接） | USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | RNG_CR/RNG_SR（硬件随机数，按型号） | mbedtls_ssl_setup() | 主机名不匹配（未设 hostname/SNI 或 SAN 不一致） | `arm-none-eabi-gcc --version` | R05-003-stm32-f2-porting-tls-S6-4593 |
| 快照 7（TLS/DTLS/安全连接） | USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | CRYP/AES/SHA 寄存器（按系列与 ST 加密库配置） | mbedtls_ssl_set_hostname() | RAM/栈不足导致握手失败（mbedTLS 缓冲/并发会话过多） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R05-003-stm32-f2-porting-tls-S7-8409 |
| 快照 8（TLS/DTLS/安全连接） | SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | FLASH_ACR/OPTION 字节（读保护/安全启动相关，按系列） | mbedtls_ssl_set_bio() | 熵源未就绪/RNG 初始化失败（TRNG 时钟未使能） | `openocd -f interface/stlink.cfg -f target/stm32f2x.cfg` | R05-003-stm32-f2-porting-tls-S8-5847 |
| 快照 9（TLS/DTLS/安全连接） | I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | USART_CR1/USART_BRR（调试串口） | mbedtls_ssl_handshake() | DTLS 超时重传（UDP 丢包/MTU 分片） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` | R05-003-stm32-f2-porting-tls-S9-8845 |
| 快照 10（TLS/DTLS/安全连接） | USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | RTC_CR/RTC_TR（时间戳/HTTPS 证书校验时间） | mbedtls_ssl_write() | TLS 版本/套件与 broker 不兼容（仅 1.2/1.3） | `arm-none-eabi-size build/firmware.elf` | R05-003-stm32-f2-porting-tls-S10-7943 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-EC-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V366 |
| V2 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-BC-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V064 |
| V3 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-F1-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V279 |
| V4 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-1E-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V719 |
| V5 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-F2-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V575 |
| V6 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-09-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V674 |
| V7 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-DC-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V352 |
| V8 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-3C-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V971 |
| V9 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-67-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V447 |
| V10 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-32-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V744 |

## 来源与口径

- ST RM0377 STM32L0x1/x2/x3 Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32L0 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R05-003-stm32-f2-porting-tls）：适用 STM32F205RBT6，主题「HTTPS OTA 签名与防回滚」，域 TLS/DTLS/安全连接 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-001（同系列同表型）](./r05-stm32-f2-porting-001.md)
- [上一轮同类速查表 R04](./r04-stm32-f2-porting-003.md)
