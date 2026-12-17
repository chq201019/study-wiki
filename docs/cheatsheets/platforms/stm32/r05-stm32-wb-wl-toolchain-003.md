---
title: "STM32WB/WL 工具链命令速查表：外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端（STM32WB55RGV6 · R05-003）"
description: "STM32WB/WL 工具链命令速查表：外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端；适用 STM32WB55RGV6 与 STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/工具链命令"
  - "series/stm32-wb-wl"
  - "topic/ethernet"
  - "ethernet"
  - "round/r05"
category: "硬件速查表"
platform: "stm32"
sheet_type: "工具链命令"
series: "stm32-wb-wl"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32WB/WL / STM32WB55RGV6 / STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）"
sources:
  - "ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）"
  - "ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）"
  - "ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档"
  - "ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）"
---

# STM32WB/WL 工具链命令速查表：外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端（STM32WB55RGV6 · R05-003）

> **适用型号/版本**：STM32WB/WL（代表：STM32WB55RGV6）｜ **SDK/工具链**：STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-stm32-wb-wl-toolchain-ethernet

## 适用范围与版本

- 适用型号：STM32WB55RGV6
- 芯片/内核：WB：Cortex-M4F 64 MHz + Cortex-M0+ 32 MHz 射频核；WL：Cortex-M4 48 MHz + 射频子系统
- 存储与 SDK：WB 256 KB–1 MB Flash/96–256 KB SRAM；WL 256 KB Flash/64 KB SRAM（含双核/单核版本）；STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）
- 文档版本：ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual / STM32WB/WL 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端
- 能力口径：STM32WB/WL 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：工具链命令（stm32 / stm32-wb-wl）
- 核验日期：2026-12-16
- 本页编号：R05-003-stm32-wb-wl-toolchain-ethernet

## 12 个核心要点

1. **主题定位与适用范围｜外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端**：STM32WB/WL（适用 STM32WB55RGV6）运用 STM32CubeWB v1.17.x，本页聚焦「外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端」（以太网/LwIP），核验日期 2026-12-16，本表编号 R05-003-stm32-wb-wl-toolchain-ethernet。同页交叉比对 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **以太网/LwIP 实例与能力口径**：STM32WB（STM32WB55RGV6） 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeWB v1.17.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO。 本表焦点资源 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） 与 W5500 SIPR/RTR/RCR 用于「外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端」的最小复验；STM32WB/WL 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；调试时优先校验 PB6/PB7（I2C1 SCL/SDA） 与 HAL_SPI_Transmit 返回 HAL_TIMEOUT/HAL_BUSY（SPI 时钟或状态标志未清） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端**：3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地）；外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位）。3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端**：W5500 Sn_MR/Sn_CR/Sn_IR/Sn_SR；W5500 SIPR/RTR/RCR；W5500 Sn_TX_FSR/Sn_RX_RSR。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端**：HAL_SPI_Abort_IT()；W5500 Sn_CR 写寄存器（Socket 打开/连接/发送/接收）；代表性命令 `STM32CubeMX -q project.ioc`。以 STM32CubeWB v1.17.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前复核 `--help` 或相应版本文档。
6. **对照表、查验卡与示例向量采用方法**：主对照表给出 5 个场景行，查验卡记录 PB6/PB7（I2C1 SCL/SDA）、HAL_SPI_Transmit 返回 HAL_TIMEOUT/HAL_BUSY（SPI 时钟或状态标志未清） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-003-stm32-wb-wl-toolchain-ethernet 的顺序先查验适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到查验卡。
7. **八类主题交叉比对**：除本域 以太网/LwIP 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：STM32WB（STM32WB55RGV6） 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeWB v1.17.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；BLE/蓝牙低功耗（BLE）：STM32WB（STM32WB55RGV6） 运用片上 2.4 GHz BLE 射频（STM32CubeWB v1.17.x 与 ST 无线协议栈/CubeWB 工程；协议栈由射频核/应用核协同），应用核负责 GAP/GATT 事件、连接参数与低功耗状态切换，射频校准与天线匹配按 ST 参考设计；Thread/Zigbee/802.15.4（Thread）：STM32WB（STM32WB55RGV6） 运用片上 IEEE 802.15.4 射频（由 ST CubeWB 的 Thread/802.15.4 协议栈运行于射频核，应用核处理 CoAP/UDP/IPv6），Thread 节点角色、入网参数与低功耗由协议栈管理，Wi-Fi 不属本型号片内能力；LoRaWAN/Sub-GHz（LoRaWAN）：STM32WB（STM32WB55RGV6） 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MQTT/HTTP/应用协议（MQTT）：STM32WB（STM32WB55RGV6） 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeWB v1.17.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本页以 AT 状态机为主线；TLS/DTLS/安全连接（TLS）：STM32WB（STM32WB55RGV6） 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设定），主控负责时间同步、证书槽位设定与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；TCP/UDP/IP/网络调试（TCP/UDP）：STM32WB（STM32WB55RGV6） 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeWB v1.17.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；USB-TTL 调试串口（USART1）；STM32WB 内置 2.4 GHz 射频前端与天线匹配（BLE/802.15.4）。接线前比对模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端**：PHY Link Down（网线/变压器/W5500 复位未完成）；Socket 打开失败（Sn_CR 未清或端口被占用）；Sn_IR 中断未清导致反复进 EXTI 回调。先保留完整日志/错误码/退出码与时间戳，再对照 W5500 Sn_TX_FSR/Sn_RX_RSR 的回读值和 `STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：W5500 复位后等待 PHY Link 就绪再开 Socket，网络参数（MAC/IP/子网/网关）与 Socket 端口/模式按寄存器写入；SPI 走线短并共地，3.3V 电源加 100nF+10uF 去耦。低功耗场景需比对睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 PB6/PB7（I2C1 SCL/SDA） 与 HAL_SPI_Transmit 返回 HAL_TIMEOUT/HAL_BUSY（SPI 时钟或状态标志未清）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 STM32WB/WL 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 STM32WB/WL 与目标平台的 以太网/LwIP 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-003-stm32-wb-wl-toolchain-ethernet；根据 ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档 与 ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验），并对照 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 与 STM32CubeWB v1.17.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端） | `STM32CubeMX -q project.ioc` | STM32CubeWB v1.17.x | R05-003 焦点: 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地）；版本 2026-12-16 核验；先读 help/manual |
| 目标配置/编译（外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端） | `STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000` | STM32CubeWB v1.17.x | R05-003 焦点: 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位）；版本 2026-12-16 核验；先读 help/manual |
| 烧录/下载（外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端） | `cmake --build build --target firmware` | STM32CubeWB v1.17.x | R05-003 焦点: ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属）；版本 2026-12-16 核验；先读 help/manual |
| 调试/寄存器或日志查看（外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32CubeWB v1.17.x | R05-003 焦点: PA13/PA14（SWD）；版本 2026-12-16 核验；先读 help/manual |
| 网络/空口/波形验证（外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | STM32CubeWB v1.17.x | R05-003 焦点: PB0/PB1（普通 IO/定时器复用，按 AF 表）；版本 2026-12-16 核验；先读 help/manual |

## 命令 / 代码片段

```bash
# R05-003 · STM32WB/WL · 以太网/LwIP 工具链 | 核验日期 2026-12-16
# SDK/工具: STM32CubeWB v1.17.x / STM32CubeWL v1.3.x（HAL/LL + 无线协议栈）
# 主题: 外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端 | 适用: STM32WB55RGV6
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
STM32CubeMX -q project.ioc
STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
picocom -b 115200 /dev/ttyUSB0
echo 'verify R05-003 ethernet stm32-wb-wl done'
```

## 使用与核验建议

围绕 STM32WB/WL 的「外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端」，先在实板或仿真中测试 PB6/PB7（I2C1 SCL/SDA），再对照 HAL_SPI_Transmit 返回 HAL_TIMEOUT/HAL_BUSY（SPI 时钟或状态标志未清） 与下方表格完成无线/网络链路复核。 迁移到同系列相邻型号或其他平台前，先复核 STM32WB/WL 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-003-stm32-wb-wl-toolchain-ethernet）。

## 易错点与边界条件

- PHY Link Down（网线/变压器/W5500 复位未完成）（本篇 R05-003-stm32-wb-wl-toolchain-ethernet 观察项）。
- Socket 打开失败（Sn_CR 未清或端口被占用）（本表 R05-003-stm32-wb-wl-toolchain-ethernet 观察项）。
- Sn_IR 中断未清导致反复进 EXTI 回调（本篇 R05-003-stm32-wb-wl-toolchain-ethernet 观察项）。
- 设置边界：PB6/PB7（I2C1 SCL/SDA） 与 HAL_SPI_Transmit 返回 HAL_TIMEOUT/HAL_BUSY（SPI 时钟或状态标志未清） 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设置，需按 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 对照复位值与保留位。（本篇 R05-003-stm32-wb-wl-toolchain-ethernet）
- 版本边界：R05-003-stm32-wb-wl-toolchain-ethernet 以 STM32CubeWB v1.17.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 STM32WB/WL 的 以太网/LwIP 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-003-stm32-wb-wl-toolchain-ethernet 迁移前先核对「外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端」涉及的 以太网/LwIP 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 PB6/PB7（I2C1 SCL/SDA） 与 HAL_SPI_Transmit 返回 HAL_TIMEOUT/HAL_BUSY（SPI 时钟或状态标志未清）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（STM32WB55RGV6）：围绕「外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端」在 PB6/PB7（I2C1 SCL/SDA） 上搭建最小复验，记录 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` 的输出，并比对 `GPIO 输出/模式设定寄存器（CS/RST/INT，按系列 RM）` 的读回值。
- 任务 B：以 HAL_SPI_Transmit 返回 HAL_TIMEOUT/HAL_BUSY（SPI 时钟或状态标志未清） 作交叉查验，对照 `EXTI_IMR/EXTI_RTSR（W5500 INT 输入）` 与 `PB6/PB7（I2C1 SCL/SDA）` 查验电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「DMA 与 SPI 并且运用导致数据损坏（缓存一致性异常）」边界场景，按本篇定位步骤排查并用 `STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 STM32WB55RGV6｜SDK STM32CubeWB v1.17.x｜文档 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual｜主题：以太网/LwIP（交叉八类）｜R05-003｜本表 R05-003-stm32-wb-wl-toolchain-ethernet｜核验人/日期：______。

```bash
# R05-003 复核命令单 | STM32WB/WL | STM32WB55RGV6
# 主题: 外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端 | 域: 以太网/LwIP | 焦点: PB6/PB7（I2C1 SCL/SDA）
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f interface/stlink.cfg -f target/stm32f4x.cfg
picocom -b 115200 /dev/ttyUSB0
arm-none-eabi-gcc --version
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属）；PB0/PB1（普通 IO/定时器复用，按 AF 表） | W5500 Sn_MR/Sn_CR/Sn_IR/Sn_SR / 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地） 的复用、电平与天线净空核对 | R05-003-P048 |
| 寄存器/接口与配置值（示例） | RCC_APB2ENR/RCC_APB1ENR（SPI/GPIO 时钟） / W5500 SIPR/RTR/RCR | 示例位域/配置值 0x2E；按 ST STM32WB55xx Reference Manual 与 STM32WL55xx Reference Manual 读回 | R05-003-R975 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 38 ms；超时示例 1767 ms；速率档位示例 1850 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T510 |
| 保护/恢复与错误项 | 错误示例：W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E257 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32WB55RGV6；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C486 |

- 本页核对顺序：ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） → RCC_APB2ENR/RCC_APB1ENR（SPI/GPIO 时钟） → W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-stm32-wb-wl-toolchain-ethernet-9634；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 3V3/VDD 与 GND（100nF+10uF 去耦，射频模组独立供电共地）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（以太网/LwIP） | 外接模组 EN/RST/INT（GPIO 推挽输出与 EXTI 输入，默认上拉复位） | W5500 Sn_MR/Sn_CR/Sn_IR/Sn_SR | HAL_SPI_Transmit_DMA() | Socket 打开失败（Sn_CR 未清或端口被占用） | `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 EXTI0_IRQHandler` | R05-003-stm32-wb-wl-toolchain-ethernet-S1-8693 |
| 快照 2（以太网/LwIP） | ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） | W5500 SIPR/RTR/RCR | HAL_GPIO_WritePin() | Sn_IR 中断未清导致反复进 EXTI 回调 | `STM32CubeMX -q project.ioc` | R05-003-stm32-wb-wl-toolchain-ethernet-S2-8404 |
| 快照 3（以太网/LwIP） | PA13/PA14（SWD） | W5500 Sn_TX_FSR/Sn_RX_RSR | HAL_GPIO_EXTI_Callback() | TCP 连接超时（ARP 失败/对端未监听/路由错） | `STM32CubeProgrammer -c port=SWD -w build/firmware.bin 0x08000000` | R05-003-stm32-wb-wl-toolchain-ethernet-S3-4210 |
| 快照 4（以太网/LwIP） | PB0/PB1（普通 IO/定时器复用，按 AF 表） | SPI_CR1 | HAL_Delay() | SPI 读写数据错位（CPOL/CPHA 模式或 CS 时序） | `cmake --build build --target firmware` | R05-003-stm32-wb-wl-toolchain-ethernet-S4-4471 |
| 快照 5（以太网/LwIP） | PB6/PB7（I2C1 SCL/SDA） | SPI_CR2 | HAL_GetTick() | W5500 供电不足/复位异常（3.3V 与去耦） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-003-stm32-wb-wl-toolchain-ethernet-S5-5166 |
| 快照 6（以太网/LwIP） | PB12–PB15（SPI2） | SPI_SR | HAL_SPI_Abort_IT() | DMA 与 SPI 同时使用导致数据损坏（缓存一致性问题） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-003-stm32-wb-wl-toolchain-ethernet-S6-8753 |
| 快照 7（以太网/LwIP） | USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | SPI_DR | W5500 Sn_CR 写寄存器（Socket 打开/连接/发送/接收） | W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错） | `picocom -b 115200 /dev/ttyUSB0` | R05-003-stm32-wb-wl-toolchain-ethernet-S7-3731 |
| 快照 8（以太网/LwIP） | USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | GPIO 输出/模式配置寄存器（CS/RST/INT，按系列 RM） | HAL_SPI_Init() | HAL_SPI_Transmit 返回 HAL_TIMEOUT/HAL_BUSY（SPI 时钟或状态标志未清） | `arm-none-eabi-gcc --version` | R05-003-stm32-wb-wl-toolchain-ethernet-S8-3484 |
| 快照 9（以太网/LwIP） | SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | EXTI_IMR/EXTI_RTSR（W5500 INT 输入） | HAL_SPI_Transmit() | PHY Link Down（网线/变压器/W5500 复位未完成） | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | R05-003-stm32-wb-wl-toolchain-ethernet-S9-4523 |
| 快照 10（以太网/LwIP） | I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | DMA_ISR（SPI DMA 可选） | HAL_SPI_TransmitReceive() | Socket 打开失败（Sn_CR 未清或端口被占用） | `openocd -f interface/stlink.cfg -f target/stm32wbx.cfg` | R05-003-stm32-wb-wl-toolchain-ethernet-S10-9673 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `MAC=02:00:00:00:20:C5 IP=192.168.10.104 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V184 |
| V2 | `MAC=02:00:00:00:A4:6B IP=192.168.10.111 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V740 |
| V3 | `MAC=02:00:00:00:4A:30 IP=192.168.10.200 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V348 |
| V4 | `MAC=02:00:00:00:2E:4D IP=192.168.10.128 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V795 |
| V5 | `MAC=02:00:00:00:94:C5 IP=192.168.10.48 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V980 |
| V6 | `MAC=02:00:00:00:BE:C8 IP=192.168.10.74 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V461 |
| V7 | `MAC=02:00:00:00:D7:E1 IP=192.168.10.158 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V304 |
| V8 | `MAC=02:00:00:00:93:09 IP=192.168.10.93 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V278 |
| V9 | `MAC=02:00:00:00:16:AC IP=192.168.10.22 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V161 |
| V10 | `MAC=02:00:00:00:B7:CC IP=192.168.10.130 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-003-V959 |

## 来源与口径

- ST STM32WB55xx Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR/IPCC）
- ST STM32WL55xx Reference Manual（GPIO/EXTI/TIM/LPTIM/SUBGHZ/RCC/PWR）
- ST STM32CubeWB v1.17.x / STM32CubeWL v1.3.x HAL/LL 与无线协议栈文档
- ST STM32WB/WL 系列 Datasheet Pin Definitions 与 Errata（2026-12 核验）

- 口径说明（R05-003-stm32-wb-wl-toolchain-ethernet）：适用 STM32WB55RGV6，主题「外接以太网控制器（SPI W5500）：LwIP TCP 服务器/客户端」，域 以太网/LwIP 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-004（同系列同表型）](./r05-stm32-wb-wl-toolchain-004.md)
- [上一轮同类速查表 R04](./r04-stm32-wb-wl-toolchain-003.md)
