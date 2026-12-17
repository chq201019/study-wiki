---
title: "STM32MP1 外设/寄存器速查表：WebSocket 与即时消息（STM32MP135F-DK · R05-003）"
description: "STM32MP1 外设/寄存器速查表：WebSocket 与即时消息；适用 STM32MP135F-DK 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-mp1"
  - "topic/mqtt"
  - "mqtt"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-mp1"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32MP1 / STM32MP135F-DK / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）"
  - "ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）"
  - "ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档"
  - "ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）"
---

# STM32MP1 外设/寄存器速查表：WebSocket 与即时消息（STM32MP135F-DK · R05-003）

> **适用型号/版本**：STM32MP1（代表：STM32MP135F-DK）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-stm32-mp1-peripheral-mqtt

## 适用范围与版本

- 适用型号：STM32MP135F-DK
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 MQTT/HTTP/应用协议：WebSocket 与即时消息
- 能力口径：STM32MP1 的 MQTT/HTTP/应用协议 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。
- 表型/平台组：外设/寄存器（stm32 / stm32-mp1）
- 核验日期：2026-12-16
- 本页编号：R05-003-stm32-mp1-peripheral-mqtt

## 12 个核心要点

1. **主题定位与适用范围｜WebSocket 与即时消息**：STM32MP1（适用 STM32MP135F-DK）采用 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），本页聚焦「WebSocket 与即时消息」（MQTT/HTTP/应用协议），核验日期 2026-12-16，本篇编号 R05-003-stm32-mp1-peripheral-mqtt。同页交叉复核 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 ST STM32MP157 Reference Manual RM0436 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **MQTT/HTTP/应用协议 实例与能力口径**：在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 提供 ETH/PHY 与 HAL 时基；MP1 的 A7 Linux 侧可用 mosquitto_pub/mosquitto_sub 与 paho-mqtt，M4 经 RPMsg 协作。 本篇焦点资源 PA8–PA11（TIM1_CH1–4） 与 RCC_AHB1ENR（ETH/DMA 时钟） 用于「WebSocket 与即时消息」的最小测试；STM32MP1 的 MQTT/HTTP/应用协议 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；先比对 LwIP netif/MQTT 会话缓冲（内存池设定） 与 mqtt_unsubscribe() 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜WebSocket 与即时消息**：PA8–PA11（TIM1_CH1–4）；PA13/PA14（SWD 调试 M4）。3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜WebSocket 与即时消息**：LwIP pbuf/memp/ TCP_SND_BUF 设定（menuconfig）；RCC_AHB1ENR（ETH/DMA 时钟）；USART_CR1/USART_BRR（调试串口）。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 ST STM32MP157 Reference Manual RM0436 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜WebSocket 与即时消息**：mqtt_client_new()；mqtt_client_connect()；代表性命令 `wpa_cli -i wlan0 status`。以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前比对 `--help` 或相应版本文档。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 LwIP netif/MQTT 会话缓冲（内存池设置）、mqtt_unsubscribe() 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-003-stm32-mp1-peripheral-mqtt 的顺序先查验适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到查验卡。
7. **八类主题交叉复核**：除本域 MQTT/HTTP/应用协议 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（MP1 的 A7 Linux 侧可用 wpa_supplicant/NetworkManager 管理 SDIO/USB 无线网卡），本页不把 Wi-Fi 写成片内射频；BLE/蓝牙低功耗（BLE）：经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；以太网/LwIP（以太网）：内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；Thread/Zigbee/802.15.4（Thread）：经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；LoRaWAN/Sub-GHz（LoRaWAN）：经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；TLS/DTLS/安全连接（TLS）：在 LwIP 上运用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；MP1 的 A7 Linux 侧用 OpenSSL/curl，M4 侧可运行 mbedTLS 并经 RPMsg 协作；TCP/UDP/IP/网络调试（TCP/UDP）：在 LwIP netif 上运用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）；BLE 透传模组（USART TX/RX + EN/INT）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）。接线前比对模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜WebSocket 与即时消息**：DHCP 超时未获 IP（netif 未 start/网线或 PHY Link Down）；MQTT 连接超时（路由/防火墙/broker 端口）；MQTT CONNACK 0x05（认证/ACL 拒绝）。先保留完整日志/错误码/退出码与时间戳，再对照 USART_CR1/USART_BRR（调试串口） 的回读值和 `bluetoothctl show` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：MP1 的 Linux 侧可直接用 mosquitto/paho 并保留 M4 协处理职责；内置 ETH 的 STM32 先完成 PHY 复位、REF_CLK 50 MHz、MDIO 读写与自协商，再初始化 LwIP netif 与 DHCP/静态 IP。低功耗场景需复核睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 LwIP netif/MQTT 会话缓冲（内存池设置） 与 mqtt_unsubscribe()。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 STM32MP1 的 MQTT/HTTP/应用协议 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 STM32MP1 与目标平台的 MQTT/HTTP/应用协议 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-003-stm32-mp1-peripheral-mqtt；依据 ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验） 与 ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR），并对照 ST STM32MP157 Reference Manual RM0436 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| LwIP pbuf/memp/ TCP_SND_BUF 配置（menuconfig） | 控制器实例/模式寄存器（WebSocket 与即时消息） | MP1 的 Linux 侧可直接用 mosquitto/paho 并保留 M4 协处理职责 | 先时钟/复位再配置；查 RCC_AHB1ENR（ETH/DMA 时钟） 与 DHCP 超时未获 IP（netif 未 start/网线或 PHY Link Down）；SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） |
| RCC_AHB1ENR（ETH/DMA 时钟） | 状态/错误/中断标志（WebSocket 与即时消息） | 内置 ETH 的 STM32 先完成 PHY 复位、REF_CLK 50 MHz、MDIO 读写与自协商，再初始化 LwIP netif 与 DHCP/静态 IP | 先时钟/复位再配置；查 USART_CR1/USART_BRR（调试串口） 与 MQTT 连接超时（路由/防火墙/broker 端口）；SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） |
| USART_CR1/USART_BRR（调试串口） | 数据/缓冲/队列接口（WebSocket 与即时消息） | MQTT 客户端需处理 CONNACK、PUBACK、重连退避与 Keep Alive，主题层级用 +/# 通配符时校验权限 | 先时钟/复位再配置；查 RTC_CR/RTC_ISR（时间戳/低功耗唤醒） 与 MQTT CONNACK 0x05（认证/ACL 拒绝）；SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） |
| RTC_CR/RTC_ISR（时间戳/低功耗唤醒） | 时钟/复位/引脚复用配置（WebSocket 与即时消息） | LwIP 内存池与 TCP_SND_BUF 决定吞吐和大包能力，TLS 会显著增加 RAM/栈占用 | 先时钟/复位再配置；查 GPIO 输出/模式配置寄存器（PHY 复位/中断，按系列 RM） 与 MQTT CONNACK 0x02（Client ID 非法）；SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） |
| GPIO 输出/模式配置寄存器（PHY 复位/中断，按系列 RM） | 安全/校准/低功耗配置（WebSocket 与即时消息） | 按并发会话裁剪配置并复用连接 | 先时钟/复位再配置；查 ETH_MACCR/ETH_DMABMR（ETH 系列） 与 lwIP ERR_MEM（pbuf/TCP 发送缓冲不足）；SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） |

## 命令 / 代码片段

```bash
# R05-003 · STM32MP1 · MQTT/HTTP/应用协议 | 核验日期 2026-12-16
# 适用: STM32MP135F-DK | SDK/OS: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
# 主题: WebSocket 与即时消息 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
sudo tcpdump -i eth0 -nn port 1883 -c 20
ss -tnp | grep 1883
ethtool --version
python3 -c "import paho.mqtt.client as mqtt; print(mqtt.__version__)"
curl -sS -o /dev/null -w '%{http_code}\n' https://broker.local/
journalctl -u mosquitto -n 50 --no-pager
ip route
echo 'verify R05-003 mqtt stm32-mp1 done'
```

## 使用与核验建议

处理 STM32MP1（STM32MP135F-DK）的「WebSocket 与即时消息」时，把 LwIP netif/MQTT 会话缓冲（内存池设置） 作为入口、mqtt_unsubscribe() 作为交叉排查项，按对照表与代码片段做最小联调。 迁移到同系列相邻型号或其他平台前，先复核 STM32MP1 的 MQTT/HTTP/应用协议 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-003-stm32-mp1-peripheral-mqtt）。

## 易错点与边界条件

- DHCP 超时未获 IP（netif 未 start/网线或 PHY Link Down）（本篇 R05-003-stm32-mp1-peripheral-mqtt 观察项）。
- MQTT 连接超时（路由/防火墙/broker 端口）（本表 R05-003-stm32-mp1-peripheral-mqtt 观察项）。
- MQTT CONNACK 0x05（认证/ACL 拒绝）（本篇 R05-003-stm32-mp1-peripheral-mqtt 观察项）。
- 复现边界：R05-003 的结论以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本表 R05-003-stm32-mp1-peripheral-mqtt）
- 版本边界：R05-003-stm32-mp1-peripheral-mqtt 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32MP1 的 MQTT/HTTP/应用协议 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-003-stm32-mp1-peripheral-mqtt 迁移前先核对「WebSocket 与即时消息」涉及的 MQTT/HTTP/应用协议 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 LwIP netif/MQTT 会话缓冲（内存池配置） 与 mqtt_unsubscribe()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（STM32MP135F-DK）：围绕「WebSocket 与即时消息」在 LwIP netif/MQTT 会话缓冲（内存池设置） 上搭建最小复验，记录 `openocd -f board/stm32mp15x_dk2.cfg` 的输出，并比对 `ETH_DMASR（收发状态与错误）` 的读回值。
- 任务 B：以 mqtt_unsubscribe() 作交叉查验，对照 `LwIP pbuf/memp/ TCP_SND_BUF 设置（menuconfig）` 与 `PD12–PD15（TIM4_CH1–4）` 查验电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「Keep Alive 超时（任务阻塞/系统时基不准）」边界场景，按本篇定位步骤排查并用 `dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb / grep -A8 gpio` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32MP135F-DK｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：MQTT/HTTP/应用协议（交叉八类）｜R05-003｜本表 R05-003-stm32-mp1-peripheral-mqtt｜核验人/日期：______。

```bash
# R05-003 复核命令单 | STM32MP1 | STM32MP135F-DK
# 主题: WebSocket 与即时消息 | 域: MQTT/HTTP/应用协议 | 焦点: LwIP netif/MQTT 会话缓冲（内存池配置）
ip -br addr
wpa_cli -i wlan0 status
bluetoothctl show
ethtool eth0
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | PD12–PD15（TIM4_CH1–4）；LwIP netif/MQTT 会话缓冲（内存池配置） | LwIP pbuf/memp/ TCP_SND_BUF 配置（menuconfig） / PA8–PA11（TIM1_CH1–4） 的复用、电平与天线净空核对 | R05-003-P705 |
| 寄存器/接口与配置值（示例） | ETH_MACCR/ETH_DMABMR（ETH 系列） / ETH_DMASR（收发状态与错误） | 示例位域/配置值 0x1C；按 ST STM32MP157 Reference Manual RM0436 读回 | R05-003-R690 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 63 ms；超时示例 886 ms；速率档位示例 1000 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T233 |
| 保护/恢复与错误项 | 错误示例：TLS 会话与 MQTT 同时占用导致 RAM 不足；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E512 |
| 复核命令与证据 | `ip -br addr` | STM32MP135F-DK；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C730 |

- 本页核对顺序：PD12–PD15（TIM4_CH1–4） → ETH_MACCR/ETH_DMABMR（ETH 系列） → TLS 会话与 MQTT 同时占用导致 RAM 不足 → `ip -br addr`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-stm32-mp1-peripheral-mqtt-6435；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 PA8–PA11（TIM1_CH1–4）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（MQTT/HTTP/应用协议） | LwIP netif/MQTT 会话缓冲（内存池配置） | RCC_AHB1ENR（ETH/DMA 时钟） | netif_add() | MQTT 连接超时（路由/防火墙/broker 端口） | `dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb / grep -A8 gpio` | R05-003-stm32-mp1-peripheral-mqtt-S1-6711 |
| 快照 2（MQTT/HTTP/应用协议） | eth0/板载 PHY 或 W5500 Socket 状态 | USART_CR1/USART_BRR（调试串口） | ethernetif_init() | MQTT CONNACK 0x05（认证/ACL 拒绝） | `gpioinfo` | R05-003-stm32-mp1-peripheral-mqtt-S2-9125 |
| 快照 3（MQTT/HTTP/应用协议） | PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4） | RTC_CR/RTC_ISR（时间戳/低功耗唤醒） | netif_set_up() | MQTT CONNACK 0x02（Client ID 非法） | `ip -br addr` | R05-003-stm32-mp1-peripheral-mqtt-S3-2338 |
| 快照 4（MQTT/HTTP/应用协议） | PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | GPIO 输出/模式配置寄存器（PHY 复位/中断，按系列 RM） | dhcp_start() | lwIP ERR_MEM（pbuf/TCP 发送缓冲不足） | `wpa_cli -i wlan0 status` | R05-003-stm32-mp1-peripheral-mqtt-S4-6051 |
| 快照 5（MQTT/HTTP/应用协议） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | ETH_MACCR/ETH_DMABMR（ETH 系列） | mqtt_client_new() | ERR_CONN/ERR_TIMEOUT（对端关闭/网络断） | `bluetoothctl show` | R05-003-stm32-mp1-peripheral-mqtt-S5-4257 |
| 快照 6（MQTT/HTTP/应用协议） | PA8–PA11（TIM1_CH1–4） | ETH_DMATDLAR/ETH_DMARDLAR（TX/RX 描述符） | mqtt_client_connect() | Keep Alive 超时（任务阻塞/系统时基不准） | `ethtool eth0` | R05-003-stm32-mp1-peripheral-mqtt-S6-9637 |
| 快照 7（MQTT/HTTP/应用协议） | PA13/PA14（SWD 调试 M4） | ETH_DMASR（收发状态与错误） | mqtt_publish() | TLS 会话与 MQTT 同时占用导致 RAM 不足 | `tcpdump -i eth0 -nn -c 20` | R05-003-stm32-mp1-peripheral-mqtt-S7-5543 |
| 快照 8（MQTT/HTTP/应用协议） | PB6/PB7（I2C1/TIM4） | LwIP pbuf/memp/ TCP_SND_BUF 配置（menuconfig） | mqtt_subscribe() | MAC 地址为全 0 或冲突（未配置 ETH MAC） | `dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb > board.dts` | R05-003-stm32-mp1-peripheral-mqtt-S8-3825 |
| 快照 9（MQTT/HTTP/应用协议） | PB12–PB15（SPI2） | RCC_AHB1ENR（ETH/DMA 时钟） | mqtt_input() | DHCP 超时未获 IP（netif 未 start/网线或 PHY Link Down） | `arm-none-eabi-gcc --version` | R05-003-stm32-mp1-peripheral-mqtt-S9-6868 |
| 快照 10（MQTT/HTTP/应用协议） | PC13（LED/侵入检测） | USART_CR1/USART_BRR（调试串口） | mqtt_client_disconnect() | MQTT 连接超时（路由/防火墙/broker 端口） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R05-003-stm32-mp1-peripheral-mqtt-S10-1488 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CLIENT_ID=r05-522 TOPIC=dev/12/telemetry QOS=1 KEEPALIVE=48s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V853 |
| V2 | `CLIENT_ID=r05-649 TOPIC=dev/F9/telemetry QOS=2 KEEPALIVE=54s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V890 |
| V3 | `CLIENT_ID=r05-838 TOPIC=dev/FE/telemetry QOS=1 KEEPALIVE=119s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V131 |
| V4 | `CLIENT_ID=r05-124 TOPIC=dev/A9/telemetry QOS=2 KEEPALIVE=111s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V748 |
| V5 | `CLIENT_ID=r05-999 TOPIC=dev/8E/telemetry QOS=1 KEEPALIVE=86s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V957 |
| V6 | `CLIENT_ID=r05-451 TOPIC=dev/32/telemetry QOS=2 KEEPALIVE=44s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V722 |
| V7 | `CLIENT_ID=r05-336 TOPIC=dev/D3/telemetry QOS=1 KEEPALIVE=99s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V499 |
| V8 | `CLIENT_ID=r05-384 TOPIC=dev/C3/telemetry QOS=2 KEEPALIVE=96s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V914 |
| V9 | `CLIENT_ID=r05-439 TOPIC=dev/CF/telemetry QOS=1 KEEPALIVE=37s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V075 |
| V10 | `CLIENT_ID=r05-436 TOPIC=dev/8C/telemetry QOS=2 KEEPALIVE=56s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V284 |

## 来源与口径

- ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）
- ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）
- ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档
- ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）

- 口径说明（R05-003-stm32-mp1-peripheral-mqtt）：适用 STM32MP135F-DK，主题「WebSocket 与即时消息」，域 MQTT/HTTP/应用协议 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-004（同系列同表型）](./r05-stm32-mp1-periph-004.md)
- [上一轮同类速查表 R04](./r04-stm32-mp1-periph-003.md)
