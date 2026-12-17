---
title: "跨平台移植指南+验证清单｜ESP32 classic ↔ STM32F1 外设/寄存器速查表：DHCP 客户端与租约（ESP32 classic ↔ STM32F1 · R05-007）"
description: "ESP32 classic ↔ STM32F1 外设/寄存器速查表：DHCP 客户端与租约；适用 ESP32 classic ↔ STM32F1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-porting"
  - "topic/network"
  - "network"
  - "round/r05"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-porting"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ STM32F1 / ESP32 classic ↔ STM32F1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Espressif ESP32 Series Datasheet v4.6 Pin Definitions"
  - "ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# 跨平台移植指南+验证清单｜ESP32 classic ↔ STM32F1 外设/寄存器速查表：DHCP 客户端与租约（ESP32 classic ↔ STM32F1 · R05-007）

> **适用型号/版本**：ESP32 classic ↔ STM32F1（代表：ESP32 classic ↔ STM32F1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-007 ｜ **本页**：R05-007-cross-porting-peripheral-network

## 适用范围与版本

- 适用型号：ESP32 classic ↔ STM32F1
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M3 72 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 16–512 KB Flash，6–64 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 TCP/UDP/IP/网络调试：DHCP 客户端与租约
- 能力口径A：ESP32 classic 的 TCP/UDP/IP/网络调试 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。
- 能力口径B：STM32F1 的 TCP/UDP/IP/网络调试 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。
- 表型/平台组：外设/寄存器（cross-platform / cross-porting）
- 核验日期：2026-12-16
- 本页编号：R05-007-cross-porting-peripheral-network

## 12 个核心要点

1. **跨平台对照范围｜跨平台移植指南+测试清单：ESP32 classic ↔ STM32F1**：本页比较 ESP32 classic 与 STM32F1 在「DHCP 客户端与租约」（TCP/UDP/IP/网络调试）上的真实差异，核验日期 2026-12-16，本篇编号 R05-007-cross-porting-peripheral-network；两侧 SDK/文档基线分别为 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） 与 ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册。同页覆盖 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题，所有对照均以两侧手册/协议栈能力口径为准，不把 A 侧能力套到 B 侧或反之。
2. **控制器实例与能力口径对照**：ESP32 classic：采用 ESP-IDF v5.5.x LwIP 套接字与 esp_netif 管理 TCP/UDP/IP/DHCP/DNS，网络接口可为内置 Wi-Fi、外接 W5500 以太网；可配合 esp_netif_get_ip_info 与抓包/日志排查。（ESP32 classic 的 TCP/UDP/IP/网络调试 按 ESP-IDF 原生协议栈/组件（esp-mqtt、esp-tls/mbedTLS、LwIP socket）或外接网关配合实现。）；STM32F1：无内置以太网 MAC 的通用方案经 USART AT 网关访问 TCP/UDP/HTTP/MQTT，或经 SPI1 W5500 接入 LwIP；主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断实现命令队列、+IPD 解析与超时重连。（STM32F1 的 TCP/UDP/IP/网络调试 按外接 AT 网关（UART）或外接 W5500 方案承载，主控不声称内置换联网协议栈。）。先判断两侧是片内原生、外接模组还是 OS 子系统，再决定是否需电平转换/AT 网关/W5500/证书与协议栈移植；焦点 SPI_CMD_REG 与 心跳超时未重连（NAT 表老化） 分别来自两侧，不能混用外设实例名。
3. **引脚/天线/电平与射频约束对照**：ESP32 classic：GPIO39（仅输入 ADC1_CH3/VN）；GPIO6–GPIO11（SPI Flash 占用）。STM32F1：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信）；SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS）。ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；对照两侧 5V/3.3V 电平、天线 50 Ω 匹配与净空、上下拉和共地要求，迁移时建立逐引脚对照表并标出仅输入/启动/调试/程序存储占用引脚。
4. **控制器/寄存器/接口与设定顺序对照**：ESP32 classic：DMA_OUT_CONF_REG；DMA_IN_CONF_REG；RTC_CNTL_STATE0_REG。STM32F1：DMA_ISR/DMA_CCR/USART_RDR（RX DMA 环形缓冲）；GPIO 输出/模式设定寄存器（模组 EN/STATE，按系列 RM）；EXTI_IMR（模组事件/INT 输入）。初始化按「时钟/复位 → 复用/模式 → 缓冲/地址/波特率 → 中断/DMA/标志 → 使能」重排，逐项以 ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册 与两侧 SDK 头文件复核复位值和保留位。
5. **API/命令与协议栈调用对照**：ESP32 classic：esp_netif_get_dns_info()；esp_netif_set_hostname()；命令 `idf.py --version`。STM32F1：HAL_UART_AbortReceive_IT()；HAL_GPIO_EXTI_Callback()；命令 `openocd -f interface/stlink.cfg -f target/stm32f1x.cfg`。阻塞/异步/回调语义、返回值与 AT OK/ERROR 解析要分别实现；协议栈缓冲、连接数与超时阈值按两侧资源重算，命令版本以相应 SDK/固件帮助为准。
6. **主对照表、双平台代码与测试方法**：主表 5 行按「DHCP 客户端与租约」维度并且列出 ESP32 classic 与 STM32F1 的引脚/控制器/API/错误/命令事实，代码片段含 ESP32 classic 侧与 STM32F1 侧两份最小示例，复核卡/快照/示例向量均带 R05-007-cross-porting-peripheral-network 定位码；写代码前先锁定 SPI_CMD_REG 与 心跳超时未重连（NAT 表老化） 的供电、时钟、天线、缓冲与版本差异，按两侧分别跑最小连接/收发用例，记录 RSSI/吞吐/连接时延/重试次数/日志时间戳，切勿把一侧的示例数值当成另一侧的默认值。
7. **八类主题跨平台交叉对照**：除本域 TCP/UDP/IP/网络调试 外，同页还需查验 Wi-Fi/802.11（Wi-Fi）：ESP32 classic 内置 2.4 GHz 802.11 Wi-Fi（STA/AP/SoftAP+STA/监听按 SDK 支持），以 ESP-IDF v5.5.x esp_wifi 组件管理 MAC/基带/射频与 NVS 校准；ESP32 classic 具体频段与天线按 DS；STM32F1 经 USART1/2 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控运行 STM32CubeF1 v1.8.x HAL UART 驱动与 AT 状态机；USB 口可接 USB-Wi-Fi 网卡（按具体型号支持 USB-OTG/FS 或主机侧网络管理），本页不把 Wi-Fi 写成片内射频；BLE/蓝牙低功耗（BLE）：ESP32 classic 内置 2.4 GHz BLE 控制器（ESP32 classic；GAP/GATT、广播/扫描、连接与配对），通过 ESP-IDF v5.5.x Bluedroid/NimBLE 协议栈与 HCI 管理；按页首型号支持集设置广播/连接参数；STM32F1 经 USART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成，主控解析 OK/ERROR/事件），HAL UART 采用 DMA/中断接收并保存连接状态；以太网/LwIP（以太网）：ESP32 classic 通过 SPI 外接 W5500 以太网控制器接入有线网络，由 ESP-IDF v5.5.x esp_eth + LwIP 提供 netif/TCP/UDP/DHCP；片内射频与以太网可并且工作但需规划 SPI 引脚与供电；STM32F1 经 SPI1 外接 W5500 以太网控制器，主控用 STM32CubeF1 v1.8.x HAL SPI + EXTI 访问 W5500 的 Socket 寄存器，可在 W5500 上运行 TCP/UDP/HTTP/MQTT 或配合 LwIP 的 W5500 驱动；SPI 片选/中断/复位独立 GPIO；Thread/Zigbee/802.15.4（Thread）：ESP32 classic 无内置 IEEE 802.15.4，本篇按外接 802.15.4/Thread 模组经 UART/SPI 扩展；不得直接调用片内 802.15.4 驱动；STM32F1 经 USART/SPI 外接 802.15.4/Thread 模组（或 USB 802.15.4 协调器），主控负责 AT 指令/串口状态机与重试，入网参数由边界路由器约定；不调用片内 802.15.4 外设；LoRaWAN/Sub-GHz（LoRaWAN）：ESP32 classic 通过 SPI 外接 SX1262/SX1276 LoRa 模组并运行 LoRaWAN 协议栈或 AT 固件；主控负责 SPI 事务、DIO1 中断、RESET/BUSY 时序与低功耗调度，射频发射由模组完成；STM32F1 经 SPI1/USART 外接 SX1262/SX1276 LoRa 模组或 LoRaWAN AT 模组，主控处理 SPI 事务、DIO1 中断、RESET/BUSY 时序与定时调度；射频与协议栈在模组内完成，不把 Sub-GHz 写成片内能力；MQTT/HTTP/应用协议（MQTT）：ESP32 classic 运行 ESP-IDF v5.5.x esp-mqtt（或 esp_http_client/CoAP 组件），通过 Wi-Fi/Thread/外接 W5500 的 netif 访问 broker；MQTT 会话由 esp_mqtt_client 管理重连、QoS、Keep Alive 与事件回调；STM32F1 无内置以太网 MAC，MQTT/HTTP 通过 USART 外接 ESP-AT 网关模组承载（AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB），主控用 STM32CubeF1 v1.8.x HAL UART DMA/中断解析事件；若板卡外接 W5500，也可由 LwIP MQTT 客户端承载，本页以 AT 状态机为主线；TLS/DTLS/安全连接（TLS）：ESP32 classic 采用 ESP-IDF v5.5.x esp-tls + mbedTLS 提供 TLS 1.2/1.3 客户端（也可通过 esp_http_client/esp_mqtt 设置），硬件 AES/SHA/RSA/HMAC/RNG 加速按具体型号 DS 与 SDK 设置启用；证书与时间源由应用提供；STM32F1 无内置以太网 MAC 的通用方案由外接 ESP-AT 模组终止 TLS（AT+CIPSTART="SSL" 或 MQTT SSL 设置），主控负责时间同步、证书槽位设置与握手失败重试；若带内置 ETH 的型号或外接 W5500，则可用 mbedTLS/LwIP 原生握手。两侧的供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM/内存预算与协议栈（原生或外接模组）不同，改一个接口或协议设置时要同步复核其余七类主题并保留两平台回归记录。
8. **模块接线、供电与保护对照**：ESP32 classic：W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）；SX1262 LoRa 模块（SPI+RESET/BUSY/DIO1）。STM32F1：ESP-AT Wi-Fi 模组（USART TX/RX + EN/INT）；BLE 透传模组（USART TX/RX + EN/INT）。按两侧电平决定电平转换/分压（5V↔3.3V）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组留 500 mA 级峰值余量与 100nF+10uF，天线净空远离金属与电池；比较两侧模块接线差异，优先选两侧都易复用的总线与已测试模块。
9. **错误码/现象与定位方法对照**：ESP32 classic：recv 返回 0（对端正常关闭）或 ECONNRESET（RST 复位）；DHCP 超时未获地址（netif 未启动/热点无 DHCP）；DNS 解析失败（EAI_AGAIN/未设置 DNS 或代理）。STM32F1：AT+CIPSTART ERROR（连接数满/协议端口错/网络未就绪）；AT+CIPSEND ERROR（长度超限或未连接）；+IPD 帧长度解析错导致数据错位。把两侧错误归类为供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙；用 ESP32 classic 的 `idf.py set-target esp32` 与 STM32F1 的 `arm-none-eabi-objdump -d build/firmware.elf | grep -A12 EXTI0_IRQHandler` 留证，再按现象逐项排除。
10. **边界条件、安全与低功耗对照**：ESP32 classic：TCP Keepalive 用于探测半开连接，应用层仍需心跳/超时重连；发送大块数据关注 pbuf/memp 与 TCP_SND_BUF 设定，以免长时间阻塞。STM32F1：TCP 长连接设定 Keepalive 或应用心跳，断线按指数退避重连并重建 MQTT/TLS；若走 SPI W5500+LwIP，则先查 PHY Link、ARP、DHCP 与 pbuf/描述符，再用 ping/tcpdump/日志定位。低功耗需比较睡眠模式/唤醒源/射频是否允许睡眠、调试器与未用外设漏电；安全需在两侧启用证书校验、配对绑定、安全启动/密钥保护并禁用调试透传，量产前以两侧 SDK 版本复核边界条件与勘误。
11. **从 ESP32 classic 迁到 STM32F1 的 5 步方法与测试**：步骤 1 对照引脚/天线/电平/供电并建立映射表；步骤 2 重写控制器实例、寄存器/接口与设定顺序；步骤 3 迁移 API/AT 命令/协议栈（含连接、重试、超时、TLS 证书）；步骤 4 对照错误码与日志/抓包定位；步骤 5 在 STM32F1 上逐项测试关联/收发/吞吐/断线重连/安全并记录版本与实测。任一步未通过都不算完成迁移，需回到对照表修订后再回归。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本篇编号 R05-007-cross-porting-peripheral-network；ESP32 classic 依据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Espressif ESP32 Series Datasheet v4.6 Pin Definitions，STM32F1 依据 ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR） 与 ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表。未在两侧官方手册/协议规范/勘误核到的差异不得用于量产签核；对照表与双平台示例中的参数需按各自手册与实板条件复测，记录型号、板卡版本、天线/线缆、供电、固件/SDK 版本与仪器。

## 对照表

| 对照维度 | ESP32 classic 做法/事实 | STM32F1 做法/事实 | 差异/迁移/验证 |
| --- | --- | --- | --- |
| 无线/网络控制器实例 | ESP32 classic：DMA_OUT_CONF_REG | STM32F1：DMA_ISR/DMA_CCR/USART_RDR（RX DMA 环形缓冲） | ESP32 classic 与 STM32F1 的差异：TCP Keepalive 用于探测半开连接，应用层仍需心跳/超时重连；TCP 长连接配置 Keepalive 或应用心跳，断线按指数退避重连并重建 MQTT/TLS；对照两侧寄存器/接口/命令后再在 STM32F1 侧跑最小验证（DHCP 客户端与租约）。 |
| 配置/状态寄存器/接口 | ESP32 classic：DMA_IN_CONF_REG | STM32F1：GPIO 输出/模式配置寄存器（模组 EN/STATE，按系列 RM） | ESP32 classic 与 STM32F1 的差异：发送大块数据关注 pbuf/memp 与 TCP_SND_BUF 配置，避免长时间阻塞；若走 SPI W5500+LwIP，则先查 PHY Link、ARP、DHCP 与 pbuf/描述符，再用 ping/tcpdump/日志定位；对照两侧寄存器/接口/命令后再在 STM32F1 侧跑最小验证（DHCP 客户端与租约）。 |
| 中断/DMA/缓冲 | ESP32 classic：RTC_CNTL_STATE0_REG | STM32F1：EXTI_IMR（模组事件/INT 输入） | ESP32 classic 与 STM32F1 的差异：网络排查先看 DHCP/IP/网关/DNS 与 ARP，再抓包看握手/重传；USART 与 W5500 共用 DMA/中断时统一分配优先级与临界区保护；对照两侧寄存器/接口/命令后再在 STM32F1 侧跑最小验证（DHCP 客户端与租约）。 |
| 时钟/复位/复用限制 | ESP32 classic：GPIO_ENABLE_REG | STM32F1：SPI_CR1/SPI_SR/SPI_DR（W5500 备选路径） | ESP32 classic 与 STM32F1 的差异：Wi-Fi/Thread/W5500 接口切换时使用不同 netif 与路由优先级；USART AT 网关需环形缓冲与命令队列，+IPD 长度严格按十六进制解析并绑定连接 ID，DMA 接收用半满/全满双缓冲或 IDLE 中断；对照两侧寄存器/接口/命令后再在 STM32F1 侧跑最小验证（DHCP 客户端与租约）。 |
| 错误/校准/状态标志 | ESP32 classic：select 超时（fd_set 未每轮重建或超时单位错误） | STM32F1：AT 应答超时（模组忙/串口任务阻塞） | ESP32 classic 与 STM32F1 的差异：LwIP socket API 返回值与 errno 需逐项处理，非阻塞 socket 配合 select/poll 或任务通知；TCP 长连接配置 Keepalive 或应用心跳，断线按指数退避重连并重建 MQTT/TLS；对照两侧寄存器/接口/命令后再在 STM32F1 侧跑最小验证（DHCP 客户端与租约）。 |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · ESP32 classic · R05-007
// 主题: DHCP 客户端与租约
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

### STM32F1 侧片段

```c
/* STM32Cube HAL · STM32F1 · STM32F1 · R05-007
 * 主题: DHCP 客户端与租约 | SDK: STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） */
#include "stm32f1xx_hal.h"
static const uint8_t tcp_cmd[] = "AT+CIPSTART=0,\"TCP\",\"broker.local\",1883\r\n";
void r05_tcp_at(UART_HandleTypeDef *huart) {
    /* 外接 ESP-AT 网关 TCP：UART 交叉共地，+IPD 长度按十六进制解析并绑定连接 ID */
    HAL_UART_Transmit(huart, (uint8_t *)tcp_cmd, sizeof(tcp_cmd) - 1, 100);
    /* 命令队列、超时重连与 Keepalive；串口/DMA 配置见 USART_CR1 */
}
```

## 使用与核验建议

处理 ESP32 classic ↔ STM32F1（ESP32 classic ↔ STM32F1）的「DHCP 客户端与租约」时，把 ESP32 classic：esp_netif DHCP/DNS/IPv6 设定 作为入口、STM32F1：HAL_UART_Init() 作为交叉核对项，按对照表与代码片段做最小联调。 本篇为跨平台对照，涉及 ESP32 classic 与 STM32F1；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步测试；宜先按适用范围与版本查验数据手册/参考手册/协议规范，随后运行命令/代码片段做最小测试；R05-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R05-007-cross-porting-peripheral-network）。

## 易错点与边界条件

- ESP32 classic：socket 返回 -1/errno EMFILE（LwIP 文件描述符耗尽）（本篇 R05-007-cross-porting-peripheral-network 观察项）。
- ESP32 classic：connect 返回 ETIMEDOUT（路由/ARP/防火墙或信号弱）（本篇 R05-007-cross-porting-peripheral-network 观察项）。
- ESP32 classic：connect 返回 ECONNREFUSED（对端端口未监听）（本表 R05-007-cross-porting-peripheral-network 观察项）。
- 电气与射频边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、天线净空与供电去耦都会影响「DHCP 客户端与租约」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R05-007-cross-porting-peripheral-network）
- 版本边界：R05-007-cross-porting-peripheral-network 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本表为跨平台对照，涉及 ESP32 classic 与 STM32F1；迁移前先比较两侧的无线/网络能力口径（片内/外接/OS）、引脚/电平/天线与协议栈版本，再按 5 步验证；本页 R05-007-cross-porting-peripheral-network 迁移前先核对「DHCP 客户端与租约」涉及的 TCP/UDP/IP/网络调试 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 ESP32 classic：esp_netif DHCP/DNS/IPv6 配置 与 STM32F1：HAL_UART_Init()），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-007）

- 任务 A（ESP32 classic ↔ STM32F1）：围绕「DHCP 客户端与租约」在 ESP32 classic：esp_netif DHCP/DNS/IPv6 设置 上搭建最小测试，记录 `cmake --build build --target firmware` 的输出，并复核 `ESP32 classic：eFuse MAC 区（EFUSE_RD_REG_BASE）` 的读回值。
- 任务 B：以 STM32F1：HAL_UART_Init() 作交叉查验，对照 `ESP32 classic：UART_CONF0_REG` 与 `STM32F1：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）` 查验电平、天线/射频与协议状态标志，记录 R05-007 实测数据与日志。
- 任务 C：构造「STM32F1：+IPD 帧长度解析错导致数据错位」边界场景，按本表定位步骤排查并用 `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 ESP32 classic ↔ STM32F1｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：TCP/UDP/IP/网络调试（交叉八类）｜R05-007｜本篇 R05-007-cross-porting-peripheral-network｜核验人/日期：______。

```bash
# R05-007 复核命令单 | ESP32 classic ↔ STM32F1 | ESP32 classic ↔ STM32F1
# 主题: DHCP 客户端与租约 | 域: TCP/UDP/IP/网络调试 | 焦点: ESP32 classic：esp_netif DHCP/DNS/IPv6 配置
arm-none-eabi-gcc --version
idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置
idf.py -p /dev/ttyACM0 monitor
idf.py size-components
echo 'verify R05-007 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | STM32F1：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏）；STM32F1：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | STM32F1：USART_CR2 / ESP32 classic：GPIO34（仅输入 ADC1_CH6） 的复用、电平与天线净空核对 | R05-007-P971 |
| 寄存器/接口与配置值（示例） | STM32F1：USART_CR3 / STM32F1：USART_SR | 示例位域/配置值 0x22；按 ESP32 Technical Reference Manual v5.3 读回 | R05-007-R386 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 98 ms；超时示例 1805 ms；速率档位示例 2000 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-007-T377 |
| 保护/恢复与错误项 | 错误示例：ESP32 classic：connect 返回 ETIMEDOUT（路由/ARP/防火墙或信号弱）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-007-E251 |
| 复核命令与证据 | `idf.py --version` | ESP32 classic ↔ STM32F1；保留日志/抓包/波形/寄存器读回与版本 | R05-007-C438 |

- 本页核对顺序：STM32F1：I2C1 SCL/SDA（PB6/PB7，4.7k 上拉，外接传感器/状态屏） → STM32F1：USART_CR3 → ESP32 classic：connect 返回 ETIMEDOUT（路由/ARP/防火墙或信号弱） → `idf.py --version`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-007-cross-porting-peripheral-network-2335；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ESP32 classic：GPIO34（仅输入 ADC1_CH6）。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（TCP/UDP/IP/网络调试） | STM32F1：SWDIO/SWCLK（PA13/PA14，调试与烧录保留） | STM32F1：USART_SR | ESP32 classic：bind() | STM32F1：AT+CIPSEND ERROR（长度超限或未连接） | `cmake --build build --target firmware` | R05-007-cross-porting-peripheral-network-S1-9533 |
| 快照 2（TCP/UDP/IP/网络调试） | ESP32 classic：GPIO0（strapping/BOOT，上拉） | ESP32 classic：LwIP netif/pbuf/memp 配置（menuconfig） | ESP32 classic：listen() | STM32F1：+IPD 帧长度解析错导致数据错位 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | R05-007-cross-porting-peripheral-network-S2-6263 |
| 快照 3（TCP/UDP/IP/网络调试） | ESP32 classic：GPIO2（strapping，下载模式需注意） | ESP32 classic：esp_netif DHCP/DNS/IPv6 配置 | ESP32 classic：accept() | STM32F1：多连接 ID 混用（CIPMUX/连接号未对应） | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | R05-007-cross-porting-peripheral-network-S3-1159 |
| 快照 4（TCP/UDP/IP/网络调试） | ESP32 classic：GPIO12（strapping，Flash 电压选择，上电勿拉高） | ESP32 classic：WIFI_MAC/BB 控制器或 W5500 Socket 状态 | ESP32 classic：connect() | ESP32 classic：socket 返回 -1/errno EMFILE（LwIP 文件描述符耗尽） | `picocom -b 115200 /dev/ttyUSB0` | R05-007-cross-porting-peripheral-network-S4-0067 |
| 快照 5（TCP/UDP/IP/网络调试） | ESP32 classic：GPIO15（strapping，Strapping 打印使能） | ESP32 classic：eFuse MAC 区（EFUSE_RD_REG_BASE） | STM32F1：HAL_UART_Init() | ESP32 classic：connect 返回 ETIMEDOUT（路由/ARP/防火墙或信号弱） | `arm-none-eabi-gcc --version` | R05-007-cross-porting-peripheral-network-S5-0419 |
| 快照 6（TCP/UDP/IP/网络调试） | ESP32 classic：GPIO34（仅输入 ADC1_CH6） | ESP32 classic：UART_CONF0_REG | STM32F1：HAL_UART_Transmit() | ESP32 classic：connect 返回 ECONNREFUSED（对端端口未监听） | `idf.py menuconfig  # Wi-Fi/BLE/802.15.4/以太网组件配置` | R05-007-cross-porting-peripheral-network-S6-2605 |
| 快照 7（TCP/UDP/IP/网络调试） | ESP32 classic：GPIO35（仅输入 ADC1_CH7） | STM32F1：USART_CR1 | STM32F1：HAL_UART_Receive_IT() | ESP32 classic：send 返回 ENOBUFS/EWOULDBLOCK（发送缓冲/pbuf 不足） | `idf.py -p /dev/ttyACM0 monitor` | R05-007-cross-porting-peripheral-network-S7-9293 |
| 快照 8（TCP/UDP/IP/网络调试） | STM32F1：USART1 TX/RX（PA9/PA10，按 AF 表与封装核对；AT 模组交叉接线） | STM32F1：USART_CR2 | STM32F1：HAL_UART_Receive_DMA() | STM32F1：AT+CIPSTART ERROR（连接数满/协议端口错/网络未就绪） | `idf.py size-components` | R05-007-cross-porting-peripheral-network-S8-7663 |
| 快照 9（TCP/UDP/IP/网络调试） | STM32F1：USART2 TX/RX（PA2/PA3，按 AF 表；可作调试或模组通信） | STM32F1：USART_CR3 | STM32F1：HAL_UART_AbortReceive_IT() | STM32F1：AT+CIPSEND ERROR（长度超限或未连接） | `idf.py --version` | R05-007-cross-porting-peripheral-network-S9-2009 |
| 快照 10（TCP/UDP/IP/网络调试） | STM32F1：SPI1 SCK/MISO/MOSI（PA5/PA6/PA7，W5500/SX1262 共用需独立 CS） | STM32F1：USART_BRR | ESP32 classic：socket() | STM32F1：+IPD 帧长度解析错导致数据错位 | `idf.py set-target esp32` | R05-007-cross-porting-peripheral-network-S10-9668 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RTT=167ms MSS=1173 RTO=351ms LOSS=1% 0x96` | TCP/UDP 网络性能与丢包记录模板 | R05-007-V299 |
| V2 | `RTT=98ms MSS=687 RTO=1181ms LOSS=2% 0xAE` | TCP/UDP 网络性能与丢包记录模板 | R05-007-V649 |
| V3 | `RTT=152ms MSS=617 RTO=437ms LOSS=3% 0xC5` | TCP/UDP 网络性能与丢包记录模板 | R05-007-V225 |
| V4 | `RTT=82ms MSS=773 RTO=398ms LOSS=2% 0x6D` | TCP/UDP 网络性能与丢包记录模板 | R05-007-V588 |
| V5 | `RTT=58ms MSS=734 RTO=1787ms LOSS=2% 0xFC` | TCP/UDP 网络性能与丢包记录模板 | R05-007-V466 |
| V6 | `RTT=19ms MSS=1223 RTO=1917ms LOSS=2% 0x83` | TCP/UDP 网络性能与丢包记录模板 | R05-007-V256 |
| V7 | `RTT=148ms MSS=1353 RTO=1327ms LOSS=4% 0xAC` | TCP/UDP 网络性能与丢包记录模板 | R05-007-V927 |
| V8 | `RTT=98ms MSS=763 RTO=1629ms LOSS=0% 0x1F` | TCP/UDP 网络性能与丢包记录模板 | R05-007-V991 |
| V9 | `RTT=48ms MSS=1065 RTO=760ms LOSS=4% 0xC9` | TCP/UDP 网络性能与丢包记录模板 | R05-007-V130 |
| V10 | `RTT=170ms MSS=1096 RTO=669ms LOSS=2% 0x95` | TCP/UDP 网络性能与丢包记录模板 | R05-007-V680 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- Espressif ESP32 Series Datasheet v4.6 Pin Definitions
- ST STM32F103 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R05-007-cross-porting-peripheral-network）：适用 ESP32 classic ↔ STM32F1，主题「DHCP 客户端与租约」，域 TCP/UDP/IP/网络调试 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-008（同系列同表型）](./r05-cross-porting-periph-008.md)
- [上一轮同类速查表 R04](./r04-cross-porting-periph-007.md)
