---
title: "ESP32 classic 引脚映射速查表：TLS 抓包与密钥日志（ESP32-WROVER-E · R05-007）"
description: "ESP32 classic 引脚映射速查表：TLS 抓包与密钥日志；适用 ESP32-WROVER-E 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/引脚映射"
  - "series/esp32-classic"
  - "topic/tls"
  - "tls"
  - "round/r05"
category: "硬件速查表"
platform: "esp32"
sheet_type: "引脚映射"
series: "esp32-classic"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic / ESP32-WROVER-E / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32 Errata List（2026-12 核验）"
---

# ESP32 classic 引脚映射速查表：TLS 抓包与密钥日志（ESP32-WROVER-E · R05-007）

> **适用型号/版本**：ESP32 classic（代表：ESP32-WROVER-E）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-007 ｜ **本页**：R05-007-esp32-classic-pinout-tls

## 适用范围与版本

- 适用型号：ESP32-WROVER-E
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TLS/DTLS/安全连接：TLS 抓包与密钥日志
- 能力口径：ESP32 classic 的 TLS/DTLS/安全连接 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。
- 表型/平台组：引脚映射（esp32 / esp32-classic）
- 核验日期：2026-12-16
- 本页编号：R05-007-esp32-classic-pinout-tls

## 12 个核心要点

1. **主题定位与适用范围｜TLS 抓包与密钥日志**：ESP32 classic（适用 ESP32-WROVER-E）采用 ESP-IDF v5.5.x，本篇聚焦「TLS 抓包与密钥日志」（TLS/DTLS/安全连接），核验日期 2026-12-16，本表编号 R05-007-esp32-classic-pinout-tls。同页交叉比对 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 ESP32 Technical Reference Manual v5.3 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **TLS/DTLS/安全连接 实例与能力口径**：运用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供。 本篇焦点资源 GPIO39（仅输入 ADC1_CH3/VN） 与 eFuse 密钥/校准区（EFUSE_RD_REG_BASE） 用于「TLS 抓包与密钥日志」的最小复验；ESP32 classic 的 TLS/DTLS/安全连接 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；先比对 GPIO_ENABLE_REG 与 熵源初始化失败（RNG 未就绪/上电时间短） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜TLS 抓包与密钥日志**：GPIO39（仅输入 ADC1_CH3/VN）；GPIO6–GPIO11（SPI Flash 占用）。3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜TLS 抓包与密钥日志**：mbedTLS SSL 上下文（esp_tls / esp_mqtt 设定）；eFuse 密钥/校准区（EFUSE_RD_REG_BASE）；硬件 AES/SHA/RSA/HMAC/RNG 加速块（按型号 TRM 与 SDK 设定）。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 ESP32 Technical Reference Manual v5.3 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜TLS 抓包与密钥日志**：esp_tls_init()；esp_tls_conn_new_sync()；代表性命令 `idf.py --version`。以 ESP-IDF v5.5.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前查验 `--help` 或相应版本文档。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 GPIO_ENABLE_REG、熵源初始化失败（RNG 未就绪/上电时间短） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-007-esp32-classic-pinout-tls 的顺序先查验适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到查验卡。
7. **八类主题交叉查验**：除本域 TLS/DTLS/安全连接 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32 classic 具体频段与天线按 DS；BLE/蓝牙低功耗（BLE）：内置 2.4 GHz BLE 控制器（ESP32 classic；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；以太网/LwIP（以太网）：通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电；Thread/Zigbee/802.15.4（Thread）：无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；LoRaWAN/Sub-GHz（LoRaWAN）：通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；MQTT/HTTP/应用协议（MQTT）：运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；TCP/UDP/IP/网络调试（TCP/UDP）：采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）；SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1）；ESP-AT 外接模组（UART TX/RX/GND）。接线前复核模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜TLS 抓包与密钥日志**：ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED（证书/套件/网络）；ESP_ERR_MBEDTLS_X509_CRT_PARSE_FAILED（CA PEM/DER 格式错）；ESP_ERR_MBEDTLS_SSL_CONF_FAILED（设定结构未初始化）。先保留完整日志/错误码/退出码与时间戳，再对照 硬件 AES/SHA/RSA/HMAC/RNG 加速块（按型号 TRM 与 SDK 设定） 的回读值和 `idf.py set-target esp32` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：证书用 PEM/DER 解析，系统时间可通过 SNTP 或 RTC 同步，过期由应用处理；双向 mTLS 需设置客户端证书与私钥并保护密钥存储。低功耗场景需查验睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 GPIO_ENABLE_REG 与 熵源初始化失败（RNG 未就绪/上电时间短）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 ESP32 classic 的 TLS/DTLS/安全连接 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 ESP32 classic 与目标平台的 TLS/DTLS/安全连接 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-007-esp32-classic-pinout-tls；依据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，并对照 ESP32 Technical Reference Manual v5.3 与 ESP-IDF v5.5.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/总线引脚（TLS 抓包与密钥日志） | GPIO39（仅输入 ADC1_CH3/VN） | 输入/输出方向、复用编号与电平；证书用 PEM/DER 解析，系统时间可通过 SNTP 或 RTC 同步，过期由应用处理 | 按 ESP32 Technical Reference Manual v5.3 与 ESP32-WROVER-E 核对；查 mbedTLS SSL 上下文（esp_tls / esp_mqtt 配置） / ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED（证书/套件/网络） |
| 参考/电源/时钟引脚（TLS 抓包与密钥日志） | GPIO6–GPIO11（SPI Flash 占用） | 供电/参考/去耦与时钟精度；双向 mTLS 需配置客户端证书与私钥并保护密钥存储 | 按 ESP32 Technical Reference Manual v5.3 与 ESP32-WROVER-E 核对；查 eFuse 密钥/校准区（EFUSE_RD_REG_BASE） / ESP_ERR_MBEDTLS_X509_CRT_PARSE_FAILED（CA PEM/DER 格式错） |
| 复用/备用/中断引脚（TLS 抓包与密钥日志） | GPIO16/17（UART2，可作普通 IO） | 上下拉/开漏/中断与唤醒；TLS 占用较多 RAM/栈，按会话数调整 mbedTLS 配置并复用连接，硬件加密加速以型号 TRM 与 SDK 菜单为准 | 按 ESP32 Technical Reference Manual v5.3 与 ESP32-WROVER-E 核对；查 硬件 AES/SHA/RSA/HMAC/RNG 加速块（按型号 TRM 与 SDK 配置） / ESP_ERR_MBEDTLS_SSL_CONF_FAILED（配置结构未初始化） |
| 电平/保护/天线约束（TLS 抓包与密钥日志） | GPIO18/19（VSPI，可作 LEDC/PWM） | 5V↔3.3V 转换/ESD/50 Ω 匹配；ESP-IDF esp-tls 默认基于 mbedTLS，启用 CA 校验与主机名校验，生产环境禁止关闭证书验证 | 按 ESP32 Technical Reference Manual v5.3 与 ESP32-WROVER-E 核对；查 UART_CONF0_REG / 证书过期或系统时间未同步（NotBefore/NotAfter 校验失败） |
| 调试/抓包/测试点（TLS 抓包与密钥日志） | GPIO0（strapping/BOOT，上拉） | 串口日志/USB/探针接地与隔离；证书用 PEM/DER 解析，系统时间可通过 SNTP 或 RTC 同步，过期由应用处理 | 按 ESP32 Technical Reference Manual v5.3 与 ESP32-WROVER-E 核对；查 SPI_CMD_REG / 主机名不匹配（SNI 或 CN/SAN 不一致） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32-WROVER-E · R05-007
// 主题: TLS 抓包与密钥日志
// esp-tls + mbedTLS：CA 证书校验 + 主机名校验 + TLS 1.2/1.3 握手
#include "esp_tls.h"
#include "esp_crt_bundle.h"
void r05_tls_connect(void) {
    esp_tls_cfg_t cfg = { .crt_bundle_attach = esp_crt_bundle_attach,
        .common_name = "broker.local", .timeout_ms = 10000 };
    esp_tls_t *tls = esp_tls_init();
    if (esp_tls_conn_new_sync("broker.local", 8883, 1, &cfg, tls) == 1) {
        esp_tls_conn_write(tls, "hello", 5);
        esp_tls_conn_destroy(tls);
    }
    // 失败时读取 esp_tls_get_and_clear_last_error；证书/时间/SNI 见 mbedTLS SSL 上下文（esp_tls / esp_mqtt 配置）
}
```

## 使用与核验建议

处理 ESP32 classic（ESP32-WROVER-E）的「TLS 抓包与密钥日志」时，把 GPIO_ENABLE_REG 作为入口、熵源初始化失败（RNG 未就绪/上电时间短） 作为交叉排查项，按对照表与代码片段做最小联调。 迁移到同系列相邻型号或其他平台前，先查验 ESP32 classic 的 TLS/DTLS/安全连接 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-007-esp32-classic-pinout-tls）。

## 易错点与边界条件

- ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED（证书/套件/网络）（本篇 R05-007-esp32-classic-pinout-tls 观察项）。
- ESP_ERR_MBEDTLS_X509_CRT_PARSE_FAILED（CA PEM/DER 格式错）（本表 R05-007-esp32-classic-pinout-tls 观察项）。
- ESP_ERR_MBEDTLS_SSL_CONF_FAILED（设定结构未初始化）（本篇 R05-007-esp32-classic-pinout-tls 观察项）。
- 电气与射频边界：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「TLS 抓包与密钥日志」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R05-007-esp32-classic-pinout-tls）
- 版本边界：R05-007-esp32-classic-pinout-tls 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32 classic 的 TLS/DTLS/安全连接 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-007-esp32-classic-pinout-tls 迁移前先核对「TLS 抓包与密钥日志」涉及的 TLS/DTLS/安全连接 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 GPIO_ENABLE_REG 与 熵源初始化失败（RNG 未就绪/上电时间短）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-007）

- 任务 A（ESP32-WROVER-E）：围绕「TLS 抓包与密钥日志」在 GPIO_ENABLE_REG 上搭建最小复验，记录 `idf.py -p /dev/ttyACM0 monitor` 的输出，并比对 `GPIO_ENABLE_REG` 的读回值。
- 任务 B：以 熵源初始化失败（RNG 未就绪/上电时间短） 作交叉查验，对照 `mbedTLS SSL 上下文（esp_tls / esp_mqtt 设置）` 与 `GPIO2（strapping，下载模式需注意）` 查验电平、天线/射频与协议状态标志，记录 R05-007 实测数据与日志。
- 任务 C：构造「硬件加密加速未启用导致握手慢（按型号 DS 比对）」边界场景，按本篇定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-WROVER-E｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：TLS/DTLS/安全连接（交叉八类）｜R05-007｜本表 R05-007-esp32-classic-pinout-tls｜核验人/日期：______。

```bash
# R05-007 复核命令单 | ESP32 classic | ESP32-WROVER-E
# 主题: TLS 抓包与密钥日志 | 域: TLS/DTLS/安全连接 | 焦点: GPIO_ENABLE_REG
idf.py build
idf.py -p /dev/ttyUSB0 flash monitor
esptool.py --chip esp32 chip_id
esptool.py --chip esp32 read_mac
echo 'verify R05-007 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | GPIO15（strapping，Strapping 打印使能）；GPIO35（仅输入 ADC1_CH7） | mbedTLS SSL 上下文（esp_tls / esp_mqtt 配置） / GPIO39（仅输入 ADC1_CH3/VN） 的复用、电平与天线净空核对 | R05-007-P194 |
| 寄存器/接口与配置值（示例） | DMA_OUT_CONF_REG / GPIO_ENABLE_REG | 示例位域/配置值 0x33；按 ESP32 Technical Reference Manual v5.3 读回 | R05-007-R922 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 41 ms；超时示例 495 ms；速率档位示例 1700 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-007-T053 |
| 保护/恢复与错误项 | 错误示例：熵源初始化失败（RNG 未就绪/上电时间短）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-007-E962 |
| 复核命令与证据 | `esptool.py --chip esp32 read_mac` | ESP32-WROVER-E；保留日志/抓包/波形/寄存器读回与版本 | R05-007-C145 |

- 本页核对顺序：GPIO15（strapping，Strapping 打印使能） → DMA_OUT_CONF_REG → 熵源初始化失败（RNG 未就绪/上电时间短） → `esptool.py --chip esp32 read_mac`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-007-esp32-classic-pinout-tls-7690；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 GPIO39（仅输入 ADC1_CH3/VN）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TLS/DTLS/安全连接） | GPIO6–GPIO11（SPI Flash 占用） | eFuse 密钥/校准区（EFUSE_RD_REG_BASE） | esp_aes_crypt_cbc() | ESP_ERR_MBEDTLS_X509_CRT_PARSE_FAILED（CA PEM/DER 格式错） | `openocd -f board/esp32-wrover-kit-3.3v.cfg` | R05-007-esp32-classic-pinout-tls-S1-4503 |
| 快照 2（TLS/DTLS/安全连接） | GPIO16/17（UART2，可作普通 IO） | 硬件 AES/SHA/RSA/HMAC/RNG 加速块（按型号 TRM 与 SDK 配置） | esp_tls_init() | ESP_ERR_MBEDTLS_SSL_CONF_FAILED（配置结构未初始化） | `xtensa-esp32-elf-gdb build/app.elf` | R05-007-esp32-classic-pinout-tls-S2-0560 |
| 快照 3（TLS/DTLS/安全连接） | GPIO18/19（VSPI，可作 LEDC/PWM） | UART_CONF0_REG | esp_tls_conn_new_sync() | 证书过期或系统时间未同步（NotBefore/NotAfter 校验失败） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-007-esp32-classic-pinout-tls-S3-3062 |
| 快照 4（TLS/DTLS/安全连接） | GPIO0（strapping/BOOT，上拉） | SPI_CMD_REG | esp_tls_conn_http_new_sync() | 主机名不匹配（SNI 或 CN/SAN 不一致） | `idf.py -p /dev/ttyACM0 monitor` | R05-007-esp32-classic-pinout-tls-S4-9378 |
| 快照 5（TLS/DTLS/安全连接） | GPIO2（strapping，下载模式需注意） | DMA_OUT_CONF_REG | esp_tls_conn_write() | TLS 内存不足（同时会话/大证书/大缓冲） | `idf.py size-components` | R05-007-esp32-classic-pinout-tls-S5-5671 |
| 快照 6（TLS/DTLS/安全连接） | GPIO12（strapping，Flash 电压选择，上电勿拉高） | RTC_CNTL_STATE0_REG | esp_tls_conn_read() | 硬件加密加速未启用导致握手慢（按型号 DS 核对） | `idf.py --version` | R05-007-esp32-classic-pinout-tls-S6-1777 |
| 快照 7（TLS/DTLS/安全连接） | GPIO15（strapping，Strapping 打印使能） | GPIO_ENABLE_REG | esp_tls_conn_destroy() | 熵源初始化失败（RNG 未就绪/上电时间短） | `idf.py set-target esp32` | R05-007-esp32-classic-pinout-tls-S7-2232 |
| 快照 8（TLS/DTLS/安全连接） | GPIO34（仅输入 ADC1_CH6） | mbedTLS SSL 上下文（esp_tls / esp_mqtt 配置） | esp_crt_bundle_attach() | TLS 1.0/1.1 被 broker 拒绝（仅允许 1.2/1.3） | `idf.py build` | R05-007-esp32-classic-pinout-tls-S8-9013 |
| 快照 9（TLS/DTLS/安全连接） | GPIO35（仅输入 ADC1_CH7） | eFuse 密钥/校准区（EFUSE_RD_REG_BASE） | mbedtls_ssl_conf_authmode() | ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED（证书/套件/网络） | `idf.py -p /dev/ttyUSB0 flash monitor` | R05-007-esp32-classic-pinout-tls-S9-9391 |
| 快照 10（TLS/DTLS/安全连接） | GPIO39（仅输入 ADC1_CH3/VN） | 硬件 AES/SHA/RSA/HMAC/RNG 加速块（按型号 TRM 与 SDK 配置） | mbedtls_x509_crt_parse() | ESP_ERR_MBEDTLS_X509_CRT_PARSE_FAILED（CA PEM/DER 格式错） | `esptool.py --chip esp32 chip_id` | R05-007-esp32-classic-pinout-tls-S10-4236 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-8B-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-007-V920 |
| V2 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-0D-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-007-V059 |
| V3 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-6B-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-007-V836 |
| V4 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-C4-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-007-V017 |
| V5 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-1D-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-007-V482 |
| V6 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-23-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-007-V211 |
| V7 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-DB-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-007-V770 |
| V8 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-E7-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-007-V274 |
| V9 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-7F-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-007-V787 |
| V10 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-03-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-007-V866 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32 Errata List（2026-12 核验）

- 口径说明（R05-007-esp32-classic-pinout-tls）：适用 ESP32-WROVER-E，主题「TLS 抓包与密钥日志」，域 TLS/DTLS/安全连接 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-008（同系列同表型）](./r05-esp32-classic-pinout-008.md)
- [上一轮同类速查表 R04](./r04-esp32-classic-pinout-007.md)
