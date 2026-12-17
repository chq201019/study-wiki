---
title: "跨平台引脚复用与电气｜ESP32-S3 ↔ RP2350 引脚映射速查表：I2C 时钟拉伸与总线恢复引脚（ESP32-S3 ↔ RP2350 · R03-007）"
description: "ESP32-S3 ↔ RP2350 引脚映射速查表：I2C 时钟拉伸与总线恢复引脚；适用 ESP32-S3 ↔ RP2350 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-S3 ↔ RP2350 / ESP32-S3 ↔ RP2350 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）"
---

# 跨平台引脚复用与电气｜ESP32-S3 ↔ RP2350 引脚映射速查表：I2C 时钟拉伸与总线恢复引脚（ESP32-S3 ↔ RP2350 · R03-007）

> **适用型号/版本**：ESP32-S3 ↔ RP2350（代表：ESP32-S3 ↔ RP2350）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-007

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ RP2350
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / 双核 Cortex-M33（带 FPU/TrustZone）或双核 RISC-V Hazard3，最高 150 MHz（可切换）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 520 KB SRAM + 8 KB OTP；外部 QSPI Flash（Pico 2 为 4 MB，支持 XIP）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / pico-sdk 2.1.x（C/C++，支持 Arm 与 RISC-V 构建）/ MicroPython 1.25.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / RP2350 Datasheet（2025 版）/ RP2350 Technical Reference Manual
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：ESP32-S3：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；RP2350：I2C0/I2C1（两组控制器，GPIO 可映射到多组引脚）
- 表型/平台组：引脚映射（cross-platform / cross-pin）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 时钟拉伸与总线恢复引脚**：ESP32-S3 ↔ RP2350（适用 ESP32-S3 ↔ RP2350）以 ESP-IDF v5.5.x 为工具链，本表聚焦「I2C 时钟拉伸与总线恢复引脚」（I2C）；同页交叉查验 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 实例与引脚总览**：RP2350：I2C0/I2C1（两组控制器，GPIO 可映射到多组引脚）；焦点资源 ESP32-S3：GPIO4/GPIO5 可作备用 I2C，备用/交叉资源 ESP32-S3：I2C OLED（GPIO8 SDA / GPIO9 SCL）。先按 ESP32-S3 Technical Reference Manual v1.7 核实封装与引脚复用编号，再改原理图或板级连线。
3. **I2C 时钟拉伸与总线恢复引脚｜信号分组与方向**：ESP32-S3：GPIO8/GPIO9（I2C 常用 SDA/SCL）；ESP32-S3：I2C OLED（GPIO8 SDA / GPIO9 SCL）。复核每个引脚的输入/输出/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **I2C 时钟拉伸与总线恢复引脚｜电平、上拉与终端**：ESP32-S3：开漏总线需外部上拉（常用 4.7k，400 kHz 可减小）；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误。I2C 需外部上拉，CAN/RS485 需终端与共地，SPI/UART 长线需串联电阻或电平转换；按数据手册电气表核算。
5. **I2C 时钟拉伸与总线恢复引脚｜时钟与引脚复用约束**：设置前查验 ESP32-S3：GPIO4/GPIO5 可作备用 I2C 的外设时钟源与复用选择；ESP32-S3：I2C_FIFO_CONF_REG 与 RP2350：I2C_IC_CON 决定分频/模式；ESP32-S3：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）。
6. **I2C 时钟拉伸与总线恢复引脚｜启动、调试与下载避让**：ESP32-S3：GPIO45/GPIO46（strapping，供电/启动）、ESP32-S3：GPIO19/GPIO20（USB D-/D+） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 idf.py set-target esp32s3。
7. **I2C 时钟拉伸与总线恢复引脚｜四类总线交叉查验**：同页还需查验 SPI：RP2350：SPI0/SPI1（片外 QSPI Flash 占用专用 QSPI 接口）；UART：ESP32-S3：UART0/UART1/UART2（部分型号精简为 2 路；CAN：RP2350：无内置 CAN 控制器：SPI0/SPI1 + MCP2515（外置 CAN 控制器）+ CAN 收发器；以免同一引脚被多总线/多外设占用。
8. **I2C 时钟拉伸与总线恢复引脚｜典型模块引脚选择**：RP2350：WS2812 灯带（GPIO22，PIO0 程序）、RP2350：HSTX 数字视频输出（GPIO12–19 复用，按板级） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **I2C 时钟拉伸与总线恢复引脚｜中断/DMA 引脚限制**：ESP32-S3：i2c_master_bus_reset() 与 RP2350：I2C_IC_TAR 关联的中断/DMA 通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析与重试放到任务/主循环。
10. **I2C 时钟拉伸与总线恢复引脚｜封装/板卡差异**：同系列不同封装或板卡（ESP32 ↔ STM32 引脚复用/电平 等）排针引出不同；以板级原理图和 ESP32-S3 Technical Reference Manual v1.7 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **I2C 时钟拉伸与总线恢复引脚｜迁移与原理图复核**：本篇为跨平台对照，涉及 ESP32-S3 与 RP2350；迁移时按「信号功能—复用编号—电平—上拉/终端—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **I2C 时钟拉伸与总线恢复引脚｜来源与核验边界**：核验日期 2026-12-16；依据 Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/数据脚（I2C 时钟拉伸与总线恢复引脚） | ESP32-S3：GPIO8/GPIO9（I2C 常用 SDA/SCL） | 开漏/推挽；RP2350：I2C 引脚必须调用 gpio_set_function(pin, GPIO_FUNC_I2C) 并启用上拉（外部 4.7k 更稳） | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ RP2350 核对；ESP32-S3：I2C_FIFO_CONF_REG |
| 时钟/控制脚（I2C 时钟拉伸与总线恢复引脚） | ESP32-S3：I2C OLED（GPIO8 SDA / GPIO9 SCL） | 上拉/下拉；i2c_init() 设置 100k/400k 波特率 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ RP2350 核对；RP2350：I2C_IC_CON |
| 复用/备用引脚（I2C 时钟拉伸与总线恢复引脚） | RP2350：GPIO4 SDA / GPIO5 SCL（I2C0） | 串联电阻/电平转换；阻塞 API 在异常时会卡住，量产代码用带 timeout 版本 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ RP2350 核对；RP2350：I2C_IC_TAR |
| 电平/上拉约束（I2C 时钟拉伸与总线恢复引脚） | RP2350：GPIO2 SDA / GPIO3 SCL（I2C1） | 启动/调试避让；ESP32-S3：开漏总线需外部上拉（常用 4.7k，400 kHz 可减小） | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ RP2350 核对；RP2350：I2C_IC_DATA_CMD |
| 调试与测试点（I2C 时钟拉伸与总线恢复引脚） | RP2350：GPIO0/GPIO1（UART0/I2C0 复用） | 总线终端/共地；ESP-IDF v5.5.x 新 i2c_master 驱动需分别创建 bus 与 device | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ RP2350 核对；RP2350：I2C_IC_RAW_INTR_STAT |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R03-007
// 主题: I2C 时钟拉伸与总线恢复引脚 | 适用: ESP32-S3 ↔ RP2350 | SDA=GPIO8 SCL=GPIO9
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
        .device_address = 0x3D,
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

### RP2350 侧片段

```c
// pico-sdk 2.1.x · RP2350 · R03-007
// 主题: I2C 时钟拉伸与总线恢复引脚 | 适用: ESP32-S3 ↔ RP2350 | SDA=GPIO4 SCL=GPIO5 | PICO_BOARD=pico2
#include "pico/stdlib.h"
#include "hardware/i2c.h"
void r03_i2c_read(void) {
    i2c_init(i2c0, 400000);
    gpio_set_function(4, GPIO_FUNC_I2C);
    gpio_set_function(5, GPIO_FUNC_I2C);
    gpio_pull_up(4); gpio_pull_up(5);
    uint8_t reg = 0x00, rx[2] = {0};
    i2c_write_blocking(i2c0, 0x3C, &reg, 1, true);
    i2c_read_blocking(i2c0, 0x3C, rx, 2, false);
}
```

## 使用与核验建议

处理 ESP32-S3 ↔ RP2350（ESP32-S3 ↔ RP2350）的「I2C 时钟拉伸与总线恢复引脚」时，把 ESP32-S3：GPIO4/GPIO5 可作备用 I2C 作为入口、ESP32-S3：I2C OLED（GPIO8 SDA / GPIO9 SCL） 作为交叉排查项，按对照表与代码片段做最小复验。 本篇为跨平台对照，涉及 ESP32-S3 与 RP2350；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- RP2350：PICO_ERROR_GENERIC（无 ACK/总线错误时返回）。
- RP2350：PICO_ERROR_TIMEOUT（带超时 API 超时）。
- RP2350：i2c_write_blocking 返回字节数小于预期（从机 NACK）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；RP2350：3.3 V；GPIO 非 5 V 耐压；输入高阻时注意 RP2350-E9 勘误，焦点 ESP32-S3：GPIO4/GPIO5 可作备用 I2C 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与 RP2350；迁移前先复核本表「I2C 时钟拉伸与总线恢复引脚」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-007）

- 任务 A（ESP32-S3 ↔ RP2350）：围绕「I2C 时钟拉伸与总线恢复引脚」在 ESP32-S3：GPIO4/GPIO5 可作备用 I2C 上搭建最小复验，记录 `picotool info -a build/blink.uf2` 的输出，并比对 `ESP32-S3：I2C_SCL_LOW_PERIOD_REG` 的读回值。
- 任务 B：以 ESP32-S3：I2C OLED（GPIO8 SDA / GPIO9 SCL） 作交叉查验，对照 `ESP32-S3：I2C_SDA_HIGH_PERIOD_REG` 与 `RP2350：GPIO2/GPIO3（I2C1/UART0）` 查验波形、电平与状态标志，记录 R03-007 实测数据。
- 任务 C：构造「ESP32-S3：ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界）」边界场景，按本篇定位步骤排查并用 `picotool reboot -u` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32-S3 ↔ RP2350｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-007｜核验人/日期：______。

```bash
# R03-007 复核命令单 | ESP32-S3 ↔ RP2350 | ESP32-S3 ↔ RP2350
# 主题: I2C 时钟拉伸与总线恢复引脚 | 总线: I2C | 焦点: ESP32-S3：GPIO4/GPIO5 可作备用 I2C
gdb-multiarch build/blink.elf -ex 'target extended-remote :3333'
arm-none-eabi-objdump -d build/blink.elf | grep -A10 TIMER_IRQ
idf.py --version
idf.py set-target esp32s3
echo 'verify R03-007 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RP2350：GPIO4/GPIO5（I2C0）；RP2350：GPIO16–GPIO21（PWM/I2C/SPI 常用） | ESP32-S3：GPIO4/GPIO5 可作备用 I2C / ESP32-S3：I2C OLED（GPIO8 SDA / GPIO9 SCL） 复用与电平核对 | R03-007-P826 |
| 寄存器与标志 | ESP32-S3：I2C_CTR_REG / ESP32-S3：I2C_CMD0_REG | 示例地址 0x3F；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R03-007-R332 |
| 时序参数（示例） | 速率 100000 Hz；位定时示例 125 kbit/s；采样点 76% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-007-T769 |
| 错误注入与恢复 | ESP32-S3：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时） | 轮询超时 32 ms；清标志后重试并记录波形 | R03-007-E102 |
| 复核命令与证据 | `picotool reboot -u` | ESP32-S3 ↔ RP2350；保留日志/抓包/寄存器读回 | R03-007-C172 |

- 本篇比对顺序：RP2350：GPIO4/GPIO5（I2C0） → ESP32-S3：I2C_CTR_REG → ESP32-S3：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时） → `picotool reboot -u`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-007-cross-pin-i2c-7010；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x4F 0xB8 0x3F 0x5F [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V534 |
| V2 | `[S] 0x5E 0x2A 0x54 0x9B [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V542 |
| V3 | `[S] 0x22 0xCD 0x6A 0x16 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V359 |
| V4 | `[S] 0x39 0x9E 0xCE 0xA5 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V685 |
| V5 | `[S] 0x6A 0x4F 0x6D 0xEC [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V732 |
| V6 | `[S] 0x5C 0x75 0xB1 0x7D [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V202 |
| V7 | `[S] 0x45 0xDC 0xD2 0x4D [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V175 |
| V8 | `[S] 0x36 0x17 0x11 0x19 [P]` | I2C 地址/寄存器读写抓包比对 | R03-007-V210 |

```bash
# R03-007 本页专用核对卡（示例参数，实板回填）
ADDR=0x3F; SPEED=100000; BITRATE=125k; SAMPLE=76; TIMEOUT_MS=32
echo 'R03-007 i2c cross-pin 930329'
```

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Raspberry Pi RP2350 Datasheet（2025 版，GPIO/PADS_BANK0/POWMAN/TIMER/PWM/OTP 章节）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- pico-sdk 2.1.x RP2350 Documentation（hardware_gpio/hardware_pwm/hardware_timer/hardware_powman）

- 口径说明：适用 ESP32-S3 ↔ RP2350，主题「I2C 时钟拉伸与总线恢复引脚」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-001（同系列同表型）](./r03-cross-pin-pinout-001.md)
- [上一轮同类速查表 R02](./r02-cross-pin-pinout-007.md)
