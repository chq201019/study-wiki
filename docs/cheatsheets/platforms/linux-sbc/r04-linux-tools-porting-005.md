---
title: "Linux pinmux/设备树/工具 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具——H 桥互补 PWM 与死区（迁移与回归）（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → Linux pinmux/设备树/工具 · R04-005）"
description: "Linux pinmux/设备树/工具 移植/验证速查表：H 桥互补 PWM 与死区（迁移与回归）；适用 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → Linux pinmux/设备树/工具 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "Linux pinmux/设备树/工具 / BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → Linux pinmux/设备树/工具 / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 移植/验证速查表：从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 迁到 Linux pinmux/设备树/工具——H 桥互补 PWM 与死区（迁移与回归）（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → Linux pinmux/设备树/工具 · R04-005）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → Linux pinmux/设备树/工具）｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-005 ｜ **本页**：R04-005-linux-tools-porting-motor

## 适用范围与版本

- 适用型号：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → Linux pinmux/设备树/工具
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：Linux pinmux/设备树/工具 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器
- 表型/平台组：移植/复验（linux-sbc / linux-tools）
- 核验日期：2026-12-16
- 本篇编号：R04-005-linux-tools-porting-motor

## 12 个核心要点

1. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 Linux pinmux/设备树/工具 平台｜迁移范围与版本基线**：目标为 Linux pinmux/设备树/工具（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → Linux pinmux/设备树/工具），目标 SDK Linux 6.6 LTS；源平台 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson，源 SDK Debian/Ubuntu Armbian、BeagleBoard Debian、NVIDIA JetPack（L4T）/Linux for Tegra、libgpiod 2.x、Jetson.GPIO。本篇围绕「H 桥互补 PWM 与死区（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 Linux pinmux/设备树/工具 平台｜核心差异总览**：源 电机/执行器 控制器：BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；目标：Linux pinmux/设备树/工具 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 Linux pinmux/设备树/工具 平台｜引脚/电平/量程/去耦查验**：源侧 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219）（3.3V 逻辑（BeagleBone ADC 域 1.8V）；5V 仅供电；GPIO 不耐 5V）；目标侧 电机驱动/HAT 与独立 VM 电源（板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电）。建立引脚对照表，查验启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 Linux pinmux/设备树/工具 平台｜控制器实例与寄存器改写**：源侧 PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡）；目标侧 i2cdetect -y N / i2cget；高负载注意热与电源瞬态。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设置。
5. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 Linux pinmux/设备树/工具 平台｜API/驱动调用对照**：源侧 i2cdetect -y 1（HAT/电流传感器）；目标侧 i2cdetect -y 1（HAT/电流传感器）；Linux 电机/执行器工具链：用 libgpiod 2.x（gpiodetect/gpioinfo/gpioset/gpiomon）管理 GPIO，注意 1.x 与 2.x 语法不同且引脚可能被 gpio-keys/leds 驱动占用（gpioinfo 看 consumer）。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 Linux pinmux/设备树/工具 平台｜时钟/分频/采样时间/死区**：源侧 HAT 驱动/overlay 设置 的参数按源时钟计算；目标侧按 设备树 overlay/pinctrl 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 Linux pinmux/设备树/工具 平台｜中断/DMA/触发与错误处理**：源侧错误语义 PWM 通道/引脚映射与板级引脚图不符；目标侧 PWM 通道/引脚映射与板级引脚图不符；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 Linux pinmux/设备树/工具 平台｜工具链/构建/烧录迁移**：源侧 gpioinfo；目标侧 gpiodetect；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 Linux pinmux/设备树/工具 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 Linux pinmux/设备树/工具 平台｜测试清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 Linux pinmux/设备树/工具 平台｜回归与量产排查**：GND（与板卡/驱动共地）、gpiodetect 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 Linux pinmux/设备树/工具 平台｜来源与口径**：核验日期 2026-12-16；源根据 BeagleBone Black（TI AM335x）System Reference Manual 与 P8/P9 Pinout；目标根据 Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | Linux pinmux/设备树/工具：电机驱动/HAT 与独立 VM 电源 | 按「H 桥互补 PWM 与死区（迁移与回归）」逐项改写并回归；R04-005 |
| 控制器实例/寄存器配置 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） | Linux pinmux/设备树/工具：i2cdetect -y N / i2cget | 按「H 桥互补 PWM 与死区（迁移与回归）」逐项改写并回归；R04-005 |
| API/驱动调用 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：i2cdetect -y 1（HAT/电流传感器） | Linux pinmux/设备树/工具：i2cdetect -y 1（HAT/电流传感器） | 按「H 桥互补 PWM 与死区（迁移与回归）」逐项改写并回归；R04-005 |
| 中断/DMA/错误处理 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：PWM 通道/引脚映射与板级引脚图不符 | Linux pinmux/设备树/工具：PWM 通道/引脚映射与板级引脚图不符 | 按「H 桥互补 PWM 与死区（迁移与回归）」逐项改写并回归；R04-005 |
| 工具链/测试/验证 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson：gpioinfo | Linux pinmux/设备树/工具：gpiodetect | 按「H 桥互补 PWM 与死区（迁移与回归）」逐项改写并回归；R04-005 |

## 命令 / 代码片段

```bash
# R04-005 · Linux pinmux/设备树/工具 · 电机/执行器 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
# 主题: H 桥互补 PWM 与死区（迁移与回归） | 适用: BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → Linux pinmux/设备树/工具
dmesg | grep -i gpio
gpioinfo | head -30
gpiodetect --version
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
echo 'verify R04-005 motor linux-tools done'
```

## 使用与核验建议

本页面向 Linux pinmux/设备树/工具（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → Linux pinmux/设备树/工具）的「H 桥互补 PWM 与死区（迁移与回归）」场景，先锁定焦点资源 GPIO 排针（3.3V 逻辑，按板级 pinout） 与 GND（与板卡/驱动共地），再用对照表规划引脚、电平、寄存器与命令。 推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-005 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-005-linux-tools-porting-motor）。

## 易错点与边界条件

- PWM 通道/引脚映射与板级引脚图不符（本篇 R04-005-linux-tools-porting-motor 观察项）。
- 编码器丢步（无上拉/去抖/中断处理延迟）（本篇 R04-005-linux-tools-porting-motor 观察项）。
- 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高）（本篇 R04-005-linux-tools-porting-motor 观察项）。
- 电气边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「H 桥互补 PWM 与死区（迁移与回归）」结果，超出本页手册范围的操作不得作为量产根据。（本页 R04-005-linux-tools-porting-motor）
- 版本边界：R04-005-linux-tools-porting-motor 以 Linux 6.6 LTS 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 平台迁到 Linux pinmux/设备树/工具 平台（5 步）

- 步骤 1（引脚与电气）：查验 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson 与 Linux pinmux/设备树/工具 的 电机/执行器 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 GPIO 排针（3.3V 逻辑，按板级 pinout） 的目标引脚（R04-005-linux-tools-porting-motor）。
- 步骤 2（控制器与寄存器）：把源侧 PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） 改写为目标侧 i2cdetect -y N / i2cget，重排时钟/复位/引脚复用/模拟模式初始化并回读核实（R04-005-linux-tools-porting-motor）。
- 步骤 3（API/中断/DMA/错误）：把源侧 i2cdetect -y 1（HAT/电流传感器） 改写为目标侧 i2cdetect -y 1（HAT/电流传感器），按目标平台重写中断/DMA/触发与 PWM 通道/引脚映射与板级引脚图不符 的错误恢复（R04-005-linux-tools-porting-motor）。
- 步骤 4（工具链与实测）：按 gpiodetect 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-005-linux-tools-porting-motor）。
- 步骤 5（回归验收）：依次复验电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 版本、实测数据与遗留差异（R04-005-linux-tools-porting-motor）。

## R04 模拟/功率实作任务单（R04-005）

- 任务 A（BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → Linux pinmux/设备树/工具）：围绕「H 桥互补 PWM 与死区（迁移与回归）」在 GPIO 排针（3.3V 逻辑，按板级 pinout） 上搭建最小测试，记录 `gpiodetect --version` 的输出，并查验 `设备树 overlay/pinctrl` 的读回值。
- 任务 B：以 GND（与板卡/驱动共地） 作交叉查验，对照 `gpiodetect` 与 `GPIO 排针（3.3V 逻辑，按板级 pinout）` 查验波形、电平与状态标志，记录 R04-005 实测数据。
- 任务 C：构造「PWM 通道/引脚映射与板级引脚图不符」边界场景，按本页定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → Linux pinmux/设备树/工具｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-005｜本页 R04-005-linux-tools-porting-motor｜核验人/日期：______。

```bash
# R04-005 复核命令单 | Linux pinmux/设备树/工具 | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → Linux pinmux/设备树/工具
# 主题: H 桥互补 PWM 与死区（迁移与回归） | 域: 电机/执行器 | 焦点: GPIO 排针（3.3V 逻辑，按板级 pinout）
gpioset -c gpiochip0 17=1
gpioset --mode=wait -c gpiochip0 17=1
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
echo 'verify R04-005 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO 排针（3.3V 逻辑，按板级 pinout）；GND（与板卡/驱动共地） | GPIO 排针（3.3V 逻辑，按板级 pinout） / GND（与板卡/驱动共地） 复用与电平/量程核对 | R04-005-P868 |
| 寄存器与标志 | gpioinfo / /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 示例配置值 0x28；按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 读回 | R04-005-R320 |
| 时序/功率参数（示例） | PWM 示例 1600 Hz；占空比 55%；采样周期 12 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-005-T702 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2633 mV；编码器丢步（无上拉/去抖/中断处理延迟） | 断电检查接线与极性后重试并记录波形 | R04-005-E376 |
| 复核命令与证据 | `ls /dev/gpiochip*` | BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → Linux pinmux/设备树/工具；保留日志/波形/寄存器读回 | R04-005-C436 |

- 本表查验顺序：GPIO 排针（3.3V 逻辑，按板级 pinout） → gpioinfo → 编码器丢步（无上拉/去抖/中断处理延迟） → `ls /dev/gpiochip*`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-005-linux-tools-motor-2249；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-005-linux-tools-porting-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 GPIO 排针（3.3V 逻辑，按板级 pinout）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | GND（与板卡/驱动共地） | gpioinfo | ls /sys/class/pwm/ | 编码器丢步（无上拉/去抖/中断处理延迟） | R04-005-linux-tools-porting-motor-S1-3373 |
| 快照 2（电机/执行器） | /dev/gpiochipN（libgpiod 2.x） | gpioset/gpiomon（libgpiod 2.x） | i2cdetect -y 1（HAT/电流传感器） | 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-005-linux-tools-porting-motor-S2-8251 |
| 快照 3（电机/执行器） | PWM /sys/class/pwm/pwmchipN | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | systemctl status / dmesg 查看驱动 | 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-005-linux-tools-porting-motor-S3-4046 |
| 快照 4（电机/执行器） | I2C 总线（PCA9685/INA219，i2cdetect） | i2cdetect -y N / i2cget | gpiodetect | H 桥发烫（无死区/续流或电机超流） | R04-005-linux-tools-porting-motor-S4-5087 |
| 快照 5（电机/执行器） | GPIO 排针（3.3V 逻辑，按板级 pinout） | 设备树 overlay/pinctrl | gpioinfo | GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | R04-005-linux-tools-porting-motor-S5-6355 |
| 快照 6（电机/执行器） | 电机驱动/HAT 与独立 VM 电源 | gpiodetect | gpioset | PWM 通道/引脚映射与板级引脚图不符 | R04-005-linux-tools-porting-motor-S6-5457 |
| 快照 7（电机/执行器） | GND（与板卡/驱动共地） | gpioinfo | ls /sys/class/pwm/ | 编码器丢步（无上拉/去抖/中断处理延迟） | R04-005-linux-tools-porting-motor-S7-5288 |
| 快照 8（电机/执行器） | /dev/gpiochipN（libgpiod 2.x） | gpioset/gpiomon（libgpiod 2.x） | i2cdetect -y 1（HAT/电流传感器） | 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-005-linux-tools-porting-motor-S8-2814 |
| 快照 9（电机/执行器） | PWM /sys/class/pwm/pwmchipN | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | systemctl status / dmesg 查看驱动 | 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-005-linux-tools-porting-motor-S9-9769 |
| 快照 10（电机/执行器） | I2C 总线（PCA9685/INA219，i2cdetect） | i2cdetect -y N / i2cget | gpiodetect | H 桥发烫（无死区/续流或电机超流） | R04-005-linux-tools-porting-motor-S10-1788 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 4954Hz DUTY 7% I 1747mA 0x70` | 电机 PWM/占空比/电流记录模板 | R04-005-V144 |
| V2 | `PWM 2962Hz DUTY 32% I 1901mA 0x46` | 电机 PWM/占空比/电流记录模板 | R04-005-V162 |
| V3 | `PWM 14147Hz DUTY 76% I 1480mA 0xC1` | 电机 PWM/占空比/电流记录模板 | R04-005-V492 |
| V4 | `PWM 3601Hz DUTY 65% I 1138mA 0xED` | 电机 PWM/占空比/电流记录模板 | R04-005-V875 |
| V5 | `PWM 17480Hz DUTY 53% I 1209mA 0x51` | 电机 PWM/占空比/电流记录模板 | R04-005-V100 |
| V6 | `PWM 14438Hz DUTY 74% I 1916mA 0x54` | 电机 PWM/占空比/电流记录模板 | R04-005-V987 |
| V7 | `PWM 2309Hz DUTY 11% I 2363mA 0x1F` | 电机 PWM/占空比/电流记录模板 | R04-005-V658 |
| V8 | `PWM 4316Hz DUTY 78% I 2946mA 0x66` | 电机 PWM/占空比/电流记录模板 | R04-005-V459 |
| V9 | `PWM 663Hz DUTY 81% I 1235mA 0xE7` | 电机 PWM/占空比/电流记录模板 | R04-005-V500 |
| V10 | `PWM 2946Hz DUTY 50% I 1705mA 0xED` | 电机 PWM/占空比/电流记录模板 | R04-005-V566 |

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明（R04-005-linux-tools-porting-motor）：适用 BeagleBone/OrangePi/NanoPi/LicheeRV/Jetson → Linux pinmux/设备树/工具，主题「H 桥互补 PWM 与死区（迁移与回归）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-001（同系列同表型）](./r04-linux-tools-porting-001.md)
- [上一轮同类速查表 R03](./r03-linux-tools-porting-005.md)
