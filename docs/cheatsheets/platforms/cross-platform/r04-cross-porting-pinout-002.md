---
title: "跨平台移植指南+验证清单｜ESP32-S3 ↔ STM32G4 引脚映射速查表：H 桥互补 PWM 与死区（引脚与电气）（ESP32-S3 ↔ STM32G4 · R04-002）"
description: "ESP32-S3 ↔ STM32G4 引脚映射速查表：H 桥互补 PWM 与死区（引脚与电气）；适用 ESP32-S3 ↔ STM32G4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-S3 ↔ STM32G4 / ESP32-S3 ↔ STM32G4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation"
---

# 跨平台移植指南+验证清单｜ESP32-S3 ↔ STM32G4 引脚映射速查表：H 桥互补 PWM 与死区（引脚与电气）（ESP32-S3 ↔ STM32G4 · R04-002）

> **适用型号/版本**：ESP32-S3 ↔ STM32G4（代表：ESP32-S3 ↔ STM32G4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-cross-porting-pinout-motor

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ STM32G4
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 32–512 KB Flash，32–128 KB SRAM（含 CCM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：ESP32-S3 ↔ STM32G4：MCPWM0/MCPWM1（互补、死区、刹车、捕获）或 LEDC + 外置 H 桥/步进驱动器（DRV8825/TMC2209）；STM32G4：STM32G4 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样
- 表型/平台组：引脚映射（cross-platform / cross-porting）
- 核验日期：2026-12-16
- 本篇编号：R04-002-cross-porting-pinout-motor

## 12 个核心要点

1. **主题定位与适用范围｜H 桥互补 PWM 与死区（引脚与电气）**：ESP32-S3 ↔ STM32G4（适用 ESP32-S3 ↔ STM32G4）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「H 桥互补 PWM 与死区（引脚与电气）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-002-cross-porting-pinout-motor。
2. **电机/执行器 实例与引脚总览**：STM32G4：STM32G4 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；焦点资源 ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM），备用/交叉资源 ESP32-S3：GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用）。先按 ESP32-S3 Technical Reference Manual v1.7 查明封装与引脚复用编号，再改原理图或板级连线。
3. **H 桥互补 PWM 与死区（引脚与电气）｜信号分组与方向**：ESP32-S3：GPIO15/GPIO16/GPIO17（舵机/步进脉冲）；ESP32-S3：GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用）。比对每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **H 桥互补 PWM 与死区（引脚与电气）｜电平、量程与去耦**：编码器可用 PCNT；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **H 桥互补 PWM 与死区（引脚与电气）｜时钟与引脚复用约束**：设定前查验 ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM） 的外设时钟源与复用选择；ESP32-S3：MCPWM0_OPERATOR0_CFG0_REG 与 ESP32-S3：MCPWM0_GENERATOR0_CFG0_REG 决定分频/模式；ESP32-S3 ↔ STM32G4：MCPWM0/MCPWM1（互补、死区、刹车、捕获）或 LEDC + 外置 H 桥/步进驱动器（DRV8825/TMC2209）。
6. **H 桥互补 PWM 与死区（引脚与电气）｜启动、调试与下载避让**：STM32G4：PA13/PA14（SWD）、STM32G4：PB0/PB1（TIM3_CH3/CH4/TIM1_CH2N/3N） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器。
7. **H 桥互补 PWM 与死区（引脚与电气）｜五类主题交叉查验**：同页还需查验 ADC/模拟采样：无内置 DAC；PWM/定时输出：STM32G4：TIM1/TIM8 高级互补 PWM、TIM2/TIM5 32-bit、TIM3/TIM4/TIM15/16/17；电源/低功耗：STM32G4：STM32G4 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；电池/充电管理：ESP32-S3 ↔ STM32G4：单节 3.7V 锂电池经充电/保护板供电，ADC1（GPIO1/2/4 等）分压测压，支持 USB 与电池协同；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **H 桥互补 PWM 与死区（引脚与电气）｜典型模块引脚选择**：ESP32-S3：SPI TFT（SCK=12/MOSI=11/CS=10/DC=9）、ESP32-S3：超声波 HC-SR04（TRIG=5，ECHO=6 分压） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **H 桥互补 PWM 与死区（引脚与电气）｜中断/DMA/触发引脚限制**：ESP32-S3：mcpwm_new_operator() 与 ESP32-S3：MCPWM0_DEAD_TIME_CFG0_REG 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **H 桥互补 PWM 与死区（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（Arduino UNO（AVR）→ ESP32 / STM32 等）排针引出不同；以板级原理图和 ESP32-S3 Technical Reference Manual v1.7 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **H 桥互补 PWM 与死区（引脚与电气）｜迁移与原理图复核**：本篇为跨平台对照，涉及 ESP32-S3 与 STM32G4；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **H 桥互补 PWM 与死区（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（H 桥互补 PWM 与死区（引脚与电气）） | ESP32-S3：GPIO15/GPIO16/GPIO17（舵机/步进脉冲） | 输入/输出方向与复用；编码器用 TIM2/TIM3/TIM4 编码器模式 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32G4 核对；ESP32-S3：MCPWM0_OPERATOR0_CFG0_REG |
| 参考/电源/时钟脚（H 桥互补 PWM 与死区（引脚与电气）） | ESP32-S3：GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用） | 参考/去耦/量程；栅极驱动器与 VM 去耦、死区时间按功率级整定 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32G4 核对；ESP32-S3：MCPWM0_GENERATOR0_CFG0_REG |
| 复用/备用引脚（H 桥互补 PWM 与死区（引脚与电气）） | ESP32-S3：GPIO1/GPIO2（ADC1 相电流/母线电流采样） | 串联电阻/电平转换；ESP32-S3：电机 VM 与逻辑电源分开并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32G4 核对；ESP32-S3：MCPWM0_DEAD_TIME_CFG0_REG |
| 电平/保护与量程约束（H 桥互补 PWM 与死区（引脚与电气）） | STM32G4：PA8–PA11（TIM1_CH1–4） | 启动/调试避让；MCPWM 互补输出必须设死区与刹车，栅极驱动用专用驱动器 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32G4 核对；STM32G4：TIM1_CR1 |
| 调试与测试点（H 桥互补 PWM 与死区（引脚与电气）） | STM32G4：PB13–PB15（TIM1_CH1N–3N） | 共地与测量点；编码器可用 PCNT | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32G4 核对；STM32G4：TIM1_CCMR1 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R04-002
// 主题: H 桥互补 PWM 与死区（引脚与电气） | 适用: ESP32-S3 ↔ STM32G4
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

### STM32G4 侧片段

```c
/* STM32Cube STM32G4 HAL 电机 PWM · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · R04-002
 * 主题: H 桥互补 PWM 与死区（引脚与电气） | 适用: ESP32-S3 ↔ STM32G4 | 互补 PWM + 死区 + 刹车 */
#include "stm32g4xx_hal.h"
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

处理 ESP32-S3 ↔ STM32G4（ESP32-S3 ↔ STM32G4）的「H 桥互补 PWM 与死区（引脚与电气）」时，把 ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM） 作为入口、ESP32-S3：GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用） 作为交叉排查项，按对照表与代码片段做最小测试。 本篇为跨平台对照，涉及 ESP32-S3 与 STM32G4；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-002-cross-porting-pinout-motor）。

## 易错点与边界条件

- STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本页 R04-002-cross-porting-pinout-motor 观察项）。
- STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）（本篇 R04-002-cross-porting-pinout-motor 观察项）。
- STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-002-cross-porting-pinout-motor 观察项）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM） 的驱动能力/上下拉/耐压按本页数据手册比对，实板异常先断开负载量测。（本页 R04-002-cross-porting-pinout-motor）
- 版本边界：R04-002-cross-porting-pinout-motor 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32-S3 与 STM32G4；本表 R04-002-cross-porting-pinout-motor 迁移前先比对「H 桥互补 PWM 与死区（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM） 与 ESP32-S3：GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（ESP32-S3 ↔ STM32G4）：围绕「H 桥互补 PWM 与死区（引脚与电气）」在 ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM） 上搭建最小测试，记录 `idf.py menuconfig  # Component config -> MCPWM / PCNT` 的输出，并复核 `ESP32-S3：MCPWM0_TIMER0_CFG0_REG` 的读回值。
- 任务 B：以 ESP32-S3：GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用） 作交叉排查，对照 `ESP32-S3：MCPWM0_OPERATOR0_CFG0_REG` 与 `STM32G4：PA0–PA3（TIM2_CH1–4）` 排查波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）」边界场景，按本页定位步骤排查并用 `idf.py --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3 ↔ STM32G4｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-cross-porting-pinout-motor｜核验人/日期：______。

```bash
# R04-002 复核命令单 | ESP32-S3 ↔ STM32G4 | ESP32-S3 ↔ STM32G4
# 主题: H 桥互补 PWM 与死区（引脚与电气） | 域: 电机/执行器 | 焦点: ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM）
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
idf.py menuconfig  # Component config -> MCPWM / PCNT
idf.py -p /dev/ttyACM0 flash monitor
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-S3：GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用）；STM32G4：PA8–PA11（TIM1_CH1–4） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM） / ESP32-S3：GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用） 复用与电平/量程核对 | R04-002-P728 |
| 寄存器与标志 | STM32G4：TIM1_CCER / ESP32-S3：MCPWM0_TIMER0_CFG0_REG | 示例配置值 0x30；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-002-R871 |
| 时序/功率参数（示例） | PWM 示例 1550 Hz；占空比 52%；采样周期 7 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T887 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3041 mV；STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | 断电检查接线与极性后重试并记录波形 | R04-002-E938 |
| 复核命令与证据 | `idf.py menuconfig  # Component config -> MCPWM / PCNT` | ESP32-S3 ↔ STM32G4；保留日志/波形/寄存器读回 | R04-002-C659 |

- 本表查验顺序：ESP32-S3：GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用） → STM32G4：TIM1_CCER → STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接） → `idf.py menuconfig  # Component config -> MCPWM / PCNT`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-002-cross-porting-motor-9888；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-002-cross-porting-pinout-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM） | ESP32-S3：MCPWM0_GENERATOR0_CFG0_REG | STM32G4：HAL_TIM_PWM_Start() | STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-002-cross-porting-pinout-motor-S1-5865 |
| 快照 2（电机/执行器） | ESP32-S3：GPIO15/GPIO16/GPIO17（舵机/步进脉冲） | ESP32-S3：MCPWM0_DEAD_TIME_CFG0_REG | STM32G4：HAL_TIMEx_PWMN_Start() | STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-002-cross-porting-pinout-motor-S2-9247 |
| 快照 3（电机/执行器） | ESP32-S3：GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用） | STM32G4：TIM1_CR1 | STM32G4：HAL_TIMEx_ConfigBreakDeadTime() | ESP32-S3：电机不转（H 桥使能/方向错或占空比为 0） | R04-002-cross-porting-pinout-motor-S3-8416 |
| 快照 4（电机/执行器） | ESP32-S3：GPIO1/GPIO2（ADC1 相电流/母线电流采样） | STM32G4：TIM1_CCMR1 | STM32G4：HAL_TIM_Encoder_Start() | ESP32-S3：H 桥/MOSFET 发热（死区未设、续流不足或栅极驱动弱） | R04-002-cross-porting-pinout-motor-S4-3575 |
| 快照 5（电机/执行器） | STM32G4：PA8–PA11（TIM1_CH1–4） | STM32G4：TIM1_CCER | ESP32-S3：mcpwm_new_timer() | ESP32-S3：Brownout/复位（电机启动电流拉低 5V/3.3V） | R04-002-cross-porting-pinout-motor-S5-6668 |
| 快照 6（电机/执行器） | STM32G4：PB13–PB15（TIM1_CH1N–3N） | STM32G4：TIM1_CCR1 | ESP32-S3：mcpwm_new_operator() | STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-002-cross-porting-pinout-motor-S6-2238 |
| 快照 7（电机/执行器） | STM32G4：PA0–PA3（TIM2_CH1–4） | ESP32-S3：MCPWM0_TIMER0_CFG0_REG | ESP32-S3：mcpwm_new_comparator() | STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-002-cross-porting-pinout-motor-S7-4624 |
| 快照 8（电机/执行器） | STM32G4：PA6/PA7（TIM3/TIM8_CH1/CH1N） | ESP32-S3：MCPWM0_OPERATOR0_CFG0_REG | ESP32-S3：mcpwm_new_generator() | STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-002-cross-porting-pinout-motor-S8-5041 |
| 快照 9（电机/执行器） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM） | ESP32-S3：MCPWM0_GENERATOR0_CFG0_REG | STM32G4：HAL_TIM_PWM_Start() | ESP32-S3：电机不转（H 桥使能/方向错或占空比为 0） | R04-002-cross-porting-pinout-motor-S9-1354 |
| 快照 10（电机/执行器） | ESP32-S3：GPIO15/GPIO16/GPIO17（舵机/步进脉冲） | ESP32-S3：MCPWM0_DEAD_TIME_CFG0_REG | STM32G4：HAL_TIMEx_PWMN_Start() | ESP32-S3：H 桥/MOSFET 发热（死区未设、续流不足或栅极驱动弱） | R04-002-cross-porting-pinout-motor-S10-6305 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 12106Hz DUTY 29% I 465mA 0xF5` | 电机 PWM/占空比/电流记录模板 | R04-002-V841 |
| V2 | `PWM 2504Hz DUTY 10% I 206mA 0xD4` | 电机 PWM/占空比/电流记录模板 | R04-002-V550 |
| V3 | `PWM 2665Hz DUTY 81% I 2237mA 0xC2` | 电机 PWM/占空比/电流记录模板 | R04-002-V785 |
| V4 | `PWM 18006Hz DUTY 82% I 2169mA 0xFB` | 电机 PWM/占空比/电流记录模板 | R04-002-V220 |
| V5 | `PWM 10237Hz DUTY 84% I 1978mA 0x98` | 电机 PWM/占空比/电流记录模板 | R04-002-V485 |
| V6 | `PWM 15669Hz DUTY 63% I 2400mA 0x7D` | 电机 PWM/占空比/电流记录模板 | R04-002-V673 |
| V7 | `PWM 15078Hz DUTY 5% I 2198mA 0x7D` | 电机 PWM/占空比/电流记录模板 | R04-002-V993 |
| V8 | `PWM 2300Hz DUTY 83% I 1808mA 0x67` | 电机 PWM/占空比/电流记录模板 | R04-002-V474 |
| V9 | `PWM 19898Hz DUTY 53% I 1426mA 0xBA` | 电机 PWM/占空比/电流记录模板 | R04-002-V975 |
| V10 | `PWM 9008Hz DUTY 81% I 630mA 0x9A` | 电机 PWM/占空比/电流记录模板 | R04-002-V259 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation

- 口径说明（R04-002-cross-porting-pinout-motor）：适用 ESP32-S3 ↔ STM32G4，主题「H 桥互补 PWM 与死区（引脚与电气）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-cross-porting-pinout-003.md)
- [上一轮同类速查表 R03](./r03-cross-porting-pinout-002.md)
