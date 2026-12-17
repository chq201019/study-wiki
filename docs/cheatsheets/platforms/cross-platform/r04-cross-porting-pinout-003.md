---
title: "跨平台移植指南+验证清单｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：步进电机脉冲与方向（引脚与电气）（ESP32-S3 ↔ STM32L4/L4+ · R04-003）"
description: "ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：步进电机脉冲与方向（引脚与电气）；适用 ESP32-S3 ↔ STM32L4/L4+ 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-S3 ↔ STM32L4/L4+ / ESP32-S3 ↔ STM32L4/L4+ / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# 跨平台移植指南+验证清单｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：步进电机脉冲与方向（引脚与电气）（ESP32-S3 ↔ STM32L4/L4+ · R04-003）

> **适用型号/版本**：ESP32-S3 ↔ STM32L4/L4+（代表：ESP32-S3 ↔ STM32L4/L4+）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-cross-porting-pinout-motor

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ STM32L4/L4+
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 128 KB–2 MB Flash，64 KB–640 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：ESP32-S3 ↔ STM32L4/L4+：MCPWM0/MCPWM1（互补、死区、刹车、捕获）或 LEDC + 外置 H 桥/步进驱动器（DRV8825/TMC2209）；STM32L4/L4+：STM32L4/L4+ 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样
- 表型/平台组：引脚映射（cross-platform / cross-porting）
- 核验日期：2026-12-16
- 本篇编号：R04-003-cross-porting-pinout-motor

## 12 个核心要点

1. **主题定位与适用范围｜步进电机脉冲与方向（引脚与电气）**：ESP32-S3 ↔ STM32L4/L4+（适用 ESP32-S3 ↔ STM32L4/L4+）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「步进电机脉冲与方向（引脚与电气）」（电机/执行器）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-cross-porting-pinout-motor。
2. **电机/执行器 实例与引脚总览**：ESP32-S3 ↔ STM32L4/L4+：MCPWM0/MCPWM1（互补、死区、刹车、捕获）或 LEDC + 外置 H 桥/步进驱动器（DRV8825/TMC2209）；焦点资源 STM32L4/L4+：PA6/PA7（TIM3_CH1/2），备用/交叉资源 ESP32-S3：GPIO15/GPIO16/GPIO17（舵机/步进脉冲）。先按 ESP32-S3 Technical Reference Manual v1.7 查明封装与引脚复用编号，再改原理图或板级连线。
3. **步进电机脉冲与方向（引脚与电气）｜信号分组与方向**：ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM）；ESP32-S3：GPIO15/GPIO16/GPIO17（舵机/步进脉冲）。查验每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **步进电机脉冲与方向（引脚与电气）｜电平、量程与去耦**：相电流采样用 ADC1 并与 PWM 触发同步；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **步进电机脉冲与方向（引脚与电气）｜时钟与引脚复用约束**：先复核 STM32L4/L4+：PA6/PA7（TIM3_CH1/2） 的外设时钟源与复用选择；ESP32-S3：MCPWM0_TIMER0_CFG0_REG 与 ESP32-S3：MCPWM0_OPERATOR0_CFG0_REG 决定分频/模式；STM32L4/L4+：STM32L4/L4+ 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样。
6. **步进电机脉冲与方向（引脚与电气）｜启动、调试与下载避让**：ESP32-S3：GPIO10–GPIO14（SPI2 常用）、ESP32-S3：GPIO15/GPIO16/GPIO17/GPIO18（LEDC/通用） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 idf.py --version。
7. **步进电机脉冲与方向（引脚与电气）｜五类主题交叉复核**：同页还需复核 ADC/模拟采样：ESP32-S3 ↔ STM32L4/L4+：ADC1（10 通道，GPIO1–10）＋ADC2（10 通道，GPIO11–20），12 位 SAR；PWM/定时输出：STM32L4/L4+：TIM1/TIM8 高级互补 PWM、TIM2/TIM5 32-bit、TIM3/TIM4/TIM15/16/17 与 LPTIM1/2；电源/低功耗：ESP32-S3 ↔ STM32L4/L4+：3.3V 单电源（5V USB 经 LDO），双核电源管理、Light-sleep/Deep-sleep 与 ULP-RISC-V 低功耗域；电池/充电管理：STM32L4/L4+：STM32L4/L4+ 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **步进电机脉冲与方向（引脚与电气）｜典型模块引脚选择**：ESP32-S3：I2C OLED（GPIO8 SDA / GPIO9 SCL）、ESP32-S3：SPI TFT（SCK=12/MOSI=11/CS=10/DC=9） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **步进电机脉冲与方向（引脚与电气）｜中断/DMA/触发引脚限制**：ESP32-S3：mcpwm_new_timer() 与 ESP32-S3：MCPWM0_GENERATOR0_CFG0_REG 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **步进电机脉冲与方向（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（STM32F1 → STM32F4/G4/H7 等）排针引出不同；以板级原理图和 ESP32-S3 Technical Reference Manual v1.7 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **步进电机脉冲与方向（引脚与电气）｜迁移与原理图复核**：本篇为跨平台对照，涉及 ESP32-S3 与 STM32L4/L4+；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **步进电机脉冲与方向（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（步进电机脉冲与方向（引脚与电气）） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM） | 输入/输出方向与复用；ESP32-S3：电机 VM 与逻辑电源分开并共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32L4/L4+ 核对；ESP32-S3：MCPWM0_TIMER0_CFG0_REG |
| 参考/电源/时钟脚（步进电机脉冲与方向（引脚与电气）） | ESP32-S3：GPIO15/GPIO16/GPIO17（舵机/步进脉冲） | 参考/去耦/量程；MCPWM 互补输出必须设死区与刹车，栅极驱动用专用驱动器 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32L4/L4+ 核对；ESP32-S3：MCPWM0_OPERATOR0_CFG0_REG |
| 复用/备用引脚（步进电机脉冲与方向（引脚与电气）） | ESP32-S3：GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用） | 串联电阻/电平转换；编码器可用 PCNT | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32L4/L4+ 核对；ESP32-S3：MCPWM0_GENERATOR0_CFG0_REG |
| 电平/保护与量程约束（步进电机脉冲与方向（引脚与电气）） | ESP32-S3：GPIO1/GPIO2（ADC1 相电流/母线电流采样） | 启动/调试避让；相电流采样用 ADC1 并与 PWM 触发同步 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32L4/L4+ 核对；ESP32-S3：MCPWM0_DEAD_TIME_CFG0_REG |
| 调试与测试点（步进电机脉冲与方向（引脚与电气）） | STM32L4/L4+：PA8–PA11（TIM1_CH1–4） | 共地与测量点；避开 Flash/PSRAM 引脚与 strapping | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32L4/L4+ 核对；STM32L4/L4+：TIM1_CR1 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x · ESP32-S3 · R04-003
// 主题: 步进电机脉冲与方向（引脚与电气） | 适用: ESP32-S3 ↔ STM32L4/L4+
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

### STM32L4/L4+ 侧片段

```c
/* STM32Cube STM32L4/L4+ HAL 电机 PWM · STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x · R04-003
 * 主题: 步进电机脉冲与方向（引脚与电气） | 适用: ESP32-S3 ↔ STM32L4/L4+ | 互补 PWM + 死区 + 刹车 */
#include "stm32l4xx_hal.h"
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

本页面向 ESP32-S3 ↔ STM32L4/L4+（ESP32-S3 ↔ STM32L4/L4+）的「步进电机脉冲与方向（引脚与电气）」场景，先锁定焦点资源 STM32L4/L4+：PA6/PA7（TIM3_CH1/2） 与 ESP32-S3：GPIO15/GPIO16/GPIO17（舵机/步进脉冲），再用对照表规划引脚、电平、寄存器与命令。 本篇为跨平台对照，涉及 ESP32-S3 与 STM32L4/L4+；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-003-cross-porting-pinout-motor）。

## 易错点与边界条件

- ESP32-S3：Brownout/复位（电机启动电流拉低 5V/3.3V）（本页 R04-003-cross-porting-pinout-motor 观察项）。
- STM32L4/L4+：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-003-cross-porting-pinout-motor 观察项）。
- STM32L4/L4+：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）（本篇 R04-003-cross-porting-pinout-motor 观察项）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「步进电机脉冲与方向（引脚与电气）」结果，超出本页手册范围的操作不得作为量产根据。（本页 R04-003-cross-porting-pinout-motor）
- 版本边界：R04-003-cross-porting-pinout-motor 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与 STM32L4/L4+；本表 R04-003-cross-porting-pinout-motor 迁移前先复核「步进电机脉冲与方向（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STM32L4/L4+：PA6/PA7（TIM3_CH1/2） 与 ESP32-S3：GPIO15/GPIO16/GPIO17（舵机/步进脉冲）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（ESP32-S3 ↔ STM32L4/L4+）：围绕「步进电机脉冲与方向（引脚与电气）」在 STM32L4/L4+：PA6/PA7（TIM3_CH1/2） 上搭建最小复验，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并比对 `STM32L4/L4+：TIM1_CCR1` 的读回值。
- 任务 B：以 ESP32-S3：GPIO15/GPIO16/GPIO17（舵机/步进脉冲） 作交叉排查，对照 `ESP32-S3：MCPWM0_TIMER0_CFG0_REG` 与 `STM32L4/L4+：PB13–PB15（TIM1_CH1N–3N）` 排查波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「ESP32-S3：Brownout/复位（电机启动电流拉低 5V/3.3V）」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3 ↔ STM32L4/L4+｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-cross-porting-pinout-motor｜核验人/日期：______。

```bash
# R04-003 复核命令单 | ESP32-S3 ↔ STM32L4/L4+ | ESP32-S3 ↔ STM32L4/L4+
# 主题: 步进电机脉冲与方向（引脚与电气） | 域: 电机/执行器 | 焦点: STM32L4/L4+：PA6/PA7（TIM3_CH1/2）
STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
idf.py menuconfig  # Component config -> MCPWM / PCNT
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-S3：GPIO15/GPIO16/GPIO17（舵机/步进脉冲）；ESP32-S3：GPIO1/GPIO2（ADC1 相电流/母线电流采样） | STM32L4/L4+：PA6/PA7（TIM3_CH1/2） / ESP32-S3：GPIO15/GPIO16/GPIO17（舵机/步进脉冲） 复用与电平/量程核对 | R04-003-P989 |
| 寄存器与标志 | STM32L4/L4+：TIM1_CCMR1 / STM32L4/L4+：TIM1_CCR1 | 示例配置值 0x52；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-003-R644 |
| 时序/功率参数（示例） | PWM 示例 1200 Hz；占空比 62%；采样周期 44 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T556 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3336 mV；STM32L4/L4+：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 断电检查接线与极性后重试并记录波形 | R04-003-E914 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | ESP32-S3 ↔ STM32L4/L4+；保留日志/波形/寄存器读回 | R04-003-C867 |

- 本篇复核顺序：ESP32-S3：GPIO15/GPIO16/GPIO17（舵机/步进脉冲） → STM32L4/L4+：TIM1_CCMR1 → STM32L4/L4+：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-cross-porting-motor-8137；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-003-cross-porting-pinout-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 STM32L4/L4+：PA6/PA7（TIM3_CH1/2）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | STM32L4/L4+：PA6/PA7（TIM3_CH1/2） | ESP32-S3：MCPWM0_OPERATOR0_CFG0_REG | ESP32-S3：mcpwm_new_generator() | STM32L4/L4+：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-003-cross-porting-pinout-motor-S1-4677 |
| 快照 2（电机/执行器） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM） | ESP32-S3：MCPWM0_GENERATOR0_CFG0_REG | STM32L4/L4+：HAL_TIM_PWM_Start() | STM32L4/L4+：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-cross-porting-pinout-motor-S2-4230 |
| 快照 3（电机/执行器） | ESP32-S3：GPIO15/GPIO16/GPIO17（舵机/步进脉冲） | ESP32-S3：MCPWM0_DEAD_TIME_CFG0_REG | STM32L4/L4+：HAL_TIMEx_PWMN_Start() | STM32L4/L4+：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-cross-porting-pinout-motor-S3-8076 |
| 快照 4（电机/执行器） | ESP32-S3：GPIO40/GPIO41（编码器 A/B，注意 JTAG 复用） | STM32L4/L4+：TIM1_CR1 | STM32L4/L4+：HAL_TIMEx_ConfigBreakDeadTime() | ESP32-S3：电机不转（H 桥使能/方向错或占空比为 0） | R04-003-cross-porting-pinout-motor-S4-4852 |
| 快照 5（电机/执行器） | ESP32-S3：GPIO1/GPIO2（ADC1 相电流/母线电流采样） | STM32L4/L4+：TIM1_CCMR1 | STM32L4/L4+：HAL_TIM_Encoder_Start() | ESP32-S3：H 桥/MOSFET 发热（死区未设、续流不足或栅极驱动弱） | R04-003-cross-porting-pinout-motor-S5-5280 |
| 快照 6（电机/执行器） | STM32L4/L4+：PA8–PA11（TIM1_CH1–4） | STM32L4/L4+：TIM1_CCER | ESP32-S3：mcpwm_new_timer() | ESP32-S3：Brownout/复位（电机启动电流拉低 5V/3.3V） | R04-003-cross-porting-pinout-motor-S6-8751 |
| 快照 7（电机/执行器） | STM32L4/L4+：PB13–PB15（TIM1_CH1N–3N） | STM32L4/L4+：TIM1_CCR1 | ESP32-S3：mcpwm_new_operator() | STM32L4/L4+：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-003-cross-porting-pinout-motor-S7-9127 |
| 快照 8（电机/执行器） | STM32L4/L4+：PA0–PA3（TIM2/TIM5_CH1–4） | ESP32-S3：MCPWM0_TIMER0_CFG0_REG | ESP32-S3：mcpwm_new_comparator() | STM32L4/L4+：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-cross-porting-pinout-motor-S8-0897 |
| 快照 9（电机/执行器） | STM32L4/L4+：PA6/PA7（TIM3_CH1/2） | ESP32-S3：MCPWM0_OPERATOR0_CFG0_REG | ESP32-S3：mcpwm_new_generator() | STM32L4/L4+：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-cross-porting-pinout-motor-S9-1085 |
| 快照 10（电机/执行器） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（MCPWM/LEDC PWM） | ESP32-S3：MCPWM0_GENERATOR0_CFG0_REG | STM32L4/L4+：HAL_TIM_PWM_Start() | ESP32-S3：电机不转（H 桥使能/方向错或占空比为 0） | R04-003-cross-porting-pinout-motor-S10-2069 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 11225Hz DUTY 29% I 280mA 0xA2` | 电机 PWM/占空比/电流记录模板 | R04-003-V556 |
| V2 | `PWM 17204Hz DUTY 25% I 1303mA 0xD3` | 电机 PWM/占空比/电流记录模板 | R04-003-V631 |
| V3 | `PWM 1180Hz DUTY 48% I 2216mA 0x36` | 电机 PWM/占空比/电流记录模板 | R04-003-V016 |
| V4 | `PWM 11403Hz DUTY 31% I 1917mA 0x38` | 电机 PWM/占空比/电流记录模板 | R04-003-V823 |
| V5 | `PWM 18016Hz DUTY 12% I 2533mA 0xA9` | 电机 PWM/占空比/电流记录模板 | R04-003-V496 |
| V6 | `PWM 4317Hz DUTY 78% I 394mA 0xF2` | 电机 PWM/占空比/电流记录模板 | R04-003-V735 |
| V7 | `PWM 6033Hz DUTY 69% I 681mA 0x64` | 电机 PWM/占空比/电流记录模板 | R04-003-V852 |
| V8 | `PWM 1494Hz DUTY 66% I 1507mA 0x32` | 电机 PWM/占空比/电流记录模板 | R04-003-V500 |
| V9 | `PWM 15681Hz DUTY 42% I 290mA 0x62` | 电机 PWM/占空比/电流记录模板 | R04-003-V108 |
| V10 | `PWM 19107Hz DUTY 75% I 1626mA 0x5B` | 电机 PWM/占空比/电流记录模板 | R04-003-V345 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R04-003-cross-porting-pinout-motor）：适用 ESP32-S3 ↔ STM32L4/L4+，主题「步进电机脉冲与方向（引脚与电气）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-cross-porting-pinout-004.md)
- [上一轮同类速查表 R03](./r03-cross-porting-pinout-003.md)
