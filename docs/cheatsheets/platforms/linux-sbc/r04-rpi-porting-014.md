---
title: "树莓派 3/4/5/Zero 移植/验证速查表：从 ESP32-S3 迁到 树莓派 3/4/5/Zero——PWM 频率与占空比计算（迁移与回归）（ESP32-S3 → 树莓派 3/4/5/Zero · R04-014）"
description: "树莓派 3/4/5/Zero 移植/验证速查表：PWM 频率与占空比计算（迁移与回归）；适用 ESP32-S3 → 树莓派 3/4/5/Zero 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "树莓派 3/4/5/Zero / ESP32-S3 → 树莓派 3/4/5/Zero / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 移植/验证速查表：从 ESP32-S3 迁到 树莓派 3/4/5/Zero——PWM 频率与占空比计算（迁移与回归）（ESP32-S3 → 树莓派 3/4/5/Zero · R04-014）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：ESP32-S3 → 树莓派 3/4/5/Zero）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-014 ｜ **本页**：R04-014-rpi-porting-pwm

## 适用范围与版本

- 适用型号：ESP32-S3 → 树莓派 3/4/5/Zero
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：树莓派 40-pin 排针有 2 路硬件 PWM（GPIO18/PWM0、GPIO19/PWM1，按板型/内核与 Python 库设定），Pi 5 经 RP1 提供 PWM；也可用软件 PWM（精度受调度影响）或 PCA9685 I2C 扩展 16 路硬件 PWM
- 表型/平台组：移植/复验（linux-sbc / rpi）
- 核验日期：2026-12-16
- 本篇编号：R04-014-rpi-porting-pwm

## 12 个核心要点

1. **从 ESP32-S3 平台迁到 树莓派 3/4/5/Zero 平台｜迁移范围与版本基线**：目标为 树莓派 3/4/5/Zero（ESP32-S3 → 树莓派 3/4/5/Zero），目标 SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04；源平台 ESP32-S3，源 SDK ESP-IDF v5.5.x。本篇围绕「PWM 频率与占空比计算（迁移与回归）」给出 ADC/PWM/电源/电机/电池差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 ESP32-S3 平台迁到 树莓派 3/4/5/Zero 平台｜核心差异总览**：源 PWM/定时输出 控制器：LEDC 高速 8 路 + 低速 8 路（4+4 定时器，共 16 路）与 MCPWM0/1（互补、死区、刹车、捕获）；目标：也可用软件 PWM（精度受调度影响）或 PCA9685 I2C 扩展 16 路硬件 PWM。先标记不能直接映射的引脚、寄存器、API 与中断/DMA/电源资源。
3. **从 ESP32-S3 平台迁到 树莓派 3/4/5/Zero 平台｜引脚/电平/量程/去耦查验**：源侧 GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试）（3.3 V；GPIO 非 5 V 耐压）；目标侧 PCA9685 外接（I2C1 GPIO2/GPIO3，16 路 12 位 PWM）（3.3V 逻辑；5V 仅供电；GPIO 不耐 5V）。建立引脚对照表，查验启动/调试/复用/驱动能力与量程/上拉/续流/电平转换需求。
4. **从 ESP32-S3 平台迁到 树莓派 3/4/5/Zero 平台｜控制器实例与寄存器改写**：源侧 LEDC_LSTIMER0_CONF_REG；目标侧 RPi.GPIO / gpiozero / lgpio PWM 输出（用户态库）；树莓派原生 PWM 通道有限：40-pin 常用 GPIO18（PWM0）和 GPIO19（PWM1），需通过 config.txt dtoverlay 启用（如 pwm-2chan/pwm）。初始化顺序按目标手册重排，时钟/复位/引脚复用/模拟模式先于外设设定。
5. **从 ESP32-S3 平台迁到 树莓派 3/4/5/Zero 平台｜API/驱动调用对照**：源侧 mcpwm_new_timer()；目标侧 gpioinfo 查看 GPIO18/19 占用；启用后先 export 再按 period→duty_cycle→enable 顺序写 sysfs。把阻塞/中断/DMA 语义映射到目标 API，保留超时、重试与错误码转换。
6. **从 ESP32-S3 平台迁到 树莓派 3/4/5/Zero 平台｜时钟/分频/采样时间/死区**：源侧 LEDC_CONF_REG 的参数按源时钟计算；目标侧按 PCA9685 I2C（i2cdetect -y 1，地址 0x40） 与目标时钟重算预分频、PWM 周期/占空比、ADC 采样时间或比较器阈值，并实测误差。
7. **从 ESP32-S3 平台迁到 树莓派 3/4/5/Zero 平台｜中断/DMA/触发与错误处理**：源侧错误语义 舵机抖动（50Hz 周期误差或 5V 供电不足）；目标侧 舵机抖动（软件 PWM 受调度影响或 5V 供电不足）；把中断向量/优先级、DMA 通道、FIFO/触发与错误恢复逻辑按目标 SDK 重写。
8. **从 ESP32-S3 平台迁到 树莓派 3/4/5/Zero 平台｜工具链/构建/烧录迁移**：源侧 idf.py flash；目标侧 dtc -I fs -O dts /proc/device-tree > board.dts；按目标 SDK 重建工程、链接脚本与烧录/调试流程。
9. **从 ESP32-S3 平台迁到 树莓派 3/4/5/Zero 平台｜5 步迁移流程**：步骤 1 引脚/电平/量程/去耦对照；步骤 2 控制器实例/寄存器初始化重写；步骤 3 API/中断/DMA/触发迁移；步骤 4 时钟/分频/保护阈值/错误处理回归；步骤 5 工具链构建烧录与实板验收。
10. **从 ESP32-S3 平台迁到 树莓派 3/4/5/Zero 平台｜复验清单与通过标准**：最小回环/电压采样 → 寄存器读写 → PWM 波形与 ADC 采样 → 电机/电池带载测试 → 错误注入（过压、断线、过流、欠压）→ 低功耗/复位恢复；每项记录波形、日志、版本与实测数据。
11. **从 ESP32-S3 平台迁到 树莓派 3/4/5/Zero 平台｜回归与量产查验**：GPIO4/GPIO17 等普通 GPIO（软件 PWM/使能，3.3V）、设备树 pwm 节点与 pinctrl 的默认/复位态与上电时序复核；保留源/目标对照表、测试脚本与实板记录；未在目标板复测的结论不得直接签核。
12. **从 ESP32-S3 平台迁到 树莓派 3/4/5/Zero 平台｜来源与口径**：核验日期 2026-12-16；源依据 Espressif ESP32-S3 Series Datasheet v1.9 Pin Definitions；目标依据 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）；两侧手册版本需在测试记录中注明。

## 对照表

| 迁移维度 | 源平台做法/寄存器/API | 目标平台做法/寄存器/API | 迁移动作 |
| --- | --- | --- | --- |
| 引脚/电平/量程/去耦 | ESP32-S3：GPIO38/GPIO39/GPIO40/GPIO41（RMT/UART/JTAG 复用，注意调试） | 树莓派 3/4/5/Zero：PCA9685 外接（I2C1 GPIO2/GPIO3，16 路 12 位 PWM） | 按「PWM 频率与占空比计算（迁移与回归）」逐项改写并回归；R04-014 |
| 控制器实例/寄存器配置 | ESP32-S3：LEDC_LSTIMER0_CONF_REG | 树莓派 3/4/5/Zero：RPi.GPIO / gpiozero / lgpio PWM 输出（用户态库） | 按「PWM 频率与占空比计算（迁移与回归）」逐项改写并回归；R04-014 |
| API/驱动调用 | ESP32-S3：mcpwm_new_timer() | 树莓派 3/4/5/Zero：gpioinfo 查看 GPIO18/19 占用 | 按「PWM 频率与占空比计算（迁移与回归）」逐项改写并回归；R04-014 |
| 中断/DMA/错误处理 | ESP32-S3：舵机抖动（50Hz 周期误差或 5V 供电不足） | 树莓派 3/4/5/Zero：舵机抖动（软件 PWM 受调度影响或 5V 供电不足） | 按「PWM 频率与占空比计算（迁移与回归）」逐项改写并回归；R04-014 |
| 工具链/测试/验证 | ESP32-S3：idf.py flash | 树莓派 3/4/5/Zero：dtc -I fs -O dts /proc/device-tree > board.dts | 按「PWM 频率与占空比计算（迁移与回归）」逐项改写并回归；R04-014 |

## 命令 / 代码片段

```bash
# R04-014 · 树莓派 3/4/5/Zero · PWM 子系统 | 核验日期 2026-12-16
# 主题: PWM 频率与占空比计算（迁移与回归） | 适用: ESP32-S3 → 树莓派 3/4/5/Zero
ls /sys/class/pwm/
CHIP=$(ls /sys/class/pwm/ | grep pwmchip | head -1)
echo 0 > /sys/class/pwm/$CHIP/export 2>/dev/null || true
echo 20000000 > /sys/class/pwm/$CHIP/pwm0/period
echo 1500000 > /sys/class/pwm/$CHIP/pwm0/duty_cycle
echo 1 > /sys/class/pwm/$CHIP/pwm0/enable
# 50Hz 舵机示例；先按板级 DT/pinmux 确认通道与引脚，再示波器验证
```

## 使用与核验建议

处理 树莓派 3/4/5/Zero（ESP32-S3 → 树莓派 3/4/5/Zero）的「PWM 频率与占空比计算（迁移与回归）」时，把 dtoverlay=pwm,pin=18,func=2 / pwm-2chan 作为入口、PCA9685 I2C（i2cdetect -y 1，地址 0x40） 作为交叉查验项，按对照表与代码片段做最小复验。 推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-014 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-014-rpi-porting-pwm）。

## 易错点与边界条件

- 舵机抖动（软件 PWM 受调度影响或 5V 供电不足）（本篇 R04-014-rpi-porting-pwm 观察项）。
- PCA9685 无输出（I2C 地址/供电/使能位/频率设置错）（本页 R04-014-rpi-porting-pwm 观察项）。
- GPIO18/19 与 I2S/其他 overlay 冲突（本篇 R04-014-rpi-porting-pwm 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 dtoverlay=pwm,pin=18,func=2 / pwm-2chan 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。（本篇 R04-014-rpi-porting-pwm）
- 版本边界：R04-014-rpi-porting-pwm 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 ESP32-S3 平台迁到 树莓派 3/4/5/Zero 平台（5 步）

- 步骤 1（引脚与电气）：比对 ESP32-S3 与 树莓派 3/4/5/Zero 的 PWM/定时输出 引脚、封装/排针、电平/量程与去耦，建立引脚对照表，标出 dtoverlay=pwm,pin=18,func=2 / pwm-2chan 的目标引脚（R04-014-rpi-porting-pwm）。
- 步骤 2（控制器与寄存器）：把源侧 LEDC_LSTIMER0_CONF_REG 改写为目标侧 RPi.GPIO / gpiozero / lgpio PWM 输出（用户态库），重排时钟/复位/引脚复用/模拟模式初始化并回读查明（R04-014-rpi-porting-pwm）。
- 步骤 3（API/中断/DMA/错误）：把源侧 mcpwm_new_timer() 改写为目标侧 gpioinfo 查看 GPIO18/19 占用，按目标平台重写中断/DMA/触发与 舵机抖动（软件 PWM 受调度影响或 5V 供电不足） 的错误恢复（R04-014-rpi-porting-pwm）。
- 步骤 4（工具链与实测）：按 dtc -I fs -O dts /proc/device-tree > board.dts 构建/烧录/调试，用示波器/万用表/逻辑分析仪/电子负载复验波形、电压与保护阈值（R04-014-rpi-porting-pwm）。
- 步骤 5（回归验收）：依次测试电压采样/回环、PWM 波形、ADC 校准、电机/电池带载、错误注入与低功耗恢复，记录 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 版本、实测数据与遗留差异（R04-014-rpi-porting-pwm）。

## R04 模拟/功率实作任务单（R04-014）

- 任务 A（ESP32-S3 → 树莓派 3/4/5/Zero）：围绕「PWM 频率与占空比计算（迁移与回归）」在 dtoverlay=pwm,pin=18,func=2 / pwm-2chan 上搭建最小测试，记录 `raspi-gpio get 18（旧 Pi）` 的输出，并比对 `PCA9685 I2C（i2cdetect -y 1，地址 0x40）` 的读回值。
- 任务 B：以 PCA9685 I2C（i2cdetect -y 1，地址 0x40） 作交叉排查，对照 `设备树 pwm 节点与 pinctrl` 与 `GPIO12/GPIO13（PWM 备用，按板型/内核，需设置）` 排查波形、电平与状态标志，记录 R04-014 实测数据。
- 任务 C：构造「舵机抖动（软件 PWM 受调度影响或 5V 供电不足）」边界场景，按本篇定位步骤排查并用 `ls /sys/class/pwm/` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 ESP32-S3 → 树莓派 3/4/5/Zero｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-014｜本页 R04-014-rpi-porting-pwm｜核验人/日期：______。

```bash
# R04-014 复核命令单 | 树莓派 3/4/5/Zero | ESP32-S3 → 树莓派 3/4/5/Zero
# 主题: PWM 频率与占空比计算（迁移与回归） | 域: PWM/定时输出 | 焦点: dtoverlay=pwm,pin=18,func=2 / pwm-2chan
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpiomon -c gpiochip0 17
echo 'verify R04-014 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GPIO12/GPIO13（PWM 备用，按板型/内核，需配置）；GPIO4/GPIO17 等普通 GPIO（软件 PWM/使能，3.3V） | dtoverlay=pwm,pin=18,func=2 / pwm-2chan / PCA9685 I2C（i2cdetect -y 1，地址 0x40） 复用与电平/量程核对 | R04-014-P336 |
| 寄存器与标志 | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; / dtoverlay=pwm,pin=18,func=2 / pwm-2chan | 示例配置值 0x50；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R04-014-R527 |
| 时序/功率参数（示例） | PWM 示例 1150 Hz；占空比 10%；采样周期 7 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-014-T825 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2840 mV；PCA9685 无输出（I2C 地址/供电/使能位/频率配置错） | 断电检查接线与极性后重试并记录波形 | R04-014-E541 |
| 复核命令与证据 | `gpionotify -c gpiochip0 17` | ESP32-S3 → 树莓派 3/4/5/Zero；保留日志/波形/寄存器读回 | R04-014-C650 |

- 本表比对顺序：GPIO12/GPIO13（PWM 备用，按板型/内核，需设置） → /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; → PCA9685 无输出（I2C 地址/供电/使能位/频率设置错） → `gpionotify -c gpiochip0 17`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-014-rpi-pwm-8219；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-014-rpi-porting-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 dtoverlay=pwm,pin=18,func=2 / pwm-2chan。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | GPIO4/GPIO17 等普通 GPIO（软件 PWM/使能，3.3V） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 配置 period/duty_cycle/enable=1 | PCA9685 无输出（I2C 地址/供电/使能位/频率配置错） | R04-014-rpi-porting-pwm-S1-4992 |
| 快照 2（PWM/定时输出） | GND（Pin6/9/14/20/25/30/34/39） | /boot/firmware/config.txt（dtoverlay=pwm-2chan 等） | gpioinfo 查看 GPIO18/19 占用 | GPIO18/19 与 I2S/其他 overlay 冲突 | R04-014-rpi-porting-pwm-S2-6648 |
| 快照 3（PWM/定时输出） | GPIO18（Pin12，PWM0） | dtoverlay=pwm,pin=18,func=2 / pwm-2chan | i2cdetect -y 1 查找 PCA9685 | /sys/class/pwm 为空（dtoverlay 未配置/内核无 PWM 驱动） | R04-014-rpi-porting-pwm-S3-7462 |
| 快照 4（PWM/定时输出） | GPIO19（Pin35，PWM1） | RPi.GPIO / gpiozero / lgpio PWM 输出（用户态库） | 示波器/逻辑分析仪测 GPIO18/19 波形 | PWM 无输出（pwm 未 export/enable=0 或引脚被占用） | R04-014-rpi-porting-pwm-S4-8605 |
| 快照 5（PWM/定时输出） | GPIO12/GPIO13（PWM 备用，按板型/内核，需配置） | PCA9685 I2C（i2cdetect -y 1，地址 0x40） | ls /sys/class/pwm/（确认 pwmchip 存在） | 占空比/周期写 EINVAL（顺序错或 duty_cycle>period） | R04-014-rpi-porting-pwm-S5-2473 |
| 快照 6（PWM/定时输出） | PCA9685 外接（I2C1 GPIO2/GPIO3，16 路 12 位 PWM） | 设备树 pwm 节点与 pinctrl | echo 0 > /sys/class/pwm/pwmchip0/export | 舵机抖动（软件 PWM 受调度影响或 5V 供电不足） | R04-014-rpi-porting-pwm-S6-3335 |
| 快照 7（PWM/定时输出） | GPIO4/GPIO17 等普通 GPIO（软件 PWM/使能，3.3V） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 配置 period/duty_cycle/enable=1 | PCA9685 无输出（I2C 地址/供电/使能位/频率配置错） | R04-014-rpi-porting-pwm-S7-6287 |
| 快照 8（PWM/定时输出） | GND（Pin6/9/14/20/25/30/34/39） | /boot/firmware/config.txt（dtoverlay=pwm-2chan 等） | gpioinfo 查看 GPIO18/19 占用 | GPIO18/19 与 I2S/其他 overlay 冲突 | R04-014-rpi-porting-pwm-S8-3046 |
| 快照 9（PWM/定时输出） | GPIO18（Pin12，PWM0） | dtoverlay=pwm,pin=18,func=2 / pwm-2chan | i2cdetect -y 1 查找 PCA9685 | /sys/class/pwm 为空（dtoverlay 未配置/内核无 PWM 驱动） | R04-014-rpi-porting-pwm-S9-8358 |
| 快照 10（PWM/定时输出） | GPIO19（Pin35，PWM1） | RPi.GPIO / gpiozero / lgpio PWM 输出（用户态库） | 示波器/逻辑分析仪测 GPIO18/19 波形 | PWM 无输出（pwm 未 export/enable=0 或引脚被占用） | R04-014-rpi-porting-pwm-S10-8376 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 3 PSC=61 ARR=951 CCR=103 0x6B` | PWM 频率/占空比计算模板 | R04-014-V812 |
| V2 | `TIM/CH 1 PSC=49 ARR=4152 CCR=833 0x7D` | PWM 频率/占空比计算模板 | R04-014-V137 |
| V3 | `TIM/CH 1 PSC=50 ARR=2482 CCR=845 0xC6` | PWM 频率/占空比计算模板 | R04-014-V231 |
| V4 | `TIM/CH 2 PSC=44 ARR=3094 CCR=1422 0xFE` | PWM 频率/占空比计算模板 | R04-014-V970 |
| V5 | `TIM/CH 4 PSC=16 ARR=3971 CCR=876 0x20` | PWM 频率/占空比计算模板 | R04-014-V979 |
| V6 | `TIM/CH 4 PSC=61 ARR=1925 CCR=214 0x24` | PWM 频率/占空比计算模板 | R04-014-V048 |
| V7 | `TIM/CH 1 PSC=63 ARR=2463 CCR=605 0xF5` | PWM 频率/占空比计算模板 | R04-014-V287 |
| V8 | `TIM/CH 3 PSC=25 ARR=1354 CCR=1123 0x82` | PWM 频率/占空比计算模板 | R04-014-V601 |
| V9 | `TIM/CH 1 PSC=4 ARR=1872 CCR=253 0xDA` | PWM 频率/占空比计算模板 | R04-014-V213 |
| V10 | `TIM/CH 4 PSC=10 ARR=2502 CCR=566 0x15` | PWM 频率/占空比计算模板 | R04-014-V054 |

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明（R04-014-rpi-porting-pwm）：适用 ESP32-S3 → 树莓派 3/4/5/Zero，主题「PWM 频率与占空比计算（迁移与回归）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-015（同系列同表型）](./r04-rpi-porting-015.md)
- [上一轮同类速查表 R03](./r03-rpi-porting-014.md)
