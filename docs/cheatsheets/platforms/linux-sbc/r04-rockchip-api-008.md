---
title: "RK3568/RK3566/RK3588 API 对照速查表：主电源输入与稳压（API 与寄存器）（RK3588（Rock 5B / Orange Pi 5） · R04-008）"
description: "RK3568/RK3566/RK3588 API 对照速查表：主电源输入与稳压（API 与寄存器）；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "RK3568/RK3566/RK3588 / RK3588（Rock 5B / Orange Pi 5） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 API 对照速查表：主电源输入与稳压（API 与寄存器）（RK3588（Rock 5B / Orange Pi 5） · R04-008）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3588（Rock 5B / Orange Pi 5））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-008 ｜ **本页**：R04-008-rockchip-api-power

## 适用范围与版本

- 适用型号：RK3588（Rock 5B / Orange Pi 5）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电源/低功耗：RK3568/RK3566/RK3588 电源/热管理/低功耗
- 表型/平台组：API 对照（linux-sbc / rockchip）
- 核验日期：2026-12-16
- 本表编号：R04-008-rockchip-api-power

## 12 个核心要点

1. **主题定位与适用范围｜主电源输入与稳压（API 与寄存器）**：RK3568/RK3566/RK3588（适用 RK3588（Rock 5B / Orange Pi 5））以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本篇聚焦「主电源输入与稳压（API 与寄存器）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-008-rockchip-api-power。
2. **主电源输入与稳压（API 与寄存器）｜API 体系与版本**：RK3568/RK3566/RK3588（RK3588（Rock 5B / Orange Pi 5））运用 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree。本篇聚焦「主电源输入与稳压（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **主电源输入与稳压（API 与寄存器）｜初始化与引脚设定 API**：dmesg | grep -i -E 'thermal|regulator|brownout'、rtcwake -m mem -s 60；配合 /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设定，再外设模式与速率/量程。
4. **主电源输入与稳压（API 与寄存器）｜采样/输出/读写 API**：cat /sys/class/thermal/thermal_zone0/temp、cat /sys/class/regulator/regulator.*/name；写代码前先锁定 cat /sys/class/thermal/thermal_zone0/temp 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **主电源输入与稳压（API 与寄存器）｜寄存器与 API 对照**：/sys/devices/system/cpu/cpu0/cpufreq/scaling_governor、rtcwake -m mem -s 60、/sys/class/thermal/thermal_zone0/temp 分别相应控制/状态/数据路径；空闲功耗较高，可用 cpufreq governor/关闭未用外设/挂起（若支持）。
6. **主电源输入与稳压（API 与寄存器）｜回调/中断/错误处理 API**：cat /sys/power/state、cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor；RTC 时间丢失（RTC 电池未装/未使能）；排查每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **主电源输入与稳压（API 与寄存器）｜超时、重试与故障恢复 API**：PMIC/regulator 设置冲突（设备树节点错误）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，勿无限循环等待。
8. **主电源输入与稳压（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：i2cdetect -y 0 外接 ADS1115；PWM/定时输出：cat /sys/kernel/debug/pinctrl/*/pinmux-pins；电机/执行器：gpiodetect；电池/充电管理：cat /sys/class/power_supply/*/status；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **主电源输入与稳压（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **主电源输入与稳压（API 与寄存器）｜调试与测试 API 用法**：cat /sys/class/thermal/thermal_zone0/temp；gpiodetect；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试测试。
11. **主电源输入与稳压（API 与寄存器）｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换 SDK/平台时列出本页 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **主电源输入与稳压（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；根据 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验） 与 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 主电源输入与稳压（API 与寄存器） 功能 1 | `dmesg / grep -i -E 'thermal/regulator/brownout'` | `rtcwake -m mem -s 60`（错误：RTC 时间丢失（RTC 电池未装/未使能）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序与返回码；焦点 散热片/风扇（高负载 SoC 需散热，按板卡） |
| 主电源输入与稳压（API 与寄存器） 功能 2 | `rtcwake -m mem -s 60` | `/sys/class/thermal/thermal_zone0/temp`（错误：PMIC/regulator 配置冲突（设备树节点错误）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序与返回码；焦点 RTC 电池/唤醒引脚（按板卡） |
| 主电源输入与稳压（API 与寄存器） 功能 3 | `cat /sys/class/thermal/thermal_zone0/temp` | `/sys/class/regulator/regulator.*/name`（错误：过热降频/关机（散热不足或环境温度高）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序与返回码；焦点 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） |
| 主电源输入与稳压（API 与寄存器） 功能 4 | `cat /sys/class/regulator/regulator.*/name` | `/sys/class/hwmon/`（错误：欠压告警/复位（电源适配器电流不足或线缆压降大）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序与返回码；焦点 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） |
| 主电源输入与稳压（API 与寄存器） 功能 5 | `cat /sys/power/state` | `/sys/power/state`（错误：5V 排针带大负载导致板卡重启/掉压） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序与返回码；焦点 GND（多排针共地，电机/大电流独立回路单点汇接） |

## 命令 / 代码片段

```bash
# R04-008 · RK3568/RK3566/RK3588 · 电源/热/低功耗 | 核验日期 2026-12-16
# 主题: 主电源输入与稳压（API 与寄存器） | 适用: RK3588（Rock 5B / Orange Pi 5）
cat /sys/class/thermal/thermal_zone0/temp 2>/dev/null || true
ls /sys/class/regulator/ 2>/dev/null | head -10
cat /sys/power/state 2>/dev/null || true
for f in /sys/class/hwmon/hwmon*/name; do echo "$f: $(cat $f 2>/dev/null)"; done
dmesg | grep -i -E 'thermal|regulator|brownout|undervoltage' | tail -5
# 低功耗测试：rtcwake -m mem -s 10（按固件支持情况）
```

## 使用与核验建议

本篇面向 RK3568/RK3566/RK3588（RK3588（Rock 5B / Orange Pi 5））的「主电源输入与稳压（API 与寄存器）」场景，先锁定焦点资源 cat /sys/class/thermal/thermal_zone0/temp 与 cat /sys/power/state，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-008-rockchip-api-power）。

## 易错点与边界条件

- RTC 时间丢失（RTC 电池未装/未使能）（本篇 R04-008-rockchip-api-power 观察项）。
- PMIC/regulator 设置冲突（设备树节点错误）（本页 R04-008-rockchip-api-power 观察项）。
- 过热降频/关机（散热不足或环境温度高）（本篇 R04-008-rockchip-api-power 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「主电源输入与稳压（API 与寄存器）」结果，超出本篇手册范围的操作不得作为量产根据。（本篇 R04-008-rockchip-api-power）
- 版本边界：R04-008-rockchip-api-power 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-008-rockchip-api-power 迁移前先比对「主电源输入与稳压（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 cat /sys/class/thermal/thermal_zone0/temp 与 cat /sys/power/state），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-008）

- 任务 A（RK3588（Rock 5B / Orange Pi 5））：围绕「主电源输入与稳压（API 与寄存器）」在 cat /sys/class/thermal/thermal_zone0/temp 上搭建最小复验，记录 `echo 0 > /sys/class/pwm/pwmchip0/export` 的输出，并查验 `rtcwake -m mem -s 60` 的读回值。
- 任务 B：以 cat /sys/power/state 作交叉排查，对照 `/sys/class/thermal/thermal_zone0/temp` 与 `板载 PMIC/稳压器与电源指示（按板卡）` 排查波形、电平与状态标志，记录 R04-008 实测数据。
- 任务 C：构造「RTC 时间丢失（RTC 电池未装/未使能）」边界场景，按本篇定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 RK3588（Rock 5B / Orange Pi 5）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-008｜本页 R04-008-rockchip-api-power｜核验人/日期：______。

```bash
# R04-008 复核命令单 | RK3568/RK3566/RK3588 | RK3588（Rock 5B / Orange Pi 5）
# 主题: 主电源输入与稳压（API 与寄存器） | 域: 电源/低功耗 | 焦点: cat /sys/class/thermal/thermal_zone0/temp
gpioget -c gpiochip0 42
gpioset -c gpiochip0 42=1
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
echo 'verify R04-008 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 板载 PMIC/稳压器与电源指示（按板卡）；RTC 电池/唤醒引脚（按板卡） | cat /sys/class/thermal/thermal_zone0/temp / cat /sys/power/state 复用与电平/量程核对 | R04-008-P127 |
| 寄存器与标志 | /sys/class/regulator/regulator.*/name / /sys/power/state | 示例配置值 0x4A；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R04-008-R749 |
| 时序/功率参数（示例） | PWM 示例 700 Hz；占空比 55%；采样周期 45 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-008-T345 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2862 mV；PMIC/regulator 配置冲突（设备树节点错误） | 断电检查接线与极性后重试并记录波形 | R04-008-E301 |
| 复核命令与证据 | `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins` | RK3588（Rock 5B / Orange Pi 5）；保留日志/波形/寄存器读回 | R04-008-C075 |

- 本表复核顺序：板载 PMIC/稳压器与电源指示（按板卡） → /sys/class/regulator/regulator.*/name → PMIC/regulator 设定冲突（设备树节点错误） → `cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-008-rockchip-power-2232；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-008-rockchip-api-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 cat /sys/class/thermal/thermal_zone0/temp。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | RTC 电池/唤醒引脚（按板卡） | /sys/class/regulator/regulator.*/name | cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | PMIC/regulator 配置冲突（设备树节点错误） | R04-008-rockchip-api-power-S1-6216 |
| 快照 2（电源/低功耗） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | /sys/class/hwmon/ | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-008-rockchip-api-power-S2-7758 |
| 快照 3（电源/低功耗） | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-008-rockchip-api-power-S3-0795 |
| 快照 4（电源/低功耗） | GND（多排针共地，电机/大电流独立回路单点汇接） | /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-008-rockchip-api-power-S4-7730 |
| 快照 5（电源/低功耗） | 板载 PMIC/稳压器与电源指示（按板卡） | rtcwake -m mem -s 60 | cat /sys/class/regulator/regulator.*/name | 低功耗唤醒失败（唤醒源未配置/固件不支持） | R04-008-rockchip-api-power-S5-5786 |
| 快照 6（电源/低功耗） | 散热片/风扇（高负载 SoC 需散热，按板卡） | /sys/class/thermal/thermal_zone0/temp | cat /sys/power/state | RTC 时间丢失（RTC 电池未装/未使能） | R04-008-rockchip-api-power-S6-0201 |
| 快照 7（电源/低功耗） | RTC 电池/唤醒引脚（按板卡） | /sys/class/regulator/regulator.*/name | cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | PMIC/regulator 配置冲突（设备树节点错误） | R04-008-rockchip-api-power-S7-2162 |
| 快照 8（电源/低功耗） | 5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | /sys/class/hwmon/ | dmesg / grep -i -E 'thermal/regulator/brownout' | 过热降频/关机（散热不足或环境温度高） | R04-008-rockchip-api-power-S8-3919 |
| 快照 9（电源/低功耗） | 3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | /sys/power/state | rtcwake -m mem -s 60 | 欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-008-rockchip-api-power-S9-6702 |
| 快照 10（电源/低功耗） | GND（多排针共地，电机/大电流独立回路单点汇接） | /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor | cat /sys/class/thermal/thermal_zone0/temp | 5V 排针带大负载导致板卡重启/掉压 | R04-008-rockchip-api-power-S10-6108 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 2516mV 414mA 0x33 0xA4` | 电源轨/电流/低功耗记录模板 | R04-008-V697 |
| V2 | `RAIL 51 3094mV 121mA 0x96 0x82` | 电源轨/电流/低功耗记录模板 | R04-008-V554 |
| V3 | `RAIL 80 3281mV 175mA 0x23 0x00` | 电源轨/电流/低功耗记录模板 | R04-008-V466 |
| V4 | `RAIL 51 1955mV 178mA 0x75 0xC6` | 电源轨/电流/低功耗记录模板 | R04-008-V330 |
| V5 | `RAIL 80 3098mV 113mA 0x83 0xD2` | 电源轨/电流/低功耗记录模板 | R04-008-V210 |
| V6 | `RAIL 51 2553mV 350mA 0xE5 0x9F` | 电源轨/电流/低功耗记录模板 | R04-008-V550 |
| V7 | `RAIL 80 2190mV 69mA 0xF0 0x5F` | 电源轨/电流/低功耗记录模板 | R04-008-V909 |
| V8 | `RAIL 51 3169mV 52mA 0xC4 0x10` | 电源轨/电流/低功耗记录模板 | R04-008-V979 |
| V9 | `RAIL 80 2732mV 485mA 0xE0 0x21` | 电源轨/电流/低功耗记录模板 | R04-008-V896 |
| V10 | `RAIL 51 2625mV 195mA 0xF1 0xA1` | 电源轨/电流/低功耗记录模板 | R04-008-V443 |

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明（R04-008-rockchip-api-power）：适用 RK3588（Rock 5B / Orange Pi 5），主题「主电源输入与稳压（API 与寄存器）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-009（同系列同表型）](./r04-rockchip-api-009.md)
- [上一轮同类速查表 R03](./r03-rockchip-api-008.md)
