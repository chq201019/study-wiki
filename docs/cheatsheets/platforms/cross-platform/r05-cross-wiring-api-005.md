---
title: "跨平台模块接线｜STM32F4 ↔ 树莓派 3/4/5/Zero API 对照速查表：以太网抓包与 ARP 排错（STM32F4 ↔ 树莓派 3/4/5/Zero · R05-005）"
description: "STM32F4 ↔ 树莓派 3/4/5/Zero API 对照速查表：以太网抓包与 ARP 排错；适用 STM32F4 ↔ 树莓派 3/4/5/Zero 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-wiring"
  - "topic/ethernet"
  - "ethernet"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-wiring"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ 树莓派 3/4/5/Zero / STM32F4 ↔ 树莓派 3/4/5/Zero / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
---

# 跨平台模块接线｜STM32F4 ↔ 树莓派 3/4/5/Zero API 对照速查表：以太网抓包与 ARP 排错（STM32F4 ↔ 树莓派 3/4/5/Zero · R05-005）

> **适用型号/版本**：STM32F4 ↔ 树莓派 3/4/5/Zero（代表：STM32F4 ↔ 树莓派 3/4/5/Zero）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-005 ｜ **本页**：R05-005-cross-wiring-api-ethernet

## 适用范围与版本

- 适用型号：STM32F4 ↔ 树莓派 3/4/5/Zero
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 以太网/LwIP：以太网抓包与 ARP 排错
- 能力口径A：STM32F4 的 以太网/LwIP 按片内/原生协议栈口径（以太网/LwIP 的实例与版本以页首 SDK/手册为准）。
- 能力口径B：树莓派 3/4/5/Zero 的 以太网/LwIP 采用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本核对）。
- 表型/平台组：API 对照（cross-platform / cross-wiring）
- 核验日期：2026-12-16
- 本页编号：R05-005-cross-wiring-api-ethernet

## 12 个核心要点

1. **跨平台对照范围｜跨平台模块接线：STM32F4 ↔ 树莓派 3/4/5/Zero**：本篇比较 STM32F4 与 树莓派 3/4/5/Zero 在「以太网抓包与 ARP 排错」（以太网/LwIP）上的真实差异，核验日期 2026-12-16，本篇编号 R05-005-cross-wiring-api-ethernet；两侧 SDK/文档基线分别为 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：STM32F4：内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeF4 v1.28.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置。（STM32F4 的 以太网/LwIP 按片内/原生协议栈口径（以太网/LwIP 的实例与版本以页首 SDK/手册为准）。）；树莓派 3/4/5/Zero：通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，采用 ip/ethtool 排查 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性。（树莓派 3/4/5/Zero 的 以太网/LwIP 运用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本比对）。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否需电平转换/AT 网关/W5500/证书与协议栈移植；焦点 ETH_DMASR 与 DHCP 超时未获地址（无 DHCP 服务/网桥/接口未 up） 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：STM32F4：USART1 TX/RX（PA9/PA10，按 AF 表与封装查验；AT 模组交叉接线）；USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）。树莓派 3/4/5/Zero：物理 1/17：3.3V；物理 2/4：5V。STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；树莓派 3/4/5/Zero：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设定顺序对照**：STM32F4：ETH_MACMDIOAR；ETH_MACMDIODR；ETH_DMABMR。树莓派 3/4/5/Zero：/sys/class/net/eth0/speed；/sys/class/net/eth0/duplex；/etc/systemd/network/*.network。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与两侧 SDK 头文件复核复位值和保留位。
5. **API/命令与协议栈调用对照**：STM32F4：HAL_ETH_Init()；HAL_ETH_Start()；命令 `arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler`。树莓派 3/4/5/Zero：ip route add default via 192.168.1.1；ethtool eth0；命令 `ip -br addr`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与测试方法**：主表 5 行按「以太网抓包与 ARP 排错」维度并列出 STM32F4 与 树莓派 3/4/5/Zero 的引脚/控制器/API/错误/命令事实，代码片段含 STM32F4 侧与 树莓派 3/4/5/Zero 侧两份最小示例，比对卡/快照/示例向量均带 R05-005-cross-wiring-api-ethernet 定位码；记录与复现时保留 ETH_DMASR 与 DHCP 超时未获地址（无 DHCP 服务/网桥/接口未 up） 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 以太网/LwIP 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：STM32F4 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF4 v1.28.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；树莓派 3/4/5/Zero 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 负责驱动/固件按板型匹配；BLE/蓝牙低功耗（BLE）：STM32F4 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；树莓派 3/4/5/Zero 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；Thread/Zigbee/802.15.4（Thread）：STM32F4 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；树莓派 3/4/5/Zero 若作为 Thread 边界路由器，运用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；LoRaWAN/Sub-GHz（LoRaWAN）：STM32F4 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；树莓派 3/4/5/Zero 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；MQTT/HTTP/应用协议（MQTT）：STM32F4 在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeF4 v1.28.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载；树莓派 3/4/5/Zero 在 Linux 用户态运用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TLS/DTLS/安全连接（TLS）：STM32F4 在 LwIP 上运用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeF4 v1.28.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设置证书与握手；树莓派 3/4/5/Zero 运用 OpenSSL 用户态库/命令行与系统 CA 信任库校复验书，curl/openssl s_client 复验 HTTPS/MQTT over TLS；服务端可设置 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；TCP/UDP/IP/网络调试（TCP/UDP）：STM32F4 在 LwIP netif 上运用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeF4 v1.28.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令；树莓派 3/4/5/Zero 运用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位异常。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：STM32F4：BLE 透传模组（USART TX/RX + EN/INT）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）。树莓派 3/4/5/Zero：USB BLE 适配器（hci0，按需）；USB 4G/5G 网卡（wwan0/qmi_wwan）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已复验模块。
9. **错误码/现象与定位方法对照**：STM32F4：TCP 连接超时（ARP 失败/防火墙/端口未监听）；LwIP ERR_MEM（pbuf/memp 堆不足）；MAC 地址冲突或全 0（eFuse/OTP 未烧写或未设置）。树莓派 3/4/5/Zero：ethtool 显示 Speed 100Mb/s 而非 1Gb/s（网线/对端/变压器/协商）；DHCP 超时未获地址（无 DHCP 服务/网桥/接口未 up）；dmesg 报 PHY 初始化失败或 MDIO 超时。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 STM32F4 的 `arm-none-eabi-size build/firmware.elf` 与 树莓派 3/4/5/Zero 的 `ip link show eth0` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：STM32F4：吞吐测试关注描述符数量与 pbuf 设定；RMII 模式下 REF_CLK 为 50 MHz（由 PHY 或 MCU 输出，按板卡选择），TX/RX 差分对 100 Ω 走线并靠近 PHY，MDIO/MDC 上拉按 PHY 手册。树莓派 3/4/5/Zero：PoE 受电按板型与供电预算查明，RJ45 变压器中心抽头与隔离按参考设计；Linux 以太网排查按物理层→MAC 统计→IP/路由→防火墙→应用顺序：先 ip link/ethtool 看 Link、速率、双工与丢包，再 ip addr/route 看地址与默认网关，随后用 ping/tcpdump 复验 ARP 与 TCP。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 STM32F4 迁到 树莓派 3/4/5/Zero 的 5 步方法与复验**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设置顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 树莓派 3/4/5/Zero 上逐项复验关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-005-cross-wiring-api-ethernet；STM32F4 依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，树莓派 3/4/5/Zero 依据 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt） 与 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | STM32F4 做法/事实 | 树莓派 3/4/5/Zero 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 初始化/配置 API | STM32F4：HAL_ETH_Init() | 树莓派 3/4/5/Zero：ip route add default via 192.168.1.1 | STM32F4 与 树莓派 3/4/5/Zero 的差异：吞吐测试关注描述符数量与 pbuf 配置；PoE 受电按板型与供电预算确认，RJ45 变压器中心抽头与隔离按参考设计；对照两侧寄存器/接口/命令后再在 树莓派 3/4/5/Zero 侧跑最小验证（以太网抓包与 ARP 排错）。 |
| 连接/收发 API | STM32F4：HAL_ETH_Start() | 树莓派 3/4/5/Zero：ethtool eth0 | STM32F4 与 树莓派 3/4/5/Zero 的差异：RMII 模式下 REF_CLK 为 50 MHz（由 PHY 或 MCU 输出，按板卡选择），TX/RX 差分对 100 Ω 走线并靠近 PHY，MDIO/MDC 上拉按 PHY 手册；Linux 以太网排查按物理层→MAC 统计→IP/路由→防火墙→应用顺序：先 ip link/ethtool 看 Link、速率、双工与丢包，再 ip addr/route 看地址与默认网关，随后用 ping/tcpdump 验证 ARP 与 TCP；对照两侧寄存器/接口/命令后再在 树莓派 3/4/5/Zero 侧跑最小验证（以太网抓包与 ARP 排错）。 |
| 协议/安全 API | STM32F4：HAL_ETH_Start_IT() | 树莓派 3/4/5/Zero：ethtool -s eth0 speed 1000 duplex full autoneg on | STM32F4 与 树莓派 3/4/5/Zero 的差异：ETH DMA 描述符与缓冲需对齐并注意 Cache 维护（带 D-Cache 的 H7/H5 等系列），PHY 地址与复位时序按原理图确认；千兆需要 Cat5e+ 与四对线，100M 常见于线序/变压器/对端配置；对照两侧寄存器/接口/命令后再在 树莓派 3/4/5/Zero 侧跑最小验证（以太网抓包与 ARP 排错）。 |
| 错误处理/重连 | STM32F4：HAL_ETH_Init 返回 HAL_ERROR（RMII 50 MHz 时钟/PHY 复位/引脚 AF 错） | 树莓派 3/4/5/Zero：RX/TX 丢包增加（电缆质量/地回流/电源噪声） | STM32F4 与 树莓派 3/4/5/Zero 的差异：LwIP 的 DHCP/静态 IP、MAC 地址与 netif 状态需初始化顺序正确，调试先看 PHY 链路与 ARP 再看 TCP/TLS；systemd-networkd 配置放 /etc/systemd/network 且文件名 .network，NetworkManager 与 systemd-networkd 不要同时管理同一接口；对照两侧寄存器/接口/命令后再在 树莓派 3/4/5/Zero 侧跑最小验证（以太网抓包与 ARP 排错）。 |
| 调试/验证命令 | STM32F4：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | 树莓派 3/4/5/Zero：ip route | STM32F4 与 树莓派 3/4/5/Zero 的差异：吞吐测试关注描述符数量与 pbuf 配置；PoE 受电按板型与供电预算确认，RJ45 变压器中心抽头与隔离按参考设计；对照两侧寄存器/接口/命令后再在 树莓派 3/4/5/Zero 侧跑最小验证（以太网抓包与 ARP 排错）。 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube HAL · STM32F4 · STM32F4 · R05-005
 * 主题: 以太网抓包与 ARP 排错 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x */
#include "stm32f4xx_hal.h"
/* 内置 ETH MAC + RMII + LwIP：先确认 50MHz REF_CLK、PHY 复位/地址与自协商 */
void r05_eth_start(void) {
    /* 按 CubeMX 生成的 MX_ETH_Init()/MX_LWIP_Init() 顺序调用：
     * HAL_ETH_Init() -> HAL_ETH_Start() -> netif_add()/netif_set_up() -> dhcp_start()
     * 失败先看 ETH_DMASR 与 PHY Link；描述符/缓冲对齐与 Cache 维护按 ETH_MACCR 处理 */
}
```

### 树莓派 3/4/5/Zero 侧片段

```bash
# R05-005 · 树莓派 3/4/5/Zero · 以太网/LwIP | 核验日期 2026-12-16
# 适用: 树莓派 3/4/5/Zero | SDK/OS: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
# 主题: 以太网抓包与 ARP 排错 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
ping -c 3 1.1.1.1
sudo tcpdump -i eth0 -nn -c 20
raspi-config nonint get_wifi_country
iperf3 -c 192.168.1.10 -t 5
nmcli device status
sudo systemctl status systemd-networkd --no-pager
ip -br addr
echo 'verify R05-005 ethernet rpi done'
```

## 使用与核验建议

阅读本篇后可按 STM32F4 ↔ 树莓派 3/4/5/Zero 的「以太网抓包与 ARP 排错」核对清单查验 STM32F4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） 与 树莓派 3/4/5/Zero：ip route add default via 192.168.1.1，防止把其他系列或旧版 SDK 的射频/协议设定套用到本篇对象。 本页为跨平台对照，涉及 STM32F4 与 树莓派 3/4/5/Zero；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步测试；推荐先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-005-cross-wiring-api-ethernet）。

## 易错点与边界条件

- STM32F4：HAL_ETH_Init 返回 HAL_ERROR（RMII 50 MHz 时钟/PHY 复位/引脚 AF 错）（本篇 R05-005-cross-wiring-api-ethernet 观察项）。
- STM32F4：PHY Link Down（网线/变压器/自协商/PHY 地址错）（本表 R05-005-cross-wiring-api-ethernet 观察项）。
- STM32F4：ETH_DMASR 置 RBU/TBU（DMA 描述符所有权/缓冲地址错）（本篇 R05-005-cross-wiring-api-ethernet 观察项）。
- 电气与射频边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；树莓派 3/4/5/Zero：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「以太网抓包与 ARP 排错」结果，超出本表手册范围的操作不得作为量产依据。（本表 R05-005-cross-wiring-api-ethernet）
- 版本边界：R05-005-cross-wiring-api-ethernet 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 树莓派 3/4/5/Zero；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-005-cross-wiring-api-ethernet 迁移前先核对「以太网抓包与 ARP 排错」涉及的 以太网/LwIP 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 STM32F4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） 与 树莓派 3/4/5/Zero：ip route add default via 192.168.1.1），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-005）

- 任务 A（STM32F4 ↔ 树莓派 3/4/5/Zero）：围绕「以太网抓包与 ARP 排错」在 STM32F4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） 上搭建最小测试，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并查验 `树莓派 3/4/5/Zero：/etc/systemd/network/*.network` 的读回值。
- 任务 B：以 树莓派 3/4/5/Zero：ip route add default via 192.168.1.1 作交叉核对，对照 `STM32F4：ETH_MACCR` 与 `STM32F4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留）` 核对电平、天线/射频与协议状态标志，记录 R05-005 实测数据与日志。
- 任务 C：构造「树莓派 3/4/5/Zero：ethtool 显示 Speed 100Mb/s 而非 1Gb/s（网线/对端/变压器/协商）」边界场景，按本表定位步骤排查并用 `picocom -b 115200 /dev/ttyUSB0` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32F4 ↔ 树莓派 3/4/5/Zero｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：以太网/LwIP（交叉八类）｜R05-005｜本表 R05-005-cross-wiring-api-ethernet｜核验人/日期：______。

```bash
# R05-005 复核命令单 | STM32F4 ↔ 树莓派 3/4/5/Zero | STM32F4 ↔ 树莓派 3/4/5/Zero
# 主题: 以太网抓包与 ARP 排错 | 域: 以太网/LwIP | 焦点: STM32F4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）
ip -br addr
ip link show eth0
ethtool eth0
ethtool -S eth0
echo 'verify R05-005 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | STM32F4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留）；树莓派 3/4/5/Zero：物理 2/4：5V | STM32F4：ETH_MACMDIOAR / STM32F4：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） 的复用、电平与天线净空核对 | R05-005-P820 |
| 寄存器/接口与配置值（示例） | STM32F4：ETH_MACMDIODR / 树莓派 3/4/5/Zero：/sys/class/net/eth0 | 示例位域/配置值 0x24；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R05-005-R832 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 93 ms；超时示例 807 ms；速率档位示例 950 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-005-T671 |
| 保护/恢复与错误项 | 错误示例：STM32F4：PHY Link Down（网线/变压器/自协商/PHY 地址错）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-005-E441 |
| 复核命令与证据 | `ip route` | STM32F4 ↔ 树莓派 3/4/5/Zero；保留日志/抓包/波形/寄存器读回与版本 | R05-005-C645 |

- 本页核对顺序：STM32F4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） → STM32F4：ETH_MACMDIODR → STM32F4：PHY Link Down（网线/变压器/自协商/PHY 地址错） → `ip route`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-005-cross-wiring-api-ethernet-1142；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 STM32F4：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（以太网/LwIP） | 树莓派 3/4/5/Zero：物理 2/4：5V | 树莓派 3/4/5/Zero：/sys/class/net/eth0 | 树莓派 3/4/5/Zero：ip route add default via 192.168.1.1 | 树莓派 3/4/5/Zero：RTNETLINK answers: Network is unreachable（无路由/默认网关未设） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-005-cross-wiring-api-ethernet-S1-3730 |
| 快照 2（以太网/LwIP） | 树莓派 3/4/5/Zero：物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | 树莓派 3/4/5/Zero：/sys/class/net/eth0/carrier | 树莓派 3/4/5/Zero：ethtool eth0 | 树莓派 3/4/5/Zero：ethtool 显示 Speed 100Mb/s 而非 1Gb/s（网线/对端/变压器/协商） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-005-cross-wiring-api-ethernet-S2-1608 |
| 快照 3（以太网/LwIP） | 树莓派 3/4/5/Zero：物理 7：GPIO4（1-Wire/普通 IO） | 树莓派 3/4/5/Zero：/sys/class/net/eth0/speed | 树莓派 3/4/5/Zero：ethtool -s eth0 speed 1000 duplex full autoneg on | 树莓派 3/4/5/Zero：DHCP 超时未获地址（无 DHCP 服务/网桥/接口未 up） | `picocom -b 115200 /dev/ttyUSB0` | R05-005-cross-wiring-api-ethernet-S3-7438 |
| 快照 4（以太网/LwIP） | 树莓派 3/4/5/Zero：物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | 树莓派 3/4/5/Zero：/sys/class/net/eth0/duplex | STM32F4：HAL_ETH_Init() | STM32F4：HAL_ETH_Init 返回 HAL_ERROR（RMII 50 MHz 时钟/PHY 复位/引脚 AF 错） | `arm-none-eabi-gcc --version` | R05-005-cross-wiring-api-ethernet-S4-1985 |
| 快照 5（以太网/LwIP） | 树莓派 3/4/5/Zero：物理 11/13：GPIO17/GPIO27 | 树莓派 3/4/5/Zero：/etc/systemd/network/*.network | STM32F4：HAL_ETH_Start() | STM32F4：PHY Link Down（网线/变压器/自协商/PHY 地址错） | `ip -br addr` | R05-005-cross-wiring-api-ethernet-S5-7284 |
| 快照 6（以太网/LwIP） | STM32F4：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | STM32F4：ETH_MACCR | STM32F4：HAL_ETH_Start_IT() | STM32F4：ETH_DMASR 置 RBU/TBU（DMA 描述符所有权/缓冲地址错） | `ip link show eth0` | R05-005-cross-wiring-api-ethernet-S6-8149 |
| 快照 7（以太网/LwIP） | STM32F4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | STM32F4：ETH_MACFFR | STM32F4：HAL_ETH_TransmitFrame() | STM32F4：LwIP netif 未 UP（DHCP 超时/网关未开 DHCP） | `ethtool eth0` | R05-005-cross-wiring-api-ethernet-S7-6535 |
| 快照 8（以太网/LwIP） | STM32F4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | STM32F4：ETH_MACMDIOAR | STM32F4：HAL_ETH_GetReceivedFrame() | 树莓派 3/4/5/Zero：ethtool: Link is down（网线未插/变压器/PHY 复位/驱动绑定错） | `ethtool -S eth0` | R05-005-cross-wiring-api-ethernet-S8-2244 |
| 快照 9（以太网/LwIP） | STM32F4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | STM32F4：ETH_MACMDIODR | 树莓派 3/4/5/Zero：ip link set eth0 up | 树莓派 3/4/5/Zero：RTNETLINK answers: Network is unreachable（无路由/默认网关未设） | `ip route` | R05-005-cross-wiring-api-ethernet-S9-6995 |
| 快照 10（以太网/LwIP） | STM32F4：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | STM32F4：ETH_DMABMR | 树莓派 3/4/5/Zero：ip addr add 192.168.1.20/24 dev eth0 | 树莓派 3/4/5/Zero：ethtool 显示 Speed 100Mb/s 而非 1Gb/s（网线/对端/变压器/协商） | `cmake --build build --target firmware` | R05-005-cross-wiring-api-ethernet-S10-4349 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `MAC=02:00:00:00:DD:E3 IP=192.168.10.120 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-005-V653 |
| V2 | `MAC=02:00:00:00:05:78 IP=192.168.10.91 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-005-V298 |
| V3 | `MAC=02:00:00:00:26:5A IP=192.168.10.100 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-005-V492 |
| V4 | `MAC=02:00:00:00:00:3A IP=192.168.10.46 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-005-V680 |
| V5 | `MAC=02:00:00:00:18:A8 IP=192.168.10.103 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-005-V607 |
| V6 | `MAC=02:00:00:00:4C:8A IP=192.168.10.17 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-005-V877 |
| V7 | `MAC=02:00:00:00:7C:C0 IP=192.168.10.60 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-005-V780 |
| V8 | `MAC=02:00:00:00:AC:26 IP=192.168.10.87 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-005-V397 |
| V9 | `MAC=02:00:00:00:AC:FF IP=192.168.10.182 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-005-V095 |
| V10 | `MAC=02:00:00:00:CD:17 IP=192.168.10.162 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-005-V160 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）

- 口径说明（R05-005-cross-wiring-api-ethernet）：适用 STM32F4 ↔ 树莓派 3/4/5/Zero，主题「以太网抓包与 ARP 排错」，域 以太网/LwIP 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-006（同系列同表型）](./r05-cross-wiring-api-006.md)
- [上一轮同类速查表 R04](./r04-cross-wiring-api-005.md)
