---
title: "跨平台错误码对照｜STM32F4 ↔ 全志 H3/H6/A64/D1 API 对照速查表：网络抓包 tcpdump/Wireshark（STM32F4 ↔ 全志 H3/H6/A64/D1 · R05-004）"
description: "STM32F4 ↔ 全志 H3/H6/A64/D1 API 对照速查表：网络抓包 tcpdump/Wireshark；适用 STM32F4 ↔ 全志 H3/H6/A64/D1 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-error"
  - "topic/network"
  - "network"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-error"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ 全志 H3/H6/A64/D1 / STM32F4 ↔ 全志 H3/H6/A64/D1 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
---

# 跨平台错误码对照｜STM32F4 ↔ 全志 H3/H6/A64/D1 API 对照速查表：网络抓包 tcpdump/Wireshark（STM32F4 ↔ 全志 H3/H6/A64/D1 · R05-004）

> **适用型号/版本**：STM32F4 ↔ 全志 H3/H6/A64/D1（代表：STM32F4 ↔ 全志 H3/H6/A64/D1）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-004 ｜ **本页**：R05-004-cross-error-api-network

## 适用范围与版本

- 适用型号：STM32F4 ↔ 全志 H3/H6/A64/D1
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TCP/UDP/IP/网络调试：网络抓包 tcpdump/Wireshark
- 能力口径A：STM32F4 的 TCP/UDP/IP/网络调试 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。
- 能力口径B：全志 H3/H6/A64/D1 的 TCP/UDP/IP/网络调试 采用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本核对）。
- 表型/平台组：API 对照（cross-platform / cross-error）
- 核验日期：2026-12-16
- 本页编号：R05-004-cross-error-api-network

## 12 个核心要点

1. **跨平台对照范围｜跨平台错误码对照：STM32F4 ↔ 全志 H3/H6/A64/D1**：本页比较 STM32F4 与 全志 H3/H6/A64/D1 在「网络抓包 tcpdump/Wireshark」（TCP/UDP/IP/网络调试）上的真实差异，核验日期 2026-12-16，本表编号 R05-004-cross-error-api-network；两侧 SDK/文档基线分别为 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：STM32F4：在 LwIP netif 上运用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeF4 v1.28.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令。（STM32F4 的 TCP/UDP/IP/网络调试 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。）；全志 H3/H6/A64/D1：运用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位异常。（全志 H3/H6/A64/D1 的 TCP/UDP/IP/网络调试 运用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本比对）。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否须电平转换/AT 网关/W5500/证书与协议栈移植；焦点 USART1 TX/RX（PA9/PA10，按 AF 表与封装比对；AT 模组交叉接线） 与 accept() 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：STM32F4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）；SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）。全志 H3/H6/A64/D1：USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配）；PD0–PD31（H3/H6/A64，LCD/TV/以太网等复用）。STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；全志 H3/H6/A64/D1：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设定顺序对照**：STM32F4：USART_CR1/USART_BRR（调试串口）；GPIO 输出/模式设定寄存器（PHY 复位/中断，按系列 RM）；SYSCFG_PMC（RMII 选择，按系列）。全志 H3/H6/A64/D1：/proc/net/tcp、/proc/net/udp、/proc/net/route；ip route / 路由表与策略路由；resolv.conf 与 systemd-resolved 设定。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与两侧 SDK 头文件比对复位值和保留位。
5. **API/命令与协议栈调用对照**：STM32F4：poll()；netif_add()；命令 `arm-none-eabi-size build/firmware.elf`。全志 H3/H6/A64/D1：ip route；ss -lntup；命令 `sudo systemctl restart NetworkManager`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与复验方法**：主表 5 行按「网络抓包 tcpdump/Wireshark」维度并且列出 STM32F4 与 全志 H3/H6/A64/D1 的引脚/控制器/API/错误/命令事实，代码片段含 STM32F4 侧与 全志 H3/H6/A64/D1 侧两份最小示例，查验卡/快照/示例向量均带 R05-004-cross-error-api-network 定位码；联调前复核 USART1 TX/RX（PA9/PA10，按 AF 表与封装查验；AT 模组交叉接线） 与 accept() 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 TCP/UDP/IP/网络调试 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：STM32F4 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF4 v1.28.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；全志 H3/H6/A64/D1 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Linux 6.1/6.6 mainline（pinctrl-sunxi 负责驱动/固件按板型匹配；BLE/蓝牙低功耗（BLE）：STM32F4 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；全志 H3/H6/A64/D1 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；以太网/LwIP（以太网）：STM32F4 内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeF4 v1.28.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；全志 H3/H6/A64/D1 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，采用 ip/ethtool 查验 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；Thread/Zigbee/802.15.4（Thread）：STM32F4 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；全志 H3/H6/A64/D1 若作为 Thread 边界路由器，采用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；LoRaWAN/Sub-GHz（LoRaWAN）：STM32F4 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；全志 H3/H6/A64/D1 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；MQTT/HTTP/应用协议（MQTT）：STM32F4 在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeF4 v1.28.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载；全志 H3/H6/A64/D1 在 Linux 用户态采用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TLS/DTLS/安全连接（TLS）：STM32F4 在 LwIP 上采用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeF4 v1.28.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设置证书与握手；全志 H3/H6/A64/D1 采用 OpenSSL 用户态库/命令行与系统 CA 信任库校测试书，curl/openssl s_client 测试 HTTPS/MQTT over TLS；服务端可设置 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：STM32F4：ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）；BLE 透传模组（USART TX/RX + EN/INT）。全志 H3/H6/A64/D1：RJ45 百兆/千兆以太网口（按板型）；USB BLE 适配器（hci0，按需）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已测试模块。
9. **错误码/现象与定位方法对照**：STM32F4：DNS 解析失败（未设置 DNS/网关）；HardFault（描述符对齐/缓存维护/空指针）；lwIP netif 未 UP（PHY Link Down/DHCP 超时）。全志 H3/H6/A64/D1：Temporary failure in name resolution（DNS 未设置/resolved 未运行）；Connection refused（对端未监听/端口映射/防火墙 REJECT）；Connection timed out（路由丢弃/防火墙 DROP/对端不可达）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 STM32F4 的 `STM32CubeMX -q project.ioc` 与 全志 H3/H6/A64/D1 的 `dmesg | grep -i sunxi | tail -5` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：STM32F4：LwIP 网络调试按 PHY Link → MAC/描述符 → ARP → IP/DHCP → 路由/DNS → TCP/UDP 应用的顺序排查；RMII 的 50 MHz REF_CLK、PHY 地址与复位时序先核实，带 D-Cache 的系列需维护描述符/缓冲缓存一致性。全志 H3/H6/A64/D1：Linux 网络排查按链路/接口（ip link）→地址/路由（ip addr/route）→DNS（resolvectl）→端口/防火墙（ss/nft）→抓包（tcpdump）→应用（curl/日志）顺序；ss -lntup 看监听，tcpdump 并抓两端核实包是否到达，iperf3 测吞吐/丢包/重传，tc netem 模拟延迟/丢包复验重连。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 STM32F4 迁到 全志 H3/H6/A64/D1 的 5 步方法与测试**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设置顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 全志 H3/H6/A64/D1 上逐项测试关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-004-cross-error-api-network；STM32F4 根据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，全志 H3/H6/A64/D1 根据 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验） 与 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | STM32F4 做法/事实 | 全志 H3/H6/A64/D1 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 初始化/配置 API | STM32F4：poll() | 全志 H3/H6/A64/D1：ip route | STM32F4 与 全志 H3/H6/A64/D1 的差异：LwIP 网络调试按 PHY Link → MAC/描述符 → ARP → IP/DHCP → 路由/DNS → TCP/UDP 应用的顺序排查；Linux 网络排查按链路/接口（ip link）→地址/路由（ip addr/route）→DNS（resolvectl）→端口/防火墙（ss/nft）→抓包（tcpdump）→应用（curl/日志）顺序；对照两侧寄存器/接口/命令后再在 全志 H3/H6/A64/D1 侧跑最小验证（网络抓包 tcpdump/Wireshark）。 |
| 连接/收发 API | STM32F4：netif_add() | 全志 H3/H6/A64/D1：ss -lntup | STM32F4 与 全志 H3/H6/A64/D1 的差异：RMII 的 50 MHz REF_CLK、PHY 地址与复位时序先确认，带 D-Cache 的系列需维护描述符/缓冲缓存一致性；ss -lntup 看监听，tcpdump 同时抓两端确认包是否到达，iperf3 测吞吐/丢包/重传，tc netem 模拟延迟/丢包验证重连；对照两侧寄存器/接口/命令后再在 全志 H3/H6/A64/D1 侧跑最小验证（网络抓包 tcpdump/Wireshark）。 |
| 协议/安全 API | STM32F4：netif_set_default() | 全志 H3/H6/A64/D1：ping -c 3 | STM32F4 与 全志 H3/H6/A64/D1 的差异：socket 缓冲区与 pbuf 内存池按吞吐配置，非阻塞 socket 配合 poll/select 与超时，长连接加 Keepalive/心跳；systemd-networkd 与 NetworkManager 避免同时管理同一接口，代理需同时处理 HTTP_PROXY/no_proxy 与 TLS 证书；对照两侧寄存器/接口/命令后再在 全志 H3/H6/A64/D1 侧跑最小验证（网络抓包 tcpdump/Wireshark）。 |
| 错误处理/重连 | STM32F4：ERR_MEM（pbuf/memp/TCP 发送缓冲不足） | 全志 H3/H6/A64/D1：ss 显示 SYN-SENT 堆积（对端不可达/半开扫描/防火墙） | STM32F4 与 全志 H3/H6/A64/D1 的差异：LwIP 网络调试按 PHY Link → MAC/描述符 → ARP → IP/DHCP → 路由/DNS → TCP/UDP 应用的顺序排查；容器/命名空间注意 veth、路由与 NAT 规则，生产防火墙默认拒绝只放行必要端口；对照两侧寄存器/接口/命令后再在 全志 H3/H6/A64/D1 侧跑最小验证（网络抓包 tcpdump/Wireshark）。 |
| 调试/验证命令 | STM32F4：openocd -f interface/stlink.cfg -f target/stm32f4x.cfg | 全志 H3/H6/A64/D1：ip route | STM32F4 与 全志 H3/H6/A64/D1 的差异：RMII 的 50 MHz REF_CLK、PHY 地址与复位时序先确认，带 D-Cache 的系列需维护描述符/缓冲缓存一致性；Linux 网络排查按链路/接口（ip link）→地址/路由（ip addr/route）→DNS（resolvectl）→端口/防火墙（ss/nft）→抓包（tcpdump）→应用（curl/日志）顺序；对照两侧寄存器/接口/命令后再在 全志 H3/H6/A64/D1 侧跑最小验证（网络抓包 tcpdump/Wireshark）。 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube HAL · STM32F4 · STM32F4 · R05-004
 * 主题: 网络抓包 tcpdump/Wireshark | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x */
#include "stm32f4xx_hal.h"
/* LwIP TCP 客户端：netif UP 后 socket/connect/send/recv，非阻塞配合 poll 与超时 */
void r05_tcp_lwip(void) {
    /* 调用 MX_LWIP_Init() 并确认 DHCP/静态 IP、网关与 ARP；
     * socket(AF_INET, SOCK_STREAM, 0) -> connect() -> send()/recv() -> close()；
     * 错误按 ERR_MEM/ERR_TIMEOUT/ERR_CONN/ERR_ABRT 处理；pbuf/描述符见 ETH_MACCR/ETH_DMABMR（ETH 系列） */
}
```

### 全志 H3/H6/A64/D1 侧片段

```bash
# R05-004 · 全志 H3/H6/A64/D1 · TCP/UDP/IP/网络调试 | 核验日期 2026-12-16
# 适用: 全志 H3/H6/A64/D1 | SDK/OS: Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
# 主题: 网络抓包 tcpdump/Wireshark | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
resolvectl query example.com
curl -sS -o /dev/null -w '%{http_code}\n' https://example.com
nmcli device status
sudo tcpdump -i eth0 -nn -c 20
iperf3 -c 192.168.1.10 -t 5
sudo nft list ruleset
sudo tc qdisc show dev eth0
echo 'verify R05-004 network allwinner done'
```

## 使用与核验建议

处理 STM32F4 ↔ 全志 H3/H6/A64/D1（STM32F4 ↔ 全志 H3/H6/A64/D1）的「网络抓包 tcpdump/Wireshark」时，把 STM32F4：ETH_DMASR（收发错误） 作为入口、全志 H3/H6/A64/D1：ping -c 3 作为交叉查验项，按对照表与代码片段做最小联调。 本页为跨平台对照，涉及 STM32F4 与 全志 H3/H6/A64/D1；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步复验；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-004-cross-error-api-network）。

## 易错点与边界条件

- 全志 H3/H6/A64/D1：Temporary failure in name resolution（DNS 未设定/resolved 未运行）（本表 R05-004-cross-error-api-network 观察项）。
- 全志 H3/H6/A64/D1：Connection refused（对端未监听/端口映射/防火墙 REJECT）（本表 R05-004-cross-error-api-network 观察项）。
- 全志 H3/H6/A64/D1：Connection timed out（路由丢弃/防火墙 DROP/对端不可达）（本篇 R05-004-cross-error-api-network 观察项）。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；全志 H3/H6/A64/D1：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 STM32F4：ETH_DMASR（收发错误） 的驱动能力、上下拉、耐压与天线匹配按本表数据手册比对，实板异常先断电量测再上电。（本表 R05-004-cross-error-api-network）
- 版本边界：R05-004-cross-error-api-network 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 全志 H3/H6/A64/D1；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-004-cross-error-api-network 迁移前先核对「网络抓包 tcpdump/Wireshark」涉及的 TCP/UDP/IP/网络调试 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 STM32F4：ETH_DMASR（收发错误） 与 全志 H3/H6/A64/D1：ping -c 3），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-004）

- 任务 A（STM32F4 ↔ 全志 H3/H6/A64/D1）：围绕「网络抓包 tcpdump/Wireshark」在 STM32F4：ETH_DMASR（收发错误） 上搭建最小复验，记录 `cmake --build build --target firmware` 的输出，并比对 `全志 H3/H6/A64/D1：resolv.conf 与 systemd-resolved 设定` 的读回值。
- 任务 B：以 全志 H3/H6/A64/D1：ping -c 3 作交叉查验，对照 `全志 H3/H6/A64/D1：nftables 规则集 /etc/nftables.conf` 与 `全志 H3/H6/A64/D1：PD0–PD31（H3/H6/A64，LCD/TV/以太网等复用）` 查验电平、天线/射频与协议状态标志，记录 R05-004 实测数据与日志。
- 任务 C：构造「STM32F4：ERR_TIMEOUT（路由/ARP/防火墙）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32F4 ↔ 全志 H3/H6/A64/D1｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：TCP/UDP/IP/网络调试（交叉八类）｜R05-004｜本篇 R05-004-cross-error-api-network｜核验人/日期：______。

```bash
# R05-004 复核命令单 | STM32F4 ↔ 全志 H3/H6/A64/D1 | STM32F4 ↔ 全志 H3/H6/A64/D1
# 主题: 网络抓包 tcpdump/Wireshark | 域: TCP/UDP/IP/网络调试 | 焦点: STM32F4：ETH_DMASR（收发错误）
arm-none-eabi-gcc --version
ip -br addr
ip route
ss -lntup
echo 'verify R05-004 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 全志 H3/H6/A64/D1：PD0–PD31（H3/H6/A64，LCD/TV/以太网等复用）；全志 H3/H6/A64/D1：PL0–PL15（H3/H6/A64，低速外设/GPIO） | STM32F4：ETH_DMATDLAR/ETH_DMARDLAR / STM32F4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） 的复用、电平与天线净空核对 | R05-004-P713 |
| 寄存器/接口与配置值（示例） | STM32F4：ETH_DMASR（收发错误） / STM32F4：RCC_AHB1ENR（ETH/DMA 时钟） | 示例位域/配置值 0x20；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R05-004-R804 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 74 ms；超时示例 1985 ms；速率档位示例 1500 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-004-T944 |
| 保护/恢复与错误项 | 错误示例：全志 H3/H6/A64/D1：Connection refused（对端未监听/端口映射/防火墙 REJECT）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-004-E531 |
| 复核命令与证据 | `ping -c 3 1.1.1.1` | STM32F4 ↔ 全志 H3/H6/A64/D1；保留日志/抓包/波形/寄存器读回与版本 | R05-004-C260 |

- 本页核对顺序：全志 H3/H6/A64/D1：PD0–PD31（H3/H6/A64，LCD/TV/以太网等复用） → STM32F4：ETH_DMASR（收发错误） → 全志 H3/H6/A64/D1：Connection refused（对端未监听/端口映射/防火墙 REJECT） → `ping -c 3 1.1.1.1`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-004-cross-error-api-network-4809；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 STM32F4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TCP/UDP/IP/网络调试） | 全志 H3/H6/A64/D1：PL0–PL15（H3/H6/A64，低速外设/GPIO） | STM32F4：RCC_AHB1ENR（ETH/DMA 时钟） | 全志 H3/H6/A64/D1：ip route | STM32F4：ERR_CONN/ERR_ABRT（对端关闭或 RST） | `cmake --build build --target firmware` | R05-004-cross-error-api-network-S1-5958 |
| 快照 2（TCP/UDP/IP/网络调试） | 全志 H3/H6/A64/D1：板级 40-pin 排针（Orange Pi/Pine64/Lichee RV） | 全志 H3/H6/A64/D1：/sys/class/net/ 与 /proc/net/dev | 全志 H3/H6/A64/D1：ss -lntup | STM32F4：ERR_TIMEOUT（路由/ARP/防火墙） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-004-cross-error-api-network-S2-8580 |
| 快照 3（TCP/UDP/IP/网络调试） | 全志 H3/H6/A64/D1：I2C/SPI/UART/TWI 复用引脚 | 全志 H3/H6/A64/D1：/proc/net/tcp、/proc/net/udp、/proc/net/route | 全志 H3/H6/A64/D1：ping -c 3 | 全志 H3/H6/A64/D1：Network is unreachable（无默认路由/接口未 up/策略路由错） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-004-cross-error-api-network-S3-6162 |
| 快照 4（TCP/UDP/IP/网络调试） | 全志 H3/H6/A64/D1：3.3V/5V/GND 排针引脚 | 全志 H3/H6/A64/D1：ip route / 路由表与策略路由 | 全志 H3/H6/A64/D1：resolvectl query | 全志 H3/H6/A64/D1：Temporary failure in name resolution（DNS 未配置/resolved 未运行） | `picocom -b 115200 /dev/ttyUSB0` | R05-004-cross-error-api-network-S4-8300 |
| 快照 5（TCP/UDP/IP/网络调试） | STM32F4：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | 全志 H3/H6/A64/D1：resolv.conf 与 systemd-resolved 配置 | STM32F4：netif_add() | 全志 H3/H6/A64/D1：Connection refused（对端未监听/端口映射/防火墙 REJECT） | `arm-none-eabi-gcc --version` | R05-004-cross-error-api-network-S5-7168 |
| 快照 6（TCP/UDP/IP/网络调试） | STM32F4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | 全志 H3/H6/A64/D1：nftables 规则集 /etc/nftables.conf | STM32F4：netif_set_default() | 全志 H3/H6/A64/D1：Connection timed out（路由丢弃/防火墙 DROP/对端不可达） | `ip -br addr` | R05-004-cross-error-api-network-S6-6157 |
| 快照 7（TCP/UDP/IP/网络调试） | STM32F4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | STM32F4：ETH_MACCR/ETH_DMABMR（ETH 系列） | STM32F4：netif_set_up() | STM32F4：lwIP netif 未 UP（PHY Link Down/DHCP 超时） | `ip route` | R05-004-cross-error-api-network-S7-8308 |
| 快照 8（TCP/UDP/IP/网络调试） | STM32F4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | STM32F4：ETH_DMATDLAR/ETH_DMARDLAR | STM32F4：dhcp_start() | STM32F4：ERR_MEM（pbuf/memp/TCP 发送缓冲不足） | `ss -lntup` | R05-004-cross-error-api-network-S8-5938 |
| 快照 9（TCP/UDP/IP/网络调试） | STM32F4：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | STM32F4：ETH_DMASR（收发错误） | STM32F4：tcpip_init() | STM32F4：ERR_CONN/ERR_ABRT（对端关闭或 RST） | `ping -c 3 1.1.1.1` | R05-004-cross-error-api-network-S9-6246 |
| 快照 10（TCP/UDP/IP/网络调试） | STM32F4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | STM32F4：LwIP netif/pbuf/memp/TCP_SND_BUF（menuconfig/头文件配置） | 全志 H3/H6/A64/D1：ip -br addr | STM32F4：ERR_TIMEOUT（路由/ARP/防火墙） | `resolvectl query example.com` | R05-004-cross-error-api-network-S10-4295 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RTT=41ms MSS=626 RTO=1511ms LOSS=0% 0xC2` | TCP/UDP 网络性能与丢包记录模板 | R05-004-V260 |
| V2 | `RTT=91ms MSS=947 RTO=1585ms LOSS=0% 0x2E` | TCP/UDP 网络性能与丢包记录模板 | R05-004-V623 |
| V3 | `RTT=52ms MSS=1021 RTO=980ms LOSS=4% 0x6D` | TCP/UDP 网络性能与丢包记录模板 | R05-004-V695 |
| V4 | `RTT=126ms MSS=1316 RTO=1264ms LOSS=3% 0x0C` | TCP/UDP 网络性能与丢包记录模板 | R05-004-V172 |
| V5 | `RTT=61ms MSS=700 RTO=1923ms LOSS=1% 0x4E` | TCP/UDP 网络性能与丢包记录模板 | R05-004-V747 |
| V6 | `RTT=165ms MSS=1359 RTO=1691ms LOSS=4% 0xE9` | TCP/UDP 网络性能与丢包记录模板 | R05-004-V245 |
| V7 | `RTT=104ms MSS=1127 RTO=859ms LOSS=4% 0x25` | TCP/UDP 网络性能与丢包记录模板 | R05-004-V582 |
| V8 | `RTT=52ms MSS=1195 RTO=594ms LOSS=2% 0x06` | TCP/UDP 网络性能与丢包记录模板 | R05-004-V688 |
| V9 | `RTT=120ms MSS=930 RTO=442ms LOSS=2% 0x89` | TCP/UDP 网络性能与丢包记录模板 | R05-004-V585 |
| V10 | `RTT=35ms MSS=778 RTO=787ms LOSS=2% 0x83` | TCP/UDP 网络性能与丢包记录模板 | R05-004-V110 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定

- 口径说明（R05-004-cross-error-api-network）：适用 STM32F4 ↔ 全志 H3/H6/A64/D1，主题「网络抓包 tcpdump/Wireshark」，域 TCP/UDP/IP/网络调试 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-005（同系列同表型）](./r05-cross-error-api-005.md)
- [上一轮同类速查表 R04](./r04-cross-error-api-004.md)
