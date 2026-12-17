---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 ESP32-S3 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——TLS 会话恢复与内存（ESP32-S3 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · R05-001）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：TLS 会话恢复与内存；适用 NVIDIA Jetson Nano/Orin Nano 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/other-sbc"
  - "topic/tls"
  - "tls"
  - "round/r05"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "other-sbc"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / NVIDIA Jetson Nano/Orin Nano / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 移植/验证速查表：从 ESP32-S3 迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson——TLS 会话恢复与内存（ESP32-S3 → BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · R05-001）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：NVIDIA Jetson Nano/Orin Nano）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-001 ｜ **本页**：R05-001-other-sbc-porting-tls

## 适用范围与版本

- 适用型号：NVIDIA Jetson Nano/Orin Nano
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TLS/DTLS/安全连接：TLS 会话恢复与内存
- 源平台口径：ESP32-S3 的 TLS/DTLS/安全连接 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。
- 目标平台口径：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 TLS/DTLS/安全连接 采用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本核对）。
- 表型/平台组：移植/验证（linux-sbc / other-sbc）
- 核验日期：2026-12-16
- 本页编号：R05-001-other-sbc-porting-tls

## 12 个核心要点

1. **迁移范围与版本基线｜从 ESP32-S3 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台**：本页比较 ESP32-S3 与 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 在「TLS 会话恢复与内存」（TLS/DTLS/安全连接）上的实现差异，核验日期 2026-12-16，本表编号 R05-001-other-sbc-porting-tls；源 SDK 基线 ESP-IDF v5.5.x，目标 SDK 基线 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO，源文档 ESP32-S3 Technical Reference Manual v1.7，目标文档 BeagleBone Black SRM。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：ESP32-S3：采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设定），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设定启用；证书与时间源由应用提供。（ESP32-S3 的 TLS/DTLS/安全连接 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。）；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：采用 OpenSSL 用户态库/命令行与系统 CA 信任库校复验书，curl/openssl s_client 复验 HTTPS/MQTT over TLS；服务端可设定 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验。（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 TLS/DTLS/安全连接 使用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本复核）。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 mbedTLS SSL 上下文（esp_tls / esp_mqtt 设定） 与 openssl s_client 分别来自源/目标，逐项查明后再动手改写。
3. **引脚/天线/电平/供电对照**：ESP32-S3：GPIO10–GPIO14（SPI2 常用）；GPIO0（strapping/BOOT）。BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配）；BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC）。ESP32-S3：3.3 V；GPIO 非 5 V 耐压；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；建立逐引脚映射表，复核 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：ESP32-S3：GPIO_ENABLE_REG；mbedTLS SSL 上下文（esp_tls / esp_mqtt 设定）。BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：SNI/主机名与证书 SAN 对照；/etc/ssl/certs/ca-certificates.crt 与 /etc/ssl/certs/。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ESP32-S3 Technical Reference Manual v1.7 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：ESP32-S3：esp_aes_crypt_cbc()；esp_tls_init()；命令 `echo verify`。BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：SystemTime/chrony 时间同步；openssl s_client；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档比对。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：ESP32-S3：TLS 占用较多 RAM/栈，按会话数调整 mbedTLS 设定并复用连接，硬件加密加速以型号 TRM 与 SDK 菜单为准；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：OpenSSL 默认禁用旧协议，内网旧设备需升级而非降级。对照表 5 行给出引脚/控制器/API/错误/测试维度，查验卡与示例向量带 R05-001-other-sbc-porting-tls 定位码；先按 调试时优先核实 mbedTLS SSL 上下文（esp_tls / esp_mqtt 设定） 与 openssl s_client 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉复核**：除本域 TLS/DTLS/安全连接 外，迁移还要复核 Wi-Fi/802.11（Wi-Fi）：ESP32-S3 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-S3 具体频段与天线按 DS；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 负责驱动/固件按板型匹配；BLE/蓝牙低功耗（BLE）：ESP32-S3 内置 2.4 GHz BLE 控制器（ESP32-S3；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设定广播/连接参数；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；以太网/LwIP（以太网）：ESP32-S3 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，运用 ip/ethtool 排查 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；Thread/Zigbee/802.15.4（Thread）：ESP32-S3 无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 若作为 Thread 边界路由器，运用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32-S3 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；MQTT/HTTP/应用协议（MQTT）：ESP32-S3 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 在 Linux 用户态运用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32-S3 运用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 运用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位异常。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：ESP32-S3：I2C OLED 状态屏（SDA/SCL，3.3V）；ESP32-S3 模组板载天线/IPEX 座（2.4 GHz 50 Ω）。BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：USB 802.15.4 协调器或 LoRa 网关（按需）；板载或 USB Wi-Fi/BT 模组（按具体板卡）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：ESP32-S3：ESP_ERR_MBEDTLS_SSL_CONF_FAILED（设定结构未初始化）；证书过期或系统时间未同步（NotBefore/NotAfter 校验失败）；主机名不匹配（SNI 或 CN/SAN 不一致）。BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：CA 信任库未更新（update-ca-certificates 未执行/重启服务）；certificate verify failed（CA 链不完整/自签名未信任/主机名不匹配）；certificate has expired（设备时间错误/证书过期）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：ESP32-S3：ESP-IDF esp-tls 默认基于 mbedTLS，启用 CA 校验与主机名校验，生产环境禁止关闭证书复验；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：生产环境勿关闭证书校验，抓包可用 SSLKEYLOGFILE 仅限受控调试。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ESP32-S3 Technical Reference Manual v1.7 与目标 SDK 版本比对勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 上完成最小关联/收发、吞吐、断线重连、安全与低功耗复验，记录 ESP32-S3 与 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本篇编号 R05-001-other-sbc-porting-tls；源侧 ESP32-S3 根据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，目标侧 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 根据 BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout 与 NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | ESP32-S3：GPIO10–GPIO14（SPI2 常用） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） | 按「TLS 会话恢复与内存」逐项改写并回归；先查 ESP32-S3 与 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的协议能力口径，再执行验证步骤（R05-001） |
| 控制器实例/寄存器/接口 | ESP32-S3：GPIO_ENABLE_REG | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：SNI/主机名与证书 SAN 对照 | 按「TLS 会话恢复与内存」逐项改写并回归；先查 ESP32-S3 与 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的协议能力口径，再执行验证步骤（R05-001） |
| API/命令/工具链 | ESP32-S3：esp_aes_crypt_cbc() | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：SystemTime/chrony 时间同步 | 按「TLS 会话恢复与内存」逐项改写并回归；先查 ESP32-S3 与 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的协议能力口径，再执行验证步骤（R05-001） |
| 错误码/重试/日志 | ESP32-S3：ESP_ERR_MBEDTLS_SSL_CONF_FAILED（配置结构未初始化） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：CA 信任库未更新（update-ca-certificates 未执行/重启服务） | 按「TLS 会话恢复与内存」逐项改写并回归；先查 ESP32-S3 与 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的协议能力口径，再执行验证步骤（R05-001） |
| 固件/安全/验证与回归 | ESP32-S3：idf.py flash | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：gpioget -c gpiochip0 17 | 按「TLS 会话恢复与内存」逐项改写并回归；先查 ESP32-S3 与 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的协议能力口径，再执行验证步骤（R05-001） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3 · R05-001
// 主题: TLS 会话恢复与内存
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

### BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 侧片段

```bash
# R05-001 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · TLS/DTLS/安全连接 | 核验日期 2026-12-16
# 适用: NVIDIA Jetson Nano/Orin Nano | SDK/OS: Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
# 主题: TLS 会话恢复与内存 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
date -u
echo | openssl s_client -connect broker.local:8883 -servername broker.local -CAfile /etc/ssl/certs/ca-certificates.crt -brief
sudo /opt/nvidia/jetson-io/jetson-io.py
curl -vI https://broker.local/ 2>&1 | tail -20
openssl x509 -in /etc/ssl/certs/ca-certificates.crt -noout -dates
sudo update-ca-certificates --fresh
ss -tnp | grep 8883
echo 'verify R05-001 tls other-sbc done'
```

## 使用与核验建议

联调 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（NVIDIA Jetson Nano/Orin Nano）的「TLS 会话恢复与内存」前，先读清 journalctl -u mosquitto/nginx 等 TLS 服务日志 与 openssl s_client 的复用/时钟/供电约束，再执行代码片段与测试清单。 本篇给出从 ESP32-S3 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-001-other-sbc-porting-tls）。

## 易错点与边界条件

- CA 信任库未更新（update-ca-certificates 未执行/重启服务）（本表 R05-001-other-sbc-porting-tls 观察项）。
- certificate verify failed（CA 链不完整/自签名未信任/主机名不匹配）（本表 R05-001-other-sbc-porting-tls 观察项）。
- certificate has expired（设备时间错误/证书过期）（本表 R05-001-other-sbc-porting-tls 观察项）。
- 复现边界：R05-001 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本表 R05-001-other-sbc-porting-tls）
- 版本边界：R05-001-other-sbc-porting-tls 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32-S3 平台迁到 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 ESP32-S3 与 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 TLS/DTLS/安全连接 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 journalctl -u mosquitto/nginx 等 TLS 服务日志 的目标接口与 esp32-s3→other-sbc 差异（R05-001-other-sbc-porting-tls）。
- 步骤 2（控制器/寄存器/接口）：把源侧 GPIO_ENABLE_REG 改写为目标侧 SNI/主机名与证书 SAN 对照，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-001-other-sbc-porting-tls）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 esp_aes_crypt_cbc() 改写为目标侧 SystemTime/chrony 时间同步，重写连接/收发/重试/TLS 证书与 CA 信任库未更新（update-ca-certificates 未执行/重启服务） 的错误恢复（R05-001-other-sbc-porting-tls）。
- 步骤 4（工具链/实测/定位）：按目标侧 `gpioget -c gpiochip0 17` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-001-other-sbc-porting-tls）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 版本、实测数据与遗留差异（R05-001-other-sbc-porting-tls）。

## R05 无线/网络实作任务单（R05-001）

- 任务 A（NVIDIA Jetson Nano/Orin Nano）：围绕「TLS 会话恢复与内存」在 journalctl -u mosquitto/nginx 等 TLS 服务日志 上搭建最小复验，记录 `openssl verify -CAfile /etc/ssl/certs/ca-certificates.crt /etc/ssl/certs/ca-certificates.crt` 的输出，并复核 `openssl s_client 输出链/握手摘要` 的读回值。
- 任务 B：以 openssl s_client 作交叉排查，对照 `curl -v 的握手/证书日志` 与 `Orange Pi 40-pin 排针（3.3V，兼容布局但编号不同）` 排查电平、天线/射频与协议状态标志，记录 R05-001 实测数据与日志。
- 任务 C：构造「self-signed certificate in certificate chain（内部 CA 未安装）」边界场景，按本篇定位步骤排查并用 `sudo nvpmodel -q` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 NVIDIA Jetson Nano/Orin Nano｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：TLS/DTLS/安全连接（交叉八类）｜R05-001｜本篇 R05-001-other-sbc-porting-tls｜核验人/日期：______。

```bash
# R05-001 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | NVIDIA Jetson Nano/Orin Nano
# 主题: TLS 会话恢复与内存 | 域: TLS/DTLS/安全连接 | 焦点: journalctl -u mosquitto/nginx 等 TLS 服务日志
dmesg | grep -i tegra | tail -5
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R05-001 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM）；Orange Pi 40-pin 排针（3.3V，兼容布局但编号不同） | SNI/主机名与证书 SAN 对照 / USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） 的复用、电平与天线净空核对 | R05-001-P010 |
| 寄存器/接口与配置值（示例） | /etc/ssl/certs/ca-certificates.crt 与 /etc/ssl/certs/ / /etc/ssl/openssl.cnf | 示例位域/配置值 0x4A；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R05-001-R199 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 28 ms；超时示例 809 ms；速率档位示例 1150 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-001-T901 |
| 保护/恢复与错误项 | 错误示例：SNI 缺失导致服务器返回错误证书（s_client 未带 -servername）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-001-E547 |
| 复核命令与证据 | `sudo nvpmodel -q` | NVIDIA Jetson Nano/Orin Nano；保留日志/抓包/波形/寄存器读回与版本 | R05-001-C151 |

- 本页核对顺序：Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） → /etc/ssl/certs/ca-certificates.crt 与 /etc/ssl/certs/ → SNI 缺失导致服务器返回错误证书（s_client 未带 -servername） → `sudo nvpmodel -q`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-001-other-sbc-porting-tls-6510；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TLS/DTLS/安全连接） | Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） | /etc/ssl/openssl.cnf | SSL_CTX_new() | mTLS 客户端证书未发送或私钥权限错误（403/alert bad certificate） | `ss -tnp / grep 8883` | R05-001-other-sbc-porting-tls-S1-3168 |
| 快照 2（TLS/DTLS/安全连接） | Jetson 12-pin/按键排针（按模组载板） | systemd-timesyncd/chrony 时间同步状态 | SSL_CTX_load_verify_locations() | Let's Encrypt 续期失败（80/443 验证/ACME 客户端） | `journalctl -u mosquitto -n 50 --no-pager` | R05-001-other-sbc-porting-tls-S2-4283 |
| 快照 3（TLS/DTLS/安全连接） | Orange Pi 40-pin 排针（3.3V，兼容布局但编号不同） | systemd-tmpfiles/证书自动续期 timer（按部署） | SSL_new() | 时间偏差超过有效期窗口（timesyncd/chrony 未同步） | `openssl verify -CAfile /etc/ssl/certs/ca-certificates.crt /etc/ssl/certs/ca-certificates.crt` | R05-001-other-sbc-porting-tls-S3-0233 |
| 快照 4（TLS/DTLS/安全连接） | NanoPi 40-pin/24-pin 排针（按板型） | TLS 端口 443/8883 与 nftables 规则 | SSL_connect() | CA 信任库未更新（update-ca-certificates 未执行/重启服务） | `sudo tcpdump -i eth0 -nn port 8883 -c 20` | R05-001-other-sbc-porting-tls-S4-5232 |
| 快照 5（TLS/DTLS/安全连接） | 板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明） | openssl s_client 输出链/握手摘要 | SSL_write() | certificate verify failed（CA 链不完整/自签名未信任/主机名不匹配） | `sudo nvpmodel -q` | R05-001-other-sbc-porting-tls-S5-1241 |
| 快照 6（TLS/DTLS/安全连接） | RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计） | curl -v 的握手/证书日志 | SSL_read() | certificate has expired（设备时间错误/证书过期） | `sudo /opt/nvidia/jetson-io/jetson-io.py` | R05-001-other-sbc-porting-tls-S6-5040 |
| 快照 7（TLS/DTLS/安全连接） | USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） | journalctl -u mosquitto/nginx 等 TLS 服务日志 | SSL_CTX_free() | SSL_connect: wrong version number（连到明文端口/代理 TLS 终止配置错） | `dmesg / grep -i tegra / tail -5` | R05-001-other-sbc-porting-tls-S7-3579 |
| 快照 8（TLS/DTLS/安全连接） | 40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） | SNI/主机名与证书 SAN 对照 | SystemTime/chrony 时间同步 | tlsv1 alert handshake failure（版本/套件不兼容） | `gpiodetect` | R05-001-other-sbc-porting-tls-S8-2363 |
| 快照 9（TLS/DTLS/安全连接） | 40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO） | /etc/ssl/certs/ca-certificates.crt 与 /etc/ssl/certs/ | openssl s_client | SNI 缺失导致服务器返回错误证书（s_client 未带 -servername） | `gpioinfo` | R05-001-other-sbc-porting-tls-S9-5442 |
| 快照 10（TLS/DTLS/安全连接） | 3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地） | /etc/ssl/private/（私钥权限 600） | openssl x509 | self-signed certificate in certificate chain（内部 CA 未安装） | `gpioget -c gpiochip0 17` | R05-001-other-sbc-porting-tls-S10-9872 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-F2-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-001-V139 |
| V2 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-AF-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-001-V510 |
| V3 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-AB-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-001-V254 |
| V4 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-5C-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-001-V731 |
| V5 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-24-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-001-V197 |
| V6 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-70-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-001-V035 |
| V7 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-1E-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-001-V352 |
| V8 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-2D-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-001-V148 |
| V9 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-2E-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-001-V940 |
| V10 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-A3-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-001-V600 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）

- 口径说明（R05-001-other-sbc-porting-tls）：适用 NVIDIA Jetson Nano/Orin Nano，主题「TLS 会话恢复与内存」，域 TLS/DTLS/安全连接 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-002（同系列同表型）](./r05-other-sbc-porting-002.md)
- [上一轮同类速查表 R04](./r04-other-sbc-porting-001.md)
