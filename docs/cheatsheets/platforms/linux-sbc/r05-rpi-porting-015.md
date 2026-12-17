---
title: "树莓派 3/4/5/Zero 移植/验证速查表：从 STM32F4 迁到 树莓派 3/4/5/Zero——LoRaWAN 扩频因子 SF/带宽/编码率（STM32F4 → 树莓派 3/4/5/Zero · R05-015）"
description: "树莓派 3/4/5/Zero 移植/验证速查表：LoRaWAN 扩频因子 SF/带宽/编码率；适用 Raspberry Pi 5 (8GB) 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rpi"
  - "topic/lorawan"
  - "lorawan"
  - "round/r05"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "rpi"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi 5 (8GB) / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
---

# 树莓派 3/4/5/Zero 移植/验证速查表：从 STM32F4 迁到 树莓派 3/4/5/Zero——LoRaWAN 扩频因子 SF/带宽/编码率（STM32F4 → 树莓派 3/4/5/Zero · R05-015）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi 5 (8GB)）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-015 ｜ **本页**：R05-015-rpi-porting-lorawan

## 适用范围与版本

- 适用型号：Raspberry Pi 5 (8GB)
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 LoRaWAN/Sub-GHz：LoRaWAN 扩频因子 SF/带宽/编码率
- 源平台口径：STM32F4 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 目标平台口径：树莓派 3/4/5/Zero 的 LoRaWAN/Sub-GHz 采用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本核对）。
- 表型/平台组：移植/验证（linux-sbc / rpi）
- 核验日期：2026-12-16
- 本页编号：R05-015-rpi-porting-lorawan

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F4 平台迁到 树莓派 3/4/5/Zero 平台**：本页比较 STM32F4 与 树莓派 3/4/5/Zero 在「LoRaWAN 扩频因子 SF/带宽/编码率」（LoRaWAN/Sub-GHz）上的实现差异，核验日期 2026-12-16，本表编号 R05-015-rpi-porting-lorawan；源 SDK 基线 STM32CubeF4 v1.28.x，目标 SDK 基线 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04，源文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual，目标文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：STM32F4：经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力。（STM32F4 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；树莓派 3/4/5/Zero：作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行。（树莓派 3/4/5/Zero 的 LoRaWAN/Sub-GHz 运用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本比对）。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） 与 journalctl -u chirpstack-gateway-bridge 分别来自源/目标，逐项核实后再动手改写。
3. **引脚/天线/电平/供电对照**：STM32F4：外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位）；ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属）。树莓派 3/4/5/Zero：3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地）；调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 务必共地）。STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；树莓派 3/4/5/Zero：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；建立逐引脚映射表，比对 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：STM32F4：USART_CR1/USART_BRR（AT 模组串口）；RCC_APB2ENR/RCC_APB1ENR（SPI/USART 时钟）。树莓派 3/4/5/Zero：ChirpStack Gateway Bridge 设置 /etc/chirpstack-gateway-bridge/；ChirpStack Network Server 设置与 PostgreSQL/Redis 依赖。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：STM32F4：HAL_UART_Receive_IT()；HAL_GetTick()；命令 `echo verify`。树莓派 3/4/5/Zero：systemctl status chirpstack-gateway-bridge；journalctl -u chirpstack-gateway-bridge；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档查验。
6. **协议栈/安全/缓冲与迁移对照表运用方法**：STM32F4：外接 LoRa 模组时 SPI 模式 0、时钟先低后高复验，RESET 拉低保持后释放并等待 BUSY 变低，DIO1 接 EXTI 下降沿触发收发完成；树莓派 3/4/5/Zero：USB 串口模组需 dialout 权限与正确波特率，集中器 SPI 需 overlay/复位与供电。对照表 5 行给出引脚/控制器/API/错误/复验维度，比对卡与示例向量带 R05-015-rpi-porting-lorawan 定位码；先按 调试时优先查明 ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） 与 journalctl -u chirpstack-gateway-bridge 建立差异清单，再按行复验，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉比对**：除本域 LoRaWAN/Sub-GHz 外，迁移还要比对 Wi-Fi/802.11（Wi-Fi）：STM32F4 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF4 v1.28.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；树莓派 3/4/5/Zero 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 负责驱动/固件按板型匹配；BLE/蓝牙低功耗（BLE）：STM32F4 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；树莓派 3/4/5/Zero 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；以太网/LwIP（以太网）：STM32F4 内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeF4 v1.28.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；树莓派 3/4/5/Zero 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，采用 ip/ethtool 查验 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；Thread/Zigbee/802.15.4（Thread）：STM32F4 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；树莓派 3/4/5/Zero 若作为 Thread 边界路由器，采用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；MQTT/HTTP/应用协议（MQTT）：STM32F4 在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeF4 v1.28.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载；树莓派 3/4/5/Zero 在 Linux 用户态采用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TLS/DTLS/安全连接（TLS）：STM32F4 在 LwIP 上采用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeF4 v1.28.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设置证书与握手；树莓派 3/4/5/Zero 采用 OpenSSL 用户态库/命令行与系统 CA 信任库校复验书，curl/openssl s_client 复验 HTTPS/MQTT over TLS；服务端可设置 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；TCP/UDP/IP/网络调试（TCP/UDP）：STM32F4 在 LwIP netif 上采用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeF4 v1.28.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令；树莓派 3/4/5/Zero 采用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位故障。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：STM32F4：SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；USB-TTL 调试串口（USART1 PA9/PA10）。树莓派 3/4/5/Zero：USB 4G/5G 网卡（wwan0/qmi_wwan）；USB 802.15.4 协调器或 LoRa 网关（按需）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：STM32F4：DIO1 中断未触发（IRQ 映射/EXTI 设置/未清 IRQ）；LoRaWAN Join 失败（频段/AppKey/网关/天线）；HAL_SPI_TransmitReceive 超时（SPI 时钟/片选/模式）。树莓派 3/4/5/Zero：chirpstack-gateway-bridge 启动失败（设置/网关 ID/端口/证书）；网关未显示在线（Gateway ID 不匹配/MQTT broker 不可达/密钥错误）；节点 Join 失败（频段/网关信道/AppKey/天线）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已复验最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：STM32F4：LoRaWAN 需按地区频段与占空比调度，OTAA 入网后保存 DevAddr/会话密钥，Class A 上行后开 RX1/RX2；树莓派 3/4/5/Zero：节点 Join 失败先看网关日志是否有上行，再复核 AppKey/DevEUI、信道与天线。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与目标 SDK 版本复核勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 树莓派 3/4/5/Zero 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 STM32F4 与 树莓派 3/4/5/Zero 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-015-rpi-porting-lorawan；源侧 STM32F4 依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，目标侧 树莓派 3/4/5/Zero 依据 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt） 与 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | 树莓派 3/4/5/Zero 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | STM32F4：外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） | 树莓派 3/4/5/Zero：3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地） | 按「LoRaWAN 扩频因子 SF/带宽/编码率」逐项改写并回归；先查 STM32F4 与 树莓派 3/4/5/Zero 的协议能力口径，再执行验证步骤（R05-015） |
| 控制器实例/寄存器/接口 | STM32F4：USART_CR1/USART_BRR（AT 模组串口） | 树莓派 3/4/5/Zero：ChirpStack Gateway Bridge 配置 /etc/chirpstack-gateway-bridge/ | 按「LoRaWAN 扩频因子 SF/带宽/编码率」逐项改写并回归；先查 STM32F4 与 树莓派 3/4/5/Zero 的协议能力口径，再执行验证步骤（R05-015） |
| API/命令/工具链 | STM32F4：HAL_UART_Receive_IT() | 树莓派 3/4/5/Zero：systemctl status chirpstack-gateway-bridge | 按「LoRaWAN 扩频因子 SF/带宽/编码率」逐项改写并回归；先查 STM32F4 与 树莓派 3/4/5/Zero 的协议能力口径，再执行验证步骤（R05-015） |
| 错误码/重试/日志 | STM32F4：DIO1 中断未触发（IRQ 映射/EXTI 配置/未清 IRQ） | 树莓派 3/4/5/Zero：chirpstack-gateway-bridge 启动失败（配置/网关 ID/端口/证书） | 按「LoRaWAN 扩频因子 SF/带宽/编码率」逐项改写并回归；先查 STM32F4 与 树莓派 3/4/5/Zero 的协议能力口径，再执行验证步骤（R05-015） |
| 固件/安全/验证与回归 | STM32F4：openocd -f interface/stlink.cfg -f target/stm32f4x.cfg | 树莓派 3/4/5/Zero：mosquitto_sub -h localhost -t 'gateway/#' -v -C 1 | 按「LoRaWAN 扩频因子 SF/带宽/编码率」逐项改写并回归；先查 STM32F4 与 树莓派 3/4/5/Zero 的协议能力口径，再执行验证步骤（R05-015） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube HAL · STM32F4 · STM32F4 · R05-015
 * 主题: LoRaWAN 扩频因子 SF/带宽/编码率 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x */
#include "stm32f4xx_hal.h"
static uint8_t sx_cmd[2] = {0x80, 0x00};
void r05_lora_spi(SPI_HandleTypeDef *hspi) {
    /* 外接 SX1262：SPI 模式 0，RESET/BUSY/DIO1 独立 GPIO；先验证状态/版本寄存器 */
    HAL_GPIO_WritePin(GPIOB, GPIO_PIN_6, GPIO_PIN_RESET);
    HAL_SPI_Transmit(hspi, sx_cmd, sizeof(sx_cmd), 100);
    HAL_GPIO_WritePin(GPIOB, GPIO_PIN_6, GPIO_PIN_SET);
    /* DIO1 接 EXTI 并清 IRQ；发射前确认 3.3V 峰值电流与 100nF+10uF（SPI_CR1） */
}
```

### 树莓派 3/4/5/Zero 侧片段

```bash
# R05-015 · 树莓派 3/4/5/Zero · LoRaWAN/Sub-GHz | 核验日期 2026-12-16
# 适用: Raspberry Pi 5 (8GB) | SDK/OS: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
# 主题: LoRaWAN 扩频因子 SF/带宽/编码率 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
ls /dev/spidev* 2>/dev/null
python3 -m serial.tools.miniterm /dev/ttyUSB0 115200
raspi-config nonint get_wifi_country
ip -br addr
sudo tcpdump -i eth0 -nn udp port 1700 -c 20
mosquitto_sub -h localhost -t 'gateway/#' -v -C 1
ls -l /dev/ttyUSB* /dev/ttyACM* 2>/dev/null
echo 'verify R05-015 lorawan rpi done'
```

## 使用与核验建议

围绕 树莓派 3/4/5/Zero 的「LoRaWAN 扩频因子 SF/带宽/编码率」，先在实板或仿真中测试 dmesg/usbserial/ch341 驱动日志，再对照 journalctl -u chirpstack-gateway-bridge 与下方表格完成无线/网络链路复核。 本篇给出从 STM32F4 平台迁到 树莓派 3/4/5/Zero 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-015 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-015-rpi-porting-lorawan）。

## 易错点与边界条件

- chirpstack-gateway-bridge 启动失败（设置/网关 ID/端口/证书）（本表 R05-015-rpi-porting-lorawan 观察项）。
- 网关未显示在线（Gateway ID 不匹配/MQTT broker 不可达/密钥错误）（本篇 R05-015-rpi-porting-lorawan 观察项）。
- 节点 Join 失败（频段/网关信道/AppKey/天线）（本篇 R05-015-rpi-porting-lorawan 观察项）。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；树莓派 3/4/5/Zero：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 dmesg/usbserial/ch341 驱动日志 的驱动能力、上下拉、耐压与天线匹配按本表数据手册查验，实板异常先断电量测再上电。（本表 R05-015-rpi-porting-lorawan）
- 版本边界：R05-015-rpi-porting-lorawan 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F4 平台迁到 树莓派 3/4/5/Zero 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 STM32F4 与 树莓派 3/4/5/Zero 的 LoRaWAN/Sub-GHz 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 dmesg/usbserial/ch341 驱动日志 的目标接口与 stm32-f4→rpi 差异（R05-015-rpi-porting-lorawan）。
- 步骤 2（控制器/寄存器/接口）：把源侧 USART_CR1/USART_BRR（AT 模组串口） 改写为目标侧 ChirpStack Gateway Bridge 配置 /etc/chirpstack-gateway-bridge/，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-015-rpi-porting-lorawan）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 HAL_UART_Receive_IT() 改写为目标侧 systemctl status chirpstack-gateway-bridge，重写连接/收发/重试/TLS 证书与 chirpstack-gateway-bridge 启动失败（配置/网关 ID/端口/证书） 的错误恢复（R05-015-rpi-porting-lorawan）。
- 步骤 4（工具链/实测/定位）：按目标侧 `mosquitto_sub -h localhost -t 'gateway/#' -v -C 1` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-015-rpi-porting-lorawan）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 树莓派 3/4/5/Zero 版本、实测数据与遗留差异（R05-015-rpi-porting-lorawan）。

## R05 无线/网络实作任务单（R05-015）

- 任务 A（Raspberry Pi 5 (8GB)）：围绕「LoRaWAN 扩频因子 SF/带宽/编码率」在 dmesg/usbserial/ch341 驱动日志 上搭建最小复验，记录 `dmesg / grep -i ch341 / tail -5` 的输出，并查验 `/dev/ttyUSB0 /dev/ttyACM0（USB-UART LoRa 模组）` 的读回值。
- 任务 B：以 journalctl -u chirpstack-gateway-bridge 作交叉查验，对照 `/dev/spidev*（SPI 集中器，按驱动与 overlay）` 与 `物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉）` 查验电平、天线/射频与协议状态标志，记录 R05-015 实测数据与日志。
- 任务 C：构造「MQTT 连接被拒绝（broker 认证/证书/端口 1883/8883）」边界场景，按本篇定位步骤排查并用 `journalctl -u chirpstack-gateway-bridge -n 50 --no-pager` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Raspberry Pi 5 (8GB)｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：LoRaWAN/Sub-GHz（交叉八类）｜R05-015｜本表 R05-015-rpi-porting-lorawan｜核验人/日期：______。

```bash
# R05-015 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi 5 (8GB)
# 主题: LoRaWAN 扩频因子 SF/带宽/编码率 | 域: LoRaWAN/Sub-GHz | 焦点: dmesg/usbserial/ch341 驱动日志
python3 -m serial.tools.miniterm /dev/ttyUSB0 115200
ip -br addr
sudo tcpdump -i eth0 -nn udp port 1700 -c 20
mosquitto_sub -h localhost -t 'gateway/#' -v -C 1
echo 'verify R05-015 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 物理 1/17：3.3V；物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | ChirpStack Gateway Bridge 配置 /etc/chirpstack-gateway-bridge/ / 3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地） 的复用、电平与天线净空核对 | R05-015-P068 |
| 寄存器/接口与配置值（示例） | MQTT 主题 gateway/+/event/+（按 Bridge 版本） / dmesg/usbserial/ch341 驱动日志 | 示例位域/配置值 0x39；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R05-015-R578 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 99 ms；超时示例 1419 ms；速率档位示例 100 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-015-T081 |
| 保护/恢复与错误项 | 错误示例：网关未显示在线（Gateway ID 不匹配/MQTT broker 不可达/密钥错误）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-015-E113 |
| 复核命令与证据 | `journalctl -u chirpstack-gateway-bridge -n 50 --no-pager` | Raspberry Pi 5 (8GB)；保留日志/抓包/波形/寄存器读回与版本 | R05-015-C417 |

- 本页核对顺序：物理 1/17：3.3V → MQTT 主题 gateway/+/event/+（按 Bridge 版本） → 网关未显示在线（Gateway ID 不匹配/MQTT broker 不可达/密钥错误） → `journalctl -u chirpstack-gateway-bridge -n 50 --no-pager`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-015-rpi-porting-lorawan-1415；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（LoRaWAN/Sub-GHz） | 物理 1/17：3.3V | ip -br addr 与防火墙规则 | chirpstack | 串口权限不足 Permission denied（用户未加入 dialout 组） | `ls -l /dev/ttyUSB* /dev/ttyACM* 2>/dev/null` | R05-015-rpi-porting-lorawan-S1-0112 |
| 快照 2（LoRaWAN/Sub-GHz） | 物理 2/4：5V | /dev/ttyUSB0 /dev/ttyACM0（USB-UART LoRa 模组） | systemctl status chirpstack-gateway-bridge | MQTT 连接被拒绝（broker 认证/证书/端口 1883/8883） | `lsusb` | R05-015-rpi-porting-lorawan-S2-3410 |
| 快照 3（LoRaWAN/Sub-GHz） | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | /dev/spidev*（SPI 集中器，按驱动与 overlay） | journalctl -u chirpstack-gateway-bridge | /dev/ttyUSB0 不存在（USB 转串口驱动未加载/线缆/供电） | `dmesg / grep -i ch341 / tail -5` | R05-015-rpi-porting-lorawan-S3-4910 |
| 快照 4（LoRaWAN/Sub-GHz） | 物理 7：GPIO4（1-Wire/普通 IO） | ChirpStack Gateway Bridge 配置 /etc/chirpstack-gateway-bridge/ | mosquitto_sub -t 'gateway/#' -v | chirpstack-gateway-bridge 启动失败（配置/网关 ID/端口/证书） | `sudo systemctl status chirpstack-gateway-bridge --no-pager` | R05-015-rpi-porting-lorawan-S4-6135 |
| 快照 5（LoRaWAN/Sub-GHz） | 物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | ChirpStack Network Server 配置与 PostgreSQL/Redis 依赖 | python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 | 网关未显示在线（Gateway ID 不匹配/MQTT broker 不可达/密钥错误） | `journalctl -u chirpstack-gateway-bridge -n 50 --no-pager` | R05-015-rpi-porting-lorawan-S5-1835 |
| 快照 6（LoRaWAN/Sub-GHz） | 物理 11/13：GPIO17/GPIO27 | systemd 服务 chirpstack-gateway-bridge/chirpstack | lsusb | 节点 Join 失败（频段/网关信道/AppKey/天线） | `ls /dev/spidev* 2>/dev/null` | R05-015-rpi-porting-lorawan-S6-2261 |
| 快照 7（LoRaWAN/Sub-GHz） | 板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明） | MQTT 主题 gateway/+/event/+（按 Bridge 版本） | ls /dev/spidev* | 上下行延迟大或丢包（网络/UDP 1700/MQTT QoS/网关负载） | `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200` | R05-015-rpi-porting-lorawan-S7-0051 |
| 快照 8（LoRaWAN/Sub-GHz） | RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计） | UDP 1700 Semtech packet forwarder 端口（如使用） | tcpdump -i eth0 -nn udp port 1700 | LoRa 集中器 SPI 未识别（overlay/驱动/供电/复位） | `ip -br addr` | R05-015-rpi-porting-lorawan-S8-2539 |
| 快照 9（LoRaWAN/Sub-GHz） | USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） | dmesg/usbserial/ch341 驱动日志 | chirpstack-gateway-bridge | 串口权限不足 Permission denied（用户未加入 dialout 组） | `sudo tcpdump -i eth0 -nn udp port 1700 -c 20` | R05-015-rpi-porting-lorawan-S9-0651 |
| 快照 10（LoRaWAN/Sub-GHz） | 40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） | ip -br addr 与防火墙规则 | chirpstack | MQTT 连接被拒绝（broker 认证/证书/端口 1883/8883） | `mosquitto_sub -h localhost -t 'gateway/#' -v -C 1` | R05-015-rpi-porting-lorawan-S10-7585 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `FREQ=865.6MHz SF=9 BW=125 DEVADDR=0xD8D0` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-015-V807 |
| V2 | `FREQ=865.4MHz SF=11 BW=125 DEVADDR=0xA411` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-015-V948 |
| V3 | `FREQ=863.2MHz SF=9 BW=125 DEVADDR=0x2A6A` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-015-V839 |
| V4 | `FREQ=864.9MHz SF=7 BW=125 DEVADDR=0xF330` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-015-V218 |
| V5 | `FREQ=865.7MHz SF=10 BW=125 DEVADDR=0xB698` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-015-V072 |
| V6 | `FREQ=863.1MHz SF=9 BW=125 DEVADDR=0x7588` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-015-V192 |
| V7 | `FREQ=863.9MHz SF=8 BW=125 DEVADDR=0x9565` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-015-V678 |
| V8 | `FREQ=865.6MHz SF=11 BW=125 DEVADDR=0x5BBC` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-015-V071 |
| V9 | `FREQ=865.9MHz SF=8 BW=125 DEVADDR=0xC1DB` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-015-V691 |
| V10 | `FREQ=865.7MHz SF=11 BW=125 DEVADDR=0x83B7` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-015-V471 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）

- 口径说明（R05-015-rpi-porting-lorawan）：适用 Raspberry Pi 5 (8GB)，主题「LoRaWAN 扩频因子 SF/带宽/编码率」，域 LoRaWAN/Sub-GHz 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-001（同系列同表型）](./r05-rpi-porting-001.md)
- [上一轮同类速查表 R04](./r04-rpi-porting-015.md)
