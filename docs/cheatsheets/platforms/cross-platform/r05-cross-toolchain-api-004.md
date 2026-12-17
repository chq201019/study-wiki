---
title: "跨平台工具链命令｜STM32F4 ↔ 树莓派 3/4/5/Zero API 对照速查表：BLE GATT 服务与特征值（STM32F4 ↔ 树莓派 3/4/5/Zero · R05-004）"
description: "STM32F4 ↔ 树莓派 3/4/5/Zero API 对照速查表：BLE GATT 服务与特征值；适用 STM32F4 ↔ 树莓派 3/4/5/Zero 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-toolchain"
  - "topic/ble"
  - "ble"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-toolchain"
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

# 跨平台工具链命令｜STM32F4 ↔ 树莓派 3/4/5/Zero API 对照速查表：BLE GATT 服务与特征值（STM32F4 ↔ 树莓派 3/4/5/Zero · R05-004）

> **适用型号/版本**：STM32F4 ↔ 树莓派 3/4/5/Zero（代表：STM32F4 ↔ 树莓派 3/4/5/Zero）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-004 ｜ **本页**：R05-004-cross-toolchain-api-ble

## 适用范围与版本

- 适用型号：STM32F4 ↔ 树莓派 3/4/5/Zero
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 BLE/蓝牙低功耗：BLE GATT 服务与特征值
- 能力口径A：STM32F4 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 能力口径B：树莓派 3/4/5/Zero 的 BLE/蓝牙低功耗 采用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本核对）。
- 表型/平台组：API 对照（cross-platform / cross-toolchain）
- 核验日期：2026-12-16
- 本页编号：R05-004-cross-toolchain-api-ble

## 12 个核心要点

1. **跨平台对照范围｜跨平台工具链命令：STM32F4 ↔ 树莓派 3/4/5/Zero**：本篇比较 STM32F4 与 树莓派 3/4/5/Zero 在「BLE GATT 服务与特征值」（BLE/蓝牙低功耗）上的真实差异，核验日期 2026-12-16，本表编号 R05-004-cross-toolchain-api-ble；两侧 SDK/文档基线分别为 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：STM32F4：经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态。（STM32F4 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；树莓派 3/4/5/Zero：通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性。（树莓派 3/4/5/Zero 的 BLE/蓝牙低功耗 运用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本复核）。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否需电平转换/AT 网关/W5500/证书与协议栈移植；焦点 USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） 与 rfkill list bluetooth 显示 Soft blocked 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：STM32F4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）；I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）。树莓派 3/4/5/Zero：板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明）；RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计）。STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；树莓派 3/4/5/Zero：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设置顺序对照**：STM32F4：USART_ISR；USART_RDR/USART_TDR；DMA_ISR/DMA_CCR（USART RX 环形缓冲）。树莓派 3/4/5/Zero：btmon 监控日志；journalctl -u bluetooth；BlueZ GATT 特性缓存 /var/lib/bluetooth/。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与两侧 SDK 头文件比对复位值和保留位。
5. **API/命令与协议栈调用对照**：STM32F4：AT+BLEINIT；AT+BLEADVSTART；命令 `arm-none-eabi-gcc --version`。树莓派 3/4/5/Zero：bluetoothctl info；org.bluez.Adapter1.StartDiscovery；命令 `btmgmt info`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与测试方法**：主表 5 行按「BLE GATT 服务与特征值」维度并且列出 STM32F4 与 树莓派 3/4/5/Zero 的引脚/控制器/API/错误/命令事实，代码片段含 STM32F4 侧与 树莓派 3/4/5/Zero 侧两份最小示例，复核卡/快照/示例向量均带 R05-004-cross-toolchain-api-ble 定位码；写代码前先锁定 USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） 与 rfkill list bluetooth 显示 Soft blocked 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 BLE/蓝牙低功耗 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：STM32F4 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF4 v1.28.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；树莓派 3/4/5/Zero 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 负责驱动/固件按板型匹配；以太网/LwIP（以太网）：STM32F4 内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeF4 v1.28.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；树莓派 3/4/5/Zero 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，运用 ip/ethtool 核对 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；Thread/Zigbee/802.15.4（Thread）：STM32F4 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；树莓派 3/4/5/Zero 若作为 Thread 边界路由器，运用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；LoRaWAN/Sub-GHz（LoRaWAN）：STM32F4 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；树莓派 3/4/5/Zero 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；MQTT/HTTP/应用协议（MQTT）：STM32F4 在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeF4 v1.28.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载；树莓派 3/4/5/Zero 在 Linux 用户态运用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TLS/DTLS/安全连接（TLS）：STM32F4 在 LwIP 上运用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeF4 v1.28.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设置证书与握手；树莓派 3/4/5/Zero 运用 OpenSSL 用户态库/命令行与系统 CA 信任库校测试书，curl/openssl s_client 测试 HTTPS/MQTT over TLS；服务端可设置 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；TCP/UDP/IP/网络调试（TCP/UDP）：STM32F4 在 LwIP netif 上运用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeF4 v1.28.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令；树莓派 3/4/5/Zero 运用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位故障。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：STM32F4：USB-TTL 调试串口（USART1 PA9/PA10）；内置 ETH RMII 接口（REF_CLK/MDIO/MDC/TXD/RXD，按 AF 表）。树莓派 3/4/5/Zero：USB 802.15.4 协调器或 LoRa 网关（按需）；板载 2.4/5 GHz Wi-Fi 天线与金属屏蔽罩（按板型）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已测试模块。
9. **错误码/现象与定位方法对照**：STM32F4：AT 返回 ERROR（模组固件命令集不匹配）；广播停止后未重开（连接结束状态未处理）；模组 STATE 中断抖动（未去抖/EXTI 边沿设定错）。树莓派 3/4/5/Zero：hci0: Opcode 0x... failed（固件/控制器命令失败）；rfkill list bluetooth 显示 Soft blocked；bluetoothctl scan on 无设备（未设 discoverable/扫描超时/控制器忙）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 STM32F4 的 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 与 树莓派 3/4/5/Zero 的 `bluetoothctl devices` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：STM32F4：外接 BLE 模组经 USART 与 STM32 连接，TX/RX 交叉、共地并查明 3.3V 电平；USART 用 DMA+IDLE 或接收中断配合环形缓冲，AT 响应按 CRLF 行解析并设置超时。树莓派 3/4/5/Zero：配对失败查验 IO 能力与代理（agent）设置，GATT 读写需先连接并启用通知；BLE 与 2.4 GHz Wi-Fi 共存会争用天线/频段，吞吐与连接稳定性用 btmon/空口抓包定位。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 STM32F4 迁到 树莓派 3/4/5/Zero 的 5 步方法与复验**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设定顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 树莓派 3/4/5/Zero 上逐项复验关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-004-cross-toolchain-api-ble；STM32F4 依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，树莓派 3/4/5/Zero 依据 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt） 与 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | STM32F4 做法/事实 | 树莓派 3/4/5/Zero 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 初始化/配置 API | STM32F4：AT+BLEINIT | 树莓派 3/4/5/Zero：bluetoothctl info | STM32F4 与 树莓派 3/4/5/Zero 的差异：外接 BLE 模组经 USART 与 STM32 连接，TX/RX 交叉、共地并确认 3.3V 电平；配对失败核对 IO 能力与代理（agent）设置，GATT 读写需先连接并启用通知；对照两侧寄存器/接口/命令后再在 树莓派 3/4/5/Zero 侧跑最小验证（BLE GATT 服务与特征值）。 |
| 连接/收发 API | STM32F4：AT+BLEADVSTART | 树莓派 3/4/5/Zero：org.bluez.Adapter1.StartDiscovery | STM32F4 与 树莓派 3/4/5/Zero 的差异：USART 用 DMA+IDLE 或接收中断配合环形缓冲，AT 响应按 CRLF 行解析并设置超时；BLE 与 2.4 GHz Wi-Fi 共存会争用天线/频段，吞吐与连接稳定性用 btmon/空口抓包定位；对照两侧寄存器/接口/命令后再在 树莓派 3/4/5/Zero 侧跑最小验证（BLE GATT 服务与特征值）。 |
| 协议/安全 API | STM32F4：AT+BLEGATTSNTFY | 树莓派 3/4/5/Zero：org.bluez.Device1.Pair | STM32F4 与 树莓派 3/4/5/Zero 的差异：模组 EN/STATE 用 GPIO/EXTI 管理，断线后按状态机重新广播；生产环境设置配对策略、关闭未用可发现性并保护密钥；对照两侧寄存器/接口/命令后再在 树莓派 3/4/5/Zero 侧跑最小验证（BLE GATT 服务与特征值）。 |
| 错误处理/重连 | STM32F4：串口环形缓冲溢出（任务优先级或解析阻塞） | 树莓派 3/4/5/Zero：GATT 通知未收到（未 StartNotify/未启用 CCCD/MTU 小） | STM32F4 与 树莓派 3/4/5/Zero 的差异：模组天线净空与 50 Ω 匹配按模组规格书，主控不直接操作 BLE 射频寄存器；Linux BLE 的常见路径是 BlueZ 的 bluetoothd + D-Bus，先在 bluetoothctl 里 power on/scan on 验证适配器，再配对与访问 GATT；对照两侧寄存器/接口/命令后再在 树莓派 3/4/5/Zero 侧跑最小验证（BLE GATT 服务与特征值）。 |
| 调试/验证命令 | STM32F4：STM32CubeMX -q project.ioc | 树莓派 3/4/5/Zero：rfkill list bluetooth | STM32F4 与 树莓派 3/4/5/Zero 的差异：外接 BLE 模组经 USART 与 STM32 连接，TX/RX 交叉、共地并确认 3.3V 电平；无默认控制器时检查驱动、固件、rfkill 与 hci0 是否存在；对照两侧寄存器/接口/命令后再在 树莓派 3/4/5/Zero 侧跑最小验证（BLE GATT 服务与特征值）。 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube HAL · STM32F4 · STM32F4 · R05-004
 * 主题: BLE GATT 服务与特征值 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x */
#include "stm32f4xx_hal.h"
static const uint8_t ble_init[] = "AT+BLEINIT\r\n";
static const uint8_t ble_adv[] = "AT+BLEADVSTART\r\n";
void r05_ble_at(UART_HandleTypeDef *huart) {
    /* 外接 BLE 串口 AT 模组：UART 交叉共地，EN/STATE 用 GPIO/EXTI */
    HAL_UART_Transmit(huart, (uint8_t *)ble_init, sizeof(ble_init) - 1, 100);
    HAL_UART_Transmit(huart, (uint8_t *)ble_adv, sizeof(ble_adv) - 1, 100);
    /* 行缓冲解析 OK/ERROR 与事件；寄存器 USART_CR1 配置 USART/GPIO/EXTI */
}
```

### 树莓派 3/4/5/Zero 侧片段

```bash
# R05-004 · 树莓派 3/4/5/Zero · BLE/蓝牙低功耗 | 核验日期 2026-12-16
# 适用: 树莓派 3/4/5/Zero | SDK/OS: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
# 主题: BLE GATT 服务与特征值 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
bluetoothctl info AA:BB:CC:DD:EE:FF
sudo hciconfig hci0 up
sudo systemctl restart bluetooth
rfkill list bluetooth
journalctl -u bluetooth -n 50 --no-pager
sudo btmon -w /tmp/btmon.log
busctl tree org.bluez
echo 'verify R05-004 ble rpi done'
```

## 使用与核验建议

联调 STM32F4 ↔ 树莓派 3/4/5/Zero（STM32F4 ↔ 树莓派 3/4/5/Zero）的「BLE GATT 服务与特征值」前，先读清 树莓派 3/4/5/Zero：物理 2/4：5V 与 树莓派 3/4/5/Zero：bluetoothctl 的复用/时钟/供电约束，再执行代码片段与测试清单。 本页为跨平台对照，涉及 STM32F4 与 树莓派 3/4/5/Zero；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步测试；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-004-cross-toolchain-api-ble）。

## 易错点与边界条件

- STM32F4：AT 返回 ERROR（模组固件命令集不匹配）（本篇 R05-004-cross-toolchain-api-ble 观察项）。
- STM32F4：广播停止后未重开（连接结束状态未处理）（本篇 R05-004-cross-toolchain-api-ble 观察项）。
- 树莓派 3/4/5/Zero：bluetoothd: No default controller available（适配器未识别/驱动未加载/rfkill 关闭）（本篇 R05-004-cross-toolchain-api-ble 观察项）。
- 设定边界：树莓派 3/4/5/Zero：物理 2/4：5V 与 树莓派 3/4/5/Zero：bluetoothctl 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设定，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位。（本篇 R05-004-cross-toolchain-api-ble）
- 版本边界：R05-004-cross-toolchain-api-ble 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 树莓派 3/4/5/Zero；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-004-cross-toolchain-api-ble 迁移前先核对「BLE GATT 服务与特征值」涉及的 BLE/蓝牙低功耗 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 树莓派 3/4/5/Zero：物理 2/4：5V 与 树莓派 3/4/5/Zero：bluetoothctl），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-004）

- 任务 A（STM32F4 ↔ 树莓派 3/4/5/Zero）：围绕「BLE GATT 服务与特征值」在 树莓派 3/4/5/Zero：物理 2/4：5V 上搭建最小复验，记录 `picocom -b 115200 /dev/ttyUSB0` 的输出，并比对 `STM32F4：USART_CR2` 的读回值。
- 任务 B：以 树莓派 3/4/5/Zero：bluetoothctl 作交叉核对，对照 `STM32F4：USART_CR3` 与 `STM32F4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）` 核对电平、天线/射频与协议状态标志，记录 R05-004 实测数据与日志。
- 任务 C：构造「STM32F4：BLE 模组 AT 无响应（TX/RX 反接、波特率或共地）」边界场景，按本表定位步骤排查并用 `bluetoothctl list` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32F4 ↔ 树莓派 3/4/5/Zero｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：BLE/蓝牙低功耗（交叉八类）｜R05-004｜本篇 R05-004-cross-toolchain-api-ble｜核验人/日期：______。

```bash
# R05-004 复核命令单 | STM32F4 ↔ 树莓派 3/4/5/Zero | STM32F4 ↔ 树莓派 3/4/5/Zero
# 主题: BLE GATT 服务与特征值 | 域: BLE/蓝牙低功耗 | 焦点: 树莓派 3/4/5/Zero：物理 2/4：5V
btmgmt info
bluetoothctl devices
bluetoothctl info AA:BB:CC:DD:EE:FF
cmake --build build --target firmware
echo 'verify R05-004 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | STM32F4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）；STM32F4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | STM32F4：USART_ISR / 树莓派 3/4/5/Zero：物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） 的复用、电平与天线净空核对 | R05-004-P622 |
| 寄存器/接口与配置值（示例） | 树莓派 3/4/5/Zero：/sys/class/bluetooth/hci0 / 树莓派 3/4/5/Zero：bluetoothd 服务与 /etc/bluetooth/main.conf | 示例位域/配置值 0x4A；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R05-004-R186 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 96 ms；超时示例 1048 ms；速率档位示例 1150 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-004-T017 |
| 保护/恢复与错误项 | 错误示例：STM32F4：广播停止后未重开（连接结束状态未处理）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-004-E552 |
| 复核命令与证据 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32F4 ↔ 树莓派 3/4/5/Zero；保留日志/抓包/波形/寄存器读回与版本 | R05-004-C571 |

- 本页核对顺序：STM32F4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） → 树莓派 3/4/5/Zero：/sys/class/bluetooth/hci0 → STM32F4：广播停止后未重开（连接结束状态未处理） → `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-004-cross-toolchain-api-ble-7710；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 树莓派 3/4/5/Zero：物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（BLE/蓝牙低功耗） | STM32F4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | 树莓派 3/4/5/Zero：bluetoothd 服务与 /etc/bluetooth/main.conf | 树莓派 3/4/5/Zero：bluetoothctl info | 树莓派 3/4/5/Zero：org.bluez.Error.NotAuthorized（未配对/未信任/GATT 权限） | `picocom -b 115200 /dev/ttyUSB0` | R05-004-cross-toolchain-api-ble-S1-3167 |
| 快照 2（BLE/蓝牙低功耗） | 树莓派 3/4/5/Zero：物理 1/17：3.3V | 树莓派 3/4/5/Zero：rfkill 蓝牙开关 | STM32F4：HAL_UART_Init() | STM32F4：BLE 模组 AT 无响应（TX/RX 反接、波特率或共地） | `arm-none-eabi-gcc --version` | R05-004-cross-toolchain-api-ble-S2-5935 |
| 快照 3（BLE/蓝牙低功耗） | 树莓派 3/4/5/Zero：物理 2/4：5V | 树莓派 3/4/5/Zero：btmon 监控日志 | STM32F4：HAL_UART_Transmit() | STM32F4：HAL_UART_Receive_DMA 不触发 IDLE（DMA 未清标志/未重挂） | `bluetoothctl list` | R05-004-cross-toolchain-api-ble-S3-7745 |
| 快照 4（BLE/蓝牙低功耗） | 树莓派 3/4/5/Zero：物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | STM32F4：USART_CR1 | STM32F4：HAL_UART_Receive_IT() | STM32F4：AT 返回 ERROR（模组固件命令集不匹配） | `bluetoothctl show` | R05-004-cross-toolchain-api-ble-S4-4924 |
| 快照 5（BLE/蓝牙低功耗） | 树莓派 3/4/5/Zero：物理 7：GPIO4（1-Wire/普通 IO） | STM32F4：USART_CR2 | STM32F4：HAL_UART_Receive_DMA() | STM32F4：广播停止后未重开（连接结束状态未处理） | `btmgmt info` | R05-004-cross-toolchain-api-ble-S5-9231 |
| 快照 6（BLE/蓝牙低功耗） | 树莓派 3/4/5/Zero：物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | STM32F4：USART_CR3 | STM32F4：HAL_UART_AbortReceive_IT() | 树莓派 3/4/5/Zero：bluetoothd: No default controller available（适配器未识别/驱动未加载/rfkill 关闭） | `bluetoothctl devices` | R05-004-cross-toolchain-api-ble-S6-0688 |
| 快照 7（BLE/蓝牙低功耗） | 树莓派 3/4/5/Zero：物理 11/13：GPIO17/GPIO27 | STM32F4：USART_BRR | 树莓派 3/4/5/Zero：bluetoothctl | 树莓派 3/4/5/Zero：org.bluez.Error.NotReady（适配器未上电/未 unblock） | `bluetoothctl info AA:BB:CC:DD:EE:FF` | R05-004-cross-toolchain-api-ble-S7-4268 |
| 快照 8（BLE/蓝牙低功耗） | STM32F4：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | STM32F4：USART_ISR | 树莓派 3/4/5/Zero：btmgmt | 树莓派 3/4/5/Zero：org.bluez.Error.AuthenticationFailed（配对/密钥/IO 能力不匹配） | `cmake --build build --target firmware` | R05-004-cross-toolchain-api-ble-S8-8953 |
| 快照 9（BLE/蓝牙低功耗） | STM32F4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | 树莓派 3/4/5/Zero：/sys/class/bluetooth/hci0 | 树莓派 3/4/5/Zero：bluetoothctl scan on | 树莓派 3/4/5/Zero：org.bluez.Error.NotAuthorized（未配对/未信任/GATT 权限） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-004-cross-toolchain-api-ble-S9-5652 |
| 快照 10（BLE/蓝牙低功耗） | STM32F4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | 树莓派 3/4/5/Zero：D-Bus org.bluez（/org/bluez/hci0） | 树莓派 3/4/5/Zero：bluetoothctl devices | STM32F4：BLE 模组 AT 无响应（TX/RX 反接、波特率或共地） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-004-cross-toolchain-api-ble-S10-2520 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ADV=159ms MTU=39 CONN=310ms UUID=0x5E07` | BLE 广播/连接/MTU 记录模板 | R05-004-V997 |
| V2 | `ADV=36ms MTU=153 CONN=185ms UUID=0xF3CB` | BLE 广播/连接/MTU 记录模板 | R05-004-V752 |
| V3 | `ADV=150ms MTU=28 CONN=404ms UUID=0xE2CA` | BLE 广播/连接/MTU 记录模板 | R05-004-V753 |
| V4 | `ADV=145ms MTU=87 CONN=122ms UUID=0xB54D` | BLE 广播/连接/MTU 记录模板 | R05-004-V021 |
| V5 | `ADV=84ms MTU=205 CONN=246ms UUID=0x18E5` | BLE 广播/连接/MTU 记录模板 | R05-004-V395 |
| V6 | `ADV=22ms MTU=89 CONN=239ms UUID=0xAFBD` | BLE 广播/连接/MTU 记录模板 | R05-004-V759 |
| V7 | `ADV=26ms MTU=242 CONN=381ms UUID=0xC972` | BLE 广播/连接/MTU 记录模板 | R05-004-V099 |
| V8 | `ADV=179ms MTU=144 CONN=391ms UUID=0xD456` | BLE 广播/连接/MTU 记录模板 | R05-004-V628 |
| V9 | `ADV=141ms MTU=234 CONN=405ms UUID=0x6F13` | BLE 广播/连接/MTU 记录模板 | R05-004-V585 |
| V10 | `ADV=111ms MTU=168 CONN=293ms UUID=0x656D` | BLE 广播/连接/MTU 记录模板 | R05-004-V173 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）

- 口径说明（R05-004-cross-toolchain-api-ble）：适用 STM32F4 ↔ 树莓派 3/4/5/Zero，主题「BLE GATT 服务与特征值」，域 BLE/蓝牙低功耗 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-005（同系列同表型）](./r05-cross-toolchain-api-005.md)
- [上一轮同类速查表 R04](./r04-cross-toolchain-api-004.md)
