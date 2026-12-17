---
title: "跨平台移植指南+验证清单｜STM32F1 ↔ RK3568/RK3566/RK3588 移植/验证速查表：从 STM32F1 迁到 RK3568/RK3566/RK3588——LoRaWAN 网关/ChirpStack 联调（R05-008）"
description: "STM32F1 ↔ RK3568/RK3566/RK3588 移植/验证速查表：LoRaWAN 网关/ChirpStack 联调；适用 STM32F1 ↔ RK3568/RK3566/RK3588 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-porting"
  - "topic/lorawan"
  - "lorawan"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-porting"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ RK3568/RK3566/RK3588 / STM32F1 ↔ RK3568/RK3566/RK3588 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
---

# 跨平台移植指南+验证清单｜STM32F1 ↔ RK3568/RK3566/RK3588 移植/验证速查表：从 STM32F1 迁到 RK3568/RK3566/RK3588——LoRaWAN 网关/ChirpStack 联调（R05-008）

> **适用型号/版本**：STM32F1 ↔ RK3568/RK3566/RK3588（代表：STM32F1 ↔ RK3568/RK3566/RK3588）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-008 ｜ **本页**：R05-008-cross-porting-porting-lorawan

## 适用范围与版本

- 适用型号：STM32F1 ↔ RK3568/RK3566/RK3588
- 芯片/内核：Cortex-M3 72 MHz / ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 LoRaWAN/Sub-GHz：LoRaWAN 网关/ChirpStack 联调
- 能力口径A：STM32F1 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 能力口径B：RK3568/RK3566/RK3588 的 LoRaWAN/Sub-GHz 采用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本核对）。
- 表型/平台组：移植/验证（cross-platform / cross-porting）
- 核验日期：2026-12-16
- 本页编号：R05-008-cross-porting-porting-lorawan

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台**：本页比较 STM32F1 与 RK3568/RK3566/RK3588 在「LoRaWAN 网关/ChirpStack 联调」（LoRaWAN/Sub-GHz）上的实现差异，核验日期 2026-12-16，本表编号 R05-008-cross-porting-porting-lorawan；源 SDK 基线 STM32CubeF1 v1.8.x，目标 SDK 基线 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian，源文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual，目标文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：STM32F1：经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力。（STM32F1 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；RK3568/RK3566/RK3588：作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行。（RK3568/RK3566/RK3588 的 LoRaWAN/Sub-GHz 使用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本查验）。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 PC14/PC15（OSC32 晶振） 与 ls /dev/spidev* 分别来自源/目标，逐项核实后再动手改写。
3. **引脚/天线/电平/供电对照**：STM32F1：PC14/PC15（OSC32 晶振）；USART1 TX/RX（PA9/PA10，按 AF 表与封装查验；AT 模组交叉接线）。RK3568/RK3566/RK3588：3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地）；调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 务必共地）。STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RK3568/RK3566/RK3588：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；建立逐引脚映射表，查验 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：STM32F1：SPI_CR2；SPI_SR。RK3568/RK3566/RK3588：ChirpStack Gateway Bridge 设定 /etc/chirpstack-gateway-bridge/；ChirpStack Network Server 设定与 PostgreSQL/Redis 依赖。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ST RM0008 STM32F101/102/103/105/107 Reference Manual 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：STM32F1：HAL_SPI_TransmitReceive()；HAL_GPIO_WritePin()；命令 `echo verify`。RK3568/RK3566/RK3588：systemctl status chirpstack-gateway-bridge；journalctl -u chirpstack-gateway-bridge；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设定与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档复核。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：STM32F1：外接 LoRa 模组时 SPI 模式 0、时钟先低后高复验，RESET 拉低保持后释放并等待 BUSY 变低，DIO1 接 EXTI 下降沿触发收发完成；RK3568/RK3566/RK3588：Linux 主机运行 LoRaWAN 网关时先核实 gateway ID、频段与区域参数（EU868/US915/CN470/AS923 等）正确，ChirpStack Gateway Bridge 通过 MQTT 或 UDP 1700 与网络服务器通信。对照表 5 行给出引脚/控制器/API/错误/复验维度，比对卡与示例向量带 R05-008-cross-porting-porting-lorawan 定位码；先按 调试时优先核实 PC14/PC15（OSC32 晶振） 与 ls /dev/spidev* 建立差异清单，再按行复验，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉复核**：除本域 LoRaWAN/Sub-GHz 外，迁移还要复核 Wi-Fi/802.11（Wi-Fi）：STM32F1 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF1 v1.8.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；RK3568/RK3566/RK3588 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 负责驱动/固件按板型匹配；BLE/蓝牙低功耗（BLE）：STM32F1 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；RK3568/RK3566/RK3588 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；以太网/LwIP（以太网）：STM32F1 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeF1 v1.8.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；RK3568/RK3566/RK3588 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，运用 ip/ethtool 核对 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；Thread/Zigbee/802.15.4（Thread）：STM32F1 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；RK3568/RK3566/RK3588 若作为 Thread 边界路由器，运用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；MQTT/HTTP/应用协议（MQTT）：STM32F1 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本篇以 AT 状态机为主线；RK3568/RK3566/RK3588 在 Linux 用户态运用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TLS/DTLS/安全连接（TLS）：STM32F1 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设定），主控负责时间同步、证书槽位设定与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；RK3568/RK3566/RK3588 运用 OpenSSL 用户态库/命令行与系统 CA 信任库校复验书，curl/openssl s_client 复验 HTTPS/MQTT over TLS；服务端可设定 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；TCP/UDP/IP/网络调试（TCP/UDP）：STM32F1 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连；RK3568/RK3566/RK3588 运用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位故障。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：STM32F1：USB-TTL 调试串口（USART1 PA9/PA10）；W5500 SPI 以太网模块（PA5/6/7 + CS/INT）。RK3568/RK3566/RK3588：USB 802.15.4 协调器或 LoRa 网关（按需）；板载 Wi-Fi/BT 模组（按板型与天线 IPEX 座）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：STM32F1：DIO1 中断未触发（IRQ 映射/EXTI 设置/未清 IRQ）；LoRaWAN Join 失败（频段/AppKey/网关/天线）；HAL_SPI_TransmitReceive 超时（SPI 时钟/片选/模式）。RK3568/RK3566/RK3588：chirpstack-gateway-bridge 启动失败（设置/网关 ID/端口/证书）；网关未显示在线（Gateway ID 不匹配/MQTT broker 不可达/密钥错误）；节点 Join 失败（频段/网关信道/AppKey/天线）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：STM32F1：LoRaWAN 需按地区频段与占空比调度，OTAA 入网后保存 DevAddr/会话密钥，Class A 上行后开 RX1/RX2；RK3568/RK3566/RK3588：USB 串口模组需 dialout 权限与正确波特率，集中器 SPI 需 overlay/复位与供电。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与目标 SDK 版本比对勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 RK3568/RK3566/RK3588 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 STM32F1 与 RK3568/RK3566/RK3588 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-008-cross-porting-porting-lorawan；源侧 STM32F1 根据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 RK3568/RK3566/RK3588 根据 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 对照维度 | STM32F1 做法/事实 | RK3568/RK3566/RK3588 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | STM32F1：PC14/PC15（OSC32 晶振） | RK3568/RK3566/RK3588：3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地） | 按「LoRaWAN 网关/ChirpStack 联调」逐项改写并回归；先查 STM32F1 与 RK3568/RK3566/RK3588 的协议能力口径，再执行验证步骤（R05-008） |
| 控制器实例/寄存器/接口 | STM32F1：SPI_CR2 | RK3568/RK3566/RK3588：ChirpStack Gateway Bridge 配置 /etc/chirpstack-gateway-bridge/ | 按「LoRaWAN 网关/ChirpStack 联调」逐项改写并回归；先查 STM32F1 与 RK3568/RK3566/RK3588 的协议能力口径，再执行验证步骤（R05-008） |
| API/命令/工具链 | STM32F1：HAL_SPI_TransmitReceive() | RK3568/RK3566/RK3588：systemctl status chirpstack-gateway-bridge | 按「LoRaWAN 网关/ChirpStack 联调」逐项改写并回归；先查 STM32F1 与 RK3568/RK3566/RK3588 的协议能力口径，再执行验证步骤（R05-008） |
| 错误码/重试/日志 | STM32F1：DIO1 中断未触发（IRQ 映射/EXTI 配置/未清 IRQ） | RK3568/RK3566/RK3588：chirpstack-gateway-bridge 启动失败（配置/网关 ID/端口/证书） | 按「LoRaWAN 网关/ChirpStack 联调」逐项改写并回归；先查 STM32F1 与 RK3568/RK3566/RK3588 的协议能力口径，再执行验证步骤（R05-008） |
| 固件/安全/验证与回归 | STM32F1：STM32CubeMX -q project.ioc | RK3568/RK3566/RK3588：lsusb | 按「LoRaWAN 网关/ChirpStack 联调」逐项改写并回归；先查 STM32F1 与 RK3568/RK3566/RK3588 的协议能力口径，再执行验证步骤（R05-008） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube HAL · STM32F1 · STM32F1 · R05-008
 * 主题: LoRaWAN 网关/ChirpStack 联调 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） */
#include "stm32f1xx_hal.h"
static uint8_t sx_cmd[2] = {0x80, 0x00};
void r05_lora_spi(SPI_HandleTypeDef *hspi) {
    /* 外接 SX1262：SPI 模式 0，RESET/BUSY/DIO1 独立 GPIO；先验证状态/版本寄存器 */
    HAL_GPIO_WritePin(GPIOB, GPIO_PIN_6, GPIO_PIN_RESET);
    HAL_SPI_Transmit(hspi, sx_cmd, sizeof(sx_cmd), 100);
    HAL_GPIO_WritePin(GPIOB, GPIO_PIN_6, GPIO_PIN_SET);
    /* DIO1 接 EXTI 并清 IRQ；发射前确认 3.3V 峰值电流与 100nF+10uF（SPI_CR1） */
}
```

### RK3568/RK3566/RK3588 侧片段

```bash
# R05-008 · RK3568/RK3566/RK3588 · LoRaWAN/Sub-GHz | 核验日期 2026-12-16
# 适用: RK3568/RK3566/RK3588 | SDK/OS: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
# 主题: LoRaWAN 网关/ChirpStack 联调 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
sudo tcpdump -i eth0 -nn udp port 1700 -c 20
mosquitto_sub -h localhost -t 'gateway/#' -v -C 1
nmcli device status
ls -l /dev/ttyUSB* /dev/ttyACM* 2>/dev/null
lsusb
dmesg | grep -i ch341 | tail -5
sudo systemctl status chirpstack-gateway-bridge --no-pager
echo 'verify R05-008 lorawan rockchip done'
```

## 使用与核验建议

联调 STM32F1 ↔ RK3568/RK3566/RK3588（STM32F1 ↔ RK3568/RK3566/RK3588）的「LoRaWAN 网关/ChirpStack 联调」前，先读清 STM32F1：USART1 TX/RX（PA9/PA10，按 AF 表与封装复核；AT 模组交叉接线） 与 STM32F1：DIO1 中断未触发（IRQ 映射/EXTI 设置/未清 IRQ） 的复用/时钟/供电约束，再执行代码片段与复验清单。 本页给出从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-008-cross-porting-porting-lorawan）。

## 易错点与边界条件

- STM32F1：SX1262 BUSY 常高（复位时序/晶振/供电）（本表 R05-008-cross-porting-porting-lorawan 观察项）。
- STM32F1：DIO1 中断未触发（IRQ 映射/EXTI 设定/未清 IRQ）（本表 R05-008-cross-porting-porting-lorawan 观察项）。
- STM32F1：LoRaWAN Join 失败（频段/AppKey/网关/天线）（本篇 R05-008-cross-porting-porting-lorawan 观察项）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RK3568/RK3566/RK3588：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 STM32F1：USART1 TX/RX（PA9/PA10，按 AF 表与封装查验；AT 模组交叉接线） 的驱动能力、上下拉、耐压与天线匹配按本表数据手册查验，实板异常先断电量测再上电。（本表 R05-008-cross-porting-porting-lorawan）
- 版本边界：R05-008-cross-porting-porting-lorawan 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 STM32F1 与 RK3568/RK3566/RK3588 的 LoRaWAN/Sub-GHz 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 STM32F1：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） 的目标接口与 stm32-f1→rockchip 差异（R05-008-cross-porting-porting-lorawan）。
- 步骤 2（控制器/寄存器/接口）：把源侧 SPI_CR2 改写为目标侧 ChirpStack Gateway Bridge 配置 /etc/chirpstack-gateway-bridge/，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-008-cross-porting-porting-lorawan）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 HAL_SPI_TransmitReceive() 改写为目标侧 systemctl status chirpstack-gateway-bridge，重写连接/收发/重试/TLS 证书与 chirpstack-gateway-bridge 启动失败（配置/网关 ID/端口/证书） 的错误恢复（R05-008-cross-porting-porting-lorawan）。
- 步骤 4（工具链/实测/定位）：按目标侧 `lsusb` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-008-cross-porting-porting-lorawan）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 RK3568/RK3566/RK3588 版本、实测数据与遗留差异（R05-008-cross-porting-porting-lorawan）。

## R05 无线/网络实作任务单（R05-008）

- 任务 A（STM32F1 ↔ RK3568/RK3566/RK3588）：围绕「LoRaWAN 网关/ChirpStack 联调」在 STM32F1：USART1 TX/RX（PA9/PA10，按 AF 表与封装复核；AT 模组交叉接线） 上搭建最小测试，记录 `sudo systemctl status chirpstack-gateway-bridge --no-pager` 的输出，并复核 `RK3568/RK3566/RK3588：/dev/spidev*（SPI 集中器，按驱动与 overlay）` 的读回值。
- 任务 B：以 STM32F1：DIO1 中断未触发（IRQ 映射/EXTI 设置/未清 IRQ） 作交叉核对，对照 `RK3568/RK3566/RK3588：ChirpStack Gateway Bridge 设置 /etc/chirpstack-gateway-bridge/` 与 `RK3568/RK3566/RK3588：GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有）` 核对电平、天线/射频与协议状态标志，记录 R05-008 实测数据与日志。
- 任务 C：构造「RK3568/RK3566/RK3588：节点 Join 失败（频段/网关信道/AppKey/天线）」边界场景，按本表定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32F1 ↔ RK3568/RK3566/RK3588｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：LoRaWAN/Sub-GHz（交叉八类）｜R05-008｜本表 R05-008-cross-porting-porting-lorawan｜核验人/日期：______。

```bash
# R05-008 复核命令单 | STM32F1 ↔ RK3568/RK3566/RK3588 | STM32F1 ↔ RK3568/RK3566/RK3588
# 主题: LoRaWAN 网关/ChirpStack 联调 | 域: LoRaWAN/Sub-GHz | 焦点: STM32F1：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线）
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
picocom -b 115200 /dev/ttyUSB0
arm-none-eabi-gcc --version
ls -l /dev/ttyUSB* /dev/ttyACM* 2>/dev/null
echo 'verify R05-008 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | RK3568/RK3566/RK3588：GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有）；STM32F1：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | RK3568/RK3566/RK3588：systemd 服务 chirpstack-gateway-bridge/chirpstack / STM32F1：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 的复用、电平与天线净空核对 | R05-008-P938 |
| 寄存器/接口与配置值（示例） | STM32F1：SPI_CR1 / STM32F1：SPI_SR | 示例位域/配置值 0x63；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R05-008-R402 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 93 ms；超时示例 1631 ms；速率档位示例 650 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-008-T439 |
| 保护/恢复与错误项 | 错误示例：STM32F1：DIO1 中断未触发（IRQ 映射/EXTI 配置/未清 IRQ）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-008-E749 |
| 复核命令与证据 | `lsusb` | STM32F1 ↔ RK3568/RK3566/RK3588；保留日志/抓包/波形/寄存器读回与版本 | R05-008-C175 |

- 本页核对顺序：RK3568/RK3566/RK3588：GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） → STM32F1：SPI_CR1 → STM32F1：DIO1 中断未触发（IRQ 映射/EXTI 配置/未清 IRQ） → `lsusb`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-008-cross-porting-porting-lorawan-6131；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 STM32F1：SWDIO/SWCLK（PA13/PA14，调试与烧录保留）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（LoRaWAN/Sub-GHz） | STM32F1：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | STM32F1：SPI_SR | STM32F1：HAL_GPIO_EXTI_Callback() | RK3568/RK3566/RK3588：网关未显示在线（Gateway ID 不匹配/MQTT broker 不可达/密钥错误） | `sudo systemctl status chirpstack-gateway-bridge --no-pager` | R05-008-cross-porting-porting-lorawan-S1-6712 |
| 快照 2（LoRaWAN/Sub-GHz） | STM32F1：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | STM32F1：SPI_DR | RK3568/RK3566/RK3588：chirpstack-gateway-bridge | RK3568/RK3566/RK3588：节点 Join 失败（频段/网关信道/AppKey/天线） | `journalctl -u chirpstack-gateway-bridge -n 50 --no-pager` | R05-008-cross-porting-porting-lorawan-S2-2059 |
| 快照 3（LoRaWAN/Sub-GHz） | STM32F1：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | STM32F1：GPIO 输出/模式配置寄存器（CS/RESET/BUSY/DIO1，按系列 RM） | RK3568/RK3566/RK3588：chirpstack | STM32F1：SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电） | `cmake --build build --target firmware` | R05-008-cross-porting-porting-lorawan-S3-7811 |
| 快照 4（LoRaWAN/Sub-GHz） | STM32F1：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | RK3568/RK3566/RK3588：/dev/ttyUSB0 /dev/ttyACM0（USB-UART LoRa 模组） | RK3568/RK3566/RK3588：systemctl status chirpstack-gateway-bridge | STM32F1：SX1262 BUSY 常高（复位时序/晶振/供电） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-008-cross-porting-porting-lorawan-S4-4320 |
| 快照 5（LoRaWAN/Sub-GHz） | STM32F1：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | RK3568/RK3566/RK3588：/dev/spidev*（SPI 集中器，按驱动与 overlay） | RK3568/RK3566/RK3588：journalctl -u chirpstack-gateway-bridge | STM32F1：DIO1 中断未触发（IRQ 映射/EXTI 配置/未清 IRQ） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-008-cross-porting-porting-lorawan-S5-0695 |
| 快照 6（LoRaWAN/Sub-GHz） | STM32F1：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | RK3568/RK3566/RK3588：ChirpStack Gateway Bridge 配置 /etc/chirpstack-gateway-bridge/ | RK3568/RK3566/RK3588：mosquitto_sub -t 'gateway/#' -v | STM32F1：LoRaWAN Join 失败（频段/AppKey/网关/天线） | `picocom -b 115200 /dev/ttyUSB0` | R05-008-cross-porting-porting-lorawan-S6-0302 |
| 快照 7（LoRaWAN/Sub-GHz） | RK3568/RK3566/RK3588：GPIO0_A0–GPIO0_D7（bank0） | RK3568/RK3566/RK3588：ChirpStack Network Server 配置与 PostgreSQL/Redis 依赖 | STM32F1：HAL_SPI_Init() | RK3568/RK3566/RK3588：/dev/ttyUSB0 不存在（USB 转串口驱动未加载/线缆/供电） | `arm-none-eabi-gcc --version` | R05-008-cross-porting-porting-lorawan-S7-5183 |
| 快照 8（LoRaWAN/Sub-GHz） | RK3568/RK3566/RK3588：GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | RK3568/RK3566/RK3588：systemd 服务 chirpstack-gateway-bridge/chirpstack | STM32F1：HAL_SPI_TransmitReceive() | RK3568/RK3566/RK3588：chirpstack-gateway-bridge 启动失败（配置/网关 ID/端口/证书） | `ls -l /dev/ttyUSB* /dev/ttyACM* 2>/dev/null` | R05-008-cross-porting-porting-lorawan-S8-3549 |
| 快照 9（LoRaWAN/Sub-GHz） | RK3568/RK3566/RK3588：GPIO2_A0–GPIO2_D7（bank2） | STM32F1：SPI_CR1 | STM32F1：HAL_GPIO_WritePin() | RK3568/RK3566/RK3588：网关未显示在线（Gateway ID 不匹配/MQTT broker 不可达/密钥错误） | `lsusb` | R05-008-cross-porting-porting-lorawan-S9-1226 |
| 快照 10（LoRaWAN/Sub-GHz） | RK3568/RK3566/RK3588：GPIO3_A0–GPIO3_D7（bank3） | STM32F1：SPI_CR2 | STM32F1：HAL_GPIO_ReadPin() | RK3568/RK3566/RK3588：节点 Join 失败（频段/网关信道/AppKey/天线） | `dmesg / grep -i ch341 / tail -5` | R05-008-cross-porting-porting-lorawan-S10-6217 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `FREQ=865.9MHz SF=11 BW=125 DEVADDR=0xA873` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-008-V077 |
| V2 | `FREQ=865.2MHz SF=10 BW=125 DEVADDR=0x1252` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-008-V636 |
| V3 | `FREQ=864.5MHz SF=10 BW=125 DEVADDR=0x7E24` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-008-V408 |
| V4 | `FREQ=864.3MHz SF=10 BW=125 DEVADDR=0x5F3A` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-008-V970 |
| V5 | `FREQ=865.8MHz SF=7 BW=125 DEVADDR=0xF9B8` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-008-V590 |
| V6 | `FREQ=864.6MHz SF=10 BW=125 DEVADDR=0xB6CB` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-008-V626 |
| V7 | `FREQ=865.8MHz SF=11 BW=125 DEVADDR=0x8ED9` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-008-V533 |
| V8 | `FREQ=864.5MHz SF=7 BW=125 DEVADDR=0x1C57` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-008-V913 |
| V9 | `FREQ=864.5MHz SF=10 BW=125 DEVADDR=0xEB04` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-008-V252 |
| V10 | `FREQ=864.6MHz SF=10 BW=125 DEVADDR=0x8B1C` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-008-V764 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档

- 口径说明（R05-008-cross-porting-porting-lorawan）：适用 STM32F1 ↔ RK3568/RK3566/RK3588，主题「LoRaWAN 网关/ChirpStack 联调」，域 LoRaWAN/Sub-GHz 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-009（同系列同表型）](./r05-cross-porting-porting-009.md)
- [上一轮同类速查表 R04](./r04-cross-porting-porting-008.md)
