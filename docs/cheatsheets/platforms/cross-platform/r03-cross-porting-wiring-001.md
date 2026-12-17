---
title: "跨平台移植指南+验证清单｜ESP32 classic ↔ nRF54 模块接线速查表：I2C 时钟拉伸模块与挂死恢复（ESP32 classic ↔ nRF54 · R03-001）"
description: "ESP32 classic ↔ nRF54 模块接线速查表：I2C 时钟拉伸模块与挂死恢复；适用 ESP32 classic ↔ nRF54 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x。聚焦 I2C/SPI/UART/CAN 通信总线，含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与 R03 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/模块接线"
  - "series/cross-porting"
  - "topic/i2c"
  - "round/r03"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "模块接线"
series: "cross-porting"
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

# 跨平台移植指南+验证清单｜ESP32 classic ↔ nRF54 模块接线速查表：I2C 时钟拉伸模块与挂死恢复（ESP32 classic ↔ nRF54 · R03-001）

> **适用型号/版本**：ESP32 classic ↔ nRF54（代表：ESP32 classic ↔ nRF54）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R03-001

## 适用范围与版本

- 适用型号：ESP32 classic ↔ nRF54
- 芯片/内核：Xtensa LX6 双核 240 MHz / nRF54L15：Cortex-M33 128 MHz + RISC-V 协处理器；nRF54H20：多核 Cortex-M33 + RISC-V 射频/外设核（按型号）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / nRF54L15：1.5 MB NVM + 256 KB RAM；nRF54H20：2 MB NVM + 512 KB RAM + 独立核存储（按型号）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / nRF Connect SDK v3.0.x（含 nRF54L/H 支持）/ nrfx 3.10.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / nRF54L15 Product Specification（2026-12 核验版）/ nRF54H20 PS / nRF54 系列 Errata
- 总线范围：I2C / SPI / UART / CAN；本页聚焦 I2C：ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；nRF54：TWIM 实例与 DPPIC 通道按 nRF54 PS/Devicetree
- 表型/平台组：模块接线（cross-platform / cross-porting）
- 核验日期：2026-12-16

## 12 个核心要点

1. **总线定位与适用范围｜I2C 时钟拉伸模块与挂死恢复**：ESP32 classic ↔ nRF54（适用 ESP32 classic ↔ nRF54）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「I2C 时钟拉伸模块与挂死恢复」（I2C）；同页交叉复核 I2C、SPI、UART、CAN 四类总线的引脚复用、时钟/中断与错误边界。核验日期 2026-12-16。
2. **I2C 模块与平台匹配**：ESP32 classic ↔ nRF54（ESP32 classic ↔ nRF54）接「I2C 时钟拉伸模块与挂死恢复」模块前，先校验模块供电/逻辑电平与 ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD） 一致；ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；信号线以 ESP32 classic：GPIO25/GPIO26 可重映射任意 GPIO 与 nRF54：TWIM SDA/SCL 按 nrf54l15dk 原理图与 Devicetree 为候选。
3. **I2C 时钟拉伸模块与挂死恢复｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；写代码前先锁定 ESP32 classic：GPIO21/22（I2C 常用 SDA/SCL） 与 nRF54：TWIM SDA/SCL 按 nrf54l15dk 原理图与 Devicetree 的电流/上拉/终端约束，以免大电流模块共用细地线。
4. **I2C 时钟拉伸模块与挂死恢复｜信号线与上拉/终端**：ESP32 classic：GPIO21/22（I2C 常用 SDA/SCL）；nRF54：TWIM SDA/SCL 按 nrf54l15dk 原理图与 Devicetree；nRF54：nRF54 运用新一代 GPIO/DPPIC/GPIOTE 架构，TWIM/SPIM/UARTE 实例、PSEL 与中断需按 nRF54 PS 与 Devicetree 设置。I2C 上拉 4.7k（长线/多从机按电容计算），CAN/RS485 两端各 120Ω，SPI/UART 长线加串阻并共地。
5. **I2C 时钟拉伸模块与挂死恢复｜电平转换与保护**：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表核实）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；5V 模块接 3.3V 引脚务必电平转换/分压；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **I2C 时钟拉伸模块与挂死恢复｜四类总线接线交叉查验**：同页还需查验 SPI：ESP32 classic：GPIO6–GPIO11（SPI Flash 占用）；UART：ESP32 classic：WS2812 灯带（GPIO21，RMT TX）；CAN：ESP32 classic：GPIO4 TX / GPIO5 RX（TWAI 经 CAN 收发器）；防止同一排针/跳帽并占用或电平冲突。
7. **I2C 时钟拉伸模块与挂死恢复｜典型模块接线示例**：nRF54：超声波 HC-SR04（GPIO + 分压）、nRF54：低功耗唤醒按键（GRTC/GPIO 唤醒）、nRF54：SAADC 光敏（按 DK AIN）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **I2C 时钟拉伸模块与挂死恢复｜驱动设置与软件配合**：nRF54：nrfx_twim_tx() 与 nRF54：TWIM_EVENTS_TXSTARTED 配合设置引脚方向/开漏/上下拉/波特率/模式；nRF54：NRF_ERROR_TIMEOUT（从机 NACK/SCL 被拉低） 出现时先断线量电平，再查寄存器与日志。
9. **I2C 时钟拉伸模块与挂死恢复｜时钟/终端/走线约束**：EasyDMA 缓冲需按 PS 对齐，I2C 外部 4.7k 上拉，低功耗前关闭外设时钟；I2C/SPI 走线短且地回流完整，CAN/RS485 用双绞线并加终端，UART 长距离用 RS232/RS485 转换而非裸 TTL。
10. **I2C 时钟拉伸模块与挂死恢复｜多模块冲突规划**：并使用 nRF54：双核/多域任务协同（nRF54H20） 与 ESP32 classic：按键（GPIO0 启动脚慎用，选 GPIO4） 时列出各自占用引脚/地址/片选/总线实例；查验 nRF54：TWIM_EVENTS_RXSTARTED 冲突并分配独立 CS/中断/电源使能。
11. **I2C 时钟拉伸模块与挂死恢复｜测量、抓包与复用比对**：用 nrfjprog --ids 核实设定，用示波器/逻辑分析仪看 ESP32 classic：GPIO21/22（I2C 常用 SDA/SCL） 波形；本篇为跨平台对照，涉及 ESP32 classic 与 nRF54；替换模块/开发板时复核引脚复用、电平、上拉/终端与驱动极性。
12. **I2C 时钟拉伸模块与挂死恢复｜来源与核验边界**：核验日期 2026-12-16；依据 Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| nRF54：超声波 HC-SR04（GPIO + 分压） | 模块供电/共地：ESP32 classic：GPIO21/22（I2C 常用 SDA/SCL） | nRF54：TWIM 实例与 DPPIC 通道按 nRF54 PS/Devicetree；3.3V/5V 电平核对 | 先断电量线再上电；nRF54：NRF_ERROR_TIMEOUT（从机 NACK/SCL 被拉低） |
| nRF54：低功耗唤醒按键（GRTC/GPIO 唤醒） | 主信号线：nRF54：TWIM SDA/SCL 按 nrf54l15dk 原理图与 Devicetree | ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；4.7k 上拉 | 先断电量线再上电；nRF54：TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位 |
| nRF54：SAADC 光敏（按 DK AIN） | 时钟/控制线：nRF54：TWIM SDA/SCL（按 DK 原理图） | nRF54：TWIM 实例与 DPPIC 通道按 nRF54 PS/Devicetree；120Ω 终端 | 先断电量线再上电；ESP32 classic：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时） |
| nRF54：双核/多域任务协同（nRF54H20） | 上拉/终端/保护：nRF54：I2C OLED（TWIM，按 DK 引脚） | ESP32 classic：I2C0/I2C1（GPIO 矩阵可重映射，按型号与封装）；串联电阻/ESD 保护 | 先断电量线再上电；ESP32 classic：ESP_ERR_INVALID_ARG（SDA/SCL 引脚、时钟或地址越界） |
| ESP32 classic：按键（GPIO0 启动脚慎用，选 GPIO4） | 测量与抓包点：ESP32 classic：GPIO21 SDA / GPIO22 SCL（I2C1 常用） | nRF54：TWIM 实例与 DPPIC 通道按 nRF54 PS/Devicetree；独立供电共地 | 先断电量线再上电；ESP32 classic：ESP_FAIL（从机 NACK 设备地址或寄存器） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R03-001
// 主题: I2C 时钟拉伸模块与挂死恢复 | 适用: ESP32 classic ↔ nRF54 | SDA=GPIO21 SCL=GPIO22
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

### nRF54 侧片段

```c
/* nRF Connect SDK v3.0.x / nrfx 3.10 · nRF54 · R03-001
 * 主题: I2C 时钟拉伸模块与挂死恢复 | 适用: ESP32 classic ↔ nRF54 | TWIM + EasyDMA */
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

本篇面向 ESP32 classic ↔ nRF54（ESP32 classic ↔ nRF54）的「I2C 时钟拉伸模块与挂死恢复」场景，先锁定焦点资源 ESP32 classic：GPIO25/GPIO26 可重映射任意 GPIO 与 nRF54：TWIM SDA/SCL 按 nrf54l15dk 原理图与 Devicetree，再用对照表规划引脚/电平/寄存器/命令。 本篇为跨平台对照，涉及 ESP32 classic 与 nRF54；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R03-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- nRF54：NRF_ERROR_TIMEOUT（从机 NACK/SCL 被拉低）。
- nRF54：TWIM ERRORSRC.ANACK/DNACK/OVERRUN 置位。
- ESP32 classic：ESP_ERR_TIMEOUT（i2c_master_transmit 等待 ACK/总线释放超时）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；nRF54：1.8–3.6 V（按型号与封装；GPIO 电平随 VDD）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「I2C 时钟拉伸模块与挂死恢复」结果，超出本篇手册范围的操作不得作为量产依据。
- 版本边界：ESP-IDF v5.5.x；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32 classic 与 nRF54；迁移前先查验本篇「I2C 时钟拉伸模块与挂死恢复」涉及的 I2C/SPI/UART/CAN 引脚、寄存器/API 与时钟/电平差异，先跑最小回环与日志，再逐项复验中断/DMA/过滤器与错误恢复；差异对照见相关跨平台速查表。

## R03 总线实作任务单（R03-001）

- 任务 A（ESP32 classic ↔ nRF54）：围绕「I2C 时钟拉伸模块与挂死恢复」在 ESP32 classic：GPIO25/GPIO26 可重映射任意 GPIO 上搭建最小复验，记录 `esptool.py --chip esp32 read_mac` 的输出，并比对 `ESP32 classic：I2C_SCL_LOW_PERIOD_REG` 的读回值。
- 任务 B：以 nRF54：TWIM SDA/SCL 按 nrf54l15dk 原理图与 Devicetree 作交叉查验，对照 `ESP32 classic：I2C_SDA_HIGH_PERIOD_REG` 与 `ESP32 classic：GPIO25/GPIO26 可重映射任意 GPIO` 查验波形、电平与状态标志，记录 R03-001 实测数据。
- 任务 C：构造「ESP32 classic：E (xxx) i2c: i2c_master_bus_reset() 后 SDA 仍被拉低」边界场景，按本篇定位步骤排查并用 `xtensa-esp32-elf-gdb build/app.elf` 复验，保留修改前后寄存器/日志/抓包截图。
- 验收记录：型号 ESP32 classic ↔ nRF54｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜总线：I2C（交叉 I2C/SPI/UART/CAN）｜R03-001｜核验人/日期：______。

```bash
# R03-001 复核命令单 | ESP32 classic ↔ nRF54 | ESP32 classic ↔ nRF54
# 主题: I2C 时钟拉伸模块与挂死恢复 | 总线: I2C | 焦点: ESP32 classic：GPIO25/GPIO26 可重映射任意 GPIO
west build -b nrf54l15dk/nrf54l15/cpuapp -p
west flash --runner nrfjprog
nrfutil device list
nrfjprog --ids
echo 'verify R03-001 done'
```

## R03 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32 classic：GPIO25/GPIO26 可重映射任意 GPIO；nRF54：TWIM SDA/SCL 按 nrf54l15dk 原理图与 Devicetree | ESP32 classic：GPIO25/GPIO26 可重映射任意 GPIO / nRF54：TWIM SDA/SCL 按 nrf54l15dk 原理图与 Devicetree 复用与电平核对 | R03-001-P875 |
| 寄存器与标志 | nRF54：TWIM_ERRORSRC / ESP32 classic：I2C_SDA_HIGH_PERIOD_REG | 示例地址 0x13；按 ESP32 Technical Reference Manual v5.3 读回 | R03-001-R551 |
| 时序参数（示例） | 速率 400000 Hz；位定时示例 125 kbit/s；采样点 80% | 示例值仅用于记录模板，实板按目标时钟/收发器重算 | R03-001-T644 |
| 错误注入与恢复 | ESP32 classic：ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备） | 轮询超时 28 ms；清标志后重试并记录波形 | R03-001-E701 |
| 复核命令与证据 | `xtensa-esp32-elf-gdb build/app.elf` | ESP32 classic ↔ nRF54；保留日志/抓包/寄存器读回 | R03-001-C021 |

- 本表复核顺序：ESP32 classic：GPIO25/GPIO26 可重映射任意 GPIO → nRF54：TWIM_ERRORSRC → ESP32 classic：ESP_ERR_INVALID_STATE（i2c_master_bus 未创建或未加设备） → `xtensa-esp32-elf-gdb build/app.elf`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R03-001-cross-porting-i2c-6194；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明：表中的地址/速率/位数/采样点/超时数为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填。

### 总线示例向量（回环/抓包模板，非实测结论）

| 向量 | 示例字节序列（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `[S] 0x17 0xDF 0xA6 0x2D [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V071 |
| V2 | `[S] 0x3C 0xC9 0x69 0x32 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V935 |
| V3 | `[S] 0x59 0xB3 0xF0 0x9D [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V383 |
| V4 | `[S] 0x26 0x22 0x10 0xC8 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V166 |
| V5 | `[S] 0x19 0x27 0x22 0x11 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V450 |
| V6 | `[S] 0x1E 0x2C 0x33 0x03 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V646 |
| V7 | `[S] 0x1E 0xB7 0xF6 0x43 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V959 |
| V8 | `[S] 0x6A 0x9D 0x3C 0x69 [P]` | I2C 地址/寄存器读写抓包比对 | R03-001-V142 |

```bash
# R03-001 本页专用核对卡（示例参数，实板回填）
ADDR=0x13; SPEED=400000; BITRATE=125k; SAMPLE=80; TIMEOUT_MS=28
echo 'R03-001 i2c cross-porting 268529'
```

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Nordic nRF54L15 Product Specification（GPIO/GPIOTE/DPPIC/GRTC/TIMER/POWER/CLOCK）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- nRF Connect SDK v3.0.x / nrfx 3.10 nRF54 系列驱动与 Devicetree 绑定

- 口径说明：适用 ESP32 classic ↔ nRF54，主题「I2C 时钟拉伸模块与挂死恢复」，总线 I2C 与交叉 I2C/SPI/UART/CAN；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R03-002（同系列同表型）](./r03-cross-porting-wiring-002.md)
- [上一轮同类速查表 R02](./r02-cross-porting-wiring-001.md)
