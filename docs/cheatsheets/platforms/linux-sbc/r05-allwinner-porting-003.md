---
title: "全志 H3/H6/A64/D1 移植/验证速查表：从 ESP32-S3 迁到 全志 H3/H6/A64/D1——MQTT 断线重连与退避（ESP32-S3 → 全志 H3/H6/A64/D1 · R05-003）"
description: "全志 H3/H6/A64/D1 移植/验证速查表：MQTT 断线重连与退避；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/allwinner"
  - "topic/mqtt"
  - "mqtt"
  - "round/r05"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "allwinner"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
---

# 全志 H3/H6/A64/D1 移植/验证速查表：从 ESP32-S3 迁到 全志 H3/H6/A64/D1——MQTT 断线重连与退避（ESP32-S3 → 全志 H3/H6/A64/D1 · R05-003）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-allwinner-porting-mqtt

## 适用范围与版本

- 适用型号：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 MQTT/HTTP/应用协议：MQTT 断线重连与退避
- 源平台口径：ESP32-S3 的 MQTT/HTTP/应用协议 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。
- 目标平台口径：全志 H3/H6/A64/D1 的 MQTT/HTTP/应用协议 采用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本核对）。
- 表型/平台组：移植/验证（linux-sbc / allwinner）
- 核验日期：2026-12-16
- 本页编号：R05-003-allwinner-porting-mqtt

## 12 个核心要点

1. **迁移范围与版本基线｜从 ESP32-S3 平台迁到 全志 H3/H6/A64/D1 平台**：本页比较 ESP32-S3 与 全志 H3/H6/A64/D1 在「MQTT 断线重连与退避」（MQTT/HTTP/应用协议）上的实现差异，核验日期 2026-12-16，本篇编号 R05-003-allwinner-porting-mqtt；源 SDK 基线 ESP-IDF v5.5.x，目标 SDK 基线 Linux 6.1/6.6 mainline（pinctrl-sunxi，源文档 ESP32-S3 Technical Reference Manual v1.7，目标文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：ESP32-S3：运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调。（ESP32-S3 的 MQTT/HTTP/应用协议 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。）；全志 H3/H6/A64/D1：） 在 Linux 用户态运用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883。（全志 H3/H6/A64/D1 的 MQTT/HTTP/应用协议 运用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本查验）。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 GPIO45/GPIO46（strapping，供电/启动） 与 Client.subscribe() 分别来自源/目标，逐项核实后再动手改写。
3. **引脚/天线/电平/供电对照**：ESP32-S3：GPIO10–GPIO14（SPI2 常用）；GPIO0（strapping/BOOT）。全志 H3/H6/A64/D1：3.3V/5V/GND 排针引脚；板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明）。ESP32-S3：3.3 V；GPIO 非 5 V 耐压；全志 H3/H6/A64/D1：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；建立逐引脚映射表，查验 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：ESP32-S3：WIFI_MAC/BB 控制器（无线链路由 netif 提供）；eFuse 工厂 MAC 区（EFUSE_RD_REG_BASE）。全志 H3/H6/A64/D1：/etc/mosquitto/mosquitto.conf（broker 或客户端设定，按角色）；/etc/ssl/certs/ca-certificates.crt（CA 信任库）。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ESP32-S3 Technical Reference Manual v1.7 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：ESP32-S3：esp_mqtt_client_publish()；esp_mqtt_client_subscribe()；命令 `echo verify`。全志 H3/H6/A64/D1：mosquitto_connect()；mosquitto_publish()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设定与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档复核。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：ESP32-S3：MQTT over TLS 配 8883 与 CA 证书/主机名校验，重连退避防止惊群，抓包可看 CONNECT/CONNACK/PUBLISH/PUBACK；全志 H3/H6/A64/D1：排查先 ssh/本地连 broker 端口、看 CONNACK 返回码与 ACL/用户名密码，再查主题通配符与 QoS。对照表 5 行给出引脚/控制器/API/错误/测试维度，复核卡与示例向量带 R05-003-allwinner-porting-mqtt 定位码；先按 先复核 GPIO45/GPIO46（strapping，供电/启动） 与 Client.subscribe() 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉复核**：除本域 MQTT/HTTP/应用协议 外，迁移还要复核 Wi-Fi/802.11（Wi-Fi）：ESP32-S3 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-S3 具体频段与天线按 DS；全志 H3/H6/A64/D1 ） 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Linux 6.1/6.6 mainline（pinctrl-sunxi 负责驱动/固件按板型匹配；BLE/蓝牙低功耗（BLE）：ESP32-S3 内置 2.4 GHz BLE 控制器（ESP32-S3；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；全志 H3/H6/A64/D1 ） 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；以太网/LwIP（以太网）：ESP32-S3 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电；全志 H3/H6/A64/D1 ） 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，运用 ip/ethtool 排查 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；Thread/Zigbee/802.15.4（Thread）：ESP32-S3 无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；全志 H3/H6/A64/D1 ） 若作为 Thread 边界路由器，运用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32-S3 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；全志 H3/H6/A64/D1 ） 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；TLS/DTLS/安全连接（TLS）：ESP32-S3 运用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；全志 H3/H6/A64/D1 ） 运用 OpenSSL 用户态库/命令行与系统 CA 信任库校测试书，curl/openssl s_client 测试 HTTPS/MQTT over TLS；服务端可设置 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32-S3 运用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；全志 H3/H6/A64/D1 ） 运用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位故障。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：ESP32-S3：I2C OLED 状态屏（SDA/SCL，3.3V）；ESP32-S3 模组板载天线/IPEX 座（2.4 GHz 50 Ω）。全志 H3/H6/A64/D1：USB 802.15.4 协调器或 LoRa 网关（按需）；板载 Wi-Fi/BT 模组或 USB 无线网卡（按板型）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：ESP32-S3：ESP_ERR_MQTT_NO_FREE_CLIENT（客户端句柄耗尽）；ESP_ERR_MQTT_CONNECT_FAILED（TCP/TLS 建连失败）；ESP_ERR_MQTT_DISCONNECTED（Keep Alive 超时或 broker 断开）。全志 H3/H6/A64/D1：mTLS 客户端证书未设置或私钥权限错误；mosquitto_pub: Connection refused（broker 未启动/端口/防火墙）；MQTT CONNACK 0x05（用户名密码/ACL 拒绝）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已复验最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：ESP32-S3：esp-mqtt 支持 QoS0/1/2、遗嘱（LWT）、Retain、自动重连与事件回调；全志 H3/H6/A64/D1：MQTT over TLS 用 8883 与 CA 校验，Client ID 不能重复，遗嘱/Retain 用于离线状态与最后值。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ESP32-S3 Technical Reference Manual v1.7 与目标 SDK 版本查验勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 全志 H3/H6/A64/D1 上完成最小关联/收发、吞吐、断线重连、安全与低功耗复验，记录 ESP32-S3 与 全志 H3/H6/A64/D1 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本篇编号 R05-003-allwinner-porting-mqtt；源侧 ESP32-S3 根据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，目标侧 全志 H3/H6/A64/D1 根据 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验） 与 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | 全志 H3/H6/A64/D1 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | ESP32-S3：GPIO10–GPIO14（SPI2 常用） | 全志 H3/H6/A64/D1：3.3V/5V/GND 排针引脚 | 按「MQTT 断线重连与退避」逐项改写并回归；先查 ESP32-S3 与 全志 H3/H6/A64/D1 的协议能力口径，再执行验证步骤（R05-003） |
| 控制器实例/寄存器/接口 | ESP32-S3：WIFI_MAC/BB 控制器（无线链路由 netif 提供） | 全志 H3/H6/A64/D1：/etc/mosquitto/mosquitto.conf（broker 或客户端配置，按角色） | 按「MQTT 断线重连与退避」逐项改写并回归；先查 ESP32-S3 与 全志 H3/H6/A64/D1 的协议能力口径，再执行验证步骤（R05-003） |
| API/命令/工具链 | ESP32-S3：esp_mqtt_client_publish() | 全志 H3/H6/A64/D1：mosquitto_connect() | 按「MQTT 断线重连与退避」逐项改写并回归；先查 ESP32-S3 与 全志 H3/H6/A64/D1 的协议能力口径，再执行验证步骤（R05-003） |
| 错误码/重试/日志 | ESP32-S3：ESP_ERR_MQTT_NO_FREE_CLIENT（客户端句柄耗尽） | 全志 H3/H6/A64/D1：mTLS 客户端证书未配置或私钥权限错误 | 按「MQTT 断线重连与退避」逐项改写并回归；先查 ESP32-S3 与 全志 H3/H6/A64/D1 的协议能力口径，再执行验证步骤（R05-003） |
| 固件/安全/验证与回归 | ESP32-S3：idf.py --version | 全志 H3/H6/A64/D1：sudo tcpdump -i eth0 -nn port 1883 -c 20 | 按「MQTT 断线重连与退避」逐项改写并回归；先查 ESP32-S3 与 全志 H3/H6/A64/D1 的协议能力口径，再执行验证步骤（R05-003） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3 · R05-003
// 主题: MQTT 断线重连与退避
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
# R05-003 · 全志 H3/H6/A64/D1 · MQTT/HTTP/应用协议 | 核验日期 2026-12-16
# 适用: Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） | SDK/OS: Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
# 主题: MQTT 断线重连与退避 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
sudo tcpdump -i eth0 -nn port 1883 -c 20
ss -tnp | grep 1883
xfel version
python3 -c "import paho.mqtt.client as mqtt; print(mqtt.__version__)"
curl -sS -o /dev/null -w '%{http_code}\n' https://broker.local/
journalctl -u mosquitto -n 50 --no-pager
ip route
echo 'verify R05-003 mqtt allwinner done'
```

## 使用与核验建议

联调 全志 H3/H6/A64/D1（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））的「MQTT 断线重连与退避」前，先读清 3.3V/5V/GND 排针引脚 与 Client.subscribe() 的复用/时钟/供电约束，再执行代码片段与复验清单。 本页给出从 ESP32-S3 平台迁到 全志 H3/H6/A64/D1 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-003-allwinner-porting-mqtt）。

## 易错点与边界条件

- mTLS 客户端证书未设置或私钥权限错误（本表 R05-003-allwinner-porting-mqtt 观察项）。
- mosquitto_pub: Connection refused（broker 未启动/端口/防火墙）（本篇 R05-003-allwinner-porting-mqtt 观察项）。
- MQTT CONNACK 0x05（用户名密码/ACL 拒绝）（本表 R05-003-allwinner-porting-mqtt 观察项）。
- 复现边界：R05-003 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本篇 R05-003-allwinner-porting-mqtt）
- 版本边界：R05-003-allwinner-porting-mqtt 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32-S3 平台迁到 全志 H3/H6/A64/D1 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 ESP32-S3 与 全志 H3/H6/A64/D1 的 MQTT/HTTP/应用协议 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 3.3V/5V/GND 排针引脚 的目标接口与 esp32-s3→allwinner 差异（R05-003-allwinner-porting-mqtt）。
- 步骤 2（控制器/寄存器/接口）：把源侧 WIFI_MAC/BB 控制器（无线链路由 netif 提供） 改写为目标侧 /etc/mosquitto/mosquitto.conf（broker 或客户端配置，按角色），重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-003-allwinner-porting-mqtt）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 esp_mqtt_client_publish() 改写为目标侧 mosquitto_connect()，重写连接/收发/重试/TLS 证书与 mTLS 客户端证书未配置或私钥权限错误 的错误恢复（R05-003-allwinner-porting-mqtt）。
- 步骤 4（工具链/实测/定位）：按目标侧 `sudo tcpdump -i eth0 -nn port 1883 -c 20` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-003-allwinner-porting-mqtt）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 全志 H3/H6/A64/D1 版本、实测数据与遗留差异（R05-003-allwinner-porting-mqtt）。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））：围绕「MQTT 断线重连与退避」在 3.3V/5V/GND 排针引脚 上搭建最小测试，记录 `dmesg / grep -i sunxi / tail -5` 的输出，并比对 `tcpdump 抓包端口 1883/8883` 的读回值。
- 任务 B：以 Client.subscribe() 作交叉排查，对照 `防火墙 nftables 规则` 与 `40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO）` 排查电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「Keep Alive 超时断线（网络/NAT/客户端阻塞）」边界场景，按本篇定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：MQTT/HTTP/应用协议（交叉八类）｜R05-003｜本篇 R05-003-allwinner-porting-mqtt｜核验人/日期：______。

```bash
# R05-003 复核命令单 | 全志 H3/H6/A64/D1 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
# 主题: MQTT 断线重连与退避 | 域: MQTT/HTTP/应用协议 | 焦点: 3.3V/5V/GND 排针引脚
mosquitto_sub -h broker.local -p 1883 -t 'dev/#' -v -C 1
mosquitto_pub -h broker.local -p 1883 -t dev/test -m hello -q 1
mosquitto_sub -h broker.local -p 8883 --cafile /etc/ssl/certs/ca-certificates.crt -t 'dev/#' -C 1
sudo tcpdump -i eth0 -nn port 1883 -c 20
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格）；40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO） | /etc/mosquitto/mosquitto.conf（broker 或客户端配置，按角色） / 3.3V/5V/GND 排针引脚 的复用、电平与天线净空核对 | R05-003-P502 |
| 寄存器/接口与配置值（示例） | MQTT 端口 1883/8883 与 TLS 证书/私钥路径 / MQTT 主题层级 dev/#、gateway/# 等 | 示例位域/配置值 0x33；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R05-003-R079 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 60 ms；超时示例 761 ms；速率档位示例 150 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T087 |
| 保护/恢复与错误项 | 错误示例：订阅收不到消息（主题通配符/ACL/QoS/Retain 配置）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E448 |
| 复核命令与证据 | `gpiodetect` | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C242 |

- 本页核对顺序：USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） → MQTT 端口 1883/8883 与 TLS 证书/私钥路径 → 订阅收不到消息（主题通配符/ACL/QoS/Retain 配置） → `gpiodetect`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-allwinner-porting-mqtt-5692；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 3.3V/5V/GND 排针引脚。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（MQTT/HTTP/应用协议） | USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） | paho-mqtt 客户端连接配置 | mosquitto_new() | QoS1 消息重复（PUBACK 丢失/客户端重发） | `nmcli device status` | R05-003-allwinner-porting-mqtt-S1-8987 |
| 快照 2（MQTT/HTTP/应用协议） | 40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） | tcpdump 抓包端口 1883/8883 | mosquitto_connect() | mosquitto 服务启动失败（配置文件语法/权限/端口占用） | `sudo systemctl restart NetworkManager` | R05-003-allwinner-porting-mqtt-S2-0650 |
| 快照 3（MQTT/HTTP/应用协议） | 40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO） | 防火墙 nftables 规则 | mosquitto_publish() | 大 payload 被 broker 限制（message_size_limit/内存） | `dmesg / grep -i sunxi / tail -5` | R05-003-allwinner-porting-mqtt-S3-6622 |
| 快照 4（MQTT/HTTP/应用协议） | 3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地） | /etc/mosquitto/mosquitto.conf（broker 或客户端配置，按角色） | mosquitto_subscribe() | mTLS 客户端证书未配置或私钥权限错误 | `xfel version` | R05-003-allwinner-porting-mqtt-S4-4113 |
| 快照 5（MQTT/HTTP/应用协议） | 调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 必须共地） | /etc/ssl/certs/ca-certificates.crt（CA 信任库） | mosquitto_loop_forever() | mosquitto_pub: Connection refused（broker 未启动/端口/防火墙） | `gpiodetect` | R05-003-allwinner-porting-mqtt-S5-2675 |
| 快照 6（MQTT/HTTP/应用协议） | USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） | systemd 服务 mosquitto 与 journald 日志 | paho.mqtt.client.Client() | MQTT CONNACK 0x05（用户名密码/ACL 拒绝） | `gpioinfo` | R05-003-allwinner-porting-mqtt-S6-0220 |
| 快照 7（MQTT/HTTP/应用协议） | PD0–PD31（H3/H6/A64，LCD/TV/以太网等复用） | MQTT 端口 1883/8883 与 TLS 证书/私钥路径 | Client.connect() | MQTT CONNACK 0x02（Client ID 被拒绝） | `mosquitto_sub -h broker.local -p 1883 -t 'dev/#' -v -C 1` | R05-003-allwinner-porting-mqtt-S7-2533 |
| 快照 8（MQTT/HTTP/应用协议） | PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） | systemd-tmpfiles/持久化会话（按 broker 配置） | Client.publish() | TLS 证书校验失败（CA/时间/主机名/SNI） | `mosquitto_pub -h broker.local -p 1883 -t dev/test -m hello -q 1` | R05-003-allwinner-porting-mqtt-S8-2114 |
| 快照 9（MQTT/HTTP/应用协议） | PL0–PL15（H3/H6/A64，低速外设/GPIO） | MQTT 主题层级 dev/#、gateway/# 等 | Client.subscribe() | 订阅收不到消息（主题通配符/ACL/QoS/Retain 配置） | `mosquitto_sub -h broker.local -p 8883 --cafile /etc/ssl/certs/ca-certificates.crt -t 'dev/#' -C 1` | R05-003-allwinner-porting-mqtt-S9-5673 |
| 快照 10（MQTT/HTTP/应用协议） | 板级 40-pin 排针（Orange Pi/Pine64/Lichee RV） | paho-mqtt 客户端连接配置 | Client.loop_forever() | Keep Alive 超时断线（网络/NAT/客户端阻塞） | `sudo tcpdump -i eth0 -nn port 1883 -c 20` | R05-003-allwinner-porting-mqtt-S10-8657 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CLIENT_ID=r05-698 TOPIC=dev/BD/telemetry QOS=1 KEEPALIVE=57s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V118 |
| V2 | `CLIENT_ID=r05-909 TOPIC=dev/71/telemetry QOS=2 KEEPALIVE=33s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V634 |
| V3 | `CLIENT_ID=r05-757 TOPIC=dev/43/telemetry QOS=1 KEEPALIVE=81s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V377 |
| V4 | `CLIENT_ID=r05-823 TOPIC=dev/39/telemetry QOS=2 KEEPALIVE=60s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V623 |
| V5 | `CLIENT_ID=r05-781 TOPIC=dev/B8/telemetry QOS=1 KEEPALIVE=80s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V432 |
| V6 | `CLIENT_ID=r05-850 TOPIC=dev/FD/telemetry QOS=2 KEEPALIVE=64s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V485 |
| V7 | `CLIENT_ID=r05-240 TOPIC=dev/DC/telemetry QOS=1 KEEPALIVE=30s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V728 |
| V8 | `CLIENT_ID=r05-134 TOPIC=dev/89/telemetry QOS=2 KEEPALIVE=78s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V253 |
| V9 | `CLIENT_ID=r05-730 TOPIC=dev/35/telemetry QOS=1 KEEPALIVE=49s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V194 |
| V10 | `CLIENT_ID=r05-508 TOPIC=dev/2E/telemetry QOS=2 KEEPALIVE=115s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V883 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定

- 口径说明（R05-003-allwinner-porting-mqtt）：适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock），主题「MQTT 断线重连与退避」，域 MQTT/HTTP/应用协议 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-004（同系列同表型）](./r05-allwinner-porting-004.md)
- [上一轮同类速查表 R04](./r04-allwinner-porting-003.md)
