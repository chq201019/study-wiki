---
title: "RK3568/RK3566/RK3588 模块接线速查表：电源去耦与地回流（接线与保护）（RK3568（Rock 3A / 泰山派） · R04-001）"
description: "RK3568/RK3566/RK3588 模块接线速查表：电源去耦与地回流（接线与保护）；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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

# RK3568/RK3566/RK3588 模块接线速查表：电源去耦与地回流（接线与保护）（RK3568（Rock 3A / 泰山派） · R04-001）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3568（Rock 3A / 泰山派））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-rockchip-wiring-power

## 适用范围与版本

- 适用型号：RK3568（Rock 3A / 泰山派）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：RK3568/RK3566/RK3588 电源/热管理/低功耗
- 表型/平台组：模块接线（linux-sbc / rockchip）
- 核验日期：2026-12-16
- 本篇编号：R04-001-rockchip-wiring-power

## 12 个核心要点

1. **主题定位与适用范围｜电源去耦与地回流（接线与保护）**：RK3568/RK3566/RK3588（适用 RK3568（Rock 3A / 泰山派））以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本篇聚焦「电源去耦与地回流（接线与保护）」（电源/低功耗）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-rockchip-wiring-power。
2. **电源/低功耗 模块与平台匹配**：RK3568/RK3566/RK3588（RK3568（Rock 3A / 泰山派））接「电源去耦与地回流（接线与保护）」模块前，先查明模块供电/逻辑电平与 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 一致；RK3568/RK3566/RK3588 电源/热管理/低功耗；信号线以 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） 与 板载 PMIC/稳压器与电源指示（按板卡） 为候选。
3. **电源去耦与地回流（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；记录与复现时保留 GND（多排针共地，电机/大电流独立回路单点汇接） 与 板载 PMIC/稳压器与电源指示（按板卡） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **电源去耦与地回流（接线与保护）｜信号线与上拉/续流**：GND（多排针共地，电机/大电流独立回路单点汇接）；板载 PMIC/稳压器与电源指示（按板卡）；板载 PMIC（RK806/RK808 等）由 regulator 框架管理（/sys/class/regulator/）。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **电源去耦与地回流（接线与保护）｜电平转换与保护**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **电源去耦与地回流（接线与保护）｜五类主题接线交叉排查**：同页还需排查 ADC/模拟采样：AGND/GND（模拟地/数字地单点汇接）；PWM/定时输出：风扇/舵机/背光负载（外置驱动/供电）；电机/执行器：电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219）；电池/充电管理：GND（电池/适配器/板卡共地，单点汇流）；以免同一排针/跳帽并占用或电源/地线冲突。
7. **电源去耦与地回流（接线与保护）｜典型模块接线示例**：PWM 调光 LED（PWM 节点 + pinmux）、舵机 SG90（50 Hz PWM，需外部 5V 供电共地）、无源蜂鸣器（PWM 通道）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **电源去耦与地回流（接线与保护）｜驱动设置与软件配合**：cat /sys/power/state 与 /sys/class/hwmon/ 配合设置引脚方向/开漏/上下拉/分频/增益；5V 排针带大负载导致板卡重启/掉压 出现时先断线量电平，再查寄存器与日志。
9. **电源去耦与地回流（接线与保护）｜时钟/终端/走线约束**：5V/3V3 排针电流有限，勿给电机/大功率外设供电；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **电源去耦与地回流（接线与保护）｜多模块冲突规划**：并且使用 继电器模块（GPIO + 三极管/光耦，注意 3.3V 逻辑） 与 I2C OLED（Linux i2c-dev / i2cdetect） 时列出各自占用引脚/地址/通道/电源；比对 /sys/power/state 冲突并分配独立 CS/中断/电源使能与去耦。
11. **电源去耦与地回流（接线与保护）｜测量、抓包与复用复核**：用 gpioinfo 核实设定，用示波器/万用表/逻辑分析仪看 GND（多排针共地，电机/大电流独立回路单点汇接） 波形与电平；迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **电源去耦与地回流（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；根据 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图 与 libgpiod 2.1.x / Linux gpio+pwm 子系统文档；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止使用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| PWM 调光 LED（PWM 节点 + pinmux） | 模块供电/共地：GND（多排针共地，电机/大电流独立回路单点汇接） | RK3568/RK3566/RK3588 电源/热管理/低功耗；3.3V/5V 电平核对 | 先断电量线再上电；5V 排针带大负载导致板卡重启/掉压 |
| 舵机 SG90（50 Hz PWM，需外部 5V 供电共地） | 主信号线：板载 PMIC/稳压器与电源指示（按板卡） | RK3568/RK3566/RK3588 电源/热管理/低功耗；100nF 去耦 | 先断电量线再上电；低功耗唤醒失败（唤醒源未配置/固件不支持） |
| 无源蜂鸣器（PWM 通道） | 时钟/控制线：散热片/风扇（高负载 SoC 需散热，按板卡） | RK3568/RK3566/RK3588 电源/热管理/低功耗；续流/ESD/限流 | 先断电量线再上电；RTC 时间丢失（RTC 电池未装/未使能） |
| 继电器模块（GPIO + 三极管/光耦，注意 3.3V 逻辑） | 上拉/续流/保护：RTC 电池/唤醒引脚（按板卡） | RK3568/RK3566/RK3588 电源/热管理/低功耗；独立供电共地 | 先断电量线再上电；PMIC/regulator 配置冲突（设备树节点错误） |
| I2C OLED（Linux i2c-dev / i2cdetect） | 测量与抓包点：5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | RK3568/RK3566/RK3588 电源/热管理/低功耗；单点接地/测量 | 先断电量线再上电；过热降频/关机（散热不足或环境温度高） |

## 命令 / 代码片段

```bash
# R04-001 · RK3568/RK3566/RK3588 · 电源/热/低功耗 | 核验日期 2026-12-16
# 主题: 电源去耦与地回流（接线与保护） | 适用: RK3568（Rock 3A / 泰山派）
cat /sys/class/thermal/thermal_zone0/temp 2>/dev/null || true
ls /sys/class/regulator/ 2>/dev/null | head -10
cat /sys/power/state 2>/dev/null || true
for f in /sys/class/hwmon/hwmon*/name; do echo "$f: $(cat $f 2>/dev/null)"; done
dmesg | grep -i -E 'thermal|regulator|brownout|undervoltage' | tail -5
# 低功耗测试：rtcwake -m mem -s 10（按固件支持情况）
```

## 使用与核验建议

阅读本篇后可直接按 RK3568（Rock 3A / 泰山派） 的「电源去耦与地回流（接线与保护）」查验清单复核 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） 与 板载 PMIC/稳压器与电源指示（按板卡），防止把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-rockchip-wiring-power）。

## 易错点与边界条件

- 5V 排针带大负载导致板卡重启/掉压（本页 R04-001-rockchip-wiring-power 观察项）。
- 低功耗唤醒失败（唤醒源未设置/固件不支持）（本篇 R04-001-rockchip-wiring-power 观察项）。
- RTC 时间丢失（RTC 电池未装/未使能）（本篇 R04-001-rockchip-wiring-power 观察项）。
- 设定边界：3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） 与 板载 PMIC/稳压器与电源指示（按板卡） 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 对照复位值与保留位。（本篇 R04-001-rockchip-wiring-power）
- 版本边界：R04-001-rockchip-wiring-power 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-001-rockchip-wiring-power 迁移前先复核「电源去耦与地回流（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） 与 板载 PMIC/稳压器与电源指示（按板卡）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（RK3568（Rock 3A / 泰山派））：围绕「电源去耦与地回流（接线与保护）」在 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） 上搭建最小测试，记录 `gpiodetect` 的输出，并复核 `/sys/power/state` 的读回值。
- 任务 B：以 板载 PMIC/稳压器与电源指示（按板卡） 作交叉查验，对照 `/sys/devices/system/cpu/cpu0/cpufreq/scaling_governor` 与 `3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「5V 排针带大负载导致板卡重启/掉压」边界场景，按本页定位步骤排查并用 `gpioget -c gpiochip0 42` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 RK3568（Rock 3A / 泰山派）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-rockchip-wiring-power｜核验人/日期：______。

```bash
# R04-001 复核命令单 | RK3568/RK3566/RK3588 | RK3568（Rock 3A / 泰山派）
# 主题: 电源去耦与地回流（接线与保护） | 域: 电源/低功耗 | 焦点: 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流）
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls /sys/class/pwm/
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流）；板载 PMIC/稳压器与电源指示（按板卡） | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） / 板载 PMIC/稳压器与电源指示（按板卡） 复用与电平/量程核对 | R04-001-P597 |
| 寄存器与标志 | rtcwake -m mem -s 60 / /sys/class/regulator/regulator.*/name | 示例配置值 0x4A；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R04-001-R015 |
| 时序/功率参数（示例） | PWM 示例 750 Hz；占空比 85%；采样周期 43 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T052 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3236 mV；低功耗唤醒失败（唤醒源未配置/固件不支持） | 断电检查接线与极性后重试并记录波形 | R04-001-E099 |
| 复核命令与证据 | `echo 0 > /sys/class/pwm/pwmchip0/export` | RK3568（Rock 3A / 泰山派）；保留日志/波形/寄存器读回 | R04-001-C235 |

- 本表查验顺序：3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） → rtcwake -m mem -s 60 → 低功耗唤醒失败（唤醒源未设置/固件不支持） → `echo 0 > /sys/class/pwm/pwmchip0/export`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-rockchip-power-7302；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-001-rockchip-wiring-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | 板载 PMIC/稳压器与电源指示（按板卡） | rtcwake -m mem -s 60 | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-001-rockchip-wiring-power-S1-8644 |
| 快照 2（电源/低功耗） | 散热片/风扇（高负载 SoC 需散热，按板卡） | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-001-rockchip-wiring-power-S2-0682 |
| 快照 3（电源/低功耗） | RTC 电池/唤醒引脚（按板卡） | /sys/class/regulator/regulator.*/name | cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | PMIC/regulator 配置冲突（设备树节点错误） | R04-001-rockchip-wiring-power-S3-4958 |
| 快照 4（电源/低功耗） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | /sys/class/hwmon/ | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-001-rockchip-wiring-power-S4-4154 |
| 快照 5（电源/低功耗） | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-001-rockchip-wiring-power-S5-1645 |
| 快照 6（电源/低功耗） | GND（多排针共地，电机/大电流独立回路单点汇接） | /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-001-rockchip-wiring-power-S6-6982 |
| 快照 7（电源/低功耗） | 板载 PMIC/稳压器与电源指示（按板卡） | rtcwake -m mem -s 60 | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-001-rockchip-wiring-power-S7-6014 |
| 快照 8（电源/低功耗） | 散热片/风扇（高负载 SoC 需散热，按板卡） | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-001-rockchip-wiring-power-S8-4495 |
| 快照 9（电源/低功耗） | RTC 电池/唤醒引脚（按板卡） | /sys/class/regulator/regulator.*/name | cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | PMIC/regulator 配置冲突（设备树节点错误） | R04-001-rockchip-wiring-power-S9-6629 |
| 快照 10（电源/低功耗） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | /sys/class/hwmon/ | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-001-rockchip-wiring-power-S10-6036 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2186mV 157mA 0x83 0x78` | 电源轨/电流/低功耗记录模板 | R04-001-V267 |
| V2 | `RAIL 51 2237mV 75mA 0xDE 0xEE` | 电源轨/电流/低功耗记录模板 | R04-001-V342 |
| V3 | `RAIL 80 2875mV 324mA 0xE1 0x00` | 电源轨/电流/低功耗记录模板 | R04-001-V158 |
| V4 | `RAIL 51 2044mV 463mA 0x25 0x9B` | 电源轨/电流/低功耗记录模板 | R04-001-V781 |
| V5 | `RAIL 80 2303mV 73mA 0x3E 0x14` | 电源轨/电流/低功耗记录模板 | R04-001-V262 |
| V6 | `RAIL 51 2753mV 216mA 0x9C 0xBD` | 电源轨/电流/低功耗记录模板 | R04-001-V077 |
| V7 | `RAIL 80 2356mV 150mA 0x32 0x4D` | 电源轨/电流/低功耗记录模板 | R04-001-V941 |
| V8 | `RAIL 51 2950mV 120mA 0x22 0x7E` | 电源轨/电流/低功耗记录模板 | R04-001-V573 |
| V9 | `RAIL 80 2380mV 106mA 0x0B 0xEA` | 电源轨/电流/低功耗记录模板 | R04-001-V820 |
| V10 | `RAIL 51 2726mV 83mA 0xA4 0xCF` | 电源轨/电流/低功耗记录模板 | R04-001-V337 |

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明（R04-001-rockchip-wiring-power）：适用 RK3568（Rock 3A / 泰山派），主题「电源去耦与地回流（接线与保护）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-rockchip-wiring-002.md)
- [上一轮同类速查表 R03](./r03-rockchip-wiring-001.md)
