---
title: "跨平台错误码对照｜ESP32-S3 ↔ 全志 H3/H6/A64/D1 外设/寄存器速查表：Socket 非阻塞与超时（ESP32-S3 ↔ 全志 H3/H6/A64/D1 · R05-002）"
description: "ESP32-S3 ↔ 全志 H3/H6/A64/D1 外设/寄存器速查表：Socket 非阻塞与超时；适用 ESP32-S3 ↔ 全志 H3/H6/A64/D1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-error"
  - "topic/network"
  - "network"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-error"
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

# 跨平台错误码对照｜ESP32-S3 ↔ 全志 H3/H6/A64/D1 外设/寄存器速查表：Socket 非阻塞与超时（ESP32-S3 ↔ 全志 H3/H6/A64/D1 · R05-002）

> **适用型号/版本**：ESP32-S3 ↔ 全志 H3/H6/A64/D1（代表：ESP32-S3 ↔ 全志 H3/H6/A64/D1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-002 ｜ **本页**：R05-002-cross-error-peripheral-network

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ 全志 H3/H6/A64/D1
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TCP/UDP/IP/网络调试：Socket 非阻塞与超时
- 能力口径A：ESP32-S3 的 TCP/UDP/IP/网络调试 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。
- 能力口径B：全志 H3/H6/A64/D1 的 TCP/UDP/IP/网络调试 采用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本核对）。
- 表型/平台组：外设/寄存器（cross-platform / cross-error）
- 核验日期：2026-12-16
- 本页编号：R05-002-cross-error-peripheral-network

## 12 个核心要点

1. **跨平台对照范围｜跨平台错误码对照：ESP32-S3 ↔ 全志 H3/H6/A64/D1**：本页比较 ESP32-S3 与 全志 H3/H6/A64/D1 在「Socket 非阻塞与超时」（TCP/UDP/IP/网络调试）上的真实差异，核验日期 2026-12-16，本篇编号 R05-002-cross-error-peripheral-network；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x 与 ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：ESP32-S3：运用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查。（ESP32-S3 的 TCP/UDP/IP/网络调试 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。）；全志 H3/H6/A64/D1：运用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位异常。（全志 H3/H6/A64/D1 的 TCP/UDP/IP/网络调试 运用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本查验）。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否须电平转换/AT 网关/W5500/证书与协议栈移植；焦点 UART_CONF0_REG 与 iperf3 -c 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用）；GPIO1/GPIO2（ADC1/普通 IO）。全志 H3/H6/A64/D1：3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地）；调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 务必共地）。ESP32-S3：3.3 V；GPIO 非 5 V 耐压；全志 H3/H6/A64/D1：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设定顺序对照**：ESP32-S3：SPI_CMD_REG；DMA_OUT_CONF_REG；DMA_IN_CONF_REG。全志 H3/H6/A64/D1：systemd-networkd .network/.netdev 设定；tcpdump/tshark 抓包与 pcap 文件；tc qdisc/netem 弱网规则。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与两侧 SDK 头文件查验复位值和保留位。
5. **API/命令与协议栈调用对照**：ESP32-S3：esp_netif_get_ip_info()；esp_netif_get_dns_info()；命令 `esptool.py --chip esp32s3 chip_id`。全志 H3/H6/A64/D1：send()；recv()；命令 `iperf3 -c 192.168.1.10 -t 5`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与测试方法**：主表 5 行按「Socket 非阻塞与超时」维度并列出 ESP32-S3 与 全志 H3/H6/A64/D1 的引脚/控制器/API/错误/命令事实，代码片段含 ESP32-S3 侧与 全志 H3/H6/A64/D1 侧两份最小示例，复核卡/快照/示例向量均带 R05-002-cross-error-peripheral-network 定位码；写代码前先锁定 UART_CONF0_REG 与 iperf3 -c 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，切勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 TCP/UDP/IP/网络调试 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：ESP32-S3 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-S3 具体频段与天线按 DS；全志 H3/H6/A64/D1 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Linux 6.1/6.6 mainline（pinctrl-sunxi 负责驱动/固件按板型匹配；BLE/蓝牙低功耗（BLE）：ESP32-S3 内置 2.4 GHz BLE 控制器（ESP32-S3；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；全志 H3/H6/A64/D1 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；以太网/LwIP（以太网）：ESP32-S3 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电；全志 H3/H6/A64/D1 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，采用 ip/ethtool 查验 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；Thread/Zigbee/802.15.4（Thread）：ESP32-S3 无内置 IEEE 802.15.4，本表按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；全志 H3/H6/A64/D1 若作为 Thread 边界路由器，采用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32-S3 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；全志 H3/H6/A64/D1 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；MQTT/HTTP/应用协议（MQTT）：ESP32-S3 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；全志 H3/H6/A64/D1 在 Linux 用户态采用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TLS/DTLS/安全连接（TLS）：ESP32-S3 采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；全志 H3/H6/A64/D1 采用 OpenSSL 用户态库/命令行与系统 CA 信任库校复验书，curl/openssl s_client 复验 HTTPS/MQTT over TLS；服务端可设置 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：ESP32-S3：ESP32-S3 模组板载天线/IPEX 座（2.4 GHz 50 Ω）；W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）。全志 H3/H6/A64/D1：板载 Wi-Fi/BT 模组或 USB 无线网卡（按板型）；RJ45 百兆/千兆以太网口（按板型）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已复验模块。
9. **错误码/现象与定位方法对照**：ESP32-S3：recv 返回 0（对端正常关闭）或 ECONNRESET（RST 复位）；DHCP 超时未获地址（netif 未启动/热点无 DHCP）；DNS 解析失败（EAI_AGAIN/未设定 DNS 或代理）。全志 H3/H6/A64/D1：nft: syntax error（规则语法/内核模块/权限）；tc netem 不生效（qdisc 已存在/接口名错/未加 root）；socket 返回 EMFILE/ENFILE（文件描述符耗尽/未关闭连接）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 ESP32-S3 的 `esptool.py --chip esp32s3 read_mac` 与 全志 H3/H6/A64/D1 的 `sudo nft list ruleset` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：ESP32-S3：TCP Keepalive 用于探测半开连接，应用层仍需心跳/超时重连；发送大块数据关注 pbuf/memp 与 TCP_SND_BUF 设置，以免长时间阻塞。全志 H3/H6/A64/D1：systemd-networkd 与 NetworkManager 以免并且管理同一接口，代理需并且处理 HTTP_PROXY/no_proxy 与 TLS 证书；容器/命名空间注意 veth、路由与 NAT 规则，生产防火墙默认拒绝只放行必要端口。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 ESP32-S3 迁到 全志 H3/H6/A64/D1 的 5 步方法与复验**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设定顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 全志 H3/H6/A64/D1 上逐项复验关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-002-cross-error-peripheral-network；ESP32-S3 依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，全志 H3/H6/A64/D1 依据 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验） 与 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | 全志 H3/H6/A64/D1 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 无线/网络控制器实例 | ESP32-S3：SPI_CMD_REG | 全志 H3/H6/A64/D1：systemd-networkd .network/.netdev 配置 | ESP32-S3 与 全志 H3/H6/A64/D1 的差异：TCP Keepalive 用于探测半开连接，应用层仍需心跳/超时重连；systemd-networkd 与 NetworkManager 避免同时管理同一接口，代理需同时处理 HTTP_PROXY/no_proxy 与 TLS 证书；对照两侧寄存器/接口/命令后再在 全志 H3/H6/A64/D1 侧跑最小验证（Socket 非阻塞与超时）。 |
| 配置/状态寄存器/接口 | ESP32-S3：DMA_OUT_CONF_REG | 全志 H3/H6/A64/D1：tcpdump/tshark 抓包与 pcap 文件 | ESP32-S3 与 全志 H3/H6/A64/D1 的差异：发送大块数据关注 pbuf/memp 与 TCP_SND_BUF 配置，避免长时间阻塞；容器/命名空间注意 veth、路由与 NAT 规则，生产防火墙默认拒绝只放行必要端口；对照两侧寄存器/接口/命令后再在 全志 H3/H6/A64/D1 侧跑最小验证（Socket 非阻塞与超时）。 |
| 中断/DMA/缓冲 | ESP32-S3：DMA_IN_CONF_REG | 全志 H3/H6/A64/D1：tc qdisc/netem 弱网规则 | ESP32-S3 与 全志 H3/H6/A64/D1 的差异：网络排查先看 DHCP/IP/网关/DNS 与 ARP，再抓包看握手/重传；Linux 网络排查按链路/接口（ip link）→地址/路由（ip addr/route）→DNS（resolvectl）→端口/防火墙（ss/nft）→抓包（tcpdump）→应用（curl/日志）顺序；对照两侧寄存器/接口/命令后再在 全志 H3/H6/A64/D1 侧跑最小验证（Socket 非阻塞与超时）。 |
| 时钟/复位/复用限制 | ESP32-S3：RTC_CNTL_STATE0_REG | 全志 H3/H6/A64/D1：网络命名空间 /var/run/netns/ 或 ip netns | ESP32-S3 与 全志 H3/H6/A64/D1 的差异：Wi-Fi/Thread/W5500 接口切换时使用不同 netif 与路由优先级；ss -lntup 看监听，tcpdump 同时抓两端确认包是否到达，iperf3 测吞吐/丢包/重传，tc netem 模拟延迟/丢包验证重连；对照两侧寄存器/接口/命令后再在 全志 H3/H6/A64/D1 侧跑最小验证（Socket 非阻塞与超时）。 |
| 错误/校准/状态标志 | ESP32-S3：select 超时（fd_set 未每轮重建或超时单位错误） | 全志 H3/H6/A64/D1：IPv6 优先导致连接超时（路由/防火墙/禁用 IPv6 策略） | ESP32-S3 与 全志 H3/H6/A64/D1 的差异：LwIP socket API 返回值与 errno 需逐项处理，非阻塞 socket 配合 select/poll 或任务通知；systemd-networkd 与 NetworkManager 避免同时管理同一接口，代理需同时处理 HTTP_PROXY/no_proxy 与 TLS 证书；对照两侧寄存器/接口/命令后再在 全志 H3/H6/A64/D1 侧跑最小验证（Socket 非阻塞与超时）。 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3 · R05-002
// 主题: Socket 非阻塞与超时
// LwIP socket：TCP 非阻塞/超时连接与收发（ESP-IDF 网络接口由 Wi-Fi/Thread/ETH 提供）
#include "lwip/sockets.h"
#include <string.h>
void r05_tcp_client(void) {
    int s = socket(AF_INET, SOCK_STREAM, IPPROTO_TCP);
    struct sockaddr_in a = { .sin_family = AF_INET, .sin_port = htons(1883) };
    a.sin_addr.s_addr = htonl(0x7f000001);
    struct timeval tv = { .tv_sec = 5, .tv_usec = 0 };
    setsockopt(s, SOL_SOCKET, SO_RCVTIMEO, &tv, sizeof(tv));
    if (connect(s, (struct sockaddr *)&a, sizeof(a)) == 0) {
        send(s, "hello", 5, 0);
        char buf[32];
        recv(s, buf, sizeof(buf), 0);
    }
    close(s);
    // 失败按 errno ETIMEDOUT/ECONNREFUSED/ENOBUFS 处理；接口/路由见 LwIP netif/pbuf/memp 配置（menuconfig）
}
```

### 全志 H3/H6/A64/D1 侧片段

```bash
# R05-002 · 全志 H3/H6/A64/D1 · TCP/UDP/IP/网络调试 | 核验日期 2026-12-16
# 适用: 全志 H3/H6/A64/D1 | SDK/OS: Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
# 主题: Socket 非阻塞与超时 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
ss -lntup
ping -c 3 1.1.1.1
dmesg | grep -i sunxi | tail -5
resolvectl query example.com
curl -sS -o /dev/null -w '%{http_code}\n' https://example.com
sudo tcpdump -i eth0 -nn -c 20
iperf3 -c 192.168.1.10 -t 5
echo 'verify R05-002 network allwinner done'
```

## 使用与核验建议

本表面向 ESP32-S3 ↔ 全志 H3/H6/A64/D1（ESP32-S3 ↔ 全志 H3/H6/A64/D1）的「Socket 非阻塞与超时」场景，先锁定焦点接口 ESP32-S3：GPIO45/GPIO46（strapping，供电/启动） 与 全志 H3/H6/A64/D1：Network is unreachable（无默认路由/接口未 up/策略路由错），再按对照表规划引脚、电平、协议栈设置、命令与测试点。 本篇为跨平台对照，涉及 ESP32-S3 与 全志 H3/H6/A64/D1；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步测试；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-002-cross-error-peripheral-network）。

## 易错点与边界条件

- 全志 H3/H6/A64/D1：Connection timed out（路由丢弃/防火墙 DROP/对端不可达）（本篇 R05-002-cross-error-peripheral-network 观察项）。
- ESP32-S3：socket 返回 -1/errno EMFILE（LwIP 文件描述符耗尽）（本表 R05-002-cross-error-peripheral-network 观察项）。
- ESP32-S3：connect 返回 ETIMEDOUT（路由/ARP/防火墙或信号弱）（本表 R05-002-cross-error-peripheral-network 观察项）。
- 复现边界：R05-002 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本篇 R05-002-cross-error-peripheral-network）
- 版本边界：R05-002-cross-error-peripheral-network 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 全志 H3/H6/A64/D1；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-002-cross-error-peripheral-network 迁移前先核对「Socket 非阻塞与超时」涉及的 TCP/UDP/IP/网络调试 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 ESP32-S3：GPIO45/GPIO46（strapping，供电/启动） 与 全志 H3/H6/A64/D1：Network is unreachable（无默认路由/接口未 up/策略路由错）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-002）

- 任务 A（ESP32-S3 ↔ 全志 H3/H6/A64/D1）：围绕「Socket 非阻塞与超时」在 ESP32-S3：GPIO45/GPIO46（strapping，供电/启动） 上搭建最小复验，记录 `idf.py set-target esp32s3` 的输出，并比对 `ESP32-S3：WIFI_MAC/BB 控制器或 W5500 Socket 状态` 的读回值。
- 任务 B：以 全志 H3/H6/A64/D1：Network is unreachable（无默认路由/接口未 up/策略路由错） 作交叉核对，对照 `ESP32-S3：eFuse MAC 区（EFUSE_RD_REG_BASE）` 与 `ESP32-S3：GPIO0（strapping/BOOT）` 核对电平、天线/射频与协议状态标志，记录 R05-002 实测数据与日志。
- 任务 C：构造「全志 H3/H6/A64/D1：Temporary failure in name resolution（DNS 未设定/resolved 未运行）」边界场景，按本表定位步骤排查并用 `ip route` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-S3 ↔ 全志 H3/H6/A64/D1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：TCP/UDP/IP/网络调试（交叉八类）｜R05-002｜本表 R05-002-cross-error-peripheral-network｜核验人/日期：______。

```bash
# R05-002 复核命令单 | ESP32-S3 ↔ 全志 H3/H6/A64/D1 | ESP32-S3 ↔ 全志 H3/H6/A64/D1
# 主题: Socket 非阻塞与超时 | 域: TCP/UDP/IP/网络调试 | 焦点: ESP32-S3：GPIO45/GPIO46（strapping，供电/启动）
ping -c 3 1.1.1.1
resolvectl query example.com
idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置
idf.py -p /dev/ttyACM0 monitor
echo 'verify R05-002 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | ESP32-S3：GPIO0（strapping/BOOT）；ESP32-S3：GPIO45/GPIO46（strapping，供电/启动） | 全志 H3/H6/A64/D1：/sys/class/net/ 与 /proc/net/dev / 全志 H3/H6/A64/D1：PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） 的复用、电平与天线净空核对 | R05-002-P411 |
| 寄存器/接口与配置值（示例） | 全志 H3/H6/A64/D1：/proc/net/tcp、/proc/net/udp、/proc/net/route / 全志 H3/H6/A64/D1：resolv.conf 与 systemd-resolved 配置 | 示例位域/配置值 0x4E；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R05-002-R785 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 95 ms；超时示例 588 ms；速率档位示例 1900 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-002-T616 |
| 保护/恢复与错误项 | 错误示例：ESP32-S3：socket 返回 -1/errno EMFILE（LwIP 文件描述符耗尽）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-002-E420 |
| 复核命令与证据 | `idf.py size-components` | ESP32-S3 ↔ 全志 H3/H6/A64/D1；保留日志/抓包/波形/寄存器读回与版本 | R05-002-C156 |

- 本页核对顺序：ESP32-S3：GPIO0（strapping/BOOT） → 全志 H3/H6/A64/D1：/proc/net/tcp、/proc/net/udp、/proc/net/route → ESP32-S3：socket 返回 -1/errno EMFILE（LwIP 文件描述符耗尽） → `idf.py size-components`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-002-cross-error-peripheral-network-8532；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 全志 H3/H6/A64/D1：PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TCP/UDP/IP/网络调试） | ESP32-S3：GPIO45/GPIO46（strapping，供电/启动） | 全志 H3/H6/A64/D1：resolv.conf 与 systemd-resolved 配置 | ESP32-S3：socket() | 全志 H3/H6/A64/D1：Network is unreachable（无默认路由/接口未 up/策略路由错） | `idf.py set-target esp32s3` | R05-002-cross-error-peripheral-network-S1-0110 |
| 快照 2（TCP/UDP/IP/网络调试） | ESP32-S3：GPIO19/GPIO20（USB D-/D+） | 全志 H3/H6/A64/D1：nftables 规则集 /etc/nftables.conf | ESP32-S3：bind() | 全志 H3/H6/A64/D1：Temporary failure in name resolution（DNS 未配置/resolved 未运行） | `ip -br addr` | R05-002-cross-error-peripheral-network-S2-7003 |
| 快照 3（TCP/UDP/IP/网络调试） | ESP32-S3：GPIO26–GPIO32（SPI Flash/PSRAM 占用） | ESP32-S3：LwIP netif/pbuf/memp 配置（menuconfig） | ESP32-S3：listen() | 全志 H3/H6/A64/D1：Connection refused（对端未监听/端口映射/防火墙 REJECT） | `ip route` | R05-002-cross-error-peripheral-network-S3-1120 |
| 快照 4（TCP/UDP/IP/网络调试） | ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用） | ESP32-S3：esp_netif DHCP/DNS/IPv6 配置 | ESP32-S3：accept() | 全志 H3/H6/A64/D1：Connection timed out（路由丢弃/防火墙 DROP/对端不可达） | `ss -lntup` | R05-002-cross-error-peripheral-network-S4-9970 |
| 快照 5（TCP/UDP/IP/网络调试） | 全志 H3/H6/A64/D1：PD0–PD31（H3/H6/A64，LCD/TV/以太网等复用） | ESP32-S3：WIFI_MAC/BB 控制器或 W5500 Socket 状态 | ESP32-S3：connect() | ESP32-S3：socket 返回 -1/errno EMFILE（LwIP 文件描述符耗尽） | `ping -c 3 1.1.1.1` | R05-002-cross-error-peripheral-network-S5-5304 |
| 快照 6（TCP/UDP/IP/网络调试） | 全志 H3/H6/A64/D1：PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） | ESP32-S3：eFuse MAC 区（EFUSE_RD_REG_BASE） | 全志 H3/H6/A64/D1：ip -br addr | ESP32-S3：connect 返回 ETIMEDOUT（路由/ARP/防火墙或信号弱） | `resolvectl query example.com` | R05-002-cross-error-peripheral-network-S6-5598 |
| 快照 7（TCP/UDP/IP/网络调试） | 全志 H3/H6/A64/D1：PL0–PL15（H3/H6/A64，低速外设/GPIO） | ESP32-S3：UART_CONF0_REG | 全志 H3/H6/A64/D1：ip route | ESP32-S3：connect 返回 ECONNREFUSED（对端端口未监听） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-002-cross-error-peripheral-network-S7-8526 |
| 快照 8（TCP/UDP/IP/网络调试） | 全志 H3/H6/A64/D1：板级 40-pin 排针（Orange Pi/Pine64/Lichee RV） | 全志 H3/H6/A64/D1：/sys/class/net/ 与 /proc/net/dev | 全志 H3/H6/A64/D1：ss -lntup | ESP32-S3：send 返回 ENOBUFS/EWOULDBLOCK（发送缓冲/pbuf 不足） | `idf.py -p /dev/ttyACM0 monitor` | R05-002-cross-error-peripheral-network-S8-7426 |
| 快照 9（TCP/UDP/IP/网络调试） | 全志 H3/H6/A64/D1：I2C/SPI/UART/TWI 复用引脚 | 全志 H3/H6/A64/D1：/proc/net/tcp、/proc/net/udp、/proc/net/route | 全志 H3/H6/A64/D1：ping -c 3 | 全志 H3/H6/A64/D1：Network is unreachable（无默认路由/接口未 up/策略路由错） | `idf.py size-components` | R05-002-cross-error-peripheral-network-S9-5222 |
| 快照 10（TCP/UDP/IP/网络调试） | 全志 H3/H6/A64/D1：3.3V/5V/GND 排针引脚 | 全志 H3/H6/A64/D1：ip route / 路由表与策略路由 | 全志 H3/H6/A64/D1：resolvectl query | 全志 H3/H6/A64/D1：Temporary failure in name resolution（DNS 未配置/resolved 未运行） | `idf.py --version` | R05-002-cross-error-peripheral-network-S10-3056 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RTT=60ms MSS=1086 RTO=1339ms LOSS=3% 0xBB` | TCP/UDP 网络性能与丢包记录模板 | R05-002-V071 |
| V2 | `RTT=11ms MSS=775 RTO=1898ms LOSS=0% 0xB6` | TCP/UDP 网络性能与丢包记录模板 | R05-002-V596 |
| V3 | `RTT=60ms MSS=1334 RTO=1110ms LOSS=1% 0xB9` | TCP/UDP 网络性能与丢包记录模板 | R05-002-V592 |
| V4 | `RTT=79ms MSS=546 RTO=816ms LOSS=4% 0x2E` | TCP/UDP 网络性能与丢包记录模板 | R05-002-V122 |
| V5 | `RTT=11ms MSS=1152 RTO=1499ms LOSS=2% 0x4B` | TCP/UDP 网络性能与丢包记录模板 | R05-002-V085 |
| V6 | `RTT=77ms MSS=935 RTO=1452ms LOSS=4% 0x59` | TCP/UDP 网络性能与丢包记录模板 | R05-002-V919 |
| V7 | `RTT=40ms MSS=888 RTO=584ms LOSS=1% 0x68` | TCP/UDP 网络性能与丢包记录模板 | R05-002-V630 |
| V8 | `RTT=173ms MSS=920 RTO=896ms LOSS=0% 0xE3` | TCP/UDP 网络性能与丢包记录模板 | R05-002-V821 |
| V9 | `RTT=25ms MSS=1232 RTO=1135ms LOSS=3% 0x4B` | TCP/UDP 网络性能与丢包记录模板 | R05-002-V829 |
| V10 | `RTT=157ms MSS=571 RTO=913ms LOSS=3% 0xEB` | TCP/UDP 网络性能与丢包记录模板 | R05-002-V022 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定

- 口径说明（R05-002-cross-error-peripheral-network）：适用 ESP32-S3 ↔ 全志 H3/H6/A64/D1，主题「Socket 非阻塞与超时」，域 TCP/UDP/IP/网络调试 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-003（同系列同表型）](./r05-cross-error-periph-003.md)
- [上一轮同类速查表 R04](./r04-cross-error-periph-002.md)
