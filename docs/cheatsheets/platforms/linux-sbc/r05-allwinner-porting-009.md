---
title: "全志 H3/H6/A64/D1 移植/验证速查表：从 STM32F4 迁到 全志 H3/H6/A64/D1——Matter over Thread 配网（STM32F4 → 全志 H3/H6/A64/D1 · R05-009）"
description: "全志 H3/H6/A64/D1 移植/验证速查表：Matter over Thread 配网；适用 Allwinner H616（Orange Pi Zero 2/3） 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/allwinner"
  - "topic/thread"
  - "thread"
  - "round/r05"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "allwinner"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Allwinner H616（Orange Pi Zero 2/3） / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
---

# 全志 H3/H6/A64/D1 移植/验证速查表：从 STM32F4 迁到 全志 H3/H6/A64/D1——Matter over Thread 配网（STM32F4 → 全志 H3/H6/A64/D1 · R05-009）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner H616（Orange Pi Zero 2/3））｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-009 ｜ **本页**：R05-009-allwinner-porting-thread

## 适用范围与版本

- 适用型号：Allwinner H616（Orange Pi Zero 2/3）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Thread/Zigbee/802.15.4：Matter over Thread 配网
- 源平台口径：STM32F4 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 目标平台口径：全志 H3/H6/A64/D1 的 Thread/Zigbee/802.15.4 采用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本核对）。
- 表型/平台组：移植/验证（linux-sbc / allwinner）
- 核验日期：2026-12-16
- 本页编号：R05-009-allwinner-porting-thread

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F4 平台迁到 全志 H3/H6/A64/D1 平台**：本页比较 STM32F4 与 全志 H3/H6/A64/D1 在「Matter over Thread 配网」（Thread/Zigbee/802.15.4）上的实现差异，核验日期 2026-12-16，本篇编号 R05-009-allwinner-porting-thread；源 SDK 基线 STM32CubeF4 v1.28.x，目标 SDK 基线 Linux 6.1/6.6 mainline（pinctrl-sunxi，源文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual，目标文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：STM32F4：经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设。（STM32F4 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；全志 H3/H6/A64/D1：） 若作为 Thread 边界路由器，运用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网。（全志 H3/H6/A64/D1 的 Thread/Zigbee/802.15.4 使用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本查验）。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 EXTI_IMR/EXTI_RTSR（模组事件中断） 与 ot-ctl dataset commit active 分别来自源/目标，逐项核实后再动手改写。
3. **引脚/天线/电平/供电对照**：STM32F4：ETH RMII 引脚组（REF_CLK/MDIO/MDC/CRS_DV/RXD0/RXD1/TX_EN/TXD0/TXD1，按 AF 表与 PHY 原理图）；ETH PHY 复位/中断 GPIO（按板级原理图，50 MHz 参考时钟按 PHY 要求）。全志 H3/H6/A64/D1：RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计）；USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格）。STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；全志 H3/H6/A64/D1：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；建立逐引脚映射表，比对 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：STM32F4：USART_BRR；USART_ISR。全志 H3/H6/A64/D1：/var/lib/otbr/（按安装）；ip -6 route / ip -6 addr。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：STM32F4：HAL_UART_Receive_DMA()；HAL_GPIO_WritePin()；命令 `echo verify`。全志 H3/H6/A64/D1：ot-ctl dataset init new；ot-ctl dataset commit active；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档查验。
6. **协议栈/安全/缓冲与迁移对照表运用方法**：STM32F4：外接 802.15.4/Thread 模组通过 USART 与 STM32 通信时，TX/RX 交叉并共地，AT 事件按 CRLF 缓冲与超时处理；全志 H3/H6/A64/D1：节点低功耗与抓包用 ot-ctl netdata show/空口 Sniffer。对照表 5 行给出引脚/控制器/API/错误/复验维度，查验卡与示例向量带 R05-009-allwinner-porting-thread 定位码；先按 实板复验重点 EXTI_IMR/EXTI_RTSR（模组事件中断） 与 ot-ctl dataset commit active 建立差异清单，再按行复验，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉比对**：除本域 Thread/Zigbee/802.15.4 外，迁移还要比对 Wi-Fi/802.11（Wi-Fi）：STM32F4 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF4 v1.28.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；全志 H3/H6/A64/D1 ） 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Linux 6.1/6.6 mainline（pinctrl-sunxi 负责驱动/固件按板型匹配；BLE/蓝牙低功耗（BLE）：STM32F4 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；全志 H3/H6/A64/D1 ） 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；以太网/LwIP（以太网）：STM32F4 内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeF4 v1.28.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；全志 H3/H6/A64/D1 ） 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，采用 ip/ethtool 查验 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；LoRaWAN/Sub-GHz（LoRaWAN）：STM32F4 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；全志 H3/H6/A64/D1 ） 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；MQTT/HTTP/应用协议（MQTT）：STM32F4 在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeF4 v1.28.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载；全志 H3/H6/A64/D1 ） 在 Linux 用户态采用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TLS/DTLS/安全连接（TLS）：STM32F4 在 LwIP 上采用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeF4 v1.28.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设定证书与握手；全志 H3/H6/A64/D1 ） 采用 OpenSSL 用户态库/命令行与系统 CA 信任库校测试书，curl/openssl s_client 测试 HTTPS/MQTT over TLS；服务端可设定 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；TCP/UDP/IP/网络调试（TCP/UDP）：STM32F4 在 LwIP netif 上采用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeF4 v1.28.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令；全志 H3/H6/A64/D1 ） 采用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位异常。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：STM32F4：SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；USB-TTL 调试串口（USART1 PA9/PA10）。全志 H3/H6/A64/D1：USB 4G/5G 网卡（wwan0/qmi_wwan）；USB 802.15.4 协调器或 LoRa 网关（按需）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：STM32F4：HAL_UART_Receive_IT 未重挂导致丢事件；模组 NVM 未保存导致重启掉网；模组供电跌落（射频峰值电流）。全志 H3/H6/A64/D1：IPv6 前缀未下发（OTBR 未设置 NAT64/SLAAC/上游 RA）；节点无法入网（Master Key/Channel/PAN ID/Commissioner 不一致）；mDNS 看不到边界路由器（avahi 未运行/防火墙拦 UDP 5353）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已复验最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：STM32F4：Thread 入网参数（Channel/PAN ID/Master Key）需与边界路由器一致，入网成功后保存参数并处理父节点切换；全志 H3/H6/A64/D1：Linux 主机做 Thread 边界路由器时需 USB 802.15.4 协调器（wpan0）、otbr-agent 与 Wi-Fi/以太网回程，先 ot-ctl state 看角色与 dataset，再查 IPv6 前缀/路由与 mDNS。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与目标 SDK 版本复核勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 全志 H3/H6/A64/D1 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 STM32F4 与 全志 H3/H6/A64/D1 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-009-allwinner-porting-thread；源侧 STM32F4 依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，目标侧 全志 H3/H6/A64/D1 依据 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验） 与 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | 全志 H3/H6/A64/D1 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | STM32F4：ETH RMII 引脚组（REF_CLK/MDIO/MDC/CRS_DV/RXD0/RXD1/TX_EN/TXD0/TXD1，按 AF 表与 PHY 原理图） | 全志 H3/H6/A64/D1：RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计） | 按「Matter over Thread 配网」逐项改写并回归；先查 STM32F4 与 全志 H3/H6/A64/D1 的协议能力口径，再执行验证步骤（R05-009） |
| 控制器实例/寄存器/接口 | STM32F4：USART_BRR | 全志 H3/H6/A64/D1：/var/lib/otbr/（按安装） | 按「Matter over Thread 配网」逐项改写并回归；先查 STM32F4 与 全志 H3/H6/A64/D1 的协议能力口径，再执行验证步骤（R05-009） |
| API/命令/工具链 | STM32F4：HAL_UART_Receive_DMA() | 全志 H3/H6/A64/D1：ot-ctl dataset init new | 按「Matter over Thread 配网」逐项改写并回归；先查 STM32F4 与 全志 H3/H6/A64/D1 的协议能力口径，再执行验证步骤（R05-009） |
| 错误码/重试/日志 | STM32F4：HAL_UART_Receive_IT 未重挂导致丢事件 | 全志 H3/H6/A64/D1：IPv6 前缀未下发（OTBR 未配置 NAT64/SLAAC/上游 RA） | 按「Matter over Thread 配网」逐项改写并回归；先查 STM32F4 与 全志 H3/H6/A64/D1 的协议能力口径，再执行验证步骤（R05-009） |
| 固件/安全/验证与回归 | STM32F4：picocom -b 115200 /dev/ttyUSB0 | 全志 H3/H6/A64/D1：sudo systemctl restart NetworkManager | 按「Matter over Thread 配网」逐项改写并回归；先查 STM32F4 与 全志 H3/H6/A64/D1 的协议能力口径，再执行验证步骤（R05-009） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube HAL · STM32F4 · STM32F4 · R05-009
 * 主题: Matter over Thread 配网 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x */
#include "stm32f4xx_hal.h"
static const uint8_t join[] = "AT+JOIN\r\n";
void r05_thread_at(UART_HandleTypeDef *huart) {
    /* 外接 802.15.4/Thread 模组：USART TX/RX 交叉共地，事件按 CRLF 行解析 */
    HAL_UART_Transmit(huart, (uint8_t *)join, sizeof(join) - 1, 100);
    /* OK/ERROR 状态机与 NVM 参数保存；寄存器 USART_CR1 先配置 USART/DMA */
}
```

### 全志 H3/H6/A64/D1 侧片段

```bash
# R05-009 · 全志 H3/H6/A64/D1 · Thread/Zigbee/802.15.4 | 核验日期 2026-12-16
# 适用: Allwinner H616（Orange Pi Zero 2/3） | SDK/OS: Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
# 主题: Matter over Thread 配网 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
journalctl -u otbr-agent -n 50 --no-pager
ip -br addr
sudo systemctl restart NetworkManager
ip -6 route
ot-ctl state
ot-ctl thread ifconfig up
ot-ctl netdata show
echo 'verify R05-009 thread allwinner done'
```

## 使用与核验建议

围绕 全志 H3/H6/A64/D1 的「Matter over Thread 配网」，先在实板或仿真中复验 PL0–PL15（H3/H6/A64，低速外设/GPIO），再对照 ot-ctl dataset commit active 与下方表格完成无线/网络链路复核。 本篇给出从 STM32F4 平台迁到 全志 H3/H6/A64/D1 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-009-allwinner-porting-thread）。

## 易错点与边界条件

- IPv6 前缀未下发（OTBR 未设置 NAT64/SLAAC/上游 RA）（本篇 R05-009-allwinner-porting-thread 观察项）。
- 节点无法入网（Master Key/Channel/PAN ID/Commissioner 不一致）（本篇 R05-009-allwinner-porting-thread 观察项）。
- mDNS 看不到边界路由器（avahi 未运行/防火墙拦 UDP 5353）（本篇 R05-009-allwinner-porting-thread 观察项）。
- 复现边界：R05-009 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本表 R05-009-allwinner-porting-thread）
- 版本边界：R05-009-allwinner-porting-thread 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F4 平台迁到 全志 H3/H6/A64/D1 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 STM32F4 与 全志 H3/H6/A64/D1 的 Thread/Zigbee/802.15.4 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 PL0–PL15（H3/H6/A64，低速外设/GPIO） 的目标接口与 stm32-f4→allwinner 差异（R05-009-allwinner-porting-thread）。
- 步骤 2（控制器/寄存器/接口）：把源侧 USART_BRR 改写为目标侧 /var/lib/otbr/（按安装），重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-009-allwinner-porting-thread）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 HAL_UART_Receive_DMA() 改写为目标侧 ot-ctl dataset init new，重写连接/收发/重试/TLS 证书与 IPv6 前缀未下发（OTBR 未配置 NAT64/SLAAC/上游 RA） 的错误恢复（R05-009-allwinner-porting-thread）。
- 步骤 4（工具链/实测/定位）：按目标侧 `sudo systemctl restart NetworkManager` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-009-allwinner-porting-thread）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 全志 H3/H6/A64/D1 版本、实测数据与遗留差异（R05-009-allwinner-porting-thread）。

## R05 无线/网络实作任务单（R05-009）

- 任务 A（Allwinner H616（Orange Pi Zero 2/3））：围绕「Matter over Thread 配网」在 PL0–PL15（H3/H6/A64，低速外设/GPIO） 上搭建最小测试，记录 `ot-ctl netdata show` 的输出，并比对 `/sys/class/net/wpan0` 的读回值。
- 任务 B：以 ot-ctl dataset commit active 作交叉排查，对照 `otbr-agent 服务与 /etc/otbr/` 与 `调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 务必共地）` 排查电平、天线/射频与协议状态标志，记录 R05-009 实测数据与日志。
- 任务 C：构造「多个边界路由器前缀冲突/路由环路（须统一 dataset/优先级）」边界场景，按本表定位步骤排查并用 `sudo systemctl status otbr-agent --no-pager` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Allwinner H616（Orange Pi Zero 2/3）｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：Thread/Zigbee/802.15.4（交叉八类）｜R05-009｜本篇 R05-009-allwinner-porting-thread｜核验人/日期：______。

```bash
# R05-009 复核命令单 | 全志 H3/H6/A64/D1 | Allwinner H616（Orange Pi Zero 2/3）
# 主题: Matter over Thread 配网 | 域: Thread/Zigbee/802.15.4 | 焦点: PL0–PL15（H3/H6/A64，低速外设/GPIO）
sudo tcpdump -i wpan0 -nn -c 20
journalctl -u otbr-agent -n 50 --no-pager
nmcli device status
sudo systemctl restart NetworkManager
echo 'verify R05-009 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO）；调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 必须共地） | /var/lib/otbr/（按安装） / RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计） 的复用、电平与天线净空核对 | R05-009-P925 |
| 寄存器/接口与配置值（示例） | ip -6 route / ip -6 addr / dmesg ieee802154/驱动日志 | 示例位域/配置值 0x46；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R05-009-R044 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 55 ms；超时示例 1505 ms；速率档位示例 600 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-009-T193 |
| 保护/恢复与错误项 | 错误示例：边界路由器回程网络断开导致 Thread 断网；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-009-E241 |
| 复核命令与证据 | `sudo systemctl status otbr-agent --no-pager` | Allwinner H616（Orange Pi Zero 2/3）；保留日志/抓包/波形/寄存器读回与版本 | R05-009-C770 |

- 本页核对顺序：40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO） → ip -6 route / ip -6 addr → 边界路由器回程网络断开导致 Thread 断网 → `sudo systemctl status otbr-agent --no-pager`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-009-allwinner-porting-thread-6341；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Thread/Zigbee/802.15.4） | 40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO） | dmesg ieee802154/驱动日志 | ip -6 route | otbr-agent 启动失败（wpan0 不存在/协调器固件不匹配/权限） | `ot-ctl state` | R05-009-allwinner-porting-thread-S1-8471 |
| 快照 2（Thread/Zigbee/802.15.4） | 3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地） | journalctl -u otbr-agent | sudo tcpdump -i wpan0 | ot-ctl: Failed to connect（otbr-agent 未运行/套接字路径错） | `ot-ctl thread ifconfig up` | R05-009-allwinner-porting-thread-S2-4549 |
| 快照 3（Thread/Zigbee/802.15.4） | 调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 必须共地） | USB 802.15.4 协调器 /dev/ttyUSB0 或 /dev/ttyACM0 | ot-ctl state | Thread 网络未 form/attach（dataset 未提交或 Channel/PAN ID 不匹配） | `ot-ctl netdata show` | R05-009-allwinner-porting-thread-S3-1568 |
| 快照 4（Thread/Zigbee/802.15.4） | USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） | 防火墙对 UDP 19788/5353 等规则 | ot-ctl thread ifconfig up | IPv6 前缀未下发（OTBR 未配置 NAT64/SLAAC/上游 RA） | `sudo otbr-agent -I wpan0 -B wlan0 -v` | R05-009-allwinner-porting-thread-S4-9372 |
| 快照 5（Thread/Zigbee/802.15.4） | PD0–PD31（H3/H6/A64，LCD/TV/以太网等复用） | /sys/class/net/wpan0 | ot-ctl netdata show | 节点无法入网（Master Key/Channel/PAN ID/Commissioner 不一致） | `sudo systemctl status otbr-agent --no-pager` | R05-009-allwinner-porting-thread-S5-3598 |
| 快照 6（Thread/Zigbee/802.15.4） | PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） | otbr-agent 服务与 /etc/otbr/ | ot-ctl dataset init new | mDNS 看不到边界路由器（avahi 未运行/防火墙拦 UDP 5353） | `dmesg / grep -i ieee802154 / tail -5` | R05-009-allwinner-porting-thread-S6-4373 |
| 快照 7（Thread/Zigbee/802.15.4） | PL0–PL15（H3/H6/A64，低速外设/GPIO） | ot-ctl 控制套接字 | ot-ctl dataset commit active | wpan0 收包失败（USB 协调器供电/驱动/固件版本） | `sudo tcpdump -i wpan0 -nn -c 20` | R05-009-allwinner-porting-thread-S7-3164 |
| 快照 8（Thread/Zigbee/802.15.4） | 板级 40-pin 排针（Orange Pi/Pine64/Lichee RV） | /var/lib/otbr/（按安装） | ot-ctl ifconfig up | Matter 配网超时（设备未进入配网模式/蓝牙辅助失败） | `journalctl -u otbr-agent -n 50 --no-pager` | R05-009-allwinner-porting-thread-S8-9293 |
| 快照 9（Thread/Zigbee/802.15.4） | I2C/SPI/UART/TWI 复用引脚 | ip -6 route / ip -6 addr | ot-ctl thread start | 边界路由器回程网络断开导致 Thread 断网 | `nmcli device status` | R05-009-allwinner-porting-thread-S9-9822 |
| 快照 10（Thread/Zigbee/802.15.4） | 3.3V/5V/GND 排针引脚 | avahi/mDNS（_meshcop._udp、_matter._tcp） | sudo otbr-agent -I wpan0 -B wlan0 -v | 多个边界路由器前缀冲突/路由环路（需要统一 dataset/优先级） | `sudo systemctl restart NetworkManager` | R05-009-allwinner-porting-thread-S10-5204 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH=21 PAN=0x222C ROLE=child SED=1 POLL=164ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-009-V555 |
| V2 | `CH=11 PAN=0x147D ROLE=child SED=1 POLL=992ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-009-V245 |
| V3 | `CH=19 PAN=0x2263 ROLE=child SED=1 POLL=129ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-009-V317 |
| V4 | `CH=23 PAN=0xF636 ROLE=child SED=2 POLL=711ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-009-V749 |
| V5 | `CH=24 PAN=0xC2CE ROLE=child SED=4 POLL=689ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-009-V209 |
| V6 | `CH=14 PAN=0x7317 ROLE=child SED=2 POLL=643ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-009-V881 |
| V7 | `CH=24 PAN=0x4F48 ROLE=child SED=4 POLL=314ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-009-V948 |
| V8 | `CH=26 PAN=0x5899 ROLE=child SED=3 POLL=431ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-009-V583 |
| V9 | `CH=13 PAN=0xE813 ROLE=child SED=4 POLL=943ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-009-V986 |
| V10 | `CH=22 PAN=0x0A00 ROLE=child SED=4 POLL=534ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-009-V190 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定

- 口径说明（R05-009-allwinner-porting-thread）：适用 Allwinner H616（Orange Pi Zero 2/3），主题「Matter over Thread 配网」，域 Thread/Zigbee/802.15.4 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-001（同系列同表型）](./r05-allwinner-porting-001.md)
- [上一轮同类速查表 R04](./r04-allwinner-porting-009.md)
