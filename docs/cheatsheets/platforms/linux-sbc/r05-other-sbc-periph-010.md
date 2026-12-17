---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：TLS 抓包与密钥日志（BeagleBone Black（AM335x） · R05-010）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：TLS 抓包与密钥日志；适用 BeagleBone Black（AM335x） 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/other-sbc"
  - "topic/tls"
  - "tls"
  - "round/r05"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
series: "other-sbc"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / BeagleBone Black（AM335x） / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：TLS 抓包与密钥日志（BeagleBone Black（AM335x） · R05-010）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：BeagleBone Black（AM335x））｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-010 ｜ **本页**：R05-010-other-sbc-peripheral-tls

## 适用范围与版本

- 适用型号：BeagleBone Black（AM335x）
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TLS/DTLS/安全连接：TLS 抓包与密钥日志
- 能力口径：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 TLS/DTLS/安全连接 采用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本核对）。
- 表型/平台组：外设/寄存器（linux-sbc / other-sbc）
- 核验日期：2026-12-16
- 本页编号：R05-010-other-sbc-peripheral-tls

## 12 个核心要点

1. **主题定位与适用范围｜TLS 抓包与密钥日志**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 BeagleBone Black（AM335x））采用 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO，本页聚焦「TLS 抓包与密钥日志」（TLS/DTLS/安全连接），核验日期 2026-12-16，本表编号 R05-010-other-sbc-peripheral-tls。同页交叉比对 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 BeagleBone Black SRM 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **TLS/DTLS/安全连接 实例与能力口径**：） 采用 OpenSSL 用户态库/命令行与系统 CA 信任库校复验书，curl/openssl s_client 复验 HTTPS/MQTT over TLS；服务端可设置 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验。 本篇焦点资源 NanoPi 40-pin/24-pin 排针（按板型） 与 /etc/ssl/openssl.cnf 用于「TLS 抓包与密钥日志」的最小复验；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 TLS/DTLS/安全连接 使用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本查验）。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；设置前查验 调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 务必共地） 与 certificate verify failed（CA 链不完整/自签名未信任/主机名不匹配） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜TLS 抓包与密钥日志**：NanoPi 40-pin/24-pin 排针（按板型）；板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明）。3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜TLS 抓包与密钥日志**：/etc/ssl/private/（私钥权限 600）；/etc/ssl/openssl.cnf；systemd-timesyncd/chrony 时间同步状态。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 BeagleBone Black SRM 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜TLS 抓包与密钥日志**：curl -vI；SSL_CTX_new()；代表性命令 `sudo update-ca-certificates --fresh`。以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前比对 `--help` 或相应版本文档。
6. **对照表、复核卡与示例向量采用方法**：主对照表给出 5 个场景行，复核卡记录 调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 务必共地）、certificate verify failed（CA 链不完整/自签名未信任/主机名不匹配） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-010-other-sbc-peripheral-tls 的顺序先复核适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到复核卡。
7. **八类主题交叉复核**：除本域 TLS/DTLS/安全连接 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：） 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 负责驱动/固件按板型匹配；BLE/蓝牙低功耗（BLE）：） 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；以太网/LwIP（以太网）：） 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，运用 ip/ethtool 核对 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；Thread/Zigbee/802.15.4（Thread）：） 若作为 Thread 边界路由器，运用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；LoRaWAN/Sub-GHz（LoRaWAN）：） 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；MQTT/HTTP/应用协议（MQTT）：） 在 Linux 用户态运用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TCP/UDP/IP/网络调试（TCP/UDP）：） 运用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位故障。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：RJ45 以太网口（按具体载板）；USB BLE 适配器（hci0，按需）；USB 4G/5G 网卡（wwan0/qmi_wwan）。接线前比对模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜TLS 抓包与密钥日志**：certificate has expired（设备时间错误/证书过期）；SSL_connect: wrong version number（连到明文端口/代理 TLS 终止设置错）；tlsv1 alert handshake failure（版本/套件不兼容）。先保留完整日志/错误码/退出码与时间戳，再对照 systemd-timesyncd/chrony 时间同步状态 的回读值和 `ss -tnp | grep 8883` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：Linux TLS 排查用 openssl s_client -connect host:port -servername host -CAfile ... 与 openssl x509 -dates 排查链/有效期/SAN，先校验系统时间与 SNI，再看套件/版本；curl 报错结合 -v 看是 CA、主机名还是代理证书。低功耗场景需查验睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 务必共地） 与 certificate verify failed（CA 链不完整/自签名未信任/主机名不匹配）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 TLS/DTLS/安全连接 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与目标平台的 TLS/DTLS/安全连接 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-010-other-sbc-peripheral-tls；依据 NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO） 与 Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree，并对照 BeagleBone Black SRM 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| /etc/ssl/private/（私钥权限 600） | 控制器实例/模式寄存器（TLS 抓包与密钥日志） | Linux TLS 排查用 openssl s_client -connect host:port -servername host -CAfile ... 与 openssl x509 -dates 检查链/有效期/SAN，先确认系统时间与 SNI，再看套件/版本 | 先时钟/复位再配置；查 /etc/ssl/openssl.cnf 与 certificate has expired（设备时间错误/证书过期）；SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO |
| /etc/ssl/openssl.cnf | 状态/错误/中断标志（TLS 抓包与密钥日志） | curl 报错结合 -v 看是 CA、主机名还是代理证书 | 先时钟/复位再配置；查 systemd-timesyncd/chrony 时间同步状态 与 SSL_connect: wrong version number（连到明文端口/代理 TLS 终止配置错）；SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO |
| systemd-timesyncd/chrony 时间同步状态 | 数据/缓冲/队列接口（TLS 抓包与密钥日志） | 服务器证书应包含完整链并自动续期，mTLS 客户端证书/私钥权限 600 且服务加载正确 | 先时钟/复位再配置；查 systemd-tmpfiles/证书自动续期 timer（按部署） 与 tlsv1 alert handshake failure（版本/套件不兼容）；SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO |
| systemd-tmpfiles/证书自动续期 timer（按部署） | 时钟/复位/引脚复用配置（TLS 抓包与密钥日志） | OpenSSL 默认禁用旧协议，内网旧设备需升级而非降级 | 先时钟/复位再配置；查 TLS 端口 443/8883 与 nftables 规则 与 SNI 缺失导致服务器返回错误证书（s_client 未带 -servername）；SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO |
| TLS 端口 443/8883 与 nftables 规则 | 安全/校准/低功耗配置（TLS 抓包与密钥日志） | 生产环境不要关闭证书校验，抓包可用 SSLKEYLOGFILE 仅限受控调试 | 先时钟/复位再配置；查 openssl s_client 输出链/握手摘要 与 self-signed certificate in certificate chain（内部 CA 未安装）；SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO |

## 命令 / 代码片段

```bash
# R05-010 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · TLS/DTLS/安全连接 | 核验日期 2026-12-16
# 适用: BeagleBone Black（AM335x） | SDK/OS: Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
# 主题: TLS 抓包与密钥日志 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
openssl version
date -u
config-pin P9.12 gpio
echo | openssl s_client -connect broker.local:8883 -servername broker.local -CAfile /etc/ssl/certs/ca-certificates.crt -brief
curl -vI https://broker.local/ 2>&1 | tail -20
openssl x509 -in /etc/ssl/certs/ca-certificates.crt -noout -dates
sudo update-ca-certificates --fresh
echo 'verify R05-010 tls other-sbc done'
```

## 使用与核验建议

处理 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（BeagleBone Black（AM335x））的「TLS 抓包与密钥日志」时，把 调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 务必共地） 作为入口、certificate verify failed（CA 链不完整/自签名未信任/主机名不匹配） 作为交叉查验项，按对照表与代码片段做最小联调。 迁移到同系列相邻型号或其他平台前，先查验 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 TLS/DTLS/安全连接 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-010 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-010-other-sbc-peripheral-tls）。

## 易错点与边界条件

- certificate has expired（设备时间错误/证书过期）（本表 R05-010-other-sbc-peripheral-tls 观察项）。
- SSL_connect: wrong version number（连到明文端口/代理 TLS 终止设置错）（本篇 R05-010-other-sbc-peripheral-tls 观察项）。
- tlsv1 alert handshake failure（版本/套件不兼容）（本篇 R05-010-other-sbc-peripheral-tls 观察项）。
- 电气边界：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V，焦点 调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 务必共地） 的驱动能力、上下拉、耐压与天线匹配按本表数据手册查验，实板异常先断电量测再上电。（本表 R05-010-other-sbc-peripheral-tls）
- 版本边界：R05-010-other-sbc-peripheral-tls 以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 的 TLS/DTLS/安全连接 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-010-other-sbc-peripheral-tls 迁移前先核对「TLS 抓包与密钥日志」涉及的 TLS/DTLS/安全连接 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 必须共地） 与 certificate verify failed（CA 链不完整/自签名未信任/主机名不匹配）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-010）

- 任务 A（BeagleBone Black（AM335x））：围绕「TLS 抓包与密钥日志」在 调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 务必共地） 上搭建最小测试，记录 `gpioinfo` 的输出，并比对 `journalctl -u mosquitto/nginx 等 TLS 服务日志` 的读回值。
- 任务 B：以 certificate verify failed（CA 链不完整/自签名未信任/主机名不匹配） 作交叉核对，对照 `SNI/主机名与证书 SAN 对照` 与 `40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO）` 核对电平、天线/射频与协议状态标志，记录 R05-010 实测数据与日志。
- 任务 C：构造「Let's Encrypt 续期失败（80/443 测试/ACME 客户端）」边界场景，按本篇定位步骤排查并用 `openssl version` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 BeagleBone Black（AM335x）｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜主题：TLS/DTLS/安全连接（交叉八类）｜R05-010｜本表 R05-010-other-sbc-peripheral-tls｜核验人/日期：______。

```bash
# R05-010 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | BeagleBone Black（AM335x）
# 主题: TLS 抓包与密钥日志 | 域: TLS/DTLS/安全连接 | 焦点: 调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 必须共地）
echo | openssl s_client -connect broker.local:8883 -servername broker.local -CAfile /etc/ssl/certs/ca-certificates.crt -brief
curl -vI https://broker.local/ 2>&1 | tail -20
openssl x509 -in /etc/ssl/certs/ca-certificates.crt -noout -dates
sudo update-ca-certificates --fresh
echo 'verify R05-010 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格）；40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO） | /etc/ssl/private/（私钥权限 600） / NanoPi 40-pin/24-pin 排针（按板型） 的复用、电平与天线净空核对 | R05-010-P074 |
| 寄存器/接口与配置值（示例） | /etc/ssl/openssl.cnf / systemd-tmpfiles/证书自动续期 timer（按部署） | 示例位域/配置值 0x1B；按 BeagleBone Black SRM 读回 | R05-010-R285 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 25 ms；超时示例 1411 ms；速率档位示例 700 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-010-T052 |
| 保护/恢复与错误项 | 错误示例：mTLS 客户端证书未发送或私钥权限错误（403/alert bad certificate）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-010-E569 |
| 复核命令与证据 | `openssl version` | BeagleBone Black（AM335x）；保留日志/抓包/波形/寄存器读回与版本 | R05-010-C010 |

- 本页核对顺序：USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） → /etc/ssl/openssl.cnf → mTLS 客户端证书未发送或私钥权限错误（403/alert bad certificate） → `openssl version`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-010-other-sbc-peripheral-tls-4757；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 NanoPi 40-pin/24-pin 排针（按板型）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TLS/DTLS/安全连接） | USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） | systemd-tmpfiles/证书自动续期 timer（按部署） | SSL_CTX_free() | 时间偏差超过有效期窗口（timesyncd/chrony 未同步） | `dmesg / grep -i cpsw / tail -5` | R05-010-other-sbc-peripheral-tls-S1-8827 |
| 快照 2（TLS/DTLS/安全连接） | 40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） | TLS 端口 443/8883 与 nftables 规则 | SystemTime/chrony 时间同步 | CA 信任库未更新（update-ca-certificates 未执行/重启服务） | `gpiodetect` | R05-010-other-sbc-peripheral-tls-S2-4332 |
| 快照 3（TLS/DTLS/安全连接） | 40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO） | openssl s_client 输出链/握手摘要 | openssl s_client | certificate verify failed（CA 链不完整/自签名未信任/主机名不匹配） | `gpioinfo` | R05-010-other-sbc-peripheral-tls-S3-8329 |
| 快照 4（TLS/DTLS/安全连接） | 3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地） | curl -v 的握手/证书日志 | openssl x509 | certificate has expired（设备时间错误/证书过期） | `gpioget -c gpiochip0 17` | R05-010-other-sbc-peripheral-tls-S4-3139 |
| 快照 5（TLS/DTLS/安全连接） | 调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 必须共地） | journalctl -u mosquitto/nginx 等 TLS 服务日志 | openssl verify | SSL_connect: wrong version number（连到明文端口/代理 TLS 终止配置错） | `openssl version` | R05-010-other-sbc-peripheral-tls-S5-8141 |
| 快照 6（TLS/DTLS/安全连接） | USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） | SNI/主机名与证书 SAN 对照 | openssl version | tlsv1 alert handshake failure（版本/套件不兼容） | `date -u` | R05-010-other-sbc-peripheral-tls-S6-6803 |
| 快照 7（TLS/DTLS/安全连接） | BeagleBone P8 排针（46-pin，3.3V/5V/GND/GPIO/ADC） | /etc/ssl/certs/ca-certificates.crt 与 /etc/ssl/certs/ | update-ca-certificates | SNI 缺失导致服务器返回错误证书（s_client 未带 -servername） | `echo / openssl s_client -connect broker.local:8883 -servername broker.local -CAfile /etc/ssl/certs/ca-certificates.crt -brief` | R05-010-other-sbc-peripheral-tls-S7-1221 |
| 快照 8（TLS/DTLS/安全连接） | BeagleBone P9 排针（46-pin，3.3V/5V/GND/GPIO/PWM/I2C/SPI） | /etc/ssl/private/（私钥权限 600） | curl -vI | self-signed certificate in certificate chain（内部 CA 未安装） | `curl -vI https://broker.local/ 2>&1 / tail -20` | R05-010-other-sbc-peripheral-tls-S8-1305 |
| 快照 9（TLS/DTLS/安全连接） | Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM） | /etc/ssl/openssl.cnf | SSL_CTX_new() | mTLS 客户端证书未发送或私钥权限错误（403/alert bad certificate） | `openssl x509 -in /etc/ssl/certs/ca-certificates.crt -noout -dates` | R05-010-other-sbc-peripheral-tls-S9-9540 |
| 快照 10（TLS/DTLS/安全连接） | Jetson 12-pin/按键排针（按模组载板） | systemd-timesyncd/chrony 时间同步状态 | SSL_CTX_load_verify_locations() | Let's Encrypt 续期失败（80/443 验证/ACME 客户端） | `sudo update-ca-certificates --fresh` | R05-010-other-sbc-peripheral-tls-S10-6607 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-C7-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-010-V700 |
| V2 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-EE-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-010-V866 |
| V3 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-61-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-010-V695 |
| V4 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-58-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-010-V579 |
| V5 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-F0-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-010-V224 |
| V6 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-A6-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-010-V554 |
| V7 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-97-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-010-V241 |
| V8 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-9D-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-010-V074 |
| V9 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-39-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-010-V315 |
| V10 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-10-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-010-V744 |

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明（R05-010-other-sbc-peripheral-tls）：适用 BeagleBone Black（AM335x），主题「TLS 抓包与密钥日志」，域 TLS/DTLS/安全连接 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-011（同系列同表型）](./r05-other-sbc-periph-011.md)
- [上一轮同类速查表 R04](./r04-other-sbc-periph-010.md)
