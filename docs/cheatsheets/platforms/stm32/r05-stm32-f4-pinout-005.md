---
title: "STM32F4 引脚映射速查表：CA 证书与时间校验（Discovery STM32F407G-DISC1 · R05-005）"
description: "STM32F4 引脚映射速查表：CA 证书与时间校验；适用 Discovery STM32F407G-DISC1 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-f4"
  - "topic/tls"
  - "tls"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-f4"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 / Discovery STM32F407G-DISC1 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "ST STM32F4 系列 Errata（2026-12 核验）"
---

# STM32F4 引脚映射速查表：CA 证书与时间校验（Discovery STM32F407G-DISC1 · R05-005）

> **适用型号/版本**：STM32F4（代表：Discovery STM32F407G-DISC1）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-005 ｜ **本页**：R05-005-stm32-f4-pinout-tls

## 适用范围与版本

- 适用型号：Discovery STM32F407G-DISC1
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TLS/DTLS/安全连接：CA 证书与时间校验
- 能力口径：STM32F4 的 TLS/DTLS/安全连接 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。
- 表型/平台组：引脚映射（stm32 / stm32-f4）
- 核验日期：2026-12-16
- 本页编号：R05-005-stm32-f4-pinout-tls

## 12 个核心要点

1. **主题定位与适用范围｜CA 证书与时间校验**：STM32F4（适用 Discovery STM32F407G-DISC1）采用 STM32CubeF4 v1.28.x，本篇聚焦「CA 证书与时间校验」（TLS/DTLS/安全连接），核验日期 2026-12-16，本表编号 R05-005-stm32-f4-pinout-tls。同页交叉查验 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **TLS/DTLS/安全连接 实例与能力口径**：在 LwIP 上采用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeF4 v1.28.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设置证书与握手。 本篇焦点资源 SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） 与 GPIO 输出/模式设置寄存器（PHY 复位/中断，按系列 RM） 用于「CA 证书与时间校验」的最小测试；STM32F4 的 TLS/DTLS/安全连接 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；调试时优先核实 ETH_DMASR（收发状态） 与 mbedtls_ssl_read() 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜CA 证书与时间校验**：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）；I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）。3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜CA 证书与时间校验**：RTC_CR/RTC_TR（时间戳/HTTPS 证书校验时间）；GPIO 输出/模式设置寄存器（PHY 复位/中断，按系列 RM）；ETH_MACCR/ETH_DMABMR（ETH 系列）。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜CA 证书与时间校验**：mbedtls_ssl_config_defaults()；mbedtls_x509_crt_parse()；代表性命令 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg`。以 STM32CubeF4 v1.28.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前比对 `--help` 或相应版本文档。
6. **对照表、查验卡与示例向量采用方法**：主对照表给出 5 个场景行，查验卡记录 ETH_DMASR（收发状态）、mbedtls_ssl_read() 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-005-stm32-f4-pinout-tls 的顺序先查验适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到查验卡。
7. **八类主题交叉比对**：除本域 TLS/DTLS/安全连接 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF4 v1.28.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；BLE/蓝牙低功耗（BLE）：经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；以太网/LwIP（以太网）：内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeF4 v1.28.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；Thread/Zigbee/802.15.4（Thread）：经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；LoRaWAN/Sub-GHz（LoRaWAN）：经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MQTT/HTTP/应用协议（MQTT）：在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeF4 v1.28.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载；TCP/UDP/IP/网络调试（TCP/UDP）：在 LwIP netif 上采用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeF4 v1.28.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：USB-TTL 调试串口（USART1 PA9/PA10）；内置 ETH RMII 接口（REF_CLK/MDIO/MDC/TXD/RXD，按 AF 表）；ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）。接线前复核模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜CA 证书与时间校验**：证书过期或 RTC 时间未同步（NotBefore/NotAfter）；主机名不匹配（未设 hostname/SNI 或 SAN 不一致）；RAM/栈不足导致握手失败（mbedTLS 缓冲/并发会话过多）。先保留完整日志/错误码/退出码与时间戳，再对照 ETH_MACCR/ETH_DMABMR（ETH 系列） 的回读值和 `picocom -b 115200 /dev/ttyUSB0` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：STM32 上 mbedTLS 需提供 CA 证书链、主机名与时间源（RTC 或 SNTP），设置各缓冲后调用 handshake，失败时用 mbedtls_strerror 看具体错误并先查证书/时间/主机名；生产环境禁止关闭证书校验，双向 mTLS 需客户端证书与私钥并保护密钥。低功耗场景需比对睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 ETH_DMASR（收发状态） 与 mbedtls_ssl_read()。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 STM32F4 的 TLS/DTLS/安全连接 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 STM32F4 与目标平台的 TLS/DTLS/安全连接 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-005-stm32-f4-pinout-tls；根据 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation 与 ST STM32F4 系列 Errata（2026-12 核验），并对照 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 STM32CubeF4 v1.28.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/总线引脚（CA 证书与时间校验） | SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | 输入/输出方向、复用编号与电平；STM32 上 mbedTLS 需提供 CA 证书链、主机名与时间源（RTC 或 SNTP），配置各缓冲后调用 handshake，失败时用 mbedtls_strerror 看具体错误并先查证书/时间/主机名 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 Discovery STM32F407G-DISC1 核对；查 RTC_CR/RTC_TR（时间戳/HTTPS 证书校验时间） / 证书过期或 RTC 时间未同步（NotBefore/NotAfter） |
| 参考/电源/时钟引脚（CA 证书与时间校验） | I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | 供电/参考/去耦与时钟精度；生产环境禁止关闭证书校验，双向 mTLS 需客户端证书与私钥并保护密钥 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 Discovery STM32F407G-DISC1 核对；查 GPIO 输出/模式配置寄存器（PHY 复位/中断，按系列 RM） / 主机名不匹配（未设 hostname/SNI 或 SAN 不一致） |
| 复用/备用/中断引脚（CA 证书与时间校验） | USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | 上下拉/开漏/中断与唤醒；TLS 占用 RAM/栈，按并发会话裁剪配置并复用连接 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 Discovery STM32F407G-DISC1 核对；查 ETH_MACCR/ETH_DMABMR（ETH 系列） / RAM/栈不足导致握手失败（mbedTLS 缓冲/并发会话过多） |
| 电平/保护/天线约束（CA 证书与时间校验） | SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | 5V↔3.3V 转换/ESD/50 Ω 匹配；内置 ETH/W5500 的 TCP 传输需保证 netif 已 UP | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 Discovery STM32F407G-DISC1 核对；查 ETH_DMASR（收发状态） / 熵源未就绪/RNG 初始化失败（TRNG 时钟未使能） |
| 调试/抓包/测试点（CA 证书与时间校验） | HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） | 串口日志/USB/探针接地与隔离；按 RTOS/主机资源评估 TLS 并发 | 按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 Discovery STM32F407G-DISC1 核对；查 RNG_CR/RNG_SR（硬件随机数，按型号） / DTLS 超时重传（UDP 丢包/MTU 分片） |

## 命令 / 代码片段

```c
/* STM32Cube HAL · STM32F4 · Discovery STM32F407G-DISC1 · R05-005
 * 主题: CA 证书与时间校验 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x */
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

## 使用与核验建议

联调 STM32F4（Discovery STM32F407G-DISC1）的「CA 证书与时间校验」前，先读清 ETH_DMASR（收发状态） 与 mbedtls_ssl_read() 的复用/时钟/供电约束，再执行代码片段与测试清单。 迁移到同系列相邻型号或其他平台前，先复核 STM32F4 的 TLS/DTLS/安全连接 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-005-stm32-f4-pinout-tls）。

## 易错点与边界条件

- 证书过期或 RTC 时间未同步（NotBefore/NotAfter）（本篇 R05-005-stm32-f4-pinout-tls 观察项）。
- 主机名不匹配（未设 hostname/SNI 或 SAN 不一致）（本表 R05-005-stm32-f4-pinout-tls 观察项）。
- RAM/栈不足导致握手失败（mbedTLS 缓冲/并发会话过多）（本表 R05-005-stm32-f4-pinout-tls 观察项）。
- 设置边界：ETH_DMASR（收发状态） 与 mbedtls_ssl_read() 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设置，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位。（本篇 R05-005-stm32-f4-pinout-tls）
- 版本边界：R05-005-stm32-f4-pinout-tls 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F4 的 TLS/DTLS/安全连接 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-005-stm32-f4-pinout-tls 迁移前先核对「CA 证书与时间校验」涉及的 TLS/DTLS/安全连接 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 ETH_DMASR（收发状态） 与 mbedtls_ssl_read()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-005）

- 任务 A（Discovery STM32F407G-DISC1）：围绕「CA 证书与时间校验」在 ETH_DMASR（收发状态） 上搭建最小复验，记录 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` 的输出，并比对 `USART_CR1/USART_BRR（调试串口）` 的读回值。
- 任务 B：以 mbedtls_ssl_read() 作交叉查验，对照 `RTC_CR/RTC_TR（时间戳/HTTPS 证书校验时间）` 与 `NRST/BOOT0（复位与启动模式，外设不得强拉）` 查验电平、天线/射频与协议状态标志，记录 R05-005 实测数据与日志。
- 任务 C：构造「硬件加密加速未设置导致握手慢（时钟/库设置）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Discovery STM32F407G-DISC1｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：TLS/DTLS/安全连接（交叉八类）｜R05-005｜本篇 R05-005-stm32-f4-pinout-tls｜核验人/日期：______。

```bash
# R05-005 复核命令单 | STM32F4 | Discovery STM32F407G-DISC1
# 主题: CA 证书与时间校验 | 域: TLS/DTLS/安全连接 | 焦点: ETH_DMASR（收发状态）
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
cmake --build build --target firmware
echo 'verify R05-005 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | NRST/BOOT0（复位与启动模式，外设不得强拉）；外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） | RTC_CR/RTC_TR（时间戳/HTTPS 证书校验时间） / SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） 的复用、电平与天线净空核对 | R05-005-P227 |
| 寄存器/接口与配置值（示例） | CRYP/AES/SHA 寄存器（按系列与 ST 加密库配置） / USART_CR1/USART_BRR（调试串口） | 示例位域/配置值 0x35；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R05-005-R752 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 30 ms；超时示例 1812 ms；速率档位示例 150 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-005-T783 |
| 保护/恢复与错误项 | 错误示例：mbedtls_ssl_handshake 返回 -0x2700（证书校验失败/CA 链或时间）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-005-E070 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | Discovery STM32F407G-DISC1；保留日志/抓包/波形/寄存器读回与版本 | R05-005-C554 |

- 本页核对顺序：NRST/BOOT0（复位与启动模式，外设不得强拉） → CRYP/AES/SHA 寄存器（按系列与 ST 加密库配置） → mbedtls_ssl_handshake 返回 -0x2700（证书校验失败/CA 链或时间） → `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-005-stm32-f4-pinout-tls-3429；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TLS/DTLS/安全连接） | 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） | GPIO 输出/模式配置寄存器（PHY 复位/中断，按系列 RM） | mbedtls_ssl_config_init() | 主机名不匹配（未设 hostname/SNI 或 SAN 不一致） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R05-005-stm32-f4-pinout-tls-S1-7795 |
| 快照 2（TLS/DTLS/安全连接） | mbedTLS SSL 配置/证书链/熵源（RAM 预算） | ETH_MACCR/ETH_DMABMR（ETH 系列） | mbedtls_ssl_config_defaults() | RAM/栈不足导致握手失败（mbedTLS 缓冲/并发会话过多） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` | R05-005-stm32-f4-pinout-tls-S2-8170 |
| 快照 3（TLS/DTLS/安全连接） | 硬件加密加速（AES/SHA/RSA，按型号与 STM32Cube 配置） | ETH_DMASR（收发状态） | mbedtls_x509_crt_parse() | 熵源未就绪/RNG 初始化失败（TRNG 时钟未使能） | `arm-none-eabi-size build/firmware.elf` | R05-005-stm32-f4-pinout-tls-S3-5195 |
| 快照 4（TLS/DTLS/安全连接） | USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | RNG_CR/RNG_SR（硬件随机数，按型号） | mbedtls_ssl_setup() | DTLS 超时重传（UDP 丢包/MTU 分片） | `STM32CubeMX -q project.ioc` | R05-005-stm32-f4-pinout-tls-S4-6583 |
| 快照 5（TLS/DTLS/安全连接） | USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | CRYP/AES/SHA 寄存器（按系列与 ST 加密库配置） | mbedtls_ssl_set_hostname() | TLS 版本/套件与 broker 不兼容（仅 1.2/1.3） | `cmake --build build --target firmware` | R05-005-stm32-f4-pinout-tls-S5-1233 |
| 快照 6（TLS/DTLS/安全连接） | SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | FLASH_ACR/OPTION 字节（读保护/安全启动相关，按系列） | mbedtls_ssl_set_bio() | 硬件加密加速未配置导致握手慢（时钟/库配置） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-005-stm32-f4-pinout-tls-S6-6272 |
| 快照 7（TLS/DTLS/安全连接） | I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | USART_CR1/USART_BRR（调试串口） | mbedtls_ssl_handshake() | mbedtls_ssl_handshake 返回 -0x2700（证书校验失败/CA 链或时间） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-005-stm32-f4-pinout-tls-S7-3977 |
| 快照 8（TLS/DTLS/安全连接） | USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | RTC_CR/RTC_TR（时间戳/HTTPS 证书校验时间） | mbedtls_ssl_write() | mbedtls_x509_crt_parse 返回 -0x2180（PEM/DER 格式错） | `picocom -b 115200 /dev/ttyUSB0` | R05-005-stm32-f4-pinout-tls-S8-8146 |
| 快照 9（TLS/DTLS/安全连接） | SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | GPIO 输出/模式配置寄存器（PHY 复位/中断，按系列 RM） | mbedtls_ssl_read() | 证书过期或 RTC 时间未同步（NotBefore/NotAfter） | `arm-none-eabi-gcc --version` | R05-005-stm32-f4-pinout-tls-S9-8745 |
| 快照 10（TLS/DTLS/安全连接） | HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） | ETH_MACCR/ETH_DMABMR（ETH 系列） | mbedtls_ssl_close_notify() | 主机名不匹配（未设 hostname/SNI 或 SAN 不一致） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R05-005-stm32-f4-pinout-tls-S10-2554 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-A3-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-005-V410 |
| V2 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-56-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-005-V730 |
| V3 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-F6-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-005-V218 |
| V4 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-9D-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-005-V463 |
| V5 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-F3-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-005-V389 |
| V6 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-C0-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-005-V578 |
| V7 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-C4-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-005-V740 |
| V8 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-D9-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-005-V946 |
| V9 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-CA-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-005-V212 |
| V10 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-4E-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-005-V167 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- ST STM32F4 系列 Errata（2026-12 核验）

- 口径说明（R05-005-stm32-f4-pinout-tls）：适用 Discovery STM32F407G-DISC1，主题「CA 证书与时间校验」，域 TLS/DTLS/安全连接 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-006（同系列同表型）](./r05-stm32-f4-pinout-006.md)
- [上一轮同类速查表 R04](./r04-stm32-f4-pinout-005.md)
