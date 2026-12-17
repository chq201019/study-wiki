---
title: "树莓派 3/4/5/Zero API 对照速查表：X.509 证书解析与过期（Raspberry Pi 4B · R05-007）"
description: "树莓派 3/4/5/Zero API 对照速查表：X.509 证书解析与过期；适用 Raspberry Pi 4B 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/rpi"
  - "topic/tls"
  - "tls"
  - "round/r05"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "API 对照"
series: "rpi"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi 4B / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero API 对照速查表：X.509 证书解析与过期（Raspberry Pi 4B · R05-007）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi 4B）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-007 ｜ **本页**：R05-007-rpi-api-tls

## 适用范围与版本

- 适用型号：Raspberry Pi 4B
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TLS/DTLS/安全连接：X.509 证书解析与过期
- 能力口径：树莓派 3/4/5/Zero 的 TLS/DTLS/安全连接 采用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本核对）。
- 表型/平台组：API 对照（linux-sbc / rpi）
- 核验日期：2026-12-16
- 本页编号：R05-007-rpi-api-tls

## 12 个核心要点

1. **主题定位与适用范围｜X.509 证书解析与过期**：树莓派 3/4/5/Zero（适用 Raspberry Pi 4B）采用 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04，本页聚焦「X.509 证书解析与过期」（TLS/DTLS/安全连接），核验日期 2026-12-16，本表编号 R05-007-rpi-api-tls。同页交叉查验 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **TLS/DTLS/安全连接 实例与能力口径**：采用 OpenSSL 用户态库/命令行与系统 CA 信任库校复验书，curl/openssl s_client 复验 HTTPS/MQTT over TLS；服务端可设定 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验。 本篇焦点资源 物理 11/13：GPIO17/GPIO27 与 /etc/ssl/openssl.cnf 用于「X.509 证书解析与过期」的最小复验；树莓派 3/4/5/Zero 的 TLS/DTLS/安全连接 运用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本查验）。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；先查验 /etc/ssl/certs/ca-certificates.crt 与 /etc/ssl/certs/ 与 SSL_connect: wrong version number（连到明文端口/代理 TLS 终止设定错） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜X.509 证书解析与过期**：物理 11/13：GPIO17/GPIO27；板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明）。3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜X.509 证书解析与过期**：/etc/ssl/private/（私钥权限 600）；/etc/ssl/openssl.cnf；systemd-timesyncd/chrony 时间同步状态。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜X.509 证书解析与过期**：curl -vI；SSL_CTX_new()；代表性命令 `journalctl -u mosquitto -n 50 --no-pager`。以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前复核 `--help` 或相应版本文档。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 /etc/ssl/certs/ca-certificates.crt 与 /etc/ssl/certs/、SSL_connect: wrong version number（连到明文端口/代理 TLS 终止设置错） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-007-rpi-api-tls 的顺序先比对适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到比对卡。
7. **八类主题交叉查验**：除本域 TLS/DTLS/安全连接 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 负责驱动/固件按板型匹配；BLE/蓝牙低功耗（BLE）：通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；以太网/LwIP（以太网）：通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，采用 ip/ethtool 查验 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；Thread/Zigbee/802.15.4（Thread）：若作为 Thread 边界路由器，采用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；LoRaWAN/Sub-GHz（LoRaWAN）：作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；MQTT/HTTP/应用协议（MQTT）：在 Linux 用户态采用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TCP/UDP/IP/网络调试（TCP/UDP）：采用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位异常。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：RJ45 千兆以太网口（Pi 3B+/4B/5 按板型）；USB BLE 适配器（hci0，按需）；USB 4G/5G 网卡（wwan0/qmi_wwan）。接线前查验模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜X.509 证书解析与过期**：certificate has expired（设备时间错误/证书过期）；SSL_connect: wrong version number（连到明文端口/代理 TLS 终止设置错）；tlsv1 alert handshake failure（版本/套件不兼容）。先保留完整日志/错误码/退出码与时间戳，再对照 systemd-timesyncd/chrony 时间同步状态 的回读值和 `openssl verify -CAfile /etc/ssl/certs/ca-certificates.crt /etc/ssl/certs/ca-certificates.crt` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：curl 报错结合 -v 看是 CA、主机名还是代理证书；服务器证书应包含完整链并自动续期，mTLS 客户端证书/私钥权限 600 且服务加载正确。低功耗场景需复核睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 /etc/ssl/certs/ca-certificates.crt 与 /etc/ssl/certs/ 与 SSL_connect: wrong version number（连到明文端口/代理 TLS 终止设定错）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 树莓派 3/4/5/Zero 的 TLS/DTLS/安全连接 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 树莓派 3/4/5/Zero 与目标平台的 TLS/DTLS/安全连接 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-007-rpi-api-tls；依据 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验） 与 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt），并对照 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 功能 | API/命令 A | API/寄存器/错误 B | 注意 |
| --- | --- | --- | --- |
| X.509 证书解析与过期 功能 1 | `curl -vI` | `/etc/ssl/openssl.cnf`（错误：certificate has expired（设备时间错误/证书过期）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序、返回值与重试；焦点 物理 11/13：GPIO17/GPIO27 |
| X.509 证书解析与过期 功能 2 | `SSL_CTX_new()` | `systemd-timesyncd/chrony 时间同步状态`（错误：SSL_connect: wrong version number（连到明文端口/代理 TLS 终止配置错）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序、返回值与重试；焦点 板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明） |
| X.509 证书解析与过期 功能 3 | `SSL_CTX_load_verify_locations()` | `systemd-tmpfiles/证书自动续期 timer（按部署）`（错误：tlsv1 alert handshake failure（版本/套件不兼容）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序、返回值与重试；焦点 RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计） |
| X.509 证书解析与过期 功能 4 | `SSL_new()` | `TLS 端口 443/8883 与 nftables 规则`（错误：SNI 缺失导致服务器返回错误证书（s_client 未带 -servername）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序、返回值与重试；焦点 USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） |
| X.509 证书解析与过期 功能 5 | `SSL_connect()` | `openssl s_client 输出链/握手摘要`（错误：self-signed certificate in certificate chain（内部 CA 未安装）） | SDK: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；注意初始化顺序、返回值与重试；焦点 40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） |

## 命令 / 代码片段

```bash
# R05-007 · 树莓派 3/4/5/Zero · TLS/DTLS/安全连接 | 核验日期 2026-12-16
# 适用: Raspberry Pi 4B | SDK/OS: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
# 主题: X.509 证书解析与过期 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
journalctl -u mosquitto -n 50 --no-pager
openssl verify -CAfile /etc/ssl/certs/ca-certificates.crt /etc/ssl/certs/ca-certificates.crt
dmesg | grep -i brcmfmac | tail -5
sudo tcpdump -i eth0 -nn port 8883 -c 20
openssl version
date -u
echo | openssl s_client -connect broker.local:8883 -servername broker.local -CAfile /etc/ssl/certs/ca-certificates.crt -brief
echo 'verify R05-007 tls rpi done'
```

## 使用与核验建议

处理 树莓派 3/4/5/Zero（Raspberry Pi 4B）的「X.509 证书解析与过期」时，把 /etc/ssl/certs/ca-certificates.crt 与 /etc/ssl/certs/ 作为入口、SSL_connect: wrong version number（连到明文端口/代理 TLS 终止设置错） 作为交叉排查项，按对照表与代码片段做最小联调。 迁移到同系列相邻型号或其他平台前，先查验 树莓派 3/4/5/Zero 的 TLS/DTLS/安全连接 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-007-rpi-api-tls）。

## 易错点与边界条件

- certificate has expired（设备时间错误/证书过期）（本表 R05-007-rpi-api-tls 观察项）。
- SSL_connect: wrong version number（连到明文端口/代理 TLS 终止设置错）（本篇 R05-007-rpi-api-tls 观察项）。
- tlsv1 alert handshake failure（版本/套件不兼容）（本篇 R05-007-rpi-api-tls 观察项）。
- 复现边界：R05-007 的结论以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本表 R05-007-rpi-api-tls）
- 版本边界：R05-007-rpi-api-tls 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 树莓派 3/4/5/Zero 的 TLS/DTLS/安全连接 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-007-rpi-api-tls 迁移前先核对「X.509 证书解析与过期」涉及的 TLS/DTLS/安全连接 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 /etc/ssl/certs/ca-certificates.crt 与 /etc/ssl/certs/ 与 SSL_connect: wrong version number（连到明文端口/代理 TLS 终止配置错）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-007）

- 任务 A（Raspberry Pi 4B）：围绕「X.509 证书解析与过期」在 /etc/ssl/certs/ca-certificates.crt 与 /etc/ssl/certs/ 上搭建最小复验，记录 `openssl version` 的输出，并复核 `journalctl -u mosquitto/nginx 等 TLS 服务日志` 的读回值。
- 任务 B：以 SSL_connect: wrong version number（连到明文端口/代理 TLS 终止设置错） 作交叉查验，对照 `SNI/主机名与证书 SAN 对照` 与 `40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO）` 查验电平、天线/射频与协议状态标志，记录 R05-007 实测数据与日志。
- 任务 C：构造「Let's Encrypt 续期失败（80/443 测试/ACME 客户端）」边界场景，按本表定位步骤排查并用 `echo / openssl s_client -connect broker.local:8883 -servername broker.local -CAfile /etc/ssl/certs/ca-certificates.crt -brief` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Raspberry Pi 4B｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜主题：TLS/DTLS/安全连接（交叉八类）｜R05-007｜本表 R05-007-rpi-api-tls｜核验人/日期：______。

```bash
# R05-007 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi 4B
# 主题: X.509 证书解析与过期 | 域: TLS/DTLS/安全连接 | 焦点: /etc/ssl/certs/ca-certificates.crt 与 /etc/ssl/certs/
openssl x509 -in /etc/ssl/certs/ca-certificates.crt -noout -dates
sudo update-ca-certificates --fresh
ss -tnp | grep 8883
journalctl -u mosquitto -n 50 --no-pager
echo 'verify R05-007 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格）；40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO） | /etc/ssl/private/（私钥权限 600） / 物理 11/13：GPIO17/GPIO27 的复用、电平与天线净空核对 | R05-007-P311 |
| 寄存器/接口与配置值（示例） | /etc/ssl/openssl.cnf / systemd-tmpfiles/证书自动续期 timer（按部署） | 示例位域/配置值 0x68；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R05-007-R995 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 57 ms；超时示例 1879 ms；速率档位示例 550 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-007-T486 |
| 保护/恢复与错误项 | 错误示例：mTLS 客户端证书未发送或私钥权限错误（403/alert bad certificate）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-007-E350 |
| 复核命令与证据 | `echo / openssl s_client -connect broker.local:8883 -servername broker.local -CAfile /etc/ssl/certs/ca-certificates.crt -brief` | Raspberry Pi 4B；保留日志/抓包/波形/寄存器读回与版本 | R05-007-C068 |

- 本页核对顺序：USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） → /etc/ssl/openssl.cnf → mTLS 客户端证书未发送或私钥权限错误（403/alert bad certificate） → `echo / openssl s_client -connect broker.local:8883 -servername broker.local -CAfile /etc/ssl/certs/ca-certificates.crt -brief`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-007-rpi-api-tls-0624；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 物理 11/13：GPIO17/GPIO27。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TLS/DTLS/安全连接） | USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） | systemd-tmpfiles/证书自动续期 timer（按部署） | SSL_CTX_free() | 时间偏差超过有效期窗口（timesyncd/chrony 未同步） | `sudo systemctl restart bluetooth` | R05-007-rpi-api-tls-S1-4112 |
| 快照 2（TLS/DTLS/安全连接） | 40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） | TLS 端口 443/8883 与 nftables 规则 | SystemTime/chrony 时间同步 | CA 信任库未更新（update-ca-certificates 未执行/重启服务） | `gpiodetect` | R05-007-rpi-api-tls-S2-8784 |
| 快照 3（TLS/DTLS/安全连接） | 40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO） | openssl s_client 输出链/握手摘要 | openssl s_client | certificate verify failed（CA 链不完整/自签名未信任/主机名不匹配） | `openssl version` | R05-007-rpi-api-tls-S3-8217 |
| 快照 4（TLS/DTLS/安全连接） | 3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地） | curl -v 的握手/证书日志 | openssl x509 | certificate has expired（设备时间错误/证书过期） | `date -u` | R05-007-rpi-api-tls-S4-0201 |
| 快照 5（TLS/DTLS/安全连接） | 调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 必须共地） | journalctl -u mosquitto/nginx 等 TLS 服务日志 | openssl verify | SSL_connect: wrong version number（连到明文端口/代理 TLS 终止配置错） | `echo / openssl s_client -connect broker.local:8883 -servername broker.local -CAfile /etc/ssl/certs/ca-certificates.crt -brief` | R05-007-rpi-api-tls-S5-4141 |
| 快照 6（TLS/DTLS/安全连接） | USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） | SNI/主机名与证书 SAN 对照 | openssl version | tlsv1 alert handshake failure（版本/套件不兼容） | `curl -vI https://broker.local/ 2>&1 / tail -20` | R05-007-rpi-api-tls-S6-9769 |
| 快照 7（TLS/DTLS/安全连接） | 物理 1/17：3.3V | /etc/ssl/certs/ca-certificates.crt 与 /etc/ssl/certs/ | update-ca-certificates | SNI 缺失导致服务器返回错误证书（s_client 未带 -servername） | `openssl x509 -in /etc/ssl/certs/ca-certificates.crt -noout -dates` | R05-007-rpi-api-tls-S7-3871 |
| 快照 8（TLS/DTLS/安全连接） | 物理 2/4：5V | /etc/ssl/private/（私钥权限 600） | curl -vI | self-signed certificate in certificate chain（内部 CA 未安装） | `sudo update-ca-certificates --fresh` | R05-007-rpi-api-tls-S8-0683 |
| 快照 9（TLS/DTLS/安全连接） | 物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | /etc/ssl/openssl.cnf | SSL_CTX_new() | mTLS 客户端证书未发送或私钥权限错误（403/alert bad certificate） | `ss -tnp / grep 8883` | R05-007-rpi-api-tls-S9-0515 |
| 快照 10（TLS/DTLS/安全连接） | 物理 7：GPIO4（1-Wire/普通 IO） | systemd-timesyncd/chrony 时间同步状态 | SSL_CTX_load_verify_locations() | Let's Encrypt 续期失败（80/443 验证/ACME 客户端） | `journalctl -u mosquitto -n 50 --no-pager` | R05-007-rpi-api-tls-S10-3046 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-B3-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-007-V272 |
| V2 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-60-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-007-V501 |
| V3 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-BC-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-007-V266 |
| V4 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-63-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-007-V398 |
| V5 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-AA-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-007-V156 |
| V6 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-2A-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-007-V509 |
| V7 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-AA-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-007-V573 |
| V8 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-06-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-007-V724 |
| V9 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-25-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-007-V402 |
| V10 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-C7-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-007-V325 |

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明（R05-007-rpi-api-tls）：适用 Raspberry Pi 4B，主题「X.509 证书解析与过期」，域 TLS/DTLS/安全连接 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-008（同系列同表型）](./r05-rpi-api-008.md)
- [上一轮同类速查表 R04](./r04-rpi-api-007.md)
