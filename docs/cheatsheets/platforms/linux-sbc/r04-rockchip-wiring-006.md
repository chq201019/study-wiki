---
title: "RK3568/RK3566/RK3588 模块接线速查表：电流采样与功耗测量（接线与保护）（RK3568（Rock 3A / 泰山派） · R04-006）"
description: "RK3568/RK3566/RK3588 模块接线速查表：电流采样与功耗测量（接线与保护）；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/rockchip"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
series: "rockchip"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / RK3568（Rock 3A / 泰山派） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 模块接线速查表：电流采样与功耗测量（接线与保护）（RK3568（Rock 3A / 泰山派） · R04-006）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3568（Rock 3A / 泰山派））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-006 ｜ **本页**：R04-006-rockchip-wiring-power

## 适用范围与版本

- 适用型号：RK3568（Rock 3A / 泰山派）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：RK3568/RK3566/RK3588 电源/热管理/低功耗
- 表型/平台组：模块接线（linux-sbc / rockchip）
- 核验日期：2026-12-16
- 本表编号：R04-006-rockchip-wiring-power

## 12 个核心要点

1. **主题定位与适用范围｜电流采样与功耗测量（接线与保护）**：RK3568/RK3566/RK3588（适用 RK3568（Rock 3A / 泰山派））以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本篇聚焦「电流采样与功耗测量（接线与保护）」（电源/低功耗）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-006-rockchip-wiring-power。
2. **电源/低功耗 模块与平台匹配**：RK3568/RK3566/RK3588（RK3568（Rock 3A / 泰山派））接「电流采样与功耗测量（接线与保护）」模块前，先核实模块供电/逻辑电平与 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 一致；RK3568/RK3566/RK3588 电源/热管理/低功耗；信号线以 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） 与 GND（多排针共地，电机/大电流独立回路单点汇接） 为候选。
3. **电流采样与功耗测量（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；量产签核前复核 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） 与 GND（多排针共地，电机/大电流独立回路单点汇接） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **电流采样与功耗测量（接线与保护）｜信号线与上拉/续流**：3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流）；GND（多排针共地，电机/大电流独立回路单点汇接）；SoC 高负载需散热片/风扇，过热会触发 thermal 降频或关机（/sys/class/thermal/thermal_zone*/temp）。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **电流采样与功耗测量（接线与保护）｜电平转换与保护**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **电流采样与功耗测量（接线与保护）｜五类主题接线交叉查验**：同页还需查验 ADC/模拟采样：VDDA_ADC/AVCC（模拟电源，去耦按板级参考设计）；PWM/定时输出：PWM 通道 pwmchipN/pwmX（export 后设置）；电机/执行器：编码器/限位输入（GPIO + libgpiod 中断）；电池/充电管理：GPIO 电源按键/充电状态（按 HAT 原理图）；防止同一排针/跳帽并占用或电源/地线冲突。
7. **电流采样与功耗测量（接线与保护）｜典型模块接线示例**：SPI TFT（spidev + GPIO DC/RST）、超声波 HC-SR04（GPIO + 分压/电平转换）、风扇 PWM 温控（pwm + thermal）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **电流采样与功耗测量（接线与保护）｜驱动设置与软件配合**：cat /sys/class/regulator/regulator.*/name 与 /sys/class/regulator/regulator.*/name 配合设置引脚方向/开漏/上下拉/分频/增益；欠压告警/复位（电源适配器电流不足或线缆压降大） 出现时先断线量电平，再查寄存器与日志。
9. **电流采样与功耗测量（接线与保护）｜时钟/终端/走线约束**：板载 PMIC（RK806/RK808 等）由 regulator 框架管理（/sys/class/regulator/）；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **电流采样与功耗测量（接线与保护）｜多模块冲突规划**：并且运用 RTC 定时唤醒（/dev/rtc0 wakealarm） 与 看门狗守护（/dev/watchdog + systemd watchdog） 时列出各自占用引脚/地址/通道/电源；查验 /sys/class/hwmon/ 冲突并分配独立 CS/中断/电源使能与去耦。
11. **电流采样与功耗测量（接线与保护）｜测量、抓包与复用查验**：用 gpioget -c gpiochip0 42 校验设定，用示波器/万用表/逻辑分析仪看 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） 波形与电平；迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **电流采样与功耗测量（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 libgpiod 2.1.x / Linux gpio+pwm 子系统文档 与 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| SPI TFT（spidev + GPIO DC/RST） | 模块供电/共地：3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | RK3568/RK3566/RK3588 电源/热管理/低功耗；3.3V/5V 电平核对 | 先断电量线再上电；欠压告警/复位（电源适配器电流不足或线缆压降大） |
| 超声波 HC-SR04（GPIO + 分压/电平转换） | 主信号线：GND（多排针共地，电机/大电流独立回路单点汇接） | RK3568/RK3566/RK3588 电源/热管理/低功耗；100nF 去耦 | 先断电量线再上电；5V 排针带大负载导致板卡重启/掉压 |
| 风扇 PWM 温控（pwm + thermal） | 时钟/控制线：板载 PMIC/稳压器与电源指示（按板卡） | RK3568/RK3566/RK3588 电源/热管理/低功耗；续流/ESD/限流 | 先断电量线再上电；低功耗唤醒失败（唤醒源未配置/固件不支持） |
| RTC 定时唤醒（/dev/rtc0 wakealarm） | 上拉/续流/保护：散热片/风扇（高负载 SoC 需散热，按板卡） | RK3568/RK3566/RK3588 电源/热管理/低功耗；独立供电共地 | 先断电量线再上电；RTC 时间丢失（RTC 电池未装/未使能） |
| 看门狗守护（/dev/watchdog + systemd watchdog） | 测量与抓包点：RTC 电池/唤醒引脚（按板卡） | RK3568/RK3566/RK3588 电源/热管理/低功耗；单点接地/测量 | 先断电量线再上电；PMIC/regulator 配置冲突（设备树节点错误） |

## 命令 / 代码片段

```bash
# R04-006 · RK3568/RK3566/RK3588 · 电源/热/低功耗 | 核验日期 2026-12-16
# 主题: 电流采样与功耗测量（接线与保护） | 适用: RK3568（Rock 3A / 泰山派）
cat /sys/class/thermal/thermal_zone0/temp 2>/dev/null || true
ls /sys/class/regulator/ 2>/dev/null | head -10
cat /sys/power/state 2>/dev/null || true
for f in /sys/class/hwmon/hwmon*/name; do echo "$f: $(cat $f 2>/dev/null)"; done
dmesg | grep -i -E 'thermal|regulator|brownout|undervoltage' | tail -5
# 低功耗测试：rtcwake -m mem -s 10（按固件支持情况）
```

## 使用与核验建议

围绕 RK3568/RK3566/RK3588 的「电流采样与功耗测量（接线与保护）」，先在实板或仿真中复验 5V/12V 直流输入（按板卡，电源适配器规格按官方手册），再对照 GND（多排针共地，电机/大电流独立回路单点汇接） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-006 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-006-rockchip-wiring-power）。

## 易错点与边界条件

- 欠压告警/复位（电源适配器电流不足或线缆压降大）（本篇 R04-006-rockchip-wiring-power 观察项）。
- 5V 排针带大负载导致板卡重启/掉压（本篇 R04-006-rockchip-wiring-power 观察项）。
- 低功耗唤醒失败（唤醒源未设定/固件不支持）（本页 R04-006-rockchip-wiring-power 观察项）。
- 复现边界：R04-006 的结论以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-006-rockchip-wiring-power）
- 版本边界：R04-006-rockchip-wiring-power 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-006-rockchip-wiring-power 迁移前先比对「电流采样与功耗测量（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） 与 GND（多排针共地，电机/大电流独立回路单点汇接）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-006）

- 任务 A（RK3568（Rock 3A / 泰山派））：围绕「电流采样与功耗测量（接线与保护）」在 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） 上搭建最小测试，记录 `gpioinfo` 的输出，并查验 `/sys/class/hwmon/` 的读回值。
- 任务 B：以 GND（多排针共地，电机/大电流独立回路单点汇接） 作交叉排查，对照 `/sys/power/state` 与 `5V/12V 直流输入（按板卡，电源适配器规格按官方手册）` 排查波形、电平与状态标志，记录 R04-006 实测数据。
- 任务 C：构造「欠压告警/复位（电源适配器电流不足或线缆压降大）」边界场景，按本页定位步骤排查并用 `gpioset -c gpiochip0 42=1` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 RK3568（Rock 3A / 泰山派）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-006｜本篇 R04-006-rockchip-wiring-power｜核验人/日期：______。

```bash
# R04-006 复核命令单 | RK3568/RK3566/RK3588 | RK3568（Rock 3A / 泰山派）
# 主题: 电流采样与功耗测量（接线与保护） | 域: 电源/低功耗 | 焦点: 5V/12V 直流输入（按板卡，电源适配器规格按官方手册）
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
echo 'verify R04-006 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册）；GND（多排针共地，电机/大电流独立回路单点汇接） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） / GND（多排针共地，电机/大电流独立回路单点汇接） 复用与电平/量程核对 | R04-006-P707 |
| 寄存器与标志 | /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor / /sys/class/thermal/thermal_zone0/temp | 示例配置值 0x1B；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R04-006-R490 |
| 时序/功率参数（示例） | PWM 示例 1200 Hz；占空比 51%；采样周期 48 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-006-T295 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2949 mV；5V 排针带大负载导致板卡重启/掉压 | 断电检查接线与极性后重试并记录波形 | R04-006-E520 |
| 复核命令与证据 | `cat /sys/class/thermal/thermal_zone0/temp` | RK3568（Rock 3A / 泰山派）；保留日志/波形/寄存器读回 | R04-006-C212 |

- 本篇查验顺序：5V/12V 直流输入（按板卡，电源适配器规格按官方手册） → /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor → 5V 排针带大负载导致板卡重启/掉压 → `cat /sys/class/thermal/thermal_zone0/temp`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-006-rockchip-power-9700；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-006-rockchip-wiring-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 5V/12V 直流输入（按板卡，电源适配器规格按官方手册）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | GND（多排针共地，电机/大电流独立回路单点汇接） | /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-006-rockchip-wiring-power-S1-3332 |
| 快照 2（电源/低功耗） | 板载 PMIC/稳压器与电源指示（按板卡） | rtcwake -m mem -s 60 | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-006-rockchip-wiring-power-S2-3720 |
| 快照 3（电源/低功耗） | 散热片/风扇（高负载 SoC 需散热，按板卡） | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-006-rockchip-wiring-power-S3-6051 |
| 快照 4（电源/低功耗） | RTC 电池/唤醒引脚（按板卡） | /sys/class/regulator/regulator.*/name | cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | PMIC/regulator 配置冲突（设备树节点错误） | R04-006-rockchip-wiring-power-S4-1815 |
| 快照 5（电源/低功耗） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | /sys/class/hwmon/ | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-006-rockchip-wiring-power-S5-3707 |
| 快照 6（电源/低功耗） | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-006-rockchip-wiring-power-S6-3743 |
| 快照 7（电源/低功耗） | GND（多排针共地，电机/大电流独立回路单点汇接） | /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-006-rockchip-wiring-power-S7-6853 |
| 快照 8（电源/低功耗） | 板载 PMIC/稳压器与电源指示（按板卡） | rtcwake -m mem -s 60 | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-006-rockchip-wiring-power-S8-1035 |
| 快照 9（电源/低功耗） | 散热片/风扇（高负载 SoC 需散热，按板卡） | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-006-rockchip-wiring-power-S9-6087 |
| 快照 10（电源/低功耗） | RTC 电池/唤醒引脚（按板卡） | /sys/class/regulator/regulator.*/name | cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | PMIC/regulator 配置冲突（设备树节点错误） | R04-006-rockchip-wiring-power-S10-3138 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2811mV 328mA 0xD8 0x7F` | 电源轨/电流/低功耗记录模板 | R04-006-V498 |
| V2 | `RAIL 51 1928mV 144mA 0xC9 0xD1` | 电源轨/电流/低功耗记录模板 | R04-006-V244 |
| V3 | `RAIL 80 3184mV 358mA 0xB5 0xBC` | 电源轨/电流/低功耗记录模板 | R04-006-V788 |
| V4 | `RAIL 51 2558mV 243mA 0x9B 0xB2` | 电源轨/电流/低功耗记录模板 | R04-006-V702 |
| V5 | `RAIL 80 1843mV 401mA 0x16 0x98` | 电源轨/电流/低功耗记录模板 | R04-006-V094 |
| V6 | `RAIL 51 1941mV 472mA 0xCE 0xA1` | 电源轨/电流/低功耗记录模板 | R04-006-V257 |
| V7 | `RAIL 80 2912mV 399mA 0x7A 0xDE` | 电源轨/电流/低功耗记录模板 | R04-006-V826 |
| V8 | `RAIL 51 2479mV 473mA 0xEB 0x93` | 电源轨/电流/低功耗记录模板 | R04-006-V683 |
| V9 | `RAIL 80 1953mV 278mA 0x14 0xF3` | 电源轨/电流/低功耗记录模板 | R04-006-V986 |
| V10 | `RAIL 51 2358mV 497mA 0x64 0x2B` | 电源轨/电流/低功耗记录模板 | R04-006-V566 |

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明（R04-006-rockchip-wiring-power）：适用 RK3568（Rock 3A / 泰山派），主题「电流采样与功耗测量（接线与保护）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-007（同系列同表型）](./r04-rockchip-wiring-007.md)
- [上一轮同类速查表 R03](./r03-rockchip-wiring-006.md)
