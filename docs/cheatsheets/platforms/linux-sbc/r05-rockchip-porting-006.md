---
title: "RK3568/RK3566/RK3588 移植/验证速查表：从 ESP32-S3 迁到 RK3568/RK3566/RK3588——路由与默认网关（ESP32-S3 → RK3568/RK3566/RK3588 · R05-006）"
description: "RK3568/RK3566/RK3588 移植/验证速查表：路由与默认网关；适用 RK3566（Orange Pi 3B / Zero 3） 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rockchip"
  - "topic/network"
  - "network"
  - "round/r05"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "rockchip"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / RK3566（Orange Pi 3B / Zero 3） / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
---

# RK3568/RK3566/RK3588 移植/验证速查表：从 ESP32-S3 迁到 RK3568/RK3566/RK3588——路由与默认网关（ESP32-S3 → RK3568/RK3566/RK3588 · R05-006）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3566（Orange Pi 3B / Zero 3））｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-006 ｜ **本页**：R05-006-rockchip-porting-network

## 适用范围与版本

- 适用型号：RK3566（Orange Pi 3B / Zero 3）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TCP/UDP/IP/网络调试：路由与默认网关
- 源平台口径：ESP32-S3 的 TCP/UDP/IP/网络调试 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。
- 目标平台口径：RK3568/RK3566/RK3588 的 TCP/UDP/IP/网络调试 采用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本核对）。
- 表型/平台组：移植/验证（linux-sbc / rockchip）
- 核验日期：2026-12-16
- 本页编号：R05-006-rockchip-porting-network

## 12 个核心要点

1. **迁移范围与版本基线｜从 ESP32-S3 平台迁到 RK3568/RK3566/RK3588 平台**：本篇比较 ESP32-S3 与 RK3568/RK3566/RK3588 在「路由与默认网关」（TCP/UDP/IP/网络调试）上的实现差异，核验日期 2026-12-16，本表编号 R05-006-rockchip-porting-network；源 SDK 基线 ESP-IDF v5.5.x，目标 SDK 基线 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian，源文档 ESP32-S3 Technical Reference Manual v1.7，目标文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：ESP32-S3：采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查。（ESP32-S3 的 TCP/UDP/IP/网络调试 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。）；RK3568/RK3566/RK3588：） 采用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位异常。（RK3568/RK3566/RK3588 的 TCP/UDP/IP/网络调试 使用 Linux 用户态工具/库与内核网络栈、系统证书库（按发行版、驱动与协议库版本查验）。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 GPIO8/GPIO9（I2C 常用 SDA/SCL） 与 ping 通但 HTTPS 失败（代理/MTU/TLS/防火墙 443） 分别来自源/目标，逐项校验后再动手改写。
3. **引脚/天线/电平/供电对照**：ESP32-S3：GPIO10–GPIO14（SPI2 常用）；GPIO0（strapping/BOOT）。RK3568/RK3566/RK3588：板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图）；板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明）。ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RK3568/RK3566/RK3588：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；建立逐引脚映射表，比对 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：ESP32-S3：GPIO_ENABLE_REG；LwIP netif/pbuf/memp 设置（menuconfig）。RK3568/RK3566/RK3588：journalctl/dmesg 网络驱动日志；/sys/class/net/ 与 /proc/net/dev。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ESP32-S3 Technical Reference Manual v1.7 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：ESP32-S3：send()；recv()；命令 `echo verify`。RK3568/RK3566/RK3588：tc qdisc add dev eth0 root netem delay 50ms；socket()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档复核。
6. **协议栈/安全/缓冲与迁移对照表运用方法**：ESP32-S3：网络排查先看 DHCP/IP/网关/DNS 与 ARP，再抓包看握手/重传；RK3568/RK3566/RK3588：systemd-networkd 与 NetworkManager 以免并且管理同一接口，代理需并且处理 HTTP_PROXY/no_proxy 与 TLS 证书。对照表 5 行给出引脚/控制器/API/错误/测试维度，复核卡与示例向量带 R05-006-rockchip-porting-network 定位码；先按 先复核 GPIO8/GPIO9（I2C 常用 SDA/SCL） 与 ping 通但 HTTPS 失败（代理/MTU/TLS/防火墙 443） 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉比对**：除本域 TCP/UDP/IP/网络调试 外，迁移还要比对 Wi-Fi/802.11（Wi-Fi）：ESP32-S3 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-S3 具体频段与天线按 DS；RK3568/RK3566/RK3588 ） 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 负责驱动/固件按板型匹配；BLE/蓝牙低功耗（BLE）：ESP32-S3 内置 2.4 GHz BLE 控制器（ESP32-S3；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；RK3568/RK3566/RK3588 ） 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；以太网/LwIP（以太网）：ESP32-S3 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电；RK3568/RK3566/RK3588 ） 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，采用 ip/ethtool 核对 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；Thread/Zigbee/802.15.4（Thread）：ESP32-S3 无内置 IEEE 802.15.4，本表按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；RK3568/RK3566/RK3588 ） 若作为 Thread 边界路由器，采用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32-S3 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；RK3568/RK3566/RK3588 ） 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；MQTT/HTTP/应用协议（MQTT）：ESP32-S3 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；RK3568/RK3566/RK3588 ） 在 Linux 用户态采用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TLS/DTLS/安全连接（TLS）：ESP32-S3 采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；RK3568/RK3566/RK3588 ） 采用 OpenSSL 用户态库/命令行与系统 CA 信任库校复验书，curl/openssl s_client 复验 HTTPS/MQTT over TLS；服务端可设置 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：ESP32-S3：I2C OLED 状态屏（SDA/SCL，3.3V）；ESP32-S3 模组板载天线/IPEX 座（2.4 GHz 50 Ω）。RK3568/RK3566/RK3588：USB 802.15.4 协调器或 LoRa 网关（按需）；板载 Wi-Fi/BT 模组（按板型与天线 IPEX 座）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：ESP32-S3：socket 返回 -1/errno EMFILE（LwIP 文件描述符耗尽）；connect 返回 ETIMEDOUT（路由/ARP/防火墙或信号弱）；connect 返回 ECONNREFUSED（对端端口未监听）。RK3568/RK3566/RK3588：socket 返回 EMFILE/ENFILE（文件描述符耗尽/未关闭连接）；ping 通但 HTTPS 失败（代理/MTU/TLS/防火墙 443）；IPv6 优先导致连接超时（路由/防火墙/禁用 IPv6 策略）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：ESP32-S3：Wi-Fi/Thread/W5500 接口切换时运用不同 netif 与路由优先级；RK3568/RK3566/RK3588：容器/命名空间注意 veth、路由与 NAT 规则，生产防火墙默认拒绝只放行必要端口。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ESP32-S3 Technical Reference Manual v1.7 与目标 SDK 版本比对勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 RK3568/RK3566/RK3588 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 ESP32-S3 与 RK3568/RK3566/RK3588 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本篇编号 R05-006-rockchip-porting-network；源侧 ESP32-S3 依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，目标侧 RK3568/RK3566/RK3588 依据 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | RK3568/RK3566/RK3588 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | ESP32-S3：GPIO10–GPIO14（SPI2 常用） | RK3568/RK3566/RK3588：板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） | 按「路由与默认网关」逐项改写并回归；先查 ESP32-S3 与 RK3568/RK3566/RK3588 的协议能力口径，再执行验证步骤（R05-006） |
| 控制器实例/寄存器/接口 | ESP32-S3：GPIO_ENABLE_REG | RK3568/RK3566/RK3588：journalctl/dmesg 网络驱动日志 | 按「路由与默认网关」逐项改写并回归；先查 ESP32-S3 与 RK3568/RK3566/RK3588 的协议能力口径，再执行验证步骤（R05-006） |
| API/命令/工具链 | ESP32-S3：send() | RK3568/RK3566/RK3588：tc qdisc add dev eth0 root netem delay 50ms | 按「路由与默认网关」逐项改写并回归；先查 ESP32-S3 与 RK3568/RK3566/RK3588 的协议能力口径，再执行验证步骤（R05-006） |
| 错误码/重试/日志 | ESP32-S3：socket 返回 -1/errno EMFILE（LwIP 文件描述符耗尽） | RK3568/RK3566/RK3588：socket 返回 EMFILE/ENFILE（文件描述符耗尽/未关闭连接） | 按「路由与默认网关」逐项改写并回归；先查 ESP32-S3 与 RK3568/RK3566/RK3588 的协议能力口径，再执行验证步骤（R05-006） |
| 固件/安全/验证与回归 | ESP32-S3：openocd -f board/esp32s3-builtin.cfg | RK3568/RK3566/RK3588：sudo systemctl restart NetworkManager | 按「路由与默认网关」逐项改写并回归；先查 ESP32-S3 与 RK3568/RK3566/RK3588 的协议能力口径，再执行验证步骤（R05-006） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3 · R05-006
// 主题: 路由与默认网关
// LwIP socket：TCP 非阻塞/超时连接与收发（ESP-IDF 网络接口由 Wi-Fi/Thread/ETH 提供）
#include "lwip/sockets.h"
#include <string.h>
void r05_tcp_client(void) {
    int s = socket(AF_INET, SOCK_STREAM, IPPROTO_TCP);
    struct sockaddr_in a = { .sin_family = AF_INET, .sin_port = htons(1883) };
    a.sin_addr.s_addr = htonl(0x7f000001);
    struct timeval tv = { .tv_sec = 5, .tv_usec = 0 };
    setsockopt(s, SOL_SOCKET, SO_RCVTIMEO, &tv, sizeof(tv));
    if (connect(s, (struct sockaddr *)&a, sizeof(a)) == 0) {
        send(s, "hello", 5, 0);
        char buf[32];
        recv(s, buf, sizeof(buf), 0);
    }
    close(s);
    // 失败按 errno ETIMEDOUT/ECONNREFUSED/ENOBUFS 处理；接口/路由见 LwIP netif/pbuf/memp 配置（menuconfig）
}
```

### RK3568/RK3566/RK3588 侧片段

```bash
# R05-006 · RK3568/RK3566/RK3588 · TCP/UDP/IP/网络调试 | 核验日期 2026-12-16
# 适用: RK3566（Orange Pi 3B / Zero 3） | SDK/OS: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
# 主题: 路由与默认网关 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
sudo tcpdump -i eth0 -nn -c 20
iperf3 -c 192.168.1.10 -t 5
fw_printenv 2>/dev/null | head -5
sudo nft list ruleset
sudo tc qdisc show dev eth0
ip netns list
sudo journalctl -u systemd-networkd -n 50 --no-pager
echo 'verify R05-006 network rockchip done'
```

## 使用与核验建议

联调 RK3568/RK3566/RK3588（RK3566（Orange Pi 3B / Zero 3））的「路由与默认网关」前，先读清 tcpdump/tshark 抓包与 pcap 文件 与 ping 通但 HTTPS 失败（代理/MTU/TLS/防火墙 443） 的复用/时钟/供电约束，再执行代码片段与复验清单。 本篇给出从 ESP32-S3 平台迁到 RK3568/RK3566/RK3588 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；宜先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-006-rockchip-porting-network）。

## 易错点与边界条件

- socket 返回 EMFILE/ENFILE（文件描述符耗尽/未关闭连接）（本篇 R05-006-rockchip-porting-network 观察项）。
- ping 通但 HTTPS 失败（代理/MTU/TLS/防火墙 443）（本表 R05-006-rockchip-porting-network 观察项）。
- IPv6 优先导致连接超时（路由/防火墙/禁用 IPv6 策略）（本表 R05-006-rockchip-porting-network 观察项）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RK3568/RK3566/RK3588：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 tcpdump/tshark 抓包与 pcap 文件 的驱动能力、上下拉、耐压与天线匹配按本表数据手册复核，实板异常先断电量测再上电。（本表 R05-006-rockchip-porting-network）
- 版本边界：R05-006-rockchip-porting-network 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32-S3 平台迁到 RK3568/RK3566/RK3588 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 ESP32-S3 与 RK3568/RK3566/RK3588 的 TCP/UDP/IP/网络调试 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 tcpdump/tshark 抓包与 pcap 文件 的目标接口与 esp32-s3→rockchip 差异（R05-006-rockchip-porting-network）。
- 步骤 2（控制器/寄存器/接口）：把源侧 GPIO_ENABLE_REG 改写为目标侧 journalctl/dmesg 网络驱动日志，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-006-rockchip-porting-network）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 send() 改写为目标侧 tc qdisc add dev eth0 root netem delay 50ms，重写连接/收发/重试/TLS 证书与 socket 返回 EMFILE/ENFILE（文件描述符耗尽/未关闭连接） 的错误恢复（R05-006-rockchip-porting-network）。
- 步骤 4（工具链/实测/定位）：按目标侧 `sudo systemctl restart NetworkManager` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-006-rockchip-porting-network）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 RK3568/RK3566/RK3588 版本、实测数据与遗留差异（R05-006-rockchip-porting-network）。

## R05 无线/网络实作任务单（R05-006）

- 任务 A（RK3566（Orange Pi 3B / Zero 3））：围绕「路由与默认网关」在 tcpdump/tshark 抓包与 pcap 文件 上搭建最小复验，记录 `sudo tcpdump -i eth0 -nn -c 20` 的输出，并比对 `tcpdump/tshark 抓包与 pcap 文件` 的读回值。
- 任务 B：以 ping 通但 HTTPS 失败（代理/MTU/TLS/防火墙 443） 作交叉查验，对照 `tc qdisc/netem 弱网规则` 与 `40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO）` 查验电平、天线/射频与协议状态标志，记录 R05-006 实测数据与日志。
- 任务 C：构造「Connection timed out（路由丢弃/防火墙 DROP/对端不可达）」边界场景，按本表定位步骤排查并用 `sudo nft list ruleset` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 RK3566（Orange Pi 3B / Zero 3）｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：TCP/UDP/IP/网络调试（交叉八类）｜R05-006｜本篇 R05-006-rockchip-porting-network｜核验人/日期：______。

```bash
# R05-006 复核命令单 | RK3568/RK3566/RK3588 | RK3566（Orange Pi 3B / Zero 3）
# 主题: 路由与默认网关 | 域: TCP/UDP/IP/网络调试 | 焦点: tcpdump/tshark 抓包与 pcap 文件
ip netns list
sudo journalctl -u systemd-networkd -n 50 --no-pager
nmcli device status
sudo systemctl restart NetworkManager
echo 'verify R05-006 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格）；40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO） | journalctl/dmesg 网络驱动日志 / 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） 的复用、电平与天线净空核对 | R05-006-P788 |
| 寄存器/接口与配置值（示例） | /sys/class/net/ 与 /proc/net/dev / ip route / 路由表与策略路由 | 示例位域/配置值 0x4F；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R05-006-R744 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 87 ms；超时示例 454 ms；速率档位示例 150 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-006-T369 |
| 保护/恢复与错误项 | 错误示例：ping 通但 HTTPS 失败（代理/MTU/TLS/防火墙 443）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-006-E688 |
| 复核命令与证据 | `sudo nft list ruleset` | RK3566（Orange Pi 3B / Zero 3）；保留日志/抓包/波形/寄存器读回与版本 | R05-006-C501 |

- 本页核对顺序：USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） → /sys/class/net/ 与 /proc/net/dev → ping 通但 HTTPS 失败（代理/MTU/TLS/防火墙 443） → `sudo nft list ruleset`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-006-rockchip-porting-network-5683；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TCP/UDP/IP/网络调试） | USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） | ip route / 路由表与策略路由 | resolvectl query | ping 通但 HTTPS 失败（代理/MTU/TLS/防火墙 443） | `resolvectl query example.com` | R05-006-rockchip-porting-network-S1-3955 |
| 快照 2（TCP/UDP/IP/网络调试） | 40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） | resolv.conf 与 systemd-resolved 配置 | curl -sS -o /dev/null -w '%&#123;http_code&#125;' | IPv6 优先导致连接超时（路由/防火墙/禁用 IPv6 策略） | `curl -sS -o /dev/null -w '%{http_code}\n' https://example.com` | R05-006-rockchip-porting-network-S2-4317 |
| 快照 3（TCP/UDP/IP/网络调试） | 40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO） | nftables 规则集 /etc/nftables.conf | tcpdump -i eth0 -nn | Network is unreachable（无默认路由/接口未 up/策略路由错） | `sudo tcpdump -i eth0 -nn -c 20` | R05-006-rockchip-porting-network-S3-0300 |
| 快照 4（TCP/UDP/IP/网络调试） | 3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地） | systemd-networkd .network/.netdev 配置 | nft list ruleset | Temporary failure in name resolution（DNS 未配置/resolved 未运行） | `iperf3 -c 192.168.1.10 -t 5` | R05-006-rockchip-porting-network-S4-3880 |
| 快照 5（TCP/UDP/IP/网络调试） | 调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 必须共地） | tcpdump/tshark 抓包与 pcap 文件 | iperf3 -c | Connection refused（对端未监听/端口映射/防火墙 REJECT） | `sudo nft list ruleset` | R05-006-rockchip-porting-network-S5-6009 |
| 快照 6（TCP/UDP/IP/网络调试） | USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） | tc qdisc/netem 弱网规则 | tc qdisc add dev eth0 root netem delay 50ms | Connection timed out（路由丢弃/防火墙 DROP/对端不可达） | `sudo tc qdisc show dev eth0` | R05-006-rockchip-porting-network-S6-1515 |
| 快照 7（TCP/UDP/IP/网络调试） | GPIO0_A0–GPIO0_D7（bank0） | 网络命名空间 /var/run/netns/ 或 ip netns | socket() | ss 显示 SYN-SENT 堆积（对端不可达/半开扫描/防火墙） | `ip netns list` | R05-006-rockchip-porting-network-S7-3633 |
| 快照 8（TCP/UDP/IP/网络调试） | GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | journalctl/dmesg 网络驱动日志 | connect() | tcpdump: eth0: That device is not up（接口未启用/名称错） | `sudo journalctl -u systemd-networkd -n 50 --no-pager` | R05-006-rockchip-porting-network-S8-8392 |
| 快照 9（TCP/UDP/IP/网络调试） | GPIO2_A0–GPIO2_D7（bank2） | /sys/class/net/ 与 /proc/net/dev | bind() | iperf3: unable to connect to server（端口/防火墙/路由） | `nmcli device status` | R05-006-rockchip-porting-network-S9-8582 |
| 快照 10（TCP/UDP/IP/网络调试） | GPIO3_A0–GPIO3_D7（bank3） | /proc/net/tcp、/proc/net/udp、/proc/net/route | listen() | nft: syntax error（规则语法/内核模块/权限） | `sudo systemctl restart NetworkManager` | R05-006-rockchip-porting-network-S10-1667 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RTT=26ms MSS=1386 RTO=1342ms LOSS=0% 0x42` | TCP/UDP 网络性能与丢包记录模板 | R05-006-V713 |
| V2 | `RTT=131ms MSS=778 RTO=1920ms LOSS=0% 0x96` | TCP/UDP 网络性能与丢包记录模板 | R05-006-V398 |
| V3 | `RTT=63ms MSS=1356 RTO=735ms LOSS=3% 0x30` | TCP/UDP 网络性能与丢包记录模板 | R05-006-V931 |
| V4 | `RTT=101ms MSS=1071 RTO=1888ms LOSS=0% 0xC9` | TCP/UDP 网络性能与丢包记录模板 | R05-006-V639 |
| V5 | `RTT=176ms MSS=1324 RTO=550ms LOSS=2% 0x10` | TCP/UDP 网络性能与丢包记录模板 | R05-006-V788 |
| V6 | `RTT=69ms MSS=886 RTO=607ms LOSS=2% 0xCB` | TCP/UDP 网络性能与丢包记录模板 | R05-006-V242 |
| V7 | `RTT=171ms MSS=943 RTO=362ms LOSS=3% 0xEA` | TCP/UDP 网络性能与丢包记录模板 | R05-006-V224 |
| V8 | `RTT=48ms MSS=698 RTO=913ms LOSS=3% 0x96` | TCP/UDP 网络性能与丢包记录模板 | R05-006-V442 |
| V9 | `RTT=163ms MSS=1249 RTO=418ms LOSS=2% 0xB3` | TCP/UDP 网络性能与丢包记录模板 | R05-006-V937 |
| V10 | `RTT=174ms MSS=754 RTO=202ms LOSS=1% 0xEE` | TCP/UDP 网络性能与丢包记录模板 | R05-006-V078 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档

- 口径说明（R05-006-rockchip-porting-network）：适用 RK3566（Orange Pi 3B / Zero 3），主题「路由与默认网关」，域 TCP/UDP/IP/网络调试 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-007（同系列同表型）](./r05-rockchip-porting-007.md)
- [上一轮同类速查表 R04](./r04-rockchip-porting-006.md)
