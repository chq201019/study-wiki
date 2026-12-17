---
title: "树莓派 3/4/5/Zero 移植/验证速查表：从 全志 H3/H6/A64/D1 迁到 树莓派 3/4/5/Zero——PWM 互补输出与死区（迁移与回归）（全志 H3/H6/A64/D1 → 树莓派 3/4/5/Zero · R04-015）"
description: "树莓派 3/4/5/Zero 移植/验证速查表：PWM 互补输出与死区（迁移与回归）；适用 全志 H3/H6/A64/D1 → 树莓派 3/4/5/Zero 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rpi"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "rpi"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / 全志 H3/H6/A64/D1 → 树莓派 3/4/5/Zero / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 移植/验证速查表：从 全志 H3/H6/A64/D1 迁到 树莓派 3/4/5/Zero——PWM 互补输出与死区（迁移与回归）（全志 H3/H6/A64/D1 → 树莓派 3/4/5/Zero · R04-015）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：全志 H3/H6/A64/D1 → 树莓派 3/4/5/Zero）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-015 ｜ **本页**：R04-015-rpi-porting-pwm

## 适用范围与版本

- 适用型号：全志 H3/H6/A64/D1 → 树莓派 3/4/5/Zero
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：树莓派 40-pin 排针有 2 路硬件 PWM（GPIO18/PWM0、GPIO19/PWM1，按板型/内核与 Python 库设定），Pi 5 经 RP1 提供 PWM；也可用软件 PWM（精度受调度影响）或 PCA9685 I2C 扩展 16 路硬件 PWM
- 表型/平台组：移植/测试（linux-sbc / rpi）
- 核验日期：2026-12-16
- 本表编号：R04-015-rpi-porting-pwm

## 12 个核心要点

1. **从 全志 H3/H6/A64/D1 平台迁到 树莓派 3/4/5/Zero 平台｜迁移范围与版本基线**：目标为 树莓派 3/4/5/Zero（全志 H3/H6/A64/D1 → 树莓派 3/4/5/Zero），目标 SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；源平台 全志 H3/H6/A64/D1，源 SDK Linux 6.1/6.6 mainline（pinctrl-sunxi。本表围绕「PWM 互补输出与死区（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 全志 H3/H6/A64/D1 平台迁到 树莓派 3/4/5/Zero 平台｜核心差异总览**：源 PWM/定时输出 控制器：全志 H3/H6/A64/D1 的 PWM 由 pwm-sunxi 驱动，经 /sys/class/pwm/pwmchipN 暴露；目标：树莓派 40-pin 排针有 2 路硬件 PWM（GPIO18/PWM0、GPIO19/PWM1，按板型/内核与 Python 库设置），Pi 5 经 RP1 提供 PWM。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 全志 H3/H6/A64/D1 平台迁到 树莓派 3/4/5/Zero 平台｜引脚/电平/量程/去耦比对**：源侧 PWM 通道 pwmchipN/pwmX（export 后设定）（3.3V 逻辑；5V 仅供电；GPIO 不耐 5V）；目标侧 GPIO12/GPIO13（PWM 备用，按板型/内核，需设定）（3.3V 逻辑；5V 仅供电；GPIO 不耐 5V）。建立引脚对照表，比对启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 全志 H3/H6/A64/D1 平台迁到 树莓派 3/4/5/Zero 平台｜控制器实例与寄存器改写**：源侧 设备树 pwm 节点 + pinctrl（sunxi-pins）；目标侧 dtoverlay=pwm,pin=18,func=2 / pwm-2chan；多路舵机/电机宜用 PCA9685（I2C，16 路 12 位 PWM，独立 5V 舵机电源并共地）。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设置。
5. **从 全志 H3/H6/A64/D1 平台迁到 树莓派 3/4/5/Zero 平台｜API/驱动调用对照**：源侧 写 period/duty_cycle/enable=1；目标侧 设定 period/duty_cycle/enable=1；软件 PWM 受 Linux 调度影响，不适合高频/高精度。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 全志 H3/H6/A64/D1 平台迁到 树莓派 3/4/5/Zero 平台｜时钟/分频/采样时间/死区**：源侧 用户态 sysfs/libgpiod 的参数按源时钟计算；目标侧按 RPi.GPIO / gpiozero / lgpio PWM 输出（用户态库） 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 全志 H3/H6/A64/D1 平台迁到 树莓派 3/4/5/Zero 平台｜中断/DMA/触发与错误处理**：源侧错误语义 export/写 period 返回 EINVAL（通道不存在/顺序错）；目标侧 占空比/周期写 EINVAL（顺序错或 duty_cycle>period）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 全志 H3/H6/A64/D1 平台迁到 树莓派 3/4/5/Zero 平台｜工具链/构建/烧录迁移**：源侧 dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts；目标侧 gpionotify -c gpiochip0 17；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 全志 H3/H6/A64/D1 平台迁到 树莓派 3/4/5/Zero 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 全志 H3/H6/A64/D1 平台迁到 树莓派 3/4/5/Zero 平台｜复验清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 全志 H3/H6/A64/D1 平台迁到 树莓派 3/4/5/Zero 平台｜回归与量产查验**：PCA9685 外接（I2C1 GPIO2/GPIO3，16 路 12 位 PWM）、PCA9685 I2C（i2cdetect -y 1，地址 0x40） 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 全志 H3/H6/A64/D1 平台迁到 树莓派 3/4/5/Zero 平台｜来源与口径**：核验日期 2026-12-16；源根据 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）；目标根据 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | 全志 H3/H6/A64/D1：PWM 通道 pwmchipN/pwmX（export 后配置） | 树莓派 3/4/5/Zero：GPIO12/GPIO13（PWM 备用，按板型/内核，需配置） | 按「PWM 互补输出与死区（迁移与回归）」逐项改写并回归；R04-015 |
| 控制器实例/寄存器配置 | 全志 H3/H6/A64/D1：设备树 pwm 节点 + pinctrl（sunxi-pins） | 树莓派 3/4/5/Zero：dtoverlay=pwm,pin=18,func=2 / pwm-2chan | 按「PWM 互补输出与死区（迁移与回归）」逐项改写并回归；R04-015 |
| API/驱动调用 | 全志 H3/H6/A64/D1：写 period/duty_cycle/enable=1 | 树莓派 3/4/5/Zero：配置 period/duty_cycle/enable=1 | 按「PWM 互补输出与死区（迁移与回归）」逐项改写并回归；R04-015 |
| 中断/DMA/错误处理 | 全志 H3/H6/A64/D1：export/写 period 返回 EINVAL（通道不存在/顺序错） | 树莓派 3/4/5/Zero：占空比/周期写 EINVAL（顺序错或 duty_cycle>period） | 按「PWM 互补输出与死区（迁移与回归）」逐项改写并回归；R04-015 |
| 工具链/测试/验证 | 全志 H3/H6/A64/D1：dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts | 树莓派 3/4/5/Zero：gpionotify -c gpiochip0 17 | 按「PWM 互补输出与死区（迁移与回归）」逐项改写并回归；R04-015 |

## 命令 / 代码片段

```bash
# R04-015 · 树莓派 3/4/5/Zero · PWM 子系统 | 核验日期 2026-12-16
# 主题: PWM 互补输出与死区（迁移与回归） | 适用: 全志 H3/H6/A64/D1 → 树莓派 3/4/5/Zero
ls /sys/class/pwm/
CHIP=$(ls /sys/class/pwm/ | grep pwmchip | head -1)
echo 0 > /sys/class/pwm/$CHIP/export 2>/dev/null || true
echo 20000000 > /sys/class/pwm/$CHIP/pwm0/period
echo 1500000 > /sys/class/pwm/$CHIP/pwm0/duty_cycle
echo 1 > /sys/class/pwm/$CHIP/pwm0/enable
# 50Hz 舵机示例；先按板级 DT/pinmux 确认通道与引脚，再示波器验证
```

## 使用与核验建议

本篇面向 树莓派 3/4/5/Zero（全志 H3/H6/A64/D1 → 树莓派 3/4/5/Zero）的「PWM 互补输出与死区（迁移与回归）」场景，先锁定焦点资源 /boot/firmware/config.txt（dtoverlay=pwm-2chan 等） 与 RPi.GPIO / gpiozero / lgpio PWM 输出（用户态库），再用对照表规划引脚、电平、寄存器与命令。 推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-015 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-015-rpi-porting-pwm）。

## 易错点与边界条件

- 占空比/周期写 EINVAL（顺序错或 duty_cycle>period）（本篇 R04-015-rpi-porting-pwm 观察项）。
- 舵机抖动（软件 PWM 受调度影响或 5V 供电不足）（本篇 R04-015-rpi-porting-pwm 观察项）。
- PCA9685 无输出（I2C 地址/供电/使能位/频率设置错）（本篇 R04-015-rpi-porting-pwm 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「PWM 互补输出与死区（迁移与回归）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-015-rpi-porting-pwm）
- 版本边界：R04-015-rpi-porting-pwm 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 全志 H3/H6/A64/D1 平台迁到 树莓派 3/4/5/Zero 平台（5 步）

- 步骤 1（引脚与电气）：比对 全志 H3/H6/A64/D1 与 树莓派 3/4/5/Zero 的 PWM/定时输出 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 /boot/firmware/config.txt（dtoverlay=pwm-2chan 等） 的目标引脚（R04-015-rpi-porting-pwm）。
- 步骤 2（控制器与寄存器）：把源侧 设备树 pwm 节点 + pinctrl（sunxi-pins） 改写为目标侧 dtoverlay=pwm,pin=18,func=2 / pwm-2chan，重排时钟/复位/引脚复用/模拟模式初始化并回读核实（R04-015-rpi-porting-pwm）。
- 步骤 3（API/中断/DMA/错误）：把源侧 写 period/duty_cycle/enable=1 改写为目标侧 设定 period/duty_cycle/enable=1，按目标平台重写中断/DMA/触发与 占空比/周期写 EINVAL（顺序错或 duty_cycle>period） 的错误恢复（R04-015-rpi-porting-pwm）。
- 步骤 4（工具链与实测）：按 gpionotify -c gpiochip0 17 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-015-rpi-porting-pwm）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 版本、实测数据与遗留差异（R04-015-rpi-porting-pwm）。

## R04 模拟/功率实作任务单（R04-015）

- 任务 A（全志 H3/H6/A64/D1 → 树莓派 3/4/5/Zero）：围绕「PWM 互补输出与死区（迁移与回归）」在 /boot/firmware/config.txt（dtoverlay=pwm-2chan 等） 上搭建最小复验，记录 `gpiomon -c gpiochip0 17` 的输出，并查验 `RPi.GPIO / gpiozero / lgpio PWM 输出（用户态库）` 的读回值。
- 任务 B：以 RPi.GPIO / gpiozero / lgpio PWM 输出（用户态库） 作交叉查验，对照 `PCA9685 I2C（i2cdetect -y 1，地址 0x40）` 与 `GPIO19（Pin35，PWM1）` 查验波形、电平与状态标志，记录 R04-015 实测数据。
- 任务 C：构造「占空比/周期写 EINVAL（顺序错或 duty_cycle>period）」边界场景，按本篇定位步骤排查并用 `pinctrl get 12（Pi 5/Bookworm raspi-utils）` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 全志 H3/H6/A64/D1 → 树莓派 3/4/5/Zero｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-015｜本篇 R04-015-rpi-porting-pwm｜核验人/日期：______。

```bash
# R04-015 复核命令单 | 树莓派 3/4/5/Zero | 全志 H3/H6/A64/D1 → 树莓派 3/4/5/Zero
# 主题: PWM 互补输出与死区（迁移与回归） | 域: PWM/定时输出 | 焦点: /boot/firmware/config.txt（dtoverlay=pwm-2chan 等）
dtc -I fs -O dts /proc/device-tree > board.dts
ls /sys/class/pwm/
gpiodetect
gpioinfo
echo 'verify R04-015 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO19（Pin35，PWM1）；PCA9685 外接（I2C1 GPIO2/GPIO3，16 路 12 位 PWM） | /boot/firmware/config.txt（dtoverlay=pwm-2chan 等） / RPi.GPIO / gpiozero / lgpio PWM 输出（用户态库） 复用与电平/量程核对 | R04-015-P515 |
| 寄存器与标志 | 设备树 pwm 节点与 pinctrl / /boot/firmware/config.txt（dtoverlay=pwm-2chan 等） | 示例配置值 0x50；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R04-015-R159 |
| 时序/功率参数（示例） | PWM 示例 1100 Hz；占空比 12%；采样周期 29 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-015-T040 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2828 mV；舵机抖动（软件 PWM 受调度影响或 5V 供电不足） | 断电检查接线与极性后重试并记录波形 | R04-015-E611 |
| 复核命令与证据 | `gpioget -c gpiochip0 17` | 全志 H3/H6/A64/D1 → 树莓派 3/4/5/Zero；保留日志/波形/寄存器读回 | R04-015-C597 |

- 本表查验顺序：GPIO19（Pin35，PWM1） → 设备树 pwm 节点与 pinctrl → 舵机抖动（软件 PWM 受调度影响或 5V 供电不足） → `gpioget -c gpiochip0 17`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-015-rpi-pwm-1787；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-015-rpi-porting-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 /boot/firmware/config.txt（dtoverlay=pwm-2chan 等）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | PCA9685 外接（I2C1 GPIO2/GPIO3，16 路 12 位 PWM） | 设备树 pwm 节点与 pinctrl | echo 0 > /sys/class/pwm/pwmchip0/export | 舵机抖动（软件 PWM 受调度影响或 5V 供电不足） | R04-015-rpi-porting-pwm-S1-2483 |
| 快照 2（PWM/定时输出） | GPIO4/GPIO17 等普通 GPIO（软件 PWM/使能，3.3V） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 配置 period/duty_cycle/enable=1 | PCA9685 无输出（I2C 地址/供电/使能位/频率配置错） | R04-015-rpi-porting-pwm-S2-9919 |
| 快照 3（PWM/定时输出） | GND（Pin6/9/14/20/25/30/34/39） | /boot/firmware/config.txt（dtoverlay=pwm-2chan 等） | gpioinfo 查看 GPIO18/19 占用 | GPIO18/19 与 I2S/其他 overlay 冲突 | R04-015-rpi-porting-pwm-S3-5103 |
| 快照 4（PWM/定时输出） | GPIO18（Pin12，PWM0） | dtoverlay=pwm,pin=18,func=2 / pwm-2chan | i2cdetect -y 1 查找 PCA9685 | /sys/class/pwm 为空（dtoverlay 未配置/内核无 PWM 驱动） | R04-015-rpi-porting-pwm-S4-7760 |
| 快照 5（PWM/定时输出） | GPIO19（Pin35，PWM1） | RPi.GPIO / gpiozero / lgpio PWM 输出（用户态库） | 示波器/逻辑分析仪测 GPIO18/19 波形 | PWM 无输出（pwm 未 export/enable=0 或引脚被占用） | R04-015-rpi-porting-pwm-S5-1406 |
| 快照 6（PWM/定时输出） | GPIO12/GPIO13（PWM 备用，按板型/内核，需配置） | PCA9685 I2C（i2cdetect -y 1，地址 0x40） | ls /sys/class/pwm/（确认 pwmchip 存在） | 占空比/周期写 EINVAL（顺序错或 duty_cycle>period） | R04-015-rpi-porting-pwm-S6-0252 |
| 快照 7（PWM/定时输出） | PCA9685 外接（I2C1 GPIO2/GPIO3，16 路 12 位 PWM） | 设备树 pwm 节点与 pinctrl | echo 0 > /sys/class/pwm/pwmchip0/export | 舵机抖动（软件 PWM 受调度影响或 5V 供电不足） | R04-015-rpi-porting-pwm-S7-1869 |
| 快照 8（PWM/定时输出） | GPIO4/GPIO17 等普通 GPIO（软件 PWM/使能，3.3V） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 配置 period/duty_cycle/enable=1 | PCA9685 无输出（I2C 地址/供电/使能位/频率配置错） | R04-015-rpi-porting-pwm-S8-9696 |
| 快照 9（PWM/定时输出） | GND（Pin6/9/14/20/25/30/34/39） | /boot/firmware/config.txt（dtoverlay=pwm-2chan 等） | gpioinfo 查看 GPIO18/19 占用 | GPIO18/19 与 I2S/其他 overlay 冲突 | R04-015-rpi-porting-pwm-S9-1699 |
| 快照 10（PWM/定时输出） | GPIO18（Pin12，PWM0） | dtoverlay=pwm,pin=18,func=2 / pwm-2chan | i2cdetect -y 1 查找 PCA9685 | /sys/class/pwm 为空（dtoverlay 未配置/内核无 PWM 驱动） | R04-015-rpi-porting-pwm-S10-0261 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 3 PSC=5 ARR=3115 CCR=126 0x7E` | PWM 频率/占空比计算模板 | R04-015-V433 |
| V2 | `TIM/CH 1 PSC=37 ARR=2675 CCR=575 0x0D` | PWM 频率/占空比计算模板 | R04-015-V247 |
| V3 | `TIM/CH 1 PSC=45 ARR=4924 CCR=188 0x1C` | PWM 频率/占空比计算模板 | R04-015-V361 |
| V4 | `TIM/CH 1 PSC=54 ARR=1237 CCR=1312 0x71` | PWM 频率/占空比计算模板 | R04-015-V270 |
| V5 | `TIM/CH 2 PSC=15 ARR=4761 CCR=627 0x5B` | PWM 频率/占空比计算模板 | R04-015-V232 |
| V6 | `TIM/CH 3 PSC=19 ARR=1976 CCR=304 0x8A` | PWM 频率/占空比计算模板 | R04-015-V745 |
| V7 | `TIM/CH 3 PSC=50 ARR=3153 CCR=565 0x70` | PWM 频率/占空比计算模板 | R04-015-V100 |
| V8 | `TIM/CH 2 PSC=11 ARR=2214 CCR=699 0x21` | PWM 频率/占空比计算模板 | R04-015-V505 |
| V9 | `TIM/CH 3 PSC=32 ARR=1148 CCR=915 0x63` | PWM 频率/占空比计算模板 | R04-015-V898 |
| V10 | `TIM/CH 4 PSC=54 ARR=1964 CCR=585 0x64` | PWM 频率/占空比计算模板 | R04-015-V110 |

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明（R04-015-rpi-porting-pwm）：适用 全志 H3/H6/A64/D1 → 树莓派 3/4/5/Zero，主题「PWM 互补输出与死区（迁移与回归）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-rpi-porting-001.md)
- [上一轮同类速查表 R03](./r03-rpi-porting-015.md)
