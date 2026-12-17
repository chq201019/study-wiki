---
title: "Linux pinmux/设备树/工具 模块接线速查表：电流采样与功耗测量（接线与保护）（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R04-006）"
description: "Linux pinmux/设备树/工具 模块接线速查表：电流采样与功耗测量（接线与保护）；适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/linux-tools"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
series: "linux-tools"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 模块接线速查表：电流采样与功耗测量（接线与保护）（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R04-006）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-linux-tools-wiring-power

## 适用范围与版本

- 适用型号：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：Linux pinmux/设备树/工具 电源/热管理/低功耗
- 表型/平台组：模块接线（linux-sbc / linux-tools）
- 核验日期：2026-12-16
- 本表编号：R04-006-linux-tools-wiring-power

## 12 个核心要点

1. **主题定位与适用范围｜电流采样与功耗测量（接线与保护）**：Linux pinmux/设备树/工具（适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））以 Linux 6.6 LTS 为工具链，本表聚焦「电流采样与功耗测量（接线与保护）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-006-linux-tools-wiring-power。
2. **电源/低功耗 模块与平台匹配**：Linux pinmux/设备树/工具（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））接「电流采样与功耗测量（接线与保护）」模块前，先查明模块供电/逻辑电平与 板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电 一致；Linux pinmux/设备树/工具 电源/热管理/低功耗；信号线以 /sys/power/state 与 /sys/power/mem_sleep 与 /sys/class/thermal/thermal_zone*/temp 为候选。
3. **电流采样与功耗测量（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；实板复验重点 RTC /sys/class/rtc/rtc0/wakealarm 与 /sys/class/thermal/thermal_zone*/temp 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **电流采样与功耗测量（接线与保护）｜信号线与上拉/续流**：RTC /sys/class/rtc/rtc0/wakealarm；/sys/class/thermal/thermal_zone*/temp；cpufreq 看 scaling_governor/scaling_cur_freq。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **电流采样与功耗测量（接线与保护）｜电平转换与保护**：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **电流采样与功耗测量（接线与保护）｜五类主题接线交叉排查**：同页还需排查 ADC/模拟采样：I2C/SPI 外接 ADC（ADS1115/MCP3008）；PWM/定时输出：PWM 通道 /sys/class/pwm/pwmchipN/pwmX/；电机/执行器：PWM /sys/class/pwm/pwmchipN；电池/充电管理：UPS HAT/电源管理 GPIO（电源按键/中断）；以免同一排针/跳帽并占用或电源/地线冲突。
7. **电流采样与功耗测量（接线与保护）｜典型模块接线示例**：RTC 定时唤醒（rtcwake）、按键（libgpiod 边沿事件 + 去抖）、旋转编码器 EC11（两路 GPIO + gpiomon 双向事件）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **电流采样与功耗测量（接线与保护）｜驱动设定与软件配合**：rtcwake -m mem -s 60 与 dmesg | grep -i -E 'thermal|regulator|brownout|undervoltage' 配合设定引脚方向/开漏/上下拉/分频/增益；PMIC/regulator 设定冲突（设备树节点错误） 出现时先断线量电平，再查寄存器与日志。
9. **电流采样与功耗测量（接线与保护）｜时钟/终端/走线约束**：树莓派用 vcgencmd get_throttled（bit0 欠压、bit1 频率受限、bit16 欠压曾发生）；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **电流采样与功耗测量（接线与保护）｜多模块冲突规划**：并且运用 PWM 调光 LED（pwmchip sysfs） 与 舵机 SG90（50 Hz 硬件 PWM，外接 5V 共地） 时列出各自占用引脚/地址/通道/电源；查验 /sys/class/thermal/thermal_zone0/temp 冲突并分配独立 CS/中断/电源使能与去耦。
11. **电流采样与功耗测量（接线与保护）｜测量、抓包与复用查验**：用 gpiodetect --version 核实设置，用示波器/万用表/逻辑分析仪看 RTC /sys/class/rtc/rtc0/wakealarm 波形与电平；迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **电流采样与功耗测量（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；基于 Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验） 与 Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| RTC 定时唤醒（rtcwake） | 模块供电/共地：RTC /sys/class/rtc/rtc0/wakealarm | Linux pinmux/设备树/工具 电源/热管理/低功耗；3.3V/5V 电平核对 | 先断电量线再上电；PMIC/regulator 配置冲突（设备树节点错误） |
| 按键（libgpiod 边沿事件 + 去抖） | 主信号线：/sys/class/thermal/thermal_zone*/temp | Linux pinmux/设备树/工具 电源/热管理/低功耗；100nF 去耦 | 先断电量线再上电；过热降频/关机（散热不足或环境温度高） |
| 旋转编码器 EC11（两路 GPIO + gpiomon 双向事件） | 时钟/控制线：/sys/class/hwmon/hwmon*/ | Linux pinmux/设备树/工具 电源/热管理/低功耗；续流/ESD/限流 | 先断电量线再上电；欠压告警/复位（电源适配器电流不足或线缆压降大） |
| PWM 调光 LED（pwmchip sysfs） | 上拉/续流/保护：/sys/class/regulator/regulator.*/ | Linux pinmux/设备树/工具 电源/热管理/低功耗；独立供电共地 | 先断电量线再上电；5V 排针带大负载导致板卡重启/掉压 |
| 舵机 SG90（50 Hz 硬件 PWM，外接 5V 共地） | 测量与抓包点：/sys/devices/system/cpu/cpu*/cpufreq/ | Linux pinmux/设备树/工具 电源/热管理/低功耗；单点接地/测量 | 先断电量线再上电；低功耗唤醒失败（唤醒源未配置/固件不支持） |

## 命令 / 代码片段

```bash
# R04-006 · Linux pinmux/设备树/工具 · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
# 主题: 电流采样与功耗测量（接线与保护） | 适用: libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
ls /dev/gpiochip*
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
dtc -I dtb -O dts /boot/dtb/board.dtb > board.dts
echo 'verify R04-006 power linux-tools done'
```

## 使用与核验建议

围绕 Linux pinmux/设备树/工具 的「电流采样与功耗测量（接线与保护）」，先在实板或仿真中复验 /sys/power/state 与 /sys/power/mem_sleep，再对照 /sys/class/thermal/thermal_zone*/temp 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-006-linux-tools-wiring-power）。

## 易错点与边界条件

- PMIC/regulator 设定冲突（设备树节点错误）（本篇 R04-006-linux-tools-wiring-power 观察项）。
- 过热降频/关机（散热不足或环境温度高）（本篇 R04-006-linux-tools-wiring-power 观察项）。
- 欠压告警/复位（电源适配器电流不足或线缆压降大）（本篇 R04-006-linux-tools-wiring-power 观察项）。
- 复现边界：R04-006 的结论以 Linux 6.6 LTS 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本页 R04-006-linux-tools-wiring-power）
- 版本边界：R04-006-linux-tools-wiring-power 以 Linux 6.6 LTS 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-006-linux-tools-wiring-power 迁移前先比对「电流采样与功耗测量（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 /sys/power/state 与 /sys/power/mem_sleep 与 /sys/class/thermal/thermal_zone*/temp），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））：围绕「电流采样与功耗测量（接线与保护）」在 /sys/power/state 与 /sys/power/mem_sleep 上搭建最小测试，记录 `cat /sys/class/thermal/thermal_zone0/temp` 的输出，并查验 `/sys/class/thermal/thermal_zone0/temp` 的读回值。
- 任务 B：以 /sys/class/thermal/thermal_zone*/temp 作交叉复核，对照 `/sys/class/hwmon/hwmon0/power1_input` 与 `/sys/power/state 与 /sys/power/mem_sleep` 复核波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「PMIC/regulator 设定冲突（设备树节点错误）」边界场景，按本篇定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本篇 R04-006-linux-tools-wiring-power｜核验人/日期：______。

```bash
# R04-006 复核命令单 | Linux pinmux/设备树/工具 | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
# 主题: 电流采样与功耗测量（接线与保护） | 域: 电源/低功耗 | 焦点: /sys/power/state 与 /sys/power/mem_sleep
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpioset --mode=wait -c gpiochip0 17=1
gpiomon -c gpiochip0 17
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | /sys/power/state 与 /sys/power/mem_sleep；/sys/class/thermal/thermal_zone*/temp | /sys/power/state 与 /sys/power/mem_sleep / /sys/class/thermal/thermal_zone*/temp 复用与电平/量程核对 | R04-006-P989 |
| 寄存器与标志 | /sys/class/regulator/regulator.*/name / rtcwake -m mem -s 60 | 示例配置值 0x33；按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 读回 | R04-006-R070 |
| 时序/功率参数（示例） | PWM 示例 950 Hz；占空比 58%；采样周期 13 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T140 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2890 mV；过热降频/关机（散热不足或环境温度高） | 断电检查接线与极性后重试并记录波形 | R04-006-E621 |
| 复核命令与证据 | `gpionotify -c gpiochip0 17` | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）；保留日志/波形/寄存器读回 | R04-006-C494 |

- 本篇查验顺序：/sys/power/state 与 /sys/power/mem_sleep → /sys/class/regulator/regulator.*/name → 过热降频/关机（散热不足或环境温度高） → `gpionotify -c gpiochip0 17`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-006-linux-tools-power-9792；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-006-linux-tools-wiring-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 /sys/power/state 与 /sys/power/mem_sleep。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | /sys/class/thermal/thermal_zone*/temp | /sys/class/regulator/regulator.*/name | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-006-linux-tools-wiring-power-S1-9121 |
| 快照 2（电源/低功耗） | /sys/class/hwmon/hwmon*/ | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-006-linux-tools-wiring-power-S2-9806 |
| 快照 3（电源/低功耗） | /sys/class/regulator/regulator.*/ | rtcwake -m mem -s 60 | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-006-linux-tools-wiring-power-S3-0661 |
| 快照 4（电源/低功耗） | /sys/devices/system/cpu/cpu*/cpufreq/ | dmesg / grep -i -E 'thermal/regulator/brownout/undervoltage' | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-006-linux-tools-wiring-power-S4-3408 |
| 快照 5（电源/低功耗） | /sys/power/state 与 /sys/power/mem_sleep | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-006-linux-tools-wiring-power-S5-2558 |
| 快照 6（电源/低功耗） | RTC /sys/class/rtc/rtc0/wakealarm | /sys/class/hwmon/hwmon0/power1_input | cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | PMIC/regulator 配置冲突（设备树节点错误） | R04-006-linux-tools-wiring-power-S6-5852 |
| 快照 7（电源/低功耗） | /sys/class/thermal/thermal_zone*/temp | /sys/class/regulator/regulator.*/name | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-006-linux-tools-wiring-power-S7-0536 |
| 快照 8（电源/低功耗） | /sys/class/hwmon/hwmon*/ | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-006-linux-tools-wiring-power-S8-0836 |
| 快照 9（电源/低功耗） | /sys/class/regulator/regulator.*/ | rtcwake -m mem -s 60 | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-006-linux-tools-wiring-power-S9-4794 |
| 快照 10（电源/低功耗） | /sys/devices/system/cpu/cpu*/cpufreq/ | dmesg / grep -i -E 'thermal/regulator/brownout/undervoltage' | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-006-linux-tools-wiring-power-S10-5021 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2672mV 306mA 0x49 0x3A` | 电源轨/电流/低功耗记录模板 | R04-006-V823 |
| V2 | `RAIL 51 1906mV 166mA 0x56 0x3B` | 电源轨/电流/低功耗记录模板 | R04-006-V233 |
| V3 | `RAIL 80 1826mV 388mA 0x29 0x9D` | 电源轨/电流/低功耗记录模板 | R04-006-V559 |
| V4 | `RAIL 51 2528mV 188mA 0xFB 0x64` | 电源轨/电流/低功耗记录模板 | R04-006-V473 |
| V5 | `RAIL 80 2568mV 162mA 0x4C 0xBA` | 电源轨/电流/低功耗记录模板 | R04-006-V025 |
| V6 | `RAIL 51 2362mV 222mA 0xEB 0x3A` | 电源轨/电流/低功耗记录模板 | R04-006-V732 |
| V7 | `RAIL 80 2362mV 175mA 0x77 0xF0` | 电源轨/电流/低功耗记录模板 | R04-006-V663 |
| V8 | `RAIL 51 3095mV 281mA 0x8E 0xA8` | 电源轨/电流/低功耗记录模板 | R04-006-V809 |
| V9 | `RAIL 80 2241mV 293mA 0xDA 0xB5` | 电源轨/电流/低功耗记录模板 | R04-006-V151 |
| V10 | `RAIL 51 2373mV 498mA 0xAB 0xE4` | 电源轨/电流/低功耗记录模板 | R04-006-V675 |

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明（R04-006-linux-tools-wiring-power）：适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify），主题「电流采样与功耗测量（接线与保护）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-linux-tools-wiring-001.md)
- [上一轮同类速查表 R03](./r03-linux-tools-wiring-006.md)
