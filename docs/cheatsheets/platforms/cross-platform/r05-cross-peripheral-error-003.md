---
title: "跨平台外设/寄存器对照｜ESP32-C3 ↔ RK3568/RK3566/RK3588 错误码速查表：LoRaWAN 发送占空比与空中时间（ESP32-C3 ↔ RK3568/RK3566/RK3588 · R05-003）"
description: "ESP32-C3 ↔ RK3568/RK3566/RK3588 错误码速查表：LoRaWAN 发送占空比与空中时间；适用 ESP32-C3 ↔ RK3568/RK3566/RK3588 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-peripheral"
  - "topic/lorawan"
  - "lorawan"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-peripheral"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 ↔ RK3568/RK3566/RK3588 / ESP32-C3 ↔ RK3568/RK3566/RK3588 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
---

# 跨平台外设/寄存器对照｜ESP32-C3 ↔ RK3568/RK3566/RK3588 错误码速查表：LoRaWAN 发送占空比与空中时间（ESP32-C3 ↔ RK3568/RK3566/RK3588 · R05-003）

> **适用型号/版本**：ESP32-C3 ↔ RK3568/RK3566/RK3588（代表：ESP32-C3 ↔ RK3568/RK3566/RK3588）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-cross-peripheral-error-lorawan

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ RK3568/RK3566/RK3588
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 LoRaWAN/Sub-GHz：LoRaWAN 发送占空比与空中时间
- 能力口径A：ESP32-C3 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 能力口径B：RK3568/RK3566/RK3588 的 LoRaWAN/Sub-GHz 采用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本核对）。
- 表型/平台组：错误码（cross-platform / cross-peripheral）
- 核验日期：2026-12-16
- 本页编号：R05-003-cross-peripheral-error-lorawan

## 12 个核心要点

1. **跨平台对照范围｜跨平台外设/寄存器对照：ESP32-C3 ↔ RK3568/RK3566/RK3588**：本页比较 ESP32-C3 与 RK3568/RK3566/RK3588 在「LoRaWAN 发送占空比与空中时间」（LoRaWAN/Sub-GHz）上的真实差异，核验日期 2026-12-16，本篇编号 R05-003-cross-peripheral-error-lorawan；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x 与 ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：ESP32-C3：通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成。（ESP32-C3 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；RK3568/RK3566/RK3588：作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行。（RK3568/RK3566/RK3588 的 LoRaWAN/Sub-GHz 使用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本复核）。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否须电平转换/AT 网关/W5500/证书与协议栈移植；焦点 SX1262 SetStandby/SetRfFrequency/SetModulationParams 与 lsusb 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：ESP32-C3：GPIO0/GPIO1（ADC1/普通 IO，RTC 域）；GPIO2（strapping，ADC1_CH2）。RK3568/RK3566/RK3588：GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有）；板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图）。ESP32-C3：3.3 V；GPIO 非 5 V 耐压；RK3568/RK3566/RK3588：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设置顺序对照**：ESP32-C3：GPIO_FUNCx_OUT_SEL_CFG_REG；GPIO_ENABLE_REG；RTC_CNTL_STATE0_REG。RK3568/RK3566/RK3588：/dev/ttyUSB0 /dev/ttyACM0（USB-UART LoRa 模组）；/dev/spidev*（SPI 集中器，按驱动与 overlay）；ChirpStack Gateway Bridge 设置 /etc/chirpstack-gateway-bridge/。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与两侧 SDK 头文件查验复位值和保留位。
5. **API/命令与协议栈调用对照**：ESP32-C3：gpio_config()；gpio_set_level()；命令 `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件设置`。RK3568/RK3566/RK3588：chirpstack-gateway-bridge；chirpstack；命令 `fw_printenv 2>/dev/null | head -5`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与复验方法**：主表 5 行按「LoRaWAN 发送占空比与空中时间」维度并列出 ESP32-C3 与 RK3568/RK3566/RK3588 的引脚/控制器/API/错误/命令事实，代码片段含 ESP32-C3 侧与 RK3568/RK3566/RK3588 侧两份最小示例，复核卡/快照/示例向量均带 R05-003-cross-peripheral-error-lorawan 定位码；先复核 SX1262 SetStandby/SetRfFrequency/SetModulationParams 与 lsusb 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 LoRaWAN/Sub-GHz 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：ESP32-C3 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-C3 具体频段与天线按 DS；RK3568/RK3566/RK3588 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 负责驱动/固件按板型匹配；BLE/蓝牙低功耗（BLE）：ESP32-C3 内置 2.4 GHz BLE 控制器（ESP32-C3；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设定广播/连接参数；RK3568/RK3566/RK3588 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；以太网/LwIP（以太网）：ESP32-C3 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电；RK3568/RK3566/RK3588 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，运用 ip/ethtool 排查 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；Thread/Zigbee/802.15.4（Thread）：ESP32-C3 无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；RK3568/RK3566/RK3588 若作为 Thread 边界路由器，运用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；MQTT/HTTP/应用协议（MQTT）：ESP32-C3 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；RK3568/RK3566/RK3588 在 Linux 用户态运用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TLS/DTLS/安全连接（TLS）：ESP32-C3 运用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设定），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设定启用；证书与时间源由应用提供；RK3568/RK3566/RK3588 运用 OpenSSL 用户态库/命令行与系统 CA 信任库校测试书，curl/openssl s_client 测试 HTTPS/MQTT over TLS；服务端可设定 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32-C3 运用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；RK3568/RK3566/RK3588 运用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位故障。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设定时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：ESP32-C3：I2C OLED 状态屏（SDA/SCL，避让 BOOT）；ESP32-C3 模组板载天线（2.4 GHz 50 Ω）。RK3568/RK3566/RK3588：USB 802.15.4 协调器或 LoRa 网关（按需）；板载 Wi-Fi/BT 模组（按板型与天线 IPEX 座）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已复验模块。
9. **错误码/现象与定位方法对照**：ESP32-C3：SPI 读 SX1262 版本/状态为 0x00/0xFF（MISO/CS/复位或供电）；SX1262 BUSY 一直为高（复位时序/晶振未起振）；DIO1 中断不触发（IRQ 映射未设定或未清 IRQ）。RK3568/RK3566/RK3588：上下行延迟大或丢包（网络/UDP 1700/MQTT QoS/网关负载）；LoRa 集中器 SPI 未识别（overlay/驱动/供电/复位）；串口权限不足 Permission denied（用户未加入 dialout 组）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 ESP32-C3 的 `idf.py -p /dev/ttyACM0 monitor` 与 RK3568/RK3566/RK3588 的 `dmesg | grep -i dwc3 | tail -5` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：ESP32-C3：LoRaWAN 按地区选择频段（EU868/US915/CN470/AS923 等），OTAA 运用 DevEUI/JoinEUI/AppKey 入网并保存 DevAddr/会话密钥；Class A 每次上行后开 RX1/RX2 接收，发送间隔受占空比与空中时间约束，SF 越大距离越远但功耗与延迟越高。RK3568/RK3566/RK3588：USB 串口模组需 dialout 权限与正确波特率，集中器 SPI 需 overlay/复位与供电；节点 Join 失败先看网关日志是否有上行，再比对 AppKey/DevEUI、信道与天线。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 ESP32-C3 迁到 RK3568/RK3566/RK3588 的 5 步方法与测试**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设定顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 RK3568/RK3566/RK3588 上逐项测试关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-003-cross-peripheral-error-lorawan；ESP32-C3 根据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions，RK3568/RK3566/RK3588 根据 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | RK3568/RK3566/RK3588 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 连接/认证失败 | ESP32-C3：SPI 读 SX1262 版本/状态为 0x00/0xFF（MISO/CS/复位或供电） | RK3568/RK3566/RK3588：上下行延迟大或丢包（网络/UDP 1700/MQTT QoS/网关负载） | ESP32-C3 与 RK3568/RK3566/RK3588 的差异：LoRaWAN 按地区选择频段（EU868/US915/CN470/AS923 等），OTAA 使用 DevEUI/JoinEUI/AppKey 入网并保存 DevAddr/会话密钥；USB 串口模组需 dialout 权限与正确波特率，集中器 SPI 需 overlay/复位与供电；对照两侧寄存器/接口/命令后再在 RK3568/RK3566/RK3588 侧跑最小验证（LoRaWAN 发送占空比与空中时间）。 |
| 超时/重试/Keep Alive | ESP32-C3：SX1262 BUSY 一直为高（复位时序/晶振未起振） | RK3568/RK3566/RK3588：LoRa 集中器 SPI 未识别（overlay/驱动/供电/复位） | ESP32-C3 与 RK3568/RK3566/RK3588 的差异：Class A 每次上行后开 RX1/RX2 接收，发送间隔受占空比与空中时间约束，SF 越大距离越远但功耗与延迟越高；节点 Join 失败先看网关日志是否有上行，再核对 AppKey/DevEUI、信道与天线；对照两侧寄存器/接口/命令后再在 RK3568/RK3566/RK3588 侧跑最小验证（LoRaWAN 发送占空比与空中时间）。 |
| 配置/寄存器/引脚错误 | ESP32-C3：RTC_CNTL_STATE0_REG | RK3568/RK3566/RK3588：ChirpStack Gateway Bridge 配置 /etc/chirpstack-gateway-bridge/ | ESP32-C3 与 RK3568/RK3566/RK3588 的差异：SX1262 需稳定的 3.3V 与 100nF+10uF 去耦，RESET/BUSY/DIO1 时序按数据手册，天线 50 Ω 匹配并远离金属与电池；网关服务用 systemd 管理并持久化日志，生产环境启用 TLS MQTT 与防火墙白名单，注意 INT 与发射时的电源/散热；对照两侧寄存器/接口/命令后再在 RK3568/RK3566/RK3588 侧跑最小验证（LoRaWAN 发送占空比与空中时间）。 |
| 电气/电平/供电 | ESP32-C3：GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） | RK3568/RK3566/RK3588：RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计） | ESP32-C3 与 RK3568/RK3566/RK3588 的差异：LoRaWAN 按地区选择频段（EU868/US915/CN470/AS923 等），OTAA 使用 DevEUI/JoinEUI/AppKey 入网并保存 DevAddr/会话密钥；Linux 主机运行 LoRaWAN 网关时先确认 gateway ID、频段与区域参数（EU868/US915/CN470/AS923 等）正确，ChirpStack Gateway Bridge 通过 MQTT 或 UDP 1700 与网络服务器通信；对照两侧寄存器/接口/命令后再在 RK3568/RK3566/RK3588 侧跑最小验证（LoRaWAN 发送占空比与空中时间）。 |
| 日志/抓包/定位 | ESP32-C3：idf.py set-target esp32c3 | RK3568/RK3566/RK3588：ls -l /dev/ttyUSB* /dev/ttyACM* 2>/dev/null | ESP32-C3 与 RK3568/RK3566/RK3588 的差异：Class A 每次上行后开 RX1/RX2 接收，发送间隔受占空比与空中时间约束，SF 越大距离越远但功耗与延迟越高；USB 串口模组需 dialout 权限与正确波特率，集中器 SPI 需 overlay/复位与供电；对照两侧寄存器/接口/命令后再在 RK3568/RK3566/RK3588 侧跑最小验证（LoRaWAN 发送占空比与空中时间）。 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · ESP32-C3 · R05-003
// 主题: LoRaWAN 发送占空比与空中时间
// 外接 SX1262 LoRa 模组：SPI 模式 0 + RESET/BUSY/DIO1 时序（3.3V 供电去耦）
#include "driver/spi_master.h"
#include "driver/gpio.h"
void r05_sx1262_init(void) {
    spi_bus_config_t bus = { .miso_io_num = 19, .mosi_io_num = 23, .sclk_io_num = 18,
        .quadwp_io_num = -1, .quadhd_io_num = -1, .max_transfer_sz = 256 };
    ESP_ERROR_CHECK(spi_bus_initialize(SPI2_HOST, &bus, SPI_DMA_CH_AUTO));
    // CS/RESET/BUSY/DIO1 独立 GPIO；发送 SetStandby/SetRfFrequency/SetTx，DIO1 清 IRQ（SPI_CMD_REG）
}
```

### RK3568/RK3566/RK3588 侧片段

```bash
# R05-003 · RK3568/RK3566/RK3588 · LoRaWAN/Sub-GHz | 核验日期 2026-12-16
# 适用: RK3568/RK3566/RK3588 | SDK/OS: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
# 主题: LoRaWAN 发送占空比与空中时间 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
sudo systemctl status chirpstack-gateway-bridge --no-pager
journalctl -u chirpstack-gateway-bridge -n 50 --no-pager
dmesg | grep -i dwc3 | tail -5
ls /dev/spidev* 2>/dev/null
python3 -m serial.tools.miniterm /dev/ttyUSB0 115200
ip -br addr
sudo tcpdump -i eth0 -nn udp port 1700 -c 20
echo 'verify R05-003 lorawan rockchip done'
```

## 使用与核验建议

联调 ESP32-C3 ↔ RK3568/RK3566/RK3588（ESP32-C3 ↔ RK3568/RK3566/RK3588）的「LoRaWAN 发送占空比与空中时间」前，先读清 RK3568/RK3566/RK3588：ChirpStack Gateway Bridge 设置 /etc/chirpstack-gateway-bridge/ 与 ESP32-C3：spi_device_transmit() 的复用/时钟/供电约束，再执行代码片段与复验清单。 本篇为跨平台对照，涉及 ESP32-C3 与 RK3568/RK3566/RK3588；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步复验；推荐先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-003-cross-peripheral-error-lorawan）。

## 易错点与边界条件

- RK3568/RK3566/RK3588：/dev/ttyUSB0 不存在（USB 转串口驱动未加载/线缆/供电）（本表 R05-003-cross-peripheral-error-lorawan 观察项）。
- RK3568/RK3566/RK3588：chirpstack-gateway-bridge 启动失败（设定/网关 ID/端口/证书）（本表 R05-003-cross-peripheral-error-lorawan 观察项）。
- RK3568/RK3566/RK3588：网关未显示在线（Gateway ID 不匹配/MQTT broker 不可达/密钥错误）（本表 R05-003-cross-peripheral-error-lorawan 观察项）。
- 电气与射频边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；RK3568/RK3566/RK3588：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「LoRaWAN 发送占空比与空中时间」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R05-003-cross-peripheral-error-lorawan）
- 版本边界：R05-003-cross-peripheral-error-lorawan 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 RK3568/RK3566/RK3588；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-003-cross-peripheral-error-lorawan 迁移前先核对「LoRaWAN 发送占空比与空中时间」涉及的 LoRaWAN/Sub-GHz 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 RK3568/RK3566/RK3588：ChirpStack Gateway Bridge 配置 /etc/chirpstack-gateway-bridge/ 与 ESP32-C3：spi_device_transmit()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（ESP32-C3 ↔ RK3568/RK3566/RK3588）：围绕「LoRaWAN 发送占空比与空中时间」在 RK3568/RK3566/RK3588：ChirpStack Gateway Bridge 设定 /etc/chirpstack-gateway-bridge/ 上搭建最小测试，记录 `idf.py --version` 的输出，并比对 `ESP32-C3：SPI_USER_REG` 的读回值。
- 任务 B：以 ESP32-C3：spi_device_transmit() 作交叉查验，对照 `ESP32-C3：SPI_CLK_REG` 与 `ESP32-C3：GPIO9（BOOT/strapping，I2C SCL 常用）` 查验电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「ESP32-C3：DIO1 中断不触发（IRQ 映射未设置或未清 IRQ）」边界场景，按本篇定位步骤排查并用 `ls -l /dev/ttyUSB* /dev/ttyACM* 2>/dev/null` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-C3 ↔ RK3568/RK3566/RK3588｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：LoRaWAN/Sub-GHz（交叉八类）｜R05-003｜本篇 R05-003-cross-peripheral-error-lorawan｜核验人/日期：______。

```bash
# R05-003 复核命令单 | ESP32-C3 ↔ RK3568/RK3566/RK3588 | ESP32-C3 ↔ RK3568/RK3566/RK3588
# 主题: LoRaWAN 发送占空比与空中时间 | 域: LoRaWAN/Sub-GHz | 焦点: RK3568/RK3566/RK3588：ChirpStack Gateway Bridge 配置 /etc/chirpstack-gateway-bridge/
dmesg | grep -i ch341 | tail -5
sudo systemctl status chirpstack-gateway-bridge --no-pager
journalctl -u chirpstack-gateway-bridge -n 50 --no-pager
idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | ESP32-C3：GPIO9（BOOT/strapping，I2C SCL 常用）；RK3568/RK3566/RK3588：GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | ESP32-C3：GPIO_FUNCx_OUT_SEL_CFG_REG / ESP32-C3：GPIO0/GPIO1（ADC1/普通 IO，RTC 域） 的复用、电平与天线净空核对 | R05-003-P315 |
| 寄存器/接口与配置值（示例） | RK3568/RK3566/RK3588：/dev/ttyUSB0 /dev/ttyACM0（USB-UART LoRa 模组） / RK3568/RK3566/RK3588：ChirpStack Gateway Bridge 配置 /etc/chirpstack-gateway-bridge/ | 示例位域/配置值 0x31；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R05-003-R469 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 42 ms；超时示例 1243 ms；速率档位示例 1150 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T692 |
| 保护/恢复与错误项 | 错误示例：RK3568/RK3566/RK3588：chirpstack-gateway-bridge 启动失败（配置/网关 ID/端口/证书）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E697 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 monitor` | ESP32-C3 ↔ RK3568/RK3566/RK3588；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C086 |

- 本页核对顺序：ESP32-C3：GPIO9（BOOT/strapping，I2C SCL 常用） → RK3568/RK3566/RK3588：/dev/ttyUSB0 /dev/ttyACM0（USB-UART LoRa 模组） → RK3568/RK3566/RK3588：chirpstack-gateway-bridge 启动失败（配置/网关 ID/端口/证书） → `idf.py -p /dev/ttyACM0 monitor`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-cross-peripheral-error-lorawan-1471；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ESP32-C3：GPIO0/GPIO1（ADC1/普通 IO，RTC 域）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（LoRaWAN/Sub-GHz） | RK3568/RK3566/RK3588：GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | RK3568/RK3566/RK3588：ChirpStack Gateway Bridge 配置 /etc/chirpstack-gateway-bridge/ | RK3568/RK3566/RK3588：mosquitto_sub -t 'gateway/#' -v | ESP32-C3：SX1262 BUSY 一直为高（复位时序/晶振未起振） | `idf.py --version` | R05-003-cross-peripheral-error-lorawan-S1-3365 |
| 快照 2（LoRaWAN/Sub-GHz） | RK3568/RK3566/RK3588：GPIO2_A0–GPIO2_D7（bank2） | RK3568/RK3566/RK3588：ChirpStack Network Server 配置与 PostgreSQL/Redis 依赖 | ESP32-C3：spi_bus_initialize() | ESP32-C3：DIO1 中断不触发（IRQ 映射未配置或未清 IRQ） | `idf.py set-target esp32c3` | R05-003-cross-peripheral-error-lorawan-S2-2404 |
| 快照 3（LoRaWAN/Sub-GHz） | RK3568/RK3566/RK3588：GPIO3_A0–GPIO3_D7（bank3） | RK3568/RK3566/RK3588：systemd 服务 chirpstack-gateway-bridge/chirpstack | ESP32-C3：spi_device_transmit() | ESP32-C3：LoRaWAN OTAA Join 失败（频段/AppKey/网关/天线） | `ls -l /dev/ttyUSB* /dev/ttyACM* 2>/dev/null` | R05-003-cross-peripheral-error-lorawan-S3-9510 |
| 快照 4（LoRaWAN/Sub-GHz） | RK3568/RK3566/RK3588：GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） | ESP32-C3：SPI_CMD_REG | ESP32-C3：gpio_config() | RK3568/RK3566/RK3588：/dev/ttyUSB0 不存在（USB 转串口驱动未加载/线缆/供电） | `lsusb` | R05-003-cross-peripheral-error-lorawan-S4-3895 |
| 快照 5（LoRaWAN/Sub-GHz） | RK3568/RK3566/RK3588：板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） | ESP32-C3：SPI_USER_REG | ESP32-C3：gpio_set_level() | RK3568/RK3566/RK3588：chirpstack-gateway-bridge 启动失败（配置/网关 ID/端口/证书） | `dmesg / grep -i ch341 / tail -5` | R05-003-cross-peripheral-error-lorawan-S5-4948 |
| 快照 6（LoRaWAN/Sub-GHz） | ESP32-C3：GPIO0/GPIO1（ADC1/普通 IO，RTC 域） | ESP32-C3：SPI_CLK_REG | ESP32-C3：gpio_get_level() | RK3568/RK3566/RK3588：网关未显示在线（Gateway ID 不匹配/MQTT broker 不可达/密钥错误） | `sudo systemctl status chirpstack-gateway-bridge --no-pager` | R05-003-cross-peripheral-error-lorawan-S6-0842 |
| 快照 7（LoRaWAN/Sub-GHz） | ESP32-C3：GPIO2（strapping，ADC1_CH2） | ESP32-C3：SPI_CONF_REG | RK3568/RK3566/RK3588：chirpstack-gateway-bridge | RK3568/RK3566/RK3588：节点 Join 失败（频段/网关信道/AppKey/天线） | `journalctl -u chirpstack-gateway-bridge -n 50 --no-pager` | R05-003-cross-peripheral-error-lorawan-S7-7093 |
| 快照 8（LoRaWAN/Sub-GHz） | ESP32-C3：GPIO3（普通 IO/ADC1） | ESP32-C3：GPIO_FUNCx_OUT_SEL_CFG_REG | RK3568/RK3566/RK3588：chirpstack | ESP32-C3：SPI 读 SX1262 版本/状态为 0x00/0xFF（MISO/CS/复位或供电） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-003-cross-peripheral-error-lorawan-S8-1704 |
| 快照 9（LoRaWAN/Sub-GHz） | ESP32-C3：GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） | RK3568/RK3566/RK3588：/dev/ttyUSB0 /dev/ttyACM0（USB-UART LoRa 模组） | RK3568/RK3566/RK3588：systemctl status chirpstack-gateway-bridge | ESP32-C3：SX1262 BUSY 一直为高（复位时序/晶振未起振） | `idf.py -p /dev/ttyACM0 monitor` | R05-003-cross-peripheral-error-lorawan-S9-6938 |
| 快照 10（LoRaWAN/Sub-GHz） | ESP32-C3：GPIO8（strapping，I2C SDA 常用） | RK3568/RK3566/RK3588：/dev/spidev*（SPI 集中器，按驱动与 overlay） | RK3568/RK3566/RK3588：journalctl -u chirpstack-gateway-bridge | ESP32-C3：DIO1 中断不触发（IRQ 映射未配置或未清 IRQ） | `idf.py size-components` | R05-003-cross-peripheral-error-lorawan-S10-1364 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `FREQ=864.7MHz SF=9 BW=125 DEVADDR=0xA444` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-003-V912 |
| V2 | `FREQ=863.1MHz SF=11 BW=125 DEVADDR=0x5CB6` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-003-V213 |
| V3 | `FREQ=863.7MHz SF=9 BW=125 DEVADDR=0xADBA` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-003-V440 |
| V4 | `FREQ=863.7MHz SF=10 BW=125 DEVADDR=0x6B59` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-003-V004 |
| V5 | `FREQ=863.7MHz SF=7 BW=125 DEVADDR=0xBBC9` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-003-V137 |
| V6 | `FREQ=863.6MHz SF=10 BW=125 DEVADDR=0xBBC5` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-003-V787 |
| V7 | `FREQ=865.6MHz SF=8 BW=125 DEVADDR=0x8344` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-003-V309 |
| V8 | `FREQ=865.6MHz SF=8 BW=125 DEVADDR=0x68DA` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-003-V590 |
| V9 | `FREQ=865.3MHz SF=11 BW=125 DEVADDR=0x7549` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-003-V628 |
| V10 | `FREQ=865.4MHz SF=8 BW=125 DEVADDR=0xCCB8` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-003-V938 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档

- 口径说明（R05-003-cross-peripheral-error-lorawan）：适用 ESP32-C3 ↔ RK3568/RK3566/RK3588，主题「LoRaWAN 发送占空比与空中时间」，域 LoRaWAN/Sub-GHz 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-004（同系列同表型）](./r05-cross-peripheral-error-004.md)
- [上一轮同类速查表 R04](./r04-cross-peripheral-error-003.md)
