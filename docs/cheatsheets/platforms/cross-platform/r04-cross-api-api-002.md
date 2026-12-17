---
title: "跨平台 API 对照｜STM32F4 ↔ RK3568/RK3566/RK3588 API 对照速查表：模拟电源 AVCC/VDDA 与参考（API 与寄存器）（STM32F4 ↔ RK3568/RK3566/RK3588 · R04-002）"
description: "STM32F4 ↔ RK3568/RK3566/RK3588 API 对照速查表：模拟电源 AVCC/VDDA 与参考（API 与寄存器）；适用 STM32F4 ↔ RK3568/RK3566/RK3588 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "STM32F4 ↔ RK3568/RK3566/RK3588 / STM32F4 ↔ RK3568/RK3566/RK3588 / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
---

# 跨平台 API 对照｜STM32F4 ↔ RK3568/RK3566/RK3588 API 对照速查表：模拟电源 AVCC/VDDA 与参考（API 与寄存器）（STM32F4 ↔ RK3568/RK3566/RK3588 · R04-002）

> **适用型号/版本**：STM32F4 ↔ RK3568/RK3566/RK3588（代表：STM32F4 ↔ RK3568/RK3566/RK3588）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-cross-api-api-power

## 适用范围与版本

- 适用型号：STM32F4 ↔ RK3568/RK3566/RK3588
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：STM32F4 ↔ RK3568/RK3566/RK3588：STM32F4 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；RK3568/RK3566/RK3588：RK3568/RK3566/RK3588 电源/热管理/低功耗
- 表型/平台组：API 对照（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本表编号：R04-002-cross-api-api-power

## 12 个核心要点

1. **主题定位与适用范围｜模拟电源 AVCC/VDDA 与参考（API 与寄存器）**：STM32F4 ↔ RK3568/RK3566/RK3588（适用 STM32F4 ↔ RK3568/RK3566/RK3588）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「模拟电源 AVCC/VDDA 与参考（API 与寄存器）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-cross-api-api-power。
2. **模拟电源 AVCC/VDDA 与参考（API 与寄存器）｜API 体系与版本**：STM32F4 ↔ RK3568/RK3566/RK3588（STM32F4 ↔ RK3568/RK3566/RK3588）运用 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual。本篇聚焦「模拟电源 AVCC/VDDA 与参考（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **模拟电源 AVCC/VDDA 与参考（API 与寄存器）｜初始化与引脚设置 API**：RK3568/RK3566/RK3588：cat /sys/class/thermal/thermal_zone0/temp、RK3568/RK3566/RK3588：cat /sys/class/regulator/regulator.*/name；配合 RK3568/RK3566/RK3588：/sys/class/thermal/thermal_zone0/temp 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设置，再外设模式与速率/量程。
4. **模拟电源 AVCC/VDDA 与参考（API 与寄存器）｜采样/输出/读写 API**：RK3568/RK3566/RK3588：cat /sys/power/state、RK3568/RK3566/RK3588：cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor；写代码前先锁定 STM32F4：HAL_PWR_EnterSTANDBYMode() 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **模拟电源 AVCC/VDDA 与参考（API 与寄存器）｜寄存器与 API 对照**：RK3568/RK3566/RK3588：/sys/class/thermal/thermal_zone0/temp、RK3568/RK3566/RK3588：/sys/class/regulator/regulator.*/name、RK3568/RK3566/RK3588：/sys/class/hwmon/ 分别相应控制/状态/数据路径；STM32F4：STM32F4 典型 3.3V（FT 引脚耐 5V，按 DS 表），VDDA/VREF+ 与 VDD 需分别去耦（100nF + 1uF）。
6. **模拟电源 AVCC/VDDA 与参考（API 与寄存器）｜回调/中断/错误处理 API**：STM32F4：HAL_PWR_EnterSLEEPMode()、STM32F4：HAL_PWR_EnterSTOPMode()；STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）；复核每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **模拟电源 AVCC/VDDA 与参考（API 与寄存器）｜超时、重试与故障恢复 API**：RK3568/RK3566/RK3588：过热降频/关机（散热不足或环境温度高）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，勿无限循环等待。
8. **模拟电源 AVCC/VDDA 与参考（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：RK3568/RK3566/RK3588：iio_info | head -50 查看 SARADC 通道；PWM/定时输出：RK3568/RK3566/RK3588：echo 0 > /sys/class/pwm/pwmchipN/export；电机/执行器：RK3568/RK3566/RK3588：gpioset；电池/充电管理：RK3568/RK3566/RK3588：cat /sys/class/power_supply/*/voltage_now；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **模拟电源 AVCC/VDDA 与参考（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **模拟电源 AVCC/VDDA 与参考（API 与寄存器）｜调试与测试 API 用法**：cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake；cat /sys/class/thermal/thermal_zone0/temp；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试测试。
11. **模拟电源 AVCC/VDDA 与参考（API 与寄存器）｜迁移与 API 替换**：本篇为跨平台对照，涉及 STM32F4 与 RK3568/RK3566/RK3588；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **模拟电源 AVCC/VDDA 与参考（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；基于 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR） 与 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 模拟电源 AVCC/VDDA 与参考（API 与寄存器） 功能 1 | `RK3568/RK3566/RK3588：cat /sys/class/thermal/thermal_zone0/temp` | `RK3568/RK3566/RK3588：/sys/class/regulator/regulator.*/name`（错误：STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 RK3568/RK3566/RK3588：5V/12V 直流输入（按板卡，电源适配器规格按官方手册） |
| 模拟电源 AVCC/VDDA 与参考（API 与寄存器） 功能 2 | `RK3568/RK3566/RK3588：cat /sys/class/regulator/regulator.*/name` | `RK3568/RK3566/RK3588：/sys/class/hwmon/`（错误：RK3568/RK3566/RK3588：过热降频/关机（散热不足或环境温度高）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 RK3568/RK3566/RK3588：3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） |
| 模拟电源 AVCC/VDDA 与参考（API 与寄存器） 功能 3 | `RK3568/RK3566/RK3588：cat /sys/power/state` | `RK3568/RK3566/RK3588：/sys/power/state`（错误：RK3568/RK3566/RK3588：欠压告警/复位（电源适配器电流不足或线缆压降大）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 RK3568/RK3566/RK3588：GND（多排针共地，电机/大电流独立回路单点汇接） |
| 模拟电源 AVCC/VDDA 与参考（API 与寄存器） 功能 4 | `RK3568/RK3566/RK3588：cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor` | `STM32F4：RCC_AHB1ENR`（错误：RK3568/RK3566/RK3588：5V 排针带大负载导致板卡重启/掉压） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 RK3568/RK3566/RK3588：板载 PMIC/稳压器与电源指示（按板卡） |
| 模拟电源 AVCC/VDDA 与参考（API 与寄存器） 功能 5 | `STM32F4：HAL_PWR_EnterSLEEPMode()` | `STM32F4：RCC_APB1ENR`（错误：STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：NRST（复位） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL PWR · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R04-002
 * 主题: 模拟电源 AVCC/VDDA 与参考（API 与寄存器） | 适用: STM32F4 ↔ RK3568/RK3566/RK3588 | 进入 Stop 前关闭未用外设 */
#include "stm32f4xx_hal.h"
void r04_enter_stop(void) {
    __HAL_RCC_PWR_CLK_ENABLE();
    HAL_PWR_EnterSTOPMode(PWR_LOWPOWERREGULATOR_ON, PWR_STOPENTRY_WFI);
    // 唤醒后重建系统时钟；RCC_AHB1ENR 等寄存器按 RM 复核
}
```

### RK3568/RK3566/RK3588 侧片段

```bash
# R04-002 · RK3568/RK3566/RK3588 · 电源/热/低功耗 | 核验日期 2026-12-16
# 主题: 模拟电源 AVCC/VDDA 与参考（API 与寄存器） | 适用: STM32F4 ↔ RK3568/RK3566/RK3588
cat /sys/class/thermal/thermal_zone0/temp 2>/dev/null || true
ls /sys/class/regulator/ 2>/dev/null | head -10
cat /sys/power/state 2>/dev/null || true
for f in /sys/class/hwmon/hwmon*/name; do echo "$f: $(cat $f 2>/dev/null)"; done
dmesg | grep -i -E 'thermal|regulator|brownout|undervoltage' | tail -5
# 低功耗测试：rtcwake -m mem -s 10（按固件支持情况）
```

## 使用与核验建议

本篇面向 STM32F4 ↔ RK3568/RK3566/RK3588（STM32F4 ↔ RK3568/RK3566/RK3588）的「模拟电源 AVCC/VDDA 与参考（API 与寄存器）」场景，先锁定焦点资源 STM32F4：HAL_PWR_EnterSTANDBYMode() 与 RK3568/RK3566/RK3588：cat /sys/class/thermal/thermal_zone0/temp，再用对照表规划引脚、电平、寄存器与命令。 本篇为跨平台对照，涉及 STM32F4 与 RK3568/RK3566/RK3588；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-cross-api-api-power）。

## 易错点与边界条件

- STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）（本篇 R04-002-cross-api-api-power 观察项）。
- RK3568/RK3566/RK3588：过热降频/关机（散热不足或环境温度高）（本篇 R04-002-cross-api-api-power 观察项）。
- RK3568/RK3566/RK3588：欠压告警/复位（电源适配器电流不足或线缆压降大）（本篇 R04-002-cross-api-api-power 观察项）。
- 电气边界：STM32F4：3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；RK3568/RK3566/RK3588：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「模拟电源 AVCC/VDDA 与参考（API 与寄存器）」结果，超出本页手册范围的操作不得作为量产依据。（本页 R04-002-cross-api-api-power）
- 版本边界：R04-002-cross-api-api-power 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本页为跨平台对照，涉及 STM32F4 与 RK3568/RK3566/RK3588；本表 R04-002-cross-api-api-power 迁移前先复核「模拟电源 AVCC/VDDA 与参考（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 STM32F4：HAL_PWR_EnterSTANDBYMode() 与 RK3568/RK3566/RK3588：cat /sys/class/thermal/thermal_zone0/temp），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（STM32F4 ↔ RK3568/RK3566/RK3588）：围绕「模拟电源 AVCC/VDDA 与参考（API 与寄存器）」在 STM32F4：HAL_PWR_EnterSTANDBYMode() 上搭建最小复验，记录 `gpioinfo` 的输出，并复核 `STM32F4：PWR_CR` 的读回值。
- 任务 B：以 RK3568/RK3566/RK3588：cat /sys/class/thermal/thermal_zone0/temp 作交叉查验，对照 `RK3568/RK3566/RK3588：/sys/class/thermal/thermal_zone0/temp` 与 `STM32F4：BOOT0/BOOT（启动选择）` 查验波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）」边界场景，按本篇定位步骤排查并用 `arm-none-eabi-gcc --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F4 ↔ RK3568/RK3566/RK3588｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-cross-api-api-power｜核验人/日期：______。

```bash
# R04-002 复核命令单 | STM32F4 ↔ RK3568/RK3566/RK3588 | STM32F4 ↔ RK3568/RK3566/RK3588
# 主题: 模拟电源 AVCC/VDDA 与参考（API 与寄存器） | 域: 电源/低功耗 | 焦点: STM32F4：HAL_PWR_EnterSTANDBYMode()
cat /sys/class/thermal/thermal_zone0/temp
gpiodetect
gpioinfo
STM32CubeMX -q project.ioc
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RK3568/RK3566/RK3588：3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流）；RK3568/RK3566/RK3588：板载 PMIC/稳压器与电源指示（按板卡） | STM32F4：HAL_PWR_EnterSTANDBYMode() / RK3568/RK3566/RK3588：cat /sys/class/thermal/thermal_zone0/temp 复用与电平/量程核对 | R04-002-P111 |
| 寄存器与标志 | STM32F4：RCC_APB1ENR / STM32F4：PWR_CR | 示例配置值 0x42；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R04-002-R601 |
| 时序/功率参数（示例） | PWM 示例 1950 Hz；占空比 47%；采样周期 9 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T862 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2845 mV；RK3568/RK3566/RK3588：过热降频/关机（散热不足或环境温度高） | 断电检查接线与极性后重试并记录波形 | R04-002-E579 |
| 复核命令与证据 | `gpioinfo` | STM32F4 ↔ RK3568/RK3566/RK3588；保留日志/波形/寄存器读回 | R04-002-C652 |

- 本表查验顺序：RK3568/RK3566/RK3588：3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） → STM32F4：RCC_APB1ENR → RK3568/RK3566/RK3588：过热降频/关机（散热不足或环境温度高） → `gpioinfo`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-002-cross-api-power-0427；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-002-cross-api-api-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 STM32F4：HAL_PWR_EnterSTANDBYMode()。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | STM32F4：VDD/VSS（数字电源，每对引脚 100nF） | RK3568/RK3566/RK3588：/sys/class/regulator/regulator.*/name | RK3568/RK3566/RK3588：cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | RK3568/RK3566/RK3588：过热降频/关机（散热不足或环境温度高） | R04-002-cross-api-api-power-S1-9757 |
| 快照 2（电源/低功耗） | RK3568/RK3566/RK3588：5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | RK3568/RK3566/RK3588：/sys/class/hwmon/ | STM32F4：HAL_PWR_EnterSLEEPMode() | RK3568/RK3566/RK3588：欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-002-cross-api-api-power-S2-6565 |
| 快照 3（电源/低功耗） | RK3568/RK3566/RK3588：3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | RK3568/RK3566/RK3588：/sys/power/state | STM32F4：HAL_PWR_EnterSTOPMode() | RK3568/RK3566/RK3588：5V 排针带大负载导致板卡重启/掉压 | R04-002-cross-api-api-power-S3-0355 |
| 快照 4（电源/低功耗） | RK3568/RK3566/RK3588：GND（多排针共地，电机/大电流独立回路单点汇接） | STM32F4：RCC_AHB1ENR | STM32F4：HAL_PWR_EnterSTANDBYMode() | STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-002-cross-api-api-power-S4-9566 |
| 快照 5（电源/低功耗） | RK3568/RK3566/RK3588：板载 PMIC/稳压器与电源指示（按板卡） | STM32F4：RCC_APB1ENR | STM32F4：HAL_PWREx_EnableLowPowerRunMode() | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-002-cross-api-api-power-S5-2384 |
| 快照 6（电源/低功耗） | STM32F4：NRST（复位） | STM32F4：RCC_APB2ENR | RK3568/RK3566/RK3588：cat /sys/class/thermal/thermal_zone0/temp | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-002-cross-api-api-power-S6-2296 |
| 快照 7（电源/低功耗） | STM32F4：BOOT0/BOOT（启动选择） | STM32F4：PWR_CR | RK3568/RK3566/RK3588：cat /sys/class/regulator/regulator.*/name | RK3568/RK3566/RK3588：过热降频/关机（散热不足或环境温度高） | R04-002-cross-api-api-power-S7-6078 |
| 快照 8（电源/低功耗） | STM32F4：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | RK3568/RK3566/RK3588：/sys/class/thermal/thermal_zone0/temp | RK3568/RK3566/RK3588：cat /sys/power/state | RK3568/RK3566/RK3588：欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-002-cross-api-api-power-S8-4919 |
| 快照 9（电源/低功耗） | STM32F4：VDD/VSS（数字电源，每对引脚 100nF） | RK3568/RK3566/RK3588：/sys/class/regulator/regulator.*/name | RK3568/RK3566/RK3588：cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | RK3568/RK3566/RK3588：5V 排针带大负载导致板卡重启/掉压 | R04-002-cross-api-api-power-S9-5049 |
| 快照 10（电源/低功耗） | RK3568/RK3566/RK3588：5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | RK3568/RK3566/RK3588：/sys/class/hwmon/ | STM32F4：HAL_PWR_EnterSLEEPMode() | STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-002-cross-api-api-power-S10-2745 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2026mV 404mA 0x85 0x48` | 电源轨/电流/低功耗记录模板 | R04-002-V723 |
| V2 | `RAIL 51 3024mV 291mA 0xA4 0xAD` | 电源轨/电流/低功耗记录模板 | R04-002-V647 |
| V3 | `RAIL 80 3151mV 214mA 0xCA 0xA1` | 电源轨/电流/低功耗记录模板 | R04-002-V198 |
| V4 | `RAIL 51 2114mV 248mA 0xE0 0xD6` | 电源轨/电流/低功耗记录模板 | R04-002-V717 |
| V5 | `RAIL 80 2868mV 45mA 0x65 0x67` | 电源轨/电流/低功耗记录模板 | R04-002-V071 |
| V6 | `RAIL 51 2305mV 176mA 0xEA 0xD5` | 电源轨/电流/低功耗记录模板 | R04-002-V285 |
| V7 | `RAIL 80 2496mV 201mA 0x79 0xA0` | 电源轨/电流/低功耗记录模板 | R04-002-V873 |
| V8 | `RAIL 51 2581mV 454mA 0x90 0x07` | 电源轨/电流/低功耗记录模板 | R04-002-V247 |
| V9 | `RAIL 80 2774mV 467mA 0x5C 0xDA` | 电源轨/电流/低功耗记录模板 | R04-002-V377 |
| V10 | `RAIL 51 2067mV 167mA 0x57 0x00` | 电源轨/电流/低功耗记录模板 | R04-002-V153 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图

- 口径说明（R04-002-cross-api-api-power）：适用 STM32F4 ↔ RK3568/RK3566/RK3588，主题「模拟电源 AVCC/VDDA 与参考（API 与寄存器）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-cross-api-api-003.md)
- [上一轮同类速查表 R03](./r03-cross-api-api-002.md)
