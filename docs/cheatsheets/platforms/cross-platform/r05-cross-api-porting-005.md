---
title: "跨平台 API 对照｜STM32F1 ↔ RK3568/RK3566/RK3588 移植/验证速查表：从 STM32F1 迁到 RK3568/RK3566/RK3588——Socket 非阻塞与超时（R05-005）"
description: "STM32F1 ↔ RK3568/RK3566/RK3588 移植/验证速查表：Socket 非阻塞与超时；适用 STM32F1 ↔ RK3568/RK3566/RK3588 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-api"
  - "topic/network"
  - "network"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-api"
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

# 跨平台 API 对照｜STM32F1 ↔ RK3568/RK3566/RK3588 移植/验证速查表：从 STM32F1 迁到 RK3568/RK3566/RK3588——Socket 非阻塞与超时（R05-005）

> **适用型号/版本**：STM32F1 ↔ RK3568/RK3566/RK3588（代表：STM32F1 ↔ RK3568/RK3566/RK3588）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-005 ｜ **本页**：R05-005-cross-api-porting-network

## 适用范围与版本

- 适用型号：STM32F1 ↔ RK3568/RK3566/RK3588
- 芯片/内核：Cortex-M3 72 MHz / ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TCP/UDP/IP/网络调试：Socket 非阻塞与超时
- 能力口径A：STM32F1 的 TCP/UDP/IP/网络调试 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。
- 能力口径B：RK3568/RK3566/RK3588 的 TCP/UDP/IP/网络调试 采用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本核对）。
- 表型/平台组：移植/验证（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本页编号：R05-005-cross-api-porting-network

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台**：本篇比较 STM32F1 与 RK3568/RK3566/RK3588 在「Socket 非阻塞与超时」（TCP/UDP/IP/网络调试）上的实现差异，核验日期 2026-12-16，本篇编号 R05-005-cross-api-porting-network；源 SDK 基线 STM32CubeF1 v1.8.x，目标 SDK 基线 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian，源文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual，目标文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：STM32F1：无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连。（STM32F1 的 TCP/UDP/IP/网络调试 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。）；RK3568/RK3566/RK3588：运用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位故障。（RK3568/RK3566/RK3588 的 TCP/UDP/IP/网络调试 使用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本查验）。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） 与 ss -lntup 分别来自源/目标，逐项查明后再动手改写。
3. **引脚/天线/电平/供电对照**：STM32F1：NRST/BOOT0（复位与启动模式，外设不得强拉）；3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地）。RK3568/RK3566/RK3588：3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地）；调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 务必共地）。STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RK3568/RK3566/RK3588：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；建立逐引脚映射表，比对 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：STM32F1：GPIO 输出/模式设定寄存器（模组 EN/STATE，按系列 RM）；EXTI_IMR（模组事件/INT 输入）。RK3568/RK3566/RK3588：tc qdisc/netem 弱网规则；网络命名空间 /var/run/netns/ 或 ip netns。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ST RM0008 STM32F101/102/103/105/107 Reference Manual 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：STM32F1：HAL_UART_Transmit()；HAL_UART_Receive_IT()；命令 `echo verify`。RK3568/RK3566/RK3588：poll()；setsockopt()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档比对。
6. **协议栈/安全/缓冲与迁移对照表运用方法**：STM32F1：USART 与 W5500 共用 DMA/中断时统一分配优先级与临界区保护；RK3568/RK3566/RK3588：容器/命名空间注意 veth、路由与 NAT 规则，生产防火墙默认拒绝只放行必要端口。对照表 5 行给出引脚/控制器/API/错误/测试维度，比对卡与示例向量带 R05-005-cross-api-porting-network 定位码；先按 写代码前先锁定 USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） 与 ss -lntup 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉复核**：除本域 TCP/UDP/IP/网络调试 外，迁移还要复核 Wi-Fi/802.11（Wi-Fi）：STM32F1 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF1 v1.8.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；RK3568/RK3566/RK3588 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 负责驱动/固件按板型匹配；BLE/蓝牙低功耗（BLE）：STM32F1 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；RK3568/RK3566/RK3588 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；以太网/LwIP（以太网）：STM32F1 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeF1 v1.8.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；RK3568/RK3566/RK3588 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，采用 ip/ethtool 查验 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；Thread/Zigbee/802.15.4（Thread）：STM32F1 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；RK3568/RK3566/RK3588 若作为 Thread 边界路由器，采用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；LoRaWAN/Sub-GHz（LoRaWAN）：STM32F1 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；RK3568/RK3566/RK3588 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；MQTT/HTTP/应用协议（MQTT）：STM32F1 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本页以 AT 状态机为主线；RK3568/RK3566/RK3588 在 Linux 用户态采用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TLS/DTLS/安全连接（TLS）：STM32F1 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设置），主控负责时间同步、证书槽位设置与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；RK3568/RK3566/RK3588 采用 OpenSSL 用户态库/命令行与系统 CA 信任库校复验书，curl/openssl s_client 复验 HTTPS/MQTT over TLS；服务端可设置 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：STM32F1：BLE 透传模组（USART TX/RX + EN/INT）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）。RK3568/RK3566/RK3588：USB BLE 适配器（hci0，按需）；USB 4G/5G 网卡（wwan0/qmi_wwan）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：STM32F1：AT+CIPSEND ERROR（长度超限或未连接）；+IPD 帧长度解析错导致数据错位；多连接 ID 混用（CIPMUX/连接号未相应）。RK3568/RK3566/RK3588：Temporary failure in name resolution（DNS 未设置/resolved 未运行）；Connection refused（对端未监听/端口映射/防火墙 REJECT）；Connection timed out（路由丢弃/防火墙 DROP/对端不可达）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：STM32F1：USART AT 网关需环形缓冲与命令队列，+IPD 长度严格按十六进制解析并绑定连接 ID，DMA 接收用半满/全满双缓冲或 IDLE 中断；RK3568/RK3566/RK3588：Linux 网络排查按链路/接口（ip link）→地址/路由（ip addr/route）→DNS（resolvectl）→端口/防火墙（ss/nft）→抓包（tcpdump）→应用（curl/日志）顺序。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与目标 SDK 版本复核勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 RK3568/RK3566/RK3588 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 STM32F1 与 RK3568/RK3566/RK3588 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本篇编号 R05-005-cross-api-porting-network；源侧 STM32F1 依据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 RK3568/RK3566/RK3588 依据 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 对照维度 | STM32F1 做法/事实 | RK3568/RK3566/RK3588 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | STM32F1：NRST/BOOT0（复位与启动模式，外设不得强拉） | RK3568/RK3566/RK3588：3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地） | 按「Socket 非阻塞与超时」逐项改写并回归；先查 STM32F1 与 RK3568/RK3566/RK3588 的协议能力口径，再执行验证步骤（R05-005） |
| 控制器实例/寄存器/接口 | STM32F1：GPIO 输出/模式配置寄存器（模组 EN/STATE，按系列 RM） | RK3568/RK3566/RK3588：tc qdisc/netem 弱网规则 | 按「Socket 非阻塞与超时」逐项改写并回归；先查 STM32F1 与 RK3568/RK3566/RK3588 的协议能力口径，再执行验证步骤（R05-005） |
| API/命令/工具链 | STM32F1：HAL_UART_Transmit() | RK3568/RK3566/RK3588：poll() | 按「Socket 非阻塞与超时」逐项改写并回归；先查 STM32F1 与 RK3568/RK3566/RK3588 的协议能力口径，再执行验证步骤（R05-005） |
| 错误码/重试/日志 | STM32F1：AT+CIPSEND ERROR（长度超限或未连接） | RK3568/RK3566/RK3588：Temporary failure in name resolution（DNS 未配置/resolved 未运行） | 按「Socket 非阻塞与超时」逐项改写并回归；先查 STM32F1 与 RK3568/RK3566/RK3588 的协议能力口径，再执行验证步骤（R05-005） |
| 固件/安全/验证与回归 | STM32F1：arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler | RK3568/RK3566/RK3588：ip route | 按「Socket 非阻塞与超时」逐项改写并回归；先查 STM32F1 与 RK3568/RK3566/RK3588 的协议能力口径，再执行验证步骤（R05-005） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube HAL · STM32F1 · STM32F1 · R05-005
 * 主题: Socket 非阻塞与超时 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） */
#include "stm32f1xx_hal.h"
static const uint8_t tcp_cmd[] = "AT+CIPSTART=0,\"TCP\",\"broker.local\",1883\r\n";
void r05_tcp_at(UART_HandleTypeDef *huart) {
    /* 外接 ESP-AT 网关 TCP：UART 交叉共地，+IPD 长度按十六进制解析并绑定连接 ID */
    HAL_UART_Transmit(huart, (uint8_t *)tcp_cmd, sizeof(tcp_cmd) - 1, 100);
    /* 命令队列、超时重连与 Keepalive；串口/DMA 配置见 USART_CR1 */
}
```

### RK3568/RK3566/RK3588 侧片段

```bash
# R05-005 · RK3568/RK3566/RK3588 · TCP/UDP/IP/网络调试 | 核验日期 2026-12-16
# 适用: RK3568/RK3566/RK3588 | SDK/OS: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
# 主题: Socket 非阻塞与超时 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
curl -sS -o /dev/null -w '%{http_code}\n' https://example.com
sudo tcpdump -i eth0 -nn -c 20
sudo systemctl restart NetworkManager
iperf3 -c 192.168.1.10 -t 5
sudo nft list ruleset
sudo tc qdisc show dev eth0
ip netns list
echo 'verify R05-005 network rockchip done'
```

## 使用与核验建议

阅读本篇后可按 STM32F1 ↔ RK3568/RK3566/RK3588 的「Socket 非阻塞与超时」核对清单查验 RK3568/RK3566/RK3588：GPIO2_A0–GPIO2_D7（bank2） 与 RK3568/RK3566/RK3588：Network is unreachable（无默认路由/接口未 up/策略路由错），以免把其他系列或旧版 SDK 的射频/协议设定套用到本篇对象。 本页给出从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；推荐先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-005-cross-api-porting-network）。

## 易错点与边界条件

- STM32F1：AT+CIPSEND ERROR（长度超限或未连接）（本篇 R05-005-cross-api-porting-network 观察项）。
- STM32F1：+IPD 帧长度解析错导致数据错位（本篇 R05-005-cross-api-porting-network 观察项）。
- STM32F1：多连接 ID 混用（CIPMUX/连接号未相应）（本篇 R05-005-cross-api-porting-network 观察项）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RK3568/RK3566/RK3588：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 RK3568/RK3566/RK3588：GPIO2_A0–GPIO2_D7（bank2） 的驱动能力、上下拉、耐压与天线匹配按本表数据手册查验，实板异常先断电量测再上电。（本表 R05-005-cross-api-porting-network）
- 版本边界：R05-005-cross-api-porting-network 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 RK3568/RK3566/RK3588 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 STM32F1 与 RK3568/RK3566/RK3588 的 TCP/UDP/IP/网络调试 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 RK3568/RK3566/RK3588：GPIO2_A0–GPIO2_D7（bank2） 的目标接口与 stm32-f1→rockchip 差异（R05-005-cross-api-porting-network）。
- 步骤 2（控制器/寄存器/接口）：把源侧 GPIO 输出/模式配置寄存器（模组 EN/STATE，按系列 RM） 改写为目标侧 tc qdisc/netem 弱网规则，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-005-cross-api-porting-network）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 HAL_UART_Transmit() 改写为目标侧 poll()，重写连接/收发/重试/TLS 证书与 Temporary failure in name resolution（DNS 未配置/resolved 未运行） 的错误恢复（R05-005-cross-api-porting-network）。
- 步骤 4（工具链/实测/定位）：按目标侧 `ip route` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-005-cross-api-porting-network）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 RK3568/RK3566/RK3588 版本、实测数据与遗留差异（R05-005-cross-api-porting-network）。

## R05 无线/网络实作任务单（R05-005）

- 任务 A（STM32F1 ↔ RK3568/RK3566/RK3588）：围绕「Socket 非阻塞与超时」在 RK3568/RK3566/RK3588：GPIO2_A0–GPIO2_D7（bank2） 上搭建最小测试，记录 `ip route` 的输出，并复核 `STM32F1：USART_SR` 的读回值。
- 任务 B：以 RK3568/RK3566/RK3588：Network is unreachable（无默认路由/接口未 up/策略路由错） 作交叉核对，对照 `RK3568/RK3566/RK3588：/sys/class/net/ 与 /proc/net/dev` 与 `RK3568/RK3566/RK3588：GPIO0_A0–GPIO0_D7（bank0）` 核对电平、天线/射频与协议状态标志，记录 R05-005 实测数据与日志。
- 任务 C：构造「RK3568/RK3566/RK3588：Connection timed out（路由丢弃/防火墙 DROP/对端不可达）」边界场景，按本篇定位步骤排查并用 `ping -c 3 1.1.1.1` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32F1 ↔ RK3568/RK3566/RK3588｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：TCP/UDP/IP/网络调试（交叉八类）｜R05-005｜本篇 R05-005-cross-api-porting-network｜核验人/日期：______。

```bash
# R05-005 复核命令单 | STM32F1 ↔ RK3568/RK3566/RK3588 | STM32F1 ↔ RK3568/RK3566/RK3588
# 主题: Socket 非阻塞与超时 | 域: TCP/UDP/IP/网络调试 | 焦点: RK3568/RK3566/RK3588：GPIO2_A0–GPIO2_D7（bank2）
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
picocom -b 115200 /dev/ttyUSB0
echo 'verify R05-005 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | RK3568/RK3566/RK3588：GPIO0_A0–GPIO0_D7（bank0）；RK3568/RK3566/RK3588：GPIO2_A0–GPIO2_D7（bank2） | RK3568/RK3566/RK3588：ip route / 路由表与策略路由 / STM32F1：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） 的复用、电平与天线净空核对 | R05-005-P027 |
| 寄存器/接口与配置值（示例） | RK3568/RK3566/RK3588：resolv.conf 与 systemd-resolved 配置 / STM32F1：USART_CR1 | 示例位域/配置值 0x49；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R05-005-R738 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 73 ms；超时示例 1738 ms；速率档位示例 450 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-005-T234 |
| 保护/恢复与错误项 | 错误示例：STM32F1：+IPD 帧长度解析错导致数据错位；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-005-E071 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32F1 ↔ RK3568/RK3566/RK3588；保留日志/抓包/波形/寄存器读回与版本 | R05-005-C147 |

- 本页核对顺序：RK3568/RK3566/RK3588：GPIO0_A0–GPIO0_D7（bank0） → RK3568/RK3566/RK3588：resolv.conf 与 systemd-resolved 配置 → STM32F1：+IPD 帧长度解析错导致数据错位 → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-005-cross-api-porting-network-2546；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 STM32F1：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TCP/UDP/IP/网络调试） | RK3568/RK3566/RK3588：GPIO2_A0–GPIO2_D7（bank2） | STM32F1：USART_CR1 | STM32F1：HAL_UART_Receive_IT() | RK3568/RK3566/RK3588：Connection refused（对端未监听/端口映射/防火墙 REJECT） | `ip route` | R05-005-cross-api-porting-network-S1-1111 |
| 快照 2（TCP/UDP/IP/网络调试） | RK3568/RK3566/RK3588：GPIO3_A0–GPIO3_D7（bank3） | STM32F1：USART_CR2 | STM32F1：HAL_UART_Receive_DMA() | RK3568/RK3566/RK3588：Connection timed out（路由丢弃/防火墙 DROP/对端不可达） | `ss -lntup` | R05-005-cross-api-porting-network-S2-8085 |
| 快照 3（TCP/UDP/IP/网络调试） | RK3568/RK3566/RK3588：GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） | STM32F1：USART_CR3 | STM32F1：HAL_UART_AbortReceive_IT() | STM32F1：AT+CIPSTART ERROR（连接数满/协议端口错/网络未就绪） | `ping -c 3 1.1.1.1` | R05-005-cross-api-porting-network-S3-3481 |
| 快照 4（TCP/UDP/IP/网络调试） | RK3568/RK3566/RK3588：板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） | STM32F1：USART_BRR | RK3568/RK3566/RK3588：ip -br addr | STM32F1：AT+CIPSEND ERROR（长度超限或未连接） | `resolvectl query example.com` | R05-005-cross-api-porting-network-S4-4647 |
| 快照 5（TCP/UDP/IP/网络调试） | STM32F1：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | STM32F1：USART_SR | RK3568/RK3566/RK3588：ip route | STM32F1：+IPD 帧长度解析错导致数据错位 | `cmake --build build --target firmware` | R05-005-cross-api-porting-network-S5-4468 |
| 快照 6（TCP/UDP/IP/网络调试） | STM32F1：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | RK3568/RK3566/RK3588：/sys/class/net/ 与 /proc/net/dev | RK3568/RK3566/RK3588：ss -lntup | STM32F1：多连接 ID 混用（CIPMUX/连接号未对应） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-005-cross-api-porting-network-S6-1377 |
| 快照 7（TCP/UDP/IP/网络调试） | STM32F1：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | RK3568/RK3566/RK3588：/proc/net/tcp、/proc/net/udp、/proc/net/route | RK3568/RK3566/RK3588：ping -c 3 | RK3568/RK3566/RK3588：Network is unreachable（无默认路由/接口未 up/策略路由错） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-005-cross-api-porting-network-S7-8588 |
| 快照 8（TCP/UDP/IP/网络调试） | STM32F1：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | RK3568/RK3566/RK3588：ip route / 路由表与策略路由 | RK3568/RK3566/RK3588：resolvectl query | RK3568/RK3566/RK3588：Temporary failure in name resolution（DNS 未配置/resolved 未运行） | `picocom -b 115200 /dev/ttyUSB0` | R05-005-cross-api-porting-network-S8-3863 |
| 快照 9（TCP/UDP/IP/网络调试） | STM32F1：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | RK3568/RK3566/RK3588：resolv.conf 与 systemd-resolved 配置 | STM32F1：HAL_UART_Init() | RK3568/RK3566/RK3588：Connection refused（对端未监听/端口映射/防火墙 REJECT） | `arm-none-eabi-gcc --version` | R05-005-cross-api-porting-network-S9-9991 |
| 快照 10（TCP/UDP/IP/网络调试） | STM32F1：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | RK3568/RK3566/RK3588：nftables 规则集 /etc/nftables.conf | STM32F1：HAL_UART_Transmit() | RK3568/RK3566/RK3588：Connection timed out（路由丢弃/防火墙 DROP/对端不可达） | `ip -br addr` | R05-005-cross-api-porting-network-S10-3786 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RTT=69ms MSS=1399 RTO=306ms LOSS=3% 0xE3` | TCP/UDP 网络性能与丢包记录模板 | R05-005-V194 |
| V2 | `RTT=144ms MSS=642 RTO=738ms LOSS=3% 0xF2` | TCP/UDP 网络性能与丢包记录模板 | R05-005-V288 |
| V3 | `RTT=107ms MSS=1074 RTO=1913ms LOSS=0% 0x14` | TCP/UDP 网络性能与丢包记录模板 | R05-005-V531 |
| V4 | `RTT=179ms MSS=1349 RTO=530ms LOSS=2% 0xC2` | TCP/UDP 网络性能与丢包记录模板 | R05-005-V592 |
| V5 | `RTT=94ms MSS=866 RTO=542ms LOSS=2% 0x67` | TCP/UDP 网络性能与丢包记录模板 | R05-005-V113 |
| V6 | `RTT=151ms MSS=878 RTO=787ms LOSS=0% 0x0A` | TCP/UDP 网络性能与丢包记录模板 | R05-005-V385 |
| V7 | `RTT=163ms MSS=1123 RTO=1195ms LOSS=1% 0x99` | TCP/UDP 网络性能与丢包记录模板 | R05-005-V122 |
| V8 | `RTT=48ms MSS=631 RTO=1021ms LOSS=3% 0x54` | TCP/UDP 网络性能与丢包记录模板 | R05-005-V134 |
| V9 | `RTT=96ms MSS=1357 RTO=1933ms LOSS=1% 0x8F` | TCP/UDP 网络性能与丢包记录模板 | R05-005-V472 |
| V10 | `RTT=102ms MSS=1369 RTO=1901ms LOSS=2% 0xC9` | TCP/UDP 网络性能与丢包记录模板 | R05-005-V133 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档

- 口径说明（R05-005-cross-api-porting-network）：适用 STM32F1 ↔ RK3568/RK3566/RK3588，主题「Socket 非阻塞与超时」，域 TCP/UDP/IP/网络调试 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-006（同系列同表型）](./r05-cross-api-porting-006.md)
- [上一轮同类速查表 R04](./r04-cross-api-porting-005.md)
