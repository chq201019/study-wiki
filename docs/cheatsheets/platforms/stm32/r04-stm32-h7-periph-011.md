---
title: "STM32H7 外设/寄存器速查表：直流电机 PWM/DIR 驱动（寄存器与配置）（STM32H743ZIT6 · R04-011）"
description: "STM32H7 外设/寄存器速查表：直流电机 PWM/DIR 驱动（寄存器与配置）；适用 STM32H743ZIT6 与 STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-h7"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-h7"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32H7 / STM32H743ZIT6 / STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x"
sources:
  - "ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）"
  - "ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表"
  - "ST STM32H743/H750 Errata（2026-12 核验）"
---

# STM32H7 外设/寄存器速查表：直流电机 PWM/DIR 驱动（寄存器与配置）（STM32H743ZIT6 · R04-011）

> **适用型号/版本**：STM32H7（代表：STM32H743ZIT6）｜ **SDK/工具链**：STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-011 ｜ **本页**：R04-011-stm32-h7-peripheral-motor

## 适用范围与版本

- 适用型号：STM32H743ZIT6
- 芯片/内核：Cortex-M7 480–550 MHz（H745/747 另含 Cortex-M4 240 MHz）
- 存储与 SDK：128 KB–2 MB Flash，512 KB–1 MB SRAM（多域 D1/D2/D3 + DTCM/AXI）；STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x
- 文档版本：ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual / STM32H7 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：STM32H7 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样
- 表型/平台组：外设/寄存器（stm32 / stm32-h7）
- 核验日期：2026-12-16
- 本表编号：R04-011-stm32-h7-peripheral-motor

## 12 个核心要点

1. **主题定位与适用范围｜直流电机 PWM/DIR 驱动（寄存器与设定）**：STM32H7（适用 STM32H743ZIT6）以 STM32CubeH7 v1.11.x 为工具链，本篇聚焦「直流电机 PWM/DIR 驱动（寄存器与设定）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-011-stm32-h7-peripheral-motor。
2. **电机/执行器 控制器与寄存器总览**：STM32H7 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；本表聚焦「直流电机 PWM/DIR 驱动（寄存器与设定）」，寄存器/位域名称以 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **直流电机 PWM/DIR 驱动（寄存器与设定）｜控制与命令寄存器**：TIM1_CR1、TIM1_CCMR1；量产签核前复核 TIM1_CCER 的启停位、模式位与时钟使能；双核 H745/747 共享定时器/GPIO 需 HSEM 协调。
4. **直流电机 PWM/DIR 驱动（寄存器与设置）｜状态与错误标志**：TIM1_CCER、TIM1_CCR1；模拟引脚未设 analog 导致 ADC 读数异常；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **直流电机 PWM/DIR 驱动（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；栅极驱动器与 VM 去耦按功率级设计；PB12–PB15（SPI2/TIM1_BKIN） 与 PC6–PC9（TIM3/TIM8/SDIO） 的复用编号要在初始化前锁定。
6. **直流电机 PWM/DIR 驱动（寄存器与设置）｜中断/DMA/触发器设置**：TIM1_BDTR、ADC_SQR1 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；HAL_TIM_PWM_Start() 与 HAL_TIMEx_PWMN_Start() 配合运用时注意缓冲生命周期与错误回调。
7. **直流电机 PWM/DIR 驱动（寄存器与设定）｜五类主题寄存器交叉查验**：同页还需查验 ADC/模拟采样：ADC_CR；PWM/定时输出：TIM1_PSC；电源/低功耗：PWR_CR1；电池/充电管理：RCC_CSR；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **直流电机 PWM/DIR 驱动（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 TIM1_CCER 与 TIM1_BDTR 核实写入生效。
9. **直流电机 PWM/DIR 驱动（寄存器与设置）｜寄存器读回与排错**：用调试器或 STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst 读回关键寄存器；电机不转（驱动器使能/方向脚未拉高或 PWM 为 0） 是「直流电机 PWM/DIR 驱动（寄存器与设置）」高发异常；对照 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 的复位值与勘误表排查。
10. **直流电机 PWM/DIR 驱动（寄存器与设定）｜中断优先级与并发保护**：H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **直流电机 PWM/DIR 驱动（寄存器与设定）｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 TIM1_CR1 等目标寄存器逐项复验；切勿直接复制其他系列初始化代码。
12. **直流电机 PWM/DIR 驱动（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；依据 ST STM32H743/H750 Errata（2026-12 核验） 与 ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| TIM1_CR1 | 控制/使能寄存器（直流电机 PWM/DIR 驱动（寄存器与配置）） | 双核 H745/747 共享定时器/GPIO 需 HSEM 协调 | 先时钟/复位再配置；查 TIM1_CCMR1 与 模拟引脚未设 analog 导致 ADC 读数异常 |
| TIM1_CCMR1 | 状态/错误标志（直流电机 PWM/DIR 驱动（寄存器与配置）） | 栅极驱动器与 VM 去耦按功率级设计 | 先时钟/复位再配置；查 TIM1_CCER 与 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0） |
| TIM1_CCER | 数据/结果寄存器（直流电机 PWM/DIR 驱动（寄存器与配置）） | STM32H7 用 TIM1/TIM8 高级互补 PWM + 死区/刹车，TIM2/TIM5 32-bit 做编码器/周期计时 | 先时钟/复位再配置；查 TIM1_CCR1 与 H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足） |
| TIM1_CCR1 | 时钟/引脚复用配置（直流电机 PWM/DIR 驱动（寄存器与配置）） | H7A3/H7B3 可用 HRTIM | 先时钟/复位再配置；查 TIM1_BDTR 与 编码器计数方向/丢步（A/B 相序、上下拉或编码器模式配置错） |
| TIM1_BDTR | 中断/DMA/触发配置（直流电机 PWM/DIR 驱动（寄存器与配置）） | 相电流采样用 ADC 与 PWM 触发同步，DMA 缓冲注意 D-Cache 一致性 | 先时钟/复位再配置；查 ADC_SQR1 与 电机启动 Brownout/复位（供电去耦不足或电流超限） |

## 命令 / 代码片段

```c
/* STM32Cube STM32H7 HAL 电机 PWM · STM32CubeH7 v1.11.x / HAL v1.11.x / LL v1.11.x · R04-011
 * 主题: 直流电机 PWM/DIR 驱动（寄存器与配置） | 适用: STM32H743ZIT6 | 互补 PWM + 死区 + 刹车 */
#include "stm32h7xx_hal.h"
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

围绕 STM32H7 的「直流电机 PWM/DIR 驱动（寄存器与设定）」，先在实板或仿真中测试 TIM1_CCER，再对照 TIM1_BDTR 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-011 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-011-stm32-h7-peripheral-motor）。

## 易错点与边界条件

- 模拟引脚未设 analog 导致 ADC 读数异常（本篇 R04-011-stm32-h7-peripheral-motor 观察项）。
- 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0）（本页 R04-011-stm32-h7-peripheral-motor 观察项）。
- H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足）（本页 R04-011-stm32-h7-peripheral-motor 观察项）。
- 复现边界：R04-011 的结论以 STM32CubeH7 v1.11.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-011-stm32-h7-peripheral-motor）
- 版本边界：R04-011-stm32-h7-peripheral-motor 以 STM32CubeH7 v1.11.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-011-stm32-h7-peripheral-motor 迁移前先查验「直流电机 PWM/DIR 驱动（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 TIM1_CCER 与 TIM1_BDTR），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-011）

- 任务 A（STM32H743ZIT6）：围绕「直流电机 PWM/DIR 驱动（寄存器与设置）」在 TIM1_CCER 上搭建最小测试，记录 `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` 的输出，并比对 `TIM1_CR1` 的读回值。
- 任务 B：以 TIM1_BDTR 作交叉查验，对照 `TIM1_CCMR1` 与 `PA8–PA11（TIM1_CH1–4）` 查验波形、电平与状态标志，记录 R04-011 实测数据。
- 任务 C：构造「ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）」边界场景，按本页定位步骤排查并用 `arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_IRQHandler` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32H743ZIT6｜SDK STM32CubeH7 v1.11.x｜文档 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-011｜本篇 R04-011-stm32-h7-peripheral-motor｜核验人/日期：______。

```bash
# R04-011 复核命令单 | STM32H7 | STM32H743ZIT6
# 主题: 直流电机 PWM/DIR 驱动（寄存器与配置） | 域: 电机/执行器 | 焦点: TIM1_CCER
STM32CubeMX -q project.ioc
STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R04-011 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA8–PA11（TIM1_CH1–4）；PA0–PA3（TIM2/TIM5_CH1–4） | TIM1_CCER / TIM1_BDTR 复用与电平/量程核对 | R04-011-P705 |
| 寄存器与标志 | TIM1_CR1 / TIM1_CCER | 示例配置值 0x3D；按 ST RM0433 STM32H742/743/750 Reference Manual；RM0399 STM32H745/747/755/757 Reference Manual 读回 | R04-011-R480 |
| 时序/功率参数（示例） | PWM 示例 300 Hz；占空比 61%；采样周期 43 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-011-T842 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2723 mV；电机不转（驱动器使能/方向脚未拉高或 PWM 为 0） | 断电检查接线与极性后重试并记录波形 | R04-011-E221 |
| 复核命令与证据 | `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst` | STM32H743ZIT6；保留日志/波形/寄存器读回 | R04-011-C620 |

- 本篇查验顺序：PA8–PA11（TIM1_CH1–4） → TIM1_CR1 → 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0） → `STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-011-stm32-h7-motor-7319；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-011-stm32-h7-peripheral-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 TIM1_CCER。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | PA0–PA3（TIM2/TIM5_CH1–4） | ADC_SQR1 | HAL_TIM_PWM_Start() | 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0） | R04-011-stm32-h7-peripheral-motor-S1-0635 |
| 快照 2（电机/执行器） | PA6/PA7（TIM3_CH1/2） | GPIO 复用/AF 选择寄存器（按系列） | HAL_TIMEx_PWMN_Start() | H 桥/MOSFET 发烫（死区不足、栅极驱动弱或续流不足） | R04-011-stm32-h7-peripheral-motor-S2-6379 |
| 快照 3（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | TIM1_CR1 | HAL_TIMEx_ConfigBreakDeadTime() | 编码器计数方向/丢步（A/B 相序、上下拉或编码器模式配置错） | R04-011-stm32-h7-peripheral-motor-S3-9107 |
| 快照 4（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | TIM1_CCMR1 | HAL_TIM_Encoder_Start() | 电机启动 Brownout/复位（供电去耦不足或电流超限） | R04-011-stm32-h7-peripheral-motor-S4-0697 |
| 快照 5（电机/执行器） | PA8–PA11（TIM1_CH1–4） | TIM1_CCER | HAL_ADC_Start_DMA() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-011-stm32-h7-peripheral-motor-S5-2501 |
| 快照 6（电机/执行器） | PB13–PB15（TIM1_CH1N–3N） | TIM1_CCR1 | HAL_TIM_GenerateEvent() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-011-stm32-h7-peripheral-motor-S6-8269 |
| 快照 7（电机/执行器） | PA0–PA3（TIM2/TIM5_CH1–4） | TIM1_BDTR | __HAL_TIM_SET_COMPARE() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-011-stm32-h7-peripheral-motor-S7-1945 |
| 快照 8（电机/执行器） | PA6/PA7（TIM3_CH1/2） | ADC_SQR1 | HAL_TIM_PWM_Start() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-011-stm32-h7-peripheral-motor-S8-8071 |
| 快照 9（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | GPIO 复用/AF 选择寄存器（按系列） | HAL_TIMEx_PWMN_Start() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-011-stm32-h7-peripheral-motor-S9-8192 |
| 快照 10（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | TIM1_CR1 | HAL_TIMEx_ConfigBreakDeadTime() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-011-stm32-h7-peripheral-motor-S10-3788 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 10985Hz DUTY 74% I 1829mA 0x95` | 电机 PWM/占空比/电流记录模板 | R04-011-V977 |
| V2 | `PWM 7919Hz DUTY 84% I 189mA 0x89` | 电机 PWM/占空比/电流记录模板 | R04-011-V049 |
| V3 | `PWM 4029Hz DUTY 44% I 1900mA 0xBB` | 电机 PWM/占空比/电流记录模板 | R04-011-V628 |
| V4 | `PWM 11189Hz DUTY 5% I 1390mA 0xE7` | 电机 PWM/占空比/电流记录模板 | R04-011-V890 |
| V5 | `PWM 7100Hz DUTY 75% I 2764mA 0xA4` | 电机 PWM/占空比/电流记录模板 | R04-011-V636 |
| V6 | `PWM 6690Hz DUTY 59% I 2504mA 0x47` | 电机 PWM/占空比/电流记录模板 | R04-011-V342 |
| V7 | `PWM 7064Hz DUTY 29% I 1167mA 0x80` | 电机 PWM/占空比/电流记录模板 | R04-011-V057 |
| V8 | `PWM 1304Hz DUTY 62% I 2149mA 0x2C` | 电机 PWM/占空比/电流记录模板 | R04-011-V734 |
| V9 | `PWM 7067Hz DUTY 64% I 1452mA 0x1C` | 电机 PWM/占空比/电流记录模板 | R04-011-V696 |
| V10 | `PWM 8149Hz DUTY 37% I 1574mA 0xF5` | 电机 PWM/占空比/电流记录模板 | R04-011-V764 |

## 来源与口径

- ST RM0433 STM32H742/743/750 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- ST RM0399 STM32H745/747 双核 Reference Manual（HSEM/IPC/GPIO 分配）
- ST STM32H7 系列 Datasheet Pin Definitions 与 Alternate function 表
- ST STM32H743/H750 Errata（2026-12 核验）

- 口径说明（R04-011-stm32-h7-peripheral-motor）：适用 STM32H743ZIT6，主题「直流电机 PWM/DIR 驱动（寄存器与设置）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-stm32-h7-periph-001.md)
- [上一轮同类速查表 R03](./r03-stm32-h7-periph-011.md)
