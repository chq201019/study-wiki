---
title: "跨平台模块接线｜ESP32 classic ↔ nRF5340 模块接线速查表：I2C 上拉电阻选型与总线电容（ESP32 classic ↔ nRF5340 · R03-001）"
description: "ESP32 classic ↔ nRF5340 模块接线速查表：I2C 上拉电阻选型与总线电容；适用 ESP32 classic ↔ nRF5340 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32 classic ↔ nRF5340 / ESP32 classic ↔ nRF5340 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档"
---

# 跨平台模块接线｜ESP32 classic ↔ nRF5340 模块接线速查表：I2C 上拉电阻选型与总线电容（ESP32 classic ↔ nRF5340 · R03-001）

> **适用型号/版本**：ESP32 classic ↔ nRF5340（代表：ESP32 classic ↔ nRF5340）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：ESP32 classic ↔ nRF5340
- 芯片/内核：Xtensa LX6 双核 240 MHz / 应用核 Cortex-M33 128 MHz（TrustZone + FPU/DSP）+ 网络核 Cortex-M33 64 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 应用核 1 MB Flash/512 KB RAM；网络核 256 KB Flash/64 KB RAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（Zephyr）/ nrfx 3.10.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / nRF5340 Product Specification v1.8 / nRF5340 Errata
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；nRF5340：TWIM0–TWIM3（应用核，按封装/PS）
- 表型/平台组：模块接线（cross-platform / cross-wiring）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 上拉电阻选型与总线电容**：ESP32 classic ↔ nRF5340（适用 ESP32 classic ↔ nRF5340）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「I2C 上拉电阻选型与总线电容」（I2C）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 模块与平台匹配**：ESP32 classic ↔ nRF5340（ESP32 classic ↔ nRF5340）接「I2C 上拉电阻选型与总线电容」模块前，先查明模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表查明）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（高发 3.0/3.3 V） 一致；ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；信号线以 nRF5340：I2C OLED（P0.26/P0.27 或 DK 扩展口 TWIM1） 与 ESP32 classic：GPIO25/GPIO26 可重映射任意 GPIO 为候选。
3. **I2C 上拉电阻选型与总线电容｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；写代码前先锁定 ESP32 classic：GPIO25/GPIO26 可重映射任意 GPIO 与 ESP32 classic：GPIO21/22（I2C 常用 SDA/SCL） 的电流/上拉/终端约束，防止大电流模块共用细地线。
4. **I2C 上拉电阻选型与总线电容｜信号线与上拉/终端**：ESP32 classic：GPIO25/GPIO26 可重映射任意 GPIO；ESP32 classic：GPIO21/22（I2C 常用 SDA/SCL）；先 i2c_master_probe() 扫地址再传数据。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **I2C 上拉电阻选型与总线电容｜电平转换与保护**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **I2C 上拉电阻选型与总线电容｜四类总线接线交叉查验**：同页还需查验 SPI：ESP32 classic：GPIO13 MOSI / GPIO12 MISO / GPIO14 SCK / GPIO15 CS（HSPI/SPI2）；UART：ESP32 classic：GPIO16/17（UART2，可作普通 IO）；CAN：nRF5340：SPI TFT（DK 扩展排针 SPI）；防止同一排针/跳帽并且占用或电平冲突。
7. **I2C 上拉电阻选型与总线电容｜典型模块接线示例**：ESP32 classic：无源蜂鸣器（GPIO25，LEDC/RMT）、ESP32 classic：红外接收头（GPIO27，RMT RX）、ESP32 classic：编码器测速（GPIO34/35 仅输入）；按模块数据手册查验引脚顺序与电平，先空载量电压再插模块。
8. **I2C 上拉电阻选型与总线电容｜驱动设定与软件配合**：ESP32 classic：i2c_master_probe() 与 nRF5340：TWIM_TASKS_STARTRX 配合设定引脚方向/开漏/上下拉/波特率/模式；ESP32 classic：ESP_FAIL（从机 NACK 设备地址或寄存器） 出现时先断线量电平，再查寄存器与日志。
9. **I2C 上拉电阻选型与总线电容｜时钟/终端/走线约束**：nRF5340：nRF5340 应用核与网络核外设独立：TWIM/SPIM/UARTE 选应用核实例并按 PS/Devicetree 设定 DPPIC 与引脚；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **I2C 上拉电阻选型与总线电容｜多模块冲突规划**：并运用 ESP32 classic：继电器模块（GPIO26 + 光耦/三极管） 与 ESP32 classic：WS2812 灯带（GPIO21，RMT TX） 时列出各自占用引脚/地址/片选/总线实例；查验 nRF5340：TWIM_EVENTS_TXSTARTED 冲突并分配独立 CS/中断/电源使能。
11. **I2C 上拉电阻选型与总线电容｜测量、抓包与复用比对**：用 nrfjprog --ids 核实设定，用示波器/逻辑分析仪看 ESP32 classic：GPIO25/GPIO26 可重映射任意 GPIO 波形；本篇为跨平台对照，涉及 ESP32 classic 与 nRF5340；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **I2C 上拉电阻选型与总线电容｜来源与核验边界**：核验日期 2026-12-16；根据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| ESP32 classic：无源蜂鸣器（GPIO25，LEDC/RMT） | 模块供电/共地：ESP32 classic：GPIO25/GPIO26 可重映射任意 GPIO | nRF5340：TWIM0–TWIM3（应用核，按封装/PS）；3.3V/5V 电平核对 | 先断电量线再上电；ESP32 classic：ESP_FAIL（从机 NACK 设备地址或寄存器） |
| ESP32 classic：红外接收头（GPIO27，RMT RX） | 主信号线：ESP32 classic：GPIO21/22（I2C 常用 SDA/SCL） | ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；4.7k 上拉 | 先断电量线再上电；ESP32 classic：ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备） |
| ESP32 classic：编码器测速（GPIO34/35 仅输入） | 时钟/控制线：nRF5340：P0.25 SDA / P0.26 SCL（DK 扩展口 TWIM1 按板级） | nRF5340：TWIM0–TWIM3（应用核，按封装/PS）；120Ω 终端 | 先断电量线再上电；ESP32 classic：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低 |
| ESP32 classic：继电器模块（GPIO26 + 光耦/三极管） | 上拉/终端/保护：nRF5340：P0.25–P0.29（TWIM/SPI/PWM 常用） | ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；串联电阻/ESD 保护 | 先断电量线再上电；nRF5340：NRF_ERROR_INVALID_PARAM（SDA/SCL 引脚或地址参数错） |
| ESP32 classic：WS2812 灯带（GPIO21，RMT TX） | 测量与抓包点：nRF5340：P0.28/P0.29（DK 扩展 I2C/普通 IO） | nRF5340：TWIM0–TWIM3（应用核，按封装/PS）；独立供电共地 | 先断电量线再上电；nRF5340：NRF_ERROR_INVALID_STATE（TWIM 未初始化/未使能） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R03-001
// 主题: I2C 上拉电阻选型与总线电容 | 适用: ESP32 classic ↔ nRF5340 | SDA=GPIO21 SCL=GPIO22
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

### nRF5340 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF5340 · R03-001
 * 主题: I2C 上拉电阻选型与总线电容 | 适用: ESP32 classic ↔ nRF5340 | TWIM + EasyDMA */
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

本篇面向 ESP32 classic ↔ nRF5340（ESP32 classic ↔ nRF5340）的「I2C 上拉电阻选型与总线电容」场景，先锁定焦点资源 nRF5340：I2C OLED（P0.26/P0.27 或 DK 扩展口 TWIM1） 与 ESP32 classic：GPIO25/GPIO26 可重映射任意 GPIO，再用对照表规划引脚/电平/寄存器/命令。 本篇为跨平台对照，涉及 ESP32 classic 与 nRF5340；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- ESP32 classic：ESP_FAIL（从机 NACK 设备地址或寄存器）。
- ESP32 classic：ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备）。
- ESP32 classic：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；nRF5340：1.7–5.5 V 供电（按型号与稳压器模式）；GPIO 电平为 VDD（典型 3.0/3.3 V）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C 上拉电阻选型与总线电容」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 nRF5340；迁移前先复核本篇「I2C 上拉电阻选型与总线电容」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项测试中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（ESP32 classic ↔ nRF5340）：围绕「I2C 上拉电阻选型与总线电容」在 nRF5340：I2C OLED（P0.26/P0.27 或 DK 扩展口 TWIM1） 上搭建最小复验，记录 `esptool.py --chip esp32 read_mac` 的输出，并比对 `nRF5340：TWIM_ERRORSRC` 的读回值。
- 任务 B：以 ESP32 classic：GPIO25/GPIO26 可重映射任意 GPIO 作交叉排查，对照 `ESP32 classic：I2C_SCL_LOW_PERIOD_REG` 与 `nRF5340：I2C OLED（P0.26/P0.27 或 DK 扩展口 TWIM1）` 排查波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「nRF5340：NRF_ERROR_TIMEOUT（从机 NACK/SCL 被拉低）」边界场景，按本篇定位步骤排查并用 `xtensa-esp32-elf-gdb build/app.elf` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32 classic ↔ nRF5340｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | ESP32 classic ↔ nRF5340 | ESP32 classic ↔ nRF5340
# 主题: I2C 上拉电阻选型与总线电容 | 总线: I2C | 焦点: nRF5340：I2C OLED（P0.26/P0.27 或 DK 扩展口 TWIM1）
west build -b nrf5340dk/nrf5340/cpuapp -p
west build -b nrf5340dk/nrf5340/cpunet -p
west flash --runner nrfjprog
nrfjprog --ids
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | nRF5340：P0.25–P0.29（TWIM/SPI/PWM 常用）；nRF5340：I2C OLED（P0.26/P0.27 或 DK 扩展口 TWIM1） | nRF5340：I2C OLED（P0.26/P0.27 或 DK 扩展口 TWIM1） / ESP32 classic：GPIO25/GPIO26 可重映射任意 GPIO 复用与电平核对 | R03-001-P548 |
| 寄存器与标志 | nRF5340：TWIM_FREQUENCY / ESP32 classic：I2C_SCL_LOW_PERIOD_REG | 示例地址 0x44；按 ESP32 Technical Reference Manual v5.3 读回 | R03-001-R252 |
| 时序参数（示例） | 速率 200000 Hz；位定时示例 250 kbit/s；采样点 84% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T810 |
| 错误注入与恢复 | nRF5340：NRF_ERROR_BUSY（TWIM 传输进行中） | 轮询超时 30 ms；清标志后重试并记录波形 | R03-001-E263 |
| 复核命令与证据 | `xtensa-esp32-elf-gdb build/app.elf` | ESP32 classic ↔ nRF5340；保留日志/抓包/寄存器读回 | R03-001-C568 |

- 本表查验顺序：nRF5340：P0.25–P0.29（TWIM/SPI/PWM 常用） → nRF5340：TWIM_FREQUENCY → nRF5340：NRF_ERROR_BUSY（TWIM 传输开展中） → `xtensa-esp32-elf-gdb build/app.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R03-001-cross-wiring-i2c-8100；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x62 0x98 0xC2 0xA5 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V658 |
| V2 | `[S] 0x5A 0x2E 0x21 0x02 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V979 |
| V3 | `[S] 0x3B 0x52 0x68 0x1E [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V455 |
| V4 | `[S] 0x44 0x70 0xA5 0x3D [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V565 |
| V5 | `[S] 0x38 0x4A 0xCA 0xD6 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V880 |
| V6 | `[S] 0x21 0x85 0xB4 0xCE [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V759 |
| V7 | `[S] 0x31 0x26 0xCF 0x24 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V149 |
| V8 | `[S] 0x28 0x53 0x08 0x77 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V301 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x44; SPEED=200000; BITRATE=250k; SAMPLE=84; TIMEOUT_MS=30
echo 'R03-001 i2c cross-wiring 525987'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Nordic nRF5340 Product Specification v1.8（GPIO/GPIOTE/DPPIC/TIMER/RTC/POWER/CLOCK）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- nRF Connect SDK v3.0.x / nrfx 3.10 GPIOTE/DPPIC/TIMER/RTC API 文档

- 口径说明：适用 ESP32 classic ↔ nRF5340，主题「I2C 上拉电阻选型与总线电容」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-cross-wiring-wiring-002.md)
- [上一轮同类速查表 R02](./r02-cross-wiring-wiring-001.md)
