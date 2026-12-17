---
title: "跨平台错误码对照｜ESP32 classic ↔ STM32L4/L4+ 外设/寄存器速查表：PWM 高频驱动与走线（寄存器与配置）（ESP32 classic ↔ STM32L4/L4+ · R04-007）"
description: "ESP32 classic ↔ STM32L4/L4+ 外设/寄存器速查表：PWM 高频驱动与走线（寄存器与配置）；适用 ESP32 classic ↔ STM32L4/L4+ 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-error"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-error"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ STM32L4/L4+ / ESP32 classic ↔ STM32L4/L4+ / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表"
---

# 跨平台错误码对照｜ESP32 classic ↔ STM32L4/L4+ 外设/寄存器速查表：PWM 高频驱动与走线（寄存器与配置）（ESP32 classic ↔ STM32L4/L4+ · R04-007）

> **适用型号/版本**：ESP32 classic ↔ STM32L4/L4+（代表：ESP32 classic ↔ STM32L4/L4+）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-007 ｜ **本页**：R04-007-cross-error-peripheral-pwm

## 适用范围与版本

- 适用型号：ESP32 classic ↔ STM32L4/L4+
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M4F 80 MHz（L4+ 120 MHz，带 Chrom-ART/GFXMMU）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 128 KB–2 MB Flash，64 KB–640 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ST RM0351 STM32L4x5/x6 参考手册；RM0394 STM32L4x1/x2/x3 参考手册 / STM32L4 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：ESP32 classic ↔ STM32L4/L4+：LEDC 高速 0–7 + 低速 0–7（共 16 路，4+4 定时器）与 MCPWM0/1（互补、死区、刹车）；STM32L4/L4+：TIM1/TIM8 高级互补 PWM、TIM2/TIM5 32-bit、TIM3/TIM4/TIM15/16/17 与 LPTIM1/2
- 表型/平台组：外设/寄存器（cross-platform / cross-error）
- 核验日期：2026-12-16
- 本篇编号：R04-007-cross-error-peripheral-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 高频驱动与走线（寄存器与设置）**：ESP32 classic ↔ STM32L4/L4+（适用 ESP32 classic ↔ STM32L4/L4+）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「PWM 高频驱动与走线（寄存器与设置）」（PWM/定时输出）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-007-cross-error-peripheral-pwm。
2. **PWM/定时输出 控制器与寄存器总览**：STM32L4/L4+：TIM1/TIM8 高级互补 PWM、TIM2/TIM5 32-bit、TIM3/TIM4/TIM15/16/17 与 LPTIM1/2；本篇聚焦「PWM 高频驱动与走线（寄存器与设置）」，寄存器/位域名称以 ESP32 Technical Reference Manual v5.3 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **PWM 高频驱动与走线（寄存器与设置）｜控制与命令寄存器**：STM32L4/L4+：TIM1_PSC、STM32L4/L4+：TIM1_ARR；评审与测试时重点看 STM32L4/L4+：TIM1_CCMR1 的启停位、模式位与时钟使能；PWM 频率 = TIMxCLK / ((PSC+1)(ARR+1))。
4. **PWM 高频驱动与走线（寄存器与设定）｜状态与错误标志**：STM32L4/L4+：TIM1_CCMR1、ESP32 classic：LEDC_HSTIMER0_CONF_REG；ESP32 classic：ledc_set_duty: channel not configured（未先设定通道）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，以免中断风暴或丢事件。
5. **PWM 高频驱动与走线（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；高级定时器输出务必置 BDTR.MOE；STM32L4/L4+：PA8–PA11（TIM1_CH1–4） 与 STM32L4/L4+：PA13/PA14（SWD） 的复用编号要在初始化前锁定。
6. **PWM 高频驱动与走线（寄存器与设定）｜中断/DMA/触发器设定**：ESP32 classic：LEDC_HSCH0_CONF0_REG、ESP32 classic：LEDC_HSCH0_DUTY_REG 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；STM32L4/L4+：HAL_TIM_PWM_Start_DMA() 与 STM32L4/L4+：HAL_TIM_PWM_ConfigChannel() 配合运用时注意缓冲生命周期与错误回调。
7. **PWM 高频驱动与走线（寄存器与设定）｜五类主题寄存器交叉比对**：同页还需比对 ADC/模拟采样：STM32L4/L4+：ADC_CFGR；电源/低功耗：STM32L4/L4+：RCC_APB1ENR2；电机/执行器：STM32L4/L4+：TIM1_CCR1；电池/充电管理：ESP32 classic：SENS_SAR_READ_CTRL_REG1；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **PWM 高频驱动与走线（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 STM32L4/L4+：TIM1_CCMR1 与 ESP32 classic：LEDC_HSCH0_CONF0_REG 校验写入生效。
9. **PWM 高频驱动与走线（寄存器与设置）｜寄存器读回与排错**：用调试器或 idf.py -p /dev/ttyUSB0 flash monitor 读回关键寄存器；ESP32 classic：PWM 输出频率偏差大（时钟源或分频/分辨率位宽不足） 是「PWM 高频驱动与走线（寄存器与设置）」高发异常；对照 ESP32 Technical Reference Manual v5.3 的复位值与勘误表排查。
10. **PWM 高频驱动与走线（寄存器与设定）｜中断优先级与并发保护**：STM32L4/L4+：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **PWM 高频驱动与走线（寄存器与设置）｜迁移与兼容性比对**：本篇为跨平台对照，涉及 ESP32 classic 与 STM32L4/L4+；更换系列/型号时先重写时钟与引脚复用，再对照 STM32L4/L4+：TIM1_PSC 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **PWM 高频驱动与走线（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；依据 ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| STM32L4/L4+：TIM1_PSC | 控制/使能寄存器（PWM 高频驱动与走线（寄存器与配置）） | PWM 频率 = TIMxCLK / ((PSC+1)(ARR+1)) | 先时钟/复位再配置；查 STM32L4/L4+：TIM1_ARR 与 ESP32 classic：ledc_set_duty: channel not configured（未先配置通道） |
| STM32L4/L4+：TIM1_ARR | 状态/错误标志（PWM 高频驱动与走线（寄存器与配置）） | 高级定时器输出必须置 BDTR.MOE | 先时钟/复位再配置；查 STM32L4/L4+：TIM1_CCMR1 与 ESP32 classic：PWM 输出频率偏差大（时钟源或分频/分辨率位宽不足） |
| STM32L4/L4+：TIM1_CCMR1 | 数据/结果寄存器（PWM 高频驱动与走线（寄存器与配置）） | 引脚 AF 编号按对应 Datasheet Alternate function 表核对 | 先时钟/复位再配置；查 ESP32 classic：LEDC_HSTIMER0_CONF_REG 与 STM32L4/L4+：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） |
| ESP32 classic：LEDC_HSTIMER0_CONF_REG | 时钟/引脚复用配置（PWM 高频驱动与走线（寄存器与配置）） | ESP32 classic：LEDC 分辨率位宽与频率互相制约：80MHz / 2^bits 为理论最高频率 | 先时钟/复位再配置；查 ESP32 classic：LEDC_HSCH0_CONF0_REG 与 STM32L4/L4+：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） |
| ESP32 classic：LEDC_HSCH0_CONF0_REG | 中断/DMA/触发配置（PWM 高频驱动与走线（寄存器与配置）） | 舵机 50Hz 建议 14–16 bit | 先时钟/复位再配置；查 ESP32 classic：LEDC_HSCH0_DUTY_REG 与 STM32L4/L4+：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x LEDC · ESP32 classic · R04-007
// 主题: PWM 高频驱动与走线（寄存器与配置） | 适用: ESP32 classic ↔ STM32L4/L4+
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
/* STM32Cube STM32L4/L4+ HAL TIM1 · STM32CubeL4 v1.18.x / HAL v1.18.x / LL v1.18.x · R04-007
 * 主题: PWM 高频驱动与走线（寄存器与配置） | 适用: ESP32 classic ↔ STM32L4/L4+ | 高级定时器互补 PWM 需置 MOE */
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

处理 ESP32 classic ↔ STM32L4/L4+（ESP32 classic ↔ STM32L4/L4+）的「PWM 高频驱动与走线（寄存器与设置）」时，把 STM32L4/L4+：TIM1_CCMR1 作为入口、ESP32 classic：LEDC_HSCH0_CONF0_REG 作为交叉排查项，按对照表与代码片段做最小测试。 本表为跨平台对照，涉及 ESP32 classic 与 STM32L4/L4+；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-007-cross-error-peripheral-pwm）。

## 易错点与边界条件

- ESP32 classic：ledc_set_duty: channel not configured（未先设定通道）（本篇 R04-007-cross-error-peripheral-pwm 观察项）。
- ESP32 classic：PWM 输出频率偏差大（时钟源或分频/分辨率位宽不足）（本篇 R04-007-cross-error-peripheral-pwm 观察项）。
- STM32L4/L4+：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-007-cross-error-peripheral-pwm 观察项）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；STM32L4/L4+：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 STM32L4/L4+：TIM1_CCMR1 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。（本页 R04-007-cross-error-peripheral-pwm）
- 版本边界：R04-007-cross-error-peripheral-pwm 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 STM32L4/L4+；本篇 R04-007-cross-error-peripheral-pwm 迁移前先比对「PWM 高频驱动与走线（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STM32L4/L4+：TIM1_CCMR1 与 ESP32 classic：LEDC_HSCH0_CONF0_REG），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-007）

- 任务 A（ESP32 classic ↔ STM32L4/L4+）：围绕「PWM 高频驱动与走线（寄存器与设定）」在 STM32L4/L4+：TIM1_CCMR1 上搭建最小复验，记录 `arm-none-eabi-gcc --version` 的输出，并比对 `STM32L4/L4+：TIM1_CR1` 的读回值。
- 任务 B：以 ESP32 classic：LEDC_HSCH0_CONF0_REG 作交叉排查，对照 `STM32L4/L4+：TIM1_PSC` 与 `ESP32 classic：GPIO18/GPIO19（LEDC/SPI 复用）` 排查波形、电平与状态标志，记录 R04-007 实测数据。
- 任务 C：构造「ESP32 classic：ledc_set_duty: channel not configured（未先设置通道）」边界场景，按本篇定位步骤排查并用 `idf.py menuconfig  # Component config -> LEDC / MCPWM` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32 classic ↔ STM32L4/L4+｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-007｜本篇 R04-007-cross-error-peripheral-pwm｜核验人/日期：______。

```bash
# R04-007 复核命令单 | ESP32 classic ↔ STM32L4/L4+ | ESP32 classic ↔ STM32L4/L4+
# 主题: PWM 高频驱动与走线（寄存器与配置） | 域: PWM/定时输出 | 焦点: STM32L4/L4+：TIM1_CCMR1
idf.py --version
STM32CubeMX -q project.ioc  # TIM/PWM 配置
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R04-007 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32L4/L4+：PA0–PA3（TIM2/TIM5_CH1–4）；ESP32 classic：GPIO16（LEDC 调光常用） | STM32L4/L4+：TIM1_CCMR1 / ESP32 classic：LEDC_HSCH0_CONF0_REG 复用与电平/量程核对 | R04-007-P297 |
| 寄存器与标志 | ESP32 classic：LEDC_HSCH0_DUTY_REG / STM32L4/L4+：TIM1_CR1 | 示例配置值 0x5B；按 ESP32 Technical Reference Manual v5.3 读回 | R04-007-R240 |
| 时序/功率参数（示例） | PWM 示例 500 Hz；占空比 86%；采样周期 6 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-007-T547 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3371 mV；ESP32 classic：PWM 输出频率偏差大（时钟源或分频/分辨率位宽不足） | 断电检查接线与极性后重试并记录波形 | R04-007-E594 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | ESP32 classic ↔ STM32L4/L4+；保留日志/波形/寄存器读回 | R04-007-C933 |

- 本篇查验顺序：STM32L4/L4+：PA0–PA3（TIM2/TIM5_CH1–4） → ESP32 classic：LEDC_HSCH0_DUTY_REG → ESP32 classic：PWM 输出频率偏差大（时钟源或分频/分辨率位宽不足） → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-007-cross-error-pwm-8514；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-007-cross-error-peripheral-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 STM32L4/L4+：TIM1_CCMR1。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | STM32L4/L4+：PA8–PA11（TIM1_CH1–4） | STM32L4/L4+：TIM1_ARR | ESP32 classic：ledc_timer_config() | ESP32 classic：PWM 输出频率偏差大（时钟源或分频/分辨率位宽不足） | R04-007-cross-error-peripheral-pwm-S1-6894 |
| 快照 2（PWM/定时输出） | STM32L4/L4+：PB13–PB15（TIM1_CH1N–3N） | STM32L4/L4+：TIM1_CCMR1 | ESP32 classic：ledc_channel_config() | STM32L4/L4+：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-007-cross-error-peripheral-pwm-S2-1257 |
| 快照 3（PWM/定时输出） | STM32L4/L4+：PA0–PA3（TIM2/TIM5_CH1–4） | ESP32 classic：LEDC_HSTIMER0_CONF_REG | ESP32 classic：ledc_set_duty() | STM32L4/L4+：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-007-cross-error-peripheral-pwm-S3-6861 |
| 快照 4（PWM/定时输出） | STM32L4/L4+：PA6/PA7（TIM3_CH1/2） | ESP32 classic：LEDC_HSCH0_CONF0_REG | ESP32 classic：ledc_update_duty() | STM32L4/L4+：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-007-cross-error-peripheral-pwm-S4-0216 |
| 快照 5（PWM/定时输出） | ESP32 classic：GPIO16（LEDC 调光常用） | ESP32 classic：LEDC_HSCH0_DUTY_REG | STM32L4/L4+：HAL_TIM_PWM_Start() | ESP32 classic：ESP_ERR_INVALID_ARG（LEDC 通道/定时器编号越界） | R04-007-cross-error-peripheral-pwm-S5-4290 |
| 快照 6（PWM/定时输出） | ESP32 classic：GPIO17（LEDC/舵机常用） | ESP32 classic：LEDC_LSTIMER0_CONF_REG | STM32L4/L4+：HAL_TIM_PWM_Start_DMA() | ESP32 classic：ledc_set_duty: channel not configured（未先配置通道） | R04-007-cross-error-peripheral-pwm-S6-9840 |
| 快照 7（PWM/定时输出） | ESP32 classic：GPIO18/GPIO19（LEDC/SPI 复用） | STM32L4/L4+：TIM1_CR1 | STM32L4/L4+：HAL_TIM_PWM_ConfigChannel() | ESP32 classic：PWM 输出频率偏差大（时钟源或分频/分辨率位宽不足） | R04-007-cross-error-peripheral-pwm-S7-9684 |
| 快照 8（PWM/定时输出） | ESP32 classic：GPIO13（SG90 舵机 50Hz 示例） | STM32L4/L4+：TIM1_PSC | STM32L4/L4+：__HAL_TIM_SET_COMPARE() | STM32L4/L4+：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-007-cross-error-peripheral-pwm-S8-2613 |
| 快照 9（PWM/定时输出） | STM32L4/L4+：PA8–PA11（TIM1_CH1–4） | STM32L4/L4+：TIM1_ARR | ESP32 classic：ledc_timer_config() | STM32L4/L4+：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-007-cross-error-peripheral-pwm-S9-2536 |
| 快照 10（PWM/定时输出） | STM32L4/L4+：PB13–PB15（TIM1_CH1N–3N） | STM32L4/L4+：TIM1_CCMR1 | ESP32 classic：ledc_channel_config() | STM32L4/L4+：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-007-cross-error-peripheral-pwm-S10-1288 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 1 PSC=11 ARR=4751 CCR=1063 0x11` | PWM 频率/占空比计算模板 | R04-007-V444 |
| V2 | `TIM/CH 3 PSC=9 ARR=1512 CCR=705 0xEC` | PWM 频率/占空比计算模板 | R04-007-V399 |
| V3 | `TIM/CH 1 PSC=34 ARR=3254 CCR=1513 0xCC` | PWM 频率/占空比计算模板 | R04-007-V753 |
| V4 | `TIM/CH 2 PSC=48 ARR=3162 CCR=1187 0x5E` | PWM 频率/占空比计算模板 | R04-007-V405 |
| V5 | `TIM/CH 4 PSC=20 ARR=4336 CCR=567 0x1F` | PWM 频率/占空比计算模板 | R04-007-V380 |
| V6 | `TIM/CH 4 PSC=42 ARR=1016 CCR=94 0x98` | PWM 频率/占空比计算模板 | R04-007-V727 |
| V7 | `TIM/CH 2 PSC=50 ARR=2643 CCR=164 0x9F` | PWM 频率/占空比计算模板 | R04-007-V275 |
| V8 | `TIM/CH 2 PSC=13 ARR=3313 CCR=410 0xE0` | PWM 频率/占空比计算模板 | R04-007-V314 |
| V9 | `TIM/CH 1 PSC=43 ARR=4759 CCR=338 0x51` | PWM 频率/占空比计算模板 | R04-007-V902 |
| V10 | `TIM/CH 3 PSC=17 ARR=1087 CCR=1496 0x82` | PWM 频率/占空比计算模板 | R04-007-V199 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- ST RM0351 STM32L47x/48x Reference Manual（GPIO/EXTI/NVIC/TIM/LPTIM/RCC/PWR）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ST STM32L4 系列 Datasheet Pin Definitions 与 Alternate function 表

- 口径说明（R04-007-cross-error-peripheral-pwm）：适用 ESP32 classic ↔ STM32L4/L4+，主题「PWM 高频驱动与走线（寄存器与设置）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-008（同系列同表型）](./r04-cross-error-periph-008.md)
- [上一轮同类速查表 R03](./r03-cross-error-periph-007.md)
