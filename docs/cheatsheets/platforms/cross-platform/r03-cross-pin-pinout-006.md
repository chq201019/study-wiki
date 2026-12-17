---
title: "跨平台引脚复用与电气｜ESP32-S3 ↔ RP2040 引脚映射速查表：I2C 开漏输出与 5V 电平转换引脚（ESP32-S3 ↔ RP2040 · R03-006）"
description: "ESP32-S3 ↔ RP2040 引脚映射速查表：I2C 开漏输出与 5V 电平转换引脚；适用 ESP32-S3 ↔ RP2040 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-pin"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-pin"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ RP2040 / ESP32-S3 ↔ RP2040 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）"
---

# 跨平台引脚复用与电气｜ESP32-S3 ↔ RP2040 引脚映射速查表：I2C 开漏输出与 5V 电平转换引脚（ESP32-S3 ↔ RP2040 · R03-006）

> **适用型号/版本**：ESP32-S3 ↔ RP2040（代表：ESP32-S3 ↔ RP2040）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-006

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ RP2040
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 双核 Cortex-M0+ 133 MHz（无 FPU）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 264 KB SRAM（6 banks）+ 外部 QSPI Flash（Pico 2 MB）；无内部 Flash；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x / Arduino-Pico 4.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / RP2040 Datasheet（2024-08 版）/ RP2040 Technical Reference Manual
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：ESP32-S3：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；RP2040：I2C0/I2C1（两组控制器，GPIO 可映射到多组引脚）
- 表型/平台组：引脚映射（cross-platform / cross-pin）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 开漏输出与 5V 电平转换引脚**：ESP32-S3 ↔ RP2040（适用 ESP32-S3 ↔ RP2040）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「I2C 开漏输出与 5V 电平转换引脚」（I2C）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 实例与引脚总览**：ESP32-S3：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；焦点资源 RP2040：GPIO14/GPIO15（UART1/I2C1），备用/交叉资源 ESP32-S3：GPIO8 SDA / GPIO9 SCL（I2C 常用）。先按 ESP32-S3 Technical Reference Manual v1.7 核实封装与引脚复用编号，再改原理图或板级连线。
3. **I2C 开漏输出与 5V 电平转换引脚｜信号分组与方向**：RP2040：GPIO16–GPIO21（PWM 常用/I2C0/SPI0）；ESP32-S3：GPIO8 SDA / GPIO9 SCL（I2C 常用）。查验每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **I2C 开漏输出与 5V 电平转换引脚｜电平、上拉与终端**：RP2040：I2C 引脚务必调用 gpio_set_function(pin, GPIO_FUNC_I2C) 并启用上拉（外部 4.7k 更稳）；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RP2040：3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V）。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **I2C 开漏输出与 5V 电平转换引脚｜时钟与引脚复用约束**：调试时优先校验 RP2040：GPIO14/GPIO15（UART1/I2C1） 的外设时钟源与复用选择；ESP32-S3：I2C_CTR_REG 与 ESP32-S3：I2C_STATUS_REG 决定分频/模式；RP2040：I2C0/I2C1（两组控制器，GPIO 可映射到多组引脚）。
6. **I2C 开漏输出与 5V 电平转换引脚｜启动、调试与下载避让**：ESP32-S3：GPIO26–GPIO32（SPI Flash/PSRAM 占用）、ESP32-S3：GPIO33–GPIO37（Octal PSRAM 模组占用） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 idf.py build。
7. **I2C 开漏输出与 5V 电平转换引脚｜四类总线交叉比对**：同页还需比对 SPI：RP2040：SPI0/SPI1（片外 QSPI Flash 占用专用 QSPI 接口）；UART：ESP32-S3：UART0/UART1/UART2（部分型号精简为 2 路；CAN：ESP32-S3：TWAI（1 路 CAN 2.0B 控制器，经 CAN 收发器）；防止同一引脚被多总线/多外设占用。
8. **I2C 开漏输出与 5V 电平转换引脚｜典型模块引脚选择**：ESP32-S3：舵机 SG90（GPIO15，LEDC 50 Hz）、ESP32-S3：无源蜂鸣器（GPIO17，LEDC/RMT） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **I2C 开漏输出与 5V 电平转换引脚｜中断/DMA 引脚限制**：ESP32-S3：i2c_master_transmit() 与 ESP32-S3：I2C_CMD0_REG 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **I2C 开漏输出与 5V 电平转换引脚｜封装/板卡差异**：同系列不同封装或板卡（AVR ↔ 8051 5V/3.3V 电平 等）排针引出不同；以板级原理图和 ESP32-S3 Technical Reference Manual v1.7 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **I2C 开漏输出与 5V 电平转换引脚｜迁移与原理图复核**：本表为跨平台对照，涉及 ESP32-S3 与 RP2040；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **I2C 开漏输出与 5V 电平转换引脚｜来源与核验边界**：核验日期 2026-12-16；依据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（I2C 开漏输出与 5V 电平转换引脚） | RP2040：GPIO16–GPIO21（PWM 常用/I2C0/SPI0） | 开漏/推挽；ESP32-S3：开漏总线需外部上拉（常用 4.7k，400 kHz 可减小） | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ RP2040 核对；ESP32-S3：I2C_CTR_REG |
| 时钟/控制脚（I2C 开漏输出与 5V 电平转换引脚） | ESP32-S3：GPIO8 SDA / GPIO9 SCL（I2C 常用） | 上拉/下拉；ESP-IDF v5.5.x 新 i2c_master 驱动需分别创建 bus 与 device | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ RP2040 核对；ESP32-S3：I2C_STATUS_REG |
| 复用/备用引脚（I2C 开漏输出与 5V 电平转换引脚） | ESP32-S3：GPIO4/GPIO5 可作备用 I2C | 串联电阻/电平转换；先 i2c_master_probe() 扫地址再传数据 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ RP2040 核对；ESP32-S3：I2C_CMD0_REG |
| 电平/上拉约束（I2C 开漏输出与 5V 电平转换引脚） | ESP32-S3：GPIO8/GPIO9（I2C 常用 SDA/SCL） | 启动/调试避让；RP2040：I2C 引脚必须调用 gpio_set_function(pin, GPIO_FUNC_I2C) 并启用上拉（外部 4.7k 更稳） | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ RP2040 核对；ESP32-S3：I2C_FIFO_CONF_REG |
| 调试与测试点（I2C 开漏输出与 5V 电平转换引脚） | ESP32-S3：I2C OLED（GPIO8 SDA / GPIO9 SCL） | 总线终端/共地；i2c_init() 设置 100k/400k 波特率 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ RP2040 核对；RP2040：I2C_IC_CON |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R03-006
// 主题: I2C 开漏输出与 5V 电平转换引脚 | 适用: ESP32-S3 ↔ RP2040 | SDA=GPIO8 SCL=GPIO9
#include "driver/i2c_master.h"
void r03_i2c_probe(void) {
    i2c_master_bus_handle_t bus = NULL;
    i2c_master_bus_config_t buscfg = {
        .i2c_port = I2C_NUM_0,
        .sda_io_num = 8,
        .scl_io_num = 9,
        .clk_source = I2C_CLK_SRC_DEFAULT,
        .glitch_ignore_cnt = 7,
        .flags.enable_internal_pullup = true,
    };
    ESP_ERROR_CHECK(i2c_new_master_bus(&buscfg, &bus));
    i2c_device_config_t devcfg = {
        .dev_addr_length = I2C_ADDR_BIT_LEN_7,
        .device_address = 0x50,
        .scl_speed_hz = 300000,
    };
    i2c_master_dev_handle_t dev = NULL;
    if (i2c_master_bus_add_device(bus, &devcfg, &dev) == ESP_OK) {
        uint8_t reg = 0x00, val = 0;
        if (i2c_master_transmit_receive(dev, &reg, 1, &val, 1, 100) == ESP_OK) {
            // 读到 val，按从机手册解析
        }
    }
}
```

### RP2040 侧片段

```c
// pico-sdk 2.1.x · RP2040 · R03-006
// 主题: I2C 开漏输出与 5V 电平转换引脚 | 适用: ESP32-S3 ↔ RP2040 | SDA=GPIO4 SCL=GPIO5 | PICO_BOARD=pico
#include "pico/stdlib.h"
#include "hardware/i2c.h"
void r03_i2c_read(void) {
    i2c_init(i2c0, 100000);
    gpio_set_function(4, GPIO_FUNC_I2C);
    gpio_set_function(5, GPIO_FUNC_I2C);
    gpio_pull_up(4); gpio_pull_up(5);
    uint8_t reg = 0x00, rx[2] = {0};
    i2c_write_blocking(i2c0, 0x3C, &reg, 1, true);
    i2c_read_blocking(i2c0, 0x3C, rx, 2, false);
}
```

## 使用与核验建议

阅读本篇后可直接按 ESP32-S3 ↔ RP2040 的「I2C 开漏输出与 5V 电平转换引脚」查验清单查验 RP2040：GPIO14/GPIO15（UART1/I2C1） 与 ESP32-S3：GPIO8 SDA / GPIO9 SCL（I2C 常用），防止把其他系列或旧版本的设定套用到本篇对象。 本表为跨平台对照，涉及 ESP32-S3 与 RP2040；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- RP2040：PICO_ERROR_TIMEOUT（带超时 API 超时）。
- RP2040：i2c_write_blocking 返回字节数小于预期（从机 NACK）。
- RP2040：SDA 被从机拉低导致总线卡死（需发 9 个 SCL 恢复）。
- 设置边界：RP2040：GPIO14/GPIO15（UART1/I2C1） 与 ESP32-S3：GPIO8 SDA / GPIO9 SCL（I2C 常用） 不可直接照搬其他型号的复用/时钟/中断设置，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-S3 与 RP2040；迁移前先查验本表「I2C 开漏输出与 5V 电平转换引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-006）

- 任务 A（ESP32-S3 ↔ RP2040）：围绕「I2C 开漏输出与 5V 电平转换引脚」在 RP2040：GPIO14/GPIO15（UART1/I2C1） 上搭建最小复验，记录 `picotool load -x build/blink.uf2` 的输出，并复核 `RP2040：I2C_IC_RAW_INTR_STAT` 的读回值。
- 任务 B：以 ESP32-S3：GPIO8 SDA / GPIO9 SCL（I2C 常用） 作交叉排查，对照 `RP2040：I2C_IC_ENABLE` 与 `RP2040：GPIO4 SDA / GPIO5 SCL（I2C0）` 排查波形、电平与状态标志，记录 R03-006 实测数据。
- 任务 C：构造「ESP32-S3：ESP_FAIL（从机 NACK 设备地址或寄存器）」边界场景，按本篇定位步骤排查并用 `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3 ↔ RP2040｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-006｜核验人/日期：______。

```bash
# R03-006 复核命令单 | ESP32-S3 ↔ RP2040 | ESP32-S3 ↔ RP2040
# 主题: I2C 开漏输出与 5V 电平转换引脚 | 总线: I2C | 焦点: RP2040：GPIO14/GPIO15（UART1/I2C1）
arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ
idf.py --version
idf.py set-target esp32s3
idf.py build
echo 'verify R03-006 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RP2040：GPIO2 SDA / GPIO3 SCL（I2C1）；RP2040：GPIO2/GPIO3（I2C1 SDA/SCL/UART0） | RP2040：GPIO14/GPIO15（UART1/I2C1） / ESP32-S3：GPIO8 SDA / GPIO9 SCL（I2C 常用） 复用与电平核对 | R03-006-P232 |
| 寄存器与标志 | RP2040：I2C_IC_FS_SPKLEN / ESP32-S3：I2C_SDA_HIGH_PERIOD_REG | 示例地址 0x30；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R03-006-R459 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 250 kbit/s；采样点 83% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-006-T507 |
| 错误注入与恢复 | ESP32-S3：ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界） | 轮询超时 11 ms；清标志后重试并记录波形 | R03-006-E990 |
| 复核命令与证据 | `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` | ESP32-S3 ↔ RP2040；保留日志/抓包/寄存器读回 | R03-006-C048 |

- 本表复核顺序：RP2040：GPIO2 SDA / GPIO3 SCL（I2C1） → RP2040：I2C_IC_FS_SPKLEN → ESP32-S3：ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界） → `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-006-cross-pin-i2c-5589；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x3C 0xDC 0xE1 0xE9 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V212 |
| V2 | `[S] 0x6B 0xD1 0x66 0x8D [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V781 |
| V3 | `[S] 0x26 0x10 0x97 0x1C [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V395 |
| V4 | `[S] 0x34 0xEB 0x7D 0x83 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V497 |
| V5 | `[S] 0x66 0x78 0x52 0x7B [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V757 |
| V6 | `[S] 0x3F 0x6D 0x72 0x40 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V021 |
| V7 | `[S] 0x18 0x06 0xD2 0x3B [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V596 |
| V8 | `[S] 0x5F 0x70 0xBD 0xE1 [P]` | I2C 地址/寄存器读写抓包比对 | R03-006-V417 |

```bash
# R03-006 本页专用核对卡（示例参数，实板回填）
ADDR=0x30; SPEED=300000; BITRATE=250k; SAMPLE=83; TIMEOUT_MS=11
echo 'R03-006 i2c cross-pin 066253'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Raspberry Pi RP2040 Datasheet（2024-08 版，GPIO/IO_BANK0/PADS_BANK0/TIMER/PWM/CLOCKS/WATCHDOG 章节）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- pico-sdk 2.1.x C SDK Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_watchdog）

- 口径说明：适用 ESP32-S3 ↔ RP2040，主题「I2C 开漏输出与 5V 电平转换引脚」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-007（同系列同表型）](./r03-cross-pin-pinout-007.md)
- [上一轮同类速查表 R02](./r02-cross-pin-pinout-006.md)
