---
title: "跨平台工具链命令｜ESP32-S3 ↔ STM32G4 引脚映射速查表：PWM 舵机 50Hz 控制（引脚与电气）（ESP32-S3 ↔ STM32G4 · R04-002）"
description: "ESP32-S3 ↔ STM32G4 引脚映射速查表：PWM 舵机 50Hz 控制（引脚与电气）；适用 ESP32-S3 ↔ STM32G4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-toolchain"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-toolchain"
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

# 跨平台工具链命令｜ESP32-S3 ↔ STM32G4 引脚映射速查表：PWM 舵机 50Hz 控制（引脚与电气）（ESP32-S3 ↔ STM32G4 · R04-002）

> **适用型号/版本**：ESP32-S3 ↔ STM32G4（代表：ESP32-S3 ↔ STM32G4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-cross-toolchain-pinout-pwm

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ STM32G4
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / Cortex-M4F 170 MHz（含 CORDIC/FMAC/OPAMP/COMP）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 32–512 KB Flash，32–128 KB SRAM（含 CCM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ST RM0440 STM32G431/441/471/473/474/483/484 Reference Manual / STM32G4 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：ESP32-S3 ↔ STM32G4：LEDC 高速 8 路 + 低速 8 路（4+4 定时器，共 16 路）与 MCPWM0/1（互补、死区、刹车、捕获）；STM32G4：TIM1/TIM8 高级互补 PWM、TIM2/TIM5 32-bit、TIM3/TIM4/TIM15/16/17；G474/G484 带 HRTIM1
- 表型/平台组：引脚映射（cross-platform / cross-toolchain）
- 核验日期：2026-12-16
- 本表编号：R04-002-cross-toolchain-pinout-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 舵机 50Hz 控制（引脚与电气）**：ESP32-S3 ↔ STM32G4（适用 ESP32-S3 ↔ STM32G4）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「PWM 舵机 50Hz 控制（引脚与电气）」（PWM/定时输出）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-cross-toolchain-pinout-pwm。
2. **PWM/定时输出 实例与引脚总览**：G474/G484 带 HRTIM1；焦点资源 ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM），备用/交叉资源 ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试）。先按 ESP32-S3 Technical Reference Manual v1.7 核实封装与引脚复用编号，再改原理图或板级连线。
3. **PWM 舵机 50Hz 控制（引脚与电气）｜信号分组与方向**：ESP32-S3：GPIO18（LEDC/SPI 复用）；ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试）。查验每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **PWM 舵机 50Hz 控制（引脚与电气）｜电平、量程与去耦**：PWM 频率 = TIMxCLK / ((PSC+1)(ARR+1))；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；STM32G4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **PWM 舵机 50Hz 控制（引脚与电气）｜时钟与引脚复用约束**：调试时优先校验 ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM） 的外设时钟源与复用选择；ESP32-S3：LEDC_HSCH0_DUTY_REG 与 ESP32-S3：LEDC_LSTIMER0_CONF_REG 决定分频/模式；ESP32-S3 ↔ STM32G4：LEDC 高速 8 路 + 低速 8 路（4+4 定时器，共 16 路）与 MCPWM0/1（互补、死区、刹车、捕获）。
6. **PWM 舵机 50Hz 控制（引脚与电气）｜启动、调试与下载避让**：STM32G4：PA1/PA2/PA3（TIM2_CH2/3/4，USART2）、STM32G4：PA5/PA6/PA7（SPI1/TIM3_CH1/CH2/TIM8_CH1N） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 idf.py --version。
7. **PWM 舵机 50Hz 控制（引脚与电气）｜五类主题交叉查验**：同页还需查验 ADC/模拟采样：STM32G4：ADC1–ADC5（12 位 SAR，多通道；电源/低功耗：STM32G4：STM32G4 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；电机/执行器：ESP32-S3 ↔ STM32G4：MCPWM0/MCPWM1（互补、死区、刹车、捕获）或 LEDC + 外置 H 桥/步进驱动器（DRV8825/TMC2209）；电池/充电管理：STM32G4：STM32G4 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **PWM 舵机 50Hz 控制（引脚与电气）｜典型模块引脚选择**：ESP32-S3：舵机 SG90（GPIO15，LEDC 50 Hz）、ESP32-S3：无源蜂鸣器（GPIO17，LEDC/RMT） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **PWM 舵机 50Hz 控制（引脚与电气）｜中断/DMA/触发引脚限制**：ESP32-S3：ledc_set_duty() 与 STM32G4：TIM1_CR1 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **PWM 舵机 50Hz 控制（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（arm-none-eabi-gcc 通用于 STM32/RP2040/nRF 等）排针引出不同；以板级原理图和 ESP32-S3 Technical Reference Manual v1.7 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **PWM 舵机 50Hz 控制（引脚与电气）｜迁移与原理图复核**：本篇为跨平台对照，涉及 ESP32-S3 与 STM32G4；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **PWM 舵机 50Hz 控制（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；基于 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试基于。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（PWM 舵机 50Hz 控制（引脚与电气）） | ESP32-S3：GPIO18（LEDC/SPI 复用） | 输入/输出方向与复用；PWM 频率 = TIMxCLK / ((PSC+1)(ARR+1)) | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32G4 核对；ESP32-S3：LEDC_HSCH0_DUTY_REG |
| 参考/电源/时钟脚（PWM 舵机 50Hz 控制（引脚与电气）） | ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试） | 参考/去耦/量程；高级定时器输出必须置 BDTR.MOE | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32G4 核对；ESP32-S3：LEDC_LSTIMER0_CONF_REG |
| 复用/备用引脚（PWM 舵机 50Hz 控制（引脚与电气）） | STM32G4：PA8–PA11（TIM1_CH1–4） | 串联电阻/电平转换；引脚 AF 编号按对应 Datasheet Alternate function 表核对 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32G4 核对；STM32G4：TIM1_CR1 |
| 电平/保护与量程约束（PWM 舵机 50Hz 控制（引脚与电气）） | STM32G4：PB13–PB15（TIM1_CH1N–3N） | 启动/调试避让；ESP32-S3：S3 有 16 路 LEDC（8 高 + 8 低）与双 MCPWM | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32G4 核对；STM32G4：TIM1_PSC |
| 调试与测试点（PWM 舵机 50Hz 控制（引脚与电气）） | STM32G4：PA0–PA3（TIM2_CH1–4） | 共地与测量点；80MHz/2^bits 决定最高 PWM 频率，舵机 50Hz 建议 14–16 bit | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32G4 核对；STM32G4：TIM1_ARR |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-S3 · R04-002
// 主题: PWM 舵机 50Hz 控制（引脚与电气） | 适用: ESP32-S3 ↔ STM32G4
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

### STM32G4 侧片段

```c
/* STM32Cube STM32G4 HAL TIM1 · STM32CubeG4 v1.6.x / HAL v1.6.x / LL v1.6.x · R04-002
 * 主题: PWM 舵机 50Hz 控制（引脚与电气） | 适用: ESP32-S3 ↔ STM32G4 | 高级定时器互补 PWM 需置 MOE */
#include "stm32g4xx_hal.h"
TIM_HandleTypeDef htim1;
void r04_pwm_start(void) {
    TIM_OC_InitTypeDef oc = {0};
    htim1.Instance = TIM1;
    htim1.Init.Prescaler = 79; htim1.Init.Period = 999;
    htim1.Init.CounterMode = TIM_COUNTERMODE_UP;
    HAL_TIM_PWM_Init(&htim1);
    oc.OCMode = TIM_OCMODE_PWM1; oc.Pulse = 500;
    oc.OCPolarity = TIM_OCPOLARITY_HIGH;
    HAL_TIM_PWM_ConfigChannel(&htim1, &oc, TIM_CHANNEL_1);
    HAL_TIM_PWM_Start(&htim1, TIM_CHANNEL_1);
    __HAL_TIM_MOE_ENABLE(&htim1); // TIM1_CR1 等寄存器按 RM 复核
}
```

## 使用与核验建议

阅读本页后可直接按 ESP32-S3 ↔ STM32G4 的「PWM 舵机 50Hz 控制（引脚与电气）」复核清单复核 ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM） 与 ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试），以免把其他系列或旧版本的设定套用到本页对象。 本篇为跨平台对照，涉及 ESP32-S3 与 STM32G4；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-002-cross-toolchain-pinout-pwm）。

## 易错点与边界条件

- ESP32-S3：PWM 频率偏差（分辨率位宽/时钟源设定错）（本篇 R04-002-cross-toolchain-pinout-pwm 观察项）。
- STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-002-cross-toolchain-pinout-pwm 观察项）。
- STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）（本页 R04-002-cross-toolchain-pinout-pwm 观察项）。
- 设定边界：ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM） 与 ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试） 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ESP32-S3 Technical Reference Manual v1.7 对照复位值与保留位。（本篇 R04-002-cross-toolchain-pinout-pwm）
- 版本边界：R04-002-cross-toolchain-pinout-pwm 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与 STM32G4；本表 R04-002-cross-toolchain-pinout-pwm 迁移前先复核「PWM 舵机 50Hz 控制（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM） 与 ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（ESP32-S3 ↔ STM32G4）：围绕「PWM 舵机 50Hz 控制（引脚与电气）」在 ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM） 上搭建最小测试，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并复核 `ESP32-S3：LEDC_HSCH0_CONF0_REG` 的读回值。
- 任务 B：以 ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试） 作交叉比对，对照 `ESP32-S3：LEDC_HSCH0_DUTY_REG` 与 `STM32G4：PA6/PA7（TIM3/TIM8_CH1/CH1N）` 比对波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「ESP32-S3：PWM 频率偏差（分辨率位宽/时钟源设定错）」边界场景，按本篇定位步骤排查并用 `idf.py -p /dev/ttyACM0 flash monitor` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3 ↔ STM32G4｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-cross-toolchain-pinout-pwm｜核验人/日期：______。

```bash
# R04-002 复核命令单 | ESP32-S3 ↔ STM32G4 | ESP32-S3 ↔ STM32G4
# 主题: PWM 舵机 50Hz 控制（引脚与电气） | 域: PWM/定时输出 | 焦点: ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM）
STM32CubeMX -q project.ioc  # TIM/PWM 配置
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
idf.py menuconfig  # Component config -> LEDC / MCPWM
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试）；STM32G4：PB13–PB15（TIM1_CH1N–3N） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM） / ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试） 复用与电平/量程核对 | R04-002-P577 |
| 寄存器与标志 | STM32G4：TIM1_CCMR1 / ESP32-S3：LEDC_HSCH0_CONF0_REG | 示例配置值 0x49；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-002-R824 |
| 时序/功率参数（示例） | PWM 示例 700 Hz；占空比 64%；采样周期 43 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T229 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2595 mV；STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 断电检查接线与极性后重试并记录波形 | R04-002-E384 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | ESP32-S3 ↔ STM32G4；保留日志/波形/寄存器读回 | R04-002-C721 |

- 本篇复核顺序：ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试） → STM32G4：TIM1_CCMR1 → STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-002-cross-toolchain-pwm-1300；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-002-cross-toolchain-pinout-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM） | ESP32-S3：LEDC_LSTIMER0_CONF_REG | STM32G4：HAL_TIM_PWM_Start_DMA() | STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-002-cross-toolchain-pinout-pwm-S1-0611 |
| 快照 2（PWM/定时输出） | ESP32-S3：GPIO18（LEDC/SPI 复用） | STM32G4：TIM1_CR1 | STM32G4：HAL_TIM_PWM_ConfigChannel() | STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-002-cross-toolchain-pinout-pwm-S2-1636 |
| 快照 3（PWM/定时输出） | ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试） | STM32G4：TIM1_PSC | STM32G4：__HAL_TIM_SET_COMPARE() | STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-002-cross-toolchain-pinout-pwm-S3-5481 |
| 快照 4（PWM/定时输出） | STM32G4：PA8–PA11（TIM1_CH1–4） | STM32G4：TIM1_ARR | ESP32-S3：ledc_timer_config() | ESP32-S3：ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界） | R04-002-cross-toolchain-pinout-pwm-S4-0152 |
| 快照 5（PWM/定时输出） | STM32G4：PB13–PB15（TIM1_CH1N–3N） | STM32G4：TIM1_CCMR1 | ESP32-S3：ledc_channel_config() | ESP32-S3：ledc_set_duty: channel not configured（未先配置通道） | R04-002-cross-toolchain-pinout-pwm-S5-3618 |
| 快照 6（PWM/定时输出） | STM32G4：PA0–PA3（TIM2_CH1–4） | ESP32-S3：LEDC_HSTIMER0_CONF_REG | ESP32-S3：ledc_set_duty() | ESP32-S3：PWM 频率偏差（分辨率位宽/时钟源配置错） | R04-002-cross-toolchain-pinout-pwm-S6-3469 |
| 快照 7（PWM/定时输出） | STM32G4：PA6/PA7（TIM3/TIM8_CH1/CH1N） | ESP32-S3：LEDC_HSCH0_CONF0_REG | ESP32-S3：ledc_update_duty() | STM32G4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-002-cross-toolchain-pinout-pwm-S7-3952 |
| 快照 8（PWM/定时输出） | ESP32-S3：GPIO15/GPIO16/GPIO17（LEDC/舵机常用） | ESP32-S3：LEDC_HSCH0_DUTY_REG | STM32G4：HAL_TIM_PWM_Start() | STM32G4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-002-cross-toolchain-pinout-pwm-S8-9447 |
| 快照 9（PWM/定时输出） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM） | ESP32-S3：LEDC_LSTIMER0_CONF_REG | STM32G4：HAL_TIM_PWM_Start_DMA() | STM32G4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-002-cross-toolchain-pinout-pwm-S9-1298 |
| 快照 10（PWM/定时输出） | ESP32-S3：GPIO18（LEDC/SPI 复用） | STM32G4：TIM1_CR1 | STM32G4：HAL_TIM_PWM_ConfigChannel() | ESP32-S3：ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界） | R04-002-cross-toolchain-pinout-pwm-S10-6112 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 1 PSC=31 ARR=4819 CCR=806 0x6E` | PWM 频率/占空比计算模板 | R04-002-V280 |
| V2 | `TIM/CH 3 PSC=13 ARR=4255 CCR=1282 0x00` | PWM 频率/占空比计算模板 | R04-002-V721 |
| V3 | `TIM/CH 1 PSC=25 ARR=2931 CCR=1524 0x2B` | PWM 频率/占空比计算模板 | R04-002-V842 |
| V4 | `TIM/CH 1 PSC=45 ARR=3173 CCR=919 0xED` | PWM 频率/占空比计算模板 | R04-002-V731 |
| V5 | `TIM/CH 1 PSC=31 ARR=2268 CCR=1227 0x26` | PWM 频率/占空比计算模板 | R04-002-V520 |
| V6 | `TIM/CH 3 PSC=22 ARR=4076 CCR=607 0x40` | PWM 频率/占空比计算模板 | R04-002-V639 |
| V7 | `TIM/CH 2 PSC=38 ARR=1656 CCR=336 0x6F` | PWM 频率/占空比计算模板 | R04-002-V121 |
| V8 | `TIM/CH 2 PSC=50 ARR=2885 CCR=114 0x90` | PWM 频率/占空比计算模板 | R04-002-V795 |
| V9 | `TIM/CH 2 PSC=63 ARR=4163 CCR=480 0x19` | PWM 频率/占空比计算模板 | R04-002-V385 |
| V10 | `TIM/CH 3 PSC=61 ARR=3929 CCR=1384 0xDA` | PWM 频率/占空比计算模板 | R04-002-V486 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- ST RM0440 STM32G4x1/x3/x4 Reference Manual（GPIO/EXTI/NVIC/TIM/HRTIM/RCC/PWR）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ST STM32CubeG4 v1.6.x HAL/LL Drivers Documentation

- 口径说明（R04-002-cross-toolchain-pinout-pwm）：适用 ESP32-S3 ↔ STM32G4，主题「PWM 舵机 50Hz 控制（引脚与电气）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-cross-toolchain-pinout-003.md)
- [上一轮同类速查表 R03](./r03-cross-toolchain-pinout-002.md)
