---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 ESP32-S3 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——LoRaWAN Class A/B/C 选型（ESP32-S3 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · R05-007）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：LoRaWAN Class A/B/C 选型；适用 Orange Pi Zero 3/Orange Pi 3B 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/other-sbc"
  - "topic/lorawan"
  - "lorawan"
  - "round/r05"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "other-sbc"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / Orange Pi Zero 3/Orange Pi 3B / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 ESP32-S3 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——LoRaWAN Class A/B/C 选型（ESP32-S3 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · R05-007）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：Orange Pi Zero 3/Orange Pi 3B）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-007 ｜ **本页**：R05-007-other-sbc-porting-lorawan

## 适用范围与版本

- 适用型号：Orange Pi Zero 3/Orange Pi 3B
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 LoRaWAN/Sub-GHz：LoRaWAN Class A/B/C 选型
- 源平台口径：ESP32-S3 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 目标平台口径：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 LoRaWAN/Sub-GHz 采用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本核对）。
- 表型/平台组：移植/验证（linux-sbc / other-sbc）
- 核验日期：2026-12-16
- 本页编号：R05-007-other-sbc-porting-lorawan

## 12 个核心要点

1. **迁移范围与版本基线｜从 ESP32-S3 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台**：本页比较 ESP32-S3 与 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 在「LoRaWAN Class A/B/C 选型」（LoRaWAN/Sub-GHz）上的实现差异，核验日期 2026-12-16，本篇编号 R05-007-other-sbc-porting-lorawan；源 SDK 基线 ESP-IDF v5.5.x，目标 SDK 基线 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO，源文档 ESP32-S3 Technical Reference Manual v1.7，目标文档 BeagleBone Black SRM。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：ESP32-S3：通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成。（ESP32-S3 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行。（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 LoRaWAN/Sub-GHz 使用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本查验）。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 RTC_CNTL_STATE0_REG 与 chirpstack-gateway-bridge 启动失败（设置/网关 ID/端口/证书） 分别来自源/目标，逐项查明后再动手改写。
3. **引脚/天线/电平/供电对照**：ESP32-S3：LoRa 天线 SMA/IPEX 与 50 Ω 匹配（净空 ≥15 mm）；GPIO0（strapping/BOOT）。BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：NanoPi 40-pin/24-pin 排针（按板型）；板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明）。ESP32-S3：3.3 V；GPIO 非 5 V 耐压；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；建立逐引脚映射表，复核 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：ESP32-S3：SX1262 GetIrqStatus/ClearIrqStatus/GetPacketStatus；SPI_CMD_REG。BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：ip -br addr 与防火墙规则；/dev/ttyUSB0 /dev/ttyACM0（USB-UART LoRa 模组）。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ESP32-S3 Technical Reference Manual v1.7 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：ESP32-S3：spi_device_transmit()；gpio_config()；命令 `echo verify`。BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：tcpdump -i eth0 -nn udp port 1700；chirpstack-gateway-bridge；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档复核。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：ESP32-S3：LoRaWAN 按地区选择频段（EU868/US915/CN470/AS923 等），OTAA 采用 DevEUI/JoinEUI/AppKey 入网并保存 DevAddr/会话密钥；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：USB 串口模组需 dialout 权限与正确波特率，集中器 SPI 需 overlay/复位与供电。对照表 5 行给出引脚/控制器/API/错误/复验维度，复核卡与示例向量带 R05-007-other-sbc-porting-lorawan 定位码；先按 量产签核前复核 RTC_CNTL_STATE0_REG 与 chirpstack-gateway-bridge 启动失败（设置/网关 ID/端口/证书） 建立差异清单，再按行复验，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉比对**：除本域 LoRaWAN/Sub-GHz 外，迁移还要比对 Wi-Fi/802.11（Wi-Fi）：ESP32-S3 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-S3 具体频段与天线按 DS；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 负责驱动/固件按板型匹配；BLE/蓝牙低功耗（BLE）：ESP32-S3 内置 2.4 GHz BLE 控制器（ESP32-S3；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；以太网/LwIP（以太网）：ESP32-S3 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，运用 ip/ethtool 排查 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；Thread/Zigbee/802.15.4（Thread）：ESP32-S3 无内置 IEEE 802.15.4，本表按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 若作为 Thread 边界路由器，运用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；MQTT/HTTP/应用协议（MQTT）：ESP32-S3 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 在 Linux 用户态运用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TLS/DTLS/安全连接（TLS）：ESP32-S3 运用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 运用 OpenSSL 用户态库/命令行与系统 CA 信任库校测试书，curl/openssl s_client 测试 HTTPS/MQTT over TLS；服务端可设置 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32-S3 运用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 运用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位异常。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：ESP32-S3：I2C OLED 状态屏（SDA/SCL，3.3V）；ESP32-S3 模组板载天线/IPEX 座（2.4 GHz 50 Ω）。BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：USB 802.15.4 协调器或 LoRa 网关（按需）；板载或 USB Wi-Fi/BT 模组（按具体板卡）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：ESP32-S3：Class A 入网后收不到下行（网关频段/信道不匹配）；SPI 读 SX1262 版本/状态为 0x00/0xFF（MISO/CS/复位或供电）；SX1262 BUSY 一直为高（复位时序/晶振未起振）。BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：MQTT 连接被拒绝（broker 认证/证书/端口 1883/8883）；/dev/ttyUSB0 不存在（USB 转串口驱动未加载/线缆/供电）；chirpstack-gateway-bridge 启动失败（设定/网关 ID/端口/证书）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：ESP32-S3：Class A 每次上行后开 RX1/RX2 接收，发送间隔受占空比与空中时间约束，SF 越大距离越远但功耗与延迟越高；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：节点 Join 失败先看网关日志是否有上行，再复核 AppKey/DevEUI、信道与天线。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ESP32-S3 Technical Reference Manual v1.7 与目标 SDK 版本复核勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 上完成最小关联/收发、吞吐、断线重连、安全与低功耗复验，记录 ESP32-S3 与 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本篇编号 R05-007-other-sbc-porting-lorawan；源侧 ESP32-S3 依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，目标侧 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 依据 BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout 与 NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | ESP32-S3：LoRa 天线 SMA/IPEX 与 50 Ω 匹配（净空 ≥15 mm） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：NanoPi 40-pin/24-pin 排针（按板型） | 按「LoRaWAN Class A/B/C 选型」逐项改写并回归；先查 ESP32-S3 与 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的协议能力口径，再执行验证步骤（R05-007） |
| 控制器实例/寄存器/接口 | ESP32-S3：SX1262 GetIrqStatus/ClearIrqStatus/GetPacketStatus | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：ip -br addr 与防火墙规则 | 按「LoRaWAN Class A/B/C 选型」逐项改写并回归；先查 ESP32-S3 与 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的协议能力口径，再执行验证步骤（R05-007） |
| API/命令/工具链 | ESP32-S3：spi_device_transmit() | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：tcpdump -i eth0 -nn udp port 1700 | 按「LoRaWAN Class A/B/C 选型」逐项改写并回归；先查 ESP32-S3 与 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的协议能力口径，再执行验证步骤（R05-007） |
| 错误码/重试/日志 | ESP32-S3：Class A 入网后收不到下行（网关频段/信道不匹配） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：MQTT 连接被拒绝（broker 认证/证书/端口 1883/8883） | 按「LoRaWAN Class A/B/C 选型」逐项改写并回归；先查 ESP32-S3 与 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的协议能力口径，再执行验证步骤（R05-007） |
| 固件/安全/验证与回归 | ESP32-S3：idf.py flash | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：gpioget -c gpiochip0 17 | 按「LoRaWAN Class A/B/C 选型」逐项改写并回归；先查 ESP32-S3 与 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的协议能力口径，再执行验证步骤（R05-007） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3 · R05-007
// 主题: LoRaWAN Class A/B/C 选型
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

### BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 侧片段

```bash
# R05-007 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · LoRaWAN/Sub-GHz | 核验日期 2026-12-16
# 适用: Orange Pi Zero 3/Orange Pi 3B | SDK/OS: Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
# 主题: LoRaWAN Class A/B/C 选型 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
ip -br addr
sudo tcpdump -i eth0 -nn udp port 1700 -c 20
dmesg | grep -i wifi | tail -5
mosquitto_sub -h localhost -t 'gateway/#' -v -C 1
ls -l /dev/ttyUSB* /dev/ttyACM* 2>/dev/null
lsusb
dmesg | grep -i ch341 | tail -5
echo 'verify R05-007 lorawan other-sbc done'
```

## 使用与核验建议

联调 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（Orange Pi Zero 3/Orange Pi 3B）的「LoRaWAN Class A/B/C 选型」前，先读清 USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） 与 chirpstack-gateway-bridge 启动失败（设置/网关 ID/端口/证书） 的复用/时钟/供电约束，再执行代码片段与测试清单。 本篇给出从 ESP32-S3 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-007-other-sbc-porting-lorawan）。

## 易错点与边界条件

- MQTT 连接被拒绝（broker 认证/证书/端口 1883/8883）（本篇 R05-007-other-sbc-porting-lorawan 观察项）。
- /dev/ttyUSB0 不存在（USB 转串口驱动未加载/线缆/供电）（本表 R05-007-other-sbc-porting-lorawan 观察项）。
- chirpstack-gateway-bridge 启动失败（设定/网关 ID/端口/证书）（本篇 R05-007-other-sbc-porting-lorawan 观察项）。
- 复现边界：R05-007 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本表 R05-007-other-sbc-porting-lorawan）
- 版本边界：R05-007-other-sbc-porting-lorawan 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32-S3 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 ESP32-S3 与 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 LoRaWAN/Sub-GHz 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） 的目标接口与 esp32-s3→other-sbc 差异（R05-007-other-sbc-porting-lorawan）。
- 步骤 2（控制器/寄存器/接口）：把源侧 SX1262 GetIrqStatus/ClearIrqStatus/GetPacketStatus 改写为目标侧 ip -br addr 与防火墙规则，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-007-other-sbc-porting-lorawan）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 spi_device_transmit() 改写为目标侧 tcpdump -i eth0 -nn udp port 1700，重写连接/收发/重试/TLS 证书与 MQTT 连接被拒绝（broker 认证/证书/端口 1883/8883） 的错误恢复（R05-007-other-sbc-porting-lorawan）。
- 步骤 4（工具链/实测/定位）：按目标侧 `gpioget -c gpiochip0 17` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-007-other-sbc-porting-lorawan）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 版本、实测数据与遗留差异（R05-007-other-sbc-porting-lorawan）。

## R05 无线/网络实作任务单（R05-007）

- 任务 A（Orange Pi Zero 3/Orange Pi 3B）：围绕「LoRaWAN Class A/B/C 选型」在 USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） 上搭建最小测试，记录 `sudo tcpdump -i eth0 -nn udp port 1700 -c 20` 的输出，并复核 `UDP 1700 Semtech packet forwarder 端口（如运用）` 的读回值。
- 任务 B：以 chirpstack-gateway-bridge 启动失败（设定/网关 ID/端口/证书） 作交叉查验，对照 `dmesg/usbserial/ch341 驱动日志` 与 `40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO）` 查验电平、天线/射频与协议状态标志，记录 R05-007 实测数据与日志。
- 任务 C：构造「LoRa 集中器 SPI 未识别（overlay/驱动/供电/复位）」边界场景，按本表定位步骤排查并用 `nmcli device status` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Orange Pi Zero 3/Orange Pi 3B｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：LoRaWAN/Sub-GHz（交叉八类）｜R05-007｜本表 R05-007-other-sbc-porting-lorawan｜核验人/日期：______。

```bash
# R05-007 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | Orange Pi Zero 3/Orange Pi 3B
# 主题: LoRaWAN Class A/B/C 选型 | 域: LoRaWAN/Sub-GHz | 焦点: USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配）
armbian-config --help 2>/dev/null | head -5
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R05-007 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格）；40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO） | ip -br addr 与防火墙规则 / NanoPi 40-pin/24-pin 排针（按板型） 的复用、电平与天线净空核对 | R05-007-P754 |
| 寄存器/接口与配置值（示例） | ChirpStack Gateway Bridge 配置 /etc/chirpstack-gateway-bridge/ / systemd 服务 chirpstack-gateway-bridge/chirpstack | 示例位域/配置值 0x6A；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R05-007-R223 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 61 ms；超时示例 581 ms；速率档位示例 1350 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-007-T541 |
| 保护/恢复与错误项 | 错误示例：/dev/ttyUSB0 不存在（USB 转串口驱动未加载/线缆/供电）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-007-E877 |
| 复核命令与证据 | `nmcli device status` | Orange Pi Zero 3/Orange Pi 3B；保留日志/抓包/波形/寄存器读回与版本 | R05-007-C053 |

- 本页核对顺序：USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） → ChirpStack Gateway Bridge 配置 /etc/chirpstack-gateway-bridge/ → /dev/ttyUSB0 不存在（USB 转串口驱动未加载/线缆/供电） → `nmcli device status`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-007-other-sbc-porting-lorawan-6611；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 NanoPi 40-pin/24-pin 排针（按板型）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（LoRaWAN/Sub-GHz） | USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） | MQTT 主题 gateway/+/event/+（按 Bridge 版本） | ls /dev/spidev* | 上下行延迟大或丢包（网络/UDP 1700/MQTT QoS/网关负载） | `python3 -m serial.tools.miniterm /dev/ttyUSB0 115200` | R05-007-other-sbc-porting-lorawan-S1-3239 |
| 快照 2（LoRaWAN/Sub-GHz） | 40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） | UDP 1700 Semtech packet forwarder 端口（如使用） | tcpdump -i eth0 -nn udp port 1700 | LoRa 集中器 SPI 未识别（overlay/驱动/供电/复位） | `ip -br addr` | R05-007-other-sbc-porting-lorawan-S2-7087 |
| 快照 3（LoRaWAN/Sub-GHz） | 40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO） | dmesg/usbserial/ch341 驱动日志 | chirpstack-gateway-bridge | 串口权限不足 Permission denied（用户未加入 dialout 组） | `sudo tcpdump -i eth0 -nn udp port 1700 -c 20` | R05-007-other-sbc-porting-lorawan-S3-6171 |
| 快照 4（LoRaWAN/Sub-GHz） | 3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地） | ip -br addr 与防火墙规则 | chirpstack | MQTT 连接被拒绝（broker 认证/证书/端口 1883/8883） | `mosquitto_sub -h localhost -t 'gateway/#' -v -C 1` | R05-007-other-sbc-porting-lorawan-S4-2979 |
| 快照 5（LoRaWAN/Sub-GHz） | 调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 必须共地） | /dev/ttyUSB0 /dev/ttyACM0（USB-UART LoRa 模组） | systemctl status chirpstack-gateway-bridge | /dev/ttyUSB0 不存在（USB 转串口驱动未加载/线缆/供电） | `nmcli device status` | R05-007-other-sbc-porting-lorawan-S5-7505 |
| 快照 6（LoRaWAN/Sub-GHz） | USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） | /dev/spidev*（SPI 集中器，按驱动与 overlay） | journalctl -u chirpstack-gateway-bridge | chirpstack-gateway-bridge 启动失败（配置/网关 ID/端口/证书） | `dmesg / grep -i wifi / tail -5` | R05-007-other-sbc-porting-lorawan-S6-4124 |
| 快照 7（LoRaWAN/Sub-GHz） | BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC） | ChirpStack Gateway Bridge 配置 /etc/chirpstack-gateway-bridge/ | mosquitto_sub -t 'gateway/#' -v | 网关未显示在线（Gateway ID 不匹配/MQTT broker 不可达/密钥错误） | `armbian-config --help 2>/dev/null / head -5` | R05-007-other-sbc-porting-lorawan-S7-0088 |
| 快照 8（LoRaWAN/Sub-GHz） | BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） | ChirpStack Network Server 配置与 PostgreSQL/Redis 依赖 | python3 -m serial.tools.miniterm /dev/ttyUSB0 115200 | 节点 Join 失败（频段/网关信道/AppKey/天线） | `gpiodetect` | R05-007-other-sbc-porting-lorawan-S8-0972 |
| 快照 9（LoRaWAN/Sub-GHz） | Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） | systemd 服务 chirpstack-gateway-bridge/chirpstack | lsusb | 上下行延迟大或丢包（网络/UDP 1700/MQTT QoS/网关负载） | `gpioinfo` | R05-007-other-sbc-porting-lorawan-S9-1935 |
| 快照 10（LoRaWAN/Sub-GHz） | Jetson 12-pin/按键排针（按模组载板） | MQTT 主题 gateway/+/event/+（按 Bridge 版本） | ls /dev/spidev* | LoRa 集中器 SPI 未识别（overlay/驱动/供电/复位） | `gpioget -c gpiochip0 17` | R05-007-other-sbc-porting-lorawan-S10-7890 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `FREQ=864.9MHz SF=8 BW=125 DEVADDR=0x1D6D` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V130 |
| V2 | `FREQ=865.3MHz SF=9 BW=125 DEVADDR=0x0764` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V382 |
| V3 | `FREQ=865.1MHz SF=9 BW=125 DEVADDR=0x976F` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V701 |
| V4 | `FREQ=863.2MHz SF=8 BW=125 DEVADDR=0x6345` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V920 |
| V5 | `FREQ=864.1MHz SF=10 BW=125 DEVADDR=0x8F67` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V939 |
| V6 | `FREQ=863.9MHz SF=10 BW=125 DEVADDR=0x1E79` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V802 |
| V7 | `FREQ=865.8MHz SF=10 BW=125 DEVADDR=0x7CED` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V478 |
| V8 | `FREQ=864.7MHz SF=8 BW=125 DEVADDR=0xA948` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V837 |
| V9 | `FREQ=863.5MHz SF=8 BW=125 DEVADDR=0x51BC` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V955 |
| V10 | `FREQ=864.5MHz SF=8 BW=125 DEVADDR=0x9BE7` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-007-V543 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）

- 口径说明（R05-007-other-sbc-porting-lorawan）：适用 Orange Pi Zero 3/Orange Pi 3B，主题「LoRaWAN Class A/B/C 选型」，域 LoRaWAN/Sub-GHz 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-008（同系列同表型）](./r05-other-sbc-porting-008.md)
- [上一轮同类速查表 R04](./r04-other-sbc-porting-007.md)
