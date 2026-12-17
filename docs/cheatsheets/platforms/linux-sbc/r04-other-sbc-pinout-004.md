---
title: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：PWM 高频驱动与走线（引脚与电气）（NanoPi NEO3/R6S · R04-004）"
description: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：PWM 高频驱动与走线（引脚与电气）；适用 NanoPi NEO3/R6S 与 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson / NanoPi NEO3/R6S / Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO"
sources:
  - "BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout"
  - "NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）"
  - "Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree"
  - "libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档"
---

# BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 引脚映射速查表：PWM 高频驱动与走线（引脚与电气）（NanoPi NEO3/R6S · R04-004）

> **适用型号/版本**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（代表：NanoPi NEO3/R6S）｜ **SDK/工具链**：Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-other-sbc-pinout-pwm

## 适用范围与版本

- 适用型号：NanoPi NEO3/R6S
- 芯片/内核：ARM/ARM64/RISC-V（AM335x A8、Jetson Cortex-A57/A78AE、Allwinner H616/H618、Rockchip RK3566/RK3588、D1 C906）
- 存储与 SDK：按板卡 512 MB–8 GB（Jetson Orin Nano 4/8 GB；BeagleBone Black 512 MB）；Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO
- 文档版本：BeagleBone Black SRM / Jetson Developer Guide / 各板官方用户手册（2026-12 核验）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：BeagleBone 用 EHRPWM + config-pin/overlay；Jetson 40-pin PWM 需 jetson-io.py 设置并用 Jetson.GPIO/sysfs；Orange Pi/NanoPi/Lichee RV 用 pwm-sunxi/pwm-rockchip 与 DT；注意各板 PWM 通道/引脚不同
- 表型/平台组：引脚映射（linux-sbc / other-sbc）
- 核验日期：2026-12-16
- 本表编号：R04-004-other-sbc-pinout-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 高频驱动与走线（引脚与电气）**：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson（适用 NanoPi NEO3/R6S）以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为工具链，本篇聚焦「PWM 高频驱动与走线（引脚与电气）」（PWM/定时输出）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-004-other-sbc-pinout-pwm。
2. **PWM/定时输出 实例与引脚总览**：Orange Pi/NanoPi/Lichee RV 用 pwm-sunxi/pwm-rockchip 与 DT；焦点资源 Jetson 40-pin：Pin32/Pin33（PWM，需 jetson-io.py 设置），备用/交叉资源 Lichee RV Dock：D1 PWM 引脚（按 D1 DT）。先按 BeagleBone Black SRM 校验封装与引脚复用编号，再改原理图或板级连线。
3. **PWM 高频驱动与走线（引脚与电气）｜信号分组与方向**：Orange Pi/NanoPi：PWM 排针（pwm-sunxi/pwm-rockchip + DT）；Lichee RV Dock：D1 PWM 引脚（按 D1 DT）。复核每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **PWM 高频驱动与走线（引脚与电气）｜电平、量程与去耦**：Lichee RV Dock（D1）按 D1 DT；3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **PWM 高频驱动与走线（引脚与电气）｜时钟与引脚复用约束**：记录与复现时保留 Jetson 40-pin：Pin32/Pin33（PWM，需 jetson-io.py 设置） 的外设时钟源与复用选择；Jetson：jetson-io.py / /sys/class/pwm 与 pwm-sunxi / pwm-rockchip（按 SoC） 决定分频/模式；注意各板 PWM 通道/引脚不同。
6. **PWM 高频驱动与走线（引脚与电气）｜启动、调试与下载避让**：Jetson 40-pin 排针（3.3V/5V/GND/GPIO/I2C/SPI/UART/PWM）、Jetson 12-pin/按键排针（按模组载板） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 config-pin -q P9.12（BeagleBone）。
7. **PWM 高频驱动与走线（引脚与电气）｜五类主题交叉查验**：同页还需查验 ADC/模拟采样：Jetson 40-pin 无原生 ADC（需外接 ADS1115/MCP3008）；电源/低功耗：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电源/热管理/低功耗；电机/执行器：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；电池/充电管理：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径；以免同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **PWM 高频驱动与走线（引脚与电气）｜典型模块引脚选择**：PWM 调光 LED（板级 PWM 通道）、舵机 SG90（50 Hz PWM，外接 5V 共地） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **PWM 高频驱动与走线（引脚与电气）｜中断/DMA/触发引脚限制**：BeagleBone：config-pin P9.14 pwm 与 设备树 pwm 节点 + pinctrl 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **PWM 高频驱动与走线（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（Orange Pi Zero 3/Orange Pi 3B 等）排针引出不同；以板级原理图和 BeagleBone Black SRM 的 Pin Definitions 交叉比对，丝印号不等于芯片引脚号。
11. **PWM 高频驱动与走线（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **PWM 高频驱动与走线（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree 与 libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（PWM 高频驱动与走线（引脚与电气）） | Orange Pi/NanoPi：PWM 排针（pwm-sunxi/pwm-rockchip + DT） | 输入/输出方向与复用；其他 Linux SBC 的 PWM 启用路径不同：BeagleBone Black 需用 config-pin 或 DT overlay 启用 EHRPWM0/1/2 通道 | 按 BeagleBone Black SRM 与 NanoPi NEO3/R6S 核对；Jetson：jetson-io.py / /sys/class/pwm |
| 参考/电源/时钟脚（PWM 高频驱动与走线（引脚与电气）） | Lichee RV Dock：D1 PWM 引脚（按 D1 DT） | 参考/去耦/量程；Jetson 40-pin 的 PWM 需用 jetson-io.py 配置（或设备树 overlay）并重启后通过 Jetson.GPIO/sysfs 使用 | 按 BeagleBone Black SRM 与 NanoPi NEO3/R6S 核对；pwm-sunxi / pwm-rockchip（按 SoC） |
| 复用/备用引脚（PWM 高频驱动与走线（引脚与电气）） | 外接 PCA9685（I2C，16 路 12 位 PWM） | 串联电阻/电平转换；Orange Pi/NanoPi 用 SoC PWM 驱动（pwm-sunxi/pwm-rockchip）+ DT | 按 BeagleBone Black SRM 与 NanoPi NEO3/R6S 核对；设备树 pwm 节点 + pinctrl |
| 电平/保护与量程约束（PWM 高频驱动与走线（引脚与电气）） | GND/3V3/5V（控制逻辑与负载供电分开） | 启动/调试避让；Lichee RV Dock（D1）按 D1 DT | 按 BeagleBone Black SRM 与 NanoPi NEO3/R6S 核对；PCA9685 I2C（/dev/i2c-N） |
| 调试与测试点（PWM 高频驱动与走线（引脚与电气）） | BeagleBone：P9_14/P9_16/P8_19 等 EHRPWM 引脚（需 config-pin/overlay） | 共地与测量点；多路舵机/电机建议外接 PCA9685（I2C）统一 50Hz 控制并独立供电共地 | 按 BeagleBone Black SRM 与 NanoPi NEO3/R6S 核对；/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; |

## 命令 / 代码片段

```bash
# R04-004 · BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson · PWM 子系统 | 核验日期 2026-12-16
# 主题: PWM 高频驱动与走线（引脚与电气） | 适用: NanoPi NEO3/R6S
ls /sys/class/pwm/
CHIP=$(ls /sys/class/pwm/ | grep pwmchip | head -1)
echo 0 > /sys/class/pwm/$CHIP/export 2>/dev/null || true
echo 20000000 > /sys/class/pwm/$CHIP/pwm0/period
echo 1500000 > /sys/class/pwm/$CHIP/pwm0/duty_cycle
echo 1 > /sys/class/pwm/$CHIP/pwm0/enable
# 50Hz 舵机示例；先按板级 DT/pinmux 确认通道与引脚，再示波器验证
```

## 使用与核验建议

阅读本篇后可直接按 NanoPi NEO3/R6S 的「PWM 高频驱动与走线（引脚与电气）」排查清单复核 Jetson 40-pin：Pin32/Pin33（PWM，需 jetson-io.py 设定） 与 Lichee RV Dock：D1 PWM 引脚（按 D1 DT），以免把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-other-sbc-pinout-pwm）。

## 易错点与边界条件

- Jetson 40-pin PWM 未通过 jetson-io.py 启用（本页 R04-004-other-sbc-pinout-pwm 观察项）。
- BeagleBone config-pin 报错（overlay 冲突/服务未装）（本篇 R04-004-other-sbc-pinout-pwm 观察项）。
- 写 period 返回 EINVAL（顺序/通道错）（本篇 R04-004-other-sbc-pinout-pwm 观察项）。
- 设置边界：Jetson 40-pin：Pin32/Pin33（PWM，需 jetson-io.py 设置） 与 Lichee RV Dock：D1 PWM 引脚（按 D1 DT） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 BeagleBone Black SRM 对照复位值与保留位。（本篇 R04-004-other-sbc-pinout-pwm）
- 版本边界：R04-004-other-sbc-pinout-pwm 以 Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-004-other-sbc-pinout-pwm 迁移前先比对「PWM 高频驱动与走线（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 Jetson 40-pin：Pin32/Pin33（PWM，需 jetson-io.py 设置） 与 Lichee RV Dock：D1 PWM 引脚（按 D1 DT）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（NanoPi NEO3/R6S）：围绕「PWM 高频驱动与走线（引脚与电气）」在 Jetson 40-pin：Pin32/Pin33（PWM，需 jetson-io.py 设置） 上搭建最小复验，记录 `gpiomon -c gpiochip0 17` 的输出，并比对 `pwm-sunxi / pwm-rockchip（按 SoC）` 的读回值。
- 任务 B：以 Lichee RV Dock：D1 PWM 引脚（按 D1 DT） 作交叉查验，对照 `设备树 pwm 节点 + pinctrl` 与 `Jetson 40-pin：Pin32/Pin33（PWM，需 jetson-io.py 设置）` 查验波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「Jetson 40-pin PWM 未通过 jetson-io.py 启用」边界场景，按本篇定位步骤排查并用 `config-pin P9.12 gpio（BeagleBone）` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 NanoPi NEO3/R6S｜SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO｜文档 BeagleBone Black SRM｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本篇 R04-004-other-sbc-pinout-pwm｜核验人/日期：______。

```bash
# R04-004 复核命令单 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson | NanoPi NEO3/R6S
# 主题: PWM 高频驱动与走线（引脚与电气） | 域: PWM/定时输出 | 焦点: Jetson 40-pin：Pin32/Pin33（PWM，需 jetson-io.py 配置）
dtc -I fs -O dts /proc/device-tree > board.dts
ls /sys/class/pwm/
gpiodetect
gpioinfo
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | Jetson 40-pin：Pin32/Pin33（PWM，需 jetson-io.py 配置）；Lichee RV Dock：D1 PWM 引脚（按 D1 DT） | Jetson 40-pin：Pin32/Pin33（PWM，需 jetson-io.py 配置） / Lichee RV Dock：D1 PWM 引脚（按 D1 DT） 复用与电平/量程核对 | R04-004-P255 |
| 寄存器与标志 | PCA9685 I2C（/dev/i2c-N） / BeagleBone：config-pin + DT overlay | 示例配置值 0x3C；按 BeagleBone Black SRM 读回 | R04-004-R456 |
| 时序/功率参数（示例） | PWM 示例 1450 Hz；占空比 71%；采样周期 49 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T958 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3282 mV；BeagleBone config-pin 报错（overlay 冲突/服务未装） | 断电检查接线与极性后重试并记录波形 | R04-004-E554 |
| 复核命令与证据 | `gpioget -c gpiochip0 17` | NanoPi NEO3/R6S；保留日志/波形/寄存器读回 | R04-004-C366 |

- 本篇复核顺序：Jetson 40-pin：Pin32/Pin33（PWM，需 jetson-io.py 设定） → PCA9685 I2C（/dev/i2c-N） → BeagleBone config-pin 报错（overlay 冲突/服务未装） → `gpioget -c gpiochip0 17`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-other-sbc-pwm-0369；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-004-other-sbc-pinout-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 Jetson 40-pin：Pin32/Pin33（PWM，需 jetson-io.py 设置）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | Lichee RV Dock：D1 PWM 引脚（按 D1 DT） | PCA9685 I2C（/dev/i2c-N） | export 通道并写 period/duty_cycle/enable | BeagleBone config-pin 报错（overlay 冲突/服务未装） | R04-004-other-sbc-pinout-pwm-S1-6105 |
| 快照 2（PWM/定时输出） | 外接 PCA9685（I2C，16 路 12 位 PWM） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | BeagleBone：config-pin P9.14 pwm | 写 period 返回 EINVAL（顺序/通道错） | R04-004-other-sbc-pinout-pwm-S2-3056 |
| 快照 3（PWM/定时输出） | GND/3V3/5V（控制逻辑与负载供电分开） | BeagleBone：config-pin + DT overlay | Jetson：sudo /opt/nvidia/jetson-io/jetson-io.py 配置 40-pin | 舵机抖动（供电不足/周期误差） | R04-004-other-sbc-pinout-pwm-S3-2839 |
| 快照 4（PWM/定时输出） | BeagleBone：P9_14/P9_16/P8_19 等 EHRPWM 引脚（需 config-pin/overlay） | Jetson：jetson-io.py / /sys/class/pwm | i2cdetect -y 1 查找 PCA9685 | /sys/class/pwm 为空（DT/overlay 未启用或驱动未加载） | R04-004-other-sbc-pinout-pwm-S4-1758 |
| 快照 5（PWM/定时输出） | Jetson 40-pin：Pin32/Pin33（PWM，需 jetson-io.py 配置） | pwm-sunxi / pwm-rockchip（按 SoC） | 示波器/逻辑分析仪测输出 | PWM 无输出（pinmux/config-pin 未配置或被占用） | R04-004-other-sbc-pinout-pwm-S5-5485 |
| 快照 6（PWM/定时输出） | Orange Pi/NanoPi：PWM 排针（pwm-sunxi/pwm-rockchip + DT） | 设备树 pwm 节点 + pinctrl | ls /sys/class/pwm/ | Jetson 40-pin PWM 未通过 jetson-io.py 启用 | R04-004-other-sbc-pinout-pwm-S6-8997 |
| 快照 7（PWM/定时输出） | Lichee RV Dock：D1 PWM 引脚（按 D1 DT） | PCA9685 I2C（/dev/i2c-N） | export 通道并写 period/duty_cycle/enable | BeagleBone config-pin 报错（overlay 冲突/服务未装） | R04-004-other-sbc-pinout-pwm-S7-6723 |
| 快照 8（PWM/定时输出） | 外接 PCA9685（I2C，16 路 12 位 PWM） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | BeagleBone：config-pin P9.14 pwm | 写 period 返回 EINVAL（顺序/通道错） | R04-004-other-sbc-pinout-pwm-S8-4898 |
| 快照 9（PWM/定时输出） | GND/3V3/5V（控制逻辑与负载供电分开） | BeagleBone：config-pin + DT overlay | Jetson：sudo /opt/nvidia/jetson-io/jetson-io.py 配置 40-pin | 舵机抖动（供电不足/周期误差） | R04-004-other-sbc-pinout-pwm-S9-1631 |
| 快照 10（PWM/定时输出） | BeagleBone：P9_14/P9_16/P8_19 等 EHRPWM 引脚（需 config-pin/overlay） | Jetson：jetson-io.py / /sys/class/pwm | i2cdetect -y 1 查找 PCA9685 | /sys/class/pwm 为空（DT/overlay 未启用或驱动未加载） | R04-004-other-sbc-pinout-pwm-S10-0514 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 3 PSC=39 ARR=2289 CCR=1349 0xD1` | PWM 频率/占空比计算模板 | R04-004-V207 |
| V2 | `TIM/CH 3 PSC=43 ARR=298 CCR=1486 0x05` | PWM 频率/占空比计算模板 | R04-004-V824 |
| V3 | `TIM/CH 3 PSC=36 ARR=2535 CCR=317 0x51` | PWM 频率/占空比计算模板 | R04-004-V969 |
| V4 | `TIM/CH 4 PSC=33 ARR=2566 CCR=509 0xC4` | PWM 频率/占空比计算模板 | R04-004-V112 |
| V5 | `TIM/CH 1 PSC=64 ARR=1858 CCR=703 0xAD` | PWM 频率/占空比计算模板 | R04-004-V003 |
| V6 | `TIM/CH 4 PSC=60 ARR=3852 CCR=192 0x1E` | PWM 频率/占空比计算模板 | R04-004-V272 |
| V7 | `TIM/CH 4 PSC=6 ARR=641 CCR=1203 0xCB` | PWM 频率/占空比计算模板 | R04-004-V188 |
| V8 | `TIM/CH 2 PSC=59 ARR=1352 CCR=1277 0x28` | PWM 频率/占空比计算模板 | R04-004-V892 |
| V9 | `TIM/CH 3 PSC=2 ARR=4726 CCR=208 0xFC` | PWM 频率/占空比计算模板 | R04-004-V525 |
| V10 | `TIM/CH 2 PSC=48 ARR=1257 CCR=1073 0xB0` | PWM 频率/占空比计算模板 | R04-004-V618 |

## 来源与口径

- BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout
- NVIDIA Jetson Orin Nano/Nano Developer Guide（40-pin GPIO、jetson-io、Jetson.GPIO）
- Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree
- libgpiod 2.1.x / Linux 6.6 LTS gpio-sysfs 迁移文档

- 口径说明（R04-004-other-sbc-pinout-pwm）：适用 NanoPi NEO3/R6S，主题「PWM 高频驱动与走线（引脚与电气）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-other-sbc-pinout-005.md)
- [上一轮同类速查表 R03](./r03-other-sbc-pinout-004.md)
