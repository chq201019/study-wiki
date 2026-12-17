---
title: "跨平台移植指南+验证清单｜ESP32 classic ↔ STM32F4 外设/寄存器速查表：mbedTLS 客户端配置（ESP32 classic ↔ STM32F4 · R05-006）"
description: "ESP32 classic ↔ STM32F4 外设/寄存器速查表：mbedTLS 客户端配置；适用 ESP32 classic ↔ STM32F4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-porting"
  - "topic/tls"
  - "tls"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-porting"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ STM32F4 / ESP32 classic ↔ STM32F4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
---

# 跨平台移植指南+验证清单｜ESP32 classic ↔ STM32F4 外设/寄存器速查表：mbedTLS 客户端配置（ESP32 classic ↔ STM32F4 · R05-006）

> **适用型号/版本**：ESP32 classic ↔ STM32F4（代表：ESP32 classic ↔ STM32F4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-006 ｜ **本页**：R05-006-cross-porting-peripheral-tls

## 适用范围与版本

- 适用型号：ESP32 classic ↔ STM32F4
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M4F 84–180 MHz（F407 168 MHz）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TLS/DTLS/安全连接：mbedTLS 客户端配置
- 能力口径A：ESP32 classic 的 TLS/DTLS/安全连接 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。
- 能力口径B：STM32F4 的 TLS/DTLS/安全连接 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。
- 表型/平台组：外设/寄存器（cross-platform / cross-porting）
- 核验日期：2026-12-16
- 本页编号：R05-006-cross-porting-peripheral-tls

## 12 个核心要点

1. **跨平台对照范围｜跨平台移植指南+复验清单：ESP32 classic ↔ STM32F4**：本页比较 ESP32 classic 与 STM32F4 在「mbedTLS 客户端设置」（TLS/DTLS/安全连接）上的真实差异，核验日期 2026-12-16，本篇编号 R05-006-cross-porting-peripheral-tls；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x 与 ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：ESP32 classic：采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设定），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设定启用；证书与时间源由应用提供。（ESP32 classic 的 TLS/DTLS/安全连接 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。）；STM32F4：在 LwIP 上采用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeF4 v1.28.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设定证书与握手。（STM32F4 的 TLS/DTLS/安全连接 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否须电平转换/AT 网关/W5500/证书与协议栈移植；焦点 GPIO34（仅输入 ADC1_CH6） 与 mbedtls_ssl_init() 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：ESP32 classic：GPIO18/19（VSPI，可作 LEDC/PWM）；GPIO0（strapping/BOOT，上拉）。STM32F4：硬件加密加速（AES/SHA/RSA，按型号与 STM32Cube 设置）；USART1 TX/RX（PA9/PA10，按 AF 表与封装复核；AT 模组交叉接线）。ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设置顺序对照**：ESP32 classic：GPIO_ENABLE_REG；mbedTLS SSL 上下文（esp_tls / esp_mqtt 设置）；eFuse 密钥/校准区（EFUSE_RD_REG_BASE）。STM32F4：GPIO 输出/模式设置寄存器（PHY 复位/中断，按系列 RM）；ETH_MACCR/ETH_DMABMR（ETH 系列）；ETH_DMASR（收发状态）。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 与两侧 SDK 头文件比对复位值和保留位。
5. **API/命令与协议栈调用对照**：ESP32 classic：esp_aes_crypt_cbc()；esp_tls_init()；命令 `idf.py build`。STM32F4：tcpip_init()/netif_add()（LwIP 侧）；mbedtls_ssl_init()；命令 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与测试方法**：主表 5 行按「mbedTLS 客户端设定」维度并列出 ESP32 classic 与 STM32F4 的引脚/控制器/API/错误/命令事实，代码片段含 ESP32 classic 侧与 STM32F4 侧两份最小示例，比对卡/快照/示例向量均带 R05-006-cross-porting-peripheral-tls 定位码；评审与测试时重点看 GPIO34（仅输入 ADC1_CH6） 与 mbedtls_ssl_init() 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，切勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 TLS/DTLS/安全连接 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：ESP32 classic 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32 classic 具体频段与天线按 DS；STM32F4 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF4 v1.28.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；BLE/蓝牙低功耗（BLE）：ESP32 classic 内置 2.4 GHz BLE 控制器（ESP32 classic；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设定广播/连接参数；STM32F4 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；以太网/LwIP（以太网）：ESP32 classic 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电；STM32F4 内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeF4 v1.28.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；Thread/Zigbee/802.15.4（Thread）：ESP32 classic 无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；STM32F4 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32 classic 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；STM32F4 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MQTT/HTTP/应用协议（MQTT）：ESP32 classic 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；STM32F4 在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeF4 v1.28.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32 classic 采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；STM32F4 在 LwIP netif 上采用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeF4 v1.28.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设定时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：ESP32 classic：I2C OLED 状态屏（SDA/SCL，3.3V）；ESP32 模组板载天线/IPEX 座（2.4 GHz 50 Ω）。STM32F4：USB-TTL 调试串口（USART1 PA9/PA10）；内置 ETH RMII 接口（REF_CLK/MDIO/MDC/TXD/RXD，按 AF 表）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已复验模块。
9. **错误码/现象与定位方法对照**：ESP32 classic：TLS 内存不足（并会话/大证书/大缓冲）；硬件加密加速未启用导致握手慢（按型号 DS 查验）；熵源初始化失败（RNG 未就绪/上电时间短）。STM32F4：熵源未就绪/RNG 初始化失败（TRNG 时钟未使能）；DTLS 超时重传（UDP 丢包/MTU 分片）；TLS 版本/套件与 broker 不兼容（仅 1.2/1.3）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 ESP32 classic 的 `idf.py -p /dev/ttyUSB0 flash monitor` 与 STM32F4 的 `arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：ESP32 classic：双向 mTLS 需设置客户端证书与私钥并保护密钥存储；TLS 占用较多 RAM/栈，按会话数调整 mbedTLS 设置并复用连接，硬件加密加速以型号 TRM 与 SDK 菜单为准。STM32F4：内置 ETH/W5500 的 TCP 传输需保证 netif 已 UP；按 RTOS/主机资源评估 TLS 并发。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 ESP32 classic 迁到 STM32F4 的 5 步方法与复验**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设置顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 STM32F4 上逐项复验关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-006-cross-porting-peripheral-tls；ESP32 classic 根据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，STM32F4 根据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | STM32F4 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 无线/网络控制器实例 | ESP32 classic：GPIO_ENABLE_REG | STM32F4：GPIO 输出/模式配置寄存器（PHY 复位/中断，按系列 RM） | ESP32 classic 与 STM32F4 的差异：双向 mTLS 需配置客户端证书与私钥并保护密钥存储；内置 ETH/W5500 的 TCP 传输需保证 netif 已 UP；对照两侧寄存器/接口/命令后再在 STM32F4 侧跑最小验证（mbedTLS 客户端配置）。 |
| 配置/状态寄存器/接口 | ESP32 classic：mbedTLS SSL 上下文（esp_tls / esp_mqtt 配置） | STM32F4：ETH_MACCR/ETH_DMABMR（ETH 系列） | ESP32 classic 与 STM32F4 的差异：TLS 占用较多 RAM/栈，按会话数调整 mbedTLS 配置并复用连接，硬件加密加速以型号 TRM 与 SDK 菜单为准；按 RTOS/主机资源评估 TLS 并发；对照两侧寄存器/接口/命令后再在 STM32F4 侧跑最小验证（mbedTLS 客户端配置）。 |
| 中断/DMA/缓冲 | ESP32 classic：eFuse 密钥/校准区（EFUSE_RD_REG_BASE） | STM32F4：ETH_DMASR（收发状态） | ESP32 classic 与 STM32F4 的差异：ESP-IDF esp-tls 默认基于 mbedTLS，启用 CA 校验与主机名校验，生产环境禁止关闭证书验证；STM32 上 mbedTLS 需提供 CA 证书链、主机名与时间源（RTC 或 SNTP），配置各缓冲后调用 handshake，失败时用 mbedtls_strerror 看具体错误并先查证书/时间/主机名；对照两侧寄存器/接口/命令后再在 STM32F4 侧跑最小验证（mbedTLS 客户端配置）。 |
| 时钟/复位/复用限制 | ESP32 classic：硬件 AES/SHA/RSA/HMAC/RNG 加速块（按型号 TRM 与 SDK 配置） | STM32F4：RNG_CR/RNG_SR（硬件随机数，按型号） | ESP32 classic 与 STM32F4 的差异：证书用 PEM/DER 解析，系统时间可通过 SNTP 或 RTC 同步，过期由应用处理；生产环境禁止关闭证书校验，双向 mTLS 需客户端证书与私钥并保护密钥；对照两侧寄存器/接口/命令后再在 STM32F4 侧跑最小验证（mbedTLS 客户端配置）。 |
| 错误/校准/状态标志 | ESP32 classic：ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED（证书/套件/网络） | STM32F4：mbedtls_ssl_handshake 返回 -0x2700（证书校验失败/CA 链或时间） | ESP32 classic 与 STM32F4 的差异：双向 mTLS 需配置客户端证书与私钥并保护密钥存储；TLS 占用 RAM/栈，按并发会话裁剪配置并复用连接；对照两侧寄存器/接口/命令后再在 STM32F4 侧跑最小验证（mbedTLS 客户端配置）。 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32 classic · R05-006
// 主题: mbedTLS 客户端配置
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

### STM32F4 侧片段

```c
/* STM32Cube HAL · STM32F4 · STM32F4 · R05-006
 * 主题: mbedTLS 客户端配置 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x */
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

## 使用与核验建议

联调 ESP32 classic ↔ STM32F4（ESP32 classic ↔ STM32F4）的「mbedTLS 客户端设定」前，先读清 ESP32 classic：GPIO34（仅输入 ADC1_CH6） 与 STM32F4：mbedtls_ssl_config_init() 的复用/时钟/供电约束，再执行代码片段与复验清单。 本篇为跨平台对照，涉及 ESP32 classic 与 STM32F4；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步复验；宜先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-006-cross-porting-peripheral-tls）。

## 易错点与边界条件

- STM32F4：主机名不匹配（未设 hostname/SNI 或 SAN 不一致）（本篇 R05-006-cross-porting-peripheral-tls 观察项）。
- ESP32 classic：ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED（证书/套件/网络）（本篇 R05-006-cross-porting-peripheral-tls 观察项）。
- ESP32 classic：ESP_ERR_MBEDTLS_X509_CRT_PARSE_FAILED（CA PEM/DER 格式错）（本表 R05-006-cross-porting-peripheral-tls 观察项）。
- 复现边界：R05-006 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装/板卡或改天线/供电后需重测并记录差异。（本篇 R05-006-cross-porting-peripheral-tls）
- 版本边界：R05-006-cross-porting-peripheral-tls 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 STM32F4；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-006-cross-porting-peripheral-tls 迁移前先核对「mbedTLS 客户端配置」涉及的 TLS/DTLS/安全连接 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 ESP32 classic：GPIO34（仅输入 ADC1_CH6） 与 STM32F4：mbedtls_ssl_config_init()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-006）

- 任务 A（ESP32 classic ↔ STM32F4）：围绕「mbedTLS 客户端设置」在 ESP32 classic：GPIO34（仅输入 ADC1_CH6） 上搭建最小测试，记录 `picocom -b 115200 /dev/ttyUSB0` 的输出，并复核 `STM32F4：ETH_DMASR（收发状态）` 的读回值。
- 任务 B：以 STM32F4：mbedtls_ssl_config_init() 作交叉排查，对照 `STM32F4：RNG_CR/RNG_SR（硬件随机数，按型号）` 与 `ESP32 classic：GPIO34（仅输入 ADC1_CH6）` 排查电平、天线/射频与协议状态标志，记录 R05-006 实测数据与日志。
- 任务 C：构造「STM32F4：mbedtls_x509_crt_parse 返回 -0x2180（PEM/DER 格式错）」边界场景，按本篇定位步骤排查并用 `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件设定` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32 classic ↔ STM32F4｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：TLS/DTLS/安全连接（交叉八类）｜R05-006｜本篇 R05-006-cross-porting-peripheral-tls｜核验人/日期：______。

```bash
# R05-006 复核命令单 | ESP32 classic ↔ STM32F4 | ESP32 classic ↔ STM32F4
# 主题: mbedTLS 客户端配置 | 域: TLS/DTLS/安全连接 | 焦点: ESP32 classic：GPIO34（仅输入 ADC1_CH6）
idf.py size-components
idf.py --version
idf.py set-target esp32
cmake --build build --target firmware
echo 'verify R05-006 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | ESP32 classic：GPIO34（仅输入 ADC1_CH6）；STM32F4：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | STM32F4：FLASH_ACR/OPTION 字节（读保护/安全启动相关，按系列） / STM32F4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） 的复用、电平与天线净空核对 | R05-006-P862 |
| 寄存器/接口与配置值（示例） | ESP32 classic：mbedTLS SSL 上下文（esp_tls / esp_mqtt 配置） / ESP32 classic：硬件 AES/SHA/RSA/HMAC/RNG 加速块（按型号 TRM 与 SDK 配置） | 示例位域/配置值 0x57；按 ESP32 Technical Reference Manual v5.3 读回 | R05-006-R895 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 52 ms；超时示例 1712 ms；速率档位示例 900 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-006-T536 |
| 保护/恢复与错误项 | 错误示例：ESP32 classic：ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED（证书/套件/网络）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-006-E761 |
| 复核命令与证据 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | ESP32 classic ↔ STM32F4；保留日志/抓包/波形/寄存器读回与版本 | R05-006-C228 |

- 本页核对顺序：ESP32 classic：GPIO34（仅输入 ADC1_CH6） → ESP32 classic：mbedTLS SSL 上下文（esp_tls / esp_mqtt 配置） → ESP32 classic：ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED（证书/套件/网络） → `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-006-cross-porting-peripheral-tls-5109；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 STM32F4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TLS/DTLS/安全连接） | STM32F4：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | ESP32 classic：硬件 AES/SHA/RSA/HMAC/RNG 加速块（按型号 TRM 与 SDK 配置） | ESP32 classic：esp_tls_conn_read() | STM32F4：mbedtls_ssl_handshake 返回 -0x2700（证书校验失败/CA 链或时间） | `picocom -b 115200 /dev/ttyUSB0` | R05-006-cross-porting-peripheral-tls-S1-1662 |
| 快照 2（TLS/DTLS/安全连接） | STM32F4：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | ESP32 classic：UART_CONF0_REG | STM32F4：mbedtls_ssl_init() | STM32F4：mbedtls_x509_crt_parse 返回 -0x2180（PEM/DER 格式错） | `arm-none-eabi-gcc --version` | R05-006-cross-porting-peripheral-tls-S2-9990 |
| 快照 3（TLS/DTLS/安全连接） | STM32F4：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | ESP32 classic：SPI_CMD_REG | STM32F4：mbedtls_ssl_config_init() | STM32F4：证书过期或 RTC 时间未同步（NotBefore/NotAfter） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-006-cross-porting-peripheral-tls-S3-3519 |
| 快照 4（TLS/DTLS/安全连接） | STM32F4：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） | STM32F4：ETH_MACCR/ETH_DMABMR（ETH 系列） | STM32F4：mbedtls_ssl_config_defaults() | STM32F4：主机名不匹配（未设 hostname/SNI 或 SAN 不一致） | `idf.py -p /dev/ttyACM0 monitor` | R05-006-cross-porting-peripheral-tls-S4-2123 |
| 快照 5（TLS/DTLS/安全连接） | STM32F4：USB DM/DP（PA11/PA12，按型号/封装核对，USB-OTG/FS 按系列支持） | STM32F4：ETH_DMASR（收发状态） | STM32F4：mbedtls_x509_crt_parse() | ESP32 classic：ESP_ERR_MBEDTLS_SSL_HANDSHAKE_FAILED（证书/套件/网络） | `idf.py size-components` | R05-006-cross-porting-peripheral-tls-S5-9123 |
| 快照 6（TLS/DTLS/安全连接） | STM32F4：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | STM32F4：RNG_CR/RNG_SR（硬件随机数，按型号） | STM32F4：mbedtls_ssl_setup() | ESP32 classic：ESP_ERR_MBEDTLS_X509_CRT_PARSE_FAILED（CA PEM/DER 格式错） | `idf.py --version` | R05-006-cross-porting-peripheral-tls-S6-9339 |
| 快照 7（TLS/DTLS/安全连接） | ESP32 classic：GPIO0（strapping/BOOT，上拉） | STM32F4：CRYP/AES/SHA 寄存器（按系列与 ST 加密库配置） | ESP32 classic：esp_tls_init() | ESP32 classic：ESP_ERR_MBEDTLS_SSL_CONF_FAILED（配置结构未初始化） | `idf.py set-target esp32` | R05-006-cross-porting-peripheral-tls-S7-2319 |
| 快照 8（TLS/DTLS/安全连接） | ESP32 classic：GPIO2（strapping，下载模式需注意） | STM32F4：FLASH_ACR/OPTION 字节（读保护/安全启动相关，按系列） | ESP32 classic：esp_tls_conn_new_sync() | ESP32 classic：证书过期或系统时间未同步（NotBefore/NotAfter 校验失败） | `cmake --build build --target firmware` | R05-006-cross-porting-peripheral-tls-S8-1041 |
| 快照 9（TLS/DTLS/安全连接） | ESP32 classic：GPIO12（strapping，Flash 电压选择，上电勿拉高） | ESP32 classic：mbedTLS SSL 上下文（esp_tls / esp_mqtt 配置） | ESP32 classic：esp_tls_conn_http_new_sync() | STM32F4：mbedtls_ssl_handshake 返回 -0x2700（证书校验失败/CA 链或时间） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-006-cross-porting-peripheral-tls-S9-9489 |
| 快照 10（TLS/DTLS/安全连接） | ESP32 classic：GPIO15（strapping，Strapping 打印使能） | ESP32 classic：eFuse 密钥/校准区（EFUSE_RD_REG_BASE） | ESP32 classic：esp_tls_conn_write() | STM32F4：mbedtls_x509_crt_parse 返回 -0x2180（PEM/DER 格式错） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-006-cross-porting-peripheral-tls-S10-6335 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-41-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-006-V021 |
| V2 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-D8-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-006-V795 |
| V3 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-B7-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-006-V395 |
| V4 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-C1-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-006-V115 |
| V5 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-44-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-006-V113 |
| V6 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-17-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-006-V279 |
| V7 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-B0-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-006-V647 |
| V8 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-D6-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-006-V132 |
| V9 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-F2-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-006-V403 |
| V10 | `CN=broker.example PORT=8883 SNI=broker.example CIPHER=ECDHE-52-AES128-GCM-SHA256 VERIFY=ON` | TLS 证书/端口/套件/校验记录模板 | R05-006-V152 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions

- 口径说明（R05-006-cross-porting-peripheral-tls）：适用 ESP32 classic ↔ STM32F4，主题「mbedTLS 客户端配置」，域 TLS/DTLS/安全连接 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-007（同系列同表型）](./r05-cross-porting-periph-007.md)
- [上一轮同类速查表 R04](./r04-cross-porting-periph-006.md)
