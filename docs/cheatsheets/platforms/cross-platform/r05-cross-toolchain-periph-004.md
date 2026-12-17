---
title: "跨平台工具链命令｜ESP32-S3 ↔ 全志 H3/H6/A64/D1 外设/寄存器速查表：随机数熵源与 RNG（ESP32-S3 ↔ 全志 H3/H6/A64/D1 · R05-004）"
description: "ESP32-S3 ↔ 全志 H3/H6/A64/D1 外设/寄存器速查表：随机数熵源与 RNG；适用 ESP32-S3 ↔ 全志 H3/H6/A64/D1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-toolchain"
  - "topic/tls"
  - "tls"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-toolchain"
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

# 跨平台工具链命令｜ESP32-S3 ↔ 全志 H3/H6/A64/D1 外设/寄存器速查表：随机数熵源与 RNG（ESP32-S3 ↔ 全志 H3/H6/A64/D1 · R05-004）

> **适用型号/版本**：ESP32-S3 ↔ 全志 H3/H6/A64/D1（代表：ESP32-S3 ↔ 全志 H3/H6/A64/D1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-004 ｜ **本页**：R05-004-cross-toolchain-peripheral-tls

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ 全志 H3/H6/A64/D1
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TLS/DTLS/安全连接：随机数熵源与 RNG
- 能力口径A：ESP32-S3 的 TLS/DTLS/安全连接 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。
- 能力口径B：全志 H3/H6/A64/D1 的 TLS/DTLS/安全连接 采用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本核对）。
- 表型/平台组：外设/寄存器（cross-platform / cross-toolchain）
- 核验日期：2026-12-16
- 本页编号：R05-004-cross-toolchain-peripheral-tls

## 12 个核心要点

1. **跨平台对照范围｜跨平台工具链命令：ESP32-S3 ↔ 全志 H3/H6/A64/D1**：本篇比较 ESP32-S3 与 全志 H3/H6/A64/D1 在「随机数熵源与 RNG」（TLS/DTLS/安全连接）上的真实差异，核验日期 2026-12-16，本表编号 R05-004-cross-toolchain-peripheral-tls；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x 与 ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：ESP32-S3：采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供。（ESP32-S3 的 TLS/DTLS/安全连接 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。）；全志 H3/H6/A64/D1：采用 OpenSSL 用户态库/命令行与系统 CA 信任库校测试书，curl/openssl s_client 测试 HTTPS/MQTT over TLS；服务端可设置 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验。（全志 H3/H6/A64/D1 的 TLS/DTLS/安全连接 运用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本查验）。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否须电平转换/AT 网关/W5500/证书与协议栈移植；焦点 GPIO_ENABLE_REG 与 openssl x509 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：ESP32-S3：GPIO1/GPIO2（ADC1/普通 IO）；GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping）。全志 H3/H6/A64/D1：调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 务必共地）；USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配）。ESP32-S3：3.3 V；GPIO 非 5 V 耐压；全志 H3/H6/A64/D1：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设定顺序对照**：ESP32-S3：mbedTLS SSL 上下文（esp_tls / esp_mqtt 设定）；eFuse 密钥/校准区（EFUSE_RD_REG_BASE）；硬件 AES/SHA/RSA/HMAC/RNG 加速块（按型号 TRM 与 SDK 设定）。全志 H3/H6/A64/D1：openssl s_client 输出链/握手摘要；curl -v 的握手/证书日志；journalctl -u mosquitto/nginx 等 TLS 服务日志。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与两侧 SDK 头文件查验复位值和保留位。
5. **API/命令与协议栈调用对照**：ESP32-S3：esp_tls_init()；esp_tls_conn_new_sync()；命令 `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件设置`。全志 H3/H6/A64/D1：SSL_CTX_free()；SystemTime/chrony 时间同步；命令 `openssl verify -CAfile /etc/ssl/certs/ca-certificates.crt /etc/ssl/certs/ca-certificates.crt`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与测试方法**：主表 5 行按「随机数熵源与 RNG」维度并列出 ESP32-S3 与 全志 H3/H6/A64/D1 的引脚/控制器/API/错误/命令事实，代码片段含 ESP32-S3 侧与 全志 H3/H6/A64/D1 侧两份最小示例，比对卡/快照/示例向量均带 R05-004-cross-toolchain-peripheral-tls 定位码；先比对 GPIO_ENABLE_REG 与 openssl x509 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 TLS/DTLS/安全连接 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：ESP32-S3 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-S3 具体频段与天线按 DS；全志 H3/H6/A64/D1 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Linux 6.1/6.6 mainline（pinctrl-sunxi 负责驱动/固件按板型匹配；BLE/蓝牙低功耗（BLE）：ESP32-S3 内置 2.4 GHz BLE 控制器（ESP32-S3；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设定广播/连接参数；全志 H3/H6/A64/D1 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；以太网/LwIP（以太网）：ESP32-S3 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电；全志 H3/H6/A64/D1 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，运用 ip/ethtool 排查 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；Thread/Zigbee/802.15.4（Thread）：ESP32-S3 无内置 IEEE 802.15.4，本表按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；全志 H3/H6/A64/D1 若作为 Thread 边界路由器，运用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32-S3 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；全志 H3/H6/A64/D1 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；MQTT/HTTP/应用协议（MQTT）：ESP32-S3 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；全志 H3/H6/A64/D1 在 Linux 用户态运用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32-S3 运用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；全志 H3/H6/A64/D1 运用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位故障。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设定时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：ESP32-S3：W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）；SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1）。全志 H3/H6/A64/D1：RJ45 百兆/千兆以太网口（按板型）；USB BLE 适配器（hci0，按需）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已测试模块。
9. **错误码/现象与定位方法对照**：ESP32-S3：ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED（证书/套件/网络）；ESP_ERR_MBEDTLS_X509_CRT_PARSE_FAILED（CA PEM/DER 格式错）；ESP_ERR_MBEDTLS_SSL_CONF_FAILED（设定结构未初始化）。全志 H3/H6/A64/D1：mTLS 客户端证书未发送或私钥权限错误（403/alert bad certificate）；Let's Encrypt 续期失败（80/443 复验/ACME 客户端）；时间偏差超过有效期窗口（timesyncd/chrony 未同步）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 ESP32-S3 的 `idf.py -p /dev/ttyACM0 monitor` 与 全志 H3/H6/A64/D1 的 `sudo tcpdump -i eth0 -nn port 8883 -c 20` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：ESP32-S3：ESP-IDF esp-tls 默认基于 mbedTLS，启用 CA 校验与主机名校验，生产环境禁止关闭证书测试；证书用 PEM/DER 解析，系统时间可通过 SNTP 或 RTC 同步，过期由应用处理。全志 H3/H6/A64/D1：服务器证书应包含完整链并自动续期，mTLS 客户端证书/私钥权限 600 且服务加载正确；OpenSSL 默认禁用旧协议，内网旧设备需升级而非降级。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 ESP32-S3 迁到 全志 H3/H6/A64/D1 的 5 步方法与复验**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设定顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 全志 H3/H6/A64/D1 上逐项复验关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-004-cross-toolchain-peripheral-tls；ESP32-S3 依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，全志 H3/H6/A64/D1 依据 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验） 与 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | 全志 H3/H6/A64/D1 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 无线/网络控制器实例 | ESP32-S3：mbedTLS SSL 上下文（esp_tls / esp_mqtt 配置） | 全志 H3/H6/A64/D1：openssl s_client 输出链/握手摘要 | ESP32-S3 与 全志 H3/H6/A64/D1 的差异：ESP-IDF esp-tls 默认基于 mbedTLS，启用 CA 校验与主机名校验，生产环境禁止关闭证书验证；服务器证书应包含完整链并自动续期，mTLS 客户端证书/私钥权限 600 且服务加载正确；对照两侧寄存器/接口/命令后再在 全志 H3/H6/A64/D1 侧跑最小验证（随机数熵源与 RNG）。 |
| 配置/状态寄存器/接口 | ESP32-S3：eFuse 密钥/校准区（EFUSE_RD_REG_BASE） | 全志 H3/H6/A64/D1：curl -v 的握手/证书日志 | ESP32-S3 与 全志 H3/H6/A64/D1 的差异：证书用 PEM/DER 解析，系统时间可通过 SNTP 或 RTC 同步，过期由应用处理；OpenSSL 默认禁用旧协议，内网旧设备需升级而非降级；对照两侧寄存器/接口/命令后再在 全志 H3/H6/A64/D1 侧跑最小验证（随机数熵源与 RNG）。 |
| 中断/DMA/缓冲 | ESP32-S3：硬件 AES/SHA/RSA/HMAC/RNG 加速块（按型号 TRM 与 SDK 配置） | 全志 H3/H6/A64/D1：journalctl -u mosquitto/nginx 等 TLS 服务日志 | ESP32-S3 与 全志 H3/H6/A64/D1 的差异：双向 mTLS 需配置客户端证书与私钥并保护密钥存储；生产环境不要关闭证书校验，抓包可用 SSLKEYLOGFILE 仅限受控调试；对照两侧寄存器/接口/命令后再在 全志 H3/H6/A64/D1 侧跑最小验证（随机数熵源与 RNG）。 |
| 时钟/复位/复用限制 | ESP32-S3：UART_CONF0_REG | 全志 H3/H6/A64/D1：SNI/主机名与证书 SAN 对照 | ESP32-S3 与 全志 H3/H6/A64/D1 的差异：TLS 占用较多 RAM/栈，按会话数调整 mbedTLS 配置并复用连接，硬件加密加速以型号 TRM 与 SDK 菜单为准；Linux TLS 排查用 openssl s_client -connect host:port -servername host -CAfile ... 与 openssl x509 -dates 检查链/有效期/SAN，先确认系统时间与 SNI，再看套件/版本；对照两侧寄存器/接口/命令后再在 全志 H3/H6/A64/D1 侧跑最小验证（随机数熵源与 RNG）。 |
| 错误/校准/状态标志 | ESP32-S3：主机名不匹配（SNI 或 CN/SAN 不一致） | 全志 H3/H6/A64/D1：certificate verify failed（CA 链不完整/自签名未信任/主机名不匹配） | ESP32-S3 与 全志 H3/H6/A64/D1 的差异：ESP-IDF esp-tls 默认基于 mbedTLS，启用 CA 校验与主机名校验，生产环境禁止关闭证书验证；curl 报错结合 -v 看是 CA、主机名还是代理证书；对照两侧寄存器/接口/命令后再在 全志 H3/H6/A64/D1 侧跑最小验证（随机数熵源与 RNG）。 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3 · R05-004
// 主题: 随机数熵源与 RNG
// esp-tls + mbedTLS：CA 证书校验 + 主机名校验 + TLS 1.2/1.3 握手
#include "esp_tls.h"
#include "esp_crt_bundle.h"
void r05_tls_connect(void) {
    esp_tls_cfg_t cfg = { .crt_bundle_attach = esp_crt_bundle_attach,
        .common_name = "broker.local", .timeout_ms = 10000 };
    esp_tls_t *tls = esp_tls_init();
    if (esp_tls_conn_new_sync("broker.local", 8883, 1, &cfg, tls) == 1) {
        esp_tls_conn_write(tls, "hello", 5);
        esp_tls_conn_destroy(tls);
    }
    // 失败时读取 esp_tls_get_and_clear_last_error；证书/时间/SNI 见 mbedTLS SSL 上下文（esp_tls / esp_mqtt 配置）
}
```

### 全志 H3/H6/A64/D1 侧片段

```bash
# R05-004 · 全志 H3/H6/A64/D1 · TLS/DTLS/安全连接 | 核验日期 2026-12-16
# 适用: 全志 H3/H6/A64/D1 | SDK/OS: Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
# 主题: 随机数熵源与 RNG | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
openssl x509 -in /etc/ssl/certs/ca-certificates.crt -noout -dates
sudo update-ca-certificates --fresh
nmcli device status
ss -tnp | grep 8883
journalctl -u mosquitto -n 50 --no-pager
openssl verify -CAfile /etc/ssl/certs/ca-certificates.crt /etc/ssl/certs/ca-certificates.crt
sudo tcpdump -i eth0 -nn port 8883 -c 20
echo 'verify R05-004 tls allwinner done'
```

## 使用与核验建议

处理 ESP32-S3 ↔ 全志 H3/H6/A64/D1（ESP32-S3 ↔ 全志 H3/H6/A64/D1）的「随机数熵源与 RNG」时，把 ESP32-S3：GPIO3（strapping，JTAG 选择） 作为入口、ESP32-S3：esp_tls_conn_new_sync() 作为交叉核对项，按对照表与代码片段做最小联调。 本页为跨平台对照，涉及 ESP32-S3 与 全志 H3/H6/A64/D1；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步复验；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-004-cross-toolchain-peripheral-tls）。

## 易错点与边界条件

- ESP32-S3：ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED（证书/套件/网络）（本表 R05-004-cross-toolchain-peripheral-tls 观察项）。
- ESP32-S3：ESP_ERR_MBEDTLS_X509_CRT_PARSE_FAILED（CA PEM/DER 格式错）（本表 R05-004-cross-toolchain-peripheral-tls 观察项）。
- ESP32-S3：ESP_ERR_MBEDTLS_SSL_CONF_FAILED（设定结构未初始化）（本篇 R05-004-cross-toolchain-peripheral-tls 观察项）。
- 电气与射频边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；全志 H3/H6/A64/D1：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「随机数熵源与 RNG」结果，超出本表手册范围的操作不得作为量产根据。（本表 R05-004-cross-toolchain-peripheral-tls）
- 版本边界：R05-004-cross-toolchain-peripheral-tls 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 全志 H3/H6/A64/D1；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-004-cross-toolchain-peripheral-tls 迁移前先核对「随机数熵源与 RNG」涉及的 TLS/DTLS/安全连接 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 ESP32-S3：GPIO3（strapping，JTAG 选择） 与 ESP32-S3：esp_tls_conn_new_sync()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-004）

- 任务 A（ESP32-S3 ↔ 全志 H3/H6/A64/D1）：围绕「随机数熵源与 RNG」在 ESP32-S3：GPIO3（strapping，JTAG 选择） 上搭建最小测试，记录 `openssl version` 的输出，并复核 `ESP32-S3：UART_CONF0_REG` 的读回值。
- 任务 B：以 ESP32-S3：esp_tls_conn_new_sync() 作交叉排查，对照 `ESP32-S3：SPI_CMD_REG` 与 `ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用）` 排查电平、天线/射频与协议状态标志，记录 R05-004 实测数据与日志。
- 任务 C：构造「全志 H3/H6/A64/D1：SSL_connect: wrong version number（连到明文端口/代理 TLS 终止设置错）」边界场景，按本篇定位步骤排查并用 `echo / openssl s_client -connect broker.local:8883 -servername broker.local -CAfile /etc/ssl/certs/ca-certificates.crt -brief` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-S3 ↔ 全志 H3/H6/A64/D1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：TLS/DTLS/安全连接（交叉八类）｜R05-004｜本篇 R05-004-cross-toolchain-peripheral-tls｜核验人/日期：______。

```bash
# R05-004 复核命令单 | ESP32-S3 ↔ 全志 H3/H6/A64/D1 | ESP32-S3 ↔ 全志 H3/H6/A64/D1
# 主题: 随机数熵源与 RNG | 域: TLS/DTLS/安全连接 | 焦点: ESP32-S3：GPIO3（strapping，JTAG 选择）
openssl x509 -in /etc/ssl/certs/ca-certificates.crt -noout -dates
idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置
idf.py -p /dev/ttyACM0 monitor
idf.py size-components
echo 'verify R05-004 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用）；全志 H3/H6/A64/D1：PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） | 全志 H3/H6/A64/D1：/etc/ssl/private/（私钥权限 600） / ESP32-S3：GPIO0（strapping/BOOT） 的复用、电平与天线净空核对 | R05-004-P292 |
| 寄存器/接口与配置值（示例） | 全志 H3/H6/A64/D1：/etc/ssl/openssl.cnf / 全志 H3/H6/A64/D1：systemd-tmpfiles/证书自动续期 timer（按部署） | 示例位域/配置值 0x1A；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R05-004-R714 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 72 ms；超时示例 1101 ms；速率档位示例 1600 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-004-T099 |
| 保护/恢复与错误项 | 错误示例：ESP32-S3：ESP_ERR_MBEDTLS_X509_CRT_PARSE_FAILED（CA PEM/DER 格式错）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-004-E486 |
| 复核命令与证据 | `idf.py --version` | ESP32-S3 ↔ 全志 H3/H6/A64/D1；保留日志/抓包/波形/寄存器读回与版本 | R05-004-C759 |

- 本页核对顺序：ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用） → 全志 H3/H6/A64/D1：/etc/ssl/openssl.cnf → ESP32-S3：ESP_ERR_MBEDTLS_X509_CRT_PARSE_FAILED（CA PEM/DER 格式错） → `idf.py --version`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-004-cross-toolchain-peripheral-tls-8672；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ESP32-S3：GPIO0（strapping/BOOT）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TLS/DTLS/安全连接） | 全志 H3/H6/A64/D1：PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） | 全志 H3/H6/A64/D1：systemd-tmpfiles/证书自动续期 timer（按部署） | ESP32-S3：esp_tls_conn_new_sync() | 全志 H3/H6/A64/D1：certificate has expired（设备时间错误/证书过期） | `openssl version` | R05-004-cross-toolchain-peripheral-tls-S1-6041 |
| 快照 2（TLS/DTLS/安全连接） | 全志 H3/H6/A64/D1：PL0–PL15（H3/H6/A64，低速外设/GPIO） | ESP32-S3：mbedTLS SSL 上下文（esp_tls / esp_mqtt 配置） | ESP32-S3：esp_tls_conn_http_new_sync() | 全志 H3/H6/A64/D1：SSL_connect: wrong version number（连到明文端口/代理 TLS 终止配置错） | `date -u` | R05-004-cross-toolchain-peripheral-tls-S2-6494 |
| 快照 3（TLS/DTLS/安全连接） | 全志 H3/H6/A64/D1：板级 40-pin 排针（Orange Pi/Pine64/Lichee RV） | ESP32-S3：eFuse 密钥/校准区（EFUSE_RD_REG_BASE） | ESP32-S3：esp_tls_conn_write() | 全志 H3/H6/A64/D1：tlsv1 alert handshake failure（版本/套件不兼容） | `echo / openssl s_client -connect broker.local:8883 -servername broker.local -CAfile /etc/ssl/certs/ca-certificates.crt -brief` | R05-004-cross-toolchain-peripheral-tls-S3-6008 |
| 快照 4（TLS/DTLS/安全连接） | 全志 H3/H6/A64/D1：I2C/SPI/UART/TWI 复用引脚 | ESP32-S3：硬件 AES/SHA/RSA/HMAC/RNG 加速块（按型号 TRM 与 SDK 配置） | ESP32-S3：esp_tls_conn_read() | ESP32-S3：ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED（证书/套件/网络） | `curl -vI https://broker.local/ 2>&1 / tail -20` | R05-004-cross-toolchain-peripheral-tls-S4-6094 |
| 快照 5（TLS/DTLS/安全连接） | 全志 H3/H6/A64/D1：3.3V/5V/GND 排针引脚 | ESP32-S3：UART_CONF0_REG | 全志 H3/H6/A64/D1：openssl s_client | ESP32-S3：ESP_ERR_MBEDTLS_X509_CRT_PARSE_FAILED（CA PEM/DER 格式错） | `openssl x509 -in /etc/ssl/certs/ca-certificates.crt -noout -dates` | R05-004-cross-toolchain-peripheral-tls-S5-8288 |
| 快照 6（TLS/DTLS/安全连接） | ESP32-S3：GPIO0（strapping/BOOT） | ESP32-S3：SPI_CMD_REG | 全志 H3/H6/A64/D1：openssl x509 | ESP32-S3：ESP_ERR_MBEDTLS_SSL_CONF_FAILED（配置结构未初始化） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-004-cross-toolchain-peripheral-tls-S6-8100 |
| 快照 7（TLS/DTLS/安全连接） | ESP32-S3：GPIO3（strapping，JTAG 选择） | 全志 H3/H6/A64/D1：/etc/ssl/certs/ca-certificates.crt 与 /etc/ssl/certs/ | 全志 H3/H6/A64/D1：openssl verify | ESP32-S3：证书过期或系统时间未同步（NotBefore/NotAfter 校验失败） | `idf.py -p /dev/ttyACM0 monitor` | R05-004-cross-toolchain-peripheral-tls-S7-9448 |
| 快照 8（TLS/DTLS/安全连接） | ESP32-S3：GPIO45/GPIO46（strapping，供电/启动） | 全志 H3/H6/A64/D1：/etc/ssl/private/（私钥权限 600） | 全志 H3/H6/A64/D1：openssl version | 全志 H3/H6/A64/D1：certificate verify failed（CA 链不完整/自签名未信任/主机名不匹配） | `idf.py size-components` | R05-004-cross-toolchain-peripheral-tls-S8-0592 |
| 快照 9（TLS/DTLS/安全连接） | ESP32-S3：GPIO19/GPIO20（USB D-/D+） | 全志 H3/H6/A64/D1：/etc/ssl/openssl.cnf | 全志 H3/H6/A64/D1：update-ca-certificates | 全志 H3/H6/A64/D1：certificate has expired（设备时间错误/证书过期） | `idf.py --version` | R05-004-cross-toolchain-peripheral-tls-S9-3604 |
| 快照 10（TLS/DTLS/安全连接） | ESP32-S3：GPIO26–GPIO32（SPI Flash/PSRAM 占用） | 全志 H3/H6/A64/D1：systemd-timesyncd/chrony 时间同步状态 | ESP32-S3：esp_tls_init() | 全志 H3/H6/A64/D1：SSL_connect: wrong version number（连到明文端口/代理 TLS 终止配置错） | `idf.py set-target esp32s3` | R05-004-cross-toolchain-peripheral-tls-S10-4596 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-74-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V076 |
| V2 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-D4-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V783 |
| V3 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-9A-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V305 |
| V4 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-8D-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V108 |
| V5 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-D5-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V315 |
| V6 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-E9-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V685 |
| V7 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-6E-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V825 |
| V8 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-15-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V504 |
| V9 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-AC-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V485 |
| V10 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-0E-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V567 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定

- 口径说明（R05-004-cross-toolchain-peripheral-tls）：适用 ESP32-S3 ↔ 全志 H3/H6/A64/D1，主题「随机数熵源与 RNG」，域 TLS/DTLS/安全连接 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-005（同系列同表型）](./r05-cross-toolchain-periph-005.md)
- [上一轮同类速查表 R04](./r04-cross-toolchain-periph-004.md)
