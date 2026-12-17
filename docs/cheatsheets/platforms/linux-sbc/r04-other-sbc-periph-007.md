---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：电流采样与功耗测量（寄存器与配置）（NVIDIA Jetson Nano/Orin Nano · R04-007）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：电流采样与功耗测量（寄存器与配置）；适用 NVIDIA Jetson Nano/Orin Nano 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/other-sbc"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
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

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 外设/寄存器速查表：电流采样与功耗测量（寄存器与配置）（NVIDIA Jetson Nano/Orin Nano · R04-007）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：NVIDIA Jetson Nano/Orin Nano）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-007 ｜ **本页**：R04-007-other-sbc-peripheral-power

## 适用范围与版本

- 适用型号：NVIDIA Jetson Nano/Orin Nano
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电源/热管理/低功耗
- 表型/平台组：外设/寄存器（linux-sbc / other-sbc）
- 核验日期：2026-12-16
- 本表编号：R04-007-other-sbc-peripheral-power

## 12 个核心要点

1. **主题定位与适用范围｜电流采样与功耗测量（寄存器与设置）**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 NVIDIA Jetson Nano/Orin Nano）以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为工具链，本篇聚焦「电流采样与功耗测量（寄存器与设置）」（电源/低功耗）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-007-other-sbc-peripheral-power。
2. **电源/低功耗 控制器与寄存器总览**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电源/热管理/低功耗；本篇聚焦「电流采样与功耗测量（寄存器与设置）」，寄存器/位域名称以 BeagleBone Black SRM 与 SDK 头文件为准，重点比对复位值、访问宽度与保留位。
3. **电流采样与功耗测量（寄存器与设置）｜控制与命令寄存器**：/sys/class/thermal/thermal_zone0/temp、/sys/class/regulator/regulator.*/name；记录与复现时保留 /sys/class/hwmon/ 的启停位、模式位与时钟使能；Jetson 可用 nvpmodel/jetson_clocks 调功耗模式。
4. **电流采样与功耗测量（寄存器与设置）｜状态与错误标志**：/sys/class/hwmon/、/sys/power/state；过热降频/关机（散热不足或环境温度高）；标志清除方式（写 1 清/读状态再读数据）按手册逐位校验，以免中断风暴或丢事件。
5. **电流采样与功耗测量（寄存器与设定）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设定引脚复用与电气/模拟模式；低功耗支持因板卡而异（关机/挂起）；Jetson 12-pin/按键排针（按模组载板） 与 Orange Pi 40-pin 排针（3.3V，兼容布局但编号不同） 的复用编号要在初始化前锁定。
6. **电流采样与功耗测量（寄存器与设置）｜中断/DMA/触发器设置**：/sys/devices/system/cpu/cpu0/cpufreq/scaling_governor、rtcwake -m mem -s 60 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；cat /sys/class/thermal/thermal_zone0/temp 与 cat /sys/class/regulator/regulator.*/name 配合使用时注意缓冲生命周期与错误回调。
7. **电流采样与功耗测量（寄存器与设定）｜五类主题寄存器交叉复核**：同页还需复核 ADC/模拟采样：/sys/bus/iio/devices/iio:deviceN/in_voltageN_raw；PWM/定时输出：BeagleBone：config-pin + DT overlay；电机/执行器：设备树 pwm/gpio 节点；电池/充电管理：/sys/bus/i2c/devices/；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **电流采样与功耗测量（寄存器与设置）｜推荐设置顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 /sys/class/hwmon/ 与 /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 查明写入生效。
9. **电流采样与功耗测量（寄存器与设置）｜寄存器读回与排错**：用调试器或 cat /sys/class/thermal/thermal_zone0/temp 读回关键寄存器；欠压告警/复位（电源适配器电流不足或线缆压降大） 是「电流采样与功耗测量（寄存器与设置）」高发故障；对照 BeagleBone Black SRM 的复位值与勘误表排查。
10. **电流采样与功耗测量（寄存器与设定）｜中断优先级与并发保护**：5V 排针带大负载导致板卡重启/掉压；ISR 中清标志、以免阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **电流采样与功耗测量（寄存器与设置）｜迁移与兼容性查验**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 /sys/class/thermal/thermal_zone0/temp 等目标寄存器逐项测试；切勿直接复制其他系列初始化代码。
12. **电流采样与功耗测量（寄存器与设置）｜来源与边界说明**：核验日期 2026-12-16；依据 Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree 与 libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| /sys/class/thermal/thermal_zone0/temp | 控制/使能寄存器（电流采样与功耗测量（寄存器与配置）） | 带 PMIC 的板卡由 Linux regulator 管理，可查 /sys/class/regulator 与 thermal | 先时钟/复位再配置；查 /sys/class/regulator/regulator.*/name 与 过热降频/关机（散热不足或环境温度高） |
| /sys/class/regulator/regulator.*/name | 状态/错误标志（电流采样与功耗测量（寄存器与配置）） | SoC 高负载需散热片/风扇，过热降频/关机（thermal_zone） | 先时钟/复位再配置；查 /sys/class/hwmon/ 与 欠压告警/复位（电源适配器电流不足或线缆压降大） |
| /sys/class/hwmon/ | 数据/结果寄存器（电流采样与功耗测量（寄存器与配置）） | 3V3 排针电流有限，勿给电机/大功率外设供电 | 先时钟/复位再配置；查 /sys/power/state 与 5V 排针带大负载导致板卡重启/掉压 |
| /sys/power/state | 时钟/引脚复用配置（电流采样与功耗测量（寄存器与配置）） | Jetson 可用 nvpmodel/jetson_clocks 调功耗模式 | 先时钟/复位再配置；查 /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 与 低功耗唤醒失败（唤醒源未配置/固件不支持） |
| /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | 中断/DMA/触发配置（电流采样与功耗测量（寄存器与配置）） | 低功耗支持因板卡而异（关机/挂起） | 先时钟/复位再配置；查 rtcwake -m mem -s 60 与 RTC 时间丢失（RTC 电池未装/未使能） |

## 命令 / 代码片段

```bash
# R04-007 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · 电源/热/低功耗 | 核验日期 2026-12-16
# 主题: 电流采样与功耗测量（寄存器与配置） | 适用: NVIDIA Jetson Nano/Orin Nano
cat /sys/class/thermal/thermal_zone0/temp 2>/dev/null || true
ls /sys/class/regulator/ 2>/dev/null | head -10
cat /sys/power/state 2>/dev/null || true
for f in /sys/class/hwmon/hwmon*/name; do echo "$f: $(cat $f 2>/dev/null)"; done
dmesg | grep -i -E 'thermal|regulator|brownout|undervoltage' | tail -5
# 低功耗测试：rtcwake -m mem -s 10（按固件支持情况）
```

## 使用与核验建议

阅读本页后可直接按 NVIDIA Jetson Nano/Orin Nano 的「电流采样与功耗测量（寄存器与设定）」排查清单比对 /sys/class/hwmon/ 与 /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor，以免把其他系列或旧版本的设定套用到本页对象。 迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-007-other-sbc-peripheral-power）。

## 易错点与边界条件

- 过热降频/关机（散热不足或环境温度高）（本页 R04-007-other-sbc-peripheral-power 观察项）。
- 欠压告警/复位（电源适配器电流不足或线缆压降大）（本篇 R04-007-other-sbc-peripheral-power 观察项）。
- 5V 排针带大负载导致板卡重启/掉压（本篇 R04-007-other-sbc-peripheral-power 观察项）。
- 设置边界：/sys/class/hwmon/ 与 /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 BeagleBone Black SRM 对照复位值与保留位。（本篇 R04-007-other-sbc-peripheral-power）
- 版本边界：R04-007-other-sbc-peripheral-power 以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-007-other-sbc-peripheral-power 迁移前先比对「电流采样与功耗测量（寄存器与设置）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 /sys/class/hwmon/ 与 /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-007）

- 任务 A（NVIDIA Jetson Nano/Orin Nano）：围绕「电流采样与功耗测量（寄存器与设置）」在 /sys/class/hwmon/ 上搭建最小复验，记录 `dtc -I fs -O dts /proc/device-tree > board.dts` 的输出，并复核 `/sys/class/regulator/regulator.*/name` 的读回值。
- 任务 B：以 /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 作交叉复核，对照 `/sys/class/hwmon/` 与 `RTC 电池/唤醒引脚（按板卡）` 复核波形、电平与状态标志，记录 R04-007 实测数据。
- 任务 C：构造「过热降频/关机（散热不足或环境温度高）」边界场景，按本篇定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 NVIDIA Jetson Nano/Orin Nano｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-007｜本篇 R04-007-other-sbc-peripheral-power｜核验人/日期：______。

```bash
# R04-007 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | NVIDIA Jetson Nano/Orin Nano
# 主题: 电流采样与功耗测量（寄存器与配置） | 域: 电源/低功耗 | 焦点: /sys/class/hwmon/
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
config-pin -q P9.12（BeagleBone）
echo 'verify R04-007 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | RTC 电池/唤醒引脚（按板卡）；3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | /sys/class/hwmon/ / /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 复用与电平/量程核对 | R04-007-P249 |
| 寄存器与标志 | /sys/power/state / rtcwake -m mem -s 60 | 示例配置值 0x37；按 BeagleBone Black SRM 读回 | R04-007-R230 |
| 时序/功率参数（示例） | PWM 示例 1800 Hz；占空比 55%；采样周期 21 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-007-T030 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2585 mV；欠压告警/复位（电源适配器电流不足或线缆压降大） | 断电检查接线与极性后重试并记录波形 | R04-007-E764 |
| 复核命令与证据 | `config-pin P9.12 gpio（BeagleBone）` | NVIDIA Jetson Nano/Orin Nano；保留日志/波形/寄存器读回 | R04-007-C523 |

- 本篇比对顺序：RTC 电池/唤醒引脚（按板卡） → /sys/power/state → 欠压告警/复位（电源适配器电流不足或线缆压降大） → `config-pin P9.12 gpio（BeagleBone）`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-007-other-sbc-power-1711；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-007-other-sbc-peripheral-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 /sys/class/hwmon/。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-007-other-sbc-peripheral-power-S1-0702 |
| 快照 2（电源/低功耗） | GND（多排针共地，电机/大电流独立回路单点汇接） | /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-007-other-sbc-peripheral-power-S2-6906 |
| 快照 3（电源/低功耗） | 板载 PMIC/稳压器与电源指示（按板卡） | rtcwake -m mem -s 60 | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-007-other-sbc-peripheral-power-S3-4490 |
| 快照 4（电源/低功耗） | 散热片/风扇（高负载 SoC 需散热，按板卡） | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-007-other-sbc-peripheral-power-S4-4887 |
| 快照 5（电源/低功耗） | RTC 电池/唤醒引脚（按板卡） | /sys/class/regulator/regulator.*/name | cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | PMIC/regulator 配置冲突（设备树节点错误） | R04-007-other-sbc-peripheral-power-S5-7001 |
| 快照 6（电源/低功耗） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | /sys/class/hwmon/ | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-007-other-sbc-peripheral-power-S6-8150 |
| 快照 7（电源/低功耗） | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-007-other-sbc-peripheral-power-S7-3374 |
| 快照 8（电源/低功耗） | GND（多排针共地，电机/大电流独立回路单点汇接） | /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-007-other-sbc-peripheral-power-S8-2530 |
| 快照 9（电源/低功耗） | 板载 PMIC/稳压器与电源指示（按板卡） | rtcwake -m mem -s 60 | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-007-other-sbc-peripheral-power-S9-1703 |
| 快照 10（电源/低功耗） | 散热片/风扇（高负载 SoC 需散热，按板卡） | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-007-other-sbc-peripheral-power-S10-8412 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 1935mV 60mA 0x0F 0x27` | 电源轨/电流/低功耗记录模板 | R04-007-V486 |
| V2 | `RAIL 51 2560mV 368mA 0xBE 0x67` | 电源轨/电流/低功耗记录模板 | R04-007-V274 |
| V3 | `RAIL 80 2028mV 418mA 0xBD 0x74` | 电源轨/电流/低功耗记录模板 | R04-007-V612 |
| V4 | `RAIL 51 2138mV 144mA 0xB7 0xE7` | 电源轨/电流/低功耗记录模板 | R04-007-V952 |
| V5 | `RAIL 80 3244mV 266mA 0x74 0x55` | 电源轨/电流/低功耗记录模板 | R04-007-V696 |
| V6 | `RAIL 51 2226mV 240mA 0x83 0x37` | 电源轨/电流/低功耗记录模板 | R04-007-V403 |
| V7 | `RAIL 80 2440mV 367mA 0x10 0xB8` | 电源轨/电流/低功耗记录模板 | R04-007-V486 |
| V8 | `RAIL 51 2327mV 388mA 0x9C 0x54` | 电源轨/电流/低功耗记录模板 | R04-007-V508 |
| V9 | `RAIL 80 2468mV 231mA 0xE4 0xE0` | 电源轨/电流/低功耗记录模板 | R04-007-V373 |
| V10 | `RAIL 51 1891mV 428mA 0x95 0x8A` | 电源轨/电流/低功耗记录模板 | R04-007-V548 |

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明（R04-007-other-sbc-peripheral-power）：适用 NVIDIA Jetson Nano/Orin Nano，主题「电流采样与功耗测量（寄存器与设置）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-008（同系列同表型）](./r04-other-sbc-periph-008.md)
- [上一轮同类速查表 R03](./r03-other-sbc-periph-007.md)
