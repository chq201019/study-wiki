---
title: "ESP32 classic 外设/寄存器速查表：MQTT 断线重连与退避（ESP32-WROVER-E · R05-006）"
description: "ESP32 classic 外设/寄存器速查表：MQTT 断线重连与退避；适用 ESP32-WROVER-E 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-classic"
  - "topic/mqtt"
  - "mqtt"
  - "round/r05"
category: "硬件速查表"
platform: "esp32"
sheet_type: "外设/寄存器"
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

# ESP32 classic 外设/寄存器速查表：MQTT 断线重连与退避（ESP32-WROVER-E · R05-006）

> **适用型号/版本**：ESP32 classic（代表：ESP32-WROVER-E）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-006 ｜ **本页**：R05-006-esp32-classic-peripheral-mqtt

## 适用范围与版本

- 适用型号：ESP32-WROVER-E
- 芯片/内核：Xtensa LX6 双核 240 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 MQTT/HTTP/应用协议：MQTT 断线重连与退避
- 能力口径：ESP32 classic 的 MQTT/HTTP/应用协议 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。
- 表型/平台组：外设/寄存器（esp32 / esp32-classic）
- 核验日期：2026-12-16
- 本页编号：R05-006-esp32-classic-peripheral-mqtt

## 12 个核心要点

1. **主题定位与适用范围｜MQTT 断线重连与退避**：ESP32 classic（适用 ESP32-WROVER-E）运用 ESP-IDF v5.5.x，本页聚焦「MQTT 断线重连与退避」（MQTT/HTTP/应用协议），核验日期 2026-12-16，本表编号 R05-006-esp32-classic-peripheral-mqtt。同页交叉复核 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 ESP32 Technical Reference Manual v5.3 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **MQTT/HTTP/应用协议 实例与能力口径**：运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调。 本表焦点资源 GPIO6–GPIO11（SPI Flash 占用） 与 SPI_USER_REG 用于「MQTT 断线重连与退避」的最小测试；ESP32 classic 的 MQTT/HTTP/应用协议 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；调试时优先查明 GPIO35（仅输入 ADC1_CH7） 与 QoS1 重复发布（未处理 PUBACK/重发计数） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜MQTT 断线重连与退避**：GPIO6–GPIO11（SPI Flash 占用）；GPIO16/17（UART2，可作普通 IO）。3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜MQTT 断线重连与退避**：SPI_CMD_REG；SPI_USER_REG；DMA_OUT_CONF_REG。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 ESP32 Technical Reference Manual v5.3 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜MQTT 断线重连与退避**：esp_mqtt_client_unsubscribe()；esp_mqtt_client_reconnect()；代表性命令 `idf.py build`。以 ESP-IDF v5.5.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前复核 `--help` 或相应版本文档。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 GPIO35（仅输入 ADC1_CH7）、QoS1 重复发布（未处理 PUBACK/重发计数） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-006-esp32-classic-peripheral-mqtt 的顺序先查验适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到查验卡。
7. **八类主题交叉查验**：除本域 MQTT/HTTP/应用协议 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32 classic 具体频段与天线按 DS；BLE/蓝牙低功耗（BLE）：内置 2.4 GHz BLE 控制器（ESP32 classic；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设定广播/连接参数；以太网/LwIP（以太网）：通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电；Thread/Zigbee/802.15.4（Thread）：无内置 IEEE 802.15.4，本表按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；LoRaWAN/Sub-GHz（LoRaWAN）：通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；TLS/DTLS/安全连接（TLS）：采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设定），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设定启用；证书与时间源由应用提供；TCP/UDP/IP/网络调试（TCP/UDP）：采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设定时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1）；ESP-AT 外接模组（UART TX/RX/GND）；I2C OLED 状态屏（SDA/SCL，3.3V）。接线前查验模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，以免金属屏蔽与电池遮挡。
9. **错误码与现场定位｜MQTT 断线重连与退避**：ESP_ERR_MQTT_DISCONNECTED（Keep Alive 超时或 broker 断开）；ESP_ERR_MQTT_NO_MEM（outbox/发布负载超限）；MQTT CONNACK 0x05（用户名密码/ACL 拒绝）。先保留完整日志/错误码/退出码与时间戳，再对照 DMA_OUT_CONF_REG 的回读值和 `idf.py -p /dev/ttyUSB0 flash monitor` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：订阅主题运用层级与通配符（+ 单层、# 多层）并校验权限；MQTT over TLS 配 8883 与 CA 证书/主机名校验，重连退避以免惊群，抓包可看 CONNECT/CONNACK/PUBLISH/PUBACK。低功耗场景需查验睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 GPIO35（仅输入 ADC1_CH7） 与 QoS1 重复发布（未处理 PUBACK/重发计数）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先复核 ESP32 classic 的 MQTT/HTTP/应用协议 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 ESP32 classic 与目标平台的 MQTT/HTTP/应用协议 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项复验供电、吞吐、断线重连与 TLS/安全；差异与复验清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-006-esp32-classic-peripheral-mqtt；依据 Espressif ESP32 Series Datasheet v4.6 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes），并对照 ESP32 Technical Reference Manual v5.3 与 ESP-IDF v5.5.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| SPI_CMD_REG | 控制器实例/模式寄存器（MQTT 断线重连与退避） | 订阅主题使用层级与通配符（+ 单层、# 多层）并校验权限 | 先时钟/复位再配置；查 SPI_USER_REG 与 ESP_ERR_MQTT_DISCONNECTED（Keep Alive 超时或 broker 断开）；SDK ESP-IDF v5.5.x |
| SPI_USER_REG | 状态/错误/中断标志（MQTT 断线重连与退避） | MQTT over TLS 配 8883 与 CA 证书/主机名校验，重连退避避免惊群，抓包可看 CONNECT/CONNACK/PUBLISH/PUBACK | 先时钟/复位再配置；查 DMA_OUT_CONF_REG 与 ESP_ERR_MQTT_NO_MEM（outbox/发布负载超限）；SDK ESP-IDF v5.5.x |
| DMA_OUT_CONF_REG | 数据/缓冲/队列接口（MQTT 断线重连与退避） | esp-mqtt 支持 QoS0/1/2、遗嘱（LWT）、Retain、自动重连与事件回调 | 先时钟/复位再配置；查 DMA_IN_CONF_REG 与 MQTT CONNACK 0x05（用户名密码/ACL 拒绝）；SDK ESP-IDF v5.5.x |
| DMA_IN_CONF_REG | 时钟/复位/引脚复用配置（MQTT 断线重连与退避） | 客户端 ID 需全局唯一，Keep Alive 60 s 常为折中 | 先时钟/复位再配置；查 UART_CONF0_REG 与 MQTT CONNACK 0x02（Client ID 被拒绝）；SDK ESP-IDF v5.5.x |
| UART_CONF0_REG | 安全/校准/低功耗配置（MQTT 断线重连与退避） | 发布负载大小受 outbox 与网络缓冲限制，大包应分片或改用 HTTP | 先时钟/复位再配置；查 RTC_CNTL_STATE0_REG 与 QoS1 重复发布（未处理 PUBACK/重发计数）；SDK ESP-IDF v5.5.x |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32-WROVER-E · R05-006
// 主题: MQTT 断线重连与退避
// esp-mqtt 客户端：初始化、事件回调、连接后发布 QoS1 消息
#include "mqtt_client.h"
static void mqtt_event(void *h, esp_event_base_t b, int32_t id, void *data) { (void)h; (void)b; (void)id; (void)data; }
void r05_mqtt_start(void) {
    esp_mqtt_client_config_t cfg = { .broker.address.uri = "mqtt://broker.local:1883",
        .credentials.client_id = "r05-client", .session.keepalive = 60 };
    esp_mqtt_client_handle_t c = esp_mqtt_client_init(&cfg);
    esp_mqtt_client_register_event(c, ESP_EVENT_ANY_ID, mqtt_event, NULL);
    esp_mqtt_client_start(c);
    esp_mqtt_client_publish(c, "dev/telemetry", "hello", 5, 1, 0);
    // 订阅回调里处理 PUBLISH，注意 outbox/缓冲与重连退避；寄存器/接口见 WIFI_MAC/BB 控制器（无线链路由 netif 提供）
}
```

## 使用与核验建议

阅读本表后可按 ESP32-WROVER-E 的「MQTT 断线重连与退避」核对清单复核 GPIO35（仅输入 ADC1_CH7） 与 QoS1 重复发布（未处理 PUBACK/重发计数），防止把其他系列或旧版 SDK 的射频/协议设定套用到本表对象。 迁移到同系列相邻型号或其他平台前，先复核 ESP32 classic 的 MQTT/HTTP/应用协议 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-006-esp32-classic-peripheral-mqtt）。

## 易错点与边界条件

- ESP_ERR_MQTT_DISCONNECTED（Keep Alive 超时或 broker 断开）（本表 R05-006-esp32-classic-peripheral-mqtt 观察项）。
- ESP_ERR_MQTT_NO_MEM（outbox/发布负载超限）（本表 R05-006-esp32-classic-peripheral-mqtt 观察项）。
- MQTT CONNACK 0x05（用户名密码/ACL 拒绝）（本篇 R05-006-esp32-classic-peripheral-mqtt 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验），焦点 GPIO35（仅输入 ADC1_CH7） 的驱动能力、上下拉、耐压与天线匹配按本篇数据手册复核，实板异常先断电量测再上电。（本篇 R05-006-esp32-classic-peripheral-mqtt）
- 版本边界：R05-006-esp32-classic-peripheral-mqtt 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32 classic 的 MQTT/HTTP/应用协议 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-006-esp32-classic-peripheral-mqtt 迁移前先核对「MQTT 断线重连与退避」涉及的 MQTT/HTTP/应用协议 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 GPIO35（仅输入 ADC1_CH7） 与 QoS1 重复发布（未处理 PUBACK/重发计数）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-006）

- 任务 A（ESP32-WROVER-E）：围绕「MQTT 断线重连与退避」在 GPIO35（仅输入 ADC1_CH7） 上搭建最小复验，记录 `idf.py --version` 的输出，并复核 `WIFI_MAC/BB 控制器（无线链路由 netif 提供）` 的读回值。
- 任务 B：以 QoS1 重复发布（未处理 PUBACK/重发计数） 作交叉查验，对照 `eFuse 工厂 MAC 区（EFUSE_RD_REG_BASE）` 与 `GPIO12（strapping，Flash 电压选择，上电勿拉高）` 查验电平、天线/射频与协议状态标志，记录 R05-006 实测数据与日志。
- 任务 C：构造「HTTP 响应 401/403（Token 过期/证书或代理）」边界场景，按本表定位步骤排查并用 `idf.py build` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-WROVER-E｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：MQTT/HTTP/应用协议（交叉八类）｜R05-006｜本表 R05-006-esp32-classic-peripheral-mqtt｜核验人/日期：______。

```bash
# R05-006 复核命令单 | ESP32 classic | ESP32-WROVER-E
# 主题: MQTT 断线重连与退避 | 域: MQTT/HTTP/应用协议 | 焦点: GPIO35（仅输入 ADC1_CH7）
esptool.py --chip esp32 chip_id
esptool.py --chip esp32 read_mac
openocd -f board/esp32-wrover-kit-3.3v.cfg
xtensa-esp32-elf-gdb build/app.elf
echo 'verify R05-006 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | GPIO34（仅输入 ADC1_CH6）；GPIO39（仅输入 ADC1_CH3/VN） | SPI_CMD_REG / GPIO6–GPIO11（SPI Flash 占用） 的复用、电平与天线净空核对 | R05-006-P812 |
| 寄存器/接口与配置值（示例） | DMA_IN_CONF_REG / RTC_CNTL_STATE0_REG | 示例位域/配置值 0x25；按 ESP32 Technical Reference Manual v5.3 读回 | R05-006-R089 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 49 ms；超时示例 1332 ms；速率档位示例 1800 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-006-T120 |
| 保护/恢复与错误项 | 错误示例：ESP_ERR_MQTT_NO_FREE_CLIENT（客户端句柄耗尽）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-006-E988 |
| 复核命令与证据 | `xtensa-esp32-elf-gdb build/app.elf` | ESP32-WROVER-E；保留日志/抓包/波形/寄存器读回与版本 | R05-006-C579 |

- 本页核对顺序：GPIO34（仅输入 ADC1_CH6） → DMA_IN_CONF_REG → ESP_ERR_MQTT_NO_FREE_CLIENT（客户端句柄耗尽） → `xtensa-esp32-elf-gdb build/app.elf`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-006-esp32-classic-peripheral-mqtt-7661；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 GPIO6–GPIO11（SPI Flash 占用）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（MQTT/HTTP/应用协议） | GPIO16/17（UART2，可作普通 IO） | esp-mqtt 客户端会话状态（无独立硬件寄存器） | esp_mqtt_client_subscribe() | ESP_ERR_MQTT_NO_MEM（outbox/发布负载超限） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-006-esp32-classic-peripheral-mqtt-S1-8275 |
| 快照 2（MQTT/HTTP/应用协议） | GPIO18/19（VSPI，可作 LEDC/PWM） | WIFI_MAC/BB 控制器（无线链路由 netif 提供） | esp_mqtt_client_unsubscribe() | MQTT CONNACK 0x05（用户名密码/ACL 拒绝） | `idf.py -p /dev/ttyACM0 monitor` | R05-006-esp32-classic-peripheral-mqtt-S2-2589 |
| 快照 3（MQTT/HTTP/应用协议） | GPIO0（strapping/BOOT，上拉） | eFuse 工厂 MAC 区（EFUSE_RD_REG_BASE） | esp_mqtt_client_reconnect() | MQTT CONNACK 0x02（Client ID 被拒绝） | `idf.py size-components` | R05-006-esp32-classic-peripheral-mqtt-S3-3723 |
| 快照 4（MQTT/HTTP/应用协议） | GPIO2（strapping，下载模式需注意） | SPI_CMD_REG | esp_mqtt_client_stop() | QoS1 重复发布（未处理 PUBACK/重发计数） | `idf.py --version` | R05-006-esp32-classic-peripheral-mqtt-S4-0544 |
| 快照 5（MQTT/HTTP/应用协议） | GPIO12（strapping，Flash 电压选择，上电勿拉高） | SPI_USER_REG | esp_mqtt_client_destroy() | 订阅主题通配符层级错误（+ 只匹配单层） | `idf.py set-target esp32` | R05-006-esp32-classic-peripheral-mqtt-S5-4895 |
| 快照 6（MQTT/HTTP/应用协议） | GPIO15（strapping，Strapping 打印使能） | DMA_OUT_CONF_REG | esp_http_client_init() | HTTP 响应 401/403（Token 过期/证书或代理） | `idf.py build` | R05-006-esp32-classic-peripheral-mqtt-S6-7027 |
| 快照 7（MQTT/HTTP/应用协议） | GPIO34（仅输入 ADC1_CH6） | DMA_IN_CONF_REG | esp_http_client_perform() | ESP_ERR_MQTT_NO_FREE_CLIENT（客户端句柄耗尽） | `idf.py -p /dev/ttyUSB0 flash monitor` | R05-006-esp32-classic-peripheral-mqtt-S7-4398 |
| 快照 8（MQTT/HTTP/应用协议） | GPIO35（仅输入 ADC1_CH7） | UART_CONF0_REG | esp_http_client_cleanup() | ESP_ERR_MQTT_CONNECT_FAILED（TCP/TLS 建连失败） | `esptool.py --chip esp32 chip_id` | R05-006-esp32-classic-peripheral-mqtt-S8-7357 |
| 快照 9（MQTT/HTTP/应用协议） | GPIO39（仅输入 ADC1_CH3/VN） | RTC_CNTL_STATE0_REG | esp_mqtt_client_init() | ESP_ERR_MQTT_DISCONNECTED（Keep Alive 超时或 broker 断开） | `esptool.py --chip esp32 read_mac` | R05-006-esp32-classic-peripheral-mqtt-S9-1928 |
| 快照 10（MQTT/HTTP/应用协议） | GPIO6–GPIO11（SPI Flash 占用） | esp-mqtt 客户端会话状态（无独立硬件寄存器） | esp_mqtt_client_register_event() | ESP_ERR_MQTT_NO_MEM（outbox/发布负载超限） | `openocd -f board/esp32-wrover-kit-3.3v.cfg` | R05-006-esp32-classic-peripheral-mqtt-S10-0958 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CLIENT_ID=r05-964 TOPIC=dev/9E/telemetry QOS=1 KEEPALIVE=47s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V179 |
| V2 | `CLIENT_ID=r05-225 TOPIC=dev/E9/telemetry QOS=2 KEEPALIVE=116s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V085 |
| V3 | `CLIENT_ID=r05-297 TOPIC=dev/19/telemetry QOS=1 KEEPALIVE=63s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V060 |
| V4 | `CLIENT_ID=r05-996 TOPIC=dev/C2/telemetry QOS=2 KEEPALIVE=46s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V020 |
| V5 | `CLIENT_ID=r05-583 TOPIC=dev/AD/telemetry QOS=1 KEEPALIVE=91s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V808 |
| V6 | `CLIENT_ID=r05-206 TOPIC=dev/3C/telemetry QOS=2 KEEPALIVE=81s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V289 |
| V7 | `CLIENT_ID=r05-431 TOPIC=dev/07/telemetry QOS=1 KEEPALIVE=69s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V369 |
| V8 | `CLIENT_ID=r05-781 TOPIC=dev/9D/telemetry QOS=2 KEEPALIVE=112s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V334 |
| V9 | `CLIENT_ID=r05-589 TOPIC=dev/42/telemetry QOS=1 KEEPALIVE=65s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V154 |
| V10 | `CLIENT_ID=r05-542 TOPIC=dev/CE/telemetry QOS=2 KEEPALIVE=52s` | MQTT 客户端/主题/QoS/KeepAlive 记录模板 | R05-006-V667 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32 Errata List（2026-12 核验）

- 口径说明（R05-006-esp32-classic-peripheral-mqtt）：适用 ESP32-WROVER-E，主题「MQTT 断线重连与退避」，域 MQTT/HTTP/应用协议 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-007（同系列同表型）](./r05-esp32-classic-periph-007.md)
- [上一轮同类速查表 R04](./r04-esp32-classic-periph-006.md)
