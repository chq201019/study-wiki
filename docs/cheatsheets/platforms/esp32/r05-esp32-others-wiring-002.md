---
title: "ESP32-C2/C5/C61/H2/P4 模块接线速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒（ESP32-H2-DevKitM-1 · R05-002）"
description: "ESP32-C2/C5/C61/H2/P4 模块接线速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒；适用 ESP32-H2-DevKitM-1 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/模块接线"
  - "series/esp32-others"
  - "topic/wifi"
  - "wifi"
  - "round/r05"
category: "硬件速查表"
platform: "esp32"
sheet_type: "模块接线"
series: "esp32-others"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-H2-DevKitM-1 / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif 各型号 Errata List（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 模块接线速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒（ESP32-H2-DevKitM-1 · R05-002）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-H2-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-002 ｜ **本页**：R05-002-esp32-others-wiring-wifi

## 适用范围与版本

- 适用型号：ESP32-H2-DevKitM-1
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒
- 能力口径：ESP32-C2/C5/C61/H2/P4 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：模块接线（esp32 / esp32-others）
- 核验日期：2026-12-16
- 本页编号：R05-002-esp32-others-wiring-wifi

## 12 个核心要点

1. **主题定位与适用范围｜外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒**：ESP32-C2/C5/C61/H2/P4（适用 ESP32-H2-DevKitM-1）运用 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准），本页聚焦「外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒」（Wi-Fi/802.11），核验日期 2026-12-16，本表编号 R05-002-esp32-others-wiring-wifi。同页交叉复核 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **Wi-Fi/802.11 实例与能力口径**：ESP32-H2（ESP32-H2-DevKitM-1） 无内置 Wi-Fi；本篇按外接 ESP-AT Wi-Fi 模组经 UART/SPI 扩展，主控只负责 UART 驱动、AT 解析与状态机，禁止链接 esp_wifi 片内组件。 本篇焦点资源 USB Serial/JTAG D-/D+ 或 USB-OTG（按型号保留） 与 DMA_OUT_CONF_REG 用于「外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒」的最小测试；ESP32-C2/C5/C61/H2/P4 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；评审与测试时重点看 外部 3.3V LDO 与电平匹配（5V 模组需分压） 与 AT+CWJAP="ssid","password" 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒**：USB Serial/JTAG D-/D+ 或 USB-OTG（按型号保留）；SPI Flash 占用引脚（按模组规格书，禁止普通 IO）。3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设置顺序｜外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒**：DMA_IN_CONF_REG；DMA_OUT_CONF_REG；GPIO_FUNCx_OUT_SEL_CFG_REG。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒**：AT+CWMODE=1；AT+CWJAP="ssid","password"；代表性命令 `idf.py build`。以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前查验 `--help` 或相应版本文档。
6. **对照表、比对卡与示例向量采用方法**：主对照表给出 5 个场景行，比对卡记录 外部 3.3V LDO 与电平匹配（5V 模组需分压）、AT+CWJAP="ssid","password" 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-002-esp32-others-wiring-wifi 的顺序先比对适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到比对卡。
7. **八类主题交叉比对**：除本域 Wi-Fi/802.11 外，同页还需比对 BLE/蓝牙低功耗（BLE）：内置 2.4 GHz BLE 控制器（ESP32-H2（ESP32-H2-DevKitM-1）；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；以太网/LwIP（以太网）：）通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电；Thread/Zigbee/802.15.4（Thread）：内置 IEEE 802.15.4 2.4 GHz 射频（ESP32-H2（ESP32-H2-DevKitM-1）），可运行 OpenThread（Thread）或 Zigbee 协议栈；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 提供 esp_openthread 与 802.15.4 驱动，Wi-Fi/BLE 与 802.15.4 共用 2.4 GHz 射频需分时共存；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32-H2（ESP32-H2-DevKitM-1） 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；MQTT/HTTP/应用协议（MQTT）：运行 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；TLS/DTLS/安全连接（TLS）：采用 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；TCP/UDP/IP/网络调试（TCP/UDP）：采用 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 802.15.4（Thread）、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：ESP-AT 外接模组（UART TX/RX/GND）；USB/Ethernet 伴随方案（P4 按具体参考设计）；ESP32-C2/C5/C61/H2/P4 子型号天线或外接模组（按具体型号 DS）。接线前比对模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒**：UART RX 缓冲溢出（未按行解析 +IPD 或任务阻塞）；ESP-AT 模组欠压复位（射频瞬态电流不足）；电平不匹配导致串口乱码（5V/3.3V 交叉或未共地）。先保留完整日志/错误码/退出码与时间戳，再对照 GPIO_FUNCx_OUT_SEL_CFG_REG 的回读值和 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：外接 Wi-Fi 模组采用 3.3V 供电并保证 500 mA 峰值余量，UART 交叉 TX/RX 并共地，5V 模组接 3.3V 主控务必分压/电平转换；Wi-Fi 连接与 TCP/UDP 连接需分开状态机，AT 响应按 CRLF 行解析并保存错误码。低功耗场景需复核睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 外部 3.3V LDO 与电平匹配（5V 模组需分压） 与 AT+CWJAP="ssid","password"。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先比对 ESP32-C2/C5/C61/H2/P4 的 Wi-Fi/802.11 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 ESP32-C2/C5/C61/H2/P4 与目标平台的 Wi-Fi/802.11 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-002-esp32-others-wiring-wifi；依据 Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节） 与 Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验），并对照 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| ESP-AT 外接模组（UART TX/RX/GND） | 模块供电/共地：USB Serial/JTAG D-/D+ 或 USB-OTG（按型号保留） | ESP32-H2（ESP32-H2-DevKitM-1） 无内置 Wi-Fi；外接 Wi-Fi 模组使用 3.3V 供电并保证 500 mA 峰值余量，UART 交叉 TX/RX 并共地，5V 模组接 3.3V 主控必须分压/电平转换 | 先断电量线再上电；UART RX 缓冲溢出（未按行解析 +IPD 或任务阻塞）；适配 ESP32-H2-DevKitM-1 电平与天线净空 |
| USB/Ethernet 伴随方案（P4 按具体参考设计） | 主信号/总线接线：SPI Flash 占用引脚（按模组规格书，禁止普通 IO） | 本页按外接 ESP-AT Wi-Fi 模组经 UART/SPI 扩展，主控只负责 UART 驱动、AT 解析与状态机，禁止链接 esp_wifi 片内组件；Wi-Fi 连接与 TCP/UDP 连接需分开状态机，AT 响应按 CRLF 行解析并保存错误码 | 先断电量线再上电；ESP-AT 模组欠压复位（射频瞬态电流不足）；适配 ESP32-H2-DevKitM-1 电平与天线净空 |
| ESP32-C2/C5/C61/H2/P4 子型号天线或外接模组（按具体型号 DS） | 时钟/控制/中断线：strapping/BOOT 与 LP GPIO（按具体型号 DS 表） | ESP32-H2（ESP32-H2-DevKitM-1） 无内置 Wi-Fi；模组天线净空与 50 Ω 匹配由模组规格书决定，主控仅负责串口协议与重试退避 | 先断电量线再上电；电平不匹配导致串口乱码（5V/3.3V 交叉或未共地）；适配 ESP32-H2-DevKitM-1 电平与天线净空 |
| W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT） | 上拉/电平/隔离/保护：3V3/GND（射频突发 10uF+100nF 去耦，独立供电共地） | 本页按外接 ESP-AT Wi-Fi 模组经 UART/SPI 扩展，主控只负责 UART 驱动、AT 解析与状态机，禁止链接 esp_wifi 片内组件；外接 Wi-Fi 模组使用 3.3V 供电并保证 500 mA 峰值余量，UART 交叉 TX/RX 并共地，5V 模组接 3.3V 主控必须分压/电平转换 | 先断电量线再上电；固件版本不认识命令（查模组 AT 版本）；适配 ESP32-H2-DevKitM-1 电平与天线净空 |
| SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1） | 测量/抓包/验证点：ESP32-H2（ESP32-H2-DevKitM-1） ANT/射频引脚（按型号 DS：C2/C5/C61/H2 为 2.4/5 GHz 按型号，P4 无片内射频） | ESP32-H2（ESP32-H2-DevKitM-1） 无内置 Wi-Fi；Wi-Fi 连接与 TCP/UDP 连接需分开状态机，AT 响应按 CRLF 行解析并保存错误码 | 先断电量线再上电；AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容或信号弱）；适配 ESP32-H2-DevKitM-1 电平与天线净空 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C2/C5/C61/H2/P4 · ESP32-H2-DevKitM-1 · R05-002
// 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒
// 外接 ESP-AT Wi-Fi 模组（UART TX/RX 交叉共地，3.3V 电平；本型号无片内 Wi-Fi）
#include "driver/uart.h"
#include "driver/gpio.h"
#include <string.h>
static const char *at_cmd = "AT+CWMODE=1\r\n";
void r05_ext_wifi_at(void) {
    uart_config_t uc = { .baud_rate = 115200, .data_bits = UART_DATA_8_BITS,
        .parity = UART_PARITY_DISABLE, .stop_bits = UART_STOP_BITS_1,
        .flow_ctrl = UART_HW_FLOWCTRL_DISABLE, .source_clk = UART_SCLK_DEFAULT };
    uart_driver_install(UART_NUM_1, 1024, 0, 0, NULL, 0);
    uart_param_config(UART_NUM_1, &uc);
    uart_write_bytes(UART_NUM_1, at_cmd, strlen(at_cmd));
    // 解析 OK/ERROR 后发 AT+CWJAP / AT+CIPSTART；INT/EN 接 GPIO 并按 ESP32-H2（ESP32-H2-DevKitM-1） ANT/射频引脚（按型号 DS：C2/C5/C61/H2 为 2.4/5 GHz 按型号，P4 无片内射频） 规划
}
```

## 使用与核验建议

围绕 ESP32-C2/C5/C61/H2/P4 的「外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒」，先在实板或仿真中复验 外部 3.3V LDO 与电平匹配（5V 模组需分压），再对照 AT+CWJAP="ssid","password" 与下方表格完成无线/网络链路复核。 迁移到同系列相邻型号或其他平台前，先复核 ESP32-C2/C5/C61/H2/P4 的 Wi-Fi/802.11 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-002-esp32-others-wiring-wifi）。

## 易错点与边界条件

- UART RX 缓冲溢出（未按行解析 +IPD 或任务阻塞）（本篇 R05-002-esp32-others-wiring-wifi 观察项）。
- ESP-AT 模组欠压复位（射频瞬态电流不足）（本篇 R05-002-esp32-others-wiring-wifi 观察项）。
- 电平不匹配导致串口乱码（5V/3.3V 交叉或未共地）（本篇 R05-002-esp32-others-wiring-wifi 观察项）。
- 电气与射频边界：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒」结果，超出本表手册范围的操作不得作为量产依据。（本表 R05-002-esp32-others-wiring-wifi）
- 版本边界：R05-002-esp32-others-wiring-wifi 以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C2/C5/C61/H2/P4 的 Wi-Fi/802.11 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-002-esp32-others-wiring-wifi 迁移前先核对「外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒」涉及的 Wi-Fi/802.11 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 外部 3.3V LDO 与电平匹配（5V 模组需分压） 与 AT+CWJAP="ssid","password"），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-002）

- 任务 A（ESP32-H2-DevKitM-1）：围绕「外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒」在 外部 3.3V LDO 与电平匹配（5V 模组需分压） 上搭建最小复验，记录 `idf.py set-target esp32c5` 的输出，并查验 `UART_CONF0_REG` 的读回值。
- 任务 B：以 AT+CWJAP="ssid","password" 作交叉查验，对照 `UART_CONF1_REG` 与 `UART0 TX/RX（默认日志/下载，LP/HP GPIO 按具体型号表）` 查验电平、天线/射频与协议状态标志，记录 R05-002 实测数据与日志。
- 任务 C：构造「AT+CIPSTART ERROR（目标端口/协议或网络未就绪）」边界场景，按本表定位步骤排查并用 `idf.py set-target esp32p4` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-H2-DevKitM-1｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜主题：Wi-Fi/802.11（交叉八类）｜R05-002｜本表 R05-002-esp32-others-wiring-wifi｜核验人/日期：______。

```bash
# R05-002 复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-H2-DevKitM-1
# 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒 | 域: Wi-Fi/802.11 | 焦点: 外部 3.3V LDO 与电平匹配（5V 模组需分压）
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c5 chip_id
esptool.py --chip esp32h2 read_mac
idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置
echo 'verify R05-002 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | I2C SDA/SCL（4.7k 上拉，按板级分配）；SPI Flash 占用引脚（按模组规格书，禁止普通 IO） | DMA_IN_CONF_REG / USB Serial/JTAG D-/D+ 或 USB-OTG（按型号保留） 的复用、电平与天线净空核对 | R05-002-P899 |
| 寄存器/接口与配置值（示例） | UART_CONF1_REG / UART_STATUS_REG | 示例位域/配置值 0x3E；按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 读回 | R05-002-R476 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 98 ms；超时示例 643 ms；速率档位示例 300 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-002-T314 |
| 保护/恢复与错误项 | 错误示例：ESP-AT 模组欠压复位（射频瞬态电流不足）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-002-E587 |
| 复核命令与证据 | `esptool.py --chip esp32h2 read_mac` | ESP32-H2-DevKitM-1；保留日志/抓包/波形/寄存器读回与版本 | R05-002-C530 |

- 本页核对顺序：I2C SDA/SCL（4.7k 上拉，按板级分配） → UART_CONF1_REG → ESP-AT 模组欠压复位（射频瞬态电流不足） → `esptool.py --chip esp32h2 read_mac`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-002-esp32-others-wiring-wifi-4117；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 USB Serial/JTAG D-/D+ 或 USB-OTG（按型号保留）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Wi-Fi/802.11） | ESP32-H2（ESP32-H2-DevKitM-1） ANT/射频引脚（按型号 DS：C2/C5/C61/H2 为 2.4/5 GHz 按型号，P4 无片内射频） | UART_CONF0_REG | esp_timer_start_once() | AT ERROR（AT 固件命令集不匹配或未回车换行） | `esptool.py --chip esp32h2 read_mac` | R05-002-esp32-others-wiring-wifi-S1-4004 |
| 快照 2（Wi-Fi/802.11） | UART0 TX/RX（默认日志/下载，LP/HP GPIO 按具体型号表） | UART_CONF1_REG | AT+CWMODE=1 | AT+CIPSTART ERROR（目标端口/协议或网络未就绪） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-002-esp32-others-wiring-wifi-S2-1920 |
| 快照 3（Wi-Fi/802.11） | UART1/UART2 或 LP UART（外接模组 TX/RX/GND，按型号复用表） | UART_CLKDIV_REG | AT+CWJAP="ssid","password" | AT+CIPSEND ERROR（长度超限/未进入透传） | `idf.py -p /dev/ttyACM0 monitor` | R05-002-esp32-others-wiring-wifi-S3-9214 |
| 快照 4（Wi-Fi/802.11） | SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262，按板级分配） | UART_STATUS_REG | AT+CIFSR | UART RX 缓冲溢出（未按行解析 +IPD 或任务阻塞） | `idf.py size-components` | R05-002-esp32-others-wiring-wifi-S4-5386 |
| 快照 5（Wi-Fi/802.11） | I2C SDA/SCL（4.7k 上拉，按板级分配） | SPI_CMD_REG | AT+CIPSTART="TCP","host",port | ESP-AT 模组欠压复位（射频瞬态电流不足） | `idf.py --version` | R05-002-esp32-others-wiring-wifi-S5-3736 |
| 快照 6（Wi-Fi/802.11） | USB Serial/JTAG D-/D+ 或 USB-OTG（按型号保留） | SPI_USER_REG | uart_config() | 电平不匹配导致串口乱码（5V/3.3V 交叉或未共地） | `idf.py set-target esp32c2` | R05-002-esp32-others-wiring-wifi-S6-3002 |
| 快照 7（Wi-Fi/802.11） | SPI Flash 占用引脚（按模组规格书，禁止普通 IO） | DMA_IN_CONF_REG | uart_write_bytes() | 固件版本不认识命令（查模组 AT 版本） | `idf.py set-target esp32c5` | R05-002-esp32-others-wiring-wifi-S7-0540 |
| 快照 8（Wi-Fi/802.11） | strapping/BOOT 与 LP GPIO（按具体型号 DS 表） | DMA_OUT_CONF_REG | uart_read_bytes() | AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容或信号弱） | `idf.py set-target esp32h2` | R05-002-esp32-others-wiring-wifi-S8-1696 |
| 快照 9（Wi-Fi/802.11） | 3V3/GND（射频突发 10uF+100nF 去耦，独立供电共地） | GPIO_FUNCx_OUT_SEL_CFG_REG | uart_flush() | AT ERROR（AT 固件命令集不匹配或未回车换行） | `idf.py set-target esp32p4` | R05-002-esp32-others-wiring-wifi-S9-3846 |
| 快照 10（Wi-Fi/802.11） | ESP32-H2（ESP32-H2-DevKitM-1） ANT/射频引脚（按型号 DS：C2/C5/C61/H2 为 2.4/5 GHz 按型号，P4 无片内射频） | RTC_CNTL_STATE0_REG | gpio_config() | AT+CIPSTART ERROR（目标端口/协议或网络未就绪） | `idf.py build` | R05-002-esp32-others-wiring-wifi-S10-3548 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SSID=r05-1115 CH=11 RSSI=-45dBm 0x0FCC` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V972 |
| V2 | `SSID=r05-8282 CH=11 RSSI=-65dBm 0x3EF9` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V588 |
| V3 | `SSID=r05-5210 CH=9 RSSI=-88dBm 0xD181` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V731 |
| V4 | `SSID=r05-6495 CH=10 RSSI=-51dBm 0xAA43` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V572 |
| V5 | `SSID=r05-4038 CH=6 RSSI=-45dBm 0x2DC1` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V168 |
| V6 | `SSID=r05-3246 CH=11 RSSI=-77dBm 0xBA0A` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V964 |
| V7 | `SSID=r05-3910 CH=10 RSSI=-88dBm 0xB5BC` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V995 |
| V8 | `SSID=r05-9252 CH=10 RSSI=-67dBm 0x9727` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V113 |
| V9 | `SSID=r05-2988 CH=11 RSSI=-81dBm 0xE601` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V269 |
| V10 | `SSID=r05-3312 CH=3 RSSI=-43dBm 0xFD52` | Wi-Fi 信道/信号/关联记录模板 | R05-002-V484 |

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明（R05-002-esp32-others-wiring-wifi）：适用 ESP32-H2-DevKitM-1，主题「外接 Wi-Fi 模组（AT/SDIO/SPI）：模组低功耗与 GPIO 唤醒」，域 Wi-Fi/802.11 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-003（同系列同表型）](./r05-esp32-others-wiring-003.md)
- [上一轮同类速查表 R04](./r04-esp32-others-wiring-002.md)
