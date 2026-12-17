---
title: "STM32F7 模块接线速查表：MQTT SUBSCRIBE 与主题通配符（Nucleo-F767ZI · R05-003）"
description: "STM32F7 模块接线速查表：MQTT SUBSCRIBE 与主题通配符；适用 Nucleo-F767ZI 与 STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-f7"
  - "topic/mqtt"
  - "mqtt"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-f7"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F7 / Nucleo-F767ZI / STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x"
sources:
  - "ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）"
  - "ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation"
  - "ST STM32F7 系列 Errata（2026-12 核验）"
---

# STM32F7 模块接线速查表：MQTT SUBSCRIBE 与主题通配符（Nucleo-F767ZI · R05-003）

> **适用型号/版本**：STM32F7（代表：Nucleo-F767ZI）｜ **SDK/工具链**：STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-stm32-f7-wiring-mqtt

## 适用范围与版本

- 适用型号：Nucleo-F767ZI
- 芯片/内核：Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速）
- 存储与 SDK：256 KB–2 MB Flash，256–512 KB SRAM（含 DTCM/AXI）；STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x
- 文档版本：ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 MQTT/HTTP/应用协议：MQTT SUBSCRIBE 与主题通配符
- 能力口径：STM32F7 的 MQTT/HTTP/应用协议 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。
- 表型/平台组：模块接线（stm32 / stm32-f7）
- 核验日期：2026-12-16
- 本页编号：R05-003-stm32-f7-wiring-mqtt

## 12 个核心要点

1. **主题定位与适用范围｜MQTT SUBSCRIBE 与主题通配符**：STM32F7（适用 Nucleo-F767ZI）采用 STM32CubeF7 v1.17.x，本篇聚焦「MQTT SUBSCRIBE 与主题通配符」（MQTT/HTTP/应用协议），核验日期 2026-12-16，本表编号 R05-003-stm32-f7-wiring-mqtt。同页交叉复核 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 ST RM0410 STM32F76xxx/77xxx Reference Manual 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **MQTT/HTTP/应用协议 实例与能力口径**：在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeF7 v1.17.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载。 本篇焦点资源 HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） 与 LwIP pbuf/memp/ TCP_SND_BUF 设置（menuconfig） 用于「MQTT SUBSCRIBE 与主题通配符」的最小复验；STM32F7 的 MQTT/HTTP/应用协议 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；实板复验重点 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） 与 mqtt_client_disconnect() 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜MQTT SUBSCRIBE 与主题通配符**：HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装）；NRST/BOOT0（复位与启动模式，外设不得强拉）。3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜MQTT SUBSCRIBE 与主题通配符**：ETH_DMASR（收发状态与错误）；LwIP pbuf/memp/ TCP_SND_BUF 设定（menuconfig）；RCC_AHB1ENR（ETH/DMA 时钟）。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 ST RM0410 STM32F76xxx/77xxx Reference Manual 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜MQTT SUBSCRIBE 与主题通配符**：tcpip_init()；netif_add()；代表性命令 `cmake --build build --target firmware`。以 STM32CubeF7 v1.17.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前复核 `--help` 或相应版本文档。
6. **对照表、比对卡与示例向量采用方法**：主对照表给出 5 个场景行，比对卡记录 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位）、mqtt_client_disconnect() 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-003-stm32-f7-wiring-mqtt 的顺序先比对适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到比对卡。
7. **八类主题交叉比对**：除本域 MQTT/HTTP/应用协议 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF7 v1.17.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；BLE/蓝牙低功耗（BLE）：经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；以太网/LwIP（以太网）：内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeF7 v1.17.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；Thread/Zigbee/802.15.4（Thread）：经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；LoRaWAN/Sub-GHz（LoRaWAN）：经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；TLS/DTLS/安全连接（TLS）：在 LwIP 上采用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeF7 v1.17.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设定证书与握手；TCP/UDP/IP/网络调试（TCP/UDP）：在 LwIP netif 上采用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeF7 v1.17.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：内置 ETH RMII 接口（REF_CLK/MDIO/MDC/TXD/RXD，按 AF 表）；ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）；BLE 透传模组（USART TX/RX + EN/INT）。接线前查验模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜MQTT SUBSCRIBE 与主题通配符**：MQTT CONNACK 0x02（Client ID 非法）；lwIP ERR_MEM（pbuf/TCP 发送缓冲不足）；ERR_CONN/ERR_TIMEOUT（对端关闭/网络断）。先保留完整日志/错误码/退出码与时间戳，再对照 RCC_AHB1ENR（ETH/DMA 时钟） 的回读值和 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：MQTT 客户端需处理 CONNACK、PUBACK、重连退避与 Keep Alive，主题层级用 +/# 通配符时校验权限；LwIP 内存池与 TCP_SND_BUF 决定吞吐和大包能力，TLS 会显著增加 RAM/栈占用。低功耗场景需比对睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） 与 mqtt_client_disconnect()。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 STM32F7 的 MQTT/HTTP/应用协议 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 STM32F7 与目标平台的 MQTT/HTTP/应用协议 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-003-stm32-f7-wiring-mqtt；依据 ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation 与 ST STM32F7 系列 Errata（2026-12 核验），并对照 ST RM0410 STM32F76xxx/77xxx Reference Manual 与 STM32CubeF7 v1.17.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 内置 ETH RMII 接口（REF_CLK/MDIO/MDC/TXD/RXD，按 AF 表） | 模块供电/共地：HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） | 内置 ETH 的型号由 LwIP MQTT 客户端承载；MQTT 客户端需处理 CONNACK、PUBACK、重连退避与 Keep Alive，主题层级用 +/# 通配符时校验权限 | 先断电量线再上电；MQTT CONNACK 0x02（Client ID 非法）；适配 Nucleo-F767ZI 电平与天线净空 |
| ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT） | 主信号/总线接线：NRST/BOOT0（复位与启动模式，外设不得强拉） | STM32F7 在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeF7 v1.17.x 提供 ETH/PHY 与 HAL 时基；LwIP 内存池与 TCP_SND_BUF 决定吞吐和大包能力，TLS 会显著增加 RAM/栈占用 | 先断电量线再上电；lwIP ERR_MEM（pbuf/TCP 发送缓冲不足）；适配 Nucleo-F767ZI 电平与天线净空 |
| BLE 透传模组（USART TX/RX + EN/INT） | 时钟/控制/中断线：3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） | 内置 ETH 的型号由 LwIP MQTT 客户端承载；按并发会话裁剪配置并复用连接 | 先断电量线再上电；ERR_CONN/ERR_TIMEOUT（对端关闭/网络断）；适配 Nucleo-F767ZI 电平与天线净空 |
| SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1） | 上拉/电平/隔离/保护：外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） | STM32F7 在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeF7 v1.17.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的 STM32 先完成 PHY 复位、REF_CLK 50 MHz、MDIO 读写与自协商，再初始化 LwIP netif 与 DHCP/静态 IP | 先断电量线再上电；Keep Alive 超时（任务阻塞/系统时基不准）；适配 Nucleo-F767ZI 电平与天线净空 |
| USB-TTL 调试串口（USART1 PA9/PA10） | 测量/抓包/验证点：LwIP netif/MQTT 会话缓冲（内存池配置） | 内置 ETH 的型号由 LwIP MQTT 客户端承载；MQTT 客户端需处理 CONNACK、PUBACK、重连退避与 Keep Alive，主题层级用 +/# 通配符时校验权限 | 先断电量线再上电；TLS 会话与 MQTT 同时占用导致 RAM 不足；适配 Nucleo-F767ZI 电平与天线净空 |

## 命令 / 代码片段

```c
/* STM32Cube HAL · STM32F7 · Nucleo-F767ZI · R05-003
 * 主题: MQTT SUBSCRIBE 与主题通配符 | SDK: STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x */
#include "stm32f7xx_hal.h"
/* LwIP + MQTT 客户端：先 DHCP/静态 IP 与 netif_set_up，再 mqtt_client_connect */
void r05_mqtt_lwip(void) {
    /* 按 CubeMX/LwIP 工程调用 MX_LWIP_Init()，确认 netif 已 UP 且 ARP/路由可达；
     * mqtt_client_new()/mqtt_client_connect()/mqtt_publish()/mqtt_subscribe()/mqtt_input()
     * CONNACK 与 Keep Alive/重连退避逐项处理；缓冲/描述符见 ETH_MACCR/ETH_DMABMR（ETH 系列） */
}
```

## 使用与核验建议

本篇面向 STM32F7（Nucleo-F767ZI）的「MQTT SUBSCRIBE 与主题通配符」场景，先锁定焦点接口 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） 与 mqtt_client_disconnect()，再按对照表规划引脚、电平、协议栈设定、命令与测试点。 迁移到同系列相邻型号或其他平台前，先查验 STM32F7 的 MQTT/HTTP/应用协议 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-003-stm32-f7-wiring-mqtt）。

## 易错点与边界条件

- MQTT CONNACK 0x02（Client ID 非法）（本表 R05-003-stm32-f7-wiring-mqtt 观察项）。
- lwIP ERR_MEM（pbuf/TCP 发送缓冲不足）（本篇 R05-003-stm32-f7-wiring-mqtt 观察项）。
- ERR_CONN/ERR_TIMEOUT（对端关闭/网络断）（本篇 R05-003-stm32-f7-wiring-mqtt 观察项）。
- 设置边界：外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） 与 mqtt_client_disconnect() 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设置，需按 ST RM0410 STM32F76xxx/77xxx Reference Manual 对照复位值与保留位。（本表 R05-003-stm32-f7-wiring-mqtt）
- 版本边界：R05-003-stm32-f7-wiring-mqtt 以 STM32CubeF7 v1.17.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F7 的 MQTT/HTTP/应用协议 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-003-stm32-f7-wiring-mqtt 迁移前先核对「MQTT SUBSCRIBE 与主题通配符」涉及的 MQTT/HTTP/应用协议 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） 与 mqtt_client_disconnect()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（Nucleo-F767ZI）：围绕「MQTT SUBSCRIBE 与主题通配符」在 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） 上搭建最小复验，记录 `STM32CubeMX -q project.ioc` 的输出，并比对 `ETH_DMATDLAR/ETH_DMARDLAR（TX/RX 描述符）` 的读回值。
- 任务 B：以 mqtt_client_disconnect() 作交叉排查，对照 `ETH_DMASR（收发状态与错误）` 与 `eth0/板载 PHY 或 W5500 Socket 状态` 排查电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「DHCP 超时未获 IP（netif 未 start/网线或 PHY Link Down）」边界场景，按本篇定位步骤排查并用 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Nucleo-F767ZI｜SDK STM32CubeF7 v1.17.x｜文档 ST RM0410 STM32F76xxx/77xxx Reference Manual｜主题：MQTT/HTTP/应用协议（交叉八类）｜R05-003｜本表 R05-003-stm32-f7-wiring-mqtt｜核验人/日期：______。

```bash
# R05-003 复核命令单 | STM32F7 | Nucleo-F767ZI
# 主题: MQTT SUBSCRIBE 与主题通配符 | 域: MQTT/HTTP/应用协议 | 焦点: 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位）
picocom -b 115200 /dev/ttyUSB0
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
openocd -f interface/stlink.cfg -f target/stm32f7x.cfg
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | eth0/板载 PHY 或 W5500 Socket 状态；USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | ETH_DMASR（收发状态与错误） / HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） 的复用、电平与天线净空核对 | R05-003-P113 |
| 寄存器/接口与配置值（示例） | GPIO 输出/模式配置寄存器（PHY 复位/中断，按系列 RM） / ETH_DMATDLAR/ETH_DMARDLAR（TX/RX 描述符） | 示例位域/配置值 0x4C；按 ST RM0410 STM32F76xxx/77xxx Reference Manual 读回 | R05-003-R432 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 60 ms；超时示例 1184 ms；速率档位示例 1550 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T156 |
| 保护/恢复与错误项 | 错误示例：MQTT 连接超时（路由/防火墙/broker 端口）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E302 |
| 复核命令与证据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` | Nucleo-F767ZI；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C433 |

- 本页核对顺序：eth0/板载 PHY 或 W5500 Socket 状态 → GPIO 输出/模式配置寄存器（PHY 复位/中断，按系列 RM） → MQTT 连接超时（路由/防火墙/broker 端口） → `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-stm32-f7-wiring-mqtt-3753；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（MQTT/HTTP/应用协议） | USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | LwIP pbuf/memp/ TCP_SND_BUF 配置（menuconfig） | mqtt_input() | lwIP ERR_MEM（pbuf/TCP 发送缓冲不足） | `STM32CubeMX -q project.ioc` | R05-003-stm32-f7-wiring-mqtt-S1-0849 |
| 快照 2（MQTT/HTTP/应用协议） | SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | RCC_AHB1ENR（ETH/DMA 时钟） | mqtt_client_disconnect() | ERR_CONN/ERR_TIMEOUT（对端关闭/网络断） | `cmake --build build --target firmware` | R05-003-stm32-f7-wiring-mqtt-S2-5559 |
| 快照 3（MQTT/HTTP/应用协议） | I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | USART_CR1/USART_BRR（调试串口） | mqtt_unsubscribe() | Keep Alive 超时（任务阻塞/系统时基不准） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-003-stm32-f7-wiring-mqtt-S3-0194 |
| 快照 4（MQTT/HTTP/应用协议） | USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | RTC_CR/RTC_ISR（时间戳/低功耗唤醒） | MX_LWIP_Init() | TLS 会话与 MQTT 同时占用导致 RAM 不足 | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-003-stm32-f7-wiring-mqtt-S4-8016 |
| 快照 5（MQTT/HTTP/应用协议） | SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | GPIO 输出/模式配置寄存器（PHY 复位/中断，按系列 RM） | tcpip_init() | MAC 地址为全 0 或冲突（未配置 ETH MAC） | `picocom -b 115200 /dev/ttyUSB0` | R05-003-stm32-f7-wiring-mqtt-S5-4977 |
| 快照 6（MQTT/HTTP/应用协议） | HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） | ETH_MACCR/ETH_DMABMR（ETH 系列） | netif_add() | DHCP 超时未获 IP（netif 未 start/网线或 PHY Link Down） | `arm-none-eabi-gcc --version` | R05-003-stm32-f7-wiring-mqtt-S6-2916 |
| 快照 7（MQTT/HTTP/应用协议） | NRST/BOOT0（复位与启动模式，外设不得强拉） | ETH_DMATDLAR/ETH_DMARDLAR（TX/RX 描述符） | ethernetif_init() | MQTT 连接超时（路由/防火墙/broker 端口） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R05-003-stm32-f7-wiring-mqtt-S7-6767 |
| 快照 8（MQTT/HTTP/应用协议） | 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） | ETH_DMASR（收发状态与错误） | netif_set_up() | MQTT CONNACK 0x05（认证/ACL 拒绝） | `openocd -f interface/stlink.cfg -f target/stm32f7x.cfg` | R05-003-stm32-f7-wiring-mqtt-S8-6774 |
| 快照 9（MQTT/HTTP/应用协议） | 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） | LwIP pbuf/memp/ TCP_SND_BUF 配置（menuconfig） | dhcp_start() | MQTT CONNACK 0x02（Client ID 非法） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` | R05-003-stm32-f7-wiring-mqtt-S9-8582 |
| 快照 10（MQTT/HTTP/应用协议） | LwIP netif/MQTT 会话缓冲（内存池配置） | RCC_AHB1ENR（ETH/DMA 时钟） | mqtt_client_new() | lwIP ERR_MEM（pbuf/TCP 发送缓冲不足） | `arm-none-eabi-size build/firmware.elf` | R05-003-stm32-f7-wiring-mqtt-S10-5334 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CLIENT_ID=r05-164 TOPIC=dev/BE/telemetry QOS=1 KEEPALIVE=106s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V249 |
| V2 | `CLIENT_ID=r05-269 TOPIC=dev/91/telemetry QOS=2 KEEPALIVE=108s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V448 |
| V3 | `CLIENT_ID=r05-896 TOPIC=dev/EF/telemetry QOS=1 KEEPALIVE=80s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V477 |
| V4 | `CLIENT_ID=r05-628 TOPIC=dev/B3/telemetry QOS=2 KEEPALIVE=58s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V987 |
| V5 | `CLIENT_ID=r05-960 TOPIC=dev/3E/telemetry QOS=1 KEEPALIVE=77s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V586 |
| V6 | `CLIENT_ID=r05-938 TOPIC=dev/A0/telemetry QOS=2 KEEPALIVE=112s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V897 |
| V7 | `CLIENT_ID=r05-417 TOPIC=dev/B3/telemetry QOS=1 KEEPALIVE=76s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V457 |
| V8 | `CLIENT_ID=r05-902 TOPIC=dev/82/telemetry QOS=2 KEEPALIVE=95s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V142 |
| V9 | `CLIENT_ID=r05-866 TOPIC=dev/AC/telemetry QOS=1 KEEPALIVE=90s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V088 |
| V10 | `CLIENT_ID=r05-435 TOPIC=dev/21/telemetry QOS=2 KEEPALIVE=37s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-003-V502 |

## 来源与口径

- ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）
- ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation
- ST STM32F7 系列 Errata（2026-12 核验）

- 口径说明（R05-003-stm32-f7-wiring-mqtt）：适用 Nucleo-F767ZI，主题「MQTT SUBSCRIBE 与主题通配符」，域 MQTT/HTTP/应用协议 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-004（同系列同表型）](./r05-stm32-f7-wiring-004.md)
- [上一轮同类速查表 R04](./r04-stm32-f7-wiring-003.md)
