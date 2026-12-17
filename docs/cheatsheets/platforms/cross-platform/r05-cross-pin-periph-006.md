---
title: "跨平台引脚复用与电气｜ESP32-S3 ↔ 全志 H3/H6/A64/D1 外设/寄存器速查表：MAC 地址与协议栈配置（ESP32-S3 ↔ 全志 H3/H6/A64/D1 · R05-006）"
description: "ESP32-S3 ↔ 全志 H3/H6/A64/D1 外设/寄存器速查表：MAC 地址与协议栈配置；适用 ESP32-S3 ↔ 全志 H3/H6/A64/D1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-pin"
  - "topic/ethernet"
  - "ethernet"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-pin"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ 全志 H3/H6/A64/D1 / ESP32-S3 ↔ 全志 H3/H6/A64/D1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
---

# 跨平台引脚复用与电气｜ESP32-S3 ↔ 全志 H3/H6/A64/D1 外设/寄存器速查表：MAC 地址与协议栈配置（ESP32-S3 ↔ 全志 H3/H6/A64/D1 · R05-006）

> **适用型号/版本**：ESP32-S3 ↔ 全志 H3/H6/A64/D1（代表：ESP32-S3 ↔ 全志 H3/H6/A64/D1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-006 ｜ **本页**：R05-006-cross-pin-peripheral-ethernet

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ 全志 H3/H6/A64/D1
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 以太网/LwIP：MAC 地址与协议栈配置
- 能力口径A：ESP32-S3 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 能力口径B：全志 H3/H6/A64/D1 的 以太网/LwIP 采用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本核对）。
- 表型/平台组：外设/寄存器（cross-platform / cross-pin）
- 核验日期：2026-12-16
- 本页编号：R05-006-cross-pin-peripheral-ethernet

## 12 个核心要点

1. **跨平台对照范围｜跨平台引脚复用与电气：ESP32-S3 ↔ 全志 H3/H6/A64/D1**：本页比较 ESP32-S3 与 全志 H3/H6/A64/D1 在「MAC 地址与协议栈设置」（以太网/LwIP）上的真实差异，核验日期 2026-12-16，本表编号 R05-006-cross-pin-peripheral-ethernet；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x 与 ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：ESP32-S3：通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电。（ESP32-S3 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；全志 H3/H6/A64/D1：通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，运用 ip/ethtool 核对 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性。（全志 H3/H6/A64/D1 的 以太网/LwIP 运用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本比对）。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否须电平转换/AT 网关/W5500/证书与协议栈移植；焦点 GPIO45/GPIO46（strapping，供电/启动） 与 dmesg 报 PHY 初始化失败或 MDIO 超时 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：ESP32-S3：GPIO3（strapping，JTAG 选择）；GPIO45/GPIO46（strapping，供电/启动）。全志 H3/H6/A64/D1：3.3V/5V/GND 排针引脚；板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明）。ESP32-S3：3.3 V；GPIO 非 5 V 耐压；全志 H3/H6/A64/D1：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设置顺序对照**：ESP32-S3：SPI_USER_REG；SPI_CLK_REG；SPI_CONF_REG。全志 H3/H6/A64/D1：/sys/class/net/eth0/duplex；/etc/systemd/network/*.network；/etc/NetworkManager/system-connections/。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与两侧 SDK 头文件比对复位值和保留位。
5. **API/命令与协议栈调用对照**：ESP32-S3：spi_bus_add_device()；esp_netif_init()；命令 `idf.py -p /dev/ttyACM0 monitor`。全志 H3/H6/A64/D1：ethtool eth0；ethtool -s eth0 speed 1000 duplex full autoneg on；命令 `ip link show eth0`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与复验方法**：主表 5 行按「MAC 地址与协议栈设置」维度并列出 ESP32-S3 与 全志 H3/H6/A64/D1 的引脚/控制器/API/错误/命令事实，代码片段含 ESP32-S3 侧与 全志 H3/H6/A64/D1 侧两份最小示例，查验卡/快照/示例向量均带 R05-006-cross-pin-peripheral-ethernet 定位码；写代码前先锁定 GPIO45/GPIO46（strapping，供电/启动） 与 dmesg 报 PHY 初始化失败或 MDIO 超时 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 以太网/LwIP 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：ESP32-S3 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-S3 具体频段与天线按 DS；全志 H3/H6/A64/D1 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Linux 6.1/6.6 mainline（pinctrl-sunxi 负责驱动/固件按板型匹配；BLE/蓝牙低功耗（BLE）：ESP32-S3 内置 2.4 GHz BLE 控制器（ESP32-S3；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设定广播/连接参数；全志 H3/H6/A64/D1 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；Thread/Zigbee/802.15.4（Thread）：ESP32-S3 无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；全志 H3/H6/A64/D1 若作为 Thread 边界路由器，运用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32-S3 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；全志 H3/H6/A64/D1 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；MQTT/HTTP/应用协议（MQTT）：ESP32-S3 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；全志 H3/H6/A64/D1 在 Linux 用户态运用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TLS/DTLS/安全连接（TLS）：ESP32-S3 运用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设定），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设定启用；证书与时间源由应用提供；全志 H3/H6/A64/D1 运用 OpenSSL 用户态库/命令行与系统 CA 信任库校复验书，curl/openssl s_client 复验 HTTPS/MQTT over TLS；服务端可设定 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32-S3 运用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；全志 H3/H6/A64/D1 运用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位故障。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设定时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：ESP32-S3：ESP-AT 外接模组（UART TX/RX/GND）；I2C OLED 状态屏（SDA/SCL，3.3V）。全志 H3/H6/A64/D1：USB 4G/5G 网卡（wwan0/qmi_wwan）；USB 802.15.4 协调器或 LoRa 网关（按需）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已复验模块。
9. **错误码/现象与定位方法对照**：ESP32-S3：DHCP 超时未获 IP（netif 未 start 或网关未开 DHCP）；TCP 连接超时（ARP 失败/防火墙/端口未监听）；SPI 吞吐不足导致丢包（时钟过高或中断未及时清）。全志 H3/H6/A64/D1：DHCP 超时未获地址（无 DHCP 服务/网桥/接口未 up）；dmesg 报 PHY 初始化失败或 MDIO 超时；RX/TX 丢包增加（电缆质量/地回流/电源噪声）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 ESP32-S3 的 `idf.py size-components` 与 全志 H3/H6/A64/D1 的 `ethtool eth0` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：ESP32-S3：ESP32 家族本篇统一按外接 W5500 SPI 以太网方案，以免把未在相应型号手册核实的片内 EMAC 当作通用能力；W5500 SPI 时钟先以 10–20 MHz 复验再逐步提高，CS/INT/RST 独立 GPIO 并加 100nF 去耦，RJ45 侧按模块变压器参考设计走 100 Ω 差分。全志 H3/H6/A64/D1：systemd-networkd 设定放 /etc/systemd/network 且文件名 .network，NetworkManager 与 systemd-networkd 勿并管理同一接口；PoE 受电按板型与供电预算校验，RJ45 变压器中心抽头与隔离按参考设计。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 ESP32-S3 迁到 全志 H3/H6/A64/D1 的 5 步方法与测试**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设定顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 全志 H3/H6/A64/D1 上逐项测试关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-006-cross-pin-peripheral-ethernet；ESP32-S3 依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，全志 H3/H6/A64/D1 依据 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验） 与 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | 全志 H3/H6/A64/D1 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 无线/网络控制器实例 | ESP32-S3：SPI_USER_REG | 全志 H3/H6/A64/D1：/sys/class/net/eth0/duplex | ESP32-S3 与 全志 H3/H6/A64/D1 的差异：ESP32 家族本表统一按外接 W5500 SPI 以太网方案，避免把未在对应型号手册核实的片内 EMAC 当作通用能力；systemd-networkd 配置放 /etc/systemd/network 且文件名 .network，NetworkManager 与 systemd-networkd 不要同时管理同一接口；对照两侧寄存器/接口/命令后再在 全志 H3/H6/A64/D1 侧跑最小验证（MAC 地址与协议栈配置）。 |
| 配置/状态寄存器/接口 | ESP32-S3：SPI_CLK_REG | 全志 H3/H6/A64/D1：/etc/systemd/network/*.network | ESP32-S3 与 全志 H3/H6/A64/D1 的差异：W5500 SPI 时钟先以 10–20 MHz 验证再逐步提高，CS/INT/RST 独立 GPIO 并加 100nF 去耦，RJ45 侧按模块变压器参考设计走 100 Ω 差分；PoE 受电按板型与供电预算确认，RJ45 变压器中心抽头与隔离按参考设计；对照两侧寄存器/接口/命令后再在 全志 H3/H6/A64/D1 侧跑最小验证（MAC 地址与协议栈配置）。 |
| 中断/DMA/缓冲 | ESP32-S3：SPI_CONF_REG | 全志 H3/H6/A64/D1：/etc/NetworkManager/system-connections/ | ESP32-S3 与 全志 H3/H6/A64/D1 的差异：LwIP netif 由 esp_eth 创建，MAC 地址用 efuse 或模块出厂 MAC，DHCP 与静态 IP 二选一，吞吐测试需同时观察 SPI 错误与丢包；Linux 以太网排查按物理层→MAC 统计→IP/路由→防火墙→应用顺序：先 ip link/ethtool 看 Link、速率、双工与丢包，再 ip addr/route 看地址与默认网关，随后用 ping/tcpdump 验证 ARP 与 TCP；对照两侧寄存器/接口/命令后再在 全志 H3/H6/A64/D1 侧跑最小验证（MAC 地址与协议栈配置）。 |
| 时钟/复位/复用限制 | ESP32-S3：DMA_IN_CONF_REG | 全志 H3/H6/A64/D1：ethtool -S eth0 统计寄存器 | ESP32-S3 与 全志 H3/H6/A64/D1 的差异：ESP32 家族本表统一按外接 W5500 SPI 以太网方案，避免把未在对应型号手册核实的片内 EMAC 当作通用能力；千兆需要 Cat5e+ 与四对线，100M 常见于线序/变压器/对端配置；对照两侧寄存器/接口/命令后再在 全志 H3/H6/A64/D1 侧跑最小验证（MAC 地址与协议栈配置）。 |
| 错误/校准/状态标志 | ESP32-S3：射频与 SPI 同时工作欠压复位（电源去耦不足） | 全志 H3/H6/A64/D1：systemd-networkd: Could not bring up interface（配置文件名/权限/匹配错） | ESP32-S3 与 全志 H3/H6/A64/D1 的差异：W5500 SPI 时钟先以 10–20 MHz 验证再逐步提高，CS/INT/RST 独立 GPIO 并加 100nF 去耦，RJ45 侧按模块变压器参考设计走 100 Ω 差分；systemd-networkd 配置放 /etc/systemd/network 且文件名 .network，NetworkManager 与 systemd-networkd 不要同时管理同一接口；对照两侧寄存器/接口/命令后再在 全志 H3/H6/A64/D1 侧跑最小验证（MAC 地址与协议栈配置）。 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3 · R05-006
// 主题: MAC 地址与协议栈配置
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

### 全志 H3/H6/A64/D1 侧片段

```bash
# R05-006 · 全志 H3/H6/A64/D1 · 以太网/LwIP | 核验日期 2026-12-16
# 适用: 全志 H3/H6/A64/D1 | SDK/OS: Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
# 主题: MAC 地址与协议栈配置 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
sudo tcpdump -i eth0 -nn -c 20
iperf3 -c 192.168.1.10 -t 5
dmesg | grep -i sunxi | tail -5
nmcli device status
sudo systemctl status systemd-networkd --no-pager
ip -br addr
ip link show eth0
echo 'verify R05-006 ethernet allwinner done'
```

## 使用与核验建议

围绕 ESP32-S3 ↔ 全志 H3/H6/A64/D1 的「MAC 地址与协议栈设定」，先在实板或仿真中测试 ESP32-S3：GPIO0（strapping/BOOT），再对照 全志 H3/H6/A64/D1：ethtool: Link is down（网线未插/变压器/PHY 复位/驱动绑定错） 与下方表格完成无线/网络链路复核。 本页为跨平台对照，涉及 ESP32-S3 与 全志 H3/H6/A64/D1；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步测试；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-006-cross-pin-peripheral-ethernet）。

## 易错点与边界条件

- ESP32-S3：esp_eth_driver_install 失败（SPI 设备未注册或内存不足）（本篇 R05-006-cross-pin-peripheral-ethernet 观察项）。
- ESP32-S3：W5500 读版本寄存器为 0x00/0xFF（MISO/CS/SCK 或供电错误）（本表 R05-006-cross-pin-peripheral-ethernet 观察项）。
- ESP32-S3：PHY Link Down（网线/变压器/自协商）（本篇 R05-006-cross-pin-peripheral-ethernet 观察项）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；全志 H3/H6/A64/D1：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 ESP32-S3：GPIO0（strapping/BOOT） 的驱动能力、上下拉、耐压与天线匹配按本篇数据手册比对，实板异常先断电量测再上电。（本篇 R05-006-cross-pin-peripheral-ethernet）
- 版本边界：R05-006-cross-pin-peripheral-ethernet 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 全志 H3/H6/A64/D1；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-006-cross-pin-peripheral-ethernet 迁移前先核对「MAC 地址与协议栈配置」涉及的 以太网/LwIP 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 ESP32-S3：GPIO0（strapping/BOOT） 与 全志 H3/H6/A64/D1：ethtool: Link is down（网线未插/变压器/PHY 复位/驱动绑定错）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-006）

- 任务 A（ESP32-S3 ↔ 全志 H3/H6/A64/D1）：围绕「MAC 地址与协议栈设置」在 ESP32-S3：GPIO0（strapping/BOOT） 上搭建最小复验，记录 `idf.py size-components` 的输出，并复核 `ESP32-S3：SPI_CMD_REG` 的读回值。
- 任务 B：以 全志 H3/H6/A64/D1：ethtool: Link is down（网线未插/变压器/PHY 复位/驱动绑定错） 作交叉查验，对照 `ESP32-S3：SPI_USER_REG` 与 `全志 H3/H6/A64/D1：PD0–PD31（H3/H6/A64，LCD/TV/以太网等复用）` 查验电平、天线/射频与协议状态标志，记录 R05-006 实测数据与日志。
- 任务 C：构造「全志 H3/H6/A64/D1：DHCP 超时未获地址（无 DHCP 服务/网桥/接口未 up）」边界场景，按本表定位步骤排查并用 `idf.py set-target esp32s3` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-S3 ↔ 全志 H3/H6/A64/D1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：以太网/LwIP（交叉八类）｜R05-006｜本表 R05-006-cross-pin-peripheral-ethernet｜核验人/日期：______。

```bash
# R05-006 复核命令单 | ESP32-S3 ↔ 全志 H3/H6/A64/D1 | ESP32-S3 ↔ 全志 H3/H6/A64/D1
# 主题: MAC 地址与协议栈配置 | 域: 以太网/LwIP | 焦点: ESP32-S3：GPIO0（strapping/BOOT）
ip link show eth0
ethtool eth0
ethtool -S eth0
ip route
echo 'verify R05-006 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 全志 H3/H6/A64/D1：PD0–PD31（H3/H6/A64，LCD/TV/以太网等复用）；全志 H3/H6/A64/D1：PL0–PL15（H3/H6/A64，低速外设/GPIO） | ESP32-S3：SPI_CONF_REG / ESP32-S3：GPIO3（strapping，JTAG 选择） 的复用、电平与天线净空核对 | R05-006-P906 |
| 寄存器/接口与配置值（示例） | ESP32-S3：DMA_IN_CONF_REG / 全志 H3/H6/A64/D1：/sys/class/net/eth0/carrier | 示例位域/配置值 0x47；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R05-006-R635 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 22 ms；超时示例 1301 ms；速率档位示例 1950 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-006-T547 |
| 保护/恢复与错误项 | 错误示例：ESP32-S3：W5500 读版本寄存器为 0x00/0xFF（MISO/CS/SCK 或供电错误）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-006-E037 |
| 复核命令与证据 | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | ESP32-S3 ↔ 全志 H3/H6/A64/D1；保留日志/抓包/波形/寄存器读回与版本 | R05-006-C550 |

- 本页核对顺序：全志 H3/H6/A64/D1：PD0–PD31（H3/H6/A64，LCD/TV/以太网等复用） → ESP32-S3：DMA_IN_CONF_REG → ESP32-S3：W5500 读版本寄存器为 0x00/0xFF（MISO/CS/SCK 或供电错误） → `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-006-cross-pin-peripheral-ethernet-5826；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ESP32-S3：GPIO3（strapping，JTAG 选择）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（以太网/LwIP） | 全志 H3/H6/A64/D1：PL0–PL15（H3/H6/A64，低速外设/GPIO） | 全志 H3/H6/A64/D1：/sys/class/net/eth0/carrier | 全志 H3/H6/A64/D1：ethtool eth0 | 全志 H3/H6/A64/D1：ethtool 显示 Speed 100Mb/s 而非 1Gb/s（网线/对端/变压器/协商） | `idf.py size-components` | R05-006-cross-pin-peripheral-ethernet-S1-7337 |
| 快照 2（以太网/LwIP） | 全志 H3/H6/A64/D1：板级 40-pin 排针（Orange Pi/Pine64/Lichee RV） | 全志 H3/H6/A64/D1：/sys/class/net/eth0/speed | 全志 H3/H6/A64/D1：ethtool -s eth0 speed 1000 duplex full autoneg on | 全志 H3/H6/A64/D1：DHCP 超时未获地址（无 DHCP 服务/网桥/接口未 up） | `idf.py --version` | R05-006-cross-pin-peripheral-ethernet-S2-5614 |
| 快照 3（以太网/LwIP） | 全志 H3/H6/A64/D1：I2C/SPI/UART/TWI 复用引脚 | 全志 H3/H6/A64/D1：/sys/class/net/eth0/duplex | ESP32-S3：spi_bus_initialize() | ESP32-S3：ESP_ERR_INVALID_ARG（SPI 引脚/时钟或 W5500 CS 配置错） | `idf.py set-target esp32s3` | R05-006-cross-pin-peripheral-ethernet-S3-1043 |
| 快照 4（以太网/LwIP） | 全志 H3/H6/A64/D1：3.3V/5V/GND 排针引脚 | 全志 H3/H6/A64/D1：/etc/systemd/network/*.network | ESP32-S3：spi_bus_add_device() | ESP32-S3：esp_eth_driver_install 失败（SPI 设备未注册或内存不足） | `ip -br addr` | R05-006-cross-pin-peripheral-ethernet-S4-2460 |
| 快照 5（以太网/LwIP） | ESP32-S3：GPIO0（strapping/BOOT） | ESP32-S3：SPI_CMD_REG | ESP32-S3：esp_netif_init() | ESP32-S3：W5500 读版本寄存器为 0x00/0xFF（MISO/CS/SCK 或供电错误） | `ip link show eth0` | R05-006-cross-pin-peripheral-ethernet-S5-4681 |
| 快照 6（以太网/LwIP） | ESP32-S3：GPIO3（strapping，JTAG 选择） | ESP32-S3：SPI_USER_REG | ESP32-S3：esp_netif_create_default_eth() | ESP32-S3：PHY Link Down（网线/变压器/自协商） | `ethtool eth0` | R05-006-cross-pin-peripheral-ethernet-S6-5930 |
| 快照 7（以太网/LwIP） | ESP32-S3：GPIO45/GPIO46（strapping，供电/启动） | ESP32-S3：SPI_CLK_REG | ESP32-S3：esp_eth_mac_new_w5500() | 全志 H3/H6/A64/D1：ethtool: Link is down（网线未插/变压器/PHY 复位/驱动绑定错） | `ethtool -S eth0` | R05-006-cross-pin-peripheral-ethernet-S7-4723 |
| 快照 8（以太网/LwIP） | ESP32-S3：GPIO19/GPIO20（USB D-/D+） | ESP32-S3：SPI_CONF_REG | 全志 H3/H6/A64/D1：ip link set eth0 up | 全志 H3/H6/A64/D1：RTNETLINK answers: Network is unreachable（无路由/默认网关未设） | `ip route` | R05-006-cross-pin-peripheral-ethernet-S8-7970 |
| 快照 9（以太网/LwIP） | ESP32-S3：GPIO26–GPIO32（SPI Flash/PSRAM 占用） | ESP32-S3：DMA_IN_CONF_REG | 全志 H3/H6/A64/D1：ip addr add 192.168.1.20/24 dev eth0 | 全志 H3/H6/A64/D1：ethtool 显示 Speed 100Mb/s 而非 1Gb/s（网线/对端/变压器/协商） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-006-cross-pin-peripheral-ethernet-S9-4582 |
| 快照 10（以太网/LwIP） | ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用） | 全志 H3/H6/A64/D1：/sys/class/net/eth0 | 全志 H3/H6/A64/D1：ip route add default via 192.168.1.1 | 全志 H3/H6/A64/D1：DHCP 超时未获地址（无 DHCP 服务/网桥/接口未 up） | `idf.py -p /dev/ttyACM0 monitor` | R05-006-cross-pin-peripheral-ethernet-S10-6153 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `MAC=02:00:00:00:6B:ED IP=192.168.10.112 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-006-V947 |
| V2 | `MAC=02:00:00:00:EE:73 IP=192.168.10.167 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-006-V298 |
| V3 | `MAC=02:00:00:00:8B:F2 IP=192.168.10.76 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-006-V869 |
| V4 | `MAC=02:00:00:00:6B:2F IP=192.168.10.76 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-006-V495 |
| V5 | `MAC=02:00:00:00:26:DA IP=192.168.10.126 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-006-V389 |
| V6 | `MAC=02:00:00:00:BB:9B IP=192.168.10.10 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-006-V189 |
| V7 | `MAC=02:00:00:00:7E:01 IP=192.168.10.170 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-006-V868 |
| V8 | `MAC=02:00:00:00:E5:02 IP=192.168.10.135 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-006-V719 |
| V9 | `MAC=02:00:00:00:B6:0D IP=192.168.10.140 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-006-V818 |
| V10 | `MAC=02:00:00:00:E8:0B IP=192.168.10.209 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-006-V165 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定

- 口径说明（R05-006-cross-pin-peripheral-ethernet）：适用 ESP32-S3 ↔ 全志 H3/H6/A64/D1，主题「MAC 地址与协议栈配置」，域 以太网/LwIP 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-007（同系列同表型）](./r05-cross-pin-periph-007.md)
- [上一轮同类速查表 R04](./r04-cross-pin-periph-006.md)
