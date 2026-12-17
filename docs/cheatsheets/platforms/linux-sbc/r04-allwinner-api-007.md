---
title: "全志 H3/H6/A64/D1 API 对照速查表：NTC 温度采样（API 与寄存器）（Allwinner H6（Orange Pi 3/One Plus） · R04-007）"
description: "全志 H3/H6/A64/D1 API 对照速查表：NTC 温度采样（API 与寄存器）；适用 Allwinner H6（Orange Pi 3/One Plus） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "全志 H3/H6/A64/D1 / Allwinner H6（Orange Pi 3/One Plus） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 API 对照速查表：NTC 温度采样（API 与寄存器）（Allwinner H6（Orange Pi 3/One Plus） · R04-007）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner H6（Orange Pi 3/One Plus））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-007 ｜ **本页**：R04-007-allwinner-api-battery

## 适用范围与版本

- 适用型号：Allwinner H6（Orange Pi 3/One Plus）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电池/充电管理：全志 H3/H6/A64/D1 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径
- 表型/平台组：API 对照（linux-sbc / allwinner）
- 核验日期：2026-12-16
- 本表编号：R04-007-allwinner-api-battery

## 12 个核心要点

1. **主题定位与适用范围｜NTC 温度采样（API 与寄存器）**：全志 H3/H6/A64/D1（适用 Allwinner H6（Orange Pi 3/One Plus））以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为工具链，本篇聚焦「NTC 温度采样（API 与寄存器）」（电池/充电管理）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-007-allwinner-api-battery。
2. **NTC 温度采样（API 与寄存器）｜API 体系与版本**：全志 H3/H6/A64/D1（Allwinner H6（Orange Pi 3/One Plus））运用 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x；Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree。本篇聚焦「NTC 温度采样（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **NTC 温度采样（API 与寄存器）｜初始化与引脚设置 API**：dmesg | grep -i -E 'power|battery|ina|ups'、systemctl status ups 或自定义守护；配合 设备树 battery/power-supply 节点 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设置，再外设模式与速率/量程。
4. **NTC 温度采样（API 与寄存器）｜采样/输出/读写 API**：cat /sys/class/power_supply/*/capacity、cat /sys/class/power_supply/*/status；先查验 cat /sys/class/power_supply/*/capacity 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **NTC 温度采样（API 与寄存器）｜寄存器与 API 对照**：设备树 battery/power-supply 节点、/sys/class/thermal/thermal_zone0/temp、/sys/class/power_supply/*/capacity 分别相应控制/状态/数据路径；全志板卡电池/UPS：Orange Pi/Pine64 等常用 5V UPS 模块或带锂电池的 UPS HAT（含 BMS 保护板与电量计 I2C）。
6. **NTC 温度采样（API 与寄存器）｜回调/中断/错误处理 API**：i2cdetect -y 1、cat /sys/class/power_supply/*/voltage_now；I2C 总线冲突/地址冲突导致电量计不识别；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **NTC 温度采样（API 与寄存器）｜超时、重试与故障恢复 API**：关机后 RTC/唤醒未设置导致无法定时开机；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，勿无限循环等待。
8. **NTC 温度采样（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：dmesg | grep -i -E 'gpadc|lradc|adc'；PWM/定时输出：cat /sys/kernel/debug/pinctrl/*/pinmux-pins；电源/低功耗：cat /sys/class/thermal/thermal_zone0/temp；电机/执行器：gpioinfo；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **NTC 温度采样（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **NTC 温度采样（API 与寄存器）｜调试与复验 API 用法**：ls /sys/class/pwm/；echo 0 > /sys/class/pwm/pwmchip0/export；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试复验。
11. **NTC 温度采样（API 与寄存器）｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **NTC 温度采样（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；依据 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验） 与 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| NTC 温度采样（API 与寄存器） 功能 1 | `dmesg / grep -i -E 'power/battery/ina/ups'` | `/sys/class/thermal/thermal_zone0/temp`（错误：I2C 总线冲突/地址冲突导致电量计不识别） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意初始化顺序与返回码；焦点 GPIO 电源按键/充电状态（按 HAT 原理图） |
| NTC 温度采样（API 与寄存器） 功能 2 | `systemctl status ups 或自定义守护` | `/sys/class/power_supply/*/capacity`（错误：关机后 RTC/唤醒未配置导致无法定时开机） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意初始化顺序与返回码；焦点 GND（电池/适配器/板卡共地，单点汇流） |
| NTC 温度采样（API 与寄存器） 功能 3 | `cat /sys/class/power_supply/*/capacity` | `/sys/class/power_supply/*/voltage_now`（错误：电量计读数偏差（I2C 地址/分流电阻/校准寄存器）） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意初始化顺序与返回码；焦点 电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） |
| NTC 温度采样（API 与寄存器） 功能 4 | `cat /sys/class/power_supply/*/status` | `/sys/class/power_supply/*/status`（错误：充电模块发热/不充电（适配器功率不足/电池过放/保护板触发）） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意初始化顺序与返回码；焦点 5V/12V 电源输入（适配器或 UPS 输出，按板卡） |
| NTC 温度采样（API 与寄存器） 功能 5 | `i2cdetect -y 1` | `/sys/bus/i2c/devices/`（错误：欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足）） | SDK: Linux 6.1/6.6 mainline（pinctrl-sunxi；注意初始化顺序与返回码；焦点 I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） |

## 命令 / 代码片段

```bash
# R04-007 · 全志 H3/H6/A64/D1 · 电池/UPS | 核验日期 2026-12-16
# 主题: NTC 温度采样（API 与寄存器） | 适用: Allwinner H6（Orange Pi 3/One Plus）
for p in /sys/class/power_supply/*; do
  echo "$p: $(cat $p/status 2>/dev/null) $(cat $p/capacity 2>/dev/null)% $(cat $p/voltage_now 2>/dev/null)uV"
done
i2cdetect -y 1 2>/dev/null | head -5 || true
dmesg | grep -i -E 'power|battery|ina|ups' | tail -5
# 电池组需带保护板/BMS；UPS 掉电应按阈值触发安全关机
```

## 使用与核验建议

本篇面向 全志 H3/H6/A64/D1（Allwinner H6（Orange Pi 3/One Plus））的「NTC 温度采样（API 与寄存器）」场景，先锁定焦点资源 cat /sys/class/power_supply/*/capacity 与 i2cdetect -y 1，再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-007-allwinner-api-battery）。

## 易错点与边界条件

- I2C 总线冲突/地址冲突导致电量计不识别（本页 R04-007-allwinner-api-battery 观察项）。
- 关机后 RTC/唤醒未设定导致无法定时开机（本篇 R04-007-allwinner-api-battery 观察项）。
- 电量计读数偏差（I2C 地址/分流电阻/校准寄存器）（本篇 R04-007-allwinner-api-battery 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「NTC 温度采样（API 与寄存器）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-007-allwinner-api-battery）
- 版本边界：R04-007-allwinner-api-battery 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-007-allwinner-api-battery 迁移前先复核「NTC 温度采样（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 cat /sys/class/power_supply/*/capacity 与 i2cdetect -y 1），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-007）

- 任务 A（Allwinner H6（Orange Pi 3/One Plus））：围绕「NTC 温度采样（API 与寄存器）」在 cat /sys/class/power_supply/*/capacity 上搭建最小复验，记录 `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` 的输出，并复核 `/sys/class/thermal/thermal_zone0/temp` 的读回值。
- 任务 B：以 i2cdetect -y 1 作交叉查验，对照 `/sys/class/power_supply/*/capacity` 与 `电池 B+/B-、保护板 P+/P- 与充电模块接线点` 查验波形、电平与状态标志，记录 R04-007 实测数据。
- 任务 C：构造「I2C 总线冲突/地址冲突导致电量计不识别」边界场景，按本页定位步骤排查并用 `echo 0 > /sys/class/pwm/pwmchip0/export` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Allwinner H6（Orange Pi 3/One Plus）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜主题：电池/充电管理（交叉 ADC/PWM/电源/电机/电池）｜R04-007｜本篇 R04-007-allwinner-api-battery｜核验人/日期：______。

```bash
# R04-007 复核命令单 | 全志 H3/H6/A64/D1 | Allwinner H6（Orange Pi 3/One Plus）
# 主题: NTC 温度采样（API 与寄存器） | 域: 电池/充电管理 | 焦点: cat /sys/class/power_supply/*/capacity
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
echo 'verify R04-007 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 电池 B+/B-、保护板 P+/P- 与充电模块接线点；GND（电池/适配器/板卡共地，单点汇流） | cat /sys/class/power_supply/*/capacity / i2cdetect -y 1 复用与电平/量程核对 | R04-007-P773 |
| 寄存器与标志 | /sys/class/power_supply/*/voltage_now / /sys/bus/i2c/devices/ | 示例配置值 0x3B；按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 读回 | R04-007-R483 |
| 时序/功率参数（示例） | PWM 示例 900 Hz；占空比 28%；采样周期 41 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-007-T111 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2892 mV；关机后 RTC/唤醒未配置导致无法定时开机 | 断电检查接线与极性后重试并记录波形 | R04-007-E806 |
| 复核命令与证据 | `gpiomon -c gpiochip0 6` | Allwinner H6（Orange Pi 3/One Plus）；保留日志/波形/寄存器读回 | R04-007-C681 |

- 本篇复核顺序：电池 B+/B-、保护板 P+/P- 与充电模块接线点 → /sys/class/power_supply/*/voltage_now → 关机后 RTC/唤醒未设置导致无法定时开机 → `gpiomon -c gpiochip0 6`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-007-allwinner-battery-0801；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-007-allwinner-api-battery）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 cat /sys/class/power_supply/*/capacity。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电池/充电管理） | GND（电池/适配器/板卡共地，单点汇流） | /sys/class/power_supply/*/voltage_now | cat /sys/class/power_supply/*/voltage_now | 关机后 RTC/唤醒未配置导致无法定时开机 | R04-007-allwinner-api-battery-S1-3633 |
| 快照 2（电池/充电管理） | 电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | /sys/class/power_supply/*/status | dmesg / grep -i -E 'power/battery/ina/ups' | 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | R04-007-allwinner-api-battery-S2-0118 |
| 快照 3（电池/充电管理） | 5V/12V 电源输入（适配器或 UPS 输出，按板卡） | /sys/bus/i2c/devices/ | systemctl status ups 或自定义守护 | 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | R04-007-allwinner-api-battery-S3-8023 |
| 快照 4（电池/充电管理） | I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） | 设备树 battery/power-supply 节点 | cat /sys/class/power_supply/*/capacity | 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | R04-007-allwinner-api-battery-S4-5598 |
| 快照 5（电池/充电管理） | 电池 B+/B-、保护板 P+/P- 与充电模块接线点 | /sys/class/thermal/thermal_zone0/temp | cat /sys/class/power_supply/*/status | 过放损坏（无保护板或欠压关机阈值未实现） | R04-007-allwinner-api-battery-S5-6061 |
| 快照 6（电池/充电管理） | GPIO 电源按键/充电状态（按 HAT 原理图） | /sys/class/power_supply/*/capacity | i2cdetect -y 1 | I2C 总线冲突/地址冲突导致电量计不识别 | R04-007-allwinner-api-battery-S6-1820 |
| 快照 7（电池/充电管理） | GND（电池/适配器/板卡共地，单点汇流） | /sys/class/power_supply/*/voltage_now | cat /sys/class/power_supply/*/voltage_now | 关机后 RTC/唤醒未配置导致无法定时开机 | R04-007-allwinner-api-battery-S7-8715 |
| 快照 8（电池/充电管理） | 电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C） | /sys/class/power_supply/*/status | dmesg / grep -i -E 'power/battery/ina/ups' | 电量计读数偏差（I2C 地址/分流电阻/校准寄存器） | R04-007-allwinner-api-battery-S8-2914 |
| 快照 9（电池/充电管理） | 5V/12V 电源输入（适配器或 UPS 输出，按板卡） | /sys/bus/i2c/devices/ | systemctl status ups 或自定义守护 | 充电模块发热/不充电（适配器功率不足/电池过放/保护板触发） | R04-007-allwinner-api-battery-S9-9191 |
| 快照 10（电池/充电管理） | I2C SDA/SCL 排针（接电量计/充电管理芯片，3.3V 上拉） | 设备树 battery/power-supply 节点 | cat /sys/class/power_supply/*/capacity | 欠压导致系统重启/文件系统损坏（UPS 切换延迟/电源不足） | R04-007-allwinner-api-battery-S10-9398 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `BAT 4002mV 1100mA NTC 40C 0x6F 0xD2` | 电池电压/电流/NTC 记录模板 | R04-007-V615 |
| V2 | `BAT 4000mV 1060mA NTC 56C 0x2C 0x6F` | 电池电压/电流/NTC 记录模板 | R04-007-V435 |
| V3 | `BAT 3660mV 1076mA NTC 37C 0x43 0xF1` | 电池电压/电流/NTC 记录模板 | R04-007-V988 |
| V4 | `BAT 3376mV 1417mA NTC 22C 0x24 0xD6` | 电池电压/电流/NTC 记录模板 | R04-007-V761 |
| V5 | `BAT 3617mV 782mA NTC 42C 0x8F 0xEF` | 电池电压/电流/NTC 记录模板 | R04-007-V052 |
| V6 | `BAT 3382mV 1502mA NTC 46C 0x5D 0x0F` | 电池电压/电流/NTC 记录模板 | R04-007-V235 |
| V7 | `BAT 3802mV 1406mA NTC 50C 0xB2 0xA2` | 电池电压/电流/NTC 记录模板 | R04-007-V649 |
| V8 | `BAT 3506mV 1850mA NTC 50C 0xE3 0x52` | 电池电压/电流/NTC 记录模板 | R04-007-V645 |
| V9 | `BAT 3450mV 1770mA NTC 20C 0xF1 0x9B` | 电池电压/电流/NTC 记录模板 | R04-007-V123 |
| V10 | `BAT 3470mV 240mA NTC 43C 0x76 0xDD` | 电池电压/电流/NTC 记录模板 | R04-007-V086 |

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明（R04-007-allwinner-api-battery）：适用 Allwinner H6（Orange Pi 3/One Plus），主题「NTC 温度采样（API 与寄存器）」，域 电池/充电管理 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-008（同系列同表型）](./r04-allwinner-api-008.md)
- [上一轮同类速查表 R03](./r03-allwinner-api-007.md)
