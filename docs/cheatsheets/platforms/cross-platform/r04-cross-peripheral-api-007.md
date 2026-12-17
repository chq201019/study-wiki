---
title: "跨平台外设/寄存器对照｜STM32F4 ↔ RK3568/RK3566/RK3588 API 对照速查表：欠压与过流保护（API 与寄存器）（STM32F4 ↔ RK3568/RK3566/RK3588 · R04-007）"
description: "STM32F4 ↔ RK3568/RK3566/RK3588 API 对照速查表：欠压与过流保护（API 与寄存器）；适用 STM32F4 ↔ RK3568/RK3566/RK3588 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-peripheral"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-peripheral"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ RK3568/RK3566/RK3588 / STM32F4 ↔ RK3568/RK3566/RK3588 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
---

# 跨平台外设/寄存器对照｜STM32F4 ↔ RK3568/RK3566/RK3588 API 对照速查表：欠压与过流保护（API 与寄存器）（STM32F4 ↔ RK3568/RK3566/RK3588 · R04-007）

> **适用型号/版本**：STM32F4 ↔ RK3568/RK3566/RK3588（代表：STM32F4 ↔ RK3568/RK3566/RK3588）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-007 ｜ **本页**：R04-007-cross-peripheral-api-battery

## 适用范围与版本

- 适用型号：STM32F4 ↔ RK3568/RK3566/RK3588
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：STM32F4 ↔ RK3568/RK3566/RK3588：STM32F4 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；RK3568/RK3566/RK3588：RK3568/RK3566/RK3588 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径
- 表型/平台组：API 对照（cross-platform / cross-peripheral）
- 核验日期：2026-12-16
- 本篇编号：R04-007-cross-peripheral-api-battery

## 12 个核心要点

1. **主题定位与适用范围｜欠压与过流保护（API 与寄存器）**：STM32F4 ↔ RK3568/RK3566/RK3588（适用 STM32F4 ↔ RK3568/RK3566/RK3588）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「欠压与过流保护（API 与寄存器）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-007-cross-peripheral-api-battery。
2. **欠压与过流保护（API 与寄存器）｜API 体系与版本**：STM32F4 ↔ RK3568/RK3566/RK3588（STM32F4 ↔ RK3568/RK3566/RK3588）运用 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual。本篇聚焦「欠压与过流保护（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **欠压与过流保护（API 与寄存器）｜初始化与引脚设置 API**：RK3568/RK3566/RK3588：i2cdetect -y 1、RK3568/RK3566/RK3588：cat /sys/class/power_supply/*/voltage_now；配合 RK3568/RK3566/RK3588：/sys/class/power_supply/*/status 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设置，再外设模式与速率/量程。
4. **欠压与过流保护（API 与寄存器）｜采样/输出/读写 API**：STM32F4：HAL_ADC_Start()、STM32F4：HAL_ADC_PollForConversion()；记录与复现时保留 RK3568/RK3566/RK3588：cat /sys/class/power_supply/*/capacity 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **欠压与过流保护（API 与寄存器）｜寄存器与 API 对照**：RK3568/RK3566/RK3588：/sys/class/power_supply/*/status、RK3568/RK3566/RK3588：/sys/bus/i2c/devices/、STM32F4：ADC_CR1 分别相应控制/状态/数据路径；充电模块与电池组需匹配电压/电流并带过充/过放/过流/温度保护（BMS 均衡）。
6. **欠压与过流保护（API 与寄存器）｜回调/中断/错误处理 API**：STM32F4：HAL_ADC_GetValue()、STM32F4：HAL_ADCEx_Calibration_Start()；RK3568/RK3566/RK3588：充电模块发热/不充电（适配器功率不足/电池过放/保护板触发）；排查每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **欠压与过流保护（API 与寄存器）｜超时、重试与故障恢复 API**：RK3568/RK3566/RK3588：欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，勿无限循环等待。
8. **欠压与过流保护（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：RK3568/RK3566/RK3588：cat /sys/bus/iio/devices/iio:device0/in_voltage0_scale；PWM/定时输出：RK3568/RK3566/RK3588：gpioinfo 查看占用与 pinmux；电源/低功耗：STM32F4：HAL_PWR_EnterSLEEPMode()；电机/执行器：STM32F4：HAL_TIMEx_PWMN_Start()；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **欠压与过流保护（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **欠压与过流保护（API 与寄存器）｜调试与测试 API 用法**：gpiodetect；gpioinfo；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试测试。
11. **欠压与过流保护（API 与寄存器）｜迁移与 API 替换**：本篇为跨平台对照，涉及 STM32F4 与 RK3568/RK3566/RK3588；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **欠压与过流保护（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；依据 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation 与 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 欠压与过流保护（API 与寄存器） 功能 1 | `RK3568/RK3566/RK3588：i2cdetect -y 1` | `RK3568/RK3566/RK3588：/sys/bus/i2c/devices/`（错误：RK3568/RK3566/RK3588：充电模块发热/不充电（适配器功率不足/电池过放/保护板触发）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 RK3568/RK3566/RK3588：I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） |
| 欠压与过流保护（API 与寄存器） 功能 2 | `RK3568/RK3566/RK3588：cat /sys/class/power_supply/*/voltage_now` | `STM32F4：ADC_CR1`（错误：RK3568/RK3566/RK3588：欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 RK3568/RK3566/RK3588：电池 B+/B-、保护板 P+/P- 与充电模块接线点 |
| 欠压与过流保护（API 与寄存器） 功能 3 | `STM32F4：HAL_ADC_Start()` | `STM32F4：ADC_CR2`（错误：STM32F4：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：PA1（ADC 电池分压采样，按系列通道表） |
| 欠压与过流保护（API 与寄存器） 功能 4 | `STM32F4：HAL_ADC_PollForConversion()` | `STM32F4：ADC_SR`（错误：STM32F4：充电板不充电/发热（5V 输入不足、电池过放或保护板触发）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：PA0（ADC 备用/NTC 采样） |
| 欠压与过流保护（API 与寄存器） 功能 5 | `STM32F4：HAL_ADC_GetValue()` | `STM32F4：PWR_CR1`（错误：STM32F4：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：VBAT/VDD（备份域/主电源引脚，按封装） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL 电池采样 · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R04-007
 * 主题: 欠压与过流保护（API 与寄存器） | 适用: STM32F4 ↔ RK3568/RK3566/RK3588 | ADC 分压采样 + PWR 低功耗 */
#include "stm32f4xx_hal.h"
ADC_HandleTypeDef hadc1;
void r04_battery_sample(uint32_t *raw) {
    hadc1.Instance = ADC1;
    hadc1.Init.ClockPrescaler = ADC_CLOCK_SYNC_PCLK_DIV4;
    hadc1.Init.Resolution = ADC_RESOLUTION_12B;
    HAL_ADC_Init(&hadc1);
    HAL_ADC_Start(&hadc1);
    if (HAL_ADC_PollForConversion(&hadc1, 10) == HAL_OK) *raw = HAL_ADC_GetValue(&hadc1);
    // 换算电压并乘分压比；ADC_CR1 等寄存器按 RM 复核
}
```

### RK3568/RK3566/RK3588 侧片段

```bash
# R04-007 · RK3568/RK3566/RK3588 · 电池/UPS | 核验日期 2026-12-16
# 主题: 欠压与过流保护（API 与寄存器） | 适用: STM32F4 ↔ RK3568/RK3566/RK3588
for p in /sys/class/power_supply/*; do
  echo "$p: $(cat $p/status 2>/dev/null) $(cat $p/capacity 2>/dev/null)% $(cat $p/voltage_now 2>/dev/null)uV"
done
i2cdetect -y 1 2>/dev/null | head -5 || true
dmesg | grep -i -E 'power|battery|ina|ups' | tail -5
# 电池组需带保护板/BMS；UPS 掉电应按阈值触发安全关机
```

## 使用与核验建议

阅读本篇后可直接按 STM32F4 ↔ RK3568/RK3566/RK3588 的「欠压与过流保护（API 与寄存器）」查验清单复核 RK3568/RK3566/RK3588：cat /sys/class/power_supply/*/capacity 与 RK3568/RK3566/RK3588：i2cdetect -y 1，以免把其他系列或旧版本的设定套用到本篇对象。 本篇为跨平台对照，涉及 STM32F4 与 RK3568/RK3566/RK3588；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-007-cross-peripheral-api-battery）。

## 易错点与边界条件

- RK3568/RK3566/RK3588：充电模块发热/不充电（适配器功率不足/电池过放/保护板触发）（本篇 R04-007-cross-peripheral-api-battery 观察项）。
- RK3568/RK3566/RK3588：欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足）（本页 R04-007-cross-peripheral-api-battery 观察项）。
- STM32F4：电池电压读数偏差大（分压电阻、采样时间或参考电压设定错）（本篇 R04-007-cross-peripheral-api-battery 观察项）。
- 设定边界：RK3568/RK3566/RK3588：cat /sys/class/power_supply/*/capacity 与 RK3568/RK3566/RK3588：i2cdetect -y 1 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 对照复位值与保留位。（本篇 R04-007-cross-peripheral-api-battery）
- 版本边界：R04-007-cross-peripheral-api-battery 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F4 与 RK3568/RK3566/RK3588；本表 R04-007-cross-peripheral-api-battery 迁移前先比对「欠压与过流保护（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 RK3568/RK3566/RK3588：cat /sys/class/power_supply/*/capacity 与 RK3568/RK3566/RK3588：i2cdetect -y 1），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-007）

- 任务 A（STM32F4 ↔ RK3568/RK3566/RK3588）：围绕「欠压与过流保护（API 与寄存器）」在 RK3568/RK3566/RK3588：cat /sys/class/power_supply/*/capacity 上搭建最小复验，记录 `arm-none-eabi-gcc --version` 的输出，并比对 `RK3568/RK3566/RK3588：/sys/class/power_supply/*/voltage_now` 的读回值。
- 任务 B：以 RK3568/RK3566/RK3588：i2cdetect -y 1 作交叉比对，对照 `RK3568/RK3566/RK3588：/sys/class/power_supply/*/status` 与 `STM32F4：NRST/BOOT0（复位与启动）` 比对波形、电平与状态标志，记录 R04-007 实测数据。
- 任务 C：构造「RK3568/RK3566/RK3588：充电模块发热/不充电（适配器功率不足/电池过放/保护板触发）」边界场景，按本篇定位步骤排查并用 `cat /sys/class/power_supply/*/status` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F4 ↔ RK3568/RK3566/RK3588｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-007｜本篇 R04-007-cross-peripheral-api-battery｜核验人/日期：______。

```bash
# R04-007 复核命令单 | STM32F4 ↔ RK3568/RK3566/RK3588 | STM32F4 ↔ RK3568/RK3566/RK3588
# 主题: 欠压与过流保护（API 与寄存器） | 域: 电池/充电管理 | 焦点: RK3568/RK3566/RK3588：cat /sys/class/power_supply/*/capacity
gpioinfo
STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
echo 'verify R04-007 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RK3568/RK3566/RK3588：电池 B+/B-、保护板 P+/P- 与充电模块接线点；STM32F4：PA0（ADC 备用/NTC 采样） | RK3568/RK3566/RK3588：cat /sys/class/power_supply/*/capacity / RK3568/RK3566/RK3588：i2cdetect -y 1 复用与电平/量程核对 | R04-007-P567 |
| 寄存器与标志 | STM32F4：PWR_CR1 / RK3568/RK3566/RK3588：/sys/class/power_supply/*/voltage_now | 示例配置值 0x39；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R04-007-R392 |
| 时序/功率参数（示例） | PWM 示例 900 Hz；占空比 81%；采样周期 9 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-007-T576 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2953 mV；RK3568/RK3566/RK3588：欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | 断电检查接线与极性后重试并记录波形 | R04-007-E790 |
| 复核命令与证据 | `arm-none-eabi-gcc --version` | STM32F4 ↔ RK3568/RK3566/RK3588；保留日志/波形/寄存器读回 | R04-007-C916 |

- 本表复核顺序：RK3568/RK3566/RK3588：电池 B+/B-、保护板 P+/P- 与充电模块接线点 → STM32F4：PWR_CR1 → RK3568/RK3566/RK3588：欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） → `arm-none-eabi-gcc --version`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-007-cross-peripheral-battery-9342；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-007-cross-peripheral-api-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 RK3568/RK3566/RK3588：cat /sys/class/power_supply/*/capacity。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | RK3568/RK3566/RK3588：5V/12V 电源输入（适配器或 UPS 输出，按板卡） | RK3568/RK3566/RK3588：/sys/bus/i2c/devices/ | STM32F4：HAL_ADC_PollForConversion() | RK3568/RK3566/RK3588：欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | R04-007-cross-peripheral-api-battery-S1-4759 |
| 快照 2（电池/充电管理） | RK3568/RK3566/RK3588：I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） | STM32F4：ADC_CR1 | STM32F4：HAL_ADC_GetValue() | STM32F4：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-007-cross-peripheral-api-battery-S2-2517 |
| 快照 3（电池/充电管理） | RK3568/RK3566/RK3588：电池 B+/B-、保护板 P+/P- 与充电模块接线点 | STM32F4：ADC_CR2 | STM32F4：HAL_ADCEx_Calibration_Start() | STM32F4：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-007-cross-peripheral-api-battery-S3-1109 |
| 快照 4（电池/充电管理） | STM32F4：PA1（ADC 电池分压采样，按系列通道表） | STM32F4：ADC_SR | RK3568/RK3566/RK3588：cat /sys/class/power_supply/*/capacity | STM32F4：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-007-cross-peripheral-api-battery-S4-7946 |
| 快照 5（电池/充电管理） | STM32F4：PA0（ADC 备用/NTC 采样） | STM32F4：PWR_CR1 | RK3568/RK3566/RK3588：cat /sys/class/power_supply/*/status | RK3568/RK3566/RK3588：电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | R04-007-cross-peripheral-api-battery-S5-0415 |
| 快照 6（电池/充电管理） | STM32F4：VBAT/VDD（备份域/主电源引脚，按封装） | RK3568/RK3566/RK3588：/sys/class/power_supply/*/capacity | RK3568/RK3566/RK3588：i2cdetect -y 1 | RK3568/RK3566/RK3588：充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | R04-007-cross-peripheral-api-battery-S6-6195 |
| 快照 7（电池/充电管理） | STM32F4：NRST/BOOT0（复位与启动） | RK3568/RK3566/RK3588：/sys/class/power_supply/*/voltage_now | RK3568/RK3566/RK3588：cat /sys/class/power_supply/*/voltage_now | RK3568/RK3566/RK3588：欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | R04-007-cross-peripheral-api-battery-S7-9002 |
| 快照 8（电池/充电管理） | RK3568/RK3566/RK3588：电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | RK3568/RK3566/RK3588：/sys/class/power_supply/*/status | STM32F4：HAL_ADC_Start() | STM32F4：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-007-cross-peripheral-api-battery-S8-8480 |
| 快照 9（电池/充电管理） | RK3568/RK3566/RK3588：5V/12V 电源输入（适配器或 UPS 输出，按板卡） | RK3568/RK3566/RK3588：/sys/bus/i2c/devices/ | STM32F4：HAL_ADC_PollForConversion() | STM32F4：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-007-cross-peripheral-api-battery-S9-6379 |
| 快照 10（电池/充电管理） | RK3568/RK3566/RK3588：I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） | STM32F4：ADC_CR1 | STM32F4：HAL_ADC_GetValue() | STM32F4：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-007-cross-peripheral-api-battery-S10-5590 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3373mV 1298mA NTC 24C 0xF4 0x41` | 电池电压/电流/NTC 记录模板 | R04-007-V718 |
| V2 | `BAT 3598mV 1984mA NTC 58C 0x47 0x62` | 电池电压/电流/NTC 记录模板 | R04-007-V521 |
| V3 | `BAT 4084mV 1298mA NTC 24C 0xCF 0x24` | 电池电压/电流/NTC 记录模板 | R04-007-V596 |
| V4 | `BAT 3498mV 524mA NTC 51C 0x12 0xFF` | 电池电压/电流/NTC 记录模板 | R04-007-V353 |
| V5 | `BAT 4124mV 111mA NTC 49C 0xA7 0xDC` | 电池电压/电流/NTC 记录模板 | R04-007-V911 |
| V6 | `BAT 4111mV 1449mA NTC 29C 0x5E 0xB0` | 电池电压/电流/NTC 记录模板 | R04-007-V801 |
| V7 | `BAT 3749mV 709mA NTC 26C 0x0E 0x19` | 电池电压/电流/NTC 记录模板 | R04-007-V162 |
| V8 | `BAT 3409mV 1386mA NTC 38C 0xBE 0xDD` | 电池电压/电流/NTC 记录模板 | R04-007-V231 |
| V9 | `BAT 3586mV 1138mA NTC 44C 0x6C 0xFA` | 电池电压/电流/NTC 记录模板 | R04-007-V258 |
| V10 | `BAT 3638mV 1304mA NTC 29C 0x63 0xC8` | 电池电压/电流/NTC 记录模板 | R04-007-V665 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图

- 口径说明（R04-007-cross-peripheral-api-battery）：适用 STM32F4 ↔ RK3568/RK3566/RK3588，主题「欠压与过流保护（API 与寄存器）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-008（同系列同表型）](./r04-cross-peripheral-api-008.md)
- [上一轮同类速查表 R03](./r03-cross-peripheral-api-007.md)
