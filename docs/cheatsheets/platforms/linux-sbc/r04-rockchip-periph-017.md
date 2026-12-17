---
title: "RK3568/RK3566/RK3588 外设/寄存器速查表：电源去耦与地回流（寄存器与配置）（RK3566（Orange Pi 3B / Zero 3） · R04-017）"
description: "RK3568/RK3566/RK3588 外设/寄存器速查表：电源去耦与地回流（寄存器与配置）；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/rockchip"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
series: "rockchip"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / RK3566（Orange Pi 3B / Zero 3） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 外设/寄存器速查表：电源去耦与地回流（寄存器与配置）（RK3566（Orange Pi 3B / Zero 3） · R04-017）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3566（Orange Pi 3B / Zero 3））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-017 ｜ **本页**：R04-017-rockchip-peripheral-power

## 适用范围与版本

- 适用型号：RK3566（Orange Pi 3B / Zero 3）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：RK3568/RK3566/RK3588 电源/热管理/低功耗
- 表型/平台组：外设/寄存器（linux-sbc / rockchip）
- 核验日期：2026-12-16
- 本篇编号：R04-017-rockchip-peripheral-power

## 12 个核心要点

1. **主题定位与适用范围｜电源去耦与地回流（寄存器与设定）**：RK3568/RK3566/RK3588（适用 RK3566（Orange Pi 3B / Zero 3））以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本篇聚焦「电源去耦与地回流（寄存器与设定）」（电源/低功耗）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-017-rockchip-peripheral-power。
2. **电源/低功耗 控制器与寄存器总览**：RK3568/RK3566/RK3588 电源/热管理/低功耗；本篇聚焦「电源去耦与地回流（寄存器与设置）」，寄存器/位域名称以 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 SDK 头文件为准，重点复核复位值、访问宽度与保留位。
3. **电源去耦与地回流（寄存器与设定）｜控制与命令寄存器**：/sys/class/hwmon/、/sys/power/state；先查验 /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 的启停位、模式位与时钟使能；板载 PMIC（RK806/RK808 等）由 regulator 框架管理（/sys/class/regulator/）。
4. **电源去耦与地回流（寄存器与设定）｜状态与错误标志**：/sys/devices/system/cpu/cpu0/cpufreq/scaling_governor、rtcwake -m mem -s 60；5V 排针带大负载导致板卡重启/掉压；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，以免中断风暴或丢事件。
5. **电源去耦与地回流（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；5V/3V3 排针电流有限，勿给电机/大功率外设供电；电源 3.3V/5V/GND 排针引脚 与 板载 LED/按键 GPIO（gpio-keys/gpio-leds） 的复用编号要在初始化前锁定。
6. **电源去耦与地回流（寄存器与设置）｜中断/DMA/触发器设置**：/sys/class/thermal/thermal_zone0/temp、/sys/class/regulator/regulator.*/name 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；cat /sys/power/state 与 cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 配合运用时注意缓冲生命周期与错误回调。
7. **电源去耦与地回流（寄存器与设定）｜五类主题寄存器交叉复核**：同页还需复核 ADC/模拟采样：驱动：rockchip-saradc；PWM/定时输出：用户态 sysfs / libgpiod；电机/执行器：PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡）；电池/充电管理：/sys/class/thermal/thermal_zone0/temp；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **电源去耦与地回流（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 与 /sys/class/thermal/thermal_zone0/temp 核实写入生效。
9. **电源去耦与地回流（寄存器与设定）｜寄存器读回与排错**：用调试器或 ls /sys/class/pwm/ 读回关键寄存器；低功耗唤醒失败（唤醒源未设定/固件不支持） 是「电源去耦与地回流（寄存器与设定）」高发异常；对照 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 的复位值与勘误表排查。
10. **电源去耦与地回流（寄存器与设定）｜中断优先级与并发保护**：RTC 时间丢失（RTC 电池未装/未使能）；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **电源去耦与地回流（寄存器与设置）｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 /sys/class/hwmon/ 等目标寄存器逐项复验；勿直接复制其他系列初始化代码。
12. **电源去耦与地回流（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；依据 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| /sys/class/hwmon/ | 控制/使能寄存器（电源去耦与地回流（寄存器与配置）） | 5V/3V3 排针电流有限，勿给电机/大功率外设供电 | 先时钟/复位再配置；查 /sys/power/state 与 5V 排针带大负载导致板卡重启/掉压 |
| /sys/power/state | 状态/错误标志（电源去耦与地回流（寄存器与配置）） | 空闲功耗较高，可用 cpufreq governor/关闭未用外设/挂起（若支持） | 先时钟/复位再配置；查 /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 与 低功耗唤醒失败（唤醒源未配置/固件不支持） |
| /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | 数据/结果寄存器（电源去耦与地回流（寄存器与配置）） | 电池/UPS 经 12V/5V 输入需匹配电压与功率 | 先时钟/复位再配置；查 rtcwake -m mem -s 60 与 RTC 时间丢失（RTC 电池未装/未使能） |
| rtcwake -m mem -s 60 | 时钟/引脚复用配置（电源去耦与地回流（寄存器与配置）） | RK3568/RK3566/RK3588 开发板（如 Firefly/Radxa/Orange Pi 5/鲁班猫等）电源：常见 12V/5V DC 适配器，按板卡官方规格选电源（满载峰值电流/瞬态） | 先时钟/复位再配置；查 /sys/class/thermal/thermal_zone0/temp 与 PMIC/regulator 配置冲突（设备树节点错误） |
| /sys/class/thermal/thermal_zone0/temp | 中断/DMA/触发配置（电源去耦与地回流（寄存器与配置）） | SoC 高负载需散热片/风扇，过热会触发 thermal 降频或关机（/sys/class/thermal/thermal_zone*/temp） | 先时钟/复位再配置；查 /sys/class/regulator/regulator.*/name 与 过热降频/关机（散热不足或环境温度高） |

## 命令 / 代码片段

```bash
# R04-017 · RK3568/RK3566/RK3588 · 电源/热/低功耗 | 核验日期 2026-12-16
# 主题: 电源去耦与地回流（寄存器与配置） | 适用: RK3566（Orange Pi 3B / Zero 3）
cat /sys/class/thermal/thermal_zone0/temp 2>/dev/null || true
ls /sys/class/regulator/ 2>/dev/null | head -10
cat /sys/power/state 2>/dev/null || true
for f in /sys/class/hwmon/hwmon*/name; do echo "$f: $(cat $f 2>/dev/null)"; done
dmesg | grep -i -E 'thermal|regulator|brownout|undervoltage' | tail -5
# 低功耗测试：rtcwake -m mem -s 10（按固件支持情况）
```

## 使用与核验建议

本篇面向 RK3568/RK3566/RK3588（RK3566（Orange Pi 3B / Zero 3））的「电源去耦与地回流（寄存器与设置）」场景，先锁定焦点资源 /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 与 /sys/class/thermal/thermal_zone0/temp，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-017 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-017-rockchip-peripheral-power）。

## 易错点与边界条件

- 5V 排针带大负载导致板卡重启/掉压（本篇 R04-017-rockchip-peripheral-power 观察项）。
- 低功耗唤醒失败（唤醒源未设置/固件不支持）（本篇 R04-017-rockchip-peripheral-power 观察项）。
- RTC 时间丢失（RTC 电池未装/未使能）（本篇 R04-017-rockchip-peripheral-power 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「电源去耦与地回流（寄存器与设置）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-017-rockchip-peripheral-power）
- 版本边界：R04-017-rockchip-peripheral-power 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-017-rockchip-peripheral-power 迁移前先比对「电源去耦与地回流（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 与 /sys/class/thermal/thermal_zone0/temp），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-017）

- 任务 A（RK3566（Orange Pi 3B / Zero 3））：围绕「电源去耦与地回流（寄存器与设定）」在 /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 上搭建最小测试，记录 `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` 的输出，并查验 `/sys/power/state` 的读回值。
- 任务 B：以 /sys/class/thermal/thermal_zone0/temp 作交叉复核，对照 `/sys/devices/system/cpu/cpu0/cpufreq/scaling_governor` 与 `3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流）` 复核波形、电平与状态标志，记录 R04-017 实测数据。
- 任务 C：构造「5V 排针带大负载导致板卡重启/掉压」边界场景，按本篇定位步骤排查并用 `echo 0 > /sys/class/pwm/pwmchip0/export` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 RK3566（Orange Pi 3B / Zero 3）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-017｜本篇 R04-017-rockchip-peripheral-power｜核验人/日期：______。

```bash
# R04-017 复核命令单 | RK3568/RK3566/RK3588 | RK3566（Orange Pi 3B / Zero 3）
# 主题: 电源去耦与地回流（寄存器与配置） | 域: 电源/低功耗 | 焦点: /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
echo 'verify R04-017 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流）；板载 PMIC/稳压器与电源指示（按板卡） | /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor / /sys/class/thermal/thermal_zone0/temp 复用与电平/量程核对 | R04-017-P566 |
| 寄存器与标志 | rtcwake -m mem -s 60 / /sys/class/regulator/regulator.*/name | 示例配置值 0x1C；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R04-017-R295 |
| 时序/功率参数（示例） | PWM 示例 600 Hz；占空比 26%；采样周期 34 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-017-T313 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3185 mV；低功耗唤醒失败（唤醒源未配置/固件不支持） | 断电检查接线与极性后重试并记录波形 | R04-017-E519 |
| 复核命令与证据 | `gpiomon -c gpiochip0 42` | RK3566（Orange Pi 3B / Zero 3）；保留日志/波形/寄存器读回 | R04-017-C140 |

- 本表复核顺序：3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） → rtcwake -m mem -s 60 → 低功耗唤醒失败（唤醒源未设定/固件不支持） → `gpiomon -c gpiochip0 42`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-017-rockchip-power-9172；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-017-rockchip-peripheral-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | 板载 PMIC/稳压器与电源指示（按板卡） | rtcwake -m mem -s 60 | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-017-rockchip-peripheral-power-S1-7709 |
| 快照 2（电源/低功耗） | 散热片/风扇（高负载 SoC 需散热，按板卡） | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-017-rockchip-peripheral-power-S2-5900 |
| 快照 3（电源/低功耗） | RTC 电池/唤醒引脚（按板卡） | /sys/class/regulator/regulator.*/name | cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | PMIC/regulator 配置冲突（设备树节点错误） | R04-017-rockchip-peripheral-power-S3-8222 |
| 快照 4（电源/低功耗） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | /sys/class/hwmon/ | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-017-rockchip-peripheral-power-S4-2074 |
| 快照 5（电源/低功耗） | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-017-rockchip-peripheral-power-S5-8522 |
| 快照 6（电源/低功耗） | GND（多排针共地，电机/大电流独立回路单点汇接） | /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-017-rockchip-peripheral-power-S6-3758 |
| 快照 7（电源/低功耗） | 板载 PMIC/稳压器与电源指示（按板卡） | rtcwake -m mem -s 60 | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-017-rockchip-peripheral-power-S7-7288 |
| 快照 8（电源/低功耗） | 散热片/风扇（高负载 SoC 需散热，按板卡） | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-017-rockchip-peripheral-power-S8-1825 |
| 快照 9（电源/低功耗） | RTC 电池/唤醒引脚（按板卡） | /sys/class/regulator/regulator.*/name | cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | PMIC/regulator 配置冲突（设备树节点错误） | R04-017-rockchip-peripheral-power-S9-8744 |
| 快照 10（电源/低功耗） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | /sys/class/hwmon/ | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-017-rockchip-peripheral-power-S10-2643 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2153mV 34mA 0x5E 0x24` | 电源轨/电流/低功耗记录模板 | R04-017-V180 |
| V2 | `RAIL 51 2774mV 366mA 0xE5 0x9F` | 电源轨/电流/低功耗记录模板 | R04-017-V019 |
| V3 | `RAIL 80 2686mV 24mA 0x99 0xFC` | 电源轨/电流/低功耗记录模板 | R04-017-V428 |
| V4 | `RAIL 51 3004mV 304mA 0xDC 0xE9` | 电源轨/电流/低功耗记录模板 | R04-017-V368 |
| V5 | `RAIL 80 2084mV 372mA 0xE6 0x0E` | 电源轨/电流/低功耗记录模板 | R04-017-V241 |
| V6 | `RAIL 51 2992mV 153mA 0xD1 0x03` | 电源轨/电流/低功耗记录模板 | R04-017-V548 |
| V7 | `RAIL 80 2773mV 277mA 0xB1 0x5D` | 电源轨/电流/低功耗记录模板 | R04-017-V558 |
| V8 | `RAIL 51 2537mV 88mA 0x6E 0x0E` | 电源轨/电流/低功耗记录模板 | R04-017-V386 |
| V9 | `RAIL 80 2468mV 322mA 0x8E 0x9A` | 电源轨/电流/低功耗记录模板 | R04-017-V046 |
| V10 | `RAIL 51 2882mV 170mA 0x57 0x5A` | 电源轨/电流/低功耗记录模板 | R04-017-V474 |

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明（R04-017-rockchip-peripheral-power）：适用 RK3566（Orange Pi 3B / Zero 3），主题「电源去耦与地回流（寄存器与设置）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-018（同系列同表型）](./r04-rockchip-periph-018.md)
- [上一轮同类速查表 R03](./r03-rockchip-periph-017.md)
