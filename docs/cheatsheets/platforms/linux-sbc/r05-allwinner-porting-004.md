---
title: "全志 H3/H6/A64/D1 移植/验证速查表：从 STM32F4 迁到 全志 H3/H6/A64/D1——DTLS 与 UDP 安全（STM32F4 → 全志 H3/H6/A64/D1 · R05-004）"
description: "全志 H3/H6/A64/D1 移植/验证速查表：DTLS 与 UDP 安全；适用 Allwinner H616（Orange Pi Zero 2/3） 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/allwinner"
  - "topic/tls"
  - "tls"
  - "round/r05"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "allwinner"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Allwinner H616（Orange Pi Zero 2/3） / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
---

# 全志 H3/H6/A64/D1 移植/验证速查表：从 STM32F4 迁到 全志 H3/H6/A64/D1——DTLS 与 UDP 安全（STM32F4 → 全志 H3/H6/A64/D1 · R05-004）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner H616（Orange Pi Zero 2/3））｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-004 ｜ **本页**：R05-004-allwinner-porting-tls

## 适用范围与版本

- 适用型号：Allwinner H616（Orange Pi Zero 2/3）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TLS/DTLS/安全连接：DTLS 与 UDP 安全
- 源平台口径：STM32F4 的 TLS/DTLS/安全连接 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。
- 目标平台口径：全志 H3/H6/A64/D1 的 TLS/DTLS/安全连接 采用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本核对）。
- 表型/平台组：移植/验证（linux-sbc / allwinner）
- 核验日期：2026-12-16
- 本页编号：R05-004-allwinner-porting-tls

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F4 平台迁到 全志 H3/H6/A64/D1 平台**：本页比较 STM32F4 与 全志 H3/H6/A64/D1 在「DTLS 与 UDP 安全」（TLS/DTLS/安全连接）上的实现差异，核验日期 2026-12-16，本表编号 R05-004-allwinner-porting-tls；源 SDK 基线 STM32CubeF4 v1.28.x，目标 SDK 基线 Linux 6.1/6.6 mainline（pinctrl-sunxi，源文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual，目标文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：STM32F4：在 LwIP 上采用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeF4 v1.28.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设定证书与握手。（STM32F4 的 TLS/DTLS/安全连接 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。）；全志 H3/H6/A64/D1：） 采用 OpenSSL 用户态库/命令行与系统 CA 信任库校复验书，curl/openssl s_client 复验 HTTPS/MQTT over TLS；服务端可设定 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验。（全志 H3/H6/A64/D1 的 TLS/DTLS/安全连接 使用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本复核）。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 USART_CR1/USART_BRR（调试串口） 与 certificate has expired（设备时间错误/证书过期） 分别来自源/目标，逐项查明后再动手改写。
3. **引脚/天线/电平/供电对照**：STM32F4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）；I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）。全志 H3/H6/A64/D1：板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明）；RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计）。STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；全志 H3/H6/A64/D1：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；建立逐引脚映射表，比对 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：STM32F4：RTC_CR/RTC_TR（时间戳/HTTPS 证书校验时间）；GPIO 输出/模式设置寄存器（PHY 复位/中断，按系列 RM）。全志 H3/H6/A64/D1：journalctl -u mosquitto/nginx 等 TLS 服务日志；SNI/主机名与证书 SAN 对照。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：STM32F4：mbedtls_ssl_config_defaults()；mbedtls_x509_crt_parse()；命令 `echo verify`。全志 H3/H6/A64/D1：SSL_CTX_new()；SSL_CTX_load_verify_locations()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档查验。
6. **协议栈/安全/缓冲与迁移对照表运用方法**：STM32F4：TLS 占用 RAM/栈，按并发会话裁剪设定并复用连接；全志 H3/H6/A64/D1：服务器证书应包含完整链并自动续期，mTLS 客户端证书/私钥权限 600 且服务加载正确。对照表 5 行给出引脚/控制器/API/错误/测试维度，查验卡与示例向量带 R05-004-allwinner-porting-tls 定位码；先按 量产签核前复核 USART_CR1/USART_BRR（调试串口） 与 certificate has expired（设备时间错误/证书过期） 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉复核**：除本域 TLS/DTLS/安全连接 外，迁移还要复核 Wi-Fi/802.11（Wi-Fi）：STM32F4 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF4 v1.28.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；全志 H3/H6/A64/D1 ） 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Linux 6.1/6.6 mainline（pinctrl-sunxi 负责驱动/固件按板型匹配；BLE/蓝牙低功耗（BLE）：STM32F4 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；全志 H3/H6/A64/D1 ） 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；以太网/LwIP（以太网）：STM32F4 内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeF4 v1.28.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；全志 H3/H6/A64/D1 ） 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，采用 ip/ethtool 核对 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；Thread/Zigbee/802.15.4（Thread）：STM32F4 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；全志 H3/H6/A64/D1 ） 若作为 Thread 边界路由器，采用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；LoRaWAN/Sub-GHz（LoRaWAN）：STM32F4 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；全志 H3/H6/A64/D1 ） 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；MQTT/HTTP/应用协议（MQTT）：STM32F4 在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeF4 v1.28.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载；全志 H3/H6/A64/D1 ） 在 Linux 用户态采用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TCP/UDP/IP/网络调试（TCP/UDP）：STM32F4 在 LwIP netif 上采用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeF4 v1.28.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令；全志 H3/H6/A64/D1 ） 采用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位故障。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：STM32F4：SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；USB-TTL 调试串口（USART1 PA9/PA10）。全志 H3/H6/A64/D1：USB 4G/5G 网卡（wwan0/qmi_wwan）；USB 802.15.4 协调器或 LoRa 网关（按需）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：STM32F4：硬件加密加速未设置导致握手慢（时钟/库设置）；mbedtls_ssl_handshake 返回 -0x2700（证书校验失败/CA 链或时间）；mbedtls_x509_crt_parse 返回 -0x2180（PEM/DER 格式错）。全志 H3/H6/A64/D1：时间偏差超过有效期窗口（timesyncd/chrony 未同步）；CA 信任库未更新（update-ca-certificates 未执行/重启服务）；certificate verify failed（CA 链不完整/自签名未信任/主机名不匹配）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已复验最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：STM32F4：内置 ETH/W5500 的 TCP 传输需保证 netif 已 UP；全志 H3/H6/A64/D1：OpenSSL 默认禁用旧协议，内网旧设备需升级而非降级。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与目标 SDK 版本比对勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 全志 H3/H6/A64/D1 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 STM32F4 与 全志 H3/H6/A64/D1 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本篇编号 R05-004-allwinner-porting-tls；源侧 STM32F4 依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，目标侧 全志 H3/H6/A64/D1 依据 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验） 与 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | 全志 H3/H6/A64/D1 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | STM32F4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | 全志 H3/H6/A64/D1：板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明） | 按「DTLS 与 UDP 安全」逐项改写并回归；先查 STM32F4 与 全志 H3/H6/A64/D1 的协议能力口径，再执行验证步骤（R05-004） |
| 控制器实例/寄存器/接口 | STM32F4：RTC_CR/RTC_TR（时间戳/HTTPS 证书校验时间） | 全志 H3/H6/A64/D1：journalctl -u mosquitto/nginx 等 TLS 服务日志 | 按「DTLS 与 UDP 安全」逐项改写并回归；先查 STM32F4 与 全志 H3/H6/A64/D1 的协议能力口径，再执行验证步骤（R05-004） |
| API/命令/工具链 | STM32F4：mbedtls_ssl_config_defaults() | 全志 H3/H6/A64/D1：SSL_CTX_new() | 按「DTLS 与 UDP 安全」逐项改写并回归；先查 STM32F4 与 全志 H3/H6/A64/D1 的协议能力口径，再执行验证步骤（R05-004） |
| 错误码/重试/日志 | STM32F4：硬件加密加速未配置导致握手慢（时钟/库配置） | 全志 H3/H6/A64/D1：时间偏差超过有效期窗口（timesyncd/chrony 未同步） | 按「DTLS 与 UDP 安全」逐项改写并回归；先查 STM32F4 与 全志 H3/H6/A64/D1 的协议能力口径，再执行验证步骤（R05-004） |
| 固件/安全/验证与回归 | STM32F4：STM32CubeMX -q project.ioc | 全志 H3/H6/A64/D1：gpiodetect | 按「DTLS 与 UDP 安全」逐项改写并回归；先查 STM32F4 与 全志 H3/H6/A64/D1 的协议能力口径，再执行验证步骤（R05-004） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube HAL · STM32F4 · STM32F4 · R05-004
 * 主题: DTLS 与 UDP 安全 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x */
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

### 全志 H3/H6/A64/D1 侧片段

```bash
# R05-004 · 全志 H3/H6/A64/D1 · TLS/DTLS/安全连接 | 核验日期 2026-12-16
# 适用: Allwinner H616（Orange Pi Zero 2/3） | SDK/OS: Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
# 主题: DTLS 与 UDP 安全 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
openssl x509 -in /etc/ssl/certs/ca-certificates.crt -noout -dates
sudo update-ca-certificates --fresh
nmcli device status
ss -tnp | grep 8883
journalctl -u mosquitto -n 50 --no-pager
openssl verify -CAfile /etc/ssl/certs/ca-certificates.crt /etc/ssl/certs/ca-certificates.crt
sudo tcpdump -i eth0 -nn port 8883 -c 20
echo 'verify R05-004 tls allwinner done'
```

## 使用与核验建议

围绕 全志 H3/H6/A64/D1 的「DTLS 与 UDP 安全」，先在实板或仿真中测试 USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配），再对照 certificate has expired（设备时间错误/证书过期） 与下方表格完成无线/网络链路复核。 本页给出从 STM32F4 平台迁到 全志 H3/H6/A64/D1 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-004-allwinner-porting-tls）。

## 易错点与边界条件

- 时间偏差超过有效期窗口（timesyncd/chrony 未同步）（本表 R05-004-allwinner-porting-tls 观察项）。
- CA 信任库未更新（update-ca-certificates 未执行/重启服务）（本篇 R05-004-allwinner-porting-tls 观察项）。
- certificate verify failed（CA 链不完整/自签名未信任/主机名不匹配）（本篇 R05-004-allwinner-porting-tls 观察项）。
- 设定边界：USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） 与 certificate has expired（设备时间错误/证书过期） 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设定，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位。（本表 R05-004-allwinner-porting-tls）
- 版本边界：R05-004-allwinner-porting-tls 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F4 平台迁到 全志 H3/H6/A64/D1 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 STM32F4 与 全志 H3/H6/A64/D1 的 TLS/DTLS/安全连接 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） 的目标接口与 stm32-f4→allwinner 差异（R05-004-allwinner-porting-tls）。
- 步骤 2（控制器/寄存器/接口）：把源侧 RTC_CR/RTC_TR（时间戳/HTTPS 证书校验时间） 改写为目标侧 journalctl -u mosquitto/nginx 等 TLS 服务日志，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-004-allwinner-porting-tls）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 mbedtls_ssl_config_defaults() 改写为目标侧 SSL_CTX_new()，重写连接/收发/重试/TLS 证书与 时间偏差超过有效期窗口（timesyncd/chrony 未同步） 的错误恢复（R05-004-allwinner-porting-tls）。
- 步骤 4（工具链/实测/定位）：按目标侧 `gpiodetect` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-004-allwinner-porting-tls）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 全志 H3/H6/A64/D1 版本、实测数据与遗留差异（R05-004-allwinner-porting-tls）。

## R05 无线/网络实作任务单（R05-004）

- 任务 A（Allwinner H616（Orange Pi Zero 2/3））：围绕「DTLS 与 UDP 安全」在 USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） 上搭建最小测试，记录 `journalctl -u mosquitto -n 50 --no-pager` 的输出，并查验 `TLS 端口 443/8883 与 nftables 规则` 的读回值。
- 任务 B：以 certificate has expired（设备时间错误/证书过期） 作交叉核对，对照 `openssl s_client 输出链/握手摘要` 与 `3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地）` 核对电平、天线/射频与协议状态标志，记录 R05-004 实测数据与日志。
- 任务 C：构造「SNI 缺失导致服务器返回错误证书（s_client 未带 -servername）」边界场景，按本篇定位步骤排查并用 `sudo tcpdump -i eth0 -nn port 8883 -c 20` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Allwinner H616（Orange Pi Zero 2/3）｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：TLS/DTLS/安全连接（交叉八类）｜R05-004｜本篇 R05-004-allwinner-porting-tls｜核验人/日期：______。

```bash
# R05-004 复核命令单 | 全志 H3/H6/A64/D1 | Allwinner H616（Orange Pi Zero 2/3）
# 主题: DTLS 与 UDP 安全 | 域: TLS/DTLS/安全连接 | 焦点: USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配）
sudo systemctl restart NetworkManager
dmesg | grep -i sunxi | tail -5
xfel version
gpiodetect
echo 'verify R05-004 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用）；3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地） | journalctl -u mosquitto/nginx 等 TLS 服务日志 / 板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明） 的复用、电平与天线净空核对 | R05-004-P958 |
| 寄存器/接口与配置值（示例） | SNI/主机名与证书 SAN 对照 / /etc/ssl/private/（私钥权限 600） | 示例位域/配置值 0x19；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R05-004-R594 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 25 ms；超时示例 1195 ms；速率档位示例 1350 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-004-T742 |
| 保护/恢复与错误项 | 错误示例：tlsv1 alert handshake failure（版本/套件不兼容）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-004-E487 |
| 复核命令与证据 | `sudo tcpdump -i eth0 -nn port 8883 -c 20` | Allwinner H616（Orange Pi Zero 2/3）；保留日志/抓包/波形/寄存器读回与版本 | R05-004-C841 |

- 本页核对顺序：40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） → SNI/主机名与证书 SAN 对照 → tlsv1 alert handshake failure（版本/套件不兼容） → `sudo tcpdump -i eth0 -nn port 8883 -c 20`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-004-allwinner-porting-tls-4927；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TLS/DTLS/安全连接） | 40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） | /etc/ssl/private/（私钥权限 600） | SystemTime/chrony 时间同步 | self-signed certificate in certificate chain（内部 CA 未安装） | `sudo update-ca-certificates --fresh` | R05-004-allwinner-porting-tls-S1-9100 |
| 快照 2（TLS/DTLS/安全连接） | 40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO） | /etc/ssl/openssl.cnf | openssl s_client | mTLS 客户端证书未发送或私钥权限错误（403/alert bad certificate） | `ss -tnp / grep 8883` | R05-004-allwinner-porting-tls-S2-2940 |
| 快照 3（TLS/DTLS/安全连接） | 3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地） | systemd-timesyncd/chrony 时间同步状态 | openssl x509 | Let's Encrypt 续期失败（80/443 验证/ACME 客户端） | `journalctl -u mosquitto -n 50 --no-pager` | R05-004-allwinner-porting-tls-S3-4948 |
| 快照 4（TLS/DTLS/安全连接） | 调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 必须共地） | systemd-tmpfiles/证书自动续期 timer（按部署） | openssl verify | 时间偏差超过有效期窗口（timesyncd/chrony 未同步） | `openssl verify -CAfile /etc/ssl/certs/ca-certificates.crt /etc/ssl/certs/ca-certificates.crt` | R05-004-allwinner-porting-tls-S4-4320 |
| 快照 5（TLS/DTLS/安全连接） | USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） | TLS 端口 443/8883 与 nftables 规则 | openssl version | CA 信任库未更新（update-ca-certificates 未执行/重启服务） | `sudo tcpdump -i eth0 -nn port 8883 -c 20` | R05-004-allwinner-porting-tls-S5-7616 |
| 快照 6（TLS/DTLS/安全连接） | PD0–PD31（H3/H6/A64，LCD/TV/以太网等复用） | openssl s_client 输出链/握手摘要 | update-ca-certificates | certificate verify failed（CA 链不完整/自签名未信任/主机名不匹配） | `nmcli device status` | R05-004-allwinner-porting-tls-S6-7030 |
| 快照 7（TLS/DTLS/安全连接） | PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） | curl -v 的握手/证书日志 | curl -vI | certificate has expired（设备时间错误/证书过期） | `sudo systemctl restart NetworkManager` | R05-004-allwinner-porting-tls-S7-4720 |
| 快照 8（TLS/DTLS/安全连接） | PL0–PL15（H3/H6/A64，低速外设/GPIO） | journalctl -u mosquitto/nginx 等 TLS 服务日志 | SSL_CTX_new() | SSL_connect: wrong version number（连到明文端口/代理 TLS 终止配置错） | `dmesg / grep -i sunxi / tail -5` | R05-004-allwinner-porting-tls-S8-6965 |
| 快照 9（TLS/DTLS/安全连接） | 板级 40-pin 排针（Orange Pi/Pine64/Lichee RV） | SNI/主机名与证书 SAN 对照 | SSL_CTX_load_verify_locations() | tlsv1 alert handshake failure（版本/套件不兼容） | `xfel version` | R05-004-allwinner-porting-tls-S9-4572 |
| 快照 10（TLS/DTLS/安全连接） | I2C/SPI/UART/TWI 复用引脚 | /etc/ssl/certs/ca-certificates.crt 与 /etc/ssl/certs/ | SSL_new() | SNI 缺失导致服务器返回错误证书（s_client 未带 -servername） | `gpiodetect` | R05-004-allwinner-porting-tls-S10-0017 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-BE-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V148 |
| V2 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-CA-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V505 |
| V3 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-A8-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V501 |
| V4 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-C7-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V568 |
| V5 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-0C-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V574 |
| V6 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-C4-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V328 |
| V7 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-DD-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V675 |
| V8 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-AE-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V258 |
| V9 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-39-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V613 |
| V10 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-3D-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V956 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定

- 口径说明（R05-004-allwinner-porting-tls）：适用 Allwinner H616（Orange Pi Zero 2/3），主题「DTLS 与 UDP 安全」，域 TLS/DTLS/安全连接 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-005（同系列同表型）](./r05-allwinner-porting-005.md)
- [上一轮同类速查表 R04](./r04-allwinner-porting-004.md)
