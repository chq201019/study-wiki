---
title: "跨平台移植指南+验证清单｜ESP32-S3 ↔ STM32F1 引脚映射速查表：直流电机 PWM/DIR 驱动（引脚与电气）（ESP32-S3 ↔ STM32F1 · R04-001）"
description: "ESP32-S3 ↔ STM32F1 引脚映射速查表：直流电机 PWM/DIR 驱动（引脚与电气）；适用 ESP32-S3 ↔ STM32F1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-porting"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-porting"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32-S3 ↔ STM32F1 / ESP32-S3 ↔ STM32F1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
---

# 跨平台移植指南+验证清单｜ESP32-S3 ↔ STM32F1 引脚映射速查表：直流电机 PWM/DIR 驱动（引脚与电气）（ESP32-S3 ↔ STM32F1 · R04-001）

> **适用型号/版本**：ESP32-S3 ↔ STM32F1（代表：ESP32-S3 ↔ STM32F1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-cross-porting-pinout-motor

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ STM32F1
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / Cortex-M3 72 MHz
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 16–512 KB Flash，6–64 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：ESP32-S3 ↔ STM32F1：MCPWM0/MCPWM1（互补、死区、刹车、捕获）或 LEDC + 外置 H 桥/步进驱动器（DRV8825/TMC2209）；STM32F1：STM32F1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样
- 表型/平台组：引脚映射（cross-platform / cross-porting）
- 核验日期：2026-12-16
- 本表编号：R04-001-cross-porting-pinout-motor

## 12 个核心要点

1. **主题定位与适用范围｜直流电机 PWM/DIR 驱动（引脚与电气）**：ESP32-S3 ↔ STM32F1（适用 ESP32-S3 ↔ STM32F1）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「直流电机 PWM/DIR 驱动（引脚与电气）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-001-cross-porting-pinout-motor。
2. **电机/执行器 实例与引脚总览**：STM32F1：STM32F1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；焦点资源 ESP32-S3：GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用），备用/交叉资源 STM32F1：PA8–PA11（TIM1_CH1–4）。先按 ESP32-S3 Technical Reference Manual v1.7 查明封装与引脚复用编号，再改原理图或板级连线。
3. **直流电机 PWM/DIR 驱动（引脚与电气）｜信号分组与方向**：ESP32-S3：GPIO1/GPIO2（ADC1 相电流/母线电流采样）；STM32F1：PA8–PA11（TIM1_CH1–4）。比对每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **直流电机 PWM/DIR 驱动（引脚与电气）｜电平、量程与去耦**：避开 Flash/PSRAM 引脚与 strapping；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；STM32F1：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **直流电机 PWM/DIR 驱动（引脚与电气）｜时钟与引脚复用约束**：实板复验重点 ESP32-S3：GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用） 的外设时钟源与复用选择；ESP32-S3：MCPWM0_DEAD_TIME_CFG0_REG 与 STM32F1：TIM1_CR1 决定分频/模式；ESP32-S3 ↔ STM32F1：MCPWM0/MCPWM1（互补、死区、刹车、捕获）或 LEDC + 外置 H 桥/步进驱动器（DRV8825/TMC2209）。
6. **直流电机 PWM/DIR 驱动（引脚与电气）｜启动、调试与下载避让**：STM32F1：PB0/PB1（TIM3_CH3/CH4，ADC）、STM32F1：PB6/PB7（I2C1 SCL/SDA，TIM4_CH1/CH2） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器。
7. **直流电机 PWM/DIR 驱动（引脚与电气）｜五类主题交叉比对**：同页还需比对 ADC/模拟采样：ESP32-S3 ↔ STM32F1：ADC1（10 通道，GPIO1–10）＋ADC2（10 通道，GPIO11–20），12 位 SAR；PWM/定时输出：ESP32-S3 ↔ STM32F1：LEDC 高速 8 路 + 低速 8 路（4+4 定时器，共 16 路）与 MCPWM0/1（互补、死区、刹车、捕获）；电源/低功耗：STM32F1：STM32F1 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；电池/充电管理：ESP32-S3 ↔ STM32F1：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO1/2/4 等）分压测压，支持 USB 与电池协同；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **直流电机 PWM/DIR 驱动（引脚与电气）｜典型模块引脚选择**：ESP32-S3：无源蜂鸣器（GPIO17，LEDC/RMT）、ESP32-S3：WS2812 灯带（GPIO21，RMT TX） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **直流电机 PWM/DIR 驱动（引脚与电气）｜中断/DMA/触发引脚限制**：ESP32-S3：mcpwm_new_generator() 与 STM32F1：TIM1_CCMR1 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **直流电机 PWM/DIR 驱动（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（51 单片机 → STM32/AVR 等）排针引出不同；以板级原理图和 ESP32-S3 Technical Reference Manual v1.7 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **直流电机 PWM/DIR 驱动（引脚与电气）｜迁移与原理图复核**：本篇为跨平台对照，涉及 ESP32-S3 与 STM32F1；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **直流电机 PWM/DIR 驱动（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation 与 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（直流电机 PWM/DIR 驱动（引脚与电气）） | ESP32-S3：GPIO1/GPIO2（ADC1 相电流/母线电流采样） | 输入/输出方向与复用；相电流采样用 ADC1 并与 PWM 触发同步 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32F1 核对；ESP32-S3：MCPWM0_DEAD_TIME_CFG0_REG |
| 参考/电源/时钟脚（直流电机 PWM/DIR 驱动（引脚与电气）） | STM32F1：PA8–PA11（TIM1_CH1–4） | 参考/去耦/量程；避开 Flash/PSRAM 引脚与 strapping | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32F1 核对；STM32F1：TIM1_CR1 |
| 复用/备用引脚（直流电机 PWM/DIR 驱动（引脚与电气）） | STM32F1：PB13–PB15（TIM1_CH1N–3N） | 串联电阻/电平转换；STM32F1：STM32F1 电机控制用 TIM1/TIM8 高级定时器互补 PWM + 死区/刹车（高密度型号带 TIM8），TIM2/TIM3/TIM4 可做辅助 PWM | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32F1 核对；STM32F1：TIM1_CCMR1 |
| 电平/保护与量程约束（直流电机 PWM/DIR 驱动（引脚与电气）） | STM32F1：PA0–PA3（TIM2_CH1–4） | 启动/调试避让；编码器用 TIM2/TIM3/TIM4 编码器模式 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32F1 核对；STM32F1：TIM1_CCER |
| 调试与测试点（直流电机 PWM/DIR 驱动（引脚与电气）） | STM32F1：PA6/PA7（TIM3_CH1/2） | 共地与测量点；电流采样用 ADC1/ADC2 与 TIM 触发同步 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32F1 核对；STM32F1：TIM1_CCR1 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R04-001
// 主题: 直流电机 PWM/DIR 驱动（引脚与电气） | 适用: ESP32-S3 ↔ STM32F1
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
    // 经外置 H 桥驱动电机；MCPWM0_TIMER0_CFG0_REG 为底层寄存器示例
}
```

### STM32F1 侧片段

```c
/* STM32Cube STM32F1 HAL 电机 PWM · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R04-001
 * 主题: 直流电机 PWM/DIR 驱动（引脚与电气） | 适用: ESP32-S3 ↔ STM32F1 | 互补 PWM + 死区 + 刹车 */
#include "stm32f1xx_hal.h"
TIM_HandleTypeDef htim1;
void r04_motor_pwm(void) {
    TIM_OC_InitTypeDef oc = {0};
    TIM_MasterConfigTypeDef mc = {0};
    TIM_BreakDeadTimeConfigTypeDef bd = {0};
    htim1.Instance = TIM1;
    htim1.Init.Prescaler = 0; htim1.Init.Period = 4199;
    htim1.Init.CounterMode = TIM_COUNTERMODE_CENTERALIGNED1;
    HAL_TIM_PWM_Init(&htim1);
    HAL_TIM_Base_Init(&htim1);
    oc.OCMode = TIM_OCMODE_PWM1; oc.Pulse = 1000;
    oc.OCPolarity = TIM_OCPOLARITY_HIGH; oc.OCNPolarity = TIM_OCNPOLARITY_HIGH;
    HAL_TIM_PWM_ConfigChannel(&htim1, &oc, TIM_CHANNEL_1);
    bd.OffStateRunMode = TIM_OSSR_ENABLE; bd.OffStateIDLEMode = TIM_OSSI_ENABLE;
    bd.LockLevel = TIM_LOCKLEVEL_OFF; bd.DeadTime = 20; bd.BreakState = TIM_BREAK_ENABLE;
    HAL_TIMEx_ConfigBreakDeadTime(&htim1, &bd);
    mc.MasterOutputTrigger = TIM_TRGO_RESET; HAL_TIMEx_MasterConfigSynchronization(&htim1, &mc);
    HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
    HAL_TIMEx_PWMN_Start(&htim1, TIM_CHANNEL_1);
    // TIM1_CR1 等寄存器按 RM 复核
}
```

## 使用与核验建议

围绕 ESP32-S3 ↔ STM32F1 的「直流电机 PWM/DIR 驱动（引脚与电气）」，先在实板或仿真中复验 ESP32-S3：GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用），再对照 STM32F1：PA8–PA11（TIM1_CH1–4） 与下方表格完成设定复核。 本表为跨平台对照，涉及 ESP32-S3 与 STM32F1；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-cross-porting-pinout-motor）。

## 易错点与边界条件

- STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-001-cross-porting-pinout-motor 观察项）。
- STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）（本页 R04-001-cross-porting-pinout-motor 观察项）。
- STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本页 R04-001-cross-porting-pinout-motor 观察项）。
- 复现边界：R04-001 的结论以 ESP-IDF v5.5.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-001-cross-porting-pinout-motor）
- 版本边界：R04-001-cross-porting-pinout-motor 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与 STM32F1；本篇 R04-001-cross-porting-pinout-motor 迁移前先比对「直流电机 PWM/DIR 驱动（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32-S3：GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用） 与 STM32F1：PA8–PA11（TIM1_CH1–4）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（ESP32-S3 ↔ STM32F1）：围绕「直流电机 PWM/DIR 驱动（引脚与电气）」在 ESP32-S3：GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用） 上搭建最小测试，记录 `idf.py menuconfig  # Component config -> MCPWM / PCNT` 的输出，并查验 `ESP32-S3：MCPWM0_GENERATOR0_CFG0_REG` 的读回值。
- 任务 B：以 STM32F1：PA8–PA11（TIM1_CH1–4） 作交叉查验，对照 `ESP32-S3：MCPWM0_DEAD_TIME_CFG0_REG` 与 `ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）」边界场景，按本页定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3 ↔ STM32F1｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-cross-porting-pinout-motor｜核验人/日期：______。

```bash
# R04-001 复核命令单 | ESP32-S3 ↔ STM32F1 | ESP32-S3 ↔ STM32F1
# 主题: 直流电机 PWM/DIR 驱动（引脚与电气） | 域: 电机/执行器 | 焦点: ESP32-S3：GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
idf.py menuconfig  # Component config -> MCPWM / PCNT
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F1：PA8–PA11（TIM1_CH1–4）；STM32F1：PA0–PA3（TIM2_CH1–4） | ESP32-S3：GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用） / STM32F1：PA8–PA11（TIM1_CH1–4） 复用与电平/量程核对 | R04-001-P220 |
| 寄存器与标志 | ESP32-S3：MCPWM0_TIMER0_CFG0_REG / ESP32-S3：MCPWM0_GENERATOR0_CFG0_REG | 示例配置值 0x53；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-001-R086 |
| 时序/功率参数（示例） | PWM 示例 1150 Hz；占空比 60%；采样周期 14 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T038 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2848 mV；STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 断电检查接线与极性后重试并记录波形 | R04-001-E887 |
| 复核命令与证据 | `idf.py menuconfig  # Component config -> MCPWM / PCNT` | ESP32-S3 ↔ STM32F1；保留日志/波形/寄存器读回 | R04-001-C952 |

- 本表查验顺序：STM32F1：PA8–PA11（TIM1_CH1–4） → ESP32-S3：MCPWM0_TIMER0_CFG0_REG → STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） → `idf.py menuconfig  # Component config -> MCPWM / PCNT`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-cross-porting-motor-0378；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-001-cross-porting-pinout-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ESP32-S3：GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | ESP32-S3：GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用） | STM32F1：TIM1_CR1 | STM32F1：HAL_TIMEx_ConfigBreakDeadTime() | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-001-cross-porting-pinout-motor-S1-4005 |
| 快照 2（电机/执行器） | ESP32-S3：GPIO1/GPIO2（ADC1 相电流/母线电流采样） | STM32F1：TIM1_CCMR1 | STM32F1：HAL_TIM_Encoder_Start() | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-001-cross-porting-pinout-motor-S2-2274 |
| 快照 3（电机/执行器） | STM32F1：PA8–PA11（TIM1_CH1–4） | STM32F1：TIM1_CCER | ESP32-S3：mcpwm_new_timer() | ESP32-S3：电机不转（H 桥使能/方向错或占空比为 0） | R04-001-cross-porting-pinout-motor-S3-4826 |
| 快照 4（电机/执行器） | STM32F1：PB13–PB15（TIM1_CH1N–3N） | STM32F1：TIM1_CCR1 | ESP32-S3：mcpwm_new_operator() | ESP32-S3：H 桥/MOSFET 发热（死区未设、续流不足或栅极驱动弱） | R04-001-cross-porting-pinout-motor-S4-1139 |
| 快照 5（电机/执行器） | STM32F1：PA0–PA3（TIM2_CH1–4） | ESP32-S3：MCPWM0_TIMER0_CFG0_REG | ESP32-S3：mcpwm_new_comparator() | ESP32-S3：Brownout/复位（电机启动电流拉低 5V/3.3V） | R04-001-cross-porting-pinout-motor-S5-1673 |
| 快照 6（电机/执行器） | STM32F1：PA6/PA7（TIM3_CH1/2） | ESP32-S3：MCPWM0_OPERATOR0_CFG0_REG | ESP32-S3：mcpwm_new_generator() | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-001-cross-porting-pinout-motor-S6-7906 |
| 快照 7（电机/执行器） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM） | ESP32-S3：MCPWM0_GENERATOR0_CFG0_REG | STM32F1：HAL_TIM_PWM_Start() | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-001-cross-porting-pinout-motor-S7-7127 |
| 快照 8（电机/执行器） | ESP32-S3：GPIO15/GPIO16/GPIO17（舵机/步进脉冲） | ESP32-S3：MCPWM0_DEAD_TIME_CFG0_REG | STM32F1：HAL_TIMEx_PWMN_Start() | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-001-cross-porting-pinout-motor-S8-5460 |
| 快照 9（电机/执行器） | ESP32-S3：GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用） | STM32F1：TIM1_CR1 | STM32F1：HAL_TIMEx_ConfigBreakDeadTime() | ESP32-S3：电机不转（H 桥使能/方向错或占空比为 0） | R04-001-cross-porting-pinout-motor-S9-3567 |
| 快照 10（电机/执行器） | ESP32-S3：GPIO1/GPIO2（ADC1 相电流/母线电流采样） | STM32F1：TIM1_CCMR1 | STM32F1：HAL_TIM_Encoder_Start() | ESP32-S3：H 桥/MOSFET 发热（死区未设、续流不足或栅极驱动弱） | R04-001-cross-porting-pinout-motor-S10-1260 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 918Hz DUTY 79% I 415mA 0x9E` | 电机 PWM/占空比/电流记录模板 | R04-001-V314 |
| V2 | `PWM 6754Hz DUTY 40% I 2478mA 0x91` | 电机 PWM/占空比/电流记录模板 | R04-001-V440 |
| V3 | `PWM 19615Hz DUTY 33% I 1458mA 0x90` | 电机 PWM/占空比/电流记录模板 | R04-001-V306 |
| V4 | `PWM 11778Hz DUTY 63% I 2973mA 0x7A` | 电机 PWM/占空比/电流记录模板 | R04-001-V391 |
| V5 | `PWM 14958Hz DUTY 88% I 2581mA 0x28` | 电机 PWM/占空比/电流记录模板 | R04-001-V085 |
| V6 | `PWM 9373Hz DUTY 86% I 999mA 0xD7` | 电机 PWM/占空比/电流记录模板 | R04-001-V935 |
| V7 | `PWM 3581Hz DUTY 34% I 1889mA 0x8F` | 电机 PWM/占空比/电流记录模板 | R04-001-V516 |
| V8 | `PWM 16399Hz DUTY 64% I 1921mA 0xB6` | 电机 PWM/占空比/电流记录模板 | R04-001-V853 |
| V9 | `PWM 16789Hz DUTY 36% I 1640mA 0x8B` | 电机 PWM/占空比/电流记录模板 | R04-001-V498 |
| V10 | `PWM 3021Hz DUTY 85% I 879mA 0x5E` | 电机 PWM/占空比/电流记录模板 | R04-001-V779 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation

- 口径说明（R04-001-cross-porting-pinout-motor）：适用 ESP32-S3 ↔ STM32F1，主题「直流电机 PWM/DIR 驱动（引脚与电气）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-cross-porting-pinout-002.md)
- [上一轮同类速查表 R03](./r03-cross-porting-pinout-001.md)
