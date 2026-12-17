---
title: "Linux pinmux/设备树/工具 移植/验证速查表：从 STM32F4 迁到 Linux pinmux/设备树/工具——直流电机 PWM/DIR 驱动（迁移与回归）（STM32F4 → Linux pinmux/设备树/工具 · R04-004）"
description: "Linux pinmux/设备树/工具 移植/验证速查表：直流电机 PWM/DIR 驱动（迁移与回归）；适用 STM32F4 → Linux pinmux/设备树/工具 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/linux-tools"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "linux-tools"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / STM32F4 → Linux pinmux/设备树/工具 / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 移植/验证速查表：从 STM32F4 迁到 Linux pinmux/设备树/工具——直流电机 PWM/DIR 驱动（迁移与回归）（STM32F4 → Linux pinmux/设备树/工具 · R04-004）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：STM32F4 → Linux pinmux/设备树/工具）｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-004 ｜ **本页**：R04-004-linux-tools-porting-motor

## 适用范围与版本

- 适用型号：STM32F4 → Linux pinmux/设备树/工具
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：Linux pinmux/设备树/工具 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器
- 表型/平台组：移植/复验（linux-sbc / linux-tools）
- 核验日期：2026-12-16
- 本篇编号：R04-004-linux-tools-porting-motor

## 12 个核心要点

1. **从 STM32F4 平台迁到 Linux pinmux/设备树/工具 平台｜迁移范围与版本基线**：目标为 Linux pinmux/设备树/工具（STM32F4 → Linux pinmux/设备树/工具），目标 SDK Linux 6.6 LTS；源平台 STM32F4，源 SDK STM32CubeF4 v1.28.x。本篇围绕「直流电机 PWM/DIR 驱动（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F4 平台迁到 Linux pinmux/设备树/工具 平台｜核心差异总览**：源 电机/执行器 控制器：STM32F4 电机/执行器驱动：高级/通用定时器 PWM、死区刹车、编码器与 ADC 电流采样；目标：Linux pinmux/设备树/工具 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 STM32F4 平台迁到 Linux pinmux/设备树/工具 平台｜引脚/电平/量程/去耦查验**：源侧 PB12–PB15（TIM1 互补/刹车输入）（3.3 V（FT 引脚耐 5 V，以相应 DS 表为准））；目标侧 GND（与板卡/驱动共地）（板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电）。建立引脚对照表，查验启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 STM32F4 平台迁到 Linux pinmux/设备树/工具 平台｜控制器实例与寄存器改写**：源侧 GPIO 复用/AF 选择寄存器（按系列）；目标侧 设备树 overlay/pinctrl；GPIO 不可直驱电机/继电器。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 STM32F4 平台迁到 Linux pinmux/设备树/工具 平台｜API/驱动调用对照**：源侧 __HAL_TIM_SET_COMPARE()；目标侧 systemctl status / dmesg 查看驱动；编码器/限位用 gpiomon/后台线程并有去抖。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 STM32F4 平台迁到 Linux pinmux/设备树/工具 平台｜时钟/分频/采样时间/死区**：源侧 TIM1_CR1 的参数按源时钟计算；目标侧按 gpiodetect 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 STM32F4 平台迁到 Linux pinmux/设备树/工具 平台｜中断/DMA/触发与错误处理**：源侧错误语义 电机启动 Brownout/复位（供电去耦不足或电流超限）；目标侧 编码器丢步（无上拉/去抖/中断处理延迟）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 STM32F4 平台迁到 Linux pinmux/设备树/工具 平台｜工具链/构建/烧录迁移**：源侧 openocd -f interface/stlink.cfg -f target/stm32f4x.cfg；目标侧 gpioinfo；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 STM32F4 平台迁到 Linux pinmux/设备树/工具 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 STM32F4 平台迁到 Linux pinmux/设备树/工具 平台｜测试清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 STM32F4 平台迁到 Linux pinmux/设备树/工具 平台｜回归与量产复核**：/dev/gpiochipN（libgpiod 2.x）、gpioinfo 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 STM32F4 平台迁到 Linux pinmux/设备树/工具 平台｜来源与口径**：核验日期 2026-12-16；源依据 ST STM32F4 系列 Errata（2026-12 核验）；目标依据 Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | STM32F4：PB12–PB15（TIM1 互补/刹车输入） | Linux pinmux/设备树/工具：GND（与板卡/驱动共地） | 按「直流电机 PWM/DIR 驱动（迁移与回归）」逐项改写并回归；R04-004 |
| 控制器实例/寄存器配置 | STM32F4：GPIO 复用/AF 选择寄存器（按系列） | Linux pinmux/设备树/工具：设备树 overlay/pinctrl | 按「直流电机 PWM/DIR 驱动（迁移与回归）」逐项改写并回归；R04-004 |
| API/驱动调用 | STM32F4：__HAL_TIM_SET_COMPARE() | Linux pinmux/设备树/工具：systemctl status / dmesg 查看驱动 | 按「直流电机 PWM/DIR 驱动（迁移与回归）」逐项改写并回归；R04-004 |
| 中断/DMA/错误处理 | STM32F4：电机启动 Brownout/复位（供电去耦不足或电流超限） | Linux pinmux/设备树/工具：编码器丢步（无上拉/去抖/中断处理延迟） | 按「直流电机 PWM/DIR 驱动（迁移与回归）」逐项改写并回归；R04-004 |
| 工具链/测试/验证 | STM32F4：openocd -f interface/stlink.cfg -f target/stm32f4x.cfg | Linux pinmux/设备树/工具：gpioinfo | 按「直流电机 PWM/DIR 驱动（迁移与回归）」逐项改写并回归；R04-004 |

## 命令 / 代码片段

```bash
# R04-004 · Linux pinmux/设备树/工具 · 电机/执行器 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
# 主题: 直流电机 PWM/DIR 驱动（迁移与回归） | 适用: STM32F4 → Linux pinmux/设备树/工具
fdtdump board.dtb
cat /proc/interrupts
dmesg | grep -i gpio
gpioinfo | head -30
gpiodetect --version
gpiodetect
echo 'verify R04-004 motor linux-tools done'
```

## 使用与核验建议

围绕 Linux pinmux/设备树/工具 的「直流电机 PWM/DIR 驱动（迁移与回归）」，先在实板或仿真中复验 i2cdetect -y N / i2cget，再对照 /dev/gpiochipN（libgpiod 2.x） 与下方表格完成设置复核。 宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-004 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-004-linux-tools-porting-motor）。

## 易错点与边界条件

- 编码器丢步（无上拉/去抖/中断处理延迟）（本篇 R04-004-linux-tools-porting-motor 观察项）。
- 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高）（本篇 R04-004-linux-tools-porting-motor 观察项）。
- 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降）（本篇 R04-004-linux-tools-porting-motor 观察项）。
- 复现边界：R04-004 的结论以 Linux 6.6 LTS 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本页 R04-004-linux-tools-porting-motor）
- 版本边界：R04-004-linux-tools-porting-motor 以 Linux 6.6 LTS 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F4 平台迁到 Linux pinmux/设备树/工具 平台（5 步）

- 步骤 1（引脚与电气）：复核 STM32F4 与 Linux pinmux/设备树/工具 的 电机/执行器 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 i2cdetect -y N / i2cget 的目标引脚（R04-004-linux-tools-porting-motor）。
- 步骤 2（控制器与寄存器）：把源侧 GPIO 复用/AF 选择寄存器（按系列） 改写为目标侧 设备树 overlay/pinctrl，重排时钟/复位/引脚复用/模拟模式初始化并回读核实（R04-004-linux-tools-porting-motor）。
- 步骤 3（API/中断/DMA/错误）：把源侧 __HAL_TIM_SET_COMPARE() 改写为目标侧 systemctl status / dmesg 查看驱动，按目标平台重写中断/DMA/触发与 编码器丢步（无上拉/去抖/中断处理延迟） 的错误恢复（R04-004-linux-tools-porting-motor）。
- 步骤 4（工具链与实测）：按 gpioinfo 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-004-linux-tools-porting-motor）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 版本、实测数据与遗留差异（R04-004-linux-tools-porting-motor）。

## R04 模拟/功率实作任务单（R04-004）

- 任务 A（STM32F4 → Linux pinmux/设备树/工具）：围绕「直流电机 PWM/DIR 驱动（迁移与回归）」在 i2cdetect -y N / i2cget 上搭建最小测试，记录 `gpiodetect` 的输出，并复核 `gpiodetect` 的读回值。
- 任务 B：以 /dev/gpiochipN（libgpiod 2.x） 作交叉排查，对照 `gpioinfo` 与 `电机驱动/HAT 与独立 VM 电源` 排查波形、电平与状态标志，记录 R04-004 实测数据。
- 任务 C：构造「编码器丢步（无上拉/去抖/中断处理延迟）」边界场景，按本页定位步骤排查并用 `gpioget -c gpiochip0 17` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F4 → Linux pinmux/设备树/工具｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-004｜本页 R04-004-linux-tools-porting-motor｜核验人/日期：______。

```bash
# R04-004 复核命令单 | Linux pinmux/设备树/工具 | STM32F4 → Linux pinmux/设备树/工具
# 主题: 直流电机 PWM/DIR 驱动（迁移与回归） | 域: 电机/执行器 | 焦点: i2cdetect -y N / i2cget
gpioset --mode=wait -c gpiochip0 17=1
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
ls /dev/gpiochip*
echo 'verify R04-004 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 电机驱动/HAT 与独立 VM 电源；/dev/gpiochipN（libgpiod 2.x） | i2cdetect -y N / i2cget / /dev/gpiochipN（libgpiod 2.x） 复用与电平/量程核对 | R04-004-P855 |
| 寄存器与标志 | gpioset/gpiomon（libgpiod 2.x） / i2cdetect -y N / i2cget | 示例配置值 0x54；按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 读回 | R04-004-R891 |
| 时序/功率参数（示例） | PWM 示例 150 Hz；占空比 54%；采样周期 26 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-004-T424 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3396 mV；电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | 断电检查接线与极性后重试并记录波形 | R04-004-E027 |
| 复核命令与证据 | `gpioinfo / head -30` | STM32F4 → Linux pinmux/设备树/工具；保留日志/波形/寄存器读回 | R04-004-C995 |

- 本篇比对顺序：电机驱动/HAT 与独立 VM 电源 → gpioset/gpiomon（libgpiod 2.x） → 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） → `gpioinfo / head -30`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-004-linux-tools-motor-2955；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-004-linux-tools-porting-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 i2cdetect -y N / i2cget。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | /dev/gpiochipN（libgpiod 2.x） | gpioset/gpiomon（libgpiod 2.x） | i2cdetect -y 1（HAT/电流传感器） | 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-004-linux-tools-porting-motor-S1-3831 |
| 快照 2（电机/执行器） | PWM /sys/class/pwm/pwmchipN | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | systemctl status / dmesg 查看驱动 | 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-004-linux-tools-porting-motor-S2-0576 |
| 快照 3（电机/执行器） | I2C 总线（PCA9685/INA219，i2cdetect） | i2cdetect -y N / i2cget | gpiodetect | H 桥发烫（无死区/续流或电机超流） | R04-004-linux-tools-porting-motor-S3-0294 |
| 快照 4（电机/执行器） | GPIO 排针（3.3V 逻辑，按板级 pinout） | 设备树 overlay/pinctrl | gpioinfo | GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | R04-004-linux-tools-porting-motor-S4-9311 |
| 快照 5（电机/执行器） | 电机驱动/HAT 与独立 VM 电源 | gpiodetect | gpioset | PWM 通道/引脚映射与板级引脚图不符 | R04-004-linux-tools-porting-motor-S5-5711 |
| 快照 6（电机/执行器） | GND（与板卡/驱动共地） | gpioinfo | ls /sys/class/pwm/ | 编码器丢步（无上拉/去抖/中断处理延迟） | R04-004-linux-tools-porting-motor-S6-7458 |
| 快照 7（电机/执行器） | /dev/gpiochipN（libgpiod 2.x） | gpioset/gpiomon（libgpiod 2.x） | i2cdetect -y 1（HAT/电流传感器） | 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-004-linux-tools-porting-motor-S7-3393 |
| 快照 8（电机/执行器） | PWM /sys/class/pwm/pwmchipN | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | systemctl status / dmesg 查看驱动 | 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-004-linux-tools-porting-motor-S8-2229 |
| 快照 9（电机/执行器） | I2C 总线（PCA9685/INA219，i2cdetect） | i2cdetect -y N / i2cget | gpiodetect | H 桥发烫（无死区/续流或电机超流） | R04-004-linux-tools-porting-motor-S9-9668 |
| 快照 10（电机/执行器） | GPIO 排针（3.3V 逻辑，按板级 pinout） | 设备树 overlay/pinctrl | gpioinfo | GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | R04-004-linux-tools-porting-motor-S10-4840 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 3165Hz DUTY 63% I 343mA 0x1C` | 电机 PWM/占空比/电流记录模板 | R04-004-V145 |
| V2 | `PWM 9828Hz DUTY 8% I 1958mA 0xC7` | 电机 PWM/占空比/电流记录模板 | R04-004-V452 |
| V3 | `PWM 7943Hz DUTY 83% I 728mA 0xA1` | 电机 PWM/占空比/电流记录模板 | R04-004-V763 |
| V4 | `PWM 4658Hz DUTY 13% I 1239mA 0xE8` | 电机 PWM/占空比/电流记录模板 | R04-004-V774 |
| V5 | `PWM 10528Hz DUTY 74% I 2428mA 0xEF` | 电机 PWM/占空比/电流记录模板 | R04-004-V260 |
| V6 | `PWM 7439Hz DUTY 63% I 1414mA 0x69` | 电机 PWM/占空比/电流记录模板 | R04-004-V696 |
| V7 | `PWM 4428Hz DUTY 49% I 887mA 0xFF` | 电机 PWM/占空比/电流记录模板 | R04-004-V195 |
| V8 | `PWM 12514Hz DUTY 92% I 2014mA 0x5A` | 电机 PWM/占空比/电流记录模板 | R04-004-V939 |
| V9 | `PWM 6587Hz DUTY 29% I 725mA 0xB2` | 电机 PWM/占空比/电流记录模板 | R04-004-V458 |
| V10 | `PWM 914Hz DUTY 60% I 1574mA 0x96` | 电机 PWM/占空比/电流记录模板 | R04-004-V119 |

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明（R04-004-linux-tools-porting-motor）：适用 STM32F4 → Linux pinmux/设备树/工具，主题「直流电机 PWM/DIR 驱动（迁移与回归）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-005（同系列同表型）](./r04-linux-tools-porting-005.md)
- [上一轮同类速查表 R03](./r03-linux-tools-porting-004.md)
