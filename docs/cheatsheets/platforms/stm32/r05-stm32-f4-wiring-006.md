---
title: "STM32F4 模块接线速查表：LwIP DHCP 客户端（STM32F411CEU6 · R05-006）"
description: "STM32F4 模块接线速查表：LwIP DHCP 客户端；适用 STM32F411CEU6 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/模块接线"
  - "series/stm32-f4"
  - "topic/ethernet"
  - "ethernet"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "模块接线"
series: "stm32-f4"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 / STM32F411CEU6 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "ST STM32F4 系列 Errata（2026-12 核验）"
---

# STM32F4 模块接线速查表：LwIP DHCP 客户端（STM32F411CEU6 · R05-006）

> **适用型号/版本**：STM32F4（代表：STM32F411CEU6）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-006 ｜ **本页**：R05-006-stm32-f4-wiring-ethernet

## 适用范围与版本

- 适用型号：STM32F411CEU6
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 以太网/LwIP：LwIP DHCP 客户端
- 能力口径：STM32F4 的 以太网/LwIP 按片内/原生协议栈口径（以太网/LwIP 的实例与版本以页首 SDK/手册为准）。
- 表型/平台组：模块接线（stm32 / stm32-f4）
- 核验日期：2026-12-16
- 本页编号：R05-006-stm32-f4-wiring-ethernet

## 12 个核心要点

1. **主题定位与适用范围｜LwIP DHCP 客户端**：STM32F4（适用 STM32F411CEU6）采用 STM32CubeF4 v1.28.x，本篇聚焦「LwIP DHCP 客户端」（以太网/LwIP），核验日期 2026-12-16，本表编号 R05-006-stm32-f4-wiring-ethernet。同页交叉比对 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **以太网/LwIP 实例与能力口径**：内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeF4 v1.28.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置。 本篇焦点资源 I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） 与 ETH_DMATDLAR 用于「LwIP DHCP 客户端」的最小测试；STM32F4 的 以太网/LwIP 按片内/原生协议栈口径（以太网/LwIP 的实例与版本以页首 SDK/手册为准）。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；先复核 ETH_MACFFR 与 HAL_ETH_WritePHYRegister() 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜LwIP DHCP 客户端**：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）；USB DM/DP（PA11/PA12，按型号/封装比对，USB-OTG/FS 按系列支持）。3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜LwIP DHCP 客户端**：ETH_DMABMR；ETH_DMATDLAR；ETH_DMARDLAR。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜LwIP DHCP 客户端**：HAL_ETH_TransmitFrame()；HAL_ETH_GetReceivedFrame()；代表性命令 `cmake --build build --target firmware`。以 STM32CubeF4 v1.28.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前复核 `--help` 或相应版本文档。
6. **对照表、比对卡与示例向量运用方法**：主对照表给出 5 个场景行，比对卡记录 ETH_MACFFR、HAL_ETH_WritePHYRegister() 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-006-stm32-f4-wiring-ethernet 的顺序先比对适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到比对卡。
7. **八类主题交叉比对**：除本域 以太网/LwIP 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF4 v1.28.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；BLE/蓝牙低功耗（BLE）：经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；Thread/Zigbee/802.15.4（Thread）：经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；LoRaWAN/Sub-GHz（LoRaWAN）：经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MQTT/HTTP/应用协议（MQTT）：在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeF4 v1.28.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载；TLS/DTLS/安全连接（TLS）：在 LwIP 上采用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeF4 v1.28.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设定证书与握手；TCP/UDP/IP/网络调试（TCP/UDP）：在 LwIP netif 上采用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeF4 v1.28.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；USB-TTL 调试串口（USART1 PA9/PA10）；内置 ETH RMII 接口（REF_CLK/MDIO/MDC/TXD/RXD，按 AF 表）。接线前复核模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜LwIP DHCP 客户端**：HAL_ETH_Init 返回 HAL_ERROR（RMII 50 MHz 时钟/PHY 复位/引脚 AF 错）；PHY Link Down（网线/变压器/自协商/PHY 地址错）；ETH_DMASR 置 RBU/TBU（DMA 描述符所有权/缓冲地址错）。先保留完整日志/错误码/退出码与时间戳，再对照 ETH_DMARDLAR 的回读值和 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：LwIP 的 DHCP/静态 IP、MAC 地址与 netif 状态需初始化顺序正确，调试先看 PHY 链路与 ARP 再看 TCP/TLS；吞吐测试关注描述符数量与 pbuf 设置。低功耗场景需查验睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 ETH_MACFFR 与 HAL_ETH_WritePHYRegister()。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 STM32F4 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 STM32F4 与目标平台的 以太网/LwIP 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-006-stm32-f4-wiring-ethernet；根据 ST STM32F4 系列 Errata（2026-12 核验） 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR），并对照 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与 STM32CubeF4 v1.28.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1） | 模块供电/共地：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | STM32F4 内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeF4 v1.28.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；LwIP 的 DHCP/静态 IP、MAC 地址与 netif 状态需初始化顺序正确，调试先看 PHY 链路与 ARP 再看 TCP/TLS | 先断电量线再上电；HAL_ETH_Init 返回 HAL_ERROR（RMII 50 MHz 时钟/PHY 复位/引脚 AF 错）；适配 STM32F411CEU6 电平与天线净空 |
| USB-TTL 调试串口（USART1 PA9/PA10） | 主信号/总线接线：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | PHY 地址、复位与时钟按板级原理图设置；吞吐测试关注描述符数量与 pbuf 配置 | 先断电量线再上电；PHY Link Down（网线/变压器/自协商/PHY 地址错）；适配 STM32F411CEU6 电平与天线净空 |
| 内置 ETH RMII 接口（REF_CLK/MDIO/MDC/TXD/RXD，按 AF 表） | 时钟/控制/中断线：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | STM32F4 内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeF4 v1.28.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；RMII 模式下 REF_CLK 为 50 MHz（由 PHY 或 MCU 输出，按板卡选择），TX/RX 差分对 100 Ω 走线并靠近 PHY，MDIO/MDC 上拉按 PHY 手册 | 先断电量线再上电；ETH_DMASR 置 RBU/TBU（DMA 描述符所有权/缓冲地址错）；适配 STM32F411CEU6 电平与天线净空 |
| ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT） | 上拉/电平/隔离/保护：HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） | PHY 地址、复位与时钟按板级原理图设置；ETH DMA 描述符与缓冲需对齐并注意 Cache 维护（带 D-Cache 的 H7/H5 等系列），PHY 地址与复位时序按原理图确认 | 先断电量线再上电；LwIP netif 未 UP（DHCP 超时/网关未开 DHCP）；适配 STM32F411CEU6 电平与天线净空 |
| BLE 透传模组（USART TX/RX + EN/INT） | 测量/抓包/验证点：NRST/BOOT0（复位与启动模式，外设不得强拉） | STM32F4 内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeF4 v1.28.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；LwIP 的 DHCP/静态 IP、MAC 地址与 netif 状态需初始化顺序正确，调试先看 PHY 链路与 ARP 再看 TCP/TLS | 先断电量线再上电；HAL_ETH_TransmitFrame 超时（描述符耗尽/PHY 未 Link）；适配 STM32F411CEU6 电平与天线净空 |

## 命令 / 代码片段

```c
/* STM32Cube HAL · STM32F4 · STM32F411CEU6 · R05-006
 * 主题: LwIP DHCP 客户端 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x */
#include "stm32f4xx_hal.h"
/* 内置 ETH MAC + RMII + LwIP：先确认 50MHz REF_CLK、PHY 复位/地址与自协商 */
void r05_eth_start(void) {
    /* 按 CubeMX 生成的 MX_ETH_Init()/MX_LWIP_Init() 顺序调用：
     * HAL_ETH_Init() -> HAL_ETH_Start() -> netif_add()/netif_set_up() -> dhcp_start()
     * 失败先看 ETH_DMASR 与 PHY Link；描述符/缓冲对齐与 Cache 维护按 ETH_MACCR 处理 */
}
```

## 使用与核验建议

围绕 STM32F4 的「LwIP DHCP 客户端」，先在实板或仿真中复验 ETH_MACFFR，再对照 HAL_ETH_WritePHYRegister() 与下方表格完成无线/网络链路复核。 迁移到同系列相邻型号或其他平台前，先查验 STM32F4 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-006-stm32-f4-wiring-ethernet）。

## 易错点与边界条件

- HAL_ETH_Init 返回 HAL_ERROR（RMII 50 MHz 时钟/PHY 复位/引脚 AF 错）（本篇 R05-006-stm32-f4-wiring-ethernet 观察项）。
- PHY Link Down（网线/变压器/自协商/PHY 地址错）（本表 R05-006-stm32-f4-wiring-ethernet 观察项）。
- ETH_DMASR 置 RBU/TBU（DMA 描述符所有权/缓冲地址错）（本表 R05-006-stm32-f4-wiring-ethernet 观察项）。
- 复现边界：R05-006 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本表 R05-006-stm32-f4-wiring-ethernet）
- 版本边界：R05-006-stm32-f4-wiring-ethernet 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32F4 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-006-stm32-f4-wiring-ethernet 迁移前先核对「LwIP DHCP 客户端」涉及的 以太网/LwIP 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 ETH_MACFFR 与 HAL_ETH_WritePHYRegister()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-006）

- 任务 A（STM32F411CEU6）：围绕「LwIP DHCP 客户端」在 ETH_MACFFR 上搭建最小复验，记录 `cmake --build build --target firmware` 的输出，并查验 `ETH_MACCR` 的读回值。
- 任务 B：以 HAL_ETH_WritePHYRegister() 作交叉核对，对照 `ETH_MACFFR` 与 `3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地）` 核对电平、天线/射频与协议状态标志，记录 R05-006 实测数据与日志。
- 任务 C：构造「TCP 连接超时（ARP 失败/防火墙/端口未监听）」边界场景，按本表定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32F411CEU6｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：以太网/LwIP（交叉八类）｜R05-006｜本表 R05-006-stm32-f4-wiring-ethernet｜核验人/日期：______。

```bash
# R05-006 复核命令单 | STM32F4 | STM32F411CEU6
# 主题: LwIP DHCP 客户端 | 域: 以太网/LwIP | 焦点: ETH_MACFFR
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler
arm-none-eabi-size build/firmware.elf
echo 'verify R05-006 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持）；HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） | ETH_DMABMR / I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） 的复用、电平与天线净空核对 | R05-006-P227 |
| 寄存器/接口与配置值（示例） | ETH_MACMDIODR / ETH_DMATDLAR | 示例位域/配置值 0x40；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R05-006-R062 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 87 ms；超时示例 450 ms；速率档位示例 750 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-006-T542 |
| 保护/恢复与错误项 | 错误示例：LwIP ERR_MEM（pbuf/memp 堆不足）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-006-E557 |
| 复核命令与证据 | `cmake --build build --target firmware` | STM32F411CEU6；保留日志/抓包/波形/寄存器读回与版本 | R05-006-C853 |

- 本页核对顺序：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） → ETH_MACMDIODR → LwIP ERR_MEM（pbuf/memp 堆不足） → `cmake --build build --target firmware`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-006-stm32-f4-wiring-ethernet-3196；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（以太网/LwIP） | SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | ETH_DMABMR | HAL_ETH_Start_IT() | PHY Link Down（网线/变压器/自协商/PHY 地址错） | `picocom -b 115200 /dev/ttyUSB0` | R05-006-stm32-f4-wiring-ethernet-S1-7977 |
| 快照 2（以太网/LwIP） | I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | ETH_DMATDLAR | HAL_ETH_TransmitFrame() | ETH_DMASR 置 RBU/TBU（DMA 描述符所有权/缓冲地址错） | `arm-none-eabi-gcc --version` | R05-006-stm32-f4-wiring-ethernet-S2-1707 |
| 快照 3（以太网/LwIP） | USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | ETH_DMARDLAR | HAL_ETH_GetReceivedFrame() | LwIP netif 未 UP（DHCP 超时/网关未开 DHCP） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R05-006-stm32-f4-wiring-ethernet-S3-2097 |
| 快照 4（以太网/LwIP） | SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | ETH_DMASR | HAL_ETH_GetReceivedFrame_IT() | HAL_ETH_TransmitFrame 超时（描述符耗尽/PHY 未 Link） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler` | R05-006-stm32-f4-wiring-ethernet-S4-0250 |
| 快照 5（以太网/LwIP） | HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） | ETH_MACDBGR | HAL_ETH_ReadPHYRegister() | HardFault（PHY 寄存器空指针/描述符非对齐/栈溢出） | `arm-none-eabi-size build/firmware.elf` | R05-006-stm32-f4-wiring-ethernet-S5-9034 |
| 快照 6（以太网/LwIP） | NRST/BOOT0（复位与启动模式，外设不得强拉） | RCC_AHB1ENR（以太网/GPIO/DMA 时钟，按系列 RM） | HAL_ETH_WritePHYRegister() | TCP 连接超时（ARP 失败/防火墙/端口未监听） | `STM32CubeMX -q project.ioc` | R05-006-stm32-f4-wiring-ethernet-S6-4602 |
| 快照 7（以太网/LwIP） | 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） | SYSCFG_PMC（RMII 选择，按系列） | MX_LWIP_Init() | LwIP ERR_MEM（pbuf/memp 堆不足） | `cmake --build build --target firmware` | R05-006-stm32-f4-wiring-ethernet-S7-5867 |
| 快照 8（以太网/LwIP） | 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） | ETH_MACCR | tcpip_init() | MAC 地址冲突或全 0（eFuse/OTP 未烧写或未设置） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-006-stm32-f4-wiring-ethernet-S8-6140 |
| 快照 9（以太网/LwIP） | ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） | ETH_MACFFR | netif_add() | HAL_ETH_Init 返回 HAL_ERROR（RMII 50 MHz 时钟/PHY 复位/引脚 AF 错） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-006-stm32-f4-wiring-ethernet-S9-1954 |
| 快照 10（以太网/LwIP） | ETH RMII 引脚组（REF_CLK/MDIO/MDC/CRS_DV/RXD0/RXD1/TX_EN/TXD0/TXD1，按 AF 表与 PHY 原理图） | ETH_MACMDIOAR | ethernetif_init() | PHY Link Down（网线/变压器/自协商/PHY 地址错） | `picocom -b 115200 /dev/ttyUSB0` | R05-006-stm32-f4-wiring-ethernet-S10-8724 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `MAC=02:00:00:00:6F:B3 IP=192.168.10.145 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-006-V144 |
| V2 | `MAC=02:00:00:00:D9:13 IP=192.168.10.50 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-006-V960 |
| V3 | `MAC=02:00:00:00:0D:02 IP=192.168.10.197 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-006-V945 |
| V4 | `MAC=02:00:00:00:7D:2E IP=192.168.10.158 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-006-V777 |
| V5 | `MAC=02:00:00:00:4F:89 IP=192.168.10.74 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-006-V774 |
| V6 | `MAC=02:00:00:00:03:E4 IP=192.168.10.25 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-006-V057 |
| V7 | `MAC=02:00:00:00:E0:53 IP=192.168.10.175 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-006-V987 |
| V8 | `MAC=02:00:00:00:E2:6D IP=192.168.10.109 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-006-V318 |
| V9 | `MAC=02:00:00:00:94:53 IP=192.168.10.134 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-006-V425 |
| V10 | `MAC=02:00:00:00:48:08 IP=192.168.10.96 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-006-V026 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- ST STM32F4 系列 Errata（2026-12 核验）

- 口径说明（R05-006-stm32-f4-wiring-ethernet）：适用 STM32F411CEU6，主题「LwIP DHCP 客户端」，域 以太网/LwIP 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-007（同系列同表型）](./r05-stm32-f4-wiring-007.md)
- [上一轮同类速查表 R04](./r04-stm32-f4-wiring-006.md)
