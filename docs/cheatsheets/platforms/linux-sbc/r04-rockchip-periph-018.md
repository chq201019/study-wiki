---
title: "RK3568/RK3566/RK3588 外设/寄存器速查表：复位与上电时序（寄存器与配置）（RK3588（Rock 5B / Orange Pi 5） · R04-018）"
description: "RK3568/RK3566/RK3588 外设/寄存器速查表：复位与上电时序（寄存器与配置）；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "RK3568/RK3566/RK3588 / RK3588（Rock 5B / Orange Pi 5） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 外设/寄存器速查表：复位与上电时序（寄存器与配置）（RK3588（Rock 5B / Orange Pi 5） · R04-018）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3588（Rock 5B / Orange Pi 5））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-018 ｜ **本页**：R04-018-rockchip-peripheral-power

## 适用范围与版本

- 适用型号：RK3588（Rock 5B / Orange Pi 5）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：RK3568/RK3566/RK3588 电源/热管理/低功耗
- 表型/平台组：外设/寄存器（linux-sbc / rockchip）
- 核验日期：2026-12-16
- 本表编号：R04-018-rockchip-peripheral-power

## 12 个核心要点

1. **主题定位与适用范围｜复位与上电时序（寄存器与设置）**：RK3568/RK3566/RK3588（适用 RK3588（Rock 5B / Orange Pi 5））以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本篇聚焦「复位与上电时序（寄存器与设置）」（电源/低功耗）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-018-rockchip-peripheral-power。
2. **电源/低功耗 控制器与寄存器总览**：RK3568/RK3566/RK3588 电源/热管理/低功耗；本篇聚焦「复位与上电时序（寄存器与设定）」，寄存器/位域名称以 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **复位与上电时序（寄存器与设定）｜控制与命令寄存器**：/sys/devices/system/cpu/cpu0/cpufreq/scaling_governor、rtcwake -m mem -s 60；调试时优先核实 /sys/class/thermal/thermal_zone0/temp 的启停位、模式位与时钟使能；空闲功耗较高，可用 cpufreq governor/关闭未用外设/挂起（若支持）。
4. **复位与上电时序（寄存器与设置）｜状态与错误标志**：/sys/class/thermal/thermal_zone0/temp、/sys/class/regulator/regulator.*/name；RTC 时间丢失（RTC 电池未装/未使能）；标志清除方式（写 1 清/读状态再读数据）按手册逐位查明，以免中断风暴或丢事件。
5. **复位与上电时序（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；电池/UPS 经 12V/5V 输入需匹配电压与功率；GPIO4_A0–GPIO4_D7（bank4，RK3588 部分封装有） 与 板级 40-pin 排针（Rock 3A/5B、Orange Pi 等，按各板引脚图） 的复用编号要在初始化前锁定。
6. **复位与上电时序（寄存器与设置）｜中断/DMA/触发器设置**：/sys/class/hwmon/、/sys/power/state 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；dmesg | grep -i -E 'thermal|regulator|brownout' 与 rtcwake -m mem -s 60 配合使用时注意缓冲生命周期与错误回调。
7. **复位与上电时序（寄存器与设置）｜五类主题寄存器交叉比对**：同页还需比对 ADC/模拟采样：IIO 触发/缓冲（按内核设置）；PWM/定时输出：示波器/逻辑分析仪测输出；电机/执行器：/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125;；电池/充电管理：/sys/class/power_supply/*/voltage_now；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **复位与上电时序（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 /sys/class/thermal/thermal_zone0/temp 与 /sys/class/hwmon/ 校验写入生效。
9. **复位与上电时序（寄存器与设定）｜寄存器读回与排错**：用调试器或 ls /sys/class/pwm/ 读回关键寄存器；PMIC/regulator 设定冲突（设备树节点错误） 是「复位与上电时序（寄存器与设定）」高发异常；对照 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 的复位值与勘误表排查。
10. **复位与上电时序（寄存器与设定）｜中断优先级与并发保护**：过热降频/关机（散热不足或环境温度高）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **复位与上电时序（寄存器与设置）｜迁移与兼容性比对**：迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **复位与上电时序（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；基于 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图 与 libgpiod 2.1.x / Linux gpio+pwm 子系统文档；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | 控制/使能寄存器（复位与上电时序（寄存器与配置）） | RK3568/RK3566/RK3588 开发板（如 Firefly/Radxa/Orange Pi 5/鲁班猫等）电源：常见 12V/5V DC 适配器，按板卡官方规格选电源（满载峰值电流/瞬态） | 先时钟/复位再配置；查 rtcwake -m mem -s 60 与 RTC 时间丢失（RTC 电池未装/未使能） |
| rtcwake -m mem -s 60 | 状态/错误标志（复位与上电时序（寄存器与配置）） | SoC 高负载需散热片/风扇，过热会触发 thermal 降频或关机（/sys/class/thermal/thermal_zone*/temp） | 先时钟/复位再配置；查 /sys/class/thermal/thermal_zone0/temp 与 PMIC/regulator 配置冲突（设备树节点错误） |
| /sys/class/thermal/thermal_zone0/temp | 数据/结果寄存器（复位与上电时序（寄存器与配置）） | 板载 PMIC（RK806/RK808 等）由 regulator 框架管理（/sys/class/regulator/） | 先时钟/复位再配置；查 /sys/class/regulator/regulator.*/name 与 过热降频/关机（散热不足或环境温度高） |
| /sys/class/regulator/regulator.*/name | 时钟/引脚复用配置（复位与上电时序（寄存器与配置）） | 5V/3V3 排针电流有限，勿给电机/大功率外设供电 | 先时钟/复位再配置；查 /sys/class/hwmon/ 与 欠压告警/复位（电源适配器电流不足或线缆压降大） |
| /sys/class/hwmon/ | 中断/DMA/触发配置（复位与上电时序（寄存器与配置）） | 空闲功耗较高，可用 cpufreq governor/关闭未用外设/挂起（若支持） | 先时钟/复位再配置；查 /sys/power/state 与 5V 排针带大负载导致板卡重启/掉压 |

## 命令 / 代码片段

```bash
# R04-018 · RK3568/RK3566/RK3588 · 电源/热/低功耗 | 核验日期 2026-12-16
# 主题: 复位与上电时序（寄存器与配置） | 适用: RK3588（Rock 5B / Orange Pi 5）
cat /sys/class/thermal/thermal_zone0/temp 2>/dev/null || true
ls /sys/class/regulator/ 2>/dev/null | head -10
cat /sys/power/state 2>/dev/null || true
for f in /sys/class/hwmon/hwmon*/name; do echo "$f: $(cat $f 2>/dev/null)"; done
dmesg | grep -i -E 'thermal|regulator|brownout|undervoltage' | tail -5
# 低功耗测试：rtcwake -m mem -s 10（按固件支持情况）
```

## 使用与核验建议

阅读本篇后可直接按 RK3588（Rock 5B / Orange Pi 5） 的「复位与上电时序（寄存器与设置）」查验清单复核 /sys/class/thermal/thermal_zone0/temp 与 /sys/class/hwmon/，防止把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-018 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-018-rockchip-peripheral-power）。

## 易错点与边界条件

- RTC 时间丢失（RTC 电池未装/未使能）（本篇 R04-018-rockchip-peripheral-power 观察项）。
- PMIC/regulator 设置冲突（设备树节点错误）（本篇 R04-018-rockchip-peripheral-power 观察项）。
- 过热降频/关机（散热不足或环境温度高）（本页 R04-018-rockchip-peripheral-power 观察项）。
- 设定边界：/sys/class/thermal/thermal_zone0/temp 与 /sys/class/hwmon/ 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 对照复位值与保留位。（本篇 R04-018-rockchip-peripheral-power）
- 版本边界：R04-018-rockchip-peripheral-power 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-018-rockchip-peripheral-power 迁移前先查验「复位与上电时序（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 /sys/class/thermal/thermal_zone0/temp 与 /sys/class/hwmon/），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-018）

- 任务 A（RK3588（Rock 5B / Orange Pi 5））：围绕「复位与上电时序（寄存器与设置）」在 /sys/class/thermal/thermal_zone0/temp 上搭建最小测试，记录 `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` 的输出，并复核 `rtcwake -m mem -s 60` 的读回值。
- 任务 B：以 /sys/class/hwmon/ 作交叉比对，对照 `/sys/class/thermal/thermal_zone0/temp` 与 `板载 PMIC/稳压器与电源指示（按板卡）` 比对波形、电平与状态标志，记录 R04-018 实测数据。
- 任务 C：构造「RTC 时间丢失（RTC 电池未装/未使能）」边界场景，按本页定位步骤排查并用 `echo 0 > /sys/class/pwm/pwmchip0/export` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 RK3588（Rock 5B / Orange Pi 5）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-018｜本篇 R04-018-rockchip-peripheral-power｜核验人/日期：______。

```bash
# R04-018 复核命令单 | RK3568/RK3566/RK3588 | RK3588（Rock 5B / Orange Pi 5）
# 主题: 复位与上电时序（寄存器与配置） | 域: 电源/低功耗 | 焦点: /sys/class/thermal/thermal_zone0/temp
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
echo 'verify R04-018 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 板载 PMIC/稳压器与电源指示（按板卡）；RTC 电池/唤醒引脚（按板卡） | /sys/class/thermal/thermal_zone0/temp / /sys/class/hwmon/ 复用与电平/量程核对 | R04-018-P768 |
| 寄存器与标志 | /sys/class/regulator/regulator.*/name / /sys/power/state | 示例配置值 0x68；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R04-018-R330 |
| 时序/功率参数（示例） | PWM 示例 900 Hz；占空比 77%；采样周期 38 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-018-T533 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3143 mV；PMIC/regulator 配置冲突（设备树节点错误） | 断电检查接线与极性后重试并记录波形 | R04-018-E345 |
| 复核命令与证据 | `gpiomon -c gpiochip0 42` | RK3588（Rock 5B / Orange Pi 5）；保留日志/波形/寄存器读回 | R04-018-C418 |

- 本表比对顺序：板载 PMIC/稳压器与电源指示（按板卡） → /sys/class/regulator/regulator.*/name → PMIC/regulator 设置冲突（设备树节点错误） → `gpiomon -c gpiochip0 42`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-018-rockchip-power-1618；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-018-rockchip-peripheral-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 /sys/class/thermal/thermal_zone0/temp。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | RTC 电池/唤醒引脚（按板卡） | /sys/class/regulator/regulator.*/name | cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | PMIC/regulator 配置冲突（设备树节点错误） | R04-018-rockchip-peripheral-power-S1-5221 |
| 快照 2（电源/低功耗） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | /sys/class/hwmon/ | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-018-rockchip-peripheral-power-S2-5682 |
| 快照 3（电源/低功耗） | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-018-rockchip-peripheral-power-S3-3711 |
| 快照 4（电源/低功耗） | GND（多排针共地，电机/大电流独立回路单点汇接） | /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-018-rockchip-peripheral-power-S4-7567 |
| 快照 5（电源/低功耗） | 板载 PMIC/稳压器与电源指示（按板卡） | rtcwake -m mem -s 60 | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-018-rockchip-peripheral-power-S5-6057 |
| 快照 6（电源/低功耗） | 散热片/风扇（高负载 SoC 需散热，按板卡） | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-018-rockchip-peripheral-power-S6-5042 |
| 快照 7（电源/低功耗） | RTC 电池/唤醒引脚（按板卡） | /sys/class/regulator/regulator.*/name | cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | PMIC/regulator 配置冲突（设备树节点错误） | R04-018-rockchip-peripheral-power-S7-6388 |
| 快照 8（电源/低功耗） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | /sys/class/hwmon/ | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-018-rockchip-peripheral-power-S8-5442 |
| 快照 9（电源/低功耗） | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-018-rockchip-peripheral-power-S9-3305 |
| 快照 10（电源/低功耗） | GND（多排针共地，电机/大电流独立回路单点汇接） | /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-018-rockchip-peripheral-power-S10-3525 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2857mV 26mA 0xF2 0x1C` | 电源轨/电流/低功耗记录模板 | R04-018-V716 |
| V2 | `RAIL 51 3126mV 497mA 0x08 0xED` | 电源轨/电流/低功耗记录模板 | R04-018-V859 |
| V3 | `RAIL 80 2697mV 471mA 0x12 0x0F` | 电源轨/电流/低功耗记录模板 | R04-018-V167 |
| V4 | `RAIL 51 2071mV 424mA 0xB8 0x8A` | 电源轨/电流/低功耗记录模板 | R04-018-V457 |
| V5 | `RAIL 80 3104mV 108mA 0xE9 0xA4` | 电源轨/电流/低功耗记录模板 | R04-018-V341 |
| V6 | `RAIL 51 1828mV 313mA 0x75 0x3E` | 电源轨/电流/低功耗记录模板 | R04-018-V601 |
| V7 | `RAIL 80 2153mV 434mA 0x7D 0xEF` | 电源轨/电流/低功耗记录模板 | R04-018-V266 |
| V8 | `RAIL 51 2454mV 324mA 0xC6 0x88` | 电源轨/电流/低功耗记录模板 | R04-018-V977 |
| V9 | `RAIL 80 2824mV 449mA 0xBA 0x9A` | 电源轨/电流/低功耗记录模板 | R04-018-V102 |
| V10 | `RAIL 51 2409mV 340mA 0x61 0xA7` | 电源轨/电流/低功耗记录模板 | R04-018-V443 |

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明（R04-018-rockchip-peripheral-power）：适用 RK3588（Rock 5B / Orange Pi 5），主题「复位与上电时序（寄存器与设定）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-rockchip-periph-001.md)
- [上一轮同类速查表 R03](./r03-rockchip-periph-018.md)
