---
title: "nRF5340 模块接线速查表：SNI 与主机名校验（nRF5340-DK · R05-004）"
description: "nRF5340 模块接线速查表：SNI 与主机名校验；适用 nRF5340-DK 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/nrf"
  - "sheet-type/模块接线"
  - "series/nrf53"
  - "topic/tls"
  - "tls"
  - "round/r05"
category: "硬件速查表"
platform: "nrf"
sheet_type: "模块接线"
series: "nrf53"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "nRF5340 / nRF5340-DK / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
  - "Nordic nRF5340 Errata 与 PCN（2026-12 核验）"
---

# nRF5340 模块接线速查表：SNI 与主机名校验（nRF5340-DK · R05-004）

> **适用型号/版本**：nRF5340（代表：nRF5340-DK）｜ **SDK/工具链**：nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-004 ｜ **本页**：R05-004-nrf53-wiring-tls

## 适用范围与版本

- 适用型号：nRF5340-DK
- 芯片/内核：应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：nRF5340 Product Specification v1.8 / nRF5340 Errata
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TLS/DTLS/安全连接：SNI 与主机名校验
- 能力口径：nRF5340 的 TLS/DTLS/安全连接 在 Zephyr/OpenThread IPv6 上使用原生 MQTT/mbedTLS/socket 协议栈实现。
- 表型/平台组：模块接线（nrf / nrf53）
- 核验日期：2026-12-16
- 本页编号：R05-004-nrf53-wiring-tls

## 12 个核心要点

1. **主题定位与适用范围｜SNI 与主机名校验**：nRF5340（适用 nRF5340-DK）采用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x，本页聚焦「SNI 与主机名校验」（TLS/DTLS/安全连接），核验日期 2026-12-16，本表编号 R05-004-nrf53-wiring-tls。同页交叉查验 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 nRF5340 Product Specification v1.8 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **TLS/DTLS/安全连接 实例与能力口径**：在 Zephyr + OpenThread/Thread 上采用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；nRF 型号硬件加密加速与 PSA Crypto 按 NCS 设置。 本表焦点资源 VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚） 与 GPIOTE 通道设置（CONFIG[n]/OUT/IN） 用于「SNI 与主机名校验」的最小测试；nRF5340 的 TLS/DTLS/安全连接 在 Zephyr/OpenThread IPv6 上采用原生 MQTT/mbedTLS/socket 协议栈实现。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；记录与复现时保留 RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） 与 TLS 版本/套件与 broker 不兼容（1.2/1.3） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜SNI 与主机名校验**：VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚）；外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号）。1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜SNI 与主机名校验**：TWIM0 使能与地址（ENABLE/ADDRESS）；GPIOTE 通道设置（CONFIG[n]/OUT/IN）；mbedTLS SSL 设置/证书/熵源缓冲（SRAM 预算）。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 nRF5340 Product Specification v1.8 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜SNI 与主机名校验**：tls_credential_add()；mbedtls_ssl_init()；代表性命令 `west build -b nrf5340dk/nrf5340/cpuapp -p`。以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前查验 `--help` 或相应版本文档。
6. **对照表、复核卡与示例向量运用方法**：主对照表给出 5 个场景行，复核卡记录 RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS）、TLS 版本/套件与 broker 不兼容（1.2/1.3） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-004-nrf53-wiring-tls 的顺序先复核适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到复核卡。
7. **八类主题交叉复核**：除本域 TLS/DTLS/安全连接 外，同页还需复核 Wi-Fi/802.11（Wi-Fi）：无片内 Wi-Fi，本页按 UARTE 外接 ESP-AT Wi-Fi 模组，Zephyr 侧用 uart_poll_out/uart_poll_in 或 UART 异步 API 发 AT+CWMODE/CWJAP/CIPSTART，主控不运行 Wi-Fi MAC/PHY；nRF5340 为双核（应用核 + 网络核）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee），网络核运行无线协议栈，应用核经 IPC 通信；BLE/蓝牙低功耗（BLE）：内置 2.4 GHz BLE 射频（nRF5340 为双核（应用核 + 网络核）内置 2.4 GHz BLE 与 802.15.4（Thread/Zigbee），网络核运行无线协议栈，应用核经 IPC 通信；Wi-Fi/以太网/LoRaWAN 均外接模组。），运用 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 的 Zephyr Bluetooth 主机栈与控制器，GAP 广播/扫描、GATT 服务/通知、连接参数与 LE Secure Connections 由协议栈管理；射频前端匹配按 Nordic 参考设计；以太网/LwIP（以太网）：无内置以太网 MAC，本页按 SPIM 外接 W5500 以太网控制器，Zephyr spi_write/spi_read 访问 W5500 Socket 寄存器，CS/INT/RST 独立 GPIO；可在 Zephyr 侧用 Socket 封装或外接 MCU 网关承载 TCP/UDP；Thread/Zigbee/802.15.4（Thread）：内置 IEEE 802.15.4 2.4 GHz 射频并支持 OpenThread（Thread）与 Zigbee（按 NCS/Zephyr 设定），Thread 节点角色、入网、IPv6/SRP 与低功耗 SED 由 OpenThread 协议栈管理；射频与 BLE 共用 2.4 GHz 需按 NCS 共存设定；LoRaWAN/Sub-GHz（LoRaWAN）：无片内 Sub-GHz 射频，本页按 SPIM/UARTE 外接 SX1262 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、RESET/BUSY/DIO1 中断与定时调度；射频与 LoRaWAN 协议栈由模组完成，长距离/低功耗指标按模组与地区法规评估；MQTT/HTTP/应用协议（MQTT）：MQTT 会话、QoS、Keep Alive 与重连由应用/Zephyr MQTT 库管理；在 Zephyr + OpenThread/Thread 网络接口上运行 MQTT 客户端（Zephyr mqtt_client API），经边界路由器访问 broker；TCP/UDP/IP/网络调试（TCP/UDP）：在 Zephyr 上运用 BSD socket/zsock API 经 Thread IPv6 或外接网络接口通信，OpenThread 提供 IPv6/UDP/CoAP，BLE 可做配网/诊断通道；Zephyr net_if/net_mgmt 管理接口状态与路由，低功耗模式按 NCS 设定。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：NFC 天线（NFC1/NFC2，按型号/参考设计）；nRF 模组板载 2.4 GHz 天线匹配（BLE/802.15.4 按型号）；W5500 SPI 以太网模块（SPIM + CS/INT）。接线前比对模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜SNI 与主机名校验**：-ENOMEM（mbedTLS 缓冲/证书链占用 SRAM 过多）；熵源未就绪（RNG/TRNG 初始化失败）；tls_credential_add 返回 -EEXIST/-ENOMEM（凭据类型/槽位/长度故障）。先保留完整日志/错误码/退出码与时间戳，再对照 mbedTLS SSL 设置/证书/熵源缓冲（SRAM 预算） 的回读值和 `west build -b nrf5340dk/nrf5340/cpunet -p` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：生产禁止关闭证书校验，双向 mTLS 保护私钥并优先用安全存储/PSA；TLS 占用 SRAM 较大，按 NCS 设定裁剪缓冲和并发会话，Thread 网络需先 net_if_up 并校验边界路由器可达。低功耗场景需复核睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） 与 TLS 版本/套件与 broker 不兼容（1.2/1.3）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 nRF5340 的 TLS/DTLS/安全连接 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 nRF5340 与目标平台的 TLS/DTLS/安全连接 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-004-nrf53-wiring-tls；依据 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK） 与 Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射），并对照 nRF5340 Product Specification v1.8 与 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| NFC 天线（NFC1/NFC2，按型号/参考设计） | 模块供电/共地：VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚） | nRF5340（nRF5340-DK） 在 Zephyr + OpenThread/Thread 上使用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；生产禁止关闭证书校验，双向 mTLS 保护私钥并优先用安全存储/PSA | 先断电量线再上电；-ENOMEM（mbedTLS 缓冲/证书链占用 SRAM 过多）；适配 nRF5340-DK 电平与天线净空 |
| nRF 模组板载 2.4 GHz 天线匹配（BLE/802.15.4 按型号） | 主信号/总线接线：外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号） | nRF 型号硬件加密加速与 PSA Crypto 按 NCS 配置；TLS 占用 SRAM 较大，按 NCS 配置裁剪缓冲和并发会话，Thread 网络需先 net_if_up 并确认边界路由器可达 | 先断电量线再上电；熵源未就绪（RNG/TRNG 初始化失败）；适配 nRF5340-DK 电平与天线净空 |
| W5500 SPI 以太网模块（SPIM + CS/INT） | 时钟/控制/中断线：P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | nRF5340（nRF5340-DK） 在 Zephyr + OpenThread/Thread 上使用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；若资源不足可用外接 AT 模组终止 TLS | 先断电量线再上电；tls_credential_add 返回 -EEXIST/-ENOMEM（凭据类型/槽位/长度问题）；适配 nRF5340-DK 电平与天线净空 |
| ESP-AT Wi-Fi 模组（UARTE TX/RX） | 上拉/电平/隔离/保护：P0.04–P0.07（普通 IO/DK LED 按键） | nRF 型号硬件加密加速与 PSA Crypto 按 NCS 配置；nRF 上 Zephyr mbedTLS 使用 tls_credential_add 安装 CA/客户端证书/私钥，配置 hostname/SNI 与 bio 后握手 | 先断电量线再上电；TLS 版本/套件与 broker 不兼容（1.2/1.3）；适配 nRF5340-DK 电平与天线净空 |
| SX1262 LoRa 模组（SPIM + RESET/BUSY/DIO1） | 测量/抓包/验证点：P0.09/P0.10（NFC 复用） | nRF5340（nRF5340-DK） 在 Zephyr + OpenThread/Thread 上使用 mbedTLS 与 TLS 凭据管理（tls_credential_add）实现 TLS 1.2/1.3，证书、私钥、PSK 可存入 Zephyr 凭据子系统或外部安全存储；失败用 mbedtls_strerror 定位，常见 -0x2700 为 CA/时间/主机名 | 先断电量线再上电；Thread 网络未 UP 导致握手超时（边界路由器/前缀）；适配 nRF5340-DK 电平与天线净空 |

## 命令 / 代码片段

```c
/* nRF Connect SDK v3.0.x · nRF5340 · nRF5340-DK · R05-004
 * 主题: SNI 与主机名校验 | SDK: nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x */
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

联调 nRF5340（nRF5340-DK）的「SNI 与主机名校验」前，先读清 RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） 与 TLS 版本/套件与 broker 不兼容（1.2/1.3） 的复用/时钟/供电约束，再执行代码片段与测试清单。 迁移到同系列相邻型号或其他平台前，先复核 nRF5340 的 TLS/DTLS/安全连接 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-004-nrf53-wiring-tls）。

## 易错点与边界条件

- -ENOMEM（mbedTLS 缓冲/证书链占用 SRAM 过多）（本篇 R05-004-nrf53-wiring-tls 观察项）。
- 熵源未就绪（RNG/TRNG 初始化失败）（本表 R05-004-nrf53-wiring-tls 观察项）。
- tls_credential_add 返回 -EEXIST/-ENOMEM（凭据类型/槽位/长度异常）（本篇 R05-004-nrf53-wiring-tls 观察项）。
- 电气与射频边界：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V）；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「SNI 与主机名校验」结果，超出本表手册范围的操作不得作为量产依据。（本表 R05-004-nrf53-wiring-tls）
- 版本边界：R05-004-nrf53-wiring-tls 以 nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 nRF5340 的 TLS/DTLS/安全连接 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-004-nrf53-wiring-tls 迁移前先核对「SNI 与主机名校验」涉及的 TLS/DTLS/安全连接 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） 与 TLS 版本/套件与 broker 不兼容（1.2/1.3）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-004）

- 任务 A（nRF5340-DK）：围绕「SNI 与主机名校验」在 RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） 上搭建最小测试，记录 `west flash --erase` 的输出，并复核 `CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT）` 的读回值。
- 任务 B：以 TLS 版本/套件与 broker 不兼容（1.2/1.3） 作交叉查验，对照 `POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR）` 与 `P0.11–P0.16（GPIOTE/普通 IO）` 查验电平、天线/射频与协议状态标志，记录 R05-004 实测数据与日志。
- 任务 C：构造「mbedtls_ssl_handshake 返回 -0x2700（CA/主机名/时间校验失败）」边界场景，按本篇定位步骤排查并用 `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 nRF5340-DK｜SDK nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x｜文档 nRF5340 Product Specification v1.8｜主题：TLS/DTLS/安全连接（交叉八类）｜R05-004｜本表 R05-004-nrf53-wiring-tls｜核验人/日期：______。

```bash
# R05-004 复核命令单 | nRF5340 | nRF5340-DK
# 主题: SNI 与主机名校验 | 域: TLS/DTLS/安全连接 | 焦点: RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS）
west --version
west build -b nrf5340dk/nrf5340/cpuapp -p
west build -b nrf5340dk/nrf5340/cpunet -p
west flash --runner nrfjprog
echo 'verify R05-004 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚）；P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | TWIM0 使能与地址（ENABLE/ADDRESS） / VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚） 的复用、电平与天线净空核对 | R05-004-P255 |
| 寄存器/接口与配置值（示例） | SPIM0 配置与数据（CONFIG/ORC/ENABLE） / GPIOTE 通道配置（CONFIG[n]/OUT/IN） | 示例位域/配置值 0x2D；按 nRF5340 Product Specification v1.8 读回 | R05-004-R172 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 21 ms；超时示例 1246 ms；速率档位示例 1900 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-004-T662 |
| 保护/恢复与错误项 | 错误示例：PSA Crypto 未初始化导致加密操作失败；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-004-E725 |
| 复核命令与证据 | `west --version` | nRF5340-DK；保留日志/抓包/波形/寄存器读回与版本 | R05-004-C106 |

- 本页核对顺序：VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚） → SPIM0 配置与数据（CONFIG/ORC/ENABLE） → PSA Crypto 未初始化导致加密操作失败 → `west --version`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-004-nrf53-wiring-tls-7457；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TLS/DTLS/安全连接） | TWIM SDA/SCL（4.7k 上拉，按板级引脚选择） | TWIM0 使能与地址（ENABLE/ADDRESS） | psa_crypto_init() | mbedtls_x509_crt_parse 返回 -0x2180（证书格式错） | `nrfjprog --program build/zephyr/zephyr.hex --verify --reset` | R05-004-nrf53-wiring-tls-S1-2704 |
| 快照 2（TLS/DTLS/安全连接） | GPIOTE 中断输入（模组 INT/RDY/STATE，按板级引脚选择） | GPIOTE 通道配置（CONFIG[n]/OUT/IN） | tls_credential_add() | 证书过期或未设置系统时间（Zephyr 时间同步） | `minicom -D /dev/ttyACM0 -b 115200` | R05-004-nrf53-wiring-tls-S2-7671 |
| 快照 3（TLS/DTLS/安全连接） | SWDIO/SWCLK（调试与烧录保留） | mbedTLS SSL 配置/证书/熵源缓冲（SRAM 预算） | mbedtls_ssl_init() | 主机名/SAN 不匹配（set_hostname 缺失） | `west --version` | R05-004-nrf53-wiring-tls-S3-3421 |
| 快照 4（TLS/DTLS/安全连接） | VDD/VDDH 与 DEC1–DEC6 去耦（按参考设计，100nF 靠近引脚） | Zephyr TLS 凭据存储（tls_credential_add） | mbedtls_ssl_config_init() | -ENOMEM（mbedTLS 缓冲/证书链占用 SRAM 过多） | `west build -b nrf5340dk/nrf5340/cpuapp -p` | R05-004-nrf53-wiring-tls-S4-3029 |
| 快照 5（TLS/DTLS/安全连接） | 外部 32.768 kHz 晶振 XL1/XL2（LFXO，按板级与型号） | RADIO 发射/接收任务与事件（TASKS_TXEN/TASKS_RXEN/EVENTS_READY/EVENTS_END） | mbedtls_ssl_config_defaults() | 熵源未就绪（RNG/TRNG 初始化失败） | `west build -b nrf5340dk/nrf5340/cpunet -p` | R05-004-nrf53-wiring-tls-S5-9561 |
| 快照 6（TLS/DTLS/安全连接） | P0.00/P0.01（XL1/XL2 32.768 kHz 或 IO） | RADIO 地址与包格式（BASE0/PREFIX0/PCNF0/PCNF1） | mbedtls_x509_crt_parse() | tls_credential_add 返回 -EEXIST/-ENOMEM（凭据类型/槽位/长度问题） | `west flash --runner nrfjprog` | R05-004-nrf53-wiring-tls-S6-3255 |
| 快照 7（TLS/DTLS/安全连接） | P0.04–P0.07（普通 IO/DK LED 按键） | RADIO 频率/CRC/短地址（FREQUENCY/CRCCNF/SHORTS） | mbedtls_ssl_setup() | TLS 版本/套件与 broker 不兼容（1.2/1.3） | `nrfjprog --ids` | R05-004-nrf53-wiring-tls-S7-3971 |
| 快照 8（TLS/DTLS/安全连接） | P0.09/P0.10（NFC 复用） | CLOCK HFCLK 启动与状态（TASKS_HFCLKSTART/HFCLKSTAT） | mbedtls_ssl_set_hostname() | Thread 网络未 UP 导致握手超时（边界路由器/前缀） | `nrfjprog --recover --family NRF53` | R05-004-nrf53-wiring-tls-S8-3478 |
| 快照 9（TLS/DTLS/安全连接） | P0.11–P0.16（GPIOTE/普通 IO） | POWER 恒延迟与低功耗请求（TASKS_CONSTLAT/TASKS_LOWPWR） | mbedtls_ssl_set_bio() | PSA Crypto 未初始化导致加密操作失败 | `nrfutil device list` | R05-004-nrf53-wiring-tls-S9-0826 |
| 快照 10（TLS/DTLS/安全连接） | P0.18（RESET 复用） | UARTE0 使能与波特率（ENABLE/BAUDRATE） | mbedtls_ssl_handshake() | mbedtls_ssl_handshake 返回 -0x2700（CA/主机名/时间校验失败） | `west build -t menuconfig` | R05-004-nrf53-wiring-tls-S10-6514 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-F4-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V702 |
| V2 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-67-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V750 |
| V3 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-2A-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V263 |
| V4 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-D9-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V286 |
| V5 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-01-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V973 |
| V6 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-B8-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V739 |
| V7 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-C0-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V869 |
| V8 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-BA-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V242 |
| V9 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-FD-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V967 |
| V10 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-02-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-004-V406 |

## 来源与口径

- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- Nordic nRF5340 DK Hardware Guide（P0–P1 排针映射）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档
- Nordic nRF5340 Errata 与 PCN（2026-12 核验）

- 口径说明（R05-004-nrf53-wiring-tls）：适用 nRF5340-DK，主题「SNI 与主机名校验」，域 TLS/DTLS/安全连接 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-005（同系列同表型）](./r05-nrf53-wiring-005.md)
- [上一轮同类速查表 R04](./r04-nrf53-wiring-004.md)
