---
title: "跨平台 API 对照｜ESP32 classic ↔ 全志 H3/H6/A64/D1 模块接线速查表：SPI TFT/OLED 屏模块接线（ESP32 classic ↔ 全志 H3/H6/A64/D1 · R03-007）"
description: "ESP32 classic ↔ 全志 H3/H6/A64/D1 模块接线速查表：SPI TFT/OLED 屏模块接线；适用 ESP32 classic ↔ 全志 H3/H6/A64/D1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-api"
  - "topic/spi"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-api"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ 全志 H3/H6/A64/D1 / ESP32 classic ↔ 全志 H3/H6/A64/D1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
---

# 跨平台 API 对照｜ESP32 classic ↔ 全志 H3/H6/A64/D1 模块接线速查表：SPI TFT/OLED 屏模块接线（ESP32 classic ↔ 全志 H3/H6/A64/D1 · R03-007）

> **适用型号/版本**：ESP32 classic ↔ 全志 H3/H6/A64/D1（代表：ESP32 classic ↔ 全志 H3/H6/A64/D1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-007

## 适用范围与版本

- 适用型号：ESP32 classic ↔ 全志 H3/H6/A64/D1
- 芯片/内核：Xtensa LX6 双核 240 MHz / ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；ESP-IDF v5.5.x / arduino-esp32 3.3.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 SPI：ESP32 classic：SPI2/SPI3（SPI1 通常用于内部 Flash，不宜外设；QSPI 按型号）；全志 H3/H6/A64/D1：SPI0/SPI1（H3/H6/A64/D1，按型号与板级 DT；部分用于 SPI NOR 启动）
- 表型/平台组：模块接线（cross-platform / cross-api）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜SPI TFT/OLED 屏模块接线**：ESP32 classic ↔ 全志 H3/H6/A64/D1（适用 ESP32 classic ↔ 全志 H3/H6/A64/D1）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「SPI TFT/OLED 屏模块接线」（SPI）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **SPI 模块与平台匹配**：ESP32 classic ↔ 全志 H3/H6/A64/D1（ESP32 classic ↔ 全志 H3/H6/A64/D1）接「SPI TFT/OLED 屏模块接线」模块前，先核实模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；全志 H3/H6/A64/D1：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 一致；ESP32 classic：SPI2/SPI3（SPI1 通常用于内部 Flash，不宜外设；信号线以 全志 H3/H6/A64/D1：SPI TFT（spidev + GPIO 控制） 与 ESP32 classic：GPIO13 MOSI / GPIO12 MISO / GPIO14 SCK / GPIO15 CS（HSPI/SPI2） 为候选。
3. **SPI TFT/OLED 屏模块接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；先复核 ESP32 classic：GPIO23/25/26/27（VSPI/LEDC/普通 IO） 与 全志 H3/H6/A64/D1：SPI0/SPI1 CLK/MOSI/MISO/CS 按 pinctrl-sunxi 与板级 DT 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **SPI TFT/OLED 屏模块接线｜信号线与上拉/终端**：ESP32 classic：GPIO23/25/26/27（VSPI/LEDC/普通 IO）；全志 H3/H6/A64/D1：SPI0/SPI1 CLK/MOSI/MISO/CS 按 pinctrl-sunxi 与板级 DT；GPIO 矩阵可重映射但避开 Flash/PSRAM 与 strapping 引脚。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **SPI TFT/OLED 屏模块接线｜电平转换与保护**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；全志 H3/H6/A64/D1：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **SPI TFT/OLED 屏模块接线｜四类总线接线交叉查验**：同页还需查验 I2C：ESP32 classic：GPIO21 SDA / GPIO22 SCL（I2C1 常用）；UART：全志 H3/H6/A64/D1：调试串口 UART0（ttyS0，115200 8N1）；CAN：全志 H3/H6/A64/D1：I2C/SPI/UART/TWI 复用引脚；防止同一排针/跳帽并占用或电平冲突。
7. **SPI TFT/OLED 屏模块接线｜典型模块接线示例**：ESP32 classic：WS2812 灯带（GPIO21，RMT TX）、ESP32 classic：触摸/霍尔传感器（RTC GPIO）、ESP32 classic：超声波 HC-SR04（TRIG=GPIO5，ECHO=GPIO18 分压）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **SPI TFT/OLED 屏模块接线｜驱动设定与软件配合**：全志 H3/H6/A64/D1：spidev 节点设定 与 全志 H3/H6/A64/D1：pinctrl spi 复用 配合设定引脚方向/开漏/上下拉/波特率/模式；ESP32 classic：ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败） 出现时先断线量电平，再查寄存器与日志。
9. **SPI TFT/OLED 屏模块接线｜时钟/终端/走线约束**：全志 H3/H6/A64/D1：SPI 需在 DT 启用 spiX 并配 pinctrl，部分板卡 SPI0 用于 SPI NOR 启动；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **SPI TFT/OLED 屏模块接线｜多模块冲突规划**：并运用 ESP32 classic：光敏/LDR 模拟输入（GPIO34 ADC1） 与 全志 H3/H6/A64/D1：按键（GPIO17 等 + DT gpio-keys 或 gpiomon） 时列出各自占用引脚/地址/片选/总线实例；比对 全志 H3/H6/A64/D1：spidev_test 冲突并分配独立 CS/中断/电源使能。
11. **SPI TFT/OLED 屏模块接线｜测量、抓包与复用复核**：用 gpiodetect 校验设置，用示波器/逻辑分析仪看 ESP32 classic：GPIO23/25/26/27（VSPI/LEDC/普通 IO） 波形；本篇为跨平台对照，涉及 ESP32 classic 与 全志 H3/H6/A64/D1；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **SPI TFT/OLED 屏模块接线｜来源与核验边界**：核验日期 2026-12-16；依据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| ESP32 classic：WS2812 灯带（GPIO21，RMT TX） | 模块供电/共地：ESP32 classic：GPIO23/25/26/27（VSPI/LEDC/普通 IO） | 全志 H3/H6/A64/D1：SPI0/SPI1（H3/H6/A64/D1，按型号与板级 DT；部分用于 SPI NOR 启动）；3.3V/5V 电平核对 | 先断电量线再上电；ESP32 classic：ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败） |
| ESP32 classic：触摸/霍尔传感器（RTC GPIO） | 主信号线：全志 H3/H6/A64/D1：SPI0/SPI1 CLK/MOSI/MISO/CS 按 pinctrl-sunxi 与板级 DT | ESP32 classic：SPI2/SPI3（SPI1 通常用于内部 Flash，不建议外设；QSPI 按型号）；4.7k 上拉 | 先断电量线再上电；ESP32 classic：E (xxx) spi: spi_bus_initialize: no free SPI host |
| ESP32 classic：超声波 HC-SR04（TRIG=GPIO5，ECHO=GPIO18 分压） | 时钟/控制线：全志 H3/H6/A64/D1：SPI NOR 启动占用引脚不得外接 | 全志 H3/H6/A64/D1：SPI0/SPI1（H3/H6/A64/D1，按型号与板级 DT；部分用于 SPI NOR 启动）；120Ω 终端 | 先断电量线再上电；ESP32 classic：SPI_TRANS_FAIL_NO_START（总线未正确初始化） |
| ESP32 classic：光敏/LDR 模拟输入（GPIO34 ADC1） | 上拉/终端/保护：全志 H3/H6/A64/D1：PF0–PF31（H3/H6/A64，I2C/SPI/UART 复用） | ESP32 classic：SPI2/SPI3（SPI1 通常用于内部 Flash，不建议外设；QSPI 按型号）；串联电阻/ESD 保护 | 先断电量线再上电；全志 H3/H6/A64/D1：/dev/spidevX.Y 不存在（DT spi 节点/spidev 未启用） |
| 全志 H3/H6/A64/D1：按键（GPIO17 等 + DT gpio-keys 或 gpiomon） | 测量与抓包点：全志 H3/H6/A64/D1：I2C/SPI/UART/TWI 复用引脚 | 全志 H3/H6/A64/D1：SPI0/SPI1（H3/H6/A64/D1，按型号与板级 DT；部分用于 SPI NOR 启动）；独立供电共地 | 先断电量线再上电；全志 H3/H6/A64/D1：SPI 读到 0x00/0xFF（CS/pinmux/模式或供电错） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R03-007
// 主题: SPI TFT/OLED 屏模块接线 | 适用: ESP32 classic ↔ 全志 H3/H6/A64/D1 | SCK=GPIO18 MOSI=GPIO23 MISO=GPIO19 CS=GPIO5
#include "driver/spi_master.h"
void r03_spi_xfer(void) {
    spi_bus_config_t buscfg = {
        .mosi_io_num = 23, .miso_io_num = 19, .sck_io_num = 18,
        .quadwp_io_num = -1, .quadhd_io_num = -1, .max_transfer_sz = 4096,
    };
    spi_device_interface_config_t devcfg = {
        .mode = 0, .clock_speed_hz = 3000000,
        .spics_io_num = 5, .queue_size = 4,
    };
    spi_device_handle_t dev = NULL;
    ESP_ERROR_CHECK(spi_bus_initialize(SPI2_HOST, &buscfg, SPI_DMA_CH_AUTO));
    ESP_ERROR_CHECK(spi_bus_add_device(SPI2_HOST, &devcfg, &dev));
    uint8_t tx[3] = {0x9F, 0x00, 0x00}, rx[3] = {0};
    spi_transaction_t t = { .length = sizeof(tx) * 8, .tx_buffer = tx, .rx_buffer = rx };
    ESP_ERROR_CHECK(spi_device_polling_transmit(dev, &t));
}
```

### 全志 H3/H6/A64/D1 侧片段

```bash
# R03-007 · 全志 H3/H6/A64/D1 · SPI · ESP32 classic ↔ 全志 H3/H6/A64/D1
# 主题: SPI TFT/OLED 屏模块接线
ls /sys/class/spidev/
spidev_test -D /dev/spidev0.0 -s 1000000
spidev_test -D /dev/spidev0.0 -H -s 1000000
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
echo 'verify R03-007'
```

## 使用与核验建议

本页面向 ESP32 classic ↔ 全志 H3/H6/A64/D1（ESP32 classic ↔ 全志 H3/H6/A64/D1）的「SPI TFT/OLED 屏模块接线」场景，先锁定焦点资源 全志 H3/H6/A64/D1：SPI TFT（spidev + GPIO 控制） 与 ESP32 classic：GPIO13 MOSI / GPIO12 MISO / GPIO14 SCK / GPIO15 CS（HSPI/SPI2），再用对照表规划引脚/电平/寄存器/命令。 本篇为跨平台对照，涉及 ESP32 classic 与 全志 H3/H6/A64/D1；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32 classic：ESP_ERR_NO_MEM（DMA 缓冲或描述符分配失败）。
- ESP32 classic：E (xxx) spi: spi_bus_initialize: no free SPI host。
- ESP32 classic：SPI_TRANS_FAIL_NO_START（总线未正确初始化）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；全志 H3/H6/A64/D1：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「SPI TFT/OLED 屏模块接线」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32 classic 与 全志 H3/H6/A64/D1；迁移前先比对本篇「SPI TFT/OLED 屏模块接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-007）

- 任务 A（ESP32 classic ↔ 全志 H3/H6/A64/D1）：围绕「SPI TFT/OLED 屏模块接线」在 全志 H3/H6/A64/D1：SPI TFT（spidev + GPIO 控制） 上搭建最小复验，记录 `idf.py set-target esp32` 的输出，并查验 `ESP32 classic：SPI_MISO_DLEN_REG` 的读回值。
- 任务 B：以 ESP32 classic：GPIO13 MOSI / GPIO12 MISO / GPIO14 SCK / GPIO15 CS（HSPI/SPI2） 作交叉比对，对照 `全志 H3/H6/A64/D1：spidev` 与 `全志 H3/H6/A64/D1：SPI TFT（spidev + GPIO 控制）` 比对波形、电平与状态标志，记录 R03-007 实测数据。
- 任务 C：构造「全志 H3/H6/A64/D1：主线与 BSP 设备树引脚/节点不一致」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyUSB0 flash monitor` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32 classic ↔ 全志 H3/H6/A64/D1｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜总线：SPI（交叉 I2C/SPI/UART/CAN）｜R03-007｜核验人/日期：______。

```bash
# R03-007 复核命令单 | ESP32 classic ↔ 全志 H3/H6/A64/D1 | ESP32 classic ↔ 全志 H3/H6/A64/D1
# 主题: SPI TFT/OLED 屏模块接线 | 总线: SPI | 焦点: 全志 H3/H6/A64/D1：SPI TFT（spidev + GPIO 控制）
esptool.py --chip esp32 read_mac
openocd -f board/esp32-wrover-kit-3.3v.cfg
xtensa-esp32-elf-gdb build/app.elf
gpiodetect
echo 'verify R03-007 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32 classic：GPIO13 MOSI / GPIO12 MISO / GPIO14 SCK / GPIO15 CS（HSPI/SPI2）；ESP32 classic：GPIO18/19（VSPI，可作 LEDC/PWM） | 全志 H3/H6/A64/D1：SPI TFT（spidev + GPIO 控制） / ESP32 classic：GPIO13 MOSI / GPIO12 MISO / GPIO14 SCK / GPIO15 CS（HSPI/SPI2） 复用与电平核对 | R03-007-P326 |
| 寄存器与标志 | 全志 H3/H6/A64/D1：DT spi 节点 / 全志 H3/H6/A64/D1：spidev_test | 示例地址 0x1F；按 ESP32 Technical Reference Manual v5.3 读回 | R03-007-R115 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 500 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-007-T410 |
| 错误注入与恢复 | ESP32 classic：ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时） | 轮询超时 21 ms；清标志后重试并记录波形 | R03-007-E240 |
| 复核命令与证据 | `idf.py -p /dev/ttyUSB0 flash monitor` | ESP32 classic ↔ 全志 H3/H6/A64/D1；保留日志/抓包/寄存器读回 | R03-007-C420 |

- 本表复核顺序：ESP32 classic：GPIO13 MOSI / GPIO12 MISO / GPIO14 SCK / GPIO15 CS（HSPI/SPI2） → 全志 H3/H6/A64/D1：DT spi 节点 → ESP32 classic：ESP_ERR_TIMEOUT（spi_device_polling_transmit 超时） → `idf.py -p /dev/ttyUSB0 flash monitor`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-007-cross-api-spi-3016；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `0x9F 0x94 0x82 0xEF 0x51` | SPI 命令/回读字节比对 | R03-007-V957 |
| V2 | `0x9F 0x5B 0x12 0xEC 0xEF` | SPI 命令/回读字节比对 | R03-007-V761 |
| V3 | `0x9F 0xEA 0x87 0x41 0x8B` | SPI 命令/回读字节比对 | R03-007-V836 |
| V4 | `0x9F 0x72 0xA7 0xB2 0x12` | SPI 命令/回读字节比对 | R03-007-V492 |
| V5 | `0x9F 0x17 0xD8 0x7B 0xFC` | SPI 命令/回读字节比对 | R03-007-V655 |
| V6 | `0x9F 0x11 0x3D 0x60 0xE2` | SPI 命令/回读字节比对 | R03-007-V545 |
| V7 | `0x9F 0x70 0x4A 0xAA 0x2A` | SPI 命令/回读字节比对 | R03-007-V317 |
| V8 | `0x9F 0x29 0x03 0x81 0x90` | SPI 命令/回读字节比对 | R03-007-V198 |

```bash
# R03-007 本页专用核对卡（示例参数，实板回填）
ADDR=0x1F; SPEED=400000; BITRATE=500k; SAMPLE=77; TIMEOUT_MS=21
echo 'R03-007 spi cross-api 292431'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree

- 口径说明：适用 ESP32 classic ↔ 全志 H3/H6/A64/D1，主题「SPI TFT/OLED 屏模块接线」，总线 SPI 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-008（同系列同表型）](./r03-cross-api-wiring-008.md)
- [上一轮同类速查表 R02](./r02-cross-api-wiring-007.md)
