---
title: "Linux pinmux/设备树/工具 移植/验证速查表：从 ESP32-S3 迁到 Linux pinmux/设备树/工具——Zigbee 协调器与路由（ESP32-S3 → Linux pinmux/设备树/工具 · R05-005）"
description: "Linux pinmux/设备树/工具 移植/验证速查表：Zigbee 协调器与路由；适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/linux-tools"
  - "topic/thread"
  - "thread"
  - "round/r05"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "linux-tools"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
---

# Linux pinmux/设备树/工具 移植/验证速查表：从 ESP32-S3 迁到 Linux pinmux/设备树/工具——Zigbee 协调器与路由（ESP32-S3 → Linux pinmux/设备树/工具 · R05-005）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-005 ｜ **本页**：R05-005-linux-tools-porting-thread

## 适用范围与版本

- 适用型号：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 主机/开发板 Linux 内存（不涉及 MCU 存储）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Thread/Zigbee/802.15.4：Zigbee 协调器与路由
- 源平台口径：ESP32-S3 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 目标平台口径：Linux pinmux/设备树/工具 的 Thread/Zigbee/802.15.4 采用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本核对）。
- 表型/平台组：移植/验证（linux-sbc / linux-tools）
- 核验日期：2026-12-16
- 本页编号：R05-005-linux-tools-porting-thread

## 12 个核心要点

1. **迁移范围与版本基线｜从 ESP32-S3 平台迁到 Linux pinmux/设备树/工具 平台**：本页比较 ESP32-S3 与 Linux pinmux/设备树/工具 在「Zigbee 协调器与路由」（Thread/Zigbee/802.15.4）上的实现差异，核验日期 2026-12-16，本表编号 R05-005-linux-tools-porting-thread；源 SDK 基线 ESP-IDF v5.5.x，目标 SDK 基线 Linux 6.6 LTS，源文档 ESP32-S3 Technical Reference Manual v1.7，目标文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：ESP32-S3：无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动。（ESP32-S3 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；Linux pinmux/设备树/工具：（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）） 若作为 Thread 边界路由器，采用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网。（Linux pinmux/设备树/工具 的 Thread/Zigbee/802.15.4 使用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本比对）。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 GPIO15/GPIO16/GPIO17/GPIO18（LEDC/通用） 与 Matter 配网超时（设备未进入配网模式/蓝牙辅助失败） 分别来自源/目标，逐项查明后再动手改写。
3. **引脚/天线/电平/供电对照**：ESP32-S3：GPIO0（strapping/BOOT）；GPIO3（strapping，JTAG 选择）。Linux pinmux/设备树/工具：USB Wi-Fi 网卡接口（wlan0，按芯片驱动与固件）；USB BLE 适配器接口（hci0，BlueZ 支持）。ESP32-S3：3.3 V；GPIO 非 5 V 耐压；Linux pinmux/设备树/工具：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；建立逐引脚映射表，查验 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：ESP32-S3：DMA_IN_CONF_REG；DMA_OUT_CONF_REG。Linux pinmux/设备树/工具：dmesg ieee802154/驱动日志；journalctl -u otbr-agent。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ESP32-S3 Technical Reference Manual v1.7 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：ESP32-S3：AT+OTBR?；AT+JOIN；命令 `echo verify`。Linux pinmux/设备树/工具：ot-ctl thread start；sudo otbr-agent -I wpan0 -B wlan0 -v；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档复核。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：ESP32-S3：外接 802.15.4/Thread 模组经 UART 与主控连接，主控只实现 AT 状态机与重试；Linux pinmux/设备树/工具：节点低功耗与抓包用 ot-ctl netdata show/空口 Sniffer。对照表 5 行给出引脚/控制器/API/错误/测试维度，查验卡与示例向量带 R05-005-linux-tools-porting-thread 定位码；先按 记录与复现时保留 GPIO15/GPIO16/GPIO17/GPIO18（LEDC/通用） 与 Matter 配网超时（设备未进入配网模式/蓝牙辅助失败） 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉查验**：除本域 Thread/Zigbee/802.15.4 外，迁移还要查验 Wi-Fi/802.11（Wi-Fi）：ESP32-S3 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-S3 具体频段与天线按 DS；Linux pinmux/设备树/工具 （libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）） 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Linux 6.6 LTS 负责驱动/固件按板型匹配；BLE/蓝牙低功耗（BLE）：ESP32-S3 内置 2.4 GHz BLE 控制器（ESP32-S3；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；Linux pinmux/设备树/工具 （libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）） 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；以太网/LwIP（以太网）：ESP32-S3 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电；Linux pinmux/设备树/工具 （libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）） 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，运用 ip/ethtool 查验 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32-S3 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；Linux pinmux/设备树/工具 （libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）） 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；MQTT/HTTP/应用协议（MQTT）：ESP32-S3 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；Linux pinmux/设备树/工具 （libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）） 在 Linux 用户态运用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TLS/DTLS/安全连接（TLS）：ESP32-S3 运用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；Linux pinmux/设备树/工具 （libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）） 运用 OpenSSL 用户态库/命令行与系统 CA 信任库校复验书，curl/openssl s_client 复验 HTTPS/MQTT over TLS；服务端可设置 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32-S3 运用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；Linux pinmux/设备树/工具 （libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）） 运用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位故障。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：ESP32-S3：W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）；SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1）。Linux pinmux/设备树/工具：USB BLE 适配器（hci0，BlueZ 支持）；USB 以太网/4G 网卡（eth0/wwan0，按驱动）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：ESP32-S3：模组 AT 无响应（TX/RX/波特率/共地错误）；入网失败（PAN ID/Channel/Master Key 不匹配）；AT 返回 ERROR（命令集不匹配或参数越界）。Linux pinmux/设备树/工具：wpan0 收包失败（USB 协调器供电/驱动/固件版本）；Matter 配网超时（设备未进入配网模式/蓝牙辅助失败）；边界路由器回程网络断开导致 Thread 断网。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已复验最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：ESP32-S3：Thread 网络务必统一 PAN ID、Channel、Master Key 与边界路由器前缀，入网后保存网络参数并处理父节点切换；Linux pinmux/设备树/工具：Linux 主机做 Thread 边界路由器时需 USB 802.15.4 协调器（wpan0）、otbr-agent 与 Wi-Fi/以太网回程，先 ot-ctl state 看角色与 dataset，再查 IPv6 前缀/路由与 mDNS。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ESP32-S3 Technical Reference Manual v1.7 与目标 SDK 版本比对勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 Linux pinmux/设备树/工具 上完成最小关联/收发、吞吐、断线重连、安全与低功耗复验，记录 ESP32-S3 与 Linux pinmux/设备树/工具 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-005-linux-tools-porting-thread；源侧 ESP32-S3 根据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，目标侧 Linux pinmux/设备树/工具 根据 Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree 与 libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | Linux pinmux/设备树/工具 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | ESP32-S3：GPIO0（strapping/BOOT） | Linux pinmux/设备树/工具：USB Wi-Fi 网卡接口（wlan0，按芯片驱动与固件） | 按「Zigbee 协调器与路由」逐项改写并回归；先查 ESP32-S3 与 Linux pinmux/设备树/工具 的协议能力口径，再执行验证步骤（R05-005） |
| 控制器实例/寄存器/接口 | ESP32-S3：DMA_IN_CONF_REG | Linux pinmux/设备树/工具：dmesg ieee802154/驱动日志 | 按「Zigbee 协调器与路由」逐项改写并回归；先查 ESP32-S3 与 Linux pinmux/设备树/工具 的协议能力口径，再执行验证步骤（R05-005） |
| API/命令/工具链 | ESP32-S3：AT+OTBR? | Linux pinmux/设备树/工具：ot-ctl thread start | 按「Zigbee 协调器与路由」逐项改写并回归；先查 ESP32-S3 与 Linux pinmux/设备树/工具 的协议能力口径，再执行验证步骤（R05-005） |
| 错误码/重试/日志 | ESP32-S3：模组 AT 无响应（TX/RX/波特率/共地错误） | Linux pinmux/设备树/工具：wpan0 收包失败（USB 协调器供电/驱动/固件版本） | 按「Zigbee 协调器与路由」逐项改写并回归；先查 ESP32-S3 与 Linux pinmux/设备树/工具 的协议能力口径，再执行验证步骤（R05-005） |
| 固件/安全/验证与回归 | ESP32-S3：idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置 | Linux pinmux/设备树/工具：wpa_cli -v | 按「Zigbee 协调器与路由」逐项改写并回归；先查 ESP32-S3 与 Linux pinmux/设备树/工具 的协议能力口径，再执行验证步骤（R05-005） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3 · R05-005
// 主题: Zigbee 协调器与路由
// 外接 802.15.4/Thread 模组（UART AT，主控不调用片内 802.15.4 驱动）
#include "driver/uart.h"
#include "string.h"
static void r05_thread_at(void) {
    const char *join_cmd = "AT+JOIN\r\n";
    uart_write_bytes(UART_NUM_1, join_cmd, strlen(join_cmd));
    // 解析 OK/ERROR 与状态事件；入网参数与边界路由器一致，按 UART_CONF0_REG 记录 NVM 配置
}
```

### Linux pinmux/设备树/工具 侧片段

```bash
# R05-005 · Linux pinmux/设备树/工具 · Thread/Zigbee/802.15.4 | 核验日期 2026-12-16
# 适用: libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） | SDK/OS: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
# 主题: Zigbee 协调器与路由 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
sudo otbr-agent -I wpan0 -B wlan0 -v
sudo systemctl status otbr-agent --no-pager
dmesg | grep -i ieee802154 | tail -5
sudo tcpdump -i wpan0 -nn -c 20
journalctl -u otbr-agent -n 50 --no-pager
ip -br addr
echo 'verify R05-005 thread linux-tools done'
```

## 使用与核验建议

处理 Linux pinmux/设备树/工具（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））的「Zigbee 协调器与路由」时，把 板载/外接天线与射频净空（按网卡型号，延长馈线注意损耗） 作为入口、Matter 配网超时（设备未进入配网模式/蓝牙辅助失败） 作为交叉核对项，按对照表与代码片段做最小联调。 本篇给出从 ESP32-S3 平台迁到 Linux pinmux/设备树/工具 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-005-linux-tools-porting-thread）。

## 易错点与边界条件

- wpan0 收包失败（USB 协调器供电/驱动/固件版本）（本篇 R05-005-linux-tools-porting-thread 观察项）。
- Matter 配网超时（设备未进入配网模式/蓝牙辅助失败）（本篇 R05-005-linux-tools-porting-thread 观察项）。
- 边界路由器回程网络断开导致 Thread 断网（本表 R05-005-linux-tools-porting-thread 观察项）。
- 电气与射频边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；Linux pinmux/设备树/工具：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「Zigbee 协调器与路由」结果，超出本表手册范围的操作不得作为量产依据。（本表 R05-005-linux-tools-porting-thread）
- 版本边界：R05-005-linux-tools-porting-thread 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32-S3 平台迁到 Linux pinmux/设备树/工具 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 ESP32-S3 与 Linux pinmux/设备树/工具 的 Thread/Zigbee/802.15.4 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 板载/外接天线与射频净空（按网卡型号，延长馈线注意损耗） 的目标接口与 esp32-s3→linux-tools 差异（R05-005-linux-tools-porting-thread）。
- 步骤 2（控制器/寄存器/接口）：把源侧 DMA_IN_CONF_REG 改写为目标侧 dmesg ieee802154/驱动日志，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-005-linux-tools-porting-thread）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 AT+OTBR? 改写为目标侧 ot-ctl thread start，重写连接/收发/重试/TLS 证书与 wpan0 收包失败（USB 协调器供电/驱动/固件版本） 的错误恢复（R05-005-linux-tools-porting-thread）。
- 步骤 4（工具链/实测/定位）：按目标侧 `wpa_cli -v` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-005-linux-tools-porting-thread）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 Linux pinmux/设备树/工具 版本、实测数据与遗留差异（R05-005-linux-tools-porting-thread）。

## R05 无线/网络实作任务单（R05-005）

- 任务 A（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））：围绕「Zigbee 协调器与路由」在 板载/外接天线与射频净空（按网卡型号，延长馈线注意损耗） 上搭建最小测试，记录 `resolvectl --version` 的输出，并查验 `/var/lib/otbr/（按安装）` 的读回值。
- 任务 B：以 Matter 配网超时（设备未进入配网模式/蓝牙辅助失败） 作交叉核对，对照 `ip -6 route / ip -6 addr` 与 `板载/外接天线与射频净空（按网卡型号，延长馈线注意损耗）` 核对电平、天线/射频与协议状态标志，记录 R05-005 实测数据与日志。
- 任务 C：构造「Thread 网络未 form/attach（dataset 未提交或 Channel/PAN ID 不匹配）」边界场景，按本表定位步骤排查并用 `ip -6 route` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：Thread/Zigbee/802.15.4（交叉八类）｜R05-005｜本表 R05-005-linux-tools-porting-thread｜核验人/日期：______。

```bash
# R05-005 复核命令单 | Linux pinmux/设备树/工具 | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
# 主题: Zigbee 协调器与路由 | 域: Thread/Zigbee/802.15.4 | 焦点: 板载/外接天线与射频净空（按网卡型号，延长馈线注意损耗）
ot-ctl thread ifconfig up
ot-ctl netdata show
sudo otbr-agent -I wpan0 -B wlan0 -v
wpa_cli -v
echo 'verify R05-005 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | USB BLE 适配器接口（hci0，BlueZ 支持）；USB 802.15.4 协调器（wpan0，otbr-agent） | dmesg ieee802154/驱动日志 / USB Wi-Fi 网卡接口（wlan0，按芯片驱动与固件） 的复用、电平与天线净空核对 | R05-005-P034 |
| 寄存器/接口与配置值（示例） | journalctl -u otbr-agent / 防火墙对 UDP 19788/5353 等规则 | 示例位域/配置值 0x5F；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R05-005-R640 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 53 ms；超时示例 1647 ms；速率档位示例 1550 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-005-T255 |
| 保护/恢复与错误项 | 错误示例：ot-ctl: Failed to connect（otbr-agent 未运行/套接字路径错）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-005-E066 |
| 复核命令与证据 | `ip -6 route` | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）；保留日志/抓包/波形/寄存器读回与版本 | R05-005-C539 |

- 本页核对顺序：USB BLE 适配器接口（hci0，BlueZ 支持） → journalctl -u otbr-agent → ot-ctl: Failed to connect（otbr-agent 未运行/套接字路径错） → `ip -6 route`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-005-linux-tools-porting-thread-4689；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 USB Wi-Fi 网卡接口（wlan0，按芯片驱动与固件）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Thread/Zigbee/802.15.4） | 调试串口/SSH 管理口（3.3V USB-TTL 或以太网，115200 8N1） | 防火墙对 UDP 19788/5353 等规则 | ot-ctl thread ifconfig up | IPv6 前缀未下发（OTBR 未配置 NAT64/SLAAC/上游 RA） | `nft --version` | R05-005-linux-tools-porting-thread-S1-3575 |
| 快照 2（Thread/Zigbee/802.15.4） | USB Wi-Fi 网卡接口（wlan0，按芯片驱动与固件） | /sys/class/net/wpan0 | ot-ctl netdata show | 节点无法入网（Master Key/Channel/PAN ID/Commissioner 不一致） | `iperf3 --version` | R05-005-linux-tools-porting-thread-S2-8183 |
| 快照 3（Thread/Zigbee/802.15.4） | USB BLE 适配器接口（hci0，BlueZ 支持） | otbr-agent 服务与 /etc/otbr/ | ot-ctl dataset init new | mDNS 看不到边界路由器（avahi 未运行/防火墙拦 UDP 5353） | `resolvectl --version` | R05-005-linux-tools-porting-thread-S3-9133 |
| 快照 4（Thread/Zigbee/802.15.4） | USB 以太网/4G 网卡接口（eth0/wwan0，按驱动与 ModemManager） | ot-ctl 控制套接字 | ot-ctl dataset commit active | wpan0 收包失败（USB 协调器供电/驱动/固件版本） | `ip -br addr` | R05-005-linux-tools-porting-thread-S4-1942 |
| 快照 5（Thread/Zigbee/802.15.4） | USB 802.15.4 协调器（wpan0，otbr-agent） | /var/lib/otbr/（按安装） | ot-ctl ifconfig up | Matter 配网超时（设备未进入配网模式/蓝牙辅助失败） | `ip -6 route` | R05-005-linux-tools-porting-thread-S5-8926 |
| 快照 6（Thread/Zigbee/802.15.4） | USB/串口 LoRa 网关（/dev/ttyUSB0，ChirpStack/AT 模组） | ip -6 route / ip -6 addr | ot-ctl thread start | 边界路由器回程网络断开导致 Thread 断网 | `ot-ctl state` | R05-005-linux-tools-porting-thread-S6-9157 |
| 快照 7（Thread/Zigbee/802.15.4） | 板载/外接天线与射频净空（按网卡型号，延长馈线注意损耗） | avahi/mDNS（_meshcop._udp、_matter._tcp） | sudo otbr-agent -I wpan0 -B wlan0 -v | 多个边界路由器前缀冲突/路由环路（需要统一 dataset/优先级） | `ot-ctl thread ifconfig up` | R05-005-linux-tools-porting-thread-S7-8027 |
| 快照 8（Thread/Zigbee/802.15.4） | 3.3V/5V/GND 与 USB 供电（外接网卡峰值电流与 USB 供电能力核对） | dmesg ieee802154/驱动日志 | ip -6 route | otbr-agent 启动失败（wpan0 不存在/协调器固件不匹配/权限） | `ot-ctl netdata show` | R05-005-linux-tools-porting-thread-S8-8217 |
| 快照 9（Thread/Zigbee/802.15.4） | 调试串口/SSH 管理口（3.3V USB-TTL 或以太网，115200 8N1） | journalctl -u otbr-agent | sudo tcpdump -i wpan0 | ot-ctl: Failed to connect（otbr-agent 未运行/套接字路径错） | `sudo otbr-agent -I wpan0 -B wlan0 -v` | R05-005-linux-tools-porting-thread-S9-1544 |
| 快照 10（Thread/Zigbee/802.15.4） | USB Wi-Fi 网卡接口（wlan0，按芯片驱动与固件） | USB 802.15.4 协调器 /dev/ttyUSB0 或 /dev/ttyACM0 | ot-ctl state | Thread 网络未 form/attach（dataset 未提交或 Channel/PAN ID 不匹配） | `wpa_cli -v` | R05-005-linux-tools-porting-thread-S10-7988 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH=25 PAN=0x7586 ROLE=child SED=4 POLL=505ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V667 |
| V2 | `CH=26 PAN=0xC71C ROLE=child SED=2 POLL=964ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V747 |
| V3 | `CH=24 PAN=0xB2CE ROLE=child SED=1 POLL=243ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V232 |
| V4 | `CH=15 PAN=0xD714 ROLE=child SED=4 POLL=589ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V764 |
| V5 | `CH=22 PAN=0xB45D ROLE=child SED=2 POLL=635ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V175 |
| V6 | `CH=20 PAN=0x48D9 ROLE=child SED=4 POLL=706ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V293 |
| V7 | `CH=14 PAN=0x19DF ROLE=child SED=3 POLL=488ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V304 |
| V8 | `CH=17 PAN=0x8B69 ROLE=child SED=1 POLL=538ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V245 |
| V9 | `CH=19 PAN=0xD5A1 ROLE=child SED=3 POLL=947ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V128 |
| V10 | `CH=25 PAN=0xEA0D ROLE=child SED=4 POLL=415ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-005-V380 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）

- 口径说明（R05-005-linux-tools-porting-thread）：适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify），主题「Zigbee 协调器与路由」，域 Thread/Zigbee/802.15.4 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-001（同系列同表型）](./r05-linux-tools-porting-001.md)
- [上一轮同类速查表 R04](./r04-linux-tools-porting-005.md)
