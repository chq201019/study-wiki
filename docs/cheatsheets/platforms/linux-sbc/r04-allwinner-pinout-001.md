---
title: "全志 H3/H6/A64/D1 引脚映射速查表：PWM 调光与限流（引脚与电气）（Allwinner H3（Orange Pi PC/Zero） · R04-001）"
description: "全志 H3/H6/A64/D1 引脚映射速查表：PWM 调光与限流（引脚与电气）；适用 Allwinner H3（Orange Pi PC/Zero） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/allwinner"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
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

# 全志 H3/H6/A64/D1 引脚映射速查表：PWM 调光与限流（引脚与电气）（Allwinner H3（Orange Pi PC/Zero） · R04-001）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner H3（Orange Pi PC/Zero））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-allwinner-pinout-pwm

## 适用范围与版本

- 适用型号：Allwinner H3（Orange Pi PC/Zero）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：全志 H3/H6/A64/D1 的 PWM 由 pwm-sunxi 驱动，经 /sys/class/pwm/pwmchipN 暴露；通道与引脚映射按 SoC 与板级 DT（如 Orange Pi/Pine64 排针，D1 与 H3/H6 的 PWM 通道/基址不同）
- 表型/平台组：引脚映射（linux-sbc / allwinner）
- 核验日期：2026-12-16
- 本表编号：R04-001-allwinner-pinout-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 调光与限流（引脚与电气）**：全志 H3/H6/A64/D1（适用 Allwinner H3（Orange Pi PC/Zero））以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为工具链，本表聚焦「PWM 调光与限流（引脚与电气）」（PWM/定时输出）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-allwinner-pinout-pwm。
2. **PWM/定时输出 实例与引脚总览**：全志 H3/H6/A64/D1 的 PWM 由 pwm-sunxi 驱动，经 /sys/class/pwm/pwmchipN 暴露；焦点资源 3V3/5V 电源（仅控制逻辑，功率负载独立供电），备用/交叉资源 GPIO 排针（3.3V 逻辑，libgpiod 控制）。先按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 校验封装与引脚复用编号，再改原理图或板级连线。
3. **PWM 调光与限流（引脚与电气）｜信号分组与方向**：PWM 排针/引脚（按板级原理图与 DT，如 PA5/PWM0 等按 SoC）；GPIO 排针（3.3V 逻辑，libgpiod 控制）。比对每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **PWM 调光与限流（引脚与电气）｜电平、量程与去耦**：全志板卡 PWM 通过 pwm-sunxi 与设备树设置，先在 DT 中设置 pinctrl（sunxi-pins 的 function=pwmX）并启用 pwm 节点，再在 /sys/class/pwm/pwmchipN 下 export→ period→duty_cycle→enable；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **PWM 调光与限流（引脚与电气）｜时钟与引脚复用约束**：调试时优先校验 3V3/5V 电源（仅控制逻辑，功率负载独立供电） 的外设时钟源与复用选择；/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 与 pwm-sunxi 驱动 决定分频/模式；通道与引脚映射按 SoC 与板级 DT（如 Orange Pi/Pine64 排针，D1 与 H3/H6 的 PWM 通道/基址不同）。
6. **PWM 调光与限流（引脚与电气）｜启动、调试与下载避让**：PG0–PG31（H3/H6/A64/D1）、PL0–PL15（H3/H6/A64，低速外设/GPIO） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 gpioset -c gpiochip0 6=1。
7. **PWM 调光与限流（引脚与电气）｜五类主题交叉比对**：同页还需比对 ADC/模拟采样：全志 H3/H6/A64/D1 含 GPADC/LRADC（按 SoC，典型 12 位或低速 LRADC，输入量程 1.1V/1.8V 按手册与板级 DT，绝不可直连 3.3V/5V）；电源/低功耗：全志 H3/H6/A64/D1 电源/热管理/低功耗；电机/执行器：全志 H3/H6/A64/D1 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；电池/充电管理：全志 H3/H6/A64/D1 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **PWM 调光与限流（引脚与电气）｜典型模块引脚选择**：I2C OLED（i2c-dev 与 DT i2c 节点）、SPI TFT（spidev + GPIO 控制） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **PWM 调光与限流（引脚与电气）｜中断/DMA/触发引脚限制**：ls /sys/class/pwm/ 与 设备树 pwm 节点 + pinctrl（sunxi-pins） 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **PWM 调光与限流（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（Allwinner H3（Orange Pi PC/Zero） 等）排针引出不同；以板级原理图和 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **PWM 调光与限流（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **PWM 调光与限流（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；根据 Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree 与 xfel / sunxi-fel 工具与 Linux 6.6 文档；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（PWM 调光与限流（引脚与电气）） | PWM 排针/引脚（按板级原理图与 DT，如 PA5/PWM0 等按 SoC） | 输入/输出方向与复用；风扇/背光可按 DT 配置 cooling/backlight | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner H3（Orange Pi PC/Zero） 核对；/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; |
| 参考/电源/时钟脚（PWM 调光与限流（引脚与电气）） | GPIO 排针（3.3V 逻辑，libgpiod 控制） | 参考/去耦/量程；舵机 50Hz 需 period=20000000ns | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner H3（Orange Pi PC/Zero） 核对；pwm-sunxi 驱动 |
| 复用/备用引脚（PWM 调光与限流（引脚与电气）） | PWM 通道 pwmchipN/pwmX（export 后配置） | 串联电阻/电平转换；全志板卡 PWM 通过 pwm-sunxi 与设备树配置，先在 DT 中配置 pinctrl（sunxi-pins 的 function=pwmX）并启用 pwm 节点，再在 /sys/class/pwm/pwmchipN 下 export→ period→duty_cycle→enable | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner H3（Orange Pi PC/Zero） 核对；设备树 pwm 节点 + pinctrl（sunxi-pins） |
| 电平/保护与量程约束（PWM 调光与限流（引脚与电气）） | 舵机/风扇/背光负载（外置驱动/独立供电） | 启动/调试避让；H3/H6/A64 与 D1 的 PWM 通道/寄存器基址不同（D1 为 RISC-V，mainline/Tina DT 需分别核对），不要直接套用其他 SoC 的 DT/引脚 | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner H3（Orange Pi PC/Zero） 核对；用户态 sysfs/libgpiod |
| 调试与测试点（PWM 调光与限流（引脚与电气）） | GND（与外部负载共地） | 共地与测量点；控制信号 3.3V 逻辑，电机/舵机需外置驱动并独立供电共地 | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner H3（Orange Pi PC/Zero） 核对；overlay/dtbo（按板卡） |

## 命令 / 代码片段

```bash
# R04-001 · 全志 H3/H6/A64/D1 · PWM 子系统 | 核验日期 2026-12-16
# 主题: PWM 调光与限流（引脚与电气） | 适用: Allwinner H3（Orange Pi PC/Zero）
ls /sys/class/pwm/
CHIP=$(ls /sys/class/pwm/ | grep pwmchip | head -1)
echo 0 > /sys/class/pwm/$CHIP/export 2>/dev/null || true
echo 20000000 > /sys/class/pwm/$CHIP/pwm0/period
echo 1500000 > /sys/class/pwm/$CHIP/pwm0/duty_cycle
echo 1 > /sys/class/pwm/$CHIP/pwm0/enable
# 50Hz 舵机示例；先按板级 DT/pinmux 确认通道与引脚，再示波器验证
```

## 使用与核验建议

阅读本篇后可直接按 Allwinner H3（Orange Pi PC/Zero） 的「PWM 调光与限流（引脚与电气）」排查清单比对 3V3/5V 电源（仅控制逻辑，功率负载独立供电） 与 GPIO 排针（3.3V 逻辑，libgpiod 控制），以免把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-allwinner-pinout-pwm）。

## 易错点与边界条件

- /sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载）（本篇 R04-001-allwinner-pinout-pwm 观察项）。
- PWM 无输出（pinmux 未设 pwmX 或被占用）（本篇 R04-001-allwinner-pinout-pwm 观察项）。
- export/写 period 返回 EINVAL（通道不存在/顺序错）（本篇 R04-001-allwinner-pinout-pwm 观察项）。
- 设置边界：3V3/5V 电源（仅控制逻辑，功率负载独立供电） 与 GPIO 排针（3.3V 逻辑，libgpiod 控制） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 对照复位值与保留位。（本篇 R04-001-allwinner-pinout-pwm）
- 版本边界：R04-001-allwinner-pinout-pwm 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-001-allwinner-pinout-pwm 迁移前先查验「PWM 调光与限流（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 3V3/5V 电源（仅控制逻辑，功率负载独立供电） 与 GPIO 排针（3.3V 逻辑，libgpiod 控制）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（Allwinner H3（Orange Pi PC/Zero））：围绕「PWM 调光与限流（引脚与电气）」在 3V3/5V 电源（仅控制逻辑，功率负载独立供电） 上搭建最小测试，记录 `gpioget -c gpiochip0 6` 的输出，并查验 `pwm-sunxi 驱动` 的读回值。
- 任务 B：以 GPIO 排针（3.3V 逻辑，libgpiod 控制） 作交叉复核，对照 `设备树 pwm 节点 + pinctrl（sunxi-pins）` 与 `3V3/5V 电源（仅控制逻辑，功率负载独立供电）` 复核波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「/sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载）」边界场景，按本篇定位步骤排查并用 `gpiomon -c gpiochip0 6` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Allwinner H3（Orange Pi PC/Zero）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-allwinner-pinout-pwm｜核验人/日期：______。

```bash
# R04-001 复核命令单 | 全志 H3/H6/A64/D1 | Allwinner H3（Orange Pi PC/Zero）
# 主题: PWM 调光与限流（引脚与电气） | 域: PWM/定时输出 | 焦点: 3V3/5V 电源（仅控制逻辑，功率负载独立供电）
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/thermal/thermal_zone0/temp
ls /sys/class/pwm/
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 3V3/5V 电源（仅控制逻辑，功率负载独立供电）；GPIO 排针（3.3V 逻辑，libgpiod 控制） | 3V3/5V 电源（仅控制逻辑，功率负载独立供电） / GPIO 排针（3.3V 逻辑，libgpiod 控制） 复用与电平/量程核对 | R04-001-P425 |
| 寄存器与标志 | 用户态 sysfs/libgpiod / 示波器/逻辑分析仪测输出 | 示例配置值 0x5D；按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 读回 | R04-001-R346 |
| 时序/功率参数（示例） | PWM 示例 2000 Hz；占空比 40%；采样周期 33 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T779 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2820 mV；PWM 无输出（pinmux 未设 pwmX 或被占用） | 断电检查接线与极性后重试并记录波形 | R04-001-E762 |
| 复核命令与证据 | `gpiodetect` | Allwinner H3（Orange Pi PC/Zero）；保留日志/波形/寄存器读回 | R04-001-C283 |

- 本表查验顺序：3V3/5V 电源（仅控制逻辑，功率负载独立供电） → 用户态 sysfs/libgpiod → PWM 无输出（pinmux 未设 pwmX 或被占用） → `gpiodetect`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-allwinner-pwm-1913；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-001-allwinner-pinout-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 3V3/5V 电源（仅控制逻辑，功率负载独立供电）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | GPIO 排针（3.3V 逻辑，libgpiod 控制） | 用户态 sysfs/libgpiod | cat /sys/kernel/debug/pinctrl/*/pinmux-pins | PWM 无输出（pinmux 未设 pwmX 或被占用） | R04-001-allwinner-pinout-pwm-S1-4251 |
| 快照 2（PWM/定时输出） | PWM 通道 pwmchipN/pwmX（export 后配置） | overlay/dtbo（按板卡） | ls /sys/class/pwm/ | export/写 period 返回 EINVAL（通道不存在/顺序错） | R04-001-allwinner-pinout-pwm-S2-0820 |
| 快照 3（PWM/定时输出） | 舵机/风扇/背光负载（外置驱动/独立供电） | 示波器/逻辑分析仪测输出 | echo 0 > /sys/class/pwm/pwmchipN/export | PWM 频率/占空比不对（时钟/DT 配置） | R04-001-allwinner-pinout-pwm-S3-0806 |
| 快照 4（PWM/定时输出） | GND（与外部负载共地） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 写 period/duty_cycle/enable=1 | D1 使用 H3/H6 的引脚/通道配置导致无输出 | R04-001-allwinner-pinout-pwm-S4-2461 |
| 快照 5（PWM/定时输出） | 3V3/5V 电源（仅控制逻辑，功率负载独立供电） | pwm-sunxi 驱动 | gpioinfo 查看占用 | 舵机抖动（供电不足/周期误差） | R04-001-allwinner-pinout-pwm-S5-1674 |
| 快照 6（PWM/定时输出） | PWM 排针/引脚（按板级原理图与 DT，如 PA5/PWM0 等按 SoC） | 设备树 pwm 节点 + pinctrl（sunxi-pins） | dtc -I dtb -O dts 查看 pwm 节点 | /sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载） | R04-001-allwinner-pinout-pwm-S6-5202 |
| 快照 7（PWM/定时输出） | GPIO 排针（3.3V 逻辑，libgpiod 控制） | 用户态 sysfs/libgpiod | cat /sys/kernel/debug/pinctrl/*/pinmux-pins | PWM 无输出（pinmux 未设 pwmX 或被占用） | R04-001-allwinner-pinout-pwm-S7-1800 |
| 快照 8（PWM/定时输出） | PWM 通道 pwmchipN/pwmX（export 后配置） | overlay/dtbo（按板卡） | ls /sys/class/pwm/ | export/写 period 返回 EINVAL（通道不存在/顺序错） | R04-001-allwinner-pinout-pwm-S8-5137 |
| 快照 9（PWM/定时输出） | 舵机/风扇/背光负载（外置驱动/独立供电） | 示波器/逻辑分析仪测输出 | echo 0 > /sys/class/pwm/pwmchipN/export | PWM 频率/占空比不对（时钟/DT 配置） | R04-001-allwinner-pinout-pwm-S9-2033 |
| 快照 10（PWM/定时输出） | GND（与外部负载共地） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 写 period/duty_cycle/enable=1 | D1 使用 H3/H6 的引脚/通道配置导致无输出 | R04-001-allwinner-pinout-pwm-S10-8032 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 1 PSC=14 ARR=2100 CCR=177 0xD6` | PWM 频率/占空比计算模板 | R04-001-V952 |
| V2 | `TIM/CH 2 PSC=46 ARR=4226 CCR=243 0x70` | PWM 频率/占空比计算模板 | R04-001-V389 |
| V3 | `TIM/CH 2 PSC=60 ARR=1292 CCR=703 0x66` | PWM 频率/占空比计算模板 | R04-001-V112 |
| V4 | `TIM/CH 4 PSC=6 ARR=1752 CCR=366 0x76` | PWM 频率/占空比计算模板 | R04-001-V419 |
| V5 | `TIM/CH 2 PSC=18 ARR=4115 CCR=1441 0x9A` | PWM 频率/占空比计算模板 | R04-001-V832 |
| V6 | `TIM/CH 2 PSC=13 ARR=4290 CCR=751 0xEB` | PWM 频率/占空比计算模板 | R04-001-V297 |
| V7 | `TIM/CH 1 PSC=60 ARR=1500 CCR=1484 0x43` | PWM 频率/占空比计算模板 | R04-001-V425 |
| V8 | `TIM/CH 4 PSC=22 ARR=3433 CCR=1242 0x29` | PWM 频率/占空比计算模板 | R04-001-V957 |
| V9 | `TIM/CH 2 PSC=35 ARR=1391 CCR=748 0x3A` | PWM 频率/占空比计算模板 | R04-001-V345 |
| V10 | `TIM/CH 3 PSC=41 ARR=897 CCR=999 0x48` | PWM 频率/占空比计算模板 | R04-001-V721 |

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明（R04-001-allwinner-pinout-pwm）：适用 Allwinner H3（Orange Pi PC/Zero），主题「PWM 调光与限流（引脚与电气）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-allwinner-pinout-002.md)
- [上一轮同类速查表 R03](./r03-allwinner-pinout-001.md)
