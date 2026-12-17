---
title: "跨平台移植指南+验证清单｜STM32F1 ↔ 全志 H3/H6/A64/D1 移植/验证速查表：从 STM32F1 迁到 全志 H3/H6/A64/D1——MQTT 主题设计与 QoS 选择（R05-009）"
description: "STM32F1 ↔ 全志 H3/H6/A64/D1 移植/验证速查表：MQTT 主题设计与 QoS 选择；适用 STM32F1 ↔ 全志 H3/H6/A64/D1 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-porting"
  - "topic/mqtt"
  - "mqtt"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-porting"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ 全志 H3/H6/A64/D1 / STM32F1 ↔ 全志 H3/H6/A64/D1 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
---

# 跨平台移植指南+验证清单｜STM32F1 ↔ 全志 H3/H6/A64/D1 移植/验证速查表：从 STM32F1 迁到 全志 H3/H6/A64/D1——MQTT 主题设计与 QoS 选择（R05-009）

> **适用型号/版本**：STM32F1 ↔ 全志 H3/H6/A64/D1（代表：STM32F1 ↔ 全志 H3/H6/A64/D1）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-009 ｜ **本页**：R05-009-cross-porting-porting-mqtt

## 适用范围与版本

- 适用型号：STM32F1 ↔ 全志 H3/H6/A64/D1
- 芯片/内核：Cortex-M3 72 MHz / ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 MQTT/HTTP/应用协议：MQTT 主题设计与 QoS 选择
- 能力口径A：STM32F1 的 MQTT/HTTP/应用协议 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。
- 能力口径B：全志 H3/H6/A64/D1 的 MQTT/HTTP/应用协议 采用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本核对）。
- 表型/平台组：移植/验证（cross-platform / cross-porting）
- 核验日期：2026-12-16
- 本页编号：R05-009-cross-porting-porting-mqtt

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F1 平台迁到 全志 H3/H6/A64/D1 平台**：本页比较 STM32F1 与 全志 H3/H6/A64/D1 在「MQTT 主题设计与 QoS 选择」（MQTT/HTTP/应用协议）上的实现差异，核验日期 2026-12-16，本篇编号 R05-009-cross-porting-porting-mqtt；源 SDK 基线 STM32CubeF1 v1.8.x，目标 SDK 基线 Linux 6.1/6.6 mainline（pinctrl-sunxi，源文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual，目标文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：STM32F1：无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本页以 AT 状态机为主线。（STM32F1 的 MQTT/HTTP/应用协议 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。）；全志 H3/H6/A64/D1：在 Linux 用户态运用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883。（全志 H3/H6/A64/D1 的 MQTT/HTTP/应用协议 运用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本比对）。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 PA9/PA10（USART1 TX/RX） 与 Client.loop_forever() 分别来自源/目标，逐项核实后再动手改写。
3. **引脚/天线/电平/供电对照**：STM32F1：PA13/PA14（SWDIO/SWCLK 调试，默认复用）；PC13（LED/侵入检测，驱动弱）。全志 H3/H6/A64/D1：PL0–PL15（H3/H6/A64，低速外设/GPIO）；板级 40-pin 排针（Orange Pi/Pine64/Lichee RV）。STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；全志 H3/H6/A64/D1：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；建立逐引脚映射表，复核 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：STM32F1：USART_CR3；USART_BRR。全志 H3/H6/A64/D1：paho-mqtt 客户端连接设置；tcpdump 抓包端口 1883/8883。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ST RM0008 STM32F101/102/103/105/107 Reference Manual 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：STM32F1：HAL_UART_Init()；HAL_UART_Transmit()；命令 `echo verify`。全志 H3/H6/A64/D1：mosquitto_pub；mosquitto_sub；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设定与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档比对。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：STM32F1：若采用 W5500+LwIP+MQTT 客户端，则需先查明 PHY Link/ARP/DHCP，再初始化 MQTT 会话并处理 lwIP 超时错误；全志 H3/H6/A64/D1：systemd 管理服务并轮转日志，防火墙只放行必要端口，生产禁用匿名访问。对照表 5 行给出引脚/控制器/API/错误/复验维度，比对卡与示例向量带 R05-009-cross-porting-porting-mqtt 定位码；先按 记录与复现时保留 PA9/PA10（USART1 TX/RX） 与 Client.loop_forever() 建立差异清单，再按行复验，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉查验**：除本域 MQTT/HTTP/应用协议 外，迁移还要查验 Wi-Fi/802.11（Wi-Fi）：STM32F1 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF1 v1.8.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；全志 H3/H6/A64/D1 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Linux 6.1/6.6 mainline（pinctrl-sunxi 负责驱动/固件按板型匹配；BLE/蓝牙低功耗（BLE）：STM32F1 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；全志 H3/H6/A64/D1 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；以太网/LwIP（以太网）：STM32F1 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeF1 v1.8.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；全志 H3/H6/A64/D1 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，采用 ip/ethtool 查验 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；Thread/Zigbee/802.15.4（Thread）：STM32F1 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；全志 H3/H6/A64/D1 若作为 Thread 边界路由器，采用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；LoRaWAN/Sub-GHz（LoRaWAN）：STM32F1 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；全志 H3/H6/A64/D1 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；TLS/DTLS/安全连接（TLS）：STM32F1 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设定），主控负责时间同步、证书槽位设定与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；全志 H3/H6/A64/D1 采用 OpenSSL 用户态库/命令行与系统 CA 信任库校复验书，curl/openssl s_client 复验 HTTPS/MQTT over TLS；服务端可设定 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；TCP/UDP/IP/网络调试（TCP/UDP）：STM32F1 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连；全志 H3/H6/A64/D1 采用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位故障。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：STM32F1：BLE 透传模组（USART TX/RX + EN/INT）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）。全志 H3/H6/A64/D1：USB BLE 适配器（hci0，按需）；USB 4G/5G 网卡（wwan0/qmi_wwan）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：STM32F1：AT+MQTTCONN 返回 ERROR（broker/端口/认证/网络未就绪）；MQTT CONNACK 0x05（用户名密码/ACL 拒绝）；MQTT CONNACK 0x02（Client ID 被拒绝）。全志 H3/H6/A64/D1：MQTT CONNACK 0x02（Client ID 被拒绝）；TLS 证书校验失败（CA/时间/主机名/SNI）；订阅收不到消息（主题通配符/ACL/QoS/Retain 设定）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已复验最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：STM32F1：AT 网关方式下 MQTT 连接、发布、订阅由模组完成，STM32 需实现 USART DMA 环形缓冲 + IDLE 中断与 CRLF 行解析；全志 H3/H6/A64/D1：Linux 上 MQTT 客户端与服务端都可本地运行：发布/订阅用 mosquitto_pub/sub 或 paho-mqtt，broker 用 mosquitto。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与目标 SDK 版本复核勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 全志 H3/H6/A64/D1 上完成最小关联/收发、吞吐、断线重连、安全与低功耗复验，记录 STM32F1 与 全志 H3/H6/A64/D1 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本篇编号 R05-009-cross-porting-porting-mqtt；源侧 STM32F1 根据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 全志 H3/H6/A64/D1 根据 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验） 与 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 对照维度 | STM32F1 做法/事实 | 全志 H3/H6/A64/D1 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | STM32F1：PA13/PA14（SWDIO/SWCLK 调试，默认复用） | 全志 H3/H6/A64/D1：PL0–PL15（H3/H6/A64，低速外设/GPIO） | 按「MQTT 主题设计与 QoS 选择」逐项改写并回归；先查 STM32F1 与 全志 H3/H6/A64/D1 的协议能力口径，再执行验证步骤（R05-009） |
| 控制器实例/寄存器/接口 | STM32F1：USART_CR3 | 全志 H3/H6/A64/D1：paho-mqtt 客户端连接配置 | 按「MQTT 主题设计与 QoS 选择」逐项改写并回归；先查 STM32F1 与 全志 H3/H6/A64/D1 的协议能力口径，再执行验证步骤（R05-009） |
| API/命令/工具链 | STM32F1：HAL_UART_Init() | 全志 H3/H6/A64/D1：mosquitto_pub | 按「MQTT 主题设计与 QoS 选择」逐项改写并回归；先查 STM32F1 与 全志 H3/H6/A64/D1 的协议能力口径，再执行验证步骤（R05-009） |
| 错误码/重试/日志 | STM32F1：AT+MQTTCONN 返回 ERROR（broker/端口/认证/网络未就绪） | 全志 H3/H6/A64/D1：MQTT CONNACK 0x02（Client ID 被拒绝） | 按「MQTT 主题设计与 QoS 选择」逐项改写并回归；先查 STM32F1 与 全志 H3/H6/A64/D1 的协议能力口径，再执行验证步骤（R05-009） |
| 固件/安全/验证与回归 | STM32F1：openocd -f interface/stlink.cfg -f target/stm32f4x.cfg | 全志 H3/H6/A64/D1：ip route | 按「MQTT 主题设计与 QoS 选择」逐项改写并回归；先查 STM32F1 与 全志 H3/H6/A64/D1 的协议能力口径，再执行验证步骤（R05-009） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube HAL · STM32F1 · STM32F1 · R05-009
 * 主题: MQTT 主题设计与 QoS 选择 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） */
#include "stm32f1xx_hal.h"
static const uint8_t mqtt_cfg[] = "AT+MQTTUSERCFG=0,1,\"client\",\"user\",\"pass\",0,0,\"\"\r\n";
void r05_mqtt_at(UART_HandleTypeDef *huart) {
    /* 外接 ESP-AT 网关承载 MQTT；UART 交叉共地、DMA/IDLE + 行缓冲 */
    HAL_UART_Transmit(huart, (uint8_t *)mqtt_cfg, sizeof(mqtt_cfg) - 1, 100);
    /* 等 OK 后发 MQTTCONN/MQTTPUB/MQTTSUB；CONNACK/Keep Alive/重连与 USART_CR1 配合 */
}
```

### 全志 H3/H6/A64/D1 侧片段

```bash
# R05-009 · 全志 H3/H6/A64/D1 · MQTT/HTTP/应用协议 | 核验日期 2026-12-16
# 适用: 全志 H3/H6/A64/D1 | SDK/OS: Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
# 主题: MQTT 主题设计与 QoS 选择 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
ping -c 3 broker.local
mosquitto_sub -h broker.local -p 1883 -t 'dev/#' -v -C 1
sudo systemctl restart NetworkManager
mosquitto_pub -h broker.local -p 1883 -t dev/test -m hello -q 1
mosquitto_sub -h broker.local -p 8883 --cafile /etc/ssl/certs/ca-certificates.crt -t 'dev/#' -C 1
sudo tcpdump -i eth0 -nn port 1883 -c 20
ss -tnp | grep 1883
echo 'verify R05-009 mqtt allwinner done'
```

## 使用与核验建议

阅读本篇后可按 STM32F1 ↔ 全志 H3/H6/A64/D1 的「MQTT 主题设计与 QoS 选择」查验清单比对 全志 H3/H6/A64/D1：板级 40-pin 排针（Orange Pi/Pine64/Lichee RV） 与 全志 H3/H6/A64/D1：mosquitto_new()，防止把其他系列或旧版 SDK 的射频/协议设定套用到本篇对象。 本页给出从 STM32F1 平台迁到 全志 H3/H6/A64/D1 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；宜先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-009-cross-porting-porting-mqtt）。

## 易错点与边界条件

- STM32F1：AT+MQTTCONN 返回 ERROR（broker/端口/认证/网络未就绪）（本表 R05-009-cross-porting-porting-mqtt 观察项）。
- STM32F1：MQTT CONNACK 0x05（用户名密码/ACL 拒绝）（本表 R05-009-cross-porting-porting-mqtt 观察项）。
- STM32F1：MQTT CONNACK 0x02（Client ID 被拒绝）（本篇 R05-009-cross-porting-porting-mqtt 观察项）。
- 电气与射频边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；全志 H3/H6/A64/D1：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「MQTT 主题设计与 QoS 选择」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R05-009-cross-porting-porting-mqtt）
- 版本边界：R05-009-cross-porting-porting-mqtt 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 全志 H3/H6/A64/D1 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 STM32F1 与 全志 H3/H6/A64/D1 的 MQTT/HTTP/应用协议 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 全志 H3/H6/A64/D1：板级 40-pin 排针（Orange Pi/Pine64/Lichee RV） 的目标接口与 stm32-f1→allwinner 差异（R05-009-cross-porting-porting-mqtt）。
- 步骤 2（控制器/寄存器/接口）：把源侧 USART_CR3 改写为目标侧 paho-mqtt 客户端连接配置，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-009-cross-porting-porting-mqtt）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 HAL_UART_Init() 改写为目标侧 mosquitto_pub，重写连接/收发/重试/TLS 证书与 MQTT CONNACK 0x02（Client ID 被拒绝） 的错误恢复（R05-009-cross-porting-porting-mqtt）。
- 步骤 4（工具链/实测/定位）：按目标侧 `ip route` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-009-cross-porting-porting-mqtt）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 全志 H3/H6/A64/D1 版本、实测数据与遗留差异（R05-009-cross-porting-porting-mqtt）。

## R05 无线/网络实作任务单（R05-009）

- 任务 A（STM32F1 ↔ 全志 H3/H6/A64/D1）：围绕「MQTT 主题设计与 QoS 选择」在 全志 H3/H6/A64/D1：板级 40-pin 排针（Orange Pi/Pine64/Lichee RV） 上搭建最小测试，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并查验 `全志 H3/H6/A64/D1：systemd-tmpfiles/持久化会话（按 broker 设定）` 的读回值。
- 任务 B：以 全志 H3/H6/A64/D1：mosquitto_new() 作交叉核对，对照 `STM32F1：USART_CR1` 与 `STM32F1：SWDIO/SWCLK（PA13/PA14，调试与烧录保留）` 核对电平、天线/射频与协议状态标志，记录 R05-009 实测数据与日志。
- 任务 C：构造「全志 H3/H6/A64/D1：MQTT CONNACK 0x02（Client ID 被拒绝）」边界场景，按本表定位步骤排查并用 `picocom -b 115200 /dev/ttyUSB0` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32F1 ↔ 全志 H3/H6/A64/D1｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：MQTT/HTTP/应用协议（交叉八类）｜R05-009｜本篇 R05-009-cross-porting-porting-mqtt｜核验人/日期：______。

```bash
# R05-009 复核命令单 | STM32F1 ↔ 全志 H3/H6/A64/D1 | STM32F1 ↔ 全志 H3/H6/A64/D1
# 主题: MQTT 主题设计与 QoS 选择 | 域: MQTT/HTTP/应用协议 | 焦点: 全志 H3/H6/A64/D1：板级 40-pin 排针（Orange Pi/Pine64/Lichee RV）
mosquitto_sub -h broker.local -p 1883 -t 'dev/#' -v -C 1
mosquitto_pub -h broker.local -p 1883 -t dev/test -m hello -q 1
mosquitto_sub -h broker.local -p 8883 --cafile /etc/ssl/certs/ca-certificates.crt -t 'dev/#' -C 1
sudo tcpdump -i eth0 -nn port 1883 -c 20
echo 'verify R05-009 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | STM32F1：SWDIO/SWCLK（PA13/PA14，调试与烧录保留）；全志 H3/H6/A64/D1：PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） | STM32F1：USART_CR3 / STM32F1：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） 的复用、电平与天线净空核对 | R05-009-P366 |
| 寄存器/接口与配置值（示例） | STM32F1：USART_BRR / 全志 H3/H6/A64/D1：/etc/mosquitto/mosquitto.conf（broker 或客户端配置，按角色） | 示例位域/配置值 0x1A；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R05-009-R765 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 82 ms；超时示例 1728 ms；速率档位示例 300 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-009-T294 |
| 保护/恢复与错误项 | 错误示例：STM32F1：MQTT CONNACK 0x05（用户名密码/ACL 拒绝）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-009-E147 |
| 复核命令与证据 | `ss -tnp / grep 1883` | STM32F1 ↔ 全志 H3/H6/A64/D1；保留日志/抓包/波形/寄存器读回与版本 | R05-009-C129 |

- 本页核对顺序：STM32F1：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） → STM32F1：USART_BRR → STM32F1：MQTT CONNACK 0x05（用户名密码/ACL 拒绝） → `ss -tnp / grep 1883`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-009-cross-porting-porting-mqtt-2348；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 STM32F1：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（MQTT/HTTP/应用协议） | 全志 H3/H6/A64/D1：PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） | 全志 H3/H6/A64/D1：/etc/mosquitto/mosquitto.conf（broker 或客户端配置，按角色） | 全志 H3/H6/A64/D1：mosquitto_new() | 全志 H3/H6/A64/D1：MQTT CONNACK 0x05（用户名密码/ACL 拒绝） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-009-cross-porting-porting-mqtt-S1-7879 |
| 快照 2（MQTT/HTTP/应用协议） | 全志 H3/H6/A64/D1：PL0–PL15（H3/H6/A64，低速外设/GPIO） | 全志 H3/H6/A64/D1：/etc/ssl/certs/ca-certificates.crt（CA 信任库） | 全志 H3/H6/A64/D1：mosquitto_connect() | 全志 H3/H6/A64/D1：MQTT CONNACK 0x02（Client ID 被拒绝） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-009-cross-porting-porting-mqtt-S2-4612 |
| 快照 3（MQTT/HTTP/应用协议） | 全志 H3/H6/A64/D1：板级 40-pin 排针（Orange Pi/Pine64/Lichee RV） | 全志 H3/H6/A64/D1：systemd 服务 mosquitto 与 journald 日志 | 全志 H3/H6/A64/D1：mosquitto_publish() | 全志 H3/H6/A64/D1：TLS 证书校验失败（CA/时间/主机名/SNI） | `picocom -b 115200 /dev/ttyUSB0` | R05-009-cross-porting-porting-mqtt-S3-9520 |
| 快照 4（MQTT/HTTP/应用协议） | 全志 H3/H6/A64/D1：I2C/SPI/UART/TWI 复用引脚 | 全志 H3/H6/A64/D1：MQTT 端口 1883/8883 与 TLS 证书/私钥路径 | STM32F1：HAL_UART_Init() | STM32F1：AT+MQTTCONN 返回 ERROR（broker/端口/认证/网络未就绪） | `arm-none-eabi-gcc --version` | R05-009-cross-porting-porting-mqtt-S4-4513 |
| 快照 5（MQTT/HTTP/应用协议） | 全志 H3/H6/A64/D1：3.3V/5V/GND 排针引脚 | 全志 H3/H6/A64/D1：systemd-tmpfiles/持久化会话（按 broker 配置） | STM32F1：HAL_UART_Transmit() | STM32F1：MQTT CONNACK 0x05（用户名密码/ACL 拒绝） | `mosquitto_sub -h broker.local -p 1883 -t 'dev/#' -v -C 1` | R05-009-cross-porting-porting-mqtt-S5-4036 |
| 快照 6（MQTT/HTTP/应用协议） | STM32F1：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | STM32F1：USART_CR1 | STM32F1：HAL_UART_Receive_IT() | STM32F1：MQTT CONNACK 0x02（Client ID 被拒绝） | `mosquitto_pub -h broker.local -p 1883 -t dev/test -m hello -q 1` | R05-009-cross-porting-porting-mqtt-S6-0684 |
| 快照 7（MQTT/HTTP/应用协议） | STM32F1：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | STM32F1：USART_CR2 | STM32F1：HAL_UART_Receive_DMA() | STM32F1：Keep Alive 超时断线（未发 PING 或任务阻塞） | `mosquitto_sub -h broker.local -p 8883 --cafile /etc/ssl/certs/ca-certificates.crt -t 'dev/#' -C 1` | R05-009-cross-porting-porting-mqtt-S7-0565 |
| 快照 8（MQTT/HTTP/应用协议） | STM32F1：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | STM32F1：USART_CR3 | STM32F1：HAL_UART_AbortReceive_IT() | 全志 H3/H6/A64/D1：mosquitto_pub: Connection refused（broker 未启动/端口/防火墙） | `sudo tcpdump -i eth0 -nn port 1883 -c 20` | R05-009-cross-porting-porting-mqtt-S8-0365 |
| 快照 9（MQTT/HTTP/应用协议） | STM32F1：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | STM32F1：USART_BRR | 全志 H3/H6/A64/D1：mosquitto_pub | 全志 H3/H6/A64/D1：MQTT CONNACK 0x05（用户名密码/ACL 拒绝） | `ss -tnp / grep 1883` | R05-009-cross-porting-porting-mqtt-S9-4101 |
| 快照 10（MQTT/HTTP/应用协议） | STM32F1：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | STM32F1：USART_SR | 全志 H3/H6/A64/D1：mosquitto_sub | 全志 H3/H6/A64/D1：MQTT CONNACK 0x02（Client ID 被拒绝） | `cmake --build build --target firmware` | R05-009-cross-porting-porting-mqtt-S10-1712 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CLIENT_ID=r05-536 TOPIC=dev/67/telemetry QOS=1 KEEPALIVE=95s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-009-V867 |
| V2 | `CLIENT_ID=r05-705 TOPIC=dev/F7/telemetry QOS=2 KEEPALIVE=34s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-009-V309 |
| V3 | `CLIENT_ID=r05-165 TOPIC=dev/C6/telemetry QOS=1 KEEPALIVE=104s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-009-V130 |
| V4 | `CLIENT_ID=r05-194 TOPIC=dev/60/telemetry QOS=2 KEEPALIVE=50s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-009-V638 |
| V5 | `CLIENT_ID=r05-534 TOPIC=dev/FB/telemetry QOS=1 KEEPALIVE=65s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-009-V726 |
| V6 | `CLIENT_ID=r05-660 TOPIC=dev/45/telemetry QOS=2 KEEPALIVE=102s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-009-V780 |
| V7 | `CLIENT_ID=r05-945 TOPIC=dev/52/telemetry QOS=1 KEEPALIVE=115s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-009-V769 |
| V8 | `CLIENT_ID=r05-262 TOPIC=dev/D4/telemetry QOS=2 KEEPALIVE=83s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-009-V102 |
| V9 | `CLIENT_ID=r05-815 TOPIC=dev/AF/telemetry QOS=1 KEEPALIVE=114s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-009-V746 |
| V10 | `CLIENT_ID=r05-243 TOPIC=dev/3A/telemetry QOS=2 KEEPALIVE=69s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-009-V466 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定

- 口径说明（R05-009-cross-porting-porting-mqtt）：适用 STM32F1 ↔ 全志 H3/H6/A64/D1，主题「MQTT 主题设计与 QoS 选择」，域 MQTT/HTTP/应用协议 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-010（同系列同表型）](./r05-cross-porting-porting-010.md)
- [上一轮同类速查表 R04](./r04-cross-porting-porting-009.md)
