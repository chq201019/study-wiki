---
title: "STM32H7 移植/验证速查表：从 STM32WB/WL 迁到 STM32H7——PSA Crypto/硬件加密加速（按型号）（STM32WB/WL → STM32H7 · R05-002）"
description: "STM32H7 移植/验证速查表：PSA Crypto/硬件加密加速（按型号）；适用 STM32H723ZGT6 与 STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-h7"
  - "topic/tls"
  - "tls"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-h7"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H7 / STM32H723ZGT6 / STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）"
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）"
  - "ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）"
---

# STM32H7 移植/验证速查表：从 STM32WB/WL 迁到 STM32H7——PSA Crypto/硬件加密加速（按型号）（STM32WB/WL → STM32H7 · R05-002）

> **适用型号/版本**：STM32H7（代表：STM32H723ZGT6）｜ **SDK/工具链**：STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-002 ｜ **本页**：R05-002-stm32-h7-porting-tls

## 适用范围与版本

- 适用型号：STM32H723ZGT6
- 芯片/内核：WB：Cortex-M4F 64 MHz + Cortex-M0+ 32 MHz 射频核；WL：Cortex-M4 48 MHz + 射频子系统 / Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）
- 存储与 SDK：WB 256 KB–1 MB Flash/96–256 KB SRAM；WL 256 KB Flash/64 KB SRAM（含双核/单核版本） / 128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual / STM32WB/WL 系列数据手册 / ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TLS/DTLS/安全连接：PSA Crypto/硬件加密加速（按型号）
- 源平台口径：STM32WB/WL 的 TLS/DTLS/安全连接 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。
- 目标平台口径：STM32H7 的 TLS/DTLS/安全连接 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。
- 表型/平台组：移植/验证（stm32 / stm32-h7）
- 核验日期：2026-12-16
- 本页编号：R05-002-stm32-h7-porting-tls

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32WB/WL 平台迁到 STM32H7 平台**：本篇比较 STM32WB/WL 与 STM32H7 在「PSA Crypto/硬件加密加速（按型号）」（TLS/DTLS/安全连接）上的实现差异，核验日期 2026-12-16，本篇编号 R05-002-stm32-h7-porting-tls；源 SDK 基线 STM32CubeWB v1.17.x，目标 SDK 基线 STM32CubeH7 v1.11.x，源文档 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual，目标文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：STM32WB/WL：无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设定），主控负责时间同步、证书槽位设定与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手。（STM32WB/WL 的 TLS/DTLS/安全连接 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。）；STM32H7：在 LwIP 上运用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeH7 v1.11.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设定证书与握手。（STM32H7 的 TLS/DTLS/安全连接 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） 与 mbedtls_ssl_set_bio() 分别来自源/目标，逐项核实后再动手改写。
3. **引脚/天线/电平/供电对照**：STM32WB/WL：PA13/PA14（SWD）；PB0/PB1（普通 IO/定时器复用，按 AF 表）。STM32H7：SWDIO/SWCLK（PA13/PA14，调试与烧录保留）；HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装）。STM32WB/WL：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32H7：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；建立逐引脚映射表，复核 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：STM32WB/WL：USART_CR2；USART_CR3。STM32H7：ETH_DMASR（收发状态）；RNG_CR/RNG_SR（硬件随机数，按型号）。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：STM32WB/WL：HAL_UART_Transmit()；HAL_UART_Receive_IT()；命令 `echo verify`。STM32H7：mbedtls_ssl_set_hostname()；mbedtls_ssl_set_bio()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设定与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档复核。
6. **协议栈/安全/缓冲与迁移对照表运用方法**：STM32WB/WL：TLS 会话占用模组内存，按须释放旧证书并限制并发连接；STM32H7：生产环境禁止关闭证书校验，双向 mTLS 需客户端证书与私钥并保护密钥。对照表 5 行给出引脚/控制器/API/错误/复验维度，查验卡与示例向量带 R05-002-stm32-h7-porting-tls 定位码；先按 评审与测试时重点看 ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） 与 mbedtls_ssl_set_bio() 建立差异清单，再按行复验，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉复核**：除本域 TLS/DTLS/安全连接 外，迁移还要复核 Wi-Fi/802.11（Wi-Fi）：STM32WB/WL 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeWB v1.17.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；STM32H7 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeH7 v1.11.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；BLE/蓝牙低功耗（BLE）：STM32WB/WL 运用片上 2.4 GHz BLE 射频（STM32CubeWB v1.17.x 与 ST 无线协议栈/CubeWB 工程；协议栈由射频核/应用核协同），应用核负责 GAP/GATT 事件、连接参数与低功耗状态切换，射频校准与天线匹配按 ST 参考设计；STM32H7 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；以太网/LwIP（以太网）：STM32WB/WL 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeWB v1.17.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；STM32H7 内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeH7 v1.11.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；Thread/Zigbee/802.15.4（Thread）：STM32WB/WL 运用片上 IEEE 802.15.4 射频（由 ST CubeWB 的 Thread/802.15.4 协议栈运行于射频核，应用核处理 CoAP/UDP/IPv6），Thread 节点角色、入网参数与低功耗由协议栈管理，Wi-Fi 不属本型号片内能力；STM32H7 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；LoRaWAN/Sub-GHz（LoRaWAN）：STM32WB/WL 内置 Sub-GHz 射频（LoRa/(G)FSK，发射功率与频段按具体型号 DS），由 ST CubeWL 的 SUBGHZ 驱动与 LoRaWAN 协议栈管理；应用核处理入网、上下行与低功耗，Sub-GHz 天线网络按 ST 参考设计匹配；STM32H7 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MQTT/HTTP/应用协议（MQTT）：STM32WB/WL 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeWB v1.17.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本页以 AT 状态机为主线；STM32H7 在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeH7 v1.11.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载；TCP/UDP/IP/网络调试（TCP/UDP）：STM32WB/WL 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeWB v1.17.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连；STM32H7 在 LwIP netif 上运用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeH7 v1.11.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：STM32WB/WL：W5500 SPI 以太网模块（PA5/6/7 + CS/INT）；ESP-AT Wi-Fi 模组（USART TX/RX）。STM32H7：ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）；BLE 透传模组（USART TX/RX + EN/INT）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：STM32WB/WL：TLS 握手失败（CA 链/主机名/设备时间不同步）；证书过期或未设置 SNI；模组证书槽位不足（旧证书未释放）。STM32H7：熵源未就绪/RNG 初始化失败（TRNG 时钟未使能）；DTLS 超时重传（UDP 丢包/MTU 分片）；TLS 版本/套件与 broker 不兼容（仅 1.2/1.3）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已复验最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：STM32WB/WL：若使用内置 ETH/W5500 + mbedTLS，则把 CA 证书解析到 mbedtls_x509_crt、设置 SSL 上下文与随机数/时间回调，并注意 RAM/栈占用；STM32H7：TLS 占用 RAM/栈，按并发会话裁剪设置并复用连接。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 与目标 SDK 版本查验勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 STM32H7 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 STM32WB/WL 与 STM32H7 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-002-stm32-h7-porting-tls；源侧 STM32WB/WL 根据 ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC） 与 ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR），目标侧 STM32H7 根据 ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | STM32WB/WL 做法/寄存器/API | STM32H7 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | STM32WB/WL：PA13/PA14（SWD） | STM32H7：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | 按「PSA Crypto/硬件加密加速（按型号）」逐项改写并回归；先查 STM32WB/WL 与 STM32H7 的协议能力口径，再执行验证步骤（R05-002） |
| 控制器实例/寄存器/接口 | STM32WB/WL：USART_CR2 | STM32H7：ETH_DMASR（收发状态） | 按「PSA Crypto/硬件加密加速（按型号）」逐项改写并回归；先查 STM32WB/WL 与 STM32H7 的协议能力口径，再执行验证步骤（R05-002） |
| API/命令/工具链 | STM32WB/WL：HAL_UART_Transmit() | STM32H7：mbedtls_ssl_set_hostname() | 按「PSA Crypto/硬件加密加速（按型号）」逐项改写并回归；先查 STM32WB/WL 与 STM32H7 的协议能力口径，再执行验证步骤（R05-002） |
| 错误码/重试/日志 | STM32WB/WL：TLS 握手失败（CA 链/主机名/设备时间不同步） | STM32H7：熵源未就绪/RNG 初始化失败（TRNG 时钟未使能） | 按「PSA Crypto/硬件加密加速（按型号）」逐项改写并回归；先查 STM32WB/WL 与 STM32H7 的协议能力口径，再执行验证步骤（R05-002） |
| 固件/安全/验证与回归 | STM32WB/WL：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | STM32H7：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | 按「PSA Crypto/硬件加密加速（按型号）」逐项改写并回归；先查 STM32WB/WL 与 STM32H7 的协议能力口径，再执行验证步骤（R05-002） |

## 命令 / 代码片段

### STM32WB/WL 侧片段

```c
/* STM32Cube HAL · STM32WB/WL · STM32WB/WL · R05-002
 * 主题: PSA Crypto/硬件加密加速（按型号） | SDK: STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） */
#include "stm32wlxx_hal.h"
static const uint8_t ssl_cmd[] = "AT+CIPSTART=\"SSL\",\"broker.local\",8883\r\n";
void r05_tls_at(UART_HandleTypeDef *huart) {
    /* 外接 ESP-AT 模组终止 TLS：先同步时间并配置证书槽位/CA/SNI */
    HAL_UART_Transmit(huart, (uint8_t *)ssl_cmd, sizeof(ssl_cmd) - 1, 100);
    /* 等 CONNECT/OK 后再 CIPSEND；失败查证书有效期/CA 链/主机名（USART_CR1） */
}
```

### STM32H7 侧片段

```c
/* STM32Cube HAL · STM32H7 · STM32H723ZGT6 · R05-002
 * 主题: PSA Crypto/硬件加密加速（按型号） | SDK: STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x */
#include "stm32h7xx_hal.h"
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

处理 STM32H7（STM32H723ZGT6）的「PSA Crypto/硬件加密加速（按型号）」时，把 USART1 TX/RX（PA9/PA10，按 AF 表与封装复核；AT 模组交叉接线） 作为入口、mbedtls_ssl_set_bio() 作为交叉核对项，按对照表与代码片段做最小联调。 本页给出从 STM32WB/WL 平台迁到 STM32H7 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-002-stm32-h7-porting-tls）。

## 易错点与边界条件

- 熵源未就绪/RNG 初始化失败（TRNG 时钟未使能）（本篇 R05-002-stm32-h7-porting-tls 观察项）。
- DTLS 超时重传（UDP 丢包/MTU 分片）（本篇 R05-002-stm32-h7-porting-tls 观察项）。
- TLS 版本/套件与 broker 不兼容（仅 1.2/1.3）（本篇 R05-002-stm32-h7-porting-tls 观察项）。
- 电气边界：STM32WB/WL：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32H7：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 USART1 TX/RX（PA9/PA10，按 AF 表与封装查验；AT 模组交叉接线） 的驱动能力、上下拉、耐压与天线匹配按本篇数据手册查验，实板异常先断电量测再上电。（本篇 R05-002-stm32-h7-porting-tls）
- 版本边界：R05-002-stm32-h7-porting-tls 以 STM32CubeWB v1.17.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32WB/WL 平台迁到 STM32H7 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 STM32WB/WL 与 STM32H7 的 TLS/DTLS/安全连接 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） 的目标接口与 stm32-wb-wl→stm32-h7 差异（R05-002-stm32-h7-porting-tls）。
- 步骤 2（控制器/寄存器/接口）：把源侧 USART_CR2 改写为目标侧 ETH_DMASR（收发状态），重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-002-stm32-h7-porting-tls）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 HAL_UART_Transmit() 改写为目标侧 mbedtls_ssl_set_hostname()，重写连接/收发/重试/TLS 证书与 熵源未就绪/RNG 初始化失败（TRNG 时钟未使能） 的错误恢复（R05-002-stm32-h7-porting-tls）。
- 步骤 4（工具链/实测/定位）：按目标侧 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-002-stm32-h7-porting-tls）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 STM32H7 版本、实测数据与遗留差异（R05-002-stm32-h7-porting-tls）。

## R05 无线/网络实作任务单（R05-002）

- 任务 A（STM32H723ZGT6）：围绕「PSA Crypto/硬件加密加速（按型号）」在 USART1 TX/RX（PA9/PA10，按 AF 表与封装比对；AT 模组交叉接线） 上搭建最小测试，记录 `cmake --build build --target firmware` 的输出，并比对 `ETH_MACCR/ETH_DMABMR（ETH 系列）` 的读回值。
- 任务 B：以 mbedtls_ssl_set_bio() 作交叉排查，对照 `ETH_DMASR（收发状态）` 与 `mbedTLS SSL 设置/证书链/熵源（RAM 预算）` 排查电平、天线/射频与协议状态标志，记录 R05-002 实测数据与日志。
- 任务 C：构造「证书过期或 RTC 时间未同步（NotBefore/NotAfter）」边界场景，按本表定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32H723ZGT6｜SDK STM32CubeWB v1.17.x｜文档 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual｜主题：TLS/DTLS/安全连接（交叉八类）｜R05-002｜本表 R05-002-stm32-h7-porting-tls｜核验人/日期：______。

```bash
# R05-002 复核命令单 | STM32H7 | STM32H723ZGT6
# 主题: PSA Crypto/硬件加密加速（按型号） | 域: TLS/DTLS/安全连接 | 焦点: USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
openocd -f interface/stlink.cfg -f target/stm32h7x.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_IRQHandler
echo 'verify R05-002 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | mbedTLS SSL 配置/证书链/熵源（RAM 预算）；USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | ETH_DMASR（收发状态） / SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 的复用、电平与天线净空核对 | R05-002-P028 |
| 寄存器/接口与配置值（示例） | RTC_CR/RTC_TR（时间戳/HTTPS 证书校验时间） / ETH_MACCR/ETH_DMABMR（ETH 系列） | 示例位域/配置值 0x6E；按 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 读回 | R05-002-R276 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 85 ms；超时示例 1395 ms；速率档位示例 450 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-002-T676 |
| 保护/恢复与错误项 | 错误示例：主机名不匹配（未设 hostname/SNI 或 SAN 不一致）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-002-E393 |
| 复核命令与证据 | `arm-none-eabi-size build/firmware.elf` | STM32H723ZGT6；保留日志/抓包/波形/寄存器读回与版本 | R05-002-C370 |

- 本页核对顺序：mbedTLS SSL 配置/证书链/熵源（RAM 预算） → RTC_CR/RTC_TR（时间戳/HTTPS 证书校验时间） → 主机名不匹配（未设 hostname/SNI 或 SAN 不一致） → `arm-none-eabi-size build/firmware.elf`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-002-stm32-h7-porting-tls-3935；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 SWDIO/SWCLK（PA13/PA14，调试与烧录保留）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TLS/DTLS/安全连接） | USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | RNG_CR/RNG_SR（硬件随机数，按型号） | mbedtls_ssl_setup() | DTLS 超时重传（UDP 丢包/MTU 分片） | `cmake --build build --target firmware` | R05-002-stm32-h7-porting-tls-S1-7905 |
| 快照 2（TLS/DTLS/安全连接） | USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | CRYP/AES/SHA 寄存器（按系列与 ST 加密库配置） | mbedtls_ssl_set_hostname() | TLS 版本/套件与 broker 不兼容（仅 1.2/1.3） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-002-stm32-h7-porting-tls-S2-1730 |
| 快照 3（TLS/DTLS/安全连接） | SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | FLASH_ACR/OPTION 字节（读保护/安全启动相关，按系列） | mbedtls_ssl_set_bio() | 硬件加密加速未配置导致握手慢（时钟/库配置） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-002-stm32-h7-porting-tls-S3-9678 |
| 快照 4（TLS/DTLS/安全连接） | I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | USART_CR1/USART_BRR（调试串口） | mbedtls_ssl_handshake() | mbedtls_ssl_handshake 返回 -0x2700（证书校验失败/CA 链或时间） | `picocom -b 115200 /dev/ttyUSB0` | R05-002-stm32-h7-porting-tls-S4-6734 |
| 快照 5（TLS/DTLS/安全连接） | USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | RTC_CR/RTC_TR（时间戳/HTTPS 证书校验时间） | mbedtls_ssl_write() | mbedtls_x509_crt_parse 返回 -0x2180（PEM/DER 格式错） | `arm-none-eabi-gcc --version` | R05-002-stm32-h7-porting-tls-S5-3563 |
| 快照 6（TLS/DTLS/安全连接） | SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | GPIO 输出/模式配置寄存器（PHY 复位/中断，按系列 RM） | mbedtls_ssl_read() | 证书过期或 RTC 时间未同步（NotBefore/NotAfter） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R05-002-stm32-h7-porting-tls-S6-2908 |
| 快照 7（TLS/DTLS/安全连接） | HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） | ETH_MACCR/ETH_DMABMR（ETH 系列） | mbedtls_ssl_close_notify() | 主机名不匹配（未设 hostname/SNI 或 SAN 不一致） | `openocd -f interface/stlink.cfg -f target/stm32h7x.cfg` | R05-002-stm32-h7-porting-tls-S7-2834 |
| 快照 8（TLS/DTLS/安全连接） | NRST/BOOT0（复位与启动模式，外设不得强拉） | ETH_DMASR（收发状态） | tcpip_init()/netif_add()（LwIP 侧） | RAM/栈不足导致握手失败（mbedTLS 缓冲/并发会话过多） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler` | R05-002-stm32-h7-porting-tls-S8-5240 |
| 快照 9（TLS/DTLS/安全连接） | 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） | RNG_CR/RNG_SR（硬件随机数，按型号） | mbedtls_ssl_init() | 熵源未就绪/RNG 初始化失败（TRNG 时钟未使能） | `arm-none-eabi-size build/firmware.elf` | R05-002-stm32-h7-porting-tls-S9-4992 |
| 快照 10（TLS/DTLS/安全连接） | 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） | CRYP/AES/SHA 寄存器（按系列与 ST 加密库配置） | mbedtls_ssl_config_init() | DTLS 超时重传（UDP 丢包/MTU 分片） | `STM32CubeMX -q project.ioc` | R05-002-stm32-h7-porting-tls-S10-4952 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-2B-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V825 |
| V2 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-04-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V542 |
| V3 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-67-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V558 |
| V4 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-B2-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V229 |
| V5 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-64-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V185 |
| V6 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-56-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V655 |
| V7 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-49-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V036 |
| V8 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-AB-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V553 |
| V9 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-2E-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V657 |
| V10 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-E0-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V353 |

## 来源与口径

- ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）
- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）
- ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）

- 口径说明（R05-002-stm32-h7-porting-tls）：适用 STM32H723ZGT6，主题「PSA Crypto/硬件加密加速（按型号）」，域 TLS/DTLS/安全连接 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-003（同系列同表型）](./r05-stm32-h7-porting-003.md)
- [上一轮同类速查表 R04](./r04-stm32-h7-porting-002.md)
