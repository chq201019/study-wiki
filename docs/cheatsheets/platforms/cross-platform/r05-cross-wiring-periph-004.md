---
title: "跨平台模块接线｜ESP32-S3 ↔ RK3568/RK3566/RK3588 外设/寄存器速查表：网络抓包 tcpdump/Wireshark（ESP32-S3 ↔ RK3568/RK3566/RK3588 · R05-004）"
description: "ESP32-S3 ↔ RK3568/RK3566/RK3588 外设/寄存器速查表：网络抓包 tcpdump/Wireshark；适用 ESP32-S3 ↔ RK3568/RK3566/RK3588 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-wiring"
  - "topic/network"
  - "network"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-wiring"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ RK3568/RK3566/RK3588 / ESP32-S3 ↔ RK3568/RK3566/RK3588 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
---

# 跨平台模块接线｜ESP32-S3 ↔ RK3568/RK3566/RK3588 外设/寄存器速查表：网络抓包 tcpdump/Wireshark（ESP32-S3 ↔ RK3568/RK3566/RK3588 · R05-004）

> **适用型号/版本**：ESP32-S3 ↔ RK3568/RK3566/RK3588（代表：ESP32-S3 ↔ RK3568/RK3566/RK3588）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-004 ｜ **本页**：R05-004-cross-wiring-peripheral-network

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ RK3568/RK3566/RK3588
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TCP/UDP/IP/网络调试：网络抓包 tcpdump/Wireshark
- 能力口径A：ESP32-S3 的 TCP/UDP/IP/网络调试 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。
- 能力口径B：RK3568/RK3566/RK3588 的 TCP/UDP/IP/网络调试 采用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本核对）。
- 表型/平台组：外设/寄存器（cross-platform / cross-wiring）
- 核验日期：2026-12-16
- 本页编号：R05-004-cross-wiring-peripheral-network

## 12 个核心要点

1. **跨平台对照范围｜跨平台模块接线：ESP32-S3 ↔ RK3568/RK3566/RK3588**：本页比较 ESP32-S3 与 RK3568/RK3566/RK3588 在「网络抓包 tcpdump/Wireshark」（TCP/UDP/IP/网络调试）上的真实差异，核验日期 2026-12-16，本表编号 R05-004-cross-wiring-peripheral-network；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x 与 ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：ESP32-S3：运用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查。（ESP32-S3 的 TCP/UDP/IP/网络调试 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。）；RK3568/RK3566/RK3588：运用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位异常。（RK3568/RK3566/RK3588 的 TCP/UDP/IP/网络调试 运用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本比对）。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否需电平转换/AT 网关/W5500/证书与协议栈移植；焦点 GPIO26–GPIO32（SPI Flash/PSRAM 占用） 与 tcpdump -i eth0 -nn 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用）；GPIO1/GPIO2（ADC1/普通 IO）。RK3568/RK3566/RK3588：RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计）；USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格）。ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RK3568/RK3566/RK3588：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设定顺序对照**：ESP32-S3：SPI_CMD_REG；DMA_OUT_CONF_REG；DMA_IN_CONF_REG。RK3568/RK3566/RK3588：systemd-networkd .network/.netdev 设定；tcpdump/tshark 抓包与 pcap 文件；tc qdisc/netem 弱网规则。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与两侧 SDK 头文件复核复位值和保留位。
5. **API/命令与协议栈调用对照**：ESP32-S3：setsockopt()；select()；命令 `openocd -f board/esp32s3-builtin.cfg`。RK3568/RK3566/RK3588：curl -sS -o /dev/null -w '%&#123;http_code&#125;'；tcpdump -i eth0 -nn；命令 `curl -sS -o /dev/null -w '%{http_code}\n' https://example.com`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与复验方法**：主表 5 行按「网络抓包 tcpdump/Wireshark」维度并且列出 ESP32-S3 与 RK3568/RK3566/RK3588 的引脚/控制器/API/错误/命令事实，代码片段含 ESP32-S3 侧与 RK3568/RK3566/RK3588 侧两份最小示例，查验卡/快照/示例向量均带 R05-004-cross-wiring-peripheral-network 定位码；先查验 GPIO26–GPIO32（SPI Flash/PSRAM 占用） 与 tcpdump -i eth0 -nn 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，切勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 TCP/UDP/IP/网络调试 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：ESP32-S3 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-S3 具体频段与天线按 DS；RK3568/RK3566/RK3588 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 负责驱动/固件按板型匹配；BLE/蓝牙低功耗（BLE）：ESP32-S3 内置 2.4 GHz BLE 控制器（ESP32-S3；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设定广播/连接参数；RK3568/RK3566/RK3588 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；以太网/LwIP（以太网）：ESP32-S3 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电；RK3568/RK3566/RK3588 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，运用 ip/ethtool 查验 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；Thread/Zigbee/802.15.4（Thread）：ESP32-S3 无内置 IEEE 802.15.4，本表按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；RK3568/RK3566/RK3588 若作为 Thread 边界路由器，运用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32-S3 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；RK3568/RK3566/RK3588 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；MQTT/HTTP/应用协议（MQTT）：ESP32-S3 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；RK3568/RK3566/RK3588 在 Linux 用户态运用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TLS/DTLS/安全连接（TLS）：ESP32-S3 运用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设定），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设定启用；证书与时间源由应用提供；RK3568/RK3566/RK3588 运用 OpenSSL 用户态库/命令行与系统 CA 信任库校测试书，curl/openssl s_client 测试 HTTPS/MQTT over TLS；服务端可设定 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设定时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：ESP32-S3：ESP32-S3 模组板载天线/IPEX 座（2.4 GHz 50 Ω）；W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）。RK3568/RK3566/RK3588：板载 Wi-Fi/BT 模组（按板型与天线 IPEX 座）；RJ45 千兆以太网口（按板型）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已测试模块。
9. **错误码/现象与定位方法对照**：ESP32-S3：socket 返回 -1/errno EMFILE（LwIP 文件描述符耗尽）；connect 返回 ETIMEDOUT（路由/ARP/防火墙或信号弱）；connect 返回 ECONNREFUSED（对端端口未监听）。RK3568/RK3566/RK3588：socket 返回 EMFILE/ENFILE（文件描述符耗尽/未关闭连接）；ping 通但 HTTPS 失败（代理/MTU/TLS/防火墙 443）；IPv6 优先导致连接超时（路由/防火墙/禁用 IPv6 策略）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 ESP32-S3 的 `xtensa-esp32s3-elf-gdb build/app.elf` 与 RK3568/RK3566/RK3588 的 `sudo tcpdump -i eth0 -nn -c 20` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：ESP32-S3：发送大块数据关注 pbuf/memp 与 TCP_SND_BUF 设定，防止长时间阻塞；网络排查先看 DHCP/IP/网关/DNS 与 ARP，再抓包看握手/重传。RK3568/RK3566/RK3588：Linux 网络排查按链路/接口（ip link）→地址/路由（ip addr/route）→DNS（resolvectl）→端口/防火墙（ss/nft）→抓包（tcpdump）→应用（curl/日志）顺序；ss -lntup 看监听，tcpdump 并且抓两端核实包是否到达，iperf3 测吞吐/丢包/重传，tc netem 模拟延迟/丢包测试重连。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 ESP32-S3 迁到 RK3568/RK3566/RK3588 的 5 步方法与测试**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设定顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 RK3568/RK3566/RK3588 上逐项测试关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-004-cross-wiring-peripheral-network；ESP32-S3 根据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，RK3568/RK3566/RK3588 根据 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | RK3568/RK3566/RK3588 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 无线/网络控制器实例 | ESP32-S3：SPI_CMD_REG | RK3568/RK3566/RK3588：systemd-networkd .network/.netdev 配置 | ESP32-S3 与 RK3568/RK3566/RK3588 的差异：发送大块数据关注 pbuf/memp 与 TCP_SND_BUF 配置，避免长时间阻塞；Linux 网络排查按链路/接口（ip link）→地址/路由（ip addr/route）→DNS（resolvectl）→端口/防火墙（ss/nft）→抓包（tcpdump）→应用（curl/日志）顺序；对照两侧寄存器/接口/命令后再在 RK3568/RK3566/RK3588 侧跑最小验证（网络抓包 tcpdump/Wireshark）。 |
| 配置/状态寄存器/接口 | ESP32-S3：DMA_OUT_CONF_REG | RK3568/RK3566/RK3588：tcpdump/tshark 抓包与 pcap 文件 | ESP32-S3 与 RK3568/RK3566/RK3588 的差异：网络排查先看 DHCP/IP/网关/DNS 与 ARP，再抓包看握手/重传；ss -lntup 看监听，tcpdump 同时抓两端确认包是否到达，iperf3 测吞吐/丢包/重传，tc netem 模拟延迟/丢包验证重连；对照两侧寄存器/接口/命令后再在 RK3568/RK3566/RK3588 侧跑最小验证（网络抓包 tcpdump/Wireshark）。 |
| 中断/DMA/缓冲 | ESP32-S3：DMA_IN_CONF_REG | RK3568/RK3566/RK3588：tc qdisc/netem 弱网规则 | ESP32-S3 与 RK3568/RK3566/RK3588 的差异：Wi-Fi/Thread/W5500 接口切换时使用不同 netif 与路由优先级；systemd-networkd 与 NetworkManager 避免同时管理同一接口，代理需同时处理 HTTP_PROXY/no_proxy 与 TLS 证书；对照两侧寄存器/接口/命令后再在 RK3568/RK3566/RK3588 侧跑最小验证（网络抓包 tcpdump/Wireshark）。 |
| 时钟/复位/复用限制 | ESP32-S3：RTC_CNTL_STATE0_REG | RK3568/RK3566/RK3588：网络命名空间 /var/run/netns/ 或 ip netns | ESP32-S3 与 RK3568/RK3566/RK3588 的差异：LwIP socket API 返回值与 errno 需逐项处理，非阻塞 socket 配合 select/poll 或任务通知；容器/命名空间注意 veth、路由与 NAT 规则，生产防火墙默认拒绝只放行必要端口；对照两侧寄存器/接口/命令后再在 RK3568/RK3566/RK3588 侧跑最小验证（网络抓包 tcpdump/Wireshark）。 |
| 错误/校准/状态标志 | ESP32-S3：recv 返回 0（对端正常关闭）或 ECONNRESET（RST 复位） | RK3568/RK3566/RK3588：Temporary failure in name resolution（DNS 未配置/resolved 未运行） | ESP32-S3 与 RK3568/RK3566/RK3588 的差异：TCP Keepalive 用于探测半开连接，应用层仍需心跳/超时重连；Linux 网络排查按链路/接口（ip link）→地址/路由（ip addr/route）→DNS（resolvectl）→端口/防火墙（ss/nft）→抓包（tcpdump）→应用（curl/日志）顺序；对照两侧寄存器/接口/命令后再在 RK3568/RK3566/RK3588 侧跑最小验证（网络抓包 tcpdump/Wireshark）。 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3 · R05-004
// 主题: 网络抓包 tcpdump/Wireshark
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

### RK3568/RK3566/RK3588 侧片段

```bash
# R05-004 · RK3568/RK3566/RK3588 · TCP/UDP/IP/网络调试 | 核验日期 2026-12-16
# 适用: RK3568/RK3566/RK3588 | SDK/OS: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
# 主题: 网络抓包 tcpdump/Wireshark | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
resolvectl query example.com
curl -sS -o /dev/null -w '%{http_code}\n' https://example.com
nmcli device status
sudo tcpdump -i eth0 -nn -c 20
iperf3 -c 192.168.1.10 -t 5
sudo nft list ruleset
sudo tc qdisc show dev eth0
echo 'verify R05-004 network rockchip done'
```

## 使用与核验建议

本表面向 ESP32-S3 ↔ RK3568/RK3566/RK3588（ESP32-S3 ↔ RK3568/RK3566/RK3588）的「网络抓包 tcpdump/Wireshark」场景，先锁定焦点接口 ESP32-S3：UART_CONF0_REG 与 ESP32-S3：socket 返回 -1/errno EMFILE（LwIP 文件描述符耗尽），再按对照表规划引脚、电平、协议栈设置、命令与复验点。 本篇为跨平台对照，涉及 ESP32-S3 与 RK3568/RK3566/RK3588；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步复验；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-004-cross-wiring-peripheral-network）。

## 易错点与边界条件

- RK3568/RK3566/RK3588：Temporary failure in name resolution（DNS 未设置/resolved 未运行）（本篇 R05-004-cross-wiring-peripheral-network 观察项）。
- RK3568/RK3566/RK3588：Connection refused（对端未监听/端口映射/防火墙 REJECT）（本篇 R05-004-cross-wiring-peripheral-network 观察项）。
- RK3568/RK3566/RK3588：Connection timed out（路由丢弃/防火墙 DROP/对端不可达）（本篇 R05-004-cross-wiring-peripheral-network 观察项）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RK3568/RK3566/RK3588：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 ESP32-S3：UART_CONF0_REG 的驱动能力、上下拉、耐压与天线匹配按本篇数据手册比对，实板异常先断电量测再上电。（本篇 R05-004-cross-wiring-peripheral-network）
- 版本边界：R05-004-cross-wiring-peripheral-network 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 RK3568/RK3566/RK3588；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-004-cross-wiring-peripheral-network 迁移前先核对「网络抓包 tcpdump/Wireshark」涉及的 TCP/UDP/IP/网络调试 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 ESP32-S3：UART_CONF0_REG 与 ESP32-S3：socket 返回 -1/errno EMFILE（LwIP 文件描述符耗尽）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-004）

- 任务 A（ESP32-S3 ↔ RK3568/RK3566/RK3588）：围绕「网络抓包 tcpdump/Wireshark」在 ESP32-S3：UART_CONF0_REG 上搭建最小复验，记录 `idf.py set-target esp32s3` 的输出，并比对 `ESP32-S3：WIFI_MAC/BB 控制器或 W5500 Socket 状态` 的读回值。
- 任务 B：以 ESP32-S3：socket 返回 -1/errno EMFILE（LwIP 文件描述符耗尽） 作交叉核对，对照 `ESP32-S3：eFuse MAC 区（EFUSE_RD_REG_BASE）` 与 `ESP32-S3：GPIO45/GPIO46（strapping，供电/启动）` 核对电平、天线/射频与协议状态标志，记录 R05-004 实测数据与日志。
- 任务 C：构造「ESP32-S3：send 返回 ENOBUFS/EWOULDBLOCK（发送缓冲/pbuf 不足）」边界场景，按本表定位步骤排查并用 `ip route` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-S3 ↔ RK3568/RK3566/RK3588｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：TCP/UDP/IP/网络调试（交叉八类）｜R05-004｜本篇 R05-004-cross-wiring-peripheral-network｜核验人/日期：______。

```bash
# R05-004 复核命令单 | ESP32-S3 ↔ RK3568/RK3566/RK3588 | ESP32-S3 ↔ RK3568/RK3566/RK3588
# 主题: 网络抓包 tcpdump/Wireshark | 域: TCP/UDP/IP/网络调试 | 焦点: ESP32-S3：UART_CONF0_REG
ping -c 3 1.1.1.1
resolvectl query example.com
idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置
idf.py -p /dev/ttyACM0 monitor
echo 'verify R05-004 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | ESP32-S3：GPIO45/GPIO46（strapping，供电/启动）；ESP32-S3：GPIO26–GPIO32（SPI Flash/PSRAM 占用） | RK3568/RK3566/RK3588：/sys/class/net/ 与 /proc/net/dev / RK3568/RK3566/RK3588：GPIO3_A0–GPIO3_D7（bank3） 的复用、电平与天线净空核对 | R05-004-P906 |
| 寄存器/接口与配置值（示例） | RK3568/RK3566/RK3588：/proc/net/tcp、/proc/net/udp、/proc/net/route / RK3568/RK3566/RK3588：resolv.conf 与 systemd-resolved 配置 | 示例位域/配置值 0x16；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R05-004-R014 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 61 ms；超时示例 1008 ms；速率档位示例 1600 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-004-T502 |
| 保护/恢复与错误项 | 错误示例：RK3568/RK3566/RK3588：Connection refused（对端未监听/端口映射/防火墙 REJECT）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-004-E011 |
| 复核命令与证据 | `idf.py size-components` | ESP32-S3 ↔ RK3568/RK3566/RK3588；保留日志/抓包/波形/寄存器读回与版本 | R05-004-C926 |

- 本页核对顺序：ESP32-S3：GPIO45/GPIO46（strapping，供电/启动） → RK3568/RK3566/RK3588：/proc/net/tcp、/proc/net/udp、/proc/net/route → RK3568/RK3566/RK3588：Connection refused（对端未监听/端口映射/防火墙 REJECT） → `idf.py size-components`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-004-cross-wiring-peripheral-network-5553；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 RK3568/RK3566/RK3588：GPIO3_A0–GPIO3_D7（bank3）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TCP/UDP/IP/网络调试） | ESP32-S3：GPIO26–GPIO32（SPI Flash/PSRAM 占用） | RK3568/RK3566/RK3588：resolv.conf 与 systemd-resolved 配置 | ESP32-S3：socket() | ESP32-S3：connect 返回 ECONNREFUSED（对端端口未监听） | `idf.py set-target esp32s3` | R05-004-cross-wiring-peripheral-network-S1-0211 |
| 快照 2（TCP/UDP/IP/网络调试） | ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用） | RK3568/RK3566/RK3588：nftables 规则集 /etc/nftables.conf | ESP32-S3：bind() | ESP32-S3：send 返回 ENOBUFS/EWOULDBLOCK（发送缓冲/pbuf 不足） | `ip -br addr` | R05-004-cross-wiring-peripheral-network-S2-7678 |
| 快照 3（TCP/UDP/IP/网络调试） | RK3568/RK3566/RK3588：GPIO0_A0–GPIO0_D7（bank0） | ESP32-S3：LwIP netif/pbuf/memp 配置（menuconfig） | ESP32-S3：listen() | RK3568/RK3566/RK3588：Network is unreachable（无默认路由/接口未 up/策略路由错） | `ip route` | R05-004-cross-wiring-peripheral-network-S3-6892 |
| 快照 4（TCP/UDP/IP/网络调试） | RK3568/RK3566/RK3588：GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | ESP32-S3：esp_netif DHCP/DNS/IPv6 配置 | ESP32-S3：accept() | RK3568/RK3566/RK3588：Temporary failure in name resolution（DNS 未配置/resolved 未运行） | `ss -lntup` | R05-004-cross-wiring-peripheral-network-S4-1338 |
| 快照 5（TCP/UDP/IP/网络调试） | RK3568/RK3566/RK3588：GPIO2_A0–GPIO2_D7（bank2） | ESP32-S3：WIFI_MAC/BB 控制器或 W5500 Socket 状态 | ESP32-S3：connect() | RK3568/RK3566/RK3588：Connection refused（对端未监听/端口映射/防火墙 REJECT） | `ping -c 3 1.1.1.1` | R05-004-cross-wiring-peripheral-network-S5-5706 |
| 快照 6（TCP/UDP/IP/网络调试） | RK3568/RK3566/RK3588：GPIO3_A0–GPIO3_D7（bank3） | ESP32-S3：eFuse MAC 区（EFUSE_RD_REG_BASE） | RK3568/RK3566/RK3588：ip -br addr | RK3568/RK3566/RK3588：Connection timed out（路由丢弃/防火墙 DROP/对端不可达） | `resolvectl query example.com` | R05-004-cross-wiring-peripheral-network-S6-0384 |
| 快照 7（TCP/UDP/IP/网络调试） | RK3568/RK3566/RK3588：GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） | ESP32-S3：UART_CONF0_REG | RK3568/RK3566/RK3588：ip route | ESP32-S3：socket 返回 -1/errno EMFILE（LwIP 文件描述符耗尽） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-004-cross-wiring-peripheral-network-S7-9331 |
| 快照 8（TCP/UDP/IP/网络调试） | RK3568/RK3566/RK3588：板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） | RK3568/RK3566/RK3588：/sys/class/net/ 与 /proc/net/dev | RK3568/RK3566/RK3588：ss -lntup | ESP32-S3：connect 返回 ETIMEDOUT（路由/ARP/防火墙或信号弱） | `idf.py -p /dev/ttyACM0 monitor` | R05-004-cross-wiring-peripheral-network-S8-5688 |
| 快照 9（TCP/UDP/IP/网络调试） | ESP32-S3：GPIO0（strapping/BOOT） | RK3568/RK3566/RK3588：/proc/net/tcp、/proc/net/udp、/proc/net/route | RK3568/RK3566/RK3588：ping -c 3 | ESP32-S3：connect 返回 ECONNREFUSED（对端端口未监听） | `idf.py size-components` | R05-004-cross-wiring-peripheral-network-S9-9948 |
| 快照 10（TCP/UDP/IP/网络调试） | ESP32-S3：GPIO3（strapping，JTAG 选择） | RK3568/RK3566/RK3588：ip route / 路由表与策略路由 | RK3568/RK3566/RK3588：resolvectl query | ESP32-S3：send 返回 ENOBUFS/EWOULDBLOCK（发送缓冲/pbuf 不足） | `idf.py --version` | R05-004-cross-wiring-peripheral-network-S10-6502 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RTT=156ms MSS=814 RTO=309ms LOSS=0% 0x00` | TCP/UDP 网络性能与丢包记录模板 | R05-004-V513 |
| V2 | `RTT=99ms MSS=645 RTO=1575ms LOSS=3% 0x4B` | TCP/UDP 网络性能与丢包记录模板 | R05-004-V559 |
| V3 | `RTT=110ms MSS=1011 RTO=1598ms LOSS=0% 0x98` | TCP/UDP 网络性能与丢包记录模板 | R05-004-V852 |
| V4 | `RTT=116ms MSS=1034 RTO=1575ms LOSS=0% 0x33` | TCP/UDP 网络性能与丢包记录模板 | R05-004-V403 |
| V5 | `RTT=139ms MSS=1011 RTO=755ms LOSS=3% 0x50` | TCP/UDP 网络性能与丢包记录模板 | R05-004-V796 |
| V6 | `RTT=116ms MSS=1091 RTO=758ms LOSS=3% 0x12` | TCP/UDP 网络性能与丢包记录模板 | R05-004-V149 |
| V7 | `RTT=16ms MSS=1094 RTO=1113ms LOSS=4% 0x73` | TCP/UDP 网络性能与丢包记录模板 | R05-004-V763 |
| V8 | `RTT=19ms MSS=549 RTO=1114ms LOSS=3% 0x95` | TCP/UDP 网络性能与丢包记录模板 | R05-004-V870 |
| V9 | `RTT=14ms MSS=550 RTO=443ms LOSS=0% 0x31` | TCP/UDP 网络性能与丢包记录模板 | R05-004-V357 |
| V10 | `RTT=15ms MSS=779 RTO=300ms LOSS=0% 0x65` | TCP/UDP 网络性能与丢包记录模板 | R05-004-V429 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档

- 口径说明（R05-004-cross-wiring-peripheral-network）：适用 ESP32-S3 ↔ RK3568/RK3566/RK3588，主题「网络抓包 tcpdump/Wireshark」，域 TCP/UDP/IP/网络调试 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-005（同系列同表型）](./r05-cross-wiring-periph-005.md)
- [上一轮同类速查表 R04](./r04-cross-wiring-periph-004.md)
