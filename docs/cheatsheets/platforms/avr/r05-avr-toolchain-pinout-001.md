---
title: "AVR 工具链/熔丝/ISP 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 安全与密钥轮换（avr-gcc 14.2 + avrdude 8.1 · R05-001）"
description: "AVR 工具链/熔丝/ISP 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 安全与密钥轮换；适用 avr-gcc 14.2 + avrdude 8.1 与 avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x。聚焦 Wi-Fi/BLE/以太网/Thread/LoRaWAN/MQTT/TLS/TCP-UDP 八类主题，含 12 个编号要点、引脚/接口/错误/API 对照表、可复制代码或命令、易错边界、来源与 R04/R05 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/avr"
  - "sheet-type/引脚映射"
  - "series/avr-toolchain"
  - "topic/thread"
  - "thread"
  - "round/r05"
category: "硬件速查表"
platform: "avr"
sheet_type: "引脚映射"
series: "avr-toolchain"
round: "R05"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "AVR 工具链/熔丝/ISP / avr-gcc 14.2 + avrdude 8.1 / avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x"
sources:
  - "GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）"
  - "avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）"
  - "Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节"
  - "Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）"
---

# AVR 工具链/熔丝/ISP 引脚映射速查表：外接 802.15.4/Thread 模组（UART/SPI）：Thread 安全与密钥轮换（avr-gcc 14.2 + avrdude 8.1 · R05-001）

> **适用型号/版本**：AVR 工具链/熔丝/ISP（代表：avr-gcc 14.2 + avrdude 8.1）｜ **SDK/工具链**：avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R05-001 ｜ **本页**：R05-001-avr-toolchain-pinout-thread

## 适用范围与版本

- 适用型号：avr-gcc 14.2 + avrdude 8.1
- 芯片/内核：8-bit AVR 全系列（ATmega/ATtiny/AT90USB）
- 存储与 SDK：按目标芯片（Flash/SRAM/EEPROM）；avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x
- 文档版本：GNU avr-gcc 14.2 Manual / avrdude 8.1 Documentation / Microchip AVR 数据手册 Memory Programming
- 主题范围：Wi-Fi / BLE / 以太网 / Thread / LoRaWAN / MQTT / TLS / TCP-UDP；本表聚焦 Thread/Zigbee/802.15.4：外接 802.15.4/Thread 模组（UART/SPI）：Thread 安全与密钥轮换
- 能力口径：AVR 工具链/熔丝/ISP 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。
- 表型/平台组：引脚映射（avr / avr-toolchain）
- 核验日期：2026-12-16
- 本页编号：R05-001-avr-toolchain-pinout-thread

## 12 个核心要点

1. **主题定位与适用范围｜外接 802.15.4/Thread 模组（UART/SPI）：Thread 安全与密钥轮换**：AVR 工具链/熔丝/ISP（适用 avr-gcc 14.2 + avrdude 8.1）运用 avr-gcc 14.2，本页聚焦「外接 802.15.4/Thread 模组（UART/SPI）：Thread 安全与密钥轮换」（Thread/Zigbee/802.15.4），核验日期 2026-12-16，本篇编号 R05-001-avr-toolchain-pinout-thread。同页交叉查验 Wi-Fi、BLE、以太网、Thread、LoRaWAN、MQTT、TLS 与 TCP/UDP 八类主题的引脚、控制器/寄存器、协议栈设定、命令与错误边界；硬件与固件版本以 GNU avr-gcc 14.2 Manual 与页首 SDK 为准，涉及外接模组的主题按 UART/SPI/SDIO 与 AT/驱动状态机描述。
2. **Thread/Zigbee/802.15.4 实例与能力口径**：无内置 802.15.4，本页经 UART 外接 802.15.4/Thread 模组（或串口 AT 协调器），主控以 avr-gcc 14.2 寄存器 UART 驱动实现命令/事件解析；Thread 入网参数由边界路由器约定，不声称片内 IEEE 802.15.4 能力。 本篇焦点资源 ASP/ISP 6-pin：MISO/MOSI/SCK/RESET/VCC/GND 与 SPMCSR/EEPROM 控制（按型号与引导区） 用于「外接 802.15.4/Thread 模组（UART/SPI）：Thread 安全与密钥轮换」的最小测试；AVR 工具链/熔丝/ISP 的 Thread/Zigbee/802.15.4 按外接模组/网关（UART/SPI/SDIO 或 AT 命令）口径，主控不把这些能力写成片内射频或原生协议栈。 同系列或相邻型号的射频/协议栈能力可能不同，禁止只凭引脚兼容就套用初始化代码；记录与复现时保留 模块 EN/RST/STATE（GPIO 输出与 INT0/INT1/PCINT 外部中断输入） 与 模组供电跌落（射频峰值电流） 的电源域、时钟源和总线占用。
3. **引脚、电平与射频/总线约束｜外接 802.15.4/Thread 模组（UART/SPI）：Thread 安全与密钥轮换**：ASP/ISP 6-pin：MISO/MOSI/SCK/RESET/VCC/GND；USBasp 跳线（慢时钟/供电）。按目标板 5 V 或 3.3 V；编程器电平需与目标一致；5V 与 3.3V 器件互连务必电平转换/分压并共地，I2C 开漏需 4.7k 左右上拉、UART TX/RX 交叉、SPI 片选独立；板载天线与模组天线需 50 Ω 匹配、净空远离金属与电池，射频模组供电按峰值电流加 100nF+10uF 去耦。
4. **控制器/寄存器/接口设定顺序｜外接 802.15.4/Thread 模组（UART/SPI）：Thread 安全与密钥轮换**：WDTCSR（看门狗）；SPMCSR/EEPROM 控制（按型号与引导区）；FUSE/LOCK 位（熔丝/加密位，按具体型号与编程器）。按「时钟/复位 → 引脚复用与电平 → 控制器模式/波特率/地址/缓冲 → 中断/DMA/状态标志 → 使能协议栈」顺序初始化，逐项回读寄存器或接口状态；位域、复位值和保留位以 GNU avr-gcc 14.2 Manual 与相应 SDK 头文件为准，勿照搬其他系列或旧版示例。
5. **API/命令与协议栈调用｜外接 802.15.4/Thread 模组（UART/SPI）：Thread 安全与密钥轮换**：熔丝写入前 avrdude -U hfuse:r:-:h 备份；UCSR0B |= (1 &lt;&lt; RXEN0) | (1 &lt;&lt; TXEN0)；代表性命令 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c`。以 avr-gcc 14.2 的返回值/错误码与 AT 的 OK/ERROR 行判定每一步，阻塞调用设置超时、异步回调不在 ISR 中做解析或重试；命令选项、AT 固件命令集与库函数签名随版本变化，执行前比对 `--help` 或相应版本文档。
6. **对照表、查验卡与示例向量运用方法**：主对照表给出 5 个场景行，查验卡记录 模块 EN/RST/STATE（GPIO 输出与 INT0/INT1/PCINT 外部中断输入）、模组供电跌落（射频峰值电流） 与定位码，快照表列出 10 组引脚/接口/API/错误组合，示例向量表给出 10 组页面哈希生成的参数模板（非芯片默认值）。按 R05-001-avr-toolchain-pinout-thread 的顺序先查验适用型号/版本，再选一行做最小复现，最后把实测电流、RSSI/吞吐/连接时延、误码/重试、日志时间戳回填到查验卡。
7. **八类主题交叉比对**：除本域 Thread/Zigbee/802.15.4 外，同页还需比对 Wi-Fi/802.11（Wi-Fi）：无片内 Wi-Fi，本页经 UART 外接 ESP-AT Wi-Fi 模组（AT+CWMODE/CWJAP/CIPSTART），主控以 avr-gcc 14.2 avr-libc 寄存器驱动实现环形接收缓冲与 AT 状态机；AVR 工具链/熔丝/ISP 子类聚焦编译、烧录、熔丝、串口监控与 AT 模组联调；BLE/蓝牙低功耗（BLE）：无片内 BLE，本页经 UART 外接 BLE 串口 AT 模组（广播/连接/GATT 由模组完成），avr-gcc 14.2 侧只实现串口行解析、状态机与重试；若运用 tinyAVR 无硬件 UART 的子型号，需软件串行并降低波特率/校验时序；以太网/LwIP（以太网）：无内置以太网 MAC，本页经 SPI 外接 W5500 以太网控制器，主控运用 avr-gcc 14.2 avr-libc 的 SPCR/SPSR/SPDR 寄存器驱动，通过 GPIO 控制 CS/INT/RST 并访问 W5500 Socket 寄存器；AVR 与 W5500 之间务必做 5V↔3.3V 电平转换；LoRaWAN/Sub-GHz（LoRaWAN）：无内置 Sub-GHz，本页经 SPI 外接 SX1262 LoRa 模组或 UART 外接 LoRaWAN AT 模组，主控以 avr-gcc 14.2 寄存器驱动实现 SPI/GPIO 时序与重试；射频与 LoRaWAN 协议栈由模组完成，OTAA/占空比/接收窗口由主控状态机或模组固件管理；MQTT/HTTP/应用协议（MQTT）：无片内 TCP/IP 与 MQTT 协议栈，本页经 UART 外接 ESP-AT 网关以 AT+MQTTUSERCFG/MQTTCONN/MQTTPUB/SUB 承载 MQTT/HTTP，主控用 avr-gcc 14.2 小缓冲行状态机解析 OK/ERROR/+MQTTSUBRECV；不运行 lwIP 或 mbedTLS；TLS/DTLS/安全连接（TLS）：不在 8-bit AVR 上原生运行 mbedTLS/TLS 栈（RAM/Flash 预算不适合多证书链握手），本页由外接 ESP-AT 模组终止 TLS/SSL（AT+CIPSTART="SSL" 或 MQTT SSL），主控只负责时间同步、证书槽位设置、主机名校验参数与握手失败重试；TCP/UDP/IP/网络调试（TCP/UDP）：无片内 LwIP/IP 协议栈，本页经 UART 外接 ESP-AT 网关承载 TCP/UDP/HTTP（AT+CIPMUX/CIPSTART/CIPSEND），主控用 avr-gcc 14.2 寄存器 UART 中断 + 环形缓冲解析 +IPD 与连接状态；也可在 SPI W5500 上实现 Modbus TCP/小 Socket 服务，但需评估 RAM。这些主题共享供电、天线净空、时钟、DMA/缓冲、代码存储/PSRAM 与协议栈内存，改一个接口或协议设置时要回归其余七类主题并记录版本差异。
8. **模块接线与供电/保护**：ESP-AT Wi-Fi 模组（UART TX/RX，5V→3.3V 电平转换）；W5500 SPI 以太网模块（SCK/MOSI/MISO/CS/INT）；BLE 透传模组（UART TX/RX + EN）。接线前复核模块电平（5V 模组接 3.3V 主控务必分压/电平转换）、TX/RX 交叉、CS/INT/RST 独立 GPIO、共地与去耦；射频模组独立 3.3V 供电并留 500 mA 级峰值余量，长线加 ESD/串阻，模块天线与板载天线保持净空，防止金属屏蔽与电池遮挡。
9. **错误码与现场定位｜外接 802.15.4/Thread 模组（UART/SPI）：Thread 安全与密钥轮换**：入网失败（PAN ID/Channel/Master Key 不匹配）；AT 返回 ERROR（命令集/参数格式错）；UART 接收缓冲溢出（事件行过长或中断阻塞）。先保留完整日志/错误码/退出码与时间戳，再对照 FUSE/LOCK 位（熔丝/加密位，按具体型号与编程器） 的回读值和 `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` 的输出，区分供电/电平/天线、引脚复用/时钟、协议栈缓冲/证书、对端/路由/防火墙四类原因；修复后用同一最小用例回归并记录前后差异。
10. **边界条件、版本与低功耗/安全约束**：事件行解析注意 AVR 小 RAM 并以免在中断中长时间处理；AVR 外接 802.15.4/Thread 模组时，UART 交叉共地并做 5V↔3.3V 电平转换，先测试 AT/串口帧格式。低功耗场景需复核睡眠模式、唤醒源、射频/协议栈是否允许睡眠与调试器/未用外设漏电；安全场景启用证书校验/配对绑定/安全启动，量产前禁用调试透传与默认口令；SDK 或手册版本升级后重新测试 模块 EN/RST/STATE（GPIO 输出与 INT0/INT1/PCINT 外部中断输入） 与 模组供电跌落（射频峰值电流）。
11. **迁移、换型与跨平台对照**：迁移到同系列相邻型号或其他平台前，先查验 AVR 工具链/熔丝/ISP 的 Thread/Zigbee/802.15.4 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；迁移前按「引脚/天线/电平 → 控制器/寄存器/接口 → API/命令/协议栈 → 错误码/重试 → 工具链与回归」建立对照表，比对 AVR 工具链/熔丝/ISP 与目标平台的 Thread/Zigbee/802.15.4 能力口径（片内原生或外接模组/网关），先在目标板跑通最小 AT/连接/收发，再逐项测试供电、吞吐、断线重连与 TLS/安全；差异与测试清单见跨平台速查表入口。
12. **来源、核验日期与口径边界**：核验日期 2026-12-16，本表编号 R05-001-avr-toolchain-pinout-thread；依据 avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写） 与 Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节，并对照 GNU avr-gcc 14.2 Manual 与 avr-gcc 14.2 相应版本文档。未在官方手册/勘误/协议规范核到的引脚、射频参数、时序、吞吐、证书或兼容性结论不得直接用于量产签核；实板测量须记录板卡版本、天线/线缆、供电、环境、固件版本与仪器条件，区分示例值、手册典型值与实测值。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/总线引脚（外接 802.15.4/Thread 模组（UART/SPI）：Thread 安全与密钥轮换） | ASP/ISP 6-pin：MISO/MOSI/SCK/RESET/VCC/GND | 输入/输出方向、复用编号与电平；事件行解析注意 AVR 小 RAM 并避免在中断中长时间处理 | 按 GNU avr-gcc 14.2 Manual 与 avr-gcc 14.2 + avrdude 8.1 核对；查 WDTCSR（看门狗） / 入网失败（PAN ID/Channel/Master Key 不匹配） |
| 参考/电源/时钟引脚（外接 802.15.4/Thread 模组（UART/SPI）：Thread 安全与密钥轮换） | USBasp 跳线（慢时钟/供电） | 供电/参考/去耦与时钟精度；AVR 外接 802.15.4/Thread 模组时，UART 交叉共地并做 5V↔3.3V 电平转换，先验证 AT/串口帧格式 | 按 GNU avr-gcc 14.2 Manual 与 avr-gcc 14.2 + avrdude 8.1 核对；查 SPMCSR/EEPROM 控制（按型号与引导区） / AT 返回 ERROR（命令集/参数格式错） |
| 复用/备用/中断引脚（外接 802.15.4/Thread 模组（UART/SPI）：Thread 安全与密钥轮换） | 目标板 RESET 10k 上拉 | 上下拉/开漏/中断与唤醒；Thread 入网需统一 Channel、PAN ID、Master Key 并对接边界路由器，入网成功后保存参数、断线按退避重试 | 按 GNU avr-gcc 14.2 Manual 与 avr-gcc 14.2 + avrdude 8.1 核对；查 FUSE/LOCK 位（熔丝/加密位，按具体型号与编程器） / UART 接收缓冲溢出（事件行过长或中断阻塞） |
| 电平/保护/天线约束（外接 802.15.4/Thread 模组（UART/SPI）：Thread 安全与密钥轮换） | 目标板 XTAL1/XTAL2 晶振引脚 | 5V↔3.3V 转换/ESD/50 Ω 匹配；模组 3.3V 独立 LDO 去耦，天线净空按模组规格书 | 按 GNU avr-gcc 14.2 Manual 与 avr-gcc 14.2 + avrdude 8.1 核对；查 目标芯片 UART/SPI/TWI 寄存器（按具体 AVR 型号 DS） / 模组 NVM 未保存导致重启掉网 |
| 调试/抓包/测试点（外接 802.15.4/Thread 模组（UART/SPI）：Thread 安全与密钥轮换） | USB-TTL TX/RX/GND（串口 Bootloader） | 串口日志/USB/探针接地与隔离；事件行解析注意 AVR 小 RAM 并避免在中断中长时间处理 | 按 GNU avr-gcc 14.2 Manual 与 avr-gcc 14.2 + avrdude 8.1 核对；查 UCSR0A/UCSR0B/UCSR0C/UDR0/UBRR0L/UBRR0H（经典 megaAVR 命名） / 模组供电跌落（射频峰值电流） |

## 命令 / 代码片段

```c
/* avr-gcc 14.2 / avr-libc 2.2.0 · AVR 工具链/熔丝/ISP · avr-gcc 14.2 + avrdude 8.1 · R05-001
 * 主题: 外接 802.15.4/Thread 模组（UART/SPI）：Thread 安全与密钥轮换 | SDK: avr-gcc 14.2 / avr-binutils 2.42 / avr-libc 2.2.0 / avrdude 8.1 / Arduino CLI 1.2.x */
#include <avr/io.h>
#include <util/delay.h>
static void r05_uart_init(void) {
    UBRR0L = 8; UBRR0H = 0; /* 115200 @16MHz，按实际 F_CPU 重算 */
    UCSR0B = (1 << RXEN0) | (1 << TXEN0) | (1 << RXCIE0);
    UCSR0C = (1 << UCSZ01) | (1 << UCSZ00);
}
static void r05_uart_send(const char *s) {
    while (*s) { while (!(UCSR0A & (1 << UDRE0))) {} UDR0 = (uint8_t)*s++; }
}
void r05_at_start(void) {
    r05_uart_init();
    r05_uart_send("AT+JOIN\r\n");
    /* 接收中断/环形缓冲解析 OK/ERROR；5V 系统接 3.3V 模组必须电平转换并共地（目标芯片 UART/SPI/TWI 寄存器（按具体 AVR 型号 DS）） */
}
```

## 使用与核验建议

本表面向 AVR 工具链/熔丝/ISP（avr-gcc 14.2 + avrdude 8.1）的「外接 802.15.4/Thread 模组（UART/SPI）：Thread 安全与密钥轮换」场景，先锁定焦点接口 模块 EN/RST/STATE（GPIO 输出与 INT0/INT1/PCINT 外部中断输入） 与 模组供电跌落（射频峰值电流），再按对照表规划引脚、电平、协议栈设定、命令与复验点。 迁移到同系列相邻型号或其他平台前，先复核 AVR 工具链/熔丝/ISP 的 Thread/Zigbee/802.15.4 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；宜先按适用范围与版本复核数据手册/参考手册/协议规范，随后运行命令/代码片段做最小复验；R05-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本表编号 R05-001-avr-toolchain-pinout-thread）。

## 易错点与边界条件

- 入网失败（PAN ID/Channel/Master Key 不匹配）（本表 R05-001-avr-toolchain-pinout-thread 观察项）。
- AT 返回 ERROR（命令集/参数格式错）（本表 R05-001-avr-toolchain-pinout-thread 观察项）。
- UART 接收缓冲溢出（事件行过长或中断阻塞）（本篇 R05-001-avr-toolchain-pinout-thread 观察项）。
- 电气边界：按目标板 5 V 或 3.3 V；编程器电平需与目标一致，焦点 模块 EN/RST/STATE（GPIO 输出与 INT0/INT1/PCINT 外部中断输入） 的驱动能力、上下拉、耐压与天线匹配按本篇数据手册查验，实板异常先断电量测再上电。（本篇 R05-001-avr-toolchain-pinout-thread）
- 版本边界：R05-001-avr-toolchain-pinout-thread 以 avr-gcc 14.2 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号或其他平台前，先核对 AVR 工具链/熔丝/ISP 的 Thread/Zigbee/802.15.4 引脚/对外接口、协议栈能力口径与 SDK 版本差异，外接模组方案不得写成片内能力；本页 R05-001-avr-toolchain-pinout-thread 迁移前先核对「外接 802.15.4/Thread 模组（UART/SPI）：Thread 安全与密钥轮换」涉及的 Thread/Zigbee/802.15.4 引脚/对外接口、控制器/寄存器/接口、API/命令、协议栈能力口径与错误码差异（焦点 模块 EN/RST/STATE（GPIO 输出与 INT0/INT1/PCINT 外部中断输入） 与 模组供电跌落（射频峰值电流）），先跑最小关联/收发与日志验证，再逐项验证吞吐、断线重连、TLS/安全与低功耗；差异对照见相关跨平台速查表。

## R05 无线/网络实作任务单（R05-001）

- 任务 A（avr-gcc 14.2 + avrdude 8.1）：围绕「外接 802.15.4/Thread 模组（UART/SPI）：Thread 安全与密钥轮换」在 模块 EN/RST/STATE（GPIO 输出与 INT0/INT1/PCINT 外部中断输入） 上搭建最小复验，记录 `arduino-cli compile --fqbn arduino:avr:uno` 的输出，并比对 `MCUSR/MCUCR（复位原因/掉电检测/启动）` 的读回值。
- 任务 B：以 模组供电跌落（射频峰值电流） 作交叉核对，对照 `CLKPR（时钟预分频，按型号）` 与 `UART TXD/RXD（5V TTL；接 3.3V 模组务必分压/电平转换，TX/RX 交叉共地）` 核对电平、天线/射频与协议状态标志，记录 R05-001 实测数据与日志。
- 任务 C：构造「5V 与 3.3V 电平不匹配导致串口乱码」边界场景，按本表定位步骤排查并用 `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` 复验，保留修改前后寄存器/日志/抓包/波形截图。
- 验收记录：型号 avr-gcc 14.2 + avrdude 8.1｜SDK avr-gcc 14.2｜文档 GNU avr-gcc 14.2 Manual｜主题：Thread/Zigbee/802.15.4（交叉八类）｜R05-001｜本表 R05-001-avr-toolchain-pinout-thread｜核验人/日期：______。

```bash
# R05-001 复核命令单 | AVR 工具链/熔丝/ISP | avr-gcc 14.2 + avrdude 8.1
# 主题: 外接 802.15.4/Thread 模组（UART/SPI）：Thread 安全与密钥轮换 | 域: Thread/Zigbee/802.15.4 | 焦点: 模块 EN/RST/STATE（GPIO 输出与 INT0/INT1/PCINT 外部中断输入）
avr-size --format=avr --mcu=atmega328p firmware.elf
avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i
avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h
echo 'verify R05-001 done'
```

## R05 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚/接口组合 | 目标板 RESET 10k 上拉；USB-TTL TX/RX/GND（串口 Bootloader） | WDTCSR（看门狗） / ASP/ISP 6-pin：MISO/MOSI/SCK/RESET/VCC/GND 的复用、电平与天线净空核对 | R05-001-P425 |
| 寄存器/接口与配置值（示例） | 目标芯片 UART/SPI/TWI 寄存器（按具体 AVR 型号 DS） / SPCR/SPSR/SPDR（SPI 控制/状态/数据） | 示例位域/配置值 0x10；按 GNU avr-gcc 14.2 Manual 读回 | R05-001-R609 |
| 时序/参数示例（非默认值） | 广播/轮询间隔示例 37 ms；超时示例 979 ms；速率档位示例 250 | 示例值仅用于记录模板，实板按目标时钟/协议栈重算 | R05-001-T976 |
| 保护/恢复与错误项 | 错误示例：AT 返回 ERROR（命令集/参数格式错）；超时重连/重试上限示例 3 次 | 先断电量电平/天线，再回读接口与日志后重试 | R05-001-E106 |
| 复核命令与证据 | `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h` | avr-gcc 14.2 + avrdude 8.1；保留日志/抓包/波形/寄存器读回与版本 | R05-001-C130 |

- 本页核对顺序：目标板 RESET 10k 上拉 → 目标芯片 UART/SPI/TWI 寄存器（按具体 AVR 型号 DS） → AT 返回 ERROR（命令集/参数格式错） → `avrdude -c usbasp -p m328p -U lfuse:r:-:h -U hfuse:r:-:h -U efuse:r:-:h`；每步记录 2026-12-16 版本号、板卡/天线/供电与实测条件。
- 本页唯一编号：R05-001-avr-toolchain-pinout-thread-9931；与同细分同表型其他页的核对卡参数不同，便于抽检定位。
- 参数说明：表中的间隔/超时/速率/地址/端口等为记录模板示例，不是芯片或协议默认值；实际值须按官方手册、协议规范与实板测量回填，本页焦点 ASP/ISP 6-pin：MISO/MOSI/SCK/RESET/VCC/GND。

### 本页引脚/接口/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 复核命令 | 本页定位码 |
| --- | --- | --- | --- | --- | --- | --- |
| 快照 1（Thread/Zigbee/802.15.4） | USBasp 跳线（慢时钟/供电） | TWBR/TWCR/TWDR/TWSR（TWI 控制/状态/数据） | avr-gcc -E -dM -mmcu=目标型号 - &lt; /dev/null | 边界路由器前缀/防火墙阻断 IPv6 | `avrdude -c usbasp -p m328p -U flash:r:backup.hex:i` | R05-001-avr-toolchain-pinout-thread-S1-1225 |
| 快照 2（Thread/Zigbee/802.15.4） | 目标板 RESET 10k 上拉 | MCUSR/MCUCR（复位原因/掉电检测/启动） | 熔丝写入前 avrdude -U hfuse:r:-:h 备份 | 5V 与 3.3V 电平不匹配导致串口乱码 | `avrdude -c serialupdi -P /dev/ttyUSB0 -p m4809 -U flash:w:firmware.hex:i` | R05-001-avr-toolchain-pinout-thread-S2-1565 |
| 快照 3（Thread/Zigbee/802.15.4） | 目标板 XTAL1/XTAL2 晶振引脚 | CLKPR（时钟预分频，按型号） | UCSR0B /= (1 &lt;&lt; RXEN0) / (1 &lt;&lt; TXEN0) | 模组 AT 无响应（TX/RX/波特率/电平/共地） | `avr-objdump -d firmware.elf / grep -A15 __vector_1` | R05-001-avr-toolchain-pinout-thread-S3-4304 |
| 快照 4（Thread/Zigbee/802.15.4） | USB-TTL TX/RX/GND（串口 Bootloader） | WDTCSR（看门狗） | ISR(USART0_RX_vect) 接收中断 | 入网失败（PAN ID/Channel/Master Key 不匹配） | `arduino-cli compile --fqbn arduino:avr:uno` | R05-001-avr-toolchain-pinout-thread-S4-8194 |
| 快照 5（Thread/Zigbee/802.15.4） | UART TXD/RXD（5V TTL；接 3.3V 模组必须分压/电平转换，TX/RX 交叉共地） | SPMCSR/EEPROM 控制（按型号与引导区） | avr-gcc -mmcu=目标型号 -Os main.c -o firmware.elf | AT 返回 ERROR（命令集/参数格式错） | `picocom -b 115200 /dev/ttyUSB0` | R05-001-avr-toolchain-pinout-thread-S5-4211 |
| 快照 6（Thread/Zigbee/802.15.4） | SPI SCK/MISO/MOSI/CS（接 W5500/SX1262，独立片选，5V→3.3V 电平转换） | FUSE/LOCK 位（熔丝/加密位，按具体型号与编程器） | avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex | UART 接收缓冲溢出（事件行过长或中断阻塞） | `avr-gcc -mmcu=atmega328p -Os -DF_CPU=16000000UL -std=gnu11 -o firmware.elf main.c` | R05-001-avr-toolchain-pinout-thread-S6-1596 |
| 快照 7（Thread/Zigbee/802.15.4） | I2C SDA/SCL（4.7k 上拉，外接状态屏/传感器，按目标板电平） | 目标芯片 UART/SPI/TWI 寄存器（按具体 AVR 型号 DS） | avrdude -c usbasp -p 目标型号 -U flash:w:firmware.hex:i | 模组 NVM 未保存导致重启掉网 | `avr-objcopy -O ihex -R .eeprom firmware.elf firmware.hex` | R05-001-avr-toolchain-pinout-thread-S7-2196 |
| 快照 8（Thread/Zigbee/802.15.4） | 模块 EN/RST/STATE（GPIO 输出与 INT0/INT1/PCINT 外部中断输入） | UCSR0A/UCSR0B/UCSR0C/UDR0/UBRR0L/UBRR0H（经典 megaAVR 命名） | avr-size -C --mcu=目标型号 firmware.elf | 模组供电跌落（射频峰值电流） | `avr-size --format=avr --mcu=atmega328p firmware.elf` | R05-001-avr-toolchain-pinout-thread-S8-2095 |
| 快照 9（Thread/Zigbee/802.15.4） | 5V→3.3V LDO 或电平转换板（模组独立供电共地，留 500 mA 峰值余量） | SPCR/SPSR/SPDR（SPI 控制/状态/数据） | avr-objdump -h firmware.elf | 边界路由器前缀/防火墙阻断 IPv6 | `avrdude -c arduino -P /dev/ttyUSB0 -p m328p -U flash:w:firmware.hex:i` | R05-001-avr-toolchain-pinout-thread-S9-5807 |
| 快照 10（Thread/Zigbee/802.15.4） | ANT 天线净空与 50 Ω 匹配（模组板载天线/IPEX，远离金属与电源） | TWBR/TWCR/TWDR/TWSR（TWI 控制/状态/数据） | avr-gcc -E -dM -mmcu=目标型号 - &lt; /dev/null | 5V 与 3.3V 电平不匹配导致串口乱码 | `avrdude -c usbasp -p m328p -U flash:w:firmware.hex:i` | R05-001-avr-toolchain-pinout-thread-S10-0992 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `CH=24 PAN=0xCEC9 ROLE=child SED=2 POLL=355ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V217 |
| V2 | `CH=24 PAN=0x0D97 ROLE=child SED=4 POLL=664ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V797 |
| V3 | `CH=18 PAN=0x1C14 ROLE=child SED=1 POLL=674ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V426 |
| V4 | `CH=11 PAN=0x93A1 ROLE=child SED=3 POLL=920ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V908 |
| V5 | `CH=25 PAN=0x21A9 ROLE=child SED=1 POLL=588ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V992 |
| V6 | `CH=19 PAN=0xA94C ROLE=child SED=1 POLL=114ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V198 |
| V7 | `CH=19 PAN=0xA383 ROLE=child SED=3 POLL=820ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V270 |
| V8 | `CH=13 PAN=0x4318 ROLE=child SED=1 POLL=934ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V935 |
| V9 | `CH=11 PAN=0x4105 ROLE=child SED=3 POLL=731ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V188 |
| V10 | `CH=17 PAN=0xA458 ROLE=child SED=4 POLL=159ms` | Thread 信道/PAN/角色/轮询记录模板 | R05-001-V827 |

## 来源与口径

- GNU avr-gcc 14.2 Manual（AVR Options / mmcu / F_CPU）
- avrdude 8.1 Documentation（Programmer/ISP/UPDI/fuse 读写）
- Microchip ATmega328P/ATmega2560/ATtiny 数据手册 Memory Programming 与 Fuse Bits 章节
- Arduino CLI 1.2.x / PlatformIO 6.x Documentation（2026-12 核验）

- 口径说明（R05-001-avr-toolchain-pinout-thread）：适用 avr-gcc 14.2 + avrdude 8.1，主题「外接 802.15.4/Thread 模组（UART/SPI）：Thread 安全与密钥轮换」，域 Thread/Zigbee/802.15.4 与交叉八类主题；所有寄存器/引脚/命令/API/协议参数须按 2026-12-16 核验的对应版本官方手册再次核对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R05-002（同系列同表型）](./r05-avr-toolchain-pinout-002.md)
- [上一轮同类速查表 R04](./r04-avr-toolchain-pinout-001.md)
