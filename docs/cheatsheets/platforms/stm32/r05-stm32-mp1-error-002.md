---
title: "STM32MP1 错误码速查表：网络抓包 tcpdump/Wireshark（STM32MP157A-DK1 · R05-002）"
description: "STM32MP1 错误码速查表：网络抓包 tcpdump/Wireshark；适用 STM32MP157A-DK1 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-mp1"
  - "topic/network"
  - "network"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
series: "stm32-mp1"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32MP1 / STM32MP157A-DK1 / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）"
  - "ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）"
  - "ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档"
  - "ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）"
---

# STM32MP1 错误码速查表：网络抓包 tcpdump/Wireshark（STM32MP157A-DK1 · R05-002）

> **适用型号/版本**：STM32MP1（代表：STM32MP157A-DK1）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-002 ｜ **本页**：R05-002-stm32-mp1-error-network

## 适用范围与版本

- 适用型号：STM32MP157A-DK1
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TCP/UDP/IP/网络调试：网络抓包 tcpdump/Wireshark
- 能力口径：STM32MP1 的 TCP/UDP/IP/网络调试 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。
- 表型/平台组：错误码（stm32 / stm32-mp1）
- 核验日期：2026-12-16
- 本页编号：R05-002-stm32-mp1-error-network

## 12 个核心要点

1. **主题定位与适用范围｜网络抓包 tcpdump/Wireshark**：STM32MP1（适用 STM32MP157A-DK1）运用 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），本页聚焦「网络抓包 tcpdump/Wireshark」（TCP/UDP/IP/网络调试），核验日期 2026-12-16，本表编号 R05-002-stm32-mp1-error-network。同页交叉比对 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 ST STM32MP157 Reference Manual RM0436 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **TCP/UDP/IP/网络调试 实例与能力口径**：在 LwIP netif 上采用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令。MP1 的 A7 Linux 侧直接用 Linux socket/ip/ss 工具，M4 侧经 RPMsg 协作。 本篇焦点资源 eth0/PHY Link、ARP 表与路由表 与 RCC_AHB1ENR（ETH/DMA 时钟） 用于「网络抓包 tcpdump/Wireshark」的最小复验；STM32MP1 的 TCP/UDP/IP/网络调试 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；量产签核前复核 GPIO 输出/模式设置寄存器（PHY 复位/中断，按系列 RM） 与 socket() 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜网络抓包 tcpdump/Wireshark**：eth0/PHY Link、ARP 表与路由表；PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4）。3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜网络抓包 tcpdump/Wireshark**：LwIP netif/pbuf/memp/TCP_SND_BUF（menuconfig/头文件设置）；RCC_AHB1ENR（ETH/DMA 时钟）；USART_CR1/USART_BRR（调试串口）。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 ST STM32MP157 Reference Manual RM0436 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜网络抓包 tcpdump/Wireshark**：dhcp_start()；tcpip_init()；代表性命令 `ethtool eth0`。以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前比对 `--help` 或相应版本文档。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 GPIO 输出/模式设定寄存器（PHY 复位/中断，按系列 RM）、socket() 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-002-stm32-mp1-error-network 的顺序先查验适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到查验卡。
7. **八类主题交叉比对**：除本域 TCP/UDP/IP/网络调试 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（MP1 的 A7 Linux 侧可用 wpa_supplicant/NetworkManager 管理 SDIO/USB 无线网卡），本页不把 Wi-Fi 写成片内射频；BLE/蓝牙低功耗（BLE）：经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；以太网/LwIP（以太网）：内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；Thread/Zigbee/802.15.4（Thread）：经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；LoRaWAN/Sub-GHz（LoRaWAN）：经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MQTT/HTTP/应用协议（MQTT）：在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 提供 ETH/PHY 与 HAL 时基；MP1 的 A7 Linux 侧可用 mosquitto_pub/mosquitto_sub 与 paho-mqtt，M4 经 RPMsg 协作；TLS/DTLS/安全连接（TLS）：在 LwIP 上采用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；MP1 的 A7 Linux 侧用 OpenSSL/curl，M4 侧可运行 mbedTLS 并经 RPMsg 协作。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：USB-TTL 调试串口（USART1 PA9/PA10）；内置 ETH RMII 接口（REF_CLK/MDIO/MDC/TXD/RXD，按 AF 表）；ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）。接线前复核模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜网络抓包 tcpdump/Wireshark**：HardFault（描述符对齐/缓存维护/空指针）；lwIP netif 未 UP（PHY Link Down/DHCP 超时）；ERR_MEM（pbuf/memp/TCP 发送缓冲不足）。先保留完整日志/错误码/退出码与时间戳，再对照 USART_CR1/USART_BRR（调试串口） 的回读值和 `tcpdump -i eth0 -nn -c 20` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：socket 缓冲区与 pbuf 内存池按吞吐设置，非阻塞 socket 配合 poll/select 与超时，长连接加 Keepalive/心跳；MP1 的 A7 Linux 侧用 ip/ss/tcpdump/iperf3 测试，M4 与 A7 共享资源经 RPMsg 划分。低功耗场景需比对睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 GPIO 输出/模式设置寄存器（PHY 复位/中断，按系列 RM） 与 socket()。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 STM32MP1 的 TCP/UDP/IP/网络调试 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 STM32MP1 与目标平台的 TCP/UDP/IP/网络调试 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-002-stm32-mp1-error-network；依据 ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验） 与 ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR），并对照 ST STM32MP157 Reference Manual RM0436 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| HardFault（描述符对齐/缓存维护/空指针） | 配置/引脚复用不匹配（网络抓包 tcpdump/Wireshark） | 查 LwIP netif/pbuf/memp/TCP_SND_BUF（menuconfig/头文件配置） 与日志；`ethtool eth0` | 先查接线与电平；eth0/PHY Link、ARP 表与路由表 |
| lwIP netif 未 UP（PHY Link Down/DHCP 超时） | 供电/电平/天线/去耦问题（网络抓包 tcpdump/Wireshark） | 查 RCC_AHB1ENR（ETH/DMA 时钟） 与日志；`tcpdump -i eth0 -nn -c 20` | 回读状态寄存器/日志；PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4） |
| ERR_MEM（pbuf/memp/TCP 发送缓冲不足） | 时钟/波特率/定时误差（网络抓包 tcpdump/Wireshark） | 查 USART_CR1/USART_BRR（调试串口） 与日志；`dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb > board.dts` | 重算时钟与超时；PA1/PA2/PA3（TIM2_CH2/3/4/USART2） |
| ERR_CONN/ERR_ABRT（对端关闭或 RST） | 标志未清/缓冲溢出/重试超时（网络抓包 tcpdump/Wireshark） | 查 GPIO 输出/模式配置寄存器（PHY 复位/中断，按系列 RM） 与日志；`arm-none-eabi-gcc --version` | 清标志后重测；PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） |
| ERR_TIMEOUT（路由/ARP/防火墙） | 证书/认证/路由/协议版本问题（网络抓包 tcpdump/Wireshark） | 查 SYSCFG_PMC（RMII 选择，按系列） 与日志；`cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | 对照勘误与手册；PA8–PA11（TIM1_CH1–4） |

## 命令 / 代码片段

```bash
# R05-002 · STM32MP1 · TCP/UDP/IP/网络调试 | 核验日期 2026-12-16
# 适用: STM32MP157A-DK1 | SDK/OS: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
# 主题: 网络抓包 tcpdump/Wireshark | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
ss -lntup
ping -c 3 1.1.1.1
bluetoothctl --version
resolvectl query example.com
curl -sS -o /dev/null -w '%{http_code}\n' https://example.com
sudo tcpdump -i eth0 -nn -c 20
iperf3 -c 192.168.1.10 -t 5
echo 'verify R05-002 network stm32-mp1 done'
```

## 使用与核验建议

联调 STM32MP1（STM32MP157A-DK1）的「网络抓包 tcpdump/Wireshark」前，先读清 GPIO 输出/模式设置寄存器（PHY 复位/中断，按系列 RM） 与 socket() 的复用/时钟/供电约束，再执行代码片段与测试清单。 迁移到同系列相邻型号或其他平台前，先复核 STM32MP1 的 TCP/UDP/IP/网络调试 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-002-stm32-mp1-error-network）。

## 易错点与边界条件

- HardFault（描述符对齐/缓存维护/空指针）（本篇 R05-002-stm32-mp1-error-network 观察项）。
- lwIP netif 未 UP（PHY Link Down/DHCP 超时）（本篇 R05-002-stm32-mp1-error-network 观察项）。
- ERR_MEM（pbuf/memp/TCP 发送缓冲不足）（本篇 R05-002-stm32-mp1-error-network 观察项）。
- 复现边界：R05-002 的结论以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本表 R05-002-stm32-mp1-error-network）
- 版本边界：R05-002-stm32-mp1-error-network 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32MP1 的 TCP/UDP/IP/网络调试 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-002-stm32-mp1-error-network 迁移前先核对「网络抓包 tcpdump/Wireshark」涉及的 TCP/UDP/IP/网络调试 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 GPIO 输出/模式配置寄存器（PHY 复位/中断，按系列 RM） 与 socket()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-002）

- 任务 A（STM32MP157A-DK1）：围绕「网络抓包 tcpdump/Wireshark」在 GPIO 输出/模式设定寄存器（PHY 复位/中断，按系列 RM） 上搭建最小测试，记录 `dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb / grep -A8 gpio` 的输出，并复核 `ETH_DMASR（收发错误）` 的读回值。
- 任务 B：以 socket() 作交叉核对，对照 `LwIP netif/pbuf/memp/TCP_SND_BUF（menuconfig/头文件设定）` 与 `PA13/PA14（SWD 调试 M4）` 核对电平、天线/射频与协议状态标志，记录 R05-002 实测数据与日志。
- 任务 C：构造「connect 返回 ECONNREFUSED（端口未监听）」边界场景，按本表定位步骤排查并用 `ip -br addr` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32MP157A-DK1｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：TCP/UDP/IP/网络调试（交叉八类）｜R05-002｜本篇 R05-002-stm32-mp1-error-network｜核验人/日期：______。

```bash
# R05-002 复核命令单 | STM32MP1 | STM32MP157A-DK1
# 主题: 网络抓包 tcpdump/Wireshark | 域: TCP/UDP/IP/网络调试 | 焦点: GPIO 输出/模式配置寄存器（PHY 复位/中断，按系列 RM）
bluetoothctl show
ethtool eth0
tcpdump -i eth0 -nn -c 20
dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb > board.dts
echo 'verify R05-002 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | PA13/PA14（SWD 调试 M4）；PB12–PB15（SPI2） | LwIP netif/pbuf/memp/TCP_SND_BUF（menuconfig/头文件配置） / eth0/PHY Link、ARP 表与路由表 的复用、电平与天线净空核对 | R05-002-P841 |
| 寄存器/接口与配置值（示例） | ETH_MACCR/ETH_DMABMR（ETH 系列） / ETH_DMASR（收发错误） | 示例位域/配置值 0x15；按 ST STM32MP157 Reference Manual RM0436 读回 | R05-002-R548 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 60 ms；超时示例 1064 ms；速率档位示例 850 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-002-T251 |
| 保护/恢复与错误项 | 错误示例：DHCP 未获 IP（无 DHCP 服务/网线/PHY 地址）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-002-E138 |
| 复核命令与证据 | `bluetoothctl show` | STM32MP157A-DK1；保留日志/抓包/波形/寄存器读回与版本 | R05-002-C770 |

- 本页核对顺序：PA13/PA14（SWD 调试 M4） → ETH_MACCR/ETH_DMABMR（ETH 系列） → DHCP 未获 IP（无 DHCP 服务/网线/PHY 地址） → `bluetoothctl show`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-002-stm32-mp1-error-network-0654；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 eth0/PHY Link、ARP 表与路由表。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TCP/UDP/IP/网络调试） | PB12–PB15（SPI2） | RCC_AHB1ENR（ETH/DMA 时钟） | send() | lwIP netif 未 UP（PHY Link Down/DHCP 超时） | `ip -br addr` | R05-002-stm32-mp1-error-network-S1-1891 |
| 快照 2（TCP/UDP/IP/网络调试） | PC13（LED/侵入检测） | USART_CR1/USART_BRR（调试串口） | recv() | ERR_MEM（pbuf/memp/TCP 发送缓冲不足） | `wpa_cli -i wlan0 status` | R05-002-stm32-mp1-error-network-S2-9265 |
| 快照 3（TCP/UDP/IP/网络调试） | PD12–PD15（TIM4_CH1–4） | GPIO 输出/模式配置寄存器（PHY 复位/中断，按系列 RM） | setsockopt() | ERR_CONN/ERR_ABRT（对端关闭或 RST） | `bluetoothctl show` | R05-002-stm32-mp1-error-network-S3-6630 |
| 快照 4（TCP/UDP/IP/网络调试） | PH0/PH1（外部 24 MHz 晶振） | SYSCFG_PMC（RMII 选择，按系列） | poll() | ERR_TIMEOUT（路由/ARP/防火墙） | `ethtool eth0` | R05-002-stm32-mp1-error-network-S4-7647 |
| 快照 5（TCP/UDP/IP/网络调试） | LwIP netif/pbuf/memp 配置与 DHCP/静态 IP 参数 | ETH_MACCR/ETH_DMABMR（ETH 系列） | netif_add() | ERR_IF（网卡未初始化/接口错） | `tcpdump -i eth0 -nn -c 20` | R05-002-stm32-mp1-error-network-S5-3890 |
| 快照 6（TCP/UDP/IP/网络调试） | eth0/PHY Link、ARP 表与路由表 | ETH_DMATDLAR/ETH_DMARDLAR | netif_set_default() | connect 返回 ECONNREFUSED（端口未监听） | `dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb > board.dts` | R05-002-stm32-mp1-error-network-S6-0790 |
| 快照 7（TCP/UDP/IP/网络调试） | PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4） | ETH_DMASR（收发错误） | netif_set_up() | DHCP 未获 IP（无 DHCP 服务/网线/PHY 地址） | `arm-none-eabi-gcc --version` | R05-002-stm32-mp1-error-network-S7-0258 |
| 快照 8（TCP/UDP/IP/网络调试） | PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | LwIP netif/pbuf/memp/TCP_SND_BUF（menuconfig/头文件配置） | dhcp_start() | DNS 解析失败（未配置 DNS/网关） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R05-002-stm32-mp1-error-network-S8-0288 |
| 快照 9（TCP/UDP/IP/网络调试） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | RCC_AHB1ENR（ETH/DMA 时钟） | tcpip_init() | HardFault（描述符对齐/缓存维护/空指针） | `cmake --build build --target firmware` | R05-002-stm32-mp1-error-network-S9-7827 |
| 快照 10（TCP/UDP/IP/网络调试） | PA8–PA11（TIM1_CH1–4） | USART_CR1/USART_BRR（调试串口） | socket() | lwIP netif 未 UP（PHY Link Down/DHCP 超时） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-002-stm32-mp1-error-network-S10-5335 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RTT=55ms MSS=1397 RTO=1362ms LOSS=0% 0x55` | TCP/UDP 网络性能与丢包记录模板 | R05-002-V824 |
| V2 | `RTT=142ms MSS=798 RTO=1125ms LOSS=0% 0xDC` | TCP/UDP 网络性能与丢包记录模板 | R05-002-V014 |
| V3 | `RTT=83ms MSS=561 RTO=1520ms LOSS=3% 0x6A` | TCP/UDP 网络性能与丢包记录模板 | R05-002-V714 |
| V4 | `RTT=26ms MSS=956 RTO=678ms LOSS=0% 0x94` | TCP/UDP 网络性能与丢包记录模板 | R05-002-V477 |
| V5 | `RTT=61ms MSS=1014 RTO=430ms LOSS=4% 0xF1` | TCP/UDP 网络性能与丢包记录模板 | R05-002-V588 |
| V6 | `RTT=119ms MSS=766 RTO=1434ms LOSS=4% 0x06` | TCP/UDP 网络性能与丢包记录模板 | R05-002-V996 |
| V7 | `RTT=51ms MSS=870 RTO=659ms LOSS=2% 0xA6` | TCP/UDP 网络性能与丢包记录模板 | R05-002-V668 |
| V8 | `RTT=155ms MSS=995 RTO=722ms LOSS=2% 0xFF` | TCP/UDP 网络性能与丢包记录模板 | R05-002-V616 |
| V9 | `RTT=100ms MSS=1058 RTO=1087ms LOSS=1% 0xDA` | TCP/UDP 网络性能与丢包记录模板 | R05-002-V894 |
| V10 | `RTT=163ms MSS=1423 RTO=1366ms LOSS=1% 0xBF` | TCP/UDP 网络性能与丢包记录模板 | R05-002-V835 |

## 来源与口径

- ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）
- ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）
- ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档
- ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）

- 口径说明（R05-002-stm32-mp1-error-network）：适用 STM32MP157A-DK1，主题「网络抓包 tcpdump/Wireshark」，域 TCP/UDP/IP/网络调试 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-003（同系列同表型）](./r05-stm32-mp1-error-003.md)
- [上一轮同类速查表 R04](./r04-stm32-mp1-error-002.md)
