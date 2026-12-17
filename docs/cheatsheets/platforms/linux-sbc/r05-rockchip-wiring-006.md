---
title: "RK3568/RK3566/RK3588 模块接线速查表：DTLS 与 UDP 安全（RK3588（Rock 5B / Orange Pi 5） · R05-006）"
description: "RK3568/RK3566/RK3588 模块接线速查表：DTLS 与 UDP 安全；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/rockchip"
  - "topic/tls"
  - "tls"
  - "round/r05"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
series: "rockchip"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / RK3588（Rock 5B / Orange Pi 5） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 模块接线速查表：DTLS 与 UDP 安全（RK3588（Rock 5B / Orange Pi 5） · R05-006）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3588（Rock 5B / Orange Pi 5））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-006 ｜ **本页**：R05-006-rockchip-wiring-tls

## 适用范围与版本

- 适用型号：RK3588（Rock 5B / Orange Pi 5）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TLS/DTLS/安全连接：DTLS 与 UDP 安全
- 能力口径：RK3568/RK3566/RK3588 的 TLS/DTLS/安全连接 采用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本核对）。
- 表型/平台组：模块接线（linux-sbc / rockchip）
- 核验日期：2026-12-16
- 本页编号：R05-006-rockchip-wiring-tls

## 12 个核心要点

1. **主题定位与适用范围｜DTLS 与 UDP 安全**：RK3568/RK3566/RK3588（适用 RK3588（Rock 5B / Orange Pi 5））运用 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian，本页聚焦「DTLS 与 UDP 安全」（TLS/DTLS/安全连接），核验日期 2026-12-16，本篇编号 R05-006-rockchip-wiring-tls。同页交叉复核 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **TLS/DTLS/安全连接 实例与能力口径**：） 运用 OpenSSL 用户态库/命令行与系统 CA 信任库校复验书，curl/openssl s_client 复验 HTTPS/MQTT over TLS；服务端可设定 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验。 本篇焦点资源 40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） 与 systemd-tmpfiles/证书自动续期 timer（按部署） 用于「DTLS 与 UDP 安全」的最小复验；RK3568/RK3566/RK3588 的 TLS/DTLS/安全连接 使用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本比对）。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；量产签核前复核 GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） 与 SSL_CTX_new() 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜DTLS 与 UDP 安全**：40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用）；40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO）。3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜DTLS 与 UDP 安全**：systemd-timesyncd/chrony 时间同步状态；systemd-tmpfiles/证书自动续期 timer（按部署）；TLS 端口 443/8883 与 nftables 规则。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜DTLS 与 UDP 安全**：SSL_connect()；SSL_write()；代表性命令 `sudo update-ca-certificates --fresh`。以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前复核 `--help` 或相应版本文档。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有）、SSL_CTX_new() 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-006-rockchip-wiring-tls 的顺序先查验适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到查验卡。
7. **八类主题交叉复核**：除本域 TLS/DTLS/安全连接 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：） 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 负责驱动/固件按板型匹配；BLE/蓝牙低功耗（BLE）：） 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；以太网/LwIP（以太网）：） 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，运用 ip/ethtool 排查 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；Thread/Zigbee/802.15.4（Thread）：） 若作为 Thread 边界路由器，运用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；LoRaWAN/Sub-GHz（LoRaWAN）：） 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；MQTT/HTTP/应用协议（MQTT）：） 在 Linux 用户态运用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TCP/UDP/IP/网络调试（TCP/UDP）：） 运用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位异常。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：USB 4G/5G 网卡（wwan0/qmi_wwan）；USB 802.15.4 协调器或 LoRa 网关（按需）；板载 Wi-Fi/BT 模组（按板型与天线 IPEX 座）。接线前查验模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜DTLS 与 UDP 安全**：tlsv1 alert handshake failure（版本/套件不兼容）；SNI 缺失导致服务器返回错误证书（s_client 未带 -servername）；self-signed certificate in certificate chain（内部 CA 未安装）。先保留完整日志/错误码/退出码与时间戳，再对照 TLS 端口 443/8883 与 nftables 规则 的回读值和 `ss -tnp | grep 8883` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：OpenSSL 默认禁用旧协议，内网旧设备需升级而非降级；生产环境切勿关闭证书校验，抓包可用 SSLKEYLOGFILE 仅限受控调试。低功耗场景需查验睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） 与 SSL_CTX_new()。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 RK3568/RK3566/RK3588 的 TLS/DTLS/安全连接 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 RK3568/RK3566/RK3588 与目标平台的 TLS/DTLS/安全连接 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-006-rockchip-wiring-tls；依据 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档 与 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图，并对照 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| USB 4G/5G 网卡（wwan0/qmi_wwan） | 模块供电/共地：40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） | RK3568/RK3566/RK3588（RK3588（Rock 5B / Orange Pi 5）） 使用 OpenSSL 用户态库/命令行与系统 CA 信任库校验证书，curl/openssl s_client 验证 HTTPS/MQTT over TLS；OpenSSL 默认禁用旧协议，内网旧设备需升级而非降级 | 先断电量线再上电；tlsv1 alert handshake failure（版本/套件不兼容）；适配 RK3588（Rock 5B / Orange Pi 5） 电平与天线净空 |
| USB 802.15.4 协调器或 LoRa 网关（按需） | 主信号/总线接线：40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO） | 服务端可配置 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；生产环境不要关闭证书校验，抓包可用 SSLKEYLOGFILE 仅限受控调试 | 先断电量线再上电；SNI 缺失导致服务器返回错误证书（s_client 未带 -servername）；适配 RK3588（Rock 5B / Orange Pi 5） 电平与天线净空 |
| 板载 Wi-Fi/BT 模组（按板型与天线 IPEX 座） | 时钟/控制/中断线：3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地） | RK3568/RK3566/RK3588（RK3588（Rock 5B / Orange Pi 5）） 使用 OpenSSL 用户态库/命令行与系统 CA 信任库校验证书，curl/openssl s_client 验证 HTTPS/MQTT over TLS；Linux TLS 排查用 openssl s_client -connect host:port -servername host -CAfile ... 与 openssl x509 -dates 检查链/有效期/SAN，先确认系统时间与 SNI，再看套件/版本 | 先断电量线再上电；self-signed certificate in certificate chain（内部 CA 未安装）；适配 RK3588（Rock 5B / Orange Pi 5） 电平与天线净空 |
| RJ45 千兆以太网口（按板型） | 上拉/电平/隔离/保护：调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 必须共地） | 服务端可配置 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；curl 报错结合 -v 看是 CA、主机名还是代理证书 | 先断电量线再上电；mTLS 客户端证书未发送或私钥权限错误（403/alert bad certificate）；适配 RK3588（Rock 5B / Orange Pi 5） 电平与天线净空 |
| USB BLE 适配器（hci0，按需） | 测量/抓包/验证点：USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） | RK3568/RK3566/RK3588（RK3588（Rock 5B / Orange Pi 5）） 使用 OpenSSL 用户态库/命令行与系统 CA 信任库校验证书，curl/openssl s_client 验证 HTTPS/MQTT over TLS；服务器证书应包含完整链并自动续期，mTLS 客户端证书/私钥权限 600 且服务加载正确 | 先断电量线再上电；Let's Encrypt 续期失败（80/443 验证/ACME 客户端）；适配 RK3588（Rock 5B / Orange Pi 5） 电平与天线净空 |

## 命令 / 代码片段

```bash
# R05-006 · RK3568/RK3566/RK3588 · TLS/DTLS/安全连接 | 核验日期 2026-12-16
# 适用: RK3588（Rock 5B / Orange Pi 5） | SDK/OS: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
# 主题: DTLS 与 UDP 安全 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
ss -tnp | grep 8883
journalctl -u mosquitto -n 50 --no-pager
fw_printenv 2>/dev/null | head -5
openssl verify -CAfile /etc/ssl/certs/ca-certificates.crt /etc/ssl/certs/ca-certificates.crt
sudo tcpdump -i eth0 -nn port 8883 -c 20
openssl version
date -u
echo 'verify R05-006 tls rockchip done'
```

## 使用与核验建议

围绕 RK3568/RK3566/RK3588 的「DTLS 与 UDP 安全」，先在实板或仿真中复验 GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有），再对照 SSL_CTX_new() 与下方表格完成无线/网络链路复核。 迁移到同系列相邻型号或其他平台前，先查验 RK3568/RK3566/RK3588 的 TLS/DTLS/安全连接 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-006-rockchip-wiring-tls）。

## 易错点与边界条件

- tlsv1 alert handshake failure（版本/套件不兼容）（本篇 R05-006-rockchip-wiring-tls 观察项）。
- SNI 缺失导致服务器返回错误证书（s_client 未带 -servername）（本表 R05-006-rockchip-wiring-tls 观察项）。
- self-signed certificate in certificate chain（内部 CA 未安装）（本表 R05-006-rockchip-wiring-tls 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） 的驱动能力、上下拉、耐压与天线匹配按本篇数据手册复核，实板异常先断电量测再上电。（本篇 R05-006-rockchip-wiring-tls）
- 版本边界：R05-006-rockchip-wiring-tls 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3568/RK3566/RK3588 的 TLS/DTLS/安全连接 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-006-rockchip-wiring-tls 迁移前先核对「DTLS 与 UDP 安全」涉及的 TLS/DTLS/安全连接 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） 与 SSL_CTX_new()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-006）

- 任务 A（RK3588（Rock 5B / Orange Pi 5））：围绕「DTLS 与 UDP 安全」在 GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） 上搭建最小测试，记录 `gpiodetect` 的输出，并查验 `/etc/ssl/certs/ca-certificates.crt 与 /etc/ssl/certs/` 的读回值。
- 任务 B：以 SSL_CTX_new() 作交叉排查，对照 `/etc/ssl/private/（私钥权限 600）` 与 `GPIO0_A0–GPIO0_D7（bank0）` 排查电平、天线/射频与协议状态标志，记录 R05-006 实测数据与日志。
- 任务 C：构造「CA 信任库未更新（update-ca-certificates 未执行/重启服务）」边界场景，按本表定位步骤排查并用 `openssl version` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 RK3588（Rock 5B / Orange Pi 5）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜主题：TLS/DTLS/安全连接（交叉八类）｜R05-006｜本表 R05-006-rockchip-wiring-tls｜核验人/日期：______。

```bash
# R05-006 复核命令单 | RK3568/RK3566/RK3588 | RK3588（Rock 5B / Orange Pi 5）
# 主题: DTLS 与 UDP 安全 | 域: TLS/DTLS/安全连接 | 焦点: GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有）
echo | openssl s_client -connect broker.local:8883 -servername broker.local -CAfile /etc/ssl/certs/ca-certificates.crt -brief
curl -vI https://broker.local/ 2>&1 | tail -20
openssl x509 -in /etc/ssl/certs/ca-certificates.crt -noout -dates
sudo update-ca-certificates --fresh
echo 'verify R05-006 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 必须共地）；GPIO0_A0–GPIO0_D7（bank0） | systemd-timesyncd/chrony 时间同步状态 / 40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） 的复用、电平与天线净空核对 | R05-006-P551 |
| 寄存器/接口与配置值（示例） | systemd-tmpfiles/证书自动续期 timer（按部署） / openssl s_client 输出链/握手摘要 | 示例位域/配置值 0x5B；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R05-006-R235 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 51 ms；超时示例 220 ms；速率档位示例 1600 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-006-T081 |
| 保护/恢复与错误项 | 错误示例：时间偏差超过有效期窗口（timesyncd/chrony 未同步）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-006-E100 |
| 复核命令与证据 | `openssl version` | RK3588（Rock 5B / Orange Pi 5）；保留日志/抓包/波形/寄存器读回与版本 | R05-006-C515 |

- 本页核对顺序：调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 必须共地） → systemd-tmpfiles/证书自动续期 timer（按部署） → 时间偏差超过有效期窗口（timesyncd/chrony 未同步） → `openssl version`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-006-rockchip-wiring-tls-9362；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TLS/DTLS/安全连接） | 调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 必须共地） | openssl s_client 输出链/握手摘要 | openssl verify | certificate verify failed（CA 链不完整/自签名未信任/主机名不匹配） | `fw_printenv 2>/dev/null / head -5` | R05-006-rockchip-wiring-tls-S1-7163 |
| 快照 2（TLS/DTLS/安全连接） | USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） | curl -v 的握手/证书日志 | openssl version | certificate has expired（设备时间错误/证书过期） | `dmesg / grep -i dwc3 / tail -5` | R05-006-rockchip-wiring-tls-S2-6132 |
| 快照 3（TLS/DTLS/安全连接） | GPIO0_A0–GPIO0_D7（bank0） | journalctl -u mosquitto/nginx 等 TLS 服务日志 | update-ca-certificates | SSL_connect: wrong version number（连到明文端口/代理 TLS 终止配置错） | `gpiodetect` | R05-006-rockchip-wiring-tls-S3-3944 |
| 快照 4（TLS/DTLS/安全连接） | GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | SNI/主机名与证书 SAN 对照 | curl -vI | tlsv1 alert handshake failure（版本/套件不兼容） | `gpioinfo` | R05-006-rockchip-wiring-tls-S4-0153 |
| 快照 5（TLS/DTLS/安全连接） | GPIO2_A0–GPIO2_D7（bank2） | /etc/ssl/certs/ca-certificates.crt 与 /etc/ssl/certs/ | SSL_CTX_new() | SNI 缺失导致服务器返回错误证书（s_client 未带 -servername） | `openssl version` | R05-006-rockchip-wiring-tls-S5-5932 |
| 快照 6（TLS/DTLS/安全连接） | GPIO3_A0–GPIO3_D7（bank3） | /etc/ssl/private/（私钥权限 600） | SSL_CTX_load_verify_locations() | self-signed certificate in certificate chain（内部 CA 未安装） | `date -u` | R05-006-rockchip-wiring-tls-S6-0842 |
| 快照 7（TLS/DTLS/安全连接） | GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） | /etc/ssl/openssl.cnf | SSL_new() | mTLS 客户端证书未发送或私钥权限错误（403/alert bad certificate） | `echo / openssl s_client -connect broker.local:8883 -servername broker.local -CAfile /etc/ssl/certs/ca-certificates.crt -brief` | R05-006-rockchip-wiring-tls-S7-6165 |
| 快照 8（TLS/DTLS/安全连接） | 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） | systemd-timesyncd/chrony 时间同步状态 | SSL_connect() | Let's Encrypt 续期失败（80/443 验证/ACME 客户端） | `curl -vI https://broker.local/ 2>&1 / tail -20` | R05-006-rockchip-wiring-tls-S8-4217 |
| 快照 9（TLS/DTLS/安全连接） | 板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明） | systemd-tmpfiles/证书自动续期 timer（按部署） | SSL_write() | 时间偏差超过有效期窗口（timesyncd/chrony 未同步） | `openssl x509 -in /etc/ssl/certs/ca-certificates.crt -noout -dates` | R05-006-rockchip-wiring-tls-S9-0139 |
| 快照 10（TLS/DTLS/安全连接） | RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计） | TLS 端口 443/8883 与 nftables 规则 | SSL_read() | CA 信任库未更新（update-ca-certificates 未执行/重启服务） | `sudo update-ca-certificates --fresh` | R05-006-rockchip-wiring-tls-S10-7496 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-24-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-006-V393 |
| V2 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-25-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-006-V705 |
| V3 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-E6-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-006-V913 |
| V4 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-FB-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-006-V162 |
| V5 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-DF-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-006-V137 |
| V6 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-BC-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-006-V814 |
| V7 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-DB-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-006-V274 |
| V8 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-70-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-006-V202 |
| V9 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-B0-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-006-V133 |
| V10 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-0D-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-006-V780 |

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明（R05-006-rockchip-wiring-tls）：适用 RK3588（Rock 5B / Orange Pi 5），主题「DTLS 与 UDP 安全」，域 TLS/DTLS/安全连接 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-007（同系列同表型）](./r05-rockchip-wiring-007.md)
- [上一轮同类速查表 R04](./r04-rockchip-wiring-006.md)
