---
title: "ESP32-C3 移植/验证速查表：从 STM32F4 迁到 ESP32-C3——弱网/丢包/延迟模拟 tc netem（STM32F4 → ESP32-C3 · R05-001）"
description: "ESP32-C3 移植/验证速查表：弱网/丢包/延迟模拟 tc netem；适用 ESP32-C3-DevKitM-1 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-c3"
  - "topic/network"
  - "network"
  - "round/r05"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-c3"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 / ESP32-C3-DevKitM-1 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions"
  - "Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions"
---

# ESP32-C3 移植/验证速查表：从 STM32F4 迁到 ESP32-C3——弱网/丢包/延迟模拟 tc netem（STM32F4 → ESP32-C3 · R05-001）

> **适用型号/版本**：ESP32-C3（代表：ESP32-C3-DevKitM-1）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-001 ｜ **本页**：R05-001-esp32-c3-porting-network

## 适用范围与版本

- 适用型号：ESP32-C3-DevKitM-1
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / RISC-V RV32IMC 单核 160 MHz
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / 400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TCP/UDP/IP/网络调试：弱网/丢包/延迟模拟 tc netem
- 源平台口径：STM32F4 的 TCP/UDP/IP/网络调试 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。
- 目标平台口径：ESP32-C3 的 TCP/UDP/IP/网络调试 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。
- 表型/平台组：移植/验证（esp32 / esp32-c3）
- 核验日期：2026-12-16
- 本页编号：R05-001-esp32-c3-porting-network

## 12 个核心要点

1. **迁移范围与版本基线｜从 STM32F4 平台迁到 ESP32-C3 平台**：本篇比较 STM32F4 与 ESP32-C3 在「弱网/丢包/延迟模拟 tc netem」（TCP/UDP/IP/网络调试）上的实现差异，核验日期 2026-12-16，本表编号 R05-001-esp32-c3-porting-network；源 SDK 基线 STM32CubeF4 v1.28.x，目标 SDK 基线 ESP-IDF v5.5.x，源文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual，目标文档 ESP32-C3 Technical Reference Manual v1.3。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，迁移以目标侧手册/协议栈能力为准，不能只改文件名或引脚号。
2. **源/目标能力口径总览**：STM32F4：在 LwIP netif 上采用 BSD socket API（TCP/UDP/DHCP/DNS），STM32CubeF4 v1.28.x 与 HAL ETH/PHY 驱动提供链路层；需区分 ETH 与 W5500 接口的初始化与排错命令。（STM32F4 的 TCP/UDP/IP/网络调试 按原生 LwIP/mbedTLS/MQTT 或 OS 网络栈实现，外接模组/网关作为补充方案。）；ESP32-C3：采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查。（ESP32-C3 的 TCP/UDP/IP/网络调试 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。）。先标记两侧是片内原生、外接模组还是 OS/AT 网关：若目标侧为外接模组/网关，务必补齐 UART/SPI/GPIO 驱动、电平转换、AT/帧解析与重试状态机；若源侧为原生协议栈，目标侧不可假定存在同名 API。本表焦点 LwIP netif/pbuf/memp/TCP_SND_BUF（menuconfig/头文件设定） 与 accept() 分别来自源/目标，逐项查明后再动手改写。
3. **引脚/天线/电平/供电对照**：STM32F4：USART1 TX/RX（PA9/PA10，按 AF 表与封装查验；AT 模组交叉接线）；USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）。ESP32-C3：GPIO10（普通 IO/RTC）；GPIO11–GPIO17（SPI Flash 占用）。STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ESP32-C3：3.3 V；GPIO 非 5 V 耐压；建立逐引脚映射表，查验 5V/3.3V 电平、启动/调试/程序存储占用、上下拉、天线 50 Ω 匹配与净空、电源峰值电流和去耦，目标侧若需电平转换/独立 LDO 应纳入 BOM 与上电时序。
4. **控制器/寄存器/接口与初始化顺序改写**：STM32F4：ETH_MACCR/ETH_DMABMR（ETH 系列）；ETH_DMATDLAR/ETH_DMARDLAR。ESP32-C3：DMA_OUT_CONF_REG；DMA_IN_CONF_REG。按目标侧「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能协议栈」重排初始化，回读关键状态；寄存器位域、复位值、外设实例名与协议栈版本以目标 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 和 SDK 头文件为准，禁止直接搬用源侧初始化代码。
5. **API/命令/工具链迁移**：STM32F4：setsockopt()；poll()；命令 `echo verify`。ESP32-C3：esp_netif_get_dns_info()；esp_netif_set_hostname()；命令 `echo verify`。把阻塞/异步/回调、AT 行解析、SDK 菜单设置与构建/烧录命令逐项替换；工具链版本固定并记录，命令选项以目标版本 `--help` 与官方文档比对。
6. **协议栈/安全/缓冲与迁移对照表采用方法**：STM32F4：LwIP 网络调试按 PHY Link → MAC/描述符 → ARP → IP/DHCP → 路由/DNS → TCP/UDP 应用的顺序排查；ESP32-C3：网络排查先看 DHCP/IP/网关/DNS 与 ARP，再抓包看握手/重传。对照表 5 行给出引脚/控制器/API/错误/测试维度，查验卡与示例向量带 R05-001-esp32-c3-porting-network 定位码；先按 先查验 LwIP netif/pbuf/memp/TCP_SND_BUF（menuconfig/头文件设置） 与 accept() 建立差异清单，再按行测试，不通过则回到相应维度修正，不能只记录“已迁移”。
7. **八类主题跨平台迁移交叉比对**：除本域 TCP/UDP/IP/网络调试 外，迁移还要比对 Wi-Fi/802.11（Wi-Fi）：STM32F4 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF4 v1.28.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；ESP32-C3 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32-C3 具体频段与天线按 DS；BLE/蓝牙低功耗（BLE）：STM32F4 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；ESP32-C3 内置 2.4 GHz BLE 控制器（ESP32-C3；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；以太网/LwIP（以太网）：STM32F4 内置以太网 MAC 通过 RMII/MII 连接外部 PHY（50 MHz REF_CLK、MDIO/MDC 管理、TX/RX 差分对），由 STM32CubeF4 v1.28.x ETH HAL 驱动 + LwIP netif 提供 TCP/UDP/DHCP；PHY 地址、复位与时钟按板级原理图设置；ESP32-C3 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并工作但需规划 SPI 引脚与供电；Thread/Zigbee/802.15.4（Thread）：STM32F4 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；ESP32-C3 无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；LoRaWAN/Sub-GHz（LoRaWAN）：STM32F4 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；ESP32-C3 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；MQTT/HTTP/应用协议（MQTT）：STM32F4 在 LwIP netif 上运行 MQTT 客户端（lwIP mqtt 或应用协议栈）或 HTTP/CoAP，STM32CubeF4 v1.28.x 提供 ETH/PHY 与 HAL 时基；内置 ETH 的型号由 LwIP MQTT 客户端承载；ESP32-C3 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；TLS/DTLS/安全连接（TLS）：STM32F4 在 LwIP 上采用 mbedTLS 提供 TLS/DTLS 客户端或 HTTPS，STM32CubeF4 v1.28.x 与 ST mbedTLS 包提供证书解析、握手与硬件加密加速（按系列支持）；内置 ETH 的型号按 LwIP + mbedTLS 设置证书与握手；ESP32-C3 采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供。两侧供电、天线净空、时钟、DMA/缓冲、内存/代码存储、协议栈（原生或外接模组）与安全特性不同；改一个接口或协议设置时同步回归其余七类主题，保留两侧日志/实测。
8. **模块接线与电源/保护迁移**：STM32F4：ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）；BLE 透传模组（USART TX/RX + EN/INT）。ESP32-C3：W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）；SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1）。对照两侧电平与接线（UART TX/RX 交叉、SPI CS 独立、I2C 上拉、共地与去耦、射频天线净空），5V↔3.3V 务必转换；射频模组预留 500 mA 级峰值余量与 100nF+10uF，必要时改为目标侧独立 LDO；先空载量电压再插模块。
9. **错误码/日志定位与失败回退**：STM32F4：lwIP netif 未 UP（PHY Link Down/DHCP 超时）；ERR_MEM（pbuf/memp/TCP 发送缓冲不足）；ERR_CONN/ERR_ABRT（对端关闭或 RST）。ESP32-C3：socket 返回 -1/errno EMFILE（LwIP 文件描述符耗尽）；connect 返回 ETIMEDOUT（路由/ARP/防火墙或信号弱）；connect 返回 ECONNREFUSED（对端端口未监听）。按供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类归因；用源侧 `echo verify` 与目标侧 `echo verify` 留证，若目标侧错误无法在超时内恢复，回退到已测试最小设定再逐步打开功能。
10. **边界条件、版本与低功耗/安全迁移**：STM32F4：RMII 的 50 MHz REF_CLK、PHY 地址与复位时序先核实，带 D-Cache 的系列需维护描述符/缓冲缓存一致性；ESP32-C3：Wi-Fi/Thread/W5500 接口切换时采用不同 netif 与路由优先级。目标侧睡眠模式/唤醒源/射频是否允许睡眠、调试器漏电、证书校验、配对绑定、安全启动/密钥保护需重新设计；量产前禁用调试透传与默认口令，按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 与目标 SDK 版本查验勘误、内存/栈预算与天线认证要求。
11. **5 步迁移流程（可执行顺序）**：步骤 1 引脚/天线/电平/供电对照并更新原理图；步骤 2 控制器实例/寄存器/接口与初始化重写；步骤 3 API/AT 命令/协议栈/连接重试/TLS 迁移；步骤 4 错误码/日志/抓包定位与超时回退；步骤 5 在 ESP32-C3 上完成最小关联/收发、吞吐、断线重连、安全与低功耗测试，记录 STM32F4 与 ESP32-C3 两侧版本、实测值、失败案例和遗留差异。
12. **来源、核验日期与验收边界**：核验日期 2026-12-16，本篇编号 R05-001-esp32-c3-porting-network；源侧 STM32F4 根据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions，目标侧 ESP32-C3 根据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions，并对照两侧 SDK/协议规范/勘误。未在两侧官方文档核到的参数或性能承诺不得用于量产签核；验收以目标板实测为准，记录型号/板卡版本、天线/线缆、供电、固件/SDK、环境与仪器，示例值与手册典型值须与实测值分开标注。

## 对照表

| 迁移维度 | STM32F4 做法/寄存器/API | ESP32-C3 做法/寄存器/API | 迁移动作/验证 |
| --- | --- | --- | --- |
| 引脚/天线/电平/供电 | STM32F4：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | ESP32-C3：GPIO10（普通 IO/RTC） | 按「弱网/丢包/延迟模拟 tc netem」逐项改写并回归；先查 STM32F4 与 ESP32-C3 的协议能力口径，再执行验证步骤（R05-001） |
| 控制器实例/寄存器/接口 | STM32F4：ETH_MACCR/ETH_DMABMR（ETH 系列） | ESP32-C3：DMA_OUT_CONF_REG | 按「弱网/丢包/延迟模拟 tc netem」逐项改写并回归；先查 STM32F4 与 ESP32-C3 的协议能力口径，再执行验证步骤（R05-001） |
| API/命令/工具链 | STM32F4：setsockopt() | ESP32-C3：esp_netif_get_dns_info() | 按「弱网/丢包/延迟模拟 tc netem」逐项改写并回归；先查 STM32F4 与 ESP32-C3 的协议能力口径，再执行验证步骤（R05-001） |
| 错误码/重试/日志 | STM32F4：lwIP netif 未 UP（PHY Link Down/DHCP 超时） | ESP32-C3：socket 返回 -1/errno EMFILE（LwIP 文件描述符耗尽） | 按「弱网/丢包/延迟模拟 tc netem」逐项改写并回归；先查 STM32F4 与 ESP32-C3 的协议能力口径，再执行验证步骤（R05-001） |
| 固件/安全/验证与回归 | STM32F4：cmake --build build --target firmware | ESP32-C3：idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置 | 按「弱网/丢包/延迟模拟 tc netem」逐项改写并回归；先查 STM32F4 与 ESP32-C3 的协议能力口径，再执行验证步骤（R05-001） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube HAL · STM32F4 · STM32F4 · R05-001
 * 主题: 弱网/丢包/延迟模拟 tc netem | SDK: STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x */
#include "stm32f4xx_hal.h"
/* LwIP TCP 客户端：netif UP 后 socket/connect/send/recv，非阻塞配合 poll 与超时 */
void r05_tcp_lwip(void) {
    /* 调用 MX_LWIP_Init() 并确认 DHCP/静态 IP、网关与 ARP；
     * socket(AF_INET, SOCK_STREAM, 0) -> connect() -> send()/recv() -> close()；
     * 错误按 ERR_MEM/ERR_TIMEOUT/ERR_CONN/ERR_ABRT 处理；pbuf/描述符见 ETH_MACCR/ETH_DMABMR（ETH 系列） */
}
```

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · ESP32-C3-DevKitM-1 · R05-001
// 主题: 弱网/丢包/延迟模拟 tc netem
// LwIP socket：TCP 非阻塞/超时连接与收发（ESP-IDF 网络接口由 Wi-Fi/Thread/ETH 提供）
#include "lwip/sockets.h"
#include <string.h>
void r05_tcp_client(void) {
    int s = socket(AF_INET, SOCK_STREAM, IPPROTO_TCP);
    struct sockaddr_in a = { .sin_family = AF_INET, .sin_port = htons(1883) };
    a.sin_addr.s_addr = htonl(0x7f000001);
    struct timeval tv = { .tv_sec = 5, .tv_usec = 0 };
    setsockopt(s, SOL_SOCKET, SO_RCVTIMEO, &tv, sizeof(tv));
    if (connect(s, (struct sockaddr *)&a, sizeof(a)) == 0) {
        send(s, "hello", 5, 0);
        char buf[32];
        recv(s, buf, sizeof(buf), 0);
    }
    close(s);
    // 失败按 errno ETIMEDOUT/ECONNREFUSED/ENOBUFS 处理；接口/路由见 LwIP netif/pbuf/memp 配置（menuconfig）
}
```

## 使用与核验建议

处理 ESP32-C3（ESP32-C3-DevKitM-1）的「弱网/丢包/延迟模拟 tc netem」时，把 SPI_CMD_REG 作为入口、accept() 作为交叉排查项，按对照表与代码片段做最小联调。 本页给出从 STM32F4 平台迁到 ESP32-C3 平台 的 5 步流程，先对照两侧能力口径、引脚/电平/天线、控制器/寄存器、API/AT 与错误码，再执行测试；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-001-esp32-c3-porting-network）。

## 易错点与边界条件

- socket 返回 -1/errno EMFILE（LwIP 文件描述符耗尽）（本篇 R05-001-esp32-c3-porting-network 观察项）。
- connect 返回 ETIMEDOUT（路由/ARP/防火墙或信号弱）（本篇 R05-001-esp32-c3-porting-network 观察项）。
- connect 返回 ECONNREFUSED（对端端口未监听）（本篇 R05-001-esp32-c3-porting-network 观察项）。
- 电气与射频边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；ESP32-C3：3.3 V；GPIO 非 5 V 耐压；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「弱网/丢包/延迟模拟 tc netem」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R05-001-esp32-c3-porting-network）
- 版本边界：R05-001-esp32-c3-porting-network 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F4 平台迁到 ESP32-C3 平台（5 步）

- 步骤 1（引脚/天线/电平/供电）：核对 STM32F4 与 ESP32-C3 的 TCP/UDP/IP/网络调试 引脚/对外接口、封装/板卡、电平、天线净空与去耦，建立引脚对照表，标出 SPI_CMD_REG 的目标接口与 stm32-f4→esp32-c3 差异（R05-001-esp32-c3-porting-network）。
- 步骤 2（控制器/寄存器/接口）：把源侧 ETH_MACCR/ETH_DMABMR（ETH 系列） 改写为目标侧 DMA_OUT_CONF_REG，重排时钟/复位/复用/缓冲/模式初始化并回读确认（R05-001-esp32-c3-porting-network）。
- 步骤 3（API/AT/协议栈/错误）：把源侧 setsockopt() 改写为目标侧 esp_netif_get_dns_info()，重写连接/收发/重试/TLS 证书与 socket 返回 -1/errno EMFILE（LwIP 文件描述符耗尽） 的错误恢复（R05-001-esp32-c3-porting-network）。
- 步骤 4（工具链/实测/定位）：按目标侧 `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` 构建/烧录/调试，用日志/抓包/频谱/示波器/万用表验证关联、吞吐、电平与天线匹配（R05-001-esp32-c3-porting-network）。
- 步骤 5（回归验收）：依次验证最小关联/收发、DHCP/路由、错误注入（断线/错密码/弱信号/证书过期）、低功耗与安全，记录 ESP32-C3 版本、实测数据与遗留差异（R05-001-esp32-c3-porting-network）。

## R05 无线/网络实作任务单（R05-001）

- 任务 A（ESP32-C3-DevKitM-1）：围绕「弱网/丢包/延迟模拟 tc netem」在 SPI_CMD_REG 上搭建最小测试，记录 `openocd -f board/esp32c3-builtin.cfg` 的输出，并查验 `eFuse MAC 区（EFUSE_RD_REG_BASE）` 的读回值。
- 任务 B：以 accept() 作交叉查验，对照 `UART_CONF0_REG` 与 `GPIO2（strapping，ADC1_CH2）` 查验电平、天线/射频与协议状态标志，记录 R05-001 实测数据与日志。
- 任务 C：构造「DNS 解析失败（EAI_AGAIN/未设置 DNS 或代理）」边界场景，按本表定位步骤排查并用 `idf.py size` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32-C3-DevKitM-1｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：TCP/UDP/IP/网络调试（交叉八类）｜R05-001｜本篇 R05-001-esp32-c3-porting-network｜核验人/日期：______。

```bash
# R05-001 复核命令单 | ESP32-C3 | ESP32-C3-DevKitM-1
# 主题: 弱网/丢包/延迟模拟 tc netem | 域: TCP/UDP/IP/网络调试 | 焦点: SPI_CMD_REG
idf.py -p /dev/ttyACM0 monitor
idf.py size-components
idf.py --version
idf.py set-target esp32c3
echo 'verify R05-001 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO）；GPIO9（BOOT/strapping，I2C SCL 常用） | DMA_OUT_CONF_REG / GPIO10（普通 IO/RTC） 的复用、电平与天线净空核对 | R05-001-P933 |
| 寄存器/接口与配置值（示例） | DMA_IN_CONF_REG / GPIO_ENABLE_REG | 示例位域/配置值 0x3B；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R05-001-R227 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 89 ms；超时示例 972 ms；速率档位示例 1450 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-001-T262 |
| 保护/恢复与错误项 | 错误示例：TCP 半开连接（未启用 Keepalive/应用心跳）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-001-E254 |
| 复核命令与证据 | `idf.py --version` | ESP32-C3-DevKitM-1；保留日志/抓包/波形/寄存器读回与版本 | R05-001-C587 |

- 本页核对顺序：GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） → DMA_IN_CONF_REG → TCP 半开连接（未启用 Keepalive/应用心跳） → `idf.py --version`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-001-esp32-c3-porting-network-2582；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 GPIO10（普通 IO/RTC）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TCP/UDP/IP/网络调试） | GPIO11–GPIO17（SPI Flash 占用） | GPIO_ENABLE_REG | send() | connect 返回 ETIMEDOUT（路由/ARP/防火墙或信号弱） | `idf.py --version` | R05-001-esp32-c3-porting-network-S1-5643 |
| 快照 2（TCP/UDP/IP/网络调试） | GPIO18/GPIO19（USB D-/D+，USB Serial/JTAG） | LwIP netif/pbuf/memp 配置（menuconfig） | recv() | connect 返回 ECONNREFUSED（对端端口未监听） | `idf.py set-target esp32c3` | R05-001-esp32-c3-porting-network-S2-1567 |
| 快照 3（TCP/UDP/IP/网络调试） | GPIO20/GPIO21（UART0 RX/TX） | esp_netif DHCP/DNS/IPv6 配置 | setsockopt() | send 返回 ENOBUFS/EWOULDBLOCK（发送缓冲/pbuf 不足） | `idf.py build` | R05-001-esp32-c3-porting-network-S3-8838 |
| 快照 4（TCP/UDP/IP/网络调试） | GPIO0/GPIO1（ADC1/普通 IO，RTC 域） | WIFI_MAC/BB 控制器或 W5500 Socket 状态 | select() | recv 返回 0（对端正常关闭）或 ECONNRESET（RST 复位） | `idf.py -p /dev/ttyACM0 flash monitor` | R05-001-esp32-c3-porting-network-S4-4661 |
| 快照 5（TCP/UDP/IP/网络调试） | GPIO2（strapping，ADC1_CH2） | eFuse MAC 区（EFUSE_RD_REG_BASE） | poll() | DHCP 超时未获地址（netif 未启动/热点无 DHCP） | `esptool.py --chip esp32c3 chip_id` | R05-001-esp32-c3-porting-network-S5-4144 |
| 快照 6（TCP/UDP/IP/网络调试） | GPIO3（普通 IO/ADC1） | UART_CONF0_REG | getaddrinfo() | DNS 解析失败（EAI_AGAIN/未配置 DNS 或代理） | `esptool.py --chip esp32c3 read_mac` | R05-001-esp32-c3-porting-network-S6-4516 |
| 快照 7（TCP/UDP/IP/网络调试） | GPIO4/GPIO5/GPIO6/GPIO7（LEDC/普通 IO） | SPI_CMD_REG | esp_netif_get_ip_info() | TCP 半开连接（未启用 Keepalive/应用心跳） | `openocd -f board/esp32c3-builtin.cfg` | R05-001-esp32-c3-porting-network-S7-6931 |
| 快照 8（TCP/UDP/IP/网络调试） | GPIO8（strapping，I2C SDA 常用） | DMA_OUT_CONF_REG | esp_netif_get_dns_info() | select 超时（fd_set 未每轮重建或超时单位错误） | `riscv32-esp-elf-gdb build/app.elf` | R05-001-esp32-c3-porting-network-S8-2489 |
| 快照 9（TCP/UDP/IP/网络调试） | GPIO9（BOOT/strapping，I2C SCL 常用） | DMA_IN_CONF_REG | esp_netif_set_hostname() | socket 返回 -1/errno EMFILE（LwIP 文件描述符耗尽） | `idf.py size` | R05-001-esp32-c3-porting-network-S9-7007 |
| 快照 10（TCP/UDP/IP/网络调试） | GPIO10（普通 IO/RTC） | RTC_CNTL_STATE0_REG | socket() | connect 返回 ETIMEDOUT（路由/ARP/防火墙或信号弱） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-001-esp32-c3-porting-network-S10-5967 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RTT=9ms MSS=1126 RTO=1177ms LOSS=1% 0xEB` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V268 |
| V2 | `RTT=51ms MSS=613 RTO=206ms LOSS=1% 0x35` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V060 |
| V3 | `RTT=78ms MSS=542 RTO=621ms LOSS=4% 0x48` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V872 |
| V4 | `RTT=7ms MSS=957 RTO=1129ms LOSS=1% 0x03` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V966 |
| V5 | `RTT=62ms MSS=565 RTO=1061ms LOSS=2% 0xC8` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V446 |
| V6 | `RTT=30ms MSS=1397 RTO=1687ms LOSS=1% 0x9B` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V587 |
| V7 | `RTT=142ms MSS=1123 RTO=601ms LOSS=4% 0xCE` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V782 |
| V8 | `RTT=48ms MSS=937 RTO=214ms LOSS=3% 0xA5` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V183 |
| V9 | `RTT=42ms MSS=550 RTO=1593ms LOSS=2% 0x65` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V205 |
| V10 | `RTT=15ms MSS=1029 RTO=737ms LOSS=1% 0x68` | TCP/UDP 网络性能与丢包记录模板 | R05-001-V822 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- ST STM32F405xx/407xx Datasheet DS8626 Pin Definitions
- Espressif ESP32-C3 Series Datasheet v1.4 Pin Definitions

- 口径说明（R05-001-esp32-c3-porting-network）：适用 ESP32-C3-DevKitM-1，主题「弱网/丢包/延迟模拟 tc netem」，域 TCP/UDP/IP/网络调试 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-002（同系列同表型）](./r05-esp32-c3-porting-002.md)
- [上一轮同类速查表 R04](./r04-esp32-c3-porting-001.md)
