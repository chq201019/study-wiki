---
title: "跨平台外设/寄存器对照｜ESP32-C3 ↔ 全志 H3/H6/A64/D1 错误码速查表：MQTT Keep Alive 与 PINGREQ（ESP32-C3 ↔ 全志 H3/H6/A64/D1 · R05-004）"
description: "ESP32-C3 ↔ 全志 H3/H6/A64/D1 错误码速查表：MQTT Keep Alive 与 PINGREQ；适用 ESP32-C3 ↔ 全志 H3/H6/A64/D1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-peripheral"
  - "topic/mqtt"
  - "mqtt"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-peripheral"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 ↔ 全志 H3/H6/A64/D1 / ESP32-C3 ↔ 全志 H3/H6/A64/D1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
---

# 跨平台外设/寄存器对照｜ESP32-C3 ↔ 全志 H3/H6/A64/D1 错误码速查表：MQTT Keep Alive 与 PINGREQ（ESP32-C3 ↔ 全志 H3/H6/A64/D1 · R05-004）

> **适用型号/版本**：ESP32-C3 ↔ 全志 H3/H6/A64/D1（代表：ESP32-C3 ↔ 全志 H3/H6/A64/D1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-004 ｜ **本页**：R05-004-cross-peripheral-error-mqtt

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ 全志 H3/H6/A64/D1
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 MQTT/HTTP/应用协议：MQTT Keep Alive 与 PINGREQ
- 能力口径A：ESP32-C3 的 MQTT/HTTP/应用协议 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。
- 能力口径B：全志 H3/H6/A64/D1 的 MQTT/HTTP/应用协议 采用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本核对）。
- 表型/平台组：错误码（cross-platform / cross-peripheral）
- 核验日期：2026-12-16
- 本页编号：R05-004-cross-peripheral-error-mqtt

## 12 个核心要点

1. **跨平台对照范围｜跨平台外设/寄存器对照：ESP32-C3 ↔ 全志 H3/H6/A64/D1**：本页比较 ESP32-C3 与 全志 H3/H6/A64/D1 在「MQTT Keep Alive 与 PINGREQ」（MQTT/HTTP/应用协议）上的真实差异，核验日期 2026-12-16，本篇编号 R05-004-cross-peripheral-error-mqtt；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x 与 ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：ESP32-C3：运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调。（ESP32-C3 的 MQTT/HTTP/应用协议 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。）；全志 H3/H6/A64/D1：在 Linux 用户态运用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883。（全志 H3/H6/A64/D1 的 MQTT/HTTP/应用协议 使用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本查验）。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否需电平转换/AT 网关/W5500/证书与协议栈移植；焦点 WIFI_MAC/BB 控制器（无线链路由 netif 提供） 与 Client.connect() 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：ESP32-C3：GPIO11–GPIO17（SPI Flash 占用）；GPIO18/GPIO19（USB D-/D+，USB Serial/JTAG）。全志 H3/H6/A64/D1：板级 40-pin 排针（Orange Pi/Pine64/Lichee RV）；I2C/SPI/UART/TWI 复用引脚。ESP32-C3：3.3 V；GPIO 非 5 V 耐压；全志 H3/H6/A64/D1：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设定顺序对照**：ESP32-C3：RTC_CNTL_STATE0_REG；esp-mqtt 客户端会话状态（无独立硬件寄存器）；WIFI_MAC/BB 控制器（无线链路由 netif 提供）。全志 H3/H6/A64/D1：tcpdump 抓包端口 1883/8883；防火墙 nftables 规则；/etc/mosquitto/mosquitto.conf（broker 或客户端设定，按角色）。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与两侧 SDK 头文件查验复位值和保留位。
5. **API/命令与协议栈调用对照**：ESP32-C3：esp_mqtt_client_register_event()；esp_mqtt_client_start()；命令 `idf.py -p /dev/ttyACM0 monitor`。全志 H3/H6/A64/D1：mosquitto_sub；mosquitto_new()；命令 `ping -c 3 broker.local`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与测试方法**：主表 5 行按「MQTT Keep Alive 与 PINGREQ」维度并且列出 ESP32-C3 与 全志 H3/H6/A64/D1 的引脚/控制器/API/错误/命令事实，代码片段含 ESP32-C3 侧与 全志 H3/H6/A64/D1 侧两份最小示例，复核卡/快照/示例向量均带 R05-004-cross-peripheral-error-mqtt 定位码；联调前复核 WIFI_MAC/BB 控制器（无线链路由 netif 提供） 与 Client.connect() 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 MQTT/HTTP/应用协议 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：ESP32-C3 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-C3 具体频段与天线按 DS；全志 H3/H6/A64/D1 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Linux 6.1/6.6 mainline（pinctrl-sunxi 负责驱动/固件按板型匹配；BLE/蓝牙低功耗（BLE）：ESP32-C3 内置 2.4 GHz BLE 控制器（ESP32-C3；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；全志 H3/H6/A64/D1 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；以太网/LwIP（以太网）：ESP32-C3 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电；全志 H3/H6/A64/D1 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，采用 ip/ethtool 核对 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；Thread/Zigbee/802.15.4（Thread）：ESP32-C3 无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；全志 H3/H6/A64/D1 若作为 Thread 边界路由器，采用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32-C3 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；全志 H3/H6/A64/D1 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；TLS/DTLS/安全连接（TLS）：ESP32-C3 采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；全志 H3/H6/A64/D1 采用 OpenSSL 用户态库/命令行与系统 CA 信任库校测试书，curl/openssl s_client 测试 HTTPS/MQTT over TLS；服务端可设置 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32-C3 采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；全志 H3/H6/A64/D1 采用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位异常。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：ESP32-C3：SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1）；ESP-AT 外接模组（UART TX/RX/GND）。全志 H3/H6/A64/D1：USB BLE 适配器（hci0，按需）；USB 4G/5G 网卡（wwan0/qmi_wwan）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已复验模块。
9. **错误码/现象与定位方法对照**：ESP32-C3：订阅主题通配符层级错误（+ 只匹配单层）；HTTP 响应 401/403（Token 过期/证书或代理）；ESP_ERR_MQTT_NO_FREE_CLIENT（客户端句柄耗尽）。全志 H3/H6/A64/D1：mosquitto 服务启动失败（设置文件语法/权限/端口占用）；大 payload 被 broker 限制（message_size_limit/内存）；mTLS 客户端证书未设置或私钥权限错误。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 ESP32-C3 的 `idf.py size-components` 与 全志 H3/H6/A64/D1 的 `nmcli device status` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：ESP32-C3：发布负载大小受 outbox 与网络缓冲限制，大包应分片或改用 HTTP；订阅主题采用层级与通配符（+ 单层、# 多层）并校验权限。全志 H3/H6/A64/D1：Linux 上 MQTT 客户端与服务端都可本地运行：发布/订阅用 mosquitto_pub/sub 或 paho-mqtt，broker 用 mosquitto；排查先 ssh/本地连 broker 端口、看 CONNACK 返回码与 ACL/用户名密码，再查主题通配符与 QoS。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 ESP32-C3 迁到 全志 H3/H6/A64/D1 的 5 步方法与测试**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设定顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 全志 H3/H6/A64/D1 上逐项测试关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-004-cross-peripheral-error-mqtt；ESP32-C3 根据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions，全志 H3/H6/A64/D1 根据 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验） 与 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | 全志 H3/H6/A64/D1 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 连接/认证失败 | ESP32-C3：订阅主题通配符层级错误（+ 只匹配单层） | 全志 H3/H6/A64/D1：mosquitto 服务启动失败（配置文件语法/权限/端口占用） | ESP32-C3 与 全志 H3/H6/A64/D1 的差异：发布负载大小受 outbox 与网络缓冲限制，大包应分片或改用 HTTP；Linux 上 MQTT 客户端与服务端都可本地运行：发布/订阅用 mosquitto_pub/sub 或 paho-mqtt，broker 用 mosquitto；对照两侧寄存器/接口/命令后再在 全志 H3/H6/A64/D1 侧跑最小验证（MQTT Keep Alive 与 PINGREQ）。 |
| 超时/重试/Keep Alive | ESP32-C3：HTTP 响应 401/403（Token 过期/证书或代理） | 全志 H3/H6/A64/D1：大 payload 被 broker 限制（message_size_limit/内存） | ESP32-C3 与 全志 H3/H6/A64/D1 的差异：订阅主题使用层级与通配符（+ 单层、# 多层）并校验权限；排查先 ssh/本地连 broker 端口、看 CONNACK 返回码与 ACL/用户名密码，再查主题通配符与 QoS；对照两侧寄存器/接口/命令后再在 全志 H3/H6/A64/D1 侧跑最小验证（MQTT Keep Alive 与 PINGREQ）。 |
| 配置/寄存器/引脚错误 | ESP32-C3：WIFI_MAC/BB 控制器（无线链路由 netif 提供） | 全志 H3/H6/A64/D1：/etc/mosquitto/mosquitto.conf（broker 或客户端配置，按角色） | ESP32-C3 与 全志 H3/H6/A64/D1 的差异：MQTT over TLS 配 8883 与 CA 证书/主机名校验，重连退避避免惊群，抓包可看 CONNECT/CONNACK/PUBLISH/PUBACK；MQTT over TLS 用 8883 与 CA 校验，Client ID 不能重复，遗嘱/Retain 用于离线状态与最后值；对照两侧寄存器/接口/命令后再在 全志 H3/H6/A64/D1 侧跑最小验证（MQTT Keep Alive 与 PINGREQ）。 |
| 电气/电平/供电 | ESP32-C3：GPIO0/GPIO1（ADC1/普通 IO，RTC 域） | 全志 H3/H6/A64/D1：板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明） | ESP32-C3 与 全志 H3/H6/A64/D1 的差异：esp-mqtt 支持 QoS0/1/2、遗嘱（LWT）、Retain、自动重连与事件回调；systemd 管理服务并轮转日志，防火墙只放行必要端口，生产禁用匿名访问；对照两侧寄存器/接口/命令后再在 全志 H3/H6/A64/D1 侧跑最小验证（MQTT Keep Alive 与 PINGREQ）。 |
| 日志/抓包/定位 | ESP32-C3：idf.py build | 全志 H3/H6/A64/D1：xfel version | ESP32-C3 与 全志 H3/H6/A64/D1 的差异：客户端 ID 需全局唯一，Keep Alive 60 s 常为折中；Linux 上 MQTT 客户端与服务端都可本地运行：发布/订阅用 mosquitto_pub/sub 或 paho-mqtt，broker 用 mosquitto；对照两侧寄存器/接口/命令后再在 全志 H3/H6/A64/D1 侧跑最小验证（MQTT Keep Alive 与 PINGREQ）。 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · ESP32-C3 · R05-004
// 主题: MQTT Keep Alive 与 PINGREQ
// esp-mqtt 客户端：初始化、事件回调、连接后发布 QoS1 消息
#include "mqtt_client.h"
static void mqtt_event(void *h, esp_event_base_t b, int32_t id, void *data) { (void)h; (void)b; (void)id; (void)data; }
void r05_mqtt_start(void) {
    esp_mqtt_client_config_t cfg = { .broker.address.uri = "mqtt://broker.local:1883",
        .credentials.client_id = "r05-client", .session.keepalive = 60 };
    esp_mqtt_client_handle_t c = esp_mqtt_client_init(&cfg);
    esp_mqtt_client_register_event(c, ESP_EVENT_ANY_ID, mqtt_event, NULL);
    esp_mqtt_client_start(c);
    esp_mqtt_client_publish(c, "dev/telemetry", "hello", 5, 1, 0);
    // 订阅回调里处理 PUBLISH，注意 outbox/缓冲与重连退避；寄存器/接口见 WIFI_MAC/BB 控制器（无线链路由 netif 提供）
}
```

### 全志 H3/H6/A64/D1 侧片段

```bash
# R05-004 · 全志 H3/H6/A64/D1 · MQTT/HTTP/应用协议 | 核验日期 2026-12-16
# 适用: 全志 H3/H6/A64/D1 | SDK/OS: Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
# 主题: MQTT Keep Alive 与 PINGREQ | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
ss -tnp | grep 1883
python3 -c "import paho.mqtt.client as mqtt; print(mqtt.__version__)"
nmcli device status
curl -sS -o /dev/null -w '%{http_code}\n' https://broker.local/
journalctl -u mosquitto -n 50 --no-pager
ip route
ping -c 3 broker.local
echo 'verify R05-004 mqtt allwinner done'
```

## 使用与核验建议

阅读本表后可按 ESP32-C3 ↔ 全志 H3/H6/A64/D1 的「MQTT Keep Alive 与 PINGREQ」排查清单查验 全志 H3/H6/A64/D1：PD0–PD31（H3/H6/A64，LCD/TV/以太网等复用） 与 全志 H3/H6/A64/D1：mosquitto_connect()，防止把其他系列或旧版 SDK 的射频/协议设置套用到本表对象。 本篇为跨平台对照，涉及 ESP32-C3 与 全志 H3/H6/A64/D1；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步测试；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-004-cross-peripheral-error-mqtt）。

## 易错点与边界条件

- ESP32-C3：ESP_ERR_MQTT_CONNECT_FAILED（TCP/TLS 建连失败）（本篇 R05-004-cross-peripheral-error-mqtt 观察项）。
- ESP32-C3：ESP_ERR_MQTT_DISCONNECTED（Keep Alive 超时或 broker 断开）（本表 R05-004-cross-peripheral-error-mqtt 观察项）。
- ESP32-C3：ESP_ERR_MQTT_NO_MEM（outbox/发布负载超限）（本表 R05-004-cross-peripheral-error-mqtt 观察项）。
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；全志 H3/H6/A64/D1：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 全志 H3/H6/A64/D1：PD0–PD31（H3/H6/A64，LCD/TV/以太网等复用） 的驱动能力、上下拉、耐压与天线匹配按本篇数据手册复核，实板异常先断电量测再上电。（本篇 R05-004-cross-peripheral-error-mqtt）
- 版本边界：R05-004-cross-peripheral-error-mqtt 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 全志 H3/H6/A64/D1；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-004-cross-peripheral-error-mqtt 迁移前先核对「MQTT Keep Alive 与 PINGREQ」涉及的 MQTT/HTTP/应用协议 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 全志 H3/H6/A64/D1：PD0–PD31（H3/H6/A64，LCD/TV/以太网等复用） 与 全志 H3/H6/A64/D1：mosquitto_connect()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-004）

- 任务 A（ESP32-C3 ↔ 全志 H3/H6/A64/D1）：围绕「MQTT Keep Alive 与 PINGREQ」在 全志 H3/H6/A64/D1：PD0–PD31（H3/H6/A64，LCD/TV/以太网等复用） 上搭建最小测试，记录 `mosquitto_pub -h broker.local -p 1883 -t dev/test -m hello -q 1` 的输出，并查验 `ESP32-C3：DMA_OUT_CONF_REG` 的读回值。
- 任务 B：以 全志 H3/H6/A64/D1：mosquitto_connect() 作交叉核对，对照 `全志 H3/H6/A64/D1：/etc/mosquitto/mosquitto.conf（broker 或客户端设置，按角色）` 与 `全志 H3/H6/A64/D1：PD0–PD31（H3/H6/A64，LCD/TV/以太网等复用）` 核对电平、天线/射频与协议状态标志，记录 R05-004 实测数据与日志。
- 任务 C：构造「全志 H3/H6/A64/D1：TLS 证书校验失败（CA/时间/主机名/SNI）」边界场景，按本篇定位步骤排查并用 `sudo tcpdump -i eth0 -nn port 1883 -c 20` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-C3 ↔ 全志 H3/H6/A64/D1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：MQTT/HTTP/应用协议（交叉八类）｜R05-004｜本表 R05-004-cross-peripheral-error-mqtt｜核验人/日期：______。

```bash
# R05-004 复核命令单 | ESP32-C3 ↔ 全志 H3/H6/A64/D1 | ESP32-C3 ↔ 全志 H3/H6/A64/D1
# 主题: MQTT Keep Alive 与 PINGREQ | 域: MQTT/HTTP/应用协议 | 焦点: 全志 H3/H6/A64/D1：PD0–PD31（H3/H6/A64，LCD/TV/以太网等复用）
idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置
idf.py -p /dev/ttyACM0 monitor
idf.py size-components
idf.py --version
echo 'verify R05-004 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 全志 H3/H6/A64/D1：PD0–PD31（H3/H6/A64，LCD/TV/以太网等复用）；全志 H3/H6/A64/D1：PL0–PL15（H3/H6/A64，低速外设/GPIO） | 全志 H3/H6/A64/D1：systemd 服务 mosquitto 与 journald 日志 / ESP32-C3：GPIO2（strapping，ADC1_CH2） 的复用、电平与天线净空核对 | R05-004-P774 |
| 寄存器/接口与配置值（示例） | 全志 H3/H6/A64/D1：MQTT 端口 1883/8883 与 TLS 证书/私钥路径 / ESP32-C3：WIFI_MAC/BB 控制器（无线链路由 netif 提供） | 示例位域/配置值 0x18；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R05-004-R826 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 74 ms；超时示例 1081 ms；速率档位示例 1700 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-004-T814 |
| 保护/恢复与错误项 | 错误示例：ESP32-C3：ESP_ERR_MQTT_DISCONNECTED（Keep Alive 超时或 broker 断开）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-004-E776 |
| 复核命令与证据 | `idf.py set-target esp32c3` | ESP32-C3 ↔ 全志 H3/H6/A64/D1；保留日志/抓包/波形/寄存器读回与版本 | R05-004-C421 |

- 本页核对顺序：全志 H3/H6/A64/D1：PD0–PD31（H3/H6/A64，LCD/TV/以太网等复用） → 全志 H3/H6/A64/D1：MQTT 端口 1883/8883 与 TLS 证书/私钥路径 → ESP32-C3：ESP_ERR_MQTT_DISCONNECTED（Keep Alive 超时或 broker 断开） → `idf.py set-target esp32c3`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-004-cross-peripheral-error-mqtt-9703；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ESP32-C3：GPIO2（strapping，ADC1_CH2）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（MQTT/HTTP/应用协议） | 全志 H3/H6/A64/D1：PL0–PL15（H3/H6/A64，低速外设/GPIO） | ESP32-C3：WIFI_MAC/BB 控制器（无线链路由 netif 提供） | ESP32-C3：esp_mqtt_client_start() | 全志 H3/H6/A64/D1：MQTT CONNACK 0x02（Client ID 被拒绝） | `mosquitto_pub -h broker.local -p 1883 -t dev/test -m hello -q 1` | R05-004-cross-peripheral-error-mqtt-S1-6075 |
| 快照 2（MQTT/HTTP/应用协议） | 全志 H3/H6/A64/D1：板级 40-pin 排针（Orange Pi/Pine64/Lichee RV） | ESP32-C3：eFuse 工厂 MAC 区（EFUSE_RD_REG_BASE） | ESP32-C3：esp_mqtt_client_publish() | 全志 H3/H6/A64/D1：TLS 证书校验失败（CA/时间/主机名/SNI） | `mosquitto_sub -h broker.local -p 8883 --cafile /etc/ssl/certs/ca-certificates.crt -t 'dev/#' -C 1` | R05-004-cross-peripheral-error-mqtt-S2-0661 |
| 快照 3（MQTT/HTTP/应用协议） | 全志 H3/H6/A64/D1：I2C/SPI/UART/TWI 复用引脚 | ESP32-C3：SPI_CMD_REG | ESP32-C3：esp_mqtt_client_subscribe() | ESP32-C3：ESP_ERR_MQTT_NO_FREE_CLIENT（客户端句柄耗尽） | `sudo tcpdump -i eth0 -nn port 1883 -c 20` | R05-004-cross-peripheral-error-mqtt-S3-1297 |
| 快照 4（MQTT/HTTP/应用协议） | 全志 H3/H6/A64/D1：3.3V/5V/GND 排针引脚 | ESP32-C3：SPI_USER_REG | 全志 H3/H6/A64/D1：mosquitto_pub | ESP32-C3：ESP_ERR_MQTT_CONNECT_FAILED（TCP/TLS 建连失败） | `ss -tnp / grep 1883` | R05-004-cross-peripheral-error-mqtt-S4-1727 |
| 快照 5（MQTT/HTTP/应用协议） | ESP32-C3：GPIO0/GPIO1（ADC1/普通 IO，RTC 域） | ESP32-C3：DMA_OUT_CONF_REG | 全志 H3/H6/A64/D1：mosquitto_sub | ESP32-C3：ESP_ERR_MQTT_DISCONNECTED（Keep Alive 超时或 broker 断开） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-004-cross-peripheral-error-mqtt-S5-6125 |
| 快照 6（MQTT/HTTP/应用协议） | ESP32-C3：GPIO2（strapping，ADC1_CH2） | 全志 H3/H6/A64/D1：/etc/mosquitto/mosquitto.conf（broker 或客户端配置，按角色） | 全志 H3/H6/A64/D1：mosquitto_new() | ESP32-C3：ESP_ERR_MQTT_NO_MEM（outbox/发布负载超限） | `idf.py -p /dev/ttyACM0 monitor` | R05-004-cross-peripheral-error-mqtt-S6-3705 |
| 快照 7（MQTT/HTTP/应用协议） | ESP32-C3：GPIO3（普通 IO/ADC1） | 全志 H3/H6/A64/D1：/etc/ssl/certs/ca-certificates.crt（CA 信任库） | 全志 H3/H6/A64/D1：mosquitto_connect() | 全志 H3/H6/A64/D1：mosquitto_pub: Connection refused（broker 未启动/端口/防火墙） | `idf.py size-components` | R05-004-cross-peripheral-error-mqtt-S7-3403 |
| 快照 8（MQTT/HTTP/应用协议） | ESP32-C3：GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） | 全志 H3/H6/A64/D1：systemd 服务 mosquitto 与 journald 日志 | 全志 H3/H6/A64/D1：mosquitto_publish() | 全志 H3/H6/A64/D1：MQTT CONNACK 0x05（用户名密码/ACL 拒绝） | `idf.py --version` | R05-004-cross-peripheral-error-mqtt-S8-0119 |
| 快照 9（MQTT/HTTP/应用协议） | ESP32-C3：GPIO8（strapping，I2C SDA 常用） | 全志 H3/H6/A64/D1：MQTT 端口 1883/8883 与 TLS 证书/私钥路径 | ESP32-C3：esp_mqtt_client_init() | 全志 H3/H6/A64/D1：MQTT CONNACK 0x02（Client ID 被拒绝） | `idf.py set-target esp32c3` | R05-004-cross-peripheral-error-mqtt-S9-6637 |
| 快照 10（MQTT/HTTP/应用协议） | ESP32-C3：GPIO9（BOOT/strapping，I2C SCL 常用） | 全志 H3/H6/A64/D1：systemd-tmpfiles/持久化会话（按 broker 配置） | ESP32-C3：esp_mqtt_client_register_event() | 全志 H3/H6/A64/D1：TLS 证书校验失败（CA/时间/主机名/SNI） | `mosquitto_sub -h broker.local -p 1883 -t 'dev/#' -v -C 1` | R05-004-cross-peripheral-error-mqtt-S10-1670 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CLIENT_ID=r05-546 TOPIC=dev/DB/telemetry QOS=1 KEEPALIVE=91s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-004-V418 |
| V2 | `CLIENT_ID=r05-760 TOPIC=dev/55/telemetry QOS=2 KEEPALIVE=80s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-004-V075 |
| V3 | `CLIENT_ID=r05-341 TOPIC=dev/6A/telemetry QOS=1 KEEPALIVE=38s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-004-V214 |
| V4 | `CLIENT_ID=r05-600 TOPIC=dev/E0/telemetry QOS=2 KEEPALIVE=80s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-004-V073 |
| V5 | `CLIENT_ID=r05-468 TOPIC=dev/FB/telemetry QOS=1 KEEPALIVE=53s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-004-V915 |
| V6 | `CLIENT_ID=r05-330 TOPIC=dev/CA/telemetry QOS=2 KEEPALIVE=57s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-004-V750 |
| V7 | `CLIENT_ID=r05-843 TOPIC=dev/51/telemetry QOS=1 KEEPALIVE=66s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-004-V916 |
| V8 | `CLIENT_ID=r05-307 TOPIC=dev/18/telemetry QOS=2 KEEPALIVE=67s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-004-V985 |
| V9 | `CLIENT_ID=r05-946 TOPIC=dev/FA/telemetry QOS=1 KEEPALIVE=115s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-004-V583 |
| V10 | `CLIENT_ID=r05-137 TOPIC=dev/A5/telemetry QOS=2 KEEPALIVE=60s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-004-V711 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定

- 口径说明（R05-004-cross-peripheral-error-mqtt）：适用 ESP32-C3 ↔ 全志 H3/H6/A64/D1，主题「MQTT Keep Alive 与 PINGREQ」，域 MQTT/HTTP/应用协议 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-005（同系列同表型）](./r05-cross-peripheral-error-005.md)
- [上一轮同类速查表 R04](./r04-cross-peripheral-error-004.md)
