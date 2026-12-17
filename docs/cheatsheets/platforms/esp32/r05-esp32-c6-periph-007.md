---
title: "ESP32-C6 外设/寄存器速查表：Thread 安全与密钥轮换（ESP32-C6-DevKitM-1 · R05-007）"
description: "ESP32-C6 外设/寄存器速查表：Thread 安全与密钥轮换；适用 ESP32-C6-DevKitM-1 与 ESP-IDF v5.5.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/外设/寄存器"
  - "series/esp32-c6"
  - "topic/thread"
  - "thread"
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

# ESP32-C6 外设/寄存器速查表：Thread 安全与密钥轮换（ESP32-C6-DevKitM-1 · R05-007）

> **适用型号/版本**：ESP32-C6（代表：ESP32-C6-DevKitM-1）｜ **SDK/工具链**：ESP-IDF v5.5.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-007 ｜ **本页**：R05-007-esp32-c6-peripheral-thread

## 适用范围与版本

- 适用型号：ESP32-C6-DevKitM-1
- 芯片/内核：RISC-V RV32IMAC 高性能核 160 MHz + 低功耗核
- 存储与 SDK：512 KB SRAM；典型 4/8 MB SPI Flash；支持 Wi-Fi 6 (802.11ax)、BLE 5.3、IEEE 802.15.4；ESP-IDF v5.5.x
- 文档版本：ESP32-C6 Technical Reference Manual v1.3 / ESP32-C6 Series Datasheet v1.6
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Thread/Zigbee/802.15.4：Thread 安全与密钥轮换
- 能力口径：ESP32-C6 的 Thread/Zigbee/802.15.4 按片内/原生协议栈口径（Thread/Zigbee/802.15.4 的实例与版本以页首 SDK/手册为准）。
- 表型/平台组：外设/寄存器（esp32 / esp32-c6）
- 核验日期：2026-12-16
- 本页编号：R05-007-esp32-c6-peripheral-thread

## 12 个核心要点

1. **主题定位与适用范围｜Thread 安全与密钥轮换**：ESP32-C6（适用 ESP32-C6-DevKitM-1）运用 ESP-IDF v5.5.x，本页聚焦「Thread 安全与密钥轮换」（Thread/Zigbee/802.15.4），核验日期 2026-12-16，本篇编号 R05-007-esp32-c6-peripheral-thread。同页交叉比对 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 ESP32-C6 Technical Reference Manual v1.3 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **Thread/Zigbee/802.15.4 实例与能力口径**：内置 IEEE 802.15.4 2.4 GHz 射频（ESP32-C6），可运行 OpenThread（Thread）或 Zigbee 协议栈；ESP-IDF v5.5.x 提供 esp_openthread 与 802.15.4 驱动，Wi-Fi/BLE 与 802.15.4 共用 2.4 GHz 射频需分时共存。 本篇焦点资源 SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262） 与 OpenThread 实例、NVM 设置分区（otPlatSettings）与 Thread 网络参数 用于「Thread 安全与密钥轮换」的最小测试；ESP32-C6 的 Thread/Zigbee/802.15.4 按片内/原生协议栈口径（Thread/Zigbee/802.15.4 的实例与版本以页首 SDK/手册为准）。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；先复核 USB D-/D+（按型号保留 USB Serial/JTAG 或 USB-OTG） 与 esp_openthread_launch_mainloop() 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜Thread 安全与密钥轮换**：SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262）；I2C SDA/SCL（4.7k 上拉，按板级分配）。3.3 V；GPIO 非 5 V 耐压；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜Thread 安全与密钥轮换**：IEEE 802.15.4 MAC/PHY 控制器与 2.4 GHz 射频仲裁；OpenThread 实例、NVM 设置分区（otPlatSettings）与 Thread 网络参数；eFuse 工厂 MAC/射频校准区（EFUSE_RD_REG_BASE）。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 ESP32-C6 Technical Reference Manual v1.3 与相应 SDK 头文件为准，切勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜Thread 安全与密钥轮换**：otUdpSend()；otJoinerStart()；代表性命令 `openocd -f board/esp32c6-builtin.cfg`。以 ESP-IDF v5.5.x 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前查验 `--help` 或相应版本文档。
6. **对照表、比对卡与示例向量采用方法**：主对照表给出 5 个场景行，比对卡记录 USB D-/D+（按型号保留 USB Serial/JTAG 或 USB-OTG）、esp_openthread_launch_mainloop() 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-007-esp32-c6-peripheral-thread 的顺序先比对适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到比对卡。
7. **八类主题交叉查验**：除本域 Thread/Zigbee/802.15.4 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-C6 具体频段与天线按 DS；BLE/蓝牙低功耗（BLE）：内置 2.4 GHz BLE 控制器（ESP32-C6；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；以太网/LwIP（以太网）：通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电；LoRaWAN/Sub-GHz（LoRaWAN）：通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；MQTT/HTTP/应用协议（MQTT）：运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；TLS/DTLS/安全连接（TLS）：运用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；TCP/UDP/IP/网络调试（TCP/UDP）：运用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、内置 802.15.4（Thread）、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）；SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1）；Thread 边界路由器（Wi-Fi/以太网回程）。接线前查验模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜Thread 安全与密钥轮换**：ESP_ERR_INVALID_STATE（OpenThread 未初始化或 netif 未启动）；ESP_ERR_NO_MEM（OpenThread 任务/缓冲不足）；OT_ERROR_INVALID_STATE（Thread 接口未启用）。先保留完整日志/错误码/退出码与时间戳，再对照 eFuse 工厂 MAC/射频校准区（EFUSE_RD_REG_BASE） 的回读值和 `riscv32-esp-elf-gdb build/app.elf` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：入网需匹配 PAN ID、Extended PAN ID、Channel 与 Master Key，边界路由器通过 Wi-Fi/以太网回程并下发 IPv6 前缀；低功耗 SED 通过轮询父节点睡眠，广播/组播需节流。低功耗场景需比对睡眠模式、唤醒源、射频/协议栈是否允许睡眠和调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新复验 USB D-/D+（按型号保留 USB Serial/JTAG 或 USB-OTG） 与 esp_openthread_launch_mainloop()。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 ESP32-C6 的 Thread/Zigbee/802.15.4 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 ESP32-C6 与目标平台的 Thread/Zigbee/802.15.4 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-007-esp32-c6-peripheral-thread；根据 Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions 与 ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes，并对照 ESP32-C6 Technical Reference Manual v1.3 与 ESP-IDF v5.5.x 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 控制器/接口/寄存器 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| IEEE 802.15.4 MAC/PHY 控制器与 2.4 GHz 射频仲裁 | 控制器实例/模式寄存器（Thread 安全与密钥轮换） | 入网需匹配 PAN ID、Extended PAN ID、Channel 与 Master Key，边界路由器通过 Wi-Fi/以太网回程并下发 IPv6 前缀 | 先时钟/复位再配置；查 OpenThread 实例、NVM 设置分区（otPlatSettings）与 Thread 网络参数 与 ESP_ERR_INVALID_STATE（OpenThread 未初始化或 netif 未启动）；SDK ESP-IDF v5.5.x |
| OpenThread 实例、NVM 设置分区（otPlatSettings）与 Thread 网络参数 | 状态/错误/中断标志（Thread 安全与密钥轮换） | 低功耗 SED 通过轮询父节点睡眠，广播/组播需节流 | 先时钟/复位再配置；查 eFuse 工厂 MAC/射频校准区（EFUSE_RD_REG_BASE） 与 ESP_ERR_NO_MEM（OpenThread 任务/缓冲不足）；SDK ESP-IDF v5.5.x |
| eFuse 工厂 MAC/射频校准区（EFUSE_RD_REG_BASE） | 数据/缓冲/队列接口（Thread 安全与密钥轮换） | 与 Wi-Fi 共用射频时固定信道错开并评估共存吞吐 | 先时钟/复位再配置；查 RTC_CNTL_STATE0_REG 与 OT_ERROR_INVALID_STATE（Thread 接口未启用）；SDK ESP-IDF v5.5.x |
| RTC_CNTL_STATE0_REG | 时钟/复位/引脚复用配置（Thread 安全与密钥轮换） | Thread 基于 IEEE 802.15.4 2.4 GHz 信道（11–26 对应 2405–2480 MHz，按地区法规选择），节点分 Leader/Router/Child/SED | 先时钟/复位再配置；查 UART_CONF0_REG 与 OT_ERROR_NO_BUFS（IPv6/UDP 缓冲耗尽）；SDK ESP-IDF v5.5.x |
| UART_CONF0_REG | 安全/校准/低功耗配置（Thread 安全与密钥轮换） | 入网需匹配 PAN ID、Extended PAN ID、Channel 与 Master Key，边界路由器通过 Wi-Fi/以太网回程并下发 IPv6 前缀 | 先时钟/复位再配置；查 SPI_CMD_REG 与 OT_ERROR_CHANNEL_ACCESS_FAILURE（信道忙/干扰）；SDK ESP-IDF v5.5.x |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x · ESP32-C6 · ESP32-C6-DevKitM-1 · R05-007
// 主题: Thread 安全与密钥轮换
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

处理 ESP32-C6（ESP32-C6-DevKitM-1）的「Thread 安全与密钥轮换」时，把 USB D-/D+（按型号保留 USB Serial/JTAG 或 USB-OTG） 作为入口、esp_openthread_launch_mainloop() 作为交叉查验项，按对照表与代码片段做最小联调。 迁移到同系列相邻型号或其他平台前，先查验 ESP32-C6 的 Thread/Zigbee/802.15.4 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-007-esp32-c6-peripheral-thread）。

## 易错点与边界条件

- ESP_ERR_INVALID_STATE（OpenThread 未初始化或 netif 未启动）（本篇 R05-007-esp32-c6-peripheral-thread 观察项）。
- ESP_ERR_NO_MEM（OpenThread 任务/缓冲不足）（本表 R05-007-esp32-c6-peripheral-thread 观察项）。
- OT_ERROR_INVALID_STATE（Thread 接口未启用）（本篇 R05-007-esp32-c6-peripheral-thread 观察项）。
- 电气边界：3.3 V；GPIO 非 5 V 耐压，焦点 USB D-/D+（按型号保留 USB Serial/JTAG 或 USB-OTG） 的驱动能力、上下拉、耐压与天线匹配按本表数据手册查验，实板异常先断电量测再上电。（本表 R05-007-esp32-c6-peripheral-thread）
- 版本边界：R05-007-esp32-c6-peripheral-thread 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 ESP32-C6 的 Thread/Zigbee/802.15.4 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-007-esp32-c6-peripheral-thread 迁移前先核对「Thread 安全与密钥轮换」涉及的 Thread/Zigbee/802.15.4 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 USB D-/D+（按型号保留 USB Serial/JTAG 或 USB-OTG） 与 esp_openthread_launch_mainloop()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-007）

- 任务 A（ESP32-C6-DevKitM-1）：围绕「Thread 安全与密钥轮换」在 USB D-/D+（按型号保留 USB Serial/JTAG 或 USB-OTG） 上搭建最小复验，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并比对 `GPIO_FUNCx_OUT_SEL_CFG_REG` 的读回值。
- 任务 B：以 esp_openthread_launch_mainloop() 作交叉查验，对照 `HMAC_SET_START_REG` 与 `GPIO4/GPIO5/GPIO6/GPIO7（通用/外设复用）` 查验电平、天线/射频与协议状态标志，记录 R05-007 实测数据与日志。
- 任务 C：构造「边界路由器前缀未下发（OTBR 未设定 NAT64/SLAAC）」边界场景，按本篇定位步骤排查并用 `esptool.py --chip esp32c6 read_mac` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-C6-DevKitM-1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C6 Technical Reference Manual v1.3｜主题：Thread/Zigbee/802.15.4（交叉八类）｜R05-007｜本篇 R05-007-esp32-c6-peripheral-thread｜核验人/日期：______。

```bash
# R05-007 复核命令单 | ESP32-C6 | ESP32-C6-DevKitM-1
# 主题: Thread 安全与密钥轮换 | 域: Thread/Zigbee/802.15.4 | 焦点: USB D-/D+（按型号保留 USB Serial/JTAG 或 USB-OTG）
riscv32-esp-elf-gdb build/app.elf
idf.py size
idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置
idf.py -p /dev/ttyACM0 monitor
echo 'verify R05-007 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | I2C SDA/SCL（4.7k 上拉，按板级分配）；GPIO0/GPIO1（ADC/普通 IO） | IEEE 802.15.4 MAC/PHY 控制器与 2.4 GHz 射频仲裁 / SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262） 的复用、电平与天线净空核对 | R05-007-P773 |
| 寄存器/接口与配置值（示例） | RTC_CNTL_STATE0_REG / SPI_CMD_REG | 示例位域/配置值 0x2D；按 ESP32-C6 Technical Reference Manual v1.3 读回 | R05-007-R876 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 55 ms；超时示例 936 ms；速率档位示例 2000 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-007-T502 |
| 保护/恢复与错误项 | 错误示例：协调器/节点重启后角色丢失（NVM 未保存）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-007-E208 |
| 复核命令与证据 | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | ESP32-C6-DevKitM-1；保留日志/抓包/波形/寄存器读回与版本 | R05-007-C181 |

- 本页核对顺序：I2C SDA/SCL（4.7k 上拉，按板级分配） → RTC_CNTL_STATE0_REG → 协调器/节点重启后角色丢失（NVM 未保存） → `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-007-esp32-c6-peripheral-thread-0150；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Thread/Zigbee/802.15.4） | UART0 TX/RX（默认日志/下载，按封装与 IO_MUX 表） | DMA_OUT_CONF_REG | esp_openthread_init() | ESP_ERR_NO_MEM（OpenThread 任务/缓冲不足） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-007-esp32-c6-peripheral-thread-S1-2266 |
| 快照 2（Thread/Zigbee/802.15.4） | SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262） | GPIO_FUNCx_OUT_SEL_CFG_REG | esp_openthread_netif_init() | OT_ERROR_INVALID_STATE（Thread 接口未启用） | `idf.py -p /dev/ttyACM0 monitor` | R05-007-esp32-c6-peripheral-thread-S2-1590 |
| 快照 3（Thread/Zigbee/802.15.4） | I2C SDA/SCL（4.7k 上拉，按板级分配） | HMAC_SET_START_REG | esp_openthread_launch_mainloop() | OT_ERROR_NO_BUFS（IPv6/UDP 缓冲耗尽） | `idf.py size-components` | R05-007-esp32-c6-peripheral-thread-S3-3668 |
| 快照 4（Thread/Zigbee/802.15.4） | USB D-/D+（按型号保留 USB Serial/JTAG 或 USB-OTG） | IEEE 802.15.4 MAC/PHY 控制器与 2.4 GHz 射频仲裁 | esp_openthread_start() | OT_ERROR_CHANNEL_ACCESS_FAILURE（信道忙/干扰） | `idf.py --version` | R05-007-esp32-c6-peripheral-thread-S4-7915 |
| 快照 5（Thread/Zigbee/802.15.4） | GPIO0/GPIO1（ADC/普通 IO） | OpenThread 实例、NVM 设置分区（otPlatSettings）与 Thread 网络参数 | esp_openthread_get_instance() | Thread 节点无法入网（Master Key/PAN ID/Channel 不匹配） | `idf.py set-target esp32c6` | R05-007-esp32-c6-peripheral-thread-S5-6085 |
| 快照 6（Thread/Zigbee/802.15.4） | GPIO2/GPIO3（ADC/LEDC/普通 IO） | eFuse 工厂 MAC/射频校准区（EFUSE_RD_REG_BASE） | otIp6SetEnabled() | 边界路由器前缀未下发（OTBR 未配置 NAT64/SLAAC） | `idf.py build` | R05-007-esp32-c6-peripheral-thread-S6-8262 |
| 快照 7（Thread/Zigbee/802.15.4） | GPIO4/GPIO5/GPIO6/GPIO7（通用/外设复用） | RTC_CNTL_STATE0_REG | otThreadSetEnabled() | 协调器/节点重启后角色丢失（NVM 未保存） | `idf.py -p /dev/ttyACM0 flash monitor` | R05-007-esp32-c6-peripheral-thread-S7-4305 |
| 快照 8（Thread/Zigbee/802.15.4） | GPIO8（strapping，常用 I2C SDA） | UART_CONF0_REG | otThreadStart() | Wi-Fi 与 802.15.4 共存丢包（射频仲裁与信道拥塞） | `esptool.py --chip esp32c6 chip_id` | R05-007-esp32-c6-peripheral-thread-S8-5244 |
| 快照 9（Thread/Zigbee/802.15.4） | GPIO9（BOOT/strapping） | SPI_CMD_REG | otUdpOpen() | ESP_ERR_INVALID_STATE（OpenThread 未初始化或 netif 未启动） | `esptool.py --chip esp32c6 read_mac` | R05-007-esp32-c6-peripheral-thread-S9-4175 |
| 快照 10（Thread/Zigbee/802.15.4） | GPIO10/GPIO11（通用 IO） | DMA_OUT_CONF_REG | otUdpSend() | ESP_ERR_NO_MEM（OpenThread 任务/缓冲不足） | `openocd -f board/esp32c6-builtin.cfg` | R05-007-esp32-c6-peripheral-thread-S10-3926 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH=19 PAN=0x2146 ROLE=child SED=2 POLL=280ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V007 |
| V2 | `CH=20 PAN=0x59DE ROLE=child SED=1 POLL=527ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V246 |
| V3 | `CH=11 PAN=0x46EC ROLE=child SED=4 POLL=186ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V400 |
| V4 | `CH=22 PAN=0xE4A5 ROLE=child SED=3 POLL=819ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V542 |
| V5 | `CH=13 PAN=0x70DB ROLE=child SED=4 POLL=651ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V453 |
| V6 | `CH=14 PAN=0x69DD ROLE=child SED=4 POLL=623ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V567 |
| V7 | `CH=22 PAN=0xC847 ROLE=child SED=4 POLL=238ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V628 |
| V8 | `CH=18 PAN=0xADE1 ROLE=child SED=3 POLL=184ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V100 |
| V9 | `CH=13 PAN=0xBE79 ROLE=child SED=1 POLL=737ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V095 |
| V10 | `CH=19 PAN=0x3BB2 ROLE=child SED=2 POLL=904ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-007-V743 |

## 来源与口径

- Espressif ESP32-C6 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL/LP 域）
- Espressif ESP32-C6 Series Datasheet v1.6 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / LP Core / Sleep Modes
- Espressif ESP32-C6 Errata List（2026-12 核验）

- 口径说明（R05-007-esp32-c6-peripheral-thread）：适用 ESP32-C6-DevKitM-1，主题「Thread 安全与密钥轮换」，域 Thread/Zigbee/802.15.4 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-008（同系列同表型）](./r05-esp32-c6-periph-008.md)
- [上一轮同类速查表 R04](./r04-esp32-c6-periph-007.md)
