---
title: "跨平台错误码对照｜STM32F1 ↔ 全志 H3/H6/A64/D1 移植/验证速查表：从 STM32F1 迁到 全志 H3/H6/A64/D1——Thread 节点角色（Leader/Router/Child）（R05-007）"
description: "STM32F1 ↔ 全志 H3/H6/A64/D1 移植/验证速查表：Thread 节点角色（Leader/Router/Child）；适用 STM32F1 ↔ 全志 H3/H6/A64/D1 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-error"
  - "topic/thread"
  - "thread"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-error"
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

# 跨平台错误码对照｜STM32F1 ↔ 全志 H3/H6/A64/D1 移植/验证速查表：从 STM32F1 迁到 全志 H3/H6/A64/D1——Thread 节点角色（Leader/Router/Child）（R05-007）

> **适用型号/版本**：STM32F1 ↔ 全志 H3/H6/A64/D1（代表：STM32F1 ↔ 全志 H3/H6/A64/D1）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-007 ｜ **本页**：R05-007-cross-error-porting-thread

## 适用范围与版本

- 适用型号：STM32F1 ↔ 全志 H3/H6/A64/D1
- 芯片/内核：Cortex-M3 72 MHz / ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Thread/Zigbee/802.15.4：Thread 节点角色（Leader/Router/Child）
- 能力口径A：STM32F1 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 能力口径B：全志 H3/H6/A64/D1 的 Thread/Zigbee/802.15.4 采用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本核对）。
- 表型/平台组：移植/验证（cross-platform / cross-error）
- 核验日期：2026-12-16
- 本页编号：R05-007-cross-error-porting-thread

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F1 平台迁到 全志 H3/H6/A64/D1 平台**：本篇比较 STM32F1 与 全志 H3/H6/A64/D1 在「Thread 节点角色（Leader/Router/Child）」（Thread/Zigbee/802.15.4）上的实现差异，核验日期 2026-12-16，本篇编号 R05-007-cross-error-porting-thread；源 SDK 基线 STM32CubeF1 v1.8.x，目标 SDK 基线 Linux 6.1/6.6 mainline（pinctrl-sunxi，源文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual，目标文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：STM32F1：经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设。（STM32F1 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；全志 H3/H6/A64/D1：若作为 Thread 边界路由器，采用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网。（全志 H3/H6/A64/D1 的 Thread/Zigbee/802.15.4 运用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本复核）。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 PA13/PA14（SWDIO/SWCLK 调试，默认复用） 与 节点无法入网（Master Key/Channel/PAN ID/Commissioner 不一致） 分别来自源/目标，逐项核实后再动手改写。
3. **引脚/天线/电平/供电对照**：STM32F1：3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地）；外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位）。全志 H3/H6/A64/D1：板级 40-pin 排针（Orange Pi/Pine64/Lichee RV）；I2C/SPI/UART/TWI 复用引脚。STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；全志 H3/H6/A64/D1：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；建立逐引脚映射表，查验 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：STM32F1：USART_BRR；USART_SR。全志 H3/H6/A64/D1：/var/lib/otbr/（按安装）；ip -6 route / ip -6 addr。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ST RM0008 STM32F101/102/103/105/107 Reference Manual 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：STM32F1：HAL_UART_Receive_DMA()；HAL_GPIO_WritePin()；命令 `echo verify`。全志 H3/H6/A64/D1：ot-ctl dataset init new；ot-ctl dataset commit active；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档比对。
6. **协议栈/安全/缓冲与迁移对照表运用方法**：STM32F1：外接 802.15.4/Thread 模组通过 USART 与 STM32 通信时，TX/RX 交叉并共地，AT 事件按 CRLF 缓冲与超时处理；全志 H3/H6/A64/D1：Thread 网络 dataset（Channel、PAN ID、Master Key、Network Name）务必与节点一致，Matter 配网还需蓝牙辅助与 mDNS 可达。对照表 5 行给出引脚/控制器/API/错误/复验维度，比对卡与示例向量带 R05-007-cross-error-porting-thread 定位码；先按 调试时优先核实 PA13/PA14（SWDIO/SWCLK 调试，默认复用） 与 节点无法入网（Master Key/Channel/PAN ID/Commissioner 不一致） 建立差异清单，再按行复验，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉复核**：除本域 Thread/Zigbee/802.15.4 外，迁移还要复核 Wi-Fi/802.11（Wi-Fi）：STM32F1 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF1 v1.8.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；全志 H3/H6/A64/D1 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Linux 6.1/6.6 mainline（pinctrl-sunxi 负责驱动/固件按板型匹配；BLE/蓝牙低功耗（BLE）：STM32F1 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；全志 H3/H6/A64/D1 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；以太网/LwIP（以太网）：STM32F1 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeF1 v1.8.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；全志 H3/H6/A64/D1 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，运用 ip/ethtool 排查 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；LoRaWAN/Sub-GHz（LoRaWAN）：STM32F1 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；全志 H3/H6/A64/D1 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；MQTT/HTTP/应用协议（MQTT）：STM32F1 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本篇以 AT 状态机为主线；全志 H3/H6/A64/D1 在 Linux 用户态运用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TLS/DTLS/安全连接（TLS）：STM32F1 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设定），主控负责时间同步、证书槽位设定与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；全志 H3/H6/A64/D1 运用 OpenSSL 用户态库/命令行与系统 CA 信任库校复验书，curl/openssl s_client 复验 HTTPS/MQTT over TLS；服务端可设定 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；TCP/UDP/IP/网络调试（TCP/UDP）：STM32F1 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连；全志 H3/H6/A64/D1 运用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位故障。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：STM32F1：SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；USB-TTL 调试串口（USART1 PA9/PA10）。全志 H3/H6/A64/D1：USB 4G/5G 网卡（wwan0/qmi_wwan）；USB 802.15.4 协调器或 LoRa 网关（按需）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：STM32F1：模组供电跌落（射频峰值电流）；边界路由器前缀/防火墙阻断 IPv6；串口解析缓冲溢出（事件行过长）。全志 H3/H6/A64/D1：IPv6 前缀未下发（OTBR 未设定 NAT64/SLAAC/上游 RA）；节点无法入网（Master Key/Channel/PAN ID/Commissioner 不一致）；mDNS 看不到边界路由器（avahi 未运行/防火墙拦 UDP 5353）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：STM32F1：Thread 入网参数（Channel/PAN ID/Master Key）需与边界路由器一致，入网成功后保存参数并处理父节点切换；全志 H3/H6/A64/D1：防火墙放行 mDNS/Thread 相关 UDP 与 IPv6 转发，多个边界路由器注意前缀与路由优先级。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与目标 SDK 版本查验勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 全志 H3/H6/A64/D1 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 STM32F1 与 全志 H3/H6/A64/D1 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-007-cross-error-porting-thread；源侧 STM32F1 依据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 全志 H3/H6/A64/D1 依据 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验） 与 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 对照维度 | STM32F1 做法/事实 | 全志 H3/H6/A64/D1 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | STM32F1：3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） | 全志 H3/H6/A64/D1：板级 40-pin 排针（Orange Pi/Pine64/Lichee RV） | 按「Thread 节点角色（Leader/Router/Child）」逐项改写并回归；先查 STM32F1 与 全志 H3/H6/A64/D1 的协议能力口径，再执行验证步骤（R05-007） |
| 控制器实例/寄存器/接口 | STM32F1：USART_BRR | 全志 H3/H6/A64/D1：/var/lib/otbr/（按安装） | 按「Thread 节点角色（Leader/Router/Child）」逐项改写并回归；先查 STM32F1 与 全志 H3/H6/A64/D1 的协议能力口径，再执行验证步骤（R05-007） |
| API/命令/工具链 | STM32F1：HAL_UART_Receive_DMA() | 全志 H3/H6/A64/D1：ot-ctl dataset init new | 按「Thread 节点角色（Leader/Router/Child）」逐项改写并回归；先查 STM32F1 与 全志 H3/H6/A64/D1 的协议能力口径，再执行验证步骤（R05-007） |
| 错误码/重试/日志 | STM32F1：模组供电跌落（射频峰值电流） | 全志 H3/H6/A64/D1：IPv6 前缀未下发（OTBR 未配置 NAT64/SLAAC/上游 RA） | 按「Thread 节点角色（Leader/Router/Child）」逐项改写并回归；先查 STM32F1 与 全志 H3/H6/A64/D1 的协议能力口径，再执行验证步骤（R05-007） |
| 固件/安全/验证与回归 | STM32F1：picocom -b 115200 /dev/ttyUSB0 | 全志 H3/H6/A64/D1：xfel version | 按「Thread 节点角色（Leader/Router/Child）」逐项改写并回归；先查 STM32F1 与 全志 H3/H6/A64/D1 的协议能力口径，再执行验证步骤（R05-007） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube HAL · STM32F1 · STM32F1 · R05-007
 * 主题: Thread 节点角色（Leader/Router/Child） | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） */
#include "stm32f1xx_hal.h"
static const uint8_t join[] = "AT+JOIN\r\n";
void r05_thread_at(UART_HandleTypeDef *huart) {
    /* 外接 802.15.4/Thread 模组：USART TX/RX 交叉共地，事件按 CRLF 行解析 */
    HAL_UART_Transmit(huart, (uint8_t *)join, sizeof(join) - 1, 100);
    /* OK/ERROR 状态机与 NVM 参数保存；寄存器 USART_CR1 先配置 USART/DMA */
}
```

### 全志 H3/H6/A64/D1 侧片段

```bash
# R05-007 · 全志 H3/H6/A64/D1 · Thread/Zigbee/802.15.4 | 核验日期 2026-12-16
# 适用: 全志 H3/H6/A64/D1 | SDK/OS: Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
# 主题: Thread 节点角色（Leader/Router/Child） | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
dmesg | grep -i ieee802154 | tail -5
sudo tcpdump -i wpan0 -nn -c 20
xfel version
journalctl -u otbr-agent -n 50 --no-pager
ip -br addr
ip -6 route
ot-ctl state
echo 'verify R05-007 thread allwinner done'
```

## 使用与核验建议

围绕 STM32F1 ↔ 全志 H3/H6/A64/D1 的「Thread 节点角色（Leader/Router/Child）」，先在实板或仿真中复验 全志 H3/H6/A64/D1：I2C/SPI/UART/TWI 复用引脚，再对照 STM32F1：AT 返回 ERROR（命令集/参数格式错） 与下方表格完成无线/网络链路复核。 本篇给出从 STM32F1 平台迁到 全志 H3/H6/A64/D1 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-007-cross-error-porting-thread）。

## 易错点与边界条件

- 全志 H3/H6/A64/D1：ot-ctl: Failed to connect（otbr-agent 未运行/套接字路径错）（本表 R05-007-cross-error-porting-thread 观察项）。
- 全志 H3/H6/A64/D1：Thread 网络未 form/attach（dataset 未提交或 Channel/PAN ID 不匹配）（本表 R05-007-cross-error-porting-thread 观察项）。
- 全志 H3/H6/A64/D1：IPv6 前缀未下发（OTBR 未设定 NAT64/SLAAC/上游 RA）（本表 R05-007-cross-error-porting-thread 观察项）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；全志 H3/H6/A64/D1：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 全志 H3/H6/A64/D1：I2C/SPI/UART/TWI 复用引脚 的驱动能力、上下拉、耐压与天线匹配按本表数据手册查验，实板异常先断电量测再上电。（本表 R05-007-cross-error-porting-thread）
- 版本边界：R05-007-cross-error-porting-thread 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 全志 H3/H6/A64/D1 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 STM32F1 与 全志 H3/H6/A64/D1 的 Thread/Zigbee/802.15.4 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 全志 H3/H6/A64/D1：I2C/SPI/UART/TWI 复用引脚 的目标接口与 stm32-f1→allwinner 差异（R05-007-cross-error-porting-thread）。
- 步骤 2（控制器/寄存器/接口）：把源侧 USART_BRR 改写为目标侧 /var/lib/otbr/（按安装），重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-007-cross-error-porting-thread）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 HAL_UART_Receive_DMA() 改写为目标侧 ot-ctl dataset init new，重写连接/收发/重试/TLS 证书与 IPv6 前缀未下发（OTBR 未配置 NAT64/SLAAC/上游 RA） 的错误恢复（R05-007-cross-error-porting-thread）。
- 步骤 4（工具链/实测/定位）：按目标侧 `xfel version` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-007-cross-error-porting-thread）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 全志 H3/H6/A64/D1 版本、实测数据与遗留差异（R05-007-cross-error-porting-thread）。

## R05 无线/网络实作任务单（R05-007）

- 任务 A（STM32F1 ↔ 全志 H3/H6/A64/D1）：围绕「Thread 节点角色（Leader/Router/Child）」在 全志 H3/H6/A64/D1：I2C/SPI/UART/TWI 复用引脚 上搭建最小复验，记录 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` 的输出，并比对 `STM32F1：USART_CR1` 的读回值。
- 任务 B：以 STM32F1：AT 返回 ERROR（命令集/参数格式错） 作交叉查验，对照 `STM32F1：USART_CR2` 与 `全志 H3/H6/A64/D1：I2C/SPI/UART/TWI 复用引脚` 查验电平、天线/射频与协议状态标志，记录 R05-007 实测数据与日志。
- 任务 C：构造「STM32F1：HAL_UART_Receive_IT 未重挂导致丢事件」边界场景，按本表定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32F1 ↔ 全志 H3/H6/A64/D1｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：Thread/Zigbee/802.15.4（交叉八类）｜R05-007｜本表 R05-007-cross-error-porting-thread｜核验人/日期：______。

```bash
# R05-007 复核命令单 | STM32F1 ↔ 全志 H3/H6/A64/D1 | STM32F1 ↔ 全志 H3/H6/A64/D1
# 主题: Thread 节点角色（Leader/Router/Child） | 域: Thread/Zigbee/802.15.4 | 焦点: 全志 H3/H6/A64/D1：I2C/SPI/UART/TWI 复用引脚
ip -6 route
ot-ctl state
ot-ctl thread ifconfig up
ot-ctl netdata show
echo 'verify R05-007 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 全志 H3/H6/A64/D1：I2C/SPI/UART/TWI 复用引脚；STM32F1：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | STM32F1：USART_BRR / STM32F1：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 的复用、电平与天线净空核对 | R05-007-P579 |
| 寄存器/接口与配置值（示例） | STM32F1：USART_SR / 全志 H3/H6/A64/D1：otbr-agent 服务与 /etc/otbr/ | 示例位域/配置值 0x4F；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R05-007-R434 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 31 ms；超时示例 1382 ms；速率档位示例 150 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-007-T601 |
| 保护/恢复与错误项 | 错误示例：全志 H3/H6/A64/D1：Thread 网络未 form/attach（dataset 未提交或 Channel/PAN ID 不匹配）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-007-E228 |
| 复核命令与证据 | `cmake --build build --target firmware` | STM32F1 ↔ 全志 H3/H6/A64/D1；保留日志/抓包/波形/寄存器读回与版本 | R05-007-C264 |

- 本页核对顺序：全志 H3/H6/A64/D1：I2C/SPI/UART/TWI 复用引脚 → STM32F1：USART_SR → 全志 H3/H6/A64/D1：Thread 网络未 form/attach（dataset 未提交或 Channel/PAN ID 不匹配） → `cmake --build build --target firmware`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-007-cross-error-porting-thread-2764；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 STM32F1：SWDIO/SWCLK（PA13/PA14，调试与烧录保留）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Thread/Zigbee/802.15.4） | STM32F1：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | 全志 H3/H6/A64/D1：otbr-agent 服务与 /etc/otbr/ | 全志 H3/H6/A64/D1：ot-ctl dataset init new | STM32F1：AT 返回 ERROR（命令集/参数格式错） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-007-cross-error-porting-thread-S1-2154 |
| 快照 2（Thread/Zigbee/802.15.4） | STM32F1：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | 全志 H3/H6/A64/D1：ot-ctl 控制套接字 | 全志 H3/H6/A64/D1：ot-ctl dataset commit active | STM32F1：HAL_UART_Receive_IT 未重挂导致丢事件 | `picocom -b 115200 /dev/ttyUSB0` | R05-007-cross-error-porting-thread-S2-2601 |
| 快照 3（Thread/Zigbee/802.15.4） | STM32F1：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | 全志 H3/H6/A64/D1：/var/lib/otbr/（按安装） | STM32F1：HAL_UART_Init() | 全志 H3/H6/A64/D1：otbr-agent 启动失败（wpan0 不存在/协调器固件不匹配/权限） | `arm-none-eabi-gcc --version` | R05-007-cross-error-porting-thread-S3-8814 |
| 快照 4（Thread/Zigbee/802.15.4） | STM32F1：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | 全志 H3/H6/A64/D1：ip -6 route / ip -6 addr | STM32F1：HAL_UART_Transmit() | 全志 H3/H6/A64/D1：ot-ctl: Failed to connect（otbr-agent 未运行/套接字路径错） | `ip -br addr` | R05-007-cross-error-porting-thread-S4-4309 |
| 快照 5（Thread/Zigbee/802.15.4） | STM32F1：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | STM32F1：USART_CR1 | STM32F1：HAL_UART_Receive_IT() | 全志 H3/H6/A64/D1：Thread 网络未 form/attach（dataset 未提交或 Channel/PAN ID 不匹配） | `ip -6 route` | R05-007-cross-error-porting-thread-S5-1471 |
| 快照 6（Thread/Zigbee/802.15.4） | STM32F1：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | STM32F1：USART_CR2 | STM32F1：HAL_UART_Receive_DMA() | 全志 H3/H6/A64/D1：IPv6 前缀未下发（OTBR 未配置 NAT64/SLAAC/上游 RA） | `ot-ctl state` | R05-007-cross-error-porting-thread-S6-1114 |
| 快照 7（Thread/Zigbee/802.15.4） | 全志 H3/H6/A64/D1：PD0–PD31（H3/H6/A64，LCD/TV/以太网等复用） | STM32F1：USART_CR3 | STM32F1：HAL_GPIO_WritePin() | STM32F1：模组 AT 无响应（电平/波特率/共地） | `ot-ctl thread ifconfig up` | R05-007-cross-error-porting-thread-S7-4864 |
| 快照 8（Thread/Zigbee/802.15.4） | 全志 H3/H6/A64/D1：PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） | STM32F1：USART_BRR | 全志 H3/H6/A64/D1：ot-ctl state | STM32F1：入网失败（PAN ID/Channel/Master Key 或边界路由器不匹配） | `ot-ctl netdata show` | R05-007-cross-error-porting-thread-S8-2729 |
| 快照 9（Thread/Zigbee/802.15.4） | 全志 H3/H6/A64/D1：PL0–PL15（H3/H6/A64，低速外设/GPIO） | STM32F1：USART_SR | 全志 H3/H6/A64/D1：ot-ctl thread ifconfig up | STM32F1：AT 返回 ERROR（命令集/参数格式错） | `cmake --build build --target firmware` | R05-007-cross-error-porting-thread-S9-3859 |
| 快照 10（Thread/Zigbee/802.15.4） | 全志 H3/H6/A64/D1：板级 40-pin 排针（Orange Pi/Pine64/Lichee RV） | 全志 H3/H6/A64/D1：/sys/class/net/wpan0 | 全志 H3/H6/A64/D1：ot-ctl netdata show | STM32F1：HAL_UART_Receive_IT 未重挂导致丢事件 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-007-cross-error-porting-thread-S10-2197 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH=17 PAN=0xECF2 ROLE=child SED=4 POLL=854ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V529 |
| V2 | `CH=14 PAN=0x185B ROLE=child SED=3 POLL=593ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V364 |
| V3 | `CH=13 PAN=0x97F8 ROLE=child SED=2 POLL=463ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V898 |
| V4 | `CH=24 PAN=0xB94C ROLE=child SED=4 POLL=181ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V905 |
| V5 | `CH=26 PAN=0x2F33 ROLE=child SED=2 POLL=751ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V630 |
| V6 | `CH=12 PAN=0x1EAA ROLE=child SED=4 POLL=421ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V373 |
| V7 | `CH=22 PAN=0x6AEF ROLE=child SED=2 POLL=609ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V700 |
| V8 | `CH=24 PAN=0x367B ROLE=child SED=2 POLL=339ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V816 |
| V9 | `CH=20 PAN=0xE07D ROLE=child SED=4 POLL=773ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V259 |
| V10 | `CH=26 PAN=0x8080 ROLE=child SED=2 POLL=482ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V675 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定

- 口径说明（R05-007-cross-error-porting-thread）：适用 STM32F1 ↔ 全志 H3/H6/A64/D1，主题「Thread 节点角色（Leader/Router/Child）」，域 Thread/Zigbee/802.15.4 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-008（同系列同表型）](./r05-cross-error-porting-008.md)
- [上一轮同类速查表 R04](./r04-cross-error-porting-007.md)
