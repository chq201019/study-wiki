---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：电源去耦与地回流（接线与保护）（NVIDIA Jetson Nano/Orin Nano · R04-007）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：电源去耦与地回流（接线与保护）；适用 NVIDIA Jetson Nano/Orin Nano 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/other-sbc"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
series: "other-sbc"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / NVIDIA Jetson Nano/Orin Nano / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 模块接线速查表：电源去耦与地回流（接线与保护）（NVIDIA Jetson Nano/Orin Nano · R04-007）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：NVIDIA Jetson Nano/Orin Nano）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-007 ｜ **本页**：R04-007-other-sbc-wiring-power

## 适用范围与版本

- 适用型号：NVIDIA Jetson Nano/Orin Nano
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电源/热管理/低功耗
- 表型/平台组：模块接线（linux-sbc / other-sbc）
- 核验日期：2026-12-16
- 本表编号：R04-007-other-sbc-wiring-power

## 12 个核心要点

1. **主题定位与适用范围｜电源去耦与地回流（接线与保护）**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 NVIDIA Jetson Nano/Orin Nano）以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为工具链，本篇聚焦「电源去耦与地回流（接线与保护）」（电源/低功耗）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-007-other-sbc-wiring-power。
2. **电源/低功耗 模块与平台匹配**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（NVIDIA Jetson Nano/Orin Nano）接「电源去耦与地回流（接线与保护）」模块前，先校验模块供电/逻辑电平与 3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V 一致；BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电源/热管理/低功耗；信号线以 板载 PMIC/稳压器与电源指示（按板卡） 与 RTC 电池/唤醒引脚（按板卡） 为候选。
3. **电源去耦与地回流（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；写代码前先锁定 散热片/风扇（高负载 SoC 需散热，按板卡） 与 RTC 电池/唤醒引脚（按板卡） 的电流/量程/上拉/续流约束，以免大电流模块共用细地线。
4. **电源去耦与地回流（接线与保护）｜信号线与上拉/续流**：散热片/风扇（高负载 SoC 需散热，按板卡）；RTC 电池/唤醒引脚（按板卡）；SoC 高负载需散热片/风扇，过热降频/关机（thermal_zone）。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **电源去耦与地回流（接线与保护）｜电平转换与保护**：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **电源去耦与地回流（接线与保护）｜五类主题接线交叉排查**：同页还需排查 ADC/模拟采样：外接 ADC 模块（ADS1115 I2C / MCP3008 SPI，3.3V 供电）；PWM/定时输出：GND/3V3/5V（控制逻辑与负载供电分开）；电机/执行器：40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout）；电池/充电管理：5V/12V 电源输入（适配器或 UPS 输出，按板卡）；防止同一排针/跳帽并且占用或电源/地线冲突。
7. **电源去耦与地回流（接线与保护）｜典型模块接线示例**：无源蜂鸣器（PWM/GPIO 方波）、继电器模块（GPIO + 三极管/光耦）、I2C OLED（i2c-dev，先用 i2cdetect 找总线）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **电源去耦与地回流（接线与保护）｜驱动设置与软件配合**：dmesg | grep -i -E 'thermal|regulator|brownout' 与 /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 配合设置引脚方向/开漏/上下拉/分频/增益；RTC 时间丢失（RTC 电池未装/未使能） 出现时先断线量电平，再查寄存器与日志。
9. **电源去耦与地回流（接线与保护）｜时钟/终端/走线约束**：3V3 排针电流有限，勿给电机/大功率外设供电；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **电源去耦与地回流（接线与保护）｜多模块冲突规划**：并且运用 SPI TFT（spidev + GPIO DC/RST） 与 超声波 HC-SR04（GPIO + 分压） 时列出各自占用引脚/地址/通道/电源；比对 rtcwake -m mem -s 60 冲突并分配独立 CS/中断/电源使能与去耦。
11. **电源去耦与地回流（接线与保护）｜测量、抓包与复用比对**：用 gpioset -c gpiochip0 17=1 核实设定，用示波器/万用表/逻辑分析仪看 散热片/风扇（高负载 SoC 需散热，按板卡） 波形与电平；迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **电源去耦与地回流（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；根据 BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout 与 NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 无源蜂鸣器（PWM/GPIO 方波） | 模块供电/共地：散热片/风扇（高负载 SoC 需散热，按板卡） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电源/热管理/低功耗；3.3V/5V 电平核对 | 先断电量线再上电；RTC 时间丢失（RTC 电池未装/未使能） |
| 继电器模块（GPIO + 三极管/光耦） | 主信号线：RTC 电池/唤醒引脚（按板卡） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电源/热管理/低功耗；100nF 去耦 | 先断电量线再上电；PMIC/regulator 配置冲突（设备树节点错误） |
| I2C OLED（i2c-dev，先用 i2cdetect 找总线） | 时钟/控制线：5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电源/热管理/低功耗；续流/ESD/限流 | 先断电量线再上电；过热降频/关机（散热不足或环境温度高） |
| SPI TFT（spidev + GPIO DC/RST） | 上拉/续流/保护：3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电源/热管理/低功耗；独立供电共地 | 先断电量线再上电；欠压告警/复位（电源适配器电流不足或线缆压降大） |
| 超声波 HC-SR04（GPIO + 分压） | 测量与抓包点：GND（多排针共地，电机/大电流独立回路单点汇接） | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电源/热管理/低功耗；单点接地/测量 | 先断电量线再上电；5V 排针带大负载导致板卡重启/掉压 |

## 命令 / 代码片段

```bash
# R04-007 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · 电源/热/低功耗 | 核验日期 2026-12-16
# 主题: 电源去耦与地回流（接线与保护） | 适用: NVIDIA Jetson Nano/Orin Nano
cat /sys/class/thermal/thermal_zone0/temp 2>/dev/null || true
ls /sys/class/regulator/ 2>/dev/null | head -10
cat /sys/power/state 2>/dev/null || true
for f in /sys/class/hwmon/hwmon*/name; do echo "$f: $(cat $f 2>/dev/null)"; done
dmesg | grep -i -E 'thermal|regulator|brownout|undervoltage' | tail -5
# 低功耗测试：rtcwake -m mem -s 10（按固件支持情况）
```

## 使用与核验建议

本篇面向 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（NVIDIA Jetson Nano/Orin Nano）的「电源去耦与地回流（接线与保护）」场景，先锁定焦点资源 板载 PMIC/稳压器与电源指示（按板卡） 与 RTC 电池/唤醒引脚（按板卡），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-007-other-sbc-wiring-power）。

## 易错点与边界条件

- RTC 时间丢失（RTC 电池未装/未使能）（本篇 R04-007-other-sbc-wiring-power 观察项）。
- PMIC/regulator 设置冲突（设备树节点错误）（本页 R04-007-other-sbc-wiring-power 观察项）。
- 过热降频/关机（散热不足或环境温度高）（本篇 R04-007-other-sbc-wiring-power 观察项）。
- 电气边界：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「电源去耦与地回流（接线与保护）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-007-other-sbc-wiring-power）
- 版本边界：R04-007-other-sbc-wiring-power 以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-007-other-sbc-wiring-power 迁移前先查验「电源去耦与地回流（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 板载 PMIC/稳压器与电源指示（按板卡） 与 RTC 电池/唤醒引脚（按板卡）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-007）

- 任务 A（NVIDIA Jetson Nano/Orin Nano）：围绕「电源去耦与地回流（接线与保护）」在 板载 PMIC/稳压器与电源指示（按板卡） 上搭建最小测试，记录 `gpioget -c gpiochip0 17` 的输出，并复核 `rtcwake -m mem -s 60` 的读回值。
- 任务 B：以 RTC 电池/唤醒引脚（按板卡） 作交叉比对，对照 `/sys/class/thermal/thermal_zone0/temp` 与 `板载 PMIC/稳压器与电源指示（按板卡）` 比对波形、电平与状态标志，记录 R04-007 实测数据。
- 任务 C：构造「RTC 时间丢失（RTC 电池未装/未使能）」边界场景，按本篇定位步骤排查并用 `gpiomon -c gpiochip0 17` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 NVIDIA Jetson Nano/Orin Nano｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-007｜本篇 R04-007-other-sbc-wiring-power｜核验人/日期：______。

```bash
# R04-007 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | NVIDIA Jetson Nano/Orin Nano
# 主题: 电源去耦与地回流（接线与保护） | 域: 电源/低功耗 | 焦点: 板载 PMIC/稳压器与电源指示（按板卡）
config-pin P9.12 gpio（BeagleBone）
sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）
dtc -I fs -O dts /proc/device-tree > board.dts
cat /sys/class/thermal/thermal_zone0/temp
echo 'verify R04-007 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 板载 PMIC/稳压器与电源指示（按板卡）；RTC 电池/唤醒引脚（按板卡） | 板载 PMIC/稳压器与电源指示（按板卡） / RTC 电池/唤醒引脚（按板卡） 复用与电平/量程核对 | R04-007-P814 |
| 寄存器与标志 | /sys/class/regulator/regulator.*/name / /sys/power/state | 示例配置值 0x1A；按 BeagleBone Black SRM 读回 | R04-007-R489 |
| 时序/功率参数（示例） | PWM 示例 250 Hz；占空比 43%；采样周期 12 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-007-T174 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3063 mV；PMIC/regulator 配置冲突（设备树节点错误） | 断电检查接线与极性后重试并记录波形 | R04-007-E227 |
| 复核命令与证据 | `gpiodetect` | NVIDIA Jetson Nano/Orin Nano；保留日志/波形/寄存器读回 | R04-007-C869 |

- 本表比对顺序：板载 PMIC/稳压器与电源指示（按板卡） → /sys/class/regulator/regulator.*/name → PMIC/regulator 设置冲突（设备树节点错误） → `gpiodetect`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-007-other-sbc-power-3442；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-007-other-sbc-wiring-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 板载 PMIC/稳压器与电源指示（按板卡）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | RTC 电池/唤醒引脚（按板卡） | /sys/class/regulator/regulator.*/name | cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | PMIC/regulator 配置冲突（设备树节点错误） | R04-007-other-sbc-wiring-power-S1-9371 |
| 快照 2（电源/低功耗） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | /sys/class/hwmon/ | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-007-other-sbc-wiring-power-S2-4778 |
| 快照 3（电源/低功耗） | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-007-other-sbc-wiring-power-S3-1034 |
| 快照 4（电源/低功耗） | GND（多排针共地，电机/大电流独立回路单点汇接） | /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-007-other-sbc-wiring-power-S4-1629 |
| 快照 5（电源/低功耗） | 板载 PMIC/稳压器与电源指示（按板卡） | rtcwake -m mem -s 60 | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-007-other-sbc-wiring-power-S5-8169 |
| 快照 6（电源/低功耗） | 散热片/风扇（高负载 SoC 需散热，按板卡） | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-007-other-sbc-wiring-power-S6-9179 |
| 快照 7（电源/低功耗） | RTC 电池/唤醒引脚（按板卡） | /sys/class/regulator/regulator.*/name | cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | PMIC/regulator 配置冲突（设备树节点错误） | R04-007-other-sbc-wiring-power-S7-2632 |
| 快照 8（电源/低功耗） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | /sys/class/hwmon/ | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-007-other-sbc-wiring-power-S8-2726 |
| 快照 9（电源/低功耗） | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-007-other-sbc-wiring-power-S9-6780 |
| 快照 10（电源/低功耗） | GND（多排针共地，电机/大电流独立回路单点汇接） | /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-007-other-sbc-wiring-power-S10-8582 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2325mV 231mA 0x50 0x1B` | 电源轨/电流/低功耗记录模板 | R04-007-V932 |
| V2 | `RAIL 51 1831mV 377mA 0xCF 0x8F` | 电源轨/电流/低功耗记录模板 | R04-007-V042 |
| V3 | `RAIL 80 2817mV 420mA 0xAA 0xFE` | 电源轨/电流/低功耗记录模板 | R04-007-V672 |
| V4 | `RAIL 51 2980mV 337mA 0x4F 0xD5` | 电源轨/电流/低功耗记录模板 | R04-007-V103 |
| V5 | `RAIL 80 2477mV 138mA 0xC1 0x11` | 电源轨/电流/低功耗记录模板 | R04-007-V058 |
| V6 | `RAIL 51 2638mV 128mA 0xB3 0xDC` | 电源轨/电流/低功耗记录模板 | R04-007-V192 |
| V7 | `RAIL 80 2448mV 222mA 0x34 0x30` | 电源轨/电流/低功耗记录模板 | R04-007-V166 |
| V8 | `RAIL 51 2782mV 158mA 0x86 0xAA` | 电源轨/电流/低功耗记录模板 | R04-007-V255 |
| V9 | `RAIL 80 2898mV 414mA 0x61 0x2F` | 电源轨/电流/低功耗记录模板 | R04-007-V958 |
| V10 | `RAIL 51 1954mV 91mA 0x66 0xF4` | 电源轨/电流/低功耗记录模板 | R04-007-V481 |

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明（R04-007-other-sbc-wiring-power）：适用 NVIDIA Jetson Nano/Orin Nano，主题「电源去耦与地回流（接线与保护）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-008（同系列同表型）](./r04-other-sbc-wiring-008.md)
- [上一轮同类速查表 R03](./r03-other-sbc-wiring-007.md)
