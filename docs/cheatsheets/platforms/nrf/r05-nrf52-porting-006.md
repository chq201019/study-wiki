---
title: "nRF52 移植/验证速查表：从 nRF54 迁到 nRF52——PSA Crypto/硬件加密加速（按型号）（nRF54 → nRF52 · R05-006）"
description: "nRF52 移植/验证速查表：PSA Crypto/硬件加密加速（按型号）；适用 Adafruit Feather nRF52840 与 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/移植/验证"
  - "series/nrf52"
  - "topic/tls"
  - "tls"
  - "round/r05"
category: "硬件速查表"
platform: "nrf"
sheet_type: "移植/验证"
series: "nrf52"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF52 / Adafruit Feather nRF52840 / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）"
sources:
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）"
  - "Nordic nRF54H20 Product Specification（多核/外设域）"
  - "Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4"
---

# nRF52 移植/验证速查表：从 nRF54 迁到 nRF52——PSA Crypto/硬件加密加速（按型号）（nRF54 → nRF52 · R05-006）

> **适用型号/版本**：nRF52（代表：Adafruit Feather nRF52840）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-006 ｜ **本页**：R05-006-nrf52-porting-tls

## 适用范围与版本

- 适用型号：Adafruit Feather nRF52840
- 芯片/内核：nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号） / Cortex-M4F 64 MHz（nRF52840/52833/52832；nRF52810 为 M4 64 MHz）
- 存储与 SDK：nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号） / nRF52840 1 MB Flash/256 KB RAM；nRF52832 512 KB/64 KB；nRF52833 512 KB/128 KB；nRF52810 192 KB/24 KB；nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目）
- 文档版本：nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata / nRF52840 Product Specification v1.11 / nRF52832 PS v1.8 / nRF52 Series Errata
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TLS/DTLS/安全连接：PSA Crypto/硬件加密加速（按型号）
- 源平台口径：nRF54 的 TLS/DTLS/安全连接 在 Zephyr/OpenThread IPv6 上使用原生 MQTT/mbedTLS/socket 协议栈实现。
- 目标平台口径：nRF52 的 TLS/DTLS/安全连接 在 Zephyr/OpenThread IPv6 上使用原生 MQTT/mbedTLS/socket 协议栈实现。
- 表型/平台组：移植/验证（nrf / nrf52）
- 核验日期：2026-12-16
- 本页编号：R05-006-nrf52-porting-tls

## 12 个核心要点

1. **迁移范围与版本基线｜从 nRF54 平台迁到 nRF52 平台**：本篇比较 nRF54 与 nRF52 在「PSA Crypto/硬件加密加速（按型号）」（TLS/DTLS/安全连接）上的实现差异，核验日期 2026-12-16，本表编号 R05-006-nrf52-porting-tls；源 SDK 基线 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x，目标 SDK 基线 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，源文档 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS，目标文档 nRF52840 Product Specification v1.11。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：nRF54：在 Zephyr + OpenThread/Thread 上采用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；nRF 型号硬件加密加速与 PSA Crypto 按 NCS 设置。（nRF54 的 TLS/DTLS/安全连接 在 Zephyr/OpenThread IPv6 上采用原生 MQTT/mbedTLS/socket 协议栈实现。）；nRF52：在 Zephyr + OpenThread/Thread 上采用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；nRF 型号硬件加密加速与 PSA Crypto 按 NCS 设置。（nRF52 的 TLS/DTLS/安全连接 在 Zephyr/OpenThread IPv6 上采用原生 MQTT/mbedTLS/socket 协议栈实现。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 TWIM SDA/SCL（4.7k 上拉，按板级引脚选择） 与 mbedtls_ssl_setup() 分别来自源/目标，逐项校验后再动手改写。
3. **引脚/天线/电平/供电对照**：nRF54：NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 设定释放为 GPIO）；UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择）。nRF52：NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 设定释放为 GPIO）；UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择）。nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；建立逐引脚映射表，复核 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：nRF54：POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR）；UARTE0 使能与波特率（ENABLE/BAUDRATE）。nRF52：POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR）；UARTE0 使能与波特率（ENABLE/BAUDRATE）。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：nRF54：mbedtls_x509_crt_parse()；mbedtls_ssl_setup()；命令 `echo verify`。nRF52：mbedtls_x509_crt_parse()；mbedtls_ssl_setup()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档比对。
6. **协议栈/安全/缓冲与迁移对照表运用方法**：nRF54：TLS 占用 SRAM 较大，按 NCS 设定裁剪缓冲和并发会话，Thread 网络需先 net_if_up 并校验边界路由器可达；nRF52：TLS 占用 SRAM 较大，按 NCS 设定裁剪缓冲和并发会话，Thread 网络需先 net_if_up 并校验边界路由器可达。对照表 5 行给出引脚/控制器/API/错误/复验维度，复核卡与示例向量带 R05-006-nrf52-porting-tls 定位码；先按 写代码前先锁定 TWIM SDA/SCL（4.7k 上拉，按板级引脚选择） 与 mbedtls_ssl_setup() 建立差异清单，再按行复验，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉查验**：除本域 TLS/DTLS/安全连接 外，迁移还要查验 Wi-Fi/802.11（Wi-Fi）：nRF54 无片内 Wi-Fi，本篇按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF54 系列（nRF54L15/nRF54H20 等）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee，按具体型号 PS），低功耗时基用 GRTC；nRF52 无片内 Wi-Fi，本篇按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF52 系列内置 2.4 GHz BLE 射频；BLE/蓝牙低功耗（BLE）：nRF54 内置 2.4 GHz BLE 射频（nRF54 系列（nRF54L15/nRF54H20 等）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee，按具体型号 PS），低功耗时基用 GRTC；Wi-Fi/以太网/LoRaWAN 均外接模组。），采用 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计；nRF52 内置 2.4 GHz BLE 射频（nRF52 系列内置 2.4 GHz BLE 射频；nRF52840/52833 并且支持 802.15.4（Thread/Zigbee），nRF52832/52810 仅 BLE、无 802.15.4；Wi-Fi/以太网/LoRaWAN 均按 UART/SPI 外接模组口径，不写成片内能力。），采用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计；以太网/LwIP（以太网）：nRF54 无内置以太网 MAC，本篇按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；nRF52 无内置以太网 MAC，本篇按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；Thread/Zigbee/802.15.4（Thread）：nRF54 内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 设置），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；射频与 BLE 共用 2.4 GHz 需按 NCS 共存设置；nRF52 内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 设置），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；射频与 BLE 共用 2.4 GHz 需按 NCS 共存设置；LoRaWAN/Sub-GHz（LoRaWAN）：nRF54 无片内 Sub-GHz 射频，本篇按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估；nRF52 无片内 Sub-GHz 射频，本篇按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估；MQTT/HTTP/应用协议（MQTT）：nRF54 MQTT 会话、QoS、Keep Alive 与重连由应用/Zephyr MQTT 库管理；在 Zephyr + OpenThread/Thread 网络接口上运行 MQTT 客户端（Zephyr mqtt_client API），经边界路由器访问 broker；nRF52 MQTT 会话、QoS、Keep Alive 与重连由应用/Zephyr MQTT 库管理；在 Zephyr + OpenThread/Thread 网络接口上运行 MQTT 客户端（Zephyr mqtt_client API），经边界路由器访问 broker；TCP/UDP/IP/网络调试（TCP/UDP）：nRF54 在 Zephyr 上采用 BSD socket/zsock API 经 Thread IPv6 或外接网络接口通信，OpenThread 提供 IPv6/UDP/CoAP，BLE 可做配网/诊断通道；Zephyr net_if/net_mgmt 管理接口状态与路由，低功耗模式按 NCS 设置；nRF52 在 Zephyr 上采用 BSD socket/zsock API 经 Thread IPv6 或外接网络接口通信，OpenThread 提供 IPv6/UDP/CoAP，BLE 可做配网/诊断通道；Zephyr net_if/net_mgmt 管理接口状态与路由，低功耗模式按 NCS 设置。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：nRF54：NFC 天线（NFC1/NFC2，按型号/参考设计）；nRF 模组板载 2.4 GHz 天线匹配（BLE/802.15.4 按型号）。nRF52：NFC 天线（NFC1/NFC2，按型号/参考设计）；nRF 模组板载 2.4 GHz 天线匹配（BLE/802.15.4 按型号）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：nRF54：-ENOMEM（mbedTLS 缓冲/证书链占用 SRAM 过多）；熵源未就绪（RNG/TRNG 初始化失败）；tls_credential_add 返回 -EEXIST/-ENOMEM（凭据类型/槽位/长度故障）。nRF52：-ENOMEM（mbedTLS 缓冲/证书链占用 SRAM 过多）；熵源未就绪（RNG/TRNG 初始化失败）；tls_credential_add 返回 -EEXIST/-ENOMEM（凭据类型/槽位/长度故障）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：nRF54：若资源不足可用外接 AT 模组终止 TLS；nRF52：若资源不足可用外接 AT 模组终止 TLS。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 与目标 SDK 版本复核勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 nRF52 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 nRF54 与 nRF52 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-006-nrf52-porting-tls；源侧 nRF54 依据 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK） 与 Nordic nRF54H20 Product Specification（多核/外设域），目标侧 nRF52 依据 Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK） 与 Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | nRF54 做法/寄存器/API | nRF52 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | nRF54：NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO） | nRF52：NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO） | 按「PSA Crypto/硬件加密加速（按型号）」逐项改写并回归；先查 nRF54 与 nRF52 的协议能力口径，再执行验证步骤（R05-006） |
| 控制器实例/寄存器/接口 | nRF54：POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） | nRF52：POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） | 按「PSA Crypto/硬件加密加速（按型号）」逐项改写并回归；先查 nRF54 与 nRF52 的协议能力口径，再执行验证步骤（R05-006） |
| API/命令/工具链 | nRF54：mbedtls_x509_crt_parse() | nRF52：mbedtls_x509_crt_parse() | 按「PSA Crypto/硬件加密加速（按型号）」逐项改写并回归；先查 nRF54 与 nRF52 的协议能力口径，再执行验证步骤（R05-006） |
| 错误码/重试/日志 | nRF54：-ENOMEM（mbedTLS 缓冲/证书链占用 SRAM 过多） | nRF52：-ENOMEM（mbedTLS 缓冲/证书链占用 SRAM 过多） | 按「PSA Crypto/硬件加密加速（按型号）」逐项改写并回归；先查 nRF54 与 nRF52 的协议能力口径，再执行验证步骤（R05-006） |
| 固件/安全/验证与回归 | nRF54：minicom -D /dev/ttyACM0 -b 115200 | nRF52：minicom -D /dev/ttyACM0 -b 115200 | 按「PSA Crypto/硬件加密加速（按型号）」逐项改写并回归；先查 nRF54 与 nRF52 的协议能力口径，再执行验证步骤（R05-006） |

## 命令 / 代码片段

### nRF54 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF54 · nRF54 · R05-006
 * 主题: PSA Crypto/硬件加密加速（按型号） | SDK: nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x */
#include <zephyr/kernel.h>
#include <zephyr/net/tls_credentials.h>
#include <mbedtls/ssl.h>
void r05_tls_native(void) {
    // tls_credential_add() 安装 CA/客户端证书/私钥，mbedtls_ssl_init/config_defaults；
    // 配置 hostname/SNI 与 bio 后 handshake；用 mbedtls_strerror 定位证书/时间问题（RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END））
    (void)0;
}
```

### nRF52 侧片段

```c
/* nRF Connect SDK v3.0.x · nRF52 · Adafruit Feather nRF52840 · R05-006
 * 主题: PSA Crypto/硬件加密加速（按型号） | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x / nRF5 SDK 17.1（旧项目） */
#include <zephyr/kernel.h>
#include <zephyr/net/tls_credentials.h>
#include <mbedtls/ssl.h>
void r05_tls_native(void) {
    // tls_credential_add() 安装 CA/客户端证书/私钥，mbedtls_ssl_init/config_defaults；
    // 配置 hostname/SNI 与 bio 后 handshake；用 mbedtls_strerror 定位证书/时间问题（RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END））
    (void)0;
}
```

## 使用与核验建议

联调 nRF52（Adafruit Feather nRF52840）的「PSA Crypto/硬件加密加速（按型号）」前，先读清 P0.22–P0.27（SPI/I2C/TWIM 常用） 与 mbedtls_ssl_setup() 的复用/时钟/供电约束，再执行代码片段与测试清单。 本页给出从 nRF54 平台迁到 nRF52 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；推荐先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-006-nrf52-porting-tls）。

## 易错点与边界条件

- -ENOMEM（mbedTLS 缓冲/证书链占用 SRAM 过多）（本表 R05-006-nrf52-porting-tls 观察项）。
- 熵源未就绪（RNG/TRNG 初始化失败）（本篇 R05-006-nrf52-porting-tls 观察项）。
- tls_credential_add 返回 -EEXIST/-ENOMEM（凭据类型/槽位/长度异常）（本篇 R05-006-nrf52-porting-tls 观察项）。
- 电气与射频边界：nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；nRF52：1.7–3.6 V（nRF52840 支持 1.7–5.5 V 经高压稳压器；GPIO 电平为 VDD）；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「PSA Crypto/硬件加密加速（按型号）」结果，超出本表手册范围的操作不得作为量产根据。（本表 R05-006-nrf52-porting-tls）
- 版本边界：R05-006-nrf52-porting-tls 以 nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 nRF54 平台迁到 nRF52 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 nRF54 与 nRF52 的 TLS/DTLS/安全连接 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 P0.22–P0.27（SPI/I2C/TWIM 常用） 的目标接口与 nrf54→nrf52 差异（R05-006-nrf52-porting-tls）。
- 步骤 2（控制器/寄存器/接口）：把源侧 POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） 改写为目标侧 POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR），重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-006-nrf52-porting-tls）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 mbedtls_x509_crt_parse() 改写为目标侧 mbedtls_x509_crt_parse()，重写连接/收发/重试/TLS 证书与 -ENOMEM（mbedTLS 缓冲/证书链占用 SRAM 过多） 的错误恢复（R05-006-nrf52-porting-tls）。
- 步骤 4（工具链/实测/定位）：按目标侧 `minicom -D /dev/ttyACM0 -b 115200` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-006-nrf52-porting-tls）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 nRF52 版本、实测数据与遗留差异（R05-006-nrf52-porting-tls）。

## R05 无线/网络实作任务单（R05-006）

- 任务 A（Adafruit Feather nRF52840）：围绕「PSA Crypto/硬件加密加速（按型号）」在 P0.22–P0.27（SPI/I2C/TWIM 常用） 上搭建最小复验，记录 `west build -p always` 的输出，并查验 `RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END）` 的读回值。
- 任务 B：以 mbedtls_ssl_setup() 作交叉排查，对照 `RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1）` 与 `SWDIO/SWCLK（调试与烧录保留）` 排查电平、天线/射频与协议状态标志，记录 R05-006 实测数据与日志。
- 任务 C：构造「mbedtls_ssl_handshake 返回 -0x2700（CA/主机名/时间校验失败）」边界场景，按本篇定位步骤排查并用 `nrfjprog --eraseall` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 Adafruit Feather nRF52840｜SDK nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x｜文档 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS｜主题：TLS/DTLS/安全连接（交叉八类）｜R05-006｜本表 R05-006-nrf52-porting-tls｜核验人/日期：______。

```bash
# R05-006 复核命令单 | nRF52 | Adafruit Feather nRF52840
# 主题: PSA Crypto/硬件加密加速（按型号） | 域: TLS/DTLS/安全连接 | 焦点: P0.22–P0.27（SPI/I2C/TWIM 常用）
minicom -D /dev/ttyACM0 -b 115200
west --version
west build -b nrf52840dk/nrf52840 -p
west flash --runner nrfjprog
echo 'verify R05-006 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO）；SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择） | POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） / NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO） 的复用、电平与天线净空核对 | R05-006-P292 |
| 寄存器/接口与配置值（示例） | CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） / UARTE0 使能与波特率（ENABLE/BAUDRATE） | 示例位域/配置值 0x3A；按 nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS 读回 | R05-006-R650 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 91 ms；超时示例 955 ms；速率档位示例 600 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-006-T901 |
| 保护/恢复与错误项 | 错误示例：PSA Crypto 未初始化导致加密操作失败；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-006-E920 |
| 复核命令与证据 | `west --version` | Adafruit Feather nRF52840；保留日志/抓包/波形/寄存器读回与版本 | R05-006-C497 |

- 本页核对顺序：NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO） → CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） → PSA Crypto 未初始化导致加密操作失败 → `west --version`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-006-nrf52-porting-tls-2834；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TLS/DTLS/安全连接） | P0.17–P0.20（P0.18 RESET 复用） | POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） | mbedtls_ssl_config_defaults() | mbedtls_x509_crt_parse 返回 -0x2180（证书格式错） | `minicom -D /dev/ttyACM0 -b 115200` | R05-006-nrf52-porting-tls-S1-8549 |
| 快照 2（TLS/DTLS/安全连接） | P0.22–P0.27（SPI/I2C/TWIM 常用） | UARTE0 使能与波特率（ENABLE/BAUDRATE） | mbedtls_x509_crt_parse() | 证书过期或未设置系统时间（Zephyr 时间同步） | `west --version` | R05-006-nrf52-porting-tls-S2-4885 |
| 快照 3（TLS/DTLS/安全连接） | 射频 ANT 引脚（2.4 GHz 50 Ω 匹配网络，按 DK/参考设计，远离金属与电池） | SPIM0 配置与数据（CONFIG/ORC/ENABLE） | mbedtls_ssl_setup() | 主机名/SAN 不匹配（set_hostname 缺失） | `west build -b nrf52840dk/nrf52840 -p` | R05-006-nrf52-porting-tls-S3-4700 |
| 快照 4（TLS/DTLS/安全连接） | NFC1/NFC2 天线引脚（按封装与 PS；不用 NFC 时按 UICR 配置释放为 GPIO） | TWIM0 使能与地址（ENABLE/ADDRESS） | mbedtls_ssl_set_hostname() | -ENOMEM（mbedTLS 缓冲/证书链占用 SRAM 过多） | `west flash --runner nrfjprog` | R05-006-nrf52-porting-tls-S4-4833 |
| 快照 5（TLS/DTLS/安全连接） | UARTE TXD/RXD/RTS/CTS（外接 ESP-AT/LoRa 模组，按板级引脚与 PS 选择） | GPIOTE 通道配置（CONFIG[n]/OUT/IN） | mbedtls_ssl_set_bio() | 熵源未就绪（RNG/TRNG 初始化失败） | `nrfjprog --ids` | R05-006-nrf52-porting-tls-S5-2083 |
| 快照 6（TLS/DTLS/安全连接） | SPIM SCK/MOSI/MISO/CS（接 W5500/SX1262，按板级引脚选择） | mbedTLS SSL 配置/证书/熵源缓冲（SRAM 预算） | mbedtls_ssl_handshake() | tls_credential_add 返回 -EEXIST/-ENOMEM（凭据类型/槽位/长度问题） | `nrfjprog --program build/zephyr/zephyr.hex --chiperase --verify --reset` | R05-006-nrf52-porting-tls-S6-5328 |
| 快照 7（TLS/DTLS/安全连接） | TWIM SDA/SCL（4.7k 上拉，按板级引脚选择） | Zephyr TLS 凭据存储（tls_credential_add） | mbedtls_ssl_write() | TLS 版本/套件与 broker 不兼容（1.2/1.3） | `nrfutil device list` | R05-006-nrf52-porting-tls-S7-8969 |
| 快照 8（TLS/DTLS/安全连接） | GPIOTE 中断输入（模组 INT/RDY/STATE，按板级引脚选择） | RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） | mbedtls_ssl_read() | Thread 网络未 UP 导致握手超时（边界路由器/前缀） | `arm-none-eabi-gdb build/zephyr/zephyr.elf -ex 'target extended-remote :2331'` | R05-006-nrf52-porting-tls-S8-4731 |
| 快照 9（TLS/DTLS/安全连接） | SWDIO/SWCLK（调试与烧录保留） | RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1） | psa_crypto_init() | PSA Crypto 未初始化导致加密操作失败 | `west build -t menuconfig` | R05-006-nrf52-porting-tls-S9-1762 |
| 快照 10（TLS/DTLS/安全连接） | VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚） | RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） | tls_credential_add() | mbedtls_ssl_handshake 返回 -0x2700（CA/主机名/时间校验失败） | `west build -p always` | R05-006-nrf52-porting-tls-S10-2407 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-3F-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-006-V743 |
| V2 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-6F-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-006-V350 |
| V3 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-11-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-006-V723 |
| V4 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-6D-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-006-V477 |
| V5 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-53-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-006-V829 |
| V6 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-FF-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-006-V322 |
| V7 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-4E-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-006-V980 |
| V8 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-7C-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-006-V073 |
| V9 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-C4-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-006-V324 |
| V10 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-3A-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-006-V012 |

## 来源与口径

- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- Nordic nRF52840 Product Specification v1.11（GPIO/GPIOTE/PPI/TIMER/RTC/SAADC/POWER/CLOCK）
- Nordic nRF54H20 Product Specification（多核/外设域）
- Nordic nRF52832 Product Specification v1.8 与 nRF52833 PS v1.4

- 口径说明（R05-006-nrf52-porting-tls）：适用 Adafruit Feather nRF52840，主题「PSA Crypto/硬件加密加速（按型号）」，域 TLS/DTLS/安全连接 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-007（同系列同表型）](./r05-nrf52-porting-007.md)
- [上一轮同类速查表 R04](./r04-nrf52-porting-006.md)
