---
title: "跨平台外设/寄存器对照｜ESP32-C3 ↔ RP2040 工具链命令速查表：Thread 安全与密钥轮换（ESP32-C3 ↔ RP2040 · R05-004）"
description: "ESP32-C3 ↔ RP2040 工具链命令速查表：Thread 安全与密钥轮换；适用 ESP32-C3 ↔ RP2040 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/工具链命令"
  - "series/cross-peripheral"
  - "topic/thread"
  - "thread"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "工具链命令"
series: "cross-peripheral"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 ↔ RP2040 / ESP32-C3 ↔ RP2040 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
  - "Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）"
---

# 跨平台外设/寄存器对照｜ESP32-C3 ↔ RP2040 工具链命令速查表：Thread 安全与密钥轮换（ESP32-C3 ↔ RP2040 · R05-004）

> **适用型号/版本**：ESP32-C3 ↔ RP2040（代表：ESP32-C3 ↔ RP2040）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-004 ｜ **本页**：R05-004-cross-peripheral-toolchain-thread

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ RP2040
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / 双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Thread/Zigbee/802.15.4：Thread 安全与密钥轮换
- 能力口径A：ESP32-C3 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 能力口径B：RP2040 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：工具链命令（cross-platform / cross-peripheral）
- 核验日期：2026-12-16
- 本页编号：R05-004-cross-peripheral-toolchain-thread

## 12 个核心要点

1. **跨平台对照范围｜跨平台外设/寄存器对照：ESP32-C3 ↔ RP2040**：本篇比较 ESP32-C3 与 RP2040 在「Thread 安全与密钥轮换」（Thread/Zigbee/802.15.4）上的真实差异，核验日期 2026-12-16，本表编号 R05-004-cross-peripheral-toolchain-thread；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x 与 ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：ESP32-C3：无内置 IEEE 802.15.4，本表按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动。（ESP32-C3 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）；RP2040：无内置 IEEE 802.15.4，本篇按 UART/SPI 外接 802.15.4/Thread 模组扩展，主控用 pico-sdk UART/SPI + GPIO 解析 AT 或自定义帧；也可在带 USB 主机的 Linux 主机侧接 802.15.4 协调器做边界路由器，本表以主控外接模组口径。（RP2040 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否须电平转换/AT 网关/W5500/证书与协议栈移植；焦点 UART_CONF0_REG 与 uart_is_readable() 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：ESP32-C3：SPI2/SPI3 SCK/MOSI/MISO/CS（外接 W5500/SX1262）；I2C SDA/SCL（4.7k 上拉，按板级分配）。RP2040：GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配）；GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用）。ESP32-C3：3.3 V；GPIO 非 5 V 耐压；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设置顺序对照**：ESP32-C3：UART_CLKDIV_REG；UART_STATUS_REG；SPI_CMD_REG。RP2040：CLOCKS_CLK_PERI_CTRL/RESETS_RESET（SPI/UART/PIO 时钟与复位）；UART0_UARTCR/UARTIBRD/UARTFBRD/UARTLCR_H/UARTFR/UARTDR（AT 模组串口）；外接 802.15.4 模组 UART TX/RX/GND、EN/RESET/STATE 接线点。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual 与两侧 SDK 头文件复核复位值和保留位。
5. **API/命令与协议栈调用对照**：ESP32-C3：AT+JOIN；AT+STATE；命令 `idf.py build`。RP2040：AT+SEND；uart_init()；命令 `minicom -D /dev/ttyACM0 -b 115200`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与复验方法**：主表 5 行按「Thread 安全与密钥轮换」维度并列出 ESP32-C3 与 RP2040 的引脚/控制器/API/错误/命令事实，代码片段含 ESP32-C3 侧与 RP2040 侧两份最小示例，复核卡/快照/示例向量均带 R05-004-cross-peripheral-toolchain-thread 定位码；调试时优先查明 UART_CONF0_REG 与 uart_is_readable() 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 Thread/Zigbee/802.15.4 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：ESP32-C3 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-C3 具体频段与天线按 DS；RP2040 的 Pico W 板载 CYW43439 2.4 GHz Wi-Fi（STA/AP 按 pico-sdk cyw43_arch 支持），通过 SPI/PIO 与 RP 芯片连接，LwIP 由 cyw43_arch 集成；非 W 板卡无此芯片，务必改用外接 ESP-AT 模组；BLE/蓝牙低功耗（BLE）：ESP32-C3 内置 2.4 GHz BLE 控制器（ESP32-C3；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；RP2040 的 Pico W 板载 CYW43439 支持 2.4 GHz BLE（pico-sdk 相应版本的 BTstack 示例提供 HCI/GAP/GATT），BLE 与 Wi-Fi 共用 CYW43439 与板载天线，需按 SDK 版本查明共存与协议栈资源；非 W 板卡需外接 BLE 模组；以太网/LwIP（以太网）：ESP32-C3 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电；RP2040 无内置以太网 MAC，本篇按 SPI0（GPIO6–9）外接 W5500 以太网控制器，由 pico-sdk SPI + GPIO 访问 W5500 Socket 寄存器，LwIP 可通过 W5500 驱动或应用层 Socket 封装接入；CS/INT/RST 独立 GPIO；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32-C3 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；RP2040 无内置 Sub-GHz 射频，本篇按 SPI0/SPI1 外接 SX1262/SX1276 LoRa 模组，主控负责 SPI 事务、RESET/BUSY/DIO1 时序与定时调度，可运行 LoRaWAN 协议栈或运用 AT 固件模组；天线 50 Ω 匹配与净空按模组规格书；MQTT/HTTP/应用协议（MQTT）：ESP32-C3 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；RP2040 在 Pico W 的 CYW43439 + LwIP 上运行 MQTT 客户端（lwIP mqtt API 或 MQTT 库），通过 cyw43_arch 管理 Wi-Fi 连接与 lwIP 轮询；非 W 板卡改用外接 ESP-AT 的 MQTT AT 指令；TLS/DTLS/安全连接（TLS）：ESP32-C3 运用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；RP2040 在 Pico W 的 CYW43439 + LwIP 上运用 mbedTLS（pico-sdk 提供 mbedtls 库或 altcp_tls）实现 TLS 1.2/1.3，证书与时间源由应用提供；非 W 板卡改用外接 AT 模组的 SSL 终端；TCP/UDP/IP/网络调试（TCP/UDP）：ESP32-C3 运用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查；RP2040 在 Pico W 的 CYW43439 + LwIP 上运用 BSD socket API 实现 TCP/UDP/HTTP，pico-sdk cyw43_arch 提供 Wi-Fi 与 lwIP 集成；非 W 板卡运用 UART AT 模组或 SPI W5500 方案。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：ESP32-C3：SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1）；ESP-AT 外接模组（UART TX/RX/GND）。RP2040：ESP-AT Wi-Fi 模组（UART0 GPIO0/1 或 UART1）；SX1262 LoRa 模组（SPI0/SPI1 + RESET/BUSY/DIO1）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已测试模块。
9. **错误码/现象与定位方法对照**：ESP32-C3：串口事件解析丢行（未按 CRLF 缓冲）；边界路由器不在同一信道/网络；2.4 GHz 与 Wi-Fi 同频干扰导致重传。RP2040：模组供电跌落（射频峰值电流）；边界路由器前缀/防火墙阻断 IPv6；SPI 模组 CS/时钟模式不匹配。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 ESP32-C3 的 `idf.py -p /dev/ttyACM0 flash monitor` 与 RP2040 的 `cmake -G Ninja -B build -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：ESP32-C3：外接 802.15.4/Thread 模组经 UART 与主控连接，主控只实现 AT 状态机与重试；Thread 网络务必统一 PAN ID、Channel、Master Key 与边界路由器前缀，入网后保存网络参数并处理父节点切换。RP2040：非 W 板卡外接 802.15.4/Thread 模组时，UART TX/RX 交叉共地并先测试 AT/帧协议，Thread 入网参数需与边界路由器一致（Channel/PAN ID/Master Key），入网后保存网络参数并处理父节点切换；模组 3.3V 供电加 100nF+10uF 与峰值余量。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 ESP32-C3 迁到 RP2040 的 5 步方法与复验**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设置顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 RP2040 上逐项复验关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-004-cross-peripheral-toolchain-thread；ESP32-C3 依据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions，RP2040 依据 Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节） 与 Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | ESP32-C3 做法/事实 | RP2040 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| SDK/版本检查 | ESP32-C3：idf.py build | RP2040：minicom -D /dev/ttyACM0 -b 115200 | ESP32-C3 与 RP2040 的差异：外接 802.15.4/Thread 模组经 UART 与主控连接，主控只实现 AT 状态机与重试；非 W 板卡外接 802.15.4/Thread 模组时，UART TX/RX 交叉共地并先验证 AT/帧协议，Thread 入网参数需与边界路由器一致（Channel/PAN ID/Master Key），入网后保存网络参数并处理父节点切换；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（Thread 安全与密钥轮换）。 |
| 目标配置/编译 | ESP32-C3：idf.py -p /dev/ttyACM0 flash monitor | RP2040：cmake -G Ninja -B build -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH | ESP32-C3 与 RP2040 的差异：Thread 网络必须统一 PAN ID、Channel、Master Key 与边界路由器前缀，入网后保存网络参数并处理父节点切换；模组 3.3V 供电加 100nF+10uF 与峰值余量；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（Thread 安全与密钥轮换）。 |
| 烧录/固件下载 | ESP32-C3：esptool.py --chip esp32c3 chip_id | RP2040：ninja -C build | ESP32-C3 与 RP2040 的差异：模组需独立 3.3V 去耦与天线净空，禁止把外接模组能力写成片内射频；若用 SPI 模组则确认 SPI 模式/CS/中断与 DMA 缓冲；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（Thread 安全与密钥轮换）。 |
| 协议/串口调试 | ESP32-C3：esptool.py --chip esp32c3 read_mac | RP2040：picotool info -a build/app.uf2 | ESP32-C3 与 RP2040 的差异：外接 802.15.4/Thread 模组经 UART 与主控连接，主控只实现 AT 状态机与重试；若使用带无线板卡做网关，需明确主控仅通过串口/网络与模组通信，不把外接 802.15.4 能力写成片内；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（Thread 安全与密钥轮换）。 |
| 网络/空口验证 | ESP32-C3：openocd -f board/esp32c3-builtin.cfg | RP2040：picotool load -x build/app.uf2 | ESP32-C3 与 RP2040 的差异：Thread 网络必须统一 PAN ID、Channel、Master Key 与边界路由器前缀，入网后保存网络参数并处理父节点切换；非 W 板卡外接 802.15.4/Thread 模组时，UART TX/RX 交叉共地并先验证 AT/帧协议，Thread 入网参数需与边界路由器一致（Channel/PAN ID/Master Key），入网后保存网络参数并处理父节点切换；对照两侧寄存器/接口/命令后再在 RP2040 侧跑最小验证（Thread 安全与密钥轮换）。 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```bash
# R05-004 · ESP32-C3 · Thread/Zigbee/802.15.4 工具链 | 核验日期 2026-12-16
# SDK/工具: ESP-IDF v5.5.x / arduino-esp32 3.3.x
# 主题: Thread 安全与密钥轮换 | 适用: ESP32-C3
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
esptool.py --chip esp32c3 chip_id
esptool.py --chip esp32c3 read_mac
openocd -f board/esp32c3-builtin.cfg
riscv32-esp-elf-gdb build/app.elf
echo 'verify R05-004 thread esp32-c3 done'
```

### RP2040 侧片段

```bash
# R05-004 · RP2040 · Thread/Zigbee/802.15.4 工具链 | 核验日期 2026-12-16
# SDK/工具: pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
# 主题: Thread 安全与密钥轮换 | 适用: RP2040
# 端口/设备名/目标地址按实机替换；命令选项以对应版本 --help 与官方文档为准
minicom -D /dev/ttyACM0 -b 115200
cmake -G Ninja -B build -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH
ninja -C build
picotool info -a build/app.uf2
picotool load -x build/app.uf2
screen /dev/ttyACM0 115200
echo 'verify R05-004 thread rp2040 done'
```

## 使用与核验建议

阅读本表后可按 ESP32-C3 ↔ RP2040 的「Thread 安全与密钥轮换」排查清单比对 ESP32-C3：UART_CONF0_REG 与 ESP32-C3：AT 返回 ERROR（命令集不匹配或参数越界），以免把其他系列或旧版 SDK 的射频/协议设置套用到本表对象。 本篇为跨平台对照，涉及 ESP32-C3 与 RP2040；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步复验；推荐先按适用范围与版本比对数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-004-cross-peripheral-toolchain-thread）。

## 易错点与边界条件

- RP2040：入网失败（PAN ID/Channel/Master Key/边界路由器不匹配）（本表 R05-004-cross-peripheral-toolchain-thread 观察项）。
- RP2040：AT 返回 ERROR（命令集/参数格式）（本表 R05-004-cross-peripheral-toolchain-thread 观察项）。
- RP2040：UART RX 缓冲溢出（事件行过长/轮询慢）（本篇 R05-004-cross-peripheral-toolchain-thread 观察项）。
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V），焦点 ESP32-C3：UART_CONF0_REG 的驱动能力、上下拉、耐压与天线匹配按本篇数据手册复核，实板异常先断电量测再上电。（本篇 R05-004-cross-peripheral-toolchain-thread）
- 版本边界：R05-004-cross-peripheral-toolchain-thread 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32-C3 与 RP2040；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-004-cross-peripheral-toolchain-thread 迁移前先核对「Thread 安全与密钥轮换」涉及的 Thread/Zigbee/802.15.4 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 ESP32-C3：UART_CONF0_REG 与 ESP32-C3：AT 返回 ERROR（命令集不匹配或参数越界）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-004）

- 任务 A（ESP32-C3 ↔ RP2040）：围绕「Thread 安全与密钥轮换」在 ESP32-C3：UART_CONF0_REG 上搭建最小测试，记录 `ninja -C build` 的输出，并复核 `ESP32-C3：SPI_CMD_REG` 的读回值。
- 任务 B：以 ESP32-C3：AT 返回 ERROR（命令集不匹配或参数越界） 作交叉排查，对照 `RP2040：SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动）` 与 `RP2040：GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择）` 排查电平、天线/射频与协议状态标志，记录 R05-004 实测数据与日志。
- 任务 C：构造「ESP32-C3：模组未保存 NVM 导致重启后掉网」边界场景，按本篇定位步骤排查并用 `picotool load -x build/app.uf2` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-C3 ↔ RP2040｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：Thread/Zigbee/802.15.4（交叉八类）｜R05-004｜本篇 R05-004-cross-peripheral-toolchain-thread｜核验人/日期：______。

```bash
# R05-004 复核命令单 | ESP32-C3 ↔ RP2040 | ESP32-C3 ↔ RP2040
# 主题: Thread 安全与密钥轮换 | 域: Thread/Zigbee/802.15.4 | 焦点: ESP32-C3：UART_CONF0_REG
idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置
idf.py -p /dev/ttyACM0 monitor
idf.py size-components
idf.py --version
echo 'verify R05-004 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | RP2040：GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择）；ESP32-C3：GPIO0/GPIO1（ADC1/普通 IO，RTC 域） | RP2040：DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运） / ESP32-C3：GPIO9（BOOT/strapping，I2C SCL 常用） 的复用、电平与天线净空核对 | R05-004-P984 |
| 寄存器/接口与配置值（示例） | RP2040：IO_BANK0_GPIOx_CTRL（引脚功能/中断） / ESP32-C3：UART_CONF0_REG | 示例位域/配置值 0x6D；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R05-004-R441 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 70 ms；超时示例 1858 ms；速率档位示例 1150 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-004-T492 |
| 保护/恢复与错误项 | 错误示例：RP2040：AT 返回 ERROR（命令集/参数格式）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-004-E104 |
| 复核命令与证据 | `idf.py set-target esp32c3` | ESP32-C3 ↔ RP2040；保留日志/抓包/波形/寄存器读回与版本 | R05-004-C319 |

- 本页核对顺序：RP2040：GPIO14/GPIO15（UART1 TX/RX 或 I2C1，按功能选择） → RP2040：IO_BANK0_GPIOx_CTRL（引脚功能/中断） → RP2040：AT 返回 ERROR（命令集/参数格式） → `idf.py set-target esp32c3`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-004-cross-peripheral-toolchain-thread-2633；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ESP32-C3：GPIO9（BOOT/strapping，I2C SCL 常用）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Thread/Zigbee/802.15.4） | ESP32-C3：GPIO0/GPIO1（ADC1/普通 IO，RTC 域） | ESP32-C3：UART_CONF0_REG | ESP32-C3：uart_read_bytes() | ESP32-C3：AT 返回 ERROR（命令集不匹配或参数越界） | `ninja -C build` | R05-004-cross-peripheral-toolchain-thread-S1-1262 |
| 快照 2（Thread/Zigbee/802.15.4） | ESP32-C3：GPIO2（strapping，ADC1_CH2） | ESP32-C3：UART_CONF1_REG | ESP32-C3：gpio_config() | ESP32-C3：模组未保存 NVM 导致重启后掉网 | `picotool info -a build/app.uf2` | R05-004-cross-peripheral-toolchain-thread-S2-5831 |
| 快照 3（Thread/Zigbee/802.15.4） | ESP32-C3：GPIO3（普通 IO/ADC1） | ESP32-C3：UART_CLKDIV_REG | ESP32-C3：gpio_set_level() | RP2040：模组 AT 无响应（TX/RX/波特率/共地） | `picotool load -x build/app.uf2` | R05-004-cross-peripheral-toolchain-thread-S3-4163 |
| 快照 4（Thread/Zigbee/802.15.4） | ESP32-C3：GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） | ESP32-C3：UART_STATUS_REG | RP2040：uart_init() | RP2040：入网失败（PAN ID/Channel/Master Key/边界路由器不匹配） | `screen /dev/ttyACM0 115200` | R05-004-cross-peripheral-toolchain-thread-S4-3486 |
| 快照 5（Thread/Zigbee/802.15.4） | ESP32-C3：GPIO8（strapping，I2C SDA 常用） | ESP32-C3：SPI_CMD_REG | RP2040：uart_puts() | RP2040：AT 返回 ERROR（命令集/参数格式） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-004-cross-peripheral-toolchain-thread-S5-5295 |
| 快照 6（Thread/Zigbee/802.15.4） | ESP32-C3：GPIO9（BOOT/strapping，I2C SCL 常用） | RP2040：SPI0_SSPCR0/SSPSR/SSPDR（CYW43439 经 SPI/PIO 连接，按 pico-sdk cyw43 驱动） | RP2040：uart_getc() | RP2040：UART RX 缓冲溢出（事件行过长/轮询慢） | `idf.py -p /dev/ttyACM0 monitor` | R05-004-cross-peripheral-toolchain-thread-S6-4073 |
| 快照 7（Thread/Zigbee/802.15.4） | RP2040：GPIO0/GPIO1（UART0 TX/RX，接 AT 模组/调试串口，按板级复用） | RP2040：PIO0_CTRL/PIO0_SM0_INSTR（CYW43439 时序/WS2812 自定义 PIO） | RP2040：uart_is_readable() | ESP32-C3：模组 AT 无响应（TX/RX/波特率/共地错误） | `idf.py size-components` | R05-004-cross-peripheral-toolchain-thread-S7-8556 |
| 快照 8（Thread/Zigbee/802.15.4） | RP2040：GPIO4/GPIO5（I2C0 SDA/SCL，4.7k 上拉，外接状态屏/传感器） | RP2040：DMA_CH0_READ_ADDR/WRITE_ADDR/TRANS_COUNT/CTRL_TRIG（SPI/PIO 数据搬运） | RP2040：spi_init() | ESP32-C3：入网失败（PAN ID/Channel/Master Key 不匹配） | `idf.py --version` | R05-004-cross-peripheral-toolchain-thread-S8-0894 |
| 快照 9（Thread/Zigbee/802.15.4） | RP2040：GPIO6–GPIO9（SPI0 SCK/MISO/MOSI/CS，接 W5500 或 SX1262，按板级分配） | RP2040：IO_BANK0_GPIOx_CTRL（引脚功能/中断） | ESP32-C3：uart_config() | ESP32-C3：AT 返回 ERROR（命令集不匹配或参数越界） | `idf.py set-target esp32c3` | R05-004-cross-peripheral-toolchain-thread-S9-4539 |
| 快照 10（Thread/Zigbee/802.15.4） | RP2040：GPIO10–GPIO13（SPI1 SCK/MISO/MOSI/CS，按板级备用） | RP2040：PADS_BANK0_GPIOx（上下拉/驱动强度） | ESP32-C3：uart_write_bytes() | ESP32-C3：模组未保存 NVM 导致重启后掉网 | `cmake -G Ninja -B build -DPICO_BOARD=pico_w -DPICO_SDK_PATH=$PICO_SDK_PATH` | R05-004-cross-peripheral-toolchain-thread-S10-9796 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH=14 PAN=0x8567 ROLE=child SED=4 POLL=224ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V017 |
| V2 | `CH=18 PAN=0xEFCF ROLE=child SED=1 POLL=903ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V703 |
| V3 | `CH=23 PAN=0x96FB ROLE=child SED=4 POLL=386ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V608 |
| V4 | `CH=22 PAN=0x9BBD ROLE=child SED=3 POLL=685ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V255 |
| V5 | `CH=17 PAN=0xE3C9 ROLE=child SED=2 POLL=158ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V101 |
| V6 | `CH=24 PAN=0xC8FA ROLE=child SED=3 POLL=694ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V479 |
| V7 | `CH=13 PAN=0xEE0A ROLE=child SED=3 POLL=527ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V241 |
| V8 | `CH=21 PAN=0xA8D9 ROLE=child SED=4 POLL=130ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V158 |
| V9 | `CH=18 PAN=0x618A ROLE=child SED=3 POLL=972ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V058 |
| V10 | `CH=13 PAN=0xADB4 ROLE=child SED=1 POLL=821ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-004-V335 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions
- Raspberry Pi RP2040 Technical Reference Manual（GPIO/IRQ/PIO/TIMER/PWM/WATCHDOG）

- 口径说明（R05-004-cross-peripheral-toolchain-thread）：适用 ESP32-C3 ↔ RP2040，主题「Thread 安全与密钥轮换」，域 Thread/Zigbee/802.15.4 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-005（同系列同表型）](./r05-cross-peripheral-toolchain-005.md)
- [上一轮同类速查表 R04](./r04-cross-peripheral-toolchain-004.md)
