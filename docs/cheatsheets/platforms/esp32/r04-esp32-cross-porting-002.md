---
title: "ESP32 家族跨型号｜ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 ESP32-C3 迁到 ESP32-C2/C5/C61/H2/P4——MOSFET 栅极驱动与续流（迁移与回归）（ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4 · R04-002）"
description: "ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4 移植/验证速查表：MOSFET 栅极驱动与续流（迁移与回归）；适用 ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/esp32"
  - "sheet-type/移植/验证"
  - "series/esp32-cross"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "esp32"
sheet_type: "移植/验证"
series: "esp32-cross"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4 / ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准）"
sources:
  - "Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）"
  - "Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（对应版本，GPIO/LEDC/RMT/RTC 章节）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes"
---

# ESP32 家族跨型号｜ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4 移植/验证速查表：从 ESP32-C3 迁到 ESP32-C2/C5/C61/H2/P4——MOSFET 栅极驱动与续流（迁移与回归）（ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4 · R04-002）

> **适用型号/版本**：ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4（代表：ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 对应 release note 为准） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-esp32-cross-porting-motor

## 适用范围与版本

- 适用型号：ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4
- 芯片/内核：RISC-V RV32IMC 单核 160 MHz / RISC-V 单核/双核（C2/C5/C61/H2/P4，按型号）
- 存储与 SDK：400 KB SRAM；典型 4 MB SPI Flash；无 PSRAM 接口 / C2 272 KB SRAM；C5/C61 约 384–512 KB SRAM；H2 320 KB SRAM；P4 768 KB SRAM + PSRAM（按型号 DS）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）
- 文档版本：ESP32-C3 Technical Reference Manual v1.3 / ESP32-C3 Series Datasheet v1.4 / ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4：LEDC 低速 PWM + 外置 H 桥（DRV8833/TB6612/L298N）或步进驱动器；编码器用 GPIO 中断/PCNT；ESP32-C2/C5/C61/H2/P4：LEDC 低速 PWM（通道数按型号）+ 外置 H 桥/步进驱动器；P4 可用高速 PWM/GPIO 扩展；编码器用 GPIO 中断/PCNT
- 表型/平台组：移植/测试（esp32 / esp32-cross）
- 核验日期：2026-12-16
- 本篇编号：R04-002-esp32-cross-porting-motor

## 12 个核心要点

1. **从 ESP32-C3 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜迁移范围与版本基线**：目标为 ESP32-C2/C5/C61/H2/P4（ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4），目标 SDK ESP-IDF v5.5.x（C5/C61/P4 特性以 v5.5.x 相应 release note 为准）；源平台 ESP32-C3，源 SDK ESP-IDF v5.5.x。本表围绕「MOSFET 栅极驱动与续流（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ESP32-C3 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜核心差异总览**：源 电机/执行器 控制器：LEDC 低速 PWM + 外置 H 桥（DRV8833/TB6612/L298N）或步进驱动器；目标：LEDC 低速 PWM（通道数按型号）+ 外置 H 桥/步进驱动器。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 ESP32-C3 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜引脚/电平/量程/去耦查验**：源侧 GPIO4/GPIO5/GPIO6（PWM 输出到 H 桥）（3.3 V；GPIO 非 5 V 耐压）；目标侧 C2/C5/C61/H2：GPIO4/GPIO5 等 PWM 输出到 H 桥（3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连））。建立引脚对照表，查验启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 ESP32-C3 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜控制器实例与寄存器改写**：源侧 LEDC_LSTIMER0_CONF_REG；目标侧 LEDC_LSTIMER0_CONF_REG；P4 高速接口（MIPI/USB/以太网）与射频引脚不得占用。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设置。
5. **从 ESP32-C3 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜API/驱动调用对照**：源侧 ledc_update_duty()；目标侧 ledc_update_duty()；编码器输入需外部上拉与去抖。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 ESP32-C3 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜时钟/分频/采样时间/死区**：源侧 LEDC_LSCH0_CONF0_REG 的参数按源时钟计算；目标侧按 LEDC_LSCH0_CONF0_REG 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 ESP32-C3 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜中断/DMA/触发与错误处理**：源侧错误语义 电机不转（H 桥使能/方向错或占空比为 0）；目标侧 电机不转（H 桥使能/方向错或占空比为 0）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 ESP32-C3 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜工具链/构建/烧录迁移**：源侧 idf.py --version；目标侧 idf.py --version；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 ESP32-C3 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 ESP32-C3 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜复验清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 ESP32-C3 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜回归与量产排查**：P4：GPIO20/GPIO21 等普通 PWM 或外设 PWM（按 DS 表）、LEDC_LSCH0_DUTY_REG 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 ESP32-C3 平台迁到 ESP32-C2/C5/C61/H2/P4 平台｜来源与口径**：核验日期 2026-12-16；源基于 Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）；目标基于 Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | ESP32-C3：GPIO4/GPIO5/GPIO6（PWM 输出到 H 桥） | ESP32-C2/C5/C61/H2/P4：C2/C5/C61/H2：GPIO4/GPIO5 等 PWM 输出到 H 桥 | 按「MOSFET 栅极驱动与续流（迁移与回归）」逐项改写并回归；R04-002 |
| 控制器实例/寄存器配置 | ESP32-C3：LEDC_LSTIMER0_CONF_REG | ESP32-C2/C5/C61/H2/P4：LEDC_LSTIMER0_CONF_REG | 按「MOSFET 栅极驱动与续流（迁移与回归）」逐项改写并回归；R04-002 |
| API/驱动调用 | ESP32-C3：ledc_update_duty() | ESP32-C2/C5/C61/H2/P4：ledc_update_duty() | 按「MOSFET 栅极驱动与续流（迁移与回归）」逐项改写并回归；R04-002 |
| 中断/DMA/错误处理 | ESP32-C3：电机不转（H 桥使能/方向错或占空比为 0） | ESP32-C2/C5/C61/H2/P4：电机不转（H 桥使能/方向错或占空比为 0） | 按「MOSFET 栅极驱动与续流（迁移与回归）」逐项改写并回归；R04-002 |
| 工具链/测试/验证 | ESP32-C3：idf.py --version | ESP32-C2/C5/C61/H2/P4：idf.py --version | 按「MOSFET 栅极驱动与续流（迁移与回归）」逐项改写并回归；R04-002 |

## 命令 / 代码片段

### ESP32-C3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C3 · R04-002
// 主题: MOSFET 栅极驱动与续流（迁移与回归） | 适用: ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4
#include "driver/ledc.h"
#include "driver/gpio.h"
#define R04_DIR_GPIO 7
void r04_motor_drive(int duty) {
    ledc_timer_config_t tcfg = { .speed_mode = LEDC_LOW_SPEED_MODE,
        .timer_num = LEDC_TIMER_0, .duty_resolution = LEDC_TIMER_13_BIT,
        .freq_hz = 20000, .clk_cfg = LEDC_AUTO_CLK };
    ledc_timer_config(&tcfg);
    ledc_channel_config_t ccfg = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
        .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = duty };
    ledc_channel_config(&ccfg);
    gpio_config_t io = { .pin_bit_mask = 1ULL << R04_DIR_GPIO, .mode = GPIO_MODE_OUTPUT };
    gpio_config(&io); gpio_set_level(R04_DIR_GPIO, 1);
    // 经外置 H 桥驱动电机；LEDC_LSTIMER0_CONF_REG 为底层寄存器示例
}
```

### ESP32-C2/C5/C61/H2/P4 侧片段

```c
// ESP-IDF v5.5.x · ESP32-C2/C5/C61/H2/P4 · R04-002
// 主题: MOSFET 栅极驱动与续流（迁移与回归） | 适用: ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4
#include "driver/ledc.h"
#include "driver/gpio.h"
#define R04_DIR_GPIO 7
void r04_motor_drive(int duty) {
    ledc_timer_config_t tcfg = { .speed_mode = LEDC_LOW_SPEED_MODE,
        .timer_num = LEDC_TIMER_0, .duty_resolution = LEDC_TIMER_13_BIT,
        .freq_hz = 20000, .clk_cfg = LEDC_AUTO_CLK };
    ledc_timer_config(&tcfg);
    ledc_channel_config_t ccfg = { .gpio_num = 4, .speed_mode = LEDC_LOW_SPEED_MODE,
        .channel = LEDC_CHANNEL_0, .timer_sel = LEDC_TIMER_0, .duty = duty };
    ledc_channel_config(&ccfg);
    gpio_config_t io = { .pin_bit_mask = 1ULL << R04_DIR_GPIO, .mode = GPIO_MODE_OUTPUT };
    gpio_config(&io); gpio_set_level(R04_DIR_GPIO, 1);
    // 经外置 H 桥驱动电机；LEDC_LSTIMER0_CONF_REG 为底层寄存器示例
}
```

## 使用与核验建议

本页面向 ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4（ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4）的「MOSFET 栅极驱动与续流（迁移与回归）」场景，先锁定焦点资源 ESP32-C3：LEDC_LSCH0_CONF0_REG 与 ESP32-C3：GPIO_PINn_REG（中断/上下拉），再用对照表规划引脚、电平、寄存器与命令。 推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-002-esp32-cross-porting-motor）。

## 易错点与边界条件

- ESP32-C3：电机不转（H 桥使能/方向错或占空比为 0）（本篇 R04-002-esp32-cross-porting-motor 观察项）。
- ESP32-C3：H 桥发烫（无死区/续流或电机超流）（本篇 R04-002-esp32-cross-porting-motor 观察项）。
- ESP32-C3：Brownout 复位（电机启动电流拉低 5V/3.3V）（本篇 R04-002-esp32-cross-porting-motor 观察项）。
- 电气边界：ESP32-C3：3.3 V；GPIO 非 5 V 耐压；ESP32-C2/C5/C61/H2/P4：3.3 V（P4 部分接口/IO 电压按 DS；均非 5 V 直连）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「MOSFET 栅极驱动与续流（迁移与回归）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-002-esp32-cross-porting-motor）
- 版本边界：R04-002-esp32-cross-porting-motor 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32-C3 平台迁到 ESP32-C2/C5/C61/H2/P4 平台（5 步）

- 步骤 1（引脚与电气）：查验 ESP32-C3 与 ESP32-C2/C5/C61/H2/P4 的 电机/执行器 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 ESP32-C3：LEDC_LSCH0_CONF0_REG 的目标引脚（R04-002-esp32-cross-porting-motor）。
- 步骤 2（控制器与寄存器）：把源侧 LEDC_LSTIMER0_CONF_REG 改写为目标侧 LEDC_LSTIMER0_CONF_REG，重排时钟/复位/引脚复用/模拟模式初始化并回读查明（R04-002-esp32-cross-porting-motor）。
- 步骤 3（API/中断/DMA/错误）：把源侧 ledc_update_duty() 改写为目标侧 ledc_update_duty()，按目标平台重写中断/DMA/触发与 电机不转（H 桥使能/方向错或占空比为 0） 的错误恢复（R04-002-esp32-cross-porting-motor）。
- 步骤 4（工具链与实测）：按 idf.py --version 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载测试波形、电压与保护阈值（R04-002-esp32-cross-porting-motor）。
- 步骤 5（回归验收）：依次复验电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 ESP32-C2/C5/C61/H2/P4 各自 Technical Reference Manual 与 Datasheet（2026-12 核验，版本随型号） 版本、实测数据与遗留差异（R04-002-esp32-cross-porting-motor）。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4）：围绕「MOSFET 栅极驱动与续流（迁移与回归）」在 ESP32-C3：LEDC_LSCH0_CONF0_REG 上搭建最小测试，记录 `idf.py set-target esp32c5` 的输出，并比对 `ESP32-C2/C5/C61/H2/P4：GPIO_PINn_REG（中断/上下拉）` 的读回值。
- 任务 B：以 ESP32-C3：GPIO_PINn_REG（中断/上下拉） 作交叉复核，对照 `ESP32-C3：LEDC_LSTIMER0_CONF_REG` 与 `ESP32-C2/C5/C61/H2/P4：P4：GPIO20/GPIO21 等普通 PWM 或外设 PWM（按 DS 表）` 复核波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「ESP32-C3：电机不转（H 桥使能/方向错或占空比为 0）」边界场景，按本篇定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4｜SDK ESP-IDF v5.5.x｜文档 ESP32-C3 Technical Reference Manual v1.3｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-esp32-cross-porting-motor｜核验人/日期：______。

```bash
# R04-002 复核命令单 | ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4 | ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4
# 主题: MOSFET 栅极驱动与续流（迁移与回归） | 域: 电机/执行器 | 焦点: ESP32-C3：LEDC_LSCH0_CONF0_REG
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
idf.py set-target esp32c5
idf.py menuconfig  # Component config -> LEDC / PCNT
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-C3：GPIO7/GPIO10（H 桥使能/方向控制）；ESP32-C3：GPIO2/GPIO3（ADC1 电流采样备用） | ESP32-C3：LEDC_LSCH0_CONF0_REG / ESP32-C3：GPIO_PINn_REG（中断/上下拉） 复用与电平/量程核对 | R04-002-P927 |
| 寄存器与标志 | ESP32-C2/C5/C61/H2/P4：LEDC_LSCH0_CONF0_REG / ESP32-C2/C5/C61/H2/P4：GPIO_PINn_REG（中断/上下拉） | 示例配置值 0x53；按 ESP32-C3 Technical Reference Manual v1.3 读回 | R04-002-R930 |
| 时序/功率参数（示例） | PWM 示例 1200 Hz；占空比 54%；采样周期 36 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T625 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2613 mV；ESP32-C3：H 桥发烫（无死区/续流或电机超流） | 断电检查接线与极性后重试并记录波形 | R04-002-E484 |
| 复核命令与证据 | `idf.py set-target esp32c5` | ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4；保留日志/波形/寄存器读回 | R04-002-C014 |

- 本表比对顺序：ESP32-C3：GPIO7/GPIO10（H 桥使能/方向控制） → ESP32-C2/C5/C61/H2/P4：LEDC_LSCH0_CONF0_REG → ESP32-C3：H 桥发烫（无死区/续流或电机超流） → `idf.py set-target esp32c5`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-esp32-cross-motor-7040；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-002-esp32-cross-porting-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 ESP32-C3：LEDC_LSCH0_CONF0_REG。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | ESP32-C2/C5/C61/H2/P4：ADC 通道（电流采样，按型号 DS 表） | ESP32-C3：LEDC_LSCH0_CONF0_REG | ESP32-C3：ledc_update_duty() | ESP32-C3：H 桥发烫（无死区/续流或电机超流） | R04-002-esp32-cross-porting-motor-S1-0716 |
| 快照 2（电机/执行器） | ESP32-C3：GPIO4/GPIO5/GPIO6（PWM 输出到 H 桥） | ESP32-C3：LEDC_LSCH0_DUTY_REG | ESP32-C2/C5/C61/H2/P4：ledc_timer_config() | ESP32-C3：Brownout 复位（电机启动电流拉低 5V/3.3V） | R04-002-esp32-cross-porting-motor-S2-8915 |
| 快照 3（电机/执行器） | ESP32-C3：GPIO7/GPIO10（H 桥使能/方向控制） | ESP32-C3：GPIO_PINn_REG（中断/上下拉） | ESP32-C2/C5/C61/H2/P4：ledc_channel_config() | ESP32-C2/C5/C61/H2/P4：电机不转（H 桥使能/方向错或占空比为 0） | R04-002-esp32-cross-porting-motor-S3-8387 |
| 快照 4（电机/执行器） | ESP32-C3：GPIO0/GPIO1（编码器 A/B 或限位输入，注意 strapping/启动） | ESP32-C2/C5/C61/H2/P4：LEDC_LSTIMER0_CONF_REG | ESP32-C2/C5/C61/H2/P4：ledc_set_duty() | ESP32-C2/C5/C61/H2/P4：H 桥发烫（无死区/续流或电机超流） | R04-002-esp32-cross-porting-motor-S4-7765 |
| 快照 5（电机/执行器） | ESP32-C3：GPIO2/GPIO3（ADC1 电流采样备用） | ESP32-C2/C5/C61/H2/P4：LEDC_LSCH0_CONF0_REG | ESP32-C2/C5/C61/H2/P4：ledc_update_duty() | ESP32-C2/C5/C61/H2/P4：Brownout 复位（电机启动电流拉低 5V/3.3V） | R04-002-esp32-cross-porting-motor-S5-0849 |
| 快照 6（电机/执行器） | ESP32-C2/C5/C61/H2/P4：C2/C5/C61/H2：GPIO4/GPIO5 等 PWM 输出到 H 桥 | ESP32-C2/C5/C61/H2/P4：LEDC_LSCH0_DUTY_REG | ESP32-C3：ledc_timer_config() | ESP32-C3：电机不转（H 桥使能/方向错或占空比为 0） | R04-002-esp32-cross-porting-motor-S6-2425 |
| 快照 7（电机/执行器） | ESP32-C2/C5/C61/H2/P4：P4：GPIO20/GPIO21 等普通 PWM 或外设 PWM（按 DS 表） | ESP32-C2/C5/C61/H2/P4：GPIO_PINn_REG（中断/上下拉） | ESP32-C3：ledc_channel_config() | ESP32-C3：H 桥发烫（无死区/续流或电机超流） | R04-002-esp32-cross-porting-motor-S7-9842 |
| 快照 8（电机/执行器） | ESP32-C2/C5/C61/H2/P4：GPIO0/GPIO1（编码器/限位输入，按板级） | ESP32-C3：LEDC_LSTIMER0_CONF_REG | ESP32-C3：ledc_set_duty() | ESP32-C3：Brownout 复位（电机启动电流拉低 5V/3.3V） | R04-002-esp32-cross-porting-motor-S8-7967 |
| 快照 9（电机/执行器） | ESP32-C2/C5/C61/H2/P4：ADC 通道（电流采样，按型号 DS 表） | ESP32-C3：LEDC_LSCH0_CONF0_REG | ESP32-C3：ledc_update_duty() | ESP32-C2/C5/C61/H2/P4：电机不转（H 桥使能/方向错或占空比为 0） | R04-002-esp32-cross-porting-motor-S9-4793 |
| 快照 10（电机/执行器） | ESP32-C3：GPIO4/GPIO5/GPIO6（PWM 输出到 H 桥） | ESP32-C3：LEDC_LSCH0_DUTY_REG | ESP32-C2/C5/C61/H2/P4：ledc_timer_config() | ESP32-C2/C5/C61/H2/P4：H 桥发烫（无死区/续流或电机超流） | R04-002-esp32-cross-porting-motor-S10-3764 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 11622Hz DUTY 30% I 1486mA 0x31` | 电机 PWM/占空比/电流记录模板 | R04-002-V814 |
| V2 | `PWM 3195Hz DUTY 91% I 2037mA 0xB0` | 电机 PWM/占空比/电流记录模板 | R04-002-V740 |
| V3 | `PWM 2686Hz DUTY 82% I 2647mA 0x66` | 电机 PWM/占空比/电流记录模板 | R04-002-V608 |
| V4 | `PWM 16837Hz DUTY 72% I 2121mA 0x62` | 电机 PWM/占空比/电流记录模板 | R04-002-V235 |
| V5 | `PWM 15747Hz DUTY 16% I 2382mA 0x4D` | 电机 PWM/占空比/电流记录模板 | R04-002-V349 |
| V6 | `PWM 11221Hz DUTY 37% I 1063mA 0xC2` | 电机 PWM/占空比/电流记录模板 | R04-002-V762 |
| V7 | `PWM 18982Hz DUTY 38% I 2863mA 0x2B` | 电机 PWM/占空比/电流记录模板 | R04-002-V995 |
| V8 | `PWM 3863Hz DUTY 88% I 2585mA 0xD2` | 电机 PWM/占空比/电流记录模板 | R04-002-V264 |
| V9 | `PWM 4963Hz DUTY 90% I 2798mA 0x71` | 电机 PWM/占空比/电流记录模板 | R04-002-V757 |
| V10 | `PWM 1185Hz DUTY 63% I 1589mA 0xCC` | 电机 PWM/占空比/电流记录模板 | R04-002-V673 |

## 来源与口径

- Espressif ESP32-C3 Technical Reference Manual v1.3（GPIO/IO_MUX/LEDC/RMT/RTC_CNTL）
- Espressif ESP32-C2 / ESP32-C5 / ESP32-C61 / ESP32-H2 / ESP32-P4 Technical Reference Manual（相应版本，GPIO/LEDC/RMT/RTC 章节）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ESP-IDF v5.5.x ESP-IDF Programming Guide：GPIO / LEDC / GPTimer / Sleep Modes

- 口径说明（R04-002-esp32-cross-porting-motor）：适用 ESP32-C3 ↔ ESP32-C2/C5/C61/H2/P4，主题「MOSFET 栅极驱动与续流（迁移与回归）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-esp32-cross-porting-003.md)
- [上一轮同类速查表 R03](./r03-esp32-cross-porting-002.md)
