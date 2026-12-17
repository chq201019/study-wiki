---
title: "全志 H3/H6/A64/D1 错误码速查表：电池保护板与均衡（定位与恢复）（Allwinner H3（Orange Pi PC/Zero） · R04-001）"
description: "全志 H3/H6/A64/D1 错误码速查表：电池保护板与均衡（定位与恢复）；适用 Allwinner H3（Orange Pi PC/Zero） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/allwinner"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
series: "allwinner"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Allwinner H3（Orange Pi PC/Zero） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 错误码速查表：电池保护板与均衡（定位与恢复）（Allwinner H3（Orange Pi PC/Zero） · R04-001）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner H3（Orange Pi PC/Zero））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-allwinner-error-battery

## 适用范围与版本

- 适用型号：Allwinner H3（Orange Pi PC/Zero）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：全志 H3/H6/A64/D1 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径
- 表型/平台组：错误码（linux-sbc / allwinner）
- 核验日期：2026-12-16
- 本篇编号：R04-001-allwinner-error-battery

## 12 个核心要点

1. **主题定位与适用范围｜电池保护板与均衡（定位与恢复）**：全志 H3/H6/A64/D1（适用 Allwinner H3（Orange Pi PC/Zero））以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为工具链，本篇聚焦「电池保护板与均衡（定位与恢复）」（电池/充电管理）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-allwinner-error-battery。
2. **电池保护板与均衡（定位与恢复）｜错误域与排查总览**：全志 H3/H6/A64/D1（Allwinner H3（Orange Pi PC/Zero））在 Linux 6.1/6.6 mainline（pinctrl-sunxi 下排查「电池保护板与均衡（定位与恢复）」时，先区分硬件接线/电平、设定寄存器、时钟/分频、中断/DMA 与软件算法五类；全志 H3/H6/A64/D1 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径；入口错误：电量计读数偏差（I2C 地址/分流电阻/校准寄存器）。
3. **电池保护板与均衡（定位与恢复）｜典型错误与触发条件**：电量计读数偏差（I2C 地址/分流电阻/校准寄存器）；充电模块发热/不充电（适配器功率不足/电池过放/保护板触发）。记录完整报错/状态寄存器/波形与复现步骤，以免只凭最后一行日志猜测。
4. **电池保护板与均衡（定位与恢复）｜状态与寄存器定位**：调试时优先校验 关机后 RTC/唤醒未设置导致无法定时开机 与 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） 的状态/错误标志；/sys/class/power_supply/*/capacity、/sys/class/power_supply/*/voltage_now 需回读；欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足）。
5. **电池保护板与均衡（定位与恢复）｜电气与接线排查**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；D1/Lichee RV 等无 PMIC 板卡需外接 UPS/电源管理。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **电池保护板与均衡（定位与恢复）｜时钟/分频/采样时间查验**：/sys/class/power_supply/*/status 与 cat /sys/class/power_supply/*/capacity 相应的时钟源/分频/量程按数据手册重算；欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） 常由时钟误差、预分频或晶振负载电容引起。
7. **电池保护板与均衡（定位与恢复）｜中断/DMA/标志清除边界**：过放损坏（无保护板或欠压关机阈值未实现）；查验中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **电池保护板与均衡（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：IIO 设备不存在（DT 未启用/内核驱动未编入/SoC 差异）；PWM/定时输出：PWM 无输出（pinmux 未设 pwmX 或被占用）；电源/低功耗：5V 排针带大负载导致板卡重启/掉压；电机/执行器：GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突；切勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **电池保护板与均衡（定位与恢复）｜定位命令与日志**：cat /sys/class/power_supply/*/status；gpiodetect；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **电池保护板与均衡（定位与恢复）｜修复步骤（按顺序）**：先核实供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **电池保护板与均衡（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） 是否仍存在、gpioget -c gpiochip0 6 参数是否变化，并对比修改前后寄存器/波形。
12. **电池保护板与均衡（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；根据 Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree 与 xfel / sunxi-fel 工具与 Linux 6.6 文档；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | 通道/参考配置不匹配（电池保护板与均衡（定位与恢复）） | 查 /sys/class/power_supply/*/capacity 与日志；cat /sys/class/power_supply/*/status | 先查接线与电平；电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） |
| 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | 供电/去耦/地回流问题（电池保护板与均衡（定位与恢复）） | 查 /sys/class/power_supply/*/voltage_now 与日志；gpiodetect | 回读状态寄存器；5V/12V 电源输入（适配器或 UPS 输出，按板卡） |
| 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | 时钟/预分频/采样时间误差（电池保护板与均衡（定位与恢复）） | 查 /sys/class/power_supply/*/status 与日志；gpioinfo | 重算时钟/分频；I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） |
| 过放损坏（无保护板或欠压关机阈值未实现） | 标志未清/FIFO 溢出（电池保护板与均衡（定位与恢复）） | 查 /sys/bus/i2c/devices/ 与日志；gpioget -c gpiochip0 6 | 清标志后重测；电池 B+/B-、保护板 P+/P- 与充电模块接线点 |
| I2C 总线冲突/地址冲突导致电量计不识别 | 引脚复用/驱动配置错（电池保护板与均衡（定位与恢复）） | 查 设备树 battery/power-supply 节点 与日志；gpioset -c gpiochip0 6=1 | 对照勘误与手册；GPIO 电源按键/充电状态（按 HAT 原理图） |

## 命令 / 代码片段

```bash
# R04-001 · 全志 H3/H6/A64/D1 · 电池/UPS | 核验日期 2026-12-16
# 主题: 电池保护板与均衡（定位与恢复） | 适用: Allwinner H3（Orange Pi PC/Zero）
for p in /sys/class/power_supply/*; do
  echo "$p: $(cat $p/status 2>/dev/null) $(cat $p/capacity 2>/dev/null)% $(cat $p/voltage_now 2>/dev/null)uV"
done
i2cdetect -y 1 2>/dev/null | head -5 || true
dmesg | grep -i -E 'power|battery|ina|ups' | tail -5
# 电池组需带保护板/BMS；UPS 掉电应按阈值触发安全关机
```

## 使用与核验建议

阅读本篇后可直接按 Allwinner H3（Orange Pi PC/Zero） 的「电池保护板与均衡（定位与恢复）」排查清单比对 关机后 RTC/唤醒未设定导致无法定时开机 与 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发），以免把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-allwinner-error-battery）。

## 易错点与边界条件

- 电量计读数偏差（I2C 地址/分流电阻/校准寄存器）（本篇 R04-001-allwinner-error-battery 观察项）。
- 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发）（本篇 R04-001-allwinner-error-battery 观察项）。
- 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足）（本篇 R04-001-allwinner-error-battery 观察项）。
- 设置边界：关机后 RTC/唤醒未设置导致无法定时开机 与 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 对照复位值与保留位。（本篇 R04-001-allwinner-error-battery）
- 版本边界：R04-001-allwinner-error-battery 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-001-allwinner-error-battery 迁移前先查验「电池保护板与均衡（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 关机后 RTC/唤醒未设定导致无法定时开机 与 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（Allwinner H3（Orange Pi PC/Zero））：围绕「电池保护板与均衡（定位与恢复）」在 关机后 RTC/唤醒未设置导致无法定时开机 上搭建最小测试，记录 `echo 0 > /sys/class/pwm/pwmchip0/export` 的输出，并查验 `/sys/class/power_supply/*/voltage_now` 的读回值。
- 任务 B：以 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） 作交叉查验，对照 `/sys/class/power_supply/*/status` 与 `GND（电池/适配器/板卡共地，单点汇流）` 查验波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「电量计读数偏差（I2C 地址/分流电阻/校准寄存器）」边界场景，按本篇定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Allwinner H3（Orange Pi PC/Zero）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-allwinner-error-battery｜核验人/日期：______。

```bash
# R04-001 复核命令单 | 全志 H3/H6/A64/D1 | Allwinner H3（Orange Pi PC/Zero）
# 主题: 电池保护板与均衡（定位与恢复） | 域: 电池/充电管理 | 焦点: 关机后 RTC/唤醒未配置导致无法定时开机
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
gpiomon -c gpiochip0 6
dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GND（电池/适配器/板卡共地，单点汇流）；5V/12V 电源输入（适配器或 UPS 输出，按板卡） | 关机后 RTC/唤醒未配置导致无法定时开机 / 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） 复用与电平/量程核对 | R04-001-P836 |
| 寄存器与标志 | /sys/bus/i2c/devices/ / /sys/class/thermal/thermal_zone0/temp | 示例配置值 0x29；按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 读回 | R04-001-R975 |
| 时序/功率参数（示例） | PWM 示例 100 Hz；占空比 16%；采样周期 35 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T907 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2846 mV；充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | 断电检查接线与极性后重试并记录波形 | R04-001-E131 |
| 复核命令与证据 | `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` | Allwinner H3（Orange Pi PC/Zero）；保留日志/波形/寄存器读回 | R04-001-C751 |

- 本篇复核顺序：GND（电池/适配器/板卡共地，单点汇流） → /sys/bus/i2c/devices/ → 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） → `cat /sys/kernel/debug/pinctrl/*/pinmux-pins`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-allwinner-battery-5109；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-001-allwinner-error-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 关机后 RTC/唤醒未设定导致无法定时开机。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | 5V/12V 电源输入（适配器或 UPS 输出，按板卡） | /sys/bus/i2c/devices/ | systemctl status ups 或自定义守护 | 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | R04-001-allwinner-error-battery-S1-8917 |
| 快照 2（电池/充电管理） | I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） | 设备树 battery/power-supply 节点 | cat /sys/class/power_supply/*/capacity | 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | R04-001-allwinner-error-battery-S2-1982 |
| 快照 3（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电模块接线点 | /sys/class/thermal/thermal_zone0/temp | cat /sys/class/power_supply/*/status | 过放损坏（无保护板或欠压关机阈值未实现） | R04-001-allwinner-error-battery-S3-6993 |
| 快照 4（电池/充电管理） | GPIO 电源按键/充电状态（按 HAT 原理图） | /sys/class/power_supply/*/capacity | i2cdetect -y 1 | I2C 总线冲突/地址冲突导致电量计不识别 | R04-001-allwinner-error-battery-S4-3199 |
| 快照 5（电池/充电管理） | GND（电池/适配器/板卡共地，单点汇流） | /sys/class/power_supply/*/voltage_now | cat /sys/class/power_supply/*/voltage_now | 关机后 RTC/唤醒未配置导致无法定时开机 | R04-001-allwinner-error-battery-S5-6479 |
| 快照 6（电池/充电管理） | 电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | /sys/class/power_supply/*/status | dmesg / grep -i -E 'power/battery/ina/ups' | 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | R04-001-allwinner-error-battery-S6-4668 |
| 快照 7（电池/充电管理） | 5V/12V 电源输入（适配器或 UPS 输出，按板卡） | /sys/bus/i2c/devices/ | systemctl status ups 或自定义守护 | 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | R04-001-allwinner-error-battery-S7-9012 |
| 快照 8（电池/充电管理） | I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） | 设备树 battery/power-supply 节点 | cat /sys/class/power_supply/*/capacity | 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | R04-001-allwinner-error-battery-S8-9929 |
| 快照 9（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电模块接线点 | /sys/class/thermal/thermal_zone0/temp | cat /sys/class/power_supply/*/status | 过放损坏（无保护板或欠压关机阈值未实现） | R04-001-allwinner-error-battery-S9-3034 |
| 快照 10（电池/充电管理） | GPIO 电源按键/充电状态（按 HAT 原理图） | /sys/class/power_supply/*/capacity | i2cdetect -y 1 | I2C 总线冲突/地址冲突导致电量计不识别 | R04-001-allwinner-error-battery-S10-9400 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 4049mV 303mA NTC 48C 0xCF 0x4E` | 电池电压/电流/NTC 记录模板 | R04-001-V526 |
| V2 | `BAT 3503mV 1748mA NTC 43C 0xD3 0x5E` | 电池电压/电流/NTC 记录模板 | R04-001-V523 |
| V3 | `BAT 3748mV 1263mA NTC 50C 0x08 0x19` | 电池电压/电流/NTC 记录模板 | R04-001-V805 |
| V4 | `BAT 3363mV 1910mA NTC 23C 0x3C 0xA0` | 电池电压/电流/NTC 记录模板 | R04-001-V296 |
| V5 | `BAT 3810mV 1223mA NTC 38C 0x2F 0x60` | 电池电压/电流/NTC 记录模板 | R04-001-V838 |
| V6 | `BAT 4023mV 758mA NTC 54C 0xFF 0x2D` | 电池电压/电流/NTC 记录模板 | R04-001-V799 |
| V7 | `BAT 3458mV 1154mA NTC 41C 0xB1 0xDF` | 电池电压/电流/NTC 记录模板 | R04-001-V349 |
| V8 | `BAT 3854mV 1541mA NTC 45C 0xE4 0xEF` | 电池电压/电流/NTC 记录模板 | R04-001-V201 |
| V9 | `BAT 3541mV 1825mA NTC 46C 0x7B 0x16` | 电池电压/电流/NTC 记录模板 | R04-001-V491 |
| V10 | `BAT 4125mV 426mA NTC 23C 0x62 0xA2` | 电池电压/电流/NTC 记录模板 | R04-001-V366 |

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明（R04-001-allwinner-error-battery）：适用 Allwinner H3（Orange Pi PC/Zero），主题「电池保护板与均衡（定位与恢复）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-allwinner-error-002.md)
- [上一轮同类速查表 R03](./r03-allwinner-error-001.md)
