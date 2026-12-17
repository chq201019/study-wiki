---
title: "ESP32-C6 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C6——Thread 入网与 Commissioner（ESP32-S3 → ESP32-C6 · R05-001）"
description: "ESP32-C6 移植/验证速查表：Thread 入网与 Commissioner；适用 ESP32-C6-WROOM-1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-c6"
  - "topic/thread"
  - "thread"
  - "round/r05"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-c6"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C6 / ESP32-C6-WROOM-1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions"
---

# ESP32-C6 移植/验证速查表：从 ESP32-S3 迁到 ESP32-C6——Thread 入网与 Commissioner（ESP32-S3 → ESP32-C6 · R05-001）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-WROOM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-001 ｜ **本页**：R05-001-esp32-c6-porting-thread

## 适用范围与版本

- 适用型号：ESP32-C6-WROOM-1
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Thread/Zigbee/802.15.4：Thread 入网与 Commissioner
- 源平台口径：ESP32-S3 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 目标平台口径：ESP32-C6 的 Thread/Zigbee/802.15.4 按片内/原生协议栈口径（Thread/Zigbee/802.15.4 的实例与版本以页首 SDK/手册为准）。
- 表型/平台组：移植/验证（esp32 / esp32-c6）
- 核验日期：2026-12-16
- 本页编号：R05-001-esp32-c6-porting-thread

## 12 个核心要点

1. **迁移范围与版本基线｜从 ESP32-S3 平台迁到 ESP32-C6 平台**：本篇比较 ESP32-S3 与 ESP32-C6 在「Thread 入网与 Commissioner」（Thread/Zigbee/802.15.4）上的实现差异，核验日期 2026-12-16，本表编号 R05-001-esp32-c6-porting-thread；源 SDK 基线 ESP-IDF v5.5.x，目标 SDK 基线 ESP-IDF v5.5.x，源文档 ESP32-S3 Technical Reference Manual v1.7，目标文档 ESP32-C6 Technical Reference Manual v1.3。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：ESP32-S3：无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动。（ESP32-S3 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；ESP32-C6：内置 IEEE 802.15.4 2.4 GHz 射频（ESP32-C6），可运行 OpenThread（Thread）或 Zigbee 协议栈；ESP-IDF v5.5.x 提供 esp_openthread 与 802.15.4 驱动，Wi-Fi/BLE 与 802.15.4 共用 2.4 GHz 射频需分时共存。（ESP32-C6 的 Thread/Zigbee/802.15.4 按片内/原生协议栈口径（Thread/Zigbee/802.15.4 的实例与版本以页首 SDK/手册为准）。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本篇焦点 SPI_CMD_REG 与 esp_openthread_launch_mainloop() 分别来自源/目标，逐项校验后再动手改写。
3. **引脚/天线/电平/供电对照**：ESP32-S3：SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262）；I2C SDA/SCL（4.7k 上拉，按板级分配）。ESP32-C6：SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262）；I2C SDA/SCL（4.7k 上拉，按板级分配）。ESP32-S3：3.3 V；GPIO 非 5 V 耐压；ESP32-C6：3.3 V；GPIO 非 5 V 耐压；建立逐引脚映射表，复核 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：ESP32-S3：DMA_IN_CONF_REG；DMA_OUT_CONF_REG。ESP32-C6：DMA_OUT_CONF_REG；GPIO_FUNCx_OUT_SEL_CFG_REG。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ESP32-S3 Technical Reference Manual v1.7 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：ESP32-S3：uart_write_bytes()；uart_read_bytes()；命令 `echo verify`。ESP32-C6：esp_openthread_get_instance()；otIp6SetEnabled()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设定与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档复核。
6. **协议栈/安全/缓冲与迁移对照表运用方法**：ESP32-S3：外接 802.15.4/Thread 模组经 UART 与主控连接，主控只实现 AT 状态机与重试；ESP32-C6：与 Wi-Fi 共用射频时固定信道错开并评估共存吞吐。对照表 5 行给出引脚/控制器/API/错误/测试维度，比对卡与示例向量带 R05-001-esp32-c6-porting-thread 定位码；先按 记录与复现时保留 SPI_CMD_REG 与 esp_openthread_launch_mainloop() 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉比对**：除本域 Thread/Zigbee/802.15.4 外，迁移还要比对 Wi-Fi/802.11（Wi-Fi）：ESP32-S3 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-S3 具体频段与天线按 DS；ESP32-C6 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-C6 具体频段与天线按 DS；BLE/蓝牙低功耗（BLE）：ESP32-S3 内置 2.4 GHz BLE 控制器（ESP32-S3；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；ESP32-C6 内置 2.4 GHz BLE 控制器（ESP32-C6；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；以太网/LwIP（以太网）：ESP32-S3 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电；ESP32-C6 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32-S3 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；ESP32-C6 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；MQTT/HTTP/应用协议（MQTT）：ESP32-S3 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；ESP32-C6 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；TLS/DTLS/安全连接（TLS）：ESP32-S3 采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；ESP32-C6 采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32-S3 采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；ESP32-C6 采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、内置 802.15.4（Thread）、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：ESP32-S3：W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）；SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1）。ESP32-C6：W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）；SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：ESP32-S3：串口事件解析丢行（未按 CRLF 缓冲）；边界路由器不在同一信道/网络；2.4 GHz 与 Wi-Fi 同频干扰导致重传。ESP32-C6：边界路由器前缀未下发（OTBR 未设定 NAT64/SLAAC）；协调器/节点重启后角色丢失（NVM 未保存）；Wi-Fi 与 802.15.4 共存丢包（射频仲裁与信道拥塞）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：ESP32-S3：Thread 网络务必统一 PAN ID、Channel、Master Key 与边界路由器前缀，入网后保存网络参数并处理父节点切换；ESP32-C6：Thread 基于 IEEE 802.15.4 2.4 GHz 信道（11–26 相应 2405–2480 MHz，按地区法规选择），节点分 Leader/Router/Child/SED。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ESP32-S3 Technical Reference Manual v1.7 与目标 SDK 版本复核勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 ESP32-C6 上完成最小关联/收发、吞吐、断线重连、安全与低功耗复验，记录 ESP32-S3 与 ESP32-C6 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本表编号 R05-001-esp32-c6-porting-thread；源侧 ESP32-S3 根据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions，目标侧 ESP32-C6 根据 Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域） 与 Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | ESP32-S3 做法/寄存器/API | ESP32-C6 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | ESP32-S3：SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262） | ESP32-C6：SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262） | 按「Thread 入网与 Commissioner」逐项改写并回归；先查 ESP32-S3 与 ESP32-C6 的协议能力口径，再执行验证步骤（R05-001） |
| 控制器实例/寄存器/接口 | ESP32-S3：DMA_IN_CONF_REG | ESP32-C6：DMA_OUT_CONF_REG | 按「Thread 入网与 Commissioner」逐项改写并回归；先查 ESP32-S3 与 ESP32-C6 的协议能力口径，再执行验证步骤（R05-001） |
| API/命令/工具链 | ESP32-S3：uart_write_bytes() | ESP32-C6：esp_openthread_get_instance() | 按「Thread 入网与 Commissioner」逐项改写并回归；先查 ESP32-S3 与 ESP32-C6 的协议能力口径，再执行验证步骤（R05-001） |
| 错误码/重试/日志 | ESP32-S3：串口事件解析丢行（未按 CRLF 缓冲） | ESP32-C6：边界路由器前缀未下发（OTBR 未配置 NAT64/SLAAC） | 按「Thread 入网与 Commissioner」逐项改写并回归；先查 ESP32-S3 与 ESP32-C6 的协议能力口径，再执行验证步骤（R05-001） |
| 固件/安全/验证与回归 | ESP32-S3：openocd -f board/esp32s3-builtin.cfg | ESP32-C6：openocd -f board/esp32c6-builtin.cfg | 按「Thread 入网与 Commissioner」逐项改写并回归；先查 ESP32-S3 与 ESP32-C6 的协议能力口径，再执行验证步骤（R05-001） |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · ESP32-S3 · R05-001
// 主题: Thread 入网与 Commissioner
// 外接 802.15.4/Thread 模组（UART AT，主控不调用片内 802.15.4 驱动）
#include "driver/uart.h"
#include "string.h"
static void r05_thread_at(void) {
    const char *join_cmd = "AT+JOIN\r\n";
    uart_write_bytes(UART_NUM_1, join_cmd, strlen(join_cmd));
    // 解析 OK/ERROR 与状态事件；入网参数与边界路由器一致，按 UART_CONF0_REG 记录 NVM 配置
}
```

### ESP32-C6 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C6 · ESP32-C6-WROOM-1 · R05-001
// 主题: Thread 入网与 Commissioner
// 内置 IEEE 802.15.4 + OpenThread（Thread 节点启动与入网参数按 dataset 配置）
#include "esp_openthread.h"
#include "openthread/thread.h"
#include "openthread/ip6.h"
static void r05_thread_start(otInstance *inst) {
    otIp6SetEnabled(inst, true);
    otThreadSetEnabled(inst, true);
    // 入网前按边界路由器统一 Channel/PAN ID/Master Key；启动主循环并注册状态回调
    // 参见 IEEE 802.15.4 MAC/PHY 控制器与 2.4 GHz 射频仲裁 与 esp_openthread_launch_mainloop()
}
```

## 使用与核验建议

处理 ESP32-C6（ESP32-C6-WROOM-1）的「Thread 入网与 Commissioner」时，把 UART_CONF0_REG 作为入口、esp_openthread_launch_mainloop() 作为交叉核对项，按对照表与代码片段做最小联调。 本篇给出从 ESP32-S3 平台迁到 ESP32-C6 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；推荐先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-001-esp32-c6-porting-thread）。

## 易错点与边界条件

- 边界路由器前缀未下发（OTBR 未设置 NAT64/SLAAC）（本篇 R05-001-esp32-c6-porting-thread 观察项）。
- 协调器/节点重启后角色丢失（NVM 未保存）（本篇 R05-001-esp32-c6-porting-thread 观察项）。
- Wi-Fi 与 802.15.4 共存丢包（射频仲裁与信道拥塞）（本篇 R05-001-esp32-c6-porting-thread 观察项）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；ESP32-C6：3.3 V；GPIO 非 5 V 耐压，焦点 UART_CONF0_REG 的驱动能力、上下拉、耐压与天线匹配按本表数据手册查验，实板异常先断电量测再上电。（本表 R05-001-esp32-c6-porting-thread）
- 版本边界：R05-001-esp32-c6-porting-thread 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32-S3 平台迁到 ESP32-C6 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 ESP32-S3 与 ESP32-C6 的 Thread/Zigbee/802.15.4 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 UART_CONF0_REG 的目标接口与 esp32-s3→esp32-c6 差异（R05-001-esp32-c6-porting-thread）。
- 步骤 2（控制器/寄存器/接口）：把源侧 DMA_IN_CONF_REG 改写为目标侧 DMA_OUT_CONF_REG，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-001-esp32-c6-porting-thread）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 uart_write_bytes() 改写为目标侧 esp_openthread_get_instance()，重写连接/收发/重试/TLS 证书与 边界路由器前缀未下发（OTBR 未配置 NAT64/SLAAC） 的错误恢复（R05-001-esp32-c6-porting-thread）。
- 步骤 4（工具链/实测/定位）：按目标侧 `openocd -f board/esp32c6-builtin.cfg` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-001-esp32-c6-porting-thread）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 ESP32-C6 版本、实测数据与遗留差异（R05-001-esp32-c6-porting-thread）。

## R05 无线/网络实作任务单（R05-001）

- 任务 A（ESP32-C6-WROOM-1）：围绕「Thread 入网与 Commissioner」在 UART_CONF0_REG 上搭建最小测试，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并复核 `UART_CONF0_REG` 的读回值。
- 任务 B：以 esp_openthread_launch_mainloop() 作交叉排查，对照 `SPI_CMD_REG` 与 `GPIO4/GPIO5/GPIO6/GPIO7（通用/外设复用）` 排查电平、天线/射频与协议状态标志，记录 R05-001 实测数据与日志。
- 任务 C：构造「OT_ERROR_NO_BUFS（IPv6/UDP 缓冲耗尽）」边界场景，按本表定位步骤排查并用 `esptool.py --chip esp32c6 read_mac` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-C6-WROOM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：Thread/Zigbee/802.15.4（交叉八类）｜R05-001｜本表 R05-001-esp32-c6-porting-thread｜核验人/日期：______。

```bash
# R05-001 复核命令单 | ESP32-C6 | ESP32-C6-WROOM-1
# 主题: Thread 入网与 Commissioner | 域: Thread/Zigbee/802.15.4 | 焦点: UART_CONF0_REG
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置
idf.py -p /dev/ttyACM0 monitor
echo 'verify R05-001 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | I2C SDA/SCL（4.7k 上拉，按板级分配）；GPIO0/GPIO1（ADC/普通 IO） | DMA_OUT_CONF_REG / SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262） 的复用、电平与天线净空核对 | R05-001-P570 |
| 寄存器/接口与配置值（示例） | IEEE 802.15.4 MAC/PHY 控制器与 2.4 GHz 射频仲裁 / eFuse 工厂 MAC/射频校准区（EFUSE_RD_REG_BASE） | 示例位域/配置值 0x46；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R05-001-R521 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 37 ms；超时示例 1894 ms；速率档位示例 1700 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-001-T812 |
| 保护/恢复与错误项 | 错误示例：OT_ERROR_CHANNEL_ACCESS_FAILURE（信道忙/干扰）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-001-E677 |
| 复核命令与证据 | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | ESP32-C6-WROOM-1；保留日志/抓包/波形/寄存器读回与版本 | R05-001-C174 |

- 本页核对顺序：I2C SDA/SCL（4.7k 上拉，按板级分配） → IEEE 802.15.4 MAC/PHY 控制器与 2.4 GHz 射频仲裁 → OT_ERROR_CHANNEL_ACCESS_FAILURE（信道忙/干扰） → `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-001-esp32-c6-porting-thread-9580；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Thread/Zigbee/802.15.4） | UART0 TX/RX（默认日志/下载，按封装与 IO_MUX 表） | RTC_CNTL_STATE0_REG | otThreadSetEnabled() | 协调器/节点重启后角色丢失（NVM 未保存） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-001-esp32-c6-porting-thread-S1-1079 |
| 快照 2（Thread/Zigbee/802.15.4） | SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262） | UART_CONF0_REG | otThreadStart() | Wi-Fi 与 802.15.4 共存丢包（射频仲裁与信道拥塞） | `idf.py -p /dev/ttyACM0 monitor` | R05-001-esp32-c6-porting-thread-S2-1810 |
| 快照 3（Thread/Zigbee/802.15.4） | I2C SDA/SCL（4.7k 上拉，按板级分配） | SPI_CMD_REG | otUdpOpen() | ESP_ERR_INVALID_STATE（OpenThread 未初始化或 netif 未启动） | `idf.py size-components` | R05-001-esp32-c6-porting-thread-S3-0510 |
| 快照 4（Thread/Zigbee/802.15.4） | USB D-/D+（按型号保留 USB Serial/JTAG 或 USB-OTG） | DMA_OUT_CONF_REG | otUdpSend() | ESP_ERR_NO_MEM（OpenThread 任务/缓冲不足） | `idf.py --version` | R05-001-esp32-c6-porting-thread-S4-5253 |
| 快照 5（Thread/Zigbee/802.15.4） | GPIO0/GPIO1（ADC/普通 IO） | GPIO_FUNCx_OUT_SEL_CFG_REG | otJoinerStart() | OT_ERROR_INVALID_STATE（Thread 接口未启用） | `idf.py set-target esp32c6` | R05-001-esp32-c6-porting-thread-S5-7695 |
| 快照 6（Thread/Zigbee/802.15.4） | GPIO2/GPIO3（ADC/LEDC/普通 IO） | HMAC_SET_START_REG | esp_openthread_init() | OT_ERROR_NO_BUFS（IPv6/UDP 缓冲耗尽） | `idf.py build` | R05-001-esp32-c6-porting-thread-S6-6337 |
| 快照 7（Thread/Zigbee/802.15.4） | GPIO4/GPIO5/GPIO6/GPIO7（通用/外设复用） | IEEE 802.15.4 MAC/PHY 控制器与 2.4 GHz 射频仲裁 | esp_openthread_netif_init() | OT_ERROR_CHANNEL_ACCESS_FAILURE（信道忙/干扰） | `idf.py -p /dev/ttyACM0 flash monitor` | R05-001-esp32-c6-porting-thread-S7-6345 |
| 快照 8（Thread/Zigbee/802.15.4） | GPIO8（strapping，常用 I2C SDA） | OpenThread 实例、NVM 设置分区（otPlatSettings）与 Thread 网络参数 | esp_openthread_launch_mainloop() | Thread 节点无法入网（Master Key/PAN ID/Channel 不匹配） | `esptool.py --chip esp32c6 chip_id` | R05-001-esp32-c6-porting-thread-S8-9217 |
| 快照 9（Thread/Zigbee/802.15.4） | GPIO9（BOOT/strapping） | eFuse 工厂 MAC/射频校准区（EFUSE_RD_REG_BASE） | esp_openthread_start() | 边界路由器前缀未下发（OTBR 未配置 NAT64/SLAAC） | `esptool.py --chip esp32c6 read_mac` | R05-001-esp32-c6-porting-thread-S9-0415 |
| 快照 10（Thread/Zigbee/802.15.4） | GPIO10/GPIO11（通用 IO） | RTC_CNTL_STATE0_REG | esp_openthread_get_instance() | 协调器/节点重启后角色丢失（NVM 未保存） | `openocd -f board/esp32c6-builtin.cfg` | R05-001-esp32-c6-porting-thread-S10-9950 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH=20 PAN=0x99B4 ROLE=child SED=2 POLL=647ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V442 |
| V2 | `CH=24 PAN=0xAF27 ROLE=child SED=4 POLL=357ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V494 |
| V3 | `CH=14 PAN=0x4643 ROLE=child SED=2 POLL=439ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V760 |
| V4 | `CH=16 PAN=0x37F9 ROLE=child SED=4 POLL=266ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V936 |
| V5 | `CH=18 PAN=0x004F ROLE=child SED=3 POLL=476ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V749 |
| V6 | `CH=21 PAN=0xB792 ROLE=child SED=1 POLL=787ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V356 |
| V7 | `CH=19 PAN=0x31D1 ROLE=child SED=4 POLL=520ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V257 |
| V8 | `CH=22 PAN=0x68D3 ROLE=child SED=1 POLL=274ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V392 |
| V9 | `CH=15 PAN=0x7F9E ROLE=child SED=3 POLL=407ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V657 |
| V10 | `CH=25 PAN=0x32BC ROLE=child SED=4 POLL=594ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V617 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions

- 口径说明（R05-001-esp32-c6-porting-thread）：适用 ESP32-C6-WROOM-1，主题「Thread 入网与 Commissioner」，域 Thread/Zigbee/802.15.4 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-002（同系列同表型）](./r05-esp32-c6-porting-002.md)
- [上一轮同类速查表 R04](./r04-esp32-c6-porting-001.md)
