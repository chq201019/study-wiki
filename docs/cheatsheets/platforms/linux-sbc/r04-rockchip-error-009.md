---
title: "RK3568/RK3566/RK3588 错误码速查表：电源路径与 USB 电池切换（定位与恢复）（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R04-009）"
description: "RK3568/RK3566/RK3588 错误码速查表：电源路径与 USB 电池切换（定位与恢复）；适用 RK3588S（Orange Pi 5 / Radxa Rock 5A） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "RK3568/RK3566/RK3588 / RK3588S（Orange Pi 5 / Radxa Rock 5A） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 错误码速查表：电源路径与 USB 电池切换（定位与恢复）（RK3588S（Orange Pi 5 / Radxa Rock 5A） · R04-009）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3588S（Orange Pi 5 / Radxa Rock 5A））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-009 ｜ **本页**：R04-009-rockchip-error-battery

## 适用范围与版本

- 适用型号：RK3588S（Orange Pi 5 / Radxa Rock 5A）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：RK3568/RK3566/RK3588 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径
- 表型/平台组：错误码（linux-sbc / rockchip）
- 核验日期：2026-12-16
- 本表编号：R04-009-rockchip-error-battery

## 12 个核心要点

1. **主题定位与适用范围｜电源路径与 USB 电池切换（定位与恢复）**：RK3568/RK3566/RK3588（适用 RK3588S（Orange Pi 5 / Radxa Rock 5A））以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本表聚焦「电源路径与 USB 电池切换（定位与恢复）」（电池/充电管理）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-009-rockchip-error-battery。
2. **电源路径与 USB 电池切换（定位与恢复）｜错误域与排查总览**：RK3568/RK3566/RK3588（RK3588S（Orange Pi 5 / Radxa Rock 5A））在 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 下排查「电源路径与 USB 电池切换（定位与恢复）」时，先区分硬件接线/电平、设定寄存器、时钟/分频、中断/DMA 与软件算法五类；RK3568/RK3566/RK3588 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径；入口错误：关机后 RTC/唤醒未设定导致无法定时开机。
3. **电源路径与 USB 电池切换（定位与恢复）｜典型错误与触发条件**：关机后 RTC/唤醒未设置导致无法定时开机；电量计读数偏差（I2C 地址/分流电阻/校准寄存器）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **电源路径与 USB 电池切换（定位与恢复）｜状态与寄存器定位**：量产签核前复核 I2C 总线冲突/地址冲突导致电量计不识别 与 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） 的状态/错误标志；/sys/class/thermal/thermal_zone0/temp、/sys/class/power_supply/*/capacity 需回读；充电模块发热/不充电（适配器功率不足/电池过放/保护板触发）。
5. **电源路径与 USB 电池切换（定位与恢复）｜电气与接线排查**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；RK3568/RK3566/RK3588 板卡电池/UPS：通常使用 12V/5V UPS 模块或 UPS HAT（含锂电池组 + BMS + 电量计 I2C），通过 /sys/class/power_supply 或 I2C（INA219/MAX17048）获取电量/电压/电流。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **电源路径与 USB 电池切换（定位与恢复）｜时钟/分频/采样时间比对**：/sys/class/power_supply/*/voltage_now 与 systemctl status ups 或自定义守护 相应的时钟源/分频/量程按数据手册重算；充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） 常由时钟误差、预分频或晶振负载电容引起。
7. **电源路径与 USB 电池切换（定位与恢复）｜中断/DMA/标志清除边界**：欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足）；排查中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **电源路径与 USB 电池切换（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：采样率/触发设定错误导致无法连续采样；PWM/定时输出：/sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载）；电源/低功耗：欠压告警/复位（电源适配器电流不足或线缆压降大）；电机/执行器：H 桥发烫（无死区/续流或电机超流）；勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **电源路径与 USB 电池切换（定位与恢复）｜定位命令与日志**：cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins；ls /sys/class/pwm/；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **电源路径与 USB 电池切换（定位与恢复）｜修复步骤（按顺序）**：先核实供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **电源路径与 USB 电池切换（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 关机后 RTC/唤醒未设置导致无法定时开机 是否仍存在、cat /sys/class/power_supply/*/status 参数是否变化，并对比修改前后寄存器/波形。
12. **电源路径与 USB 电池切换（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；根据 libgpiod 2.1.x / Linux gpio+pwm 子系统文档 与 Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 关机后 RTC/唤醒未配置导致无法定时开机 | 通道/参考配置不匹配（电源路径与 USB 电池切换（定位与恢复）） | 查 /sys/class/thermal/thermal_zone0/temp 与日志；cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins | 先查接线与电平；GND（电池/适配器/板卡共地，单点汇流） |
| 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | 供电/去耦/地回流问题（电源路径与 USB 电池切换（定位与恢复）） | 查 /sys/class/power_supply/*/capacity 与日志；ls /sys/class/pwm/ | 回读状态寄存器；电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） |
| 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | 时钟/预分频/采样时间误差（电源路径与 USB 电池切换（定位与恢复）） | 查 /sys/class/power_supply/*/voltage_now 与日志；echo 0 > /sys/class/pwm/pwmchip0/export | 重算时钟/分频；5V/12V 电源输入（适配器或 UPS 输出，按板卡） |
| 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | 标志未清/FIFO 溢出（电源路径与 USB 电池切换（定位与恢复）） | 查 /sys/class/power_supply/*/status 与日志；cat /sys/class/power_supply/*/status | 清标志后重测；I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） |
| 过放损坏（无保护板或欠压关机阈值未实现） | 引脚复用/驱动配置错（电源路径与 USB 电池切换（定位与恢复）） | 查 /sys/bus/i2c/devices/ 与日志；gpiodetect | 对照勘误与手册；电池 B+/B-、保护板 P+/P- 与充电模块接线点 |

## 命令 / 代码片段

```bash
# R04-009 · RK3568/RK3566/RK3588 · 电池/UPS | 核验日期 2026-12-16
# 主题: 电源路径与 USB 电池切换（定位与恢复） | 适用: RK3588S（Orange Pi 5 / Radxa Rock 5A）
for p in /sys/class/power_supply/*; do
  echo "$p: $(cat $p/status 2>/dev/null) $(cat $p/capacity 2>/dev/null)% $(cat $p/voltage_now 2>/dev/null)uV"
done
i2cdetect -y 1 2>/dev/null | head -5 || true
dmesg | grep -i -E 'power|battery|ina|ups' | tail -5
# 电池组需带保护板/BMS；UPS 掉电应按阈值触发安全关机
```

## 使用与核验建议

围绕 RK3568/RK3566/RK3588 的「电源路径与 USB 电池切换（定位与恢复）」，先在实板或仿真中测试 I2C 总线冲突/地址冲突导致电量计不识别，再对照 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） 与下方表格完成设定复核。 迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-009-rockchip-error-battery）。

## 易错点与边界条件

- 关机后 RTC/唤醒未设定导致无法定时开机（本篇 R04-009-rockchip-error-battery 观察项）。
- 电量计读数偏差（I2C 地址/分流电阻/校准寄存器）（本篇 R04-009-rockchip-error-battery 观察项）。
- 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发）（本篇 R04-009-rockchip-error-battery 观察项）。
- 复现边界：R04-009 的结论以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本页 R04-009-rockchip-error-battery）
- 版本边界：R04-009-rockchip-error-battery 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-009-rockchip-error-battery 迁移前先比对「电源路径与 USB 电池切换（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 I2C 总线冲突/地址冲突导致电量计不识别 与 电量计读数偏差（I2C 地址/分流电阻/校准寄存器）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-009）

- 任务 A（RK3588S（Orange Pi 5 / Radxa Rock 5A））：围绕「电源路径与 USB 电池切换（定位与恢复）」在 I2C 总线冲突/地址冲突导致电量计不识别 上搭建最小复验，记录 `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts` 的输出，并复核 `/sys/class/power_supply/*/capacity` 的读回值。
- 任务 B：以 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） 作交叉查验，对照 `/sys/class/power_supply/*/voltage_now` 与 `GPIO 电源按键/充电状态（按 HAT 原理图）` 查验波形、电平与状态标志，记录 R04-009 实测数据。
- 任务 C：构造「关机后 RTC/唤醒未设置导致无法定时开机」边界场景，按本篇定位步骤排查并用 `ls /sys/class/pwm/` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 RK3588S（Orange Pi 5 / Radxa Rock 5A）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-009｜本页 R04-009-rockchip-error-battery｜核验人/日期：______。

```bash
# R04-009 复核命令单 | RK3568/RK3566/RK3588 | RK3588S（Orange Pi 5 / Radxa Rock 5A）
# 主题: 电源路径与 USB 电池切换（定位与恢复） | 域: 电池/充电管理 | 焦点: I2C 总线冲突/地址冲突导致电量计不识别
cat /sys/class/power_supply/*/status
gpiodetect
gpioinfo
gpioget -c gpiochip0 42
echo 'verify R04-009 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO 电源按键/充电状态（按 HAT 原理图）；电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | I2C 总线冲突/地址冲突导致电量计不识别 / 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） 复用与电平/量程核对 | R04-009-P238 |
| 寄存器与标志 | /sys/class/power_supply/*/status / 设备树 battery/power-supply 节点 | 示例配置值 0x26；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R04-009-R704 |
| 时序/功率参数（示例） | PWM 示例 150 Hz；占空比 69%；采样周期 48 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-009-T709 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3039 mV；电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | 断电检查接线与极性后重试并记录波形 | R04-009-E914 |
| 复核命令与证据 | `gpioset -c gpiochip0 42=1` | RK3588S（Orange Pi 5 / Radxa Rock 5A）；保留日志/波形/寄存器读回 | R04-009-C572 |

- 本表查验顺序：GPIO 电源按键/充电状态（按 HAT 原理图） → /sys/class/power_supply/*/status → 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） → `gpioset -c gpiochip0 42=1`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-009-rockchip-battery-8235；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-009-rockchip-error-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 I2C 总线冲突/地址冲突导致电量计不识别。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | 电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | /sys/class/power_supply/*/status | dmesg / grep -i -E 'power/battery/ina/ups' | 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | R04-009-rockchip-error-battery-S1-9863 |
| 快照 2（电池/充电管理） | 5V/12V 电源输入（适配器或 UPS 输出，按板卡） | /sys/bus/i2c/devices/ | systemctl status ups 或自定义守护 | 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | R04-009-rockchip-error-battery-S2-6190 |
| 快照 3（电池/充电管理） | I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） | 设备树 battery/power-supply 节点 | cat /sys/class/power_supply/*/capacity | 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | R04-009-rockchip-error-battery-S3-9010 |
| 快照 4（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电模块接线点 | /sys/class/thermal/thermal_zone0/temp | cat /sys/class/power_supply/*/status | 过放损坏（无保护板或欠压关机阈值未实现） | R04-009-rockchip-error-battery-S4-3780 |
| 快照 5（电池/充电管理） | GPIO 电源按键/充电状态（按 HAT 原理图） | /sys/class/power_supply/*/capacity | i2cdetect -y 1 | I2C 总线冲突/地址冲突导致电量计不识别 | R04-009-rockchip-error-battery-S5-7374 |
| 快照 6（电池/充电管理） | GND（电池/适配器/板卡共地，单点汇流） | /sys/class/power_supply/*/voltage_now | cat /sys/class/power_supply/*/voltage_now | 关机后 RTC/唤醒未配置导致无法定时开机 | R04-009-rockchip-error-battery-S6-5645 |
| 快照 7（电池/充电管理） | 电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | /sys/class/power_supply/*/status | dmesg / grep -i -E 'power/battery/ina/ups' | 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | R04-009-rockchip-error-battery-S7-4799 |
| 快照 8（电池/充电管理） | 5V/12V 电源输入（适配器或 UPS 输出，按板卡） | /sys/bus/i2c/devices/ | systemctl status ups 或自定义守护 | 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | R04-009-rockchip-error-battery-S8-9068 |
| 快照 9（电池/充电管理） | I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） | 设备树 battery/power-supply 节点 | cat /sys/class/power_supply/*/capacity | 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | R04-009-rockchip-error-battery-S9-9278 |
| 快照 10（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电模块接线点 | /sys/class/thermal/thermal_zone0/temp | cat /sys/class/power_supply/*/status | 过放损坏（无保护板或欠压关机阈值未实现） | R04-009-rockchip-error-battery-S10-6780 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3636mV 971mA NTC 57C 0x85 0x34` | 电池电压/电流/NTC 记录模板 | R04-009-V355 |
| V2 | `BAT 3871mV 1637mA NTC 32C 0xFD 0xF9` | 电池电压/电流/NTC 记录模板 | R04-009-V111 |
| V3 | `BAT 4137mV 1952mA NTC 44C 0x8A 0x1C` | 电池电压/电流/NTC 记录模板 | R04-009-V606 |
| V4 | `BAT 4052mV 1364mA NTC 56C 0xE2 0xE8` | 电池电压/电流/NTC 记录模板 | R04-009-V477 |
| V5 | `BAT 3864mV 1136mA NTC 22C 0xF0 0x77` | 电池电压/电流/NTC 记录模板 | R04-009-V182 |
| V6 | `BAT 3936mV 1122mA NTC 58C 0xE4 0x44` | 电池电压/电流/NTC 记录模板 | R04-009-V782 |
| V7 | `BAT 4022mV 138mA NTC 45C 0x37 0x20` | 电池电压/电流/NTC 记录模板 | R04-009-V949 |
| V8 | `BAT 3338mV 505mA NTC 32C 0x8F 0x37` | 电池电压/电流/NTC 记录模板 | R04-009-V709 |
| V9 | `BAT 3905mV 552mA NTC 44C 0x86 0x9C` | 电池电压/电流/NTC 记录模板 | R04-009-V783 |
| V10 | `BAT 3852mV 1084mA NTC 22C 0xB4 0x7C` | 电池电压/电流/NTC 记录模板 | R04-009-V615 |

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明（R04-009-rockchip-error-battery）：适用 RK3588S（Orange Pi 5 / Radxa Rock 5A），主题「电源路径与 USB 电池切换（定位与恢复）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-010（同系列同表型）](./r04-rockchip-error-010.md)
- [上一轮同类速查表 R03](./r03-rockchip-error-009.md)
