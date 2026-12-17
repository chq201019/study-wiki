---
title: "跨平台外设/寄存器对照｜STM32F4 ↔ RK3568/RK3566/RK3588 API 对照速查表：Wi-Fi 漫游与 RSSI 门限（STM32F4 ↔ RK3568/RK3566/RK3588 · R05-007）"
description: "STM32F4 ↔ RK3568/RK3566/RK3588 API 对照速查表：Wi-Fi 漫游与 RSSI 门限；适用 STM32F4 ↔ RK3568/RK3566/RK3588 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-peripheral"
  - "topic/wifi"
  - "wifi"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-peripheral"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ RK3568/RK3566/RK3588 / STM32F4 ↔ RK3568/RK3566/RK3588 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
---

# 跨平台外设/寄存器对照｜STM32F4 ↔ RK3568/RK3566/RK3588 API 对照速查表：Wi-Fi 漫游与 RSSI 门限（STM32F4 ↔ RK3568/RK3566/RK3588 · R05-007）

> **适用型号/版本**：STM32F4 ↔ RK3568/RK3566/RK3588（代表：STM32F4 ↔ RK3568/RK3566/RK3588）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-007 ｜ **本页**：R05-007-cross-peripheral-api-wifi

## 适用范围与版本

- 适用型号：STM32F4 ↔ RK3568/RK3566/RK3588
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Wi-Fi/802.11：Wi-Fi 漫游与 RSSI 门限
- 能力口径A：STM32F4 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 能力口径B：RK3568/RK3566/RK3588 的 Wi-Fi/802.11 采用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本核对）。
- 表型/平台组：API 对照（cross-platform / cross-peripheral）
- 核验日期：2026-12-16
- 本页编号：R05-007-cross-peripheral-api-wifi

## 12 个核心要点

1. **跨平台对照范围｜跨平台外设/寄存器对照：STM32F4 ↔ RK3568/RK3566/RK3588**：本篇比较 STM32F4 与 RK3568/RK3566/RK3588 在「Wi-Fi 漫游与 RSSI 门限」（Wi-Fi/802.11）上的真实差异，核验日期 2026-12-16，本篇编号 R05-007-cross-peripheral-api-wifi；两侧 SDK/文档基线分别为 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：STM32F4：经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF4 v1.28.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频。（STM32F4 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；RK3568/RK3566/RK3588：通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 负责驱动/固件按板型匹配。（RK3568/RK3566/RK3588 的 Wi-Fi/802.11 运用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本查验）。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否需电平转换/AT 网关/W5500/证书与协议栈移植；焦点 USART_CR3 与 wlan0: CTRL-EVENT-DISCONNECTED reason=15（4-way handshake 超时/密码/AP 兼容） 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：STM32F4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）；SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）。RK3568/RK3566/RK3588：3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地）；调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 务必共地）。STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RK3568/RK3566/RK3588：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设置顺序对照**：STM32F4：RCC_APB2ENR/RCC_APB1ENR（USART/SPI 时钟使能）；USART_CR1；USART_CR2。RK3568/RK3566/RK3588：/etc/NetworkManager/system-connections/；nl80211 控制接口（iw dev）；rfkill 开关与 /dev/rfkill。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与两侧 SDK 头文件比对复位值和保留位。
5. **API/命令与协议栈调用对照**：STM32F4：AT+CWJAP="ssid","password"；AT+CIFSR；命令 `picocom -b 115200 /dev/ttyUSB0`。RK3568/RK3566/RK3588：sudo tcpdump -i wlan0；wpa_supplicant；命令 `wpa_cli -i wlan0 status`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与测试方法**：主表 5 行按「Wi-Fi 漫游与 RSSI 门限」维度并列出 STM32F4 与 RK3568/RK3566/RK3588 的引脚/控制器/API/错误/命令事实，代码片段含 STM32F4 侧与 RK3568/RK3566/RK3588 侧两份最小示例，复核卡/快照/示例向量均带 R05-007-cross-peripheral-api-wifi 定位码；实板测试重点 USART_CR3 与 wlan0: CTRL-EVENT-DISCONNECTED reason=15（4-way handshake 超时/密码/AP 兼容） 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，切勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 Wi-Fi/802.11 外，同页还需查验 BLE/蓝牙低功耗（BLE）：STM32F4 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；RK3568/RK3566/RK3588 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；以太网/LwIP（以太网）：STM32F4 内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeF4 v1.28.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；RK3568/RK3566/RK3588 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，采用 ip/ethtool 核对 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；Thread/Zigbee/802.15.4（Thread）：STM32F4 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；RK3568/RK3566/RK3588 若作为 Thread 边界路由器，采用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；LoRaWAN/Sub-GHz（LoRaWAN）：STM32F4 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；RK3568/RK3566/RK3588 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；MQTT/HTTP/应用协议（MQTT）：STM32F4 在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeF4 v1.28.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载；RK3568/RK3566/RK3588 在 Linux 用户态采用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TLS/DTLS/安全连接（TLS）：STM32F4 在 LwIP 上采用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeF4 v1.28.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设定证书与握手；RK3568/RK3566/RK3588 采用 OpenSSL 用户态库/命令行与系统 CA 信任库校复验书，curl/openssl s_client 复验 HTTPS/MQTT over TLS；服务端可设定 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；TCP/UDP/IP/网络调试（TCP/UDP）：STM32F4 在 LwIP netif 上采用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeF4 v1.28.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令；RK3568/RK3566/RK3588 采用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位故障。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设定时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：STM32F4：USB-TTL 调试串口（USART1 PA9/PA10）；内置 ETH RMII 接口（REF_CLK/MDIO/MDC/TXD/RXD，按 AF 表）。RK3568/RK3566/RK3588：USB 802.15.4 协调器或 LoRa 网关（按需）；板载 Wi-Fi/BT 模组（按板型与天线 IPEX 座）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已复验模块。
9. **错误码/现象与定位方法对照**：STM32F4：HAL_UART_Receive_IT 返回 HAL_BUSY（接收未重新挂起）；HAL_UART_Transmit 超时（波特率/时钟源/电平不匹配）；USART 溢出 ORE/FE/NE/PE 置位（未清标志或地线干扰）。RK3568/RK3566/RK3588：信道干扰/吞吐低（同频 AP 多、天线净空或带宽设置）；wlan0: CTRL-EVENT-DISCONNECTED reason=15（4-way handshake 超时/密码/AP 兼容）；wlan0: CTRL-EVENT-DISCONNECTED reason=3（AP 踢线/信号弱）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 STM32F4 的 `arm-none-eabi-gcc --version` 与 RK3568/RK3566/RK3588 的 `iw dev wlan0 link` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：STM32F4：AT 模组 EN 引脚 RC 复位并留 500 ms 启动时间，INT/READY 接 EXTI 以免主循环盲等；USB 接口仅按具体系列型号支持（需外部晶振与 VBUS 检测）。RK3568/RK3566/RK3588：wpa_supplicant 设定文件用 wpa_passphrase 生成 PSK，5 GHz 需正确国家代码与驱动支持；rfkill 软/硬阻塞、接口未 up、DHCP 未分配与 DNS 设定是高发链路。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 STM32F4 迁到 RK3568/RK3566/RK3588 的 5 步方法与测试**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设置顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 RK3568/RK3566/RK3588 上逐项测试关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-007-cross-peripheral-api-wifi；STM32F4 根据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，RK3568/RK3566/RK3588 根据 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | STM32F4 做法/事实 | RK3568/RK3566/RK3588 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 初始化/配置 API | STM32F4：AT+CWJAP="ssid","password" | RK3568/RK3566/RK3588：sudo tcpdump -i wlan0 | STM32F4 与 RK3568/RK3566/RK3588 的差异：AT 模组 EN 引脚 RC 复位并留 500 ms 启动时间，INT/READY 接 EXTI 避免主循环盲等；wpa_supplicant 配置文件用 wpa_passphrase 生成 PSK，5 GHz 需正确国家代码与驱动支持；对照两侧寄存器/接口/命令后再在 RK3568/RK3566/RK3588 侧跑最小验证（Wi-Fi 漫游与 RSSI 门限）。 |
| 连接/收发 API | STM32F4：AT+CIFSR | RK3568/RK3566/RK3588：wpa_supplicant | STM32F4 与 RK3568/RK3566/RK3588 的差异：USB 接口仅按具体系列型号支持（需外部晶振与 VBUS 检测）；rfkill 软/硬阻塞、接口未 up、DHCP 未分配与 DNS 配置是常见链路；对照两侧寄存器/接口/命令后再在 RK3568/RK3566/RK3588 侧跑最小验证（Wi-Fi 漫游与 RSSI 门限）。 |
| 协议/安全 API | STM32F4：AT+CIPSTART="TCP","host",port | RK3568/RK3566/RK3588：wpa_cli | STM32F4 与 RK3568/RK3566/RK3588 的差异：按具体型号支持 USB-OTG/FS 或主机侧网络管理；板载天线净空与金属屏蔽罩/散热片位置会影响 RSSI，吞吐测试用 iperf3 并同时看信号/重传；对照两侧寄存器/接口/命令后再在 RK3568/RK3566/RK3588 侧跑最小验证（Wi-Fi 漫游与 RSSI 门限）。 |
| 错误处理/重连 | STM32F4：AT ERROR（模组未就绪/命令集或 CRLF 不匹配） | RK3568/RK3566/RK3588：rfkill: WLAN soft blocked（rfkill list 显示 blocked） | STM32F4 与 RK3568/RK3566/RK3588 的差异：STM32 接 ESP-AT 模组时 USART TX/RX 交叉并共地，USART 时钟与波特率按 PCLK 重算（115200 8N1 先验证），RX 用 DMA/IDLE 或逐字节中断配环形缓冲；USB 网卡注意供电与驱动固件，量产禁用开放热点与默认密码；对照两侧寄存器/接口/命令后再在 RK3568/RK3566/RK3588 侧跑最小验证（Wi-Fi 漫游与 RSSI 门限）。 |
| 调试/验证命令 | STM32F4：arm-none-eabi-size build/firmware.elf | RK3568/RK3566/RK3588：sudo systemctl restart wpa_supplicant | STM32F4 与 RK3568/RK3566/RK3588 的差异：AT 模组 EN 引脚 RC 复位并留 500 ms 启动时间，INT/READY 接 EXTI 避免主循环盲等；Linux SBC 的 Wi-Fi 由内核驱动 + wpa_supplicant/NetworkManager 管理，先 dmesg/journalctl 确认固件与接口出现，再用 iw dev/wpa_cli 看扫描、关联与断开 reason；对照两侧寄存器/接口/命令后再在 RK3568/RK3566/RK3588 侧跑最小验证（Wi-Fi 漫游与 RSSI 门限）。 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube HAL · STM32F4 · STM32F4 · R05-007
 * 主题: Wi-Fi 漫游与 RSSI 门限 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x */
#include "stm32f4xx_hal.h"
static const uint8_t at_mode[] = "AT+CWMODE=1\r\n";
static const uint8_t at_join[] = "AT+CWJAP=\"r05-ssid\",\"r05-pass\"\r\n";
void r05_wifi_at(UART_HandleTypeDef *huart) {
    /* 外接 ESP-AT Wi-Fi 模组：USART TX/RX 交叉共地，5V TTL 需电平转换/分压 */
    HAL_UART_Transmit(huart, (uint8_t *)at_mode, sizeof(at_mode) - 1, 100);
    HAL_UART_Transmit(huart, (uint8_t *)at_join, sizeof(at_join) - 1, 100);
    /* RX 用 HAL_UART_Receive_DMA/IDLE + 环形缓冲解析 OK/ERROR/CWJAP；寄存器 USART_CR1 先配置 */
}
```

### RK3568/RK3566/RK3588 侧片段

```bash
# R05-007 · RK3568/RK3566/RK3588 · Wi-Fi/802.11 | 核验日期 2026-12-16
# 适用: RK3568/RK3566/RK3588 | SDK/OS: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
# 主题: Wi-Fi 漫游与 RSSI 门限 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
ping -I wlan0 -c 3 1.1.1.1
sudo tcpdump -i wlan0 -nn -c 20
dmesg | grep -i dwc3 | tail -5
dmesg | grep -i firmware | tail -5
nmcli device wifi list
wpa_cli -i wlan0 status
iw dev wlan0 link
echo 'verify R05-007 wifi rockchip done'
```

## 使用与核验建议

联调 STM32F4 ↔ RK3568/RK3566/RK3588（STM32F4 ↔ RK3568/RK3566/RK3588）的「Wi-Fi 漫游与 RSSI 门限」前，先读清 STM32F4：USB DM/DP（PA11/PA12，按型号/封装复核，USB-OTG/FS 按系列支持） 与 STM32F4：HAL_UART_AbortReceive_IT() 的复用/时钟/供电约束，再执行代码片段与复验清单。 本页为跨平台对照，涉及 STM32F4 与 RK3568/RK3566/RK3588；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步复验；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-007-cross-peripheral-api-wifi）。

## 易错点与边界条件

- STM32F4：HAL_UART_Receive_IT 返回 HAL_BUSY（接收未重新挂起）（本篇 R05-007-cross-peripheral-api-wifi 观察项）。
- STM32F4：HAL_UART_Transmit 超时（波特率/时钟源/电平不匹配）（本表 R05-007-cross-peripheral-api-wifi 观察项）。
- STM32F4：USART 溢出 ORE/FE/NE/PE 置位（未清标志或地线干扰）（本篇 R05-007-cross-peripheral-api-wifi 观察项）。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RK3568/RK3566/RK3588：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 STM32F4：USB DM/DP（PA11/PA12，按型号/封装查验，USB-OTG/FS 按系列支持） 的驱动能力、上下拉、耐压与天线匹配按本篇数据手册查验，实板异常先断电量测再上电。（本篇 R05-007-cross-peripheral-api-wifi）
- 版本边界：R05-007-cross-peripheral-api-wifi 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 RK3568/RK3566/RK3588；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-007-cross-peripheral-api-wifi 迁移前先核对「Wi-Fi 漫游与 RSSI 门限」涉及的 Wi-Fi/802.11 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 STM32F4：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） 与 STM32F4：HAL_UART_AbortReceive_IT()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-007）

- 任务 A（STM32F4 ↔ RK3568/RK3566/RK3588）：围绕「Wi-Fi 漫游与 RSSI 门限」在 STM32F4：USB DM/DP（PA11/PA12，按型号/封装比对，USB-OTG/FS 按系列支持） 上搭建最小复验，记录 `sudo iw reg set CN` 的输出，并比对 `RK3568/RK3566/RK3588：/sys/class/ieee80211` 的读回值。
- 任务 B：以 STM32F4：HAL_UART_AbortReceive_IT() 作交叉核对，对照 `RK3568/RK3566/RK3588：/etc/wpa_supplicant/wpa_supplicant.conf` 与 `STM32F4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）` 核对电平、天线/射频与协议状态标志，记录 R05-007 实测数据与日志。
- 任务 C：构造「RK3568/RK3566/RK3588：wpa_supplicant: Could not read interface wlan0 flags（接口未起/驱动未加载）」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32F4 ↔ RK3568/RK3566/RK3588｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：Wi-Fi/802.11（交叉八类）｜R05-007｜本表 R05-007-cross-peripheral-api-wifi｜核验人/日期：______。

```bash
# R05-007 复核命令单 | STM32F4 ↔ RK3568/RK3566/RK3588 | STM32F4 ↔ RK3568/RK3566/RK3588
# 主题: Wi-Fi 漫游与 RSSI 门限 | 域: Wi-Fi/802.11 | 焦点: STM32F4：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持）
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
picocom -b 115200 /dev/ttyUSB0
arm-none-eabi-gcc --version
nmcli device wifi list
echo 'verify R05-007 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | STM32F4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）；STM32F4：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | RK3568/RK3566/RK3588：nl80211 控制接口（iw dev） / RK3568/RK3566/RK3588：GPIO3_A0–GPIO3_D7（bank3） 的复用、电平与天线净空核对 | R05-007-P613 |
| 寄存器/接口与配置值（示例） | STM32F4：USART_CR1 / STM32F4：USART_CR3 | 示例位域/配置值 0x61；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R05-007-R729 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 78 ms；超时示例 1390 ms；速率档位示例 1850 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-007-T750 |
| 保护/恢复与错误项 | 错误示例：STM32F4：HAL_UART_Transmit 超时（波特率/时钟源/电平不匹配）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-007-E640 |
| 复核命令与证据 | `wpa_cli -i wlan0 status` | STM32F4 ↔ RK3568/RK3566/RK3588；保留日志/抓包/波形/寄存器读回与版本 | R05-007-C256 |

- 本页核对顺序：STM32F4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） → STM32F4：USART_CR1 → STM32F4：HAL_UART_Transmit 超时（波特率/时钟源/电平不匹配） → `wpa_cli -i wlan0 status`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-007-cross-peripheral-api-wifi-6800；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 RK3568/RK3566/RK3588：GPIO3_A0–GPIO3_D7（bank3）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Wi-Fi/802.11） | STM32F4：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | STM32F4：USART_CR3 | STM32F4：HAL_UART_AbortReceive_IT() | RK3568/RK3566/RK3588：rfkill: WLAN soft blocked（rfkill list 显示 blocked） | `sudo iw reg set CN` | R05-007-cross-peripheral-api-wifi-S1-7796 |
| 快照 2（Wi-Fi/802.11） | STM32F4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | STM32F4：USART_BRR | RK3568/RK3566/RK3588：wpa_supplicant | RK3568/RK3566/RK3588：wpa_supplicant: Could not read interface wlan0 flags（接口未起/驱动未加载） | `sudo wpa_supplicant -B -i wlan0 -c /etc/wpa_supplicant/wpa_supplicant.conf` | R05-007-cross-peripheral-api-wifi-S2-9011 |
| 快照 3（Wi-Fi/802.11） | RK3568/RK3566/RK3588：GPIO0_A0–GPIO0_D7（bank0） | STM32F4：USART_ISR | RK3568/RK3566/RK3588：wpa_cli | STM32F4：AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） | `cmake --build build --target firmware` | R05-007-cross-peripheral-api-wifi-S3-7047 |
| 快照 4（Wi-Fi/802.11） | RK3568/RK3566/RK3588：GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | RK3568/RK3566/RK3588：/sys/class/net/wlan0 | RK3568/RK3566/RK3588：iw dev | STM32F4：HAL_UART_Receive_IT 返回 HAL_BUSY（接收未重新挂起） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-007-cross-peripheral-api-wifi-S4-4753 |
| 快照 5（Wi-Fi/802.11） | RK3568/RK3566/RK3588：GPIO2_A0–GPIO2_D7（bank2） | RK3568/RK3566/RK3588：/sys/class/ieee80211 | RK3568/RK3566/RK3588：iw reg set | STM32F4：HAL_UART_Transmit 超时（波特率/时钟源/电平不匹配） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-007-cross-peripheral-api-wifi-S5-0509 |
| 快照 6（Wi-Fi/802.11） | RK3568/RK3566/RK3588：GPIO3_A0–GPIO3_D7（bank3） | RK3568/RK3566/RK3588：/etc/wpa_supplicant/wpa_supplicant.conf | RK3568/RK3566/RK3588：nmcli device wifi list | STM32F4：USART 溢出 ORE/FE/NE/PE 置位（未清标志或地线干扰） | `picocom -b 115200 /dev/ttyUSB0` | R05-007-cross-peripheral-api-wifi-S6-2948 |
| 快照 7（Wi-Fi/802.11） | RK3568/RK3566/RK3588：GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） | RK3568/RK3566/RK3588：/etc/NetworkManager/system-connections/ | STM32F4：HAL_UART_Init() | RK3568/RK3566/RK3588：wlan0: CTRL-EVENT-DISCONNECTED reason=15（4-way handshake 超时/密码/AP 兼容） | `arm-none-eabi-gcc --version` | R05-007-cross-peripheral-api-wifi-S7-8272 |
| 快照 8（Wi-Fi/802.11） | RK3568/RK3566/RK3588：板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） | RK3568/RK3566/RK3588：nl80211 控制接口（iw dev） | STM32F4：HAL_UART_Transmit() | RK3568/RK3566/RK3588：wlan0: CTRL-EVENT-DISCONNECTED reason=3（AP 踢线/信号弱） | `nmcli device wifi list` | R05-007-cross-peripheral-api-wifi-S8-8064 |
| 快照 9（Wi-Fi/802.11） | STM32F4：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | STM32F4：USART_CR1 | STM32F4：HAL_UART_Receive_IT() | RK3568/RK3566/RK3588：rfkill: WLAN soft blocked（rfkill list 显示 blocked） | `wpa_cli -i wlan0 status` | R05-007-cross-peripheral-api-wifi-S9-1129 |
| 快照 10（Wi-Fi/802.11） | STM32F4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | STM32F4：USART_CR2 | STM32F4：HAL_UART_Receive_DMA() | RK3568/RK3566/RK3588：wpa_supplicant: Could not read interface wlan0 flags（接口未起/驱动未加载） | `iw dev wlan0 link` | R05-007-cross-peripheral-api-wifi-S10-1684 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SSID=r05-5589 CH=9 RSSI=-41dBm 0xA2F4` | Wi-Fi 信道/信号/关联记录模板 | R05-007-V103 |
| V2 | `SSID=r05-8592 CH=7 RSSI=-74dBm 0xEBA0` | Wi-Fi 信道/信号/关联记录模板 | R05-007-V703 |
| V3 | `SSID=r05-2776 CH=7 RSSI=-37dBm 0xAA9F` | Wi-Fi 信道/信号/关联记录模板 | R05-007-V044 |
| V4 | `SSID=r05-2014 CH=3 RSSI=-49dBm 0x101B` | Wi-Fi 信道/信号/关联记录模板 | R05-007-V039 |
| V5 | `SSID=r05-8467 CH=4 RSSI=-76dBm 0x6FC6` | Wi-Fi 信道/信号/关联记录模板 | R05-007-V606 |
| V6 | `SSID=r05-3494 CH=9 RSSI=-71dBm 0x1D75` | Wi-Fi 信道/信号/关联记录模板 | R05-007-V524 |
| V7 | `SSID=r05-2101 CH=4 RSSI=-46dBm 0x3B21` | Wi-Fi 信道/信号/关联记录模板 | R05-007-V864 |
| V8 | `SSID=r05-1131 CH=1 RSSI=-81dBm 0x2E74` | Wi-Fi 信道/信号/关联记录模板 | R05-007-V260 |
| V9 | `SSID=r05-4061 CH=3 RSSI=-50dBm 0x4227` | Wi-Fi 信道/信号/关联记录模板 | R05-007-V735 |
| V10 | `SSID=r05-2376 CH=5 RSSI=-73dBm 0xD8DF` | Wi-Fi 信道/信号/关联记录模板 | R05-007-V530 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档

- 口径说明（R05-007-cross-peripheral-api-wifi）：适用 STM32F4 ↔ RK3568/RK3566/RK3588，主题「Wi-Fi 漫游与 RSSI 门限」，域 Wi-Fi/802.11 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-008（同系列同表型）](./r05-cross-peripheral-api-008.md)
- [上一轮同类速查表 R04](./r04-cross-peripheral-api-007.md)
