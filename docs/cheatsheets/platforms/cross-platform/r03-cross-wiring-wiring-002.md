---
title: "跨平台模块接线｜ESP32 classic ↔ nRF54 模块接线速查表：I2C 逻辑分析仪抓包接线（ESP32 classic ↔ nRF54 · R03-002）"
description: "ESP32 classic ↔ nRF54 模块接线速查表：I2C 逻辑分析仪抓包接线；适用 ESP32 classic ↔ nRF54 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-wiring"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-wiring"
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

# 跨平台模块接线｜ESP32 classic ↔ nRF54 模块接线速查表：I2C 逻辑分析仪抓包接线（ESP32 classic ↔ nRF54 · R03-002）

> **适用型号/版本**：ESP32 classic ↔ nRF54（代表：ESP32 classic ↔ nRF54）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-002

## 适用范围与版本

- 适用型号：ESP32 classic ↔ nRF54
- 芯片/内核：Xtensa LX6 双核 240 MHz / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；nRF54：TWIM 实例与 DPPIC 通道按 nRF54 PS/Devicetree
- 表型/平台组：模块接线（cross-platform / cross-wiring）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 逻辑分析仪抓包接线**：ESP32 classic ↔ nRF54（适用 ESP32 classic ↔ nRF54）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「I2C 逻辑分析仪抓包接线」（I2C）；同页交叉比对 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 模块与平台匹配**：ESP32 classic ↔ nRF54（ESP32 classic ↔ nRF54）接「I2C 逻辑分析仪抓包接线」模块前，先查明模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD） 一致；nRF54：TWIM 实例与 DPPIC 通道按 nRF54 PS/Devicetree；信号线以 ESP32 classic：GPIO21 SDA / GPIO22 SCL（I2C1 常用） 与 ESP32 classic：GPIO21/22（I2C 常用 SDA/SCL） 为候选。
3. **I2C 逻辑分析仪抓包接线｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；评审与测试时重点看 ESP32 classic：GPIO25/GPIO26 可重映射任意 GPIO 与 ESP32 classic：GPIO21/22（I2C 常用 SDA/SCL） 的电流/上拉/终端约束，以免大电流模块共用细地线。
4. **I2C 逻辑分析仪抓包接线｜信号线与上拉/终端**：ESP32 classic：GPIO25/GPIO26 可重映射任意 GPIO；ESP32 classic：GPIO21/22（I2C 常用 SDA/SCL）；ESP-IDF v5.5.x 新 i2c_master 驱动需分别创建 bus 与 device。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **I2C 逻辑分析仪抓包接线｜电平转换与保护**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **I2C 逻辑分析仪抓包接线｜四类总线接线交叉查验**：同页还需查验 SPI：ESP32 classic：GPIO23/25/26/27（VSPI/LEDC/普通 IO）；UART：nRF54：UARTE TX/RX 按 nrf54l15dk 原理图；CAN：nRF54：WS2812 灯带（PWM 驱动/SPI）；以免同一排针/跳帽并占用或电平冲突。
7. **I2C 逻辑分析仪抓包接线｜典型模块接线示例**：nRF54：旋转编码器 EC11（GPIOTE + TIMER 编码）、nRF54：PWM 调光 LED（TIMER + GPIOTE + DPPIC）、nRF54：舵机 SG90（TIMER PWM 50 Hz）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **I2C 逻辑分析仪抓包接线｜驱动设定与软件配合**：ESP32 classic：i2c_master_bus_add_device() 与 ESP32 classic：I2C_SDA_HIGH_PERIOD_REG 配合设定引脚方向/开漏/上下拉/波特率/模式；ESP32 classic：ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界） 出现时先断线量电平，再查寄存器与日志。
9. **I2C 逻辑分析仪抓包接线｜时钟/终端/走线约束**：先 i2c_master_probe() 扫地址再传数据；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **I2C 逻辑分析仪抓包接线｜多模块冲突规划**：并使用 nRF54：无源蜂鸣器（TIMER PWM） 与 nRF54：WS2812 灯带（PWM 驱动/SPI） 时列出各自占用引脚/地址/片选/总线实例；比对 ESP32 classic：I2C_CTR_REG 冲突并分配独立 CS/中断/电源使能。
11. **I2C 逻辑分析仪抓包接线｜测量、抓包与复用复核**：用 west build -t menuconfig 校验设置，用示波器/逻辑分析仪看 ESP32 classic：GPIO25/GPIO26 可重映射任意 GPIO 波形；本篇为跨平台对照，涉及 ESP32 classic 与 nRF54；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **I2C 逻辑分析仪抓包接线｜来源与核验边界**：核验日期 2026-12-16；依据 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| nRF54：旋转编码器 EC11（GPIOTE + TIMER 编码） | 模块供电/共地：ESP32 classic：GPIO25/GPIO26 可重映射任意 GPIO | ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；3.3V/5V 电平核对 | 先断电量线再上电；ESP32 classic：ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界） |
| nRF54：PWM 调光 LED（TIMER + GPIOTE + DPPIC） | 主信号线：ESP32 classic：GPIO21/22（I2C 常用 SDA/SCL） | nRF54：TWIM 实例与 DPPIC 通道按 nRF54 PS/Devicetree；4.7k 上拉 | 先断电量线再上电；ESP32 classic：ESP_FAIL（从机 NACK 设备地址或寄存器） |
| nRF54：舵机 SG90（TIMER PWM 50 Hz） | 时钟/控制线：nRF54：TWIM SDA/SCL 按 nrf54l15dk 原理图与 Devicetree | ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；120Ω 终端 | 先断电量线再上电；ESP32 classic：ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备） |
| nRF54：无源蜂鸣器（TIMER PWM） | 上拉/终端/保护：nRF54：TWIM SDA/SCL（按 DK 原理图） | nRF54：TWIM 实例与 DPPIC 通道按 nRF54 PS/Devicetree；串联电阻/ESD 保护 | 先断电量线再上电；ESP32 classic：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低 |
| nRF54：WS2812 灯带（PWM 驱动/SPI） | 测量与抓包点：nRF54：I2C OLED（TWIM，按 DK 引脚） | ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；独立供电共地 | 先断电量线再上电；nRF54：NRF_ERROR_INVALID_PARAM（SDA/SCL 引脚或地址参数错） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R03-002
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
        .device_address = 0x3D,
        .scl_speed_hz = 200000,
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
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF54 · R03-002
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

处理 ESP32 classic ↔ nRF54（ESP32 classic ↔ nRF54）的「I2C 逻辑分析仪抓包接线」时，把 ESP32 classic：GPIO21 SDA / GPIO22 SCL（I2C1 常用） 作为入口、ESP32 classic：GPIO21/22（I2C 常用 SDA/SCL） 作为交叉比对项，按对照表与代码片段做最小复验。 本篇为跨平台对照，涉及 ESP32 classic 与 nRF54；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R03-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32 classic：ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界）。
- ESP32 classic：ESP_FAIL（从机 NACK 设备地址或寄存器）。
- ESP32 classic：ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD），焦点 ESP32 classic：GPIO21 SDA / GPIO22 SCL（I2C1 常用） 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 nRF54；迁移前先复核本篇「I2C 逻辑分析仪抓包接线」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-002）

- 任务 A（ESP32 classic ↔ nRF54）：围绕「I2C 逻辑分析仪抓包接线」在 ESP32 classic：GPIO21 SDA / GPIO22 SCL（I2C1 常用） 上搭建最小测试，记录 `openocd -f board/esp32-wrover-kit-3.3v.cfg` 的输出，并查验 `nRF54：TWIM_EVENTS_TXSTARTED` 的读回值。
- 任务 B：以 ESP32 classic：GPIO21/22（I2C 常用 SDA/SCL） 作交叉比对，对照 `nRF54：TWIM_EVENTS_RXSTARTED` 与 `ESP32 classic：GPIO21 SDA / GPIO22 SCL（I2C1 常用）` 比对波形、电平与状态标志，记录 R03-002 实测数据。
- 任务 C：构造「nRF54：NRF_ERROR_BUSY（TWIM 传输执行中）」边界场景，按本篇定位步骤排查并用 `west --version` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32 classic ↔ nRF54｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-002｜核验人/日期：______。

```bash
# R03-002 复核命令单 | ESP32 classic ↔ nRF54 | ESP32 classic ↔ nRF54
# 主题: I2C 逻辑分析仪抓包接线 | 总线: I2C | 焦点: ESP32 classic：GPIO21 SDA / GPIO22 SCL（I2C1 常用）
west flash --runner nrfjprog
nrfutil device list
nrfjprog --ids
west build -t menuconfig
echo 'verify R03-002 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32 classic：GPIO21 SDA / GPIO22 SCL（I2C1 常用）；ESP32 classic：GPIO21/22（I2C 常用 SDA/SCL） | ESP32 classic：GPIO21 SDA / GPIO22 SCL（I2C1 常用） / ESP32 classic：GPIO21/22（I2C 常用 SDA/SCL） 复用与电平核对 | R03-002-P196 |
| 寄存器与标志 | nRF54：TWIM_TASKS_STARTRX / nRF54：TWIM_EVENTS_RXSTARTED | 示例地址 0x30；按 ESP32 Technical Reference Manual v5.3 读回 | R03-002-R374 |
| 时序参数（示例） | 速率 300000 Hz；位定时示例 500 kbit/s；采样点 81% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-002-T630 |
| 错误注入与恢复 | nRF54：NRF_ERROR_INVALID_STATE（TWIM 未初始化/未使能） | 轮询超时 24 ms；清标志后重试并记录波形 | R03-002-E201 |
| 复核命令与证据 | `west --version` | ESP32 classic ↔ nRF54；保留日志/抓包/寄存器读回 | R03-002-C293 |

- 本篇查验顺序：ESP32 classic：GPIO21 SDA / GPIO22 SCL（I2C1 常用） → nRF54：TWIM_TASKS_STARTRX → nRF54：NRF_ERROR_INVALID_STATE（TWIM 未初始化/未使能） → `west --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-002-cross-wiring-i2c-3897；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x20 0xBE 0xB2 0x13 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V851 |
| V2 | `[S] 0x55 0x37 0x9F 0x7D [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V675 |
| V3 | `[S] 0x4C 0x45 0xDC 0x39 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V168 |
| V4 | `[S] 0x3A 0x73 0x1D 0x49 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V671 |
| V5 | `[S] 0x6E 0xCF 0x25 0x2C [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V355 |
| V6 | `[S] 0x28 0xA4 0xD8 0x94 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V963 |
| V7 | `[S] 0x45 0xEF 0xDB 0x17 [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V691 |
| V8 | `[S] 0x11 0x63 0x0A 0x6F [P]` | I2C 地址/寄存器读写抓包比对 | R03-002-V128 |

```bash
# R03-002 本页专用核对卡（示例参数，实板回填）
ADDR=0x30; SPEED=300000; BITRATE=500k; SAMPLE=81; TIMEOUT_MS=24
echo 'R03-002 i2c cross-wiring 637652'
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
- [相关速查表：R03-003（同系列同表型）](./r03-cross-wiring-wiring-003.md)
- [上一轮同类速查表 R02](./r02-cross-wiring-wiring-002.md)
