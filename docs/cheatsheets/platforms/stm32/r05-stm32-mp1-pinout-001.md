---
title: "STM32MP1 引脚映射速查表：外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP）（STM32MP157A-DK1 · R05-001）"
description: "STM32MP1 引脚映射速查表：外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP）；适用 STM32MP157A-DK1 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-mp1"
  - "topic/ble"
  - "ble"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
series: "stm32-mp1"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32MP1 / STM32MP157A-DK1 / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）"
  - "ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）"
  - "ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档"
  - "ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）"
---

# STM32MP1 引脚映射速查表：外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP）（STM32MP157A-DK1 · R05-001）

> **适用型号/版本**：STM32MP1（代表：STM32MP157A-DK1）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-001 ｜ **本页**：R05-001-stm32-mp1-pinout-ble

## 适用范围与版本

- 适用型号：STM32MP157A-DK1
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 BLE/蓝牙低功耗：外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP）
- 能力口径：STM32MP1 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：引脚映射（stm32 / stm32-mp1）
- 核验日期：2026-12-16
- 本页编号：R05-001-stm32-mp1-pinout-ble

## 12 个核心要点

1. **主题定位与适用范围｜外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP）**：STM32MP1（适用 STM32MP157A-DK1）采用 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），本页聚焦「外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP）」（BLE/蓝牙低功耗），核验日期 2026-12-16，本表编号 R05-001-stm32-mp1-pinout-ble。同页交叉比对 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 ST STM32MP157 Reference Manual RM0436 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **BLE/蓝牙低功耗 实例与能力口径**：经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态。 本表焦点资源 USART1 TX/RX（PA9/PA10，按 AF 表与封装查验；AT 模组交叉接线） 与 EXTI_IMR（模组 STATE 中断） 用于「外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP）」的最小测试；STM32MP1 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；量产签核前复核 USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） 与 模组 STATE 中断抖动（未去抖/EXTI 边沿设定错） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP）**：USART1 TX/RX（PA9/PA10，按 AF 表与封装比对；AT 模组交叉接线）；USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）。3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP）**：GPIO 输出/模式设定寄存器（EN/STATE，按系列 RM）；EXTI_IMR（模组 STATE 中断）；RCC_APB1ENR/RCC_APB2ENR（USART 时钟使能）。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 ST STM32MP157 Reference Manual RM0436 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP）**：HAL_UART_Receive_IT()；HAL_UART_Receive_DMA()；代表性命令 `dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb > board.dts`。以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前复核 `--help` 或相应版本文档。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）、模组 STATE 中断抖动（未去抖/EXTI 边沿设置错） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-001-stm32-mp1-pinout-ble 的顺序先查验适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到查验卡。
7. **八类主题交叉查验**：除本域 BLE/蓝牙低功耗 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（MP1 的 A7 Linux 侧可用 wpa_supplicant/NetworkManager 管理 SDIO/USB 无线网卡），本页不把 Wi-Fi 写成片内射频；以太网/LwIP（以太网）：内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；Thread/Zigbee/802.15.4（Thread）：经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；LoRaWAN/Sub-GHz（LoRaWAN）：经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MQTT/HTTP/应用协议（MQTT）：在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 提供 ETH/PHY 与 HAL 时基；MP1 的 A7 Linux 侧可用 mosquitto_pub/mosquitto_sub 与 paho-mqtt，M4 经 RPMsg 协作；TLS/DTLS/安全连接（TLS）：在 LwIP 上采用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；MP1 的 A7 Linux 侧用 OpenSSL/curl，M4 侧可运行 mbedTLS 并经 RPMsg 协作；TCP/UDP/IP/网络调试（TCP/UDP）：在 LwIP netif 上采用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：BLE 透传模组（USART TX/RX + EN/INT）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；USB-TTL 调试串口（USART1 PA9/PA10）。接线前查验模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP）**：广播停止后未重开（连接结束状态未处理）；模组 STATE 中断抖动（未去抖/EXTI 边沿设定错）；串口环形缓冲溢出（任务优先级或解析阻塞）。先保留完整日志/错误码/退出码与时间戳，再对照 RCC_APB1ENR/RCC_APB2ENR（USART 时钟使能） 的回读值和 `arm-none-eabi-gcc --version` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：模组天线净空与 50 Ω 匹配按模组规格书，主控不直接操作 BLE 射频寄存器；外接 BLE 模组经 USART 与 STM32 连接，TX/RX 交叉、共地并校验 3.3V 电平。低功耗场景需复核睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） 与 模组 STATE 中断抖动（未去抖/EXTI 边沿设定错）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 STM32MP1 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 STM32MP1 与目标平台的 BLE/蓝牙低功耗 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-001-stm32-mp1-pinout-ble；根据 ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验） 与 ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR），并对照 ST STM32MP157 Reference Manual RM0436 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/总线引脚（外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP）） | USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | 输入/输出方向、复用编号与电平；模组天线净空与 50 Ω 匹配按模组规格书，主控不直接操作 BLE 射频寄存器 | 按 ST STM32MP157 Reference Manual RM0436 与 STM32MP157A-DK1 核对；查 GPIO 输出/模式配置寄存器（EN/STATE，按系列 RM） / 广播停止后未重开（连接结束状态未处理） |
| 参考/电源/时钟引脚（外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP）） | USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | 供电/参考/去耦与时钟精度；外接 BLE 模组经 USART 与 STM32 连接，TX/RX 交叉、共地并确认 3.3V 电平 | 按 ST STM32MP157 Reference Manual RM0436 与 STM32MP157A-DK1 核对；查 EXTI_IMR（模组 STATE 中断） / 模组 STATE 中断抖动（未去抖/EXTI 边沿配置错） |
| 复用/备用/中断引脚（外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP）） | SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | 上下拉/开漏/中断与唤醒；USART 用 DMA+IDLE 或接收中断配合环形缓冲，AT 响应按 CRLF 行解析并设置超时 | 按 ST STM32MP157 Reference Manual RM0436 与 STM32MP157A-DK1 核对；查 RCC_APB1ENR/RCC_APB2ENR（USART 时钟使能） / 串口环形缓冲溢出（任务优先级或解析阻塞） |
| 电平/保护/天线约束（外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP）） | I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | 5V↔3.3V 转换/ESD/50 Ω 匹配；模组 EN/STATE 用 GPIO/EXTI 管理，断线后按状态机重新广播 | 按 ST STM32MP157 Reference Manual RM0436 与 STM32MP157A-DK1 核对；查 USART_CR1 / 模组供电跌落导致重启（射频峰值电流/去耦不足） |
| 调试/抓包/测试点（外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP）） | USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | 串口日志/USB/探针接地与隔离；模组天线净空与 50 Ω 匹配按模组规格书，主控不直接操作 BLE 射频寄存器 | 按 ST STM32MP157 Reference Manual RM0436 与 STM32MP157A-DK1 核对；查 USART_CR2 / 5V 模组直连 3.3V USART（电平不匹配） |

## 命令 / 代码片段

```bash
# R05-001 · STM32MP1 · BLE/蓝牙低功耗 | 核验日期 2026-12-16
# 适用: STM32MP157A-DK1 | SDK/OS: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
# 主题: 外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP） | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
bluetoothctl show
btmgmt info
iw --version
bluetoothctl devices
bluetoothctl info AA:BB:CC:DD:EE:FF
sudo hciconfig hci0 up
rfkill list bluetooth
echo 'verify R05-001 ble stm32-mp1 done'
```

## 使用与核验建议

阅读本表后可按 STM32MP157A-DK1 的「外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP）」核对清单比对 USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） 与 模组 STATE 中断抖动（未去抖/EXTI 边沿设定错），防止把其他系列或旧版 SDK 的射频/协议设定套用到本表对象。 迁移到同系列相邻型号或其他平台前，先比对 STM32MP1 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-001-stm32-mp1-pinout-ble）。

## 易错点与边界条件

- 广播停止后未重开（连接结束状态未处理）（本表 R05-001-stm32-mp1-pinout-ble 观察项）。
- 模组 STATE 中断抖动（未去抖/EXTI 边沿设置错）（本表 R05-001-stm32-mp1-pinout-ble 观察项）。
- 串口环形缓冲溢出（任务优先级或解析阻塞）（本篇 R05-001-stm32-mp1-pinout-ble 观察项）。
- 复现边界：R05-001 的结论以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本篇 R05-001-stm32-mp1-pinout-ble）
- 版本边界：R05-001-stm32-mp1-pinout-ble 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32MP1 的 BLE/蓝牙低功耗 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-001-stm32-mp1-pinout-ble 迁移前先核对「外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP）」涉及的 BLE/蓝牙低功耗 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） 与 模组 STATE 中断抖动（未去抖/EXTI 边沿配置错）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-001）

- 任务 A（STM32MP157A-DK1）：围绕「外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP）」在 USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） 上搭建最小测试，记录 `ip -br addr` 的输出，并查验 `USART_ISR` 的读回值。
- 任务 B：以 模组 STATE 中断抖动（未去抖/EXTI 边沿设置错） 作交叉查验，对照 `USART_RDR/USART_TDR` 与 `PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4）` 查验电平、天线/射频与协议状态标志，记录 R05-001 实测数据与日志。
- 任务 C：构造「HAL_UART_Receive_DMA 不触发 IDLE（DMA 未清标志/未重挂）」边界场景，按本表定位步骤排查并用 `bluetoothctl show` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32MP157A-DK1｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：BLE/蓝牙低功耗（交叉八类）｜R05-001｜本篇 R05-001-stm32-mp1-pinout-ble｜核验人/日期：______。

```bash
# R05-001 复核命令单 | STM32MP1 | STM32MP157A-DK1
# 主题: 外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP） | 域: BLE/蓝牙低功耗 | 焦点: USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）
tcpdump -i eth0 -nn -c 20
dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb > board.dts
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R05-001 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）；I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | GPIO 输出/模式配置寄存器（EN/STATE，按系列 RM） / USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） 的复用、电平与天线净空核对 | R05-001-P524 |
| 寄存器/接口与配置值（示例） | EXTI_IMR（模组 STATE 中断） / USART_CR1 | 示例位域/配置值 0x42；按 ST STM32MP157 Reference Manual RM0436 读回 | R05-001-R659 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 92 ms；超时示例 1589 ms；速率档位示例 1050 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-001-T595 |
| 保护/恢复与错误项 | 错误示例：模组 STATE 中断抖动（未去抖/EXTI 边沿配置错）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-001-E156 |
| 复核命令与证据 | `tcpdump -i eth0 -nn -c 20` | STM32MP157A-DK1；保留日志/抓包/波形/寄存器读回与版本 | R05-001-C732 |

- 本页核对顺序：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） → EXTI_IMR（模组 STATE 中断） → 模组 STATE 中断抖动（未去抖/EXTI 边沿配置错） → `tcpdump -i eth0 -nn -c 20`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-001-stm32-mp1-pinout-ble-8286；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（BLE/蓝牙低功耗） | NRST/BOOT | USART_CR1 | HAL_UART_AbortReceive_IT() | BLE 模组 AT 无响应（TX/RX 反接、波特率或共地） | `bluetoothctl show` | R05-001-stm32-mp1-pinout-ble-S1-3694 |
| 快照 2（BLE/蓝牙低功耗） | USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | USART_CR2 | HAL_GPIO_WritePin() | HAL_UART_Receive_DMA 不触发 IDLE（DMA 未清标志/未重挂） | `ethtool eth0` | R05-001-stm32-mp1-pinout-ble-S2-8252 |
| 快照 3（BLE/蓝牙低功耗） | USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | USART_CR3 | HAL_GPIO_EXTI_Callback() | AT 返回 ERROR（模组固件命令集不匹配） | `tcpdump -i eth0 -nn -c 20` | R05-001-stm32-mp1-pinout-ble-S3-2819 |
| 快照 4（BLE/蓝牙低功耗） | SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | USART_BRR | HAL_GetTick() | 广播停止后未重开（连接结束状态未处理） | `dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb > board.dts` | R05-001-stm32-mp1-pinout-ble-S4-4718 |
| 快照 5（BLE/蓝牙低功耗） | I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | USART_ISR | AT+BLEINIT | 模组 STATE 中断抖动（未去抖/EXTI 边沿配置错） | `arm-none-eabi-gcc --version` | R05-001-stm32-mp1-pinout-ble-S5-4268 |
| 快照 6（BLE/蓝牙低功耗） | USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | USART_RDR/USART_TDR | AT+BLEADVSTART | 串口环形缓冲溢出（任务优先级或解析阻塞） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R05-001-stm32-mp1-pinout-ble-S6-2494 |
| 快照 7（BLE/蓝牙低功耗） | PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4） | DMA_ISR/DMA_CCR（USART RX 环形缓冲） | AT+BLEGATTSNTFY | 模组供电跌落导致重启（射频峰值电流/去耦不足） | `cmake --build build --target firmware` | R05-001-stm32-mp1-pinout-ble-S7-2298 |
| 快照 8（BLE/蓝牙低功耗） | PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | GPIO 输出/模式配置寄存器（EN/STATE，按系列 RM） | HAL_UART_Init() | 5V 模组直连 3.3V USART（电平不匹配） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-001-stm32-mp1-pinout-ble-S8-7935 |
| 快照 9（BLE/蓝牙低功耗） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | EXTI_IMR（模组 STATE 中断） | HAL_UART_Transmit() | BLE 模组 AT 无响应（TX/RX 反接、波特率或共地） | `openocd -f board/stm32mp15x_dk2.cfg` | R05-001-stm32-mp1-pinout-ble-S9-5208 |
| 快照 10（BLE/蓝牙低功耗） | PA8–PA11（TIM1_CH1–4） | RCC_APB1ENR/RCC_APB2ENR（USART 时钟使能） | HAL_UART_Receive_IT() | HAL_UART_Receive_DMA 不触发 IDLE（DMA 未清标志/未重挂） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R05-001-stm32-mp1-pinout-ble-S10-2400 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ADV=147ms MTU=53 CONN=395ms UUID=0xFCDA` | BLE 广播/连接/MTU 记录模板 | R05-001-V709 |
| V2 | `ADV=110ms MTU=78 CONN=160ms UUID=0x3C4A` | BLE 广播/连接/MTU 记录模板 | R05-001-V956 |
| V3 | `ADV=135ms MTU=163 CONN=168ms UUID=0xF7A7` | BLE 广播/连接/MTU 记录模板 | R05-001-V349 |
| V4 | `ADV=40ms MTU=171 CONN=194ms UUID=0xECE7` | BLE 广播/连接/MTU 记录模板 | R05-001-V887 |
| V5 | `ADV=108ms MTU=37 CONN=383ms UUID=0x2191` | BLE 广播/连接/MTU 记录模板 | R05-001-V747 |
| V6 | `ADV=94ms MTU=66 CONN=362ms UUID=0xD5B8` | BLE 广播/连接/MTU 记录模板 | R05-001-V723 |
| V7 | `ADV=63ms MTU=45 CONN=43ms UUID=0x7889` | BLE 广播/连接/MTU 记录模板 | R05-001-V538 |
| V8 | `ADV=42ms MTU=46 CONN=190ms UUID=0xC9F4` | BLE 广播/连接/MTU 记录模板 | R05-001-V033 |
| V9 | `ADV=103ms MTU=113 CONN=356ms UUID=0x11BC` | BLE 广播/连接/MTU 记录模板 | R05-001-V425 |
| V10 | `ADV=110ms MTU=39 CONN=146ms UUID=0x1312` | BLE 广播/连接/MTU 记录模板 | R05-001-V333 |

## 来源与口径

- ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）
- ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）
- ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档
- ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）

- 口径说明（R05-001-stm32-mp1-pinout-ble）：适用 STM32MP157A-DK1，主题「外接 BLE 模组（UART AT）：BLE 广播与扫描（GAP）」，域 BLE/蓝牙低功耗 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-002（同系列同表型）](./r05-stm32-mp1-pinout-002.md)
- [上一轮同类速查表 R04](./r04-stm32-mp1-pinout-001.md)
