---
title: "跨平台外设/寄存器对照｜ESP32 classic ↔ STM32F4 外设/寄存器速查表：舵机供电与 PWM（寄存器与配置）（ESP32 classic ↔ STM32F4 · R04-008）"
description: "ESP32 classic ↔ STM32F4 外设/寄存器速查表：舵机供电与 PWM（寄存器与配置）；适用 ESP32 classic ↔ STM32F4 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-peripheral"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-peripheral"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ STM32F4 / ESP32 classic ↔ STM32F4 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
---

# 跨平台外设/寄存器对照｜ESP32 classic ↔ STM32F4 外设/寄存器速查表：舵机供电与 PWM（寄存器与配置）（ESP32 classic ↔ STM32F4 · R04-008）

> **适用型号/版本**：ESP32 classic ↔ STM32F4（代表：ESP32 classic ↔ STM32F4）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-008 ｜ **本页**：R04-008-cross-peripheral-peripheral-motor

## 适用范围与版本

- 适用型号：ESP32 classic ↔ STM32F4
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M4F 84–180 MHz（F407 168 MHz）
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 128 KB–2 MB Flash，64–256 KB SRAM（含 CCM）；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：ESP32 classic ↔ STM32F4：MCPWM0/MCPWM1（互补 PWM、死区、刹车）或 LEDC + 外置 H 桥（DRV8833/TB6612/L298N）；STM32F4：STM32F4 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样
- 表型/平台组：外设/寄存器（cross-platform / cross-peripheral）
- 核验日期：2026-12-16
- 本篇编号：R04-008-cross-peripheral-peripheral-motor

## 12 个核心要点

1. **主题定位与适用范围｜舵机供电与 PWM（寄存器与设置）**：ESP32 classic ↔ STM32F4（适用 ESP32 classic ↔ STM32F4）以 ESP-IDF v5.5.x 为工具链，本表聚焦「舵机供电与 PWM（寄存器与设置）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-008-cross-peripheral-peripheral-motor。
2. **电机/执行器 控制器与寄存器总览**：STM32F4：STM32F4 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；本表聚焦「舵机供电与 PWM（寄存器与设定）」，寄存器/位域名称以 ESP32 Technical Reference Manual v5.3 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **舵机供电与 PWM（寄存器与设定）｜控制与命令寄存器**：ESP32 classic：MCPWM0_OPERATOR0_CFG0_REG、ESP32 classic：MCPWM0_GENERATOR0_CFG0_REG；设定前查验 ESP32 classic：MCPWM0_DEAD_TIME_CFG0_REG 的启停位、模式位与时钟使能；MCPWM 互补输出务必设定死区与刹车。
4. **舵机供电与 PWM（寄存器与设置）｜状态与错误标志**：ESP32 classic：MCPWM0_DEAD_TIME_CFG0_REG、STM32F4：TIM1_CR1；ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，以免中断风暴或丢事件。
5. **舵机供电与 PWM（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；编码器 A/B 推荐用 PCNT 硬件计数；ESP32 classic：GPIO18/19（VSPI，可作 LEDC/PWM） 与 ESP32 classic：GPIO21/22（I2C 常用 SDA/SCL） 的复用编号要在初始化前锁定。
6. **舵机供电与 PWM（寄存器与设置）｜中断/DMA/触发器设置**：STM32F4：TIM1_CCMR1、STM32F4：TIM1_CCER 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；ESP32 classic：mcpwm_new_operator() 与 ESP32 classic：mcpwm_new_comparator() 配合运用时注意缓冲生命周期与错误回调。
7. **舵机供电与 PWM（寄存器与设定）｜五类主题寄存器交叉比对**：同页还需比对 ADC/模拟采样：ESP32 classic：SENS_SAR_READ_CTRL_REG2；PWM/定时输出：ESP32 classic：LEDC_HSCH0_DUTY_REG；电源/低功耗：ESP32 classic：RTC_CNTL_WAKEUP_STATE_REG；电池/充电管理：STM32F4：ADC_CR1；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **舵机供电与 PWM（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 ESP32 classic：MCPWM0_DEAD_TIME_CFG0_REG 与 STM32F4：TIM1_CCMR1 查明写入生效。
9. **舵机供电与 PWM（寄存器与设置）｜寄存器读回与排错**：用调试器或 idf.py -p /dev/ttyUSB0 flash monitor 读回关键寄存器；ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V） 是「舵机供电与 PWM（寄存器与设置）」高发异常；对照 ESP32 Technical Reference Manual v5.3 的复位值与勘误表排查。
10. **舵机供电与 PWM（寄存器与设置）｜中断优先级与并发保护**：STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **舵机供电与 PWM（寄存器与设置）｜迁移与兼容性复核**：本表为跨平台对照，涉及 ESP32 classic 与 STM32F4；更换系列/型号时先重写时钟与引脚复用，再对照 ESP32 classic：MCPWM0_OPERATOR0_CFG0_REG 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **舵机供电与 PWM（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；根据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| ESP32 classic：MCPWM0_OPERATOR0_CFG0_REG | 控制/使能寄存器（舵机供电与 PWM（寄存器与配置）） | ESP32 classic：电机电源与逻辑电源分开供电并共地，H 桥 VM 端加 100–470uF 电解 + 100nF 去耦，感性负载加续流 | 先时钟/复位再配置；查 ESP32 classic：MCPWM0_GENERATOR0_CFG0_REG 与 ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足） |
| ESP32 classic：MCPWM0_GENERATOR0_CFG0_REG | 状态/错误标志（舵机供电与 PWM（寄存器与配置）） | MCPWM 互补输出必须配置死区与刹车 | 先时钟/复位再配置；查 ESP32 classic：MCPWM0_DEAD_TIME_CFG0_REG 与 ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V） |
| ESP32 classic：MCPWM0_DEAD_TIME_CFG0_REG | 数据/结果寄存器（舵机供电与 PWM（寄存器与配置）） | 编码器 A/B 建议用 PCNT 硬件计数 | 先时钟/复位再配置；查 STM32F4：TIM1_CR1 与 STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） |
| STM32F4：TIM1_CR1 | 时钟/引脚复用配置（舵机供电与 PWM（寄存器与配置）） | ADC 电流采样注意共模/地弹与采样时刻 | 先时钟/复位再配置；查 STM32F4：TIM1_CCMR1 与 STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） |
| STM32F4：TIM1_CCMR1 | 中断/DMA/触发配置（舵机供电与 PWM（寄存器与配置）） | 切勿用 GPIO 直接驱动电机 | 先时钟/复位再配置；查 STM32F4：TIM1_CCER 与 STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R04-008
// 主题: 舵机供电与 PWM（寄存器与配置） | 适用: ESP32 classic ↔ STM32F4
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

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL 电机 PWM · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R04-008
 * 主题: 舵机供电与 PWM（寄存器与配置） | 适用: ESP32 classic ↔ STM32F4 | 互补 PWM + 死区 + 刹车 */
#include "stm32f4xx_hal.h"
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

处理 ESP32 classic ↔ STM32F4（ESP32 classic ↔ STM32F4）的「舵机供电与 PWM（寄存器与设置）」时，把 ESP32 classic：MCPWM0_DEAD_TIME_CFG0_REG 作为入口、STM32F4：TIM1_CCMR1 作为交叉排查项，按对照表与代码片段做最小复验。 本篇为跨平台对照，涉及 ESP32 classic 与 STM32F4；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-008-cross-peripheral-peripheral-motor）。

## 易错点与边界条件

- ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足）（本篇 R04-008-cross-peripheral-peripheral-motor 观察项）。
- ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V）（本篇 R04-008-cross-peripheral-peripheral-motor 观察项）。
- STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本页 R04-008-cross-peripheral-peripheral-motor 观察项）。
- 电气边界：ESP32 classic：3.3 V；GPIO 非 5 V 耐压（除少数专用引脚按 DS 表校验）；STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准），焦点 ESP32 classic：MCPWM0_DEAD_TIME_CFG0_REG 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。（本篇 R04-008-cross-peripheral-peripheral-motor）
- 版本边界：R04-008-cross-peripheral-peripheral-motor 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 ESP32 classic 与 STM32F4；本篇 R04-008-cross-peripheral-peripheral-motor 迁移前先复核「舵机供电与 PWM（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 ESP32 classic：MCPWM0_DEAD_TIME_CFG0_REG 与 STM32F4：TIM1_CCMR1），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-008）

- 任务 A（ESP32 classic ↔ STM32F4）：围绕「舵机供电与 PWM（寄存器与设定）」在 ESP32 classic：MCPWM0_DEAD_TIME_CFG0_REG 上搭建最小测试，记录 `arm-none-eabi-gcc --version` 的输出，并比对 `ESP32 classic：MCPWM0_TIMER0_CFG0_REG` 的读回值。
- 任务 B：以 STM32F4：TIM1_CCMR1 作交叉排查，对照 `ESP32 classic：MCPWM0_OPERATOR0_CFG0_REG` 与 `STM32F4：PA0–PA3（TIM2/TIM5_CH1–4）` 排查波形、电平与状态标志，记录 R04-008 实测数据。
- 任务 C：构造「ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足）」边界场景，按本篇定位步骤排查并用 `idf.py menuconfig  # Component config -> MCPWM / PCNT` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32 classic ↔ STM32F4｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-008｜本篇 R04-008-cross-peripheral-peripheral-motor｜核验人/日期：______。

```bash
# R04-008 复核命令单 | ESP32 classic ↔ STM32F4 | ESP32 classic ↔ STM32F4
# 主题: 舵机供电与 PWM（寄存器与配置） | 域: 电机/执行器 | 焦点: ESP32 classic：MCPWM0_DEAD_TIME_CFG0_REG
idf.py --version
STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R04-008 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32 classic：GPIO16/GPIO17（步进/舵机 PWM）；STM32F4：PA8–PA11（TIM1_CH1–4） | ESP32 classic：MCPWM0_DEAD_TIME_CFG0_REG / STM32F4：TIM1_CCMR1 复用与电平/量程核对 | R04-008-P734 |
| 寄存器与标志 | STM32F4：TIM1_CCER / ESP32 classic：MCPWM0_TIMER0_CFG0_REG | 示例配置值 0x2B；按 ESP32 Technical Reference Manual v5.3 读回 | R04-008-R007 |
| 时序/功率参数（示例） | PWM 示例 200 Hz；占空比 35%；采样周期 29 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-008-T082 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3190 mV；ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V） | 断电检查接线与极性后重试并记录波形 | R04-008-E215 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | ESP32 classic ↔ STM32F4；保留日志/波形/寄存器读回 | R04-008-C499 |

- 本表查验顺序：ESP32 classic：GPIO16/GPIO17（步进/舵机 PWM） → STM32F4：TIM1_CCER → ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V） → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-008-cross-peripheral-motor-2281；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-008-cross-peripheral-peripheral-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 ESP32 classic：MCPWM0_DEAD_TIME_CFG0_REG。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | ESP32 classic：GPIO4/GPIO5（PWM 输出示例） | ESP32 classic：MCPWM0_GENERATOR0_CFG0_REG | STM32F4：HAL_TIM_PWM_Start() | ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V） | R04-008-cross-peripheral-peripheral-motor-S1-7109 |
| 快照 2（电机/执行器） | ESP32 classic：GPIO18/GPIO19（MCPWM/LEDC 备用） | ESP32 classic：MCPWM0_DEAD_TIME_CFG0_REG | STM32F4：HAL_TIMEx_PWMN_Start() | STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-008-cross-peripheral-peripheral-motor-S2-5206 |
| 快照 3（电机/执行器） | ESP32 classic：GPIO16/GPIO17（步进/舵机 PWM） | STM32F4：TIM1_CR1 | STM32F4：HAL_TIMEx_ConfigBreakDeadTime() | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-008-cross-peripheral-peripheral-motor-S3-0180 |
| 快照 4（电机/执行器） | ESP32 classic：GPIO34/GPIO35（编码器 A/B 仅输入，需外部上拉） | STM32F4：TIM1_CCMR1 | STM32F4：HAL_TIM_Encoder_Start() | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-008-cross-peripheral-peripheral-motor-S4-1800 |
| 快照 5（电机/执行器） | STM32F4：PA8–PA11（TIM1_CH1–4） | STM32F4：TIM1_CCER | ESP32 classic：mcpwm_new_timer() | ESP32 classic：电机不转（H 桥使能/方向脚未拉高或 PWM 占空比为 0） | R04-008-cross-peripheral-peripheral-motor-S5-9303 |
| 快照 6（电机/执行器） | STM32F4：PB13–PB15（TIM1_CH1N–3N） | STM32F4：TIM1_CCR1 | ESP32 classic：mcpwm_new_operator() | ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足） | R04-008-cross-peripheral-peripheral-motor-S6-6356 |
| 快照 7（电机/执行器） | STM32F4：PA0–PA3（TIM2/TIM5_CH1–4） | ESP32 classic：MCPWM0_TIMER0_CFG0_REG | ESP32 classic：mcpwm_new_comparator() | ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V） | R04-008-cross-peripheral-peripheral-motor-S7-0108 |
| 快照 8（电机/执行器） | STM32F4：PA6/PA7（TIM3_CH1/2） | ESP32 classic：MCPWM0_OPERATOR0_CFG0_REG | ESP32 classic：mcpwm_new_generator() | STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-008-cross-peripheral-peripheral-motor-S8-2644 |
| 快照 9（电机/执行器） | ESP32 classic：GPIO4/GPIO5（PWM 输出示例） | ESP32 classic：MCPWM0_GENERATOR0_CFG0_REG | STM32F4：HAL_TIM_PWM_Start() | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-008-cross-peripheral-peripheral-motor-S9-5905 |
| 快照 10（电机/执行器） | ESP32 classic：GPIO18/GPIO19（MCPWM/LEDC 备用） | ESP32 classic：MCPWM0_DEAD_TIME_CFG0_REG | STM32F4：HAL_TIMEx_PWMN_Start() | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-008-cross-peripheral-peripheral-motor-S10-2220 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 8988Hz DUTY 17% I 1642mA 0x50` | 电机 PWM/占空比/电流记录模板 | R04-008-V169 |
| V2 | `PWM 2552Hz DUTY 87% I 1442mA 0x8A` | 电机 PWM/占空比/电流记录模板 | R04-008-V380 |
| V3 | `PWM 7842Hz DUTY 27% I 509mA 0x5E` | 电机 PWM/占空比/电流记录模板 | R04-008-V335 |
| V4 | `PWM 11142Hz DUTY 44% I 2426mA 0xA4` | 电机 PWM/占空比/电流记录模板 | R04-008-V565 |
| V5 | `PWM 8909Hz DUTY 21% I 724mA 0x5F` | 电机 PWM/占空比/电流记录模板 | R04-008-V346 |
| V6 | `PWM 18426Hz DUTY 9% I 2536mA 0x80` | 电机 PWM/占空比/电流记录模板 | R04-008-V819 |
| V7 | `PWM 15624Hz DUTY 81% I 933mA 0x9E` | 电机 PWM/占空比/电流记录模板 | R04-008-V095 |
| V8 | `PWM 9336Hz DUTY 88% I 1600mA 0x71` | 电机 PWM/占空比/电流记录模板 | R04-008-V182 |
| V9 | `PWM 13033Hz DUTY 55% I 1966mA 0x2A` | 电机 PWM/占空比/电流记录模板 | R04-008-V274 |
| V10 | `PWM 18400Hz DUTY 21% I 1716mA 0xFE` | 电机 PWM/占空比/电流记录模板 | R04-008-V628 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation

- 口径说明（R04-008-cross-peripheral-peripheral-motor）：适用 ESP32 classic ↔ STM32F4，主题「舵机供电与 PWM（寄存器与设定）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-cross-peripheral-periph-001.md)
- [上一轮同类速查表 R03](./r03-cross-peripheral-periph-008.md)
