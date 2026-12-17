---
title: "STM32F7 错误码速查表：代理 HTTP_PROXY 与 TLS（Nucleo-F767ZI · R05-001）"
description: "STM32F7 错误码速查表：代理 HTTP_PROXY 与 TLS；适用 Nucleo-F767ZI 与 STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/错误码"
  - "series/stm32-f7"
  - "topic/network"
  - "network"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "错误码"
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

# STM32F7 错误码速查表：代理 HTTP_PROXY 与 TLS（Nucleo-F767ZI · R05-001）

> **适用型号/版本**：STM32F7（代表：Nucleo-F767ZI）｜ **SDK/工具链**：STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-001 ｜ **本页**：R05-001-stm32-f7-error-network

## 适用范围与版本

- 适用型号：Nucleo-F767ZI
- 芯片/内核：Cortex-M7 216 MHz（带 L1 I/D Cache 与 ART 加速）
- 存储与 SDK：256 KB–2 MB Flash，256–512 KB SRAM（含 DTCM/AXI）；STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x
- 文档版本：ST RM0410 STM32F76xxx/77xxx Reference Manual / STM32F7 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TCP/UDP/IP/网络调试：代理 HTTP_PROXY 与 TLS
- 能力口径：STM32F7 的 TCP/UDP/IP/网络调试 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。
- 表型/平台组：错误码（stm32 / stm32-f7）
- 核验日期：2026-12-16
- 本页编号：R05-001-stm32-f7-error-network

## 12 个核心要点

1. **主题定位与适用范围｜代理 HTTP_PROXY 与 TLS**：STM32F7（适用 Nucleo-F767ZI）运用 STM32CubeF7 v1.17.x，本页聚焦「代理 HTTP_PROXY 与 TLS」（TCP/UDP/IP/网络调试），核验日期 2026-12-16，本篇编号 R05-001-stm32-f7-error-network。同页交叉比对 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 ST RM0410 STM32F76xxx/77xxx Reference Manual 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **TCP/UDP/IP/网络调试 实例与能力口径**：在 LwIP netif 上运用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeF7 v1.17.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令。 本表焦点资源 USART1 TX/RX（PA9/PA10，按 AF 表与封装复核；AT 模组交叉接线） 与 USART_CR1/USART_BRR（调试串口） 用于「代理 HTTP_PROXY 与 TLS」的最小测试；STM32F7 的 TCP/UDP/IP/网络调试 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；先复核 NRST/BOOT0（复位与启动模式，外设不得强拉） 与 setsockopt() 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜代理 HTTP_PROXY 与 TLS**：USART1 TX/RX（PA9/PA10，按 AF 表与封装复核；AT 模组交叉接线）；USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）。3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜代理 HTTP_PROXY 与 TLS**：RCC_AHB1ENR（ETH/DMA 时钟）；USART_CR1/USART_BRR（调试串口）；GPIO 输出/模式设置寄存器（PHY 复位/中断，按系列 RM）。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 ST RM0410 STM32F76xxx/77xxx Reference Manual 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜代理 HTTP_PROXY 与 TLS**：send()；recv()；代表性命令 `arm-none-eabi-size build/firmware.elf`。以 STM32CubeF7 v1.17.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前查验 `--help` 或相应版本文档。
6. **对照表、复核卡与示例向量运用方法**：主对照表给出 5 个场景行，复核卡记录 NRST/BOOT0（复位与启动模式，外设不得强拉）、setsockopt() 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-001-stm32-f7-error-network 的顺序先复核适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到复核卡。
7. **八类主题交叉查验**：除本域 TCP/UDP/IP/网络调试 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF7 v1.17.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；BLE/蓝牙低功耗（BLE）：经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 运用 DMA/中断接收并保存连接状态；以太网/LwIP（以太网）：内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeF7 v1.17.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；Thread/Zigbee/802.15.4（Thread）：经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；LoRaWAN/Sub-GHz（LoRaWAN）：经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MQTT/HTTP/应用协议（MQTT）：在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeF7 v1.17.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载；TLS/DTLS/安全连接（TLS）：在 LwIP 上运用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeF7 v1.17.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设定证书与握手。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；USB-TTL 调试串口（USART1 PA9/PA10）；内置 ETH RMII 接口（REF_CLK/MDIO/MDC/TXD/RXD，按 AF 表）。接线前比对模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜代理 HTTP_PROXY 与 TLS**：lwIP netif 未 UP（PHY Link Down/DHCP 超时）；ERR_MEM（pbuf/memp/TCP 发送缓冲不足）；ERR_CONN/ERR_ABRT（对端关闭或 RST）。先保留完整日志/错误码/退出码与时间戳，再对照 GPIO 输出/模式设置寄存器（PHY 复位/中断，按系列 RM） 的回读值和 `STM32CubeMX -q project.ioc` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：LwIP 网络调试按 PHY Link → MAC/描述符 → ARP → IP/DHCP → 路由/DNS → TCP/UDP 应用的顺序排查；RMII 的 50 MHz REF_CLK、PHY 地址与复位时序先校验，带 D-Cache 的系列需维护描述符/缓冲缓存一致性。低功耗场景需查验睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 NRST/BOOT0（复位与启动模式，外设不得强拉） 与 setsockopt()。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 STM32F7 的 TCP/UDP/IP/网络调试 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 STM32F7 与目标平台的 TCP/UDP/IP/网络调试 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-001-stm32-f7-error-network；根据 ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache） 与 ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表，并对照 ST RM0410 STM32F76xxx/77xxx Reference Manual 与 STM32CubeF7 v1.17.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| lwIP netif 未 UP（PHY Link Down/DHCP 超时） | 配置/引脚复用不匹配（代理 HTTP_PROXY 与 TLS） | 查 RCC_AHB1ENR（ETH/DMA 时钟） 与日志；`arm-none-eabi-size build/firmware.elf` | 先查接线与电平；USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） |
| ERR_MEM（pbuf/memp/TCP 发送缓冲不足） | 供电/电平/天线/去耦问题（代理 HTTP_PROXY 与 TLS） | 查 USART_CR1/USART_BRR（调试串口） 与日志；`STM32CubeMX -q project.ioc` | 回读状态寄存器/日志；USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） |
| ERR_CONN/ERR_ABRT（对端关闭或 RST） | 时钟/波特率/定时误差（代理 HTTP_PROXY 与 TLS） | 查 GPIO 输出/模式配置寄存器（PHY 复位/中断，按系列 RM） 与日志；`cmake --build build --target firmware` | 重算时钟与超时；SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） |
| ERR_TIMEOUT（路由/ARP/防火墙） | 标志未清/缓冲溢出/重试超时（代理 HTTP_PROXY 与 TLS） | 查 SYSCFG_PMC（RMII 选择，按系列） 与日志；`STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | 清标志后重测；I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） |
| ERR_IF（网卡未初始化/接口错） | 证书/认证/路由/协议版本问题（代理 HTTP_PROXY 与 TLS） | 查 ETH_MACCR/ETH_DMABMR（ETH 系列） 与日志；`openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | 对照勘误与手册；USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） |

## 命令 / 代码片段

```c
/* STM32Cube HAL · STM32F7 · Nucleo-F767ZI · R05-001
 * 主题: 代理 HTTP_PROXY 与 TLS | SDK: STM32CubeF7 v1.17.x / HAL v1.17.x / LL v1.17.x */
#include "stm32f7xx_hal.h"
/* LwIP TCP 客户端：netif UP 后 socket/connect/send/recv，非阻塞配合 poll 与超时 */
void r05_tcp_lwip(void) {
    /* 调用 MX_LWIP_Init() 并确认 DHCP/静态 IP、网关与 ARP；
     * socket(AF_INET, SOCK_STREAM, 0) -> connect() -> send()/recv() -> close()；
     * 错误按 ERR_MEM/ERR_TIMEOUT/ERR_CONN/ERR_ABRT 处理；pbuf/描述符见 ETH_MACCR/ETH_DMABMR（ETH 系列） */
}
```

## 使用与核验建议

围绕 STM32F7 的「代理 HTTP_PROXY 与 TLS」，先在实板或仿真中测试 NRST/BOOT0（复位与启动模式，外设不得强拉），再对照 setsockopt() 与下方表格完成无线/网络链路复核。 迁移到同系列相邻型号或其他平台前，先复核 STM32F7 的 TCP/UDP/IP/网络调试 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-001-stm32-f7-error-network）。

## 易错点与边界条件

- lwIP netif 未 UP（PHY Link Down/DHCP 超时）（本表 R05-001-stm32-f7-error-network 观察项）。
- ERR_MEM（pbuf/memp/TCP 发送缓冲不足）（本篇 R05-001-stm32-f7-error-network 观察项）。
- ERR_CONN/ERR_ABRT（对端关闭或 RST）（本表 R05-001-stm32-f7-error-network 观察项）。
- 电气与射频边界：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「代理 HTTP_PROXY 与 TLS」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R05-001-stm32-f7-error-network）
- 版本边界：R05-001-stm32-f7-error-network 以 STM32CubeF7 v1.17.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F7 的 TCP/UDP/IP/网络调试 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-001-stm32-f7-error-network 迁移前先核对「代理 HTTP_PROXY 与 TLS」涉及的 TCP/UDP/IP/网络调试 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 NRST/BOOT0（复位与启动模式，外设不得强拉） 与 setsockopt()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-001）

- 任务 A（Nucleo-F767ZI）：围绕「代理 HTTP_PROXY 与 TLS」在 NRST/BOOT0（复位与启动模式，外设不得强拉） 上搭建最小复验，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` 的输出，并比对 `LwIP netif/pbuf/memp/TCP_SND_BUF（menuconfig/头文件设置）` 的读回值。
- 任务 B：以 setsockopt() 作交叉核对，对照 `RCC_AHB1ENR（ETH/DMA 时钟）` 与 `SWDIO/SWCLK（PA13/PA14，调试与烧录保留）` 核对电平、天线/射频与协议状态标志，记录 R05-001 实测数据与日志。
- 任务 C：构造「DHCP 未获 IP（无 DHCP 服务/网线/PHY 地址）」边界场景，按本表定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Nucleo-F767ZI｜SDK STM32CubeF7 v1.17.x｜文档 ST RM0410 STM32F76xxx/77xxx Reference Manual｜主题：TCP/UDP/IP/网络调试（交叉八类）｜R05-001｜本篇 R05-001-stm32-f7-error-network｜核验人/日期：______。

```bash
# R05-001 复核命令单 | STM32F7 | Nucleo-F767ZI
# 主题: 代理 HTTP_PROXY 与 TLS | 域: TCP/UDP/IP/网络调试 | 焦点: NRST/BOOT0（复位与启动模式，外设不得强拉）
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
picocom -b 115200 /dev/ttyUSB0
arm-none-eabi-gcc --version
echo 'verify R05-001 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | SWDIO/SWCLK（PA13/PA14，调试与烧录保留）；NRST/BOOT0（复位与启动模式，外设不得强拉） | RCC_AHB1ENR（ETH/DMA 时钟） / USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） 的复用、电平与天线净空核对 | R05-001-P388 |
| 寄存器/接口与配置值（示例） | ETH_DMATDLAR/ETH_DMARDLAR / LwIP netif/pbuf/memp/TCP_SND_BUF（menuconfig/头文件配置） | 示例位域/配置值 0x56；按 ST RM0410 STM32F76xxx/77xxx Reference Manual 读回 | R05-001-R990 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 88 ms；超时示例 552 ms；速率档位示例 2000 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-001-T852 |
| 保护/恢复与错误项 | 错误示例：DNS 解析失败（未配置 DNS/网关）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-001-E987 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | Nucleo-F767ZI；保留日志/抓包/波形/寄存器读回与版本 | R05-001-C829 |

- 本页核对顺序：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） → ETH_DMATDLAR/ETH_DMARDLAR → DNS 解析失败（未配置 DNS/网关） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-001-stm32-f7-error-network-2381；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TCP/UDP/IP/网络调试） | NRST/BOOT0（复位与启动模式，外设不得强拉） | USART_CR1/USART_BRR（调试串口） | dhcp_start() | ERR_MEM（pbuf/memp/TCP 发送缓冲不足） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` | R05-001-stm32-f7-error-network-S1-5245 |
| 快照 2（TCP/UDP/IP/网络调试） | 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） | GPIO 输出/模式配置寄存器（PHY 复位/中断，按系列 RM） | tcpip_init() | ERR_CONN/ERR_ABRT（对端关闭或 RST） | `arm-none-eabi-size build/firmware.elf` | R05-001-stm32-f7-error-network-S2-9928 |
| 快照 3（TCP/UDP/IP/网络调试） | 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） | SYSCFG_PMC（RMII 选择，按系列） | socket() | ERR_TIMEOUT（路由/ARP/防火墙） | `STM32CubeMX -q project.ioc` | R05-001-stm32-f7-error-network-S3-3483 |
| 快照 4（TCP/UDP/IP/网络调试） | LwIP netif/pbuf/memp 配置与 DHCP/静态 IP 参数 | ETH_MACCR/ETH_DMABMR（ETH 系列） | bind() | ERR_IF（网卡未初始化/接口错） | `cmake --build build --target firmware` | R05-001-stm32-f7-error-network-S4-5777 |
| 快照 5（TCP/UDP/IP/网络调试） | eth0/PHY Link、ARP 表与路由表 | ETH_DMATDLAR/ETH_DMARDLAR | listen() | connect 返回 ECONNREFUSED（端口未监听） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-001-stm32-f7-error-network-S5-7737 |
| 快照 6（TCP/UDP/IP/网络调试） | USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | ETH_DMASR（收发错误） | accept() | DHCP 未获 IP（无 DHCP 服务/网线/PHY 地址） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-001-stm32-f7-error-network-S6-4089 |
| 快照 7（TCP/UDP/IP/网络调试） | USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | LwIP netif/pbuf/memp/TCP_SND_BUF（menuconfig/头文件配置） | connect() | DNS 解析失败（未配置 DNS/网关） | `picocom -b 115200 /dev/ttyUSB0` | R05-001-stm32-f7-error-network-S7-2006 |
| 快照 8（TCP/UDP/IP/网络调试） | SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | RCC_AHB1ENR（ETH/DMA 时钟） | send() | HardFault（描述符对齐/缓存维护/空指针） | `arm-none-eabi-gcc --version` | R05-001-stm32-f7-error-network-S8-7330 |
| 快照 9（TCP/UDP/IP/网络调试） | I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | USART_CR1/USART_BRR（调试串口） | recv() | lwIP netif 未 UP（PHY Link Down/DHCP 超时） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R05-001-stm32-f7-error-network-S9-7249 |
| 快照 10（TCP/UDP/IP/网络调试） | USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | GPIO 输出/模式配置寄存器（PHY 复位/中断，按系列 RM） | setsockopt() | ERR_MEM（pbuf/memp/TCP 发送缓冲不足） | `openocd -f interface/stlink.cfg -f target/stm32f7x.cfg` | R05-001-stm32-f7-error-network-S10-0279 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RTT=43ms MSS=740 RTO=453ms LOSS=0% 0x76` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V024 |
| V2 | `RTT=25ms MSS=789 RTO=1120ms LOSS=4% 0x58` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V545 |
| V3 | `RTT=74ms MSS=556 RTO=1119ms LOSS=0% 0x3E` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V752 |
| V4 | `RTT=21ms MSS=555 RTO=870ms LOSS=0% 0xE3` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V714 |
| V5 | `RTT=20ms MSS=1206 RTO=1970ms LOSS=3% 0x75` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V141 |
| V6 | `RTT=131ms MSS=1406 RTO=1413ms LOSS=3% 0x86` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V276 |
| V7 | `RTT=151ms MSS=849 RTO=1618ms LOSS=3% 0x6D` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V073 |
| V8 | `RTT=134ms MSS=1054 RTO=538ms LOSS=2% 0xB8` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V439 |
| V9 | `RTT=159ms MSS=874 RTO=602ms LOSS=3% 0xD6` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V335 |
| V10 | `RTT=159ms MSS=938 RTO=1618ms LOSS=0% 0xF9` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V563 |

## 来源与口径

- ST RM0410 STM32F76xxx/77xxx Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR/Cache）
- ST STM32F7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32CubeF7 v1.17.x HAL/LL Drivers Documentation
- ST STM32F7 系列 Errata（2026-12 核验）

- 口径说明（R05-001-stm32-f7-error-network）：适用 Nucleo-F767ZI，主题「代理 HTTP_PROXY 与 TLS」，域 TCP/UDP/IP/网络调试 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-002（同系列同表型）](./r05-stm32-f7-error-002.md)
- [上一轮同类速查表 R04](./r04-stm32-f7-error-001.md)
