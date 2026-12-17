---
title: "跨平台 API 对照｜ESP32 classic ↔ 树莓派 3/4/5/Zero 模块接线速查表：BLE GATT 服务与特征值（ESP32 classic ↔ 树莓派 3/4/5/Zero · R05-005）"
description: "ESP32 classic ↔ 树莓派 3/4/5/Zero 模块接线速查表：BLE GATT 服务与特征值；适用 ESP32 classic ↔ 树莓派 3/4/5/Zero 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-api"
  - "topic/ble"
  - "ble"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-api"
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

# 跨平台 API 对照｜ESP32 classic ↔ 树莓派 3/4/5/Zero 模块接线速查表：BLE GATT 服务与特征值（ESP32 classic ↔ 树莓派 3/4/5/Zero · R05-005）

> **适用型号/版本**：ESP32 classic ↔ 树莓派 3/4/5/Zero（代表：ESP32 classic ↔ 树莓派 3/4/5/Zero）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-005 ｜ **本页**：R05-005-cross-api-wiring-ble

## 适用范围与版本

- 适用型号：ESP32 classic ↔ 树莓派 3/4/5/Zero
- 芯片/内核：Xtensa LX6 双核 240 MHz / ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 BLE/蓝牙低功耗：BLE GATT 服务与特征值
- 能力口径A：ESP32 classic 的 BLE/蓝牙低功耗 按片内/原生协议栈口径（BLE/蓝牙低功耗 的实例与版本以页首 SDK/手册为准）。
- 能力口径B：树莓派 3/4/5/Zero 的 BLE/蓝牙低功耗 采用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本核对）。
- 表型/平台组：模块接线（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本页编号：R05-005-cross-api-wiring-ble

## 12 个核心要点

1. **跨平台对照范围｜跨平台 API 对照：ESP32 classic ↔ 树莓派 3/4/5/Zero**：本篇比较 ESP32 classic 与 树莓派 3/4/5/Zero 在「BLE GATT 服务与特征值」（BLE/蓝牙低功耗）上的真实差异，核验日期 2026-12-16，本篇编号 R05-005-cross-api-wiring-ble；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils 与 ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：ESP32 classic：内置 2.4 GHz BLE 控制器（ESP32 classic；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数。（ESP32 classic 的 BLE/蓝牙低功耗 按片内/原生协议栈口径（BLE/蓝牙低功耗 的实例与版本以页首 SDK/手册为准）。）；树莓派 3/4/5/Zero：通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性。（树莓派 3/4/5/Zero 的 BLE/蓝牙低功耗 使用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本比对）。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否须电平转换/AT 网关/W5500/证书与协议栈移植；焦点 GPIO16/17（UART2，可作普通 IO） 与 rfkill list bluetooth 显示 Soft blocked 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：ESP32 classic：I2C SDA/SCL（4.7k 上拉，按板级分配）；USB D-/D+（按型号保留 USB Serial/JTAG 或 USB-OTG）。树莓派 3/4/5/Zero：板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明）；RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计）。ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；树莓派 3/4/5/Zero：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设定顺序对照**：ESP32 classic：eFuse 蓝牙地址与工厂校准区（EFUSE_RD_REG_BASE）；RTC_CNTL_STATE0_REG；UART_CONF0_REG。树莓派 3/4/5/Zero：bluetoothd 服务与 /etc/bluetooth/main.conf；rfkill 蓝牙开关；btmon 监控日志。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与两侧 SDK 头文件查验复位值和保留位。
5. **API/命令与协议栈调用对照**：ESP32 classic：esp_ble_gatts_create_service()；esp_ble_gatts_send_indicate()；命令 `esptool.py --chip esp32 read_mac`。树莓派 3/4/5/Zero：bluetoothctl info；org.bluez.Adapter1.StartDiscovery；命令 `sudo systemctl restart bluetooth`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与测试方法**：主表 5 行按「BLE GATT 服务与特征值」维度并列出 ESP32 classic 与 树莓派 3/4/5/Zero 的引脚/控制器/API/错误/命令事实，代码片段含 ESP32 classic 侧与 树莓派 3/4/5/Zero 侧两份最小示例，比对卡/快照/示例向量均带 R05-005-cross-api-wiring-ble 定位码；调试时优先查明 GPIO16/17（UART2，可作普通 IO） 与 rfkill list bluetooth 显示 Soft blocked 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，切勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 BLE/蓝牙低功耗 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：ESP32 classic 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32 classic 具体频段与天线按 DS；树莓派 3/4/5/Zero 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 负责驱动/固件按板型匹配；以太网/LwIP（以太网）：ESP32 classic 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电；树莓派 3/4/5/Zero 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，采用 ip/ethtool 核对 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；Thread/Zigbee/802.15.4（Thread）：ESP32 classic 无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；树莓派 3/4/5/Zero 若作为 Thread 边界路由器，采用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32 classic 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；树莓派 3/4/5/Zero 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；MQTT/HTTP/应用协议（MQTT）：ESP32 classic 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；树莓派 3/4/5/Zero 在 Linux 用户态采用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TLS/DTLS/安全连接（TLS）：ESP32 classic 采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设定），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设定启用；证书与时间源由应用提供；树莓派 3/4/5/Zero 采用 OpenSSL 用户态库/命令行与系统 CA 信任库校测试书，curl/openssl s_client 测试 HTTPS/MQTT over TLS；服务端可设定 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32 classic 采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；树莓派 3/4/5/Zero 采用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位故障。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设定时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：ESP32 classic：I2C OLED 状态屏（SDA/SCL，3.3V）；ESP32 模组板载天线/IPEX 座（2.4 GHz 50 Ω）。树莓派 3/4/5/Zero：USB 802.15.4 协调器或 LoRa 网关（按需）；板载 2.4/5 GHz Wi-Fi 天线与金属屏蔽罩（按板型）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已测试模块。
9. **错误码/现象与定位方法对照**：ESP32 classic：ESP_FAIL（广播参数或设备名超长）；ESP_GATT_ERROR（特征值权限/句柄未创建）；BLE 连接频繁断开（连接间隔/MTU/射频共存或供电跌落）。树莓派 3/4/5/Zero：hci0: Opcode 0x... failed（固件/控制器命令失败）；rfkill list bluetooth 显示 Soft blocked；bluetoothctl scan on 无设备（未设 discoverable/扫描超时/控制器忙）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 ESP32 classic 的 `openocd -f board/esp32-wrover-kit-3.3v.cfg` 与 树莓派 3/4/5/Zero 的 `gpiodetect` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：ESP32 classic：BLE 广播间隔 20–100 ms 常为发现速度与功耗折中；连接参数（min/max interval、latency、timeout）需满足对端规范并防止 Android/iOS 拒绝。树莓派 3/4/5/Zero：Linux BLE 的典型路径是 BlueZ 的 bluetoothd + D-Bus，先在 bluetoothctl 里 power on/scan on 复验适配器，再配对与访问 GATT；无默认控制器时排查驱动、固件、rfkill 与 hci0 是否存在。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 ESP32 classic 迁到 树莓派 3/4/5/Zero 的 5 步方法与复验**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设定顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 树莓派 3/4/5/Zero 上逐项复验关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-005-cross-api-wiring-ble；ESP32 classic 依据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，树莓派 3/4/5/Zero 依据 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt） 与 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | 树莓派 3/4/5/Zero 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 模块与天线 | ESP32 classic：I2C SDA/SCL（4.7k 上拉，按板级分配） | 树莓派 3/4/5/Zero：板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明） | ESP32 classic 与 树莓派 3/4/5/Zero 的差异：BLE 广播间隔 20–100 ms 常为发现速度与功耗折中；Linux BLE 的常见路径是 BlueZ 的 bluetoothd + D-Bus，先在 bluetoothctl 里 power on/scan on 验证适配器，再配对与访问 GATT；对照两侧寄存器/接口/命令后再在 树莓派 3/4/5/Zero 侧跑最小验证（BLE GATT 服务与特征值）。 |
| 总线接线 | ESP32 classic：USB D-/D+（按型号保留 USB Serial/JTAG 或 USB-OTG） | 树莓派 3/4/5/Zero：RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计） | ESP32 classic 与 树莓派 3/4/5/Zero 的差异：连接参数（min/max interval、latency、timeout）需满足对端规范并避免 Android/iOS 拒绝；无默认控制器时检查驱动、固件、rfkill 与 hci0 是否存在；对照两侧寄存器/接口/命令后再在 树莓派 3/4/5/Zero 侧跑最小验证（BLE GATT 服务与特征值）。 |
| 供电/电平/共地 | ESP32 classic：GPIO0（strapping/BOOT，上拉） | 树莓派 3/4/5/Zero：USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） | ESP32 classic 与 树莓派 3/4/5/Zero 的差异：GATT 服务/特征值由 16-bit UUID 或 128-bit UUID 定义，Notify 需 CCCD 订阅且 MTU 协商后按有效负载分包；配对失败核对 IO 能力与代理（agent）设置，GATT 读写需先连接并启用通知；对照两侧寄存器/接口/命令后再在 树莓派 3/4/5/Zero 侧跑最小验证（BLE GATT 服务与特征值）。 |
| 保护/隔离/匹配 | ESP32 classic：GPIO2（strapping，下载模式需注意） | 树莓派 3/4/5/Zero：40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） | ESP32 classic 与 树莓派 3/4/5/Zero 的差异：配对优先 LE Secure Connections，调试阶段可用 Just Works 但量产需绑定与密钥存储；BLE 与 2.4 GHz Wi-Fi 共存会争用天线/频段，吞吐与连接稳定性用 btmon/空口抓包定位；对照两侧寄存器/接口/命令后再在 树莓派 3/4/5/Zero 侧跑最小验证（BLE GATT 服务与特征值）。 |
| 测量/抓包/验证点 | ESP32 classic：GPIO12（strapping，Flash 电压选择，上电勿拉高） | 树莓派 3/4/5/Zero：40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO） | ESP32 classic 与 树莓派 3/4/5/Zero 的差异：2.4 GHz 天线与 Wi-Fi 共用时按 SDK 共存接口分配；生产环境设置配对策略、关闭未用可发现性并保护密钥；对照两侧寄存器/接口/命令后再在 树莓派 3/4/5/Zero 侧跑最小验证（BLE GATT 服务与特征值）。 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32 classic · R05-005
// 主题: BLE GATT 服务与特征值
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

### 树莓派 3/4/5/Zero 侧片段

```bash
# R05-005 · 树莓派 3/4/5/Zero · BLE/蓝牙低功耗 | 核验日期 2026-12-16
# 适用: 树莓派 3/4/5/Zero | SDK/OS: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
# 主题: BLE GATT 服务与特征值 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
sudo hciconfig hci0 up
rfkill list bluetooth
raspi-config nonint get_wifi_country
journalctl -u bluetooth -n 50 --no-pager
sudo btmon -w /tmp/btmon.log
busctl tree org.bluez
bluetoothctl list
echo 'verify R05-005 ble rpi done'
```

## 使用与核验建议

联调 ESP32 classic ↔ 树莓派 3/4/5/Zero（ESP32 classic ↔ 树莓派 3/4/5/Zero）的「BLE GATT 服务与特征值」前，先读清 树莓派 3/4/5/Zero：物理 2/4：5V 与 ESP32 classic：esp_bluedroid_enable() 的复用/时钟/供电约束，再执行代码片段与测试清单。 本篇为跨平台对照，涉及 ESP32 classic 与 树莓派 3/4/5/Zero；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步测试；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-005-cross-api-wiring-ble）。

## 易错点与边界条件

- 树莓派 3/4/5/Zero：org.bluez.Error.AuthenticationFailed（配对/密钥/IO 能力不匹配）（本篇 R05-005-cross-api-wiring-ble 观察项）。
- 树莓派 3/4/5/Zero：org.bluez.Error.NotAuthorized（未配对/未信任/GATT 权限）（本篇 R05-005-cross-api-wiring-ble 观察项）。
- ESP32 classic：ESP_ERR_INVALID_STATE（控制器未 init/enable 就注册 GAP/GATT）（本表 R05-005-cross-api-wiring-ble 观察项）。
- 设置边界：树莓派 3/4/5/Zero：物理 2/4：5V 与 ESP32 classic：esp_bluedroid_enable() 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设置，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位。（本篇 R05-005-cross-api-wiring-ble）
- 版本边界：R05-005-cross-api-wiring-ble 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 树莓派 3/4/5/Zero；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-005-cross-api-wiring-ble 迁移前先核对「BLE GATT 服务与特征值」涉及的 BLE/蓝牙低功耗 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 树莓派 3/4/5/Zero：物理 2/4：5V 与 ESP32 classic：esp_bluedroid_enable()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-005）

- 任务 A（ESP32 classic ↔ 树莓派 3/4/5/Zero）：围绕「BLE GATT 服务与特征值」在 树莓派 3/4/5/Zero：物理 2/4：5V 上搭建最小测试，记录 `idf.py --version` 的输出，并复核 `ESP32 classic：2.4 GHz 射频 PHY 校准 NVS 命名空间 phy_init` 的读回值。
- 任务 B：以 ESP32 classic：esp_bluedroid_enable() 作交叉排查，对照 `ESP32 classic：eFuse 蓝牙地址与工厂校准区（EFUSE_RD_REG_BASE）` 与 `树莓派 3/4/5/Zero：物理 2/4：5V` 排查电平、天线/射频与协议状态标志，记录 R05-005 实测数据与日志。
- 任务 C：构造「树莓派 3/4/5/Zero：bluetoothd: No default controller available（适配器未识别/驱动未加载/rfkill 关闭）」边界场景，按本表定位步骤排查并用 `bluetoothctl list` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32 classic ↔ 树莓派 3/4/5/Zero｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：BLE/蓝牙低功耗（交叉八类）｜R05-005｜本篇 R05-005-cross-api-wiring-ble｜核验人/日期：______。

```bash
# R05-005 复核命令单 | ESP32 classic ↔ 树莓派 3/4/5/Zero | ESP32 classic ↔ 树莓派 3/4/5/Zero
# 主题: BLE GATT 服务与特征值 | 域: BLE/蓝牙低功耗 | 焦点: 树莓派 3/4/5/Zero：物理 2/4：5V
btmgmt info
bluetoothctl devices
bluetoothctl info AA:BB:CC:DD:EE:FF
idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置
echo 'verify R05-005 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 树莓派 3/4/5/Zero：物理 2/4：5V；树莓派 3/4/5/Zero：物理 7：GPIO4（1-Wire/普通 IO） | ESP32 classic：UART_CONF0_REG / ESP32 classic：GPIO12（strapping，Flash 电压选择，上电勿拉高） 的复用、电平与天线净空核对 | R05-005-P476 |
| 寄存器/接口与配置值（示例） | 树莓派 3/4/5/Zero：/sys/class/bluetooth/hci0 / 树莓派 3/4/5/Zero：bluetoothd 服务与 /etc/bluetooth/main.conf | 示例位域/配置值 0x26；按 ESP32 Technical Reference Manual v5.3 读回 | R05-005-R663 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 32 ms；超时示例 917 ms；速率档位示例 750 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-005-T287 |
| 保护/恢复与错误项 | 错误示例：树莓派 3/4/5/Zero：org.bluez.Error.NotAuthorized（未配对/未信任/GATT 权限）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-005-E796 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 monitor` | ESP32 classic ↔ 树莓派 3/4/5/Zero；保留日志/抓包/波形/寄存器读回与版本 | R05-005-C211 |

- 本页核对顺序：树莓派 3/4/5/Zero：物理 2/4：5V → 树莓派 3/4/5/Zero：/sys/class/bluetooth/hci0 → 树莓派 3/4/5/Zero：org.bluez.Error.NotAuthorized（未配对/未信任/GATT 权限） → `idf.py -p /dev/ttyACM0 monitor`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-005-cross-api-wiring-ble-7113；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ESP32 classic：GPIO12（strapping，Flash 电压选择，上电勿拉高）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（BLE/蓝牙低功耗） | 树莓派 3/4/5/Zero：物理 7：GPIO4（1-Wire/普通 IO） | 树莓派 3/4/5/Zero：bluetoothd 服务与 /etc/bluetooth/main.conf | 树莓派 3/4/5/Zero：bluetoothctl info | ESP32 classic：ESP_GATT_ERROR（特征值权限/句柄未创建） | `idf.py --version` | R05-005-cross-api-wiring-ble-S1-9143 |
| 快照 2（BLE/蓝牙低功耗） | 树莓派 3/4/5/Zero：物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | 树莓派 3/4/5/Zero：rfkill 蓝牙开关 | ESP32 classic：esp_bt_controller_init() | 树莓派 3/4/5/Zero：bluetoothd: No default controller available（适配器未识别/驱动未加载/rfkill 关闭） | `idf.py set-target esp32` | R05-005-cross-api-wiring-ble-S2-4242 |
| 快照 3（BLE/蓝牙低功耗） | 树莓派 3/4/5/Zero：物理 11/13：GPIO17/GPIO27 | 树莓派 3/4/5/Zero：btmon 监控日志 | ESP32 classic：esp_bt_controller_enable() | 树莓派 3/4/5/Zero：org.bluez.Error.NotReady（适配器未上电/未 unblock） | `bluetoothctl list` | R05-005-cross-api-wiring-ble-S3-3166 |
| 快照 4（BLE/蓝牙低功耗） | ESP32 classic：GPIO0（strapping/BOOT，上拉） | ESP32 classic：BLE 控制器与 HCI 接口（esp_bt_controller / esp_bluedroid 或 NimBLE） | ESP32 classic：esp_bluedroid_init() | 树莓派 3/4/5/Zero：org.bluez.Error.AuthenticationFailed（配对/密钥/IO 能力不匹配） | `bluetoothctl show` | R05-005-cross-api-wiring-ble-S4-6667 |
| 快照 5（BLE/蓝牙低功耗） | ESP32 classic：GPIO2（strapping，下载模式需注意） | ESP32 classic：2.4 GHz 射频 PHY 校准 NVS 命名空间 phy_init | ESP32 classic：esp_bluedroid_enable() | 树莓派 3/4/5/Zero：org.bluez.Error.NotAuthorized（未配对/未信任/GATT 权限） | `btmgmt info` | R05-005-cross-api-wiring-ble-S5-8081 |
| 快照 6（BLE/蓝牙低功耗） | ESP32 classic：GPIO12（strapping，Flash 电压选择，上电勿拉高） | ESP32 classic：eFuse 蓝牙地址与工厂校准区（EFUSE_RD_REG_BASE） | ESP32 classic：esp_ble_gap_set_device_name() | ESP32 classic：ESP_ERR_INVALID_STATE（控制器未 init/enable 就注册 GAP/GATT） | `bluetoothctl devices` | R05-005-cross-api-wiring-ble-S6-8503 |
| 快照 7（BLE/蓝牙低功耗） | ESP32 classic：GPIO15（strapping，Strapping 打印使能） | ESP32 classic：RTC_CNTL_STATE0_REG | 树莓派 3/4/5/Zero：bluetoothctl | ESP32 classic：ESP_ERR_NO_MEM（GATT 表或连接对象不足） | `bluetoothctl info AA:BB:CC:DD:EE:FF` | R05-005-cross-api-wiring-ble-S7-2802 |
| 快照 8（BLE/蓝牙低功耗） | ESP32 classic：GPIO34（仅输入 ADC1_CH6） | ESP32 classic：UART_CONF0_REG | 树莓派 3/4/5/Zero：btmgmt | ESP32 classic：ESP_FAIL（广播参数或设备名超长） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-005-cross-api-wiring-ble-S8-2540 |
| 快照 9（BLE/蓝牙低功耗） | ESP32 classic：GPIO35（仅输入 ADC1_CH7） | 树莓派 3/4/5/Zero：/sys/class/bluetooth/hci0 | 树莓派 3/4/5/Zero：bluetoothctl scan on | ESP32 classic：ESP_GATT_ERROR（特征值权限/句柄未创建） | `idf.py -p /dev/ttyACM0 monitor` | R05-005-cross-api-wiring-ble-S9-3224 |
| 快照 10（BLE/蓝牙低功耗） | 树莓派 3/4/5/Zero：物理 1/17：3.3V | 树莓派 3/4/5/Zero：D-Bus org.bluez（/org/bluez/hci0） | 树莓派 3/4/5/Zero：bluetoothctl devices | 树莓派 3/4/5/Zero：bluetoothd: No default controller available（适配器未识别/驱动未加载/rfkill 关闭） | `idf.py size-components` | R05-005-cross-api-wiring-ble-S10-3992 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ADV=99ms MTU=82 CONN=412ms UUID=0x33AF` | BLE 广播/连接/MTU 记录模板 | R05-005-V706 |
| V2 | `ADV=139ms MTU=175 CONN=132ms UUID=0x01C1` | BLE 广播/连接/MTU 记录模板 | R05-005-V600 |
| V3 | `ADV=172ms MTU=135 CONN=368ms UUID=0xB188` | BLE 广播/连接/MTU 记录模板 | R05-005-V804 |
| V4 | `ADV=192ms MTU=211 CONN=200ms UUID=0x0BD7` | BLE 广播/连接/MTU 记录模板 | R05-005-V325 |
| V5 | `ADV=88ms MTU=203 CONN=169ms UUID=0x1E2C` | BLE 广播/连接/MTU 记录模板 | R05-005-V888 |
| V6 | `ADV=140ms MTU=172 CONN=94ms UUID=0x6D36` | BLE 广播/连接/MTU 记录模板 | R05-005-V854 |
| V7 | `ADV=109ms MTU=97 CONN=96ms UUID=0xC9C6` | BLE 广播/连接/MTU 记录模板 | R05-005-V521 |
| V8 | `ADV=154ms MTU=259 CONN=294ms UUID=0x5910` | BLE 广播/连接/MTU 记录模板 | R05-005-V181 |
| V9 | `ADV=136ms MTU=137 CONN=36ms UUID=0x1C35` | BLE 广播/连接/MTU 记录模板 | R05-005-V301 |
| V10 | `ADV=134ms MTU=39 CONN=86ms UUID=0xA84B` | BLE 广播/连接/MTU 记录模板 | R05-005-V321 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）

- 口径说明（R05-005-cross-api-wiring-ble）：适用 ESP32 classic ↔ 树莓派 3/4/5/Zero，主题「BLE GATT 服务与特征值」，域 BLE/蓝牙低功耗 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-006（同系列同表型）](./r05-cross-api-wiring-006.md)
- [上一轮同类速查表 R04](./r04-cross-api-wiring-005.md)
