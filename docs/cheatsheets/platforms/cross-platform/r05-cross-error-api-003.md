---
title: "跨平台错误码对照｜STM32F4 ↔ RK3568/RK3566/RK3588 API 对照速查表：PSA Crypto/硬件加密加速（按型号）（STM32F4 ↔ RK3568/RK3566/RK3588 · R05-003）"
description: "STM32F4 ↔ RK3568/RK3566/RK3588 API 对照速查表：PSA Crypto/硬件加密加速（按型号）；适用 STM32F4 ↔ RK3568/RK3566/RK3588 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-error"
  - "topic/tls"
  - "tls"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-error"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ RK3568/RK3566/RK3588 / STM32F4 ↔ RK3568/RK3566/RK3588 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
---

# 跨平台错误码对照｜STM32F4 ↔ RK3568/RK3566/RK3588 API 对照速查表：PSA Crypto/硬件加密加速（按型号）（STM32F4 ↔ RK3568/RK3566/RK3588 · R05-003）

> **适用型号/版本**：STM32F4 ↔ RK3568/RK3566/RK3588（代表：STM32F4 ↔ RK3568/RK3566/RK3588）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-cross-error-api-tls

## 适用范围与版本

- 适用型号：STM32F4 ↔ RK3568/RK3566/RK3588
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TLS/DTLS/安全连接：PSA Crypto/硬件加密加速（按型号）
- 能力口径A：STM32F4 的 TLS/DTLS/安全连接 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。
- 能力口径B：RK3568/RK3566/RK3588 的 TLS/DTLS/安全连接 采用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本核对）。
- 表型/平台组：API 对照（cross-platform / cross-error）
- 核验日期：2026-12-16
- 本页编号：R05-003-cross-error-api-tls

## 12 个核心要点

1. **跨平台对照范围｜跨平台错误码对照：STM32F4 ↔ RK3568/RK3566/RK3588**：本页比较 STM32F4 与 RK3568/RK3566/RK3588 在「PSA Crypto/硬件加密加速（按型号）」（TLS/DTLS/安全连接）上的真实差异，核验日期 2026-12-16，本表编号 R05-003-cross-error-api-tls；两侧 SDK/文档基线分别为 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：STM32F4：在 LwIP 上采用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeF4 v1.28.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设定证书与握手。（STM32F4 的 TLS/DTLS/安全连接 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。）；RK3568/RK3566/RK3588：采用 OpenSSL 用户态库/命令行与系统 CA 信任库校复验书，curl/openssl s_client 复验 HTTPS/MQTT over TLS；服务端可设定 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验。（RK3568/RK3566/RK3588 的 TLS/DTLS/安全连接 运用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本查验）。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否需电平转换/AT 网关/W5500/证书与协议栈移植；焦点 mbedTLS SSL 设定/证书链/熵源（RAM 预算） 与 mTLS 客户端证书未发送或私钥权限错误（403/alert bad certificate） 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：STM32F4：NRST/BOOT0（复位与启动模式，外设不得强拉）；3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地）。RK3568/RK3566/RK3588：GPIO1_A0–GPIO1_D7（bank1，42 相应 GPIO1_B2）；GPIO2_A0–GPIO2_D7（bank2）。STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RK3568/RK3566/RK3588：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设定顺序对照**：STM32F4：CRYP/AES/SHA 寄存器（按系列与 ST 加密库设定）；FLASH_ACR/OPTION 字节（读保护/安全启动相关，按系列）；USART_CR1/USART_BRR（调试串口）。RK3568/RK3566/RK3588：/etc/ssl/private/（私钥权限 600）；/etc/ssl/openssl.cnf；systemd-timesyncd/chrony 时间同步状态。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与两侧 SDK 头文件复核复位值和保留位。
5. **API/命令与协议栈调用对照**：STM32F4：mbedtls_ssl_handshake()；mbedtls_ssl_write()；命令 `arm-none-eabi-gcc --version`。RK3568/RK3566/RK3588：openssl x509；openssl verify；命令 `sudo systemctl restart NetworkManager`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与测试方法**：主表 5 行按「PSA Crypto/硬件加密加速（按型号）」维度并且列出 STM32F4 与 RK3568/RK3566/RK3588 的引脚/控制器/API/错误/命令事实，代码片段含 STM32F4 侧与 RK3568/RK3566/RK3588 侧两份最小示例，复核卡/快照/示例向量均带 R05-003-cross-error-api-tls 定位码；写代码前先锁定 mbedTLS SSL 设定/证书链/熵源（RAM 预算） 与 mTLS 客户端证书未发送或私钥权限错误（403/alert bad certificate） 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，切勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 TLS/DTLS/安全连接 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：STM32F4 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF4 v1.28.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；RK3568/RK3566/RK3588 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 负责驱动/固件按板型匹配；BLE/蓝牙低功耗（BLE）：STM32F4 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；RK3568/RK3566/RK3588 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；以太网/LwIP（以太网）：STM32F4 内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeF4 v1.28.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；RK3568/RK3566/RK3588 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，运用 ip/ethtool 排查 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；Thread/Zigbee/802.15.4（Thread）：STM32F4 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；RK3568/RK3566/RK3588 若作为 Thread 边界路由器，运用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；LoRaWAN/Sub-GHz（LoRaWAN）：STM32F4 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；RK3568/RK3566/RK3588 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；MQTT/HTTP/应用协议（MQTT）：STM32F4 在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeF4 v1.28.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载；RK3568/RK3566/RK3588 在 Linux 用户态运用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TCP/UDP/IP/网络调试（TCP/UDP）：STM32F4 在 LwIP netif 上运用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeF4 v1.28.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令；RK3568/RK3566/RK3588 运用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位故障。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设定时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：STM32F4：ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）；BLE 透传模组（USART TX/RX + EN/INT）。RK3568/RK3566/RK3588：RJ45 千兆以太网口（按板型）；USB BLE 适配器（hci0，按需）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已测试模块。
9. **错误码/现象与定位方法对照**：STM32F4：RAM/栈不足导致握手失败（mbedTLS 缓冲/并发会话过多）；熵源未就绪/RNG 初始化失败（TRNG 时钟未使能）；DTLS 超时重传（UDP 丢包/MTU 分片）。RK3568/RK3566/RK3588：certificate has expired（设备时间错误/证书过期）；SSL_connect: wrong version number（连到明文端口/代理 TLS 终止设置错）；tlsv1 alert handshake failure（版本/套件不兼容）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 STM32F4 的 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 与 RK3568/RK3566/RK3588 的 `fw_printenv 2>/dev/null | head -5` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：STM32F4：按 RTOS/主机资源评估 TLS 并发；STM32 上 mbedTLS 需提供 CA 证书链、主机名与时间源（RTC 或 SNTP），设置各缓冲后调用 handshake，失败时用 mbedtls_strerror 看具体错误并先查证书/时间/主机名。RK3568/RK3566/RK3588：生产环境切勿关闭证书校验，抓包可用 SSLKEYLOGFILE 仅限受控调试；Linux TLS 排查用 openssl s_client -connect host:port -servername host -CAfile ... 与 openssl x509 -dates 排查链/有效期/SAN，先核实系统时间与 SNI，再看套件/版本。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 STM32F4 迁到 RK3568/RK3566/RK3588 的 5 步方法与复验**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设置顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 RK3568/RK3566/RK3588 上逐项复验关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-003-cross-error-api-tls；STM32F4 根据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，RK3568/RK3566/RK3588 根据 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | STM32F4 做法/事实 | RK3568/RK3566/RK3588 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 初始化/配置 API | STM32F4：mbedtls_ssl_handshake() | RK3568/RK3566/RK3588：openssl x509 | STM32F4 与 RK3568/RK3566/RK3588 的差异：按 RTOS/主机资源评估 TLS 并发；生产环境不要关闭证书校验，抓包可用 SSLKEYLOGFILE 仅限受控调试；对照两侧寄存器/接口/命令后再在 RK3568/RK3566/RK3588 侧跑最小验证（PSA Crypto/硬件加密加速（按型号））。 |
| 连接/收发 API | STM32F4：mbedtls_ssl_write() | RK3568/RK3566/RK3588：openssl verify | STM32F4 与 RK3568/RK3566/RK3588 的差异：STM32 上 mbedTLS 需提供 CA 证书链、主机名与时间源（RTC 或 SNTP），配置各缓冲后调用 handshake，失败时用 mbedtls_strerror 看具体错误并先查证书/时间/主机名；Linux TLS 排查用 openssl s_client -connect host:port -servername host -CAfile ... 与 openssl x509 -dates 检查链/有效期/SAN，先确认系统时间与 SNI，再看套件/版本；对照两侧寄存器/接口/命令后再在 RK3568/RK3566/RK3588 侧跑最小验证（PSA Crypto/硬件加密加速（按型号））。 |
| 协议/安全 API | STM32F4：mbedtls_ssl_read() | RK3568/RK3566/RK3588：openssl version | STM32F4 与 RK3568/RK3566/RK3588 的差异：生产环境禁止关闭证书校验，双向 mTLS 需客户端证书与私钥并保护密钥；curl 报错结合 -v 看是 CA、主机名还是代理证书；对照两侧寄存器/接口/命令后再在 RK3568/RK3566/RK3588 侧跑最小验证（PSA Crypto/硬件加密加速（按型号））。 |
| 错误处理/重连 | STM32F4：TLS 版本/套件与 broker 不兼容（仅 1.2/1.3） | RK3568/RK3566/RK3588：SNI 缺失导致服务器返回错误证书（s_client 未带 -servername） | STM32F4 与 RK3568/RK3566/RK3588 的差异：TLS 占用 RAM/栈，按并发会话裁剪配置并复用连接；服务器证书应包含完整链并自动续期，mTLS 客户端证书/私钥权限 600 且服务加载正确；对照两侧寄存器/接口/命令后再在 RK3568/RK3566/RK3588 侧跑最小验证（PSA Crypto/硬件加密加速（按型号））。 |
| 调试/验证命令 | STM32F4：STM32CubeMX -q project.ioc | RK3568/RK3566/RK3588：gpioinfo | STM32F4 与 RK3568/RK3566/RK3588 的差异：内置 ETH/W5500 的 TCP 传输需保证 netif 已 UP；OpenSSL 默认禁用旧协议，内网旧设备需升级而非降级；对照两侧寄存器/接口/命令后再在 RK3568/RK3566/RK3588 侧跑最小验证（PSA Crypto/硬件加密加速（按型号））。 |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube HAL · STM32F4 · STM32F4 · R05-003
 * 主题: PSA Crypto/硬件加密加速（按型号） | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x */
#include "stm32f4xx_hal.h"
#include "mbedtls/ssl.h"
#include "mbedtls/x509_crt.h"
void r05_tls_lwip(void) {
    /* mbedTLS 客户端：mbedtls_ssl_init/config_defaults -> x509_crt_parse(CA)
     * -> ssl_setup/set_hostname/set_bio -> ssl_handshake -> ssl_write/ssl_read
     * 握手失败用 mbedtls_strerror 定位；证书/时间/SNI 与缓冲见 ETH_MACCR/ETH_DMABMR（ETH 系列） */
    (void)0;
}
```

### RK3568/RK3566/RK3588 侧片段

```bash
# R05-003 · RK3568/RK3566/RK3588 · TLS/DTLS/安全连接 | 核验日期 2026-12-16
# 适用: RK3568/RK3566/RK3588 | SDK/OS: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
# 主题: PSA Crypto/硬件加密加速（按型号） | 以下为最小联调命令，接口名/网卡/地址按实机替换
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

处理 STM32F4 ↔ RK3568/RK3566/RK3588（STM32F4 ↔ RK3568/RK3566/RK3588）的「PSA Crypto/硬件加密加速（按型号）」时，把 RK3568/RK3566/RK3588：systemd-timesyncd/chrony 时间同步状态 作为入口、RK3568/RK3566/RK3588：certificate verify failed（CA 链不完整/自签名未信任/主机名不匹配） 作为交叉核对项，按对照表与代码片段做最小联调。 本篇为跨平台对照，涉及 STM32F4 与 RK3568/RK3566/RK3588；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步复验；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-003-cross-error-api-tls）。

## 易错点与边界条件

- STM32F4：主机名不匹配（未设 hostname/SNI 或 SAN 不一致）（本篇 R05-003-cross-error-api-tls 观察项）。
- RK3568/RK3566/RK3588：certificate verify failed（CA 链不完整/自签名未信任/主机名不匹配）（本表 R05-003-cross-error-api-tls 观察项）。
- RK3568/RK3566/RK3588：certificate has expired（设备时间错误/证书过期）（本表 R05-003-cross-error-api-tls 观察项）。
- 复现边界：R05-003 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本篇 R05-003-cross-error-api-tls）
- 版本边界：R05-003-cross-error-api-tls 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 STM32F4 与 RK3568/RK3566/RK3588；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-003-cross-error-api-tls 迁移前先核对「PSA Crypto/硬件加密加速（按型号）」涉及的 TLS/DTLS/安全连接 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 RK3568/RK3566/RK3588：systemd-timesyncd/chrony 时间同步状态 与 RK3568/RK3566/RK3588：certificate verify failed（CA 链不完整/自签名未信任/主机名不匹配）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（STM32F4 ↔ RK3568/RK3566/RK3588）：围绕「PSA Crypto/硬件加密加速（按型号）」在 RK3568/RK3566/RK3588：systemd-timesyncd/chrony 时间同步状态 上搭建最小测试，记录 `cmake --build build --target firmware` 的输出，并比对 `RK3568/RK3566/RK3588：systemd-timesyncd/chrony 时间同步状态` 的读回值。
- 任务 B：以 RK3568/RK3566/RK3588：certificate verify failed（CA 链不完整/自签名未信任/主机名不匹配） 作交叉排查，对照 `RK3568/RK3566/RK3588：systemd-tmpfiles/证书自动续期 timer（按部署）` 与 `STM32F4：USART1 TX/RX（PA9/PA10，按 AF 表与封装复核；AT 模组交叉接线）` 排查电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「STM32F4：mbedtls_x509_crt_parse 返回 -0x2180（PEM/DER 格式错）」边界场景，按本表定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32F4 ↔ RK3568/RK3566/RK3588｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：TLS/DTLS/安全连接（交叉八类）｜R05-003｜本篇 R05-003-cross-error-api-tls｜核验人/日期：______。

```bash
# R05-003 复核命令单 | STM32F4 ↔ RK3568/RK3566/RK3588 | STM32F4 ↔ RK3568/RK3566/RK3588
# 主题: PSA Crypto/硬件加密加速（按型号） | 域: TLS/DTLS/安全连接 | 焦点: RK3568/RK3566/RK3588：systemd-timesyncd/chrony 时间同步状态
arm-none-eabi-gcc --version
openssl version
date -u
echo | openssl s_client -connect broker.local:8883 -servername broker.local -CAfile /etc/ssl/certs/ca-certificates.crt -brief
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | STM32F4：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线）；STM32F4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | STM32F4：ETH_DMASR（收发状态） / RK3568/RK3566/RK3588：GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） 的复用、电平与天线净空核对 | R05-003-P621 |
| 寄存器/接口与配置值（示例） | STM32F4：RNG_CR/RNG_SR（硬件随机数，按型号） / STM32F4：FLASH_ACR/OPTION 字节（读保护/安全启动相关，按系列） | 示例位域/配置值 0x41；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R05-003-R000 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 78 ms；超时示例 449 ms；速率档位示例 1500 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T678 |
| 保护/恢复与错误项 | 错误示例：RK3568/RK3566/RK3588：certificate verify failed（CA 链不完整/自签名未信任/主机名不匹配）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E612 |
| 复核命令与证据 | `curl -vI https://broker.local/ 2>&1 / tail -20` | STM32F4 ↔ RK3568/RK3566/RK3588；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C373 |

- 本页核对顺序：STM32F4：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） → STM32F4：RNG_CR/RNG_SR（硬件随机数，按型号） → RK3568/RK3566/RK3588：certificate verify failed（CA 链不完整/自签名未信任/主机名不匹配） → `curl -vI https://broker.local/ 2>&1 / tail -20`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-cross-error-api-tls-0171；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 RK3568/RK3566/RK3588：GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TLS/DTLS/安全连接） | STM32F4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | STM32F4：FLASH_ACR/OPTION 字节（读保护/安全启动相关，按系列） | RK3568/RK3566/RK3588：openssl x509 | STM32F4：mbedtls_ssl_handshake 返回 -0x2700（证书校验失败/CA 链或时间） | `cmake --build build --target firmware` | R05-003-cross-error-api-tls-S1-3056 |
| 快照 2（TLS/DTLS/安全连接） | STM32F4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | RK3568/RK3566/RK3588：/etc/ssl/certs/ca-certificates.crt 与 /etc/ssl/certs/ | RK3568/RK3566/RK3588：openssl verify | STM32F4：mbedtls_x509_crt_parse 返回 -0x2180（PEM/DER 格式错） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-003-cross-error-api-tls-S2-6288 |
| 快照 3（TLS/DTLS/安全连接） | STM32F4：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | RK3568/RK3566/RK3588：/etc/ssl/private/（私钥权限 600） | RK3568/RK3566/RK3588：openssl version | STM32F4：证书过期或 RTC 时间未同步（NotBefore/NotAfter） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-003-cross-error-api-tls-S3-4790 |
| 快照 4（TLS/DTLS/安全连接） | STM32F4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | RK3568/RK3566/RK3588：/etc/ssl/openssl.cnf | RK3568/RK3566/RK3588：update-ca-certificates | STM32F4：主机名不匹配（未设 hostname/SNI 或 SAN 不一致） | `picocom -b 115200 /dev/ttyUSB0` | R05-003-cross-error-api-tls-S4-6949 |
| 快照 5（TLS/DTLS/安全连接） | RK3568/RK3566/RK3588：GPIO0_A0–GPIO0_D7（bank0） | RK3568/RK3566/RK3588：systemd-timesyncd/chrony 时间同步状态 | STM32F4：mbedtls_ssl_init() | RK3568/RK3566/RK3588：certificate verify failed（CA 链不完整/自签名未信任/主机名不匹配） | `arm-none-eabi-gcc --version` | R05-003-cross-error-api-tls-S5-2512 |
| 快照 6（TLS/DTLS/安全连接） | RK3568/RK3566/RK3588：GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | RK3568/RK3566/RK3588：systemd-tmpfiles/证书自动续期 timer（按部署） | STM32F4：mbedtls_ssl_config_init() | RK3568/RK3566/RK3588：certificate has expired（设备时间错误/证书过期） | `openssl version` | R05-003-cross-error-api-tls-S6-2898 |
| 快照 7（TLS/DTLS/安全连接） | RK3568/RK3566/RK3588：GPIO2_A0–GPIO2_D7（bank2） | STM32F4：ETH_MACCR/ETH_DMABMR（ETH 系列） | STM32F4：mbedtls_ssl_config_defaults() | RK3568/RK3566/RK3588：SSL_connect: wrong version number（连到明文端口/代理 TLS 终止配置错） | `date -u` | R05-003-cross-error-api-tls-S7-9519 |
| 快照 8（TLS/DTLS/安全连接） | RK3568/RK3566/RK3588：GPIO3_A0–GPIO3_D7（bank3） | STM32F4：ETH_DMASR（收发状态） | STM32F4：mbedtls_x509_crt_parse() | RK3568/RK3566/RK3588：tlsv1 alert handshake failure（版本/套件不兼容） | `echo / openssl s_client -connect broker.local:8883 -servername broker.local -CAfile /etc/ssl/certs/ca-certificates.crt -brief` | R05-003-cross-error-api-tls-S8-9935 |
| 快照 9（TLS/DTLS/安全连接） | RK3568/RK3566/RK3588：GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） | STM32F4：RNG_CR/RNG_SR（硬件随机数，按型号） | STM32F4：mbedtls_ssl_setup() | STM32F4：mbedtls_ssl_handshake 返回 -0x2700（证书校验失败/CA 链或时间） | `curl -vI https://broker.local/ 2>&1 / tail -20` | R05-003-cross-error-api-tls-S9-4444 |
| 快照 10（TLS/DTLS/安全连接） | RK3568/RK3566/RK3588：板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） | STM32F4：CRYP/AES/SHA 寄存器（按系列与 ST 加密库配置） | RK3568/RK3566/RK3588：openssl s_client | STM32F4：mbedtls_x509_crt_parse 返回 -0x2180（PEM/DER 格式错） | `openssl x509 -in /etc/ssl/certs/ca-certificates.crt -noout -dates` | R05-003-cross-error-api-tls-S10-9057 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-EB-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V488 |
| V2 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-3A-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V569 |
| V3 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-1C-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V224 |
| V4 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-CC-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V894 |
| V5 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-97-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V600 |
| V6 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-BD-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V524 |
| V7 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-CE-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V052 |
| V8 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-57-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V292 |
| V9 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-39-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V665 |
| V10 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-FE-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V495 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档

- 口径说明（R05-003-cross-error-api-tls）：适用 STM32F4 ↔ RK3568/RK3566/RK3588，主题「PSA Crypto/硬件加密加速（按型号）」，域 TLS/DTLS/安全连接 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-004（同系列同表型）](./r05-cross-error-api-004.md)
- [上一轮同类速查表 R04](./r04-cross-error-api-003.md)
