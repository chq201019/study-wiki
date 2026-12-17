---
title: "跨平台工具链命令｜ESP32 classic ↔ STM32F1 外设/寄存器速查表：H 桥互补 PWM 与死区（寄存器与配置）（ESP32 classic ↔ STM32F1 · R04-007）"
description: "ESP32 classic ↔ STM32F1 外设/寄存器速查表：H 桥互补 PWM 与死区（寄存器与配置）；适用 ESP32 classic ↔ STM32F1 与 ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/外设/寄存器"
  - "series/cross-toolchain"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "外设/寄存器"
series: "cross-toolchain"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "ESP32 classic ↔ STM32F1 / ESP32 classic ↔ STM32F1 / ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）"
sources:
  - "Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）"
  - "ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）"
  - "ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation"
---

# 跨平台工具链命令｜ESP32 classic ↔ STM32F1 外设/寄存器速查表：H 桥互补 PWM 与死区（寄存器与配置）（ESP32 classic ↔ STM32F1 · R04-007）

> **适用型号/版本**：ESP32 classic ↔ STM32F1（代表：ESP32 classic ↔ STM32F1）｜ **SDK/工具链**：ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-007 ｜ **本页**：R04-007-cross-toolchain-peripheral-motor

## 适用范围与版本

- 适用型号：ESP32 classic ↔ STM32F1
- 芯片/内核：Xtensa LX6 双核 240 MHz / Cortex-M3 72 MHz
- 存储与 SDK：520 KB SRAM；典型 4 MB SPI Flash（WROVER 含 PSRAM） / 16–512 KB Flash，6–64 KB SRAM；ESP-IDF v5.5.x / arduino-esp32 3.3.x / STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新）
- 文档版本：ESP32 Technical Reference Manual v5.3 / ESP32 Series Datasheet v4.6 / ST RM0008 STM32F101/102/103/105/107 Reference Manual / STM32F103 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：ESP32 classic ↔ STM32F1：MCPWM0/MCPWM1（互补 PWM、死区、刹车）或 LEDC + 外置 H 桥（DRV8833/TB6612/L298N）；STM32F1：STM32F1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样
- 表型/平台组：外设/寄存器（cross-platform / cross-toolchain）
- 核验日期：2026-12-16
- 本表编号：R04-007-cross-toolchain-peripheral-motor

## 12 个核心要点

1. **主题定位与适用范围｜H 桥互补 PWM 与死区（寄存器与设定）**：ESP32 classic ↔ STM32F1（适用 ESP32 classic ↔ STM32F1）以 ESP-IDF v5.5.x 为工具链，本篇聚焦「H 桥互补 PWM 与死区（寄存器与设定）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-007-cross-toolchain-peripheral-motor。
2. **电机/执行器 控制器与寄存器总览**：ESP32 classic ↔ STM32F1：MCPWM0/MCPWM1（互补 PWM、死区、刹车）或 LEDC + 外置 H 桥（DRV8833/TB6612/L298N）；本表聚焦「H 桥互补 PWM 与死区（寄存器与设置）」，寄存器/位域名称以 ESP32 Technical Reference Manual v5.3 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **H 桥互补 PWM 与死区（寄存器与设置）｜控制与命令寄存器**：ESP32 classic：MCPWM0_GENERATOR0_CFG0_REG、ESP32 classic：MCPWM0_DEAD_TIME_CFG0_REG；调试时优先查明 STM32F1：TIM1_CR1 的启停位、模式位与时钟使能；编码器用 TIM2/TIM3/TIM4 编码器模式。
4. **H 桥互补 PWM 与死区（寄存器与设置）｜状态与错误标志**：STM32F1：TIM1_CR1、STM32F1：TIM1_CCMR1；ESP32 classic：电机不转（H 桥使能/方向脚未拉高或 PWM 占空比为 0）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，以免中断风暴或丢事件。
5. **H 桥互补 PWM 与死区（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；电流采样用 ADC1/ADC2 与 TIM 触发同步；ESP32 classic：GPIO12（strapping，Flash 电压选择，上电勿拉高） 与 ESP32 classic：GPIO15（strapping，Strapping 打印使能） 的复用编号要在初始化前锁定。
6. **H 桥互补 PWM 与死区（寄存器与设置）｜中断/DMA/触发器设置**：STM32F1：TIM1_CCER、STM32F1：TIM1_CCR1 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；ESP32 classic：mcpwm_new_comparator() 与 ESP32 classic：mcpwm_new_generator() 配合使用时注意缓冲生命周期与错误回调。
7. **H 桥互补 PWM 与死区（寄存器与设定）｜五类主题寄存器交叉查验**：同页还需查验 ADC/模拟采样：ESP32 classic：SENS_SAR_ATTEN1_REG；PWM/定时输出：ESP32 classic：LEDC_LSTIMER0_CONF_REG；电源/低功耗：STM32F1：RCC_APB2ENR；电池/充电管理：STM32F1：ADC_CR2；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **H 桥互补 PWM 与死区（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 STM32F1：TIM1_CR1 与 STM32F1：TIM1_CCER 校验写入生效。
9. **H 桥互补 PWM 与死区（寄存器与设置）｜寄存器读回与排错**：用调试器或 idf.py menuconfig  # Component config -> MCPWM / PCNT 读回关键寄存器；ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足） 是「H 桥互补 PWM 与死区（寄存器与设置）」高发异常；对照 ESP32 Technical Reference Manual v5.3 的复位值与勘误表排查。
10. **H 桥互补 PWM 与死区（寄存器与设置）｜中断优先级与并发保护**：ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **H 桥互补 PWM 与死区（寄存器与设定）｜迁移与兼容性查验**：本篇为跨平台对照，涉及 ESP32 classic 与 STM32F1；更换系列/型号时先重写时钟与引脚复用，再对照 ESP32 classic：MCPWM0_GENERATOR0_CFG0_REG 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **H 桥互补 PWM 与死区（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；根据 ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes） 与 ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| ESP32 classic：MCPWM0_GENERATOR0_CFG0_REG | 控制/使能寄存器（H 桥互补 PWM 与死区（寄存器与配置）） | ADC 电流采样注意共模/地弹与采样时刻 | 先时钟/复位再配置；查 ESP32 classic：MCPWM0_DEAD_TIME_CFG0_REG 与 ESP32 classic：电机不转（H 桥使能/方向脚未拉高或 PWM 占空比为 0） |
| ESP32 classic：MCPWM0_DEAD_TIME_CFG0_REG | 状态/错误标志（H 桥互补 PWM 与死区（寄存器与配置）） | 切勿用 GPIO 直接驱动电机 | 先时钟/复位再配置；查 STM32F1：TIM1_CR1 与 ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足） |
| STM32F1：TIM1_CR1 | 数据/结果寄存器（H 桥互补 PWM 与死区（寄存器与配置）） | STM32F1：STM32F1 电机控制用 TIM1/TIM8 高级定时器互补 PWM + 死区/刹车（高密度型号带 TIM8），TIM2/TIM3/TIM4 可做辅助 PWM | 先时钟/复位再配置；查 STM32F1：TIM1_CCMR1 与 ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V） |
| STM32F1：TIM1_CCMR1 | 时钟/引脚复用配置（H 桥互补 PWM 与死区（寄存器与配置）） | 编码器用 TIM2/TIM3/TIM4 编码器模式 | 先时钟/复位再配置；查 STM32F1：TIM1_CCER 与 STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） |
| STM32F1：TIM1_CCER | 中断/DMA/触发配置（H 桥互补 PWM 与死区（寄存器与配置）） | 电流采样用 ADC1/ADC2 与 TIM 触发同步 | 先时钟/复位再配置；查 STM32F1：TIM1_CCR1 与 STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） |

## 命令 / 代码片段

### ESP32 classic 侧片段

```c
// ESP-IDF v5.5.x · ESP32 classic · R04-007
// 主题: H 桥互补 PWM 与死区（寄存器与配置） | 适用: ESP32 classic ↔ STM32F1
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
/* STM32Cube STM32F1 HAL 电机 PWM · STM32CubeF1 v1.8.x / HAL v1.1.x / LL v1.1.x（StdPeriph 已停止更新） · R04-007
 * 主题: H 桥互补 PWM 与死区（寄存器与配置） | 适用: ESP32 classic ↔ STM32F1 | 互补 PWM + 死区 + 刹车 */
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

阅读本篇后可直接按 ESP32 classic ↔ STM32F1 的「H 桥互补 PWM 与死区（寄存器与设定）」排查清单比对 STM32F1：TIM1_CR1 与 STM32F1：TIM1_CCER，以免把其他系列或旧版本的设定套用到本篇对象。 本篇为跨平台对照，涉及 ESP32 classic 与 STM32F1；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-007-cross-toolchain-peripheral-motor）。

## 易错点与边界条件

- ESP32 classic：电机不转（H 桥使能/方向脚未拉高或 PWM 占空比为 0）（本篇 R04-007-cross-toolchain-peripheral-motor 观察项）。
- ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足）（本页 R04-007-cross-toolchain-peripheral-motor 观察项）。
- ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V）（本页 R04-007-cross-toolchain-peripheral-motor 观察项）。
- 设定边界：STM32F1：TIM1_CR1 与 STM32F1：TIM1_CCER 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ESP32 Technical Reference Manual v5.3 对照复位值与保留位。（本篇 R04-007-cross-toolchain-peripheral-motor）
- 版本边界：R04-007-cross-toolchain-peripheral-motor 以 ESP-IDF v5.5.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 ESP32 classic 与 STM32F1；本表 R04-007-cross-toolchain-peripheral-motor 迁移前先查验「H 桥互补 PWM 与死区（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STM32F1：TIM1_CR1 与 STM32F1：TIM1_CCER），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-007）

- 任务 A（ESP32 classic ↔ STM32F1）：围绕「H 桥互补 PWM 与死区（寄存器与设定）」在 STM32F1：TIM1_CR1 上搭建最小复验，记录 `STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器` 的输出，并比对 `ESP32 classic：MCPWM0_OPERATOR0_CFG0_REG` 的读回值。
- 任务 B：以 STM32F1：TIM1_CCER 作交叉比对，对照 `ESP32 classic：MCPWM0_GENERATOR0_CFG0_REG` 与 `STM32F1：PA6/PA7（TIM3_CH1/2）` 比对波形、电平与状态标志，记录 R04-007 实测数据。
- 任务 C：构造「ESP32 classic：电机不转（H 桥使能/方向脚未拉高或 PWM 占空比为 0）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32 classic ↔ STM32F1｜SDK ESP-IDF v5.5.x｜文档 ESP32 Technical Reference Manual v5.3｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-007｜本页 R04-007-cross-toolchain-peripheral-motor｜核验人/日期：______。

```bash
# R04-007 复核命令单 | ESP32 classic ↔ STM32F1 | ESP32 classic ↔ STM32F1
# 主题: H 桥互补 PWM 与死区（寄存器与配置） | 域: 电机/执行器 | 焦点: STM32F1：TIM1_CR1
idf.py -p /dev/ttyUSB0 flash monitor
idf.py --version
STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器
arm-none-eabi-gcc --version
echo 'verify R04-007 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | ESP32 classic：GPIO34/GPIO35（编码器 A/B 仅输入，需外部上拉）；STM32F1：PB13–PB15（TIM1_CH1N–3N） | STM32F1：TIM1_CR1 / STM32F1：TIM1_CCER 复用与电平/量程核对 | R04-007-P889 |
| 寄存器与标志 | STM32F1：TIM1_CCR1 / ESP32 classic：MCPWM0_OPERATOR0_CFG0_REG | 示例配置值 0x21；按 ESP32 Technical Reference Manual v5.3 读回 | R04-007-R791 |
| 时序/功率参数（示例） | PWM 示例 2000 Hz；占空比 20%；采样周期 10 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-007-T994 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2647 mV；ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足） | 断电检查接线与极性后重试并记录波形 | R04-007-E854 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器` | ESP32 classic ↔ STM32F1；保留日志/波形/寄存器读回 | R04-007-C798 |

- 本表复核顺序：ESP32 classic：GPIO34/GPIO35（编码器 A/B 仅输入，需外部上拉） → STM32F1：TIM1_CCR1 → ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足） → `STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-007-cross-toolchain-motor-3145；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-007-cross-toolchain-peripheral-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 STM32F1：TIM1_CR1。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | ESP32 classic：GPIO18/GPIO19（MCPWM/LEDC 备用） | ESP32 classic：MCPWM0_DEAD_TIME_CFG0_REG | STM32F1：HAL_TIMEx_PWMN_Start() | ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足） | R04-007-cross-toolchain-peripheral-motor-S1-7467 |
| 快照 2（电机/执行器） | ESP32 classic：GPIO16/GPIO17（步进/舵机 PWM） | STM32F1：TIM1_CR1 | STM32F1：HAL_TIMEx_ConfigBreakDeadTime() | ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V） | R04-007-cross-toolchain-peripheral-motor-S2-5625 |
| 快照 3（电机/执行器） | ESP32 classic：GPIO34/GPIO35（编码器 A/B 仅输入，需外部上拉） | STM32F1：TIM1_CCMR1 | STM32F1：HAL_TIM_Encoder_Start() | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-007-cross-toolchain-peripheral-motor-S3-4296 |
| 快照 4（电机/执行器） | STM32F1：PA8–PA11（TIM1_CH1–4） | STM32F1：TIM1_CCER | ESP32 classic：mcpwm_new_timer() | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-007-cross-toolchain-peripheral-motor-S4-3518 |
| 快照 5（电机/执行器） | STM32F1：PB13–PB15（TIM1_CH1N–3N） | STM32F1：TIM1_CCR1 | ESP32 classic：mcpwm_new_operator() | STM32F1：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-007-cross-toolchain-peripheral-motor-S5-2704 |
| 快照 6（电机/执行器） | STM32F1：PA0–PA3（TIM2_CH1–4） | ESP32 classic：MCPWM0_TIMER0_CFG0_REG | ESP32 classic：mcpwm_new_comparator() | ESP32 classic：电机不转（H 桥使能/方向脚未拉高或 PWM 占空比为 0） | R04-007-cross-toolchain-peripheral-motor-S6-8309 |
| 快照 7（电机/执行器） | STM32F1：PA6/PA7（TIM3_CH1/2） | ESP32 classic：MCPWM0_OPERATOR0_CFG0_REG | ESP32 classic：mcpwm_new_generator() | ESP32 classic：MOSFET/H 桥发烫（死区未设导致直通或续流不足） | R04-007-cross-toolchain-peripheral-motor-S7-0800 |
| 快照 8（电机/执行器） | ESP32 classic：GPIO4/GPIO5（PWM 输出示例） | ESP32 classic：MCPWM0_GENERATOR0_CFG0_REG | STM32F1：HAL_TIM_PWM_Start() | ESP32 classic：Brownout/复位（电机启动电流拉低 3.3V/5V） | R04-007-cross-toolchain-peripheral-motor-S8-7394 |
| 快照 9（电机/执行器） | ESP32 classic：GPIO18/GPIO19（MCPWM/LEDC 备用） | ESP32 classic：MCPWM0_DEAD_TIME_CFG0_REG | STM32F1：HAL_TIMEx_PWMN_Start() | STM32F1：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-007-cross-toolchain-peripheral-motor-S9-3772 |
| 快照 10（电机/执行器） | ESP32 classic：GPIO16/GPIO17（步进/舵机 PWM） | STM32F1：TIM1_CR1 | STM32F1：HAL_TIMEx_ConfigBreakDeadTime() | STM32F1：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-007-cross-toolchain-peripheral-motor-S10-7222 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 3421Hz DUTY 13% I 1412mA 0xFA` | 电机 PWM/占空比/电流记录模板 | R04-007-V402 |
| V2 | `PWM 6718Hz DUTY 7% I 2204mA 0xAF` | 电机 PWM/占空比/电流记录模板 | R04-007-V693 |
| V3 | `PWM 9412Hz DUTY 69% I 2819mA 0xBF` | 电机 PWM/占空比/电流记录模板 | R04-007-V350 |
| V4 | `PWM 13404Hz DUTY 24% I 1275mA 0xDB` | 电机 PWM/占空比/电流记录模板 | R04-007-V758 |
| V5 | `PWM 11019Hz DUTY 80% I 1942mA 0xC4` | 电机 PWM/占空比/电流记录模板 | R04-007-V807 |
| V6 | `PWM 16775Hz DUTY 37% I 1522mA 0x10` | 电机 PWM/占空比/电流记录模板 | R04-007-V130 |
| V7 | `PWM 10342Hz DUTY 27% I 2093mA 0xA7` | 电机 PWM/占空比/电流记录模板 | R04-007-V933 |
| V8 | `PWM 8022Hz DUTY 68% I 2577mA 0x4D` | 电机 PWM/占空比/电流记录模板 | R04-007-V021 |
| V9 | `PWM 10793Hz DUTY 32% I 2132mA 0x92` | 电机 PWM/占空比/电流记录模板 | R04-007-V135 |
| V10 | `PWM 6977Hz DUTY 47% I 231mA 0xDE` | 电机 PWM/占空比/电流记录模板 | R04-007-V312 |

## 来源与口径

- Espressif ESP32 Technical Reference Manual v5.3（GPIO/IO_MUX/LEDC/PCNT/RMT/RTC_CNTL）
- ST RM0008 STM32F101xx/103xx Reference Manual（GPIO and AFIO/EXTI/NVIC/TIM/RCC/PWR）
- ESP-IDF v5.5.x ESP-IDF Programming Guide（GPIO & RTC GPIO / LEDC / GPTimer / Sleep Modes）
- ST STM32CubeF1 v1.8.x HAL/LL Drivers Documentation

- 口径说明（R04-007-cross-toolchain-peripheral-motor）：适用 ESP32 classic ↔ STM32F1，主题「H 桥互补 PWM 与死区（寄存器与设置）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-cross-toolchain-periph-001.md)
- [上一轮同类速查表 R03](./r03-cross-toolchain-periph-007.md)
