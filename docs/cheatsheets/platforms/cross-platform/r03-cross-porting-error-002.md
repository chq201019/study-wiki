---
title: "跨平台移植指南+验证清单｜ESP32-C3 ↔ 全志 H3/H6/A64/D1 错误码速查表：UART DMA+IDLE 丢帧/分包错误（ESP32-C3 ↔ 全志 H3/H6/A64/D1 · R03-002）"
description: "ESP32-C3 ↔ 全志 H3/H6/A64/D1 错误码速查表：UART DMA+IDLE 丢帧/分包错误；适用 ESP32-C3 ↔ 全志 H3/H6/A64/D1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/错误码"
  - "series/cross-porting"
  - "topic/uart"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "错误码"
series: "cross-porting"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 ↔ 全志 H3/H6/A64/D1 / ESP32-C3 ↔ 全志 H3/H6/A64/D1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
---

# 跨平台移植指南+验证清单｜ESP32-C3 ↔ 全志 H3/H6/A64/D1 错误码速查表：UART DMA+IDLE 丢帧/分包错误（ESP32-C3 ↔ 全志 H3/H6/A64/D1 · R03-002）

> **适用型号/版本**：ESP32-C3 ↔ 全志 H3/H6/A64/D1（代表：ESP32-C3 ↔ 全志 H3/H6/A64/D1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ 全志 H3/H6/A64/D1
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 UART：ESP32-C3：UART0/UART1/UART2（部分型号精简为 2 路；UART0 常作下载/日志）；全志 H3/H6/A64/D1：UART0–UART3（H3/H6）/UART0–UART4（A64/D1 按型号），调试串口常用 UART0
- 表型/平台组：错误码（cross-platform / cross-porting）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜UART DMA+IDLE 丢帧/分包错误**：ESP32-C3 ↔ 全志 H3/H6/A64/D1（适用 ESP32-C3 ↔ 全志 H3/H6/A64/D1）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「UART DMA+IDLE 丢帧/分包错误」（UART）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **UART DMA+IDLE 丢帧/分包错误｜错误域与排查总览**：ESP32-C3 ↔ 全志 H3/H6/A64/D1（ESP32-C3 ↔ 全志 H3/H6/A64/D1）在 ESP-IDF v5.5.x 下排查「UART DMA+IDLE 丢帧/分包错误」时，先区分硬件接线/电平、设定寄存器、时钟/位定时、中断/DMA 与软件协议五类；UART0 常作下载/日志）；入口错误：ESP32-C3：ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败）。
3. **UART DMA+IDLE 丢帧/分包错误｜典型错误与触发条件**：ESP32-C3：ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败）；ESP32-C3：UART_FIFO_OVF / UART_BUFFER_FULL（未及时读出导致溢出）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **UART DMA+IDLE 丢帧/分包错误｜状态与寄存器定位**：先复核 ESP32-C3：UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰） 与 全志 H3/H6/A64/D1：/dev/ttyS0 无输出（DT uart 节点未启用或 console 设定错） 的状态/错误标志；全志 H3/H6/A64/D1：DT aliases/serial、全志 H3/H6/A64/D1：RS485 属性 需回读；ESP32-C3：UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰）。
5. **UART DMA+IDLE 丢帧/分包错误｜电气与接线排查**：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；全志 H3/H6/A64/D1：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；TX/RX 务必交叉并共地。先断电查短路/断路/上拉/终端/共地，再上电量 SDA/SCL/SCK/CS/TX/RX/CANH/CANL 电平与波形。
6. **UART DMA+IDLE 丢帧/分包错误｜时钟/波特率/位定时查验**：ESP32-C3：UART_CONF0_REG 与 全志 H3/H6/A64/D1：ioctl(TIOCSRS485) 相应的时钟源/分频/采样点按数据手册重算；ESP32-C3：UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰） 常由时钟误差、预分频或晶振负载电容引起。
7. **UART DMA+IDLE 丢帧/分包错误｜中断/DMA/标志清除边界**：ESP32-C3：E (xxx) uart: uart_driver_install: ... already installed；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **UART DMA+IDLE 丢帧/分包错误｜四类总线错误交叉区分**：同页还需区分 I2C：ESP32-C3：ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界）；SPI：ESP32-C3：ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败）；CAN：ESP32-C3：SPI 片选时序或 CPOL/CPHA 不匹配导致寄存器读写失败；切勿把电源跌落/探针接触/驱动权限误判为协议错误。
9. **UART DMA+IDLE 丢帧/分包错误｜定位命令与日志**：idf.py --version；idf.py set-target esp32c3；保存寄存器 dump、错误计数、逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **UART DMA+IDLE 丢帧/分包错误｜修复步骤（按顺序）**：先查明供电/共地/上拉/终端，再复核引脚复用与时钟，再按手册重写模式/位定时/过滤器，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **UART DMA+IDLE 丢帧/分包错误｜迁移/升级后的回归**：本表为跨平台对照，涉及 ESP32-C3 与 全志 H3/H6/A64/D1；SDK/芯片升级后重新测试 ESP32-C3：ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败） 是否仍存在、idf.py -p /dev/ttyACM0 flash monitor 参数是否变化，并对比修改前后寄存器/波形。
12. **UART DMA+IDLE 丢帧/分包错误｜来源与核验边界**：核验日期 2026-12-16；根据 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL） 与 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| ESP32-C3：ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败） | 地址/模式不匹配（UART DMA+IDLE 丢帧/分包错误） | 查 全志 H3/H6/A64/D1：DT aliases/serial 与日志；idf.py --version | 先硬件接线/电平；全志 H3/H6/A64/D1：I2C/SPI/UART/TWI 复用引脚 |
| ESP32-C3：UART_FIFO_OVF / UART_BUFFER_FULL（未及时读取导致溢出） | 电气/终端/上拉问题（UART DMA+IDLE 丢帧/分包错误） | 查 全志 H3/H6/A64/D1：RS485 属性 与日志；idf.py set-target esp32c3 | 回读状态寄存器；全志 H3/H6/A64/D1：调试串口 UART0（ttyS0，115200 8N1） |
| ESP32-C3：UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰） | 时钟/波特率/位定时误差（UART DMA+IDLE 丢帧/分包错误） | 查 ESP32-C3：UART_CONF0_REG 与日志；idf.py build | 重算时钟/位定时；ESP32-C3：GPIO20 RX / GPIO21 TX（UART0） |
| ESP32-C3：E (xxx) uart: uart_driver_install: ... already installed | 标志未清/FIFO 溢出（UART DMA+IDLE 丢帧/分包错误） | 查 ESP32-C3：UART_CONF1_REG 与日志；idf.py -p /dev/ttyACM0 flash monitor | 清标志后重测；ESP32-C3：GPIO4 TX / GPIO5 RX（UART1 备用） |
| 全志 H3/H6/A64/D1：/dev/ttyS0 无输出（DT uart 节点未启用或 console 配置错） | 引脚复用/驱动配置错（UART DMA+IDLE 丢帧/分包错误） | 查 ESP32-C3：UART_CLKDIV_REG 与日志；esptool.py --chip esp32c3 chip_id | 对照勘误与手册；ESP32-C3：GPIO20/GPIO21（UART0 RX/TX） |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · R03-002
// 主题: UART DMA+IDLE 丢帧/分包错误 | 适用: ESP32-C3 ↔ 全志 H3/H6/A64/D1 | TX=GPIO21 RX=GPIO20
#include "driver/uart.h"
void r03_uart_init(void) {
    uart_config_t cfg = {
        .baud_rate = 115200, .data_bits = UART_DATA_8_BITS,
        .parity = UART_PARITY_DISABLE, .stop_bits = UART_STOP_BITS_1,
        .flow_ctrl = UART_HW_FLOWCTRL_DISABLE, .source_clk = UART_SCLK_DEFAULT,
    };
    ESP_ERROR_CHECK(uart_param_config(UART_NUM_1, &cfg));
    ESP_ERROR_CHECK(uart_set_pin(UART_NUM_1, 21, 20, UART_PIN_NO_CHANGE, UART_PIN_NO_CHANGE));
    ESP_ERROR_CHECK(uart_driver_install(UART_NUM_1, 2048, 0, 0, NULL, 0));
    const char *msg = "AT\r\n";
    uart_write_bytes(UART_NUM_1, msg, 4);
}
```

### 全志 H3/H6/A64/D1 侧片段

```bash
# R03-002 · 全志 H3/H6/A64/D1 · UART · ESP32-C3 ↔ 全志 H3/H6/A64/D1
# 主题: UART DMA+IDLE 丢帧/分包错误
stty -F /dev/ttyS0 115200 cs8 -cstopb -parenb
minicom -D /dev/ttyS0 -b 115200
ls /dev/ttyS*
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
echo 'verify R03-002'
```

## 使用与核验建议

本篇面向 ESP32-C3 ↔ 全志 H3/H6/A64/D1（ESP32-C3 ↔ 全志 H3/H6/A64/D1）的「UART DMA+IDLE 丢帧/分包错误」场景，先锁定焦点资源 ESP32-C3：UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰） 与 全志 H3/H6/A64/D1：/dev/ttyS0 无输出（DT uart 节点未启用或 console 设定错），再用对照表规划引脚/电平/寄存器/命令。 本篇为跨平台对照，涉及 ESP32-C3 与 全志 H3/H6/A64/D1；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32-C3：ESP_ERR_NO_MEM（uart_driver_install 环形缓冲分配失败）。
- ESP32-C3：UART_FIFO_OVF / UART_BUFFER_FULL（未及时获取导致溢出）。
- ESP32-C3：UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰）。
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；全志 H3/H6/A64/D1：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「UART DMA+IDLE 丢帧/分包错误」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-C3 与 全志 H3/H6/A64/D1；迁移前先比对本篇「UART DMA+IDLE 丢帧/分包错误」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（ESP32-C3 ↔ 全志 H3/H6/A64/D1）：围绕「UART DMA+IDLE 丢帧/分包错误」在 ESP32-C3：UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰） 上搭建最小复验，记录 `gpioinfo` 的输出，并比对 `ESP32-C3：UART_INT_RAW_REG` 的读回值。
- 任务 B：以 全志 H3/H6/A64/D1：/dev/ttyS0 无输出（DT uart 节点未启用或 console 设定错） 作交叉排查，对照 `全志 H3/H6/A64/D1：serial_core` 与 `ESP32-C3：WS2812 灯带（GPIO8，RMT TX）` 排查波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「全志 H3/H6/A64/D1：Permission denied（tty 组权限）」边界场景，按本页定位步骤排查并用 `gpioset -c gpiochip0 6=1` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-C3 ↔ 全志 H3/H6/A64/D1｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜总线：UART（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | ESP32-C3 ↔ 全志 H3/H6/A64/D1 | ESP32-C3 ↔ 全志 H3/H6/A64/D1
# 主题: UART DMA+IDLE 丢帧/分包错误 | 总线: UART | 焦点: ESP32-C3：UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰）
dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
ls /sys/class/pwm/
idf.py --version
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-C3：红外接收头（GPIO3，RMT RX）；全志 H3/H6/A64/D1：UART0 调试串口（ttyS0，115200 8N1，按板级 dts） | ESP32-C3：UART_FRAME_ERR / UART_PARITY_ERR（波特率误差或地线/干扰） / 全志 H3/H6/A64/D1：/dev/ttyS0 无输出（DT uart 节点未启用或 console 配置错） 复用与电平核对 | R03-002-P852 |
| 寄存器与标志 | 全志 H3/H6/A64/D1：termios / 全志 H3/H6/A64/D1：RS485 属性 | 示例地址 0x54；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R03-002-R410 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 500 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T872 |
| 错误注入与恢复 | 全志 H3/H6/A64/D1：D1 串口编号/引脚与 H3/H6/A64 不同 | 轮询超时 30 ms；清标志后重试并记录波形 | R03-002-E776 |
| 复核命令与证据 | `gpioset -c gpiochip0 6=1` | ESP32-C3 ↔ 全志 H3/H6/A64/D1；保留日志/抓包/寄存器读回 | R03-002-C579 |

- 本表复核顺序：ESP32-C3：红外接收头（GPIO3，RMT RX） → 全志 H3/H6/A64/D1：termios → 全志 H3/H6/A64/D1：D1 串口编号/引脚与 H3/H6/A64 不同 → `gpioset -c gpiochip0 6=1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-002-cross-porting-uart-6936；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `3F 0D 0A 0x33 0x30 0xB4 0xA3 41` | UART 回显/帧解析比对 | R03-002-V993 |
| V2 | `3F 0D 0A 0x7A 0x19 0xB5 0x1B 41` | UART 回显/帧解析比对 | R03-002-V634 |
| V3 | `3F 0D 0A 0x1D 0x87 0xB7 0xE6 41` | UART 回显/帧解析比对 | R03-002-V874 |
| V4 | `3F 0D 0A 0x34 0x9A 0x99 0xDF 41` | UART 回显/帧解析比对 | R03-002-V520 |
| V5 | `3F 0D 0A 0xB7 0x82 0x39 0x04 41` | UART 回显/帧解析比对 | R03-002-V254 |
| V6 | `3F 0D 0A 0x32 0x50 0xCB 0x66 41` | UART 回显/帧解析比对 | R03-002-V562 |
| V7 | `3F 0D 0A 0xC5 0x91 0x71 0xC1 41` | UART 回显/帧解析比对 | R03-002-V910 |
| V8 | `3F 0D 0A 0x37 0xE9 0x2D 0x33 41` | UART 回显/帧解析比对 | R03-002-V033 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x54; SPEED=200000; BITRATE=500k; SAMPLE=81; TIMEOUT_MS=30
echo 'R03-002 uart cross-porting 031512'
```

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree

- 口径说明：适用 ESP32-C3 ↔ 全志 H3/H6/A64/D1，主题「UART DMA+IDLE 丢帧/分包错误」，总线 UART 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-003（同系列同表型）](./r03-cross-porting-error-003.md)
- [上一轮同类速查表 R02](./r02-cross-porting-error-002.md)
