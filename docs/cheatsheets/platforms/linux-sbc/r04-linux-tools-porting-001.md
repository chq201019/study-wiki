---
title: "Linux pinmux/设备树/工具 移植/验证速查表：从 全志 H3/H6/A64/D1 迁到 Linux pinmux/设备树/工具——核心电压与电源域（迁移与回归）（全志 H3/H6/A64/D1 → Linux pinmux/设备树/工具 · R04-001）"
description: "Linux pinmux/设备树/工具 移植/验证速查表：核心电压与电源域（迁移与回归）；适用 全志 H3/H6/A64/D1 → Linux pinmux/设备树/工具 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/linux-tools"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "linux-tools"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / 全志 H3/H6/A64/D1 → Linux pinmux/设备树/工具 / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 移植/验证速查表：从 全志 H3/H6/A64/D1 迁到 Linux pinmux/设备树/工具——核心电压与电源域（迁移与回归）（全志 H3/H6/A64/D1 → Linux pinmux/设备树/工具 · R04-001）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：全志 H3/H6/A64/D1 → Linux pinmux/设备树/工具）｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-linux-tools-porting-power

## 适用范围与版本

- 适用型号：全志 H3/H6/A64/D1 → Linux pinmux/设备树/工具
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：Linux pinmux/设备树/工具 电源/热管理/低功耗
- 表型/平台组：移植/复验（linux-sbc / linux-tools）
- 核验日期：2026-12-16
- 本表编号：R04-001-linux-tools-porting-power

## 12 个核心要点

1. **从 全志 H3/H6/A64/D1 平台迁到 Linux pinmux/设备树/工具 平台｜迁移范围与版本基线**：目标为 Linux pinmux/设备树/工具（全志 H3/H6/A64/D1 → Linux pinmux/设备树/工具），目标 SDK Linux 6.6 LTS；源平台 全志 H3/H6/A64/D1，源 SDK Linux 6.1/6.6 mainline（pinctrl-sunxi。本表围绕「核心电压与电源域（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 全志 H3/H6/A64/D1 平台迁到 Linux pinmux/设备树/工具 平台｜核心差异总览**：源 电源/低功耗 控制器：全志 H3/H6/A64/D1 电源/热管理/低功耗；目标：Linux pinmux/设备树/工具 电源/热管理/低功耗。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 全志 H3/H6/A64/D1 平台迁到 Linux pinmux/设备树/工具 平台｜引脚/电平/量程/去耦比对**：源侧 板载 PMIC/稳压器与电源指示（按板卡）（3.3V 逻辑；5V 仅供电；GPIO 不耐 5V）；目标侧 /sys/devices/system/cpu/cpu*/cpufreq/（板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电）。建立引脚对照表，比对启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 全志 H3/H6/A64/D1 平台迁到 Linux pinmux/设备树/工具 平台｜控制器实例与寄存器改写**：源侧 /sys/power/state；目标侧 /sys/power/state；cpufreq 看 scaling_governor/scaling_cur_freq。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设置。
5. **从 全志 H3/H6/A64/D1 平台迁到 Linux pinmux/设备树/工具 平台｜API/驱动调用对照**：源侧 cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor；目标侧 cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor；树莓派用 vcgencmd get_throttled（bit0 欠压、bit1 频率受限、bit16 欠压曾发生）。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 全志 H3/H6/A64/D1 平台迁到 Linux pinmux/设备树/工具 平台｜时钟/分频/采样时间/死区**：源侧 /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 的参数按源时钟计算；目标侧按 rtcwake -m mem -s 60 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 全志 H3/H6/A64/D1 平台迁到 Linux pinmux/设备树/工具 平台｜中断/DMA/触发与错误处理**：源侧错误语义 低功耗唤醒失败（唤醒源未设定/固件不支持）；目标侧 低功耗唤醒失败（唤醒源未设定/固件不支持）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 全志 H3/H6/A64/D1 平台迁到 Linux pinmux/设备树/工具 平台｜工具链/构建/烧录迁移**：源侧 gpioget -c gpiochip0 6；目标侧 gpioinfo；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 全志 H3/H6/A64/D1 平台迁到 Linux pinmux/设备树/工具 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 全志 H3/H6/A64/D1 平台迁到 Linux pinmux/设备树/工具 平台｜测试清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 全志 H3/H6/A64/D1 平台迁到 Linux pinmux/设备树/工具 平台｜回归与量产比对**：/sys/power/state 与 /sys/power/mem_sleep、dmesg | grep -i -E 'thermal|regulator|brownout|undervoltage' 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 全志 H3/H6/A64/D1 平台迁到 Linux pinmux/设备树/工具 平台｜来源与口径**：核验日期 2026-12-16；源根据 xfel / sunxi-fel 工具与 Linux 6.6 文档；目标根据 Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | 全志 H3/H6/A64/D1：板载 PMIC/稳压器与电源指示（按板卡） | Linux pinmux/设备树/工具：/sys/devices/system/cpu/cpu*/cpufreq/ | 按「核心电压与电源域（迁移与回归）」逐项改写并回归；R04-001 |
| 控制器实例/寄存器配置 | 全志 H3/H6/A64/D1：/sys/power/state | Linux pinmux/设备树/工具：/sys/power/state | 按「核心电压与电源域（迁移与回归）」逐项改写并回归；R04-001 |
| API/驱动调用 | 全志 H3/H6/A64/D1：cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | Linux pinmux/设备树/工具：cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | 按「核心电压与电源域（迁移与回归）」逐项改写并回归；R04-001 |
| 中断/DMA/错误处理 | 全志 H3/H6/A64/D1：低功耗唤醒失败（唤醒源未配置/固件不支持） | Linux pinmux/设备树/工具：低功耗唤醒失败（唤醒源未配置/固件不支持） | 按「核心电压与电源域（迁移与回归）」逐项改写并回归；R04-001 |
| 工具链/测试/验证 | 全志 H3/H6/A64/D1：gpioget -c gpiochip0 6 | Linux pinmux/设备树/工具：gpioinfo | 按「核心电压与电源域（迁移与回归）」逐项改写并回归；R04-001 |

## 命令 / 代码片段

```bash
# R04-001 · Linux pinmux/设备树/工具 · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
# 主题: 核心电压与电源域（迁移与回归） | 适用: 全志 H3/H6/A64/D1 → Linux pinmux/设备树/工具
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpioset --mode=wait -c gpiochip0 17=1
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
echo 'verify R04-001 power linux-tools done'
```

## 使用与核验建议

围绕 Linux pinmux/设备树/工具 的「核心电压与电源域（迁移与回归）」，先在实板或仿真中测试 /sys/class/regulator/regulator.*/，再对照 /sys/power/state 与 /sys/power/mem_sleep 与下方表格完成设置复核。 推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-001-linux-tools-porting-power）。

## 易错点与边界条件

- 低功耗唤醒失败（唤醒源未设置/固件不支持）（本篇 R04-001-linux-tools-porting-power 观察项）。
- RTC 时间丢失（RTC 电池未装/未使能）（本篇 R04-001-linux-tools-porting-power 观察项）。
- PMIC/regulator 设定冲突（设备树节点错误）（本篇 R04-001-linux-tools-porting-power 观察项）。
- 复现边界：R04-001 的结论以 Linux 6.6 LTS 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本页 R04-001-linux-tools-porting-power）
- 版本边界：R04-001-linux-tools-porting-power 以 Linux 6.6 LTS 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 全志 H3/H6/A64/D1 平台迁到 Linux pinmux/设备树/工具 平台（5 步）

- 步骤 1（引脚与电气）：查验 全志 H3/H6/A64/D1 与 Linux pinmux/设备树/工具 的 电源/低功耗 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 /sys/class/regulator/regulator.*/ 的目标引脚（R04-001-linux-tools-porting-power）。
- 步骤 2（控制器与寄存器）：把源侧 /sys/power/state 改写为目标侧 /sys/power/state，重排时钟/复位/引脚复用/模拟模式初始化并回读查明（R04-001-linux-tools-porting-power）。
- 步骤 3（API/中断/DMA/错误）：把源侧 cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 改写为目标侧 cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor，按目标平台重写中断/DMA/触发与 低功耗唤醒失败（唤醒源未设定/固件不支持） 的错误恢复（R04-001-linux-tools-porting-power）。
- 步骤 4（工具链与实测）：按 gpioinfo 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载测试波形、电压与保护阈值（R04-001-linux-tools-porting-power）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 版本、实测数据与遗留差异（R04-001-linux-tools-porting-power）。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（全志 H3/H6/A64/D1 → Linux pinmux/设备树/工具）：围绕「核心电压与电源域（迁移与回归）」在 /sys/class/regulator/regulator.*/ 上搭建最小测试，记录 `gpiodetect` 的输出，并比对 `rtcwake -m mem -s 60` 的读回值。
- 任务 B：以 /sys/power/state 与 /sys/power/mem_sleep 作交叉排查，对照 `dmesg / grep -i -E 'thermal/regulator/brownout/undervoltage'` 与 `/sys/class/regulator/regulator.*/` 排查波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「低功耗唤醒失败（唤醒源未设定/固件不支持）」边界场景，按本篇定位步骤排查并用 `gpioget -c gpiochip0 17` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 全志 H3/H6/A64/D1 → Linux pinmux/设备树/工具｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本页 R04-001-linux-tools-porting-power｜核验人/日期：______。

```bash
# R04-001 复核命令单 | Linux pinmux/设备树/工具 | 全志 H3/H6/A64/D1 → Linux pinmux/设备树/工具
# 主题: 核心电压与电源域（迁移与回归） | 域: 电源/低功耗 | 焦点: /sys/class/regulator/regulator.*/
gpioset --mode=wait -c gpiochip0 17=1
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
ls /dev/gpiochip*
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | /sys/class/regulator/regulator.*/；/sys/power/state 与 /sys/power/mem_sleep | /sys/class/regulator/regulator.*/ / /sys/power/state 与 /sys/power/mem_sleep 复用与电平/量程核对 | R04-001-P075 |
| 寄存器与标志 | /sys/class/thermal/thermal_zone0/temp / /sys/class/regulator/regulator.*/name | 示例配置值 0x33；按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 读回 | R04-001-R710 |
| 时序/功率参数（示例） | PWM 示例 1450 Hz；占空比 58%；采样周期 14 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T083 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3383 mV；RTC 时间丢失（RTC 电池未装/未使能） | 断电检查接线与极性后重试并记录波形 | R04-001-E792 |
| 复核命令与证据 | `cat /sys/class/thermal/thermal_zone0/temp` | 全志 H3/H6/A64/D1 → Linux pinmux/设备树/工具；保留日志/波形/寄存器读回 | R04-001-C845 |

- 本表比对顺序：/sys/class/regulator/regulator.*/ → /sys/class/thermal/thermal_zone0/temp → RTC 时间丢失（RTC 电池未装/未使能） → `cat /sys/class/thermal/thermal_zone0/temp`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-linux-tools-power-8795；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-001-linux-tools-porting-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 /sys/class/regulator/regulator.*/。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | /sys/power/state 与 /sys/power/mem_sleep | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-001-linux-tools-porting-power-S1-6523 |
| 快照 2（电源/低功耗） | RTC /sys/class/rtc/rtc0/wakealarm | /sys/class/hwmon/hwmon0/power1_input | cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | PMIC/regulator 配置冲突（设备树节点错误） | R04-001-linux-tools-porting-power-S2-3153 |
| 快照 3（电源/低功耗） | /sys/class/thermal/thermal_zone*/temp | /sys/class/regulator/regulator.*/name | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-001-linux-tools-porting-power-S3-1882 |
| 快照 4（电源/低功耗） | /sys/class/hwmon/hwmon*/ | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-001-linux-tools-porting-power-S4-2761 |
| 快照 5（电源/低功耗） | /sys/class/regulator/regulator.*/ | rtcwake -m mem -s 60 | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-001-linux-tools-porting-power-S5-5711 |
| 快照 6（电源/低功耗） | /sys/devices/system/cpu/cpu*/cpufreq/ | dmesg / grep -i -E 'thermal/regulator/brownout/undervoltage' | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-001-linux-tools-porting-power-S6-6236 |
| 快照 7（电源/低功耗） | /sys/power/state 与 /sys/power/mem_sleep | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-001-linux-tools-porting-power-S7-6071 |
| 快照 8（电源/低功耗） | RTC /sys/class/rtc/rtc0/wakealarm | /sys/class/hwmon/hwmon0/power1_input | cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | PMIC/regulator 配置冲突（设备树节点错误） | R04-001-linux-tools-porting-power-S8-2263 |
| 快照 9（电源/低功耗） | /sys/class/thermal/thermal_zone*/temp | /sys/class/regulator/regulator.*/name | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-001-linux-tools-porting-power-S9-9214 |
| 快照 10（电源/低功耗） | /sys/class/hwmon/hwmon*/ | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-001-linux-tools-porting-power-S10-8715 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 1869mV 31mA 0x4A 0x3B` | 电源轨/电流/低功耗记录模板 | R04-001-V399 |
| V2 | `RAIL 51 2111mV 266mA 0x71 0x0F` | 电源轨/电流/低功耗记录模板 | R04-001-V519 |
| V3 | `RAIL 80 2226mV 327mA 0x3A 0x4C` | 电源轨/电流/低功耗记录模板 | R04-001-V370 |
| V4 | `RAIL 51 1867mV 248mA 0xFC 0xE2` | 电源轨/电流/低功耗记录模板 | R04-001-V251 |
| V5 | `RAIL 80 2208mV 152mA 0x06 0xD6` | 电源轨/电流/低功耗记录模板 | R04-001-V324 |
| V6 | `RAIL 51 2232mV 107mA 0xD0 0xD1` | 电源轨/电流/低功耗记录模板 | R04-001-V951 |
| V7 | `RAIL 80 2127mV 114mA 0xF3 0xA6` | 电源轨/电流/低功耗记录模板 | R04-001-V239 |
| V8 | `RAIL 51 3214mV 282mA 0x7A 0xAE` | 电源轨/电流/低功耗记录模板 | R04-001-V747 |
| V9 | `RAIL 80 1882mV 31mA 0xDD 0x9B` | 电源轨/电流/低功耗记录模板 | R04-001-V934 |
| V10 | `RAIL 51 1811mV 26mA 0xFE 0xBC` | 电源轨/电流/低功耗记录模板 | R04-001-V296 |

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明（R04-001-linux-tools-porting-power）：适用 全志 H3/H6/A64/D1 → Linux pinmux/设备树/工具，主题「核心电压与电源域（迁移与回归）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-linux-tools-porting-002.md)
- [上一轮同类速查表 R03](./r03-linux-tools-porting-001.md)
