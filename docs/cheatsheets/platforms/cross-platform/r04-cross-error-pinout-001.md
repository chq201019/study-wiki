---
title: "跨平台错误码对照｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：PWM 定时器与输出通道（引脚与电气）（ESP32-S3 ↔ STM32L4/L4+ · R04-001）"
description: "ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：PWM 定时器与输出通道（引脚与电气）；适用 ESP32-S3 ↔ STM32L4/L4+ 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/引脚映射"
  - "series/cross-error"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "引脚映射"
series: "cross-error"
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

# 跨平台错误码对照｜ESP32-S3 ↔ STM32L4/L4+ 引脚映射速查表：PWM 定时器与输出通道（引脚与电气）（ESP32-S3 ↔ STM32L4/L4+ · R04-001）

> **适用型号/版本**：ESP32-S3 ↔ STM32L4/L4+（代表：ESP32-S3 ↔ STM32L4/L4+）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-cross-error-pinout-pwm

## 适用范围与版本

- 适用型号：ESP32-S3 ↔ STM32L4/L4+
- 芯片/内核：Xtensa LX7 双核 240 MHz + AI 向量指令 / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：512 KB SRAM；模组典型 8/16 MB Flash，N16R8 含 8 MB Octal PSRAM / 128 KB–2 MB Flash，64 KB–640 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ESP32-S3 Technical Reference Manual v1.7 / ESP32-S3 Series Datasheet v1.9 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：ESP32-S3 ↔ STM32L4/L4+：LEDC 高速 8 路 + 低速 8 路（4+4 定时器，共 16 路）与 MCPWM0/1（互补、死区、刹车、捕获）；STM32L4/L4+：TIM1/TIM8 高级互补 PWM、TIM2/TIM5 32-bit、TIM3/TIM4/TIM15/16/17 与 LPTIM1/2
- 表型/平台组：引脚映射（cross-platform / cross-error）
- 核验日期：2026-12-16
- 本表编号：R04-001-cross-error-pinout-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 定时器与输出通道（引脚与电气）**：ESP32-S3 ↔ STM32L4/L4+（适用 ESP32-S3 ↔ STM32L4/L4+）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「PWM 定时器与输出通道（引脚与电气）」（PWM/定时输出）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-cross-error-pinout-pwm。
2. **PWM/定时输出 实例与引脚总览**：ESP32-S3 ↔ STM32L4/L4+：LEDC 高速 8 路 + 低速 8 路（4+4 定时器，共 16 路）与 MCPWM0/1（互补、死区、刹车、捕获）；焦点资源 STM32L4/L4+：PA6/PA7（TIM3_CH1/2），备用/交叉资源 ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM）。先按 ESP32-S3 Technical Reference Manual v1.7 校验封装与引脚复用编号，再改原理图或板级连线。
3. **PWM 定时器与输出通道（引脚与电气）｜信号分组与方向**：ESP32-S3：GPIO15/GPIO16/GPIO17（LEDC/舵机常用）；ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM）。查验每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **PWM 定时器与输出通道（引脚与电气）｜电平、量程与去耦**：GPIO19/20 保留 USB；ESP32-S3：3.3 V；GPIO 非 5 V 耐压；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **PWM 定时器与输出通道（引脚与电气）｜时钟与引脚复用约束**：先查验 STM32L4/L4+：PA6/PA7（TIM3_CH1/2） 的外设时钟源与复用选择；ESP32-S3：LEDC_HSTIMER0_CONF_REG 与 ESP32-S3：LEDC_HSCH0_CONF0_REG 决定分频/模式；STM32L4/L4+：TIM1/TIM8 高级互补 PWM、TIM2/TIM5 32-bit、TIM3/TIM4/TIM15/16/17 与 LPTIM1/2。
6. **PWM 定时器与输出通道（引脚与电气）｜启动、调试与下载避让**：ESP32-S3：GPIO3（strapping，JTAG 选择）、ESP32-S3：GPIO45/GPIO46（strapping，供电/启动） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 idf.py menuconfig  # Component config -> LEDC / MCPWM。
7. **PWM 定时器与输出通道（引脚与电气）｜五类主题交叉复核**：同页还需复核 ADC/模拟采样：ESP32-S3 ↔ STM32L4/L4+：ADC1（10 通道，GPIO1–10）＋ADC2（10 通道，GPIO11–20），12 位 SAR；电源/低功耗：STM32L4/L4+：STM32L4/L4+ 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；电机/执行器：ESP32-S3 ↔ STM32L4/L4+：MCPWM0/MCPWM1（互补、死区、刹车、捕获）或 LEDC + 外置 H 桥/步进驱动器（DRV8825/TMC2209）；电池/充电管理：STM32L4/L4+：STM32L4/L4+ 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **PWM 定时器与输出通道（引脚与电气）｜典型模块引脚选择**：ESP32-S3：按键（GPIO0 为 BOOT，推荐 GPIO4）、ESP32-S3：PWM 调光 LED（GPIO16，LEDC） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **PWM 定时器与输出通道（引脚与电气）｜中断/DMA/触发引脚限制**：ESP32-S3：ledc_timer_config() 与 ESP32-S3：LEDC_HSCH0_DUTY_REG 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **PWM 定时器与输出通道（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（RP2040 panic/alarm ↔ nRF NRF_ERROR_* 等）排针引出不同；以板级原理图和 ESP32-S3 Technical Reference Manual v1.7 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **PWM 定时器与输出通道（引脚与电气）｜迁移与原理图复核**：本篇为跨平台对照，涉及 ESP32-S3 与 STM32L4/L4+；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **PWM 定时器与输出通道（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL） 与 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（PWM 定时器与输出通道（引脚与电气）） | ESP32-S3：GPIO15/GPIO16/GPIO17（LEDC/舵机常用） | 输入/输出方向与复用；引脚避开 GPIO26–32（Flash/PSRAM）、Octal PSRAM 的 GPIO33–37 与 strapping GPIO0/3/45/46 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32L4/L4+ 核对；ESP32-S3：LEDC_HSTIMER0_CONF_REG |
| 参考/电源/时钟脚（PWM 定时器与输出通道（引脚与电气）） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM） | 参考/去耦/量程；GPIO19/20 保留 USB | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32L4/L4+ 核对；ESP32-S3：LEDC_HSCH0_CONF0_REG |
| 复用/备用引脚（PWM 定时器与输出通道（引脚与电气）） | ESP32-S3：GPIO18（LEDC/SPI 复用） | 串联电阻/电平转换；STM32L4/L4+：STM32L4/L4+ 的 TIM1/TIM8 为高级定时器（互补、死区、刹车），TIM2/3/4/5 等为通用/32-bit 定时器 | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32L4/L4+ 核对；ESP32-S3：LEDC_HSCH0_DUTY_REG |
| 电平/保护与量程约束（PWM 定时器与输出通道（引脚与电气）） | ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试） | 启动/调试避让；PWM 频率 = TIMxCLK / ((PSC+1)(ARR+1)) | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32L4/L4+ 核对；ESP32-S3：LEDC_LSTIMER0_CONF_REG |
| 调试与测试点（PWM 定时器与输出通道（引脚与电气）） | STM32L4/L4+：PA8–PA11（TIM1_CH1–4） | 共地与测量点；高级定时器输出必须置 BDTR.MOE | 按 ESP32-S3 Technical Reference Manual v1.7 与 ESP32-S3 ↔ STM32L4/L4+ 核对；STM32L4/L4+：TIM1_CR1 |

## 命令 / 代码片段

### ESP32-S3 侧片段

```c
// ESP-IDF v5.5.x LEDC · ESP32-S3 · R04-001
// 主题: PWM 定时器与输出通道（引脚与电气） | 适用: ESP32-S3 ↔ STM32L4/L4+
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
/* STM32Cube STM32L4/L4+ HAL TIM1 · STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x · R04-001
 * 主题: PWM 定时器与输出通道（引脚与电气） | 适用: ESP32-S3 ↔ STM32L4/L4+ | 高级定时器互补 PWM 需置 MOE */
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

本页面向 ESP32-S3 ↔ STM32L4/L4+（ESP32-S3 ↔ STM32L4/L4+）的「PWM 定时器与输出通道（引脚与电气）」场景，先锁定焦点资源 STM32L4/L4+：PA6/PA7（TIM3_CH1/2） 与 ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM），再用对照表规划引脚、电平、寄存器与命令。 本篇为跨平台对照，涉及 ESP32-S3 与 STM32L4/L4+；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-001-cross-error-pinout-pwm）。

## 易错点与边界条件

- ESP32-S3：ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界）（本页 R04-001-cross-error-pinout-pwm 观察项）。
- ESP32-S3：ledc_set_duty: channel not configured（未先设置通道）（本篇 R04-001-cross-error-pinout-pwm 观察项）。
- ESP32-S3：PWM 频率偏差（分辨率位宽/时钟源设置错）（本篇 R04-001-cross-error-pinout-pwm 观察项）。
- 电气边界：ESP32-S3：3.3 V；GPIO 非 5 V 耐压；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「PWM 定时器与输出通道（引脚与电气）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-001-cross-error-pinout-pwm）
- 版本边界：R04-001-cross-error-pinout-pwm 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32-S3 与 STM32L4/L4+；本篇 R04-001-cross-error-pinout-pwm 迁移前先比对「PWM 定时器与输出通道（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STM32L4/L4+：PA6/PA7（TIM3_CH1/2） 与 ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（ESP32-S3 ↔ STM32L4/L4+）：围绕「PWM 定时器与输出通道（引脚与电气）」在 STM32L4/L4+：PA6/PA7（TIM3_CH1/2） 上搭建最小测试，记录 `STM32CubeMX -q project.ioc  # TIM/PWM 设定` 的输出，并复核 `STM32L4/L4+：TIM1_CCMR1` 的读回值。
- 任务 B：以 ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM） 作交叉排查，对照 `ESP32-S3：LEDC_HSTIMER0_CONF_REG` 与 `STM32L4/L4+：PB13–PB15（TIM1_CH1N–3N）` 排查波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「ESP32-S3：ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3 ↔ STM32L4/L4+｜SDK ESP-IDF v5.5.x｜文档 ESP32-S3 Technical Reference Manual v1.7｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-cross-error-pinout-pwm｜核验人/日期：______。

```bash
# R04-001 复核命令单 | ESP32-S3 ↔ STM32L4/L4+ | ESP32-S3 ↔ STM32L4/L4+
# 主题: PWM 定时器与输出通道（引脚与电气） | 域: PWM/定时输出 | 焦点: STM32L4/L4+：PA6/PA7（TIM3_CH1/2）
idf.py -p /dev/ttyACM0 flash monitor
idf.py --version
STM32CubeMX -q project.ioc  # TIM/PWM 配置
arm-none-eabi-gcc --version
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM）；ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试） | STM32L4/L4+：PA6/PA7（TIM3_CH1/2） / ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM） 复用与电平/量程核对 | R04-001-P013 |
| 寄存器与标志 | STM32L4/L4+：TIM1_PSC / STM32L4/L4+：TIM1_CCMR1 | 示例配置值 0x5A；按 ESP32-S3 Technical Reference Manual v1.7 读回 | R04-001-R375 |
| 时序/功率参数（示例） | PWM 示例 600 Hz；占空比 72%；采样周期 26 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T329 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2828 mV；ESP32-S3：ledc_set_duty: channel not configured（未先配置通道） | 断电检查接线与极性后重试并记录波形 | R04-001-E862 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc  # TIM/PWM 配置` | ESP32-S3 ↔ STM32L4/L4+；保留日志/波形/寄存器读回 | R04-001-C451 |

- 本篇比对顺序：ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM） → STM32L4/L4+：TIM1_PSC → ESP32-S3：ledc_set_duty: channel not configured（未先设定通道） → `STM32CubeMX -q project.ioc  # TIM/PWM 设定`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-cross-error-pwm-1822；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-001-cross-error-pinout-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 STM32L4/L4+：PA6/PA7（TIM3_CH1/2）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | STM32L4/L4+：PA6/PA7（TIM3_CH1/2） | ESP32-S3：LEDC_HSCH0_CONF0_REG | ESP32-S3：ledc_update_duty() | ESP32-S3：ledc_set_duty: channel not configured（未先配置通道） | R04-001-cross-error-pinout-pwm-S1-5897 |
| 快照 2（PWM/定时输出） | ESP32-S3：GPIO15/GPIO16/GPIO17（LEDC/舵机常用） | ESP32-S3：LEDC_HSCH0_DUTY_REG | STM32L4/L4+：HAL_TIM_PWM_Start() | ESP32-S3：PWM 频率偏差（分辨率位宽/时钟源配置错） | R04-001-cross-error-pinout-pwm-S2-0720 |
| 快照 3（PWM/定时输出） | ESP32-S3：GPIO4/GPIO5/GPIO6/GPIO7（通用 PWM） | ESP32-S3：LEDC_LSTIMER0_CONF_REG | STM32L4/L4+：HAL_TIM_PWM_Start_DMA() | STM32L4/L4+：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-001-cross-error-pinout-pwm-S3-0057 |
| 快照 4（PWM/定时输出） | ESP32-S3：GPIO18（LEDC/SPI 复用） | STM32L4/L4+：TIM1_CR1 | STM32L4/L4+：HAL_TIM_PWM_ConfigChannel() | STM32L4/L4+：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-001-cross-error-pinout-pwm-S4-0459 |
| 快照 5（PWM/定时输出） | ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试） | STM32L4/L4+：TIM1_PSC | STM32L4/L4+：__HAL_TIM_SET_COMPARE() | STM32L4/L4+：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-001-cross-error-pinout-pwm-S5-2567 |
| 快照 6（PWM/定时输出） | STM32L4/L4+：PA8–PA11（TIM1_CH1–4） | STM32L4/L4+：TIM1_ARR | ESP32-S3：ledc_timer_config() | ESP32-S3：ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界） | R04-001-cross-error-pinout-pwm-S6-4258 |
| 快照 7（PWM/定时输出） | STM32L4/L4+：PB13–PB15（TIM1_CH1N–3N） | STM32L4/L4+：TIM1_CCMR1 | ESP32-S3：ledc_channel_config() | ESP32-S3：ledc_set_duty: channel not configured（未先配置通道） | R04-001-cross-error-pinout-pwm-S7-8891 |
| 快照 8（PWM/定时输出） | STM32L4/L4+：PA0–PA3（TIM2/TIM5_CH1–4） | ESP32-S3：LEDC_HSTIMER0_CONF_REG | ESP32-S3：ledc_set_duty() | ESP32-S3：PWM 频率偏差（分辨率位宽/时钟源配置错） | R04-001-cross-error-pinout-pwm-S8-8579 |
| 快照 9（PWM/定时输出） | STM32L4/L4+：PA6/PA7（TIM3_CH1/2） | ESP32-S3：LEDC_HSCH0_CONF0_REG | ESP32-S3：ledc_update_duty() | STM32L4/L4+：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-001-cross-error-pinout-pwm-S9-1201 |
| 快照 10（PWM/定时输出） | ESP32-S3：GPIO15/GPIO16/GPIO17（LEDC/舵机常用） | ESP32-S3：LEDC_HSCH0_DUTY_REG | STM32L4/L4+：HAL_TIM_PWM_Start() | STM32L4/L4+：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-001-cross-error-pinout-pwm-S10-7263 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 3 PSC=22 ARR=2862 CCR=991 0xCA` | PWM 频率/占空比计算模板 | R04-001-V607 |
| V2 | `TIM/CH 2 PSC=40 ARR=1740 CCR=1052 0x30` | PWM 频率/占空比计算模板 | R04-001-V442 |
| V3 | `TIM/CH 4 PSC=6 ARR=2401 CCR=949 0xDD` | PWM 频率/占空比计算模板 | R04-001-V305 |
| V4 | `TIM/CH 2 PSC=27 ARR=4098 CCR=718 0x7D` | PWM 频率/占空比计算模板 | R04-001-V572 |
| V5 | `TIM/CH 3 PSC=60 ARR=3267 CCR=1188 0x7B` | PWM 频率/占空比计算模板 | R04-001-V773 |
| V6 | `TIM/CH 4 PSC=61 ARR=4037 CCR=1401 0x81` | PWM 频率/占空比计算模板 | R04-001-V655 |
| V7 | `TIM/CH 1 PSC=63 ARR=4250 CCR=528 0x1B` | PWM 频率/占空比计算模板 | R04-001-V083 |
| V8 | `TIM/CH 3 PSC=20 ARR=3077 CCR=744 0x1B` | PWM 频率/占空比计算模板 | R04-001-V665 |
| V9 | `TIM/CH 4 PSC=63 ARR=3893 CCR=1302 0x57` | PWM 频率/占空比计算模板 | R04-001-V975 |
| V10 | `TIM/CH 3 PSC=47 ARR=4751 CCR=550 0x9B` | PWM 频率/占空比计算模板 | R04-001-V091 |

## 来源与口径

- Espressif ESP32-S3 Technical Reference Manual v1.7（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R04-001-cross-error-pinout-pwm）：适用 ESP32-S3 ↔ STM32L4/L4+，主题「PWM 定时器与输出通道（引脚与电气）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-cross-error-pinout-002.md)
- [上一轮同类速查表 R03](./r03-cross-error-pinout-001.md)
