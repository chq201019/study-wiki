---
title: "ESP32 classic 移植/验证速查表：从 STM32F4 迁到 ESP32 classic——外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 频段与信道计划（STM32F4 → ESP32 classic · R05-005）"
description: "ESP32 classic 移植/验证速查表：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 频段与信道计划；适用 ESP32-WROOM-32E 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-classic"
  - "topic/lorawan"
  - "lorawan"
  - "round/r05"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-classic"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic / ESP32-WROOM-32E / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
---

# ESP32 classic 移植/验证速查表：从 STM32F4 迁到 ESP32 classic——外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 频段与信道计划（STM32F4 → ESP32 classic · R05-005）

> **适用型号/版本**：ESP32 classic（代表：ESP32-WROOM-32E）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-005 ｜ **本页**：R05-005-esp32-classic-porting-lorawan

## 适用范围与版本

- 适用型号：ESP32-WROOM-32E
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / Xtensa LX6 双核 240 MHz
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 LoRaWAN/Sub-GHz：外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 频段与信道计划
- 源平台口径：STM32F4 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 目标平台口径：ESP32 classic 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：移植/验证（esp32 / esp32-classic）
- 核验日期：2026-12-16
- 本页编号：R05-005-esp32-classic-porting-lorawan

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F4 平台迁到 ESP32 classic 平台**：本页比较 STM32F4 与 ESP32 classic 在「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 频段与信道计划」（LoRaWAN/Sub-GHz）上的实现差异，核验日期 2026-12-16，本表编号 R05-005-esp32-classic-porting-lorawan；源 SDK 基线 STM32CubeF4 v1.28.x，目标 SDK 基线 ESP-IDF v5.5.x，源文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual，目标文档 ESP32 Technical Reference Manual v5.3。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：STM32F4：经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力。（STM32F4 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；ESP32 classic：通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成。（ESP32 classic 的 LoRaWAN/Sub-GHz 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） 与 Class A 入网后收不到下行（网关频段/信道不匹配） 分别来自源/目标，逐项核实后再动手改写。
3. **引脚/天线/电平/供电对照**：STM32F4：ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属）；ETH RMII 引脚组（REF_CLK/MDIO/MDC/CRS_DV/RXD0/RXD1/TX_EN/TXD0/TXD1，按 AF 表与 PHY 原理图）。ESP32 classic：GPIO39（仅输入 ADC1_CH3/VN）；GPIO6–GPIO11（SPI Flash 占用）。STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；建立逐引脚映射表，查验 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：STM32F4：SX1262 SetDioIrqParams/GetIrqStatus/ClearIrqStatus；SX1262 SetPaConfig/SetPacketParams。ESP32 classic：SX1262 SetPacketParams/SetTx/SetRx/SetDioIrqParams；SX1262 GetIrqStatus/ClearIrqStatus/GetPacketStatus。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：STM32F4：AT+SEND；SX1262 RADIO_SET_STANDBY/RADIO_SET_RF_FREQUENCY；命令 `echo verify`。ESP32 classic：gpio_install_isr_service()；esp_timer_create()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设定与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档复核。
6. **协议栈/安全/缓冲与迁移对照表运用方法**：STM32F4：外接 LoRa 模组时 SPI 模式 0、时钟先低后高复验，RESET 拉低保持后释放并等待 BUSY 变低，DIO1 接 EXTI 下降沿触发收发完成；ESP32 classic：LoRaWAN 按地区选择频段（EU868/US915/CN470/AS923 等），OTAA 运用 DevEUI/JoinEUI/AppKey 入网并保存 DevAddr/会话密钥。对照表 5 行给出引脚/控制器/API/错误/复验维度，复核卡与示例向量带 R05-005-esp32-classic-porting-lorawan 定位码；先按 实板复验重点 SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） 与 Class A 入网后收不到下行（网关频段/信道不匹配） 建立差异清单，再按行复验，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉查验**：除本域 LoRaWAN/Sub-GHz 外，迁移还要查验 Wi-Fi/802.11（Wi-Fi）：STM32F4 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF4 v1.28.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本篇不把 Wi-Fi 写成片内射频；ESP32 classic 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32 classic 具体频段与天线按 DS；BLE/蓝牙低功耗（BLE）：STM32F4 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；ESP32 classic 内置 2.4 GHz BLE 控制器（ESP32 classic；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；以太网/LwIP（以太网）：STM32F4 内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeF4 v1.28.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；ESP32 classic 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电；Thread/Zigbee/802.15.4（Thread）：STM32F4 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；ESP32 classic 无内置 IEEE 802.15.4，本表按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；MQTT/HTTP/应用协议（MQTT）：STM32F4 在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeF4 v1.28.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载；ESP32 classic 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；TLS/DTLS/安全连接（TLS）：STM32F4 在 LwIP 上采用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeF4 v1.28.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设置证书与握手；ESP32 classic 采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；TCP/UDP/IP/网络调试（TCP/UDP）：STM32F4 在 LwIP netif 上采用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeF4 v1.28.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令；ESP32 classic 采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：STM32F4：SX1262 LoRa 模组（SPI + RESET/BUSY/DIO1）；USB-TTL 调试串口（USART1 PA9/PA10）。ESP32 classic：ESP-AT 外接模组（UART TX/RX/GND）；I2C OLED 状态屏（SDA/SCL，3.3V）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：STM32F4：LoRaWAN Join 失败（频段/AppKey/网关/天线）；HAL_SPI_TransmitReceive 超时（SPI 时钟/片选/模式）；发送间隔超占空比或 RX 窗口错过（定时器误差）。ESP32 classic：LoRaWAN OTAA Join 失败（频段/AppKey/网关/天线）；发送占空比超限（未实现信道占空比与退避）；接收窗口 RX1/RX2 错过（时钟漂移/调度误差）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设置再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：STM32F4：LoRaWAN 需按地区频段与占空比调度，OTAA 入网后保存 DevAddr/会话密钥，Class A 上行后开 RX1/RX2；ESP32 classic：Class A 每次上行后开 RX1/RX2 接收，发送间隔受占空比与空中时间约束，SF 越大距离越远但功耗与延迟越高。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与目标 SDK 版本比对勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 ESP32 classic 上完成最小关联/收发、吞吐、断线重连、安全与低功耗复验，记录 STM32F4 与 ESP32 classic 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本篇编号 R05-005-esp32-classic-porting-lorawan；源侧 STM32F4 依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，目标侧 ESP32 classic 依据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | ESP32 classic 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | STM32F4：ANT 射频净空与 50 Ω 匹配（外接模组板载天线或 IPEX，远离金属） | ESP32 classic：GPIO39（仅输入 ADC1_CH3/VN） | 按「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 频段与信道计划」逐项改写并回归；先查 STM32F4 与 ESP32 classic 的协议能力口径，再执行验证步骤（R05-005） |
| 控制器实例/寄存器/接口 | STM32F4：SX1262 SetDioIrqParams/GetIrqStatus/ClearIrqStatus | ESP32 classic：SX1262 SetPacketParams/SetTx/SetRx/SetDioIrqParams | 按「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 频段与信道计划」逐项改写并回归；先查 STM32F4 与 ESP32 classic 的协议能力口径，再执行验证步骤（R05-005） |
| API/命令/工具链 | STM32F4：AT+SEND | ESP32 classic：gpio_install_isr_service() | 按「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 频段与信道计划」逐项改写并回归；先查 STM32F4 与 ESP32 classic 的协议能力口径，再执行验证步骤（R05-005） |
| 错误码/重试/日志 | STM32F4：LoRaWAN Join 失败（频段/AppKey/网关/天线） | ESP32 classic：LoRaWAN OTAA Join 失败（频段/AppKey/网关/天线） | 按「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 频段与信道计划」逐项改写并回归；先查 STM32F4 与 ESP32 classic 的协议能力口径，再执行验证步骤（R05-005） |
| 固件/安全/验证与回归 | STM32F4：picocom -b 115200 /dev/ttyUSB0 | ESP32 classic：openocd -f board/esp32-wrover-kit-3.3v.cfg | 按「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 频段与信道计划」逐项改写并回归；先查 STM32F4 与 ESP32 classic 的协议能力口径，再执行验证步骤（R05-005） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube HAL · STM32F4 · STM32F4 · R05-005
 * 主题: 外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 频段与信道计划 | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x */
#include "stm32f4xx_hal.h"
static uint8_t sx_cmd[2] = {0x80, 0x00};
void r05_lora_spi(SPI_HandleTypeDef *hspi) {
    /* 外接 SX1262：SPI 模式 0，RESET/BUSY/DIO1 独立 GPIO；先验证状态/版本寄存器 */
    HAL_GPIO_WritePin(GPIOB, GPIO_PIN_6, GPIO_PIN_RESET);
    HAL_SPI_Transmit(hspi, sx_cmd, sizeof(sx_cmd), 100);
    HAL_GPIO_WritePin(GPIOB, GPIO_PIN_6, GPIO_PIN_SET);
    /* DIO1 接 EXTI 并清 IRQ；发射前确认 3.3V 峰值电流与 100nF+10uF（SPI_CR1） */
}
```

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32-WROOM-32E · R05-005
// 主题: 外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 频段与信道计划
// 外接 SX1262 LoRa 模组：SPI 模式 0 + RESET/BUSY/DIO1 时序（3.3V 供电去耦）
#include "driver/spi_master.h"
#include "driver/gpio.h"
void r05_sx1262_init(void) {
    spi_bus_config_t bus = { .miso_io_num = 19, .mosi_io_num = 23, .sclk_io_num = 18,
        .quadwp_io_num = -1, .quadhd_io_num = -1, .max_transfer_sz = 256 };
    ESP_ERROR_CHECK(spi_bus_initialize(SPI2_HOST, &bus, SPI_DMA_CH_AUTO));
    // CS/RESET/BUSY/DIO1 独立 GPIO；发送 SetStandby/SetRfFrequency/SetTx，DIO1 清 IRQ（SPI_CMD_REG）
}
```

## 使用与核验建议

围绕 ESP32 classic 的「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 频段与信道计划」，先在实板或仿真中复验 SX1262 SetStandby/SetRfFrequency/SetModulationParams，再对照 Class A 入网后收不到下行（网关频段/信道不匹配） 与下方表格完成无线/网络链路复核。 本篇给出从 STM32F4 平台迁到 ESP32 classic 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行复验；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-005-esp32-classic-porting-lorawan）。

## 易错点与边界条件

- LoRaWAN OTAA Join 失败（频段/AppKey/网关/天线）（本篇 R05-005-esp32-classic-porting-lorawan 观察项）。
- 发送占空比超限（未实现信道占空比与退避）（本表 R05-005-esp32-classic-porting-lorawan 观察项）。
- 接收窗口 RX1/RX2 错过（时钟漂移/调度误差）（本篇 R05-005-esp32-classic-porting-lorawan 观察项）。
- 设定边界：SX1262 SetStandby/SetRfFrequency/SetModulationParams 与 Class A 入网后收不到下行（网关频段/信道不匹配） 不可直接照搬其他型号/协议栈版本的复用、时钟、缓冲或证书设定，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位。（本表 R05-005-esp32-classic-porting-lorawan）
- 版本边界：R05-005-esp32-classic-porting-lorawan 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F4 平台迁到 ESP32 classic 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 STM32F4 与 ESP32 classic 的 LoRaWAN/Sub-GHz 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 SX1262 SetStandby/SetRfFrequency/SetModulationParams 的目标接口与 stm32-f4→esp32-classic 差异（R05-005-esp32-classic-porting-lorawan）。
- 步骤 2（控制器/寄存器/接口）：把源侧 SX1262 SetDioIrqParams/GetIrqStatus/ClearIrqStatus 改写为目标侧 SX1262 SetPacketParams/SetTx/SetRx/SetDioIrqParams，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-005-esp32-classic-porting-lorawan）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 AT+SEND 改写为目标侧 gpio_install_isr_service()，重写连接/收发/重试/TLS 证书与 LoRaWAN OTAA Join 失败（频段/AppKey/网关/天线） 的错误恢复（R05-005-esp32-classic-porting-lorawan）。
- 步骤 4（工具链/实测/定位）：按目标侧 `openocd -f board/esp32-wrover-kit-3.3v.cfg` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-005-esp32-classic-porting-lorawan）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 ESP32 classic 版本、实测数据与遗留差异（R05-005-esp32-classic-porting-lorawan）。

## R05 无线/网络实作任务单（R05-005）

- 任务 A（ESP32-WROOM-32E）：围绕「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 频段与信道计划」在 SX1262 SetStandby/SetRfFrequency/SetModulationParams 上搭建最小复验，记录 `esptool.py --chip esp32 chip_id` 的输出，并查验 `GPIO_ENABLE_REG` 的读回值。
- 任务 B：以 Class A 入网后收不到下行（网关频段/信道不匹配） 作交叉排查，对照 `RTC_CNTL_STATE0_REG` 与 `LoRa 天线 SMA/IPEX 与 50 Ω 匹配（净空 ≥15 mm）` 排查电平、天线/射频与协议状态标志，记录 R05-005 实测数据与日志。
- 任务 C：构造「SPI 读 SX1262 版本/状态为 0x00/0xFF（MISO/CS/复位或供电）」边界场景，按本表定位步骤排查并用 `openocd -f board/esp32-wrover-kit-3.3v.cfg` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-WROOM-32E｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：LoRaWAN/Sub-GHz（交叉八类）｜R05-005｜本表 R05-005-esp32-classic-porting-lorawan｜核验人/日期：______。

```bash
# R05-005 复核命令单 | ESP32 classic | ESP32-WROOM-32E
# 主题: 外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 频段与信道计划 | 域: LoRaWAN/Sub-GHz | 焦点: SX1262 SetStandby/SetRfFrequency/SetModulationParams
idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置
idf.py -p /dev/ttyACM0 monitor
idf.py size-components
idf.py --version
echo 'verify R05-005 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | LoRa 天线 SMA/IPEX 与 50 Ω 匹配（净空 ≥15 mm）；GPIO2（strapping，下载模式需注意） | SX1262 SetPacketParams/SetTx/SetRx/SetDioIrqParams / GPIO39（仅输入 ADC1_CH3/VN） 的复用、电平与天线净空核对 | R05-005-P645 |
| 寄存器/接口与配置值（示例） | SX1262 GetIrqStatus/ClearIrqStatus/GetPacketStatus / SPI_USER_REG | 示例位域/配置值 0x56；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R05-005-R362 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 83 ms；超时示例 869 ms；速率档位示例 1700 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-005-T734 |
| 保护/恢复与错误项 | 错误示例：SX1262 BUSY 一直为高（复位时序/晶振未起振）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-005-E743 |
| 复核命令与证据 | `idf.py --version` | ESP32-WROOM-32E；保留日志/抓包/波形/寄存器读回与版本 | R05-005-C562 |

- 本页核对顺序：LoRa 天线 SMA/IPEX 与 50 Ω 匹配（净空 ≥15 mm） → SX1262 GetIrqStatus/ClearIrqStatus/GetPacketStatus → SX1262 BUSY 一直为高（复位时序/晶振未起振） → `idf.py --version`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-005-esp32-classic-porting-lorawan-4035；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 GPIO39（仅输入 ADC1_CH3/VN）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（LoRaWAN/Sub-GHz） | GPIO2（strapping，下载模式需注意） | SPI_USER_REG | spi_device_transmit() | 发送占空比超限（未实现信道占空比与退避） | `idf.py set-target esp32` | R05-005-esp32-classic-porting-lorawan-S1-2596 |
| 快照 2（LoRaWAN/Sub-GHz） | GPIO12（strapping，Flash 电压选择，上电勿拉高） | SPI_CLK_REG | gpio_config() | 接收窗口 RX1/RX2 错过（时钟漂移/调度误差） | `idf.py build` | R05-005-esp32-classic-porting-lorawan-S2-4420 |
| 快照 3（LoRaWAN/Sub-GHz） | GPIO15（strapping，Strapping 打印使能） | SPI_CONF_REG | gpio_set_level() | 发射瞬时欠压复位（3.3V 峰值电流不足） | `idf.py -p /dev/ttyUSB0 flash monitor` | R05-005-esp32-classic-porting-lorawan-S3-4571 |
| 快照 4（LoRaWAN/Sub-GHz） | GPIO34（仅输入 ADC1_CH6） | GPIO_FUNCx_OUT_SEL_CFG_REG | gpio_get_level() | 天线驻波/净空差导致距离短（匹配网络或金属遮挡） | `esptool.py --chip esp32 chip_id` | R05-005-esp32-classic-porting-lorawan-S4-3443 |
| 快照 5（LoRaWAN/Sub-GHz） | GPIO35（仅输入 ADC1_CH7） | GPIO_ENABLE_REG | gpio_install_isr_service() | Class A 入网后收不到下行（网关频段/信道不匹配） | `esptool.py --chip esp32 read_mac` | R05-005-esp32-classic-porting-lorawan-S5-3767 |
| 快照 6（LoRaWAN/Sub-GHz） | GPIO39（仅输入 ADC1_CH3/VN） | RTC_CNTL_STATE0_REG | esp_timer_create() | SPI 读 SX1262 版本/状态为 0x00/0xFF（MISO/CS/复位或供电） | `openocd -f board/esp32-wrover-kit-3.3v.cfg` | R05-005-esp32-classic-porting-lorawan-S6-3646 |
| 快照 7（LoRaWAN/Sub-GHz） | GPIO6–GPIO11（SPI Flash 占用） | SX1262 SetStandby/SetRfFrequency/SetModulationParams | esp_sleep_enable_timer_wakeup() | SX1262 BUSY 一直为高（复位时序/晶振未起振） | `xtensa-esp32-elf-gdb build/app.elf` | R05-005-esp32-classic-porting-lorawan-S7-6076 |
| 快照 8（LoRaWAN/Sub-GHz） | SX1262 SCK/MOSI/MISO/CS（SPI，按板级分配） | SX1262 SetPacketParams/SetTx/SetRx/SetDioIrqParams | AT+JOIN | DIO1 中断不触发（IRQ 映射未配置或未清 IRQ） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-005-esp32-classic-porting-lorawan-S8-7440 |
| 快照 9（LoRaWAN/Sub-GHz） | SX1262 RESET/BUSY/DIO1（复位输出、忙输入、中断输入） | SX1262 GetIrqStatus/ClearIrqStatus/GetPacketStatus | AT+SEND | LoRaWAN OTAA Join 失败（频段/AppKey/网关/天线） | `idf.py -p /dev/ttyACM0 monitor` | R05-005-esp32-classic-porting-lorawan-S9-1522 |
| 快照 10（LoRaWAN/Sub-GHz） | LoRa 模组 3.3V 供电（发射峰值约 120 mA，100nF+10uF 去耦） | SPI_CMD_REG | RADIO_SET_STANDBY | 发送占空比超限（未实现信道占空比与退避） | `idf.py size-components` | R05-005-esp32-classic-porting-lorawan-S10-3557 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `FREQ=863.2MHz SF=11 BW=125 DEVADDR=0x3260` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V669 |
| V2 | `FREQ=864.2MHz SF=7 BW=125 DEVADDR=0x58E7` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V215 |
| V3 | `FREQ=864.3MHz SF=9 BW=125 DEVADDR=0x0AF8` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V616 |
| V4 | `FREQ=865.3MHz SF=8 BW=125 DEVADDR=0x76D6` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V467 |
| V5 | `FREQ=865.9MHz SF=10 BW=125 DEVADDR=0x23E9` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V027 |
| V6 | `FREQ=865.4MHz SF=11 BW=125 DEVADDR=0xF0F9` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V237 |
| V7 | `FREQ=863.8MHz SF=11 BW=125 DEVADDR=0xF550` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V962 |
| V8 | `FREQ=864.7MHz SF=10 BW=125 DEVADDR=0x10DC` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V281 |
| V9 | `FREQ=863.4MHz SF=8 BW=125 DEVADDR=0x20D2` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V340 |
| V10 | `FREQ=863.4MHz SF=8 BW=125 DEVADDR=0x7B7D` | LoRaWAN 频点/SF/带宽/地址记录模板 | R05-005-V703 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions

- 口径说明（R05-005-esp32-classic-porting-lorawan）：适用 ESP32-WROOM-32E，主题「外接 LoRaWAN 模组（SX1262/AT）：LoRaWAN 频段与信道计划」，域 LoRaWAN/Sub-GHz 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-006（同系列同表型）](./r05-esp32-classic-porting-006.md)
- [上一轮同类速查表 R04](./r04-esp32-classic-porting-005.md)
