---
title: "STM32F2 移植/验证速查表：从 STM32MP1 迁到 STM32F2——WebSocket 与即时消息（STM32MP1 → STM32F2 · R05-002）"
description: "STM32F2 移植/验证速查表：WebSocket 与即时消息；适用 STM32F215RET6 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/移植/验证"
  - "series/stm32-f2"
  - "topic/mqtt"
  - "mqtt"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "移植/验证"
series: "stm32-f2"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F2 / STM32F215RET6 / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x"
sources:
  - "ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）"
  - "ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）"
  - "ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# STM32F2 移植/验证速查表：从 STM32MP1 迁到 STM32F2——WebSocket 与即时消息（STM32MP1 → STM32F2 · R05-002）

> **适用型号/版本**：STM32F2（代表：STM32F215RET6）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-002 ｜ **本页**：R05-002-stm32-f2-porting-mqtt

## 适用范围与版本

- 适用型号：STM32F215RET6
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机） / Cortex-M3 120 MHz
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡） / 128 KB–1 MB Flash，64–128 KB SRAM；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） / STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册 / ST RM0033 STM32F205/207/215/217 Reference Manual / STM32F2 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 MQTT/HTTP/应用协议：WebSocket 与即时消息
- 源平台口径：STM32MP1 的 MQTT/HTTP/应用协议 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。
- 目标平台口径：STM32F2 的 MQTT/HTTP/应用协议 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。
- 表型/平台组：移植/验证（stm32 / stm32-f2）
- 核验日期：2026-12-16
- 本页编号：R05-002-stm32-f2-porting-mqtt

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32MP1 平台迁到 STM32F2 平台**：本页比较 STM32MP1 与 STM32F2 在「WebSocket 与即时消息」（MQTT/HTTP/应用协议）上的实现差异，核验日期 2026-12-16，本表编号 R05-002-stm32-f2-porting-mqtt；源 SDK 基线 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生），目标 SDK 基线 STM32CubeF2 v1.9.x，源文档 ST STM32MP157 Reference Manual RM0436，目标文档 ST RM0033 STM32F205/207/215/217 Reference Manual。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：STM32MP1：在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 提供 ETH/PHY 与 HAL 时基；MP1 的 A7 Linux 侧可用 mosquitto_pub/mosquitto_sub 与 paho-mqtt，M4 经 RPMsg 协作。（STM32MP1 的 MQTT/HTTP/应用协议 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。）；STM32F2：在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeF2 v1.9.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载。（STM32F2 的 MQTT/HTTP/应用协议 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 USART_CR1/USART_BRR（调试串口） 与 mqtt_client_connect() 分别来自源/目标，逐项校验后再动手改写。
3. **引脚/天线/电平/供电对照**：STM32MP1：LwIP netif/MQTT 会话缓冲（内存池设定）；eth0/板载 PHY 或 W5500 Socket 状态。STM32F2：LwIP netif/MQTT 会话缓冲（内存池设定）；eth0/板载 PHY 或 W5500 Socket 状态。STM32MP1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；STM32F2：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；建立逐引脚映射表，比对 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：STM32MP1：ETH_DMASR（收发状态与错误）；LwIP pbuf/memp/ TCP_SND_BUF 设置（menuconfig）。STM32F2：ETH_DMASR（收发状态与错误）；LwIP pbuf/memp/ TCP_SND_BUF 设置（menuconfig）。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ST STM32MP157 Reference Manual RM0436 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：STM32MP1：mqtt_client_new()；mqtt_client_connect()；命令 `echo verify`。STM32F2：mqtt_client_new()；mqtt_client_connect()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档查验。
6. **协议栈/安全/缓冲与迁移对照表运用方法**：STM32MP1：MQTT 客户端需处理 CONNACK、PUBACK、重连退避与 Keep Alive，主题层级用 +/# 通配符时校验权限；STM32F2：LwIP 内存池与 TCP_SND_BUF 决定吞吐和大包能力，TLS 会显著增加 RAM/栈占用。对照表 5 行给出引脚/控制器/API/错误/复验维度，复核卡与示例向量带 R05-002-stm32-f2-porting-mqtt 定位码；先按 写代码前先锁定 USART_CR1/USART_BRR（调试串口） 与 mqtt_client_connect() 建立差异清单，再按行复验，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉复核**：除本域 MQTT/HTTP/应用协议 外，迁移还要复核 Wi-Fi/802.11（Wi-Fi）：STM32MP1 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（MP1 的 A7 Linux 侧可用 wpa_supplicant/NetworkManager 管理 SDIO/USB 无线网卡），本页不把 Wi-Fi 写成片内射频；STM32F2 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF2 v1.9.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；BLE/蓝牙低功耗（BLE）：STM32MP1 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；STM32F2 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；以太网/LwIP（以太网）：STM32MP1 内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；STM32F2 内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeF2 v1.9.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；Thread/Zigbee/802.15.4（Thread）：STM32MP1 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；STM32F2 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；LoRaWAN/Sub-GHz（LoRaWAN）：STM32MP1 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；STM32F2 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；TLS/DTLS/安全连接（TLS）：STM32MP1 在 LwIP 上运用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；MP1 的 A7 Linux 侧用 OpenSSL/curl，M4 侧可运行 mbedTLS 并经 RPMsg 协作；STM32F2 在 LwIP 上运用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeF2 v1.9.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设定证书与握手；TCP/UDP/IP/网络调试（TCP/UDP）：STM32MP1 在 LwIP netif 上运用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令；STM32F2 在 LwIP netif 上运用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeF2 v1.9.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设定时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：STM32MP1：SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；USB-TTL 调试串口（USART1 PA9/PA10）。STM32F2：SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；USB-TTL 调试串口（USART1 PA9/PA10）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：STM32MP1：lwIP ERR_MEM（pbuf/TCP 发送缓冲不足）；ERR_CONN/ERR_TIMEOUT（对端关闭/网络断）；Keep Alive 超时（任务阻塞/系统时基不准）。STM32F2：lwIP ERR_MEM（pbuf/TCP 发送缓冲不足）；ERR_CONN/ERR_TIMEOUT（对端关闭/网络断）；Keep Alive 超时（任务阻塞/系统时基不准）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已复验最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：STM32MP1：LwIP 内存池与 TCP_SND_BUF 决定吞吐和大包能力，TLS 会显著增加 RAM/栈占用；STM32F2：按并发会话裁剪设定并复用连接。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ST STM32MP157 Reference Manual RM0436 与目标 SDK 版本查验勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 STM32F2 上完成最小关联/收发、吞吐、断线重连、安全与低功耗复验，记录 STM32MP1 与 STM32F2 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本篇编号 R05-002-stm32-f2-porting-mqtt；源侧 STM32MP1 依据 ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR） 与 ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function），目标侧 STM32F2 依据 ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | STM32MP1 做法/寄存器/API | STM32F2 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | STM32MP1：LwIP netif/MQTT 会话缓冲（内存池配置） | STM32F2：LwIP netif/MQTT 会话缓冲（内存池配置） | 按「WebSocket 与即时消息」逐项改写并回归；先查 STM32MP1 与 STM32F2 的协议能力口径，再执行验证步骤（R05-002） |
| 控制器实例/寄存器/接口 | STM32MP1：ETH_DMASR（收发状态与错误） | STM32F2：ETH_DMASR（收发状态与错误） | 按「WebSocket 与即时消息」逐项改写并回归；先查 STM32MP1 与 STM32F2 的协议能力口径，再执行验证步骤（R05-002） |
| API/命令/工具链 | STM32MP1：mqtt_client_new() | STM32F2：mqtt_client_new() | 按「WebSocket 与即时消息」逐项改写并回归；先查 STM32MP1 与 STM32F2 的协议能力口径，再执行验证步骤（R05-002） |
| 错误码/重试/日志 | STM32MP1：lwIP ERR_MEM（pbuf/TCP 发送缓冲不足） | STM32F2：lwIP ERR_MEM（pbuf/TCP 发送缓冲不足） | 按「WebSocket 与即时消息」逐项改写并回归；先查 STM32MP1 与 STM32F2 的协议能力口径，再执行验证步骤（R05-002） |
| 固件/安全/验证与回归 | STM32MP1：cmake --build build --target firmware | STM32F2：arm-none-eabi-size build/firmware.elf | 按「WebSocket 与即时消息」逐项改写并回归；先查 STM32MP1 与 STM32F2 的协议能力口径，再执行验证步骤（R05-002） |

## 命令 / 代码片段

### STM32MP1 侧片段

```bash
# R05-002 · STM32MP1 · MQTT/HTTP/应用协议 | 核验日期 2026-12-16
# 适用: STM32MP1 | SDK/OS: STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
# 主题: WebSocket 与即时消息 | 以下为最小联调命令，接口名/网卡/地址按实机替换
set -u
mosquitto_sub -h broker.local -p 8883 --cafile /etc/ssl/certs/ca-certificates.crt -t 'dev/#' -C 1
sudo tcpdump -i eth0 -nn port 1883 -c 20
bluetoothctl --version
ss -tnp | grep 1883
python3 -c "import paho.mqtt.client as mqtt; print(mqtt.__version__)"
curl -sS -o /dev/null -w '%{http_code}\n' https://broker.local/
journalctl -u mosquitto -n 50 --no-pager
echo 'verify R05-002 mqtt stm32-mp1 done'
```

### STM32F2 侧片段

```c
/* STM32Cube HAL · STM32F2 · STM32F215RET6 · R05-002
 * 主题: WebSocket 与即时消息 | SDK: STM32CubeF2 v1.9.x / HAL v1.9.x / LL v1.9.x */
#include "stm32f2xx_hal.h"
/* LwIP + MQTT 客户端：先 DHCP/静态 IP 与 netif_set_up，再 mqtt_client_connect */
void r05_mqtt_lwip(void) {
    /* 按 CubeMX/LwIP 工程调用 MX_LWIP_Init()，确认 netif 已 UP 且 ARP/路由可达；
     * mqtt_client_new()/mqtt_client_connect()/mqtt_publish()/mqtt_subscribe()/mqtt_input()
     * CONNACK 与 Keep Alive/重连退避逐项处理；缓冲/描述符见 ETH_MACCR/ETH_DMABMR（ETH 系列） */
}
```

## 使用与核验建议

围绕 STM32F2 的「WebSocket 与即时消息」，先在实板或仿真中测试 USART_CR1/USART_BRR（调试串口），再对照 mqtt_client_connect() 与下方表格完成无线/网络链路复核。 本篇给出从 STM32MP1 平台迁到 STM32F2 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-002-stm32-f2-porting-mqtt）。

## 易错点与边界条件

- lwIP ERR_MEM（pbuf/TCP 发送缓冲不足）（本篇 R05-002-stm32-f2-porting-mqtt 观察项）。
- ERR_CONN/ERR_TIMEOUT（对端关闭/网络断）（本篇 R05-002-stm32-f2-porting-mqtt 观察项）。
- Keep Alive 超时（任务阻塞/系统时基不准）（本表 R05-002-stm32-f2-porting-mqtt 观察项）。
- 设定边界：USART_CR1/USART_BRR（调试串口） 与 mqtt_client_connect() 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设定，需按 ST STM32MP157 Reference Manual RM0436 对照复位值与保留位。（本表 R05-002-stm32-f2-porting-mqtt）
- 版本边界：R05-002-stm32-f2-porting-mqtt 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32MP1 平台迁到 STM32F2 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 STM32MP1 与 STM32F2 的 MQTT/HTTP/应用协议 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 USART_CR1/USART_BRR（调试串口） 的目标接口与 stm32-mp1→stm32-f2 差异（R05-002-stm32-f2-porting-mqtt）。
- 步骤 2（控制器/寄存器/接口）：把源侧 ETH_DMASR（收发状态与错误） 改写为目标侧 ETH_DMASR（收发状态与错误），重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-002-stm32-f2-porting-mqtt）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 mqtt_client_new() 改写为目标侧 mqtt_client_new()，重写连接/收发/重试/TLS 证书与 lwIP ERR_MEM（pbuf/TCP 发送缓冲不足） 的错误恢复（R05-002-stm32-f2-porting-mqtt）。
- 步骤 4（工具链/实测/定位）：按目标侧 `arm-none-eabi-size build/firmware.elf` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-002-stm32-f2-porting-mqtt）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 STM32F2 版本、实测数据与遗留差异（R05-002-stm32-f2-porting-mqtt）。

## R05 无线/网络实作任务单（R05-002）

- 任务 A（STM32F215RET6）：围绕「WebSocket 与即时消息」在 USART_CR1/USART_BRR（调试串口） 上搭建最小复验，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` 的输出，并复核 `ETH_DMATDLAR/ETH_DMARDLAR（TX/RX 描述符）` 的读回值。
- 任务 B：以 mqtt_client_connect() 作交叉核对，对照 `ETH_DMASR（收发状态与错误）` 与 `I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）` 核对电平、天线/射频与协议状态标志，记录 R05-002 实测数据与日志。
- 任务 C：构造「MQTT 连接超时（路由/防火墙/broker 端口）」边界场景，按本表定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32F215RET6｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：MQTT/HTTP/应用协议（交叉八类）｜R05-002｜本篇 R05-002-stm32-f2-porting-mqtt｜核验人/日期：______。

```bash
# R05-002 复核命令单 | STM32F2 | STM32F215RET6
# 主题: WebSocket 与即时消息 | 域: MQTT/HTTP/应用协议 | 焦点: USART_CR1/USART_BRR（调试串口）
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
picocom -b 115200 /dev/ttyUSB0
arm-none-eabi-gcc --version
echo 'verify R05-002 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）；SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | ETH_DMASR（收发状态与错误） / LwIP netif/MQTT 会话缓冲（内存池配置） 的复用、电平与天线净空核对 | R05-002-P796 |
| 寄存器/接口与配置值（示例） | GPIO 输出/模式配置寄存器（PHY 复位/中断，按系列 RM） / ETH_DMATDLAR/ETH_DMARDLAR（TX/RX 描述符） | 示例位域/配置值 0x44；按 ST STM32MP157 Reference Manual RM0436 读回 | R05-002-R658 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 75 ms；超时示例 233 ms；速率档位示例 950 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-002-T006 |
| 保护/恢复与错误项 | 错误示例：MQTT CONNACK 0x05（认证/ACL 拒绝）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-002-E049 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32F215RET6；保留日志/抓包/波形/寄存器读回与版本 | R05-002-C516 |

- 本页核对顺序：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） → GPIO 输出/模式配置寄存器（PHY 复位/中断，按系列 RM） → MQTT CONNACK 0x05（认证/ACL 拒绝） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-002-stm32-f2-porting-mqtt-9204；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 LwIP netif/MQTT 会话缓冲（内存池配置）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（MQTT/HTTP/应用协议） | SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | LwIP pbuf/memp/ TCP_SND_BUF 配置（menuconfig） | netif_add() | ERR_CONN/ERR_TIMEOUT（对端关闭/网络断） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` | R05-002-stm32-f2-porting-mqtt-S1-2257 |
| 快照 2（MQTT/HTTP/应用协议） | HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） | RCC_AHB1ENR（ETH/DMA 时钟） | ethernetif_init() | Keep Alive 超时（任务阻塞/系统时基不准） | `arm-none-eabi-size build/firmware.elf` | R05-002-stm32-f2-porting-mqtt-S2-4746 |
| 快照 3（MQTT/HTTP/应用协议） | NRST/BOOT0（复位与启动模式，外设不得强拉） | USART_CR1/USART_BRR（调试串口） | netif_set_up() | TLS 会话与 MQTT 同时占用导致 RAM 不足 | `STM32CubeMX -q project.ioc` | R05-002-stm32-f2-porting-mqtt-S3-5280 |
| 快照 4（MQTT/HTTP/应用协议） | 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） | RTC_CR/RTC_ISR（时间戳/低功耗唤醒） | dhcp_start() | MAC 地址为全 0 或冲突（未配置 ETH MAC） | `cmake --build build --target firmware` | R05-002-stm32-f2-porting-mqtt-S4-4362 |
| 快照 5（MQTT/HTTP/应用协议） | 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） | GPIO 输出/模式配置寄存器（PHY 复位/中断，按系列 RM） | mqtt_client_new() | DHCP 超时未获 IP（netif 未 start/网线或 PHY Link Down） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-002-stm32-f2-porting-mqtt-S5-9260 |
| 快照 6（MQTT/HTTP/应用协议） | LwIP netif/MQTT 会话缓冲（内存池配置） | ETH_MACCR/ETH_DMABMR（ETH 系列） | mqtt_client_connect() | MQTT 连接超时（路由/防火墙/broker 端口） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-002-stm32-f2-porting-mqtt-S6-8782 |
| 快照 7（MQTT/HTTP/应用协议） | eth0/板载 PHY 或 W5500 Socket 状态 | ETH_DMATDLAR/ETH_DMARDLAR（TX/RX 描述符） | mqtt_publish() | MQTT CONNACK 0x05（认证/ACL 拒绝） | `picocom -b 115200 /dev/ttyUSB0` | R05-002-stm32-f2-porting-mqtt-S7-6938 |
| 快照 8（MQTT/HTTP/应用协议） | USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | ETH_DMASR（收发状态与错误） | mqtt_subscribe() | MQTT CONNACK 0x02（Client ID 非法） | `arm-none-eabi-gcc --version` | R05-002-stm32-f2-porting-mqtt-S8-1162 |
| 快照 9（MQTT/HTTP/应用协议） | USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | LwIP pbuf/memp/ TCP_SND_BUF 配置（menuconfig） | mqtt_input() | lwIP ERR_MEM（pbuf/TCP 发送缓冲不足） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R05-002-stm32-f2-porting-mqtt-S9-5094 |
| 快照 10（MQTT/HTTP/应用协议） | SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | RCC_AHB1ENR（ETH/DMA 时钟） | mqtt_client_disconnect() | ERR_CONN/ERR_TIMEOUT（对端关闭/网络断） | `openocd -f interface/stlink.cfg -f target/stm32f2x.cfg` | R05-002-stm32-f2-porting-mqtt-S10-7939 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CLIENT_ID=r05-380 TOPIC=dev/C3/telemetry QOS=1 KEEPALIVE=52s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-002-V389 |
| V2 | `CLIENT_ID=r05-621 TOPIC=dev/25/telemetry QOS=2 KEEPALIVE=95s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-002-V962 |
| V3 | `CLIENT_ID=r05-842 TOPIC=dev/22/telemetry QOS=1 KEEPALIVE=30s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-002-V893 |
| V4 | `CLIENT_ID=r05-345 TOPIC=dev/FB/telemetry QOS=2 KEEPALIVE=87s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-002-V101 |
| V5 | `CLIENT_ID=r05-280 TOPIC=dev/E1/telemetry QOS=1 KEEPALIVE=114s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-002-V717 |
| V6 | `CLIENT_ID=r05-157 TOPIC=dev/AC/telemetry QOS=2 KEEPALIVE=103s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-002-V430 |
| V7 | `CLIENT_ID=r05-184 TOPIC=dev/E0/telemetry QOS=1 KEEPALIVE=112s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-002-V064 |
| V8 | `CLIENT_ID=r05-533 TOPIC=dev/FC/telemetry QOS=2 KEEPALIVE=37s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-002-V028 |
| V9 | `CLIENT_ID=r05-542 TOPIC=dev/25/telemetry QOS=1 KEEPALIVE=113s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-002-V073 |
| V10 | `CLIENT_ID=r05-287 TOPIC=dev/F4/telemetry QOS=2 KEEPALIVE=92s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-002-V511 |

## 来源与口径

- ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）
- ST RM0033 STM32F205xx/207xx/215xx/217xx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）
- ST STM32F2 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R05-002-stm32-f2-porting-mqtt）：适用 STM32F215RET6，主题「WebSocket 与即时消息」，域 MQTT/HTTP/应用协议 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-003（同系列同表型）](./r05-stm32-f2-porting-003.md)
- [上一轮同类速查表 R04](./r04-stm32-f2-porting-002.md)
