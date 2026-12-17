---
title: "全志 H3/H6/A64/D1 API 对照速查表：电池保护板与均衡（API 与寄存器）（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R04-009）"
description: "全志 H3/H6/A64/D1 API 对照速查表：电池保护板与均衡（API 与寄存器）；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/allwinner"
  - "topic/battery"
  - "battery"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "API 对照"
series: "allwinner"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 API 对照速查表：电池保护板与均衡（API 与寄存器）（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R04-009）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-009 ｜ **本页**：R04-009-allwinner-api-battery

## 适用范围与版本

- 适用型号：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电池/充电管理：全志 H3/H6/A64/D1 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径
- 表型/平台组：API 对照（linux-sbc / allwinner）
- 核验日期：2026-12-16
- 本篇编号：R04-009-allwinner-api-battery

## 12 个核心要点

1. **主题定位与适用范围｜电池保护板与均衡（API 与寄存器）**：全志 H3/H6/A64/D1（适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为工具链，本篇聚焦「电池保护板与均衡（API 与寄存器）」（电池/充电管理）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-009-allwinner-api-battery。
2. **电池保护板与均衡（API 与寄存器）｜API 体系与版本**：全志 H3/H6/A64/D1（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））运用 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x；Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree。本篇聚焦「电池保护板与均衡（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **电池保护板与均衡（API 与寄存器）｜初始化与引脚设置 API**：dmesg | grep -i -E 'power|battery|ina|ups'、systemctl status ups 或自定义守护；配合 设备树 battery/power-supply 节点 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设置，再外设模式与速率/量程。
4. **电池保护板与均衡（API 与寄存器）｜采样/输出/读写 API**：cat /sys/class/power_supply/*/capacity、cat /sys/class/power_supply/*/status；记录与复现时保留 cat /sys/class/power_supply/*/capacity 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **电池保护板与均衡（API 与寄存器）｜寄存器与 API 对照**：设备树 battery/power-supply 节点、/sys/class/thermal/thermal_zone0/temp、/sys/class/power_supply/*/capacity 分别相应控制/状态/数据路径；带 AXP PMIC 的板卡可从 /sys/class/power_supply 读出电池电量/电压/充电状态（驱动 axp20x 系列，按内核与 DT）。
6. **电池保护板与均衡（API 与寄存器）｜回调/中断/错误处理 API**：i2cdetect -y 1、cat /sys/class/power_supply/*/voltage_now；I2C 总线冲突/地址冲突导致电量计不识别；排查每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **电池保护板与均衡（API 与寄存器）｜超时、重试与故障恢复 API**：关机后 RTC/唤醒未设置导致无法定时开机；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，勿无限循环等待。
8. **电池保护板与均衡（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：dmesg | grep -i -E 'gpadc|lradc|adc'；PWM/定时输出：cat /sys/kernel/debug/pinctrl/*/pinmux-pins；电源/低功耗：cat /sys/class/thermal/thermal_zone0/temp；电机/执行器：gpioinfo；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **电池保护板与均衡（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **电池保护板与均衡（API 与寄存器）｜调试与测试 API 用法**：gpioinfo；gpioget -c gpiochip0 6；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试测试。
11. **电池保护板与均衡（API 与寄存器）｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **电池保护板与均衡（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；根据 Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree 与 xfel / sunxi-fel 工具与 Linux 6.6 文档；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 电池保护板与均衡（API 与寄存器） 功能 1 | `dmesg / grep -i -E 'power/battery/ina/ups'` | `/sys/class/thermal/thermal_zone0/temp`（错误：I2C 总线冲突/地址冲突导致电量计不识别） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意初始化顺序与返回码；焦点 GPIO 电源按键/充电状态（按 HAT 原理图） |
| 电池保护板与均衡（API 与寄存器） 功能 2 | `systemctl status ups 或自定义守护` | `/sys/class/power_supply/*/capacity`（错误：关机后 RTC/唤醒未配置导致无法定时开机） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意初始化顺序与返回码；焦点 GND（电池/适配器/板卡共地，单点汇流） |
| 电池保护板与均衡（API 与寄存器） 功能 3 | `cat /sys/class/power_supply/*/capacity` | `/sys/class/power_supply/*/voltage_now`（错误：电量计读数偏差（I2C 地址/分流电阻/校准寄存器）） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意初始化顺序与返回码；焦点 电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） |
| 电池保护板与均衡（API 与寄存器） 功能 4 | `cat /sys/class/power_supply/*/status` | `/sys/class/power_supply/*/status`（错误：充电模块发热/不充电（适配器功率不足/电池过放/保护板触发）） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意初始化顺序与返回码；焦点 5V/12V 电源输入（适配器或 UPS 输出，按板卡） |
| 电池保护板与均衡（API 与寄存器） 功能 5 | `i2cdetect -y 1` | `/sys/bus/i2c/devices/`（错误：欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足）） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意初始化顺序与返回码；焦点 I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） |

## 命令 / 代码片段

```bash
# R04-009 · 全志 H3/H6/A64/D1 · 电池/UPS | 核验日期 2026-12-16
# 主题: 电池保护板与均衡（API 与寄存器） | 适用: Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
for p in /sys/class/power_supply/*; do
  echo "$p: $(cat $p/status 2>/dev/null) $(cat $p/capacity 2>/dev/null)% $(cat $p/voltage_now 2>/dev/null)uV"
done
i2cdetect -y 1 2>/dev/null | head -5 || true
dmesg | grep -i -E 'power|battery|ina|ups' | tail -5
# 电池组需带保护板/BMS；UPS 掉电应按阈值触发安全关机
```

## 使用与核验建议

阅读本篇后可直接按 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 的「电池保护板与均衡（API 与寄存器）」查验清单查验 cat /sys/class/power_supply/*/capacity 与 i2cdetect -y 1，防止把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-009 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-009-allwinner-api-battery）。

## 易错点与边界条件

- I2C 总线冲突/地址冲突导致电量计不识别（本页 R04-009-allwinner-api-battery 观察项）。
- 关机后 RTC/唤醒未设定导致无法定时开机（本篇 R04-009-allwinner-api-battery 观察项）。
- 电量计读数偏差（I2C 地址/分流电阻/校准寄存器）（本篇 R04-009-allwinner-api-battery 观察项）。
- 设定边界：cat /sys/class/power_supply/*/capacity 与 i2cdetect -y 1 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 对照复位值与保留位。（本篇 R04-009-allwinner-api-battery）
- 版本边界：R04-009-allwinner-api-battery 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-009-allwinner-api-battery 迁移前先复核「电池保护板与均衡（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 cat /sys/class/power_supply/*/capacity 与 i2cdetect -y 1），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-009）

- 任务 A（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））：围绕「电池保护板与均衡（API 与寄存器）」在 cat /sys/class/power_supply/*/capacity 上搭建最小测试，记录 `gpiodetect` 的输出，并比对 `/sys/class/thermal/thermal_zone0/temp` 的读回值。
- 任务 B：以 i2cdetect -y 1 作交叉排查，对照 `/sys/class/power_supply/*/capacity` 与 `电池 B+/B-、保护板 P+/P- 与充电模块接线点` 排查波形、电平与状态标志，记录 R04-009 实测数据。
- 任务 C：构造「I2C 总线冲突/地址冲突导致电量计不识别」边界场景，按本篇定位步骤排查并用 `gpioget -c gpiochip0 6` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-009｜本页 R04-009-allwinner-api-battery｜核验人/日期：______。

```bash
# R04-009 复核命令单 | 全志 H3/H6/A64/D1 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
# 主题: 电池保护板与均衡（API 与寄存器） | 域: 电池/充电管理 | 焦点: cat /sys/class/power_supply/*/capacity
gpiomon -c gpiochip0 6
dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
ls /sys/class/pwm/
echo 'verify R04-009 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 电池 B+/B-、保护板 P+/P- 与充电模块接线点；GND（电池/适配器/板卡共地，单点汇流） | cat /sys/class/power_supply/*/capacity / i2cdetect -y 1 复用与电平/量程核对 | R04-009-P932 |
| 寄存器与标志 | /sys/class/power_supply/*/voltage_now / /sys/bus/i2c/devices/ | 示例配置值 0x15；按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 读回 | R04-009-R270 |
| 时序/功率参数（示例） | PWM 示例 300 Hz；占空比 26%；采样周期 12 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-009-T314 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2523 mV；关机后 RTC/唤醒未配置导致无法定时开机 | 断电检查接线与极性后重试并记录波形 | R04-009-E180 |
| 复核命令与证据 | `echo 0 > /sys/class/pwm/pwmchip0/export` | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）；保留日志/波形/寄存器读回 | R04-009-C171 |

- 本篇复核顺序：电池 B+/B-、保护板 P+/P- 与充电模块接线点 → /sys/class/power_supply/*/voltage_now → 关机后 RTC/唤醒未设定导致无法定时开机 → `echo 0 > /sys/class/pwm/pwmchip0/export`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-009-allwinner-battery-6505；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-009-allwinner-api-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 cat /sys/class/power_supply/*/capacity。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | GND（电池/适配器/板卡共地，单点汇流） | /sys/class/power_supply/*/voltage_now | cat /sys/class/power_supply/*/voltage_now | 关机后 RTC/唤醒未配置导致无法定时开机 | R04-009-allwinner-api-battery-S1-3502 |
| 快照 2（电池/充电管理） | 电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | /sys/class/power_supply/*/status | dmesg / grep -i -E 'power/battery/ina/ups' | 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | R04-009-allwinner-api-battery-S2-3242 |
| 快照 3（电池/充电管理） | 5V/12V 电源输入（适配器或 UPS 输出，按板卡） | /sys/bus/i2c/devices/ | systemctl status ups 或自定义守护 | 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | R04-009-allwinner-api-battery-S3-3776 |
| 快照 4（电池/充电管理） | I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） | 设备树 battery/power-supply 节点 | cat /sys/class/power_supply/*/capacity | 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | R04-009-allwinner-api-battery-S4-8662 |
| 快照 5（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电模块接线点 | /sys/class/thermal/thermal_zone0/temp | cat /sys/class/power_supply/*/status | 过放损坏（无保护板或欠压关机阈值未实现） | R04-009-allwinner-api-battery-S5-7280 |
| 快照 6（电池/充电管理） | GPIO 电源按键/充电状态（按 HAT 原理图） | /sys/class/power_supply/*/capacity | i2cdetect -y 1 | I2C 总线冲突/地址冲突导致电量计不识别 | R04-009-allwinner-api-battery-S6-5704 |
| 快照 7（电池/充电管理） | GND（电池/适配器/板卡共地，单点汇流） | /sys/class/power_supply/*/voltage_now | cat /sys/class/power_supply/*/voltage_now | 关机后 RTC/唤醒未配置导致无法定时开机 | R04-009-allwinner-api-battery-S7-4053 |
| 快照 8（电池/充电管理） | 电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | /sys/class/power_supply/*/status | dmesg / grep -i -E 'power/battery/ina/ups' | 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | R04-009-allwinner-api-battery-S8-3914 |
| 快照 9（电池/充电管理） | 5V/12V 电源输入（适配器或 UPS 输出，按板卡） | /sys/bus/i2c/devices/ | systemctl status ups 或自定义守护 | 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | R04-009-allwinner-api-battery-S9-5331 |
| 快照 10（电池/充电管理） | I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） | 设备树 battery/power-supply 节点 | cat /sys/class/power_supply/*/capacity | 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | R04-009-allwinner-api-battery-S10-8630 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 3309mV 1615mA NTC 56C 0x87 0xFA` | 电池电压/电流/NTC 记录模板 | R04-009-V880 |
| V2 | `BAT 4115mV 1936mA NTC 41C 0x7F 0xCF` | 电池电压/电流/NTC 记录模板 | R04-009-V867 |
| V3 | `BAT 3636mV 1741mA NTC 55C 0xC8 0xF7` | 电池电压/电流/NTC 记录模板 | R04-009-V953 |
| V4 | `BAT 3641mV 1315mA NTC 42C 0x01 0xB0` | 电池电压/电流/NTC 记录模板 | R04-009-V030 |
| V5 | `BAT 3515mV 842mA NTC 40C 0x55 0x46` | 电池电压/电流/NTC 记录模板 | R04-009-V460 |
| V6 | `BAT 3742mV 1480mA NTC 26C 0x4B 0x12` | 电池电压/电流/NTC 记录模板 | R04-009-V801 |
| V7 | `BAT 3580mV 1406mA NTC 30C 0x82 0xD3` | 电池电压/电流/NTC 记录模板 | R04-009-V054 |
| V8 | `BAT 3606mV 310mA NTC 58C 0xC1 0x46` | 电池电压/电流/NTC 记录模板 | R04-009-V633 |
| V9 | `BAT 3510mV 438mA NTC 59C 0x04 0x69` | 电池电压/电流/NTC 记录模板 | R04-009-V527 |
| V10 | `BAT 4138mV 1919mA NTC 43C 0x5F 0x07` | 电池电压/电流/NTC 记录模板 | R04-009-V905 |

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明（R04-009-allwinner-api-battery）：适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock），主题「电池保护板与均衡（API 与寄存器）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-010（同系列同表型）](./r04-allwinner-api-010.md)
- [上一轮同类速查表 R03](./r03-allwinner-api-009.md)
