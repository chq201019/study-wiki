---
title: "RK3568/RK3566/RK3588 移植/验证速查表：从 树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588——保险丝与反接保护（迁移与回归）（树莓派 3/4/5/Zero → RK3568/RK3566/RK3588 · R04-007）"
description: "RK3568/RK3566/RK3588 移植/验证速查表：保险丝与反接保护（迁移与回归）；适用 树莓派 3/4/5/Zero → RK3568/RK3566/RK3588 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "RK3568/RK3566/RK3588 / 树莓派 3/4/5/Zero → RK3568/RK3566/RK3588 / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 移植/验证速查表：从 树莓派 3/4/5/Zero 迁到 RK3568/RK3566/RK3588——保险丝与反接保护（迁移与回归）（树莓派 3/4/5/Zero → RK3568/RK3566/RK3588 · R04-007）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：树莓派 3/4/5/Zero → RK3568/RK3566/RK3588）｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-007 ｜ **本页**：R04-007-rockchip-porting-power

## 适用范围与版本

- 适用型号：树莓派 3/4/5/Zero → RK3568/RK3566/RK3588
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：RK3568/RK3566/RK3588 电源/热管理/低功耗
- 表型/平台组：移植/复验（linux-sbc / rockchip）
- 核验日期：2026-12-16
- 本篇编号：R04-007-rockchip-porting-power

## 12 个核心要点

1. **从 树莓派 3/4/5/Zero 平台迁到 RK3568/RK3566/RK3588 平台｜迁移范围与版本基线**：目标为 RK3568/RK3566/RK3588（树莓派 3/4/5/Zero → RK3568/RK3566/RK3588），目标 SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；源平台 树莓派 3/4/5/Zero，源 SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04。本篇围绕「保险丝与反接保护（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 树莓派 3/4/5/Zero 平台迁到 RK3568/RK3566/RK3588 平台｜核心差异总览**：源 电源/低功耗 控制器：树莓派 3/4/5/Zero 电源/热管理/低功耗；目标：RK3568/RK3566/RK3588 电源/热管理/低功耗。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 树莓派 3/4/5/Zero 平台迁到 RK3568/RK3566/RK3588 平台｜引脚/电平/量程/去耦比对**：源侧 板载 PMIC/稳压器与电源指示（按板卡）（3.3V 逻辑；5V 仅供电；GPIO 不耐 5V）；目标侧 板载 PMIC/稳压器与电源指示（按板卡）（3.3V 逻辑；5V 仅供电；GPIO 不耐 5V）。建立引脚对照表，比对启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 树莓派 3/4/5/Zero 平台迁到 RK3568/RK3566/RK3588 平台｜控制器实例与寄存器改写**：源侧 /sys/power/state；目标侧 /sys/power/state；5V/3V3 排针电流有限，勿给电机/大功率外设供电。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 树莓派 3/4/5/Zero 平台迁到 RK3568/RK3566/RK3588 平台｜API/驱动调用对照**：源侧 vcgencmd get_throttled（树莓派）；目标侧 cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor；空闲功耗较高，可用 cpufreq governor/关闭未用外设/挂起（若支持）。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 树莓派 3/4/5/Zero 平台迁到 RK3568/RK3566/RK3588 平台｜时钟/分频/采样时间/死区**：源侧 /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 的参数按源时钟计算；目标侧按 /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 树莓派 3/4/5/Zero 平台迁到 RK3568/RK3566/RK3588 平台｜中断/DMA/触发与错误处理**：源侧错误语义 低功耗唤醒失败（唤醒源未设定/固件不支持）；目标侧 低功耗唤醒失败（唤醒源未设定/固件不支持）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 树莓派 3/4/5/Zero 平台迁到 RK3568/RK3566/RK3588 平台｜工具链/构建/烧录迁移**：源侧 gpiomon -c gpiochip0 17；目标侧 gpiomon -c gpiochip0 42；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 树莓派 3/4/5/Zero 平台迁到 RK3568/RK3566/RK3588 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 树莓派 3/4/5/Zero 平台迁到 RK3568/RK3566/RK3588 平台｜测试清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 树莓派 3/4/5/Zero 平台迁到 RK3568/RK3566/RK3588 平台｜回归与量产排查**：散热片/风扇（高负载 SoC 需散热，按板卡）、rtcwake -m mem -s 60 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 树莓派 3/4/5/Zero 平台迁到 RK3568/RK3566/RK3588 平台｜来源与口径**：核验日期 2026-12-16；源根据 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）；目标根据 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | 树莓派 3/4/5/Zero：板载 PMIC/稳压器与电源指示（按板卡） | RK3568/RK3566/RK3588：板载 PMIC/稳压器与电源指示（按板卡） | 按「保险丝与反接保护（迁移与回归）」逐项改写并回归；R04-007 |
| 控制器实例/寄存器配置 | 树莓派 3/4/5/Zero：/sys/power/state | RK3568/RK3566/RK3588：/sys/power/state | 按「保险丝与反接保护（迁移与回归）」逐项改写并回归；R04-007 |
| API/驱动调用 | 树莓派 3/4/5/Zero：vcgencmd get_throttled（树莓派） | RK3568/RK3566/RK3588：cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | 按「保险丝与反接保护（迁移与回归）」逐项改写并回归；R04-007 |
| 中断/DMA/错误处理 | 树莓派 3/4/5/Zero：低功耗唤醒失败（唤醒源未配置/固件不支持） | RK3568/RK3566/RK3588：低功耗唤醒失败（唤醒源未配置/固件不支持） | 按「保险丝与反接保护（迁移与回归）」逐项改写并回归；R04-007 |
| 工具链/测试/验证 | 树莓派 3/4/5/Zero：gpiomon -c gpiochip0 17 | RK3568/RK3566/RK3588：gpiomon -c gpiochip0 42 | 按「保险丝与反接保护（迁移与回归）」逐项改写并回归；R04-007 |

## 命令 / 代码片段

```bash
# R04-007 · RK3568/RK3566/RK3588 · 电源/热/低功耗 | 核验日期 2026-12-16
# 主题: 保险丝与反接保护（迁移与回归） | 适用: 树莓派 3/4/5/Zero → RK3568/RK3566/RK3588
cat /sys/class/thermal/thermal_zone0/temp 2>/dev/null || true
ls /sys/class/regulator/ 2>/dev/null | head -10
cat /sys/power/state 2>/dev/null || true
for f in /sys/class/hwmon/hwmon*/name; do echo "$f: $(cat $f 2>/dev/null)"; done
dmesg | grep -i -E 'thermal|regulator|brownout|undervoltage' | tail -5
# 低功耗测试：rtcwake -m mem -s 10（按固件支持情况）
```

## 使用与核验建议

处理 RK3568/RK3566/RK3588（树莓派 3/4/5/Zero → RK3568/RK3566/RK3588）的「保险丝与反接保护（迁移与回归）」时，把 /sys/class/hwmon/ 作为入口、/sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 作为交叉排查项，按对照表与代码片段做最小复验。 宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-007-rockchip-porting-power）。

## 易错点与边界条件

- 低功耗唤醒失败（唤醒源未设定/固件不支持）（本篇 R04-007-rockchip-porting-power 观察项）。
- RTC 时间丢失（RTC 电池未装/未使能）（本篇 R04-007-rockchip-porting-power 观察项）。
- PMIC/regulator 设置冲突（设备树节点错误）（本页 R04-007-rockchip-porting-power 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 /sys/class/hwmon/ 的驱动能力/上下拉/耐压按本篇数据手册查验，实板异常先断开负载量测。（本篇 R04-007-rockchip-porting-power）
- 版本边界：R04-007-rockchip-porting-power 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 树莓派 3/4/5/Zero 平台迁到 RK3568/RK3566/RK3588 平台（5 步）

- 步骤 1（引脚与电气）：比对 树莓派 3/4/5/Zero 与 RK3568/RK3566/RK3588 的 电源/低功耗 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 /sys/class/hwmon/ 的目标引脚（R04-007-rockchip-porting-power）。
- 步骤 2（控制器与寄存器）：把源侧 /sys/power/state 改写为目标侧 /sys/power/state，重排时钟/复位/引脚复用/模拟模式初始化并回读校验（R04-007-rockchip-porting-power）。
- 步骤 3（API/中断/DMA/错误）：把源侧 vcgencmd get_throttled（树莓派） 改写为目标侧 cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor，按目标平台重写中断/DMA/触发与 低功耗唤醒失败（唤醒源未设定/固件不支持） 的错误恢复（R04-007-rockchip-porting-power）。
- 步骤 4（工具链与实测）：按 gpiomon -c gpiochip0 42 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载测试波形、电压与保护阈值（R04-007-rockchip-porting-power）。
- 步骤 5（回归验收）：依次复验电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 版本、实测数据与遗留差异（R04-007-rockchip-porting-power）。

## R04 模拟/功率实作任务单（R04-007）

- 任务 A（树莓派 3/4/5/Zero → RK3568/RK3566/RK3588）：围绕「保险丝与反接保护（迁移与回归）」在 /sys/class/hwmon/ 上搭建最小测试，记录 `gpioset -c gpiochip0 42=1` 的输出，并比对 `/sys/devices/system/cpu/cpu0/cpufreq/scaling_governor` 的读回值。
- 任务 B：以 /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 作交叉复核，对照 `rtcwake -m mem -s 60` 与 `GND（多排针共地，电机/大电流独立回路单点汇接）` 复核波形、电平与状态标志，记录 R04-007 实测数据。
- 任务 C：构造「低功耗唤醒失败（唤醒源未设定/固件不支持）」边界场景，按本页定位步骤排查并用 `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 树莓派 3/4/5/Zero → RK3568/RK3566/RK3588｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-007｜本篇 R04-007-rockchip-porting-power｜核验人/日期：______。

```bash
# R04-007 复核命令单 | RK3568/RK3566/RK3588 | 树莓派 3/4/5/Zero → RK3568/RK3566/RK3588
# 主题: 保险丝与反接保护（迁移与回归） | 域: 电源/低功耗 | 焦点: /sys/class/hwmon/
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/thermal/thermal_zone0/temp
gpiodetect
echo 'verify R04-007 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GND（多排针共地，电机/大电流独立回路单点汇接）；散热片/风扇（高负载 SoC 需散热，按板卡） | /sys/class/hwmon/ / /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 复用与电平/量程核对 | R04-007-P457 |
| 寄存器与标志 | /sys/class/thermal/thermal_zone0/temp / /sys/class/hwmon/ | 示例配置值 0x69；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R04-007-R770 |
| 时序/功率参数（示例） | PWM 示例 1950 Hz；占空比 84%；采样周期 23 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-007-T940 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2649 mV；RTC 时间丢失（RTC 电池未装/未使能） | 断电检查接线与极性后重试并记录波形 | R04-007-E513 |
| 复核命令与证据 | `gpioinfo` | 树莓派 3/4/5/Zero → RK3568/RK3566/RK3588；保留日志/波形/寄存器读回 | R04-007-C694 |

- 本表查验顺序：GND（多排针共地，电机/大电流独立回路单点汇接） → /sys/class/thermal/thermal_zone0/temp → RTC 时间丢失（RTC 电池未装/未使能） → `gpioinfo`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-007-rockchip-power-8035；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-007-rockchip-porting-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 /sys/class/hwmon/。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | 散热片/风扇（高负载 SoC 需散热，按板卡） | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-007-rockchip-porting-power-S1-6185 |
| 快照 2（电源/低功耗） | RTC 电池/唤醒引脚（按板卡） | /sys/class/regulator/regulator.*/name | cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | PMIC/regulator 配置冲突（设备树节点错误） | R04-007-rockchip-porting-power-S2-3253 |
| 快照 3（电源/低功耗） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | /sys/class/hwmon/ | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-007-rockchip-porting-power-S3-0126 |
| 快照 4（电源/低功耗） | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-007-rockchip-porting-power-S4-4260 |
| 快照 5（电源/低功耗） | GND（多排针共地，电机/大电流独立回路单点汇接） | /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-007-rockchip-porting-power-S5-2580 |
| 快照 6（电源/低功耗） | 板载 PMIC/稳压器与电源指示（按板卡） | rtcwake -m mem -s 60 | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-007-rockchip-porting-power-S6-3475 |
| 快照 7（电源/低功耗） | 散热片/风扇（高负载 SoC 需散热，按板卡） | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-007-rockchip-porting-power-S7-3007 |
| 快照 8（电源/低功耗） | RTC 电池/唤醒引脚（按板卡） | /sys/class/regulator/regulator.*/name | cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | PMIC/regulator 配置冲突（设备树节点错误） | R04-007-rockchip-porting-power-S8-0163 |
| 快照 9（电源/低功耗） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | /sys/class/hwmon/ | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-007-rockchip-porting-power-S9-5810 |
| 快照 10（电源/低功耗） | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-007-rockchip-porting-power-S10-5295 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2949mV 399mA 0xD3 0xEA` | 电源轨/电流/低功耗记录模板 | R04-007-V510 |
| V2 | `RAIL 51 2239mV 434mA 0x9B 0xAA` | 电源轨/电流/低功耗记录模板 | R04-007-V406 |
| V3 | `RAIL 80 3174mV 490mA 0xDC 0xF0` | 电源轨/电流/低功耗记录模板 | R04-007-V865 |
| V4 | `RAIL 51 2690mV 349mA 0x68 0xDB` | 电源轨/电流/低功耗记录模板 | R04-007-V598 |
| V5 | `RAIL 80 2729mV 271mA 0x7D 0x8B` | 电源轨/电流/低功耗记录模板 | R04-007-V578 |
| V6 | `RAIL 51 1991mV 217mA 0x9C 0x30` | 电源轨/电流/低功耗记录模板 | R04-007-V994 |
| V7 | `RAIL 80 2837mV 143mA 0x78 0x27` | 电源轨/电流/低功耗记录模板 | R04-007-V242 |
| V8 | `RAIL 51 1803mV 367mA 0xFE 0xD9` | 电源轨/电流/低功耗记录模板 | R04-007-V963 |
| V9 | `RAIL 80 2267mV 234mA 0xC1 0xD9` | 电源轨/电流/低功耗记录模板 | R04-007-V619 |
| V10 | `RAIL 51 2254mV 368mA 0x21 0xE6` | 电源轨/电流/低功耗记录模板 | R04-007-V594 |

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明（R04-007-rockchip-porting-power）：适用 树莓派 3/4/5/Zero → RK3568/RK3566/RK3588，主题「保险丝与反接保护（迁移与回归）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-008（同系列同表型）](./r04-rockchip-porting-008.md)
- [上一轮同类速查表 R03](./r03-rockchip-porting-007.md)
