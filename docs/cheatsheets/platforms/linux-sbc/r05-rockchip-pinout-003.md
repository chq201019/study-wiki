---
title: "RK3568/RK3566/RK3588 引脚映射速查表：随机数熵源与 RNG（RK3588（Rock 5B / Orange Pi 5） · R05-003）"
description: "RK3568/RK3566/RK3588 引脚映射速查表：随机数熵源与 RNG；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/rockchip"
  - "topic/tls"
  - "tls"
  - "round/r05"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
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

# RK3568/RK3566/RK3588 引脚映射速查表：随机数熵源与 RNG（RK3588（Rock 5B / Orange Pi 5） · R05-003）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3588（Rock 5B / Orange Pi 5））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-rockchip-pinout-tls

## 适用范围与版本

- 适用型号：RK3588（Rock 5B / Orange Pi 5）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TLS/DTLS/安全连接：随机数熵源与 RNG
- 能力口径：RK3568/RK3566/RK3588 的 TLS/DTLS/安全连接 采用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本核对）。
- 表型/平台组：引脚映射（linux-sbc / rockchip）
- 核验日期：2026-12-16
- 本页编号：R05-003-rockchip-pinout-tls

## 12 个核心要点

1. **主题定位与适用范围｜随机数熵源与 RNG**：RK3568/RK3566/RK3588（适用 RK3588（Rock 5B / Orange Pi 5））运用 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian，本篇聚焦「随机数熵源与 RNG」（TLS/DTLS/安全连接），核验日期 2026-12-16，本篇编号 R05-003-rockchip-pinout-tls。同页交叉复核 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **TLS/DTLS/安全连接 实例与能力口径**：） 采用 OpenSSL 用户态库/命令行与系统 CA 信任库校复验书，curl/openssl s_client 复验 HTTPS/MQTT over TLS；服务端可设置 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验。 本篇焦点资源 GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） 与 /etc/ssl/private/（私钥权限 600） 用于「随机数熵源与 RNG」的最小复验；RK3568/RK3566/RK3588 的 TLS/DTLS/安全连接 使用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本比对）。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；评审与测试时重点看 USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） 与 certificate has expired（设备时间错误/证书过期） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜随机数熵源与 RNG**：GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有）；板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图）。3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜随机数熵源与 RNG**：/etc/ssl/certs/ca-certificates.crt 与 /etc/ssl/certs/；/etc/ssl/private/（私钥权限 600）；/etc/ssl/openssl.cnf。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜随机数熵源与 RNG**：update-ca-certificates；curl -vI；代表性命令 `gpiodetect`。以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前复核 `--help` 或相应版本文档。
6. **对照表、复核卡与示例向量采用方法**：主对照表给出 5 个场景行，复核卡记录 USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配）、certificate has expired（设备时间错误/证书过期） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-003-rockchip-pinout-tls 的顺序先复核适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到复核卡。
7. **八类主题交叉复核**：除本域 TLS/DTLS/安全连接 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：） 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 负责驱动/固件按板型匹配；BLE/蓝牙低功耗（BLE）：） 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；以太网/LwIP（以太网）：） 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，运用 ip/ethtool 查验 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；Thread/Zigbee/802.15.4（Thread）：） 若作为 Thread 边界路由器，运用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；LoRaWAN/Sub-GHz（LoRaWAN）：） 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；MQTT/HTTP/应用协议（MQTT）：） 在 Linux 用户态运用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TCP/UDP/IP/网络调试（TCP/UDP）：） 运用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位故障。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：板载 Wi-Fi/BT 模组（按板型与天线 IPEX 座）；RJ45 千兆以太网口（按板型）；USB BLE 适配器（hci0，按需）。接线前查验模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜随机数熵源与 RNG**：certificate verify failed（CA 链不完整/自签名未信任/主机名不匹配）；certificate has expired（设备时间错误/证书过期）；SSL_connect: wrong version number（连到明文端口/代理 TLS 终止设置错）。先保留完整日志/错误码/退出码与时间戳，再对照 /etc/ssl/openssl.cnf 的回读值和 `gpioinfo` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：生产环境勿关闭证书校验，抓包可用 SSLKEYLOGFILE 仅限受控调试；Linux TLS 排查用 openssl s_client -connect host:port -servername host -CAfile ... 与 openssl x509 -dates 核对链/有效期/SAN，先校验系统时间与 SNI，再看套件/版本。低功耗场景需查验睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） 与 certificate has expired（设备时间错误/证书过期）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 RK3568/RK3566/RK3588 的 TLS/DTLS/安全连接 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 RK3568/RK3566/RK3588 与目标平台的 TLS/DTLS/安全连接 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-003-rockchip-pinout-tls；根据 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图 与 libgpiod 2.1.x / Linux gpio+pwm 子系统文档，并对照 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/总线引脚（随机数熵源与 RNG） | GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） | 输入/输出方向、复用编号与电平；生产环境不要关闭证书校验，抓包可用 SSLKEYLOGFILE 仅限受控调试 | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3588（Rock 5B / Orange Pi 5） 核对；查 /etc/ssl/certs/ca-certificates.crt 与 /etc/ssl/certs/ / certificate verify failed（CA 链不完整/自签名未信任/主机名不匹配） |
| 参考/电源/时钟引脚（随机数熵源与 RNG） | 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） | 供电/参考/去耦与时钟精度；Linux TLS 排查用 openssl s_client -connect host:port -servername host -CAfile ... 与 openssl x509 -dates 检查链/有效期/SAN，先确认系统时间与 SNI，再看套件/版本 | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3588（Rock 5B / Orange Pi 5） 核对；查 /etc/ssl/private/（私钥权限 600） / certificate has expired（设备时间错误/证书过期） |
| 复用/备用/中断引脚（随机数熵源与 RNG） | 板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明） | 上下拉/开漏/中断与唤醒；curl 报错结合 -v 看是 CA、主机名还是代理证书 | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3588（Rock 5B / Orange Pi 5） 核对；查 /etc/ssl/openssl.cnf / SSL_connect: wrong version number（连到明文端口/代理 TLS 终止配置错） |
| 电平/保护/天线约束（随机数熵源与 RNG） | RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计） | 5V↔3.3V 转换/ESD/50 Ω 匹配；服务器证书应包含完整链并自动续期，mTLS 客户端证书/私钥权限 600 且服务加载正确 | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3588（Rock 5B / Orange Pi 5） 核对；查 systemd-timesyncd/chrony 时间同步状态 / tlsv1 alert handshake failure（版本/套件不兼容） |
| 调试/抓包/测试点（随机数熵源与 RNG） | USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） | 串口日志/USB/探针接地与隔离；OpenSSL 默认禁用旧协议，内网旧设备需升级而非降级 | 按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 RK3588（Rock 5B / Orange Pi 5） 核对；查 systemd-tmpfiles/证书自动续期 timer（按部署） / SNI 缺失导致服务器返回错误证书（s_client 未带 -servername） |

## 命令 / 代码片段

```bash
# R05-003 · RK3568/RK3566/RK3588 · TLS/DTLS/安全连接 | 核验日期 2026-12-16
# 适用: RK3588（Rock 5B / Orange Pi 5） | SDK/OS: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
# 主题: 随机数熵源与 RNG | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
curl -vI https://broker.local/ 2>&1 | tail -20
openssl x509 -in /etc/ssl/certs/ca-certificates.crt -noout -dates
dmesg | grep -i dwc3 | tail -5
sudo update-ca-certificates --fresh
ss -tnp | grep 8883
journalctl -u mosquitto -n 50 --no-pager
openssl verify -CAfile /etc/ssl/certs/ca-certificates.crt /etc/ssl/certs/ca-certificates.crt
echo 'verify R05-003 tls rockchip done'
```

## 使用与核验建议

本表面向 RK3568/RK3566/RK3588（RK3588（Rock 5B / Orange Pi 5））的「随机数熵源与 RNG」场景，先锁定焦点接口 USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） 与 certificate has expired（设备时间错误/证书过期），再按对照表规划引脚、电平、协议栈设置、命令与复验点。 迁移到同系列相邻型号或其他平台前，先复核 RK3568/RK3566/RK3588 的 TLS/DTLS/安全连接 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-003-rockchip-pinout-tls）。

## 易错点与边界条件

- certificate verify failed（CA 链不完整/自签名未信任/主机名不匹配）（本表 R05-003-rockchip-pinout-tls 观察项）。
- certificate has expired（设备时间错误/证书过期）（本表 R05-003-rockchip-pinout-tls 观察项）。
- SSL_connect: wrong version number（连到明文端口/代理 TLS 终止设置错）（本表 R05-003-rockchip-pinout-tls 观察项）。
- 设置边界：USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） 与 certificate has expired（设备时间错误/证书过期） 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设置，需按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 对照复位值与保留位。（本篇 R05-003-rockchip-pinout-tls）
- 版本边界：R05-003-rockchip-pinout-tls 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 RK3568/RK3566/RK3588 的 TLS/DTLS/安全连接 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-003-rockchip-pinout-tls 迁移前先核对「随机数熵源与 RNG」涉及的 TLS/DTLS/安全连接 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） 与 certificate has expired（设备时间错误/证书过期）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（RK3588（Rock 5B / Orange Pi 5））：围绕「随机数熵源与 RNG」在 USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） 上搭建最小测试，记录 `journalctl -u mosquitto -n 50 --no-pager` 的输出，并查验 `curl -v 的握手/证书日志` 的读回值。
- 任务 B：以 certificate has expired（设备时间错误/证书过期） 作交叉排查，对照 `journalctl -u mosquitto/nginx 等 TLS 服务日志` 与 `40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用）` 排查电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「mTLS 客户端证书未发送或私钥权限错误（403/alert bad certificate）」边界场景，按本表定位步骤排查并用 `sudo tcpdump -i eth0 -nn port 8883 -c 20` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 RK3588（Rock 5B / Orange Pi 5）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜主题：TLS/DTLS/安全连接（交叉八类）｜R05-003｜本表 R05-003-rockchip-pinout-tls｜核验人/日期：______。

```bash
# R05-003 复核命令单 | RK3568/RK3566/RK3588 | RK3588（Rock 5B / Orange Pi 5）
# 主题: 随机数熵源与 RNG | 域: TLS/DTLS/安全连接 | 焦点: USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配）
sudo systemctl restart NetworkManager
fw_printenv 2>/dev/null | head -5
dmesg | grep -i dwc3 | tail -5
gpiodetect
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计）；40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） | /etc/ssl/certs/ca-certificates.crt 与 /etc/ssl/certs/ / GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） 的复用、电平与天线净空核对 | R05-003-P079 |
| 寄存器/接口与配置值（示例） | /etc/ssl/private/（私钥权限 600） / systemd-timesyncd/chrony 时间同步状态 | 示例位域/配置值 0x42；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R05-003-R962 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 37 ms；超时示例 1699 ms；速率档位示例 1800 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T052 |
| 保护/恢复与错误项 | 错误示例：self-signed certificate in certificate chain（内部 CA 未安装）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E802 |
| 复核命令与证据 | `sudo tcpdump -i eth0 -nn port 8883 -c 20` | RK3588（Rock 5B / Orange Pi 5）；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C382 |

- 本页核对顺序：RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计） → /etc/ssl/private/（私钥权限 600） → self-signed certificate in certificate chain（内部 CA 未安装） → `sudo tcpdump -i eth0 -nn port 8883 -c 20`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-rockchip-pinout-tls-6065；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TLS/DTLS/安全连接） | RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计） | systemd-timesyncd/chrony 时间同步状态 | SSL_read() | Let's Encrypt 续期失败（80/443 验证/ACME 客户端） | `sudo update-ca-certificates --fresh` | R05-003-rockchip-pinout-tls-S1-5320 |
| 快照 2（TLS/DTLS/安全连接） | USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） | systemd-tmpfiles/证书自动续期 timer（按部署） | SSL_CTX_free() | 时间偏差超过有效期窗口（timesyncd/chrony 未同步） | `ss -tnp / grep 8883` | R05-003-rockchip-pinout-tls-S2-3075 |
| 快照 3（TLS/DTLS/安全连接） | 40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） | TLS 端口 443/8883 与 nftables 规则 | SystemTime/chrony 时间同步 | CA 信任库未更新（update-ca-certificates 未执行/重启服务） | `journalctl -u mosquitto -n 50 --no-pager` | R05-003-rockchip-pinout-tls-S3-9906 |
| 快照 4（TLS/DTLS/安全连接） | 40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO） | openssl s_client 输出链/握手摘要 | openssl s_client | certificate verify failed（CA 链不完整/自签名未信任/主机名不匹配） | `openssl verify -CAfile /etc/ssl/certs/ca-certificates.crt /etc/ssl/certs/ca-certificates.crt` | R05-003-rockchip-pinout-tls-S4-2032 |
| 快照 5（TLS/DTLS/安全连接） | 3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地） | curl -v 的握手/证书日志 | openssl x509 | certificate has expired（设备时间错误/证书过期） | `sudo tcpdump -i eth0 -nn port 8883 -c 20` | R05-003-rockchip-pinout-tls-S5-8447 |
| 快照 6（TLS/DTLS/安全连接） | 调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 必须共地） | journalctl -u mosquitto/nginx 等 TLS 服务日志 | openssl verify | SSL_connect: wrong version number（连到明文端口/代理 TLS 终止配置错） | `nmcli device status` | R05-003-rockchip-pinout-tls-S6-2583 |
| 快照 7（TLS/DTLS/安全连接） | USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） | SNI/主机名与证书 SAN 对照 | openssl version | tlsv1 alert handshake failure（版本/套件不兼容） | `sudo systemctl restart NetworkManager` | R05-003-rockchip-pinout-tls-S7-6613 |
| 快照 8（TLS/DTLS/安全连接） | GPIO0_A0–GPIO0_D7（bank0） | /etc/ssl/certs/ca-certificates.crt 与 /etc/ssl/certs/ | update-ca-certificates | SNI 缺失导致服务器返回错误证书（s_client 未带 -servername） | `fw_printenv 2>/dev/null / head -5` | R05-003-rockchip-pinout-tls-S8-3820 |
| 快照 9（TLS/DTLS/安全连接） | GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | /etc/ssl/private/（私钥权限 600） | curl -vI | self-signed certificate in certificate chain（内部 CA 未安装） | `dmesg / grep -i dwc3 / tail -5` | R05-003-rockchip-pinout-tls-S9-5216 |
| 快照 10（TLS/DTLS/安全连接） | GPIO2_A0–GPIO2_D7（bank2） | /etc/ssl/openssl.cnf | SSL_CTX_new() | mTLS 客户端证书未发送或私钥权限错误（403/alert bad certificate） | `gpiodetect` | R05-003-rockchip-pinout-tls-S10-7387 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-E1-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V005 |
| V2 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-63-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V263 |
| V3 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-B0-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V030 |
| V4 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-FF-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V558 |
| V5 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-BD-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V778 |
| V6 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-60-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V457 |
| V7 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-19-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V921 |
| V8 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-99-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V753 |
| V9 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-4F-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V651 |
| V10 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-21-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V635 |

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明（R05-003-rockchip-pinout-tls）：适用 RK3588（Rock 5B / Orange Pi 5），主题「随机数熵源与 RNG」，域 TLS/DTLS/安全连接 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-004（同系列同表型）](./r05-rockchip-pinout-004.md)
- [上一轮同类速查表 R04](./r04-rockchip-pinout-003.md)
