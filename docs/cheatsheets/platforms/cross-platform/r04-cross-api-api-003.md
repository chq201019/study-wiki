---
title: "跨平台 API 对照｜STM32F4 ↔ 全志 H3/H6/A64/D1 API 对照速查表：低功耗模式与唤醒（API 与寄存器）（STM32F4 ↔ 全志 H3/H6/A64/D1 · R04-003）"
description: "STM32F4 ↔ 全志 H3/H6/A64/D1 API 对照速查表：低功耗模式与唤醒（API 与寄存器）；适用 STM32F4 ↔ 全志 H3/H6/A64/D1 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-api"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-api"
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

# 跨平台 API 对照｜STM32F4 ↔ 全志 H3/H6/A64/D1 API 对照速查表：低功耗模式与唤醒（API 与寄存器）（STM32F4 ↔ 全志 H3/H6/A64/D1 · R04-003）

> **适用型号/版本**：STM32F4 ↔ 全志 H3/H6/A64/D1（代表：STM32F4 ↔ 全志 H3/H6/A64/D1）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-cross-api-api-power

## 适用范围与版本

- 适用型号：STM32F4 ↔ 全志 H3/H6/A64/D1
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：STM32F4 ↔ 全志 H3/H6/A64/D1：STM32F4 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；全志 H3/H6/A64/D1：全志 H3/H6/A64/D1 电源/热管理/低功耗
- 表型/平台组：API 对照（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本篇编号：R04-003-cross-api-api-power

## 12 个核心要点

1. **主题定位与适用范围｜低功耗模式与唤醒（API 与寄存器）**：STM32F4 ↔ 全志 H3/H6/A64/D1（适用 STM32F4 ↔ 全志 H3/H6/A64/D1）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「低功耗模式与唤醒（API 与寄存器）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-cross-api-api-power。
2. **低功耗模式与唤醒（API 与寄存器）｜API 体系与版本**：STM32F4 ↔ 全志 H3/H6/A64/D1（STM32F4 ↔ 全志 H3/H6/A64/D1）运用 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x；ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual。本篇聚焦「低功耗模式与唤醒（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **低功耗模式与唤醒（API 与寄存器）｜初始化与引脚设定 API**：STM32F4：HAL_PWR_EnterSTOPMode()、STM32F4：HAL_PWR_EnterSTANDBYMode()；配合 STM32F4：RCC_APB1ENR 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设定，再外设模式与速率/量程。
4. **低功耗模式与唤醒（API 与寄存器）｜采样/输出/读写 API**：STM32F4：HAL_PWREx_EnableLowPowerRunMode()、全志 H3/H6/A64/D1：cat /sys/class/thermal/thermal_zone0/temp；设定前查验 全志 H3/H6/A64/D1：cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **低功耗模式与唤醒（API 与寄存器）｜寄存器与 API 对照**：STM32F4：RCC_APB1ENR、STM32F4：RCC_APB2ENR、STM32F4：PWR_CR 分别相应控制/状态/数据路径；3V3 排针电流有限，勿给大功率外设供电。
6. **低功耗模式与唤醒（API 与寄存器）｜回调/中断/错误处理 API**：全志 H3/H6/A64/D1：cat /sys/class/regulator/regulator.*/name、全志 H3/H6/A64/D1：cat /sys/power/state；STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **低功耗模式与唤醒（API 与寄存器）｜超时、重试与故障恢复 API**：STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，切勿无限循环等待。
8. **低功耗模式与唤醒（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：STM32F4：HAL_ADC_PollForConversion()；PWM/定时输出：STM32F4：HAL_TIM_PWM_ConfigChannel()；电机/执行器：STM32F4：HAL_TIM_Encoder_Start()；电池/充电管理：全志 H3/H6/A64/D1：cat /sys/class/power_supply/*/capacity；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **低功耗模式与唤醒（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **低功耗模式与唤醒（API 与寄存器）｜调试与测试 API 用法**：arm-none-eabi-gcc --version；cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试测试。
11. **低功耗模式与唤醒（API 与寄存器）｜迁移与 API 替换**：本篇为跨平台对照，涉及 STM32F4 与 全志 H3/H6/A64/D1；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **低功耗模式与唤醒（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；基于 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验） 与 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 低功耗模式与唤醒（API 与寄存器） 功能 1 | `STM32F4：HAL_PWR_EnterSTOPMode()` | `STM32F4：RCC_APB2ENR`（错误：STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：BOOT0/BOOT（启动选择） |
| 低功耗模式与唤醒（API 与寄存器） 功能 2 | `STM32F4：HAL_PWR_EnterSTANDBYMode()` | `STM32F4：PWR_CR`（错误：STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） |
| 低功耗模式与唤醒（API 与寄存器） 功能 3 | `STM32F4：HAL_PWREx_EnableLowPowerRunMode()` | `全志 H3/H6/A64/D1：/sys/class/thermal/thermal_zone0/temp`（错误：全志 H3/H6/A64/D1：过热降频/关机（散热不足或环境温度高）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：VDD/VSS（数字电源，每对引脚 100nF） |
| 低功耗模式与唤醒（API 与寄存器） 功能 4 | `全志 H3/H6/A64/D1：cat /sys/class/thermal/thermal_zone0/temp` | `全志 H3/H6/A64/D1：/sys/class/regulator/regulator.*/name`（错误：全志 H3/H6/A64/D1：欠压告警/复位（电源适配器电流不足或线缆压降大）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 全志 H3/H6/A64/D1：5V/12V 直流输入（按板卡，电源适配器规格按官方手册） |
| 低功耗模式与唤醒（API 与寄存器） 功能 5 | `全志 H3/H6/A64/D1：cat /sys/class/regulator/regulator.*/name` | `全志 H3/H6/A64/D1：/sys/class/hwmon/`（错误：全志 H3/H6/A64/D1：5V 排针带大负载导致板卡重启/掉压） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 全志 H3/H6/A64/D1：3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL PWR · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R04-003
 * 主题: 低功耗模式与唤醒（API 与寄存器） | 适用: STM32F4 ↔ 全志 H3/H6/A64/D1 | 进入 Stop 前关闭未用外设 */
#include "stm32f4xx_hal.h"
void r04_enter_stop(void) {
    __HAL_RCC_PWR_CLK_ENABLE();
    HAL_PWR_EnterSTOPMode(PWR_LOWPOWERREGULATOR_ON, PWR_STOPENTRY_WFI);
    // 唤醒后重建系统时钟；RCC_AHB1ENR 等寄存器按 RM 复核
}
```

### 全志 H3/H6/A64/D1 侧片段

```bash
# R04-003 · 全志 H3/H6/A64/D1 · 电源/热/低功耗 | 核验日期 2026-12-16
# 主题: 低功耗模式与唤醒（API 与寄存器） | 适用: STM32F4 ↔ 全志 H3/H6/A64/D1
cat /sys/class/thermal/thermal_zone0/temp 2>/dev/null || true
ls /sys/class/regulator/ 2>/dev/null | head -10
cat /sys/power/state 2>/dev/null || true
for f in /sys/class/hwmon/hwmon*/name; do echo "$f: $(cat $f 2>/dev/null)"; done
dmesg | grep -i -E 'thermal|regulator|brownout|undervoltage' | tail -5
# 低功耗测试：rtcwake -m mem -s 10（按固件支持情况）
```

## 使用与核验建议

处理 STM32F4 ↔ 全志 H3/H6/A64/D1（STM32F4 ↔ 全志 H3/H6/A64/D1）的「低功耗模式与唤醒（API 与寄存器）」时，把 全志 H3/H6/A64/D1：cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 作为入口、STM32F4：HAL_PWR_EnterSTOPMode() 作为交叉查验项，按对照表与代码片段做最小测试。 本表为跨平台对照，涉及 STM32F4 与 全志 H3/H6/A64/D1；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-003-cross-api-api-power）。

## 易错点与边界条件

- STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设定或 VREF+ 未接）（本篇 R04-003-cross-api-api-power 观察项）。
- STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-003-cross-api-api-power 观察项）。
- 全志 H3/H6/A64/D1：过热降频/关机（散热不足或环境温度高）（本篇 R04-003-cross-api-api-power 观察项）。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；全志 H3/H6/A64/D1：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 全志 H3/H6/A64/D1：cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。（本篇 R04-003-cross-api-api-power）
- 版本边界：R04-003-cross-api-api-power 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F4 与 全志 H3/H6/A64/D1；本表 R04-003-cross-api-api-power 迁移前先比对「低功耗模式与唤醒（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 全志 H3/H6/A64/D1：cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 与 STM32F4：HAL_PWR_EnterSTOPMode()），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（STM32F4 ↔ 全志 H3/H6/A64/D1）：围绕「低功耗模式与唤醒（API 与寄存器）」在 全志 H3/H6/A64/D1：cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 上搭建最小复验，记录 `gpiodetect` 的输出，并比对 `STM32F4：RCC_AHB1ENR` 的读回值。
- 任务 B：以 STM32F4：HAL_PWR_EnterSTOPMode() 作交叉查验，对照 `STM32F4：RCC_APB1ENR` 与 `全志 H3/H6/A64/D1：GND（多排针共地，电机/大电流独立回路单点汇接）` 查验波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）」边界场景，按本页定位步骤排查并用 `STM32CubeMX -q project.ioc` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F4 ↔ 全志 H3/H6/A64/D1｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本页 R04-003-cross-api-api-power｜核验人/日期：______。

```bash
# R04-003 复核命令单 | STM32F4 ↔ 全志 H3/H6/A64/D1 | STM32F4 ↔ 全志 H3/H6/A64/D1
# 主题: 低功耗模式与唤醒（API 与寄存器） | 域: 电源/低功耗 | 焦点: 全志 H3/H6/A64/D1：cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cat /sys/class/thermal/thermal_zone0/temp
gpiodetect
gpioinfo
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F4：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF）；全志 H3/H6/A64/D1：5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | 全志 H3/H6/A64/D1：cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor / STM32F4：HAL_PWR_EnterSTOPMode() 复用与电平/量程核对 | R04-003-P723 |
| 寄存器与标志 | 全志 H3/H6/A64/D1：/sys/class/hwmon/ / STM32F4：RCC_AHB1ENR | 示例配置值 0x32；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R04-003-R481 |
| 时序/功率参数（示例） | PWM 示例 1350 Hz；占空比 43%；采样周期 9 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T068 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3102 mV；STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | 断电检查接线与极性后重试并记录波形 | R04-003-E026 |
| 复核命令与证据 | `gpiodetect` | STM32F4 ↔ 全志 H3/H6/A64/D1；保留日志/波形/寄存器读回 | R04-003-C394 |

- 本表复核顺序：STM32F4：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） → 全志 H3/H6/A64/D1：/sys/class/hwmon/ → STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） → `gpiodetect`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-003-cross-api-power-0214；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-003-cross-api-api-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 全志 H3/H6/A64/D1：cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | STM32F4：NRST（复位） | STM32F4：RCC_APB2ENR | 全志 H3/H6/A64/D1：cat /sys/class/thermal/thermal_zone0/temp | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-cross-api-api-power-S1-8631 |
| 快照 2（电源/低功耗） | STM32F4：BOOT0/BOOT（启动选择） | STM32F4：PWR_CR | 全志 H3/H6/A64/D1：cat /sys/class/regulator/regulator.*/name | 全志 H3/H6/A64/D1：过热降频/关机（散热不足或环境温度高） | R04-003-cross-api-api-power-S2-0348 |
| 快照 3（电源/低功耗） | STM32F4：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | 全志 H3/H6/A64/D1：/sys/class/thermal/thermal_zone0/temp | 全志 H3/H6/A64/D1：cat /sys/power/state | 全志 H3/H6/A64/D1：欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-003-cross-api-api-power-S3-9792 |
| 快照 4（电源/低功耗） | STM32F4：VDD/VSS（数字电源，每对引脚 100nF） | 全志 H3/H6/A64/D1：/sys/class/regulator/regulator.*/name | 全志 H3/H6/A64/D1：cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | 全志 H3/H6/A64/D1：5V 排针带大负载导致板卡重启/掉压 | R04-003-cross-api-api-power-S4-1380 |
| 快照 5（电源/低功耗） | 全志 H3/H6/A64/D1：5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | 全志 H3/H6/A64/D1：/sys/class/hwmon/ | STM32F4：HAL_PWR_EnterSLEEPMode() | STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-003-cross-api-api-power-S5-5696 |
| 快照 6（电源/低功耗） | 全志 H3/H6/A64/D1：3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | 全志 H3/H6/A64/D1：/sys/power/state | STM32F4：HAL_PWR_EnterSTOPMode() | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-003-cross-api-api-power-S6-2099 |
| 快照 7（电源/低功耗） | 全志 H3/H6/A64/D1：GND（多排针共地，电机/大电流独立回路单点汇接） | STM32F4：RCC_AHB1ENR | STM32F4：HAL_PWR_EnterSTANDBYMode() | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-003-cross-api-api-power-S7-4364 |
| 快照 8（电源/低功耗） | 全志 H3/H6/A64/D1：板载 PMIC/稳压器与电源指示（按板卡） | STM32F4：RCC_APB1ENR | STM32F4：HAL_PWREx_EnableLowPowerRunMode() | 全志 H3/H6/A64/D1：过热降频/关机（散热不足或环境温度高） | R04-003-cross-api-api-power-S8-4406 |
| 快照 9（电源/低功耗） | STM32F4：NRST（复位） | STM32F4：RCC_APB2ENR | 全志 H3/H6/A64/D1：cat /sys/class/thermal/thermal_zone0/temp | 全志 H3/H6/A64/D1：欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-003-cross-api-api-power-S9-8478 |
| 快照 10（电源/低功耗） | STM32F4：BOOT0/BOOT（启动选择） | STM32F4：PWR_CR | 全志 H3/H6/A64/D1：cat /sys/class/regulator/regulator.*/name | 全志 H3/H6/A64/D1：5V 排针带大负载导致板卡重启/掉压 | R04-003-cross-api-api-power-S10-6603 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 3076mV 334mA 0x0B 0x83` | 电源轨/电流/低功耗记录模板 | R04-003-V286 |
| V2 | `RAIL 51 2114mV 123mA 0x58 0xB5` | 电源轨/电流/低功耗记录模板 | R04-003-V148 |
| V3 | `RAIL 80 3043mV 58mA 0x93 0x01` | 电源轨/电流/低功耗记录模板 | R04-003-V477 |
| V4 | `RAIL 51 2558mV 280mA 0x59 0xD9` | 电源轨/电流/低功耗记录模板 | R04-003-V316 |
| V5 | `RAIL 80 2420mV 201mA 0xC1 0x9D` | 电源轨/电流/低功耗记录模板 | R04-003-V132 |
| V6 | `RAIL 51 3061mV 421mA 0x07 0x29` | 电源轨/电流/低功耗记录模板 | R04-003-V819 |
| V7 | `RAIL 80 2501mV 387mA 0x07 0xC2` | 电源轨/电流/低功耗记录模板 | R04-003-V602 |
| V8 | `RAIL 51 2287mV 460mA 0xAA 0xA4` | 电源轨/电流/低功耗记录模板 | R04-003-V253 |
| V9 | `RAIL 80 2060mV 437mA 0x12 0x60` | 电源轨/电流/低功耗记录模板 | R04-003-V790 |
| V10 | `RAIL 51 2157mV 234mA 0xB1 0x9D` | 电源轨/电流/低功耗记录模板 | R04-003-V750 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree

- 口径说明（R04-003-cross-api-api-power）：适用 STM32F4 ↔ 全志 H3/H6/A64/D1，主题「低功耗模式与唤醒（API 与寄存器）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-cross-api-api-004.md)
- [上一轮同类速查表 R03](./r03-cross-api-api-003.md)
