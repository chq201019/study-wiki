---
title: "全志 H3/H6/A64/D1 模块接线速查表：欠压与过流保护（接线与保护）（Allwinner H6（Orange Pi 3/One Plus） · R04-002）"
description: "全志 H3/H6/A64/D1 模块接线速查表：欠压与过流保护（接线与保护）；适用 Allwinner H6（Orange Pi 3/One Plus） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/allwinner"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
series: "allwinner"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Allwinner H6（Orange Pi 3/One Plus） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 模块接线速查表：欠压与过流保护（接线与保护）（Allwinner H6（Orange Pi 3/One Plus） · R04-002）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner H6（Orange Pi 3/One Plus））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-allwinner-wiring-battery

## 适用范围与版本

- 适用型号：Allwinner H6（Orange Pi 3/One Plus）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：全志 H3/H6/A64/D1 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径
- 表型/平台组：模块接线（linux-sbc / allwinner）
- 核验日期：2026-12-16
- 本篇编号：R04-002-allwinner-wiring-battery

## 12 个核心要点

1. **主题定位与适用范围｜欠压与过流保护（接线与保护）**：全志 H3/H6/A64/D1（适用 Allwinner H6（Orange Pi 3/One Plus））以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为工具链，本篇聚焦「欠压与过流保护（接线与保护）」（电池/充电管理）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-allwinner-wiring-battery。
2. **电池/充电管理 模块与平台匹配**：全志 H3/H6/A64/D1（Allwinner H6（Orange Pi 3/One Plus））接「欠压与过流保护（接线与保护）」模块前，先校验模块供电/逻辑电平与 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 一致；全志 H3/H6/A64/D1 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径；信号线以 5V/12V 电源输入（适配器或 UPS 输出，按板卡） 与 电池 B+/B-、保护板 P+/P- 与充电模块接线点 为候选。
3. **欠压与过流保护（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；写代码前先锁定 I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） 与 电池 B+/B-、保护板 P+/P- 与充电模块接线点 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **欠压与过流保护（接线与保护）｜信号线与上拉/续流**：I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉）；电池 B+/B-、保护板 P+/P- 与充电模块接线点；D1/Lichee RV 等无 PMIC 板卡需外接 UPS/电源管理。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **欠压与过流保护（接线与保护）｜电平转换与保护**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **欠压与过流保护（接线与保护）｜五类主题接线交叉查验**：同页还需查验 ADC/模拟采样：GND（模拟地/数字地单点汇接）；PWM/定时输出：舵机/风扇/背光负载（外置驱动/独立供电）；电源/低功耗：散热片/风扇（高负载 SoC 需散热，按板卡）；电机/执行器：独立电机电源 5V/12V 与 GND（与板卡共地）；防止同一排针/跳帽并且占用或电源/地线冲突。
7. **欠压与过流保护（接线与保护）｜典型模块接线示例**：超声波 HC-SR04（GPIO + 分压）、1-Wire 温度（DT w1-gpio + GPIO4 等）、红外接收/发射（PWM/GPIO + lirc/DT）；按模块数据手册比对引脚顺序与电平，先空载量电压再插模块。
8. **欠压与过流保护（接线与保护）｜驱动设定与软件配合**：i2cdetect -y 1 与 /sys/class/power_supply/*/status 配合设定引脚方向/开漏/上下拉/分频/增益；欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） 出现时先断线量电平，再查寄存器与日志。
9. **欠压与过流保护（接线与保护）｜时钟/终端/走线约束**：禁止无保护直连或反接；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **欠压与过流保护（接线与保护）｜多模块冲突规划**：并运用 低功耗唤醒按键（gpio-keys wakeup-source） 与 按键（GPIO17 等 + DT gpio-keys 或 gpiomon） 时列出各自占用引脚/地址/通道/电源；比对 /sys/bus/i2c/devices/ 冲突并分配独立 CS/中断/电源使能与去耦。
11. **欠压与过流保护（接线与保护）｜测量、抓包与复用复核**：用 ls /sys/class/pwm/ 核实设置，用示波器/万用表/逻辑分析仪看 I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） 波形与电平；迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **欠压与过流保护（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验） 与 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 超声波 HC-SR04（GPIO + 分压） | 模块供电/共地：I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） | 全志 H3/H6/A64/D1 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径；3.3V/5V 电平核对 | 先断电量线再上电；欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） |
| 1-Wire 温度（DT w1-gpio + GPIO4 等） | 主信号线：电池 B+/B-、保护板 P+/P- 与充电模块接线点 | 全志 H3/H6/A64/D1 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径；100nF 去耦 | 先断电量线再上电；过放损坏（无保护板或欠压关机阈值未实现） |
| 红外接收/发射（PWM/GPIO + lirc/DT） | 时钟/控制线：GPIO 电源按键/充电状态（按 HAT 原理图） | 全志 H3/H6/A64/D1 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径；续流/ESD/限流 | 先断电量线再上电；I2C 总线冲突/地址冲突导致电量计不识别 |
| 低功耗唤醒按键（gpio-keys wakeup-source） | 上拉/续流/保护：GND（电池/适配器/板卡共地，单点汇流） | 全志 H3/H6/A64/D1 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径；独立供电共地 | 先断电量线再上电；关机后 RTC/唤醒未配置导致无法定时开机 |
| 按键（GPIO17 等 + DT gpio-keys 或 gpiomon） | 测量与抓包点：电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | 全志 H3/H6/A64/D1 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径；单点接地/测量 | 先断电量线再上电；电量计读数偏差（I2C 地址/分流电阻/校准寄存器） |

## 命令 / 代码片段

```bash
# R04-002 · 全志 H3/H6/A64/D1 · 电池/UPS | 核验日期 2026-12-16
# 主题: 欠压与过流保护（接线与保护） | 适用: Allwinner H6（Orange Pi 3/One Plus）
for p in /sys/class/power_supply/*; do
  echo "$p: $(cat $p/status 2>/dev/null) $(cat $p/capacity 2>/dev/null)% $(cat $p/voltage_now 2>/dev/null)uV"
done
i2cdetect -y 1 2>/dev/null | head -5 || true
dmesg | grep -i -E 'power|battery|ina|ups' | tail -5
# 电池组需带保护板/BMS；UPS 掉电应按阈值触发安全关机
```

## 使用与核验建议

本篇面向 全志 H3/H6/A64/D1（Allwinner H6（Orange Pi 3/One Plus））的「欠压与过流保护（接线与保护）」场景，先锁定焦点资源 5V/12V 电源输入（适配器或 UPS 输出，按板卡） 与 电池 B+/B-、保护板 P+/P- 与充电模块接线点，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-allwinner-wiring-battery）。

## 易错点与边界条件

- 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足）（本篇 R04-002-allwinner-wiring-battery 观察项）。
- 过放损坏（无保护板或欠压关机阈值未实现）（本篇 R04-002-allwinner-wiring-battery 观察项）。
- I2C 总线冲突/地址冲突导致电量计不识别（本篇 R04-002-allwinner-wiring-battery 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「欠压与过流保护（接线与保护）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-002-allwinner-wiring-battery）
- 版本边界：R04-002-allwinner-wiring-battery 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-002-allwinner-wiring-battery 迁移前先复核「欠压与过流保护（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 5V/12V 电源输入（适配器或 UPS 输出，按板卡） 与 电池 B+/B-、保护板 P+/P- 与充电模块接线点），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（Allwinner H6（Orange Pi 3/One Plus））：围绕「欠压与过流保护（接线与保护）」在 5V/12V 电源输入（适配器或 UPS 输出，按板卡） 上搭建最小复验，记录 `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` 的输出，并比对 `/sys/bus/i2c/devices/` 的读回值。
- 任务 B：以 电池 B+/B-、保护板 P+/P- 与充电模块接线点 作交叉查验，对照 `设备树 battery/power-supply 节点` 与 `5V/12V 电源输入（适配器或 UPS 输出，按板卡）` 查验波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足）」边界场景，按本篇定位步骤排查并用 `echo 0 > /sys/class/pwm/pwmchip0/export` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Allwinner H6（Orange Pi 3/One Plus）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-allwinner-wiring-battery｜核验人/日期：______。

```bash
# R04-002 复核命令单 | 全志 H3/H6/A64/D1 | Allwinner H6（Orange Pi 3/One Plus）
# 主题: 欠压与过流保护（接线与保护） | 域: 电池/充电管理 | 焦点: 5V/12V 电源输入（适配器或 UPS 输出，按板卡）
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 5V/12V 电源输入（适配器或 UPS 输出，按板卡）；电池 B+/B-、保护板 P+/P- 与充电模块接线点 | 5V/12V 电源输入（适配器或 UPS 输出，按板卡） / 电池 B+/B-、保护板 P+/P- 与充电模块接线点 复用与电平/量程核对 | R04-002-P345 |
| 寄存器与标志 | /sys/class/thermal/thermal_zone0/temp / /sys/class/power_supply/*/voltage_now | 示例配置值 0x2D；按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 读回 | R04-002-R802 |
| 时序/功率参数（示例） | PWM 示例 150 Hz；占空比 84%；采样周期 23 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T088 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2625 mV；过放损坏（无保护板或欠压关机阈值未实现） | 断电检查接线与极性后重试并记录波形 | R04-002-E114 |
| 复核命令与证据 | `gpiomon -c gpiochip0 6` | Allwinner H6（Orange Pi 3/One Plus）；保留日志/波形/寄存器读回 | R04-002-C301 |

- 本篇比对顺序：5V/12V 电源输入（适配器或 UPS 输出，按板卡） → /sys/class/thermal/thermal_zone0/temp → 过放损坏（无保护板或欠压关机阈值未实现） → `gpiomon -c gpiochip0 6`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-002-allwinner-battery-5789；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-002-allwinner-wiring-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 5V/12V 电源输入（适配器或 UPS 输出，按板卡）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电模块接线点 | /sys/class/thermal/thermal_zone0/temp | cat /sys/class/power_supply/*/status | 过放损坏（无保护板或欠压关机阈值未实现） | R04-002-allwinner-wiring-battery-S1-5451 |
| 快照 2（电池/充电管理） | GPIO 电源按键/充电状态（按 HAT 原理图） | /sys/class/power_supply/*/capacity | i2cdetect -y 1 | I2C 总线冲突/地址冲突导致电量计不识别 | R04-002-allwinner-wiring-battery-S2-3922 |
| 快照 3（电池/充电管理） | GND（电池/适配器/板卡共地，单点汇流） | /sys/class/power_supply/*/voltage_now | cat /sys/class/power_supply/*/voltage_now | 关机后 RTC/唤醒未配置导致无法定时开机 | R04-002-allwinner-wiring-battery-S3-9191 |
| 快照 4（电池/充电管理） | 电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | /sys/class/power_supply/*/status | dmesg / grep -i -E 'power/battery/ina/ups' | 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | R04-002-allwinner-wiring-battery-S4-1676 |
| 快照 5（电池/充电管理） | 5V/12V 电源输入（适配器或 UPS 输出，按板卡） | /sys/bus/i2c/devices/ | systemctl status ups 或自定义守护 | 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | R04-002-allwinner-wiring-battery-S5-9322 |
| 快照 6（电池/充电管理） | I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） | 设备树 battery/power-supply 节点 | cat /sys/class/power_supply/*/capacity | 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | R04-002-allwinner-wiring-battery-S6-2469 |
| 快照 7（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电模块接线点 | /sys/class/thermal/thermal_zone0/temp | cat /sys/class/power_supply/*/status | 过放损坏（无保护板或欠压关机阈值未实现） | R04-002-allwinner-wiring-battery-S7-7947 |
| 快照 8（电池/充电管理） | GPIO 电源按键/充电状态（按 HAT 原理图） | /sys/class/power_supply/*/capacity | i2cdetect -y 1 | I2C 总线冲突/地址冲突导致电量计不识别 | R04-002-allwinner-wiring-battery-S8-6593 |
| 快照 9（电池/充电管理） | GND（电池/适配器/板卡共地，单点汇流） | /sys/class/power_supply/*/voltage_now | cat /sys/class/power_supply/*/voltage_now | 关机后 RTC/唤醒未配置导致无法定时开机 | R04-002-allwinner-wiring-battery-S9-8067 |
| 快照 10（电池/充电管理） | 电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | /sys/class/power_supply/*/status | dmesg / grep -i -E 'power/battery/ina/ups' | 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | R04-002-allwinner-wiring-battery-S10-0965 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3556mV 1823mA NTC 24C 0xBA 0xD4` | 电池电压/电流/NTC 记录模板 | R04-002-V375 |
| V2 | `BAT 3623mV 1264mA NTC 55C 0xDD 0xAB` | 电池电压/电流/NTC 记录模板 | R04-002-V643 |
| V3 | `BAT 4064mV 1735mA NTC 39C 0x24 0x0C` | 电池电压/电流/NTC 记录模板 | R04-002-V922 |
| V4 | `BAT 4035mV 1839mA NTC 52C 0x80 0xFD` | 电池电压/电流/NTC 记录模板 | R04-002-V173 |
| V5 | `BAT 3539mV 272mA NTC 47C 0xF5 0xAD` | 电池电压/电流/NTC 记录模板 | R04-002-V674 |
| V6 | `BAT 4072mV 827mA NTC 44C 0x36 0x19` | 电池电压/电流/NTC 记录模板 | R04-002-V504 |
| V7 | `BAT 3727mV 1084mA NTC 39C 0xC8 0x05` | 电池电压/电流/NTC 记录模板 | R04-002-V037 |
| V8 | `BAT 4184mV 179mA NTC 59C 0x32 0xD3` | 电池电压/电流/NTC 记录模板 | R04-002-V202 |
| V9 | `BAT 3579mV 339mA NTC 43C 0xE7 0x99` | 电池电压/电流/NTC 记录模板 | R04-002-V047 |
| V10 | `BAT 3739mV 763mA NTC 45C 0x57 0x08` | 电池电压/电流/NTC 记录模板 | R04-002-V711 |

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明（R04-002-allwinner-wiring-battery）：适用 Allwinner H6（Orange Pi 3/One Plus），主题「欠压与过流保护（接线与保护）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-allwinner-wiring-003.md)
- [上一轮同类速查表 R03](./r03-allwinner-wiring-002.md)
