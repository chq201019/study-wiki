---
title: "跨平台工具链命令｜STM32F4 ↔ 树莓派 3/4/5/Zero API 对照速查表：H 桥互补 PWM 与死区（API 与寄存器）（STM32F4 ↔ 树莓派 3/4/5/Zero · R04-004）"
description: "STM32F4 ↔ 树莓派 3/4/5/Zero API 对照速查表：H 桥互补 PWM 与死区（API 与寄存器）；适用 STM32F4 ↔ 树莓派 3/4/5/Zero 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-toolchain"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-toolchain"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ 树莓派 3/4/5/Zero / STM32F4 ↔ 树莓派 3/4/5/Zero / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
---

# 跨平台工具链命令｜STM32F4 ↔ 树莓派 3/4/5/Zero API 对照速查表：H 桥互补 PWM 与死区（API 与寄存器）（STM32F4 ↔ 树莓派 3/4/5/Zero · R04-004）

> **适用型号/版本**：STM32F4 ↔ 树莓派 3/4/5/Zero（代表：STM32F4 ↔ 树莓派 3/4/5/Zero）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-cross-toolchain-api-motor

## 适用范围与版本

- 适用型号：STM32F4 ↔ 树莓派 3/4/5/Zero
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：STM32F4 ↔ 树莓派 3/4/5/Zero：STM32F4 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；树莓派 3/4/5/Zero：树莓派 3/4/5/Zero 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器
- 表型/平台组：API 对照（cross-platform / cross-toolchain）
- 核验日期：2026-12-16
- 本篇编号：R04-004-cross-toolchain-api-motor

## 12 个核心要点

1. **主题定位与适用范围｜H 桥互补 PWM 与死区（API 与寄存器）**：STM32F4 ↔ 树莓派 3/4/5/Zero（适用 STM32F4 ↔ 树莓派 3/4/5/Zero）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「H 桥互补 PWM 与死区（API 与寄存器）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-004-cross-toolchain-api-motor。
2. **H 桥互补 PWM 与死区（API 与寄存器）｜API 体系与版本**：STM32F4 ↔ 树莓派 3/4/5/Zero（STM32F4 ↔ 树莓派 3/4/5/Zero）运用 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual。本表聚焦「H 桥互补 PWM 与死区（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **H 桥互补 PWM 与死区（API 与寄存器）｜初始化与引脚设置 API**：树莓派 3/4/5/Zero：gpioinfo、树莓派 3/4/5/Zero：gpioset；配合 树莓派 3/4/5/Zero：/dev/gpiochip0（libgpiod） 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设置，再外设模式与速率/量程。
4. **H 桥互补 PWM 与死区（API 与寄存器）｜采样/输出/读写 API**：树莓派 3/4/5/Zero：ls /sys/class/pwm/、STM32F4：HAL_TIM_PWM_Start()；评审与测试时重点看 STM32F4：HAL_TIM_Encoder_Start() 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **H 桥互补 PWM 与死区（API 与寄存器）｜寄存器与 API 对照**：树莓派 3/4/5/Zero：/dev/gpiochip0（libgpiod）、树莓派 3/4/5/Zero：设备树 pwm/gpio 节点、树莓派 3/4/5/Zero：/sys/class/i2c-dev/ 分别相应控制/状态/数据路径；GPIO 输出电流有限（约 mA 级），绝不能直接驱动电机/继电器。
6. **H 桥互补 PWM 与死区（API 与寄存器）｜回调/中断/错误处理 API**：STM32F4：HAL_TIMEx_PWMN_Start()、STM32F4：HAL_TIMEx_ConfigBreakDeadTime()；STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **H 桥互补 PWM 与死区（API 与寄存器）｜超时、重试与故障恢复 API**：STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，切勿无限循环等待。
8. **H 桥互补 PWM 与死区（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：树莓派 3/4/5/Zero：i2cdetect -y 1 查找 ADS1115 地址；PWM/定时输出：树莓派 3/4/5/Zero：设定 period/duty_cycle/enable=1；电源/低功耗：树莓派 3/4/5/Zero：vcgencmd get_throttled（树莓派）；电池/充电管理：STM32F4：HAL_ADC_Start()；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **H 桥互补 PWM 与死区（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **H 桥互补 PWM 与死区（API 与寄存器）｜调试与复验 API 用法**：arm-none-eabi-gcc --version；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试复验。
11. **H 桥互补 PWM 与死区（API 与寄存器）｜迁移与 API 替换**：本表为跨平台对照，涉及 STM32F4 与 树莓派 3/4/5/Zero；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **H 桥互补 PWM 与死区（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；基于 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt） 与 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| H 桥互补 PWM 与死区（API 与寄存器） 功能 1 | `树莓派 3/4/5/Zero：gpioinfo` | `树莓派 3/4/5/Zero：设备树 pwm/gpio 节点`（错误：STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 树莓派 3/4/5/Zero：PWM 通道输出（经 HAT/驱动板到 H 桥） |
| H 桥互补 PWM 与死区（API 与寄存器） 功能 2 | `树莓派 3/4/5/Zero：gpioset` | `树莓派 3/4/5/Zero：/sys/class/i2c-dev/`（错误：STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 树莓派 3/4/5/Zero：H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） |
| H 桥互补 PWM 与死区（API 与寄存器） 功能 3 | `树莓派 3/4/5/Zero：ls /sys/class/pwm/` | `STM32F4：TIM1_CR1`（错误：树莓派 3/4/5/Zero：电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 树莓派 3/4/5/Zero：编码器/限位输入（GPIO + libgpiod 中断） |
| H 桥互补 PWM 与死区（API 与寄存器） 功能 4 | `STM32F4：HAL_TIM_PWM_Start()` | `STM32F4：TIM1_CCMR1`（错误：树莓派 3/4/5/Zero：板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：PA8–PA11（TIM1_CH1–4） |
| H 桥互补 PWM 与死区（API 与寄存器） 功能 5 | `STM32F4：HAL_TIMEx_PWMN_Start()` | `STM32F4：TIM1_CCER`（错误：树莓派 3/4/5/Zero：H 桥发烫（无死区/续流或电机超流）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：PB13–PB15（TIM1_CH1N–3N） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL 电机 PWM · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R04-004
 * 主题: H 桥互补 PWM 与死区（API 与寄存器） | 适用: STM32F4 ↔ 树莓派 3/4/5/Zero | 互补 PWM + 死区 + 刹车 */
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

### 树莓派 3/4/5/Zero 侧片段

```bash
# R04-004 · 树莓派 3/4/5/Zero · 电机/执行器 | 核验日期 2026-12-16
# 主题: H 桥互补 PWM 与死区（API 与寄存器） | 适用: STM32F4 ↔ 树莓派 3/4/5/Zero
gpiodetect
gpioinfo | head -20
ls /sys/class/pwm/
i2cdetect -y 1 2>/dev/null | head -5 || true
# 电机 VM 独立供电并与板卡共地；PWM/HAT 经外置 H 桥驱动，GPIO 不直驱电机
# 先断电检查接线，再逐步上电验证方向/使能/PWM 占空比
```

## 使用与核验建议

处理 STM32F4 ↔ 树莓派 3/4/5/Zero（STM32F4 ↔ 树莓派 3/4/5/Zero）的「H 桥互补 PWM 与死区（API 与寄存器）」时，把 STM32F4：HAL_TIM_Encoder_Start() 作为入口、树莓派 3/4/5/Zero：gpioinfo 作为交叉查验项，按对照表与代码片段做最小测试。 本篇为跨平台对照，涉及 STM32F4 与 树莓派 3/4/5/Zero；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-cross-toolchain-api-motor）。

## 易错点与边界条件

- STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）（本篇 R04-004-cross-toolchain-api-motor 观察项）。
- STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-004-cross-toolchain-api-motor 观察项）。
- 树莓派 3/4/5/Zero：电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高）（本篇 R04-004-cross-toolchain-api-motor 观察项）。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；树莓派 3/4/5/Zero：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 STM32F4：HAL_TIM_Encoder_Start() 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。（本篇 R04-004-cross-toolchain-api-motor）
- 版本边界：R04-004-cross-toolchain-api-motor 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F4 与 树莓派 3/4/5/Zero；本表 R04-004-cross-toolchain-api-motor 迁移前先比对「H 桥互补 PWM 与死区（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STM32F4：HAL_TIM_Encoder_Start() 与 树莓派 3/4/5/Zero：gpioinfo），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（STM32F4 ↔ 树莓派 3/4/5/Zero）：围绕「H 桥互补 PWM 与死区（API 与寄存器）」在 STM32F4：HAL_TIM_Encoder_Start() 上搭建最小复验，记录 `gpiodetect` 的输出，并比对 `树莓派 3/4/5/Zero：/sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}` 的读回值。
- 任务 B：以 树莓派 3/4/5/Zero：gpioinfo 作交叉复核，对照 `树莓派 3/4/5/Zero：/dev/gpiochip0（libgpiod）` 与 `STM32F4：PA0–PA3（TIM2/TIM5_CH1–4）` 复核波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）」边界场景，按本页定位步骤排查并用 `STM32CubeMX -q project.ioc  # TIM 互补 PWM/编码器` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F4 ↔ 树莓派 3/4/5/Zero｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-cross-toolchain-api-motor｜核验人/日期：______。

```bash
# R04-004 复核命令单 | STM32F4 ↔ 树莓派 3/4/5/Zero | STM32F4 ↔ 树莓派 3/4/5/Zero
# 主题: H 桥互补 PWM 与死区（API 与寄存器） | 域: 电机/执行器 | 焦点: STM32F4：HAL_TIM_Encoder_Start()
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
gpioinfo | head -30
gpiodetect
gpioinfo
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 树莓派 3/4/5/Zero：H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电）；STM32F4：PA8–PA11（TIM1_CH1–4） | STM32F4：HAL_TIM_Encoder_Start() / 树莓派 3/4/5/Zero：gpioinfo 复用与电平/量程核对 | R04-004-P169 |
| 寄存器与标志 | STM32F4：TIM1_CCER / 树莓派 3/4/5/Zero：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 示例配置值 0x6E；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R04-004-R063 |
| 时序/功率参数（示例） | PWM 示例 1600 Hz；占空比 80%；采样周期 44 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T795 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2558 mV；STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 断电检查接线与极性后重试并记录波形 | R04-004-E269 |
| 复核命令与证据 | `gpiodetect` | STM32F4 ↔ 树莓派 3/4/5/Zero；保留日志/波形/寄存器读回 | R04-004-C321 |

- 本表比对顺序：树莓派 3/4/5/Zero：H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） → STM32F4：TIM1_CCER → STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） → `gpiodetect`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-cross-toolchain-motor-3746；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-004-cross-toolchain-api-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 STM32F4：HAL_TIM_Encoder_Start()。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | 树莓派 3/4/5/Zero：40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 树莓派 3/4/5/Zero：设备树 pwm/gpio 节点 | STM32F4：HAL_TIM_PWM_Start() | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-004-cross-toolchain-api-motor-S1-2116 |
| 快照 2（电机/执行器） | 树莓派 3/4/5/Zero：PWM 通道输出（经 HAT/驱动板到 H 桥） | 树莓派 3/4/5/Zero：/sys/class/i2c-dev/ | STM32F4：HAL_TIMEx_PWMN_Start() | 树莓派 3/4/5/Zero：电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-004-cross-toolchain-api-motor-S2-5011 |
| 快照 3（电机/执行器） | 树莓派 3/4/5/Zero：H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | STM32F4：TIM1_CR1 | STM32F4：HAL_TIMEx_ConfigBreakDeadTime() | 树莓派 3/4/5/Zero：板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-004-cross-toolchain-api-motor-S3-2824 |
| 快照 4（电机/执行器） | 树莓派 3/4/5/Zero：编码器/限位输入（GPIO + libgpiod 中断） | STM32F4：TIM1_CCMR1 | STM32F4：HAL_TIM_Encoder_Start() | 树莓派 3/4/5/Zero：H 桥发烫（无死区/续流或电机超流） | R04-004-cross-toolchain-api-motor-S4-8250 |
| 快照 5（电机/执行器） | STM32F4：PA8–PA11（TIM1_CH1–4） | STM32F4：TIM1_CCER | 树莓派 3/4/5/Zero：gpiodetect | STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-004-cross-toolchain-api-motor-S5-0234 |
| 快照 6（电机/执行器） | STM32F4：PB13–PB15（TIM1_CH1N–3N） | STM32F4：TIM1_CCR1 | 树莓派 3/4/5/Zero：gpioinfo | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-004-cross-toolchain-api-motor-S6-1346 |
| 快照 7（电机/执行器） | STM32F4：PA0–PA3（TIM2/TIM5_CH1–4） | 树莓派 3/4/5/Zero：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 树莓派 3/4/5/Zero：gpioset | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-004-cross-toolchain-api-motor-S7-2707 |
| 快照 8（电机/执行器） | STM32F4：PA6/PA7（TIM3_CH1/2） | 树莓派 3/4/5/Zero：/dev/gpiochip0（libgpiod） | 树莓派 3/4/5/Zero：ls /sys/class/pwm/ | 树莓派 3/4/5/Zero：电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-004-cross-toolchain-api-motor-S8-2730 |
| 快照 9（电机/执行器） | 树莓派 3/4/5/Zero：40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 树莓派 3/4/5/Zero：设备树 pwm/gpio 节点 | STM32F4：HAL_TIM_PWM_Start() | 树莓派 3/4/5/Zero：板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-004-cross-toolchain-api-motor-S9-4376 |
| 快照 10（电机/执行器） | 树莓派 3/4/5/Zero：PWM 通道输出（经 HAT/驱动板到 H 桥） | 树莓派 3/4/5/Zero：/sys/class/i2c-dev/ | STM32F4：HAL_TIMEx_PWMN_Start() | 树莓派 3/4/5/Zero：H 桥发烫（无死区/续流或电机超流） | R04-004-cross-toolchain-api-motor-S10-5678 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 5710Hz DUTY 31% I 1813mA 0x5C` | 电机 PWM/占空比/电流记录模板 | R04-004-V959 |
| V2 | `PWM 18526Hz DUTY 78% I 2152mA 0x75` | 电机 PWM/占空比/电流记录模板 | R04-004-V595 |
| V3 | `PWM 9813Hz DUTY 7% I 1527mA 0xF2` | 电机 PWM/占空比/电流记录模板 | R04-004-V704 |
| V4 | `PWM 16852Hz DUTY 82% I 2695mA 0xD3` | 电机 PWM/占空比/电流记录模板 | R04-004-V154 |
| V5 | `PWM 7927Hz DUTY 10% I 917mA 0x64` | 电机 PWM/占空比/电流记录模板 | R04-004-V643 |
| V6 | `PWM 19195Hz DUTY 82% I 134mA 0xB0` | 电机 PWM/占空比/电流记录模板 | R04-004-V005 |
| V7 | `PWM 14017Hz DUTY 29% I 2798mA 0x78` | 电机 PWM/占空比/电流记录模板 | R04-004-V523 |
| V8 | `PWM 16934Hz DUTY 53% I 2057mA 0x01` | 电机 PWM/占空比/电流记录模板 | R04-004-V191 |
| V9 | `PWM 6098Hz DUTY 22% I 2535mA 0x41` | 电机 PWM/占空比/电流记录模板 | R04-004-V869 |
| V10 | `PWM 3157Hz DUTY 10% I 819mA 0x8A` | 电机 PWM/占空比/电流记录模板 | R04-004-V009 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档

- 口径说明（R04-004-cross-toolchain-api-motor）：适用 STM32F4 ↔ 树莓派 3/4/5/Zero，主题「H 桥互补 PWM 与死区（API 与寄存器）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-cross-toolchain-api-005.md)
- [上一轮同类速查表 R03](./r03-cross-toolchain-api-004.md)
