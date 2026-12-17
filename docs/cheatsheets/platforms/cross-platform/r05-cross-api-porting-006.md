---
title: "跨平台 API 对照｜STM32F1 ↔ 全志 H3/H6/A64/D1 移植/验证速查表：从 STM32F1 迁到 全志 H3/H6/A64/D1——Wi-Fi 漫游与 RSSI 门限（R05-006）"
description: "STM32F1 ↔ 全志 H3/H6/A64/D1 移植/验证速查表：Wi-Fi 漫游与 RSSI 门限；适用 STM32F1 ↔ 全志 H3/H6/A64/D1 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-api"
  - "topic/wifi"
  - "wifi"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-api"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ 全志 H3/H6/A64/D1 / STM32F1 ↔ 全志 H3/H6/A64/D1 / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
---

# 跨平台 API 对照｜STM32F1 ↔ 全志 H3/H6/A64/D1 移植/验证速查表：从 STM32F1 迁到 全志 H3/H6/A64/D1——Wi-Fi 漫游与 RSSI 门限（R05-006）

> **适用型号/版本**：STM32F1 ↔ 全志 H3/H6/A64/D1（代表：STM32F1 ↔ 全志 H3/H6/A64/D1）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-006 ｜ **本页**：R05-006-cross-api-porting-wifi

## 适用范围与版本

- 适用型号：STM32F1 ↔ 全志 H3/H6/A64/D1
- 芯片/内核：Cortex-M3 72 MHz / ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Wi-Fi/802.11：Wi-Fi 漫游与 RSSI 门限
- 能力口径A：STM32F1 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 能力口径B：全志 H3/H6/A64/D1 的 Wi-Fi/802.11 采用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本核对）。
- 表型/平台组：移植/验证（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本页编号：R05-006-cross-api-porting-wifi

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F1 平台迁到 全志 H3/H6/A64/D1 平台**：本页比较 STM32F1 与 全志 H3/H6/A64/D1 在「Wi-Fi 漫游与 RSSI 门限」（Wi-Fi/802.11）上的实现差异，核验日期 2026-12-16，本篇编号 R05-006-cross-api-porting-wifi；源 SDK 基线 STM32CubeF1 v1.8.x，目标 SDK 基线 Linux 6.1/6.6 mainline（pinctrl-sunxi，源文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual，目标文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：STM32F1：经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF1 v1.8.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频。（STM32F1 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；全志 H3/H6/A64/D1：通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Linux 6.1/6.6 mainline（pinctrl-sunxi 负责驱动/固件按板型匹配。（全志 H3/H6/A64/D1 的 Wi-Fi/802.11 使用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本比对）。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 USART_RDR/USART_TDR 与 iw dev 分别来自源/目标，逐项查明后再动手改写。
3. **引脚/天线/电平/供电对照**：STM32F1：HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装）；NRST/BOOT0（复位与启动模式，外设不得强拉）。全志 H3/H6/A64/D1：40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用）；40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO）。STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；全志 H3/H6/A64/D1：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；建立逐引脚映射表，查验 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：STM32F1：USART_CR2；USART_CR3。全志 H3/H6/A64/D1：/etc/NetworkManager/system-connections/；nl80211 控制接口（iw dev）。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ST RM0008 STM32F101/102/103/105/107 Reference Manual 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：STM32F1：AT+CWJAP="ssid","password"；AT+CIFSR；命令 `echo verify`。全志 H3/H6/A64/D1：wpa_cli；iw dev；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档查验。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：STM32F1：USB 接口仅按具体系列型号支持（需外部晶振与 VBUS 检测）；全志 H3/H6/A64/D1：板载天线净空与金属屏蔽罩/散热片位置会影响 RSSI，吞吐测试用 iperf3 并并且看信号/重传。对照表 5 行给出引脚/控制器/API/错误/测试维度，查验卡与示例向量带 R05-006-cross-api-porting-wifi 定位码；先按 实板测试重点 USART_RDR/USART_TDR 与 iw dev 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉查验**：除本域 Wi-Fi/802.11 外，迁移还要查验 BLE/蓝牙低功耗（BLE）：STM32F1 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；全志 H3/H6/A64/D1 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；以太网/LwIP（以太网）：STM32F1 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeF1 v1.8.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；全志 H3/H6/A64/D1 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，运用 ip/ethtool 查验 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；Thread/Zigbee/802.15.4（Thread）：STM32F1 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；全志 H3/H6/A64/D1 若作为 Thread 边界路由器，运用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；LoRaWAN/Sub-GHz（LoRaWAN）：STM32F1 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；全志 H3/H6/A64/D1 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；MQTT/HTTP/应用协议（MQTT）：STM32F1 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本页以 AT 状态机为主线；全志 H3/H6/A64/D1 在 Linux 用户态运用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TLS/DTLS/安全连接（TLS）：STM32F1 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设置），主控负责时间同步、证书槽位设置与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；全志 H3/H6/A64/D1 运用 OpenSSL 用户态库/命令行与系统 CA 信任库校测试书，curl/openssl s_client 测试 HTTPS/MQTT over TLS；服务端可设置 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；TCP/UDP/IP/网络调试（TCP/UDP）：STM32F1 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连；全志 H3/H6/A64/D1 运用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位故障。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：STM32F1：ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）；BLE 透传模组（USART TX/RX + EN/INT）。全志 H3/H6/A64/D1：RJ45 百兆/千兆以太网口（按板型）；USB BLE 适配器（hci0，按需）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：STM32F1：模组射频发射时 3.3V 跌落导致 HardFault/复位；EXTI 中断未进（EXTI 设定/优先级或 SYSCFG 时钟未开）；5V TTL 直连 3.3V USART 损坏引脚（需电平转换）。全志 H3/H6/A64/D1：wlan0: CTRL-EVENT-DISCONNECTED reason=3（AP 踢线/信号弱）；rfkill: WLAN soft blocked（rfkill list 显示 blocked）；wpa_supplicant: Could not read interface wlan0 flags（接口未起/驱动未加载）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已复验最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：STM32F1：按具体型号支持 USB-OTG/FS 或主机侧网络管理；全志 H3/H6/A64/D1：USB 网卡注意供电与驱动固件，量产禁用开放热点与默认密码。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与目标 SDK 版本比对勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 全志 H3/H6/A64/D1 上完成最小关联/收发、吞吐、断线重连、安全与低功耗复验，记录 STM32F1 与 全志 H3/H6/A64/D1 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本篇编号 R05-006-cross-api-porting-wifi；源侧 STM32F1 根据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 全志 H3/H6/A64/D1 根据 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验） 与 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 对照维度 | STM32F1 做法/事实 | 全志 H3/H6/A64/D1 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | STM32F1：HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） | 全志 H3/H6/A64/D1：40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） | 按「Wi-Fi 漫游与 RSSI 门限」逐项改写并回归；先查 STM32F1 与 全志 H3/H6/A64/D1 的协议能力口径，再执行验证步骤（R05-006） |
| 控制器实例/寄存器/接口 | STM32F1：USART_CR2 | 全志 H3/H6/A64/D1：/etc/NetworkManager/system-connections/ | 按「Wi-Fi 漫游与 RSSI 门限」逐项改写并回归；先查 STM32F1 与 全志 H3/H6/A64/D1 的协议能力口径，再执行验证步骤（R05-006） |
| API/命令/工具链 | STM32F1：AT+CWJAP="ssid","password" | 全志 H3/H6/A64/D1：wpa_cli | 按「Wi-Fi 漫游与 RSSI 门限」逐项改写并回归；先查 STM32F1 与 全志 H3/H6/A64/D1 的协议能力口径，再执行验证步骤（R05-006） |
| 错误码/重试/日志 | STM32F1：模组射频发射时 3.3V 跌落导致 HardFault/复位 | 全志 H3/H6/A64/D1：wlan0: CTRL-EVENT-DISCONNECTED reason=3（AP 踢线/信号弱） | 按「Wi-Fi 漫游与 RSSI 门限」逐项改写并回归；先查 STM32F1 与 全志 H3/H6/A64/D1 的协议能力口径，再执行验证步骤（R05-006） |
| 固件/安全/验证与回归 | STM32F1：STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst | 全志 H3/H6/A64/D1：sudo systemctl restart wpa_supplicant | 按「Wi-Fi 漫游与 RSSI 门限」逐项改写并回归；先查 STM32F1 与 全志 H3/H6/A64/D1 的协议能力口径，再执行验证步骤（R05-006） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube HAL · STM32F1 · STM32F1 · R05-006
 * 主题: Wi-Fi 漫游与 RSSI 门限 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） */
#include "stm32f1xx_hal.h"
static const uint8_t at_mode[] = "AT+CWMODE=1\r\n";
static const uint8_t at_join[] = "AT+CWJAP=\"r05-ssid\",\"r05-pass\"\r\n";
void r05_wifi_at(UART_HandleTypeDef *huart) {
    /* 外接 ESP-AT Wi-Fi 模组：USART TX/RX 交叉共地，5V TTL 需电平转换/分压 */
    HAL_UART_Transmit(huart, (uint8_t *)at_mode, sizeof(at_mode) - 1, 100);
    HAL_UART_Transmit(huart, (uint8_t *)at_join, sizeof(at_join) - 1, 100);
    /* RX 用 HAL_UART_Receive_DMA/IDLE + 环形缓冲解析 OK/ERROR/CWJAP；寄存器 USART_CR1 先配置 */
}
```

### 全志 H3/H6/A64/D1 侧片段

```bash
# R05-006 · 全志 H3/H6/A64/D1 · Wi-Fi/802.11 | 核验日期 2026-12-16
# 适用: 全志 H3/H6/A64/D1 | SDK/OS: Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
# 主题: Wi-Fi 漫游与 RSSI 门限 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
ip -br addr show wlan0
ping -I wlan0 -c 3 1.1.1.1
dmesg | grep -i sunxi | tail -5
sudo tcpdump -i wlan0 -nn -c 20
dmesg | grep -i firmware | tail -5
nmcli device wifi list
wpa_cli -i wlan0 status
echo 'verify R05-006 wifi allwinner done'
```

## 使用与核验建议

处理 STM32F1 ↔ 全志 H3/H6/A64/D1（STM32F1 ↔ 全志 H3/H6/A64/D1）的「Wi-Fi 漫游与 RSSI 门限」时，把 STM32F1：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） 作为入口、STM32F1：HAL_UART_AbortReceive_IT() 作为交叉核对项，按对照表与代码片段做最小联调。 本页给出从 STM32F1 平台迁到 全志 H3/H6/A64/D1 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；推荐先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-006-cross-api-porting-wifi）。

## 易错点与边界条件

- 全志 H3/H6/A64/D1：wlan0: CTRL-EVENT-DISCONNECTED reason=3（AP 踢线/信号弱）（本篇 R05-006-cross-api-porting-wifi 观察项）。
- 全志 H3/H6/A64/D1：rfkill: WLAN soft blocked（rfkill list 显示 blocked）（本表 R05-006-cross-api-porting-wifi 观察项）。
- 全志 H3/H6/A64/D1：wpa_supplicant: Could not read interface wlan0 flags（接口未起/驱动未加载）（本表 R05-006-cross-api-porting-wifi 观察项）。
- 电气边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；全志 H3/H6/A64/D1：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 STM32F1：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） 的驱动能力、上下拉、耐压与天线匹配按本篇数据手册比对，实板异常先断电量测再上电。（本篇 R05-006-cross-api-porting-wifi）
- 版本边界：R05-006-cross-api-porting-wifi 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 全志 H3/H6/A64/D1 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 STM32F1 与 全志 H3/H6/A64/D1 的 Wi-Fi/802.11 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 STM32F1：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） 的目标接口与 stm32-f1→allwinner 差异（R05-006-cross-api-porting-wifi）。
- 步骤 2（控制器/寄存器/接口）：把源侧 USART_CR2 改写为目标侧 /etc/NetworkManager/system-connections/，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-006-cross-api-porting-wifi）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 AT+CWJAP="ssid","password" 改写为目标侧 wpa_cli，重写连接/收发/重试/TLS 证书与 wlan0: CTRL-EVENT-DISCONNECTED reason=3（AP 踢线/信号弱） 的错误恢复（R05-006-cross-api-porting-wifi）。
- 步骤 4（工具链/实测/定位）：按目标侧 `sudo systemctl restart wpa_supplicant` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-006-cross-api-porting-wifi）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 全志 H3/H6/A64/D1 版本、实测数据与遗留差异（R05-006-cross-api-porting-wifi）。

## R05 无线/网络实作任务单（R05-006）

- 任务 A（STM32F1 ↔ 全志 H3/H6/A64/D1）：围绕「Wi-Fi 漫游与 RSSI 门限」在 STM32F1：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） 上搭建最小测试，记录 `cmake --build build --target firmware` 的输出，并查验 `全志 H3/H6/A64/D1：/etc/NetworkManager/system-connections/` 的读回值。
- 任务 B：以 STM32F1：HAL_UART_AbortReceive_IT() 作交叉查验，对照 `全志 H3/H6/A64/D1：nl80211 控制接口（iw dev）` 与 `STM32F1：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）` 查验电平、天线/射频与协议状态标志，记录 R05-006 实测数据与日志。
- 任务 C：构造「STM32F1：USART 溢出 ORE/FE/NE/PE 置位（未清标志或地线干扰）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32F1 ↔ 全志 H3/H6/A64/D1｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：Wi-Fi/802.11（交叉八类）｜R05-006｜本篇 R05-006-cross-api-porting-wifi｜核验人/日期：______。

```bash
# R05-006 复核命令单 | STM32F1 ↔ 全志 H3/H6/A64/D1 | STM32F1 ↔ 全志 H3/H6/A64/D1
# 主题: Wi-Fi 漫游与 RSSI 门限 | 域: Wi-Fi/802.11 | 焦点: STM32F1：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）
arm-none-eabi-gcc --version
nmcli device wifi list
wpa_cli -i wlan0 status
iw dev wlan0 link
echo 'verify R05-006 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | STM32F1：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）；STM32F1：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | STM32F1：USART_CR2 / 全志 H3/H6/A64/D1：板级 40-pin 排针（Orange Pi/Pine64/Lichee RV） 的复用、电平与天线净空核对 | R05-006-P624 |
| 寄存器/接口与配置值（示例） | STM32F1：USART_CR3 / STM32F1：USART_SR | 示例位域/配置值 0x63；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R05-006-R923 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 79 ms；超时示例 281 ms；速率档位示例 300 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-006-T079 |
| 保护/恢复与错误项 | 错误示例：全志 H3/H6/A64/D1：rfkill: WLAN soft blocked（rfkill list 显示 blocked）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-006-E096 |
| 复核命令与证据 | `sudo iw reg set CN` | STM32F1 ↔ 全志 H3/H6/A64/D1；保留日志/抓包/波形/寄存器读回与版本 | R05-006-C314 |

- 本页核对顺序：STM32F1：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） → STM32F1：USART_CR3 → 全志 H3/H6/A64/D1：rfkill: WLAN soft blocked（rfkill list 显示 blocked） → `sudo iw reg set CN`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-006-cross-api-porting-wifi-3217；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 全志 H3/H6/A64/D1：板级 40-pin 排针（Orange Pi/Pine64/Lichee RV）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Wi-Fi/802.11） | STM32F1：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | STM32F1：USART_SR | 全志 H3/H6/A64/D1：wpa_cli | STM32F1：HAL_UART_Transmit 超时（波特率/时钟源/电平不匹配） | `cmake --build build --target firmware` | R05-006-cross-api-porting-wifi-S1-3258 |
| 快照 2（Wi-Fi/802.11） | STM32F1：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | 全志 H3/H6/A64/D1：/sys/class/net/wlan0 | 全志 H3/H6/A64/D1：iw dev | STM32F1：USART 溢出 ORE/FE/NE/PE 置位（未清标志或地线干扰） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-006-cross-api-porting-wifi-S2-0331 |
| 快照 3（Wi-Fi/802.11） | 全志 H3/H6/A64/D1：PD0–PD31（H3/H6/A64，LCD/TV/以太网等复用） | 全志 H3/H6/A64/D1：/sys/class/ieee80211 | 全志 H3/H6/A64/D1：iw reg set | 全志 H3/H6/A64/D1：wlan0: CTRL-EVENT-DISCONNECTED reason=15（4-way handshake 超时/密码/AP 兼容） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-006-cross-api-porting-wifi-S3-3198 |
| 快照 4（Wi-Fi/802.11） | 全志 H3/H6/A64/D1：PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） | 全志 H3/H6/A64/D1：/etc/wpa_supplicant/wpa_supplicant.conf | 全志 H3/H6/A64/D1：nmcli device wifi list | 全志 H3/H6/A64/D1：wlan0: CTRL-EVENT-DISCONNECTED reason=3（AP 踢线/信号弱） | `picocom -b 115200 /dev/ttyUSB0` | R05-006-cross-api-porting-wifi-S4-4774 |
| 快照 5（Wi-Fi/802.11） | 全志 H3/H6/A64/D1：PL0–PL15（H3/H6/A64，低速外设/GPIO） | 全志 H3/H6/A64/D1：/etc/NetworkManager/system-connections/ | STM32F1：HAL_UART_Init() | 全志 H3/H6/A64/D1：rfkill: WLAN soft blocked（rfkill list 显示 blocked） | `arm-none-eabi-gcc --version` | R05-006-cross-api-porting-wifi-S5-0716 |
| 快照 6（Wi-Fi/802.11） | 全志 H3/H6/A64/D1：板级 40-pin 排针（Orange Pi/Pine64/Lichee RV） | 全志 H3/H6/A64/D1：nl80211 控制接口（iw dev） | STM32F1：HAL_UART_Transmit() | 全志 H3/H6/A64/D1：wpa_supplicant: Could not read interface wlan0 flags（接口未起/驱动未加载） | `nmcli device wifi list` | R05-006-cross-api-porting-wifi-S6-6776 |
| 快照 7（Wi-Fi/802.11） | 全志 H3/H6/A64/D1：I2C/SPI/UART/TWI 复用引脚 | STM32F1：USART_CR1 | STM32F1：HAL_UART_Receive_IT() | STM32F1：AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） | `wpa_cli -i wlan0 status` | R05-006-cross-api-porting-wifi-S7-6011 |
| 快照 8（Wi-Fi/802.11） | 全志 H3/H6/A64/D1：3.3V/5V/GND 排针引脚 | STM32F1：USART_CR2 | STM32F1：HAL_UART_Receive_DMA() | STM32F1：HAL_UART_Receive_IT 返回 HAL_BUSY（接收未重新挂起） | `iw dev wlan0 link` | R05-006-cross-api-porting-wifi-S8-4188 |
| 快照 9（Wi-Fi/802.11） | STM32F1：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | STM32F1：USART_CR3 | STM32F1：HAL_UART_AbortReceive_IT() | STM32F1：HAL_UART_Transmit 超时（波特率/时钟源/电平不匹配） | `sudo iw reg set CN` | R05-006-cross-api-porting-wifi-S9-4142 |
| 快照 10（Wi-Fi/802.11） | STM32F1：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | STM32F1：USART_BRR | 全志 H3/H6/A64/D1：wpa_supplicant | STM32F1：USART 溢出 ORE/FE/NE/PE 置位（未清标志或地线干扰） | `sudo wpa_supplicant -B -i wlan0 -c /etc/wpa_supplicant/wpa_supplicant.conf` | R05-006-cross-api-porting-wifi-S10-8781 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SSID=r05-3679 CH=11 RSSI=-84dBm 0x5269` | Wi-Fi 信道/信号/关联记录模板 | R05-006-V938 |
| V2 | `SSID=r05-8843 CH=6 RSSI=-72dBm 0x972A` | Wi-Fi 信道/信号/关联记录模板 | R05-006-V644 |
| V3 | `SSID=r05-4719 CH=5 RSSI=-82dBm 0x844B` | Wi-Fi 信道/信号/关联记录模板 | R05-006-V547 |
| V4 | `SSID=r05-2932 CH=4 RSSI=-76dBm 0x8E96` | Wi-Fi 信道/信号/关联记录模板 | R05-006-V893 |
| V5 | `SSID=r05-3442 CH=9 RSSI=-49dBm 0x2DBF` | Wi-Fi 信道/信号/关联记录模板 | R05-006-V141 |
| V6 | `SSID=r05-1571 CH=4 RSSI=-50dBm 0xA970` | Wi-Fi 信道/信号/关联记录模板 | R05-006-V844 |
| V7 | `SSID=r05-7494 CH=5 RSSI=-60dBm 0x4D09` | Wi-Fi 信道/信号/关联记录模板 | R05-006-V545 |
| V8 | `SSID=r05-6430 CH=4 RSSI=-45dBm 0x5AB2` | Wi-Fi 信道/信号/关联记录模板 | R05-006-V483 |
| V9 | `SSID=r05-9075 CH=11 RSSI=-77dBm 0xD9D6` | Wi-Fi 信道/信号/关联记录模板 | R05-006-V087 |
| V10 | `SSID=r05-9865 CH=10 RSSI=-52dBm 0xBA9B` | Wi-Fi 信道/信号/关联记录模板 | R05-006-V669 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定

- 口径说明（R05-006-cross-api-porting-wifi）：适用 STM32F1 ↔ 全志 H3/H6/A64/D1，主题「Wi-Fi 漫游与 RSSI 门限」，域 Wi-Fi/802.11 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-007（同系列同表型）](./r05-cross-api-porting-007.md)
- [上一轮同类速查表 R04](./r04-cross-api-porting-006.md)
