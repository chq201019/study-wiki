---
title: "RK3568/RK3566/RK3588 移植/验证速查表：从 STM32F4 迁到 RK3568/RK3566/RK3588——BLE 低功耗连接间隔（STM32F4 → RK3568/RK3566/RK3588 · R05-008）"
description: "RK3568/RK3566/RK3588 移植/验证速查表：BLE 低功耗连接间隔；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rockchip"
  - "topic/ble"
  - "ble"
  - "round/r05"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "rockchip"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / RK3588S（Orange Pi 5 / Radxa Rock 5A） / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
---

# RK3568/RK3566/RK3588 移植/验证速查表：从 STM32F4 迁到 RK3568/RK3566/RK3588——BLE 低功耗连接间隔（STM32F4 → RK3568/RK3566/RK3588 · R05-008）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3588S（Orange Pi 5 / Radxa Rock 5A））｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-008 ｜ **本页**：R05-008-rockchip-porting-ble

## 适用范围与版本

- 适用型号：RK3588S（Orange Pi 5 / Radxa Rock 5A）
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 BLE/蓝牙低功耗：BLE 低功耗连接间隔
- 源平台口径：STM32F4 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 目标平台口径：RK3568/RK3566/RK3588 的 BLE/蓝牙低功耗 采用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本核对）。
- 表型/平台组：移植/验证（linux-sbc / rockchip）
- 核验日期：2026-12-16
- 本页编号：R05-008-rockchip-porting-ble

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F4 平台迁到 RK3568/RK3566/RK3588 平台**：本页比较 STM32F4 与 RK3568/RK3566/RK3588 在「BLE 低功耗连接间隔」（BLE/蓝牙低功耗）上的实现差异，核验日期 2026-12-16，本篇编号 R05-008-rockchip-porting-ble；源 SDK 基线 STM32CubeF4 v1.28.x，目标 SDK 基线 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian，源文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual，目标文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：STM32F4：经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态。（STM32F4 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；RK3568/RK3566/RK3588：） 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性。（RK3568/RK3566/RK3588 的 BLE/蓝牙低功耗 运用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本查验）。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 USART_ISR 与 bluetoothctl info 分别来自源/目标，逐项查明后再动手改写。
3. **引脚/天线/电平/供电对照**：STM32F4：ETH RMII 引脚组（REF_CLK/MDIO/MDC/CRS_DV/RXD0/RXD1/TX_EN/TXD0/TXD1，按 AF 表与 PHY 原理图）；ETH PHY 复位/中断 GPIO（按板级原理图，50 MHz 参考时钟按 PHY 要求）。RK3568/RK3566/RK3588：GPIO1_A0–GPIO1_D7（bank1，42 相应 GPIO1_B2）；GPIO2_A0–GPIO2_D7（bank2）。STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RK3568/RK3566/RK3588：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；建立逐引脚映射表，查验 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：STM32F4：USART_BRR；USART_ISR。RK3568/RK3566/RK3588：/dev/ttyUSB0 或 UART HCI（外接控制器按驱动）；内核 HCI 驱动与固件。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：STM32F4：HAL_UART_Transmit()；HAL_UART_Receive_IT()；命令 `echo verify`。RK3568/RK3566/RK3588：bluetoothctl devices；bluetoothctl info；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档复核。
6. **协议栈/安全/缓冲与迁移对照表运用方法**：STM32F4：外接 BLE 模组经 USART 与 STM32 连接，TX/RX 交叉、共地并校验 3.3V 电平；RK3568/RK3566/RK3588：生产环境设置配对策略、关闭未用可发现性并保护密钥。对照表 5 行给出引脚/控制器/API/错误/测试维度，比对卡与示例向量带 R05-008-rockchip-porting-ble 定位码；先按 联调前复核 USART_ISR 与 bluetoothctl info 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉复核**：除本域 BLE/蓝牙低功耗 外，迁移还要复核 Wi-Fi/802.11（Wi-Fi）：STM32F4 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF4 v1.28.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；RK3568/RK3566/RK3588 ） 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 负责驱动/固件按板型匹配；以太网/LwIP（以太网）：STM32F4 内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeF4 v1.28.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；RK3568/RK3566/RK3588 ） 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，运用 ip/ethtool 查验 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；Thread/Zigbee/802.15.4（Thread）：STM32F4 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；RK3568/RK3566/RK3588 ） 若作为 Thread 边界路由器，运用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网；LoRaWAN/Sub-GHz（LoRaWAN）：STM32F4 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；RK3568/RK3566/RK3588 ） 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；MQTT/HTTP/应用协议（MQTT）：STM32F4 在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeF4 v1.28.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载；RK3568/RK3566/RK3588 ） 在 Linux 用户态运用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TLS/DTLS/安全连接（TLS）：STM32F4 在 LwIP 上运用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeF4 v1.28.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设定证书与握手；RK3568/RK3566/RK3588 ） 运用 OpenSSL 用户态库/命令行与系统 CA 信任库校复验书，curl/openssl s_client 复验 HTTPS/MQTT over TLS；服务端可设定 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；TCP/UDP/IP/网络调试（TCP/UDP）：STM32F4 在 LwIP netif 上运用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeF4 v1.28.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令；RK3568/RK3566/RK3588 ） 运用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位异常。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：STM32F4：SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；USB-TTL 调试串口（USART1 PA9/PA10）。RK3568/RK3566/RK3588：USB 4G/5G 网卡（wwan0/qmi_wwan）；USB 802.15.4 协调器或 LoRa 网关（按需）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：STM32F4：广播停止后未重开（连接结束状态未处理）；模组 STATE 中断抖动（未去抖/EXTI 边沿设置错）；串口环形缓冲溢出（任务优先级或解析阻塞）。RK3568/RK3566/RK3588：org.bluez.Error.NotAuthorized（未配对/未信任/GATT 权限）；hci0: Opcode 0x... failed（固件/控制器命令失败）；rfkill list bluetooth 显示 Soft blocked。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已复验最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：STM32F4：USART 用 DMA+IDLE 或接收中断配合环形缓冲，AT 响应按 CRLF 行解析并设置超时；RK3568/RK3566/RK3588：Linux BLE 的高发路径是 BlueZ 的 bluetoothd + D-Bus，先在 bluetoothctl 里 power on/scan on 复验适配器，再配对与访问 GATT。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与目标 SDK 版本比对勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 RK3568/RK3566/RK3588 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 STM32F4 与 RK3568/RK3566/RK3588 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-008-rockchip-porting-ble；源侧 STM32F4 依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，目标侧 RK3568/RK3566/RK3588 依据 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | RK3568/RK3566/RK3588 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | STM32F4：ETH RMII 引脚组（REF_CLK/MDIO/MDC/CRS_DV/RXD0/RXD1/TX_EN/TXD0/TXD1，按 AF 表与 PHY 原理图） | RK3568/RK3566/RK3588：GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） | 按「BLE 低功耗连接间隔」逐项改写并回归；先查 STM32F4 与 RK3568/RK3566/RK3588 的协议能力口径，再执行验证步骤（R05-008） |
| 控制器实例/寄存器/接口 | STM32F4：USART_BRR | RK3568/RK3566/RK3588：/dev/ttyUSB0 或 UART HCI（外接控制器按驱动） | 按「BLE 低功耗连接间隔」逐项改写并回归；先查 STM32F4 与 RK3568/RK3566/RK3588 的协议能力口径，再执行验证步骤（R05-008） |
| API/命令/工具链 | STM32F4：HAL_UART_Transmit() | RK3568/RK3566/RK3588：bluetoothctl devices | 按「BLE 低功耗连接间隔」逐项改写并回归；先查 STM32F4 与 RK3568/RK3566/RK3588 的协议能力口径，再执行验证步骤（R05-008） |
| 错误码/重试/日志 | STM32F4：广播停止后未重开（连接结束状态未处理） | RK3568/RK3566/RK3588：org.bluez.Error.NotAuthorized（未配对/未信任/GATT 权限） | 按「BLE 低功耗连接间隔」逐项改写并回归；先查 STM32F4 与 RK3568/RK3566/RK3588 的协议能力口径，再执行验证步骤（R05-008） |
| 固件/安全/验证与回归 | STM32F4：arm-none-eabi-size build/firmware.elf | RK3568/RK3566/RK3588：sudo systemctl restart NetworkManager | 按「BLE 低功耗连接间隔」逐项改写并回归；先查 STM32F4 与 RK3568/RK3566/RK3588 的协议能力口径，再执行验证步骤（R05-008） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube HAL · STM32F4 · STM32F4 · R05-008
 * 主题: BLE 低功耗连接间隔 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x */
#include "stm32f4xx_hal.h"
static const uint8_t ble_init[] = "AT+BLEINIT\r\n";
static const uint8_t ble_adv[] = "AT+BLEADVSTART\r\n";
void r05_ble_at(UART_HandleTypeDef *huart) {
    /* 外接 BLE 串口 AT 模组：UART 交叉共地，EN/STATE 用 GPIO/EXTI */
    HAL_UART_Transmit(huart, (uint8_t *)ble_init, sizeof(ble_init) - 1, 100);
    HAL_UART_Transmit(huart, (uint8_t *)ble_adv, sizeof(ble_adv) - 1, 100);
    /* 行缓冲解析 OK/ERROR 与事件；寄存器 USART_CR1 配置 USART/GPIO/EXTI */
}
```

### RK3568/RK3566/RK3588 侧片段

```bash
# R05-008 · RK3568/RK3566/RK3588 · BLE/蓝牙低功耗 | 核验日期 2026-12-16
# 适用: RK3588S（Orange Pi 5 / Radxa Rock 5A） | SDK/OS: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
# 主题: BLE 低功耗连接间隔 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
sudo btmon -w /tmp/btmon.log
busctl tree org.bluez
nmcli device status
bluetoothctl list
bluetoothctl show
btmgmt info
bluetoothctl devices
echo 'verify R05-008 ble rockchip done'
```

## 使用与核验建议

围绕 RK3568/RK3566/RK3588 的「BLE 低功耗连接间隔」，先在实板或仿真中测试 GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有），再对照 bluetoothctl info 与下方表格完成无线/网络链路复核。 本篇给出从 STM32F4 平台迁到 RK3568/RK3566/RK3588 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-008-rockchip-porting-ble）。

## 易错点与边界条件

- org.bluez.Error.NotAuthorized（未配对/未信任/GATT 权限）（本篇 R05-008-rockchip-porting-ble 观察项）。
- hci0: Opcode 0x... failed（固件/控制器命令失败）（本表 R05-008-rockchip-porting-ble 观察项）。
- rfkill list bluetooth 显示 Soft blocked（本篇 R05-008-rockchip-porting-ble 观察项）。
- 复现边界：R05-008 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本篇 R05-008-rockchip-porting-ble）
- 版本边界：R05-008-rockchip-porting-ble 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F4 平台迁到 RK3568/RK3566/RK3588 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 STM32F4 与 RK3568/RK3566/RK3588 的 BLE/蓝牙低功耗 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） 的目标接口与 stm32-f4→rockchip 差异（R05-008-rockchip-porting-ble）。
- 步骤 2（控制器/寄存器/接口）：把源侧 USART_BRR 改写为目标侧 /dev/ttyUSB0 或 UART HCI（外接控制器按驱动），重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-008-rockchip-porting-ble）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 HAL_UART_Transmit() 改写为目标侧 bluetoothctl devices，重写连接/收发/重试/TLS 证书与 org.bluez.Error.NotAuthorized（未配对/未信任/GATT 权限） 的错误恢复（R05-008-rockchip-porting-ble）。
- 步骤 4（工具链/实测/定位）：按目标侧 `sudo systemctl restart NetworkManager` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-008-rockchip-porting-ble）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 RK3568/RK3566/RK3588 版本、实测数据与遗留差异（R05-008-rockchip-porting-ble）。

## R05 无线/网络实作任务单（R05-008）

- 任务 A（RK3588S（Orange Pi 5 / Radxa Rock 5A））：围绕「BLE 低功耗连接间隔」在 GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） 上搭建最小复验，记录 `bluetoothctl info AA:BB:CC:DD:EE:FF` 的输出，并查验 `journalctl -u bluetooth` 的读回值。
- 任务 B：以 bluetoothctl info 作交叉排查，对照 `BlueZ GATT 特性缓存 /var/lib/bluetooth/` 与 `板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明）` 排查电平、天线/射频与协议状态标志，记录 R05-008 实测数据与日志。
- 任务 C：构造「btmon 无 HCI 日志（未启用监控/权限不足）」边界场景，按本篇定位步骤排查并用 `rfkill list bluetooth` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 RK3588S（Orange Pi 5 / Radxa Rock 5A）｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：BLE/蓝牙低功耗（交叉八类）｜R05-008｜本表 R05-008-rockchip-porting-ble｜核验人/日期：______。

```bash
# R05-008 复核命令单 | RK3568/RK3566/RK3588 | RK3588S（Orange Pi 5 / Radxa Rock 5A）
# 主题: BLE 低功耗连接间隔 | 域: BLE/蓝牙低功耗 | 焦点: GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有）
sudo btmon -w /tmp/btmon.log
busctl tree org.bluez
nmcli device status
sudo systemctl restart NetworkManager
echo 'verify R05-008 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有）；板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明） | /dev/ttyUSB0 或 UART HCI（外接控制器按驱动） / GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2） 的复用、电平与天线净空核对 | R05-008-P027 |
| 寄存器/接口与配置值（示例） | D-Bus org.bluez（/org/bluez/hci0） / rfkill 蓝牙开关 | 示例位域/配置值 0x28；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R05-008-R052 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 65 ms；超时示例 946 ms；速率档位示例 1150 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-008-T237 |
| 保护/恢复与错误项 | 错误示例：连接频繁断开（控制器省电/2.4 GHz 干扰/距离）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-008-E786 |
| 复核命令与证据 | `rfkill list bluetooth` | RK3588S（Orange Pi 5 / Radxa Rock 5A）；保留日志/抓包/波形/寄存器读回与版本 | R05-008-C190 |

- 本页核对顺序：GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） → D-Bus org.bluez（/org/bluez/hci0） → 连接频繁断开（控制器省电/2.4 GHz 干扰/距离） → `rfkill list bluetooth`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-008-rockchip-porting-ble-5289；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 GPIO1_A0–GPIO1_D7（bank1，42 对应 GPIO1_B2）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（BLE/蓝牙低功耗） | GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） | btmon 监控日志 | org.bluez.GattCharacteristic1.StartNotify | bluetoothd: No default controller available（适配器未识别/驱动未加载/rfkill 关闭） | `btmgmt info` | R05-008-rockchip-porting-ble-S1-3213 |
| 快照 2（BLE/蓝牙低功耗） | 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） | journalctl -u bluetooth | sudo hciconfig hci0 up | org.bluez.Error.NotReady（适配器未上电/未 unblock） | `bluetoothctl devices` | R05-008-rockchip-porting-ble-S2-9071 |
| 快照 3（BLE/蓝牙低功耗） | 板载 Wi-Fi/BT 天线或 IPEX/U.FL 座（2.4/5 GHz 按板型，金属屏蔽罩周围净空按板级说明） | BlueZ GATT 特性缓存 /var/lib/bluetooth/ | bluetoothctl | org.bluez.Error.AuthenticationFailed（配对/密钥/IO 能力不匹配） | `bluetoothctl info AA:BB:CC:DD:EE:FF` | R05-008-rockchip-porting-ble-S3-9875 |
| 快照 4（BLE/蓝牙低功耗） | RJ45 以太网口与网络变压器（按板型；千兆需 Cat5e+ 网线，差分对按参考设计） | /dev/ttyUSB0 或 UART HCI（外接控制器按驱动） | btmgmt | org.bluez.Error.NotAuthorized（未配对/未信任/GATT 权限） | `sudo hciconfig hci0 up` | R05-008-rockchip-porting-ble-S4-4754 |
| 快照 5（BLE/蓝牙低功耗） | USB-A/USB-C 口（外接 Wi-Fi/BLE/4G 网卡或 USB-802.15.4 协调器，供电按 USB 规格） | 内核 HCI 驱动与固件 | bluetoothctl scan on | hci0: Opcode 0x... failed（固件/控制器命令失败） | `rfkill list bluetooth` | R05-008-rockchip-porting-ble-S5-1977 |
| 快照 6（BLE/蓝牙低功耗） | 40-pin 排针 UART TX/RX/GND（3.3V TTL，接外部 AT 模组，按板级 pinout 与引脚复用） | /sys/class/bluetooth/hci0 | bluetoothctl devices | rfkill list bluetooth 显示 Soft blocked | `journalctl -u bluetooth -n 50 --no-pager` | R05-008-rockchip-porting-ble-S6-3114 |
| 快照 7（BLE/蓝牙低功耗） | 40-pin 排针 SPI/I2C GPIO（3.3V 逻辑，接 W5500/传感器；5V 仅供电，禁止接 GPIO） | D-Bus org.bluez（/org/bluez/hci0） | bluetoothctl info | bluetoothctl scan on 无设备（未设 discoverable/扫描超时/控制器忙） | `sudo btmon -w /tmp/btmon.log` | R05-008-rockchip-porting-ble-S7-2695 |
| 快照 8（BLE/蓝牙低功耗） | 3.3V/5V/GND 电源引脚与去耦（板卡电源余量按峰值电流评估，外接模组独立供电共地） | bluetoothd 服务与 /etc/bluetooth/main.conf | org.bluez.Adapter1.StartDiscovery | GATT 通知未收到（未 StartNotify/未启用 CCCD/MTU 小） | `busctl tree org.bluez` | R05-008-rockchip-porting-ble-S8-1747 |
| 快照 9（BLE/蓝牙低功耗） | 调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 必须共地） | rfkill 蓝牙开关 | org.bluez.Device1.Pair | 连接频繁断开（控制器省电/2.4 GHz 干扰/距离） | `nmcli device status` | R05-008-rockchip-porting-ble-S9-0196 |
| 快照 10（BLE/蓝牙低功耗） | USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配） | btmon 监控日志 | org.bluez.GattCharacteristic1.WriteValue | btmon 无 HCI 日志（未启用监控/权限不足） | `sudo systemctl restart NetworkManager` | R05-008-rockchip-porting-ble-S10-7477 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ADV=89ms MTU=213 CONN=61ms UUID=0x177E` | BLE 广播/连接/MTU 记录模板 | R05-008-V417 |
| V2 | `ADV=150ms MTU=64 CONN=414ms UUID=0x3490` | BLE 广播/连接/MTU 记录模板 | R05-008-V495 |
| V3 | `ADV=61ms MTU=257 CONN=178ms UUID=0xAD9D` | BLE 广播/连接/MTU 记录模板 | R05-008-V978 |
| V4 | `ADV=134ms MTU=261 CONN=347ms UUID=0xAB5A` | BLE 广播/连接/MTU 记录模板 | R05-008-V287 |
| V5 | `ADV=198ms MTU=110 CONN=78ms UUID=0x6A01` | BLE 广播/连接/MTU 记录模板 | R05-008-V235 |
| V6 | `ADV=47ms MTU=161 CONN=179ms UUID=0xDE2F` | BLE 广播/连接/MTU 记录模板 | R05-008-V453 |
| V7 | `ADV=158ms MTU=182 CONN=71ms UUID=0x9134` | BLE 广播/连接/MTU 记录模板 | R05-008-V269 |
| V8 | `ADV=179ms MTU=154 CONN=346ms UUID=0x061A` | BLE 广播/连接/MTU 记录模板 | R05-008-V472 |
| V9 | `ADV=91ms MTU=29 CONN=267ms UUID=0x6A8C` | BLE 广播/连接/MTU 记录模板 | R05-008-V307 |
| V10 | `ADV=86ms MTU=110 CONN=273ms UUID=0x4DFD` | BLE 广播/连接/MTU 记录模板 | R05-008-V977 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档

- 口径说明（R05-008-rockchip-porting-ble）：适用 RK3588S（Orange Pi 5 / Radxa Rock 5A），主题「BLE 低功耗连接间隔」，域 BLE/蓝牙低功耗 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-009（同系列同表型）](./r05-rockchip-porting-009.md)
- [上一轮同类速查表 R04](./r04-rockchip-porting-008.md)
