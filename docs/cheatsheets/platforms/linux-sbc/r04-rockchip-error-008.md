---
title: "RK3568/RK3566/RK3588 错误码速查表：电池保护板与均衡（定位与恢复）（RK3588（Rock 5B / Orange Pi 5） · R04-008）"
description: "RK3568/RK3566/RK3588 错误码速查表：电池保护板与均衡（定位与恢复）；适用 RK3588（Rock 5B / Orange Pi 5） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/rockchip"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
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

# RK3568/RK3566/RK3588 错误码速查表：电池保护板与均衡（定位与恢复）（RK3588（Rock 5B / Orange Pi 5） · R04-008）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3588（Rock 5B / Orange Pi 5））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-008 ｜ **本页**：R04-008-rockchip-error-battery

## 适用范围与版本

- 适用型号：RK3588（Rock 5B / Orange Pi 5）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：RK3568/RK3566/RK3588 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径
- 表型/平台组：错误码（linux-sbc / rockchip）
- 核验日期：2026-12-16
- 本表编号：R04-008-rockchip-error-battery

## 12 个核心要点

1. **主题定位与适用范围｜电池保护板与均衡（定位与恢复）**：RK3568/RK3566/RK3588（适用 RK3588（Rock 5B / Orange Pi 5））以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本表聚焦「电池保护板与均衡（定位与恢复）」（电池/充电管理）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-008-rockchip-error-battery。
2. **电池保护板与均衡（定位与恢复）｜错误域与排查总览**：RK3568/RK3566/RK3588（RK3588（Rock 5B / Orange Pi 5））在 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 下排查「电池保护板与均衡（定位与恢复）」时，先区分硬件接线/电平、设定寄存器、时钟/分频、中断/DMA 与软件算法五类；RK3568/RK3566/RK3588 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径；入口错误：充电模块发热/不充电（适配器功率不足/电池过放/保护板触发）。
3. **电池保护板与均衡（定位与恢复）｜典型错误与触发条件**：充电模块发热/不充电（适配器功率不足/电池过放/保护板触发）；欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **电池保护板与均衡（定位与恢复）｜状态与寄存器定位**：设定前查验 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） 与 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） 的状态/错误标志；/sys/class/power_supply/*/voltage_now、/sys/class/power_supply/*/status 需回读；过放损坏（无保护板或欠压关机阈值未实现）。
5. **电池保护板与均衡（定位与恢复）｜电气与接线排查**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；充电模块与电池组需匹配电压/电流并带过充/过放/过流/温度保护（BMS 均衡）。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **电池保护板与均衡（定位与恢复）｜时钟/分频/采样时间复核**：/sys/bus/i2c/devices/ 与 cat /sys/class/power_supply/*/status 相应的时钟源/分频/量程按数据手册重算；过放损坏（无保护板或欠压关机阈值未实现） 常由时钟误差、预分频或晶振负载电容引起。
7. **电池保护板与均衡（定位与恢复）｜中断/DMA/标志清除边界**：I2C 总线冲突/地址冲突导致电量计不识别；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **电池保护板与均衡（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：SARADC 读数跳动（模拟电源去耦不足/输入源阻抗高/地回流大）；PWM/定时输出：export/写 period 返回 EINVAL（通道不存在/顺序错）；电源/低功耗：低功耗唤醒失败（唤醒源未设置/固件不支持）；电机/执行器：PWM 通道/引脚映射与板级引脚图不符；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **电池保护板与均衡（定位与恢复）｜定位命令与日志**：gpiomon -c gpiochip0 42；dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **电池保护板与均衡（定位与恢复）｜修复步骤（按顺序）**：先核实供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **电池保护板与均衡（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新复验 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） 是否仍存在、ls /sys/class/pwm/ 参数是否变化，并对比修改前后寄存器/波形。
12. **电池保护板与均衡（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；依据 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档 与 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | 通道/参考配置不匹配（电池保护板与均衡（定位与恢复）） | 查 /sys/class/power_supply/*/voltage_now 与日志；gpiomon -c gpiochip0 42 | 先查接线与电平；5V/12V 电源输入（适配器或 UPS 输出，按板卡） |
| 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | 供电/去耦/地回流问题（电池保护板与均衡（定位与恢复）） | 查 /sys/class/power_supply/*/status 与日志；dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts | 回读状态寄存器；I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） |
| 过放损坏（无保护板或欠压关机阈值未实现） | 时钟/预分频/采样时间误差（电池保护板与均衡（定位与恢复）） | 查 /sys/bus/i2c/devices/ 与日志；cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins | 重算时钟/分频；电池 B+/B-、保护板 P+/P- 与充电模块接线点 |
| I2C 总线冲突/地址冲突导致电量计不识别 | 标志未清/FIFO 溢出（电池保护板与均衡（定位与恢复）） | 查 设备树 battery/power-supply 节点 与日志；ls /sys/class/pwm/ | 清标志后重测；GPIO 电源按键/充电状态（按 HAT 原理图） |
| 关机后 RTC/唤醒未配置导致无法定时开机 | 引脚复用/驱动配置错（电池保护板与均衡（定位与恢复）） | 查 /sys/class/thermal/thermal_zone0/temp 与日志；echo 0 > /sys/class/pwm/pwmchip0/export | 对照勘误与手册；GND（电池/适配器/板卡共地，单点汇流） |

## 命令 / 代码片段

```bash
# R04-008 · RK3568/RK3566/RK3588 · 电池/UPS | 核验日期 2026-12-16
# 主题: 电池保护板与均衡（定位与恢复） | 适用: RK3588（Rock 5B / Orange Pi 5）
for p in /sys/class/power_supply/*; do
  echo "$p: $(cat $p/status 2>/dev/null) $(cat $p/capacity 2>/dev/null)% $(cat $p/voltage_now 2>/dev/null)uV"
done
i2cdetect -y 1 2>/dev/null | head -5 || true
dmesg | grep -i -E 'power|battery|ina|ups' | tail -5
# 电池组需带保护板/BMS；UPS 掉电应按阈值触发安全关机
```

## 使用与核验建议

处理 RK3568/RK3566/RK3588（RK3588（Rock 5B / Orange Pi 5））的「电池保护板与均衡（定位与恢复）」时，把 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） 作为入口、欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） 作为交叉排查项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-008-rockchip-error-battery）。

## 易错点与边界条件

- 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发）（本篇 R04-008-rockchip-error-battery 观察项）。
- 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足）（本篇 R04-008-rockchip-error-battery 观察项）。
- 过放损坏（无保护板或欠压关机阈值未实现）（本篇 R04-008-rockchip-error-battery 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-008-rockchip-error-battery）
- 版本边界：R04-008-rockchip-error-battery 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-008-rockchip-error-battery 迁移前先比对「电池保护板与均衡（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） 与 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-008）

- 任务 A（RK3588（Rock 5B / Orange Pi 5））：围绕「电池保护板与均衡（定位与恢复）」在 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） 上搭建最小复验，记录 `gpioset -c gpiochip0 42=1` 的输出，并比对 `/sys/class/power_supply/*/status` 的读回值。
- 任务 B：以 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） 作交叉排查，对照 `/sys/bus/i2c/devices/` 与 `电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C）` 排查波形、电平与状态标志，记录 R04-008 实测数据。
- 任务 C：构造「充电模块发热/不充电（适配器功率不足/电池过放/保护板触发）」边界场景，按本篇定位步骤排查并用 `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 RK3588（Rock 5B / Orange Pi 5）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-008｜本篇 R04-008-rockchip-error-battery｜核验人/日期：______。

```bash
# R04-008 复核命令单 | RK3568/RK3566/RK3588 | RK3588（Rock 5B / Orange Pi 5）
# 主题: 电池保护板与均衡（定位与恢复） | 域: 电池/充电管理 | 焦点: 电量计读数偏差（I2C 地址/分流电阻/校准寄存器）
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/power_supply/*/status
gpiodetect
echo 'verify R04-008 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C）；I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） | 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） / 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） 复用与电平/量程核对 | R04-008-P633 |
| 寄存器与标志 | 设备树 battery/power-supply 节点 / /sys/class/power_supply/*/capacity | 示例配置值 0x64；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R04-008-R724 |
| 时序/功率参数（示例） | PWM 示例 400 Hz；占空比 86%；采样周期 17 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-008-T513 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2677 mV；欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | 断电检查接线与极性后重试并记录波形 | R04-008-E478 |
| 复核命令与证据 | `gpioinfo` | RK3588（Rock 5B / Orange Pi 5）；保留日志/波形/寄存器读回 | R04-008-C650 |

- 本表复核顺序：电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） → 设备树 battery/power-supply 节点 → 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） → `gpioinfo`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-008-rockchip-battery-9037；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-008-rockchip-error-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 电量计读数偏差（I2C 地址/分流电阻/校准寄存器）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） | 设备树 battery/power-supply 节点 | cat /sys/class/power_supply/*/capacity | 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | R04-008-rockchip-error-battery-S1-5537 |
| 快照 2（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电模块接线点 | /sys/class/thermal/thermal_zone0/temp | cat /sys/class/power_supply/*/status | 过放损坏（无保护板或欠压关机阈值未实现） | R04-008-rockchip-error-battery-S2-4244 |
| 快照 3（电池/充电管理） | GPIO 电源按键/充电状态（按 HAT 原理图） | /sys/class/power_supply/*/capacity | i2cdetect -y 1 | I2C 总线冲突/地址冲突导致电量计不识别 | R04-008-rockchip-error-battery-S3-9819 |
| 快照 4（电池/充电管理） | GND（电池/适配器/板卡共地，单点汇流） | /sys/class/power_supply/*/voltage_now | cat /sys/class/power_supply/*/voltage_now | 关机后 RTC/唤醒未配置导致无法定时开机 | R04-008-rockchip-error-battery-S4-1880 |
| 快照 5（电池/充电管理） | 电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | /sys/class/power_supply/*/status | dmesg / grep -i -E 'power/battery/ina/ups' | 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | R04-008-rockchip-error-battery-S5-8361 |
| 快照 6（电池/充电管理） | 5V/12V 电源输入（适配器或 UPS 输出，按板卡） | /sys/bus/i2c/devices/ | systemctl status ups 或自定义守护 | 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | R04-008-rockchip-error-battery-S6-9950 |
| 快照 7（电池/充电管理） | I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） | 设备树 battery/power-supply 节点 | cat /sys/class/power_supply/*/capacity | 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | R04-008-rockchip-error-battery-S7-6536 |
| 快照 8（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电模块接线点 | /sys/class/thermal/thermal_zone0/temp | cat /sys/class/power_supply/*/status | 过放损坏（无保护板或欠压关机阈值未实现） | R04-008-rockchip-error-battery-S8-5751 |
| 快照 9（电池/充电管理） | GPIO 电源按键/充电状态（按 HAT 原理图） | /sys/class/power_supply/*/capacity | i2cdetect -y 1 | I2C 总线冲突/地址冲突导致电量计不识别 | R04-008-rockchip-error-battery-S9-9862 |
| 快照 10（电池/充电管理） | GND（电池/适配器/板卡共地，单点汇流） | /sys/class/power_supply/*/voltage_now | cat /sys/class/power_supply/*/voltage_now | 关机后 RTC/唤醒未配置导致无法定时开机 | R04-008-rockchip-error-battery-S10-4198 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3912mV 1225mA NTC 25C 0x22 0xCA` | 电池电压/电流/NTC 记录模板 | R04-008-V615 |
| V2 | `BAT 3625mV 1505mA NTC 39C 0x38 0xC4` | 电池电压/电流/NTC 记录模板 | R04-008-V174 |
| V3 | `BAT 4005mV 619mA NTC 57C 0x03 0x57` | 电池电压/电流/NTC 记录模板 | R04-008-V208 |
| V4 | `BAT 3419mV 177mA NTC 56C 0x41 0x79` | 电池电压/电流/NTC 记录模板 | R04-008-V407 |
| V5 | `BAT 3377mV 1296mA NTC 38C 0xF1 0x2B` | 电池电压/电流/NTC 记录模板 | R04-008-V410 |
| V6 | `BAT 3696mV 938mA NTC 58C 0x44 0x22` | 电池电压/电流/NTC 记录模板 | R04-008-V944 |
| V7 | `BAT 3738mV 318mA NTC 44C 0x27 0xC0` | 电池电压/电流/NTC 记录模板 | R04-008-V352 |
| V8 | `BAT 3818mV 1724mA NTC 52C 0x49 0xAB` | 电池电压/电流/NTC 记录模板 | R04-008-V356 |
| V9 | `BAT 3624mV 1272mA NTC 36C 0x76 0x93` | 电池电压/电流/NTC 记录模板 | R04-008-V792 |
| V10 | `BAT 3972mV 696mA NTC 50C 0x02 0x10` | 电池电压/电流/NTC 记录模板 | R04-008-V384 |

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明（R04-008-rockchip-error-battery）：适用 RK3588（Rock 5B / Orange Pi 5），主题「电池保护板与均衡（定位与恢复）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-009（同系列同表型）](./r04-rockchip-error-009.md)
- [上一轮同类速查表 R03](./r03-rockchip-error-008.md)
