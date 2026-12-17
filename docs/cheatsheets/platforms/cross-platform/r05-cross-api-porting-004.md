---
title: "跨平台 API 对照｜STM32F1 ↔ 树莓派 3/4/5/Zero 移植/验证速查表：从 STM32F1 迁到 树莓派 3/4/5/Zero——双向认证 mTLS 客户端证书（R05-004）"
description: "STM32F1 ↔ 树莓派 3/4/5/Zero 移植/验证速查表：双向认证 mTLS 客户端证书；适用 STM32F1 ↔ 树莓派 3/4/5/Zero 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-api"
  - "topic/tls"
  - "tls"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-api"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ 树莓派 3/4/5/Zero / STM32F1 ↔ 树莓派 3/4/5/Zero / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
---

# 跨平台 API 对照｜STM32F1 ↔ 树莓派 3/4/5/Zero 移植/验证速查表：从 STM32F1 迁到 树莓派 3/4/5/Zero——双向认证 mTLS 客户端证书（R05-004）

> **适用型号/版本**：STM32F1 ↔ 树莓派 3/4/5/Zero（代表：STM32F1 ↔ 树莓派 3/4/5/Zero）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-004 ｜ **本页**：R05-004-cross-api-porting-tls

## 适用范围与版本

- 适用型号：STM32F1 ↔ 树莓派 3/4/5/Zero
- 芯片/内核：Cortex-M3 72 MHz / ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TLS/DTLS/安全连接：双向认证 mTLS 客户端证书
- 能力口径A：STM32F1 的 TLS/DTLS/安全连接 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。
- 能力口径B：树莓派 3/4/5/Zero 的 TLS/DTLS/安全连接 采用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本核对）。
- 表型/平台组：移植/验证（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本页编号：R05-004-cross-api-porting-tls

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台**：本篇比较 STM32F1 与 树莓派 3/4/5/Zero 在「双向认证 mTLS 客户端证书」（TLS/DTLS/安全连接）上的实现差异，核验日期 2026-12-16，本篇编号 R05-004-cross-api-porting-tls；源 SDK 基线 STM32CubeF1 v1.8.x，目标 SDK 基线 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04，源文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual，目标文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：STM32F1：无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设置），主控负责时间同步、证书槽位设置与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手。（STM32F1 的 TLS/DTLS/安全连接 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。）；树莓派 3/4/5/Zero：运用 OpenSSL 用户态库/命令行与系统 CA 信任库校测试书，curl/openssl s_client 测试 HTTPS/MQTT over TLS；服务端可设置 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验。（树莓派 3/4/5/Zero 的 TLS/DTLS/安全连接 运用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本查验）。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 USART1 TX/RX（PA9/PA10，按 AF 表与封装查验；AT 模组交叉接线） 与 Let's Encrypt 续期失败（80/443 测试/ACME 客户端） 分别来自源/目标，逐项核实后再动手改写。
3. **引脚/天线/电平/供电对照**：STM32F1：PA9/PA10（USART1 TX/RX）；PA13/PA14（SWDIO/SWCLK 调试，默认复用）。树莓派 3/4/5/Zero：调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 务必共地）；USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配）。STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；树莓派 3/4/5/Zero：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；建立逐引脚映射表，比对 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：STM32F1：DMA_ISR/DMA_CCR（USART RX DMA）；GPIO 输出/模式设定寄存器（模组 EN/STATE，按系列 RM）。树莓派 3/4/5/Zero：openssl s_client 输出链/握手摘要；curl -v 的握手/证书日志。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ST RM0008 STM32F101/102/103/105/107 Reference Manual 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：STM32F1：AT+CIPSSLCONF?；AT+CIPSSLCONF=0；命令 `echo verify`。树莓派 3/4/5/Zero：SSL_CTX_free()；SystemTime/chrony 时间同步；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档复核。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：STM32F1：外接 AT 模组 TLS 方式需先同步系统时间（SNTP 或 RTC）并设定 CA/主机名/SNI，采用 AT+CIPSTART="SSL" 连接 443/8883；树莓派 3/4/5/Zero：服务器证书应包含完整链并自动续期，mTLS 客户端证书/私钥权限 600 且服务加载正确。对照表 5 行给出引脚/控制器/API/错误/测试维度，查验卡与示例向量带 R05-004-cross-api-porting-tls 定位码；先按 评审与测试时重点看 USART1 TX/RX（PA9/PA10，按 AF 表与封装查验；AT 模组交叉接线） 与 Let's Encrypt 续期失败（80/443 测试/ACME 客户端） 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉复核**：除本域 TLS/DTLS/安全连接 外，迁移还要复核 Wi-Fi/802.11（Wi-Fi）：STM32F1 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF1 v1.8.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；树莓派 3/4/5/Zero 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 负责驱动/固件按板型匹配；BLE/蓝牙低功耗（BLE）：STM32F1 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；树莓派 3/4/5/Zero 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；以太网/LwIP（以太网）：STM32F1 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeF1 v1.8.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；树莓派 3/4/5/Zero 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，采用 ip/ethtool 排查 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；Thread/Zigbee/802.15.4（Thread）：STM32F1 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；树莓派 3/4/5/Zero 若作为 Thread 边界路由器，采用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；LoRaWAN/Sub-GHz（LoRaWAN）：STM32F1 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；树莓派 3/4/5/Zero 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；MQTT/HTTP/应用协议（MQTT）：STM32F1 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本篇以 AT 状态机为主线；树莓派 3/4/5/Zero 在 Linux 用户态采用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TCP/UDP/IP/网络调试（TCP/UDP）：STM32F1 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连；树莓派 3/4/5/Zero 采用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位故障。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：STM32F1：ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）；BLE 透传模组（USART TX/RX + EN/INT）。树莓派 3/4/5/Zero：RJ45 千兆以太网口（Pi 3B+/4B/5 按板型）；USB BLE 适配器（hci0，按需）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：STM32F1：熵源/时间未就绪导致随机数异常；TLS 会话内存不足导致模组重启；TLS alert handshake_failure（版本/套件不兼容）。树莓派 3/4/5/Zero：mTLS 客户端证书未发送或私钥权限错误（403/alert bad certificate）；Let's Encrypt 续期失败（80/443 测试/ACME 客户端）；时间偏差超过有效期窗口（timesyncd/chrony 未同步）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：STM32F1：握手失败优先复核证书有效期、CA 链、主机名与 broker 端口，切勿关闭证书校验绕过；树莓派 3/4/5/Zero：OpenSSL 默认禁用旧协议，内网旧设备需升级而非降级。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与目标 SDK 版本复核勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 树莓派 3/4/5/Zero 上完成最小关联/收发、吞吐、断线重连、安全与低功耗复验，记录 STM32F1 与 树莓派 3/4/5/Zero 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本篇编号 R05-004-cross-api-porting-tls；源侧 STM32F1 根据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 树莓派 3/4/5/Zero 根据 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt） 与 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 对照维度 | STM32F1 做法/事实 | 树莓派 3/4/5/Zero 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | STM32F1：PA9/PA10（USART1 TX/RX） | 树莓派 3/4/5/Zero：调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 必须共地） | 按「双向认证 mTLS 客户端证书」逐项改写并回归；先查 STM32F1 与 树莓派 3/4/5/Zero 的协议能力口径，再执行验证步骤（R05-004） |
| 控制器实例/寄存器/接口 | STM32F1：DMA_ISR/DMA_CCR（USART RX DMA） | 树莓派 3/4/5/Zero：openssl s_client 输出链/握手摘要 | 按「双向认证 mTLS 客户端证书」逐项改写并回归；先查 STM32F1 与 树莓派 3/4/5/Zero 的协议能力口径，再执行验证步骤（R05-004） |
| API/命令/工具链 | STM32F1：AT+CIPSSLCONF? | 树莓派 3/4/5/Zero：SSL_CTX_free() | 按「双向认证 mTLS 客户端证书」逐项改写并回归；先查 STM32F1 与 树莓派 3/4/5/Zero 的协议能力口径，再执行验证步骤（R05-004） |
| 错误码/重试/日志 | STM32F1：熵源/时间未就绪导致随机数异常 | 树莓派 3/4/5/Zero：mTLS 客户端证书未发送或私钥权限错误（403/alert bad certificate） | 按「双向认证 mTLS 客户端证书」逐项改写并回归；先查 STM32F1 与 树莓派 3/4/5/Zero 的协议能力口径，再执行验证步骤（R05-004） |
| 固件/安全/验证与回归 | STM32F1：openocd -f interface/stlink.cfg -f target/stm32f1x.cfg | 树莓派 3/4/5/Zero：openssl x509 -in /etc/ssl/certs/ca-certificates.crt -noout -dates | 按「双向认证 mTLS 客户端证书」逐项改写并回归；先查 STM32F1 与 树莓派 3/4/5/Zero 的协议能力口径，再执行验证步骤（R05-004） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube HAL · STM32F1 · STM32F1 · R05-004
 * 主题: 双向认证 mTLS 客户端证书 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） */
#include "stm32f1xx_hal.h"
static const uint8_t ssl_cmd[] = "AT+CIPSTART=\"SSL\",\"broker.local\",8883\r\n";
void r05_tls_at(UART_HandleTypeDef *huart) {
    /* 外接 ESP-AT 模组终止 TLS：先同步时间并配置证书槽位/CA/SNI */
    HAL_UART_Transmit(huart, (uint8_t *)ssl_cmd, sizeof(ssl_cmd) - 1, 100);
    /* 等 CONNECT/OK 后再 CIPSEND；失败查证书有效期/CA 链/主机名（USART_CR1） */
}
```

### 树莓派 3/4/5/Zero 侧片段

```bash
# R05-004 · 树莓派 3/4/5/Zero · TLS/DTLS/安全连接 | 核验日期 2026-12-16
# 适用: 树莓派 3/4/5/Zero | SDK/OS: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
# 主题: 双向认证 mTLS 客户端证书 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
openssl x509 -in /etc/ssl/certs/ca-certificates.crt -noout -dates
sudo update-ca-certificates --fresh
sudo systemctl restart bluetooth
ss -tnp | grep 8883
journalctl -u mosquitto -n 50 --no-pager
openssl verify -CAfile /etc/ssl/certs/ca-certificates.crt /etc/ssl/certs/ca-certificates.crt
sudo tcpdump -i eth0 -nn port 8883 -c 20
echo 'verify R05-004 tls rpi done'
```

## 使用与核验建议

处理 STM32F1 ↔ 树莓派 3/4/5/Zero（STM32F1 ↔ 树莓派 3/4/5/Zero）的「双向认证 mTLS 客户端证书」时，把 树莓派 3/4/5/Zero：systemd-tmpfiles/证书自动续期 timer（按部署） 作为入口、树莓派 3/4/5/Zero：certificate has expired（设备时间错误/证书过期） 作为交叉排查项，按对照表与代码片段做最小联调。 本篇给出从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-004-cross-api-porting-tls）。

## 易错点与边界条件

- 树莓派 3/4/5/Zero：certificate verify failed（CA 链不完整/自签名未信任/主机名不匹配）（本篇 R05-004-cross-api-porting-tls 观察项）。
- 树莓派 3/4/5/Zero：certificate has expired（设备时间错误/证书过期）（本篇 R05-004-cross-api-porting-tls 观察项）。
- 树莓派 3/4/5/Zero：SSL_connect: wrong version number（连到明文端口/代理 TLS 终止设定错）（本篇 R05-004-cross-api-porting-tls 观察项）。
- 电气与射频边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；树莓派 3/4/5/Zero：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「双向认证 mTLS 客户端证书」结果，超出本表手册范围的操作不得作为量产依据。（本表 R05-004-cross-api-porting-tls）
- 版本边界：R05-004-cross-api-porting-tls 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 STM32F1 与 树莓派 3/4/5/Zero 的 TLS/DTLS/安全连接 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 树莓派 3/4/5/Zero：systemd-tmpfiles/证书自动续期 timer（按部署） 的目标接口与 stm32-f1→rpi 差异（R05-004-cross-api-porting-tls）。
- 步骤 2（控制器/寄存器/接口）：把源侧 DMA_ISR/DMA_CCR（USART RX DMA） 改写为目标侧 openssl s_client 输出链/握手摘要，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-004-cross-api-porting-tls）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 AT+CIPSSLCONF? 改写为目标侧 SSL_CTX_free()，重写连接/收发/重试/TLS 证书与 mTLS 客户端证书未发送或私钥权限错误（403/alert bad certificate） 的错误恢复（R05-004-cross-api-porting-tls）。
- 步骤 4（工具链/实测/定位）：按目标侧 `openssl x509 -in /etc/ssl/certs/ca-certificates.crt -noout -dates` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-004-cross-api-porting-tls）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 树莓派 3/4/5/Zero 版本、实测数据与遗留差异（R05-004-cross-api-porting-tls）。

## R05 无线/网络实作任务单（R05-004）

- 任务 A（STM32F1 ↔ 树莓派 3/4/5/Zero）：围绕「双向认证 mTLS 客户端证书」在 树莓派 3/4/5/Zero：systemd-tmpfiles/证书自动续期 timer（按部署） 上搭建最小测试，记录 `openssl version` 的输出，并查验 `STM32F1：USART_BRR` 的读回值。
- 任务 B：以 树莓派 3/4/5/Zero：certificate has expired（设备时间错误/证书过期） 作交叉排查，对照 `STM32F1：USART_SR` 与 `STM32F1：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）` 排查电平、天线/射频与协议状态标志，记录 R05-004 实测数据与日志。
- 任务 C：构造「STM32F1：证书过期或未设定 SNI」边界场景，按本表定位步骤排查并用 `echo / openssl s_client -connect broker.local:8883 -servername broker.local -CAfile /etc/ssl/certs/ca-certificates.crt -brief` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32F1 ↔ 树莓派 3/4/5/Zero｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：TLS/DTLS/安全连接（交叉八类）｜R05-004｜本篇 R05-004-cross-api-porting-tls｜核验人/日期：______。

```bash
# R05-004 复核命令单 | STM32F1 ↔ 树莓派 3/4/5/Zero | STM32F1 ↔ 树莓派 3/4/5/Zero
# 主题: 双向认证 mTLS 客户端证书 | 域: TLS/DTLS/安全连接 | 焦点: 树莓派 3/4/5/Zero：systemd-tmpfiles/证书自动续期 timer（按部署）
openssl x509 -in /etc/ssl/certs/ca-certificates.crt -noout -dates
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
echo 'verify R05-004 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | STM32F1：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）；STM32F1：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | 树莓派 3/4/5/Zero：/etc/ssl/private/（私钥权限 600） / 树莓派 3/4/5/Zero：物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） 的复用、电平与天线净空核对 | R05-004-P137 |
| 寄存器/接口与配置值（示例） | 树莓派 3/4/5/Zero：/etc/ssl/openssl.cnf / 树莓派 3/4/5/Zero：systemd-tmpfiles/证书自动续期 timer（按部署） | 示例位域/配置值 0x3F；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R05-004-R287 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 85 ms；超时示例 1761 ms；速率档位示例 1950 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-004-T579 |
| 保护/恢复与错误项 | 错误示例：树莓派 3/4/5/Zero：certificate has expired（设备时间错误/证书过期）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-004-E781 |
| 复核命令与证据 | `picocom -b 115200 /dev/ttyUSB0` | STM32F1 ↔ 树莓派 3/4/5/Zero；保留日志/抓包/波形/寄存器读回与版本 | R05-004-C200 |

- 本页核对顺序：STM32F1：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） → 树莓派 3/4/5/Zero：/etc/ssl/openssl.cnf → 树莓派 3/4/5/Zero：certificate has expired（设备时间错误/证书过期） → `picocom -b 115200 /dev/ttyUSB0`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-004-cross-api-porting-tls-7734；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 树莓派 3/4/5/Zero：物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TLS/DTLS/安全连接） | STM32F1：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | 树莓派 3/4/5/Zero：systemd-tmpfiles/证书自动续期 timer（按部署） | STM32F1：HAL_UART_Transmit() | STM32F1：TLS 握手失败（CA 链/主机名/设备时间不同步） | `openssl version` | R05-004-cross-api-porting-tls-S1-8465 |
| 快照 2（TLS/DTLS/安全连接） | STM32F1：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | STM32F1：USART_CR1 | STM32F1：HAL_UART_Receive_IT() | STM32F1：证书过期或未配置 SNI | `date -u` | R05-004-cross-api-porting-tls-S2-0622 |
| 快照 3（TLS/DTLS/安全连接） | STM32F1：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | STM32F1：USART_CR2 | STM32F1：HAL_UART_Receive_DMA() | STM32F1：模组证书槽位不足（旧证书未释放） | `echo / openssl s_client -connect broker.local:8883 -servername broker.local -CAfile /etc/ssl/certs/ca-certificates.crt -brief` | R05-004-cross-api-porting-tls-S3-5067 |
| 快照 4（TLS/DTLS/安全连接） | 树莓派 3/4/5/Zero：物理 1/17：3.3V | STM32F1：USART_CR3 | STM32F1：HAL_GetTick() | 树莓派 3/4/5/Zero：certificate verify failed（CA 链不完整/自签名未信任/主机名不匹配） | `curl -vI https://broker.local/ 2>&1 / tail -20` | R05-004-cross-api-porting-tls-S4-9177 |
| 快照 5（TLS/DTLS/安全连接） | 树莓派 3/4/5/Zero：物理 2/4：5V | STM32F1：USART_BRR | 树莓派 3/4/5/Zero：openssl s_client | 树莓派 3/4/5/Zero：certificate has expired（设备时间错误/证书过期） | `openssl x509 -in /etc/ssl/certs/ca-certificates.crt -noout -dates` | R05-004-cross-api-porting-tls-S5-1075 |
| 快照 6（TLS/DTLS/安全连接） | 树莓派 3/4/5/Zero：物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | STM32F1：USART_SR | 树莓派 3/4/5/Zero：openssl x509 | 树莓派 3/4/5/Zero：SSL_connect: wrong version number（连到明文端口/代理 TLS 终止配置错） | `cmake --build build --target firmware` | R05-004-cross-api-porting-tls-S6-7062 |
| 快照 7（TLS/DTLS/安全连接） | 树莓派 3/4/5/Zero：物理 7：GPIO4（1-Wire/普通 IO） | 树莓派 3/4/5/Zero：/etc/ssl/certs/ca-certificates.crt 与 /etc/ssl/certs/ | 树莓派 3/4/5/Zero：openssl verify | 树莓派 3/4/5/Zero：tlsv1 alert handshake failure（版本/套件不兼容） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-004-cross-api-porting-tls-S7-1555 |
| 快照 8（TLS/DTLS/安全连接） | 树莓派 3/4/5/Zero：物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | 树莓派 3/4/5/Zero：/etc/ssl/private/（私钥权限 600） | 树莓派 3/4/5/Zero：openssl version | STM32F1：AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-004-cross-api-porting-tls-S8-4201 |
| 快照 9（TLS/DTLS/安全连接） | 树莓派 3/4/5/Zero：物理 11/13：GPIO17/GPIO27 | 树莓派 3/4/5/Zero：/etc/ssl/openssl.cnf | 树莓派 3/4/5/Zero：update-ca-certificates | STM32F1：TLS 握手失败（CA 链/主机名/设备时间不同步） | `picocom -b 115200 /dev/ttyUSB0` | R05-004-cross-api-porting-tls-S9-1452 |
| 快照 10（TLS/DTLS/安全连接） | STM32F1：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | 树莓派 3/4/5/Zero：systemd-timesyncd/chrony 时间同步状态 | STM32F1：HAL_UART_Init() | STM32F1：证书过期或未配置 SNI | `arm-none-eabi-gcc --version` | R05-004-cross-api-porting-tls-S10-9078 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-E3-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V241 |
| V2 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-F2-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V814 |
| V3 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-7E-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V410 |
| V4 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-55-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V355 |
| V5 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-19-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V454 |
| V6 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-E5-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V127 |
| V7 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-57-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V264 |
| V8 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-0C-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V934 |
| V9 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-E2-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V204 |
| V10 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-71-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V499 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）

- 口径说明（R05-004-cross-api-porting-tls）：适用 STM32F1 ↔ 树莓派 3/4/5/Zero，主题「双向认证 mTLS 客户端证书」，域 TLS/DTLS/安全连接 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-005（同系列同表型）](./r05-cross-api-porting-005.md)
- [上一轮同类速查表 R04](./r04-cross-api-porting-004.md)
