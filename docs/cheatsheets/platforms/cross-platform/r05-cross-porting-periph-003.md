---
title: "跨平台移植指南+验证清单｜ESP32-S3 ↔ RK3568/RK3566/RK3588 外设/寄存器速查表：Thread 安全与密钥轮换（ESP32-S3 ↔ RK3568/RK3566/RK3588 · R05-003）"
description: "ESP32-S3 ↔ RK3568/RK3566/RK3588 外设/寄存器速查表：Thread 安全与密钥轮换；适用 ESP32-S3 ↔ RK3568/RK3566/RK3588 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-porting"
  - "topic/thread"
  - "thread"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-porting"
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

# 跨平台移植指南+验证清单｜ESP32-S3 ↔ RK3568/RK3566/RK3588 外设/寄存器速查表：Thread 安全与密钥轮换（ESP32-S3 ↔ RK3568/RK3566/RK3588 · R05-003）

> **适用型号/版本**：ESP32-S3 ↔ RK3568/RK3566/RK3588（代表：ESP32-S3 ↔ RK3568/RK3566/RK3588）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-cross-porting-peripheral-thread

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ RK3568/RK3566/RK3588
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Thread/Zigbee/802.15.4：Thread 安全与密钥轮换
- 能力口径A：ESP32-S3 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 能力口径B：RK3568/RK3566/RK3588 的 Thread/Zigbee/802.15.4 采用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本核对）。
- 表型/平台组：外设/寄存器（cross-platform / cross-porting）
- 核验日期：2026-12-16
- 本页编号：R05-003-cross-porting-peripheral-thread

## 12 个核心要点

1. **跨平台对照范围｜跨平台移植指南+测试清单：ESP32-S3 ↔ RK3568/RK3566/RK3588**：本页比较 ESP32-S3 与 RK3568/RK3566/RK3588 在「Thread 安全与密钥轮换」（Thread/Zigbee/802.15.4）上的真实差异，核验日期 2026-12-16，本篇编号 R05-003-cross-porting-peripheral-thread；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x 与 ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：ESP32-S3：无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动。（ESP32-S3 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；RK3568/RK3566/RK3588：若作为 Thread 边界路由器，运用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网。（RK3568/RK3566/RK3588 的 Thread/Zigbee/802.15.4 使用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本复核）。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否需电平转换/AT 网关/W5500/证书与协议栈移植；焦点 DMA_IN_CONF_REG 与 ot-ctl dataset commit active 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：ESP32-S3：GPIO19/GPIO20（USB D-/D+）；GPIO26–GPIO32（SPI Flash/PSRAM 占用）。RK3568/RK3566/RK3588：GPIO3_A0–GPIO3_D7（bank3）；GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有）。ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RK3568/RK3566/RK3588：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设定顺序对照**：ESP32-S3：UART_STATUS_REG；SPI_CMD_REG；SPI_USER_REG。RK3568/RK3566/RK3588：/var/lib/otbr/（按安装）；ip -6 route / ip -6 addr；avahi/mDNS（_meshcop._udp、_matter._tcp）。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与两侧 SDK 头文件比对复位值和保留位。
5. **API/命令与协议栈调用对照**：ESP32-S3：gpio_config()；gpio_set_level()；命令 `idf.py --version`。RK3568/RK3566/RK3588：ot-ctl dataset init new；ot-ctl dataset commit active；命令 `ot-ctl thread ifconfig up`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与测试方法**：主表 5 行按「Thread 安全与密钥轮换」维度并且列出 ESP32-S3 与 RK3568/RK3566/RK3588 的引脚/控制器/API/错误/命令事实，代码片段含 ESP32-S3 侧与 RK3568/RK3566/RK3588 侧两份最小示例，查验卡/快照/示例向量均带 R05-003-cross-porting-peripheral-thread 定位码；实板测试重点 DMA_IN_CONF_REG 与 ot-ctl dataset commit active 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 Thread/Zigbee/802.15.4 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：ESP32-S3 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-S3 具体频段与天线按 DS；RK3568/RK3566/RK3588 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 负责驱动/固件按板型匹配；BLE/蓝牙低功耗（BLE）：ESP32-S3 内置 2.4 GHz BLE 控制器（ESP32-S3；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；RK3568/RK3566/RK3588 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；以太网/LwIP（以太网）：ESP32-S3 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电；RK3568/RK3566/RK3588 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，运用 ip/ethtool 排查 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32-S3 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；RK3568/RK3566/RK3588 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；MQTT/HTTP/应用协议（MQTT）：ESP32-S3 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；RK3568/RK3566/RK3588 在 Linux 用户态运用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TLS/DTLS/安全连接（TLS）：ESP32-S3 运用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；RK3568/RK3566/RK3588 运用 OpenSSL 用户态库/命令行与系统 CA 信任库校测试书，curl/openssl s_client 测试 HTTPS/MQTT over TLS；服务端可设置 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32-S3 运用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；RK3568/RK3566/RK3588 运用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位异常。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：ESP32-S3：ESP-AT 外接模组（UART TX/RX/GND）；I2C OLED 状态屏（SDA/SCL，3.3V）。RK3568/RK3566/RK3588：USB 4G/5G 网卡（wwan0/qmi_wwan）；USB 802.15.4 协调器或 LoRa 网关（按需）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已测试模块。
9. **错误码/现象与定位方法对照**：ESP32-S3：模组未保存 NVM 导致重启后掉网；外接模组供电跌落（射频发射峰值电流）；串口事件解析丢行（未按 CRLF 缓冲）。RK3568/RK3566/RK3588：IPv6 前缀未下发（OTBR 未设置 NAT64/SLAAC/上游 RA）；节点无法入网（Master Key/Channel/PAN ID/Commissioner 不一致）；mDNS 看不到边界路由器（avahi 未运行/防火墙拦 UDP 5353）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 ESP32-S3 的 `idf.py set-target esp32s3` 与 RK3568/RK3566/RK3588 的 `ot-ctl netdata show` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：ESP32-S3：外接 802.15.4/Thread 模组经 UART 与主控连接，主控只实现 AT 状态机与重试；Thread 网络务必统一 PAN ID、Channel、Master Key 与边界路由器前缀，入网后保存网络参数并处理父节点切换。RK3568/RK3566/RK3588：Thread 网络 dataset（Channel、PAN ID、Master Key、Network Name）务必与节点一致，Matter 配网还需蓝牙辅助与 mDNS 可达；防火墙放行 mDNS/Thread 相关 UDP 与 IPv6 转发，多个边界路由器注意前缀与路由优先级。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 ESP32-S3 迁到 RK3568/RK3566/RK3588 的 5 步方法与复验**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设定顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 RK3568/RK3566/RK3588 上逐项复验关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-003-cross-porting-peripheral-thread；ESP32-S3 依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，RK3568/RK3566/RK3588 依据 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | ESP32-S3 做法/事实 | RK3568/RK3566/RK3588 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 无线/网络控制器实例 | ESP32-S3：UART_STATUS_REG | RK3568/RK3566/RK3588：/var/lib/otbr/（按安装） | ESP32-S3 与 RK3568/RK3566/RK3588 的差异：外接 802.15.4/Thread 模组经 UART 与主控连接，主控只实现 AT 状态机与重试；Thread 网络 dataset（Channel、PAN ID、Master Key、Network Name）必须与节点一致，Matter 配网还需蓝牙辅助与 mDNS 可达；对照两侧寄存器/接口/命令后再在 RK3568/RK3566/RK3588 侧跑最小验证（Thread 安全与密钥轮换）。 |
| 配置/状态寄存器/接口 | ESP32-S3：SPI_CMD_REG | RK3568/RK3566/RK3588：ip -6 route / ip -6 addr | ESP32-S3 与 RK3568/RK3566/RK3588 的差异：Thread 网络必须统一 PAN ID、Channel、Master Key 与边界路由器前缀，入网后保存网络参数并处理父节点切换；防火墙放行 mDNS/Thread 相关 UDP 与 IPv6 转发，多个边界路由器注意前缀与路由优先级；对照两侧寄存器/接口/命令后再在 RK3568/RK3566/RK3588 侧跑最小验证（Thread 安全与密钥轮换）。 |
| 中断/DMA/缓冲 | ESP32-S3：SPI_USER_REG | RK3568/RK3566/RK3588：avahi/mDNS（_meshcop._udp、_matter._tcp） | ESP32-S3 与 RK3568/RK3566/RK3588 的差异：模组需独立 3.3V 去耦与天线净空，禁止把外接模组能力写成片内射频；节点低功耗与抓包用 ot-ctl netdata show/空口 Sniffer；对照两侧寄存器/接口/命令后再在 RK3568/RK3566/RK3588 侧跑最小验证（Thread 安全与密钥轮换）。 |
| 时钟/复位/复用限制 | ESP32-S3：DMA_IN_CONF_REG | RK3568/RK3566/RK3588：dmesg ieee802154/驱动日志 | ESP32-S3 与 RK3568/RK3566/RK3588 的差异：外接 802.15.4/Thread 模组经 UART 与主控连接，主控只实现 AT 状态机与重试；Linux 主机做 Thread 边界路由器时需 USB 802.15.4 协调器（wpan0）、otbr-agent 与 Wi-Fi/以太网回程，先 ot-ctl state 看角色与 dataset，再查 IPv6 前缀/路由与 mDNS；对照两侧寄存器/接口/命令后再在 RK3568/RK3566/RK3588 侧跑最小验证（Thread 安全与密钥轮换）。 |
| 错误/校准/状态标志 | ESP32-S3：2.4 GHz 与 Wi-Fi 同频干扰导致重传 | RK3568/RK3566/RK3588：Matter 配网超时（设备未进入配网模式/蓝牙辅助失败） | ESP32-S3 与 RK3568/RK3566/RK3588 的差异：Thread 网络必须统一 PAN ID、Channel、Master Key 与边界路由器前缀，入网后保存网络参数并处理父节点切换；Thread 网络 dataset（Channel、PAN ID、Master Key、Network Name）必须与节点一致，Matter 配网还需蓝牙辅助与 mDNS 可达；对照两侧寄存器/接口/命令后再在 RK3568/RK3566/RK3588 侧跑最小验证（Thread 安全与密钥轮换）。 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3 · R05-003
// 主题: Thread 安全与密钥轮换
// 外接 802.15.4/Thread 模组（UART AT，主控不调用片内 802.15.4 驱动）
#include "driver/uart.h"
#include "string.h"
static void r05_thread_at(void) {
    const char *join_cmd = "AT+JOIN\r\n";
    uart_write_bytes(UART_NUM_1, join_cmd, strlen(join_cmd));
    // 解析 OK/ERROR 与状态事件；入网参数与边界路由器一致，按 UART_CONF0_REG 记录 NVM 配置
}
```

### RK3568/RK3566/RK3588 侧片段

```bash
# R05-003 · RK3568/RK3566/RK3588 · Thread/Zigbee/802.15.4 | 核验日期 2026-12-16
# 适用: RK3568/RK3566/RK3588 | SDK/OS: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
# 主题: Thread 安全与密钥轮换 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
ot-ctl thread ifconfig up
ot-ctl netdata show
dmesg | grep -i dwc3 | tail -5
sudo otbr-agent -I wpan0 -B wlan0 -v
sudo systemctl status otbr-agent --no-pager
dmesg | grep -i ieee802154 | tail -5
sudo tcpdump -i wpan0 -nn -c 20
echo 'verify R05-003 thread rockchip done'
```

## 使用与核验建议

围绕 ESP32-S3 ↔ RK3568/RK3566/RK3588 的「Thread 安全与密钥轮换」，先在实板或仿真中复验 RK3568/RK3566/RK3588：GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有），再对照 ESP32-S3：gpio_set_level() 与下方表格完成无线/网络链路复核。 本页为跨平台对照，涉及 ESP32-S3 与 RK3568/RK3566/RK3588；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步复验；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-003-cross-porting-peripheral-thread）。

## 易错点与边界条件

- ESP32-S3：模组未保存 NVM 导致重启后掉网（本篇 R05-003-cross-porting-peripheral-thread 观察项）。
- RK3568/RK3566/RK3588：otbr-agent 启动失败（wpan0 不存在/协调器固件不匹配/权限）（本篇 R05-003-cross-porting-peripheral-thread 观察项）。
- RK3568/RK3566/RK3588：ot-ctl: Failed to connect（otbr-agent 未运行/套接字路径错）（本表 R05-003-cross-porting-peripheral-thread 观察项）。
- 复现边界：R05-003 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本表 R05-003-cross-porting-peripheral-thread）
- 版本边界：R05-003-cross-porting-peripheral-thread 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-S3 与 RK3568/RK3566/RK3588；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-003-cross-porting-peripheral-thread 迁移前先核对「Thread 安全与密钥轮换」涉及的 Thread/Zigbee/802.15.4 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 RK3568/RK3566/RK3588：GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） 与 ESP32-S3：gpio_set_level()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（ESP32-S3 ↔ RK3568/RK3566/RK3588）：围绕「Thread 安全与密钥轮换」在 RK3568/RK3566/RK3588：GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） 上搭建最小测试，记录 `idf.py size-components` 的输出，并查验 `ESP32-S3：UART_CONF0_REG` 的读回值。
- 任务 B：以 ESP32-S3：gpio_set_level() 作交叉排查，对照 `ESP32-S3：UART_CONF1_REG` 与 `RK3568/RK3566/RK3588：GPIO2_A0–GPIO2_D7（bank2）` 排查电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「ESP32-S3：入网失败（PAN ID/Channel/Master Key 不匹配）」边界场景，按本表定位步骤排查并用 `idf.py set-target esp32s3` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-S3 ↔ RK3568/RK3566/RK3588｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：Thread/Zigbee/802.15.4（交叉八类）｜R05-003｜本表 R05-003-cross-porting-peripheral-thread｜核验人/日期：______。

```bash
# R05-003 复核命令单 | ESP32-S3 ↔ RK3568/RK3566/RK3588 | ESP32-S3 ↔ RK3568/RK3566/RK3588
# 主题: Thread 安全与密钥轮换 | 域: Thread/Zigbee/802.15.4 | 焦点: RK3568/RK3566/RK3588：GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有）
ip -6 route
ot-ctl state
ot-ctl thread ifconfig up
ot-ctl netdata show
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | RK3568/RK3566/RK3588：GPIO2_A0–GPIO2_D7（bank2）；RK3568/RK3566/RK3588：GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） | ESP32-S3：UART_STATUS_REG / ESP32-S3：GPIO19/GPIO20（USB D-/D+） 的复用、电平与天线净空核对 | R05-003-P442 |
| 寄存器/接口与配置值（示例） | ESP32-S3：SPI_CMD_REG / RK3568/RK3566/RK3588：otbr-agent 服务与 /etc/otbr/ | 示例位域/配置值 0x56；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R05-003-R684 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 51 ms；超时示例 1777 ms；速率档位示例 900 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T302 |
| 保护/恢复与错误项 | 错误示例：RK3568/RK3566/RK3588：otbr-agent 启动失败（wpan0 不存在/协调器固件不匹配/权限）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E292 |
| 复核命令与证据 | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | ESP32-S3 ↔ RK3568/RK3566/RK3588；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C623 |

- 本页核对顺序：RK3568/RK3566/RK3588：GPIO2_A0–GPIO2_D7（bank2） → ESP32-S3：SPI_CMD_REG → RK3568/RK3566/RK3588：otbr-agent 启动失败（wpan0 不存在/协调器固件不匹配/权限） → `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-cross-porting-peripheral-thread-7606；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ESP32-S3：GPIO19/GPIO20（USB D-/D+）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Thread/Zigbee/802.15.4） | RK3568/RK3566/RK3588：GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） | RK3568/RK3566/RK3588：otbr-agent 服务与 /etc/otbr/ | RK3568/RK3566/RK3588：ot-ctl dataset init new | ESP32-S3：模组 AT 无响应（TX/RX/波特率/共地错误） | `idf.py size-components` | R05-003-cross-porting-peripheral-thread-S1-6364 |
| 快照 2（Thread/Zigbee/802.15.4） | RK3568/RK3566/RK3588：板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） | RK3568/RK3566/RK3588：ot-ctl 控制套接字 | RK3568/RK3566/RK3588：ot-ctl dataset commit active | ESP32-S3：入网失败（PAN ID/Channel/Master Key 不匹配） | `idf.py --version` | R05-003-cross-porting-peripheral-thread-S2-1167 |
| 快照 3（Thread/Zigbee/802.15.4） | ESP32-S3：GPIO0（strapping/BOOT） | RK3568/RK3566/RK3588：/var/lib/otbr/（按安装） | ESP32-S3：uart_config() | ESP32-S3：AT 返回 ERROR（命令集不匹配或参数越界） | `idf.py set-target esp32s3` | R05-003-cross-porting-peripheral-thread-S3-0222 |
| 快照 4（Thread/Zigbee/802.15.4） | ESP32-S3：GPIO3（strapping，JTAG 选择） | RK3568/RK3566/RK3588：ip -6 route / ip -6 addr | ESP32-S3：uart_write_bytes() | ESP32-S3：模组未保存 NVM 导致重启后掉网 | `ip -br addr` | R05-003-cross-porting-peripheral-thread-S4-9564 |
| 快照 5（Thread/Zigbee/802.15.4） | ESP32-S3：GPIO45/GPIO46（strapping，供电/启动） | ESP32-S3：UART_CONF0_REG | ESP32-S3：uart_read_bytes() | RK3568/RK3566/RK3588：otbr-agent 启动失败（wpan0 不存在/协调器固件不匹配/权限） | `ip -6 route` | R05-003-cross-porting-peripheral-thread-S5-4964 |
| 快照 6（Thread/Zigbee/802.15.4） | ESP32-S3：GPIO19/GPIO20（USB D-/D+） | ESP32-S3：UART_CONF1_REG | ESP32-S3：gpio_config() | RK3568/RK3566/RK3588：ot-ctl: Failed to connect（otbr-agent 未运行/套接字路径错） | `ot-ctl state` | R05-003-cross-porting-peripheral-thread-S6-6057 |
| 快照 7（Thread/Zigbee/802.15.4） | ESP32-S3：GPIO26–GPIO32（SPI Flash/PSRAM 占用） | ESP32-S3：UART_CLKDIV_REG | ESP32-S3：gpio_set_level() | RK3568/RK3566/RK3588：Thread 网络未 form/attach（dataset 未提交或 Channel/PAN ID 不匹配） | `ot-ctl thread ifconfig up` | R05-003-cross-porting-peripheral-thread-S7-0323 |
| 快照 8（Thread/Zigbee/802.15.4） | ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用） | ESP32-S3：UART_STATUS_REG | RK3568/RK3566/RK3588：ot-ctl state | RK3568/RK3566/RK3588：IPv6 前缀未下发（OTBR 未配置 NAT64/SLAAC/上游 RA） | `ot-ctl netdata show` | R05-003-cross-porting-peripheral-thread-S8-4514 |
| 快照 9（Thread/Zigbee/802.15.4） | RK3568/RK3566/RK3588：GPIO0_A0–GPIO0_D7（bank0） | ESP32-S3：SPI_CMD_REG | RK3568/RK3566/RK3588：ot-ctl thread ifconfig up | ESP32-S3：模组 AT 无响应（TX/RX/波特率/共地错误） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-003-cross-porting-peripheral-thread-S9-6918 |
| 快照 10（Thread/Zigbee/802.15.4） | RK3568/RK3566/RK3588：GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | RK3568/RK3566/RK3588：/sys/class/net/wpan0 | RK3568/RK3566/RK3588：ot-ctl netdata show | ESP32-S3：入网失败（PAN ID/Channel/Master Key 不匹配） | `idf.py -p /dev/ttyACM0 monitor` | R05-003-cross-porting-peripheral-thread-S10-4934 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH=22 PAN=0xCB5C ROLE=child SED=4 POLL=798ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V056 |
| V2 | `CH=26 PAN=0xBB14 ROLE=child SED=3 POLL=108ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V569 |
| V3 | `CH=21 PAN=0xEEA6 ROLE=child SED=1 POLL=838ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V031 |
| V4 | `CH=15 PAN=0x569E ROLE=child SED=3 POLL=939ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V378 |
| V5 | `CH=17 PAN=0x3A0B ROLE=child SED=4 POLL=304ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V887 |
| V6 | `CH=14 PAN=0xA6AF ROLE=child SED=1 POLL=228ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V808 |
| V7 | `CH=15 PAN=0xCAF9 ROLE=child SED=1 POLL=437ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V364 |
| V8 | `CH=11 PAN=0x2942 ROLE=child SED=2 POLL=894ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V007 |
| V9 | `CH=16 PAN=0x23C7 ROLE=child SED=3 POLL=723ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V674 |
| V10 | `CH=13 PAN=0x72B0 ROLE=child SED=4 POLL=759ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-003-V346 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档

- 口径说明（R05-003-cross-porting-peripheral-thread）：适用 ESP32-S3 ↔ RK3568/RK3566/RK3588，主题「Thread 安全与密钥轮换」，域 Thread/Zigbee/802.15.4 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-004（同系列同表型）](./r05-cross-porting-periph-004.md)
- [上一轮同类速查表 R04](./r04-cross-porting-periph-003.md)
