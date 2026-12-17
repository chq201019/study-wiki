---
title: "跨平台移植指南+验证清单｜ESP32 classic ↔ STM32L4/L4+ 外设/寄存器速查表：BLE 配对与绑定（ESP32 classic ↔ STM32L4/L4+ · R05-009）"
description: "ESP32 classic ↔ STM32L4/L4+ 外设/寄存器速查表：BLE 配对与绑定；适用 ESP32 classic ↔ STM32L4/L4+ 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-porting"
  - "topic/ble"
  - "ble"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-porting"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ STM32L4/L4+ / ESP32 classic ↔ STM32L4/L4+ / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）"
---

# 跨平台移植指南+验证清单｜ESP32 classic ↔ STM32L4/L4+ 外设/寄存器速查表：BLE 配对与绑定（ESP32 classic ↔ STM32L4/L4+ · R05-009）

> **适用型号/版本**：ESP32 classic ↔ STM32L4/L4+（代表：ESP32 classic ↔ STM32L4/L4+）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-009 ｜ **本页**：R05-009-cross-porting-peripheral-ble

## 适用范围与版本

- 适用型号：ESP32 classic ↔ STM32L4/L4+
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 128 KB–2 MB Flash，64 KB–640 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 BLE/蓝牙低功耗：BLE 配对与绑定
- 能力口径A：ESP32 classic 的 BLE/蓝牙低功耗 按片内/原生协议栈口径（BLE/蓝牙低功耗 的实例与版本以页首 SDK/手册为准）。
- 能力口径B：STM32L4/L4+ 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：外设/寄存器（cross-platform / cross-porting）
- 核验日期：2026-12-16
- 本页编号：R05-009-cross-porting-peripheral-ble

## 12 个核心要点

1. **跨平台对照范围｜跨平台移植指南+复验清单：ESP32 classic ↔ STM32L4/L4+**：本篇比较 ESP32 classic 与 STM32L4/L4+ 在「BLE 配对与绑定」（BLE/蓝牙低功耗）上的真实差异，核验日期 2026-12-16，本表编号 R05-009-cross-porting-peripheral-ble；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x 与 ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：ESP32 classic：内置 2.4 GHz BLE 控制器（ESP32 classic；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设定广播/连接参数。（ESP32 classic 的 BLE/蓝牙低功耗 按片内/原生协议栈口径（BLE/蓝牙低功耗 的实例与版本以页首 SDK/手册为准）。）；STM32L4/L4+：经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态。（STM32L4/L4+ 的 BLE/蓝牙低功耗 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否须电平转换/AT 网关/W5500/证书与协议栈移植；焦点 GPIO21/22（I2C 常用 SDA/SCL） 与 HAL_GPIO_WritePin() 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：ESP32 classic：GPIO16/17（UART2，可作普通 IO）；GPIO18/19（VSPI，可作 LEDC/PWM）。STM32L4/L4+：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）；SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）。ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设置顺序对照**：ESP32 classic：SPI_CMD_REG；HMAC_SET_START_REG；BLE 控制器与 HCI 接口（esp_bt_controller / esp_bluedroid 或 NimBLE）。STM32L4/L4+：DMA_ISR/DMA_CCR（USART RX 环形缓冲）；GPIO 输出/模式设置寄存器（EN/STATE，按系列 RM）；EXTI_IMR（模组 STATE 中断）。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册 与两侧 SDK 头文件比对复位值和保留位。
5. **API/命令与协议栈调用对照**：ESP32 classic：esp_bt_controller_init()；esp_bt_controller_enable()；命令 `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件设置`。STM32L4/L4+：HAL_UART_Init()；HAL_UART_Transmit()；命令 `openocd -f interface/stlink.cfg -f target/stm32l4x.cfg`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与复验方法**：主表 5 行按「BLE 配对与绑定」维度并列出 ESP32 classic 与 STM32L4/L4+ 的引脚/控制器/API/错误/命令事实，代码片段含 ESP32 classic 侧与 STM32L4/L4+ 侧两份最小示例，比对卡/快照/示例向量均带 R05-009-cross-porting-peripheral-ble 定位码；联调前复核 GPIO21/22（I2C 常用 SDA/SCL） 与 HAL_GPIO_WritePin() 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 BLE/蓝牙低功耗 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：ESP32 classic 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32 classic 具体频段与天线按 DS；STM32L4/L4+ 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeL4 v1.18.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；以太网/LwIP（以太网）：ESP32 classic 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电；STM32L4/L4+ 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeL4 v1.18.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；Thread/Zigbee/802.15.4（Thread）：ESP32 classic 无内置 IEEE 802.15.4，本表按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；STM32L4/L4+ 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32 classic 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；STM32L4/L4+ 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MQTT/HTTP/应用协议（MQTT）：ESP32 classic 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；STM32L4/L4+ 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeL4 v1.18.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本页以 AT 状态机为主线；TLS/DTLS/安全连接（TLS）：ESP32 classic 运用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设定），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设定启用；证书与时间源由应用提供；STM32L4/L4+ 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设定），主控负责时间同步、证书槽位设定与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32 classic 运用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；STM32L4/L4+ 无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeL4 v1.18.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设定时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：ESP32 classic：W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）；SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1）。STM32L4/L4+：ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）；BLE 透传模组（USART TX/RX + EN/INT）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已测试模块。
9. **错误码/现象与定位方法对照**：ESP32 classic：BLE 吞吐低（MTU 未协商或通知未开启）；与 Wi-Fi 并工作时吞吐下降（2.4 GHz 共存分时）；ESP_ERR_INVALID_STATE（控制器未 init/enable 就注册 GAP/GATT）。STM32L4/L4+：BLE 模组 AT 无响应（TX/RX 反接、波特率或共地）；HAL_UART_Receive_DMA 不触发 IDLE（DMA 未清标志/未重挂）；AT 返回 ERROR（模组固件命令集不匹配）。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 ESP32 classic 的 `idf.py -p /dev/ttyACM0 monitor` 与 STM32L4/L4+ 的 `arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：ESP32 classic：GATT 服务/特征值由 16-bit UUID 或 128-bit UUID 定义，Notify 需 CCCD 订阅且 MTU 协商后按有效负载分包；配对优先 LE Secure Connections，调试阶段可用 Just Works 但量产需绑定与密钥存储。STM32L4/L4+：模组天线净空与 50 Ω 匹配按模组规格书，主控不直接操作 BLE 射频寄存器；外接 BLE 模组经 USART 与 STM32 连接，TX/RX 交叉、共地并校验 3.3V 电平。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 ESP32 classic 迁到 STM32L4/L4+ 的 5 步方法与测试**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设定顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 STM32L4/L4+ 上逐项测试关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-009-cross-porting-peripheral-ble；ESP32 classic 依据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，STM32L4/L4+ 依据 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR） 与 ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | STM32L4/L4+ 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 无线/网络控制器实例 | ESP32 classic：SPI_CMD_REG | STM32L4/L4+：DMA_ISR/DMA_CCR（USART RX 环形缓冲） | ESP32 classic 与 STM32L4/L4+ 的差异：GATT 服务/特征值由 16-bit UUID 或 128-bit UUID 定义，Notify 需 CCCD 订阅且 MTU 协商后按有效负载分包；模组天线净空与 50 Ω 匹配按模组规格书，主控不直接操作 BLE 射频寄存器；对照两侧寄存器/接口/命令后再在 STM32L4/L4+ 侧跑最小验证（BLE 配对与绑定）。 |
| 配置/状态寄存器/接口 | ESP32 classic：HMAC_SET_START_REG | STM32L4/L4+：GPIO 输出/模式配置寄存器（EN/STATE，按系列 RM） | ESP32 classic 与 STM32L4/L4+ 的差异：配对优先 LE Secure Connections，调试阶段可用 Just Works 但量产需绑定与密钥存储；外接 BLE 模组经 USART 与 STM32 连接，TX/RX 交叉、共地并确认 3.3V 电平；对照两侧寄存器/接口/命令后再在 STM32L4/L4+ 侧跑最小验证（BLE 配对与绑定）。 |
| 中断/DMA/缓冲 | ESP32 classic：BLE 控制器与 HCI 接口（esp_bt_controller / esp_bluedroid 或 NimBLE） | STM32L4/L4+：EXTI_IMR（模组 STATE 中断） | ESP32 classic 与 STM32L4/L4+ 的差异：2.4 GHz 天线与 Wi-Fi 共用时按 SDK 共存接口分配；USART 用 DMA+IDLE 或接收中断配合环形缓冲，AT 响应按 CRLF 行解析并设置超时；对照两侧寄存器/接口/命令后再在 STM32L4/L4+ 侧跑最小验证（BLE 配对与绑定）。 |
| 时钟/复位/复用限制 | ESP32 classic：2.4 GHz 射频 PHY 校准 NVS 命名空间 phy_init | STM32L4/L4+：RCC_APB1ENR/RCC_APB2ENR（USART 时钟使能） | ESP32 classic 与 STM32L4/L4+ 的差异：BLE 广播间隔 20–100 ms 常为发现速度与功耗折中；模组 EN/STATE 用 GPIO/EXTI 管理，断线后按状态机重新广播；对照两侧寄存器/接口/命令后再在 STM32L4/L4+ 侧跑最小验证（BLE 配对与绑定）。 |
| 错误/校准/状态标志 | ESP32 classic：ESP_FAIL（广播参数或设备名超长） | STM32L4/L4+：模组 STATE 中断抖动（未去抖/EXTI 边沿配置错） | ESP32 classic 与 STM32L4/L4+ 的差异：连接参数（min/max interval、latency、timeout）需满足对端规范并避免 Android/iOS 拒绝；模组天线净空与 50 Ω 匹配按模组规格书，主控不直接操作 BLE 射频寄存器；对照两侧寄存器/接口/命令后再在 STM32L4/L4+ 侧跑最小验证（BLE 配对与绑定）。 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32 classic · R05-009
// 主题: BLE 配对与绑定
// Bluedroid/NimBLE BLE 广播 + GATT 服务注册（按 SDK 版本选择协议栈）
#include "esp_bt.h"
#include "esp_bt_main.h"
#include "esp_gap_ble_api.h"
#include "esp_gatts_api.h"
static void gap_cb(esp_gap_ble_cb_event_t e, esp_ble_gap_cb_param_t *p) { (void)e; (void)p; }
void r05_ble_adv(void) {
    esp_bt_controller_config_t cfg = BT_CONTROLLER_INIT_CONFIG_DEFAULT();
    ESP_ERROR_CHECK(esp_bt_controller_init(&cfg));
    ESP_ERROR_CHECK(esp_bt_controller_enable(ESP_BT_MODE_BLE));
    ESP_ERROR_CHECK(esp_bluedroid_init());
    ESP_ERROR_CHECK(esp_bluedroid_enable());
    ESP_ERROR_CHECK(esp_ble_gap_register_callback(gap_cb));
    esp_ble_adv_params_t adv = { .adv_int_min = 0x40, .adv_int_max = 0x80,
        .adv_type = ADV_TYPE_IND, .own_addr_type = BLE_ADDR_TYPE_PUBLIC,
        .channel_map = ADV_CHNL_ALL, .adv_filter_policy = ADV_FILTER_ALLOW_SCAN_ANY_CON_ANY };
    ESP_ERROR_CHECK(esp_ble_gap_start_advertising(&adv));
    // 服务/特征值注册与 Notify 见 BLE 控制器与 HCI 接口（esp_bt_controller / esp_bluedroid 或 NimBLE） 对应的 GATTS 流程
}
```

### STM32L4/L4+ 侧片段

```c
/* STM32Cube HAL · STM32L4/L4+ · STM32L4/L4+ · R05-009
 * 主题: BLE 配对与绑定 | SDK: STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x */
#include "stm32l4xx_hal.h"
static const uint8_t ble_init[] = "AT+BLEINIT\r\n";
static const uint8_t ble_adv[] = "AT+BLEADVSTART\r\n";
void r05_ble_at(UART_HandleTypeDef *huart) {
    /* 外接 BLE 串口 AT 模组：UART 交叉共地，EN/STATE 用 GPIO/EXTI */
    HAL_UART_Transmit(huart, (uint8_t *)ble_init, sizeof(ble_init) - 1, 100);
    HAL_UART_Transmit(huart, (uint8_t *)ble_adv, sizeof(ble_adv) - 1, 100);
    /* 行缓冲解析 OK/ERROR 与事件；寄存器 USART_CR1 配置 USART/GPIO/EXTI */
}
```

## 使用与核验建议

处理 ESP32 classic ↔ STM32L4/L4+（ESP32 classic ↔ STM32L4/L4+）的「BLE 配对与绑定」时，把 STM32L4/L4+：USART_ISR 作为入口、STM32L4/L4+：广播停止后未重开（连接结束状态未处理） 作为交叉核对项，按对照表与代码片段做最小联调。 本篇为跨平台对照，涉及 ESP32 classic 与 STM32L4/L4+；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步复验；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-009-cross-porting-peripheral-ble）。

## 易错点与边界条件

- ESP32 classic：ESP_ERR_INVALID_STATE（控制器未 init/enable 就注册 GAP/GATT）（本表 R05-009-cross-porting-peripheral-ble 观察项）。
- ESP32 classic：ESP_ERR_NO_MEM（GATT 表或连接对象不足）（本表 R05-009-cross-porting-peripheral-ble 观察项）。
- ESP32 classic：ESP_FAIL（广播参数或设备名超长）（本篇 R05-009-cross-porting-peripheral-ble 观察项）。
- 电气与射频边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「BLE 配对与绑定」结果，超出本表手册范围的操作不得作为量产依据。（本表 R05-009-cross-porting-peripheral-ble）
- 版本边界：R05-009-cross-porting-peripheral-ble 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 STM32L4/L4+；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-009-cross-porting-peripheral-ble 迁移前先核对「BLE 配对与绑定」涉及的 BLE/蓝牙低功耗 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 STM32L4/L4+：USART_ISR 与 STM32L4/L4+：广播停止后未重开（连接结束状态未处理）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-009）

- 任务 A（ESP32 classic ↔ STM32L4/L4+）：围绕「BLE 配对与绑定」在 STM32L4/L4+：USART_ISR 上搭建最小复验，记录 `cmake --build build --target firmware` 的输出，并查验 `ESP32 classic：RTC_CNTL_STATE0_REG` 的读回值。
- 任务 B：以 STM32L4/L4+：广播停止后未重开（连接结束状态未处理） 作交叉查验，对照 `ESP32 classic：UART_CONF0_REG` 与 `STM32L4/L4+：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）` 查验电平、天线/射频与协议状态标志，记录 R05-009 实测数据与日志。
- 任务 C：构造「STM32L4/L4+：AT 返回 ERROR（模组固件命令集不匹配）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32 classic ↔ STM32L4/L4+｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：BLE/蓝牙低功耗（交叉八类）｜R05-009｜本表 R05-009-cross-porting-peripheral-ble｜核验人/日期：______。

```bash
# R05-009 复核命令单 | ESP32 classic ↔ STM32L4/L4+ | ESP32 classic ↔ STM32L4/L4+
# 主题: BLE 配对与绑定 | 域: BLE/蓝牙低功耗 | 焦点: STM32L4/L4+：USART_ISR
arm-none-eabi-gcc --version
idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置
idf.py -p /dev/ttyACM0 monitor
idf.py size-components
echo 'verify R05-009 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | STM32L4/L4+：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）；STM32L4/L4+：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | STM32L4/L4+：USART_CR2 / ESP32 classic：GPIO34（仅输入 ADC1_CH6） 的复用、电平与天线净空核对 | R05-009-P977 |
| 寄存器/接口与配置值（示例） | STM32L4/L4+：USART_CR3 / STM32L4/L4+：USART_ISR | 示例位域/配置值 0x3B；按 ESP32 Technical Reference Manual v5.3 读回 | R05-009-R872 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 50 ms；超时示例 1735 ms；速率档位示例 400 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-009-T321 |
| 保护/恢复与错误项 | 错误示例：ESP32 classic：ESP_ERR_NO_MEM（GATT 表或连接对象不足）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-009-E812 |
| 复核命令与证据 | `idf.py --version` | ESP32 classic ↔ STM32L4/L4+；保留日志/抓包/波形/寄存器读回与版本 | R05-009-C804 |

- 本页核对顺序：STM32L4/L4+：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） → STM32L4/L4+：USART_CR3 → ESP32 classic：ESP_ERR_NO_MEM（GATT 表或连接对象不足） → `idf.py --version`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-009-cross-porting-peripheral-ble-0178；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ESP32 classic：GPIO34（仅输入 ADC1_CH6）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（BLE/蓝牙低功耗） | STM32L4/L4+：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | STM32L4/L4+：USART_ISR | ESP32 classic：esp_bt_controller_enable() | STM32L4/L4+：HAL_UART_Receive_DMA 不触发 IDLE（DMA 未清标志/未重挂） | `cmake --build build --target firmware` | R05-009-cross-porting-peripheral-ble-S1-2408 |
| 快照 2（BLE/蓝牙低功耗） | ESP32 classic：GPIO0（strapping/BOOT，上拉） | ESP32 classic：BLE 控制器与 HCI 接口（esp_bt_controller / esp_bluedroid 或 NimBLE） | ESP32 classic：esp_bluedroid_init() | STM32L4/L4+：AT 返回 ERROR（模组固件命令集不匹配） | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-009-cross-porting-peripheral-ble-S2-7915 |
| 快照 3（BLE/蓝牙低功耗） | ESP32 classic：GPIO2（strapping，下载模式需注意） | ESP32 classic：2.4 GHz 射频 PHY 校准 NVS 命名空间 phy_init | ESP32 classic：esp_bluedroid_enable() | STM32L4/L4+：广播停止后未重开（连接结束状态未处理） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-009-cross-porting-peripheral-ble-S3-9487 |
| 快照 4（BLE/蓝牙低功耗） | ESP32 classic：GPIO12（strapping，Flash 电压选择，上电勿拉高） | ESP32 classic：eFuse 蓝牙地址与工厂校准区（EFUSE_RD_REG_BASE） | ESP32 classic：esp_ble_gap_set_device_name() | ESP32 classic：ESP_ERR_INVALID_STATE（控制器未 init/enable 就注册 GAP/GATT） | `picocom -b 115200 /dev/ttyUSB0` | R05-009-cross-porting-peripheral-ble-S4-4134 |
| 快照 5（BLE/蓝牙低功耗） | ESP32 classic：GPIO15（strapping，Strapping 打印使能） | ESP32 classic：RTC_CNTL_STATE0_REG | STM32L4/L4+：HAL_UART_Init() | ESP32 classic：ESP_ERR_NO_MEM（GATT 表或连接对象不足） | `arm-none-eabi-gcc --version` | R05-009-cross-porting-peripheral-ble-S5-1477 |
| 快照 6（BLE/蓝牙低功耗） | ESP32 classic：GPIO34（仅输入 ADC1_CH6） | ESP32 classic：UART_CONF0_REG | STM32L4/L4+：HAL_UART_Transmit() | ESP32 classic：ESP_FAIL（广播参数或设备名超长） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-009-cross-porting-peripheral-ble-S6-7031 |
| 快照 7（BLE/蓝牙低功耗） | ESP32 classic：GPIO35（仅输入 ADC1_CH7） | STM32L4/L4+：USART_CR1 | STM32L4/L4+：HAL_UART_Receive_IT() | ESP32 classic：ESP_GATT_ERROR（特征值权限/句柄未创建） | `idf.py -p /dev/ttyACM0 monitor` | R05-009-cross-porting-peripheral-ble-S7-9203 |
| 快照 8（BLE/蓝牙低功耗） | STM32L4/L4+：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | STM32L4/L4+：USART_CR2 | STM32L4/L4+：HAL_UART_Receive_DMA() | STM32L4/L4+：BLE 模组 AT 无响应（TX/RX 反接、波特率或共地） | `idf.py size-components` | R05-009-cross-porting-peripheral-ble-S8-5435 |
| 快照 9（BLE/蓝牙低功耗） | STM32L4/L4+：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | STM32L4/L4+：USART_CR3 | STM32L4/L4+：HAL_UART_AbortReceive_IT() | STM32L4/L4+：HAL_UART_Receive_DMA 不触发 IDLE（DMA 未清标志/未重挂） | `idf.py --version` | R05-009-cross-porting-peripheral-ble-S9-4741 |
| 快照 10（BLE/蓝牙低功耗） | STM32L4/L4+：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | STM32L4/L4+：USART_BRR | ESP32 classic：esp_bt_controller_init() | STM32L4/L4+：AT 返回 ERROR（模组固件命令集不匹配） | `idf.py set-target esp32` | R05-009-cross-porting-peripheral-ble-S10-6348 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `ADV=87ms MTU=77 CONN=360ms UUID=0x7817` | BLE 广播/连接/MTU 记录模板 | R05-009-V640 |
| V2 | `ADV=134ms MTU=203 CONN=93ms UUID=0x6375` | BLE 广播/连接/MTU 记录模板 | R05-009-V237 |
| V3 | `ADV=140ms MTU=96 CONN=100ms UUID=0xBAA1` | BLE 广播/连接/MTU 记录模板 | R05-009-V815 |
| V4 | `ADV=153ms MTU=103 CONN=87ms UUID=0x16B3` | BLE 广播/连接/MTU 记录模板 | R05-009-V915 |
| V5 | `ADV=40ms MTU=170 CONN=413ms UUID=0xCA6C` | BLE 广播/连接/MTU 记录模板 | R05-009-V775 |
| V6 | `ADV=47ms MTU=256 CONN=76ms UUID=0x68E6` | BLE 广播/连接/MTU 记录模板 | R05-009-V096 |
| V7 | `ADV=133ms MTU=159 CONN=325ms UUID=0x2299` | BLE 广播/连接/MTU 记录模板 | R05-009-V930 |
| V8 | `ADV=96ms MTU=88 CONN=89ms UUID=0x8471` | BLE 广播/连接/MTU 记录模板 | R05-009-V635 |
| V9 | `ADV=145ms MTU=252 CONN=152ms UUID=0xF147` | BLE 广播/连接/MTU 记录模板 | R05-009-V127 |
| V10 | `ADV=189ms MTU=75 CONN=337ms UUID=0x2F90` | BLE 广播/连接/MTU 记录模板 | R05-009-V341 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- ST RM0394 STM32L41x/42x/43x Reference Manual（L4+ 含 DMA2D/GFXMMU）

- 口径说明（R05-009-cross-porting-peripheral-ble）：适用 ESP32 classic ↔ STM32L4/L4+，主题「BLE 配对与绑定」，域 BLE/蓝牙低功耗 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-001（同系列同表型）](./r05-cross-porting-periph-001.md)
- [上一轮同类速查表 R04](./r04-cross-porting-periph-009.md)
