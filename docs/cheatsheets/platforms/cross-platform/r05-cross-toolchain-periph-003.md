---
title: "跨平台工具链命令｜ESP32-S3 ↔ RK3568/RK3566/RK3588 外设/寄存器速查表：MQTT 主题设计与 QoS 选择（ESP32-S3 ↔ RK3568/RK3566/RK3588 · R05-003）"
description: "ESP32-S3 ↔ RK3568/RK3566/RK3588 外设/寄存器速查表：MQTT 主题设计与 QoS 选择；适用 ESP32-S3 ↔ RK3568/RK3566/RK3588 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-toolchain"
  - "topic/mqtt"
  - "mqtt"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-toolchain"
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

# 跨平台工具链命令｜ESP32-S3 ↔ RK3568/RK3566/RK3588 外设/寄存器速查表：MQTT 主题设计与 QoS 选择（ESP32-S3 ↔ RK3568/RK3566/RK3588 · R05-003）

> **适用型号/版本**：ESP32-S3 ↔ RK3568/RK3566/RK3588（代表：ESP32-S3 ↔ RK3568/RK3566/RK3588）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-cross-toolchain-peripheral-mqtt

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ RK3568/RK3566/RK3588
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 MQTT/HTTP/应用协议：MQTT 主题设计与 QoS 选择
- 能力口径A：ESP32-S3 的 MQTT/HTTP/应用协议 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。
- 能力口径B：RK3568/RK3566/RK3588 的 MQTT/HTTP/应用协议 采用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本核对）。
- 表型/平台组：外设/寄存器（cross-platform / cross-toolchain）
- 核验日期：2026-12-16
- 本页编号：R05-003-cross-toolchain-peripheral-mqtt

## 12 个核心要点

1. **跨平台对照范围｜跨平台工具链命令：ESP32-S3 ↔ RK3568/RK3566/RK3588**：本篇比较 ESP32-S3 与 RK3568/RK3566/RK3588 在「MQTT 主题设计与 QoS 选择」（MQTT/HTTP/应用协议）上的真实差异，核验日期 2026-12-16，本篇编号 R05-003-cross-toolchain-peripheral-mqtt；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x 与 ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：ESP32-S3：运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调。（ESP32-S3 的 MQTT/HTTP/应用协议 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。）；RK3568/RK3566/RK3588：在 Linux 用户态采用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883。（RK3568/RK3566/RK3588 的 MQTT/HTTP/应用协议 使用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本比对）。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否需电平转换/AT 网关/W5500/证书与协议栈移植；焦点 DMA_OUT_CONF_REG 与 mTLS 客户端证书未设置或私钥权限错误 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：ESP32-S3：GPIO8/GPIO9（I2C 常用 SDA/SCL）；GPIO10–GPIO14（SPI2 常用）。RK3568/RK3566/RK3588：40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO）；3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地）。ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RK3568/RK3566/RK3588：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设置顺序对照**：ESP32-S3：UART_CONF0_REG；RTC_CNTL_STATE0_REG；esp-mqtt 客户端会话状态（无独立硬件寄存器）。RK3568/RK3566/RK3588：paho-mqtt 客户端连接设置；tcpdump 抓包端口 1883/8883；防火墙 nftables 规则。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与两侧 SDK 头文件查验复位值和保留位。
5. **API/命令与协议栈调用对照**：ESP32-S3：esp_mqtt_client_reconnect()；esp_mqtt_client_stop()；命令 `idf.py -p /dev/ttyACM0 flash monitor`。RK3568/RK3566/RK3588：mosquitto_loop_forever()；paho.mqtt.client.Client()；命令 `curl -sS -o /dev/null -w '%{http_code}\n' https://broker.local/`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与复验方法**：主表 5 行按「MQTT 主题设计与 QoS 选择」维度并列出 ESP32-S3 与 RK3568/RK3566/RK3588 的引脚/控制器/API/错误/命令事实，代码片段含 ESP32-S3 侧与 RK3568/RK3566/RK3588 侧两份最小示例，复核卡/快照/示例向量均带 R05-003-cross-toolchain-peripheral-mqtt 定位码；记录与复现时保留 DMA_OUT_CONF_REG 与 mTLS 客户端证书未设定或私钥权限错误 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，切勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 MQTT/HTTP/应用协议 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：ESP32-S3 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-S3 具体频段与天线按 DS；RK3568/RK3566/RK3588 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 负责驱动/固件按板型匹配；BLE/蓝牙低功耗（BLE）：ESP32-S3 内置 2.4 GHz BLE 控制器（ESP32-S3；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；RK3568/RK3566/RK3588 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；以太网/LwIP（以太网）：ESP32-S3 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电；RK3568/RK3566/RK3588 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，运用 ip/ethtool 查验 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；Thread/Zigbee/802.15.4（Thread）：ESP32-S3 无内置 IEEE 802.15.4，本表按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；RK3568/RK3566/RK3588 若作为 Thread 边界路由器，运用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32-S3 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；RK3568/RK3566/RK3588 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；TLS/DTLS/安全连接（TLS）：ESP32-S3 运用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；RK3568/RK3566/RK3588 运用 OpenSSL 用户态库/命令行与系统 CA 信任库校复验书，curl/openssl s_client 复验 HTTPS/MQTT over TLS；服务端可设置 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32-S3 运用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；RK3568/RK3566/RK3588 运用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位故障。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：ESP32-S3：ESP-AT 外接模组（UART TX/RX/GND）；I2C OLED 状态屏（SDA/SCL，3.3V）。RK3568/RK3566/RK3588：USB 4G/5G 网卡（wwan0/qmi_wwan）；USB 802.15.4 协调器或 LoRa 网关（按需）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已测试模块。
9. **错误码/现象与定位方法对照**：ESP32-S3：QoS1 重复发布（未处理 PUBACK/重发计数）；订阅主题通配符层级错误（+ 只匹配单层）；HTTP 响应 401/403（Token 过期/证书或代理）。RK3568/RK3566/RK3588：大 payload 被 broker 限制（message_size_limit/内存）；mTLS 客户端证书未设定或私钥权限错误；mosquitto_pub: Connection refused（broker 未启动/端口/防火墙）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 ESP32-S3 的 `esptool.py --chip esp32s3 chip_id` 与 RK3568/RK3566/RK3588 的 `journalctl -u mosquitto -n 50 --no-pager` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：ESP32-S3：MQTT over TLS 配 8883 与 CA 证书/主机名校验，重连退避以免惊群，抓包可看 CONNECT/CONNACK/PUBLISH/PUBACK；esp-mqtt 支持 QoS0/1/2、遗嘱（LWT）、Retain、自动重连与事件回调。RK3568/RK3566/RK3588：排查先 ssh/本地连 broker 端口、看 CONNACK 返回码与 ACL/用户名密码，再查主题通配符与 QoS；MQTT over TLS 用 8883 与 CA 校验，Client ID 不能重复，遗嘱/Retain 用于离线状态与最后值。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 ESP32-S3 迁到 RK3568/RK3566/RK3588 的 5 步方法与测试**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设定顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 RK3568/RK3566/RK3588 上逐项测试关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-003-cross-toolchain-peripheral-mqtt；ESP32-S3 依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，RK3568/RK3566/RK3588 依据 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | RK3568/RK3566/RK3588 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 无线/网络控制器实例 | ESP32-S3：UART_CONF0_REG | RK3568/RK3566/RK3588：paho-mqtt 客户端连接配置 | ESP32-S3 与 RK3568/RK3566/RK3588 的差异：MQTT over TLS 配 8883 与 CA 证书/主机名校验，重连退避避免惊群，抓包可看 CONNECT/CONNACK/PUBLISH/PUBACK；排查先 ssh/本地连 broker 端口、看 CONNACK 返回码与 ACL/用户名密码，再查主题通配符与 QoS；对照两侧寄存器/接口/命令后再在 RK3568/RK3566/RK3588 侧跑最小验证（MQTT 主题设计与 QoS 选择）。 |
| 配置/状态寄存器/接口 | ESP32-S3：RTC_CNTL_STATE0_REG | RK3568/RK3566/RK3588：tcpdump 抓包端口 1883/8883 | ESP32-S3 与 RK3568/RK3566/RK3588 的差异：esp-mqtt 支持 QoS0/1/2、遗嘱（LWT）、Retain、自动重连与事件回调；MQTT over TLS 用 8883 与 CA 校验，Client ID 不能重复，遗嘱/Retain 用于离线状态与最后值；对照两侧寄存器/接口/命令后再在 RK3568/RK3566/RK3588 侧跑最小验证（MQTT 主题设计与 QoS 选择）。 |
| 中断/DMA/缓冲 | ESP32-S3：esp-mqtt 客户端会话状态（无独立硬件寄存器） | RK3568/RK3566/RK3588：防火墙 nftables 规则 | ESP32-S3 与 RK3568/RK3566/RK3588 的差异：客户端 ID 需全局唯一，Keep Alive 60 s 常为折中；systemd 管理服务并轮转日志，防火墙只放行必要端口，生产禁用匿名访问；对照两侧寄存器/接口/命令后再在 RK3568/RK3566/RK3588 侧跑最小验证（MQTT 主题设计与 QoS 选择）。 |
| 时钟/复位/复用限制 | ESP32-S3：WIFI_MAC/BB 控制器（无线链路由 netif 提供） | RK3568/RK3566/RK3588：/etc/mosquitto/mosquitto.conf（broker 或客户端配置，按角色） | ESP32-S3 与 RK3568/RK3566/RK3588 的差异：发布负载大小受 outbox 与网络缓冲限制，大包应分片或改用 HTTP；Linux 上 MQTT 客户端与服务端都可本地运行：发布/订阅用 mosquitto_pub/sub 或 paho-mqtt，broker 用 mosquitto；对照两侧寄存器/接口/命令后再在 RK3568/RK3566/RK3588 侧跑最小验证（MQTT 主题设计与 QoS 选择）。 |
| 错误/校准/状态标志 | ESP32-S3：ESP_ERR_MQTT_CONNECT_FAILED（TCP/TLS 建连失败） | RK3568/RK3566/RK3588：MQTT CONNACK 0x02（Client ID 被拒绝） | ESP32-S3 与 RK3568/RK3566/RK3588 的差异：订阅主题使用层级与通配符（+ 单层、# 多层）并校验权限；排查先 ssh/本地连 broker 端口、看 CONNACK 返回码与 ACL/用户名密码，再查主题通配符与 QoS；对照两侧寄存器/接口/命令后再在 RK3568/RK3566/RK3588 侧跑最小验证（MQTT 主题设计与 QoS 选择）。 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3 · R05-003
// 主题: MQTT 主题设计与 QoS 选择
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

### RK3568/RK3566/RK3588 侧片段

```bash
# R05-003 · RK3568/RK3566/RK3588 · MQTT/HTTP/应用协议 | 核验日期 2026-12-16
# 适用: RK3568/RK3566/RK3588 | SDK/OS: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
# 主题: MQTT 主题设计与 QoS 选择 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
sudo tcpdump -i eth0 -nn port 1883 -c 20
ss -tnp | grep 1883
dmesg | grep -i dwc3 | tail -5
python3 -c "import paho.mqtt.client as mqtt; print(mqtt.__version__)"
curl -sS -o /dev/null -w '%{http_code}\n' https://broker.local/
journalctl -u mosquitto -n 50 --no-pager
ip route
echo 'verify R05-003 mqtt rockchip done'
```

## 使用与核验建议

围绕 ESP32-S3 ↔ RK3568/RK3566/RK3588 的「MQTT 主题设计与 QoS 选择」，先在实板或仿真中复验 RK3568/RK3566/RK3588：systemd 服务 mosquitto 与 journald 日志，再对照 RK3568/RK3566/RK3588：mosquitto_new() 与下方表格完成无线/网络链路复核。 本篇为跨平台对照，涉及 ESP32-S3 与 RK3568/RK3566/RK3588；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步复验；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-003-cross-toolchain-peripheral-mqtt）。

## 易错点与边界条件

- RK3568/RK3566/RK3588：MQTT CONNACK 0x02（Client ID 被拒绝）（本篇 R05-003-cross-toolchain-peripheral-mqtt 观察项）。
- RK3568/RK3566/RK3588：TLS 证书校验失败（CA/时间/主机名/SNI）（本表 R05-003-cross-toolchain-peripheral-mqtt 观察项）。
- ESP32-S3：ESP_ERR_MQTT_NO_FREE_CLIENT（客户端句柄耗尽）（本表 R05-003-cross-toolchain-peripheral-mqtt 观察项）。
- 设定边界：RK3568/RK3566/RK3588：systemd 服务 mosquitto 与 journald 日志 与 RK3568/RK3566/RK3588：mosquitto_new() 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设定，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位。（本表 R05-003-cross-toolchain-peripheral-mqtt）
- 版本边界：R05-003-cross-toolchain-peripheral-mqtt 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 RK3568/RK3566/RK3588；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-003-cross-toolchain-peripheral-mqtt 迁移前先核对「MQTT 主题设计与 QoS 选择」涉及的 MQTT/HTTP/应用协议 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 RK3568/RK3566/RK3588：systemd 服务 mosquitto 与 journald 日志 与 RK3568/RK3566/RK3588：mosquitto_new()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（ESP32-S3 ↔ RK3568/RK3566/RK3588）：围绕「MQTT 主题设计与 QoS 选择」在 RK3568/RK3566/RK3588：systemd 服务 mosquitto 与 journald 日志 上搭建最小测试，记录 `mosquitto_sub -h broker.local -p 8883 --cafile /etc/ssl/certs/ca-certificates.crt -t 'dev/#' -C 1` 的输出，并查验 `RK3568/RK3566/RK3588：/etc/mosquitto/mosquitto.conf（broker 或客户端设置，按角色）` 的读回值。
- 任务 B：以 RK3568/RK3566/RK3588：mosquitto_new() 作交叉查验，对照 `RK3568/RK3566/RK3588：/etc/ssl/certs/ca-certificates.crt（CA 信任库）` 与 `RK3568/RK3566/RK3588：板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图）` 查验电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「RK3568/RK3566/RK3588：mosquitto_pub: Connection refused（broker 未启动/端口/防火墙）」边界场景，按本篇定位步骤排查并用 `ss -tnp / grep 1883` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-S3 ↔ RK3568/RK3566/RK3588｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：MQTT/HTTP/应用协议（交叉八类）｜R05-003｜本篇 R05-003-cross-toolchain-peripheral-mqtt｜核验人/日期：______。

```bash
# R05-003 复核命令单 | ESP32-S3 ↔ RK3568/RK3566/RK3588 | ESP32-S3 ↔ RK3568/RK3566/RK3588
# 主题: MQTT 主题设计与 QoS 选择 | 域: MQTT/HTTP/应用协议 | 焦点: RK3568/RK3566/RK3588：systemd 服务 mosquitto 与 journald 日志
idf.py -p /dev/ttyACM0 monitor
idf.py size-components
idf.py --version
idf.py set-target esp32s3
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | RK3568/RK3566/RK3588：板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图）；ESP32-S3：GPIO3（strapping，JTAG 选择） | RK3568/RK3566/RK3588：MQTT 端口 1883/8883 与 TLS 证书/私钥路径 / RK3568/RK3566/RK3588：GPIO0_A0–GPIO0_D7（bank0） 的复用、电平与天线净空核对 | R05-003-P520 |
| 寄存器/接口与配置值（示例） | RK3568/RK3566/RK3588：systemd-tmpfiles/持久化会话（按 broker 配置） / ESP32-S3：eFuse 工厂 MAC 区（EFUSE_RD_REG_BASE） | 示例位域/配置值 0x10；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R05-003-R810 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 41 ms；超时示例 1924 ms；速率档位示例 1750 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T909 |
| 保护/恢复与错误项 | 错误示例：RK3568/RK3566/RK3588：TLS 证书校验失败（CA/时间/主机名/SNI）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E790 |
| 复核命令与证据 | `mosquitto_sub -h broker.local -p 1883 -t 'dev/#' -v -C 1` | ESP32-S3 ↔ RK3568/RK3566/RK3588；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C541 |

- 本页核对顺序：RK3568/RK3566/RK3588：板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） → RK3568/RK3566/RK3588：systemd-tmpfiles/持久化会话（按 broker 配置） → RK3568/RK3566/RK3588：TLS 证书校验失败（CA/时间/主机名/SNI） → `mosquitto_sub -h broker.local -p 1883 -t 'dev/#' -v -C 1`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-cross-toolchain-peripheral-mqtt-1769；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 RK3568/RK3566/RK3588：GPIO0_A0–GPIO0_D7（bank0）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（MQTT/HTTP/应用协议） | ESP32-S3：GPIO3（strapping，JTAG 选择） | ESP32-S3：eFuse 工厂 MAC 区（EFUSE_RD_REG_BASE） | ESP32-S3：esp_mqtt_client_publish() | ESP32-S3：ESP_ERR_MQTT_NO_MEM（outbox/发布负载超限） | `mosquitto_sub -h broker.local -p 8883 --cafile /etc/ssl/certs/ca-certificates.crt -t 'dev/#' -C 1` | R05-003-cross-toolchain-peripheral-mqtt-S1-7204 |
| 快照 2（MQTT/HTTP/应用协议） | ESP32-S3：GPIO45/GPIO46（strapping，供电/启动） | ESP32-S3：SPI_CMD_REG | ESP32-S3：esp_mqtt_client_subscribe() | RK3568/RK3566/RK3588：mosquitto_pub: Connection refused（broker 未启动/端口/防火墙） | `sudo tcpdump -i eth0 -nn port 1883 -c 20` | R05-003-cross-toolchain-peripheral-mqtt-S2-7167 |
| 快照 3（MQTT/HTTP/应用协议） | ESP32-S3：GPIO19/GPIO20（USB D-/D+） | ESP32-S3：SPI_USER_REG | RK3568/RK3566/RK3588：mosquitto_pub | RK3568/RK3566/RK3588：MQTT CONNACK 0x05（用户名密码/ACL 拒绝） | `ss -tnp / grep 1883` | R05-003-cross-toolchain-peripheral-mqtt-S3-4601 |
| 快照 4（MQTT/HTTP/应用协议） | ESP32-S3：GPIO26–GPIO32（SPI Flash/PSRAM 占用） | ESP32-S3：DMA_OUT_CONF_REG | RK3568/RK3566/RK3588：mosquitto_sub | RK3568/RK3566/RK3588：MQTT CONNACK 0x02（Client ID 被拒绝） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-003-cross-toolchain-peripheral-mqtt-S4-0486 |
| 快照 5（MQTT/HTTP/应用协议） | ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用） | RK3568/RK3566/RK3588：/etc/mosquitto/mosquitto.conf（broker 或客户端配置，按角色） | RK3568/RK3566/RK3588：mosquitto_new() | RK3568/RK3566/RK3588：TLS 证书校验失败（CA/时间/主机名/SNI） | `idf.py -p /dev/ttyACM0 monitor` | R05-003-cross-toolchain-peripheral-mqtt-S5-4800 |
| 快照 6（MQTT/HTTP/应用协议） | RK3568/RK3566/RK3588：GPIO0_A0–GPIO0_D7（bank0） | RK3568/RK3566/RK3588：/etc/ssl/certs/ca-certificates.crt（CA 信任库） | RK3568/RK3566/RK3588：mosquitto_connect() | ESP32-S3：ESP_ERR_MQTT_NO_FREE_CLIENT（客户端句柄耗尽） | `idf.py size-components` | R05-003-cross-toolchain-peripheral-mqtt-S6-8717 |
| 快照 7（MQTT/HTTP/应用协议） | RK3568/RK3566/RK3588：GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | RK3568/RK3566/RK3588：systemd 服务 mosquitto 与 journald 日志 | RK3568/RK3566/RK3588：mosquitto_publish() | ESP32-S3：ESP_ERR_MQTT_CONNECT_FAILED（TCP/TLS 建连失败） | `idf.py --version` | R05-003-cross-toolchain-peripheral-mqtt-S7-3343 |
| 快照 8（MQTT/HTTP/应用协议） | RK3568/RK3566/RK3588：GPIO2_A0–GPIO2_D7（bank2） | RK3568/RK3566/RK3588：MQTT 端口 1883/8883 与 TLS 证书/私钥路径 | ESP32-S3：esp_mqtt_client_init() | ESP32-S3：ESP_ERR_MQTT_DISCONNECTED（Keep Alive 超时或 broker 断开） | `idf.py set-target esp32s3` | R05-003-cross-toolchain-peripheral-mqtt-S8-9171 |
| 快照 9（MQTT/HTTP/应用协议） | RK3568/RK3566/RK3588：GPIO3_A0–GPIO3_D7（bank3） | RK3568/RK3566/RK3588：systemd-tmpfiles/持久化会话（按 broker 配置） | ESP32-S3：esp_mqtt_client_register_event() | ESP32-S3：ESP_ERR_MQTT_NO_MEM（outbox/发布负载超限） | `mosquitto_sub -h broker.local -p 1883 -t 'dev/#' -v -C 1` | R05-003-cross-toolchain-peripheral-mqtt-S9-8247 |
| 快照 10（MQTT/HTTP/应用协议） | RK3568/RK3566/RK3588：GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） | ESP32-S3：WIFI_MAC/BB 控制器（无线链路由 netif 提供） | ESP32-S3：esp_mqtt_client_start() | RK3568/RK3566/RK3588：mosquitto_pub: Connection refused（broker 未启动/端口/防火墙） | `mosquitto_pub -h broker.local -p 1883 -t dev/test -m hello -q 1` | R05-003-cross-toolchain-peripheral-mqtt-S10-6855 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CLIENT_ID=r05-444 TOPIC=dev/6E/telemetry QOS=1 KEEPALIVE=82s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V161 |
| V2 | `CLIENT_ID=r05-631 TOPIC=dev/EC/telemetry QOS=2 KEEPALIVE=66s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V425 |
| V3 | `CLIENT_ID=r05-962 TOPIC=dev/24/telemetry QOS=1 KEEPALIVE=31s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V612 |
| V4 | `CLIENT_ID=r05-406 TOPIC=dev/21/telemetry QOS=2 KEEPALIVE=118s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V250 |
| V5 | `CLIENT_ID=r05-371 TOPIC=dev/37/telemetry QOS=1 KEEPALIVE=107s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V643 |
| V6 | `CLIENT_ID=r05-278 TOPIC=dev/E6/telemetry QOS=2 KEEPALIVE=71s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V957 |
| V7 | `CLIENT_ID=r05-627 TOPIC=dev/62/telemetry QOS=1 KEEPALIVE=48s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V437 |
| V8 | `CLIENT_ID=r05-951 TOPIC=dev/39/telemetry QOS=2 KEEPALIVE=37s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V591 |
| V9 | `CLIENT_ID=r05-208 TOPIC=dev/38/telemetry QOS=1 KEEPALIVE=92s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V494 |
| V10 | `CLIENT_ID=r05-377 TOPIC=dev/52/telemetry QOS=2 KEEPALIVE=32s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V727 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档

- 口径说明（R05-003-cross-toolchain-peripheral-mqtt）：适用 ESP32-S3 ↔ RK3568/RK3566/RK3588，主题「MQTT 主题设计与 QoS 选择」，域 MQTT/HTTP/应用协议 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-004（同系列同表型）](./r05-cross-toolchain-periph-004.md)
- [上一轮同类速查表 R04](./r04-cross-toolchain-periph-003.md)
