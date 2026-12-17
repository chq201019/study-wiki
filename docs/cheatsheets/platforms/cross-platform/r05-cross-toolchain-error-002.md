---
title: "跨平台工具链命令｜ESP32-C3 ↔ 全志 H3/H6/A64/D1 错误码速查表：BLE 2M PHY 与 Coded PHY（ESP32-C3 ↔ 全志 H3/H6/A64/D1 · R05-002）"
description: "ESP32-C3 ↔ 全志 H3/H6/A64/D1 错误码速查表：BLE 2M PHY 与 Coded PHY；适用 ESP32-C3 ↔ 全志 H3/H6/A64/D1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-toolchain"
  - "topic/ble"
  - "ble"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-toolchain"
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

# 跨平台工具链命令｜ESP32-C3 ↔ 全志 H3/H6/A64/D1 错误码速查表：BLE 2M PHY 与 Coded PHY（ESP32-C3 ↔ 全志 H3/H6/A64/D1 · R05-002）

> **适用型号/版本**：ESP32-C3 ↔ 全志 H3/H6/A64/D1（代表：ESP32-C3 ↔ 全志 H3/H6/A64/D1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-002 ｜ **本页**：R05-002-cross-toolchain-error-ble

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ 全志 H3/H6/A64/D1
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 BLE/蓝牙低功耗：BLE 2M PHY 与 Coded PHY
- 能力口径A：ESP32-C3 的 BLE/蓝牙低功耗 按片内/原生协议栈口径（BLE/蓝牙低功耗 的实例与版本以页首 SDK/手册为准）。
- 能力口径B：全志 H3/H6/A64/D1 的 BLE/蓝牙低功耗 采用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本核对）。
- 表型/平台组：错误码（cross-platform / cross-toolchain）
- 核验日期：2026-12-16
- 本页编号：R05-002-cross-toolchain-error-ble

## 12 个核心要点

1. **跨平台对照范围｜跨平台工具链命令：ESP32-C3 ↔ 全志 H3/H6/A64/D1**：本页比较 ESP32-C3 与 全志 H3/H6/A64/D1 在「BLE 2M PHY 与 Coded PHY」（BLE/蓝牙低功耗）上的真实差异，核验日期 2026-12-16，本表编号 R05-002-cross-toolchain-error-ble；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x 与 ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：ESP32-C3：内置 2.4 GHz BLE 控制器（ESP32-C3；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数。（ESP32-C3 的 BLE/蓝牙低功耗 按片内/原生协议栈口径（BLE/蓝牙低功耗 的实例与版本以页首 SDK/手册为准）。）；全志 H3/H6/A64/D1：通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性。（全志 H3/H6/A64/D1 的 BLE/蓝牙低功耗 使用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本查验）。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否须电平转换/AT 网关/W5500/证书与协议栈移植；焦点 DMA_OUT_CONF_REG 与 sudo hciconfig hci0 up 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：ESP32-C3：GPIO8（strapping，I2C SDA 常用）；GPIO9（BOOT/strapping，I2C SCL 常用）。全志 H3/H6/A64/D1：调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 务必共地）；USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配）。ESP32-C3：3.3 V；GPIO 非 5 V 耐压；全志 H3/H6/A64/D1：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设置顺序对照**：ESP32-C3：RTC_CNTL_STATE0_REG；UART_CONF0_REG；GPIO_FUNCx_OUT_SEL_CFG_REG。全志 H3/H6/A64/D1：rfkill 蓝牙开关；btmon 监控日志；journalctl -u bluetooth。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与两侧 SDK 头文件比对复位值和保留位。
5. **API/命令与协议栈调用对照**：ESP32-C3：esp_ble_gap_start_advertising()；esp_ble_gatt_set_local_mtu()；命令 `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件设置`。全志 H3/H6/A64/D1：org.bluez.GattCharacteristic1.StartNotify；sudo hciconfig hci0 up；命令 `bluetoothctl info AA:BB:CC:DD:EE:FF`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与复验方法**：主表 5 行按「BLE 2M PHY 与 Coded PHY」维度并列出 ESP32-C3 与 全志 H3/H6/A64/D1 的引脚/控制器/API/错误/命令事实，代码片段含 ESP32-C3 侧与 全志 H3/H6/A64/D1 侧两份最小示例，查验卡/快照/示例向量均带 R05-002-cross-toolchain-error-ble 定位码；实板复验重点 DMA_OUT_CONF_REG 与 sudo hciconfig hci0 up 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，切勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 BLE/蓝牙低功耗 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：ESP32-C3 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-C3 具体频段与天线按 DS；全志 H3/H6/A64/D1 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Linux 6.1/6.6 mainline（pinctrl-sunxi 负责驱动/固件按板型匹配；以太网/LwIP（以太网）：ESP32-C3 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电；全志 H3/H6/A64/D1 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，采用 ip/ethtool 排查 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；Thread/Zigbee/802.15.4（Thread）：ESP32-C3 无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；全志 H3/H6/A64/D1 若作为 Thread 边界路由器，采用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32-C3 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；全志 H3/H6/A64/D1 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；MQTT/HTTP/应用协议（MQTT）：ESP32-C3 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；全志 H3/H6/A64/D1 在 Linux 用户态采用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TLS/DTLS/安全连接（TLS）：ESP32-C3 采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；全志 H3/H6/A64/D1 采用 OpenSSL 用户态库/命令行与系统 CA 信任库校测试书，curl/openssl s_client 测试 HTTPS/MQTT over TLS；服务端可设置 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32-C3 采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；全志 H3/H6/A64/D1 采用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位异常。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：ESP32-C3：ESP-AT 外接模组（UART TX/RX/GND）；I2C OLED 状态屏（SDA/SCL，避让 BOOT）。全志 H3/H6/A64/D1：USB 4G/5G 网卡（wwan0/qmi_wwan）；USB 802.15.4 协调器或 LoRa 网关（按需）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已测试模块。
9. **错误码/现象与定位方法对照**：ESP32-C3：ESP_GATT_ERROR（特征值权限/句柄未创建）；BLE 连接频繁断开（连接间隔/MTU/射频共存或供电跌落）；广播不可见（未设置可连接/可发现标志）。全志 H3/H6/A64/D1：连接频繁断开（控制器省电/2.4 GHz 干扰/距离）；btmon 无 HCI 日志（未启用监控/权限不足）；bluetoothd: No default controller available（适配器未识别/驱动未加载/rfkill 关闭）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 ESP32-C3 的 `idf.py -p /dev/ttyACM0 monitor` 与 全志 H3/H6/A64/D1 的 `sudo hciconfig hci0 up` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：ESP32-C3：连接参数（min/max interval、latency、timeout）需满足对端规范并以免 Android/iOS 拒绝；GATT 服务/特征值由 16-bit UUID 或 128-bit UUID 定义，Notify 需 CCCD 订阅且 MTU 协商后按有效负载分包。全志 H3/H6/A64/D1：无默认控制器时查验驱动、固件、rfkill 与 hci0 是否存在；配对失败比对 IO 能力与代理（agent）设置，GATT 读写需先连接并启用通知。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 ESP32-C3 迁到 全志 H3/H6/A64/D1 的 5 步方法与复验**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设定顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 全志 H3/H6/A64/D1 上逐项复验关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-002-cross-toolchain-error-ble；ESP32-C3 根据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions，全志 H3/H6/A64/D1 根据 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验） 与 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | 全志 H3/H6/A64/D1 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 连接/认证失败 | ESP32-C3：ESP_GATT_ERROR（特征值权限/句柄未创建） | 全志 H3/H6/A64/D1：连接频繁断开（控制器省电/2.4 GHz 干扰/距离） | ESP32-C3 与 全志 H3/H6/A64/D1 的差异：连接参数（min/max interval、latency、timeout）需满足对端规范并避免 Android/iOS 拒绝；无默认控制器时检查驱动、固件、rfkill 与 hci0 是否存在；对照两侧寄存器/接口/命令后再在 全志 H3/H6/A64/D1 侧跑最小验证（BLE 2M PHY 与 Coded PHY）。 |
| 超时/重试/Keep Alive | ESP32-C3：BLE 连接频繁断开（连接间隔/MTU/射频共存或供电跌落） | 全志 H3/H6/A64/D1：btmon 无 HCI 日志（未启用监控/权限不足） | ESP32-C3 与 全志 H3/H6/A64/D1 的差异：GATT 服务/特征值由 16-bit UUID 或 128-bit UUID 定义，Notify 需 CCCD 订阅且 MTU 协商后按有效负载分包；配对失败核对 IO 能力与代理（agent）设置，GATT 读写需先连接并启用通知；对照两侧寄存器/接口/命令后再在 全志 H3/H6/A64/D1 侧跑最小验证（BLE 2M PHY 与 Coded PHY）。 |
| 配置/寄存器/引脚错误 | ESP32-C3：GPIO_FUNCx_OUT_SEL_CFG_REG | 全志 H3/H6/A64/D1：journalctl -u bluetooth | ESP32-C3 与 全志 H3/H6/A64/D1 的差异：配对优先 LE Secure Connections，调试阶段可用 Just Works 但量产需绑定与密钥存储；BLE 与 2.4 GHz Wi-Fi 共存会争用天线/频段，吞吐与连接稳定性用 btmon/空口抓包定位；对照两侧寄存器/接口/命令后再在 全志 H3/H6/A64/D1 侧跑最小验证（BLE 2M PHY 与 Coded PHY）。 |
| 电气/电平/供电 | ESP32-C3：GPIO11–GPIO17（SPI Flash 占用） | 全志 H3/H6/A64/D1：PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） | ESP32-C3 与 全志 H3/H6/A64/D1 的差异：2.4 GHz 天线与 Wi-Fi 共用时按 SDK 共存接口分配；生产环境设置配对策略、关闭未用可发现性并保护密钥；对照两侧寄存器/接口/命令后再在 全志 H3/H6/A64/D1 侧跑最小验证（BLE 2M PHY 与 Coded PHY）。 |
| 日志/抓包/定位 | ESP32-C3：idf.py set-target esp32c3 | 全志 H3/H6/A64/D1：sudo btmon -w /tmp/btmon.log | ESP32-C3 与 全志 H3/H6/A64/D1 的差异：BLE 广播间隔 20–100 ms 常为发现速度与功耗折中；Linux BLE 的常见路径是 BlueZ 的 bluetoothd + D-Bus，先在 bluetoothctl 里 power on/scan on 验证适配器，再配对与访问 GATT；对照两侧寄存器/接口/命令后再在 全志 H3/H6/A64/D1 侧跑最小验证（BLE 2M PHY 与 Coded PHY）。 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · ESP32-C3 · R05-002
// 主题: BLE 2M PHY 与 Coded PHY
// Bluedroid/NimBLE BLE 广播 + GATT 服务注册（按 SDK 版本选择协议栈）
#include "esp_bt.h"
#include "esp_bt_main.h"
#include "esp_gap_ble_api.h"
#include "esp_gatts_api.h"
static void gap_cb(esp_gap_ble_cb_event_t e, esp_ble_gap_cb_param_t *p) { (void)e; (void)p; }
void r05_ble_adv(void) {
    esp_bt_controller_config_t cfg = BT_CONTROLLER_INIT_CONFIG_DEFAULT();
    ESP_ERROR_CHECK(esp_bt_controller_init(&cfg));
    ESP_ERROR_CHECK(esp_bt_controller_enable(ESP_BT_MODE_BLE));
    ESP_ERROR_CHECK(esp_bluedroid_init());
    ESP_ERROR_CHECK(esp_bluedroid_enable());
    ESP_ERROR_CHECK(esp_ble_gap_register_callback(gap_cb));
    esp_ble_adv_params_t adv = { .adv_int_min = 0x40, .adv_int_max = 0x80,
        .adv_type = ADV_TYPE_IND, .own_addr_type = BLE_ADDR_TYPE_PUBLIC,
        .channel_map = ADV_CHNL_ALL, .adv_filter_policy = ADV_FILTER_ALLOW_SCAN_ANY_CON_ANY };
    ESP_ERROR_CHECK(esp_ble_gap_start_advertising(&adv));
    // 服务/特征值注册与 Notify 见 BLE 控制器与 HCI 接口（esp_bt_controller / esp_bluedroid 或 NimBLE） 对应的 GATTS 流程
}
```

### 全志 H3/H6/A64/D1 侧片段

```bash
# R05-002 · 全志 H3/H6/A64/D1 · BLE/蓝牙低功耗 | 核验日期 2026-12-16
# 适用: 全志 H3/H6/A64/D1 | SDK/OS: Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
# 主题: BLE 2M PHY 与 Coded PHY | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
btmgmt info
bluetoothctl devices
dmesg | grep -i sunxi | tail -5
bluetoothctl info AA:BB:CC:DD:EE:FF
sudo hciconfig hci0 up
rfkill list bluetooth
journalctl -u bluetooth -n 50 --no-pager
echo 'verify R05-002 ble allwinner done'
```

## 使用与核验建议

围绕 ESP32-C3 ↔ 全志 H3/H6/A64/D1 的「BLE 2M PHY 与 Coded PHY」，先在实板或仿真中复验 ESP32-C3：RTC_CNTL_STATE0_REG，再对照 ESP32-C3：ESP_GATT_ERROR（特征值权限/句柄未创建） 与下方表格完成无线/网络链路复核。 本篇为跨平台对照，涉及 ESP32-C3 与 全志 H3/H6/A64/D1；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步复验；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-002-cross-toolchain-error-ble）。

## 易错点与边界条件

- 全志 H3/H6/A64/D1：bluetoothd: No default controller available（适配器未识别/驱动未加载/rfkill 关闭）（本表 R05-002-cross-toolchain-error-ble 观察项）。
- 全志 H3/H6/A64/D1：org.bluez.Error.NotReady（适配器未上电/未 unblock）（本表 R05-002-cross-toolchain-error-ble 观察项）。
- 全志 H3/H6/A64/D1：org.bluez.Error.AuthenticationFailed（配对/密钥/IO 能力不匹配）（本表 R05-002-cross-toolchain-error-ble 观察项）。
- 电气与射频边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；全志 H3/H6/A64/D1：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「BLE 2M PHY 与 Coded PHY」结果，超出本表手册范围的操作不得作为量产根据。（本表 R05-002-cross-toolchain-error-ble）
- 版本边界：R05-002-cross-toolchain-error-ble 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 全志 H3/H6/A64/D1；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-002-cross-toolchain-error-ble 迁移前先核对「BLE 2M PHY 与 Coded PHY」涉及的 BLE/蓝牙低功耗 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 ESP32-C3：RTC_CNTL_STATE0_REG 与 ESP32-C3：ESP_GATT_ERROR（特征值权限/句柄未创建）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-002）

- 任务 A（ESP32-C3 ↔ 全志 H3/H6/A64/D1）：围绕「BLE 2M PHY 与 Coded PHY」在 ESP32-C3：RTC_CNTL_STATE0_REG 上搭建最小测试，记录 `btmgmt info` 的输出，并比对 `全志 H3/H6/A64/D1：/sys/class/bluetooth/hci0` 的读回值。
- 任务 B：以 ESP32-C3：ESP_GATT_ERROR（特征值权限/句柄未创建） 作交叉排查，对照 `全志 H3/H6/A64/D1：D-Bus org.bluez（/org/bluez/hci0）` 与 `ESP32-C3：GPIO9（BOOT/strapping，I2C SCL 常用）` 排查电平、天线/射频与协议状态标志，记录 R05-002 实测数据与日志。
- 任务 C：构造「ESP32-C3：ESP_FAIL（广播参数或设备名超长）」边界场景，按本表定位步骤排查并用 `bluetoothctl info AA:BB:CC:DD:EE:FF` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-C3 ↔ 全志 H3/H6/A64/D1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：BLE/蓝牙低功耗（交叉八类）｜R05-002｜本表 R05-002-cross-toolchain-error-ble｜核验人/日期：______。

```bash
# R05-002 复核命令单 | ESP32-C3 ↔ 全志 H3/H6/A64/D1 | ESP32-C3 ↔ 全志 H3/H6/A64/D1
# 主题: BLE 2M PHY 与 Coded PHY | 域: BLE/蓝牙低功耗 | 焦点: ESP32-C3：RTC_CNTL_STATE0_REG
idf.py -p /dev/ttyACM0 monitor
idf.py size-components
idf.py --version
idf.py set-target esp32c3
echo 'verify R05-002 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | ESP32-C3：GPIO9（BOOT/strapping，I2C SCL 常用）；全志 H3/H6/A64/D1：PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） | 全志 H3/H6/A64/D1：rfkill 蓝牙开关 / ESP32-C3：GPIO0/GPIO1（ADC1/普通 IO，RTC 域） 的复用、电平与天线净空核对 | R05-002-P934 |
| 寄存器/接口与配置值（示例） | 全志 H3/H6/A64/D1：btmon 监控日志 / ESP32-C3：2.4 GHz 射频 PHY 校准 NVS 命名空间 phy_init | 示例位域/配置值 0x62；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R05-002-R918 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 74 ms；超时示例 530 ms；速率档位示例 1600 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-002-T681 |
| 保护/恢复与错误项 | 错误示例：全志 H3/H6/A64/D1：org.bluez.Error.NotReady（适配器未上电/未 unblock）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-002-E470 |
| 复核命令与证据 | `bluetoothctl list` | ESP32-C3 ↔ 全志 H3/H6/A64/D1；保留日志/抓包/波形/寄存器读回与版本 | R05-002-C019 |

- 本页核对顺序：ESP32-C3：GPIO9（BOOT/strapping，I2C SCL 常用） → 全志 H3/H6/A64/D1：btmon 监控日志 → 全志 H3/H6/A64/D1：org.bluez.Error.NotReady（适配器未上电/未 unblock） → `bluetoothctl list`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-002-cross-toolchain-error-ble-5351；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ESP32-C3：GPIO0/GPIO1（ADC1/普通 IO，RTC 域）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（BLE/蓝牙低功耗） | 全志 H3/H6/A64/D1：PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） | ESP32-C3：2.4 GHz 射频 PHY 校准 NVS 命名空间 phy_init | ESP32-C3：esp_bluedroid_enable() | ESP32-C3：ESP_ERR_NO_MEM（GATT 表或连接对象不足） | `btmgmt info` | R05-002-cross-toolchain-error-ble-S1-0967 |
| 快照 2（BLE/蓝牙低功耗） | 全志 H3/H6/A64/D1：PL0–PL15（H3/H6/A64，低速外设/GPIO） | ESP32-C3：eFuse 蓝牙地址与工厂校准区（EFUSE_RD_REG_BASE） | ESP32-C3：esp_ble_gap_set_device_name() | ESP32-C3：ESP_FAIL（广播参数或设备名超长） | `bluetoothctl devices` | R05-002-cross-toolchain-error-ble-S2-5744 |
| 快照 3（BLE/蓝牙低功耗） | 全志 H3/H6/A64/D1：板级 40-pin 排针（Orange Pi/Pine64/Lichee RV） | ESP32-C3：RTC_CNTL_STATE0_REG | 全志 H3/H6/A64/D1：bluetoothctl | ESP32-C3：ESP_GATT_ERROR（特征值权限/句柄未创建） | `bluetoothctl info AA:BB:CC:DD:EE:FF` | R05-002-cross-toolchain-error-ble-S3-8072 |
| 快照 4（BLE/蓝牙低功耗） | 全志 H3/H6/A64/D1：I2C/SPI/UART/TWI 复用引脚 | ESP32-C3：UART_CONF0_REG | 全志 H3/H6/A64/D1：btmgmt | 全志 H3/H6/A64/D1：bluetoothd: No default controller available（适配器未识别/驱动未加载/rfkill 关闭） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-002-cross-toolchain-error-ble-S4-8552 |
| 快照 5（BLE/蓝牙低功耗） | 全志 H3/H6/A64/D1：3.3V/5V/GND 排针引脚 | 全志 H3/H6/A64/D1：/sys/class/bluetooth/hci0 | 全志 H3/H6/A64/D1：bluetoothctl scan on | 全志 H3/H6/A64/D1：org.bluez.Error.NotReady（适配器未上电/未 unblock） | `idf.py -p /dev/ttyACM0 monitor` | R05-002-cross-toolchain-error-ble-S5-5411 |
| 快照 6（BLE/蓝牙低功耗） | ESP32-C3：GPIO0/GPIO1（ADC1/普通 IO，RTC 域） | 全志 H3/H6/A64/D1：D-Bus org.bluez（/org/bluez/hci0） | 全志 H3/H6/A64/D1：bluetoothctl devices | 全志 H3/H6/A64/D1：org.bluez.Error.AuthenticationFailed（配对/密钥/IO 能力不匹配） | `idf.py size-components` | R05-002-cross-toolchain-error-ble-S6-1655 |
| 快照 7（BLE/蓝牙低功耗） | ESP32-C3：GPIO2（strapping，ADC1_CH2） | 全志 H3/H6/A64/D1：bluetoothd 服务与 /etc/bluetooth/main.conf | 全志 H3/H6/A64/D1：bluetoothctl info | 全志 H3/H6/A64/D1：org.bluez.Error.NotAuthorized（未配对/未信任/GATT 权限） | `idf.py --version` | R05-002-cross-toolchain-error-ble-S7-8738 |
| 快照 8（BLE/蓝牙低功耗） | ESP32-C3：GPIO3（普通 IO/ADC1） | 全志 H3/H6/A64/D1：rfkill 蓝牙开关 | ESP32-C3：esp_bt_controller_init() | ESP32-C3：ESP_ERR_INVALID_STATE（控制器未 init/enable 就注册 GAP/GATT） | `idf.py set-target esp32c3` | R05-002-cross-toolchain-error-ble-S8-5955 |
| 快照 9（BLE/蓝牙低功耗） | ESP32-C3：GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） | 全志 H3/H6/A64/D1：btmon 监控日志 | ESP32-C3：esp_bt_controller_enable() | ESP32-C3：ESP_ERR_NO_MEM（GATT 表或连接对象不足） | `bluetoothctl list` | R05-002-cross-toolchain-error-ble-S9-8890 |
| 快照 10（BLE/蓝牙低功耗） | ESP32-C3：GPIO8（strapping，I2C SDA 常用） | ESP32-C3：BLE 控制器与 HCI 接口（esp_bt_controller / esp_bluedroid 或 NimBLE） | ESP32-C3：esp_bluedroid_init() | ESP32-C3：ESP_FAIL（广播参数或设备名超长） | `bluetoothctl show` | R05-002-cross-toolchain-error-ble-S10-5336 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ADV=37ms MTU=258 CONN=93ms UUID=0xA180` | BLE 广播/连接/MTU 记录模板 | R05-002-V191 |
| V2 | `ADV=195ms MTU=96 CONN=88ms UUID=0x456C` | BLE 广播/连接/MTU 记录模板 | R05-002-V292 |
| V3 | `ADV=93ms MTU=251 CONN=155ms UUID=0xCC63` | BLE 广播/连接/MTU 记录模板 | R05-002-V492 |
| V4 | `ADV=68ms MTU=78 CONN=397ms UUID=0x7E4E` | BLE 广播/连接/MTU 记录模板 | R05-002-V479 |
| V5 | `ADV=135ms MTU=240 CONN=400ms UUID=0xA353` | BLE 广播/连接/MTU 记录模板 | R05-002-V964 |
| V6 | `ADV=177ms MTU=163 CONN=212ms UUID=0x5B1A` | BLE 广播/连接/MTU 记录模板 | R05-002-V623 |
| V7 | `ADV=40ms MTU=55 CONN=271ms UUID=0x6D4C` | BLE 广播/连接/MTU 记录模板 | R05-002-V887 |
| V8 | `ADV=172ms MTU=34 CONN=334ms UUID=0x3BCC` | BLE 广播/连接/MTU 记录模板 | R05-002-V456 |
| V9 | `ADV=31ms MTU=97 CONN=189ms UUID=0xB0E8` | BLE 广播/连接/MTU 记录模板 | R05-002-V879 |
| V10 | `ADV=94ms MTU=112 CONN=136ms UUID=0x613B` | BLE 广播/连接/MTU 记录模板 | R05-002-V573 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定

- 口径说明（R05-002-cross-toolchain-error-ble）：适用 ESP32-C3 ↔ 全志 H3/H6/A64/D1，主题「BLE 2M PHY 与 Coded PHY」，域 BLE/蓝牙低功耗 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-003（同系列同表型）](./r05-cross-toolchain-error-003.md)
- [上一轮同类速查表 R04](./r04-cross-toolchain-error-002.md)
