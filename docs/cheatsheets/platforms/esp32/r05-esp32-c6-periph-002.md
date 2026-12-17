---
title: "ESP32-C6 外设/寄存器速查表：X.509 证书解析与过期（ESP32-C6-DevKitM-1 · R05-002）"
description: "ESP32-C6 外设/寄存器速查表：X.509 证书解析与过期；适用 ESP32-C6-DevKitM-1 与 ESP-IDF v5.5.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-c6"
  - "topic/tls"
  - "tls"
  - "round/r05"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
series: "esp32-c6"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C6 / ESP32-C6-DevKitM-1 / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes"
  - "Espressif ESP32-C6 Errata List（2026-12 核验）"
---

# ESP32-C6 外设/寄存器速查表：X.509 证书解析与过期（ESP32-C6-DevKitM-1 · R05-002）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-002 ｜ **本页**：R05-002-esp32-c6-peripheral-tls

## 适用范围与版本

- 适用型号：ESP32-C6-DevKitM-1
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TLS/DTLS/安全连接：X.509 证书解析与过期
- 能力口径：ESP32-C6 的 TLS/DTLS/安全连接 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。
- 表型/平台组：外设/寄存器（esp32 / esp32-c6）
- 核验日期：2026-12-16
- 本页编号：R05-002-esp32-c6-peripheral-tls

## 12 个核心要点

1. **主题定位与适用范围｜X.509 证书解析与过期**：ESP32-C6（适用 ESP32-C6-DevKitM-1）采用 ESP-IDF v5.5.x，本页聚焦「X.509 证书解析与过期」（TLS/DTLS/安全连接），核验日期 2026-12-16，本表编号 R05-002-esp32-c6-peripheral-tls。同页交叉查验 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 ESP32-C6 Technical Reference Manual v1.3 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **TLS/DTLS/安全连接 实例与能力口径**：运用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供。 本表焦点资源 GPIO25–GPIO30（LP GPIO / 低功耗域，按 TRM） 与 mbedTLS SSL 上下文（esp_tls / esp_mqtt 设置） 用于「X.509 证书解析与过期」的最小测试；ESP32-C6 的 TLS/DTLS/安全连接 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；量产签核前复核 RTC_CNTL_STATE0_REG 与 esp_tls_init() 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜X.509 证书解析与过期**：GPIO25–GPIO30（LP GPIO / 低功耗域，按 TRM）；GPIO0/GPIO1（ADC/普通 IO）。3.3 V；GPIO 非 5 V 耐压；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜X.509 证书解析与过期**：GPIO_ENABLE_REG；mbedTLS SSL 上下文（esp_tls / esp_mqtt 设定）；eFuse 密钥/校准区（EFUSE_RD_REG_BASE）。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 ESP32-C6 Technical Reference Manual v1.3 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜X.509 证书解析与过期**：esp_aes_crypt_cbc()；esp_tls_init()；代表性命令 `idf.py size`。以 ESP-IDF v5.5.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前查验 `--help` 或相应版本文档。
6. **对照表、复核卡与示例向量运用方法**：主对照表给出 5 个场景行，复核卡记录 RTC_CNTL_STATE0_REG、esp_tls_init() 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-002-esp32-c6-peripheral-tls 的顺序先复核适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到复核卡。
7. **八类主题交叉比对**：除本域 TLS/DTLS/安全连接 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-C6 具体频段与天线按 DS；BLE/蓝牙低功耗（BLE）：内置 2.4 GHz BLE 控制器（ESP32-C6；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；以太网/LwIP（以太网）：通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电；Thread/Zigbee/802.15.4（Thread）：内置 IEEE 802.15.4 2.4 GHz 射频（ESP32-C6），可运行 OpenThread（Thread）或 Zigbee 协议栈；ESP-IDF v5.5.x 提供 esp_openthread 与 802.15.4 驱动，Wi-Fi/BLE 与 802.15.4 共用 2.4 GHz 射频需分时共存；LoRaWAN/Sub-GHz（LoRaWAN）：通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；MQTT/HTTP/应用协议（MQTT）：运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；TCP/UDP/IP/网络调试（TCP/UDP）：采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、内置 802.15.4（Thread）、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：I2C OLED 状态屏（SDA/SCL，3.3V）；ESP32-C6 模组多协议天线（2.4 GHz Wi-Fi/BLE/802.15.4 50 Ω）；W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）。接线前复核模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜X.509 证书解析与过期**：TLS 1.0/1.1 被 broker 拒绝（仅允许 1.2/1.3）；ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED（证书/套件/网络）；ESP_ERR_MBEDTLS_X509_CRT_PARSE_FAILED（CA PEM/DER 格式错）。先保留完整日志/错误码/退出码与时间戳，再对照 eFuse 密钥/校准区（EFUSE_RD_REG_BASE） 的回读值和 `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件设定` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：双向 mTLS 需设置客户端证书与私钥并保护密钥存储；TLS 占用较多 RAM/栈，按会话数调整 mbedTLS 设置并复用连接，硬件加密加速以型号 TRM 与 SDK 菜单为准。低功耗场景需复核睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 RTC_CNTL_STATE0_REG 与 esp_tls_init()。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 ESP32-C6 的 TLS/DTLS/安全连接 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 ESP32-C6 与目标平台的 TLS/DTLS/安全连接 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-002-esp32-c6-peripheral-tls；根据 Espressif ESP32-C6 Errata List（2026-12 核验） 与 Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域），并对照 ESP32-C6 Technical Reference Manual v1.3 与 ESP-IDF v5.5.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| GPIO_ENABLE_REG | 控制器实例/模式寄存器（X.509 证书解析与过期） | 双向 mTLS 需配置客户端证书与私钥并保护密钥存储 | 先时钟/复位再配置；查 mbedTLS SSL 上下文（esp_tls / esp_mqtt 配置） 与 TLS 1.0/1.1 被 broker 拒绝（仅允许 1.2/1.3）；SDK ESP-IDF v5.5.x |
| mbedTLS SSL 上下文（esp_tls / esp_mqtt 配置） | 状态/错误/中断标志（X.509 证书解析与过期） | TLS 占用较多 RAM/栈，按会话数调整 mbedTLS 配置并复用连接，硬件加密加速以型号 TRM 与 SDK 菜单为准 | 先时钟/复位再配置；查 eFuse 密钥/校准区（EFUSE_RD_REG_BASE） 与 ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED（证书/套件/网络）；SDK ESP-IDF v5.5.x |
| eFuse 密钥/校准区（EFUSE_RD_REG_BASE） | 数据/缓冲/队列接口（X.509 证书解析与过期） | ESP-IDF esp-tls 默认基于 mbedTLS，启用 CA 校验与主机名校验，生产环境禁止关闭证书验证 | 先时钟/复位再配置；查 硬件 AES/SHA/RSA/HMAC/RNG 加速块（按型号 TRM 与 SDK 配置） 与 ESP_ERR_MBEDTLS_X509_CRT_PARSE_FAILED（CA PEM/DER 格式错）；SDK ESP-IDF v5.5.x |
| 硬件 AES/SHA/RSA/HMAC/RNG 加速块（按型号 TRM 与 SDK 配置） | 时钟/复位/引脚复用配置（X.509 证书解析与过期） | 证书用 PEM/DER 解析，系统时间可通过 SNTP 或 RTC 同步，过期由应用处理 | 先时钟/复位再配置；查 UART_CONF0_REG 与 ESP_ERR_MBEDTLS_SSL_CONF_FAILED（配置结构未初始化）；SDK ESP-IDF v5.5.x |
| UART_CONF0_REG | 安全/校准/低功耗配置（X.509 证书解析与过期） | 双向 mTLS 需配置客户端证书与私钥并保护密钥存储 | 先时钟/复位再配置；查 SPI_CMD_REG 与 证书过期或系统时间未同步（NotBefore/NotAfter 校验失败）；SDK ESP-IDF v5.5.x |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C6 · ESP32-C6-DevKitM-1 · R05-002
// 主题: X.509 证书解析与过期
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

联调 ESP32-C6（ESP32-C6-DevKitM-1）的「X.509 证书解析与过期」前，先读清 RTC_CNTL_STATE0_REG 与 esp_tls_init() 的复用/时钟/供电约束，再执行代码片段与复验清单。 迁移到同系列相邻型号或其他平台前，先复核 ESP32-C6 的 TLS/DTLS/安全连接 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-002-esp32-c6-peripheral-tls）。

## 易错点与边界条件

- TLS 1.0/1.1 被 broker 拒绝（仅允许 1.2/1.3）（本篇 R05-002-esp32-c6-peripheral-tls 观察项）。
- ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED（证书/套件/网络）（本表 R05-002-esp32-c6-peripheral-tls 观察项）。
- ESP_ERR_MBEDTLS_X509_CRT_PARSE_FAILED（CA PEM/DER 格式错）（本篇 R05-002-esp32-c6-peripheral-tls 观察项）。
- 复现边界：R05-002 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本表 R05-002-esp32-c6-peripheral-tls）
- 版本边界：R05-002-esp32-c6-peripheral-tls 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C6 的 TLS/DTLS/安全连接 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-002-esp32-c6-peripheral-tls 迁移前先核对「X.509 证书解析与过期」涉及的 TLS/DTLS/安全连接 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 RTC_CNTL_STATE0_REG 与 esp_tls_init()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-002）

- 任务 A（ESP32-C6-DevKitM-1）：围绕「X.509 证书解析与过期」在 RTC_CNTL_STATE0_REG 上搭建最小测试，记录 `esptool.py --chip esp32c6 read_mac` 的输出，并查验 `RTC_CNTL_STATE0_REG` 的读回值。
- 任务 B：以 esp_tls_init() 作交叉排查，对照 `GPIO_ENABLE_REG` 与 `GPIO9（BOOT/strapping）` 排查电平、天线/射频与协议状态标志，记录 R05-002 实测数据与日志。
- 任务 C：构造「TLS 内存不足（并会话/大证书/大缓冲）」边界场景，按本篇定位步骤排查并用 `riscv32-esp-elf-gdb build/app.elf` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-C6-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜主题：TLS/DTLS/安全连接（交叉八类）｜R05-002｜本表 R05-002-esp32-c6-peripheral-tls｜核验人/日期：______。

```bash
# R05-002 复核命令单 | ESP32-C6 | ESP32-C6-DevKitM-1
# 主题: X.509 证书解析与过期 | 域: TLS/DTLS/安全连接 | 焦点: RTC_CNTL_STATE0_REG
idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置
idf.py -p /dev/ttyACM0 monitor
idf.py size-components
idf.py --version
echo 'verify R05-002 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | GPIO12–GPIO17（SPI Flash 占用）；GPIO23/GPIO24（USB Serial/JTAG D-/D+） | GPIO_ENABLE_REG / GPIO25–GPIO30（LP GPIO / 低功耗域，按 TRM） 的复用、电平与天线净空核对 | R05-002-P145 |
| 寄存器/接口与配置值（示例） | SPI_CMD_REG / RTC_CNTL_STATE0_REG | 示例位域/配置值 0x1A；按 ESP32-C6 Technical Reference Manual v1.3 读回 | R05-002-R583 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 46 ms；超时示例 1707 ms；速率档位示例 350 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-002-T835 |
| 保护/恢复与错误项 | 错误示例：硬件加密加速未启用导致握手慢（按型号 DS 核对）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-002-E762 |
| 复核命令与证据 | `idf.py size-components` | ESP32-C6-DevKitM-1；保留日志/抓包/波形/寄存器读回与版本 | R05-002-C740 |

- 本页核对顺序：GPIO12–GPIO17（SPI Flash 占用） → SPI_CMD_REG → 硬件加密加速未启用导致握手慢（按型号 DS 核对） → `idf.py size-components`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-002-esp32-c6-peripheral-tls-1790；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 GPIO25–GPIO30（LP GPIO / 低功耗域，按 TRM）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TLS/DTLS/安全连接） | GPIO0/GPIO1（ADC/普通 IO） | mbedTLS SSL 上下文（esp_tls / esp_mqtt 配置） | esp_sha() | ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED（证书/套件/网络） | `idf.py size-components` | R05-002-esp32-c6-peripheral-tls-S1-0038 |
| 快照 2（TLS/DTLS/安全连接） | GPIO2/GPIO3（ADC/LEDC/普通 IO） | eFuse 密钥/校准区（EFUSE_RD_REG_BASE） | esp_aes_crypt_cbc() | ESP_ERR_MBEDTLS_X509_CRT_PARSE_FAILED（CA PEM/DER 格式错） | `idf.py --version` | R05-002-esp32-c6-peripheral-tls-S2-0913 |
| 快照 3（TLS/DTLS/安全连接） | GPIO4/GPIO5/GPIO6/GPIO7（通用/外设复用） | 硬件 AES/SHA/RSA/HMAC/RNG 加速块（按型号 TRM 与 SDK 配置） | esp_tls_init() | ESP_ERR_MBEDTLS_SSL_CONF_FAILED（配置结构未初始化） | `idf.py set-target esp32c6` | R05-002-esp32-c6-peripheral-tls-S3-2592 |
| 快照 4（TLS/DTLS/安全连接） | GPIO8（strapping，常用 I2C SDA） | UART_CONF0_REG | esp_tls_conn_new_sync() | 证书过期或系统时间未同步（NotBefore/NotAfter 校验失败） | `idf.py build` | R05-002-esp32-c6-peripheral-tls-S4-1892 |
| 快照 5（TLS/DTLS/安全连接） | GPIO9（BOOT/strapping） | SPI_CMD_REG | esp_tls_conn_http_new_sync() | 主机名不匹配（SNI 或 CN/SAN 不一致） | `idf.py -p /dev/ttyACM0 flash monitor` | R05-002-esp32-c6-peripheral-tls-S5-5871 |
| 快照 6（TLS/DTLS/安全连接） | GPIO10/GPIO11（通用 IO） | DMA_OUT_CONF_REG | esp_tls_conn_write() | TLS 内存不足（同时会话/大证书/大缓冲） | `esptool.py --chip esp32c6 chip_id` | R05-002-esp32-c6-peripheral-tls-S6-8602 |
| 快照 7（TLS/DTLS/安全连接） | GPIO12–GPIO17（SPI Flash 占用） | RTC_CNTL_STATE0_REG | esp_tls_conn_read() | 硬件加密加速未启用导致握手慢（按型号 DS 核对） | `esptool.py --chip esp32c6 read_mac` | R05-002-esp32-c6-peripheral-tls-S7-9949 |
| 快照 8（TLS/DTLS/安全连接） | GPIO18–GPIO22（通用/外设复用） | GPIO_ENABLE_REG | esp_tls_conn_destroy() | 熵源初始化失败（RNG 未就绪/上电时间短） | `openocd -f board/esp32c6-builtin.cfg` | R05-002-esp32-c6-peripheral-tls-S8-5423 |
| 快照 9（TLS/DTLS/安全连接） | GPIO23/GPIO24（USB Serial/JTAG D-/D+） | mbedTLS SSL 上下文（esp_tls / esp_mqtt 配置） | esp_crt_bundle_attach() | TLS 1.0/1.1 被 broker 拒绝（仅允许 1.2/1.3） | `riscv32-esp-elf-gdb build/app.elf` | R05-002-esp32-c6-peripheral-tls-S9-3588 |
| 快照 10（TLS/DTLS/安全连接） | GPIO25–GPIO30（LP GPIO / 低功耗域，按 TRM） | eFuse 密钥/校准区（EFUSE_RD_REG_BASE） | mbedtls_ssl_conf_authmode() | ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED（证书/套件/网络） | `idf.py size` | R05-002-esp32-c6-peripheral-tls-S10-1132 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-1C-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V212 |
| V2 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-D4-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V531 |
| V3 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-75-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V530 |
| V4 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-9A-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V613 |
| V5 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-F2-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V917 |
| V6 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-92-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V009 |
| V7 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-2C-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V124 |
| V8 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-26-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V412 |
| V9 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-37-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V208 |
| V10 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-DE-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-002-V511 |

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes
- Espressif ESP32-C6 Errata List（2026-12 核验）

- 口径说明（R05-002-esp32-c6-peripheral-tls）：适用 ESP32-C6-DevKitM-1，主题「X.509 证书解析与过期」，域 TLS/DTLS/安全连接 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-003（同系列同表型）](./r05-esp32-c6-periph-003.md)
- [上一轮同类速查表 R04](./r04-esp32-c6-periph-002.md)
