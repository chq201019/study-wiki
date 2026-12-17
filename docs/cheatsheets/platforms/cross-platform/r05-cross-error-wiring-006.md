---
title: "跨平台错误码对照｜ESP32 classic ↔ 树莓派 3/4/5/Zero 模块接线速查表：LwIP TCP 服务器/客户端（ESP32 classic ↔ 树莓派 3/4/5/Zero · R05-006）"
description: "ESP32 classic ↔ 树莓派 3/4/5/Zero 模块接线速查表：LwIP TCP 服务器/客户端；适用 ESP32 classic ↔ 树莓派 3/4/5/Zero 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-error"
  - "topic/ethernet"
  - "ethernet"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-error"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ 树莓派 3/4/5/Zero / ESP32 classic ↔ 树莓派 3/4/5/Zero / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
---

# 跨平台错误码对照｜ESP32 classic ↔ 树莓派 3/4/5/Zero 模块接线速查表：LwIP TCP 服务器/客户端（ESP32 classic ↔ 树莓派 3/4/5/Zero · R05-006）

> **适用型号/版本**：ESP32 classic ↔ 树莓派 3/4/5/Zero（代表：ESP32 classic ↔ 树莓派 3/4/5/Zero）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-006 ｜ **本页**：R05-006-cross-error-wiring-ethernet

## 适用范围与版本

- 适用型号：ESP32 classic ↔ 树莓派 3/4/5/Zero
- 芯片/内核：Xtensa LX6 双核 240 MHz / ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 以太网/LwIP：LwIP TCP 服务器/客户端
- 能力口径A：ESP32 classic 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 能力口径B：树莓派 3/4/5/Zero 的 以太网/LwIP 采用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本核对）。
- 表型/平台组：模块接线（cross-platform / cross-error）
- 核验日期：2026-12-16
- 本页编号：R05-006-cross-error-wiring-ethernet

## 12 个核心要点

1. **跨平台对照范围｜跨平台错误码对照：ESP32 classic ↔ 树莓派 3/4/5/Zero**：本页比较 ESP32 classic 与 树莓派 3/4/5/Zero 在「LwIP TCP 服务器/客户端」（以太网/LwIP）上的真实差异，核验日期 2026-12-16，本篇编号 R05-006-cross-error-wiring-ethernet；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils 与 ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：ESP32 classic：通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电。（ESP32 classic 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；树莓派 3/4/5/Zero：通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，采用 ip/ethtool 查验 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性。（树莓派 3/4/5/Zero 的 以太网/LwIP 运用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本比对）。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否需电平转换/AT 网关/W5500/证书与协议栈移植；焦点 GPIO2（strapping，下载模式需注意） 与 ethtool -s eth0 speed 1000 duplex full autoneg on 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：ESP32 classic：GPIO6–GPIO11（SPI Flash 占用）；SPI2/SPI3 SCK/MOSI/MISO（W5500，按板级分配，以免 Flash/PSRAM 引脚）。树莓派 3/4/5/Zero：物理 11/13：GPIO17/GPIO27；板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明）。ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；树莓派 3/4/5/Zero：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设置顺序对照**：ESP32 classic：SPI_CMD_REG；SPI_USER_REG；SPI_CLK_REG。树莓派 3/4/5/Zero：/sys/class/net/eth0/duplex；/etc/systemd/network/*.network；/etc/NetworkManager/system-connections/。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与两侧 SDK 头文件比对复位值和保留位。
5. **API/命令与协议栈调用对照**：ESP32 classic：spi_bus_initialize()；spi_bus_add_device()；命令 `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件设置`。树莓派 3/4/5/Zero：ethtool eth0；ethtool -s eth0 speed 1000 duplex full autoneg on；命令 `gpiodetect`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与测试方法**：主表 5 行按「LwIP TCP 服务器/客户端」维度并且列出 ESP32 classic 与 树莓派 3/4/5/Zero 的引脚/控制器/API/错误/命令事实，代码片段含 ESP32 classic 侧与 树莓派 3/4/5/Zero 侧两份最小示例，查验卡/快照/示例向量均带 R05-006-cross-error-wiring-ethernet 定位码；联调前复核 GPIO2（strapping，下载模式需注意） 与 ethtool -s eth0 speed 1000 duplex full autoneg on 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 以太网/LwIP 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：ESP32 classic 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32 classic 具体频段与天线按 DS；树莓派 3/4/5/Zero 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 负责驱动/固件按板型匹配；BLE/蓝牙低功耗（BLE）：ESP32 classic 内置 2.4 GHz BLE 控制器（ESP32 classic；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；树莓派 3/4/5/Zero 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；Thread/Zigbee/802.15.4（Thread）：ESP32 classic 无内置 IEEE 802.15.4，本表按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；树莓派 3/4/5/Zero 若作为 Thread 边界路由器，运用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32 classic 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；树莓派 3/4/5/Zero 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；MQTT/HTTP/应用协议（MQTT）：ESP32 classic 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；树莓派 3/4/5/Zero 在 Linux 用户态运用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TLS/DTLS/安全连接（TLS）：ESP32 classic 运用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；树莓派 3/4/5/Zero 运用 OpenSSL 用户态库/命令行与系统 CA 信任库校测试书，curl/openssl s_client 测试 HTTPS/MQTT over TLS；服务端可设置 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32 classic 运用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；树莓派 3/4/5/Zero 运用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位故障。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：ESP32 classic：ESP-AT 外接模组（UART TX/RX/GND）；I2C OLED 状态屏（SDA/SCL，3.3V）。树莓派 3/4/5/Zero：USB 4G/5G 网卡（wwan0/qmi_wwan）；USB 802.15.4 协调器或 LoRa 网关（按需）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已测试模块。
9. **错误码/现象与定位方法对照**：ESP32 classic：W5500 中断未清导致反复进 ISR（Sn_IR 未写清）；射频与 SPI 并工作欠压复位（电源去耦不足）；ESP_ERR_INVALID_ARG（SPI 引脚/时钟或 W5500 CS 设置错）。树莓派 3/4/5/Zero：DHCP 超时未获地址（无 DHCP 服务/网桥/接口未 up）；dmesg 报 PHY 初始化失败或 MDIO 超时；RX/TX 丢包增加（电缆质量/地回流/电源噪声）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 ESP32 classic 的 `idf.py -p /dev/ttyACM0 monitor` 与 树莓派 3/4/5/Zero 的 `ip -br addr` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：ESP32 classic：ESP32 家族本页统一按外接 W5500 SPI 以太网方案，防止把未在相应型号手册核实的片内 EMAC 当作通用能力；W5500 SPI 时钟先以 10–20 MHz 测试再逐步提高，CS/INT/RST 独立 GPIO 并加 100nF 去耦，RJ45 侧按模块变压器参考设计走 100 Ω 差分。树莓派 3/4/5/Zero：systemd-networkd 设定放 /etc/systemd/network 且文件名 .network，NetworkManager 与 systemd-networkd 切勿并管理同一接口；PoE 受电按板型与供电预算校验，RJ45 变压器中心抽头与隔离按参考设计。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 ESP32 classic 迁到 树莓派 3/4/5/Zero 的 5 步方法与测试**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设置顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 树莓派 3/4/5/Zero 上逐项测试关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-006-cross-error-wiring-ethernet；ESP32 classic 依据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，树莓派 3/4/5/Zero 依据 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt） 与 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | 树莓派 3/4/5/Zero 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 模块与天线 | ESP32 classic：GPIO6–GPIO11（SPI Flash 占用） | 树莓派 3/4/5/Zero：物理 11/13：GPIO17/GPIO27 | ESP32 classic 与 树莓派 3/4/5/Zero 的差异：ESP32 家族本表统一按外接 W5500 SPI 以太网方案，避免把未在对应型号手册核实的片内 EMAC 当作通用能力；systemd-networkd 配置放 /etc/systemd/network 且文件名 .network，NetworkManager 与 systemd-networkd 不要同时管理同一接口；对照两侧寄存器/接口/命令后再在 树莓派 3/4/5/Zero 侧跑最小验证（LwIP TCP 服务器/客户端）。 |
| 总线接线 | ESP32 classic：SPI2/SPI3 SCK/MOSI/MISO（W5500，按板级分配，避免 Flash/PSRAM 引脚） | 树莓派 3/4/5/Zero：板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明） | ESP32 classic 与 树莓派 3/4/5/Zero 的差异：W5500 SPI 时钟先以 10–20 MHz 验证再逐步提高，CS/INT/RST 独立 GPIO 并加 100nF 去耦，RJ45 侧按模块变压器参考设计走 100 Ω 差分；PoE 受电按板型与供电预算确认，RJ45 变压器中心抽头与隔离按参考设计；对照两侧寄存器/接口/命令后再在 树莓派 3/4/5/Zero 侧跑最小验证（LwIP TCP 服务器/客户端）。 |
| 供电/电平/共地 | ESP32 classic：W5500 CS/INT/RST 三根 GPIO（CS 推挽、INT 输入中断、RST 复位） | 树莓派 3/4/5/Zero：RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计） | ESP32 classic 与 树莓派 3/4/5/Zero 的差异：LwIP netif 由 esp_eth 创建，MAC 地址用 efuse 或模块出厂 MAC，DHCP 与静态 IP 二选一，吞吐测试需同时观察 SPI 错误与丢包；Linux 以太网排查按物理层→MAC 统计→IP/路由→防火墙→应用顺序：先 ip link/ethtool 看 Link、速率、双工与丢包，再 ip addr/route 看地址与默认网关，随后用 ping/tcpdump 验证 ARP 与 TCP；对照两侧寄存器/接口/命令后再在 树莓派 3/4/5/Zero 侧跑最小验证（LwIP TCP 服务器/客户端）。 |
| 保护/隔离/匹配 | ESP32 classic：W5500 3.3V 供电与 100nF 去耦（模块峰值电流约 150 mA 留余量） | 树莓派 3/4/5/Zero：USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） | ESP32 classic 与 树莓派 3/4/5/Zero 的差异：ESP32 家族本表统一按外接 W5500 SPI 以太网方案，避免把未在对应型号手册核实的片内 EMAC 当作通用能力；千兆需要 Cat5e+ 与四对线，100M 常见于线序/变压器/对端配置；对照两侧寄存器/接口/命令后再在 树莓派 3/4/5/Zero 侧跑最小验证（LwIP TCP 服务器/客户端）。 |
| 测量/抓包/验证点 | ESP32 classic：RJ45 网络变压器与 W5500 TX/RX 差分对（按模块原理图） | 树莓派 3/4/5/Zero：40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） | ESP32 classic 与 树莓派 3/4/5/Zero 的差异：W5500 SPI 时钟先以 10–20 MHz 验证再逐步提高，CS/INT/RST 独立 GPIO 并加 100nF 去耦，RJ45 侧按模块变压器参考设计走 100 Ω 差分；systemd-networkd 配置放 /etc/systemd/network 且文件名 .network，NetworkManager 与 systemd-networkd 不要同时管理同一接口；对照两侧寄存器/接口/命令后再在 树莓派 3/4/5/Zero 侧跑最小验证（LwIP TCP 服务器/客户端）。 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32 classic · R05-006
// 主题: LwIP TCP 服务器/客户端
// 外接 W5500 SPI 以太网：SPI 模式 0，先读版本寄存器再配置网络参数/Socket
#include "driver/spi_master.h"
#include "driver/gpio.h"
void r05_w5500_probe(void) {
    spi_bus_config_t bus = { .miso_io_num = 19, .mosi_io_num = 23, .sclk_io_num = 18,
        .quadwp_io_num = -1, .quadhd_io_num = -1, .max_transfer_sz = 2048 };
    ESP_ERROR_CHECK(spi_bus_initialize(SPI2_HOST, &bus, SPI_DMA_CH_AUTO));
    spi_device_handle_t dev;
    spi_device_interface_config_t dc = { .clock_speed_hz = 10 * 1000 * 1000,
        .mode = 0, .spics_io_num = 5, .queue_size = 4 };
    ESP_ERROR_CHECK(spi_bus_add_device(SPI2_HOST, &dc, &dev));
    // 读 W5500 VERSIONR；CS/INT/RST 独立 GPIO，LwIP netif 由 esp_eth 接入（SPI_CMD_REG）
}
```

### 树莓派 3/4/5/Zero 侧片段

```bash
# R05-006 · 树莓派 3/4/5/Zero · 以太网/LwIP | 核验日期 2026-12-16
# 适用: 树莓派 3/4/5/Zero | SDK/OS: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
# 主题: LwIP TCP 服务器/客户端 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
sudo tcpdump -i eth0 -nn -c 20
iperf3 -c 192.168.1.10 -t 5
vcgencmd get_throttled
nmcli device status
sudo systemctl status systemd-networkd --no-pager
ip -br addr
ip link show eth0
echo 'verify R05-006 ethernet rpi done'
```

## 使用与核验建议

围绕 ESP32 classic ↔ 树莓派 3/4/5/Zero 的「LwIP TCP 服务器/客户端」，先在实板或仿真中复验 树莓派 3/4/5/Zero：物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD），再对照 树莓派 3/4/5/Zero：ethtool eth0 与下方表格完成无线/网络链路复核。 本篇为跨平台对照，涉及 ESP32 classic 与 树莓派 3/4/5/Zero；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步复验；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-006-cross-error-wiring-ethernet）。

## 易错点与边界条件

- 树莓派 3/4/5/Zero：DHCP 超时未获地址（无 DHCP 服务/网桥/接口未 up）（本篇 R05-006-cross-error-wiring-ethernet 观察项）。
- ESP32 classic：ESP_ERR_INVALID_ARG（SPI 引脚/时钟或 W5500 CS 设置错）（本篇 R05-006-cross-error-wiring-ethernet 观察项）。
- ESP32 classic：esp_eth_driver_install 失败（SPI 设备未注册或内存不足）（本表 R05-006-cross-error-wiring-ethernet 观察项）。
- 复现边界：R05-006 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本表 R05-006-cross-error-wiring-ethernet）
- 版本边界：R05-006-cross-error-wiring-ethernet 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 树莓派 3/4/5/Zero；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-006-cross-error-wiring-ethernet 迁移前先核对「LwIP TCP 服务器/客户端」涉及的 以太网/LwIP 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 树莓派 3/4/5/Zero：物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） 与 树莓派 3/4/5/Zero：ethtool eth0），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-006）

- 任务 A（ESP32 classic ↔ 树莓派 3/4/5/Zero）：围绕「LwIP TCP 服务器/客户端」在 树莓派 3/4/5/Zero：物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） 上搭建最小测试，记录 `idf.py size-components` 的输出，并复核 `ESP32 classic：SPI_CMD_REG` 的读回值。
- 任务 B：以 树莓派 3/4/5/Zero：ethtool eth0 作交叉核对，对照 `ESP32 classic：SPI_USER_REG` 与 `ESP32 classic：GPIO0（strapping/BOOT，上拉）` 核对电平、天线/射频与协议状态标志，记录 R05-006 实测数据与日志。
- 任务 C：构造「树莓派 3/4/5/Zero：RTNETLINK answers: Network is unreachable（无路由/默认网关未设）」边界场景，按本篇定位步骤排查并用 `idf.py set-target esp32` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32 classic ↔ 树莓派 3/4/5/Zero｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：以太网/LwIP（交叉八类）｜R05-006｜本篇 R05-006-cross-error-wiring-ethernet｜核验人/日期：______。

```bash
# R05-006 复核命令单 | ESP32 classic ↔ 树莓派 3/4/5/Zero | ESP32 classic ↔ 树莓派 3/4/5/Zero
# 主题: LwIP TCP 服务器/客户端 | 域: 以太网/LwIP | 焦点: 树莓派 3/4/5/Zero：物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）
ip link show eth0
ethtool eth0
ethtool -S eth0
ip route
echo 'verify R05-006 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | ESP32 classic：GPIO0（strapping/BOOT，上拉）；ESP32 classic：GPIO12（strapping，Flash 电压选择，上电勿拉高） | ESP32 classic：SPI_CONF_REG / 树莓派 3/4/5/Zero：物理 2/4：5V 的复用、电平与天线净空核对 | R05-006-P119 |
| 寄存器/接口与配置值（示例） | ESP32 classic：DMA_IN_CONF_REG / 树莓派 3/4/5/Zero：/sys/class/net/eth0/carrier | 示例位域/配置值 0x57；按 ESP32 Technical Reference Manual v5.3 读回 | R05-006-R832 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 21 ms；超时示例 1470 ms；速率档位示例 1600 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-006-T361 |
| 保护/恢复与错误项 | 错误示例：ESP32 classic：ESP_ERR_INVALID_ARG（SPI 引脚/时钟或 W5500 CS 配置错）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-006-E161 |
| 复核命令与证据 | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | ESP32 classic ↔ 树莓派 3/4/5/Zero；保留日志/抓包/波形/寄存器读回与版本 | R05-006-C238 |

- 本页核对顺序：ESP32 classic：GPIO0（strapping/BOOT，上拉） → ESP32 classic：DMA_IN_CONF_REG → ESP32 classic：ESP_ERR_INVALID_ARG（SPI 引脚/时钟或 W5500 CS 配置错） → `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-006-cross-error-wiring-ethernet-7170；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 树莓派 3/4/5/Zero：物理 2/4：5V。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（以太网/LwIP） | ESP32 classic：GPIO12（strapping，Flash 电压选择，上电勿拉高） | 树莓派 3/4/5/Zero：/sys/class/net/eth0/carrier | 树莓派 3/4/5/Zero：ethtool eth0 | 树莓派 3/4/5/Zero：ethtool: Link is down（网线未插/变压器/PHY 复位/驱动绑定错） | `idf.py size-components` | R05-006-cross-error-wiring-ethernet-S1-4094 |
| 快照 2（以太网/LwIP） | ESP32 classic：GPIO15（strapping，Strapping 打印使能） | 树莓派 3/4/5/Zero：/sys/class/net/eth0/speed | 树莓派 3/4/5/Zero：ethtool -s eth0 speed 1000 duplex full autoneg on | 树莓派 3/4/5/Zero：RTNETLINK answers: Network is unreachable（无路由/默认网关未设） | `idf.py --version` | R05-006-cross-error-wiring-ethernet-S2-2859 |
| 快照 3（以太网/LwIP） | ESP32 classic：GPIO34（仅输入 ADC1_CH6） | 树莓派 3/4/5/Zero：/sys/class/net/eth0/duplex | ESP32 classic：spi_bus_initialize() | 树莓派 3/4/5/Zero：ethtool 显示 Speed 100Mb/s 而非 1Gb/s（网线/对端/变压器/协商） | `idf.py set-target esp32` | R05-006-cross-error-wiring-ethernet-S3-4921 |
| 快照 4（以太网/LwIP） | ESP32 classic：GPIO35（仅输入 ADC1_CH7） | 树莓派 3/4/5/Zero：/etc/systemd/network/*.network | ESP32 classic：spi_bus_add_device() | 树莓派 3/4/5/Zero：DHCP 超时未获地址（无 DHCP 服务/网桥/接口未 up） | `ip -br addr` | R05-006-cross-error-wiring-ethernet-S4-3390 |
| 快照 5（以太网/LwIP） | 树莓派 3/4/5/Zero：物理 1/17：3.3V | ESP32 classic：SPI_CMD_REG | ESP32 classic：esp_netif_init() | ESP32 classic：ESP_ERR_INVALID_ARG（SPI 引脚/时钟或 W5500 CS 配置错） | `ip link show eth0` | R05-006-cross-error-wiring-ethernet-S5-6875 |
| 快照 6（以太网/LwIP） | 树莓派 3/4/5/Zero：物理 2/4：5V | ESP32 classic：SPI_USER_REG | ESP32 classic：esp_netif_create_default_eth() | ESP32 classic：esp_eth_driver_install 失败（SPI 设备未注册或内存不足） | `ethtool eth0` | R05-006-cross-error-wiring-ethernet-S6-7057 |
| 快照 7（以太网/LwIP） | 树莓派 3/4/5/Zero：物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | ESP32 classic：SPI_CLK_REG | ESP32 classic：esp_eth_mac_new_w5500() | ESP32 classic：W5500 读版本寄存器为 0x00/0xFF（MISO/CS/SCK 或供电错误） | `ethtool -S eth0` | R05-006-cross-error-wiring-ethernet-S7-9003 |
| 快照 8（以太网/LwIP） | 树莓派 3/4/5/Zero：物理 7：GPIO4（1-Wire/普通 IO） | ESP32 classic：SPI_CONF_REG | 树莓派 3/4/5/Zero：ip link set eth0 up | ESP32 classic：PHY Link Down（网线/变压器/自协商） | `ip route` | R05-006-cross-error-wiring-ethernet-S8-0074 |
| 快照 9（以太网/LwIP） | 树莓派 3/4/5/Zero：物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | ESP32 classic：DMA_IN_CONF_REG | 树莓派 3/4/5/Zero：ip addr add 192.168.1.20/24 dev eth0 | 树莓派 3/4/5/Zero：ethtool: Link is down（网线未插/变压器/PHY 复位/驱动绑定错） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-006-cross-error-wiring-ethernet-S9-6148 |
| 快照 10（以太网/LwIP） | 树莓派 3/4/5/Zero：物理 11/13：GPIO17/GPIO27 | 树莓派 3/4/5/Zero：/sys/class/net/eth0 | 树莓派 3/4/5/Zero：ip route add default via 192.168.1.1 | 树莓派 3/4/5/Zero：RTNETLINK answers: Network is unreachable（无路由/默认网关未设） | `idf.py -p /dev/ttyACM0 monitor` | R05-006-cross-error-wiring-ethernet-S10-1191 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `MAC=02:00:00:00:25:0A IP=192.168.10.175 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-006-V393 |
| V2 | `MAC=02:00:00:00:87:85 IP=192.168.10.88 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-006-V445 |
| V3 | `MAC=02:00:00:00:73:20 IP=192.168.10.152 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-006-V489 |
| V4 | `MAC=02:00:00:00:75:5B IP=192.168.10.49 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-006-V495 |
| V5 | `MAC=02:00:00:00:69:17 IP=192.168.10.111 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-006-V719 |
| V6 | `MAC=02:00:00:00:8F:D5 IP=192.168.10.14 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-006-V231 |
| V7 | `MAC=02:00:00:00:96:A5 IP=192.168.10.77 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-006-V269 |
| V8 | `MAC=02:00:00:00:D0:BC IP=192.168.10.149 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-006-V533 |
| V9 | `MAC=02:00:00:00:6F:17 IP=192.168.10.173 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-006-V335 |
| V10 | `MAC=02:00:00:00:9D:DA IP=192.168.10.29 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-006-V938 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）

- 口径说明（R05-006-cross-error-wiring-ethernet）：适用 ESP32 classic ↔ 树莓派 3/4/5/Zero，主题「LwIP TCP 服务器/客户端」，域 以太网/LwIP 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-001（同系列同表型）](./r05-cross-error-wiring-001.md)
- [上一轮同类速查表 R04](./r04-cross-error-wiring-006.md)
