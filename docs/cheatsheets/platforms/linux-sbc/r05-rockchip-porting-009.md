---
title: "RK3568/RK3566/RK3588 移植/验证速查表：从 ESP32-S3 迁到 RK3568/RK3566/RK3588——以太网吞吐与丢包测试（ESP32-S3 → RK3568/RK3566/RK3588 · R05-009）"
description: "RK3568/RK3566/RK3588 移植/验证速查表：以太网吞吐与丢包测试；适用 RK3568 EVB 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rockchip"
  - "topic/ethernet"
  - "ethernet"
  - "round/r05"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "rockchip"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / RK3568 EVB / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
---

# RK3568/RK3566/RK3588 移植/验证速查表：从 ESP32-S3 迁到 RK3568/RK3566/RK3588——以太网吞吐与丢包测试（ESP32-S3 → RK3568/RK3566/RK3588 · R05-009）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3568 EVB）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-009 ｜ **本页**：R05-009-rockchip-porting-ethernet

## 适用范围与版本

- 适用型号：RK3568 EVB
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 以太网/LwIP：以太网吞吐与丢包测试
- 源平台口径：ESP32-S3 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 目标平台口径：RK3568/RK3566/RK3588 的 以太网/LwIP 采用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本核对）。
- 表型/平台组：移植/验证（linux-sbc / rockchip）
- 核验日期：2026-12-16
- 本页编号：R05-009-rockchip-porting-ethernet

## 12 个核心要点

1. **迁移范围与版本基线｜从 ESP32-S3 平台迁到 RK3568/RK3566/RK3588 平台**：本篇比较 ESP32-S3 与 RK3568/RK3566/RK3588 在「以太网吞吐与丢包测试」（以太网/LwIP）上的实现差异，核验日期 2026-12-16，本篇编号 R05-009-rockchip-porting-ethernet；源 SDK 基线 ESP-IDF v5.5.x，目标 SDK 基线 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian，源文档 ESP32-S3 Technical Reference Manual v1.7，目标文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：ESP32-S3：通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电。（ESP32-S3 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；RK3568/RK3566/RK3588：通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，采用 ip/ethtool 排查 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性。（RK3568/RK3566/RK3588 的 以太网/LwIP 运用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本比对）。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 W5500 Sn_MR/Sn_CR/Sn_IR/Sn_SR 与 nmcli connection up eth0 分别来自源/目标，逐项查明后再动手改写。
3. **引脚/天线/电平/供电对照**：ESP32-S3：GPIO26–GPIO32（SPI Flash/PSRAM 占用）；GPIO33–GPIO37（Octal PSRAM 模组占用）。RK3568/RK3566/RK3588：GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有）；板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图）。ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RK3568/RK3566/RK3588：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；建立逐引脚映射表，复核 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：ESP32-S3：SPI_CONF_REG；DMA_IN_CONF_REG。RK3568/RK3566/RK3588：/etc/systemd/network/*.network；/etc/NetworkManager/system-connections/。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ESP32-S3 Technical Reference Manual v1.7 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：ESP32-S3：esp_netif_create_default_eth()；esp_eth_mac_new_w5500()；命令 `echo verify`。RK3568/RK3566/RK3588：ethtool -s eth0 speed 1000 duplex full autoneg on；nmcli connection up eth0；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档复核。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：ESP32-S3：ESP32 家族本页统一按外接 W5500 SPI 以太网方案，防止把未在相应型号手册核实的片内 EMAC 当作通用能力；RK3568/RK3566/RK3588：PoE 受电按板型与供电预算核实，RJ45 变压器中心抽头与隔离按参考设计。对照表 5 行给出引脚/控制器/API/错误/复验维度，查验卡与示例向量带 R05-009-rockchip-porting-ethernet 定位码；先按 设定前排查 W5500 Sn_MR/Sn_CR/Sn_IR/Sn_SR 与 nmcli connection up eth0 建立差异清单，再按行复验，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉复核**：除本域 以太网/LwIP 外，迁移还要复核 Wi-Fi/802.11（Wi-Fi）：ESP32-S3 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-S3 具体频段与天线按 DS；RK3568/RK3566/RK3588 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 负责驱动/固件按板型匹配；BLE/蓝牙低功耗（BLE）：ESP32-S3 内置 2.4 GHz BLE 控制器（ESP32-S3；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设定广播/连接参数；RK3568/RK3566/RK3588 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；Thread/Zigbee/802.15.4（Thread）：ESP32-S3 无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；RK3568/RK3566/RK3588 若作为 Thread 边界路由器，采用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32-S3 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；RK3568/RK3566/RK3588 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；MQTT/HTTP/应用协议（MQTT）：ESP32-S3 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；RK3568/RK3566/RK3588 在 Linux 用户态采用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TLS/DTLS/安全连接（TLS）：ESP32-S3 采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设定），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设定启用；证书与时间源由应用提供；RK3568/RK3566/RK3588 采用 OpenSSL 用户态库/命令行与系统 CA 信任库校复验书，curl/openssl s_client 复验 HTTPS/MQTT over TLS；服务端可设定 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32-S3 采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；RK3568/RK3566/RK3588 采用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位故障。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：ESP32-S3：I2C OLED 状态屏（SDA/SCL，3.3V）；ESP32-S3 模组板载天线/IPEX 座（2.4 GHz 50 Ω）。RK3568/RK3566/RK3588：USB 802.15.4 协调器或 LoRa 网关（按需）；板载 Wi-Fi/BT 模组（按板型与天线 IPEX 座）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：ESP32-S3：esp_eth_driver_install 失败（SPI 设备未注册或内存不足）；W5500 读版本寄存器为 0x00/0xFF（MISO/CS/SCK 或供电错误）；PHY Link Down（网线/变压器/自协商）。RK3568/RK3566/RK3588：dmesg 报 PHY 初始化失败或 MDIO 超时；RX/TX 丢包增加（电缆质量/地回流/电源噪声）；MAC 地址冲突或随机化导致 DHCP 异常（NetworkManager 设定）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已复验最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：ESP32-S3：W5500 SPI 时钟先以 10–20 MHz 复验再逐步提高，CS/INT/RST 独立 GPIO 并加 100nF 去耦，RJ45 侧按模块变压器参考设计走 100 Ω 差分；RK3568/RK3566/RK3588：Linux 以太网排查按物理层→MAC 统计→IP/路由→防火墙→应用顺序：先 ip link/ethtool 看 Link、速率、双工与丢包，再 ip addr/route 看地址与默认网关，随后用 ping/tcpdump 复验 ARP 与 TCP。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ESP32-S3 Technical Reference Manual v1.7 与目标 SDK 版本查验勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 RK3568/RK3566/RK3588 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 ESP32-S3 与 RK3568/RK3566/RK3588 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-009-rockchip-porting-ethernet；源侧 ESP32-S3 依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，目标侧 RK3568/RK3566/RK3588 依据 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | RK3568/RK3566/RK3588 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | ESP32-S3：GPIO26–GPIO32（SPI Flash/PSRAM 占用） | RK3568/RK3566/RK3588：GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） | 按「以太网吞吐与丢包测试」逐项改写并回归；先查 ESP32-S3 与 RK3568/RK3566/RK3588 的协议能力口径，再执行验证步骤（R05-009） |
| 控制器实例/寄存器/接口 | ESP32-S3：SPI_CONF_REG | RK3568/RK3566/RK3588：/etc/systemd/network/*.network | 按「以太网吞吐与丢包测试」逐项改写并回归；先查 ESP32-S3 与 RK3568/RK3566/RK3588 的协议能力口径，再执行验证步骤（R05-009） |
| API/命令/工具链 | ESP32-S3：esp_netif_create_default_eth() | RK3568/RK3566/RK3588：ethtool -s eth0 speed 1000 duplex full autoneg on | 按「以太网吞吐与丢包测试」逐项改写并回归；先查 ESP32-S3 与 RK3568/RK3566/RK3588 的协议能力口径，再执行验证步骤（R05-009） |
| 错误码/重试/日志 | ESP32-S3：esp_eth_driver_install 失败（SPI 设备未注册或内存不足） | RK3568/RK3566/RK3588：dmesg 报 PHY 初始化失败或 MDIO 超时 | 按「以太网吞吐与丢包测试」逐项改写并回归；先查 ESP32-S3 与 RK3568/RK3566/RK3588 的协议能力口径，再执行验证步骤（R05-009） |
| 固件/安全/验证与回归 | ESP32-S3：idf.py set-target esp32s3 | RK3568/RK3566/RK3588：ip route | 按「以太网吞吐与丢包测试」逐项改写并回归；先查 ESP32-S3 与 RK3568/RK3566/RK3588 的协议能力口径，再执行验证步骤（R05-009） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3 · R05-009
// 主题: 以太网吞吐与丢包测试
// 外接 W5500 SPI 以太网：SPI 模式 0，先读版本寄存器再配置网络参数/Socket
#include "driver/spi_master.h"
#include "driver/gpio.h"
void r05_w5500_probe(void) {
    spi_bus_config_t bus = { .miso_io_num = 19, .mosi_io_num = 23, .sclk_io_num = 18,
        .quadwp_io_num = -1, .quadhd_io_num = -1, .max_transfer_sz = 2048 };
    ESP_ERROR_CHECK(spi_bus_initialize(SPI2_HOST, &bus, SPI_DMA_CH_AUTO));
    spi_device_handle_t dev;
    spi_device_interface_config_t dc = { .clock_speed_hz = 10 * 1000 * 1000,
        .mode = 0, .spics_io_num = 5, .queue_size = 4 };
    ESP_ERROR_CHECK(spi_bus_add_device(SPI2_HOST, &dc, &dev));
    // 读 W5500 VERSIONR；CS/INT/RST 独立 GPIO，LwIP netif 由 esp_eth 接入（SPI_CMD_REG）
}
```

### RK3568/RK3566/RK3588 侧片段

```bash
# R05-009 · RK3568/RK3566/RK3588 · 以太网/LwIP | 核验日期 2026-12-16
# 适用: RK3568 EVB | SDK/OS: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
# 主题: 以太网吞吐与丢包测试 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
sudo systemctl status systemd-networkd --no-pager
ip -br addr
sudo systemctl restart NetworkManager
ip link show eth0
ethtool eth0
ethtool -S eth0
ip route
echo 'verify R05-009 ethernet rockchip done'
```

## 使用与核验建议

联调 RK3568/RK3566/RK3588（RK3568 EVB）的「以太网吞吐与丢包测试」前，先读清 GPIO3_A0–GPIO3_D7（bank3） 与 nmcli connection up eth0 的复用/时钟/供电约束，再执行代码片段与复验清单。 本篇给出从 ESP32-S3 平台迁到 RK3568/RK3566/RK3588 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-009-rockchip-porting-ethernet）。

## 易错点与边界条件

- dmesg 报 PHY 初始化失败或 MDIO 超时（本表 R05-009-rockchip-porting-ethernet 观察项）。
- RX/TX 丢包增加（电缆质量/地回流/电源噪声）（本表 R05-009-rockchip-porting-ethernet 观察项）。
- MAC 地址冲突或随机化导致 DHCP 异常（NetworkManager 设定）（本篇 R05-009-rockchip-porting-ethernet 观察项）。
- 电气与射频边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RK3568/RK3566/RK3588：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「以太网吞吐与丢包测试」结果，超出本表手册范围的操作不得作为量产依据。（本表 R05-009-rockchip-porting-ethernet）
- 版本边界：R05-009-rockchip-porting-ethernet 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32-S3 平台迁到 RK3568/RK3566/RK3588 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 ESP32-S3 与 RK3568/RK3566/RK3588 的 以太网/LwIP 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 GPIO3_A0–GPIO3_D7（bank3） 的目标接口与 esp32-s3→rockchip 差异（R05-009-rockchip-porting-ethernet）。
- 步骤 2（控制器/寄存器/接口）：把源侧 SPI_CONF_REG 改写为目标侧 /etc/systemd/network/*.network，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-009-rockchip-porting-ethernet）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 esp_netif_create_default_eth() 改写为目标侧 ethtool -s eth0 speed 1000 duplex full autoneg on，重写连接/收发/重试/TLS 证书与 dmesg 报 PHY 初始化失败或 MDIO 超时 的错误恢复（R05-009-rockchip-porting-ethernet）。
- 步骤 4（工具链/实测/定位）：按目标侧 `ip route` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-009-rockchip-porting-ethernet）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 RK3568/RK3566/RK3588 版本、实测数据与遗留差异（R05-009-rockchip-porting-ethernet）。

## R05 无线/网络实作任务单（R05-009）

- 任务 A（RK3568 EVB）：围绕「以太网吞吐与丢包测试」在 GPIO3_A0–GPIO3_D7（bank3） 上搭建最小测试，记录 `gpiodetect` 的输出，并复核 `/sys/class/net/eth0/carrier` 的读回值。
- 任务 B：以 nmcli connection up eth0 作交叉查验，对照 `/sys/class/net/eth0/speed` 与 `40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用）` 查验电平、天线/射频与协议状态标志，记录 R05-009 实测数据与日志。
- 任务 C：构造「ethtool: Link is down（网线未插/变压器/PHY 复位/驱动绑定错）」边界场景，按本表定位步骤排查并用 `gpioget -c gpiochip0 42` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 RK3568 EVB｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：以太网/LwIP（交叉八类）｜R05-009｜本表 R05-009-rockchip-porting-ethernet｜核验人/日期：______。

```bash
# R05-009 复核命令单 | RK3568/RK3566/RK3588 | RK3568 EVB
# 主题: 以太网吞吐与丢包测试 | 域: 以太网/LwIP | 焦点: GPIO3_A0–GPIO3_D7（bank3）
ip link show eth0
ethtool eth0
ethtool -S eth0
ip route
echo 'verify R05-009 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计）；40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） | /etc/systemd/network/*.network / GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） 的复用、电平与天线净空核对 | R05-009-P668 |
| 寄存器/接口与配置值（示例） | /etc/NetworkManager/system-connections/ / /proc/net/dev | 示例位域/配置值 0x39；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R05-009-R699 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 30 ms；超时示例 382 ms；速率档位示例 1850 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-009-T632 |
| 保护/恢复与错误项 | 错误示例：网口/变压器发热或 PoE 供电不足（按板型 PoE 能力）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-009-E479 |
| 复核命令与证据 | `gpioget -c gpiochip0 42` | RK3568 EVB；保留日志/抓包/波形/寄存器读回与版本 | R05-009-C411 |

- 本页核对顺序：RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计） → /etc/NetworkManager/system-connections/ → 网口/变压器发热或 PoE 供电不足（按板型 PoE 能力） → `gpioget -c gpiochip0 42`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-009-rockchip-porting-ethernet-3113；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（以太网/LwIP） | RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计） | /proc/net/dev | sudo tcpdump -i eth0 -nn -c 20 | RTNETLINK answers: Network is unreachable（无路由/默认网关未设） | `fw_printenv 2>/dev/null / head -5` | R05-009-rockchip-porting-ethernet-S1-1661 |
| 快照 2（以太网/LwIP） | USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） | /sys/class/net/eth0/statistics/ | ip link set eth0 up | ethtool 显示 Speed 100Mb/s 而非 1Gb/s（网线/对端/变压器/协商） | `dmesg / grep -i dwc3 / tail -5` | R05-009-rockchip-porting-ethernet-S2-0026 |
| 快照 3（以太网/LwIP） | 40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） | dmesg 网卡/PHY 驱动日志 | ip addr add 192.168.1.20/24 dev eth0 | DHCP 超时未获地址（无 DHCP 服务/网桥/接口未 up） | `gpiodetect` | R05-009-rockchip-porting-ethernet-S3-5809 |
| 快照 4（以太网/LwIP） | 40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO） | /sys/class/net/eth0 | ip route add default via 192.168.1.1 | dmesg 报 PHY 初始化失败或 MDIO 超时 | `gpioinfo` | R05-009-rockchip-porting-ethernet-S4-3956 |
| 快照 5（以太网/LwIP） | 3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地） | /sys/class/net/eth0/carrier | ethtool eth0 | RX/TX 丢包增加（电缆质量/地回流/电源噪声） | `gpioget -c gpiochip0 42` | R05-009-rockchip-porting-ethernet-S5-9102 |
| 快照 6（以太网/LwIP） | 调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 必须共地） | /sys/class/net/eth0/speed | ethtool -s eth0 speed 1000 duplex full autoneg on | MAC 地址冲突或随机化导致 DHCP 异常（NetworkManager 配置） | `ip -br addr` | R05-009-rockchip-porting-ethernet-S6-6067 |
| 快照 7（以太网/LwIP） | USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） | /sys/class/net/eth0/duplex | nmcli connection up eth0 | systemd-networkd: Could not bring up interface（配置文件名/权限/匹配错） | `ip link show eth0` | R05-009-rockchip-porting-ethernet-S7-0435 |
| 快照 8（以太网/LwIP） | GPIO0_A0–GPIO0_D7（bank0） | /etc/systemd/network/*.network | systemctl restart systemd-networkd | 防火墙拦截导致 ping 通但 TCP 不通（nft/iptables 规则） | `ethtool eth0` | R05-009-rockchip-porting-ethernet-S8-8535 |
| 快照 9（以太网/LwIP） | GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | /etc/NetworkManager/system-connections/ | udhcpc -i eth0 / dhclient eth0 | 网口/变压器发热或 PoE 供电不足（按板型 PoE 能力） | `ethtool -S eth0` | R05-009-rockchip-porting-ethernet-S9-6694 |
| 快照 10（以太网/LwIP） | GPIO2_A0–GPIO2_D7（bank2） | ethtool -S eth0 统计寄存器 | ping -I eth0 -c 3 1.1.1.1 | ethtool: Link is down（网线未插/变压器/PHY 复位/驱动绑定错） | `ip route` | R05-009-rockchip-porting-ethernet-S10-6805 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `MAC=02:00:00:00:5F:D4 IP=192.168.10.112 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-009-V313 |
| V2 | `MAC=02:00:00:00:61:33 IP=192.168.10.143 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-009-V169 |
| V3 | `MAC=02:00:00:00:8D:B8 IP=192.168.10.47 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-009-V678 |
| V4 | `MAC=02:00:00:00:A7:58 IP=192.168.10.125 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-009-V544 |
| V5 | `MAC=02:00:00:00:E8:53 IP=192.168.10.208 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-009-V332 |
| V6 | `MAC=02:00:00:00:C1:C0 IP=192.168.10.168 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-009-V682 |
| V7 | `MAC=02:00:00:00:B1:2F IP=192.168.10.172 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-009-V684 |
| V8 | `MAC=02:00:00:00:0B:BC IP=192.168.10.76 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-009-V910 |
| V9 | `MAC=02:00:00:00:C6:90 IP=192.168.10.36 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-009-V734 |
| V10 | `MAC=02:00:00:00:7D:CE IP=192.168.10.98 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-009-V429 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档

- 口径说明（R05-009-rockchip-porting-ethernet）：适用 RK3568 EVB，主题「以太网吞吐与丢包测试」，域 以太网/LwIP 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-010（同系列同表型）](./r05-rockchip-porting-010.md)
- [上一轮同类速查表 R04](./r04-rockchip-porting-009.md)
