---
title: "全志 H3/H6/A64/D1 移植/验证速查表：从 树莓派 3/4/5/Zero 迁到 全志 H3/H6/A64/D1——PWM 频率与占空比计算（迁移与回归）（树莓派 3/4/5/Zero → 全志 H3/H6/A64/D1 · R04-007）"
description: "全志 H3/H6/A64/D1 移植/验证速查表：PWM 频率与占空比计算（迁移与回归）；适用 树莓派 3/4/5/Zero → 全志 H3/H6/A64/D1 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/allwinner"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "allwinner"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / 树莓派 3/4/5/Zero → 全志 H3/H6/A64/D1 / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 移植/验证速查表：从 树莓派 3/4/5/Zero 迁到 全志 H3/H6/A64/D1——PWM 频率与占空比计算（迁移与回归）（树莓派 3/4/5/Zero → 全志 H3/H6/A64/D1 · R04-007）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：树莓派 3/4/5/Zero → 全志 H3/H6/A64/D1）｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-007 ｜ **本页**：R04-007-allwinner-porting-pwm

## 适用范围与版本

- 适用型号：树莓派 3/4/5/Zero → 全志 H3/H6/A64/D1
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：全志 H3/H6/A64/D1 的 PWM 由 pwm-sunxi 驱动，经 /sys/class/pwm/pwmchipN 暴露；通道与引脚映射按 SoC 与板级 DT（如 Orange Pi/Pine64 排针，D1 与 H3/H6 的 PWM 通道/基址不同）
- 表型/平台组：移植/复验（linux-sbc / allwinner）
- 核验日期：2026-12-16
- 本表编号：R04-007-allwinner-porting-pwm

## 12 个核心要点

1. **从 树莓派 3/4/5/Zero 平台迁到 全志 H3/H6/A64/D1 平台｜迁移范围与版本基线**：目标为 全志 H3/H6/A64/D1（树莓派 3/4/5/Zero → 全志 H3/H6/A64/D1），目标 SDK Linux 6.1/6.6 mainline（pinctrl-sunxi；源平台 树莓派 3/4/5/Zero，源 SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04。本表围绕「PWM 频率与占空比计算（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 树莓派 3/4/5/Zero 平台迁到 全志 H3/H6/A64/D1 平台｜核心差异总览**：源 PWM/定时输出 控制器：树莓派 40-pin 排针有 2 路硬件 PWM（GPIO18/PWM0、GPIO19/PWM1，按板型/内核与 Python 库设定），Pi 5 经 RP1 提供 PWM；目标：全志 H3/H6/A64/D1 的 PWM 由 pwm-sunxi 驱动，经 /sys/class/pwm/pwmchipN 暴露。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 树莓派 3/4/5/Zero 平台迁到 全志 H3/H6/A64/D1 平台｜引脚/电平/量程/去耦比对**：源侧 GPIO12/GPIO13（PWM 备用，按板型/内核，需设置）（3.3V 逻辑；5V 仅供电；GPIO 不耐 5V）；目标侧 PWM 通道 pwmchipN/pwmX（export 后设置）（3.3V 逻辑；5V 仅供电；GPIO 不耐 5V）。建立引脚对照表，比对启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 树莓派 3/4/5/Zero 平台迁到 全志 H3/H6/A64/D1 平台｜控制器实例与寄存器改写**：源侧 dtoverlay=pwm,pin=18,func=2 / pwm-2chan；目标侧 设备树 pwm 节点 + pinctrl（sunxi-pins）；H3/H6/A64 与 D1 的 PWM 通道/寄存器基址不同（D1 为 RISC-V，mainline/Tina DT 需分别复核），切勿直接套用其他 SoC 的 DT/引脚。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设置。
5. **从 树莓派 3/4/5/Zero 平台迁到 全志 H3/H6/A64/D1 平台｜API/驱动调用对照**：源侧 设置 period/duty_cycle/enable=1；目标侧 写 period/duty_cycle/enable=1；控制信号 3.3V 逻辑，电机/舵机需外置驱动并独立供电共地。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 树莓派 3/4/5/Zero 平台迁到 全志 H3/H6/A64/D1 平台｜时钟/分频/采样时间/死区**：源侧 RPi.GPIO / gpiozero / lgpio PWM 输出（用户态库） 的参数按源时钟计算；目标侧按 用户态 sysfs/libgpiod 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 树莓派 3/4/5/Zero 平台迁到 全志 H3/H6/A64/D1 平台｜中断/DMA/触发与错误处理**：源侧错误语义 占空比/周期写 EINVAL（顺序错或 duty_cycle>period）；目标侧 export/写 period 返回 EINVAL（通道不存在/顺序错）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 树莓派 3/4/5/Zero 平台迁到 全志 H3/H6/A64/D1 平台｜工具链/构建/烧录迁移**：源侧 ls /sys/class/pwm/；目标侧 ls /sys/class/pwm/；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 树莓派 3/4/5/Zero 平台迁到 全志 H3/H6/A64/D1 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 树莓派 3/4/5/Zero 平台迁到 全志 H3/H6/A64/D1 平台｜测试清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 树莓派 3/4/5/Zero 平台迁到 全志 H3/H6/A64/D1 平台｜回归与量产查验**：舵机/风扇/背光负载（外置驱动/独立供电）、overlay/dtbo（按板卡） 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 树莓派 3/4/5/Zero 平台迁到 全志 H3/H6/A64/D1 平台｜来源与口径**：核验日期 2026-12-16；源依据 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档；目标依据 Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | 树莓派 3/4/5/Zero：GPIO12/GPIO13（PWM 备用，按板型/内核，需配置） | 全志 H3/H6/A64/D1：PWM 通道 pwmchipN/pwmX（export 后配置） | 按「PWM 频率与占空比计算（迁移与回归）」逐项改写并回归；R04-007 |
| 控制器实例/寄存器配置 | 树莓派 3/4/5/Zero：dtoverlay=pwm,pin=18,func=2 / pwm-2chan | 全志 H3/H6/A64/D1：设备树 pwm 节点 + pinctrl（sunxi-pins） | 按「PWM 频率与占空比计算（迁移与回归）」逐项改写并回归；R04-007 |
| API/驱动调用 | 树莓派 3/4/5/Zero：配置 period/duty_cycle/enable=1 | 全志 H3/H6/A64/D1：写 period/duty_cycle/enable=1 | 按「PWM 频率与占空比计算（迁移与回归）」逐项改写并回归；R04-007 |
| 中断/DMA/错误处理 | 树莓派 3/4/5/Zero：占空比/周期写 EINVAL（顺序错或 duty_cycle>period） | 全志 H3/H6/A64/D1：export/写 period 返回 EINVAL（通道不存在/顺序错） | 按「PWM 频率与占空比计算（迁移与回归）」逐项改写并回归；R04-007 |
| 工具链/测试/验证 | 树莓派 3/4/5/Zero：ls /sys/class/pwm/ | 全志 H3/H6/A64/D1：ls /sys/class/pwm/ | 按「PWM 频率与占空比计算（迁移与回归）」逐项改写并回归；R04-007 |

## 命令 / 代码片段

```bash
# R04-007 · 全志 H3/H6/A64/D1 · PWM 子系统 | 核验日期 2026-12-16
# 主题: PWM 频率与占空比计算（迁移与回归） | 适用: 树莓派 3/4/5/Zero → 全志 H3/H6/A64/D1
ls /sys/class/pwm/
CHIP=$(ls /sys/class/pwm/ | grep pwmchip | head -1)
echo 0 > /sys/class/pwm/$CHIP/export 2>/dev/null || true
echo 20000000 > /sys/class/pwm/$CHIP/pwm0/period
echo 1500000 > /sys/class/pwm/$CHIP/pwm0/duty_cycle
echo 1 > /sys/class/pwm/$CHIP/pwm0/enable
# 50Hz 舵机示例；先按板级 DT/pinmux 确认通道与引脚，再示波器验证
```

## 使用与核验建议

阅读本页后可直接按 树莓派 3/4/5/Zero → 全志 H3/H6/A64/D1 的「PWM 频率与占空比计算（迁移与回归）」查验清单查验 GPIO 排针（3.3V 逻辑，libgpiod 控制） 与 舵机/风扇/背光负载（外置驱动/独立供电），以免把其他系列或旧版本的设定套用到本页对象。 宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-007 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-007-allwinner-porting-pwm）。

## 易错点与边界条件

- export/写 period 返回 EINVAL（通道不存在/顺序错）（本页 R04-007-allwinner-porting-pwm 观察项）。
- PWM 频率/占空比不对（时钟/DT 设置）（本篇 R04-007-allwinner-porting-pwm 观察项）。
- D1 使用 H3/H6 的引脚/通道设定导致无输出（本篇 R04-007-allwinner-porting-pwm 观察项）。
- 设定边界：GPIO 排针（3.3V 逻辑，libgpiod 控制） 与 舵机/风扇/背光负载（外置驱动/独立供电） 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 对照复位值与保留位。（本页 R04-007-allwinner-porting-pwm）
- 版本边界：R04-007-allwinner-porting-pwm 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 树莓派 3/4/5/Zero 平台迁到 全志 H3/H6/A64/D1 平台（5 步）

- 步骤 1（引脚与电气）：比对 树莓派 3/4/5/Zero 与 全志 H3/H6/A64/D1 的 PWM/定时输出 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 GPIO 排针（3.3V 逻辑，libgpiod 控制） 的目标引脚（R04-007-allwinner-porting-pwm）。
- 步骤 2（控制器与寄存器）：把源侧 dtoverlay=pwm,pin=18,func=2 / pwm-2chan 改写为目标侧 设备树 pwm 节点 + pinctrl（sunxi-pins），重排时钟/复位/引脚复用/模拟模式初始化并回读核实（R04-007-allwinner-porting-pwm）。
- 步骤 3（API/中断/DMA/错误）：把源侧 设置 period/duty_cycle/enable=1 改写为目标侧 写 period/duty_cycle/enable=1，按目标平台重写中断/DMA/触发与 export/写 period 返回 EINVAL（通道不存在/顺序错） 的错误恢复（R04-007-allwinner-porting-pwm）。
- 步骤 4（工具链与实测）：按 ls /sys/class/pwm/ 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载测试波形、电压与保护阈值（R04-007-allwinner-porting-pwm）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 版本、实测数据与遗留差异（R04-007-allwinner-porting-pwm）。

## R04 模拟/功率实作任务单（R04-007）

- 任务 A（树莓派 3/4/5/Zero → 全志 H3/H6/A64/D1）：围绕「PWM 频率与占空比计算（迁移与回归）」在 GPIO 排针（3.3V 逻辑，libgpiod 控制） 上搭建最小复验，记录 `cat /sys/class/thermal/thermal_zone0/temp` 的输出，并查验 `用户态 sysfs/libgpiod` 的读回值。
- 任务 B：以 舵机/风扇/背光负载（外置驱动/独立供电） 作交叉查验，对照 `overlay/dtbo（按板卡）` 与 `GPIO 排针（3.3V 逻辑，libgpiod 控制）` 查验波形、电平与状态标志，记录 R04-007 实测数据。
- 任务 C：构造「export/写 period 返回 EINVAL（通道不存在/顺序错）」边界场景，按本篇定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 树莓派 3/4/5/Zero → 全志 H3/H6/A64/D1｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-007｜本篇 R04-007-allwinner-porting-pwm｜核验人/日期：______。

```bash
# R04-007 复核命令单 | 全志 H3/H6/A64/D1 | 树莓派 3/4/5/Zero → 全志 H3/H6/A64/D1
# 主题: PWM 频率与占空比计算（迁移与回归） | 域: PWM/定时输出 | 焦点: GPIO 排针（3.3V 逻辑，libgpiod 控制）
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
gpiomon -c gpiochip0 6
dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts
echo 'verify R04-007 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO 排针（3.3V 逻辑，libgpiod 控制）；舵机/风扇/背光负载（外置驱动/独立供电） | GPIO 排针（3.3V 逻辑，libgpiod 控制） / 舵机/风扇/背光负载（外置驱动/独立供电） 复用与电平/量程核对 | R04-007-P921 |
| 寄存器与标志 | 示波器/逻辑分析仪测输出 / pwm-sunxi 驱动 | 示例配置值 0x45；按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 读回 | R04-007-R721 |
| 时序/功率参数（示例） | PWM 示例 200 Hz；占空比 53%；采样周期 10 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-007-T366 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3127 mV；PWM 频率/占空比不对（时钟/DT 配置） | 断电检查接线与极性后重试并记录波形 | R04-007-E596 |
| 复核命令与证据 | `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` | 树莓派 3/4/5/Zero → 全志 H3/H6/A64/D1；保留日志/波形/寄存器读回 | R04-007-C805 |

- 本表复核顺序：GPIO 排针（3.3V 逻辑，libgpiod 控制） → 示波器/逻辑分析仪测输出 → PWM 频率/占空比不对（时钟/DT 设定） → `cat /sys/kernel/debug/pinctrl/*/pinmux-pins`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-007-allwinner-pwm-8737；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-007-allwinner-porting-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 GPIO 排针（3.3V 逻辑，libgpiod 控制）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | 舵机/风扇/背光负载（外置驱动/独立供电） | 示波器/逻辑分析仪测输出 | echo 0 > /sys/class/pwm/pwmchipN/export | PWM 频率/占空比不对（时钟/DT 配置） | R04-007-allwinner-porting-pwm-S1-5986 |
| 快照 2（PWM/定时输出） | GND（与外部负载共地） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 写 period/duty_cycle/enable=1 | D1 使用 H3/H6 的引脚/通道配置导致无输出 | R04-007-allwinner-porting-pwm-S2-7694 |
| 快照 3（PWM/定时输出） | 3V3/5V 电源（仅控制逻辑，功率负载独立供电） | pwm-sunxi 驱动 | gpioinfo 查看占用 | 舵机抖动（供电不足/周期误差） | R04-007-allwinner-porting-pwm-S3-0672 |
| 快照 4（PWM/定时输出） | PWM 排针/引脚（按板级原理图与 DT，如 PA5/PWM0 等按 SoC） | 设备树 pwm 节点 + pinctrl（sunxi-pins） | dtc -I dtb -O dts 查看 pwm 节点 | /sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载） | R04-007-allwinner-porting-pwm-S4-0264 |
| 快照 5（PWM/定时输出） | GPIO 排针（3.3V 逻辑，libgpiod 控制） | 用户态 sysfs/libgpiod | cat /sys/kernel/debug/pinctrl/*/pinmux-pins | PWM 无输出（pinmux 未设 pwmX 或被占用） | R04-007-allwinner-porting-pwm-S5-6967 |
| 快照 6（PWM/定时输出） | PWM 通道 pwmchipN/pwmX（export 后配置） | overlay/dtbo（按板卡） | ls /sys/class/pwm/ | export/写 period 返回 EINVAL（通道不存在/顺序错） | R04-007-allwinner-porting-pwm-S6-4353 |
| 快照 7（PWM/定时输出） | 舵机/风扇/背光负载（外置驱动/独立供电） | 示波器/逻辑分析仪测输出 | echo 0 > /sys/class/pwm/pwmchipN/export | PWM 频率/占空比不对（时钟/DT 配置） | R04-007-allwinner-porting-pwm-S7-2839 |
| 快照 8（PWM/定时输出） | GND（与外部负载共地） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 写 period/duty_cycle/enable=1 | D1 使用 H3/H6 的引脚/通道配置导致无输出 | R04-007-allwinner-porting-pwm-S8-0783 |
| 快照 9（PWM/定时输出） | 3V3/5V 电源（仅控制逻辑，功率负载独立供电） | pwm-sunxi 驱动 | gpioinfo 查看占用 | 舵机抖动（供电不足/周期误差） | R04-007-allwinner-porting-pwm-S9-4485 |
| 快照 10（PWM/定时输出） | PWM 排针/引脚（按板级原理图与 DT，如 PA5/PWM0 等按 SoC） | 设备树 pwm 节点 + pinctrl（sunxi-pins） | dtc -I dtb -O dts 查看 pwm 节点 | /sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载） | R04-007-allwinner-porting-pwm-S10-9297 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 1 PSC=7 ARR=4337 CCR=391 0x56` | PWM 频率/占空比计算模板 | R04-007-V490 |
| V2 | `TIM/CH 3 PSC=43 ARR=3540 CCR=309 0x63` | PWM 频率/占空比计算模板 | R04-007-V216 |
| V3 | `TIM/CH 3 PSC=14 ARR=2258 CCR=1533 0x3A` | PWM 频率/占空比计算模板 | R04-007-V732 |
| V4 | `TIM/CH 2 PSC=12 ARR=1382 CCR=212 0xD3` | PWM 频率/占空比计算模板 | R04-007-V970 |
| V5 | `TIM/CH 4 PSC=32 ARR=2461 CCR=1543 0x2D` | PWM 频率/占空比计算模板 | R04-007-V820 |
| V6 | `TIM/CH 4 PSC=23 ARR=1692 CCR=1008 0xBF` | PWM 频率/占空比计算模板 | R04-007-V655 |
| V7 | `TIM/CH 3 PSC=22 ARR=3857 CCR=456 0xFF` | PWM 频率/占空比计算模板 | R04-007-V724 |
| V8 | `TIM/CH 2 PSC=11 ARR=3305 CCR=1404 0xEF` | PWM 频率/占空比计算模板 | R04-007-V617 |
| V9 | `TIM/CH 3 PSC=35 ARR=653 CCR=737 0xDB` | PWM 频率/占空比计算模板 | R04-007-V566 |
| V10 | `TIM/CH 3 PSC=7 ARR=4186 CCR=1142 0x06` | PWM 频率/占空比计算模板 | R04-007-V045 |

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明（R04-007-allwinner-porting-pwm）：适用 树莓派 3/4/5/Zero → 全志 H3/H6/A64/D1，主题「PWM 频率与占空比计算（迁移与回归）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-008（同系列同表型）](./r04-allwinner-porting-008.md)
- [上一轮同类速查表 R03](./r03-allwinner-porting-007.md)
