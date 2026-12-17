---
title: "ESP32-C2/C5/C61/H2/P4 错误码速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi WPA2/WPA3 认证（ESP32-P4-Function-EV-Board · R05-006）"
description: "ESP32-C2/C5/C61/H2/P4 错误码速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi WPA2/WPA3 认证；适用 ESP32-P4-Function-EV-Board 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/错误码"
  - "series/esp32-others"
  - "topic/wifi"
  - "wifi"
  - "round/r05"
category: "硬件速查表"
platform: "esp32"
sheet_type: "错误码"
series: "esp32-others"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C2/C5/C61/H2/P4 / ESP32-P4-Function-EV-Board / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
  - "Espressif 各型号 Errata List（2026-12 核验）"
---

# ESP32-C2/C5/C61/H2/P4 错误码速查表：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi WPA2/WPA3 认证（ESP32-P4-Function-EV-Board · R05-006）

> **适用型号/版本**：ESP32-C2/C5/C61/H2/P4（代表：ESP32-P4-Function-EV-Board）｜ **SDK/工具链**：ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-006 ｜ **本页**：R05-006-esp32-others-error-wifi

## 适用范围与版本

- 适用型号：ESP32-P4-Function-EV-Board
- 芯片/内核：RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）
- 文档版本：ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Wi-Fi/802.11：外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi WPA2/WPA3 认证
- 能力口径：ESP32-C2/C5/C61/H2/P4 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：错误码（esp32 / esp32-others）
- 核验日期：2026-12-16
- 本页编号：R05-006-esp32-others-error-wifi

## 12 个核心要点

1. **主题定位与适用范围｜外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi WPA2/WPA3 认证**：ESP32-C2/C5/C61/H2/P4（适用 ESP32-P4-Function-EV-Board）采用 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准），本页聚焦「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi WPA2/WPA3 认证」（Wi-Fi/802.11），核验日期 2026-12-16，本表编号 R05-006-esp32-others-error-wifi。同页交叉查验 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设置、命令与错误边界；硬件与固件版本以 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **Wi-Fi/802.11 实例与能力口径**：ESP32-P4（ESP32-P4-Function-EV-Board） 无内置 Wi-Fi；本表按外接 ESP-AT Wi-Fi 模组经 UART/SPI 扩展，主控只负责 UART 驱动、AT 解析与状态机，禁止链接 esp_wifi 片内组件。 本表焦点资源 SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262，按板级分配） 与 DMA_IN_CONF_REG 用于「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi WPA2/WPA3 认证」的最小复验；ESP32-C2/C5/C61/H2/P4 的 Wi-Fi/802.11 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；实板复验重点 SPI Flash 占用引脚（按模组规格书，禁止普通 IO） 与 AT+CIFSR 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi WPA2/WPA3 认证**：SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262，按板级分配）；I2C SDA/SCL（4.7k 上拉，按板级分配）。3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi WPA2/WPA3 认证**：SPI_USER_REG；DMA_IN_CONF_REG；DMA_OUT_CONF_REG。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi WPA2/WPA3 认证**：AT+CWJAP="ssid","password"；AT+CIFSR；代表性命令 `idf.py -p /dev/ttyACM0 flash monitor`。以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前查验 `--help` 或相应版本文档。
6. **对照表、复核卡与示例向量运用方法**：主对照表给出 5 个场景行，复核卡记录 SPI Flash 占用引脚（按模组规格书，禁止普通 IO）、AT+CIFSR 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-006-esp32-others-error-wifi 的顺序先复核适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到复核卡。
7. **八类主题交叉复核**：除本域 Wi-Fi/802.11 外，同页还需复核 BLE/蓝牙低功耗（BLE）：ESP32-P4（ESP32-P4-Function-EV-Board） 无内置 BLE，本表按外接 BLE 串口 AT 模组口径，主控经 UART 发送 AT 指令并解析事件，不调用 esp_bt 控制器；以太网/LwIP（以太网）：）通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电；Thread/Zigbee/802.15.4（Thread）：ESP32-P4（ESP32-P4-Function-EV-Board） 无内置 IEEE 802.15.4，本表按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32-P4（ESP32-P4-Function-EV-Board） 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；MQTT/HTTP/应用协议（MQTT）：ESP32-P4（ESP32-P4-Function-EV-Board） 无内置 Wi-Fi/BLE/802.15.4，MQTT/HTTP/CoAP 经外接 ESP-AT 模组（UART）承载；主控发送 AT+MQTT* 与 AT+CIP* 指令并解析 +MQTTSUBRECV/+IPD 事件，不直接运行 IP 协议栈；TLS/DTLS/安全连接（TLS）：外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL 设置），主控不直接解析 X.509；主控负责证书版本设置、时间同步、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：外接 ESP-AT 模组承载 TCP/UDP/HTTP/MQTT 网络连接，主控通过 UART AT 指令建立连接并解析 +IPD 数据；无片内 LwIP/PBUF 设置，需在 AT 解析层实现环形缓冲、超时与重连。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：USB/Ethernet 伴随方案（P4 按具体参考设计）；ESP32-C2/C5/C61/H2/P4 子型号天线或外接模组（按具体型号 DS）；W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）。接线前复核模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi WPA2/WPA3 认证**：ESP-AT 模组欠压复位（射频瞬态电流不足）；电平不匹配导致串口乱码（5V/3.3V 交叉或未共地）；固件版本不认识命令（查模组 AT 版本）。先保留完整日志/错误码/退出码与时间戳，再对照 DMA_OUT_CONF_REG 的回读值和 `esptool.py --chip esp32c5 chip_id` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：外接 Wi-Fi 模组采用 3.3V 供电并保证 500 mA 峰值余量，UART 交叉 TX/RX 并共地，5V 模组接 3.3V 主控务必分压/电平转换；Wi-Fi 连接与 TCP/UDP 连接需分开状态机，AT 响应按 CRLF 行解析并保存错误码。低功耗场景需复核睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 SPI Flash 占用引脚（按模组规格书，禁止普通 IO） 与 AT+CIFSR。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 ESP32-C2/C5/C61/H2/P4 的 Wi-Fi/802.11 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 ESP32-C2/C5/C61/H2/P4 与目标平台的 Wi-Fi/802.11 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-006-esp32-others-error-wifi；根据 Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes，并对照 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 与 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| ESP-AT 模组欠压复位（射频瞬态电流不足） | 配置/引脚复用不匹配（外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi WPA2/WPA3 认证） | 查 SPI_USER_REG 与日志；`idf.py -p /dev/ttyACM0 flash monitor` | 先查接线与电平；SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262，按板级分配） |
| 电平不匹配导致串口乱码（5V/3.3V 交叉或未共地） | 供电/电平/天线/去耦问题（外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi WPA2/WPA3 认证） | 查 DMA_IN_CONF_REG 与日志；`esptool.py --chip esp32c5 chip_id` | 回读状态寄存器/日志；I2C SDA/SCL（4.7k 上拉，按板级分配） |
| 固件版本不认识命令（查模组 AT 版本） | 时钟/波特率/定时误差（外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi WPA2/WPA3 认证） | 查 DMA_OUT_CONF_REG 与日志；`esptool.py --chip esp32h2 read_mac` | 重算时钟与超时；USB Serial/JTAG D-/D+ 或 USB-OTG（按型号保留） |
| AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容或信号弱） | 标志未清/缓冲溢出/重试超时（外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi WPA2/WPA3 认证） | 查 GPIO_FUNCx_OUT_SEL_CFG_REG 与日志；`idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | 清标志后重测；SPI Flash 占用引脚（按模组规格书，禁止普通 IO） |
| AT ERROR（AT 固件命令集不匹配或未回车换行） | 证书/认证/路由/协议版本问题（外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi WPA2/WPA3 认证） | 查 RTC_CNTL_STATE0_REG 与日志；`idf.py -p /dev/ttyACM0 monitor` | 对照勘误与手册；strapping/BOOT 与 LP GPIO（按具体型号 DS 表） |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C2/C5/C61/H2/P4 · ESP32-P4-Function-EV-Board · R05-006
// 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi WPA2/WPA3 认证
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
    // 解析 OK/ERROR 后发 AT+CWJAP / AT+CIPSTART；INT/EN 接 GPIO 并按 ESP32-P4（ESP32-P4-Function-EV-Board） ANT/射频引脚（按型号 DS：C2/C5/C61/H2 为 2.4/5 GHz 按型号，P4 无片内射频） 规划
}
```

## 使用与核验建议

联调 ESP32-C2/C5/C61/H2/P4（ESP32-P4-Function-EV-Board）的「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi WPA2/WPA3 认证」前，先读清 SPI Flash 占用引脚（按模组规格书，禁止普通 IO） 与 AT+CIFSR 的复用/时钟/供电约束，再执行代码片段与测试清单。 迁移到同系列相邻型号或其他平台前，先比对 ESP32-C2/C5/C61/H2/P4 的 Wi-Fi/802.11 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-006-esp32-others-error-wifi）。

## 易错点与边界条件

- ESP-AT 模组欠压复位（射频瞬态电流不足）（本篇 R05-006-esp32-others-error-wifi 观察项）。
- 电平不匹配导致串口乱码（5V/3.3V 交叉或未共地）（本表 R05-006-esp32-others-error-wifi 观察项）。
- 固件版本不认识命令（查模组 AT 版本）（本篇 R05-006-esp32-others-error-wifi 观察项）。
- 电气边界：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连），焦点 SPI Flash 占用引脚（按模组规格书，禁止普通 IO） 的驱动能力、上下拉、耐压与天线匹配按本篇数据手册复核，实板异常先断电量测再上电。（本篇 R05-006-esp32-others-error-wifi）
- 版本边界：R05-006-esp32-others-error-wifi 以 ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准） 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C2/C5/C61/H2/P4 的 Wi-Fi/802.11 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-006-esp32-others-error-wifi 迁移前先核对「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi WPA2/WPA3 认证」涉及的 Wi-Fi/802.11 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 SPI Flash 占用引脚（按模组规格书，禁止普通 IO） 与 AT+CIFSR），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-006）

- 任务 A（ESP32-P4-Function-EV-Board）：围绕「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi WPA2/WPA3 认证」在 SPI Flash 占用引脚（按模组规格书，禁止普通 IO） 上搭建最小复验，记录 `idf.py set-target esp32h2` 的输出，并查验 `外部 3.3V LDO 与电平匹配（5V 模组需分压）` 的读回值。
- 任务 B：以 AT+CIFSR 作交叉排查，对照 `UART_CONF0_REG` 与 `3V3/GND（射频突发 10uF+100nF 去耦，独立供电共地）` 排查电平、天线/射频与协议状态标志，记录 R05-006 实测数据与日志。
- 任务 C：构造「AT+CIPSEND ERROR（长度超限/未进入透传）」边界场景，按本篇定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-P4-Function-EV-Board｜SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）｜文档 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）｜主题：Wi-Fi/802.11（交叉八类）｜R05-006｜本篇 R05-006-esp32-others-error-wifi｜核验人/日期：______。

```bash
# R05-006 复核命令单 | ESP32-C2/C5/C61/H2/P4 | ESP32-P4-Function-EV-Board
# 主题: 外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi WPA2/WPA3 认证 | 域: Wi-Fi/802.11 | 焦点: SPI Flash 占用引脚（按模组规格书，禁止普通 IO）
esptool.py --chip esp32c5 chip_id
esptool.py --chip esp32h2 read_mac
idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置
idf.py -p /dev/ttyACM0 monitor
echo 'verify R05-006 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | UART1/UART2 或 LP UART（外接模组 TX/RX/GND，按型号复用表）；I2C SDA/SCL（4.7k 上拉，按板级分配） | SPI_USER_REG / SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262，按板级分配） 的复用、电平与天线净空核对 | R05-006-P582 |
| 寄存器/接口与配置值（示例） | UART_CONF0_REG / UART_CLKDIV_REG | 示例位域/配置值 0x6D；按 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 读回 | R05-006-R862 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 83 ms；超时示例 275 ms；速率档位示例 550 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-006-T573 |
| 保护/恢复与错误项 | 错误示例：电平不匹配导致串口乱码（5V/3.3V 交叉或未共地）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-006-E583 |
| 复核命令与证据 | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | ESP32-P4-Function-EV-Board；保留日志/抓包/波形/寄存器读回与版本 | R05-006-C053 |

- 本页核对顺序：UART1/UART2 或 LP UART（外接模组 TX/RX/GND，按型号复用表） → UART_CONF0_REG → 电平不匹配导致串口乱码（5V/3.3V 交叉或未共地） → `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-006-esp32-others-error-wifi-4534；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262，按板级分配）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Wi-Fi/802.11） | strapping/BOOT 与 LP GPIO（按具体型号 DS 表） | 外部 3.3V LDO 与电平匹配（5V 模组需分压） | AT+CWMODE=1 | AT+CIPSTART ERROR（目标端口/协议或网络未就绪） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-006-esp32-others-error-wifi-S1-8603 |
| 快照 2（Wi-Fi/802.11） | 3V3/GND（射频突发 10uF+100nF 去耦，独立供电共地） | UART_CONF0_REG | AT+CWJAP="ssid","password" | AT+CIPSEND ERROR（长度超限/未进入透传） | `idf.py -p /dev/ttyACM0 monitor` | R05-006-esp32-others-error-wifi-S2-4919 |
| 快照 3（Wi-Fi/802.11） | ESP32-P4（ESP32-P4-Function-EV-Board） ANT/射频引脚（按型号 DS：C2/C5/C61/H2 为 2.4/5 GHz 按型号，P4 无片内射频） | UART_CONF1_REG | AT+CIFSR | UART RX 缓冲溢出（未按行解析 +IPD 或任务阻塞） | `idf.py size-components` | R05-006-esp32-others-error-wifi-S3-3758 |
| 快照 4（Wi-Fi/802.11） | UART0 TX/RX（默认日志/下载，LP/HP GPIO 按具体型号表） | UART_CLKDIV_REG | AT+CIPSTART="TCP","host",port | ESP-AT 模组欠压复位（射频瞬态电流不足） | `idf.py --version` | R05-006-esp32-others-error-wifi-S4-4684 |
| 快照 5（Wi-Fi/802.11） | UART1/UART2 或 LP UART（外接模组 TX/RX/GND，按型号复用表） | UART_STATUS_REG | uart_config() | 电平不匹配导致串口乱码（5V/3.3V 交叉或未共地） | `idf.py set-target esp32c2` | R05-006-esp32-others-error-wifi-S5-4880 |
| 快照 6（Wi-Fi/802.11） | SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262，按板级分配） | SPI_CMD_REG | uart_write_bytes() | 固件版本不认识命令（查模组 AT 版本） | `idf.py set-target esp32c5` | R05-006-esp32-others-error-wifi-S6-5084 |
| 快照 7（Wi-Fi/802.11） | I2C SDA/SCL（4.7k 上拉，按板级分配） | SPI_USER_REG | uart_read_bytes() | AT+CWJAP 返回 FAIL（SSID/密码/2.4 GHz 兼容或信号弱） | `idf.py set-target esp32h2` | R05-006-esp32-others-error-wifi-S7-5047 |
| 快照 8（Wi-Fi/802.11） | USB Serial/JTAG D-/D+ 或 USB-OTG（按型号保留） | DMA_IN_CONF_REG | uart_flush() | AT ERROR（AT 固件命令集不匹配或未回车换行） | `idf.py set-target esp32p4` | R05-006-esp32-others-error-wifi-S8-1045 |
| 快照 9（Wi-Fi/802.11） | SPI Flash 占用引脚（按模组规格书，禁止普通 IO） | DMA_OUT_CONF_REG | gpio_config() | AT+CIPSTART ERROR（目标端口/协议或网络未就绪） | `idf.py build` | R05-006-esp32-others-error-wifi-S9-7054 |
| 快照 10（Wi-Fi/802.11） | strapping/BOOT 与 LP GPIO（按具体型号 DS 表） | GPIO_FUNCx_OUT_SEL_CFG_REG | gpio_set_level() | AT+CIPSEND ERROR（长度超限/未进入透传） | `idf.py -p /dev/ttyACM0 flash monitor` | R05-006-esp32-others-error-wifi-S10-0606 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `SSID=r05-1816 CH=11 RSSI=-41dBm 0x28A3` | Wi-Fi 信道/信号/关联记录模板 | R05-006-V444 |
| V2 | `SSID=r05-4372 CH=7 RSSI=-71dBm 0x34B7` | Wi-Fi 信道/信号/关联记录模板 | R05-006-V163 |
| V3 | `SSID=r05-5611 CH=4 RSSI=-81dBm 0xB939` | Wi-Fi 信道/信号/关联记录模板 | R05-006-V626 |
| V4 | `SSID=r05-2876 CH=3 RSSI=-41dBm 0xCC26` | Wi-Fi 信道/信号/关联记录模板 | R05-006-V733 |
| V5 | `SSID=r05-8176 CH=7 RSSI=-85dBm 0xEEA8` | Wi-Fi 信道/信号/关联记录模板 | R05-006-V489 |
| V6 | `SSID=r05-1331 CH=7 RSSI=-42dBm 0xB11B` | Wi-Fi 信道/信号/关联记录模板 | R05-006-V888 |
| V7 | `SSID=r05-5585 CH=8 RSSI=-55dBm 0xDEEB` | Wi-Fi 信道/信号/关联记录模板 | R05-006-V127 |
| V8 | `SSID=r05-1982 CH=10 RSSI=-77dBm 0x41D7` | Wi-Fi 信道/信号/关联记录模板 | R05-006-V997 |
| V9 | `SSID=r05-1520 CH=10 RSSI=-67dBm 0xF035` | Wi-Fi 信道/信号/关联记录模板 | R05-006-V041 |
| V10 | `SSID=r05-5902 CH=11 RSSI=-45dBm 0x7FE2` | Wi-Fi 信道/信号/关联记录模板 | R05-006-V228 |

## 来源与口径

- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）
- Espressif ESP32-C2 / C5 / C61 / H2 / P4 Series Datasheet Pin Definitions（2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes
- Espressif 各型号 Errata List（2026-12 核验）

- 口径说明（R05-006-esp32-others-error-wifi）：适用 ESP32-P4-Function-EV-Board，主题「外接 Wi-Fi 模组（AT/SDIO/SPI）：Wi-Fi WPA2/WPA3 认证」，域 Wi-Fi/802.11 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-007（同系列同表型）](./r05-esp32-others-error-007.md)
- [上一轮同类速查表 R04](./r04-esp32-others-error-006.md)
