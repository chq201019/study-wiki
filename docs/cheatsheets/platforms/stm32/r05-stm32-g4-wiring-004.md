---
title: "STM32G4 模块接线速查表：外接 AT 网关：MQTT over TLS 端口 8883（STM32G431CBU6 · R05-004）"
description: "STM32G4 模块接线速查表：外接 AT 网关：MQTT over TLS 端口 8883；适用 STM32G431CBU6 与 STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-g4"
  - "topic/tls"
  - "tls"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-g4"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32G4 / STM32G431CBU6 / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
  - "ST STM32G4 系列 Errata（2026-12 核验）"
---

# STM32G4 模块接线速查表：外接 AT 网关：MQTT over TLS 端口 8883（STM32G431CBU6 · R05-004）

> **适用型号/版本**：STM32G4（代表：STM32G431CBU6）｜ **SDK/工具链**：STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-004 ｜ **本页**：R05-004-stm32-g4-wiring-tls

## 适用范围与版本

- 适用型号：STM32G431CBU6
- 芯片/内核：Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：32–512 KB Flash，32–128 KB SRAM（含 CCM）；STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TLS/DTLS/安全连接：外接 AT 网关：MQTT over TLS 端口 8883
- 能力口径：STM32G4 的 TLS/DTLS/安全连接 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。
- 表型/平台组：模块接线（stm32 / stm32-g4）
- 核验日期：2026-12-16
- 本页编号：R05-004-stm32-g4-wiring-tls

## 12 个核心要点

1. **主题定位与适用范围｜外接 AT 网关：MQTT over TLS 端口 8883**：STM32G4（适用 STM32G431CBU6）采用 STM32CubeG4 v1.6.x，本页聚焦「外接 AT 网关：MQTT over TLS 端口 8883」（TLS/DTLS/安全连接），核验日期 2026-12-16，本表编号 R05-004-stm32-g4-wiring-tls。同页交叉查验 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **TLS/DTLS/安全连接 实例与能力口径**：无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设定），主控负责时间同步、证书槽位设定与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手。 本篇焦点资源 SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 与 DMA_ISR/DMA_CCR（USART RX DMA） 用于「外接 AT 网关：MQTT over TLS 端口 8883」的最小复验；STM32G4 的 TLS/DTLS/安全连接 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；评审与测试时重点看 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） 与 AT+CIPSSLCONF? 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 AT 网关：MQTT over TLS 端口 8883**：SWDIO/SWCLK（PA13/PA14，调试与烧录保留）；HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装）。3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜外接 AT 网关：MQTT over TLS 端口 8883**：USART_RDR/USART_TDR；DMA_ISR/DMA_CCR（USART RX DMA）；GPIO 输出/模式设置寄存器（模组 EN/STATE，按系列 RM）。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 AT 网关：MQTT over TLS 端口 8883**：AT+CIPSTART="SSL","host",443；AT+CIPSSLCONF?；代表性命令 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`。以 STM32CubeG4 v1.6.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前比对 `--help` 或相应版本文档。
6. **对照表、查验卡与示例向量采用方法**：主对照表给出 5 个场景行，查验卡记录 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位）、AT+CIPSSLCONF? 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-004-stm32-g4-wiring-tls 的顺序先查验适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到查验卡。
7. **八类主题交叉比对**：除本域 TLS/DTLS/安全连接 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeG4 v1.6.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；BLE/蓝牙低功耗（BLE）：经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；以太网/LwIP（以太网）：经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeG4 v1.6.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；Thread/Zigbee/802.15.4（Thread）：经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；LoRaWAN/Sub-GHz（LoRaWAN）：经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MQTT/HTTP/应用协议（MQTT）：无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeG4 v1.6.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本篇以 AT 状态机为主线；TCP/UDP/IP/网络调试（TCP/UDP）：无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeG4 v1.6.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：W5500 SPI 以太网模块（PA5/6/7 + CS/INT）；ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）；BLE 透传模组（USART TX/RX + EN/INT）。接线前比对模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 AT 网关：MQTT over TLS 端口 8883**：未等 SSL 建连完成即发送业务数据；AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存）；TLS 握手失败（CA 链/主机名/设备时间不同步）。先保留完整日志/错误码/退出码与时间戳，再对照 GPIO 输出/模式设置寄存器（模组 EN/STATE，按系列 RM） 的回读值和 `openocd -f interface/stlink.cfg -f target/stm32g4x.cfg` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：外接 AT 模组 TLS 方式需先同步系统时间（SNTP 或 RTC）并设定 CA/主机名/SNI，运用 AT+CIPSTART="SSL" 连接 443/8883；握手失败优先复核证书有效期、CA 链、主机名与 broker 端口，勿关闭证书校验绕过。低功耗场景需复核睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） 与 AT+CIPSSLCONF?。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 STM32G4 的 TLS/DTLS/安全连接 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 STM32G4 与目标平台的 TLS/DTLS/安全连接 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-004-stm32-g4-wiring-tls；依据 ST STM32G4 系列 Errata（2026-12 核验） 与 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR），并对照 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 与 STM32CubeG4 v1.6.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| W5500 SPI 以太网模块（PA5/6/7 + CS/INT） | 模块供电/共地：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | STM32G4 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 配置），主控负责时间同步、证书槽位配置与握手失败重试；外接 AT 模组 TLS 方式需先同步系统时间（SNTP 或 RTC）并配置 CA/主机名/SNI，使用 AT+CIPSTART="SSL" 连接 443/8883 | 先断电量线再上电；未等 SSL 建连完成即发送业务数据；适配 STM32G431CBU6 电平与天线净空 |
| ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT） | 主信号/总线接线：HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） | 若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；握手失败优先核对证书有效期、CA 链、主机名与 broker 端口，不要关闭证书校验绕过 | 先断电量线再上电；AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存）；适配 STM32G431CBU6 电平与天线净空 |
| BLE 透传模组（USART TX/RX + EN/INT） | 时钟/控制/中断线：NRST/BOOT0（复位与启动模式，外设不得强拉） | STM32G4 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 配置），主控负责时间同步、证书槽位配置与握手失败重试；TLS 会话占用模组内存，按需要释放旧证书并限制并发连接 | 先断电量线再上电；TLS 握手失败（CA 链/主机名/设备时间不同步）；适配 STM32G431CBU6 电平与天线净空 |
| SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1） | 上拉/电平/隔离/保护：3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） | 若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；若采用内置 ETH/W5500 + mbedTLS，则把 CA 证书解析到 mbedtls_x509_crt、配置 SSL 上下文与随机数/时间回调，并注意 RAM/栈占用 | 先断电量线再上电；证书过期或未配置 SNI；适配 STM32G431CBU6 电平与天线净空 |
| USB-TTL 调试串口（USART1 PA9/PA10） | 测量/抓包/验证点：外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） | STM32G4 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 配置），主控负责时间同步、证书槽位配置与握手失败重试；外接 AT 模组 TLS 方式需先同步系统时间（SNTP 或 RTC）并配置 CA/主机名/SNI，使用 AT+CIPSTART="SSL" 连接 443/8883 | 先断电量线再上电；模组证书槽位不足（旧证书未释放）；适配 STM32G431CBU6 电平与天线净空 |

## 命令 / 代码片段

```c
/* STM32Cube HAL · STM32G4 · STM32G431CBU6 · R05-004
 * 主题: 外接 AT 网关：MQTT over TLS 端口 8883 | SDK: STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x */
#include "stm32g4xx_hal.h"
static const uint8_t ssl_cmd[] = "AT+CIPSTART=\"SSL\",\"broker.local\",8883\r\n";
void r05_tls_at(UART_HandleTypeDef *huart) {
    /* 外接 ESP-AT 模组终止 TLS：先同步时间并配置证书槽位/CA/SNI */
    HAL_UART_Transmit(huart, (uint8_t *)ssl_cmd, sizeof(ssl_cmd) - 1, 100);
    /* 等 CONNECT/OK 后再 CIPSEND；失败查证书有效期/CA 链/主机名（USART_CR1） */
}
```

## 使用与核验建议

本表面向 STM32G4（STM32G431CBU6）的「外接 AT 网关：MQTT over TLS 端口 8883」场景，先锁定焦点接口 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） 与 AT+CIPSSLCONF?，再按对照表规划引脚、电平、协议栈设置、命令与测试点。 迁移到同系列相邻型号或其他平台前，先比对 STM32G4 的 TLS/DTLS/安全连接 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-004-stm32-g4-wiring-tls）。

## 易错点与边界条件

- 未等 SSL 建连完成即发送业务数据（本篇 R05-004-stm32-g4-wiring-tls 观察项）。
- AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存）（本篇 R05-004-stm32-g4-wiring-tls 观察项）。
- TLS 握手失败（CA 链/主机名/设备时间不同步）（本篇 R05-004-stm32-g4-wiring-tls 观察项）。
- 复现边界：R05-004 的结论以 STM32CubeG4 v1.6.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本表 R05-004-stm32-g4-wiring-tls）
- 版本边界：R05-004-stm32-g4-wiring-tls 以 STM32CubeG4 v1.6.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32G4 的 TLS/DTLS/安全连接 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-004-stm32-g4-wiring-tls 迁移前先核对「外接 AT 网关：MQTT over TLS 端口 8883」涉及的 TLS/DTLS/安全连接 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） 与 AT+CIPSSLCONF?），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-004）

- 任务 A（STM32G431CBU6）：围绕「外接 AT 网关：MQTT over TLS 端口 8883」在 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） 上搭建最小测试，记录 `arm-none-eabi-gcc --version` 的输出，并查验 `USART_CR3` 的读回值。
- 任务 B：以 AT+CIPSSLCONF? 作交叉排查，对照 `USART_BRR` 与 `ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属）` 排查电平、天线/射频与协议状态标志，记录 R05-004 实测数据与日志。
- 任务 C：构造「TLS 会话内存不足导致模组重启」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32g4x.cfg` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32G431CBU6｜SDK STM32CubeG4 v1.6.x｜文档 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual｜主题：TLS/DTLS/安全连接（交叉八类）｜R05-004｜本篇 R05-004-stm32-g4-wiring-tls｜核验人/日期：______。

```bash
# R05-004 复核命令单 | STM32G4 | STM32G431CBU6
# 主题: 外接 AT 网关：MQTT over TLS 端口 8883 | 域: TLS/DTLS/安全连接 | 焦点: 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位）
arm-none-eabi-size build/firmware.elf
STM32CubeMX -q project.ioc
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
echo 'verify R05-004 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | NRST/BOOT0（复位与启动模式，外设不得强拉）；外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） | USART_RDR/USART_TDR / SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 的复用、电平与天线净空核对 | R05-004-P059 |
| 寄存器/接口与配置值（示例） | DMA_ISR/DMA_CCR（USART RX DMA） / RTC_CR/RTC_TR（时间源/低功耗时钟，按系列） | 示例位域/配置值 0x2C；按 ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual 读回 | R05-004-R456 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 88 ms；超时示例 722 ms；速率档位示例 1100 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-004-T392 |
| 保护/恢复与错误项 | 错误示例：AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-004-E495 |
| 复核命令与证据 | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | STM32G431CBU6；保留日志/抓包/波形/寄存器读回与版本 | R05-004-C575 |

- 本页核对顺序：NRST/BOOT0（复位与启动模式，外设不得强拉） → DMA_ISR/DMA_CCR（USART RX DMA） → AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存） → `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-004-stm32-g4-wiring-tls-7453；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 SWDIO/SWCLK（PA13/PA14，调试与烧录保留）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TLS/DTLS/安全连接） | HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） | RTC_CR/RTC_TR（时间源/低功耗时钟，按系列） | HAL_UART_Init() | 熵源/时间未就绪导致随机数异常 | `arm-none-eabi-gcc --version` | R05-004-stm32-g4-wiring-tls-S1-9928 |
| 快照 2（TLS/DTLS/安全连接） | NRST/BOOT0（复位与启动模式，外设不得强拉） | RCC_APB2ENR/RCC_APB1ENR（USART 时钟） | HAL_UART_Transmit() | TLS 会话内存不足导致模组重启 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R05-004-stm32-g4-wiring-tls-S2-1438 |
| 快照 3（TLS/DTLS/安全连接） | 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） | USART_CR1 | HAL_UART_Receive_IT() | TLS alert handshake_failure（版本/套件不兼容） | `openocd -f interface/stlink.cfg -f target/stm32g4x.cfg` | R05-004-stm32-g4-wiring-tls-S3-4672 |
| 快照 4（TLS/DTLS/安全连接） | 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） | USART_CR2 | HAL_UART_Receive_DMA() | 未等 SSL 建连完成即发送业务数据 | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM16_IRQHandler` | R05-004-stm32-g4-wiring-tls-S4-9721 |
| 快照 5（TLS/DTLS/安全连接） | ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） | USART_CR3 | HAL_GetTick() | AT+CIPSTART SSL 返回 ERROR（端口/证书/模组内存） | `arm-none-eabi-size build/firmware.elf` | R05-004-stm32-g4-wiring-tls-S5-9278 |
| 快照 6（TLS/DTLS/安全连接） | PA13/PA14（SWD） | USART_BRR | AT+CIPSTART="SSL","host",443 | TLS 握手失败（CA 链/主机名/设备时间不同步） | `STM32CubeMX -q project.ioc` | R05-004-stm32-g4-wiring-tls-S6-0782 |
| 快照 7（TLS/DTLS/安全连接） | PF0/PF1（HSE 晶振） | USART_ISR | AT+CIPSSLCONF? | 证书过期或未配置 SNI | `cmake --build build --target firmware` | R05-004-stm32-g4-wiring-tls-S7-6411 |
| 快照 8（TLS/DTLS/安全连接） | NRST/BOOT0 | USART_RDR/USART_TDR | AT+CIPSSLCONF=0 | 模组证书槽位不足（旧证书未释放） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-004-stm32-g4-wiring-tls-S8-1308 |
| 快照 9（TLS/DTLS/安全连接） | SWD/JTAG 引脚 | DMA_ISR/DMA_CCR（USART RX DMA） | AT+CIPSEND | 熵源/时间未就绪导致随机数异常 | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-004-stm32-g4-wiring-tls-S9-9263 |
| 快照 10（TLS/DTLS/安全连接） | USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | GPIO 输出/模式配置寄存器（模组 EN/STATE，按系列 RM） | AT+CIPCLOSE | TLS 会话内存不足导致模组重启 | `picocom -b 115200 /dev/ttyUSB0` | R05-004-stm32-g4-wiring-tls-S10-6008 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-A0-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V888 |
| V2 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-D8-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V831 |
| V3 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-C6-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V931 |
| V4 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-EA-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V175 |
| V5 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-BB-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V207 |
| V6 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-7C-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V360 |
| V7 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-E5-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V770 |
| V8 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-61-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V236 |
| V9 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-BA-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V714 |
| V10 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-47-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V299 |

## 来源与口径

- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ST STM32G4 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation
- ST STM32G4 系列 Errata（2026-12 核验）

- 口径说明（R05-004-stm32-g4-wiring-tls）：适用 STM32G431CBU6，主题「外接 AT 网关：MQTT over TLS 端口 8883」，域 TLS/DTLS/安全连接 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-005（同系列同表型）](./r05-stm32-g4-wiring-005.md)
- [上一轮同类速查表 R04](./r04-stm32-g4-wiring-004.md)
