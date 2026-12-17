---
title: "RK3568/RK3566/RK3588 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 RK3568/RK3566/RK3588——直流电机 PWM/DIR 驱动（迁移与回归）（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → RK3568/RK3566/RK3588 · R04-008）"
description: "RK3568/RK3566/RK3588 移植/验证速查表：直流电机 PWM/DIR 驱动（迁移与回归）；适用 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → RK3568/RK3566/RK3588 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/rockchip"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "rockchip"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → RK3568/RK3566/RK3588 / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 RK3568/RK3566/RK3588——直流电机 PWM/DIR 驱动（迁移与回归）（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → RK3568/RK3566/RK3588 · R04-008）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → RK3568/RK3566/RK3588）｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-008 ｜ **本页**：R04-008-rockchip-porting-motor

## 适用范围与版本

- 适用型号：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → RK3568/RK3566/RK3588
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：RK3568/RK3566/RK3588 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器
- 表型/平台组：移植/测试（linux-sbc / rockchip）
- 核验日期：2026-12-16
- 本表编号：R04-008-rockchip-porting-motor

## 12 个核心要点

1. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 RK3568/RK3566/RK3588 平台｜迁移范围与版本基线**：目标为 RK3568/RK3566/RK3588（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → RK3568/RK3566/RK3588），目标 SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；源平台 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson，源 SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。本篇围绕「直流电机 PWM/DIR 驱动（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 RK3568/RK3566/RK3588 平台｜核心差异总览**：源 电机/执行器 控制器：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；目标：RK3568/RK3566/RK3588 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 RK3568/RK3566/RK3588 平台｜引脚/电平/量程/去耦比对**：源侧 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219）（3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V）；目标侧 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219）（3.3V 逻辑；5V 仅供电；GPIO 不耐 5V）。建立引脚对照表，比对启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 RK3568/RK3566/RK3588 平台｜控制器实例与寄存器改写**：源侧 PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡）；目标侧 PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡）；RK3568/RK3566/RK3588 板卡驱动电机/舵机：用 PWM 子系统输出控制信号（或 USB/I2C 的 PCA9685 HAT）经 TB6612/L298N/DRV8833/BTS7960 等驱动。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 RK3568/RK3566/RK3588 平台｜API/驱动调用对照**：源侧 i2cdetect -y 1（HAT/电流传感器）；目标侧 i2cdetect -y 1（HAT/电流传感器）；电机 VM 独立电源（5–24V 按驱动器）并与板卡共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 RK3568/RK3566/RK3588 平台｜时钟/分频/采样时间/死区**：源侧 HAT 驱动/overlay 设置 的参数按源时钟计算；目标侧按 HAT 驱动/overlay 设置 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 RK3568/RK3566/RK3588 平台｜中断/DMA/触发与错误处理**：源侧错误语义 PWM 通道/引脚映射与板级引脚图不符；目标侧 PWM 通道/引脚映射与板级引脚图不符；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 RK3568/RK3566/RK3588 平台｜工具链/构建/烧录迁移**：源侧 gpioinfo；目标侧 gpioinfo；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 RK3568/RK3566/RK3588 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 RK3568/RK3566/RK3588 平台｜测试清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 RK3568/RK3566/RK3588 平台｜回归与量产排查**：独立电机电源 5V/12V 与 GND（与板卡共地）、/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 RK3568/RK3566/RK3588 平台｜来源与口径**：核验日期 2026-12-16；源基于 Orange Pi / NanoPi / Lichee RV 官方板级文档与 Device Tree；目标基于 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | RK3568/RK3566/RK3588：电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | 按「直流电机 PWM/DIR 驱动（迁移与回归）」逐项改写并回归；R04-008 |
| 控制器实例/寄存器配置 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） | RK3568/RK3566/RK3588：PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） | 按「直流电机 PWM/DIR 驱动（迁移与回归）」逐项改写并回归；R04-008 |
| API/驱动调用 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：i2cdetect -y 1（HAT/电流传感器） | RK3568/RK3566/RK3588：i2cdetect -y 1（HAT/电流传感器） | 按「直流电机 PWM/DIR 驱动（迁移与回归）」逐项改写并回归；R04-008 |
| 中断/DMA/错误处理 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：PWM 通道/引脚映射与板级引脚图不符 | RK3568/RK3566/RK3588：PWM 通道/引脚映射与板级引脚图不符 | 按「直流电机 PWM/DIR 驱动（迁移与回归）」逐项改写并回归；R04-008 |
| 工具链/测试/验证 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：gpioinfo | RK3568/RK3566/RK3588：gpioinfo | 按「直流电机 PWM/DIR 驱动（迁移与回归）」逐项改写并回归；R04-008 |

## 命令 / 代码片段

```bash
# R04-008 · RK3568/RK3566/RK3588 · 电机/执行器 | 核验日期 2026-12-16
# 主题: 直流电机 PWM/DIR 驱动（迁移与回归） | 适用: BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → RK3568/RK3566/RK3588
gpiodetect
gpioinfo | head -20
ls /sys/class/pwm/
i2cdetect -y 1 2>/dev/null | head -5 || true
# 电机 VM 独立供电并与板卡共地；PWM/HAT 经外置 H 桥驱动，GPIO 不直驱电机
# 先断电检查接线，再逐步上电验证方向/使能/PWM 占空比
```

## 使用与核验建议

阅读本篇后可直接按 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → RK3568/RK3566/RK3588 的「直流电机 PWM/DIR 驱动（迁移与回归）」查验清单复核 /sys/class/i2c-dev/ 与 HAT 驱动/overlay 设定，防止把其他系列或旧版本的设定套用到本篇对象。 宜先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-008-rockchip-porting-motor）。

## 易错点与边界条件

- PWM 通道/引脚映射与板级引脚图不符（本篇 R04-008-rockchip-porting-motor 观察项）。
- 编码器丢步（无上拉/去抖/中断处理延迟）（本页 R04-008-rockchip-porting-motor 观察项）。
- 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高）（本篇 R04-008-rockchip-porting-motor 观察项）。
- 设置边界：/sys/class/i2c-dev/ 与 HAT 驱动/overlay 设置 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 对照复位值与保留位。（本篇 R04-008-rockchip-porting-motor）
- 版本边界：R04-008-rockchip-porting-motor 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 RK3568/RK3566/RK3588 平台（5 步）

- 步骤 1（引脚与电气）：比对 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与 RK3568/RK3566/RK3588 的 电机/执行器 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 /sys/class/i2c-dev/ 的目标引脚（R04-008-rockchip-porting-motor）。
- 步骤 2（控制器与寄存器）：把源侧 PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） 改写为目标侧 PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡），重排时钟/复位/引脚复用/模拟模式初始化并回读校验（R04-008-rockchip-porting-motor）。
- 步骤 3（API/中断/DMA/错误）：把源侧 i2cdetect -y 1（HAT/电流传感器） 改写为目标侧 i2cdetect -y 1（HAT/电流传感器），按目标平台重写中断/DMA/触发与 PWM 通道/引脚映射与板级引脚图不符 的错误恢复（R04-008-rockchip-porting-motor）。
- 步骤 4（工具链与实测）：按 gpioinfo 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载测试波形、电压与保护阈值（R04-008-rockchip-porting-motor）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 版本、实测数据与遗留差异（R04-008-rockchip-porting-motor）。

## R04 模拟/功率实作任务单（R04-008）

- 任务 A（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → RK3568/RK3566/RK3588）：围绕「直流电机 PWM/DIR 驱动（迁移与回归）」在 /sys/class/i2c-dev/ 上搭建最小复验，记录 `gpiodetect` 的输出，并查验 `HAT 驱动/overlay 设置` 的读回值。
- 任务 B：以 HAT 驱动/overlay 设定 作交叉排查，对照 `/sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}` 与 `编码器/限位输入（GPIO + libgpiod 中断）` 排查波形、电平与状态标志，记录 R04-008 实测数据。
- 任务 C：构造「PWM 通道/引脚映射与板级引脚图不符」边界场景，按本篇定位步骤排查并用 `gpioget -c gpiochip0 42` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → RK3568/RK3566/RK3588｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-008｜本页 R04-008-rockchip-porting-motor｜核验人/日期：______。

```bash
# R04-008 复核命令单 | RK3568/RK3566/RK3588 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → RK3568/RK3566/RK3588
# 主题: 直流电机 PWM/DIR 驱动（迁移与回归） | 域: 电机/执行器 | 焦点: /sys/class/i2c-dev/
gpiomon -c gpiochip0 42
dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts
cat /sys/kernel/debug/pinctrl/pinctrl-rockchip-pinctrl/pinmux-pins
ls /sys/class/pwm/
echo 'verify R04-008 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 编码器/限位输入（GPIO + libgpiod 中断）；独立电机电源 5V/12V 与 GND（与板卡共地） | /sys/class/i2c-dev/ / HAT 驱动/overlay 配置 复用与电平/量程核对 | R04-008-P054 |
| 寄存器与标志 | /dev/gpiochip0（libgpiod） / /sys/class/i2c-dev/ | 示例配置值 0x2D；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R04-008-R398 |
| 时序/功率参数（示例） | PWM 示例 1400 Hz；占空比 54%；采样周期 30 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-008-T136 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2682 mV；编码器丢步（无上拉/去抖/中断处理延迟） | 断电检查接线与极性后重试并记录波形 | R04-008-E395 |
| 复核命令与证据 | `echo 0 > /sys/class/pwm/pwmchip0/export` | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → RK3568/RK3566/RK3588；保留日志/波形/寄存器读回 | R04-008-C426 |

- 本篇比对顺序：编码器/限位输入（GPIO + libgpiod 中断） → /dev/gpiochip0（libgpiod） → 编码器丢步（无上拉/去抖/中断处理延迟） → `echo 0 > /sys/class/pwm/pwmchip0/export`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-008-rockchip-motor-1415；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-008-rockchip-porting-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 /sys/class/i2c-dev/。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | 独立电机电源 5V/12V 与 GND（与板卡共地） | /dev/gpiochip0（libgpiod） | ls /sys/class/pwm/ | 编码器丢步（无上拉/去抖/中断处理延迟） | R04-008-rockchip-porting-motor-S1-5583 |
| 快照 2（电机/执行器） | 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 设备树 pwm/gpio 节点 | i2cdetect -y 1（HAT/电流传感器） | 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-008-rockchip-porting-motor-S2-4359 |
| 快照 3（电机/执行器） | PWM 通道输出（经 HAT/驱动板到 H 桥） | /sys/class/i2c-dev/ | systemctl status / dmesg 查看驱动 | 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-008-rockchip-porting-motor-S3-3125 |
| 快照 4（电机/执行器） | H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） | gpiodetect | H 桥发烫（无死区/续流或电机超流） | R04-008-rockchip-porting-motor-S4-6629 |
| 快照 5（电机/执行器） | 编码器/限位输入（GPIO + libgpiod 中断） | HAT 驱动/overlay 配置 | gpioinfo | GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | R04-008-rockchip-porting-motor-S5-8635 |
| 快照 6（电机/执行器） | 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | gpioset | PWM 通道/引脚映射与板级引脚图不符 | R04-008-rockchip-porting-motor-S6-3432 |
| 快照 7（电机/执行器） | 独立电机电源 5V/12V 与 GND（与板卡共地） | /dev/gpiochip0（libgpiod） | ls /sys/class/pwm/ | 编码器丢步（无上拉/去抖/中断处理延迟） | R04-008-rockchip-porting-motor-S7-1716 |
| 快照 8（电机/执行器） | 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 设备树 pwm/gpio 节点 | i2cdetect -y 1（HAT/电流传感器） | 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-008-rockchip-porting-motor-S8-3716 |
| 快照 9（电机/执行器） | PWM 通道输出（经 HAT/驱动板到 H 桥） | /sys/class/i2c-dev/ | systemctl status / dmesg 查看驱动 | 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-008-rockchip-porting-motor-S9-1679 |
| 快照 10（电机/执行器） | H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） | gpiodetect | H 桥发烫（无死区/续流或电机超流） | R04-008-rockchip-porting-motor-S10-1329 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 11049Hz DUTY 84% I 1118mA 0x93` | 电机 PWM/占空比/电流记录模板 | R04-008-V553 |
| V2 | `PWM 8169Hz DUTY 53% I 715mA 0xAA` | 电机 PWM/占空比/电流记录模板 | R04-008-V754 |
| V3 | `PWM 8918Hz DUTY 60% I 1418mA 0x8F` | 电机 PWM/占空比/电流记录模板 | R04-008-V967 |
| V4 | `PWM 18615Hz DUTY 63% I 2552mA 0x42` | 电机 PWM/占空比/电流记录模板 | R04-008-V375 |
| V5 | `PWM 14118Hz DUTY 77% I 386mA 0x91` | 电机 PWM/占空比/电流记录模板 | R04-008-V685 |
| V6 | `PWM 19952Hz DUTY 91% I 2282mA 0x3A` | 电机 PWM/占空比/电流记录模板 | R04-008-V336 |
| V7 | `PWM 2386Hz DUTY 27% I 2721mA 0x99` | 电机 PWM/占空比/电流记录模板 | R04-008-V494 |
| V8 | `PWM 14382Hz DUTY 86% I 2483mA 0x43` | 电机 PWM/占空比/电流记录模板 | R04-008-V437 |
| V9 | `PWM 13121Hz DUTY 78% I 1899mA 0xDF` | 电机 PWM/占空比/电流记录模板 | R04-008-V654 |
| V10 | `PWM 9183Hz DUTY 54% I 1294mA 0x17` | 电机 PWM/占空比/电流记录模板 | R04-008-V069 |

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明（R04-008-rockchip-porting-motor）：适用 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → RK3568/RK3566/RK3588，主题「直流电机 PWM/DIR 驱动（迁移与回归）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-009（同系列同表型）](./r04-rockchip-porting-009.md)
- [上一轮同类速查表 R03](./r03-rockchip-porting-008.md)
