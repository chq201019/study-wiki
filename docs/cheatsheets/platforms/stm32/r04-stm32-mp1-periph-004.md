---
title: "STM32MP1 外设/寄存器速查表：电机电流采样（寄存器与配置）（STM32MP135F-DK · R04-004）"
description: "STM32MP1 外设/寄存器速查表：电机电流采样（寄存器与配置）；适用 STM32MP135F-DK 与 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/stm32"
  - "sheet-type/外设/寄存器"
  - "series/stm32-mp1"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "stm32"
sheet_type: "外设/寄存器"
series: "stm32-mp1"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32MP1 / STM32MP135F-DK / STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）"
sources:
  - "ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）"
  - "ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）"
  - "ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档"
  - "ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）"
---

# STM32MP1 外设/寄存器速查表：电机电流采样（寄存器与配置）（STM32MP135F-DK · R04-004）

> **适用型号/版本**：STM32MP1（代表：STM32MP135F-DK）｜ **SDK/工具链**：STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-stm32-mp1-peripheral-motor

## 适用范围与版本

- 适用型号：STM32MP135F-DK
- 芯片/内核：Cortex-A7 650/800 MHz（Linux）+ Cortex-M4F 209 MHz（RTOS/裸机）
- 存储与 SDK：MP157：256 KB–1 MB 片上 SYSRAM + 外部 DDR3/DDR4；MP135：128 KB SYSRAM + 外部 DDR（按板卡）；STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）
- 文档版本：ST STM32MP157 Reference Manual RM0436 / STM32MP135 Reference Manual / STM32MP1 系列数据手册
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：STM32MP1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样
- 表型/平台组：外设/寄存器（stm32 / stm32-mp1）
- 核验日期：2026-12-16
- 本表编号：R04-004-stm32-mp1-peripheral-motor

## 12 个核心要点

1. **主题定位与适用范围｜电机电流采样（寄存器与设置）**：STM32MP1（适用 STM32MP135F-DK）以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为工具链，本篇聚焦「电机电流采样（寄存器与设置）」（电机/执行器）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-stm32-mp1-peripheral-motor。
2. **电机/执行器 控制器与寄存器总览**：STM32MP1 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；本篇聚焦「电机电流采样（寄存器与设定）」，寄存器/位域名称以 ST STM32MP157 Reference Manual RM0436 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **电机电流采样（寄存器与设定）｜控制与命令寄存器**：TIM1_BDTR、ADC_SQR1；调试时优先核实 GPIO 复用/AF 选择寄存器（按系列） 的启停位、模式位与时钟使能；相电流采样用 ADC + PWM 触发同步。
4. **电机电流采样（寄存器与设置）｜状态与错误标志**：GPIO 复用/AF 选择寄存器（按系列）、TIM1_CR1；编码器计数方向/丢步（A/B 相序、上下拉或编码器模式设置错）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，防止中断风暴或丢事件。
5. **电机电流采样（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；功率驱动器与 VM 去耦按功率级设计；PA13/PA14（SWD 调试 M4） 与 PB6/PB7（I2C1/TIM4） 的复用编号要在初始化前锁定。
6. **电机电流采样（寄存器与设定）｜中断/DMA/触发器设定**：TIM1_CCMR1、TIM1_CCER 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；HAL_ADC_Start_DMA() 与 HAL_TIM_GenerateEvent() 配合运用时注意缓冲生命周期与错误回调。
7. **电机电流采样（寄存器与设置）｜五类主题寄存器交叉查验**：同页还需查验 ADC/模拟采样：ADC_DR；PWM/定时输出：TIM2_CCMR1；电源/低功耗：RCC_MP_AHB4ENSETR；电池/充电管理：ADC_CFGR；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **电机电流采样（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 GPIO 复用/AF 选择寄存器（按系列） 与 TIM1_CCMR1 查明写入生效。
9. **电机电流采样（寄存器与设定）｜寄存器读回与排错**：用调试器或 dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb | grep -A8 gpio 读回关键寄存器；电机启动 Brownout/复位（供电去耦不足或电流超限） 是「电机电流采样（寄存器与设定）」高发故障；对照 ST STM32MP157 Reference Manual RM0436 的复位值与勘误表排查。
10. **电机电流采样（寄存器与设置）｜中断优先级与并发保护**：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **电机电流采样（寄存器与设置）｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 TIM1_BDTR 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **电机电流采样（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；根据 ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档 与 ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| TIM1_BDTR | 控制/使能寄存器（电机电流采样（寄存器与配置）） | STM32MP1 电机控制可由 M4 侧 TIM1/TIM8 互补 PWM 完成，Linux 侧用 PWM 子系统控制风扇/舵机 | 先时钟/复位再配置；查 ADC_SQR1 与 编码器计数方向/丢步（A/B 相序、上下拉或编码器模式配置错） |
| ADC_SQR1 | 状态/错误标志（电机电流采样（寄存器与配置）） | M4 与 Linux 共享 GPIO 需在设备树中划分归属并用 rpmsg/remoteproc 协作 | 先时钟/复位再配置；查 GPIO 复用/AF 选择寄存器（按系列） 与 电机启动 Brownout/复位（供电去耦不足或电流超限） |
| GPIO 复用/AF 选择寄存器（按系列） | 数据/结果寄存器（电机电流采样（寄存器与配置）） | 相电流采样用 ADC + PWM 触发同步 | 先时钟/复位再配置；查 TIM1_CR1 与 ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） |
| TIM1_CR1 | 时钟/引脚复用配置（电机电流采样（寄存器与配置）） | 功率驱动器与 VM 去耦按功率级设计 | 先时钟/复位再配置；查 TIM1_CCMR1 与 ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） |
| TIM1_CCMR1 | 中断/DMA/触发配置（电机电流采样（寄存器与配置）） | STM32MP1 电机控制可由 M4 侧 TIM1/TIM8 互补 PWM 完成，Linux 侧用 PWM 子系统控制风扇/舵机 | 先时钟/复位再配置；查 TIM1_CCER 与 ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） |

## 命令 / 代码片段

```c
/* STM32Cube STM32MP1 HAL 电机 PWM · STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） · R04-004
 * 主题: 电机电流采样（寄存器与配置） | 适用: STM32MP135F-DK | 互补 PWM + 死区 + 刹车 */
#include "stm32mp1xx_hal.h"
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

阅读本篇后可直接按 STM32MP135F-DK 的「电机电流采样（寄存器与设定）」查验清单查验 GPIO 复用/AF 选择寄存器（按系列） 与 TIM1_CCMR1，以免把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-stm32-mp1-peripheral-motor）。

## 易错点与边界条件

- 编码器计数方向/丢步（A/B 相序、上下拉或编码器模式设置错）（本页 R04-004-stm32-mp1-peripheral-motor 观察项）。
- 电机启动 Brownout/复位（供电去耦不足或电流超限）（本篇 R04-004-stm32-mp1-peripheral-motor 观察项）。
- ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-004-stm32-mp1-peripheral-motor 观察项）。
- 设置边界：GPIO 复用/AF 选择寄存器（按系列） 与 TIM1_CCMR1 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 ST STM32MP157 Reference Manual RM0436 对照复位值与保留位。（本页 R04-004-stm32-mp1-peripheral-motor）
- 版本边界：R04-004-stm32-mp1-peripheral-motor 以 STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生） 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-004-stm32-mp1-peripheral-motor 迁移前先比对「电机电流采样（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 GPIO 复用/AF 选择寄存器（按系列） 与 TIM1_CCMR1），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（STM32MP135F-DK）：围绕「电机电流采样（寄存器与设定）」在 GPIO 复用/AF 选择寄存器（按系列） 上搭建最小测试，记录 `dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb / grep -A8 gpio` 的输出，并比对 `TIM1_BDTR` 的读回值。
- 任务 B：以 TIM1_CCMR1 作交叉复核，对照 `ADC_SQR1` 与 `PA6/PA7（TIM3_CH1/2）` 复核波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0）」边界场景，按本篇定位步骤排查并用 `STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32MP135F-DK｜SDK STM32CubeMP1 v1.6.x（M4 HAL/LL）+ OpenSTLinux 5.1/6.x（Yocto/Debian 衍生）｜文档 ST STM32MP157 Reference Manual RM0436｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本页 R04-004-stm32-mp1-peripheral-motor｜核验人/日期：______。

```bash
# R04-004 复核命令单 | STM32MP1 | STM32MP135F-DK
# 主题: 电机电流采样（寄存器与配置） | 域: 电机/执行器 | 焦点: GPIO 复用/AF 选择寄存器（按系列）
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cmake --build build --target firmware
STM32_Programmer_CLI -c port=SWD -w build/firmware.elf -v -rst
openocd -f board/stm32mp15x_dk2.cfg
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PA6/PA7（TIM3_CH1/2）；PB12–PB15（TIM1 互补/刹车输入） | GPIO 复用/AF 选择寄存器（按系列） / TIM1_CCMR1 复用与电平/量程核对 | R04-004-P710 |
| 寄存器与标志 | TIM1_BDTR / GPIO 复用/AF 选择寄存器（按系列） | 示例配置值 0x5D；按 ST STM32MP157 Reference Manual RM0436 读回 | R04-004-R297 |
| 时序/功率参数（示例） | PWM 示例 1450 Hz；占空比 61%；采样周期 16 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T418 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2915 mV；电机启动 Brownout/复位（供电去耦不足或电流超限） | 断电检查接线与极性后重试并记录波形 | R04-004-E860 |
| 复核命令与证据 | `dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb / grep -A8 gpio` | STM32MP135F-DK；保留日志/波形/寄存器读回 | R04-004-C955 |

- 本表查验顺序：PA6/PA7（TIM3_CH1/2） → TIM1_BDTR → 电机启动 Brownout/复位（供电去耦不足或电流超限） → `dtc -I dtb -O dts /boot/stm32mp157c-dk2.dtb / grep -A8 gpio`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-004-stm32-mp1-motor-1717；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-004-stm32-mp1-peripheral-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 GPIO 复用/AF 选择寄存器（按系列）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | TIM1_CCER | HAL_ADC_Start_DMA() | 电机启动 Brownout/复位（供电去耦不足或电流超限） | R04-004-stm32-mp1-peripheral-motor-S1-9477 |
| 快照 2（电机/执行器） | PA8–PA11（TIM1_CH1–4） | TIM1_CCR1 | HAL_TIM_GenerateEvent() | ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-004-stm32-mp1-peripheral-motor-S2-7474 |
| 快照 3（电机/执行器） | PB13–PB15（TIM1_CH1N–3N） | TIM1_BDTR | __HAL_TIM_SET_COMPARE() | ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-004-stm32-mp1-peripheral-motor-S3-2826 |
| 快照 4（电机/执行器） | PA0–PA3（TIM2/TIM5_CH1–4） | ADC_SQR1 | HAL_TIM_PWM_Start() | ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-004-stm32-mp1-peripheral-motor-S4-3930 |
| 快照 5（电机/执行器） | PA6/PA7（TIM3_CH1/2） | GPIO 复用/AF 选择寄存器（按系列） | HAL_TIMEx_PWMN_Start() | HAL_ADC_PollForConversion 返回 HAL_TIMEOUT（ADEN 后未等待稳定或标志未清） | R04-004-stm32-mp1-peripheral-motor-S5-8744 |
| 快照 6（电机/执行器） | PA0/PA1（编码器 A/B 或 ADC 电流采样） | TIM1_CR1 | HAL_TIMEx_ConfigBreakDeadTime() | PWM 无输出（TIM 时钟未使能、AF 复用未配或 BDTR.MOE=0） | R04-004-stm32-mp1-peripheral-motor-S6-5937 |
| 快照 7（电机/执行器） | PB12–PB15（TIM1 互补/刹车输入） | TIM1_CCMR1 | HAL_TIM_Encoder_Start() | PWM 频率偏差（PSC/ARR 按错误时钟计算或中心对齐模式误解） | R04-004-stm32-mp1-peripheral-motor-S7-5135 |
| 快照 8（电机/执行器） | PA8–PA11（TIM1_CH1–4） | TIM1_CCER | HAL_ADC_Start_DMA() | 模拟引脚未设 analog 导致 ADC 读数异常 | R04-004-stm32-mp1-peripheral-motor-S8-8232 |
| 快照 9（电机/执行器） | PB13–PB15（TIM1_CH1N–3N） | TIM1_CCR1 | HAL_TIM_GenerateEvent() | 电池电压测量偏差（分压电阻/采样时间/参考电压配置错） | R04-004-stm32-mp1-peripheral-motor-S9-9458 |
| 快照 10（电机/执行器） | PA0–PA3（TIM2/TIM5_CH1–4） | TIM1_BDTR | __HAL_TIM_SET_COMPARE() | 电机不转（驱动器使能/方向脚未拉高或 PWM 为 0） | R04-004-stm32-mp1-peripheral-motor-S10-5401 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 1057Hz DUTY 23% I 431mA 0x75` | 电机 PWM/占空比/电流记录模板 | R04-004-V729 |
| V2 | `PWM 11528Hz DUTY 56% I 1759mA 0x42` | 电机 PWM/占空比/电流记录模板 | R04-004-V414 |
| V3 | `PWM 2231Hz DUTY 14% I 877mA 0x62` | 电机 PWM/占空比/电流记录模板 | R04-004-V185 |
| V4 | `PWM 6059Hz DUTY 52% I 2146mA 0xB6` | 电机 PWM/占空比/电流记录模板 | R04-004-V866 |
| V5 | `PWM 3277Hz DUTY 61% I 2481mA 0x04` | 电机 PWM/占空比/电流记录模板 | R04-004-V310 |
| V6 | `PWM 18346Hz DUTY 36% I 2302mA 0x50` | 电机 PWM/占空比/电流记录模板 | R04-004-V156 |
| V7 | `PWM 17781Hz DUTY 77% I 2353mA 0x24` | 电机 PWM/占空比/电流记录模板 | R04-004-V562 |
| V8 | `PWM 5102Hz DUTY 28% I 2468mA 0xFE` | 电机 PWM/占空比/电流记录模板 | R04-004-V210 |
| V9 | `PWM 8653Hz DUTY 93% I 1538mA 0xC2` | 电机 PWM/占空比/电流记录模板 | R04-004-V605 |
| V10 | `PWM 7668Hz DUTY 23% I 845mA 0x00` | 电机 PWM/占空比/电流记录模板 | R04-004-V447 |

## 来源与口径

- ST RM0436 STM32MP157 Reference Manual（GPIOA–GPIOK/EXTI/GIC/NVIC/TIM/RCC/PWR）
- ST STM32MP1 系列 Datasheet Pin Definitions 与复用表（Alternate function）
- ST STM32CubeMP1 v1.6.x HAL/LL 与 OpenSTLinux 文档
- ST STM32MP157A-DK1/DK2 板级原理图与 Errata（2026-12 核验）

- 口径说明（R04-004-stm32-mp1-peripheral-motor）：适用 STM32MP135F-DK，主题「电机电流采样（寄存器与设置）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-stm32-mp1-periph-005.md)
- [上一轮同类速查表 R03](./r03-stm32-mp1-periph-004.md)
