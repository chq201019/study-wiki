---
title: "ESP32-S3 移植/验证速查表：从 STM32F4 迁到 ESP32-S3——PSA Crypto/硬件加密加速（按型号）（STM32F4 → ESP32-S3 · R05-003）"
description: "ESP32-S3 移植/验证速查表：PSA Crypto/硬件加密加速（按型号）；适用 ESP32-S3-Zero 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-s3"
  - "topic/tls"
  - "tls"
  - "round/r05"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-s3"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 / ESP32-S3-Zero / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
---

# ESP32-S3 移植/验证速查表：从 STM32F4 迁到 ESP32-S3——PSA Crypto/硬件加密加速（按型号）（STM32F4 → ESP32-S3 · R05-003）

> **适用型号/版本**：ESP32-S3（代表：ESP32-S3-Zero）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-003 ｜ **本页**：R05-003-esp32-s3-porting-tls

## 适用范围与版本

- 适用型号：ESP32-S3-Zero
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Xtensa LX7 双核 240 MHz + AI 向量指令
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TLS/DTLS/安全连接：PSA Crypto/硬件加密加速（按型号）
- 源平台口径：STM32F4 的 TLS/DTLS/安全连接 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。
- 目标平台口径：ESP32-S3 的 TLS/DTLS/安全连接 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。
- 表型/平台组：移植/验证（esp32 / esp32-s3）
- 核验日期：2026-12-16
- 本页编号：R05-003-esp32-s3-porting-tls

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F4 平台迁到 ESP32-S3 平台**：本篇比较 STM32F4 与 ESP32-S3 在「PSA Crypto/硬件加密加速（按型号）」（TLS/DTLS/安全连接）上的实现差异，核验日期 2026-12-16，本篇编号 R05-003-esp32-s3-porting-tls；源 SDK 基线 STM32CubeF4 v1.28.x，目标 SDK 基线 ESP-IDF v5.5.x，源文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual，目标文档 ESP32-S3 Technical Reference Manual v1.7。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：STM32F4：在 LwIP 上采用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeF4 v1.28.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设定证书与握手。（STM32F4 的 TLS/DTLS/安全连接 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。）；ESP32-S3：采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设定），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设定启用；证书与时间源由应用提供。（ESP32-S3 的 TLS/DTLS/安全连接 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 ETH_DMASR（收发状态） 与 esp_tls_conn_read() 分别来自源/目标，逐项校验后再动手改写。
3. **引脚/天线/电平/供电对照**：STM32F4：HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装）；NRST/BOOT0（复位与启动模式，外设不得强拉）。ESP32-S3：GPIO26–GPIO32（SPI Flash/PSRAM 占用）；GPIO33–GPIO37（Octal PSRAM 模组占用）。STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；建立逐引脚映射表，复核 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：STM32F4：RTC_CR/RTC_TR（时间戳/HTTPS 证书校验时间）；GPIO 输出/模式设置寄存器（PHY 复位/中断，按系列 RM）。ESP32-S3：RTC_CNTL_STATE0_REG；GPIO_ENABLE_REG。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：STM32F4：mbedtls_ssl_set_bio()；mbedtls_ssl_handshake()；命令 `echo verify`。ESP32-S3：esp_crt_bundle_attach()；mbedtls_ssl_conf_authmode()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档查验。
6. **协议栈/安全/缓冲与迁移对照表运用方法**：STM32F4：按 RTOS/主机资源评估 TLS 并发；ESP32-S3：证书用 PEM/DER 解析，系统时间可通过 SNTP 或 RTC 同步，过期由应用处理。对照表 5 行给出引脚/控制器/API/错误/复验维度，比对卡与示例向量带 R05-003-esp32-s3-porting-tls 定位码；先按 先比对 ETH_DMASR（收发状态） 与 esp_tls_conn_read() 建立差异清单，再按行复验，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉查验**：除本域 TLS/DTLS/安全连接 外，迁移还要查验 Wi-Fi/802.11（Wi-Fi）：STM32F4 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF4 v1.28.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；ESP32-S3 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-S3 具体频段与天线按 DS；BLE/蓝牙低功耗（BLE）：STM32F4 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；ESP32-S3 内置 2.4 GHz BLE 控制器（ESP32-S3；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；以太网/LwIP（以太网）：STM32F4 内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeF4 v1.28.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；ESP32-S3 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电；Thread/Zigbee/802.15.4（Thread）：STM32F4 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；ESP32-S3 无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；LoRaWAN/Sub-GHz（LoRaWAN）：STM32F4 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；ESP32-S3 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；MQTT/HTTP/应用协议（MQTT）：STM32F4 在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeF4 v1.28.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载；ESP32-S3 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；TCP/UDP/IP/网络调试（TCP/UDP）：STM32F4 在 LwIP netif 上采用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeF4 v1.28.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令；ESP32-S3 采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：STM32F4：USB-TTL 调试串口（USART1 PA9/PA10）；内置 ETH RMII 接口（REF_CLK/MDIO/MDC/TXD/RXD，按 AF 表）。ESP32-S3：I2C OLED 状态屏（SDA/SCL，3.3V）；ESP32-S3 模组板载天线/IPEX 座（2.4 GHz 50 Ω）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：STM32F4：mbedtls_ssl_handshake 返回 -0x2700（证书校验失败/CA 链或时间）；mbedtls_x509_crt_parse 返回 -0x2180（PEM/DER 格式错）；证书过期或 RTC 时间未同步（NotBefore/NotAfter）。ESP32-S3：ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED（证书/套件/网络）；ESP_ERR_MBEDTLS_X509_CRT_PARSE_FAILED（CA PEM/DER 格式错）；ESP_ERR_MBEDTLS_SSL_CONF_FAILED（设定结构未初始化）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：STM32F4：STM32 上 mbedTLS 需提供 CA 证书链、主机名与时间源（RTC 或 SNTP），设定各缓冲后调用 handshake，失败时用 mbedtls_strerror 看具体错误并先查证书/时间/主机名；ESP32-S3：双向 mTLS 需设定客户端证书与私钥并保护密钥存储。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与目标 SDK 版本查验勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 ESP32-S3 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 STM32F4 与 ESP32-S3 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本篇编号 R05-003-esp32-s3-porting-tls；源侧 STM32F4 根据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，目标侧 ESP32-S3 根据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | ESP32-S3 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | STM32F4：HSE 晶振/外部时钟（PH0/PH1 或 OSC_IN/OSC_OUT，按封装） | ESP32-S3：GPIO26–GPIO32（SPI Flash/PSRAM 占用） | 按「PSA Crypto/硬件加密加速（按型号）」逐项改写并回归；先查 STM32F4 与 ESP32-S3 的协议能力口径，再执行验证步骤（R05-003） |
| 控制器实例/寄存器/接口 | STM32F4：RTC_CR/RTC_TR（时间戳/HTTPS 证书校验时间） | ESP32-S3：RTC_CNTL_STATE0_REG | 按「PSA Crypto/硬件加密加速（按型号）」逐项改写并回归；先查 STM32F4 与 ESP32-S3 的协议能力口径，再执行验证步骤（R05-003） |
| API/命令/工具链 | STM32F4：mbedtls_ssl_set_bio() | ESP32-S3：esp_crt_bundle_attach() | 按「PSA Crypto/硬件加密加速（按型号）」逐项改写并回归；先查 STM32F4 与 ESP32-S3 的协议能力口径，再执行验证步骤（R05-003） |
| 错误码/重试/日志 | STM32F4：mbedtls_ssl_handshake 返回 -0x2700（证书校验失败/CA 链或时间） | ESP32-S3：ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED（证书/套件/网络） | 按「PSA Crypto/硬件加密加速（按型号）」逐项改写并回归；先查 STM32F4 与 ESP32-S3 的协议能力口径，再执行验证步骤（R05-003） |
| 固件/安全/验证与回归 | STM32F4：cmake --build build --target firmware | ESP32-S3：idf.py -p /dev/ttyACM0 flash monitor | 按「PSA Crypto/硬件加密加速（按型号）」逐项改写并回归；先查 STM32F4 与 ESP32-S3 的协议能力口径，再执行验证步骤（R05-003） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube HAL · STM32F4 · STM32F4 · R05-003
 * 主题: PSA Crypto/硬件加密加速（按型号） | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x */
#include "stm32f4xx_hal.h"
#include "mbedtls/ssl.h"
#include "mbedtls/x509_crt.h"
void r05_tls_lwip(void) {
    /* mbedTLS 客户端：mbedtls_ssl_init/config_defaults -> x509_crt_parse(CA)
     * -> ssl_setup/set_hostname/set_bio -> ssl_handshake -> ssl_write/ssl_read
     * 握手失败用 mbedtls_strerror 定位；证书/时间/SNI 与缓冲见 ETH_MACCR/ETH_DMABMR（ETH 系列） */
    (void)0;
}
```

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3-Zero · R05-003
// 主题: PSA Crypto/硬件加密加速（按型号）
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

联调 ESP32-S3（ESP32-S3-Zero）的「PSA Crypto/硬件加密加速（按型号）」前，先读清 GPIO_ENABLE_REG 与 esp_tls_conn_read() 的复用/时钟/供电约束，再执行代码片段与复验清单。 本页给出从 STM32F4 平台迁到 ESP32-S3 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-003-esp32-s3-porting-tls）。

## 易错点与边界条件

- ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED（证书/套件/网络）（本表 R05-003-esp32-s3-porting-tls 观察项）。
- ESP_ERR_MBEDTLS_X509_CRT_PARSE_FAILED（CA PEM/DER 格式错）（本篇 R05-003-esp32-s3-porting-tls 观察项）。
- ESP_ERR_MBEDTLS_SSL_CONF_FAILED（设定结构未初始化）（本篇 R05-003-esp32-s3-porting-tls 观察项）。
- 设定边界：GPIO_ENABLE_REG 与 esp_tls_conn_read() 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设定，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位。（本表 R05-003-esp32-s3-porting-tls）
- 版本边界：R05-003-esp32-s3-porting-tls 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F4 平台迁到 ESP32-S3 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 STM32F4 与 ESP32-S3 的 TLS/DTLS/安全连接 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 GPIO_ENABLE_REG 的目标接口与 stm32-f4→esp32-s3 差异（R05-003-esp32-s3-porting-tls）。
- 步骤 2（控制器/寄存器/接口）：把源侧 RTC_CR/RTC_TR（时间戳/HTTPS 证书校验时间） 改写为目标侧 RTC_CNTL_STATE0_REG，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-003-esp32-s3-porting-tls）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 mbedtls_ssl_set_bio() 改写为目标侧 esp_crt_bundle_attach()，重写连接/收发/重试/TLS 证书与 ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED（证书/套件/网络） 的错误恢复（R05-003-esp32-s3-porting-tls）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py -p /dev/ttyACM0 flash monitor` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-003-esp32-s3-porting-tls）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 ESP32-S3 版本、实测数据与遗留差异（R05-003-esp32-s3-porting-tls）。

## R05 无线/网络实作任务单（R05-003）

- 任务 A（ESP32-S3-Zero）：围绕「PSA Crypto/硬件加密加速（按型号）」在 GPIO_ENABLE_REG 上搭建最小复验，记录 `idf.py --version` 的输出，并复核 `DMA_OUT_CONF_REG` 的读回值。
- 任务 B：以 esp_tls_conn_read() 作交叉核对，对照 `RTC_CNTL_STATE0_REG` 与 `GPIO10–GPIO14（SPI2 常用）` 核对电平、天线/射频与协议状态标志，记录 R05-003 实测数据与日志。
- 任务 C：构造「硬件加密加速未启用导致握手慢（按型号 DS 复核）」边界场景，按本表定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-S3-Zero｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：TLS/DTLS/安全连接（交叉八类）｜R05-003｜本篇 R05-003-esp32-s3-porting-tls｜核验人/日期：______。

```bash
# R05-003 复核命令单 | ESP32-S3 | ESP32-S3-Zero
# 主题: PSA Crypto/硬件加密加速（按型号） | 域: TLS/DTLS/安全连接 | 焦点: GPIO_ENABLE_REG
esptool.py --chip esp32s3 chip_id
esptool.py --chip esp32s3 read_mac
openocd -f board/esp32s3-builtin.cfg
xtensa-esp32s3-elf-gdb build/app.elf
echo 'verify R05-003 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | GPIO3（strapping，JTAG 选择）；GPIO19/GPIO20（USB D-/D+） | RTC_CNTL_STATE0_REG / GPIO26–GPIO32（SPI Flash/PSRAM 占用） 的复用、电平与天线净空核对 | R05-003-P755 |
| 寄存器/接口与配置值（示例） | UART_CONF0_REG / DMA_OUT_CONF_REG | 示例位域/配置值 0x5C；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R05-003-R940 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 91 ms；超时示例 1515 ms；速率档位示例 1000 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-003-T615 |
| 保护/恢复与错误项 | 错误示例：熵源初始化失败（RNG 未就绪/上电时间短）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-003-E594 |
| 复核命令与证据 | `openocd -f board/esp32s3-builtin.cfg` | ESP32-S3-Zero；保留日志/抓包/波形/寄存器读回与版本 | R05-003-C001 |

- 本页核对顺序：GPIO3（strapping，JTAG 选择） → UART_CONF0_REG → 熵源初始化失败（RNG 未就绪/上电时间短） → `openocd -f board/esp32s3-builtin.cfg`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-003-esp32-s3-porting-tls-1592；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 GPIO26–GPIO32（SPI Flash/PSRAM 占用）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TLS/DTLS/安全连接） | GPIO33–GPIO37（Octal PSRAM 模组占用） | GPIO_ENABLE_REG | esp_tls_conn_destroy() | ESP_ERR_MBEDTLS_X509_CRT_PARSE_FAILED（CA PEM/DER 格式错） | `openocd -f board/esp32s3-builtin.cfg` | R05-003-esp32-s3-porting-tls-S1-4197 |
| 快照 2（TLS/DTLS/安全连接） | GPIO1/GPIO2（ADC1/普通 IO） | mbedTLS SSL 上下文（esp_tls / esp_mqtt 配置） | esp_crt_bundle_attach() | ESP_ERR_MBEDTLS_SSL_CONF_FAILED（配置结构未初始化） | `xtensa-esp32s3-elf-gdb build/app.elf` | R05-003-esp32-s3-porting-tls-S2-7767 |
| 快照 3（TLS/DTLS/安全连接） | GPIO4/GPIO5/GPIO6/GPIO7（通用 GPIO，避让 strapping） | eFuse 密钥/校准区（EFUSE_RD_REG_BASE） | mbedtls_ssl_conf_authmode() | 证书过期或系统时间未同步（NotBefore/NotAfter 校验失败） | `idf.py flash` | R05-003-esp32-s3-porting-tls-S3-9883 |
| 快照 4（TLS/DTLS/安全连接） | GPIO8/GPIO9（I2C 常用 SDA/SCL） | 硬件 AES/SHA/RSA/HMAC/RNG 加速块（按型号 TRM 与 SDK 配置） | mbedtls_x509_crt_parse() | 主机名不匹配（SNI 或 CN/SAN 不一致） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-003-esp32-s3-porting-tls-S4-7627 |
| 快照 5（TLS/DTLS/安全连接） | GPIO10–GPIO14（SPI2 常用） | UART_CONF0_REG | esp_random() | TLS 内存不足（同时会话/大证书/大缓冲） | `idf.py -p /dev/ttyACM0 monitor` | R05-003-esp32-s3-porting-tls-S5-6878 |
| 快照 6（TLS/DTLS/安全连接） | GPIO0（strapping/BOOT） | SPI_CMD_REG | esp_sha() | 硬件加密加速未启用导致握手慢（按型号 DS 核对） | `idf.py size-components` | R05-003-esp32-s3-porting-tls-S6-9758 |
| 快照 7（TLS/DTLS/安全连接） | GPIO3（strapping，JTAG 选择） | DMA_OUT_CONF_REG | esp_aes_crypt_cbc() | 熵源初始化失败（RNG 未就绪/上电时间短） | `idf.py --version` | R05-003-esp32-s3-porting-tls-S7-7314 |
| 快照 8（TLS/DTLS/安全连接） | GPIO45/GPIO46（strapping，供电/启动） | RTC_CNTL_STATE0_REG | esp_tls_init() | TLS 1.0/1.1 被 broker 拒绝（仅允许 1.2/1.3） | `idf.py set-target esp32s3` | R05-003-esp32-s3-porting-tls-S8-3563 |
| 快照 9（TLS/DTLS/安全连接） | GPIO19/GPIO20（USB D-/D+） | GPIO_ENABLE_REG | esp_tls_conn_new_sync() | ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED（证书/套件/网络） | `idf.py build` | R05-003-esp32-s3-porting-tls-S9-0658 |
| 快照 10（TLS/DTLS/安全连接） | GPIO26–GPIO32（SPI Flash/PSRAM 占用） | mbedTLS SSL 上下文（esp_tls / esp_mqtt 配置） | esp_tls_conn_http_new_sync() | ESP_ERR_MBEDTLS_X509_CRT_PARSE_FAILED（CA PEM/DER 格式错） | `idf.py -p /dev/ttyACM0 flash monitor` | R05-003-esp32-s3-porting-tls-S10-3506 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-4D-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V378 |
| V2 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-BF-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V126 |
| V3 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-B4-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V709 |
| V4 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-F5-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V869 |
| V5 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-DD-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V464 |
| V6 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-2D-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V588 |
| V7 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-BF-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V116 |
| V8 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-0E-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V928 |
| V9 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-E5-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V638 |
| V10 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-F2-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-003-V982 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions

- 口径说明（R05-003-esp32-s3-porting-tls）：适用 ESP32-S3-Zero，主题「PSA Crypto/硬件加密加速（按型号）」，域 TLS/DTLS/安全连接 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-004（同系列同表型）](./r05-esp32-s3-porting-004.md)
- [上一轮同类速查表 R04](./r04-esp32-s3-porting-003.md)
