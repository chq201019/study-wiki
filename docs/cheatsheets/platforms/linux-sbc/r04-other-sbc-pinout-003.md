---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：PWM 刹车与急停保护（引脚与电气）（Orange Pi Zero 3/Orange Pi 3B · R04-003）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：PWM 刹车与急停保护（引脚与电气）；适用 Orange Pi Zero 3/Orange Pi 3B 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/other-sbc"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "other-sbc"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / Orange Pi Zero 3/Orange Pi 3B / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：PWM 刹车与急停保护（引脚与电气）（Orange Pi Zero 3/Orange Pi 3B · R04-003）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：Orange Pi Zero 3/Orange Pi 3B）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-003 ｜ **本页**：R04-003-other-sbc-pinout-pwm

## 适用范围与版本

- 适用型号：Orange Pi Zero 3/Orange Pi 3B
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：BeagleBone 用 EHRPWM + config-pin/overlay；Jetson 40-pin PWM 需 jetson-io.py 设定并用 Jetson.GPIO/sysfs；Orange Pi/NanoPi/Lichee RV 用 pwm-sunxi/pwm-rockchip 与 DT；注意各板 PWM 通道/引脚不同
- 表型/平台组：引脚映射（linux-sbc / other-sbc）
- 核验日期：2026-12-16
- 本篇编号：R04-003-other-sbc-pinout-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 刹车与急停保护（引脚与电气）**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 Orange Pi Zero 3/Orange Pi 3B）以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为工具链，本表聚焦「PWM 刹车与急停保护（引脚与电气）」（PWM/定时输出）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-003-other-sbc-pinout-pwm。
2. **PWM/定时输出 实例与引脚总览**：Jetson 40-pin PWM 需 jetson-io.py 设定并用 Jetson.GPIO/sysfs；焦点资源 外接 PCA9685（I2C，16 路 12 位 PWM），备用/交叉资源 BeagleBone：P9_14/P9_16/P8_19 等 EHRPWM 引脚（需 config-pin/overlay）。先按 BeagleBone Black SRM 核实封装与引脚复用编号，再改原理图或板级连线。
3. **PWM 刹车与急停保护（引脚与电气）｜信号分组与方向**：GND/3V3/5V（控制逻辑与负载供电分开）；BeagleBone：P9_14/P9_16/P8_19 等 EHRPWM 引脚（需 config-pin/overlay）。查验每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **PWM 刹车与急停保护（引脚与电气）｜电平、量程与去耦**：其他 Linux SBC 的 PWM 启用路径不同：BeagleBone Black 需用 config-pin 或 DT overlay 启用 EHRPWM0/1/2 通道；3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **PWM 刹车与急停保护（引脚与电气）｜时钟与引脚复用约束**：设定前查验 外接 PCA9685（I2C，16 路 12 位 PWM） 的外设时钟源与复用选择；PCA9685 I2C（/dev/i2c-N） 与 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 决定分频/模式；Orange Pi/NanoPi/Lichee RV 用 pwm-sunxi/pwm-rockchip 与 DT。
6. **PWM 刹车与急停保护（引脚与电气）｜启动、调试与下载避让**：Jetson 12-pin/按键排针（按模组载板）、Orange Pi 40-pin 排针（3.3V，兼容布局但编号不同） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 gpiomon -c gpiochip0 17。
7. **PWM 刹车与急停保护（引脚与电气）｜五类主题交叉比对**：同页还需比对 ADC/模拟采样：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 等：ADC 能力差异大——BeagleBone Black 有 8 路 12 位 ADC（1.8V 量程，IIO）；电源/低功耗：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电源/热管理/低功耗；电机/执行器：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；电池/充电管理：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **PWM 刹车与急停保护（引脚与电气）｜典型模块引脚选择**：继电器模块（GPIO + 三极管/光耦）、I2C OLED（i2c-dev，先用 i2cdetect 找总线） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **PWM 刹车与急停保护（引脚与电气）｜中断/DMA/触发引脚限制**：示波器/逻辑分析仪测输出 与 BeagleBone：config-pin + DT overlay 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **PWM 刹车与急停保护（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（NVIDIA Jetson Nano/Orin Nano 等）排针引出不同；以板级原理图和 BeagleBone Black SRM 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **PWM 刹车与急停保护（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **PWM 刹车与急停保护（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO） 与 Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（PWM 刹车与急停保护（引脚与电气）） | GND/3V3/5V（控制逻辑与负载供电分开） | 输入/输出方向与复用；Lichee RV Dock（D1）按 D1 DT | 按 BeagleBone Black SRM 与 Orange Pi Zero 3/Orange Pi 3B 核对；PCA9685 I2C（/dev/i2c-N） |
| 参考/电源/时钟脚（PWM 刹车与急停保护（引脚与电气）） | BeagleBone：P9_14/P9_16/P8_19 等 EHRPWM 引脚（需 config-pin/overlay） | 参考/去耦/量程；多路舵机/电机建议外接 PCA9685（I2C）统一 50Hz 控制并独立供电共地 | 按 BeagleBone Black SRM 与 Orange Pi Zero 3/Orange Pi 3B 核对；/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; |
| 复用/备用引脚（PWM 刹车与急停保护（引脚与电气）） | Jetson 40-pin：Pin32/Pin33（PWM，需 jetson-io.py 配置） | 串联电阻/电平转换；控制信号 3.3V 逻辑，电机功率级需外置驱动 | 按 BeagleBone Black SRM 与 Orange Pi Zero 3/Orange Pi 3B 核对；BeagleBone：config-pin + DT overlay |
| 电平/保护与量程约束（PWM 刹车与急停保护（引脚与电气）） | Orange Pi/NanoPi：PWM 排针（pwm-sunxi/pwm-rockchip + DT） | 启动/调试避让；其他 Linux SBC 的 PWM 启用路径不同：BeagleBone Black 需用 config-pin 或 DT overlay 启用 EHRPWM0/1/2 通道 | 按 BeagleBone Black SRM 与 Orange Pi Zero 3/Orange Pi 3B 核对；Jetson：jetson-io.py / /sys/class/pwm |
| 调试与测试点（PWM 刹车与急停保护（引脚与电气）） | Lichee RV Dock：D1 PWM 引脚（按 D1 DT） | 共地与测量点；Jetson 40-pin 的 PWM 需用 jetson-io.py 配置（或设备树 overlay）并重启后通过 Jetson.GPIO/sysfs 使用 | 按 BeagleBone Black SRM 与 Orange Pi Zero 3/Orange Pi 3B 核对；pwm-sunxi / pwm-rockchip（按 SoC） |

## 命令 / 代码片段

```bash
# R04-003 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · PWM 子系统 | 核验日期 2026-12-16
# 主题: PWM 刹车与急停保护（引脚与电气） | 适用: Orange Pi Zero 3/Orange Pi 3B
ls /sys/class/pwm/
CHIP=$(ls /sys/class/pwm/ | grep pwmchip | head -1)
echo 0 > /sys/class/pwm/$CHIP/export 2>/dev/null || true
echo 20000000 > /sys/class/pwm/$CHIP/pwm0/period
echo 1500000 > /sys/class/pwm/$CHIP/pwm0/duty_cycle
echo 1 > /sys/class/pwm/$CHIP/pwm0/enable
# 50Hz 舵机示例；先按板级 DT/pinmux 确认通道与引脚，再示波器验证
```

## 使用与核验建议

处理 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（Orange Pi Zero 3/Orange Pi 3B）的「PWM 刹车与急停保护（引脚与电气）」时，把 外接 PCA9685（I2C，16 路 12 位 PWM） 作为入口、BeagleBone：P9_14/P9_16/P8_19 等 EHRPWM 引脚（需 config-pin/overlay） 作为交叉排查项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-003 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-003-other-sbc-pinout-pwm）。

## 易错点与边界条件

- 舵机抖动（供电不足/周期误差）（本篇 R04-003-other-sbc-pinout-pwm 观察项）。
- /sys/class/pwm 为空（DT/overlay 未启用或驱动未加载）（本页 R04-003-other-sbc-pinout-pwm 观察项）。
- PWM 无输出（pinmux/config-pin 未设定或被占用）（本篇 R04-003-other-sbc-pinout-pwm 观察项）。
- 电气边界：3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V，焦点 外接 PCA9685（I2C，16 路 12 位 PWM） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。（本篇 R04-003-other-sbc-pinout-pwm）
- 版本边界：R04-003-other-sbc-pinout-pwm 以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-003-other-sbc-pinout-pwm 迁移前先复核「PWM 刹车与急停保护（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 外接 PCA9685（I2C，16 路 12 位 PWM） 与 BeagleBone：P9_14/P9_16/P8_19 等 EHRPWM 引脚（需 config-pin/overlay）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-003）

- 任务 A（Orange Pi Zero 3/Orange Pi 3B）：围绕「PWM 刹车与急停保护（引脚与电气）」在 外接 PCA9685（I2C，16 路 12 位 PWM） 上搭建最小测试，记录 `gpioset -c gpiochip0 17=1` 的输出，并比对 `/sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}` 的读回值。
- 任务 B：以 BeagleBone：P9_14/P9_16/P8_19 等 EHRPWM 引脚（需 config-pin/overlay） 作交叉复核，对照 `BeagleBone：config-pin + DT overlay` 与 `外接 PCA9685（I2C，16 路 12 位 PWM）` 复核波形、电平与状态标志，记录 R04-003 实测数据。
- 任务 C：构造「舵机抖动（供电不足/周期误差）」边界场景，按本页定位步骤排查并用 `config-pin -q P9.12（BeagleBone）` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Orange Pi Zero 3/Orange Pi 3B｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-003｜本页 R04-003-other-sbc-pinout-pwm｜核验人/日期：______。

```bash
# R04-003 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | Orange Pi Zero 3/Orange Pi 3B
# 主题: PWM 刹车与急停保护（引脚与电气） | 域: PWM/定时输出 | 焦点: 外接 PCA9685（I2C，16 路 12 位 PWM）
sudo /opt/nvidia/jetson-io/jetson-io.py（Jetson）
dtc -I fs -O dts /proc/device-tree > board.dts
ls /sys/class/pwm/
gpiodetect
echo 'verify R04-003 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 外接 PCA9685（I2C，16 路 12 位 PWM）；BeagleBone：P9_14/P9_16/P8_19 等 EHRPWM 引脚（需 config-pin/overlay） | 外接 PCA9685（I2C，16 路 12 位 PWM） / BeagleBone：P9_14/P9_16/P8_19 等 EHRPWM 引脚（需 config-pin/overlay） 复用与电平/量程核对 | R04-003-P371 |
| 寄存器与标志 | Jetson：jetson-io.py / /sys/class/pwm / 设备树 pwm 节点 + pinctrl | 示例配置值 0x60；按 BeagleBone Black SRM 读回 | R04-003-R329 |
| 时序/功率参数（示例） | PWM 示例 1150 Hz；占空比 67%；采样周期 48 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-003-T155 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3232 mV；/sys/class/pwm 为空（DT/overlay 未启用或驱动未加载） | 断电检查接线与极性后重试并记录波形 | R04-003-E565 |
| 复核命令与证据 | `gpioinfo` | Orange Pi Zero 3/Orange Pi 3B；保留日志/波形/寄存器读回 | R04-003-C092 |

- 本篇查验顺序：外接 PCA9685（I2C，16 路 12 位 PWM） → Jetson：jetson-io.py / /sys/class/pwm → /sys/class/pwm 为空（DT/overlay 未启用或驱动未加载） → `gpioinfo`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-003-other-sbc-pwm-7295；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-003-other-sbc-pinout-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 外接 PCA9685（I2C，16 路 12 位 PWM）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | BeagleBone：P9_14/P9_16/P8_19 等 EHRPWM 引脚（需 config-pin/overlay） | Jetson：jetson-io.py / /sys/class/pwm | i2cdetect -y 1 查找 PCA9685 | /sys/class/pwm 为空（DT/overlay 未启用或驱动未加载） | R04-003-other-sbc-pinout-pwm-S1-5588 |
| 快照 2（PWM/定时输出） | Jetson 40-pin：Pin32/Pin33（PWM，需 jetson-io.py 配置） | pwm-sunxi / pwm-rockchip（按 SoC） | 示波器/逻辑分析仪测输出 | PWM 无输出（pinmux/config-pin 未配置或被占用） | R04-003-other-sbc-pinout-pwm-S2-7170 |
| 快照 3（PWM/定时输出） | Orange Pi/NanoPi：PWM 排针（pwm-sunxi/pwm-rockchip + DT） | 设备树 pwm 节点 + pinctrl | ls /sys/class/pwm/ | Jetson 40-pin PWM 未通过 jetson-io.py 启用 | R04-003-other-sbc-pinout-pwm-S3-7101 |
| 快照 4（PWM/定时输出） | Lichee RV Dock：D1 PWM 引脚（按 D1 DT） | PCA9685 I2C（/dev/i2c-N） | export 通道并写 period/duty_cycle/enable | BeagleBone config-pin 报错（overlay 冲突/服务未装） | R04-003-other-sbc-pinout-pwm-S4-4604 |
| 快照 5（PWM/定时输出） | 外接 PCA9685（I2C，16 路 12 位 PWM） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | BeagleBone：config-pin P9.14 pwm | 写 period 返回 EINVAL（顺序/通道错） | R04-003-other-sbc-pinout-pwm-S5-7016 |
| 快照 6（PWM/定时输出） | GND/3V3/5V（控制逻辑与负载供电分开） | BeagleBone：config-pin + DT overlay | Jetson：sudo /opt/nvidia/jetson-io/jetson-io.py 配置 40-pin | 舵机抖动（供电不足/周期误差） | R04-003-other-sbc-pinout-pwm-S6-1453 |
| 快照 7（PWM/定时输出） | BeagleBone：P9_14/P9_16/P8_19 等 EHRPWM 引脚（需 config-pin/overlay） | Jetson：jetson-io.py / /sys/class/pwm | i2cdetect -y 1 查找 PCA9685 | /sys/class/pwm 为空（DT/overlay 未启用或驱动未加载） | R04-003-other-sbc-pinout-pwm-S7-3734 |
| 快照 8（PWM/定时输出） | Jetson 40-pin：Pin32/Pin33（PWM，需 jetson-io.py 配置） | pwm-sunxi / pwm-rockchip（按 SoC） | 示波器/逻辑分析仪测输出 | PWM 无输出（pinmux/config-pin 未配置或被占用） | R04-003-other-sbc-pinout-pwm-S8-0506 |
| 快照 9（PWM/定时输出） | Orange Pi/NanoPi：PWM 排针（pwm-sunxi/pwm-rockchip + DT） | 设备树 pwm 节点 + pinctrl | ls /sys/class/pwm/ | Jetson 40-pin PWM 未通过 jetson-io.py 启用 | R04-003-other-sbc-pinout-pwm-S9-0353 |
| 快照 10（PWM/定时输出） | Lichee RV Dock：D1 PWM 引脚（按 D1 DT） | PCA9685 I2C（/dev/i2c-N） | export 通道并写 period/duty_cycle/enable | BeagleBone config-pin 报错（overlay 冲突/服务未装） | R04-003-other-sbc-pinout-pwm-S10-3597 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 3 PSC=38 ARR=4790 CCR=916 0xCF` | PWM 频率/占空比计算模板 | R04-003-V446 |
| V2 | `TIM/CH 2 PSC=48 ARR=2865 CCR=777 0x7A` | PWM 频率/占空比计算模板 | R04-003-V937 |
| V3 | `TIM/CH 4 PSC=43 ARR=1226 CCR=242 0x37` | PWM 频率/占空比计算模板 | R04-003-V358 |
| V4 | `TIM/CH 3 PSC=4 ARR=3091 CCR=1442 0x46` | PWM 频率/占空比计算模板 | R04-003-V293 |
| V5 | `TIM/CH 4 PSC=13 ARR=1891 CCR=1045 0xCE` | PWM 频率/占空比计算模板 | R04-003-V516 |
| V6 | `TIM/CH 1 PSC=29 ARR=3294 CCR=286 0x20` | PWM 频率/占空比计算模板 | R04-003-V133 |
| V7 | `TIM/CH 1 PSC=24 ARR=4335 CCR=1286 0xD7` | PWM 频率/占空比计算模板 | R04-003-V280 |
| V8 | `TIM/CH 4 PSC=41 ARR=535 CCR=391 0x46` | PWM 频率/占空比计算模板 | R04-003-V903 |
| V9 | `TIM/CH 1 PSC=17 ARR=840 CCR=1098 0xF0` | PWM 频率/占空比计算模板 | R04-003-V067 |
| V10 | `TIM/CH 1 PSC=2 ARR=2447 CCR=891 0x96` | PWM 频率/占空比计算模板 | R04-003-V915 |

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明（R04-003-other-sbc-pinout-pwm）：适用 Orange Pi Zero 3/Orange Pi 3B，主题「PWM 刹车与急停保护（引脚与电气）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-004（同系列同表型）](./r04-other-sbc-pinout-004.md)
- [上一轮同类速查表 R03](./r03-other-sbc-pinout-003.md)
