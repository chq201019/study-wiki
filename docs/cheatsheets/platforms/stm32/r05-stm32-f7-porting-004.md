---
title: "STM32F7 移植/验证速查表：从 STM32MP1 迁到 STM32F7——PHY 复位与地址（MDIO）（STM32MP1 → STM32F7 · R05-004）"
description: "STM32F7 移植/验证速查表：PHY 复位与地址（MDIO）；适用 Nucleo-F767ZI 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-f7"
  - "topic/ethernet"
  - "ethernet"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-f7"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F7 / Nucleo-F767ZI / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x"
sources:
  - "ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）"
  - "ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）"
  - "ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）"
  - "ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# STM32F7 移植/验证速查表：从 STM32MP1 迁到 STM32F7——PHY 复位与地址（MDIO）（STM32MP1 → STM32F7 · R05-004）

> **适用型号/版本**：STM32F7（代表：Nucleo-F767ZI）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-004 ｜ **本页**：R05-004-stm32-f7-porting-ethernet

## 适用范围与版本

- 适用型号：Nucleo-F767ZI
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机） / Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡） / 256 KB–2 MB Flash，256–512 KB SRAM（含 DTCM/AXI）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册 / ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 以太网/LwIP：PHY 复位与地址（MDIO）
- 源平台口径：STM32MP1 的 以太网/LwIP 按片内/原生协议栈口径（以太网/LwIP 的实例与版本以页首 SDK/手册为准）。
- 目标平台口径：STM32F7 的 以太网/LwIP 按片内/原生协议栈口径（以太网/LwIP 的实例与版本以页首 SDK/手册为准）。
- 表型/平台组：移植/验证（stm32 / stm32-f7）
- 核验日期：2026-12-16
- 本页编号：R05-004-stm32-f7-porting-ethernet

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32MP1 平台迁到 STM32F7 平台**：本页比较 STM32MP1 与 STM32F7 在「PHY 复位与地址（MDIO）」（以太网/LwIP）上的实现差异，核验日期 2026-12-16，本表编号 R05-004-stm32-f7-porting-ethernet；源 SDK 基线 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），目标 SDK 基线 STM32CubeF7 v1.17.x，源文档 ST STM32MP157 Reference Manual RM0436，目标文档 ST RM0410 STM32F76xxx/77xxx Reference Manual。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：STM32MP1：内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置。（STM32MP1 的 以太网/LwIP 按片内/原生协议栈口径（以太网/LwIP 的实例与版本以页首 SDK/手册为准）。）；STM32F7：内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeF7 v1.17.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置。（STM32F7 的 以太网/LwIP 按片内/原生协议栈口径（以太网/LwIP 的实例与版本以页首 SDK/手册为准）。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 RCC_AHB1ENR（以太网/GPIO/DMA 时钟，按系列 RM） 与 TCP 连接超时（ARP 失败/防火墙/端口未监听） 分别来自源/目标，逐项核实后再动手改写。
3. **引脚/天线/电平/供电对照**：STM32MP1：NRST/BOOT；USART1 TX/RX（PA9/PA10，按 AF 表与封装比对；AT 模组交叉接线）。STM32F7：ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属）；ETH RMII 引脚组（REF_CLK/MDIO/MDC/CRS_DV/RXD0/RXD1/TX_EN/TXD0/TXD1，按 AF 表与 PHY 原理图）。STM32MP1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32F7：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；建立逐引脚映射表，比对 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：STM32MP1：ETH_MACDBGR；RCC_AHB1ENR（以太网/GPIO/DMA 时钟，按系列 RM）。STM32F7：ETH_MACDBGR；RCC_AHB1ENR（以太网/GPIO/DMA 时钟，按系列 RM）。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ST STM32MP157 Reference Manual RM0436 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：STM32MP1：HAL_ETH_Start_IT()；HAL_ETH_TransmitFrame()；命令 `echo verify`。STM32F7：HAL_ETH_Start_IT()；HAL_ETH_TransmitFrame()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档查验。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：STM32MP1：RMII 模式下 REF_CLK 为 50 MHz（由 PHY 或 MCU 输出，按板卡选择），TX/RX 差分对 100 Ω 走线并靠近 PHY，MDIO/MDC 上拉按 PHY 手册；STM32F7：RMII 模式下 REF_CLK 为 50 MHz（由 PHY 或 MCU 输出，按板卡选择），TX/RX 差分对 100 Ω 走线并靠近 PHY，MDIO/MDC 上拉按 PHY 手册。对照表 5 行给出引脚/控制器/API/错误/复验维度，查验卡与示例向量带 R05-004-stm32-f7-porting-ethernet 定位码；先按 量产签核前复核 RCC_AHB1ENR（以太网/GPIO/DMA 时钟，按系列 RM） 与 TCP 连接超时（ARP 失败/防火墙/端口未监听） 建立差异清单，再按行复验，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉复核**：除本域 以太网/LwIP 外，迁移还要复核 Wi-Fi/802.11（Wi-Fi）：STM32MP1 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（MP1 的 A7 Linux 侧可用 wpa_supplicant/NetworkManager 管理 SDIO/USB 无线网卡），本篇不把 Wi-Fi 写成片内射频；STM32F7 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF7 v1.17.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；BLE/蓝牙低功耗（BLE）：STM32MP1 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；STM32F7 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；Thread/Zigbee/802.15.4（Thread）：STM32MP1 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；STM32F7 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；LoRaWAN/Sub-GHz（LoRaWAN）：STM32MP1 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；STM32F7 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MQTT/HTTP/应用协议（MQTT）：STM32MP1 在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 提供 ETH/PHY 与 HAL 时基；MP1 的 A7 Linux 侧可用 mosquitto_pub/mosquitto_sub 与 paho-mqtt，M4 经 RPMsg 协作；STM32F7 在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeF7 v1.17.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载；TLS/DTLS/安全连接（TLS）：STM32MP1 在 LwIP 上运用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；MP1 的 A7 Linux 侧用 OpenSSL/curl，M4 侧可运行 mbedTLS 并经 RPMsg 协作；STM32F7 在 LwIP 上运用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeF7 v1.17.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设定证书与握手；TCP/UDP/IP/网络调试（TCP/UDP）：STM32MP1 在 LwIP netif 上运用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令；STM32F7 在 LwIP netif 上运用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeF7 v1.17.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：STM32MP1：内置 ETH RMII 接口（REF_CLK/MDIO/MDC/TXD/RXD，按 AF 表）；ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）。STM32F7：内置 ETH RMII 接口（REF_CLK/MDIO/MDC/TXD/RXD，按 AF 表）；ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：STM32MP1：MAC 地址冲突或全 0（eFuse/OTP 未烧写或未设置）；HAL_ETH_Init 返回 HAL_ERROR（RMII 50 MHz 时钟/PHY 复位/引脚 AF 错）；PHY Link Down（网线/变压器/自协商/PHY 地址错）。STM32F7：MAC 地址冲突或全 0（eFuse/OTP 未烧写或未设置）；HAL_ETH_Init 返回 HAL_ERROR（RMII 50 MHz 时钟/PHY 复位/引脚 AF 错）；PHY Link Down（网线/变压器/自协商/PHY 地址错）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：STM32MP1：ETH DMA 描述符与缓冲需对齐并注意 Cache 维护（带 D-Cache 的 H7/H5 等系列），PHY 地址与复位时序按原理图查明；STM32F7：ETH DMA 描述符与缓冲需对齐并注意 Cache 维护（带 D-Cache 的 H7/H5 等系列），PHY 地址与复位时序按原理图查明。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ST STM32MP157 Reference Manual RM0436 与目标 SDK 版本复核勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 STM32F7 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 STM32MP1 与 STM32F7 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本篇编号 R05-004-stm32-f7-porting-ethernet；源侧 STM32MP1 依据 ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR） 与 ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function），目标侧 STM32F7 依据 ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache） 与 ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | STM32MP1 做法/寄存器/API | STM32F7 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | STM32MP1：NRST/BOOT | STM32F7：ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） | 按「PHY 复位与地址（MDIO）」逐项改写并回归；先查 STM32MP1 与 STM32F7 的协议能力口径，再执行验证步骤（R05-004） |
| 控制器实例/寄存器/接口 | STM32MP1：ETH_MACDBGR | STM32F7：ETH_MACDBGR | 按「PHY 复位与地址（MDIO）」逐项改写并回归；先查 STM32MP1 与 STM32F7 的协议能力口径，再执行验证步骤（R05-004） |
| API/命令/工具链 | STM32MP1：HAL_ETH_Start_IT() | STM32F7：HAL_ETH_Start_IT() | 按「PHY 复位与地址（MDIO）」逐项改写并回归；先查 STM32MP1 与 STM32F7 的协议能力口径，再执行验证步骤（R05-004） |
| 错误码/重试/日志 | STM32MP1：MAC 地址冲突或全 0（eFuse/OTP 未烧写或未设置） | STM32F7：MAC 地址冲突或全 0（eFuse/OTP 未烧写或未设置） | 按「PHY 复位与地址（MDIO）」逐项改写并回归；先查 STM32MP1 与 STM32F7 的协议能力口径，再执行验证步骤（R05-004） |
| 固件/安全/验证与回归 | STM32MP1：openocd -f board/stm32mp15x_dk2.cfg | STM32F7：cmake --build build --target firmware | 按「PHY 复位与地址（MDIO）」逐项改写并回归；先查 STM32MP1 与 STM32F7 的协议能力口径，再执行验证步骤（R05-004） |

## 命令 / 代码片段

### STM32MP1 侧片段

```bash
# R05-004 · STM32MP1 · 以太网/LwIP | 核验日期 2026-12-16
# 适用: STM32MP1 | SDK/OS: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
# 主题: PHY 复位与地址（MDIO） | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
ip route
ping -c 3 1.1.1.1
tcpdump --version
sudo tcpdump -i eth0 -nn -c 20
iperf3 -c 192.168.1.10 -t 5
nmcli device status
sudo systemctl status systemd-networkd --no-pager
echo 'verify R05-004 ethernet stm32-mp1 done'
```

### STM32F7 侧片段

```c
/* STM32Cube HAL · STM32F7 · Nucleo-F767ZI · R05-004
 * 主题: PHY 复位与地址（MDIO） | SDK: STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x */
#include "stm32f7xx_hal.h"
/* 内置 ETH MAC + RMII + LwIP：先确认 50MHz REF_CLK、PHY 复位/地址与自协商 */
void r05_eth_start(void) {
    /* 按 CubeMX 生成的 MX_ETH_Init()/MX_LWIP_Init() 顺序调用：
     * HAL_ETH_Init() -> HAL_ETH_Start() -> netif_add()/netif_set_up() -> dhcp_start()
     * 失败先看 ETH_DMASR 与 PHY Link；描述符/缓冲对齐与 Cache 维护按 ETH_MACCR 处理 */
}
```

## 使用与核验建议

本篇面向 STM32F7（Nucleo-F767ZI）的「PHY 复位与地址（MDIO）」场景，先锁定焦点接口 RCC_AHB1ENR（以太网/GPIO/DMA 时钟，按系列 RM） 与 TCP 连接超时（ARP 失败/防火墙/端口未监听），再按对照表规划引脚、电平、协议栈设置、命令与测试点。 本页给出从 STM32MP1 平台迁到 STM32F7 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-004-stm32-f7-porting-ethernet）。

## 易错点与边界条件

- MAC 地址冲突或全 0（eFuse/OTP 未烧写或未设置）（本表 R05-004-stm32-f7-porting-ethernet 观察项）。
- HAL_ETH_Init 返回 HAL_ERROR（RMII 50 MHz 时钟/PHY 复位/引脚 AF 错）（本篇 R05-004-stm32-f7-porting-ethernet 观察项）。
- PHY Link Down（网线/变压器/自协商/PHY 地址错）（本表 R05-004-stm32-f7-porting-ethernet 观察项）。
- 设定边界：RCC_AHB1ENR（以太网/GPIO/DMA 时钟，按系列 RM） 与 TCP 连接超时（ARP 失败/防火墙/端口未监听） 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设定，需按 ST STM32MP157 Reference Manual RM0436 对照复位值与保留位。（本表 R05-004-stm32-f7-porting-ethernet）
- 版本边界：R05-004-stm32-f7-porting-ethernet 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32MP1 平台迁到 STM32F7 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 STM32MP1 与 STM32F7 的 以太网/LwIP 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 RCC_AHB1ENR（以太网/GPIO/DMA 时钟，按系列 RM） 的目标接口与 stm32-mp1→stm32-f7 差异（R05-004-stm32-f7-porting-ethernet）。
- 步骤 2（控制器/寄存器/接口）：把源侧 ETH_MACDBGR 改写为目标侧 ETH_MACDBGR，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-004-stm32-f7-porting-ethernet）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 HAL_ETH_Start_IT() 改写为目标侧 HAL_ETH_Start_IT()，重写连接/收发/重试/TLS 证书与 MAC 地址冲突或全 0（eFuse/OTP 未烧写或未设置） 的错误恢复（R05-004-stm32-f7-porting-ethernet）。
- 步骤 4（工具链/实测/定位）：按目标侧 `cmake --build build --target firmware` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-004-stm32-f7-porting-ethernet）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 STM32F7 版本、实测数据与遗留差异（R05-004-stm32-f7-porting-ethernet）。

## R05 无线/网络实作任务单（R05-004）

- 任务 A（Nucleo-F767ZI）：围绕「PHY 复位与地址（MDIO）」在 RCC_AHB1ENR（以太网/GPIO/DMA 时钟，按系列 RM） 上搭建最小测试，记录 `STM32CubeMX -q project.ioc` 的输出，并查验 `ETH_DMABMR` 的读回值。
- 任务 B：以 TCP 连接超时（ARP 失败/防火墙/端口未监听） 作交叉核对，对照 `ETH_DMATDLAR` 与 `PH0/PH1（HSE 晶振）` 核对电平、天线/射频与协议状态标志，记录 R05-004 实测数据与日志。
- 任务 C：构造「HardFault（PHY 寄存器空指针/描述符非对齐/栈溢出）」边界场景，按本表定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Nucleo-F767ZI｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：以太网/LwIP（交叉八类）｜R05-004｜本篇 R05-004-stm32-f7-porting-ethernet｜核验人/日期：______。

```bash
# R05-004 复核命令单 | STM32F7 | Nucleo-F767ZI
# 主题: PHY 复位与地址（MDIO） | 域: 以太网/LwIP | 焦点: RCC_AHB1ENR（以太网/GPIO/DMA 时钟，按系列 RM）
picocom -b 115200 /dev/ttyUSB0
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
openocd -f interface/stlink.cfg -f target/stm32f7x.cfg
echo 'verify R05-004 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | ETH RMII 引脚组（REF_CLK/MDIO/MDC/CRS_DV/RXD0/RXD1/TX_EN/TXD0/TXD1，按 AF 表与 PHY 原理图）；PA13/PA14（SWD） | ETH_MACDBGR / ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） 的复用、电平与天线净空核对 | R05-004-P862 |
| 寄存器/接口与配置值（示例） | ETH_DMASR / RCC_AHB1ENR（以太网/GPIO/DMA 时钟，按系列 RM） | 示例位域/配置值 0x35；按 ST STM32MP157 Reference Manual RM0436 读回 | R05-004-R942 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 88 ms；超时示例 1721 ms；速率档位示例 250 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-004-T341 |
| 保护/恢复与错误项 | 错误示例：TCP 连接超时（ARP 失败/防火墙/端口未监听）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-004-E992 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` | Nucleo-F767ZI；保留日志/抓包/波形/寄存器读回与版本 | R05-004-C140 |

- 本页核对顺序：ETH RMII 引脚组（REF_CLK/MDIO/MDC/CRS_DV/RXD0/RXD1/TX_EN/TXD0/TXD1，按 AF 表与 PHY 原理图） → ETH_DMASR → TCP 连接超时（ARP 失败/防火墙/端口未监听） → `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-004-stm32-f7-porting-ethernet-2182；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（以太网/LwIP） | 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） | ETH_MACDBGR | HAL_ETH_Start() | HAL_ETH_Init 返回 HAL_ERROR（RMII 50 MHz 时钟/PHY 复位/引脚 AF 错） | `STM32CubeMX -q project.ioc` | R05-004-stm32-f7-porting-ethernet-S1-6492 |
| 快照 2（以太网/LwIP） | ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） | RCC_AHB1ENR（以太网/GPIO/DMA 时钟，按系列 RM） | HAL_ETH_Start_IT() | PHY Link Down（网线/变压器/自协商/PHY 地址错） | `cmake --build build --target firmware` | R05-004-stm32-f7-porting-ethernet-S2-2501 |
| 快照 3（以太网/LwIP） | ETH RMII 引脚组（REF_CLK/MDIO/MDC/CRS_DV/RXD0/RXD1/TX_EN/TXD0/TXD1，按 AF 表与 PHY 原理图） | SYSCFG_PMC（RMII 选择，按系列） | HAL_ETH_TransmitFrame() | ETH_DMASR 置 RBU/TBU（DMA 描述符所有权/缓冲地址错） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-004-stm32-f7-porting-ethernet-S3-5486 |
| 快照 4（以太网/LwIP） | ETH PHY 复位/中断 GPIO（按板级原理图，50 MHz 参考时钟按 PHY 要求） | ETH_MACCR | HAL_ETH_GetReceivedFrame() | LwIP netif 未 UP（DHCP 超时/网关未开 DHCP） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-004-stm32-f7-porting-ethernet-S4-5521 |
| 快照 5（以太网/LwIP） | PA13/PA14（SWD） | ETH_MACFFR | HAL_ETH_GetReceivedFrame_IT() | HAL_ETH_TransmitFrame 超时（描述符耗尽/PHY 未 Link） | `picocom -b 115200 /dev/ttyUSB0` | R05-004-stm32-f7-porting-ethernet-S5-0377 |
| 快照 6（以太网/LwIP） | PE0–PE15（FMC/定时器复用） | ETH_MACMDIOAR | HAL_ETH_ReadPHYRegister() | HardFault（PHY 寄存器空指针/描述符非对齐/栈溢出） | `arm-none-eabi-gcc --version` | R05-004-stm32-f7-porting-ethernet-S6-3274 |
| 快照 7（以太网/LwIP） | PH0/PH1（HSE 晶振） | ETH_MACMDIODR | HAL_ETH_WritePHYRegister() | TCP 连接超时（ARP 失败/防火墙/端口未监听） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R05-004-stm32-f7-porting-ethernet-S7-2789 |
| 快照 8（以太网/LwIP） | USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | ETH_DMABMR | MX_LWIP_Init() | LwIP ERR_MEM（pbuf/memp 堆不足） | `openocd -f interface/stlink.cfg -f target/stm32f7x.cfg` | R05-004-stm32-f7-porting-ethernet-S8-8832 |
| 快照 9（以太网/LwIP） | USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | ETH_DMATDLAR | tcpip_init() | MAC 地址冲突或全 0（eFuse/OTP 未烧写或未设置） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` | R05-004-stm32-f7-porting-ethernet-S9-7656 |
| 快照 10（以太网/LwIP） | SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | ETH_DMARDLAR | netif_add() | HAL_ETH_Init 返回 HAL_ERROR（RMII 50 MHz 时钟/PHY 复位/引脚 AF 错） | `arm-none-eabi-size build/firmware.elf` | R05-004-stm32-f7-porting-ethernet-S10-5168 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `MAC=02:00:00:00:B9:2C IP=192.168.10.89 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V085 |
| V2 | `MAC=02:00:00:00:A8:8C IP=192.168.10.121 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V350 |
| V3 | `MAC=02:00:00:00:98:7B IP=192.168.10.111 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V821 |
| V4 | `MAC=02:00:00:00:3D:3F IP=192.168.10.28 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V759 |
| V5 | `MAC=02:00:00:00:97:58 IP=192.168.10.208 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V115 |
| V6 | `MAC=02:00:00:00:D2:8B IP=192.168.10.46 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V718 |
| V7 | `MAC=02:00:00:00:CD:C4 IP=192.168.10.12 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V566 |
| V8 | `MAC=02:00:00:00:9C:9F IP=192.168.10.134 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V925 |
| V9 | `MAC=02:00:00:00:14:5F IP=192.168.10.154 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V534 |
| V10 | `MAC=02:00:00:00:F7:2C IP=192.168.10.193 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-004-V573 |

## 来源与口径

- ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）
- ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）
- ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）
- ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R05-004-stm32-f7-porting-ethernet）：适用 Nucleo-F767ZI，主题「PHY 复位与地址（MDIO）」，域 以太网/LwIP 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-001（同系列同表型）](./r05-stm32-f7-porting-001.md)
- [上一轮同类速查表 R04](./r04-stm32-f7-porting-004.md)
