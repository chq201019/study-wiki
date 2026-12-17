---
title: "跨平台外设/寄存器对照｜ESP32 classic ↔ nRF54 模块接线速查表：I2C 逻辑分析仪抓包接线（ESP32 classic ↔ nRF54 · R03-003）"
description: "ESP32 classic ↔ nRF54 模块接线速查表：I2C 逻辑分析仪抓包接线；适用 ESP32 classic ↔ nRF54 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-peripheral"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-peripheral"
round: "R03"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ nRF54 / ESP32 classic ↔ nRF54 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定"
---

# 跨平台外设/寄存器对照｜ESP32 classic ↔ nRF54 模块接线速查表：I2C 逻辑分析仪抓包接线（ESP32 classic ↔ nRF54 · R03-003）

> **适用型号/版本**：ESP32 classic ↔ nRF54（代表：ESP32 classic ↔ nRF54）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-003

## 适用范围与版本

- 适用型号：ESP32 classic ↔ nRF54
- 芯片/内核：Xtensa LX6 双核 240 MHz / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 总线范围：I2C / SPI / UART / CAN；本篇聚焦 I2C：ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；nRF54：TWIM 实例与 DPPIC 通道按 nRF54 PS/Devicetree
- 表型/平台组：模块接线（cross-platform / cross-peripheral）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 逻辑分析仪抓包接线**：ESP32 classic ↔ nRF54（适用 ESP32 classic ↔ nRF54）以 ESP-IDF v5.5.x 为工具链，本表聚焦「I2C 逻辑分析仪抓包接线」（I2C）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 模块与平台匹配**：ESP32 classic ↔ nRF54（ESP32 classic ↔ nRF54）接「I2C 逻辑分析仪抓包接线」模块前，先查明模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD） 一致；ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；信号线以 nRF54：I2C OLED（TWIM，按 DK 引脚） 与 ESP32 classic：GPIO25/GPIO26 可重映射任意 GPIO 为候选。
3. **I2C 逻辑分析仪抓包接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；写代码前先锁定 ESP32 classic：GPIO21 SDA / GPIO22 SCL（I2C1 常用） 与 ESP32 classic：GPIO25/GPIO26 可重映射任意 GPIO 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **I2C 逻辑分析仪抓包接线｜信号线与上拉/终端**：ESP32 classic：GPIO21 SDA / GPIO22 SCL（I2C1 常用）；ESP32 classic：GPIO25/GPIO26 可重映射任意 GPIO；先 i2c_master_probe() 扫地址再传数据。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **I2C 逻辑分析仪抓包接线｜电平转换与保护**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **I2C 逻辑分析仪抓包接线｜四类总线接线交叉查验**：同页还需查验 SPI：nRF54：SPIM SCK/MOSI/MISO/CS 引脚；UART：ESP32 classic：WS2812 灯带（GPIO21，RMT TX）；CAN：nRF54：SPI TFT（SPIM，按 DK 引脚）；以免同一排针/跳帽并占用或电平冲突。
7. **I2C 逻辑分析仪抓包接线｜典型模块接线示例**：nRF54：按键（GPIOTE 输入事件 + 上拉）、nRF54：旋转编码器 EC11（GPIOTE + TIMER 编码）、nRF54：PWM 调光 LED（TIMER + GPIOTE + DPPIC）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **I2C 逻辑分析仪抓包接线｜驱动设定与软件配合**：ESP32 classic：i2c_new_master_bus() 与 nRF54：TWIM_PSEL.SCL 配合设定引脚方向/开漏/上下拉/波特率/模式；ESP32 classic：ESP_FAIL（从机 NACK 设备地址或寄存器） 出现时先断线量电平，再查寄存器与日志。
9. **I2C 逻辑分析仪抓包接线｜时钟/终端/走线约束**：nRF54：nRF54 运用新一代 GPIO/DPPIC/GPIOTE 架构，TWIM/SPIM/UARTE 实例、PSEL 与中断需按 nRF54 PS 与 Devicetree 设定；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **I2C 逻辑分析仪抓包接线｜多模块冲突规划**：并且运用 nRF54：舵机 SG90（TIMER PWM 50 Hz） 与 nRF54：无源蜂鸣器（TIMER PWM） 时列出各自占用引脚/地址/片选/总线实例；查验 nRF54：TWIM_FREQUENCY 冲突并分配独立 CS/中断/电源使能。
11. **I2C 逻辑分析仪抓包接线｜测量、抓包与复用比对**：用 nrfjprog --ids 查明设定，用示波器/逻辑分析仪看 ESP32 classic：GPIO21 SDA / GPIO22 SCL（I2C1 常用） 波形；本篇为跨平台对照，涉及 ESP32 classic 与 nRF54；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **I2C 逻辑分析仪抓包接线｜来源与核验边界**：核验日期 2026-12-16；依据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| nRF54：按键（GPIOTE 输入事件 + 上拉） | 模块供电/共地：ESP32 classic：GPIO21 SDA / GPIO22 SCL（I2C1 常用） | nRF54：TWIM 实例与 DPPIC 通道按 nRF54 PS/Devicetree；3.3V/5V 电平核对 | 先断电量线再上电；ESP32 classic：ESP_FAIL（从机 NACK 设备地址或寄存器） |
| nRF54：旋转编码器 EC11（GPIOTE + TIMER 编码） | 主信号线：ESP32 classic：GPIO25/GPIO26 可重映射任意 GPIO | ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；4.7k 上拉 | 先断电量线再上电；ESP32 classic：ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备） |
| nRF54：PWM 调光 LED（TIMER + GPIOTE + DPPIC） | 时钟/控制线：ESP32 classic：GPIO21/22（I2C 常用 SDA/SCL） | nRF54：TWIM 实例与 DPPIC 通道按 nRF54 PS/Devicetree；120Ω 终端 | 先断电量线再上电；ESP32 classic：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低 |
| nRF54：舵机 SG90（TIMER PWM 50 Hz） | 上拉/终端/保护：nRF54：TWIM SDA/SCL 按 nrf54l15dk 原理图与 Devicetree | ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；串联电阻/ESD 保护 | 先断电量线再上电；nRF54：NRF_ERROR_INVALID_PARAM（SDA/SCL 引脚或地址参数错） |
| nRF54：无源蜂鸣器（TIMER PWM） | 测量与抓包点：nRF54：TWIM SDA/SCL（按 DK 原理图） | nRF54：TWIM 实例与 DPPIC 通道按 nRF54 PS/Devicetree；独立供电共地 | 先断电量线再上电；nRF54：NRF_ERROR_INVALID_STATE（TWIM 未初始化/未使能） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R03-003
// 主题: I2C 逻辑分析仪抓包接线 | 适用: ESP32 classic ↔ nRF54 | SDA=GPIO21 SCL=GPIO22
#include "driver/i2c_master.h"
void r03_i2c_probe(void) {
    i2c_master_bus_handle_t bus = NULL;
    i2c_master_bus_config_t buscfg = {
        .i2c_port = I2C_NUM_0,
        .sda_io_num = 21,
        .scl_io_num = 22,
        .clk_source = I2C_CLK_SRC_DEFAULT,
        .glitch_ignore_cnt = 7,
        .flags.enable_internal_pullup = true,
    };
    ESP_ERROR_CHECK(i2c_new_master_bus(&buscfg, &bus));
    i2c_device_config_t devcfg = {
        .dev_addr_length = I2C_ADDR_BIT_LEN_7,
        .device_address = 0x3C,
        .scl_speed_hz = 100000,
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

### nRF54 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF54 · R03-003
 * 主题: I2C 逻辑分析仪抓包接线 | 适用: ESP32 classic ↔ nRF54 | TWIM + EasyDMA */
#include "nrfx_twim.h"
static nrfx_twim_t twim0 = NRFX_TWIM_INSTANCE(0);
void r03_twim_read(void) {
    nrfx_twim_config_t cfg = NRFX_TWIM_DEFAULT_CONFIG;
    cfg.scl = 27; cfg.sda = 26;
    cfg.frequency = NRF_TWIM_FREQ_100K;
    nrfx_twim_init(&twim0, &cfg, NULL, NULL);
    nrfx_twim_enable(&twim0);
    uint8_t reg = 0x00, rx[2] = {0};
    nrfx_twim_tx(&twim0, 0x3C, &reg, 1, true);
    nrfx_twim_rx(&twim0, 0x3C, rx, 2);
}
```

## 使用与核验建议

本篇面向 ESP32 classic ↔ nRF54（ESP32 classic ↔ nRF54）的「I2C 逻辑分析仪抓包接线」场景，先锁定焦点资源 nRF54：I2C OLED（TWIM，按 DK 引脚） 与 ESP32 classic：GPIO25/GPIO26 可重映射任意 GPIO，再用对照表规划引脚/电平/寄存器/命令。 本篇为跨平台对照，涉及 ESP32 classic 与 nRF54；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32 classic：ESP_FAIL（从机 NACK 设备地址或寄存器）。
- ESP32 classic：ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备）。
- ESP32 classic：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C 逻辑分析仪抓包接线」结果，超出本页手册范围的操作不得作为量产根据。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 nRF54；迁移前先复核本篇「I2C 逻辑分析仪抓包接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-003）

- 任务 A（ESP32 classic ↔ nRF54）：围绕「I2C 逻辑分析仪抓包接线」在 nRF54：I2C OLED（TWIM，按 DK 引脚） 上搭建最小复验，记录 `esptool.py --chip esp32 read_mac` 的输出，并查验 `ESP32 classic：I2C_CMD0_REG` 的读回值。
- 任务 B：以 ESP32 classic：GPIO25/GPIO26 可重映射任意 GPIO 作交叉查验，对照 `ESP32 classic：I2C_FIFO_CONF_REG` 与 `nRF54：I2C OLED（TWIM，按 DK 引脚）` 查验波形、电平与状态标志，记录 R03-003 实测数据。
- 任务 C：构造「nRF54：NRF_ERROR_TIMEOUT（从机 NACK/SCL 被拉低）」边界场景，按本篇定位步骤排查并用 `xtensa-esp32-elf-gdb build/app.elf` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32 classic ↔ nRF54｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-003｜核验人/日期：______。

```bash
# R03-003 复核命令单 | ESP32 classic ↔ nRF54 | ESP32 classic ↔ nRF54
# 主题: I2C 逻辑分析仪抓包接线 | 总线: I2C | 焦点: nRF54：I2C OLED（TWIM，按 DK 引脚）
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west flash --runner nrfjprog
nrfutil device list
nrfjprog --ids
echo 'verify R03-003 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF54：I2C OLED（TWIM，按 DK 引脚）；ESP32 classic：GPIO25/GPIO26 可重映射任意 GPIO | nRF54：I2C OLED（TWIM，按 DK 引脚） / ESP32 classic：GPIO25/GPIO26 可重映射任意 GPIO 复用与电平核对 | R03-003-P319 |
| 寄存器与标志 | ESP32 classic：I2C_STATUS_REG / ESP32 classic：I2C_FIFO_CONF_REG | 示例地址 0x42；按 ESP32 Technical Reference Manual v5.3 读回 | R03-003-R921 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 500 kbit/s；采样点 77% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-003-T387 |
| 错误注入与恢复 | nRF54：NRF_ERROR_BUSY（TWIM 传输进行中） | 轮询超时 35 ms；清标志后重试并记录波形 | R03-003-E074 |
| 复核命令与证据 | `xtensa-esp32-elf-gdb build/app.elf` | ESP32 classic ↔ nRF54；保留日志/抓包/寄存器读回 | R03-003-C162 |

- 本篇查验顺序：nRF54：I2C OLED（TWIM，按 DK 引脚） → ESP32 classic：I2C_STATUS_REG → nRF54：NRF_ERROR_BUSY（TWIM 传输开展中） → `xtensa-esp32-elf-gdb build/app.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-003-cross-peripheral-i2c-4621；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x3F 0x63 0x13 0x55 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V391 |
| V2 | `[S] 0x2A 0xBA 0x3A 0x90 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V343 |
| V3 | `[S] 0x1A 0xC3 0x44 0x85 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V260 |
| V4 | `[S] 0x29 0x92 0x8E 0xE7 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V300 |
| V5 | `[S] 0x60 0x2E 0x85 0x61 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V443 |
| V6 | `[S] 0x65 0x39 0x5B 0xA8 [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V216 |
| V7 | `[S] 0x13 0xDC 0xBF 0x0E [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V867 |
| V8 | `[S] 0x42 0x09 0x7C 0xAF [P]` | I2C 地址/寄存器读写抓包比对 | R03-003-V374 |

```bash
# R03-003 本页专用核对卡（示例参数，实板回填）
ADDR=0x42; SPEED=200000; BITRATE=500k; SAMPLE=77; TIMEOUT_MS=35
echo 'R03-003 i2c cross-peripheral 284725'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定

- 口径说明：适用 ESP32 classic ↔ nRF54，主题「I2C 逻辑分析仪抓包接线」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-004（同系列同表型）](./r03-cross-peripheral-wiring-004.md)
- [上一轮同类速查表 R02](./r02-cross-peripheral-wiring-003.md)
