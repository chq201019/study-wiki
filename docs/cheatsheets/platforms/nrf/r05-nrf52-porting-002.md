---
title: "nRF52 移植/验证速查表：从 STM32F4 迁到 nRF52——外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入（STM32F4 → nRF52 · R05-002）"
description: "nRF52 移植/验证速查表：外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入；适用 nRF52840 Dongle 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf52"
  - "topic/ethernet"
  - "ethernet"
  - "round/r05"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
series: "nrf52"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / nRF52840 Dongle / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
---

# nRF52 移植/验证速查表：从 STM32F4 迁到 nRF52——外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入（STM32F4 → nRF52 · R05-002）

> **适用型号/版本**：nRF52（代表：nRF52840 Dongle）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-002 ｜ **本页**：R05-002-nrf52-porting-ethernet

## 适用范围与版本

- 适用型号：nRF52840 Dongle
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 以太网/LwIP：外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入
- 源平台口径：STM32F4 的 以太网/LwIP 按片内/原生协议栈口径（以太网/LwIP 的实例与版本以页首 SDK/手册为准）。
- 目标平台口径：nRF52 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：移植/验证（nrf / nrf52）
- 核验日期：2026-12-16
- 本页编号：R05-002-nrf52-porting-ethernet

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F4 平台迁到 nRF52 平台**：本篇比较 STM32F4 与 nRF52 在「外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入」（以太网/LwIP）上的实现差异，核验日期 2026-12-16，本篇编号 R05-002-nrf52-porting-ethernet；源 SDK 基线 STM32CubeF4 v1.28.x，目标 SDK 基线 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，源文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual，目标文档 nRF52840 Product Specification v1.11。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：STM32F4：内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeF4 v1.28.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置。（STM32F4 的 以太网/LwIP 按片内/原生协议栈口径（以太网/LwIP 的实例与版本以页首 SDK/手册为准）。）；nRF52：无内置以太网 MAC，本页按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP。（nRF52 的 以太网/LwIP 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 与 GPIO CS/INT 与 nRF 其他外设引脚冲突（按板级 pinout） 分别来自源/目标，逐项核实后再动手改写。
3. **引脚/天线/电平/供电对照**：STM32F4：PA13/PA14（SWDIO/SWCLK）；PE0–PE15（FSMC/定时器复用，按封装）。nRF52：外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号）；P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO）。STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；建立逐引脚映射表，查验 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：STM32F4：ETH_MACDBGR；RCC_AHB1ENR（以太网/GPIO/DMA 时钟，按系列 RM）。nRF52：W5500 Sn_MR/Sn_CR/Sn_IR/Sn_SR；W5500 SIPR/RTR/RCR。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：STM32F4：tcpip_init()；netif_add()；命令 `echo verify`。nRF52：spi_read()；spi_transceive()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档查验。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：STM32F4：LwIP 的 DHCP/静态 IP、MAC 地址与 netif 状态需初始化顺序正确，调试先看 PHY 链路与 ARP 再看 TCP/TLS；nRF52：W5500 侧核实 PHY Link 与网络参数后再开 Socket，清 Sn_IR 标志。对照表 5 行给出引脚/控制器/API/错误/测试维度，复核卡与示例向量带 R05-002-nrf52-porting-ethernet 定位码；先按 记录与复现时保留 SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 与 GPIO CS/INT 与 nRF 其他外设引脚冲突（按板级 pinout） 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉比对**：除本域 以太网/LwIP 外，迁移还要比对 Wi-Fi/802.11（Wi-Fi）：STM32F4 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF4 v1.28.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；nRF52 无片内 Wi-Fi，本页按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF52 系列内置 2.4 GHz BLE 射频；BLE/蓝牙低功耗（BLE）：STM32F4 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；nRF52 内置 2.4 GHz BLE 射频（nRF52 系列内置 2.4 GHz BLE 射频；nRF52840/52833 并支持 802.15.4（Thread/Zigbee），nRF52832/52810 仅 BLE、无 802.15.4；Wi-Fi/以太网/LoRaWAN 均按 UART/SPI 外接模组口径，不写成片内能力。），采用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计；Thread/Zigbee/802.15.4（Thread）：STM32F4 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；nRF52 内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 设置），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；射频与 BLE 共用 2.4 GHz 需按 NCS 共存设置；LoRaWAN/Sub-GHz（LoRaWAN）：STM32F4 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；nRF52 无片内 Sub-GHz 射频，本页按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估；MQTT/HTTP/应用协议（MQTT）：STM32F4 在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeF4 v1.28.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载；nRF52 BLE 侧可做网关桥接；MQTT 会话、QoS、Keep Alive 与重连由应用/Zephyr MQTT 库管理；TLS/DTLS/安全连接（TLS）：STM32F4 在 LwIP 上采用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeF4 v1.28.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设置证书与握手；nRF52 在 Zephyr + OpenThread/Thread 上采用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；nRF 型号硬件加密加速与 PSA Crypto 按 NCS 设置；TCP/UDP/IP/网络调试（TCP/UDP）：STM32F4 在 LwIP netif 上采用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeF4 v1.28.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令；nRF52 在 Zephyr 上采用 BSD socket/zsock API 经 Thread IPv6 或外接网络接口通信，OpenThread 提供 IPv6/UDP/CoAP，BLE 可做配网/诊断通道；Zephyr net_if/net_mgmt 管理接口状态与路由，低功耗模式按 NCS 设置。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：STM32F4：ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）；BLE 透传模组（USART TX/RX + EN/INT）。nRF52：W5500 SPI 以太网模块（SPIM + CS/INT）；ESP-AT Wi-Fi 模组（UARTE TX/RX）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：STM32F4：TCP 连接超时（ARP 失败/防火墙/端口未监听）；LwIP ERR_MEM（pbuf/memp 堆不足）；MAC 地址冲突或全 0（eFuse/OTP 未烧写或未设置）。nRF52：TCP 连接超时（ARP/路由/对端）；GPIO CS/INT 与 nRF 其他外设引脚冲突（按板级 pinout）；3.3V 去耦不足导致 W5500 异常。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已复验最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：STM32F4：吞吐测试关注描述符数量与 pbuf 设定；nRF52：3.3V 供电加 100nF+10uF 去耦，SPI 走线短并与射频天线保持距离。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与目标 SDK 版本查验勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 nRF52 上完成最小关联/收发、吞吐、断线重连、安全与低功耗复验，记录 STM32F4 与 nRF52 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-002-nrf52-porting-ethernet；源侧 STM32F4 依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，目标侧 nRF52 依据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | nRF52 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | STM32F4：PA13/PA14（SWDIO/SWCLK） | nRF52：外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号） | 按「外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入」逐项改写并回归；先查 STM32F4 与 nRF52 的协议能力口径，再执行验证步骤（R05-002） |
| 控制器实例/寄存器/接口 | STM32F4：ETH_MACDBGR | nRF52：W5500 Sn_MR/Sn_CR/Sn_IR/Sn_SR | 按「外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入」逐项改写并回归；先查 STM32F4 与 nRF52 的协议能力口径，再执行验证步骤（R05-002） |
| API/命令/工具链 | STM32F4：tcpip_init() | nRF52：spi_read() | 按「外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入」逐项改写并回归；先查 STM32F4 与 nRF52 的协议能力口径，再执行验证步骤（R05-002） |
| 错误码/重试/日志 | STM32F4：TCP 连接超时（ARP 失败/防火墙/端口未监听） | nRF52：TCP 连接超时（ARP/路由/对端） | 按「外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入」逐项改写并回归；先查 STM32F4 与 nRF52 的协议能力口径，再执行验证步骤（R05-002） |
| 固件/安全/验证与回归 | STM32F4：arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler | nRF52：arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331' | 按「外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入」逐项改写并回归；先查 STM32F4 与 nRF52 的协议能力口径，再执行验证步骤（R05-002） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube HAL · STM32F4 · STM32F4 · R05-002
 * 主题: 外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x */
#include "stm32f4xx_hal.h"
/* 内置 ETH MAC + RMII + LwIP：先确认 50MHz REF_CLK、PHY 复位/地址与自协商 */
void r05_eth_start(void) {
    /* 按 CubeMX 生成的 MX_ETH_Init()/MX_LWIP_Init() 顺序调用：
     * HAL_ETH_Init() -> HAL_ETH_Start() -> netif_add()/netif_set_up() -> dhcp_start()
     * 失败先看 ETH_DMASR 与 PHY Link；描述符/缓冲对齐与 Cache 维护按 ETH_MACCR 处理 */
}
```

### nRF52 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · nRF52840 Dongle · R05-002
 * 主题: 外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入 | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） */
#include <zephyr/kernel.h>
#include <zephyr/device.h>
#include <zephyr/drivers/spi.h>
#include <zephyr/drivers/gpio.h>
void r05_w5500_probe(const struct device *spi, const struct spi_config *cfg) {
    uint8_t tx[3] = {0x00, 0x00, 0x00};
    struct spi_buf buf = { .buf = tx, .len = sizeof(tx) };
    struct spi_buf_set tx_set = { .buffers = &buf, .count = 1 };
    spi_write(spi, cfg, &tx_set);
    // CS/INT/RST 独立 GPIO，SPI 模式 0 先读 VERSIONR；Socket/中断见 SPIM0 CONFIG/ORC/ENABLE（接 W5500）
}
```

## 使用与核验建议

处理 nRF52（nRF52840 Dongle）的「外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入」时，把 UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择） 作为入口、GPIO CS/INT 与 nRF 其他外设引脚冲突（按板级 pinout） 作为交叉查验项，按对照表与代码片段做最小联调。 本篇给出从 STM32F4 平台迁到 nRF52 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-002-nrf52-porting-ethernet）。

## 易错点与边界条件

- TCP 连接超时（ARP/路由/对端）（本篇 R05-002-nrf52-porting-ethernet 观察项）。
- GPIO CS/INT 与 nRF 其他外设引脚冲突（按板级 pinout）（本表 R05-002-nrf52-porting-ethernet 观察项）。
- 3.3V 去耦不足导致 W5500 异常（本篇 R05-002-nrf52-porting-ethernet 观察项）。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD），焦点 UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择） 的驱动能力、上下拉、耐压与天线匹配按本表数据手册比对，实板异常先断电量测再上电。（本表 R05-002-nrf52-porting-ethernet）
- 版本边界：R05-002-nrf52-porting-ethernet 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F4 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 STM32F4 与 nRF52 的 以太网/LwIP 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择） 的目标接口与 stm32-f4→nrf52 差异（R05-002-nrf52-porting-ethernet）。
- 步骤 2（控制器/寄存器/接口）：把源侧 ETH_MACDBGR 改写为目标侧 W5500 Sn_MR/Sn_CR/Sn_IR/Sn_SR，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-002-nrf52-porting-ethernet）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 tcpip_init() 改写为目标侧 spi_read()，重写连接/收发/重试/TLS 证书与 TCP 连接超时（ARP/路由/对端） 的错误恢复（R05-002-nrf52-porting-ethernet）。
- 步骤 4（工具链/实测/定位）：按目标侧 `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-002-nrf52-porting-ethernet）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 nRF52 版本、实测数据与遗留差异（R05-002-nrf52-porting-ethernet）。

## R05 无线/网络实作任务单（R05-002）

- 任务 A（nRF52840 Dongle）：围绕「外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入」在 UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择） 上搭建最小测试，记录 `west flash --runner nrfjprog` 的输出，并比对 `RCC 无（nRF 时钟由 CLOCK 外设管理）` 的读回值。
- 任务 B：以 GPIO CS/INT 与 nRF 其他外设引脚冲突（按板级 pinout） 作交叉查验，对照 `W5500 Sn_MR/Sn_CR/Sn_IR/Sn_SR` 与 `P0.11（按钮/普通 IO 常用）` 查验电平、天线/射频与协议状态标志，记录 R05-002 实测数据与日志。
- 任务 C：构造「Socket 打开失败（Sn_CR 未清/端口占用）」边界场景，按本表定位步骤排查并用 `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 nRF52840 Dongle｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：以太网/LwIP（交叉八类）｜R05-002｜本表 R05-002-nrf52-porting-ethernet｜核验人/日期：______。

```bash
# R05-002 复核命令单 | nRF52 | nRF52840 Dongle
# 主题: 外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入 | 域: 以太网/LwIP | 焦点: UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择）
arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'
west build -t menuconfig
west build -p always
west flash --erase
echo 'verify R05-002 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号）；P0.02（AIN0，SAADC 输入） | W5500 Sn_MR/Sn_CR/Sn_IR/Sn_SR / 外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号） 的复用、电平与天线净空核对 | R05-002-P369 |
| 寄存器/接口与配置值（示例） | GPIO CS/INT/RST 配置与中断（GPIOTE/GPIO 驱动） / RCC 无（nRF 时钟由 CLOCK 外设管理） | 示例位域/配置值 0x57；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R05-002-R184 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 57 ms；超时示例 715 ms；速率档位示例 1650 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-002-T954 |
| 保护/恢复与错误项 | 错误示例：GPIO CS/INT 与 nRF 其他外设引脚冲突（按板级 pinout）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-002-E239 |
| 复核命令与证据 | `west build -t menuconfig` | nRF52840 Dongle；保留日志/抓包/波形/寄存器读回与版本 | R05-002-C026 |

- 本页核对顺序：外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号） → GPIO CS/INT/RST 配置与中断（GPIOTE/GPIO 驱动） → GPIO CS/INT 与 nRF 其他外设引脚冲突（按板级 pinout） → `west build -t menuconfig`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-002-nrf52-porting-ethernet-1999；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（以太网/LwIP） | GPIOTE 中断输入（模组 INT/RDY/STATE，按板级引脚选择） | W5500 SIPR/RTR/RCR | gpio_pin_interrupt_configure() | W5500 复位未完成/PHY Link Down | `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` | R05-002-nrf52-porting-ethernet-S1-3478 |
| 快照 2（以太网/LwIP） | SWDIO/SWCLK（调试与烧录保留） | W5500 Sn_TX_FSR/Sn_RX_RSR | k_sem_take() | Socket 打开失败（Sn_CR 未清/端口占用） | `west build -t menuconfig` | R05-002-nrf52-porting-ethernet-S2-0939 |
| 快照 3（以太网/LwIP） | VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚） | SPIM0 CONFIG/ORC/ENABLE（接 W5500） | device_is_ready() | INT 中断未清导致反复触发 | `west build -p always` | R05-002-nrf52-porting-ethernet-S3-7096 |
| 快照 4（以太网/LwIP） | 外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号） | SPIM0 数据寄存器与事务（按 Zephyr SPI API） | W5500 Sn_CR 写寄存器 | TCP 连接超时（ARP/路由/对端） | `west flash --erase` | R05-002-nrf52-porting-ethernet-S4-7411 |
| 快照 5（以太网/LwIP） | P0.00/P0.01（XL1/XL2，32.768 kHz 晶振或普通 IO） | GPIO CS/INT/RST 配置与中断（GPIOTE/GPIO 驱动） | spi_write() | GPIO CS/INT 与 nRF 其他外设引脚冲突（按板级 pinout） | `nrfjprog --eraseall` | R05-002-nrf52-porting-ethernet-S5-7402 |
| 快照 6（以太网/LwIP） | P0.02（AIN0，SAADC 输入） | CLOCK HFCLK 与 SPIM 时钟源 | spi_read() | 3.3V 去耦不足导致 W5500 异常 | `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | R05-002-nrf52-porting-ethernet-S6-4849 |
| 快照 7（以太网/LwIP） | P0.05–P0.08（GPIOTE/普通 IO） | RCC 无（nRF 时钟由 CLOCK 外设管理） | spi_transceive() | W5500 版本寄存器读回 0x00/0xFF（MISO/CS/SCK/供电错） | `minicom -D /dev/ttyACM0 -b 115200` | R05-002-nrf52-porting-ethernet-S7-0739 |
| 快照 8（以太网/LwIP） | P0.09/P0.10（NFC1/NFC2，默认 NFC 复用，需 UICR 关闭） | W5500 Sn_MR/Sn_CR/Sn_IR/Sn_SR | spi_release() | SPI 模式/位序不匹配导致读写错位 | `west --version` | R05-002-nrf52-porting-ethernet-S8-2532 |
| 快照 9（以太网/LwIP） | P0.11（按钮/普通 IO 常用） | W5500 SIPR/RTR/RCR | gpio_pin_configure() | W5500 复位未完成/PHY Link Down | `west build -b nrf52840dk/nrf52840 -p` | R05-002-nrf52-porting-ethernet-S9-4918 |
| 快照 10（以太网/LwIP） | P0.13–P0.16（LED/按键/DK 外设） | W5500 Sn_TX_FSR/Sn_RX_RSR | gpio_pin_set() | Socket 打开失败（Sn_CR 未清/端口占用） | `west flash --runner nrfjprog` | R05-002-nrf52-porting-ethernet-S10-4539 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `MAC=02:00:00:00:B3:26 IP=192.168.10.186 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V462 |
| V2 | `MAC=02:00:00:00:4D:EA IP=192.168.10.198 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V248 |
| V3 | `MAC=02:00:00:00:35:B0 IP=192.168.10.98 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V249 |
| V4 | `MAC=02:00:00:00:4A:29 IP=192.168.10.171 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V383 |
| V5 | `MAC=02:00:00:00:41:B2 IP=192.168.10.152 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V117 |
| V6 | `MAC=02:00:00:00:B4:79 IP=192.168.10.122 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V076 |
| V7 | `MAC=02:00:00:00:B8:6C IP=192.168.10.109 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V566 |
| V8 | `MAC=02:00:00:00:E0:7A IP=192.168.10.115 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V392 |
| V9 | `MAC=02:00:00:00:42:B7 IP=192.168.10.162 LINK=1000Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V004 |
| V10 | `MAC=02:00:00:00:95:E9 IP=192.168.10.47 LINK=100Mbps` | 以太网 MAC/IP/链路记录模板 | R05-002-V710 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4

- 口径说明（R05-002-nrf52-porting-ethernet）：适用 nRF52840 Dongle，主题「外接以太网控制器（SPI W5500）：LwIP netif 与 W5500 驱动接入」，域 以太网/LwIP 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-003（同系列同表型）](./r05-nrf52-porting-003.md)
- [上一轮同类速查表 R04](./r04-nrf52-porting-002.md)
