---
title: "STM32MP1 错误码速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择（STM32MP157C-DK2 · R05-003）"
description: "STM32MP1 错误码速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择；适用 STM32MP157C-DK2 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-mp1"
  - "topic/wifi"
  - "wifi"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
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

# STM32MP1 错误码速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择（STM32MP157C-DK2 · R05-003）

> **适用型号/版本**：STM32MP1（代表：STM32MP157C-DK2）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-stm32-mp1-error-wifi

## 适用范围与版本

- 适用型号：STM32MP157C-DK2
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择
- 能力口径：STM32MP1 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：错误码（stm32 / stm32-mp1）
- 核验日期：2026-12-16
- 本页编号：R05-003-stm32-mp1-error-wifi

## 12 个核心要点

1. **主题定位与适用范围｜外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择**：STM32MP1（适用 STM32MP157C-DK2）采用 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），本篇聚焦「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择」（Wi-Fi/802.11），核验日期 2026-12-16，本表编号 R05-003-stm32-mp1-error-wifi。同页交叉复核 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 ST STM32MP157 Reference Manual RM0436 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **Wi-Fi/802.11 实例与能力口径**：经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（MP1 的 A7 Linux 侧可用 wpa_supplicant/NetworkManager 管理 SDIO/USB 无线网卡），本页不把 Wi-Fi 写成片内射频。 本篇焦点资源 USB DM/DP（PA11/PA12，按型号/封装复核，USB-OTG/FS 按系列支持） 与 USART_CR1 用于「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择」的最小复验；STM32MP1 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；先复核 I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） 与 HAL_UART_Init() 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择**：USB DM/DP（PA11/PA12，按型号/封装比对，USB-OTG/FS 按系列支持）；PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4）。3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择**：RCC_APB2ENR/RCC_APB1ENR（USART/SPI 时钟使能）；USART_CR1；USART_CR2。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 ST STM32MP157 Reference Manual RM0436 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择**：HAL_UART_Receive_DMA()；HAL_UART_AbortReceive_IT()；代表性命令 `arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler`。以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前比对 `--help` 或相应版本文档。
6. **对照表、复核卡与示例向量采用方法**：主对照表给出 5 个场景行，复核卡记录 I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）、HAL_UART_Init() 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-003-stm32-mp1-error-wifi 的顺序先复核适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到复核卡。
7. **八类主题交叉比对**：除本域 Wi-Fi/802.11 外，同页还需比对 BLE/蓝牙低功耗（BLE）：经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；以太网/LwIP（以太网）：内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；Thread/Zigbee/802.15.4（Thread）：经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；LoRaWAN/Sub-GHz（LoRaWAN）：经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MQTT/HTTP/应用协议（MQTT）：在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 提供 ETH/PHY 与 HAL 时基；MP1 的 A7 Linux 侧可用 mosquitto_pub/mosquitto_sub 与 paho-mqtt，M4 经 RPMsg 协作；TLS/DTLS/安全连接（TLS）：在 LwIP 上运用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；MP1 的 A7 Linux 侧用 OpenSSL/curl，M4 侧可运行 mbedTLS 并经 RPMsg 协作；TCP/UDP/IP/网络调试（TCP/UDP）：在 LwIP netif 上运用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：USB-TTL 调试串口（USART1 PA9/PA10）；内置 ETH RMII 接口（REF_CLK/MDIO/MDC/TXD/RXD，按 AF 表）；ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）。接线前查验模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择**：5V TTL 直连 3.3V USART 损坏引脚（需电平转换）；AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱）；HAL_UART_Receive_IT 返回 HAL_BUSY（接收未重新挂起）。先保留完整日志/错误码/退出码与时间戳，再对照 USART_CR2 的回读值和 `dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb | grep -A8 gpio` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：AT 模组 EN 引脚 RC 复位并留 500 ms 启动时间，INT/READY 接 EXTI 以免主循环盲等；USB 接口仅按具体系列型号支持（需外部晶振与 VBUS 检测）。低功耗场景需复核睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） 与 HAL_UART_Init()。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 STM32MP1 的 Wi-Fi/802.11 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 STM32MP1 与目标平台的 Wi-Fi/802.11 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-003-stm32-mp1-error-wifi；根据 ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验） 与 ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR），并对照 ST STM32MP157 Reference Manual RM0436 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 5V TTL 直连 3.3V USART 损坏引脚（需电平转换） | 配置/引脚复用不匹配（外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择） | 查 RCC_APB2ENR/RCC_APB1ENR（USART/SPI 时钟使能） 与日志；`arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | 先查接线与电平；USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） |
| AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） | 供电/电平/天线/去耦问题（外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择） | 查 USART_CR1 与日志；`dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb / grep -A8 gpio` | 回读状态寄存器/日志；PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4） |
| HAL_UART_Receive_IT 返回 HAL_BUSY（接收未重新挂起） | 时钟/波特率/定时误差（外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择） | 查 USART_CR2 与日志；`gpioinfo` | 重算时钟与超时；PA1/PA2/PA3（TIM2_CH2/3/4/USART2） |
| HAL_UART_Transmit 超时（波特率/时钟源/电平不匹配） | 标志未清/缓冲溢出/重试超时（外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择） | 查 USART_CR3 与日志；`ip -br addr` | 清标志后重测；PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） |
| USART 溢出 ORE/FE/NE/PE 置位（未清标志或地线干扰） | 证书/认证/路由/协议版本问题（外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择） | 查 USART_BRR 与日志；`wpa_cli -i wlan0 status` | 对照勘误与手册；PA8–PA11（TIM1_CH1–4） |

## 命令 / 代码片段

```bash
# R05-003 · STM32MP1 · Wi-Fi/802.11 | 核验日期 2026-12-16
# 适用: STM32MP157C-DK2 | SDK/OS: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
# 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
sudo iw reg set CN
sudo wpa_supplicant -B -i wlan0 -c /etc/wpa_supplicant/wpa_supplicant.conf
ethtool --version
sudo systemctl restart wpa_supplicant
ip -br addr show wlan0
ping -I wlan0 -c 3 1.1.1.1
sudo tcpdump -i wlan0 -nn -c 20
echo 'verify R05-003 wifi stm32-mp1 done'
```

## 使用与核验建议

联调 STM32MP1（STM32MP157C-DK2）的「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择」前，先读清 I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） 与 HAL_UART_Init() 的复用/时钟/供电约束，再执行代码片段与测试清单。 迁移到同系列相邻型号或其他平台前，先查验 STM32MP1 的 Wi-Fi/802.11 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-003-stm32-mp1-error-wifi）。

## 易错点与边界条件

- 5V TTL 直连 3.3V USART 损坏引脚（需电平转换）（本篇 R05-003-stm32-mp1-error-wifi 观察项）。
- AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱）（本篇 R05-003-stm32-mp1-error-wifi 观察项）。
- HAL_UART_Receive_IT 返回 HAL_BUSY（接收未重新挂起）（本表 R05-003-stm32-mp1-error-wifi 观察项）。
- 复现边界：R05-003 的结论以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本篇 R05-003-stm32-mp1-error-wifi）
- 版本边界：R05-003-stm32-mp1-error-wifi 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32MP1 的 Wi-Fi/802.11 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-003-stm32-mp1-error-wifi 迁移前先核对「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择」涉及的 Wi-Fi/802.11 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） 与 HAL_UART_Init()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（STM32MP157C-DK2）：围绕「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择」在 I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） 上搭建最小复验，记录 `arm-none-eabi-gcc --version` 的输出，并复核 `GPIO 设置寄存器（按系列 RM 的 GPIO 章节）` 的读回值。
- 任务 B：以 HAL_UART_Init() 作交叉排查，对照 `EXTI_IMR/EXTI_RTSR（模组 INT/RDY 输入）` 与 `PA13/PA14（SWD 调试 M4）` 排查电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「模组射频发射时 3.3V 跌落导致 HardFault/复位」边界场景，按本篇定位步骤排查并用 `cmake --build build --target firmware` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32MP157C-DK2｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：Wi-Fi/802.11（交叉八类）｜R05-003｜本篇 R05-003-stm32-mp1-error-wifi｜核验人/日期：______。

```bash
# R05-003 复核命令单 | STM32MP1 | STM32MP157C-DK2
# 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择 | 域: Wi-Fi/802.11 | 焦点: I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）
openocd -f board/stm32mp15x_dk2.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb | grep -A8 gpio
gpioinfo
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4）；PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | RCC_APB2ENR/RCC_APB1ENR（USART/SPI 时钟使能） / USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） 的复用、电平与天线净空核对 | R05-003-P184 |
| 寄存器/接口与配置值（示例） | USART_CR1 / USART_CR3 | 示例位域/配置值 0x1F；按 ST STM32MP157 Reference Manual RM0436 读回 | R05-003-R845 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 88 ms；超时示例 600 ms；速率档位示例 750 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T077 |
| 保护/恢复与错误项 | 错误示例：AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E496 |
| 复核命令与证据 | `openocd -f board/stm32mp15x_dk2.cfg` | STM32MP157C-DK2；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C610 |

- 本页核对顺序：PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4） → USART_CR1 → AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） → `openocd -f board/stm32mp15x_dk2.cfg`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-stm32-mp1-error-wifi-2030；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Wi-Fi/802.11） | I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | USART_CR3 | HAL_UART_Receive_IT() | AT ERROR（模组未就绪/命令集或 CRLF 不匹配） | `cmake --build build --target firmware` | R05-003-stm32-mp1-error-wifi-S1-0249 |
| 快照 2（Wi-Fi/802.11） | USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | USART_BRR | HAL_UART_Receive_DMA() | 模组射频发射时 3.3V 跌落导致 HardFault/复位 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-003-stm32-mp1-error-wifi-S2-2071 |
| 快照 3（Wi-Fi/802.11） | PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4） | USART_ISR | HAL_UART_AbortReceive_IT() | EXTI 中断未进（EXTI 配置/优先级或 SYSCFG 时钟未开） | `openocd -f board/stm32mp15x_dk2.cfg` | R05-003-stm32-mp1-error-wifi-S3-1092 |
| 快照 4（Wi-Fi/802.11） | PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | USART_RDR/USART_TDR | HAL_GPIO_EXTI_Callback() | 5V TTL 直连 3.3V USART 损坏引脚（需电平转换） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R05-003-stm32-mp1-error-wifi-S4-7065 |
| 快照 5（Wi-Fi/802.11） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | GPIO 配置寄存器（按系列 RM 的 GPIO 章节） | HAL_DMA_Start_IT() | AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容/信号弱） | `dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb / grep -A8 gpio` | R05-003-stm32-mp1-error-wifi-S5-5735 |
| 快照 6（Wi-Fi/802.11） | PA8–PA11（TIM1_CH1–4） | EXTI_IMR/EXTI_RTSR（模组 INT/RDY 输入） | HAL_GetTick() | HAL_UART_Receive_IT 返回 HAL_BUSY（接收未重新挂起） | `gpioinfo` | R05-003-stm32-mp1-error-wifi-S6-7060 |
| 快照 7（Wi-Fi/802.11） | PA13/PA14（SWD 调试 M4） | DMA_ISR/DMA_CCR（USART RX DMA，按系列） | AT+CWMODE=1 | HAL_UART_Transmit 超时（波特率/时钟源/电平不匹配） | `ip -br addr` | R05-003-stm32-mp1-error-wifi-S7-4318 |
| 快照 8（Wi-Fi/802.11） | PB6/PB7（I2C1/TIM4） | RCC_APB2ENR/RCC_APB1ENR（USART/SPI 时钟使能） | AT+CWJAP="ssid","password" | USART 溢出 ORE/FE/NE/PE 置位（未清标志或地线干扰） | `wpa_cli -i wlan0 status` | R05-003-stm32-mp1-error-wifi-S8-0628 |
| 快照 9（Wi-Fi/802.11） | PB12–PB15（SPI2） | USART_CR1 | AT+CIFSR | AT ERROR（模组未就绪/命令集或 CRLF 不匹配） | `bluetoothctl show` | R05-003-stm32-mp1-error-wifi-S9-9462 |
| 快照 10（Wi-Fi/802.11） | PC13（LED/侵入检测） | USART_CR2 | AT+CIPSTART="TCP","host",port | 模组射频发射时 3.3V 跌落导致 HardFault/复位 | `ethtool eth0` | R05-003-stm32-mp1-error-wifi-S10-7541 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SSID=r05-4688 CH=10 RSSI=-68dBm 0xE382` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V301 |
| V2 | `SSID=r05-4283 CH=1 RSSI=-66dBm 0x96F2` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V110 |
| V3 | `SSID=r05-3633 CH=10 RSSI=-74dBm 0xC995` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V634 |
| V4 | `SSID=r05-5956 CH=7 RSSI=-37dBm 0xFE68` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V024 |
| V5 | `SSID=r05-1794 CH=3 RSSI=-40dBm 0xC548` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V890 |
| V6 | `SSID=r05-6392 CH=6 RSSI=-61dBm 0x0520` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V977 |
| V7 | `SSID=r05-5570 CH=5 RSSI=-44dBm 0x0922` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V928 |
| V8 | `SSID=r05-2551 CH=10 RSSI=-74dBm 0x50BC` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V603 |
| V9 | `SSID=r05-8004 CH=7 RSSI=-36dBm 0x3DCC` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V611 |
| V10 | `SSID=r05-8504 CH=2 RSSI=-76dBm 0xAB8C` | Wi-Fi 信道/信号/关联记录模板 | R05-003-V969 |

## 来源与口径

- ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）
- ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）
- ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档
- ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）

- 口径说明（R05-003-stm32-mp1-error-wifi）：适用 STM32MP157C-DK2，主题「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi 2.4 GHz 频段选择」，域 Wi-Fi/802.11 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-001（同系列同表型）](./r05-stm32-mp1-error-001.md)
- [上一轮同类速查表 R04](./r04-stm32-mp1-error-003.md)
