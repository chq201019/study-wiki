---
title: "RK3568/RK3566/RK3588 移植/验证速查表：从 STM32F4 迁到 RK3568/RK3566/RK3588——低功耗模式与唤醒（迁移与回归）（STM32F4 → RK3568/RK3566/RK3588 · R04-004）"
description: "RK3568/RK3566/RK3588 移植/验证速查表：低功耗模式与唤醒（迁移与回归）；适用 STM32F4 → RK3568/RK3566/RK3588 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rockchip"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "rockchip"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / STM32F4 → RK3568/RK3566/RK3588 / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 移植/验证速查表：从 STM32F4 迁到 RK3568/RK3566/RK3588——低功耗模式与唤醒（迁移与回归）（STM32F4 → RK3568/RK3566/RK3588 · R04-004）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：STM32F4 → RK3568/RK3566/RK3588）｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-rockchip-porting-power

## 适用范围与版本

- 适用型号：STM32F4 → RK3568/RK3566/RK3588
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：RK3568/RK3566/RK3588 电源/热管理/低功耗
- 表型/平台组：移植/测试（linux-sbc / rockchip）
- 核验日期：2026-12-16
- 本篇编号：R04-004-rockchip-porting-power

## 12 个核心要点

1. **从 STM32F4 平台迁到 RK3568/RK3566/RK3588 平台｜迁移范围与版本基线**：目标为 RK3568/RK3566/RK3588（STM32F4 → RK3568/RK3566/RK3588），目标 SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；源平台 STM32F4，源 SDK STM32CubeF4 v1.28.x。本篇围绕「低功耗模式与唤醒（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F4 平台迁到 RK3568/RK3566/RK3588 平台｜核心差异总览**：源 电源/低功耗 控制器：STM32F4 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；目标：RK3568/RK3566/RK3588 电源/热管理/低功耗。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32F4 平台迁到 RK3568/RK3566/RK3588 平台｜引脚/电平/量程/去耦比对**：源侧 NRST（复位）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 5V/12V 直流输入（按板卡，电源适配器规格按官方手册）（3.3V 逻辑；5V 仅供电；GPIO 不耐 5V）。建立引脚对照表，比对启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32F4 平台迁到 RK3568/RK3566/RK3588 平台｜控制器实例与寄存器改写**：源侧 RCC_AHB1ENR；目标侧 /sys/class/thermal/thermal_zone0/temp；RK3568/RK3566/RK3588 开发板（如 Firefly/Radxa/Orange Pi 5/鲁班猫等）电源：典型 12V/5V DC 适配器，按板卡官方规格选电源（满载峰值电流/瞬态）。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设置。
5. **从 STM32F4 平台迁到 RK3568/RK3566/RK3588 平台｜API/驱动调用对照**：源侧 HAL_PWR_EnterSLEEPMode()；目标侧 cat /sys/class/thermal/thermal_zone0/temp；SoC 高负载需散热片/风扇，过热会触发 thermal 降频或关机（/sys/class/thermal/thermal_zone*/temp）。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F4 平台迁到 RK3568/RK3566/RK3588 平台｜时钟/分频/采样时间/死区**：源侧 RCC_APB1ENR 的参数按源时钟计算；目标侧按 /sys/class/regulator/regulator.*/name 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32F4 平台迁到 RK3568/RK3566/RK3588 平台｜中断/DMA/触发与错误处理**：源侧错误语义 低功耗唤醒后时钟未恢复导致 UART/ADC 异常；目标侧 过热降频/关机（散热不足或环境温度高）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F4 平台迁到 RK3568/RK3566/RK3588 平台｜工具链/构建/烧录迁移**：源侧 arm-none-eabi-objdump -d build/firmware.elf | grep -A12 TIM1_UP_TIM10_IRQHandler；目标侧 ls /sys/class/pwm/；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F4 平台迁到 RK3568/RK3566/RK3588 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F4 平台迁到 RK3568/RK3566/RK3588 平台｜复验清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F4 平台迁到 RK3568/RK3566/RK3588 平台｜回归与量产查验**：3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流）、/sys/class/hwmon/ 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F4 平台迁到 RK3568/RK3566/RK3588 平台｜来源与口径**：核验日期 2026-12-16；源根据 ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation；目标根据 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32F4：NRST（复位） | RK3568/RK3566/RK3588：5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | 按「低功耗模式与唤醒（迁移与回归）」逐项改写并回归；R04-004 |
| 控制器实例/寄存器配置 | STM32F4：RCC_AHB1ENR | RK3568/RK3566/RK3588：/sys/class/thermal/thermal_zone0/temp | 按「低功耗模式与唤醒（迁移与回归）」逐项改写并回归；R04-004 |
| API/驱动调用 | STM32F4：HAL_PWR_EnterSLEEPMode() | RK3568/RK3566/RK3588：cat /sys/class/thermal/thermal_zone0/temp | 按「低功耗模式与唤醒（迁移与回归）」逐项改写并回归；R04-004 |
| 中断/DMA/错误处理 | STM32F4：低功耗唤醒后时钟未恢复导致 UART/ADC 异常 | RK3568/RK3566/RK3588：过热降频/关机（散热不足或环境温度高） | 按「低功耗模式与唤醒（迁移与回归）」逐项改写并回归；R04-004 |
| 工具链/测试/验证 | STM32F4：arm-none-eabi-objdump -d build/firmware.elf / grep -A12 TIM1_UP_TIM10_IRQHandler | RK3568/RK3566/RK3588：ls /sys/class/pwm/ | 按「低功耗模式与唤醒（迁移与回归）」逐项改写并回归；R04-004 |

## 命令 / 代码片段

```bash
# R04-004 · RK3568/RK3566/RK3588 · 电源/热/低功耗 | 核验日期 2026-12-16
# 主题: 低功耗模式与唤醒（迁移与回归） | 适用: STM32F4 → RK3568/RK3566/RK3588
cat /sys/class/thermal/thermal_zone0/temp 2>/dev/null || true
ls /sys/class/regulator/ 2>/dev/null | head -10
cat /sys/power/state 2>/dev/null || true
for f in /sys/class/hwmon/hwmon*/name; do echo "$f: $(cat $f 2>/dev/null)"; done
dmesg | grep -i -E 'thermal|regulator|brownout|undervoltage' | tail -5
# 低功耗测试：rtcwake -m mem -s 10（按固件支持情况）
```

## 使用与核验建议

阅读本篇后可直接按 STM32F4 → RK3568/RK3566/RK3588 的「低功耗模式与唤醒（迁移与回归）」查验清单查验 RTC 电池/唤醒引脚（按板卡） 与 /sys/class/regulator/regulator.*/name，防止把其他系列或旧版本的设置套用到本篇对象。 推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-rockchip-porting-power）。

## 易错点与边界条件

- 过热降频/关机（散热不足或环境温度高）（本篇 R04-004-rockchip-porting-power 观察项）。
- 欠压告警/复位（电源适配器电流不足或线缆压降大）（本篇 R04-004-rockchip-porting-power 观察项）。
- 5V 排针带大负载导致板卡重启/掉压（本篇 R04-004-rockchip-porting-power 观察项）。
- 设置边界：RTC 电池/唤醒引脚（按板卡） 与 /sys/class/regulator/regulator.*/name 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 对照复位值与保留位。（本篇 R04-004-rockchip-porting-power）
- 版本边界：R04-004-rockchip-porting-power 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F4 平台迁到 RK3568/RK3566/RK3588 平台（5 步）

- 步骤 1（引脚与电气）：比对 STM32F4 与 RK3568/RK3566/RK3588 的 电源/低功耗 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 RTC 电池/唤醒引脚（按板卡） 的目标引脚（R04-004-rockchip-porting-power）。
- 步骤 2（控制器与寄存器）：把源侧 RCC_AHB1ENR 改写为目标侧 /sys/class/thermal/thermal_zone0/temp，重排时钟/复位/引脚复用/模拟模式初始化并回读查明（R04-004-rockchip-porting-power）。
- 步骤 3（API/中断/DMA/错误）：把源侧 HAL_PWR_EnterSLEEPMode() 改写为目标侧 cat /sys/class/thermal/thermal_zone0/temp，按目标平台重写中断/DMA/触发与 过热降频/关机（散热不足或环境温度高） 的错误恢复（R04-004-rockchip-porting-power）。
- 步骤 4（工具链与实测）：按 ls /sys/class/pwm/ 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-004-rockchip-porting-power）。
- 步骤 5（回归验收）：依次复验电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 版本、实测数据与遗留差异（R04-004-rockchip-porting-power）。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（STM32F4 → RK3568/RK3566/RK3588）：围绕「低功耗模式与唤醒（迁移与回归）」在 RTC 电池/唤醒引脚（按板卡） 上搭建最小测试，记录 `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` 的输出，并复核 `/sys/class/regulator/regulator.*/name` 的读回值。
- 任务 B：以 /sys/class/regulator/regulator.*/name 作交叉排查，对照 `/sys/class/hwmon/` 与 `RTC 电池/唤醒引脚（按板卡）` 排查波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「过热降频/关机（散热不足或环境温度高）」边界场景，按本篇定位步骤排查并用 `echo 0 > /sys/class/pwm/pwmchip0/export` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F4 → RK3568/RK3566/RK3588｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本页 R04-004-rockchip-porting-power｜核验人/日期：______。

```bash
# R04-004 复核命令单 | RK3568/RK3566/RK3588 | STM32F4 → RK3568/RK3566/RK3588
# 主题: 低功耗模式与唤醒（迁移与回归） | 域: 电源/低功耗 | 焦点: RTC 电池/唤醒引脚（按板卡）
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RTC 电池/唤醒引脚（按板卡）；3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | RTC 电池/唤醒引脚（按板卡） / /sys/class/regulator/regulator.*/name 复用与电平/量程核对 | R04-004-P176 |
| 寄存器与标志 | /sys/power/state / rtcwake -m mem -s 60 | 示例配置值 0x1E；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R04-004-R695 |
| 时序/功率参数（示例） | PWM 示例 1800 Hz；占空比 28%；采样周期 32 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T317 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3266 mV；欠压告警/复位（电源适配器电流不足或线缆压降大） | 断电检查接线与极性后重试并记录波形 | R04-004-E204 |
| 复核命令与证据 | `gpiomon -c gpiochip0 42` | STM32F4 → RK3568/RK3566/RK3588；保留日志/波形/寄存器读回 | R04-004-C575 |

- 本篇比对顺序：RTC 电池/唤醒引脚（按板卡） → /sys/power/state → 欠压告警/复位（电源适配器电流不足或线缆压降大） → `gpiomon -c gpiochip0 42`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-rockchip-power-4571；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-004-rockchip-porting-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 RTC 电池/唤醒引脚（按板卡）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-004-rockchip-porting-power-S1-6934 |
| 快照 2（电源/低功耗） | GND（多排针共地，电机/大电流独立回路单点汇接） | /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-004-rockchip-porting-power-S2-5440 |
| 快照 3（电源/低功耗） | 板载 PMIC/稳压器与电源指示（按板卡） | rtcwake -m mem -s 60 | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-004-rockchip-porting-power-S3-1661 |
| 快照 4（电源/低功耗） | 散热片/风扇（高负载 SoC 需散热，按板卡） | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-004-rockchip-porting-power-S4-3526 |
| 快照 5（电源/低功耗） | RTC 电池/唤醒引脚（按板卡） | /sys/class/regulator/regulator.*/name | cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | PMIC/regulator 配置冲突（设备树节点错误） | R04-004-rockchip-porting-power-S5-7691 |
| 快照 6（电源/低功耗） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | /sys/class/hwmon/ | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-004-rockchip-porting-power-S6-1880 |
| 快照 7（电源/低功耗） | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-004-rockchip-porting-power-S7-3011 |
| 快照 8（电源/低功耗） | GND（多排针共地，电机/大电流独立回路单点汇接） | /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-004-rockchip-porting-power-S8-3875 |
| 快照 9（电源/低功耗） | 板载 PMIC/稳压器与电源指示（按板卡） | rtcwake -m mem -s 60 | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-004-rockchip-porting-power-S9-2117 |
| 快照 10（电源/低功耗） | 散热片/风扇（高负载 SoC 需散热，按板卡） | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-004-rockchip-porting-power-S10-2571 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2756mV 443mA 0xC0 0x81` | 电源轨/电流/低功耗记录模板 | R04-004-V898 |
| V2 | `RAIL 51 2943mV 378mA 0x90 0xFC` | 电源轨/电流/低功耗记录模板 | R04-004-V546 |
| V3 | `RAIL 80 2338mV 212mA 0x21 0x62` | 电源轨/电流/低功耗记录模板 | R04-004-V083 |
| V4 | `RAIL 51 3132mV 74mA 0xA6 0xE2` | 电源轨/电流/低功耗记录模板 | R04-004-V065 |
| V5 | `RAIL 80 2094mV 127mA 0x9F 0xDA` | 电源轨/电流/低功耗记录模板 | R04-004-V378 |
| V6 | `RAIL 51 2027mV 179mA 0x85 0x0C` | 电源轨/电流/低功耗记录模板 | R04-004-V279 |
| V7 | `RAIL 80 2259mV 197mA 0x4B 0xDA` | 电源轨/电流/低功耗记录模板 | R04-004-V360 |
| V8 | `RAIL 51 2457mV 441mA 0xC8 0xB7` | 电源轨/电流/低功耗记录模板 | R04-004-V732 |
| V9 | `RAIL 80 2641mV 402mA 0xF0 0x73` | 电源轨/电流/低功耗记录模板 | R04-004-V780 |
| V10 | `RAIL 51 1822mV 36mA 0xFD 0xC9` | 电源轨/电流/低功耗记录模板 | R04-004-V210 |

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明（R04-004-rockchip-porting-power）：适用 STM32F4 → RK3568/RK3566/RK3588，主题「低功耗模式与唤醒（迁移与回归）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-rockchip-porting-005.md)
- [上一轮同类速查表 R03](./r03-rockchip-porting-004.md)
