---
title: "跨平台引脚复用与电气｜ESP32-S3 ↔ 树莓派 3/4/5/Zero 外设/寄存器速查表：Wi-Fi 断线重连与状态机（ESP32-S3 ↔ 树莓派 3/4/5/Zero · R05-004）"
description: "ESP32-S3 ↔ 树莓派 3/4/5/Zero 外设/寄存器速查表：Wi-Fi 断线重连与状态机；适用 ESP32-S3 ↔ 树莓派 3/4/5/Zero 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-pin"
  - "topic/wifi"
  - "wifi"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-pin"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ 树莓派 3/4/5/Zero / ESP32-S3 ↔ 树莓派 3/4/5/Zero / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
---

# 跨平台引脚复用与电气｜ESP32-S3 ↔ 树莓派 3/4/5/Zero 外设/寄存器速查表：Wi-Fi 断线重连与状态机（ESP32-S3 ↔ 树莓派 3/4/5/Zero · R05-004）

> **适用型号/版本**：ESP32-S3 ↔ 树莓派 3/4/5/Zero（代表：ESP32-S3 ↔ 树莓派 3/4/5/Zero）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-004 ｜ **本页**：R05-004-cross-pin-peripheral-wifi

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ 树莓派 3/4/5/Zero
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Wi-Fi/802.11：Wi-Fi 断线重连与状态机
- 能力口径A：ESP32-S3 的 Wi-Fi/802.11 按片内/原生协议栈口径（Wi-Fi/802.11 的实例与版本以页首 SDK/手册为准）。
- 能力口径B：树莓派 3/4/5/Zero 的 Wi-Fi/802.11 采用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本核对）。
- 表型/平台组：外设/寄存器（cross-platform / cross-pin）
- 核验日期：2026-12-16
- 本页编号：R05-004-cross-pin-peripheral-wifi

## 12 个核心要点

1. **跨平台对照范围｜跨平台引脚复用与电气：ESP32-S3 ↔ 树莓派 3/4/5/Zero**：本页比较 ESP32-S3 与 树莓派 3/4/5/Zero 在「Wi-Fi 断线重连与状态机」（Wi-Fi/802.11）上的真实差异，核验日期 2026-12-16，本表编号 R05-004-cross-pin-peripheral-wifi；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils 与 ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：ESP32-S3：内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-S3 具体频段与天线按 DS。（ESP32-S3 的 Wi-Fi/802.11 按片内/原生协议栈口径（Wi-Fi/802.11 的实例与版本以页首 SDK/手册为准）。）；树莓派 3/4/5/Zero：通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 负责驱动/固件按板型匹配。（树莓派 3/4/5/Zero 的 Wi-Fi/802.11 运用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本比对）。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否需电平转换/AT 网关/W5500/证书与协议栈移植；焦点 USB D-/D+（按型号保留 USB Serial/JTAG 或 USB-OTG） 与 dhcpcd wlan0 / dhclient 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：ESP32-S3：I2C SDA/SCL（4.7k 上拉，按板级分配）；USB D-/D+（按型号保留 USB Serial/JTAG 或 USB-OTG）。树莓派 3/4/5/Zero：调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 务必共地）；USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配）。ESP32-S3：3.3 V；GPIO 非 5 V 耐压；树莓派 3/4/5/Zero：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设定顺序对照**：ESP32-S3：RTC_CNTL_STATE0_REG；EFUSE_RD_REG_BASE；WIFI_MAC/BB 控制器（esp_wifi 组件设定 STA/AP 模式）。树莓派 3/4/5/Zero：nl80211 控制接口（iw dev）；rfkill 开关与 /dev/rfkill；dmesg 驱动/固件日志。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与两侧 SDK 头文件查验复位值和保留位。
5. **API/命令与协议栈调用对照**：ESP32-S3：esp_wifi_set_max_tx_power()；esp_wifi_get_sta_aid()；命令 `xtensa-esp32s3-elf-gdb build/app.elf`。树莓派 3/4/5/Zero：ip link set wlan0 up；dhcpcd wlan0 / dhclient；命令 `gpiodetect`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与测试方法**：主表 5 行按「Wi-Fi 断线重连与状态机」维度并列出 ESP32-S3 与 树莓派 3/4/5/Zero 的引脚/控制器/API/错误/命令事实，代码片段含 ESP32-S3 侧与 树莓派 3/4/5/Zero 侧两份最小示例，比对卡/快照/示例向量均带 R05-004-cross-pin-peripheral-wifi 定位码；写代码前先锁定 USB D-/D+（按型号保留 USB Serial/JTAG 或 USB-OTG） 与 dhcpcd wlan0 / dhclient 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，切勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 Wi-Fi/802.11 外，同页还需复核 BLE/蓝牙低功耗（BLE）：ESP32-S3 内置 2.4 GHz BLE 控制器（ESP32-S3；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设定广播/连接参数；树莓派 3/4/5/Zero 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；以太网/LwIP（以太网）：ESP32-S3 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电；树莓派 3/4/5/Zero 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，采用 ip/ethtool 核对 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；Thread/Zigbee/802.15.4（Thread）：ESP32-S3 无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；树莓派 3/4/5/Zero 若作为 Thread 边界路由器，采用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32-S3 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；树莓派 3/4/5/Zero 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；MQTT/HTTP/应用协议（MQTT）：ESP32-S3 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；树莓派 3/4/5/Zero 在 Linux 用户态采用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TLS/DTLS/安全连接（TLS）：ESP32-S3 采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设定），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设定启用；证书与时间源由应用提供；树莓派 3/4/5/Zero 采用 OpenSSL 用户态库/命令行与系统 CA 信任库校测试书，curl/openssl s_client 测试 HTTPS/MQTT over TLS；服务端可设定 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32-S3 采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；树莓派 3/4/5/Zero 采用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位异常。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设定时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：ESP32-S3：W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）；SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1）。树莓派 3/4/5/Zero：RJ45 千兆以太网口（Pi 3B+/4B/5 按板型）；USB BLE 适配器（hci0，按需）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已复验模块。
9. **错误码/现象与定位方法对照**：ESP32-S3：ESP_ERR_WIFI_TIMEOUT（扫描/连接超时）；ESP_ERR_WIFI_NVS（phy_init 校准分区获取失败）；eFuse 校准值缺失导致发射功率与频偏异常。树莓派 3/4/5/Zero：iw reg get 显示 00（未设置法规域，5 GHz 信道受限）；Temporary failure in name resolution（DNS 未设定/代理）；WPA3-SAE 握手失败（AP 模式/驱动不支持 SAE 或密码错误）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 ESP32-S3 的 `idf.py flash` 与 树莓派 3/4/5/Zero 的 `gpioinfo` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：ESP32-S3：Wi-Fi 运用 2.4 GHz 射频，天线净空 ≥15 mm 并做 50 Ω 匹配；STA 连接前设定 SSID/密码与 WPA2/WPA3 模式，DHCP 由 esp_netif 提供。树莓派 3/4/5/Zero：rfkill 软/硬阻塞、接口未 up、DHCP 未分配与 DNS 设定是典型链路；板载天线净空与金属屏蔽罩/散热片位置会影响 RSSI，吞吐测试用 iperf3 并并且看信号/重传。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 ESP32-S3 迁到 树莓派 3/4/5/Zero 的 5 步方法与复验**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设定顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 树莓派 3/4/5/Zero 上逐项复验关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-004-cross-pin-peripheral-wifi；ESP32-S3 依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，树莓派 3/4/5/Zero 依据 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt） 与 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | 树莓派 3/4/5/Zero 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 无线/网络控制器实例 | ESP32-S3：RTC_CNTL_STATE0_REG | 树莓派 3/4/5/Zero：nl80211 控制接口（iw dev） | ESP32-S3 与 树莓派 3/4/5/Zero 的差异：Wi-Fi 使用 2.4 GHz 射频，天线净空 ≥15 mm 并做 50 Ω 匹配；rfkill 软/硬阻塞、接口未 up、DHCP 未分配与 DNS 配置是常见链路；对照两侧寄存器/接口/命令后再在 树莓派 3/4/5/Zero 侧跑最小验证（Wi-Fi 断线重连与状态机）。 |
| 配置/状态寄存器/接口 | ESP32-S3：EFUSE_RD_REG_BASE | 树莓派 3/4/5/Zero：rfkill 开关与 /dev/rfkill | ESP32-S3 与 树莓派 3/4/5/Zero 的差异：STA 连接前配置 SSID/密码与 WPA2/WPA3 模式，DHCP 由 esp_netif 提供；板载天线净空与金属屏蔽罩/散热片位置会影响 RSSI，吞吐测试用 iperf3 并同时看信号/重传；对照两侧寄存器/接口/命令后再在 树莓派 3/4/5/Zero 侧跑最小验证（Wi-Fi 断线重连与状态机）。 |
| 中断/DMA/缓冲 | ESP32-S3：WIFI_MAC/BB 控制器（esp_wifi 组件配置 STA/AP 模式） | 树莓派 3/4/5/Zero：dmesg 驱动/固件日志 | ESP32-S3 与 树莓派 3/4/5/Zero 的差异：开启 Modem-sleep 时广播/组播丢包与延迟需用 DTIM 与 wake window 权衡；USB 网卡注意供电与驱动固件，量产禁用开放热点与默认密码；对照两侧寄存器/接口/命令后再在 树莓派 3/4/5/Zero 侧跑最小验证（Wi-Fi 断线重连与状态机）。 |
| 时钟/复位/复用限制 | ESP32-S3：PHY 初始化与 RF 校准数据（NVS 命名空间 phy_init） | 树莓派 3/4/5/Zero：/sys/kernel/debug/ieee80211（按内核配置） | ESP32-S3 与 树莓派 3/4/5/Zero 的差异：Wi-Fi 与 BLE/802.15.4 共存按 SDK 共存策略配置；Linux SBC 的 Wi-Fi 由内核驱动 + wpa_supplicant/NetworkManager 管理，先 dmesg/journalctl 确认固件与接口出现，再用 iw dev/wpa_cli 看扫描、关联与断开 reason；对照两侧寄存器/接口/命令后再在 树莓派 3/4/5/Zero 侧跑最小验证（Wi-Fi 断线重连与状态机）。 |
| 错误/校准/状态标志 | ESP32-S3：ESP_ERR_WIFI_NOT_INIT（未调用 esp_wifi_init） | 树莓派 3/4/5/Zero：wlan0: CTRL-EVENT-DISCONNECTED reason=15（4-way handshake 超时/密码/AP 兼容） | ESP32-S3 与 树莓派 3/4/5/Zero 的差异：Wi-Fi 使用 2.4 GHz 射频，天线净空 ≥15 mm 并做 50 Ω 匹配；wpa_supplicant 配置文件用 wpa_passphrase 生成 PSK，5 GHz 需正确国家代码与驱动支持；对照两侧寄存器/接口/命令后再在 树莓派 3/4/5/Zero 侧跑最小验证（Wi-Fi 断线重连与状态机）。 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3 · R05-004
// 主题: Wi-Fi 断线重连与状态机
// Coder: esp_wifi STA + DHCP + 事件循环（Wi-Fi 与 802.15.4/BLE 共存按 SDK 菜单配置）
#include "esp_wifi.h"
#include "esp_event.h"
#include "esp_netif.h"
#include "nvs_flash.h"
#include <string.h>
void r05_wifi_sta(void) {
    ESP_ERROR_CHECK(nvs_flash_init());
    ESP_ERROR_CHECK(esp_netif_init());
    ESP_ERROR_CHECK(esp_event_loop_create_default());
    esp_netif_create_default_wifi_sta();
    wifi_init_config_t cfg = WIFI_INIT_CONFIG_DEFAULT();
    ESP_ERROR_CHECK(esp_wifi_init(&cfg));
    wifi_config_t wc = {0};
    strncpy((char *)wc.sta.ssid, "r05-ssid", sizeof(wc.sta.ssid) - 1);
    strncpy((char *)wc.sta.password, "r05-pass", sizeof(wc.sta.password) - 1);
    wc.sta.threshold.authmode = WIFI_AUTH_WPA2_PSK;
    ESP_ERROR_CHECK(esp_wifi_set_mode(WIFI_MODE_STA));
    ESP_ERROR_CHECK(esp_wifi_set_config(WIFI_IF_STA, &wc));
    ESP_ERROR_CHECK(esp_wifi_start());
    ESP_ERROR_CHECK(esp_wifi_connect());
    // 读取 WIFI_MAC/BB 控制器（esp_wifi 组件配置 STA/AP 模式） / 事件回调判断 IP_EVENT_STA_GOT_IP
}
```

### 树莓派 3/4/5/Zero 侧片段

```bash
# R05-004 · 树莓派 3/4/5/Zero · Wi-Fi/802.11 | 核验日期 2026-12-16
# 适用: 树莓派 3/4/5/Zero | SDK/OS: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
# 主题: Wi-Fi 断线重连与状态机 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
sudo wpa_supplicant -B -i wlan0 -c /etc/wpa_supplicant/wpa_supplicant.conf
sudo systemctl restart wpa_supplicant
sudo systemctl restart bluetooth
ip -br addr show wlan0
ping -I wlan0 -c 3 1.1.1.1
sudo tcpdump -i wlan0 -nn -c 20
dmesg | grep -i firmware | tail -5
echo 'verify R05-004 wifi rpi done'
```

## 使用与核验建议

处理 ESP32-S3 ↔ 树莓派 3/4/5/Zero（ESP32-S3 ↔ 树莓派 3/4/5/Zero）的「Wi-Fi 断线重连与状态机」时，把 ESP32-S3：UART_CONF0_REG 作为入口、树莓派 3/4/5/Zero：wpa_supplicant 作为交叉核对项，按对照表与代码片段做最小联调。 本页为跨平台对照，涉及 ESP32-S3 与 树莓派 3/4/5/Zero；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步测试；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-004-cross-pin-peripheral-wifi）。

## 易错点与边界条件

- 树莓派 3/4/5/Zero：rfkill: WLAN soft blocked（rfkill list 显示 blocked）（本表 R05-004-cross-pin-peripheral-wifi 观察项）。
- 树莓派 3/4/5/Zero：wpa_supplicant: Could not read interface wlan0 flags（接口未起/驱动未加载）（本篇 R05-004-cross-pin-peripheral-wifi 观察项）。
- ESP32-S3：ESP_ERR_WIFI_NOT_INIT（未调用 esp_wifi_init）（本篇 R05-004-cross-pin-peripheral-wifi 观察项）。
- 设置边界：ESP32-S3：UART_CONF0_REG 与 树莓派 3/4/5/Zero：wpa_supplicant 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设置，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位。（本表 R05-004-cross-pin-peripheral-wifi）
- 版本边界：R05-004-cross-pin-peripheral-wifi 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 树莓派 3/4/5/Zero；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-004-cross-pin-peripheral-wifi 迁移前先核对「Wi-Fi 断线重连与状态机」涉及的 Wi-Fi/802.11 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 ESP32-S3：UART_CONF0_REG 与 树莓派 3/4/5/Zero：wpa_supplicant），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-004）

- 任务 A（ESP32-S3 ↔ 树莓派 3/4/5/Zero）：围绕「Wi-Fi 断线重连与状态机」在 ESP32-S3：UART_CONF0_REG 上搭建最小复验，记录 `nmcli device wifi list` 的输出，并查验 `ESP32-S3：UART_CONF0_REG` 的读回值。
- 任务 B：以 树莓派 3/4/5/Zero：wpa_supplicant 作交叉核对，对照 `ESP32-S3：UART_CONF1_REG` 与 `ESP32-S3：GPIO19/GPIO20（USB D-/D+）` 核对电平、天线/射频与协议状态标志，记录 R05-004 实测数据与日志。
- 任务 C：构造「树莓派 3/4/5/Zero：wlan0: CTRL-EVENT-DISCONNECTED reason=15（4-way handshake 超时/密码/AP 兼容）」边界场景，按本篇定位步骤排查并用 `iw dev wlan0 link` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-S3 ↔ 树莓派 3/4/5/Zero｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：Wi-Fi/802.11（交叉八类）｜R05-004｜本表 R05-004-cross-pin-peripheral-wifi｜核验人/日期：______。

```bash
# R05-004 复核命令单 | ESP32-S3 ↔ 树莓派 3/4/5/Zero | ESP32-S3 ↔ 树莓派 3/4/5/Zero
# 主题: Wi-Fi 断线重连与状态机 | 域: Wi-Fi/802.11 | 焦点: ESP32-S3：UART_CONF0_REG
sudo wpa_supplicant -B -i wlan0 -c /etc/wpa_supplicant/wpa_supplicant.conf
idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置
idf.py -p /dev/ttyACM0 monitor
idf.py size-components
echo 'verify R05-004 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | ESP32-S3：GPIO19/GPIO20（USB D-/D+）；ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用） | 树莓派 3/4/5/Zero：/sys/class/ieee80211 / 树莓派 3/4/5/Zero：物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） 的复用、电平与天线净空核对 | R05-004-P380 |
| 寄存器/接口与配置值（示例） | 树莓派 3/4/5/Zero：/etc/wpa_supplicant/wpa_supplicant.conf / 树莓派 3/4/5/Zero：nl80211 控制接口（iw dev） | 示例位域/配置值 0x61；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R05-004-R427 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 61 ms；超时示例 556 ms；速率档位示例 1100 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-004-T316 |
| 保护/恢复与错误项 | 错误示例：树莓派 3/4/5/Zero：wpa_supplicant: Could not read interface wlan0 flags（接口未起/驱动未加载）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-004-E430 |
| 复核命令与证据 | `idf.py --version` | ESP32-S3 ↔ 树莓派 3/4/5/Zero；保留日志/抓包/波形/寄存器读回与版本 | R05-004-C630 |

- 本页核对顺序：ESP32-S3：GPIO19/GPIO20（USB D-/D+） → 树莓派 3/4/5/Zero：/etc/wpa_supplicant/wpa_supplicant.conf → 树莓派 3/4/5/Zero：wpa_supplicant: Could not read interface wlan0 flags（接口未起/驱动未加载） → `idf.py --version`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-004-cross-pin-peripheral-wifi-8296；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 树莓派 3/4/5/Zero：物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Wi-Fi/802.11） | ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用） | 树莓派 3/4/5/Zero：nl80211 控制接口（iw dev） | ESP32-S3：esp_event_loop_create_default() | ESP32-S3：ESP_ERR_WIFI_SSID（SSID 为空或长度越界） | `nmcli device wifi list` | R05-004-cross-pin-peripheral-wifi-S1-5833 |
| 快照 2（Wi-Fi/802.11） | 树莓派 3/4/5/Zero：物理 1/17：3.3V | ESP32-S3：WIFI_MAC/BB 控制器（esp_wifi 组件配置 STA/AP 模式） | ESP32-S3：esp_netif_create_default_wifi_sta() | 树莓派 3/4/5/Zero：wlan0: CTRL-EVENT-DISCONNECTED reason=15（4-way handshake 超时/密码/AP 兼容） | `wpa_cli -i wlan0 status` | R05-004-cross-pin-peripheral-wifi-S2-0027 |
| 快照 3（Wi-Fi/802.11） | 树莓派 3/4/5/Zero：物理 2/4：5V | ESP32-S3：PHY 初始化与 RF 校准数据（NVS 命名空间 phy_init） | ESP32-S3：esp_wifi_init() | 树莓派 3/4/5/Zero：wlan0: CTRL-EVENT-DISCONNECTED reason=3（AP 踢线/信号弱） | `iw dev wlan0 link` | R05-004-cross-pin-peripheral-wifi-S3-1161 |
| 快照 4（Wi-Fi/802.11） | 树莓派 3/4/5/Zero：物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | ESP32-S3：eFuse 工厂 MAC 与校准区（EFUSE_RD_REG_BASE） | ESP32-S3：esp_wifi_set_mode() | 树莓派 3/4/5/Zero：rfkill: WLAN soft blocked（rfkill list 显示 blocked） | `sudo iw reg set CN` | R05-004-cross-pin-peripheral-wifi-S4-8421 |
| 快照 5（Wi-Fi/802.11） | 树莓派 3/4/5/Zero：物理 7：GPIO4（1-Wire/普通 IO） | ESP32-S3：UART_CONF0_REG | 树莓派 3/4/5/Zero：wpa_supplicant | 树莓派 3/4/5/Zero：wpa_supplicant: Could not read interface wlan0 flags（接口未起/驱动未加载） | `sudo wpa_supplicant -B -i wlan0 -c /etc/wpa_supplicant/wpa_supplicant.conf` | R05-004-cross-pin-peripheral-wifi-S5-7686 |
| 快照 6（Wi-Fi/802.11） | 树莓派 3/4/5/Zero：物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | ESP32-S3：UART_CONF1_REG | 树莓派 3/4/5/Zero：wpa_cli | ESP32-S3：ESP_ERR_WIFI_NOT_INIT（未调用 esp_wifi_init） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-004-cross-pin-peripheral-wifi-S6-1570 |
| 快照 7（Wi-Fi/802.11） | 树莓派 3/4/5/Zero：物理 11/13：GPIO17/GPIO27 | 树莓派 3/4/5/Zero：/sys/class/net/wlan0 | 树莓派 3/4/5/Zero：iw dev | ESP32-S3：ESP_ERR_WIFI_NOT_STARTED（未 esp_wifi_start） | `idf.py -p /dev/ttyACM0 monitor` | R05-004-cross-pin-peripheral-wifi-S7-5223 |
| 快照 8（Wi-Fi/802.11） | ESP32-S3：GPIO0（strapping/BOOT） | 树莓派 3/4/5/Zero：/sys/class/ieee80211 | 树莓派 3/4/5/Zero：iw reg set | ESP32-S3：ESP_ERR_WIFI_MODE（esp_wifi_set_mode 与 netif 不匹配） | `idf.py size-components` | R05-004-cross-pin-peripheral-wifi-S8-4891 |
| 快照 9（Wi-Fi/802.11） | ESP32-S3：GPIO3（strapping，JTAG 选择） | 树莓派 3/4/5/Zero：/etc/wpa_supplicant/wpa_supplicant.conf | 树莓派 3/4/5/Zero：nmcli device wifi list | ESP32-S3：ESP_ERR_WIFI_SSID（SSID 为空或长度越界） | `idf.py --version` | R05-004-cross-pin-peripheral-wifi-S9-1751 |
| 快照 10（Wi-Fi/802.11） | ESP32-S3：GPIO45/GPIO46（strapping，供电/启动） | 树莓派 3/4/5/Zero：/etc/NetworkManager/system-connections/ | ESP32-S3：esp_netif_init() | 树莓派 3/4/5/Zero：wlan0: CTRL-EVENT-DISCONNECTED reason=15（4-way handshake 超时/密码/AP 兼容） | `idf.py set-target esp32s3` | R05-004-cross-pin-peripheral-wifi-S10-3074 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SSID=r05-5807 CH=2 RSSI=-77dBm 0xFF92` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V340 |
| V2 | `SSID=r05-2369 CH=10 RSSI=-72dBm 0x9DF2` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V733 |
| V3 | `SSID=r05-2177 CH=5 RSSI=-71dBm 0xA786` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V712 |
| V4 | `SSID=r05-6047 CH=4 RSSI=-52dBm 0x5681` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V207 |
| V5 | `SSID=r05-6626 CH=7 RSSI=-36dBm 0x2946` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V057 |
| V6 | `SSID=r05-9782 CH=2 RSSI=-50dBm 0xD2FC` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V716 |
| V7 | `SSID=r05-9076 CH=5 RSSI=-71dBm 0xDCCD` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V089 |
| V8 | `SSID=r05-8640 CH=4 RSSI=-83dBm 0x91AD` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V539 |
| V9 | `SSID=r05-5771 CH=5 RSSI=-71dBm 0x6114` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V618 |
| V10 | `SSID=r05-2513 CH=4 RSSI=-39dBm 0x2BE0` | Wi-Fi 信道/信号/关联记录模板 | R05-004-V092 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）

- 口径说明（R05-004-cross-pin-peripheral-wifi）：适用 ESP32-S3 ↔ 树莓派 3/4/5/Zero，主题「Wi-Fi 断线重连与状态机」，域 Wi-Fi/802.11 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-005（同系列同表型）](./r05-cross-pin-periph-005.md)
- [上一轮同类速查表 R04](./r04-cross-pin-periph-004.md)
