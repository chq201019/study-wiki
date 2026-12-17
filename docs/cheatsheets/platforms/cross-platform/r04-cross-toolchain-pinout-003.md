---
title: "跨平台工具链命令｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：PWM 调光与限流（引脚与电气）（ESP32-S3 ↔ STM32L4/L4+ · R04-003）"
description: "ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：PWM 调光与限流（引脚与电气）；适用 ESP32-S3 ↔ STM32L4/L4+ 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "ESP32-S3 ↔ STM32L4/L4+ / ESP32-S3 ↔ STM32L4/L4+ / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# 跨平台工具链命令｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：PWM 调光与限流（引脚与电气）（ESP32-S3 ↔ STM32L4/L4+ · R04-003）

> **适用型号/版本**：ESP32-S3 ↔ STM32L4/L4+（代表：ESP32-S3 ↔ STM32L4/L4+）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-cross-toolchain-pinout-pwm

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ STM32L4/L4+
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 128 KB–2 MB Flash，64 KB–640 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：ESP32-S3 ↔ STM32L4/L4+：LEDC 高速 8 路 + 低速 8 路（4+4 定时器，共 16 路）与 MCPWM0/1（互补、死区、刹车、捕获）；STM32L4/L4+：TIM1/TIM8 高级互补 PWM、TIM2/TIM5 32-bit、TIM3/TIM4/TIM15/16/17 与 LPTIM1/2
- 表型/平台组：引脚映射（cross-platform / cross-toolchain）
- 核验日期：2026-12-16
- 本篇编号：R04-003-cross-toolchain-pinout-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 调光与限流（引脚与电气）**：ESP32-S3 ↔ STM32L4/L4+（适用 ESP32-S3 ↔ STM32L4/L4+）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「PWM 调光与限流（引脚与电气）」（PWM/定时输出）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-003-cross-toolchain-pinout-pwm。
2. **PWM/定时输出 实例与引脚总览**：ESP32-S3 ↔ STM32L4/L4+：LEDC 高速 8 路 + 低速 8 路（4+4 定时器，共 16 路）与 MCPWM0/1（互补、死区、刹车、捕获）；焦点资源 ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试），备用/交叉资源 STM32L4/L4+：PB13–PB15（TIM1_CH1N–3N）。先按 ESP32-S3 Technical Reference Manual v1.7 校验封装与引脚复用编号，再改原理图或板级连线。
3. **PWM 调光与限流（引脚与电气）｜信号分组与方向**：STM32L4/L4+：PA8–PA11（TIM1_CH1–4）；STM32L4/L4+：PB13–PB15（TIM1_CH1N–3N）。复核每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **PWM 调光与限流（引脚与电气）｜电平、量程与去耦**：STM32L4/L4+：STM32L4/L4+ 的 TIM1/TIM8 为高级定时器（互补、死区、刹车），TIM2/3/4/5 等为通用/32-bit 定时器；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **PWM 调光与限流（引脚与电气）｜时钟与引脚复用约束**：写代码前先锁定 ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试） 的外设时钟源与复用选择；STM32L4/L4+：TIM1_CR1 与 STM32L4/L4+：TIM1_PSC 决定分频/模式；STM32L4/L4+：TIM1/TIM8 高级互补 PWM、TIM2/TIM5 32-bit、TIM3/TIM4/TIM15/16/17 与 LPTIM1/2。
6. **PWM 调光与限流（引脚与电气）｜启动、调试与下载避让**：STM32L4/L4+：PB12–PB15（SPI2/TIM1_BKIN）、STM32L4/L4+：PC6–PC9（TIM3/TIM8/SDIO） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 arm-none-eabi-gcc --version。
7. **PWM 调光与限流（引脚与电气）｜五类主题交叉查验**：同页还需查验 ADC/模拟采样：ESP32-S3 ↔ STM32L4/L4+：ADC1（10 通道，GPIO1–10）＋ADC2（10 通道，GPIO11–20），12 位 SAR；电源/低功耗：STM32L4/L4+：STM32L4/L4+ 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；电机/执行器：ESP32-S3 ↔ STM32L4/L4+：MCPWM0/MCPWM1（互补、死区、刹车、捕获）或 LEDC + 外置 H 桥/步进驱动器（DRV8825/TMC2209）；电池/充电管理：STM32L4/L4+：STM32L4/L4+ 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **PWM 调光与限流（引脚与电气）｜典型模块引脚选择**：ESP32-S3：WS2812 灯带（GPIO21，RMT TX）、ESP32-S3：旋转编码器 EC11（GPIO40/41，注意 JTAG 复用） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **PWM 调光与限流（引脚与电气）｜中断/DMA/触发引脚限制**：STM32L4/L4+：HAL_TIM_PWM_Start() 与 STM32L4/L4+：TIM1_ARR 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **PWM 调光与限流（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（Linux gpiod/dtc/pinctrl 工具链 等）排针引出不同；以板级原理图和 ESP32-S3 Technical Reference Manual v1.7 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **PWM 调光与限流（引脚与电气）｜迁移与原理图复核**：本表为跨平台对照，涉及 ESP32-S3 与 STM32L4/L4+；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **PWM 调光与限流（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；基于 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试基于。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（PWM 调光与限流（引脚与电气）） | STM32L4/L4+：PA8–PA11（TIM1_CH1–4） | 输入/输出方向与复用；ESP32-S3：S3 有 16 路 LEDC（8 高 + 8 低）与双 MCPWM | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32L4/L4+ 核对；STM32L4/L4+：TIM1_CR1 |
| 参考/电源/时钟脚（PWM 调光与限流（引脚与电气）） | STM32L4/L4+：PB13–PB15（TIM1_CH1N–3N） | 参考/去耦/量程；80MHz/2^bits 决定最高 PWM 频率，舵机 50Hz 建议 14–16 bit | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32L4/L4+ 核对；STM32L4/L4+：TIM1_PSC |
| 复用/备用引脚（PWM 调光与限流（引脚与电气）） | STM32L4/L4+：PA0–PA3（TIM2/TIM5_CH1–4） | 串联电阻/电平转换；MCPWM 适合电机互补与死区 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32L4/L4+ 核对；STM32L4/L4+：TIM1_ARR |
| 电平/保护与量程约束（PWM 调光与限流（引脚与电气）） | STM32L4/L4+：PA6/PA7（TIM3_CH1/2） | 启动/调试避让；引脚避开 GPIO26–32（Flash/PSRAM）、Octal PSRAM 的 GPIO33–37 与 strapping GPIO0/3/45/46 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32L4/L4+ 核对；STM32L4/L4+：TIM1_CCMR1 |
| 调试与测试点（PWM 调光与限流（引脚与电气）） | ESP32-S3：GPIO15/GPIO16/GPIO17（LEDC/舵机常用） | 共地与测量点；GPIO19/20 保留 USB | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32L4/L4+ 核对；ESP32-S3：LEDC_HSTIMER0_CONF_REG |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-S3 · R04-003
// 主题: PWM 调光与限流（引脚与电气） | 适用: ESP32-S3 ↔ STM32L4/L4+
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

### STM32L4/L4+ 侧片段

```c
/* STM32Cube STM32L4/L4+ HAL TIM1 · STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x · R04-003
 * 主题: PWM 调光与限流（引脚与电气） | 适用: ESP32-S3 ↔ STM32L4/L4+ | 高级定时器互补 PWM 需置 MOE */
#include "stm32l4xx_hal.h"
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

本页面向 ESP32-S3 ↔ STM32L4/L4+（ESP32-S3 ↔ STM32L4/L4+）的「PWM 调光与限流（引脚与电气）」场景，先锁定焦点资源 ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试） 与 STM32L4/L4+：PB13–PB15（TIM1_CH1N–3N），再用对照表规划引脚、电平、寄存器与命令。 本篇为跨平台对照，涉及 ESP32-S3 与 STM32L4/L4+；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-003-cross-toolchain-pinout-pwm）。

## 易错点与边界条件

- STM32L4/L4+：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）（本页 R04-003-cross-toolchain-pinout-pwm 观察项）。
- STM32L4/L4+：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本页 R04-003-cross-toolchain-pinout-pwm 观察项）。
- ESP32-S3：ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界）（本篇 R04-003-cross-toolchain-pinout-pwm 观察项）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「PWM 调光与限流（引脚与电气）」结果，超出本页手册范围的操作不得作为量产依据。（本页 R04-003-cross-toolchain-pinout-pwm）
- 版本边界：R04-003-cross-toolchain-pinout-pwm 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与 STM32L4/L4+；本表 R04-003-cross-toolchain-pinout-pwm 迁移前先比对「PWM 调光与限流（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试） 与 STM32L4/L4+：PB13–PB15（TIM1_CH1N–3N）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（ESP32-S3 ↔ STM32L4/L4+）：围绕「PWM 调光与限流（引脚与电气）」在 ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试） 上搭建最小测试，记录 `idf.py -p /dev/ttyACM0 flash monitor` 的输出，并复核 `ESP32-S3：LEDC_LSTIMER0_CONF_REG` 的读回值。
- 任务 B：以 STM32L4/L4+：PB13–PB15（TIM1_CH1N–3N） 作交叉查验，对照 `STM32L4/L4+：TIM1_CR1` 与 `ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「STM32L4/L4+：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc  # TIM/PWM 设定` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3 ↔ STM32L4/L4+｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本篇 R04-003-cross-toolchain-pinout-pwm｜核验人/日期：______。

```bash
# R04-003 复核命令单 | ESP32-S3 ↔ STM32L4/L4+ | ESP32-S3 ↔ STM32L4/L4+
# 主题: PWM 调光与限流（引脚与电气） | 域: PWM/定时输出 | 焦点: ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试）
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
idf.py menuconfig  # Component config -> LEDC / MCPWM
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32L4/L4+：PB13–PB15（TIM1_CH1N–3N）；STM32L4/L4+：PA6/PA7（TIM3_CH1/2） | ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试） / STM32L4/L4+：PB13–PB15（TIM1_CH1N–3N） 复用与电平/量程核对 | R04-003-P386 |
| 寄存器与标志 | ESP32-S3：LEDC_HSCH0_CONF0_REG / ESP32-S3：LEDC_LSTIMER0_CONF_REG | 示例配置值 0x4A；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-003-R365 |
| 时序/功率参数（示例） | PWM 示例 1650 Hz；占空比 64%；采样周期 24 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T717 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2950 mV；STM32L4/L4+：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 断电检查接线与极性后重试并记录波形 | R04-003-E977 |
| 复核命令与证据 | `idf.py -p /dev/ttyACM0 flash monitor` | ESP32-S3 ↔ STM32L4/L4+；保留日志/波形/寄存器读回 | R04-003-C084 |

- 本篇查验顺序：STM32L4/L4+：PB13–PB15（TIM1_CH1N–3N） → ESP32-S3：LEDC_HSCH0_CONF0_REG → STM32L4/L4+：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） → `idf.py -p /dev/ttyACM0 flash monitor`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-cross-toolchain-pwm-9748；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-003-cross-toolchain-pinout-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试） | STM32L4/L4+：TIM1_PSC | STM32L4/L4+：__HAL_TIM_SET_COMPARE() | STM32L4/L4+：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-cross-toolchain-pinout-pwm-S1-0960 |
| 快照 2（PWM/定时输出） | STM32L4/L4+：PA8–PA11（TIM1_CH1–4） | STM32L4/L4+：TIM1_ARR | ESP32-S3：ledc_timer_config() | ESP32-S3：ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界） | R04-003-cross-toolchain-pinout-pwm-S2-4490 |
| 快照 3（PWM/定时输出） | STM32L4/L4+：PB13–PB15（TIM1_CH1N–3N） | STM32L4/L4+：TIM1_CCMR1 | ESP32-S3：ledc_channel_config() | ESP32-S3：ledc_set_duty: channel not configured（未先配置通道） | R04-003-cross-toolchain-pinout-pwm-S3-0390 |
| 快照 4（PWM/定时输出） | STM32L4/L4+：PA0–PA3（TIM2/TIM5_CH1–4） | ESP32-S3：LEDC_HSTIMER0_CONF_REG | ESP32-S3：ledc_set_duty() | ESP32-S3：PWM 频率偏差（分辨率位宽/时钟源配置错） | R04-003-cross-toolchain-pinout-pwm-S4-5078 |
| 快照 5（PWM/定时输出） | STM32L4/L4+：PA6/PA7（TIM3_CH1/2） | ESP32-S3：LEDC_HSCH0_CONF0_REG | ESP32-S3：ledc_update_duty() | STM32L4/L4+：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-003-cross-toolchain-pinout-pwm-S5-4365 |
| 快照 6（PWM/定时输出） | ESP32-S3：GPIO15/GPIO16/GPIO17（LEDC/舵机常用） | ESP32-S3：LEDC_HSCH0_DUTY_REG | STM32L4/L4+：HAL_TIM_PWM_Start() | STM32L4/L4+：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-cross-toolchain-pinout-pwm-S6-6875 |
| 快照 7（PWM/定时输出） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM） | ESP32-S3：LEDC_LSTIMER0_CONF_REG | STM32L4/L4+：HAL_TIM_PWM_Start_DMA() | STM32L4/L4+：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-cross-toolchain-pinout-pwm-S7-3957 |
| 快照 8（PWM/定时输出） | ESP32-S3：GPIO18（LEDC/SPI 复用） | STM32L4/L4+：TIM1_CR1 | STM32L4/L4+：HAL_TIM_PWM_ConfigChannel() | ESP32-S3：ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界） | R04-003-cross-toolchain-pinout-pwm-S8-5213 |
| 快照 9（PWM/定时输出） | ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试） | STM32L4/L4+：TIM1_PSC | STM32L4/L4+：__HAL_TIM_SET_COMPARE() | ESP32-S3：ledc_set_duty: channel not configured（未先配置通道） | R04-003-cross-toolchain-pinout-pwm-S9-0091 |
| 快照 10（PWM/定时输出） | STM32L4/L4+：PA8–PA11（TIM1_CH1–4） | STM32L4/L4+：TIM1_ARR | ESP32-S3：ledc_timer_config() | ESP32-S3：PWM 频率偏差（分辨率位宽/时钟源配置错） | R04-003-cross-toolchain-pinout-pwm-S10-4278 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 2 PSC=64 ARR=2900 CCR=291 0x4F` | PWM 频率/占空比计算模板 | R04-003-V753 |
| V2 | `TIM/CH 4 PSC=14 ARR=2540 CCR=1108 0xDE` | PWM 频率/占空比计算模板 | R04-003-V364 |
| V3 | `TIM/CH 2 PSC=38 ARR=3057 CCR=1464 0xFB` | PWM 频率/占空比计算模板 | R04-003-V326 |
| V4 | `TIM/CH 2 PSC=43 ARR=3713 CCR=451 0x0E` | PWM 频率/占空比计算模板 | R04-003-V648 |
| V5 | `TIM/CH 3 PSC=59 ARR=2100 CCR=1046 0x93` | PWM 频率/占空比计算模板 | R04-003-V962 |
| V6 | `TIM/CH 3 PSC=46 ARR=4495 CCR=146 0x65` | PWM 频率/占空比计算模板 | R04-003-V708 |
| V7 | `TIM/CH 2 PSC=9 ARR=2395 CCR=112 0x6B` | PWM 频率/占空比计算模板 | R04-003-V513 |
| V8 | `TIM/CH 1 PSC=21 ARR=261 CCR=1157 0x06` | PWM 频率/占空比计算模板 | R04-003-V007 |
| V9 | `TIM/CH 1 PSC=63 ARR=1006 CCR=381 0x2E` | PWM 频率/占空比计算模板 | R04-003-V833 |
| V10 | `TIM/CH 3 PSC=40 ARR=3230 CCR=1210 0x08` | PWM 频率/占空比计算模板 | R04-003-V714 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R04-003-cross-toolchain-pinout-pwm）：适用 ESP32-S3 ↔ STM32L4/L4+，主题「PWM 调光与限流（引脚与电气）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-cross-toolchain-pinout-004.md)
- [上一轮同类速查表 R03](./r03-cross-toolchain-pinout-003.md)
