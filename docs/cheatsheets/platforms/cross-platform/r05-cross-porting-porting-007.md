---
title: "跨平台移植指南+验证清单｜STM32F1 ↔ 树莓派 3/4/5/Zero 移植/验证速查表：从 STM32F1 迁到 树莓派 3/4/5/Zero——Matter over Thread 配网（R05-007）"
description: "STM32F1 ↔ 树莓派 3/4/5/Zero 移植/验证速查表：Matter over Thread 配网；适用 STM32F1 ↔ 树莓派 3/4/5/Zero 与 STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/移植/验证"
  - "series/cross-porting"
  - "topic/thread"
  - "thread"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "移植/验证"
series: "cross-porting"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F1 ↔ 树莓派 3/4/5/Zero / STM32F1 ↔ 树莓派 3/4/5/Zero / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
---

# 跨平台移植指南+验证清单｜STM32F1 ↔ 树莓派 3/4/5/Zero 移植/验证速查表：从 STM32F1 迁到 树莓派 3/4/5/Zero——Matter over Thread 配网（R05-007）

> **适用型号/版本**：STM32F1 ↔ 树莓派 3/4/5/Zero（代表：STM32F1 ↔ 树莓派 3/4/5/Zero）｜ **SDK/工具链**：STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-007 ｜ **本页**：R05-007-cross-porting-porting-thread

## 适用范围与版本

- 适用型号：STM32F1 ↔ 树莓派 3/4/5/Zero
- 芯片/内核：Cortex-M3 72 MHz / ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：16–512 KB Flash，6–64 KB SRAM / Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 / Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Thread/Zigbee/802.15.4：Matter over Thread 配网
- 能力口径A：STM32F1 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 能力口径B：树莓派 3/4/5/Zero 的 Thread/Zigbee/802.15.4 采用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本核对）。
- 表型/平台组：移植/验证（cross-platform / cross-porting）
- 核验日期：2026-12-16
- 本页编号：R05-007-cross-porting-porting-thread

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台**：本页比较 STM32F1 与 树莓派 3/4/5/Zero 在「Matter over Thread 配网」（Thread/Zigbee/802.15.4）上的实现差异，核验日期 2026-12-16，本篇编号 R05-007-cross-porting-porting-thread；源 SDK 基线 STM32CubeF1 v1.8.x，目标 SDK 基线 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04，源文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual，目标文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：STM32F1：经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设。（STM32F1 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；树莓派 3/4/5/Zero：若作为 Thread 边界路由器，采用 USB 802.15.4 协调器（wpan0）+ otbr-agent/ot-ctl，并以 Wi-Fi/以太网回程接入 IPv6 网络；Thread 节点可为外部模组或板载 802.15.4（按硬件），用户态用 ot-ctl 查看状态/网络数据与路由，Matter 设备通过 mDNS/Thread 配网。（树莓派 3/4/5/Zero 的 Thread/Zigbee/802.15.4 使用 Linux 原生子系统/用户态工具链（驱动与固件按板卡/SDK 版本复核）。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 PA9/PA10（USART1 TX/RX） 与 IPv6 前缀未下发（OTBR 未设置 NAT64/SLAAC/上游 RA） 分别来自源/目标，逐项核实后再动手改写。
3. **引脚/天线/电平/供电对照**：STM32F1：PA13/PA14（SWDIO/SWCLK 调试，默认复用）；PC13（LED/侵入检测，驱动弱）。树莓派 3/4/5/Zero：调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 务必共地）；USB 802.15.4/LoRa 网关接口（/dev/ttyUSB0 或 USB 网卡，按设备与驱动分配）。STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；树莓派 3/4/5/Zero：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；建立逐引脚映射表，查验 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：STM32F1：USART_CR3；USART_BRR。树莓派 3/4/5/Zero：ot-ctl 控制套接字；/var/lib/otbr/（按安装）。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ST RM0008 STM32F101/102/103/105/107 Reference Manual 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：STM32F1：HAL_UART_Receive_IT()；HAL_UART_Receive_DMA()；命令 `echo verify`。树莓派 3/4/5/Zero：ot-ctl netdata show；ot-ctl dataset init new；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设定与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档查验。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：STM32F1：外接 802.15.4/Thread 模组通过 USART 与 STM32 通信时，TX/RX 交叉并共地，AT 事件按 CRLF 缓冲与超时处理；树莓派 3/4/5/Zero：Thread 网络 dataset（Channel、PAN ID、Master Key、Network Name）务必与节点一致，Matter 配网还需蓝牙辅助与 mDNS 可达。对照表 5 行给出引脚/控制器/API/错误/复验维度，复核卡与示例向量带 R05-007-cross-porting-porting-thread 定位码；先按 记录与复现时保留 PA9/PA10（USART1 TX/RX） 与 IPv6 前缀未下发（OTBR 未设置 NAT64/SLAAC/上游 RA） 建立差异清单，再按行复验，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉比对**：除本域 Thread/Zigbee/802.15.4 外，迁移还要比对 Wi-Fi/802.11（Wi-Fi）：STM32F1 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF1 v1.8.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；树莓派 3/4/5/Zero 通过 Linux 无线子系统（cfg80211/nl80211 与板载/USB 驱动）管理 Wi-Fi 接口 wlan0，用户态用 wpa_supplicant（或 NetworkManager）完成扫描、WPA2/WPA3 关联、DHCP 与法规域设置；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 负责驱动/固件按板型匹配；BLE/蓝牙低功耗（BLE）：STM32F1 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；树莓派 3/4/5/Zero 通过 Linux BlueZ 协议栈管理 BLE 适配器 hci0，用户态用 bluetoothctl/btmgmt 或 D-Bus API 完成扫描、配对、GATT 读写与广播；内核蓝牙驱动（HCI/USB/UART）与固件按板型加载，BlueZ 版本决定可用命令与特性；以太网/LwIP（以太网）：STM32F1 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeF1 v1.8.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；树莓派 3/4/5/Zero 通过 Linux 以太网驱动与 systemd-networkd/NetworkManager 管理 eth0/RJ45 链路，采用 ip/ethtool 查验 Link、速率、双工与统计，通过 DHCP 或静态地址接入网络；板载 PHY、变压器与网线质量决定链路稳定性；LoRaWAN/Sub-GHz（LoRaWAN）：STM32F1 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；树莓派 3/4/5/Zero 作为 LoRaWAN 网关主机或网络服务器时，通过 USB/串口 LoRa 集中器或网关模组（如 /dev/ttyUSB0、spidev）运行 ChirpStack Gateway Bridge/网络服务器，或外接 AT 模组做节点；主机侧用 systemd 服务、journals、MQTT 与 UDP 1700 观察上下行；MQTT/HTTP/应用协议（MQTT）：STM32F1 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本篇以 AT 状态机为主线；树莓派 3/4/5/Zero 在 Linux 用户态采用 mosquitto_pub/mosquitto_sub、paho-mqtt 或 libmosquitto 连接 MQTT broker（1883/8883），可配合 systemd/timer 定时发布、订阅主题并处理 QoS/遗嘱/Retain；MQTT over TLS 用 CA 证书校验与 8883；TLS/DTLS/安全连接（TLS）：STM32F1 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设定），主控负责时间同步、证书槽位设定与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；树莓派 3/4/5/Zero 采用 OpenSSL 用户态库/命令行与系统 CA 信任库校复验书，curl/openssl s_client 复验 HTTPS/MQTT over TLS；服务端可设定 Let's Encrypt/内部 CA、mTLS 与 SNI，客户端库（OpenSSL/GnuTLS/mbedTLS）按应用选型，时间同步影响证书有效期校验；TCP/UDP/IP/网络调试（TCP/UDP）：STM32F1 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连；树莓派 3/4/5/Zero 采用 Linux 网络栈与 ip/ss/tcpdump/nft/iperf3/tc/systemd-networkd 管理接口、路由、socket、防火墙与性能；应用通过 BSD socket/OpenSSL 等系统调用访问网络，调试时结合命名空间/抓包/弱网模拟定位故障。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：STM32F1：BLE 透传模组（USART TX/RX + EN/INT）；SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）。树莓派 3/4/5/Zero：USB BLE 适配器（hci0，按需）；USB 4G/5G 网卡（wwan0/qmi_wwan）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：STM32F1：模组 AT 无响应（电平/波特率/共地）；入网失败（PAN ID/Channel/Master Key 或边界路由器不匹配）；AT 返回 ERROR（命令集/参数格式错）。树莓派 3/4/5/Zero：Thread 网络未 form/attach（dataset 未提交或 Channel/PAN ID 不匹配）；IPv6 前缀未下发（OTBR 未设置 NAT64/SLAAC/上游 RA）；节点无法入网（Master Key/Channel/PAN ID/Commissioner 不一致）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：STM32F1：Thread 入网参数（Channel/PAN ID/Master Key）需与边界路由器一致，入网成功后保存参数并处理父节点切换；树莓派 3/4/5/Zero：防火墙放行 mDNS/Thread 相关 UDP 与 IPv6 转发，多个边界路由器注意前缀与路由优先级。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 与目标 SDK 版本查验勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 树莓派 3/4/5/Zero 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 STM32F1 与 树莓派 3/4/5/Zero 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-007-cross-porting-porting-thread；源侧 STM32F1 依据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表，目标侧 树莓派 3/4/5/Zero 依据 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt） 与 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节），并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 对照维度 | STM32F1 做法/事实 | 树莓派 3/4/5/Zero 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | STM32F1：PA13/PA14（SWDIO/SWCLK 调试，默认复用） | 树莓派 3/4/5/Zero：调试串口 UART（ttyS0/ttyAMA0，115200 8N1，3.3V USB-TTL，GND 必须共地） | 按「Matter over Thread 配网」逐项改写并回归；先查 STM32F1 与 树莓派 3/4/5/Zero 的协议能力口径，再执行验证步骤（R05-007） |
| 控制器实例/寄存器/接口 | STM32F1：USART_CR3 | 树莓派 3/4/5/Zero：ot-ctl 控制套接字 | 按「Matter over Thread 配网」逐项改写并回归；先查 STM32F1 与 树莓派 3/4/5/Zero 的协议能力口径，再执行验证步骤（R05-007） |
| API/命令/工具链 | STM32F1：HAL_UART_Receive_IT() | 树莓派 3/4/5/Zero：ot-ctl netdata show | 按「Matter over Thread 配网」逐项改写并回归；先查 STM32F1 与 树莓派 3/4/5/Zero 的协议能力口径，再执行验证步骤（R05-007） |
| 错误码/重试/日志 | STM32F1：模组 AT 无响应（电平/波特率/共地） | 树莓派 3/4/5/Zero：Thread 网络未 form/attach（dataset 未提交或 Channel/PAN ID 不匹配） | 按「Matter over Thread 配网」逐项改写并回归；先查 STM32F1 与 树莓派 3/4/5/Zero 的协议能力口径，再执行验证步骤（R05-007） |
| 固件/安全/验证与回归 | STM32F1：openocd -f interface/stlink.cfg -f target/stm32f4x.cfg | 树莓派 3/4/5/Zero：ip -br addr | 按「Matter over Thread 配网」逐项改写并回归；先查 STM32F1 与 树莓派 3/4/5/Zero 的协议能力口径，再执行验证步骤（R05-007） |

## 命令 / 代码片段

### STM32F1 侧片段

```c
/* STM32Cube HAL · STM32F1 · STM32F1 · R05-007
 * 主题: Matter over Thread 配网 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） */
#include "stm32f1xx_hal.h"
static const uint8_t join[] = "AT+JOIN\r\n";
void r05_thread_at(UART_HandleTypeDef *huart) {
    /* 外接 802.15.4/Thread 模组：USART TX/RX 交叉共地，事件按 CRLF 行解析 */
    HAL_UART_Transmit(huart, (uint8_t *)join, sizeof(join) - 1, 100);
    /* OK/ERROR 状态机与 NVM 参数保存；寄存器 USART_CR1 先配置 USART/DMA */
}
```

### 树莓派 3/4/5/Zero 侧片段

```bash
# R05-007 · 树莓派 3/4/5/Zero · Thread/Zigbee/802.15.4 | 核验日期 2026-12-16
# 适用: 树莓派 3/4/5/Zero | SDK/OS: Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
# 主题: Matter over Thread 配网 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
dmesg | grep -i ieee802154 | tail -5
sudo tcpdump -i wpan0 -nn -c 20
dmesg | grep -i brcmfmac | tail -5
journalctl -u otbr-agent -n 50 --no-pager
ip -br addr
ip -6 route
ot-ctl state
echo 'verify R05-007 thread rpi done'
```

## 使用与核验建议

阅读本篇后可按 STM32F1 ↔ 树莓派 3/4/5/Zero 的「Matter over Thread 配网」排查清单查验 STM32F1：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 与 树莓派 3/4/5/Zero：ot-ctl netdata show，防止把其他系列或旧版 SDK 的射频/协议设置套用到本篇对象。 本篇给出从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；推荐先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-007-cross-porting-porting-thread）。

## 易错点与边界条件

- STM32F1：模组 AT 无响应（电平/波特率/共地）（本表 R05-007-cross-porting-porting-thread 观察项）。
- STM32F1：入网失败（PAN ID/Channel/Master Key 或边界路由器不匹配）（本篇 R05-007-cross-porting-porting-thread 观察项）。
- STM32F1：AT 返回 ERROR（命令集/参数格式错）（本表 R05-007-cross-porting-porting-thread 观察项）。
- 电气与射频边界：STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；树莓派 3/4/5/Zero：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「Matter over Thread 配网」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R05-007-cross-porting-porting-thread）
- 版本边界：R05-007-cross-porting-porting-thread 以 STM32CubeF1 v1.8.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F1 平台迁到 树莓派 3/4/5/Zero 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 STM32F1 与 树莓派 3/4/5/Zero 的 Thread/Zigbee/802.15.4 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 STM32F1：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 的目标接口与 stm32-f1→rpi 差异（R05-007-cross-porting-porting-thread）。
- 步骤 2（控制器/寄存器/接口）：把源侧 USART_CR3 改写为目标侧 ot-ctl 控制套接字，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-007-cross-porting-porting-thread）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 HAL_UART_Receive_IT() 改写为目标侧 ot-ctl netdata show，重写连接/收发/重试/TLS 证书与 Thread 网络未 form/attach（dataset 未提交或 Channel/PAN ID 不匹配） 的错误恢复（R05-007-cross-porting-porting-thread）。
- 步骤 4（工具链/实测/定位）：按目标侧 `ip -br addr` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-007-cross-porting-porting-thread）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 树莓派 3/4/5/Zero 版本、实测数据与遗留差异（R05-007-cross-porting-porting-thread）。

## R05 无线/网络实作任务单（R05-007）

- 任务 A（STM32F1 ↔ 树莓派 3/4/5/Zero）：围绕「Matter over Thread 配网」在 STM32F1：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 上搭建最小测试，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并比对 `树莓派 3/4/5/Zero：ip -6 route / ip -6 addr` 的读回值。
- 任务 B：以 树莓派 3/4/5/Zero：ot-ctl netdata show 作交叉核对，对照 `STM32F1：USART_CR1` 与 `STM32F1：SWDIO/SWCLK（PA13/PA14，调试与烧录保留）` 核对电平、天线/射频与协议状态标志，记录 R05-007 实测数据与日志。
- 任务 C：构造「树莓派 3/4/5/Zero：Thread 网络未 form/attach（dataset 未提交或 Channel/PAN ID 不匹配）」边界场景，按本篇定位步骤排查并用 `picocom -b 115200 /dev/ttyUSB0` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32F1 ↔ 树莓派 3/4/5/Zero｜SDK STM32CubeF1 v1.8.x｜文档 ST RM0008 STM32F101/102/103/105/107 Reference Manual｜主题：Thread/Zigbee/802.15.4（交叉八类）｜R05-007｜本篇 R05-007-cross-porting-porting-thread｜核验人/日期：______。

```bash
# R05-007 复核命令单 | STM32F1 ↔ 树莓派 3/4/5/Zero | STM32F1 ↔ 树莓派 3/4/5/Zero
# 主题: Matter over Thread 配网 | 域: Thread/Zigbee/802.15.4 | 焦点: STM32F1：SWDIO/SWCLK（PA13/PA14，调试与烧录保留）
ip -br addr
ip -6 route
ot-ctl state
ot-ctl thread ifconfig up
echo 'verify R05-007 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | STM32F1：SWDIO/SWCLK（PA13/PA14，调试与烧录保留）；树莓派 3/4/5/Zero：物理 2/4：5V | STM32F1：USART_CR3 / STM32F1：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） 的复用、电平与天线净空核对 | R05-007-P025 |
| 寄存器/接口与配置值（示例） | STM32F1：USART_BRR / 树莓派 3/4/5/Zero：/sys/class/net/wpan0 | 示例位域/配置值 0x4C；按 ST RM0008 STM32F101/102/103/105/107 Reference Manual 读回 | R05-007-R087 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 65 ms；超时示例 443 ms；速率档位示例 750 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-007-T308 |
| 保护/恢复与错误项 | 错误示例：STM32F1：入网失败（PAN ID/Channel/Master Key 或边界路由器不匹配）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-007-E382 |
| 复核命令与证据 | `ot-ctl netdata show` | STM32F1 ↔ 树莓派 3/4/5/Zero；保留日志/抓包/波形/寄存器读回与版本 | R05-007-C598 |

- 本页核对顺序：STM32F1：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） → STM32F1：USART_BRR → STM32F1：入网失败（PAN ID/Channel/Master Key 或边界路由器不匹配） → `ot-ctl netdata show`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-007-cross-porting-porting-thread-8446；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 STM32F1：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Thread/Zigbee/802.15.4） | 树莓派 3/4/5/Zero：物理 2/4：5V | 树莓派 3/4/5/Zero：/sys/class/net/wpan0 | 树莓派 3/4/5/Zero：ot-ctl netdata show | 树莓派 3/4/5/Zero：ot-ctl: Failed to connect（otbr-agent 未运行/套接字路径错） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-007-cross-porting-porting-thread-S1-5866 |
| 快照 2（Thread/Zigbee/802.15.4） | 树莓派 3/4/5/Zero：物理 3/5：GPIO2/GPIO3（I2C1 SDA/SCL，1.8k 上拉） | 树莓派 3/4/5/Zero：otbr-agent 服务与 /etc/otbr/ | 树莓派 3/4/5/Zero：ot-ctl dataset init new | 树莓派 3/4/5/Zero：Thread 网络未 form/attach（dataset 未提交或 Channel/PAN ID 不匹配） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-007-cross-porting-porting-thread-S2-0233 |
| 快照 3（Thread/Zigbee/802.15.4） | 树莓派 3/4/5/Zero：物理 7：GPIO4（1-Wire/普通 IO） | 树莓派 3/4/5/Zero：ot-ctl 控制套接字 | 树莓派 3/4/5/Zero：ot-ctl dataset commit active | 树莓派 3/4/5/Zero：IPv6 前缀未下发（OTBR 未配置 NAT64/SLAAC/上游 RA） | `picocom -b 115200 /dev/ttyUSB0` | R05-007-cross-porting-porting-thread-S3-2015 |
| 快照 4（Thread/Zigbee/802.15.4） | 树莓派 3/4/5/Zero：物理 8/10：GPIO14/GPIO15（UART0 TXD/RXD） | 树莓派 3/4/5/Zero：/var/lib/otbr/（按安装） | STM32F1：HAL_UART_Init() | STM32F1：模组 AT 无响应（电平/波特率/共地） | `arm-none-eabi-gcc --version` | R05-007-cross-porting-porting-thread-S4-5897 |
| 快照 5（Thread/Zigbee/802.15.4） | 树莓派 3/4/5/Zero：物理 11/13：GPIO17/GPIO27 | 树莓派 3/4/5/Zero：ip -6 route / ip -6 addr | STM32F1：HAL_UART_Transmit() | STM32F1：入网失败（PAN ID/Channel/Master Key 或边界路由器不匹配） | `ip -br addr` | R05-007-cross-porting-porting-thread-S5-0838 |
| 快照 6（Thread/Zigbee/802.15.4） | STM32F1：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | STM32F1：USART_CR1 | STM32F1：HAL_UART_Receive_IT() | STM32F1：AT 返回 ERROR（命令集/参数格式错） | `ip -6 route` | R05-007-cross-porting-porting-thread-S6-4438 |
| 快照 7（Thread/Zigbee/802.15.4） | STM32F1：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | STM32F1：USART_CR2 | STM32F1：HAL_UART_Receive_DMA() | STM32F1：HAL_UART_Receive_IT 未重挂导致丢事件 | `ot-ctl state` | R05-007-cross-porting-porting-thread-S7-2181 |
| 快照 8（Thread/Zigbee/802.15.4） | STM32F1：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | STM32F1：USART_CR3 | STM32F1：HAL_GPIO_WritePin() | 树莓派 3/4/5/Zero：otbr-agent 启动失败（wpan0 不存在/协调器固件不匹配/权限） | `ot-ctl thread ifconfig up` | R05-007-cross-porting-porting-thread-S8-6955 |
| 快照 9（Thread/Zigbee/802.15.4） | STM32F1：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | STM32F1：USART_BRR | 树莓派 3/4/5/Zero：ot-ctl state | 树莓派 3/4/5/Zero：ot-ctl: Failed to connect（otbr-agent 未运行/套接字路径错） | `ot-ctl netdata show` | R05-007-cross-porting-porting-thread-S9-1509 |
| 快照 10（Thread/Zigbee/802.15.4） | STM32F1：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | STM32F1：USART_SR | 树莓派 3/4/5/Zero：ot-ctl thread ifconfig up | 树莓派 3/4/5/Zero：Thread 网络未 form/attach（dataset 未提交或 Channel/PAN ID 不匹配） | `cmake --build build --target firmware` | R05-007-cross-porting-porting-thread-S10-7216 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH=16 PAN=0x1389 ROLE=child SED=4 POLL=964ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V793 |
| V2 | `CH=18 PAN=0x1480 ROLE=child SED=1 POLL=618ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V776 |
| V3 | `CH=23 PAN=0x8A94 ROLE=child SED=3 POLL=671ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V456 |
| V4 | `CH=17 PAN=0x6EFD ROLE=child SED=4 POLL=897ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V037 |
| V5 | `CH=18 PAN=0x25A5 ROLE=child SED=2 POLL=166ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V615 |
| V6 | `CH=20 PAN=0x4B61 ROLE=child SED=3 POLL=163ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V692 |
| V7 | `CH=21 PAN=0x2E98 ROLE=child SED=4 POLL=999ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V697 |
| V8 | `CH=22 PAN=0x4653 ROLE=child SED=4 POLL=172ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V171 |
| V9 | `CH=18 PAN=0xC0DE ROLE=child SED=1 POLL=461ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V910 |
| V10 | `CH=15 PAN=0x5E52 ROLE=child SED=2 POLL=696ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V481 |

## 来源与口径

- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）

- 口径说明（R05-007-cross-porting-porting-thread）：适用 STM32F1 ↔ 树莓派 3/4/5/Zero，主题「Matter over Thread 配网」，域 Thread/Zigbee/802.15.4 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-008（同系列同表型）](./r05-cross-porting-porting-008.md)
- [上一轮同类速查表 R04](./r04-cross-porting-porting-007.md)
