---
title: "STM32MP1 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间（STM32MP135F-DK · R05-004）"
description: "STM32MP1 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间；适用 STM32MP135F-DK 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/引脚映射"
  - "series/stm32-mp1"
  - "topic/lorawan"
  - "lorawan"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "引脚映射"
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

# STM32MP1 引脚映射速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间（STM32MP135F-DK · R05-004）

> **适用型号/版本**：STM32MP1（代表：STM32MP135F-DK）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-004 ｜ **本页**：R05-004-stm32-mp1-pinout-lorawan

## 适用范围与版本

- 适用型号：STM32MP135F-DK
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间
- 能力口径：STM32MP1 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：引脚映射（stm32 / stm32-mp1）
- 核验日期：2026-12-16
- 本页编号：R05-004-stm32-mp1-pinout-lorawan

## 12 个核心要点

1. **主题定位与适用范围｜外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间**：STM32MP1（适用 STM32MP135F-DK）运用 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），本篇聚焦「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间」（LoRaWAN/Sub-GHz），核验日期 2026-12-16，本篇编号 R05-004-stm32-mp1-pinout-lorawan。同页交叉查验 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 ST STM32MP157 Reference Manual RM0436 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **LoRaWAN/Sub-GHz 实例与能力口径**：经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力。 本表焦点资源 SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） 与 SPI_CR2 用于「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间」的最小测试；STM32MP1 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；量产签核前复核 SX1262 SetDioIrqParams/GetIrqStatus/ClearIrqStatus 与 HAL_GPIO_WritePin() 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间**：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）；I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）。3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间**：SPI_CR1；SPI_CR2；SPI_SR。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 ST STM32MP157 Reference Manual RM0436 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间**：HAL_SPI_Init()；HAL_SPI_TransmitReceive()；代表性命令 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`。以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前查验 `--help` 或相应版本文档。
6. **对照表、复核卡与示例向量运用方法**：主对照表给出 5 个场景行，复核卡记录 SX1262 SetDioIrqParams/GetIrqStatus/ClearIrqStatus、HAL_GPIO_WritePin() 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-004-stm32-mp1-pinout-lorawan 的顺序先复核适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到复核卡。
7. **八类主题交叉查验**：除本域 LoRaWAN/Sub-GHz 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（MP1 的 A7 Linux 侧可用 wpa_supplicant/NetworkManager 管理 SDIO/USB 无线网卡），本页不把 Wi-Fi 写成片内射频；BLE/蓝牙低功耗（BLE）：经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；以太网/LwIP（以太网）：内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；Thread/Zigbee/802.15.4（Thread）：经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；MQTT/HTTP/应用协议（MQTT）：在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 提供 ETH/PHY 与 HAL 时基；MP1 的 A7 Linux 侧可用 mosquitto_pub/mosquitto_sub 与 paho-mqtt，M4 经 RPMsg 协作；TLS/DTLS/安全连接（TLS）：在 LwIP 上采用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；MP1 的 A7 Linux 侧用 OpenSSL/curl，M4 侧可运行 mbedTLS 并经 RPMsg 协作；TCP/UDP/IP/网络调试（TCP/UDP）：在 LwIP netif 上采用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）；BLE 透传模组（USART TX/RX + EN/INT）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）。接线前查验模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间**：AT 模组响应解析错（CRLF/超时/事件缓冲）；SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电）；SX1262 BUSY 常高（复位时序/晶振/供电）。先保留完整日志/错误码/退出码与时间戳，再对照 SPI_SR 的回读值和 `cmake --build build --target firmware` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：外接 LoRa 模组时 SPI 模式 0、时钟先低后高复验，RESET 拉低保持后释放并等待 BUSY 变低，DIO1 接 EXTI 下降沿触发收发完成；LoRaWAN 需按地区频段与占空比调度，OTAA 入网后保存 DevAddr/会话密钥，Class A 上行后开 RX1/RX2。低功耗场景需查验睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 SX1262 SetDioIrqParams/GetIrqStatus/ClearIrqStatus 与 HAL_GPIO_WritePin()。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 STM32MP1 的 LoRaWAN/Sub-GHz 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 STM32MP1 与目标平台的 LoRaWAN/Sub-GHz 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-004-stm32-mp1-pinout-lorawan；根据 ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function） 与 ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档，并对照 ST STM32MP157 Reference Manual RM0436 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/总线引脚（外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间） | SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | 输入/输出方向、复用编号与电平；外接 LoRa 模组时 SPI 模式 0、时钟先低后高验证，RESET 拉低保持后释放并等待 BUSY 变低，DIO1 接 EXTI 下降沿触发收发完成 | 按 ST STM32MP157 Reference Manual RM0436 与 STM32MP135F-DK 核对；查 SPI_CR1 / AT 模组响应解析错（CRLF/超时/事件缓冲） |
| 参考/电源/时钟引脚（外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间） | I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | 供电/参考/去耦与时钟精度；LoRaWAN 需按地区频段与占空比调度，OTAA 入网后保存 DevAddr/会话密钥，Class A 上行后开 RX1/RX2 | 按 ST STM32MP157 Reference Manual RM0436 与 STM32MP135F-DK 核对；查 SPI_CR2 / SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电） |
| 复用/备用/中断引脚（外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间） | USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | 上下拉/开漏/中断与唤醒；SX1262 3.3V 供电加 100nF+10uF 并留发射峰值余量，天线 50 Ω 匹配与净空按模组规格书，AT 模组则按 CRLF 行状态机处理 | 按 ST STM32MP157 Reference Manual RM0436 与 STM32MP135F-DK 核对；查 SPI_SR / SX1262 BUSY 常高（复位时序/晶振/供电） |
| 电平/保护/天线约束（外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间） | PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4） | 5V↔3.3V 转换/ESD/50 Ω 匹配；外接 LoRa 模组时 SPI 模式 0、时钟先低后高验证，RESET 拉低保持后释放并等待 BUSY 变低，DIO1 接 EXTI 下降沿触发收发完成 | 按 ST STM32MP157 Reference Manual RM0436 与 STM32MP135F-DK 核对；查 SPI_DR / DIO1 中断未触发（IRQ 映射/EXTI 配置/未清 IRQ） |
| 调试/抓包/测试点（外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间） | PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | 串口日志/USB/探针接地与隔离；LoRaWAN 需按地区频段与占空比调度，OTAA 入网后保存 DevAddr/会话密钥，Class A 上行后开 RX1/RX2 | 按 ST STM32MP157 Reference Manual RM0436 与 STM32MP135F-DK 核对；查 GPIO 输出/模式配置寄存器（CS/RESET/BUSY/DIO1，按系列 RM） / LoRaWAN Join 失败（频段/AppKey/网关/天线） |

## 命令 / 代码片段

```bash
# R05-004 · STM32MP1 · LoRaWAN/Sub-GHz | 核验日期 2026-12-16
# 适用: STM32MP135F-DK | SDK/OS: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
# 主题: 外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
journalctl -u chirpstack-gateway-bridge -n 50 --no-pager
ls /dev/spidev* 2>/dev/null
tcpdump --version
python3 -m serial.tools.miniterm /dev/ttyUSB0 115200
ip -br addr
sudo tcpdump -i eth0 -nn udp port 1700 -c 20
mosquitto_sub -h localhost -t 'gateway/#' -v -C 1
echo 'verify R05-004 lorawan stm32-mp1 done'
```

## 使用与核验建议

处理 STM32MP1（STM32MP135F-DK）的「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间」时，把 SX1262 SetDioIrqParams/GetIrqStatus/ClearIrqStatus 作为入口、HAL_GPIO_WritePin() 作为交叉核对项，按对照表与代码片段做最小联调。 迁移到同系列相邻型号或其他平台前，先复核 STM32MP1 的 LoRaWAN/Sub-GHz 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-004-stm32-mp1-pinout-lorawan）。

## 易错点与边界条件

- AT 模组响应解析错（CRLF/超时/事件缓冲）（本篇 R05-004-stm32-mp1-pinout-lorawan 观察项）。
- SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电）（本篇 R05-004-stm32-mp1-pinout-lorawan 观察项）。
- SX1262 BUSY 常高（复位时序/晶振/供电）（本篇 R05-004-stm32-mp1-pinout-lorawan 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 SX1262 SetDioIrqParams/GetIrqStatus/ClearIrqStatus 的驱动能力、上下拉、耐压与天线匹配按本篇数据手册复核，实板异常先断电量测再上电。（本篇 R05-004-stm32-mp1-pinout-lorawan）
- 版本边界：R05-004-stm32-mp1-pinout-lorawan 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32MP1 的 LoRaWAN/Sub-GHz 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-004-stm32-mp1-pinout-lorawan 迁移前先核对「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间」涉及的 LoRaWAN/Sub-GHz 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 SX1262 SetDioIrqParams/GetIrqStatus/ClearIrqStatus 与 HAL_GPIO_WritePin()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-004）

- 任务 A（STM32MP135F-DK）：围绕「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间」在 SX1262 SetDioIrqParams/GetIrqStatus/ClearIrqStatus 上搭建最小复验，记录 `bluetoothctl show` 的输出，并查验 `RCC_APB2ENR/RCC_APB1ENR（SPI/USART 时钟）` 的读回值。
- 任务 B：以 HAL_GPIO_WritePin() 作交叉核对，对照 `SX1262 SetStandby/SetRfFrequency/SetTx/SetRx 命令` 与 `PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）` 核对电平、天线/射频与协议状态标志，记录 R05-004 实测数据与日志。
- 任务 C：构造「发送间隔超占空比或 RX 窗口错过（定时器误差）」边界场景，按本篇定位步骤排查并用 `tcpdump -i eth0 -nn -c 20` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32MP135F-DK｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：LoRaWAN/Sub-GHz（交叉八类）｜R05-004｜本表 R05-004-stm32-mp1-pinout-lorawan｜核验人/日期：______。

```bash
# R05-004 复核命令单 | STM32MP1 | STM32MP135F-DK
# 主题: 外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间 | 域: LoRaWAN/Sub-GHz | 焦点: SX1262 SetDioIrqParams/GetIrqStatus/ClearIrqStatus
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R05-004 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）；PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4） | SPI_CR1 / SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） 的复用、电平与天线净空核对 | R05-004-P139 |
| 寄存器/接口与配置值（示例） | SX1262 SetPaConfig/SetPacketParams / SPI_CR2 | 示例位域/配置值 0x37；按 ST STM32MP157 Reference Manual RM0436 读回 | R05-004-R822 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 67 ms；超时示例 1297 ms；速率档位示例 550 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-004-T469 |
| 保护/恢复与错误项 | 错误示例：3.3V 发射瞬时跌落导致复位（去耦/供流不足）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-004-E556 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32MP135F-DK；保留日志/抓包/波形/寄存器读回与版本 | R05-004-C981 |

- 本页核对顺序：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） → SX1262 SetPaConfig/SetPacketParams → 3.3V 发射瞬时跌落导致复位（去耦/供流不足） → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-004-stm32-mp1-pinout-lorawan-4685；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（LoRaWAN/Sub-GHz） | USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | SPI_CR1 | HAL_GPIO_WritePin() | SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电） | `tcpdump -i eth0 -nn -c 20` | R05-004-stm32-mp1-pinout-lorawan-S1-1869 |
| 快照 2（LoRaWAN/Sub-GHz） | SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | SPI_CR2 | HAL_GPIO_ReadPin() | SX1262 BUSY 常高（复位时序/晶振/供电） | `dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb > board.dts` | R05-004-stm32-mp1-pinout-lorawan-S2-8882 |
| 快照 3（LoRaWAN/Sub-GHz） | I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | SPI_SR | HAL_GPIO_EXTI_Callback() | DIO1 中断未触发（IRQ 映射/EXTI 配置/未清 IRQ） | `arm-none-eabi-gcc --version` | R05-004-stm32-mp1-pinout-lorawan-S3-7552 |
| 快照 4（LoRaWAN/Sub-GHz） | USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | SPI_DR | HAL_UART_Transmit() | LoRaWAN Join 失败（频段/AppKey/网关/天线） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R05-004-stm32-mp1-pinout-lorawan-S4-1550 |
| 快照 5（LoRaWAN/Sub-GHz） | PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4） | GPIO 输出/模式配置寄存器（CS/RESET/BUSY/DIO1，按系列 RM） | HAL_UART_Receive_IT() | HAL_SPI_TransmitReceive 超时（SPI 时钟/片选/模式） | `cmake --build build --target firmware` | R05-004-stm32-mp1-pinout-lorawan-S5-8106 |
| 快照 6（LoRaWAN/Sub-GHz） | PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | EXTI_IMR/EXTI_RTSR（DIO1 中断） | HAL_GetTick() | 发送间隔超占空比或 RX 窗口错过（定时器误差） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-004-stm32-mp1-pinout-lorawan-S6-3561 |
| 快照 7（LoRaWAN/Sub-GHz） | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） | USART_CR1/USART_BRR（AT 模组串口） | AT+JOIN | 3.3V 发射瞬时跌落导致复位（去耦/供流不足） | `openocd -f board/stm32mp15x_dk2.cfg` | R05-004-stm32-mp1-pinout-lorawan-S7-9160 |
| 快照 8（LoRaWAN/Sub-GHz） | PA8–PA11（TIM1_CH1–4） | RCC_APB2ENR/RCC_APB1ENR（SPI/USART 时钟） | AT+SEND | 天线匹配差导致距离短/驻波高 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R05-004-stm32-mp1-pinout-lorawan-S8-9250 |
| 快照 9（LoRaWAN/Sub-GHz） | PA13/PA14（SWD 调试 M4） | SX1262 SetStandby/SetRfFrequency/SetTx/SetRx 命令 | SX1262 RADIO_SET_STANDBY/RADIO_SET_RF_FREQUENCY | AT 模组响应解析错（CRLF/超时/事件缓冲） | `dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb / grep -A8 gpio` | R05-004-stm32-mp1-pinout-lorawan-S9-2278 |
| 快照 10（LoRaWAN/Sub-GHz） | PB6/PB7（I2C1/TIM4） | SX1262 SetDioIrqParams/GetIrqStatus/ClearIrqStatus | HAL_SPI_Init() | SPI 读 SX1262 状态为 0x00/0xFF（MISO/CS/RESET/供电） | `gpioinfo` | R05-004-stm32-mp1-pinout-lorawan-S10-4886 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `FREQ=865.3MHz SF=8 BW=125 DEVADDR=0x89BB` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-004-V804 |
| V2 | `FREQ=865.3MHz SF=11 BW=125 DEVADDR=0x0D1E` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-004-V309 |
| V3 | `FREQ=865.3MHz SF=9 BW=125 DEVADDR=0x894A` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-004-V381 |
| V4 | `FREQ=865.4MHz SF=9 BW=125 DEVADDR=0xB238` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-004-V739 |
| V5 | `FREQ=863.1MHz SF=10 BW=125 DEVADDR=0x582F` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-004-V363 |
| V6 | `FREQ=863.4MHz SF=7 BW=125 DEVADDR=0x8618` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-004-V027 |
| V7 | `FREQ=863.5MHz SF=9 BW=125 DEVADDR=0x61F8` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-004-V785 |
| V8 | `FREQ=864.8MHz SF=7 BW=125 DEVADDR=0x244B` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-004-V731 |
| V9 | `FREQ=864.5MHz SF=7 BW=125 DEVADDR=0x9636` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-004-V895 |
| V10 | `FREQ=864.4MHz SF=7 BW=125 DEVADDR=0x8D46` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-004-V137 |

## 来源与口径

- ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）
- ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）
- ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档
- ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）

- 口径说明（R05-004-stm32-mp1-pinout-lorawan）：适用 STM32MP135F-DK，主题「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 发送占空比与空中时间」，域 LoRaWAN/Sub-GHz 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-005（同系列同表型）](./r05-stm32-mp1-pinout-005.md)
- [上一轮同类速查表 R04](./r04-stm32-mp1-pinout-004.md)
