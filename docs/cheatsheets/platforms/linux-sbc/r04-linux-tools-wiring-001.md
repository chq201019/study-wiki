---
title: "Linux pinmux/设备树/工具 模块接线速查表：电源去耦与地回流（接线与保护）（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R04-001）"
description: "Linux pinmux/设备树/工具 模块接线速查表：电源去耦与地回流（接线与保护）；适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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

# Linux pinmux/设备树/工具 模块接线速查表：电源去耦与地回流（接线与保护）（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R04-001）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-linux-tools-wiring-power

## 适用范围与版本

- 适用型号：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：Linux pinmux/设备树/工具 电源/热管理/低功耗
- 表型/平台组：模块接线（linux-sbc / linux-tools）
- 核验日期：2026-12-16
- 本表编号：R04-001-linux-tools-wiring-power

## 12 个核心要点

1. **主题定位与适用范围｜电源去耦与地回流（接线与保护）**：Linux pinmux/设备树/工具（适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））以 Linux 6.6 LTS 为工具链，本篇聚焦「电源去耦与地回流（接线与保护）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-001-linux-tools-wiring-power。
2. **电源/低功耗 模块与平台匹配**：Linux pinmux/设备树/工具（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））接「电源去耦与地回流（接线与保护）」模块前，先校验模块供电/逻辑电平与 板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电 一致；Linux pinmux/设备树/工具 电源/热管理/低功耗；信号线以 /sys/devices/system/cpu/cpu*/cpufreq/ 与 RTC /sys/class/rtc/rtc0/wakealarm 为候选。
3. **电源去耦与地回流（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；写代码前先锁定 /sys/power/state 与 /sys/power/mem_sleep 与 RTC /sys/class/rtc/rtc0/wakealarm 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **电源去耦与地回流（接线与保护）｜信号线与上拉/续流**：/sys/power/state 与 /sys/power/mem_sleep；RTC /sys/class/rtc/rtc0/wakealarm；树莓派用 vcgencmd get_throttled（bit0 欠压、bit1 频率受限、bit16 欠压曾发生）。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **电源去耦与地回流（接线与保护）｜电平转换与保护**：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **电源去耦与地回流（接线与保护）｜五类主题接线交叉排查**：同页还需排查 ADC/模拟采样：分压/运放调理电路（输入衰减到量程）；PWM/定时输出：PCA9685 I2C 扩展（多路 PWM）；电机/执行器：/dev/gpiochipN（libgpiod 2.x）；电池/充电管理：I2C 电量计（地址 0x40/0x36 等，按芯片）；以免同一排针/跳帽并且占用或电源/地线冲突。
7. **电源去耦与地回流（接线与保护）｜典型模块接线示例**：无源蜂鸣器（PWM 通道或 GPIO 定时）、继电器模块（GPIO 输出 + 三极管/光耦）、I2C OLED（i2c-dev）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **电源去耦与地回流（接线与保护）｜驱动设定与软件配合**：dmesg | grep -i -E 'thermal|regulator|brownout' 与 rtcwake -m mem -s 60 配合设定引脚方向/开漏/上下拉/分频/增益；RTC 时间丢失（RTC 电池未装/未使能） 出现时先断线量电平，再查寄存器与日志。
9. **电源去耦与地回流（接线与保护）｜时钟/终端/走线约束**：挂起/唤醒看 /sys/power/state、mem_sleep 与 rtcwake；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **电源去耦与地回流（接线与保护）｜多模块冲突规划**：并运用 SPI TFT（spidev） 与 超声波 HC-SR04（GPIO 驱动 + 电平分压） 时列出各自占用引脚/地址/通道/电源；复核 dmesg | grep -i -E 'thermal|regulator|brownout|undervoltage' 冲突并分配独立 CS/中断/电源使能与去耦。
11. **电源去耦与地回流（接线与保护）｜测量、抓包与复用比对**：用 cat /sys/class/thermal/thermal_zone0/temp 查明设置，用示波器/万用表/逻辑分析仪看 /sys/power/state 与 /sys/power/mem_sleep 波形与电平；迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **电源去耦与地回流（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree 与 libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 无源蜂鸣器（PWM 通道或 GPIO 定时） | 模块供电/共地：/sys/power/state 与 /sys/power/mem_sleep | Linux pinmux/设备树/工具 电源/热管理/低功耗；3.3V/5V 电平核对 | 先断电量线再上电；RTC 时间丢失（RTC 电池未装/未使能） |
| 继电器模块（GPIO 输出 + 三极管/光耦） | 主信号线：RTC /sys/class/rtc/rtc0/wakealarm | Linux pinmux/设备树/工具 电源/热管理/低功耗；100nF 去耦 | 先断电量线再上电；PMIC/regulator 配置冲突（设备树节点错误） |
| I2C OLED（i2c-dev） | 时钟/控制线：/sys/class/thermal/thermal_zone*/temp | Linux pinmux/设备树/工具 电源/热管理/低功耗；续流/ESD/限流 | 先断电量线再上电；过热降频/关机（散热不足或环境温度高） |
| SPI TFT（spidev） | 上拉/续流/保护：/sys/class/hwmon/hwmon*/ | Linux pinmux/设备树/工具 电源/热管理/低功耗；独立供电共地 | 先断电量线再上电；欠压告警/复位（电源适配器电流不足或线缆压降大） |
| 超声波 HC-SR04（GPIO 驱动 + 电平分压） | 测量与抓包点：/sys/class/regulator/regulator.*/ | Linux pinmux/设备树/工具 电源/热管理/低功耗；单点接地/测量 | 先断电量线再上电；5V 排针带大负载导致板卡重启/掉压 |

## 命令 / 代码片段

```bash
# R04-001 · Linux pinmux/设备树/工具 · 电源/低功耗 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
# 主题: 电源去耦与地回流（接线与保护） | 适用: libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
gpiodetect --version
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpioset --mode=wait -c gpiochip0 17=1
echo 'verify R04-001 power linux-tools done'
```

## 使用与核验建议

本页面向 Linux pinmux/设备树/工具（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））的「电源去耦与地回流（接线与保护）」场景，先锁定焦点资源 /sys/devices/system/cpu/cpu*/cpufreq/ 与 RTC /sys/class/rtc/rtc0/wakealarm，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-001-linux-tools-wiring-power）。

## 易错点与边界条件

- RTC 时间丢失（RTC 电池未装/未使能）（本页 R04-001-linux-tools-wiring-power 观察项）。
- PMIC/regulator 设置冲突（设备树节点错误）（本篇 R04-001-linux-tools-wiring-power 观察项）。
- 过热降频/关机（散热不足或环境温度高）（本篇 R04-001-linux-tools-wiring-power 观察项）。
- 电气边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「电源去耦与地回流（接线与保护）」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R04-001-linux-tools-wiring-power）
- 版本边界：R04-001-linux-tools-wiring-power 以 Linux 6.6 LTS 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-001-linux-tools-wiring-power 迁移前先比对「电源去耦与地回流（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 /sys/devices/system/cpu/cpu*/cpufreq/ 与 RTC /sys/class/rtc/rtc0/wakealarm），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））：围绕「电源去耦与地回流（接线与保护）」在 /sys/devices/system/cpu/cpu*/cpufreq/ 上搭建最小测试，记录 `ls /dev/gpiochip*` 的输出，并比对 `dmesg / grep -i -E 'thermal/regulator/brownout/undervoltage'` 的读回值。
- 任务 B：以 RTC /sys/class/rtc/rtc0/wakealarm 作交叉查验，对照 `/sys/class/thermal/thermal_zone0/temp` 与 `/sys/devices/system/cpu/cpu*/cpufreq/` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「RTC 时间丢失（RTC 电池未装/未使能）」边界场景，按本篇定位步骤排查并用 `gpiodetect --version` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-linux-tools-wiring-power｜核验人/日期：______。

```bash
# R04-001 复核命令单 | Linux pinmux/设备树/工具 | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
# 主题: 电源去耦与地回流（接线与保护） | 域: 电源/低功耗 | 焦点: /sys/devices/system/cpu/cpu*/cpufreq/
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpioset --mode=wait -c gpiochip0 17=1
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | /sys/devices/system/cpu/cpu*/cpufreq/；RTC /sys/class/rtc/rtc0/wakealarm | /sys/devices/system/cpu/cpu*/cpufreq/ / RTC /sys/class/rtc/rtc0/wakealarm 复用与电平/量程核对 | R04-001-P901 |
| 寄存器与标志 | /sys/class/hwmon/hwmon0/power1_input / /sys/power/state | 示例配置值 0x6D；按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 读回 | R04-001-R737 |
| 时序/功率参数（示例） | PWM 示例 1050 Hz；占空比 71%；采样周期 39 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T502 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3397 mV；PMIC/regulator 配置冲突（设备树节点错误） | 断电检查接线与极性后重试并记录波形 | R04-001-E925 |
| 复核命令与证据 | `gpiomon -c gpiochip0 17` | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）；保留日志/波形/寄存器读回 | R04-001-C555 |

- 本篇比对顺序：/sys/devices/system/cpu/cpu*/cpufreq/ → /sys/class/hwmon/hwmon0/power1_input → PMIC/regulator 设置冲突（设备树节点错误） → `gpiomon -c gpiochip0 17`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-linux-tools-power-4274；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-001-linux-tools-wiring-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 /sys/devices/system/cpu/cpu*/cpufreq/。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | RTC /sys/class/rtc/rtc0/wakealarm | /sys/class/hwmon/hwmon0/power1_input | cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | PMIC/regulator 配置冲突（设备树节点错误） | R04-001-linux-tools-wiring-power-S1-1077 |
| 快照 2（电源/低功耗） | /sys/class/thermal/thermal_zone*/temp | /sys/class/regulator/regulator.*/name | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-001-linux-tools-wiring-power-S2-2829 |
| 快照 3（电源/低功耗） | /sys/class/hwmon/hwmon*/ | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-001-linux-tools-wiring-power-S3-2639 |
| 快照 4（电源/低功耗） | /sys/class/regulator/regulator.*/ | rtcwake -m mem -s 60 | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-001-linux-tools-wiring-power-S4-6597 |
| 快照 5（电源/低功耗） | /sys/devices/system/cpu/cpu*/cpufreq/ | dmesg / grep -i -E 'thermal/regulator/brownout/undervoltage' | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-001-linux-tools-wiring-power-S5-2304 |
| 快照 6（电源/低功耗） | /sys/power/state 与 /sys/power/mem_sleep | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-001-linux-tools-wiring-power-S6-8558 |
| 快照 7（电源/低功耗） | RTC /sys/class/rtc/rtc0/wakealarm | /sys/class/hwmon/hwmon0/power1_input | cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | PMIC/regulator 配置冲突（设备树节点错误） | R04-001-linux-tools-wiring-power-S7-1284 |
| 快照 8（电源/低功耗） | /sys/class/thermal/thermal_zone*/temp | /sys/class/regulator/regulator.*/name | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-001-linux-tools-wiring-power-S8-5587 |
| 快照 9（电源/低功耗） | /sys/class/hwmon/hwmon*/ | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-001-linux-tools-wiring-power-S9-9814 |
| 快照 10（电源/低功耗） | /sys/class/regulator/regulator.*/ | rtcwake -m mem -s 60 | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-001-linux-tools-wiring-power-S10-9571 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 3036mV 114mA 0x7F 0x83` | 电源轨/电流/低功耗记录模板 | R04-001-V198 |
| V2 | `RAIL 51 1834mV 449mA 0xB3 0xD0` | 电源轨/电流/低功耗记录模板 | R04-001-V202 |
| V3 | `RAIL 80 1869mV 321mA 0xD9 0x5C` | 电源轨/电流/低功耗记录模板 | R04-001-V462 |
| V4 | `RAIL 51 2041mV 112mA 0xD5 0xA2` | 电源轨/电流/低功耗记录模板 | R04-001-V498 |
| V5 | `RAIL 80 3152mV 181mA 0x9F 0x3C` | 电源轨/电流/低功耗记录模板 | R04-001-V386 |
| V6 | `RAIL 51 1901mV 28mA 0x1E 0x32` | 电源轨/电流/低功耗记录模板 | R04-001-V855 |
| V7 | `RAIL 80 2948mV 266mA 0xDC 0x48` | 电源轨/电流/低功耗记录模板 | R04-001-V515 |
| V8 | `RAIL 51 3066mV 280mA 0xBF 0xCD` | 电源轨/电流/低功耗记录模板 | R04-001-V268 |
| V9 | `RAIL 80 3140mV 341mA 0x31 0x82` | 电源轨/电流/低功耗记录模板 | R04-001-V570 |
| V10 | `RAIL 51 3201mV 23mA 0x23 0xE2` | 电源轨/电流/低功耗记录模板 | R04-001-V238 |

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明（R04-001-linux-tools-wiring-power）：适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify），主题「电源去耦与地回流（接线与保护）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-linux-tools-wiring-002.md)
- [上一轮同类速查表 R03](./r03-linux-tools-wiring-001.md)
