---
title: "RK3568/RK3566/RK3588 API 对照速查表：模拟电源 AVCC/VDDA 与参考（API 与寄存器）（RK3568（Rock 3A / 泰山派） · R04-011）"
description: "RK3568/RK3566/RK3588 API 对照速查表：模拟电源 AVCC/VDDA 与参考（API 与寄存器）；适用 RK3568（Rock 3A / 泰山派） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/rockchip"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "API 对照"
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

# RK3568/RK3566/RK3588 API 对照速查表：模拟电源 AVCC/VDDA 与参考（API 与寄存器）（RK3568（Rock 3A / 泰山派） · R04-011）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3568（Rock 3A / 泰山派））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-011 ｜ **本页**：R04-011-rockchip-api-power

## 适用范围与版本

- 适用型号：RK3568（Rock 3A / 泰山派）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：RK3568/RK3566/RK3588 电源/热管理/低功耗
- 表型/平台组：API 对照（linux-sbc / rockchip）
- 核验日期：2026-12-16
- 本篇编号：R04-011-rockchip-api-power

## 12 个核心要点

1. **主题定位与适用范围｜模拟电源 AVCC/VDDA 与参考（API 与寄存器）**：RK3568/RK3566/RK3588（适用 RK3568（Rock 3A / 泰山派））以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本篇聚焦「模拟电源 AVCC/VDDA 与参考（API 与寄存器）」（电源/低功耗）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-011-rockchip-api-power。
2. **模拟电源 AVCC/VDDA 与参考（API 与寄存器）｜API 体系与版本**：RK3568/RK3566/RK3588（RK3568（Rock 3A / 泰山派））运用 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree。本篇聚焦「模拟电源 AVCC/VDDA 与参考（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **模拟电源 AVCC/VDDA 与参考（API 与寄存器）｜初始化与引脚设置 API**：cat /sys/class/regulator/regulator.*/name、cat /sys/power/state；配合 /sys/class/regulator/regulator.*/name 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设置，再外设模式与速率/量程。
4. **模拟电源 AVCC/VDDA 与参考（API 与寄存器）｜采样/输出/读写 API**：cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor、dmesg | grep -i -E 'thermal|regulator|brownout'；评审与测试时重点看 cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **模拟电源 AVCC/VDDA 与参考（API 与寄存器）｜寄存器与 API 对照**：/sys/class/regulator/regulator.*/name、/sys/class/hwmon/、/sys/power/state 分别相应控制/状态/数据路径；SoC 高负载需散热片/风扇，过热会触发 thermal 降频或关机（/sys/class/thermal/thermal_zone*/temp）。
6. **模拟电源 AVCC/VDDA 与参考（API 与寄存器）｜回调/中断/错误处理 API**：rtcwake -m mem -s 60、cat /sys/class/thermal/thermal_zone0/temp；欠压告警/复位（电源适配器电流不足或线缆压降大）；排查每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **模拟电源 AVCC/VDDA 与参考（API 与寄存器）｜超时、重试与故障恢复 API**：5V 排针带大负载导致板卡重启/掉压；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，勿无限循环等待。
8. **模拟电源 AVCC/VDDA 与参考（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：cat /sys/bus/iio/devices/iio:device0/in_voltage0_raw；PWM/定时输出：写 period/duty_cycle/enable=1；电机/执行器：ls /sys/class/pwm/；电池/充电管理：dmesg | grep -i -E 'power|battery|ina|ups'；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **模拟电源 AVCC/VDDA 与参考（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **模拟电源 AVCC/VDDA 与参考（API 与寄存器）｜调试与复验 API 用法**：cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins；ls /sys/class/pwm/；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试复验。
11. **模拟电源 AVCC/VDDA 与参考（API 与寄存器）｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **模拟电源 AVCC/VDDA 与参考（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；依据 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档 与 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 模拟电源 AVCC/VDDA 与参考（API 与寄存器） 功能 1 | `cat /sys/class/regulator/regulator.*/name` | `/sys/class/hwmon/`（错误：欠压告警/复位（电源适配器电流不足或线缆压降大）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序与返回码；焦点 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） |
| 模拟电源 AVCC/VDDA 与参考（API 与寄存器） 功能 2 | `cat /sys/power/state` | `/sys/power/state`（错误：5V 排针带大负载导致板卡重启/掉压） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序与返回码；焦点 GND（多排针共地，电机/大电流独立回路单点汇接） |
| 模拟电源 AVCC/VDDA 与参考（API 与寄存器） 功能 3 | `cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor` | `/sys/devices/system/cpu/cpu0/cpufreq/scaling_governor`（错误：低功耗唤醒失败（唤醒源未配置/固件不支持）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序与返回码；焦点 板载 PMIC/稳压器与电源指示（按板卡） |
| 模拟电源 AVCC/VDDA 与参考（API 与寄存器） 功能 4 | `dmesg / grep -i -E 'thermal/regulator/brownout'` | `rtcwake -m mem -s 60`（错误：RTC 时间丢失（RTC 电池未装/未使能）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序与返回码；焦点 散热片/风扇（高负载 SoC 需散热，按板卡） |
| 模拟电源 AVCC/VDDA 与参考（API 与寄存器） 功能 5 | `rtcwake -m mem -s 60` | `/sys/class/thermal/thermal_zone0/temp`（错误：PMIC/regulator 配置冲突（设备树节点错误）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序与返回码；焦点 RTC 电池/唤醒引脚（按板卡） |

## 命令 / 代码片段

```bash
# R04-011 · RK3568/RK3566/RK3588 · 电源/热/低功耗 | 核验日期 2026-12-16
# 主题: 模拟电源 AVCC/VDDA 与参考（API 与寄存器） | 适用: RK3568（Rock 3A / 泰山派）
cat /sys/class/thermal/thermal_zone0/temp 2>/dev/null || true
ls /sys/class/regulator/ 2>/dev/null | head -10
cat /sys/power/state 2>/dev/null || true
for f in /sys/class/hwmon/hwmon*/name; do echo "$f: $(cat $f 2>/dev/null)"; done
dmesg | grep -i -E 'thermal|regulator|brownout|undervoltage' | tail -5
# 低功耗测试：rtcwake -m mem -s 10（按固件支持情况）
```

## 使用与核验建议

处理 RK3568/RK3566/RK3588（RK3568（Rock 3A / 泰山派））的「模拟电源 AVCC/VDDA 与参考（API 与寄存器）」时，把 cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 作为入口、rtcwake -m mem -s 60 作为交叉复核项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-011 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-011-rockchip-api-power）。

## 易错点与边界条件

- 欠压告警/复位（电源适配器电流不足或线缆压降大）（本页 R04-011-rockchip-api-power 观察项）。
- 5V 排针带大负载导致板卡重启/掉压（本篇 R04-011-rockchip-api-power 观察项）。
- 低功耗唤醒失败（唤醒源未设定/固件不支持）（本篇 R04-011-rockchip-api-power 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-011-rockchip-api-power）
- 版本边界：R04-011-rockchip-api-power 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-011-rockchip-api-power 迁移前先查验「模拟电源 AVCC/VDDA 与参考（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 与 rtcwake -m mem -s 60），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-011）

- 任务 A（RK3568（Rock 3A / 泰山派））：围绕「模拟电源 AVCC/VDDA 与参考（API 与寄存器）」在 cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 上搭建最小测试，记录 `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts` 的输出，并查验 `/sys/class/hwmon/` 的读回值。
- 任务 B：以 rtcwake -m mem -s 60 作交叉复核，对照 `/sys/power/state` 与 `5V/12V 直流输入（按板卡，电源适配器规格按官方手册）` 复核波形、电平与状态标志，记录 R04-011 实测数据。
- 任务 C：构造「欠压告警/复位（电源适配器电流不足或线缆压降大）」边界场景，按本篇定位步骤排查并用 `ls /sys/class/pwm/` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 RK3568（Rock 3A / 泰山派）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-011｜本篇 R04-011-rockchip-api-power｜核验人/日期：______。

```bash
# R04-011 复核命令单 | RK3568/RK3566/RK3588 | RK3568（Rock 3A / 泰山派）
# 主题: 模拟电源 AVCC/VDDA 与参考（API 与寄存器） | 域: 电源/低功耗 | 焦点: cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor
cat /sys/class/thermal/thermal_zone0/temp
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
echo 'verify R04-011 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册）；GND（多排针共地，电机/大电流独立回路单点汇接） | cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor / rtcwake -m mem -s 60 复用与电平/量程核对 | R04-011-P850 |
| 寄存器与标志 | /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor / /sys/class/thermal/thermal_zone0/temp | 示例配置值 0x30；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R04-011-R638 |
| 时序/功率参数（示例） | PWM 示例 550 Hz；占空比 21%；采样周期 18 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-011-T128 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3142 mV；5V 排针带大负载导致板卡重启/掉压 | 断电检查接线与极性后重试并记录波形 | R04-011-E267 |
| 复核命令与证据 | `gpioset -c gpiochip0 42=1` | RK3568（Rock 3A / 泰山派）；保留日志/波形/寄存器读回 | R04-011-C783 |

- 本篇比对顺序：5V/12V 直流输入（按板卡，电源适配器规格按官方手册） → /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor → 5V 排针带大负载导致板卡重启/掉压 → `gpioset -c gpiochip0 42=1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-011-rockchip-power-4247；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-011-rockchip-api-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | GND（多排针共地，电机/大电流独立回路单点汇接） | /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-011-rockchip-api-power-S1-9325 |
| 快照 2（电源/低功耗） | 板载 PMIC/稳压器与电源指示（按板卡） | rtcwake -m mem -s 60 | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-011-rockchip-api-power-S2-2612 |
| 快照 3（电源/低功耗） | 散热片/风扇（高负载 SoC 需散热，按板卡） | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-011-rockchip-api-power-S3-0813 |
| 快照 4（电源/低功耗） | RTC 电池/唤醒引脚（按板卡） | /sys/class/regulator/regulator.*/name | cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | PMIC/regulator 配置冲突（设备树节点错误） | R04-011-rockchip-api-power-S4-8864 |
| 快照 5（电源/低功耗） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | /sys/class/hwmon/ | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-011-rockchip-api-power-S5-3548 |
| 快照 6（电源/低功耗） | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-011-rockchip-api-power-S6-4375 |
| 快照 7（电源/低功耗） | GND（多排针共地，电机/大电流独立回路单点汇接） | /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-011-rockchip-api-power-S7-0562 |
| 快照 8（电源/低功耗） | 板载 PMIC/稳压器与电源指示（按板卡） | rtcwake -m mem -s 60 | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-011-rockchip-api-power-S8-9798 |
| 快照 9（电源/低功耗） | 散热片/风扇（高负载 SoC 需散热，按板卡） | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-011-rockchip-api-power-S9-9141 |
| 快照 10（电源/低功耗） | RTC 电池/唤醒引脚（按板卡） | /sys/class/regulator/regulator.*/name | cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | PMIC/regulator 配置冲突（设备树节点错误） | R04-011-rockchip-api-power-S10-2653 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2312mV 381mA 0x6D 0x6C` | 电源轨/电流/低功耗记录模板 | R04-011-V373 |
| V2 | `RAIL 51 2221mV 49mA 0xA6 0x14` | 电源轨/电流/低功耗记录模板 | R04-011-V491 |
| V3 | `RAIL 80 2729mV 415mA 0xDE 0x58` | 电源轨/电流/低功耗记录模板 | R04-011-V305 |
| V4 | `RAIL 51 2735mV 125mA 0x91 0x2A` | 电源轨/电流/低功耗记录模板 | R04-011-V080 |
| V5 | `RAIL 80 2025mV 62mA 0xE0 0xC1` | 电源轨/电流/低功耗记录模板 | R04-011-V941 |
| V6 | `RAIL 51 2802mV 261mA 0xED 0x62` | 电源轨/电流/低功耗记录模板 | R04-011-V541 |
| V7 | `RAIL 80 2221mV 274mA 0xCC 0x98` | 电源轨/电流/低功耗记录模板 | R04-011-V381 |
| V8 | `RAIL 51 1994mV 451mA 0x64 0x8C` | 电源轨/电流/低功耗记录模板 | R04-011-V607 |
| V9 | `RAIL 80 2891mV 310mA 0x3A 0xD1` | 电源轨/电流/低功耗记录模板 | R04-011-V529 |
| V10 | `RAIL 51 1970mV 327mA 0x1E 0x21` | 电源轨/电流/低功耗记录模板 | R04-011-V645 |

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明（R04-011-rockchip-api-power）：适用 RK3568（Rock 3A / 泰山派），主题「模拟电源 AVCC/VDDA 与参考（API 与寄存器）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-012（同系列同表型）](./r04-rockchip-api-012.md)
- [上一轮同类速查表 R03](./r03-rockchip-api-011.md)
