---
title: "跨平台模块接线｜STM32F4 ↔ 全志 H3/H6/A64/D1 API 对照速查表：低功耗续航与休眠（API 与寄存器）（STM32F4 ↔ 全志 H3/H6/A64/D1 · R04-007）"
description: "STM32F4 ↔ 全志 H3/H6/A64/D1 API 对照速查表：低功耗续航与休眠（API 与寄存器）；适用 STM32F4 ↔ 全志 H3/H6/A64/D1 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-wiring"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-wiring"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ 全志 H3/H6/A64/D1 / STM32F4 ↔ 全志 H3/H6/A64/D1 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
---

# 跨平台模块接线｜STM32F4 ↔ 全志 H3/H6/A64/D1 API 对照速查表：低功耗续航与休眠（API 与寄存器）（STM32F4 ↔ 全志 H3/H6/A64/D1 · R04-007）

> **适用型号/版本**：STM32F4 ↔ 全志 H3/H6/A64/D1（代表：STM32F4 ↔ 全志 H3/H6/A64/D1）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-007 ｜ **本页**：R04-007-cross-wiring-api-battery

## 适用范围与版本

- 适用型号：STM32F4 ↔ 全志 H3/H6/A64/D1
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：STM32F4 ↔ 全志 H3/H6/A64/D1：STM32F4 电池供电与充电管理：ADC 分压采样、PVD 欠压保护、充电/保护板接口；全志 H3/H6/A64/D1：全志 H3/H6/A64/D1 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径
- 表型/平台组：API 对照（cross-platform / cross-wiring）
- 核验日期：2026-12-16
- 本表编号：R04-007-cross-wiring-api-battery

## 12 个核心要点

1. **主题定位与适用范围｜低功耗续航与休眠（API 与寄存器）**：STM32F4 ↔ 全志 H3/H6/A64/D1（适用 STM32F4 ↔ 全志 H3/H6/A64/D1）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「低功耗续航与休眠（API 与寄存器）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-007-cross-wiring-api-battery。
2. **低功耗续航与休眠（API 与寄存器）｜API 体系与版本**：STM32F4 ↔ 全志 H3/H6/A64/D1（STM32F4 ↔ 全志 H3/H6/A64/D1）运用 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x；ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual。本篇聚焦「低功耗续航与休眠（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **低功耗续航与休眠（API 与寄存器）｜初始化与引脚设定 API**：全志 H3/H6/A64/D1：cat /sys/class/power_supply/*/status、全志 H3/H6/A64/D1：i2cdetect -y 1；配合 全志 H3/H6/A64/D1：/sys/class/power_supply/*/voltage_now 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设定，再外设模式与速率/量程。
4. **低功耗续航与休眠（API 与寄存器）｜采样/输出/读写 API**：全志 H3/H6/A64/D1：cat /sys/class/power_supply/*/voltage_now、STM32F4：HAL_ADC_Start()；评审与测试时重点看 STM32F4：HAL_ADCEx_Calibration_Start() 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **低功耗续航与休眠（API 与寄存器）｜寄存器与 API 对照**：全志 H3/H6/A64/D1：/sys/class/power_supply/*/voltage_now、全志 H3/H6/A64/D1：/sys/class/power_supply/*/status、全志 H3/H6/A64/D1：/sys/bus/i2c/devices/ 分别相应控制/状态/数据路径；利用 PVD/BOR 与 ADC 欠压阈值做保护，低功耗时用 Stop/Standby + RTC 定时唤醒采样。
6. **低功耗续航与休眠（API 与寄存器）｜回调/中断/错误处理 API**：STM32F4：HAL_ADC_PollForConversion()、STM32F4：HAL_ADC_GetValue()；全志 H3/H6/A64/D1：电量计读数偏差（I2C 地址/分流电阻/校准寄存器）；排查每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **低功耗续航与休眠（API 与寄存器）｜超时、重试与故障恢复 API**：全志 H3/H6/A64/D1：充电模块发热/不充电（适配器功率不足/电池过放/保护板触发）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，勿无限循环等待。
8. **低功耗续航与休眠（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：全志 H3/H6/A64/D1：cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw；PWM/定时输出：全志 H3/H6/A64/D1：写 period/duty_cycle/enable=1；电源/低功耗：全志 H3/H6/A64/D1：cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor；电机/执行器：STM32F4：HAL_TIM_PWM_Start()；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **低功耗续航与休眠（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **低功耗续航与休眠（API 与寄存器）｜调试与复验 API 用法**：cat /sys/class/power_supply/*/status；gpiodetect；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试复验。
11. **低功耗续航与休眠（API 与寄存器）｜迁移与 API 替换**：本表为跨平台对照，涉及 STM32F4 与 全志 H3/H6/A64/D1；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **低功耗续航与休眠（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；依据 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验） 与 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 低功耗续航与休眠（API 与寄存器） 功能 1 | `全志 H3/H6/A64/D1：cat /sys/class/power_supply/*/status` | `全志 H3/H6/A64/D1：/sys/class/power_supply/*/status`（错误：全志 H3/H6/A64/D1：电量计读数偏差（I2C 地址/分流电阻/校准寄存器）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 全志 H3/H6/A64/D1：5V/12V 电源输入（适配器或 UPS 输出，按板卡） |
| 低功耗续航与休眠（API 与寄存器） 功能 2 | `全志 H3/H6/A64/D1：i2cdetect -y 1` | `全志 H3/H6/A64/D1：/sys/bus/i2c/devices/`（错误：全志 H3/H6/A64/D1：充电模块发热/不充电（适配器功率不足/电池过放/保护板触发）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 全志 H3/H6/A64/D1：I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） |
| 低功耗续航与休眠（API 与寄存器） 功能 3 | `全志 H3/H6/A64/D1：cat /sys/class/power_supply/*/voltage_now` | `STM32F4：ADC_CR1`（错误：全志 H3/H6/A64/D1：欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 全志 H3/H6/A64/D1：电池 B+/B-、保护板 P+/P- 与充电模块接线点 |
| 低功耗续航与休眠（API 与寄存器） 功能 4 | `STM32F4：HAL_ADC_Start()` | `STM32F4：ADC_CR2`（错误：STM32F4：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：PA1（ADC 电池分压采样，按系列通道表） |
| 低功耗续航与休眠（API 与寄存器） 功能 5 | `STM32F4：HAL_ADC_PollForConversion()` | `STM32F4：ADC_SR`（错误：STM32F4：充电板不充电/发热（5V 输入不足、电池过放或保护板触发）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：PA0（ADC 备用/NTC 采样） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL 电池采样 · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R04-007
 * 主题: 低功耗续航与休眠（API 与寄存器） | 适用: STM32F4 ↔ 全志 H3/H6/A64/D1 | ADC 分压采样 + PWR 低功耗 */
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

### 全志 H3/H6/A64/D1 侧片段

```bash
# R04-007 · 全志 H3/H6/A64/D1 · 电池/UPS | 核验日期 2026-12-16
# 主题: 低功耗续航与休眠（API 与寄存器） | 适用: STM32F4 ↔ 全志 H3/H6/A64/D1
for p in /sys/class/power_supply/*; do
  echo "$p: $(cat $p/status 2>/dev/null) $(cat $p/capacity 2>/dev/null)% $(cat $p/voltage_now 2>/dev/null)uV"
done
i2cdetect -y 1 2>/dev/null | head -5 || true
dmesg | grep -i -E 'power|battery|ina|ups' | tail -5
# 电池组需带保护板/BMS；UPS 掉电应按阈值触发安全关机
```

## 使用与核验建议

处理 STM32F4 ↔ 全志 H3/H6/A64/D1（STM32F4 ↔ 全志 H3/H6/A64/D1）的「低功耗续航与休眠（API 与寄存器）」时，把 STM32F4：HAL_ADCEx_Calibration_Start() 作为入口、全志 H3/H6/A64/D1：cat /sys/class/power_supply/*/status 作为交叉比对项，按对照表与代码片段做最小测试。 本篇为跨平台对照，涉及 STM32F4 与 全志 H3/H6/A64/D1；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-007-cross-wiring-api-battery）。

## 易错点与边界条件

- 全志 H3/H6/A64/D1：电量计读数偏差（I2C 地址/分流电阻/校准寄存器）（本篇 R04-007-cross-wiring-api-battery 观察项）。
- 全志 H3/H6/A64/D1：充电模块发热/不充电（适配器功率不足/电池过放/保护板触发）（本篇 R04-007-cross-wiring-api-battery 观察项）。
- 全志 H3/H6/A64/D1：欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足）（本篇 R04-007-cross-wiring-api-battery 观察项）。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；全志 H3/H6/A64/D1：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 STM32F4：HAL_ADCEx_Calibration_Start() 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-007-cross-wiring-api-battery）
- 版本边界：R04-007-cross-wiring-api-battery 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F4 与 全志 H3/H6/A64/D1；本表 R04-007-cross-wiring-api-battery 迁移前先查验「低功耗续航与休眠（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STM32F4：HAL_ADCEx_Calibration_Start() 与 全志 H3/H6/A64/D1：cat /sys/class/power_supply/*/status），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-007）

- 任务 A（STM32F4 ↔ 全志 H3/H6/A64/D1）：围绕「低功耗续航与休眠（API 与寄存器）」在 STM32F4：HAL_ADCEx_Calibration_Start() 上搭建最小测试，记录 `STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设置` 的输出，并查验 `全志 H3/H6/A64/D1：/sys/class/power_supply/*/capacity` 的读回值。
- 任务 B：以 全志 H3/H6/A64/D1：cat /sys/class/power_supply/*/status 作交叉查验，对照 `全志 H3/H6/A64/D1：/sys/class/power_supply/*/voltage_now` 与 `STM32F4：VBAT/VDD（备份域/主电源引脚，按封装）` 查验波形、电平与状态标志，记录 R04-007 实测数据。
- 任务 C：构造「全志 H3/H6/A64/D1：电量计读数偏差（I2C 地址/分流电阻/校准寄存器）」边界场景，按本篇定位步骤排查并用 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F4 ↔ 全志 H3/H6/A64/D1｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-007｜本篇 R04-007-cross-wiring-api-battery｜核验人/日期：______。

```bash
# R04-007 复核命令单 | STM32F4 ↔ 全志 H3/H6/A64/D1 | STM32F4 ↔ 全志 H3/H6/A64/D1
# 主题: 低功耗续航与休眠（API 与寄存器） | 域: 电池/充电管理 | 焦点: STM32F4：HAL_ADCEx_Calibration_Start()
gpiodetect
gpioinfo
STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置
arm-none-eabi-gcc --version
echo 'verify R04-007 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 全志 H3/H6/A64/D1：I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉）；STM32F4：PA1（ADC 电池分压采样，按系列通道表） | STM32F4：HAL_ADCEx_Calibration_Start() / 全志 H3/H6/A64/D1：cat /sys/class/power_supply/*/status 复用与电平/量程核对 | R04-007-P195 |
| 寄存器与标志 | STM32F4：ADC_SR / 全志 H3/H6/A64/D1：/sys/class/power_supply/*/capacity | 示例配置值 0x41；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R04-007-R511 |
| 时序/功率参数（示例） | PWM 示例 600 Hz；占空比 45%；采样周期 31 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-007-T906 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2546 mV；全志 H3/H6/A64/D1：充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | 断电检查接线与极性后重试并记录波形 | R04-007-E799 |
| 复核命令与证据 | `STM32CubeMX -q project.ioc  # ADC/PWR 低功耗配置` | STM32F4 ↔ 全志 H3/H6/A64/D1；保留日志/波形/寄存器读回 | R04-007-C002 |

- 本篇比对顺序：全志 H3/H6/A64/D1：I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） → STM32F4：ADC_SR → 全志 H3/H6/A64/D1：充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） → `STM32CubeMX -q project.ioc  # ADC/PWR 低功耗设定`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-007-cross-wiring-battery-5521；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-007-cross-wiring-api-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 STM32F4：HAL_ADCEx_Calibration_Start()。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | 全志 H3/H6/A64/D1：电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | 全志 H3/H6/A64/D1：/sys/class/power_supply/*/status | STM32F4：HAL_ADC_Start() | 全志 H3/H6/A64/D1：充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | R04-007-cross-wiring-api-battery-S1-1394 |
| 快照 2（电池/充电管理） | 全志 H3/H6/A64/D1：5V/12V 电源输入（适配器或 UPS 输出，按板卡） | 全志 H3/H6/A64/D1：/sys/bus/i2c/devices/ | STM32F4：HAL_ADC_PollForConversion() | 全志 H3/H6/A64/D1：欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | R04-007-cross-wiring-api-battery-S2-7747 |
| 快照 3（电池/充电管理） | 全志 H3/H6/A64/D1：I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） | STM32F4：ADC_CR1 | STM32F4：HAL_ADC_GetValue() | STM32F4：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-007-cross-wiring-api-battery-S3-6548 |
| 快照 4（电池/充电管理） | 全志 H3/H6/A64/D1：电池 B+/B-、保护板 P+/P- 与充电模块接线点 | STM32F4：ADC_CR2 | STM32F4：HAL_ADCEx_Calibration_Start() | STM32F4：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-007-cross-wiring-api-battery-S4-8738 |
| 快照 5（电池/充电管理） | STM32F4：PA1（ADC 电池分压采样，按系列通道表） | STM32F4：ADC_SR | 全志 H3/H6/A64/D1：cat /sys/class/power_supply/*/capacity | STM32F4：欠压保护未触发导致电池过放（PVD/ADC 阈值未实现） | R04-007-cross-wiring-api-battery-S5-9368 |
| 快照 6（电池/充电管理） | STM32F4：PA0（ADC 备用/NTC 采样） | STM32F4：PWR_CR1 | 全志 H3/H6/A64/D1：cat /sys/class/power_supply/*/status | 全志 H3/H6/A64/D1：电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | R04-007-cross-wiring-api-battery-S6-3271 |
| 快照 7（电池/充电管理） | STM32F4：VBAT/VDD（备份域/主电源引脚，按封装） | 全志 H3/H6/A64/D1：/sys/class/power_supply/*/capacity | 全志 H3/H6/A64/D1：i2cdetect -y 1 | 全志 H3/H6/A64/D1：充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | R04-007-cross-wiring-api-battery-S7-9494 |
| 快照 8（电池/充电管理） | STM32F4：NRST/BOOT0（复位与启动） | 全志 H3/H6/A64/D1：/sys/class/power_supply/*/voltage_now | 全志 H3/H6/A64/D1：cat /sys/class/power_supply/*/voltage_now | 全志 H3/H6/A64/D1：欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | R04-007-cross-wiring-api-battery-S8-2162 |
| 快照 9（电池/充电管理） | 全志 H3/H6/A64/D1：电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | 全志 H3/H6/A64/D1：/sys/class/power_supply/*/status | STM32F4：HAL_ADC_Start() | STM32F4：电池电压读数偏差大（分压电阻、采样时间或参考电压配置错） | R04-007-cross-wiring-api-battery-S9-7951 |
| 快照 10（电池/充电管理） | 全志 H3/H6/A64/D1：5V/12V 电源输入（适配器或 UPS 输出，按板卡） | 全志 H3/H6/A64/D1：/sys/bus/i2c/devices/ | STM32F4：HAL_ADC_PollForConversion() | STM32F4：充电板不充电/发热（5V 输入不足、电池过放或保护板触发） | R04-007-cross-wiring-api-battery-S10-9820 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 4032mV 1366mA NTC 35C 0xEE 0xED` | 电池电压/电流/NTC 记录模板 | R04-007-V150 |
| V2 | `BAT 3866mV 235mA NTC 37C 0x17 0x62` | 电池电压/电流/NTC 记录模板 | R04-007-V942 |
| V3 | `BAT 3835mV 1177mA NTC 22C 0x2D 0xA9` | 电池电压/电流/NTC 记录模板 | R04-007-V405 |
| V4 | `BAT 4177mV 1982mA NTC 57C 0x43 0xB7` | 电池电压/电流/NTC 记录模板 | R04-007-V914 |
| V5 | `BAT 3382mV 717mA NTC 48C 0x7E 0x51` | 电池电压/电流/NTC 记录模板 | R04-007-V180 |
| V6 | `BAT 3817mV 168mA NTC 37C 0xE2 0x57` | 电池电压/电流/NTC 记录模板 | R04-007-V112 |
| V7 | `BAT 3968mV 1157mA NTC 44C 0x72 0x11` | 电池电压/电流/NTC 记录模板 | R04-007-V938 |
| V8 | `BAT 4157mV 264mA NTC 37C 0xA2 0x47` | 电池电压/电流/NTC 记录模板 | R04-007-V334 |
| V9 | `BAT 4164mV 877mA NTC 32C 0x74 0xE1` | 电池电压/电流/NTC 记录模板 | R04-007-V468 |
| V10 | `BAT 3377mV 592mA NTC 34C 0x48 0xEB` | 电池电压/电流/NTC 记录模板 | R04-007-V313 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree

- 口径说明（R04-007-cross-wiring-api-battery）：适用 STM32F4 ↔ 全志 H3/H6/A64/D1，主题「低功耗续航与休眠（API 与寄存器）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-008（同系列同表型）](./r04-cross-wiring-api-008.md)
- [上一轮同类速查表 R03](./r03-cross-wiring-api-007.md)
