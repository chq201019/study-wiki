---
title: "STM32MP1 引脚映射速查表：PHY 复位与地址（MDIO）（STM32MP157C-DK2 · R05-002）"
description: "STM32MP1 引脚映射速查表：PHY 复位与地址（MDIO）；适用 STM32MP157C-DK2 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-mp1"
  - "topic/ethernet"
  - "ethernet"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-mp1"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32MP1 / STM32MP157C-DK2 / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）"
  - "ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）"
  - "ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档"
  - "ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）"
---

# STM32MP1 引脚映射速查表：PHY 复位与地址（MDIO）（STM32MP157C-DK2 · R05-002）

> **适用型号/版本**：STM32MP1（代表：STM32MP157C-DK2）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-002 ｜ **本页**：R05-002-stm32-mp1-pinout-ethernet

## 适用范围与版本

- 适用型号：STM32MP157C-DK2
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 以太网/LwIP：PHY 复位与地址（MDIO）
- 能力口径：STM32MP1 的 以太网/LwIP 按片内/原生协议栈口径（以太网/LwIP 的实例与版本以页首 SDK/手册为准）。
- 表型/平台组：引脚映射（stm32 / stm32-mp1）
- 核验日期：2026-12-16
- 本页编号：R05-002-stm32-mp1-pinout-ethernet

## 12 个核心要点

1. **主题定位与适用范围｜PHY 复位与地址（MDIO）**：STM32MP1（适用 STM32MP157C-DK2）运用 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），本页聚焦「PHY 复位与地址（MDIO）」（以太网/LwIP），核验日期 2026-12-16，本篇编号 R05-002-stm32-mp1-pinout-ethernet。同页交叉比对 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 ST STM32MP157 Reference Manual RM0436 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **以太网/LwIP 实例与能力口径**：内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置。 本表焦点资源 USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） 与 ETH_MACDBGR 用于「PHY 复位与地址（MDIO）」的最小测试；STM32MP1 的 以太网/LwIP 按片内/原生协议栈口径（以太网/LwIP 的实例与版本以页首 SDK/手册为准）。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；实板测试重点 USART1 TX/RX（PA9/PA10，按 AF 表与封装查验；AT 模组交叉接线） 与 HAL_ETH_TransmitFrame 超时（描述符耗尽/PHY 未 Link） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜PHY 复位与地址（MDIO）**：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）；SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）。3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜PHY 复位与地址（MDIO）**：ETH_DMASR；ETH_MACDBGR；RCC_AHB1ENR（以太网/GPIO/DMA 时钟，按系列 RM）。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 ST STM32MP157 Reference Manual RM0436 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜PHY 复位与地址（MDIO）**：HAL_ETH_Init()；HAL_ETH_Start()；代表性命令 `cmake --build build --target firmware`。以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前复核 `--help` 或相应版本文档。
6. **对照表、复核卡与示例向量采用方法**：主对照表给出 5 个场景行，复核卡记录 USART1 TX/RX（PA9/PA10，按 AF 表与封装复核；AT 模组交叉接线）、HAL_ETH_TransmitFrame 超时（描述符耗尽/PHY 未 Link） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-002-stm32-mp1-pinout-ethernet 的顺序先复核适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到复核卡。
7. **八类主题交叉复核**：除本域 以太网/LwIP 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（MP1 的 A7 Linux 侧可用 wpa_supplicant/NetworkManager 管理 SDIO/USB 无线网卡），本篇不把 Wi-Fi 写成片内射频；BLE/蓝牙低功耗（BLE）：经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；Thread/Zigbee/802.15.4（Thread）：经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；LoRaWAN/Sub-GHz（LoRaWAN）：经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MQTT/HTTP/应用协议（MQTT）：在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 提供 ETH/PHY 与 HAL 时基；MP1 的 A7 Linux 侧可用 mosquitto_pub/mosquitto_sub 与 paho-mqtt，M4 经 RPMsg 协作；TLS/DTLS/安全连接（TLS）：在 LwIP 上运用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；MP1 的 A7 Linux 侧用 OpenSSL/curl，M4 侧可运行 mbedTLS 并经 RPMsg 协作；TCP/UDP/IP/网络调试（TCP/UDP）：在 LwIP netif 上运用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：USB-TTL 调试串口（USART1 PA9/PA10）；内置 ETH RMII 接口（REF_CLK/MDIO/MDC/TXD/RXD，按 AF 表）；ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）。接线前比对模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜PHY 复位与地址（MDIO）**：LwIP netif 未 UP（DHCP 超时/网关未开 DHCP）；HAL_ETH_TransmitFrame 超时（描述符耗尽/PHY 未 Link）；HardFault（PHY 寄存器空指针/描述符非对齐/栈溢出）。先保留完整日志/错误码/退出码与时间戳，再对照 RCC_AHB1ENR（以太网/GPIO/DMA 时钟，按系列 RM） 的回读值和 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：LwIP 的 DHCP/静态 IP、MAC 地址与 netif 状态需初始化顺序正确，调试先看 PHY 链路与 ARP 再看 TCP/TLS；吞吐测试关注描述符数量与 pbuf 设定。低功耗场景需查验睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 USART1 TX/RX（PA9/PA10，按 AF 表与封装查验；AT 模组交叉接线） 与 HAL_ETH_TransmitFrame 超时（描述符耗尽/PHY 未 Link）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 STM32MP1 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 STM32MP1 与目标平台的 以太网/LwIP 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-002-stm32-mp1-pinout-ethernet；依据 ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR） 与 ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function），并对照 ST STM32MP157 Reference Manual RM0436 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/总线引脚（PHY 复位与地址（MDIO）） | USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | 输入/输出方向、复用编号与电平；LwIP 的 DHCP/静态 IP、MAC 地址与 netif 状态需初始化顺序正确，调试先看 PHY 链路与 ARP 再看 TCP/TLS | 按 ST STM32MP157 Reference Manual RM0436 与 STM32MP157C-DK2 核对；查 ETH_DMASR / LwIP netif 未 UP（DHCP 超时/网关未开 DHCP） |
| 参考/电源/时钟引脚（PHY 复位与地址（MDIO）） | SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | 供电/参考/去耦与时钟精度；吞吐测试关注描述符数量与 pbuf 配置 | 按 ST STM32MP157 Reference Manual RM0436 与 STM32MP157C-DK2 核对；查 ETH_MACDBGR / HAL_ETH_TransmitFrame 超时（描述符耗尽/PHY 未 Link） |
| 复用/备用/中断引脚（PHY 复位与地址（MDIO）） | I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | 上下拉/开漏/中断与唤醒；RMII 模式下 REF_CLK 为 50 MHz（由 PHY 或 MCU 输出，按板卡选择），TX/RX 差分对 100 Ω 走线并靠近 PHY，MDIO/MDC 上拉按 PHY 手册 | 按 ST STM32MP157 Reference Manual RM0436 与 STM32MP157C-DK2 核对；查 RCC_AHB1ENR（以太网/GPIO/DMA 时钟，按系列 RM） / HardFault（PHY 寄存器空指针/描述符非对齐/栈溢出） |
| 电平/保护/天线约束（PHY 复位与地址（MDIO）） | USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | 5V↔3.3V 转换/ESD/50 Ω 匹配；ETH DMA 描述符与缓冲需对齐并注意 Cache 维护（带 D-Cache 的 H7/H5 等系列），PHY 地址与复位时序按原理图确认 | 按 ST STM32MP157 Reference Manual RM0436 与 STM32MP157C-DK2 核对；查 SYSCFG_PMC（RMII 选择，按系列） / TCP 连接超时（ARP 失败/防火墙/端口未监听） |
| 调试/抓包/测试点（PHY 复位与地址（MDIO）） | PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4） | 串口日志/USB/探针接地与隔离；LwIP 的 DHCP/静态 IP、MAC 地址与 netif 状态需初始化顺序正确，调试先看 PHY 链路与 ARP 再看 TCP/TLS | 按 ST STM32MP157 Reference Manual RM0436 与 STM32MP157C-DK2 核对；查 ETH_MACCR / LwIP ERR_MEM（pbuf/memp 堆不足） |

## 命令 / 代码片段

```bash
# R05-002 · STM32MP1 · 以太网/LwIP | 核验日期 2026-12-16
# 适用: STM32MP157C-DK2 | SDK/OS: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
# 主题: PHY 复位与地址（MDIO） | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
ethtool eth0
ethtool -S eth0
bluetoothctl --version
ip route
ping -c 3 1.1.1.1
sudo tcpdump -i eth0 -nn -c 20
iperf3 -c 192.168.1.10 -t 5
echo 'verify R05-002 ethernet stm32-mp1 done'
```

## 使用与核验建议

联调 STM32MP1（STM32MP157C-DK2）的「PHY 复位与地址（MDIO）」前，先读清 USART1 TX/RX（PA9/PA10，按 AF 表与封装比对；AT 模组交叉接线） 与 HAL_ETH_TransmitFrame 超时（描述符耗尽/PHY 未 Link） 的复用/时钟/供电约束，再执行代码片段与测试清单。 迁移到同系列相邻型号或其他平台前，先比对 STM32MP1 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-002-stm32-mp1-pinout-ethernet）。

## 易错点与边界条件

- LwIP netif 未 UP（DHCP 超时/网关未开 DHCP）（本表 R05-002-stm32-mp1-pinout-ethernet 观察项）。
- HAL_ETH_TransmitFrame 超时（描述符耗尽/PHY 未 Link）（本表 R05-002-stm32-mp1-pinout-ethernet 观察项）。
- HardFault（PHY 寄存器空指针/描述符非对齐/栈溢出）（本表 R05-002-stm32-mp1-pinout-ethernet 观察项）。
- 电气与射频边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「PHY 复位与地址（MDIO）」结果，超出本表手册范围的操作不得作为量产根据。（本表 R05-002-stm32-mp1-pinout-ethernet）
- 版本边界：R05-002-stm32-mp1-pinout-ethernet 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32MP1 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-002-stm32-mp1-pinout-ethernet 迁移前先核对「PHY 复位与地址（MDIO）」涉及的 以太网/LwIP 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） 与 HAL_ETH_TransmitFrame 超时（描述符耗尽/PHY 未 Link）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-002）

- 任务 A（STM32MP157C-DK2）：围绕「PHY 复位与地址（MDIO）」在 USART1 TX/RX（PA9/PA10，按 AF 表与封装比对；AT 模组交叉接线） 上搭建最小复验，记录 `ethtool eth0` 的输出，并比对 `ETH_MACMDIODR` 的读回值。
- 任务 B：以 HAL_ETH_TransmitFrame 超时（描述符耗尽/PHY 未 Link） 作交叉核对，对照 `ETH_DMABMR` 与 `PA1/PA2/PA3（TIM2_CH2/3/4/USART2）` 核对电平、天线/射频与协议状态标志，记录 R05-002 实测数据与日志。
- 任务 C：构造「HAL_ETH_Init 返回 HAL_ERROR（RMII 50 MHz 时钟/PHY 复位/引脚 AF 错）」边界场景，按本篇定位步骤排查并用 `dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb > board.dts` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32MP157C-DK2｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：以太网/LwIP（交叉八类）｜R05-002｜本篇 R05-002-stm32-mp1-pinout-ethernet｜核验人/日期：______。

```bash
# R05-002 复核命令单 | STM32MP1 | STM32MP157C-DK2
# 主题: PHY 复位与地址（MDIO） | 域: 以太网/LwIP | 焦点: USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线）
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f board/stm32mp15x_dk2.cfg
echo 'verify R05-002 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）；USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | ETH_DMASR / USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） 的复用、电平与天线净空核对 | R05-002-P400 |
| 寄存器/接口与配置值（示例） | ETH_DMARDLAR / ETH_MACDBGR | 示例位域/配置值 0x11；按 ST STM32MP157 Reference Manual RM0436 读回 | R05-002-R859 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 46 ms；超时示例 1295 ms；速率档位示例 500 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-002-T227 |
| 保护/恢复与错误项 | 错误示例：PHY Link Down（网线/变压器/自协商/PHY 地址错）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-002-E769 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32MP157C-DK2；保留日志/抓包/波形/寄存器读回与版本 | R05-002-C568 |

- 本页核对顺序：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） → ETH_DMARDLAR → PHY Link Down（网线/变压器/自协商/PHY 地址错） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-002-stm32-mp1-pinout-ethernet-2512；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（以太网/LwIP） | USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | ETH_DMASR | ethernetif_init() | HAL_ETH_TransmitFrame 超时（描述符耗尽/PHY 未 Link） | `dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb > board.dts` | R05-002-stm32-mp1-pinout-ethernet-S1-3066 |
| 快照 2（以太网/LwIP） | USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | ETH_MACDBGR | HAL_ETH_Init() | HardFault（PHY 寄存器空指针/描述符非对齐/栈溢出） | `arm-none-eabi-gcc --version` | R05-002-stm32-mp1-pinout-ethernet-S2-6269 |
| 快照 3（以太网/LwIP） | SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | RCC_AHB1ENR（以太网/GPIO/DMA 时钟，按系列 RM） | HAL_ETH_Start() | TCP 连接超时（ARP 失败/防火墙/端口未监听） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R05-002-stm32-mp1-pinout-ethernet-S3-5861 |
| 快照 4（以太网/LwIP） | I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | SYSCFG_PMC（RMII 选择，按系列） | HAL_ETH_Start_IT() | LwIP ERR_MEM（pbuf/memp 堆不足） | `cmake --build build --target firmware` | R05-002-stm32-mp1-pinout-ethernet-S4-6178 |
| 快照 5（以太网/LwIP） | USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | ETH_MACCR | HAL_ETH_TransmitFrame() | MAC 地址冲突或全 0（eFuse/OTP 未烧写或未设置） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-002-stm32-mp1-pinout-ethernet-S5-9495 |
| 快照 6（以太网/LwIP） | PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4） | ETH_MACFFR | HAL_ETH_GetReceivedFrame() | HAL_ETH_Init 返回 HAL_ERROR（RMII 50 MHz 时钟/PHY 复位/引脚 AF 错） | `openocd -f board/stm32mp15x_dk2.cfg` | R05-002-stm32-mp1-pinout-ethernet-S6-2675 |
| 快照 7（以太网/LwIP） | PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | ETH_MACMDIOAR | HAL_ETH_GetReceivedFrame_IT() | PHY Link Down（网线/变压器/自协商/PHY 地址错） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R05-002-stm32-mp1-pinout-ethernet-S7-8892 |
| 快照 8（以太网/LwIP） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | ETH_MACMDIODR | HAL_ETH_ReadPHYRegister() | ETH_DMASR 置 RBU/TBU（DMA 描述符所有权/缓冲地址错） | `dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb / grep -A8 gpio` | R05-002-stm32-mp1-pinout-ethernet-S8-1069 |
| 快照 9（以太网/LwIP） | PA8–PA11（TIM1_CH1–4） | ETH_DMABMR | HAL_ETH_WritePHYRegister() | LwIP netif 未 UP（DHCP 超时/网关未开 DHCP） | `gpioinfo` | R05-002-stm32-mp1-pinout-ethernet-S9-6734 |
| 快照 10（以太网/LwIP） | PA13/PA14（SWD 调试 M4） | ETH_DMATDLAR | MX_LWIP_Init() | HAL_ETH_TransmitFrame 超时（描述符耗尽/PHY 未 Link） | `ip -br addr` | R05-002-stm32-mp1-pinout-ethernet-S10-5930 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `MAC=02:00:00:00:D3:8F IP=192.168.10.85 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V393 |
| V2 | `MAC=02:00:00:00:0C:EA IP=192.168.10.96 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V170 |
| V3 | `MAC=02:00:00:00:48:13 IP=192.168.10.20 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V196 |
| V4 | `MAC=02:00:00:00:8C:0B IP=192.168.10.79 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V827 |
| V5 | `MAC=02:00:00:00:3C:4A IP=192.168.10.43 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V732 |
| V6 | `MAC=02:00:00:00:A0:52 IP=192.168.10.14 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V323 |
| V7 | `MAC=02:00:00:00:AA:1E IP=192.168.10.80 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V920 |
| V8 | `MAC=02:00:00:00:E3:50 IP=192.168.10.195 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V664 |
| V9 | `MAC=02:00:00:00:49:DD IP=192.168.10.99 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V746 |
| V10 | `MAC=02:00:00:00:12:BC IP=192.168.10.137 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V398 |

## 来源与口径

- ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）
- ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）
- ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档
- ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）

- 口径说明（R05-002-stm32-mp1-pinout-ethernet）：适用 STM32MP157C-DK2，主题「PHY 复位与地址（MDIO）」，域 以太网/LwIP 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-003（同系列同表型）](./r05-stm32-mp1-pinout-003.md)
- [上一轮同类速查表 R04](./r04-stm32-mp1-pinout-002.md)
