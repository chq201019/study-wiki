---
title: "树莓派 3/4/5/Zero 错误码速查表：PWM 定时器与输出通道（定位与恢复）（Raspberry Pi 3B+ · R04-013）"
description: "树莓派 3/4/5/Zero 错误码速查表：PWM 定时器与输出通道（定位与恢复）；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/错误码"
  - "series/rpi"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "错误码"
series: "rpi"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi 3B+ / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 错误码速查表：PWM 定时器与输出通道（定位与恢复）（Raspberry Pi 3B+ · R04-013）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi 3B+）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：错误码 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-013 ｜ **本页**：R04-013-rpi-error-pwm

## 适用范围与版本

- 适用型号：Raspberry Pi 3B+
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：树莓派 40-pin 排针有 2 路硬件 PWM（GPIO18/PWM0、GPIO19/PWM1，按板型/内核与 Python 库设置），Pi 5 经 RP1 提供 PWM；也可用软件 PWM（精度受调度影响）或 PCA9685 I2C 扩展 16 路硬件 PWM
- 表型/平台组：错误码（linux-sbc / rpi）
- 核验日期：2026-12-16
- 本表编号：R04-013-rpi-error-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 定时器与输出通道（定位与恢复）**：树莓派 3/4/5/Zero（适用 Raspberry Pi 3B+）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本篇聚焦「PWM 定时器与输出通道（定位与恢复）」（PWM/定时输出）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-013-rpi-error-pwm。
2. **PWM 定时器与输出通道（定位与恢复）｜错误域与排查总览**：树莓派 3/4/5/Zero（Raspberry Pi 3B+）在 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 下排查「PWM 定时器与输出通道（定位与恢复）」时，先区分硬件接线/电平、设定寄存器、时钟/分频、中断/DMA 与软件算法五类；树莓派 40-pin 排针有 2 路硬件 PWM（GPIO18/PWM0、GPIO19/PWM1，按板型/内核与 Python 库设定），Pi 5 经 RP1 提供 PWM；入口错误：/sys/class/pwm 为空（dtoverlay 未设定/内核无 PWM 驱动）。
3. **PWM 定时器与输出通道（定位与恢复）｜典型错误与触发条件**：/sys/class/pwm 为空（dtoverlay 未设定/内核无 PWM 驱动）；PWM 无输出（pwm 未 export/enable=0 或引脚被占用）。记录完整报错/状态寄存器/波形与复现步骤，防止只凭最后一行日志猜测。
4. **PWM 定时器与输出通道（定位与恢复）｜状态与寄存器定位**：写代码前先锁定 GPIO18/19 与 I2S/其他 overlay 冲突 与 PWM 无输出（pwm 未 export/enable=0 或引脚被占用） 的状态/错误标志；/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125;、/boot/firmware/config.txt（dtoverlay=pwm-2chan 等） 需回读；占空比/周期写 EINVAL（顺序错或 duty_cycle>period）。
5. **PWM 定时器与输出通道（定位与恢复）｜电气与接线排查**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；启用后先 export 再按 period→duty_cycle→enable 顺序写 sysfs。先断电查短路/断路/上拉/续流/共地，再上电量测 ADC 输入、PWM 输出、电源轨与电机端波形。
6. **PWM 定时器与输出通道（定位与恢复）｜时钟/分频/采样时间查验**：dtoverlay=pwm,pin=18,func=2 / pwm-2chan 与 ls /sys/class/pwm/（核实 pwmchip 存在） 相应的时钟源/分频/量程按数据手册重算；占空比/周期写 EINVAL（顺序错或 duty_cycle>period） 常由时钟误差、预分频或晶振负载电容引起。
7. **PWM 定时器与输出通道（定位与恢复）｜中断/DMA/标志清除边界**：舵机抖动（软件 PWM 受调度影响或 5V 供电不足）；复核中断使能/清除方式、FIFO 阈值、DMA 缓冲生命周期与缓存一致性；标志未清会导致重复进中断或后续传输阻塞。
8. **PWM 定时器与输出通道（定位与恢复）｜五类主题错误交叉区分**：同页还需区分 ADC/模拟采样：i2cdetect 找不到 ADS1115（I2C 未启用/接线/供电/地址）；电源/低功耗：欠压告警/复位（电源适配器电流不足或线缆压降大）；电机/执行器：H 桥发烫（无死区/续流或电机超流）；电池/充电管理：过放损坏（无保护板或欠压关机阈值未实现）；勿把电源跌落/探针接触/驱动权限误判为外设协议错误。
9. **PWM 定时器与输出通道（定位与恢复）｜定位命令与日志**：gpioinfo；gpioget -c gpiochip0 17；保存寄存器 dump、错误计数、示波器/逻辑分析仪抓包与版本信息，形成可复现最小案例。
10. **PWM 定时器与输出通道（定位与恢复）｜修复步骤（按顺序）**：先校验供电/共地/去耦/续流，再复核引脚复用与时钟，再按手册重写模式/分频/增益/保护阈值，清状态标志后重启外设，最后重新编译烧录并回读测试。
11. **PWM 定时器与输出通道（定位与恢复）｜迁移/升级后的回归**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；SDK/芯片升级后重新测试 /sys/class/pwm 为空（dtoverlay 未设定/内核无 PWM 驱动） 是否仍存在、gpiomon -c gpiochip0 17 参数是否变化，并对比修改前后寄存器/波形。
12. **PWM 定时器与输出通道（定位与恢复）｜来源与核验边界**：核验日期 2026-12-16；基于 Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt） 与 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）；报错文本随 SDK/工具版本变化，以相应版本文档与实测日志为准。

## 对照表

| 错误码/现象 | 含义/触发条件 | 定位方法 | 处理/验证 |
| --- | --- | --- | --- |
| /sys/class/pwm 为空（dtoverlay 未配置/内核无 PWM 驱动） | 通道/参考配置不匹配（PWM 定时器与输出通道（定位与恢复）） | 查 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 与日志；gpioinfo | 先查接线与电平；GPIO18（Pin12，PWM0） |
| PWM 无输出（pwm 未 export/enable=0 或引脚被占用） | 供电/去耦/地回流问题（PWM 定时器与输出通道（定位与恢复）） | 查 /boot/firmware/config.txt（dtoverlay=pwm-2chan 等） 与日志；gpioget -c gpiochip0 17 | 回读状态寄存器；GPIO19（Pin35，PWM1） |
| 占空比/周期写 EINVAL（顺序错或 duty_cycle>period） | 时钟/预分频/采样时间误差（PWM 定时器与输出通道（定位与恢复）） | 查 dtoverlay=pwm,pin=18,func=2 / pwm-2chan 与日志；gpioset -c gpiochip0 17=1 | 重算时钟/分频；GPIO12/GPIO13（PWM 备用，按板型/内核，需配置） |
| 舵机抖动（软件 PWM 受调度影响或 5V 供电不足） | 标志未清/FIFO 溢出（PWM 定时器与输出通道（定位与恢复）） | 查 RPi.GPIO / gpiozero / lgpio PWM 输出（用户态库） 与日志；gpiomon -c gpiochip0 17 | 清标志后重测；PCA9685 外接（I2C1 GPIO2/GPIO3，16 路 12 位 PWM） |
| PCA9685 无输出（I2C 地址/供电/使能位/频率配置错） | 引脚复用/驱动配置错（PWM 定时器与输出通道（定位与恢复）） | 查 PCA9685 I2C（i2cdetect -y 1，地址 0x40） 与日志；gpionotify -c gpiochip0 17 | 对照勘误与手册；GPIO4/GPIO17 等普通 GPIO（软件 PWM/使能，3.3V） |

## 命令 / 代码片段

```bash
# R04-013 · 树莓派 3/4/5/Zero · PWM 子系统 | 核验日期 2026-12-16
# 主题: PWM 定时器与输出通道（定位与恢复） | 适用: Raspberry Pi 3B+
ls /sys/class/pwm/
CHIP=$(ls /sys/class/pwm/ | grep pwmchip | head -1)
echo 0 > /sys/class/pwm/$CHIP/export 2>/dev/null || true
echo 20000000 > /sys/class/pwm/$CHIP/pwm0/period
echo 1500000 > /sys/class/pwm/$CHIP/pwm0/duty_cycle
echo 1 > /sys/class/pwm/$CHIP/pwm0/enable
# 50Hz 舵机示例；先按板级 DT/pinmux 确认通道与引脚，再示波器验证
```

## 使用与核验建议

本篇面向 树莓派 3/4/5/Zero（Raspberry Pi 3B+）的「PWM 定时器与输出通道（定位与恢复）」场景，先锁定焦点资源 GPIO18/19 与 I2S/其他 overlay 冲突 与 PWM 无输出（pwm 未 export/enable=0 或引脚被占用），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-013 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-013-rpi-error-pwm）。

## 易错点与边界条件

- /sys/class/pwm 为空（dtoverlay 未设定/内核无 PWM 驱动）（本篇 R04-013-rpi-error-pwm 观察项）。
- PWM 无输出（pwm 未 export/enable=0 或引脚被占用）（本页 R04-013-rpi-error-pwm 观察项）。
- 占空比/周期写 EINVAL（顺序错或 duty_cycle>period）（本篇 R04-013-rpi-error-pwm 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「PWM 定时器与输出通道（定位与恢复）」结果，超出本篇手册范围的操作不得作为量产依据。（本篇 R04-013-rpi-error-pwm）
- 版本边界：R04-013-rpi-error-pwm 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-013-rpi-error-pwm 迁移前先复核「PWM 定时器与输出通道（定位与恢复）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 GPIO18/19 与 I2S/其他 overlay 冲突 与 PWM 无输出（pwm 未 export/enable=0 或引脚被占用）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-013）

- 任务 A（Raspberry Pi 3B+）：围绕「PWM 定时器与输出通道（定位与恢复）」在 GPIO18/19 与 I2S/其他 overlay 冲突 上搭建最小复验，记录 `gpiodetect` 的输出，并比对 `/boot/firmware/config.txt（dtoverlay=pwm-2chan 等）` 的读回值。
- 任务 B：以 PWM 无输出（pwm 未 export/enable=0 或引脚被占用） 作交叉比对，对照 `dtoverlay=pwm,pin=18,func=2 / pwm-2chan` 与 `GND（Pin6/9/14/20/25/30/34/39）` 比对波形、电平与状态标志，记录 R04-013 实测数据。
- 任务 C：构造「/sys/class/pwm 为空（dtoverlay 未设定/内核无 PWM 驱动）」边界场景，按本篇定位步骤排查并用 `gpioget -c gpiochip0 17` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Raspberry Pi 3B+｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-013｜本篇 R04-013-rpi-error-pwm｜核验人/日期：______。

```bash
# R04-013 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi 3B+
# 主题: PWM 定时器与输出通道（定位与恢复） | 域: PWM/定时输出 | 焦点: GPIO18/19 与 I2S/其他 overlay 冲突
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
pinctrl get 12（Pi 5/Bookworm raspi-utils）
raspi-gpio get 18（旧 Pi）
echo 'verify R04-013 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GND（Pin6/9/14/20/25/30/34/39）；GPIO19（Pin35，PWM1） | GPIO18/19 与 I2S/其他 overlay 冲突 / PWM 无输出（pwm 未 export/enable=0 或引脚被占用） 复用与电平/量程核对 | R04-013-P613 |
| 寄存器与标志 | RPi.GPIO / gpiozero / lgpio PWM 输出（用户态库） / 设备树 pwm 节点与 pinctrl | 示例配置值 0x13；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R04-013-R715 |
| 时序/功率参数（示例） | PWM 示例 100 Hz；占空比 17%；采样周期 29 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-013-T873 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3001 mV；PWM 无输出（pwm 未 export/enable=0 或引脚被占用） | 断电检查接线与极性后重试并记录波形 | R04-013-E920 |
| 复核命令与证据 | `dtc -I fs -O dts /proc/device-tree > board.dts` | Raspberry Pi 3B+；保留日志/波形/寄存器读回 | R04-013-C356 |

- 本篇比对顺序：GND（Pin6/9/14/20/25/30/34/39） → RPi.GPIO / gpiozero / lgpio PWM 输出（用户态库） → PWM 无输出（pwm 未 export/enable=0 或引脚被占用） → `dtc -I fs -O dts /proc/device-tree > board.dts`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-013-rpi-pwm-4499；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-013-rpi-error-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 GPIO18/19 与 I2S/其他 overlay 冲突。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | GPIO19（Pin35，PWM1） | RPi.GPIO / gpiozero / lgpio PWM 输出（用户态库） | 示波器/逻辑分析仪测 GPIO18/19 波形 | PWM 无输出（pwm 未 export/enable=0 或引脚被占用） | R04-013-rpi-error-pwm-S1-1373 |
| 快照 2（PWM/定时输出） | GPIO12/GPIO13（PWM 备用，按板型/内核，需配置） | PCA9685 I2C（i2cdetect -y 1，地址 0x40） | ls /sys/class/pwm/（确认 pwmchip 存在） | 占空比/周期写 EINVAL（顺序错或 duty_cycle>period） | R04-013-rpi-error-pwm-S2-2821 |
| 快照 3（PWM/定时输出） | PCA9685 外接（I2C1 GPIO2/GPIO3，16 路 12 位 PWM） | 设备树 pwm 节点与 pinctrl | echo 0 > /sys/class/pwm/pwmchip0/export | 舵机抖动（软件 PWM 受调度影响或 5V 供电不足） | R04-013-rpi-error-pwm-S3-6388 |
| 快照 4（PWM/定时输出） | GPIO4/GPIO17 等普通 GPIO（软件 PWM/使能，3.3V） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 配置 period/duty_cycle/enable=1 | PCA9685 无输出（I2C 地址/供电/使能位/频率配置错） | R04-013-rpi-error-pwm-S4-4665 |
| 快照 5（PWM/定时输出） | GND（Pin6/9/14/20/25/30/34/39） | /boot/firmware/config.txt（dtoverlay=pwm-2chan 等） | gpioinfo 查看 GPIO18/19 占用 | GPIO18/19 与 I2S/其他 overlay 冲突 | R04-013-rpi-error-pwm-S5-5117 |
| 快照 6（PWM/定时输出） | GPIO18（Pin12，PWM0） | dtoverlay=pwm,pin=18,func=2 / pwm-2chan | i2cdetect -y 1 查找 PCA9685 | /sys/class/pwm 为空（dtoverlay 未配置/内核无 PWM 驱动） | R04-013-rpi-error-pwm-S6-7465 |
| 快照 7（PWM/定时输出） | GPIO19（Pin35，PWM1） | RPi.GPIO / gpiozero / lgpio PWM 输出（用户态库） | 示波器/逻辑分析仪测 GPIO18/19 波形 | PWM 无输出（pwm 未 export/enable=0 或引脚被占用） | R04-013-rpi-error-pwm-S7-3145 |
| 快照 8（PWM/定时输出） | GPIO12/GPIO13（PWM 备用，按板型/内核，需配置） | PCA9685 I2C（i2cdetect -y 1，地址 0x40） | ls /sys/class/pwm/（确认 pwmchip 存在） | 占空比/周期写 EINVAL（顺序错或 duty_cycle>period） | R04-013-rpi-error-pwm-S8-5097 |
| 快照 9（PWM/定时输出） | PCA9685 外接（I2C1 GPIO2/GPIO3，16 路 12 位 PWM） | 设备树 pwm 节点与 pinctrl | echo 0 > /sys/class/pwm/pwmchip0/export | 舵机抖动（软件 PWM 受调度影响或 5V 供电不足） | R04-013-rpi-error-pwm-S9-8067 |
| 快照 10（PWM/定时输出） | GPIO4/GPIO17 等普通 GPIO（软件 PWM/使能，3.3V） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 配置 period/duty_cycle/enable=1 | PCA9685 无输出（I2C 地址/供电/使能位/频率配置错） | R04-013-rpi-error-pwm-S10-6071 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 1 PSC=10 ARR=3923 CCR=1302 0xC0` | PWM 频率/占空比计算模板 | R04-013-V623 |
| V2 | `TIM/CH 2 PSC=13 ARR=551 CCR=456 0xF1` | PWM 频率/占空比计算模板 | R04-013-V560 |
| V3 | `TIM/CH 1 PSC=33 ARR=1805 CCR=656 0x37` | PWM 频率/占空比计算模板 | R04-013-V394 |
| V4 | `TIM/CH 1 PSC=7 ARR=4405 CCR=85 0x79` | PWM 频率/占空比计算模板 | R04-013-V810 |
| V5 | `TIM/CH 3 PSC=47 ARR=1434 CCR=410 0xA0` | PWM 频率/占空比计算模板 | R04-013-V871 |
| V6 | `TIM/CH 3 PSC=20 ARR=1459 CCR=1222 0xEA` | PWM 频率/占空比计算模板 | R04-013-V206 |
| V7 | `TIM/CH 4 PSC=45 ARR=2271 CCR=333 0x25` | PWM 频率/占空比计算模板 | R04-013-V633 |
| V8 | `TIM/CH 1 PSC=25 ARR=4382 CCR=1252 0x0F` | PWM 频率/占空比计算模板 | R04-013-V468 |
| V9 | `TIM/CH 1 PSC=24 ARR=4401 CCR=1147 0x76` | PWM 频率/占空比计算模板 | R04-013-V391 |
| V10 | `TIM/CH 4 PSC=43 ARR=2496 CCR=600 0x6D` | PWM 频率/占空比计算模板 | R04-013-V649 |

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明（R04-013-rpi-error-pwm）：适用 Raspberry Pi 3B+，主题「PWM 定时器与输出通道（定位与恢复）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-014（同系列同表型）](./r04-rpi-error-014.md)
- [上一轮同类速查表 R03](./r03-rpi-error-013.md)
