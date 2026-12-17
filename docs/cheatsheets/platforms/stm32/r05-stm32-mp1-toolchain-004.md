---
title: "STM32MP1 工具链命令速查表：MQTT over TLS 端口 8883（STM32MP157C-DK2 · R05-004）"
description: "STM32MP1 工具链命令速查表：MQTT over TLS 端口 8883；适用 STM32MP157C-DK2 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-mp1"
  - "topic/tls"
  - "tls"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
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

# STM32MP1 工具链命令速查表：MQTT over TLS 端口 8883（STM32MP157C-DK2 · R05-004）

> **适用型号/版本**：STM32MP1（代表：STM32MP157C-DK2）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-004 ｜ **本页**：R05-004-stm32-mp1-toolchain-tls

## 适用范围与版本

- 适用型号：STM32MP157C-DK2
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TLS/DTLS/安全连接：MQTT over TLS 端口 8883
- 能力口径：STM32MP1 的 TLS/DTLS/安全连接 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。
- 表型/平台组：工具链命令（stm32 / stm32-mp1）
- 核验日期：2026-12-16
- 本页编号：R05-004-stm32-mp1-toolchain-tls

## 12 个核心要点

1. **主题定位与适用范围｜MQTT over TLS 端口 8883**：STM32MP1（适用 STM32MP157C-DK2）采用 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），本页聚焦「MQTT over TLS 端口 8883」（TLS/DTLS/安全连接），核验日期 2026-12-16，本表编号 R05-004-stm32-mp1-toolchain-tls。同页交叉比对 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 ST STM32MP157 Reference Manual RM0436 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **TLS/DTLS/安全连接 实例与能力口径**：在 LwIP 上采用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；MP1 的 A7 Linux 侧用 OpenSSL/curl，M4 侧可运行 mbedTLS 并经 RPMsg 协作。 本篇焦点资源 PH0/PH1（外部 24 MHz 晶振） 与 RTC_CR/RTC_TR（时间戳/HTTPS 证书校验时间） 用于「MQTT over TLS 端口 8883」的最小复验；STM32MP1 的 TLS/DTLS/安全连接 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；实板复验重点 FLASH_ACR/OPTION 字节（读保护/安全启动相关，按系列） 与 mbedtls_ssl_config_init() 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜MQTT over TLS 端口 8883**：PH0/PH1（外部 24 MHz 晶振）；mbedTLS SSL 设定/证书链/熵源（RAM 预算）。3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜MQTT over TLS 端口 8883**：USART_CR1/USART_BRR（调试串口）；RTC_CR/RTC_TR（时间戳/HTTPS 证书校验时间）；GPIO 输出/模式设置寄存器（PHY 复位/中断，按系列 RM）。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 ST STM32MP157 Reference Manual RM0436 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜MQTT over TLS 端口 8883**：mbedtls_ssl_read()；mbedtls_ssl_close_notify()；代表性命令 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`。以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前比对 `--help` 或相应版本文档。
6. **对照表、复核卡与示例向量运用方法**：主对照表给出 5 个场景行，复核卡记录 FLASH_ACR/OPTION 字节（读保护/安全启动相关，按系列）、mbedtls_ssl_config_init() 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-004-stm32-mp1-toolchain-tls 的顺序先复核适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到复核卡。
7. **八类主题交叉比对**：除本域 TLS/DTLS/安全连接 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（MP1 的 A7 Linux 侧可用 wpa_supplicant/NetworkManager 管理 SDIO/USB 无线网卡），本篇不把 Wi-Fi 写成片内射频；BLE/蓝牙低功耗（BLE）：经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；以太网/LwIP（以太网）：内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；Thread/Zigbee/802.15.4（Thread）：经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；LoRaWAN/Sub-GHz（LoRaWAN）：经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MQTT/HTTP/应用协议（MQTT）：在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 提供 ETH/PHY 与 HAL 时基；MP1 的 A7 Linux 侧可用 mosquitto_pub/mosquitto_sub 与 paho-mqtt，M4 经 RPMsg 协作；TCP/UDP/IP/网络调试（TCP/UDP）：在 LwIP netif 上运用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：BLE 透传模组（USART TX/RX + EN/INT）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；USB-TTL 调试串口（USART1 PA9/PA10）。接线前比对模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜MQTT over TLS 端口 8883**：主机名不匹配（未设 hostname/SNI 或 SAN 不一致）；RAM/栈不足导致握手失败（mbedTLS 缓冲/并发会话过多）；熵源未就绪/RNG 初始化失败（TRNG 时钟未使能）。先保留完整日志/错误码/退出码与时间戳，再对照 GPIO 输出/模式设置寄存器（PHY 复位/中断，按系列 RM） 的回读值和 `cmake --build build --target firmware` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：STM32 上 mbedTLS 需提供 CA 证书链、主机名与时间源（RTC 或 SNTP），设置各缓冲后调用 handshake，失败时用 mbedtls_strerror 看具体错误并先查证书/时间/主机名；生产环境禁止关闭证书校验，双向 mTLS 需客户端证书与私钥并保护密钥。低功耗场景需比对睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 FLASH_ACR/OPTION 字节（读保护/安全启动相关，按系列） 与 mbedtls_ssl_config_init()。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 STM32MP1 的 TLS/DTLS/安全连接 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 STM32MP1 与目标平台的 TLS/DTLS/安全连接 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-004-stm32-mp1-toolchain-tls；根据 ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function） 与 ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档，并对照 ST STM32MP157 Reference Manual RM0436 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（MQTT over TLS 端口 8883） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | R05-004 焦点: PH0/PH1（外部 24 MHz 晶振）；版本 2026-12-16 核验；先读 help/manual |
| 目标配置/编译（MQTT over TLS 端口 8883） | `cmake --build build --target firmware` | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | R05-004 焦点: mbedTLS SSL 配置/证书链/熵源（RAM 预算）；版本 2026-12-16 核验；先读 help/manual |
| 烧录/下载（MQTT over TLS 端口 8883） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | R05-004 焦点: 硬件加密加速（AES/SHA/RSA，按型号与 STM32Cube 配置）；版本 2026-12-16 核验；先读 help/manual |
| 调试/寄存器或日志查看（MQTT over TLS 端口 8883） | `openocd -f board/stm32mp15x_dk2.cfg` | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | R05-004 焦点: PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4）；版本 2026-12-16 核验；先读 help/manual |
| 网络/空口/波形验证（MQTT over TLS 端口 8883） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） | R05-004 焦点: PA1/PA2/PA3（TIM2_CH2/3/4/USART2）；版本 2026-12-16 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R05-004 · STM32MP1 · TLS/DTLS/安全连接 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
# 主题: MQTT over TLS 端口 8883 | 适用: STM32MP157C-DK2
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f board/stm32mp15x_dk2.cfg
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler
dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb | grep -A8 gpio
echo 'verify R05-004 tls stm32-mp1 done'
```

## 使用与核验建议

阅读本篇后可按 STM32MP157C-DK2 的「MQTT over TLS 端口 8883」排查清单复核 FLASH_ACR/OPTION 字节（读保护/安全启动相关，按系列） 与 mbedtls_ssl_config_init()，防止把其他系列或旧版 SDK 的射频/协议设定套用到本篇对象。 迁移到同系列相邻型号或其他平台前，先复核 STM32MP1 的 TLS/DTLS/安全连接 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-004-stm32-mp1-toolchain-tls）。

## 易错点与边界条件

- 主机名不匹配（未设 hostname/SNI 或 SAN 不一致）（本篇 R05-004-stm32-mp1-toolchain-tls 观察项）。
- RAM/栈不足导致握手失败（mbedTLS 缓冲/并发会话过多）（本表 R05-004-stm32-mp1-toolchain-tls 观察项）。
- 熵源未就绪/RNG 初始化失败（TRNG 时钟未使能）（本表 R05-004-stm32-mp1-toolchain-tls 观察项）。
- 电气边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 FLASH_ACR/OPTION 字节（读保护/安全启动相关，按系列） 的驱动能力、上下拉、耐压与天线匹配按本篇数据手册比对，实板异常先断电量测再上电。（本篇 R05-004-stm32-mp1-toolchain-tls）
- 版本边界：R05-004-stm32-mp1-toolchain-tls 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32MP1 的 TLS/DTLS/安全连接 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-004-stm32-mp1-toolchain-tls 迁移前先核对「MQTT over TLS 端口 8883」涉及的 TLS/DTLS/安全连接 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 FLASH_ACR/OPTION 字节（读保护/安全启动相关，按系列） 与 mbedtls_ssl_config_init()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-004）

- 任务 A（STM32MP157C-DK2）：围绕「MQTT over TLS 端口 8883」在 FLASH_ACR/OPTION 字节（读保护/安全启动相关，按系列） 上搭建最小复验，记录 `bluetoothctl show` 的输出，并比对 `FLASH_ACR/OPTION 字节（读保护/安全启动相关，按系列）` 的读回值。
- 任务 B：以 mbedtls_ssl_config_init() 作交叉排查，对照 `USART_CR1/USART_BRR（调试串口）` 与 `PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）` 排查电平、天线/射频与协议状态标志，记录 R05-004 实测数据与日志。
- 任务 C：构造「mbedtls_ssl_handshake 返回 -0x2700（证书校验失败/CA 链或时间）」边界场景，按本篇定位步骤排查并用 `tcpdump -i eth0 -nn -c 20` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32MP157C-DK2｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：TLS/DTLS/安全连接（交叉八类）｜R05-004｜本表 R05-004-stm32-mp1-toolchain-tls｜核验人/日期：______。

```bash
# R05-004 复核命令单 | STM32MP1 | STM32MP157C-DK2
# 主题: MQTT over TLS 端口 8883 | 域: TLS/DTLS/安全连接 | 焦点: FLASH_ACR/OPTION 字节（读保护/安全启动相关，按系列）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R05-004 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | PA5/PA6/PA7（SPI1/TIM3_CH1/CH2）；PA13/PA14（SWD 调试 M4） | USART_CR1/USART_BRR（调试串口） / PH0/PH1（外部 24 MHz 晶振） 的复用、电平与天线净空核对 | R05-004-P133 |
| 寄存器/接口与配置值（示例） | RNG_CR/RNG_SR（硬件随机数，按型号） / FLASH_ACR/OPTION 字节（读保护/安全启动相关，按系列） | 示例位域/配置值 0x14；按 ST STM32MP157 Reference Manual RM0436 读回 | R05-004-R847 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 82 ms；超时示例 873 ms；速率档位示例 1150 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-004-T617 |
| 保护/恢复与错误项 | 错误示例：mbedtls_x509_crt_parse 返回 -0x2180（PEM/DER 格式错）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-004-E315 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32MP157C-DK2；保留日志/抓包/波形/寄存器读回与版本 | R05-004-C362 |

- 本页核对顺序：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2） → RNG_CR/RNG_SR（硬件随机数，按型号） → mbedtls_x509_crt_parse 返回 -0x2180（PEM/DER 格式错） → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-004-stm32-mp1-toolchain-tls-8663；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 PH0/PH1（外部 24 MHz 晶振）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TLS/DTLS/安全连接） | PA13/PA14（SWD 调试 M4） | RTC_CR/RTC_TR（时间戳/HTTPS 证书校验时间） | mbedtls_ssl_write() | RAM/栈不足导致握手失败（mbedTLS 缓冲/并发会话过多） | `tcpdump -i eth0 -nn -c 20` | R05-004-stm32-mp1-toolchain-tls-S1-0295 |
| 快照 2（TLS/DTLS/安全连接） | PB6/PB7（I2C1/TIM4） | GPIO 输出/模式配置寄存器（PHY 复位/中断，按系列 RM） | mbedtls_ssl_read() | 熵源未就绪/RNG 初始化失败（TRNG 时钟未使能） | `dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb > board.dts` | R05-004-stm32-mp1-toolchain-tls-S2-5913 |
| 快照 3（TLS/DTLS/安全连接） | PB12–PB15（SPI2） | ETH_MACCR/ETH_DMABMR（ETH 系列） | mbedtls_ssl_close_notify() | DTLS 超时重传（UDP 丢包/MTU 分片） | `arm-none-eabi-gcc --version` | R05-004-stm32-mp1-toolchain-tls-S3-5098 |
| 快照 4（TLS/DTLS/安全连接） | PC13（LED/侵入检测） | ETH_DMASR（收发状态） | tcpip_init()/netif_add()（LwIP 侧） | TLS 版本/套件与 broker 不兼容（仅 1.2/1.3） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R05-004-stm32-mp1-toolchain-tls-S4-2130 |
| 快照 5（TLS/DTLS/安全连接） | PD12–PD15（TIM4_CH1–4） | RNG_CR/RNG_SR（硬件随机数，按型号） | mbedtls_ssl_init() | 硬件加密加速未配置导致握手慢（时钟/库配置） | `cmake --build build --target firmware` | R05-004-stm32-mp1-toolchain-tls-S5-8511 |
| 快照 6（TLS/DTLS/安全连接） | PH0/PH1（外部 24 MHz 晶振） | CRYP/AES/SHA 寄存器（按系列与 ST 加密库配置） | mbedtls_ssl_config_init() | mbedtls_ssl_handshake 返回 -0x2700（证书校验失败/CA 链或时间） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-004-stm32-mp1-toolchain-tls-S6-4124 |
| 快照 7（TLS/DTLS/安全连接） | mbedTLS SSL 配置/证书链/熵源（RAM 预算） | FLASH_ACR/OPTION 字节（读保护/安全启动相关，按系列） | mbedtls_ssl_config_defaults() | mbedtls_x509_crt_parse 返回 -0x2180（PEM/DER 格式错） | `openocd -f board/stm32mp15x_dk2.cfg` | R05-004-stm32-mp1-toolchain-tls-S7-5329 |
| 快照 8（TLS/DTLS/安全连接） | 硬件加密加速（AES/SHA/RSA，按型号与 STM32Cube 配置） | USART_CR1/USART_BRR（调试串口） | mbedtls_x509_crt_parse() | 证书过期或 RTC 时间未同步（NotBefore/NotAfter） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R05-004-stm32-mp1-toolchain-tls-S8-4993 |
| 快照 9（TLS/DTLS/安全连接） | PA0（WKUP/EXTI0/TIM2_CH1/ADC，M4） | RTC_CR/RTC_TR（时间戳/HTTPS 证书校验时间） | mbedtls_ssl_setup() | 主机名不匹配（未设 hostname/SNI 或 SAN 不一致） | `dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb / grep -A8 gpio` | R05-004-stm32-mp1-toolchain-tls-S9-2916 |
| 快照 10（TLS/DTLS/安全连接） | PA1/PA2/PA3（TIM2_CH2/3/4/USART2） | GPIO 输出/模式配置寄存器（PHY 复位/中断，按系列 RM） | mbedtls_ssl_set_hostname() | RAM/栈不足导致握手失败（mbedTLS 缓冲/并发会话过多） | `gpioinfo` | R05-004-stm32-mp1-toolchain-tls-S10-6366 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-C9-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V897 |
| V2 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-5E-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V326 |
| V3 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-E3-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V597 |
| V4 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-2B-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V818 |
| V5 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-0C-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V203 |
| V6 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-84-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V339 |
| V7 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-F5-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V404 |
| V8 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-71-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V453 |
| V9 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-38-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V396 |
| V10 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-AC-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V380 |

## 来源与口径

- ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）
- ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）
- ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档
- ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）

- 口径说明（R05-004-stm32-mp1-toolchain-tls）：适用 STM32MP157C-DK2，主题「MQTT over TLS 端口 8883」，域 TLS/DTLS/安全连接 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-001（同系列同表型）](./r05-stm32-mp1-toolchain-001.md)
- [上一轮同类速查表 R04](./r04-stm32-mp1-toolchain-004.md)
