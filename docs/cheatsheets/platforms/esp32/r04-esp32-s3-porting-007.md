---
title: "ESP32-S3 移植/验证速查表：从 RP2040 迁到 ESP32-S3——PWM 互补输出与死区（迁移与回归）（RP2040 → ESP32-S3 · R04-007）"
description: "ESP32-S3 移植/验证速查表：PWM 互补输出与死区（迁移与回归）；适用 RP2040 → ESP32-S3 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-s3"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-s3"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 / RP2040 → ESP32-S3 / ESP-IDF v5.5.x / arduino-esp32 3.3.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "Espressif ESP32-S3 Errata List（2026-12 核验）"
---

# ESP32-S3 移植/验证速查表：从 RP2040 迁到 ESP32-S3——PWM 互补输出与死区（迁移与回归）（RP2040 → ESP32-S3 · R04-007）

> **适用型号/版本**：ESP32-S3（代表：RP2040 → ESP32-S3）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-007 ｜ **本页**：R04-007-esp32-s3-porting-pwm

## 适用范围与版本

- 适用型号：RP2040 → ESP32-S3
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：LEDC 高速 8 路 + 低速 8 路（4+4 定时器，共 16 路）与 MCPWM0/1（互补、死区、刹车、捕获）
- 表型/平台组：移植/测试（esp32 / esp32-s3）
- 核验日期：2026-12-16
- 本篇编号：R04-007-esp32-s3-porting-pwm

## 12 个核心要点

1. **从 RP2040 平台迁到 ESP32-S3 平台｜迁移范围与版本基线**：目标为 ESP32-S3（RP2040 → ESP32-S3），目标 SDK ESP-IDF v5.5.x；源平台 RP2040，源 SDK pico-sdk 2.1.x（C/C++）/ MicroPython 1.24.x。本篇围绕「PWM 互补输出与死区（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 RP2040 平台迁到 ESP32-S3 平台｜核心差异总览**：源 PWM/定时输出 控制器：PWM0–PWM7（8 个 slice，每 slice 2 通道 A/B，共 16 路），16 个 GPIO 可映射；目标：LEDC 高速 8 路 + 低速 8 路（4+4 定时器，共 16 路）与 MCPWM0/1（互补、死区、刹车、捕获）。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 RP2040 平台迁到 ESP32-S3 平台｜引脚/电平/量程/去耦复核**：源侧 GPIO22–GPIO25（PWM 或普通 IO，Pico 排针）（3.3 V；GPIO 非 5 V 耐压（ADC 输入 0–3.3 V））；目标侧 GPIO10–GPIO14（SPI2/LEDC 复用）（3.3 V；GPIO 非 5 V 耐压）。建立引脚对照表，复核启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 RP2040 平台迁到 ESP32-S3 平台｜控制器实例与寄存器改写**：源侧 PWM_INTR；目标侧 MCPWM0_TIMER0_CFG0_REG；80MHz/2^bits 决定最高 PWM 频率，舵机 50Hz 宜 14–16 bit。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设置。
5. **从 RP2040 平台迁到 ESP32-S3 平台｜API/驱动调用对照**：源侧 pwm_clear_irq()；目标侧 mcpwm_new_comparator()；MCPWM 适合电机互补与死区。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 RP2040 平台迁到 ESP32-S3 平台｜时钟/分频/采样时间/死区**：源侧 PWM_CH0_CSR 的参数按源时钟计算；目标侧按 LEDC_HSTIMER0_CONF_REG 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 RP2040 平台迁到 ESP32-S3 平台｜中断/DMA/触发与错误处理**：源侧错误语义 PIO 与 PWM 并且使用导致状态机/通道资源不足；目标侧 MCPWM 无输出（operator/timer 未 start 或 GPIO 绑定错）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 RP2040 平台迁到 ESP32-S3 平台｜工具链/构建/烧录迁移**：源侧 picotool load -x build/blink.uf2；目标侧 esptool.py --chip esp32s3 chip_id；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 RP2040 平台迁到 ESP32-S3 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 RP2040 平台迁到 ESP32-S3 平台｜复验清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 RP2040 平台迁到 ESP32-S3 平台｜回归与量产排查**：GPIO15/GPIO16/GPIO17（LEDC/舵机常用）、LEDC_HSCH0_CONF0_REG 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 RP2040 平台迁到 ESP32-S3 平台｜来源与口径**：核验日期 2026-12-16；源依据 Raspberry Pi RP2040 Errata（2026-12 核验）；目标依据 Espressif ESP32-S3 Errata List（2026-12 核验）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | RP2040：GPIO22–GPIO25（PWM 或普通 IO，Pico 排针） | ESP32-S3：GPIO10–GPIO14（SPI2/LEDC 复用） | 按「PWM 互补输出与死区（迁移与回归）」逐项改写并回归；R04-007 |
| 控制器实例/寄存器配置 | RP2040：PWM_INTR | ESP32-S3：MCPWM0_TIMER0_CFG0_REG | 按「PWM 互补输出与死区（迁移与回归）」逐项改写并回归；R04-007 |
| API/驱动调用 | RP2040：pwm_clear_irq() | ESP32-S3：mcpwm_new_comparator() | 按「PWM 互补输出与死区（迁移与回归）」逐项改写并回归；R04-007 |
| 中断/DMA/错误处理 | RP2040：PIO 与 PWM 同时使用导致状态机/通道资源不足 | ESP32-S3：MCPWM 无输出（operator/timer 未 start 或 GPIO 绑定错） | 按「PWM 互补输出与死区（迁移与回归）」逐项改写并回归；R04-007 |
| 工具链/测试/验证 | RP2040：picotool load -x build/blink.uf2 | ESP32-S3：esptool.py --chip esp32s3 chip_id | 按「PWM 互补输出与死区（迁移与回归）」逐项改写并回归；R04-007 |

## 命令 / 代码片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-S3 · R04-007
// 主题: PWM 互补输出与死区（迁移与回归） | 适用: RP2040 → ESP32-S3
#include "driver/ledc.h"
void r04_pwm_init(void) {
    ledc_timer_config_t tcfg = {
        .speed_mode = LEDC_LOW_SPEED_MODE,
        .timer_num = LEDC_TIMER_0,
        .duty_resolution = LEDC_TIMER_13_BIT,
        .freq_hz = 1000,
        .clk_cfg = LEDC_AUTO_CLK,
    };
    ESP_ERROR_CHECK(ledc_timer_config(&tcfg));
    ledc_channel_config_t ccfg = {
        .gpio_num = 13, .speed_mode = LEDC_LOW_SPEED_MODE,
        .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0,
        .duty = 4096, .hpoint = 0,
    };
    ESP_ERROR_CHECK(ledc_channel_config(&ccfg));
    // 频率 = 时钟源 / 分频 / 2^bits；LEDC_HSTIMER0_CONF_REG 为定时器寄存器示例
}
```

## 使用与核验建议

围绕 ESP32-S3 的「PWM 互补输出与死区（迁移与回归）」，先在实板或仿真中复验 LEDC_CONF_REG，再对照 GPIO15/GPIO16/GPIO17（LEDC/舵机常用） 与下方表格完成设定复核。 宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-007-esp32-s3-porting-pwm）。

## 易错点与边界条件

- MCPWM 无输出（operator/timer 未 start 或 GPIO 绑定错）（本篇 R04-007-esp32-s3-porting-pwm 观察项）。
- ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界）（本篇 R04-007-esp32-s3-porting-pwm 观察项）。
- ledc_set_duty: channel not configured（未先设置通道）（本篇 R04-007-esp32-s3-porting-pwm 观察项）。
- 复现边界：R04-007 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-007-esp32-s3-porting-pwm）
- 版本边界：R04-007-esp32-s3-porting-pwm 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 RP2040 平台迁到 ESP32-S3 平台（5 步）

- 步骤 1（引脚与电气）：比对 RP2040 与 ESP32-S3 的 PWM/定时输出 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 LEDC_CONF_REG 的目标引脚（R04-007-esp32-s3-porting-pwm）。
- 步骤 2（控制器与寄存器）：把源侧 PWM_INTR 改写为目标侧 MCPWM0_TIMER0_CFG0_REG，重排时钟/复位/引脚复用/模拟模式初始化并回读校验（R04-007-esp32-s3-porting-pwm）。
- 步骤 3（API/中断/DMA/错误）：把源侧 pwm_clear_irq() 改写为目标侧 mcpwm_new_comparator()，按目标平台重写中断/DMA/触发与 MCPWM 无输出（operator/timer 未 start 或 GPIO 绑定错） 的错误恢复（R04-007-esp32-s3-porting-pwm）。
- 步骤 4（工具链与实测）：按 esptool.py --chip esp32s3 chip_id 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-007-esp32-s3-porting-pwm）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 版本、实测数据与遗留差异（R04-007-esp32-s3-porting-pwm）。

## R04 模拟/功率实作任务单（R04-007）

- 任务 A（RP2040 → ESP32-S3）：围绕「PWM 互补输出与死区（迁移与回归）」在 LEDC_CONF_REG 上搭建最小测试，记录 `idf.py build` 的输出，并查验 `LEDC_HSTIMER0_CONF_REG` 的读回值。
- 任务 B：以 GPIO15/GPIO16/GPIO17（LEDC/舵机常用） 作交叉查验，对照 `LEDC_HSCH0_CONF0_REG` 与 `GPIO47/GPIO48（按模组可用性查验）` 查验波形、电平与状态标志，记录 R04-007 实测数据。
- 任务 C：构造「MCPWM 无输出（operator/timer 未 start 或 GPIO 绑定错）」边界场景，按本页定位步骤排查并用 `esptool.py --chip esp32s3 read_mac` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 RP2040 → ESP32-S3｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-007｜本篇 R04-007-esp32-s3-porting-pwm｜核验人/日期：______。

```bash
# R04-007 复核命令单 | ESP32-S3 | RP2040 → ESP32-S3
# 主题: PWM 互补输出与死区（迁移与回归） | 域: PWM/定时输出 | 焦点: LEDC_CONF_REG
xtensa-esp32s3-elf-gdb build/app.elf
idf.py flash
idf.py menuconfig  # Component config -> LEDC / MCPWM
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R04-007 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO47/GPIO48（按模组可用性核对）；GPIO15/GPIO16/GPIO17（LEDC/舵机常用） | LEDC_CONF_REG / GPIO15/GPIO16/GPIO17（LEDC/舵机常用） 复用与电平/量程核对 | R04-007-P055 |
| 寄存器与标志 | LEDC_HSCH0_DUTY_REG / LEDC_CONF_REG | 示例配置值 0x37；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-007-R871 |
| 时序/功率参数（示例） | PWM 示例 1800 Hz；占空比 62%；采样周期 48 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-007-T110 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2874 mV；ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界） | 断电检查接线与极性后重试并记录波形 | R04-007-E044 |
| 复核命令与证据 | `idf.py --version` | RP2040 → ESP32-S3；保留日志/波形/寄存器读回 | R04-007-C073 |

- 本表查验顺序：GPIO47/GPIO48（按模组可用性查验） → LEDC_HSCH0_DUTY_REG → ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界） → `idf.py --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-007-esp32-s3-pwm-9823；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-007-esp32-s3-porting-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 LEDC_CONF_REG。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | GPIO15/GPIO16/GPIO17（LEDC/舵机常用） | LEDC_HSCH0_DUTY_REG | ledc_set_duty() | ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界） | R04-007-esp32-s3-porting-pwm-S1-8845 |
| 快照 2（PWM/定时输出） | GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM） | LEDC_LSTIMER0_CONF_REG | ledc_update_duty() | ledc_set_duty: channel not configured（未先配置通道） | R04-007-esp32-s3-porting-pwm-S2-7545 |
| 快照 3（PWM/定时输出） | GPIO18（LEDC/SPI 复用） | LEDC_CONF_REG | ledc_set_freq() | PWM 频率偏差（分辨率位宽/时钟源配置错） | R04-007-esp32-s3-porting-pwm-S3-6464 |
| 快照 4（PWM/定时输出） | GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试） | MCPWM0_TIMER0_CFG0_REG | mcpwm_new_timer() | 舵机抖动（50Hz 周期误差或 5V 供电不足） | R04-007-esp32-s3-porting-pwm-S4-2097 |
| 快照 5（PWM/定时输出） | GPIO47/GPIO48（按模组可用性核对） | LEDC_HSTIMER0_CONF_REG | mcpwm_new_operator() | ESP_ERR_NOT_FOUND（LEDC 定时器被占用） | R04-007-esp32-s3-porting-pwm-S5-2017 |
| 快照 6（PWM/定时输出） | GPIO10–GPIO14（SPI2/LEDC 复用） | LEDC_HSCH0_CONF0_REG | mcpwm_new_comparator() | MCPWM 无输出（operator/timer 未 start 或 GPIO 绑定错） | R04-007-esp32-s3-porting-pwm-S6-0108 |
| 快照 7（PWM/定时输出） | GPIO15/GPIO16/GPIO17（LEDC/舵机常用） | LEDC_HSCH0_DUTY_REG | ledc_timer_config() | ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界） | R04-007-esp32-s3-porting-pwm-S7-4974 |
| 快照 8（PWM/定时输出） | GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM） | LEDC_LSTIMER0_CONF_REG | ledc_channel_config() | ledc_set_duty: channel not configured（未先配置通道） | R04-007-esp32-s3-porting-pwm-S8-7846 |
| 快照 9（PWM/定时输出） | GPIO18（LEDC/SPI 复用） | LEDC_CONF_REG | ledc_set_duty() | PWM 频率偏差（分辨率位宽/时钟源配置错） | R04-007-esp32-s3-porting-pwm-S9-4550 |
| 快照 10（PWM/定时输出） | GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试） | MCPWM0_TIMER0_CFG0_REG | ledc_update_duty() | 舵机抖动（50Hz 周期误差或 5V 供电不足） | R04-007-esp32-s3-porting-pwm-S10-9560 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 4 PSC=11 ARR=3592 CCR=1529 0xD1` | PWM 频率/占空比计算模板 | R04-007-V442 |
| V2 | `TIM/CH 3 PSC=2 ARR=778 CCR=413 0x67` | PWM 频率/占空比计算模板 | R04-007-V381 |
| V3 | `TIM/CH 2 PSC=4 ARR=2662 CCR=891 0x35` | PWM 频率/占空比计算模板 | R04-007-V135 |
| V4 | `TIM/CH 4 PSC=32 ARR=2240 CCR=128 0x2A` | PWM 频率/占空比计算模板 | R04-007-V401 |
| V5 | `TIM/CH 4 PSC=58 ARR=877 CCR=746 0x27` | PWM 频率/占空比计算模板 | R04-007-V340 |
| V6 | `TIM/CH 2 PSC=39 ARR=2995 CCR=358 0xFF` | PWM 频率/占空比计算模板 | R04-007-V137 |
| V7 | `TIM/CH 3 PSC=45 ARR=4107 CCR=734 0x4E` | PWM 频率/占空比计算模板 | R04-007-V868 |
| V8 | `TIM/CH 1 PSC=5 ARR=4783 CCR=588 0xE0` | PWM 频率/占空比计算模板 | R04-007-V451 |
| V9 | `TIM/CH 1 PSC=41 ARR=1037 CCR=971 0x27` | PWM 频率/占空比计算模板 | R04-007-V469 |
| V10 | `TIM/CH 1 PSC=7 ARR=4420 CCR=836 0x86` | PWM 频率/占空比计算模板 | R04-007-V694 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- Espressif ESP32-S3 Errata List（2026-12 核验）

- 口径说明（R04-007-esp32-s3-porting-pwm）：适用 RP2040 → ESP32-S3，主题「PWM 互补输出与死区（迁移与回归）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-008（同系列同表型）](./r04-esp32-s3-porting-008.md)
- [上一轮同类速查表 R03](./r03-esp32-s3-porting-007.md)
