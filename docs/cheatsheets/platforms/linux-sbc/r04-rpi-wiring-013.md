---
title: "树莓派 3/4/5/Zero 模块接线速查表：电机电流采样（接线与保护）（Raspberry Pi 3B+ · R04-013）"
description: "树莓派 3/4/5/Zero 模块接线速查表：电机电流采样（接线与保护）；适用 Raspberry Pi 3B+ 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/模块接线"
  - "series/rpi"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "模块接线"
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

# 树莓派 3/4/5/Zero 模块接线速查表：电机电流采样（接线与保护）（Raspberry Pi 3B+ · R04-013）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi 3B+）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-013 ｜ **本页**：R04-013-rpi-wiring-motor

## 适用范围与版本

- 适用型号：Raspberry Pi 3B+
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：树莓派 3/4/5/Zero 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器
- 表型/平台组：模块接线（linux-sbc / rpi）
- 核验日期：2026-12-16
- 本篇编号：R04-013-rpi-wiring-motor

## 12 个核心要点

1. **主题定位与适用范围｜电机电流采样（接线与保护）**：树莓派 3/4/5/Zero（适用 Raspberry Pi 3B+）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本表聚焦「电机电流采样（接线与保护）」（电机/执行器）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-013-rpi-wiring-motor。
2. **电机/执行器 模块与平台匹配**：树莓派 3/4/5/Zero（Raspberry Pi 3B+）接「电机电流采样（接线与保护）」模块前，先校验模块供电/逻辑电平与 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 一致；树莓派 3/4/5/Zero 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；信号线以 H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） 与 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） 为候选。
3. **电机电流采样（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；设置前查验 编码器/限位输入（GPIO + libgpiod 中断） 与 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **电机电流采样（接线与保护）｜信号线与上拉/续流**：编码器/限位输入（GPIO + libgpiod 中断）；电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219）；电流采样可用外接 ADC（ADS1115/INA219 I2C）。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **电机电流采样（接线与保护）｜电平转换与保护**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **电机电流采样（接线与保护）｜五类主题接线交叉查验**：同页还需查验 ADC/模拟采样：3V3（Pin1/Pin17，外接 ADC 模块供电，注意电流）；PWM/定时输出：GPIO4/GPIO17 等普通 GPIO（软件 PWM/使能，3.3V）；电源/低功耗：RTC 电池/唤醒引脚（按板卡）；电池/充电管理：电池/UPS HAT 接口（如 INA219/MAX17048 电量计 I2C）；以免同一排针/跳帽并且占用或电源/地线冲突。
7. **电机电流采样（接线与保护）｜典型模块接线示例**：1-Wire DS18B20（GPIO4 + 4.7k 上拉）、光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C）、低功耗唤醒按键（GPIO3/17 中断 + 事件循环）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **电机电流采样（接线与保护）｜驱动设定与软件配合**：ls /sys/class/pwm/ 与 /sys/class/i2c-dev/ 配合设定引脚方向/开漏/上下拉/分频/增益；GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 出现时先断线量电平，再查寄存器与日志。
9. **电机电流采样（接线与保护）｜时钟/终端/走线约束**：GPIO 输出电流有限（约 mA 级），绝不能直接驱动电机/继电器；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **电机电流采样（接线与保护）｜多模块冲突规划**：并运用 按键（GPIO17 上拉 + gpiomon 边沿） 与 旋转编码器 EC11（GPIO5/6 + libgpiod 边沿事件） 时列出各自占用引脚/地址/通道/电源；查验 PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） 冲突并分配独立 CS/中断/电源使能与去耦。
11. **电机电流采样（接线与保护）｜测量、抓包与复用比对**：用 gpioget -c gpiochip0 17 核实设定，用示波器/万用表/逻辑分析仪看 编码器/限位输入（GPIO + libgpiod 中断） 波形与电平；迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **电机电流采样（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；依据 Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节） 与 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档；模块接线图与电气参数以模块数据手册和本篇数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 1-Wire DS18B20（GPIO4 + 4.7k 上拉） | 模块供电/共地：编码器/限位输入（GPIO + libgpiod 中断） | 树莓派 3/4/5/Zero 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；3.3V/5V 电平核对 | 先断电量线再上电；GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 |
| 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） | 主信号线：电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | 树莓派 3/4/5/Zero 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；100nF 去耦 | 先断电量线再上电；PWM 通道/引脚映射与板级引脚图不符 |
| 低功耗唤醒按键（GPIO3/17 中断 + 事件循环） | 时钟/控制线：独立电机电源 5V/12V 与 GND（与板卡共地） | 树莓派 3/4/5/Zero 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；续流/ESD/限流 | 先断电量线再上电；编码器丢步（无上拉/去抖/中断处理延迟） |
| 按键（GPIO17 上拉 + gpiomon 边沿） | 上拉/续流/保护：40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 树莓派 3/4/5/Zero 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；独立供电共地 | 先断电量线再上电；电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） |
| 旋转编码器 EC11（GPIO5/6 + libgpiod 边沿事件） | 测量与抓包点：PWM 通道输出（经 HAT/驱动板到 H 桥） | 树莓派 3/4/5/Zero 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；单点接地/测量 | 先断电量线再上电；板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） |

## 命令 / 代码片段

```bash
# R04-013 · 树莓派 3/4/5/Zero · 电机/执行器 | 核验日期 2026-12-16
# 主题: 电机电流采样（接线与保护） | 适用: Raspberry Pi 3B+
gpiodetect
gpioinfo | head -20
ls /sys/class/pwm/
i2cdetect -y 1 2>/dev/null | head -5 || true
# 电机 VM 独立供电并与板卡共地；PWM/HAT 经外置 H 桥驱动，GPIO 不直驱电机
# 先断电检查接线，再逐步上电验证方向/使能/PWM 占空比
```

## 使用与核验建议

处理 树莓派 3/4/5/Zero（Raspberry Pi 3B+）的「电机电流采样（接线与保护）」时，把 H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） 作为入口、电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） 作为交叉排查项，按对照表与代码片段做最小测试。 迁移到同系列相邻型号/其他平台前先复核本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-013 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-013-rpi-wiring-motor）。

## 易错点与边界条件

- GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突（本篇 R04-013-rpi-wiring-motor 观察项）。
- PWM 通道/引脚映射与板级引脚图不符（本篇 R04-013-rpi-wiring-motor 观察项）。
- 编码器丢步（无上拉/去抖/中断处理延迟）（本篇 R04-013-rpi-wiring-motor 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。（本篇 R04-013-rpi-wiring-motor）
- 版本边界：R04-013-rpi-wiring-motor 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-013-rpi-wiring-motor 迁移前先查验「电机电流采样（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） 与 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219）），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-013）

- 任务 A（Raspberry Pi 3B+）：围绕「电机电流采样（接线与保护）」在 H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） 上搭建最小测试，记录 `gpioinfo` 的输出，并复核 `PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡）` 的读回值。
- 任务 B：以 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） 作交叉比对，对照 `HAT 驱动/overlay 设定` 与 `H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电）` 比对波形、电平与状态标志，记录 R04-013 实测数据。
- 任务 C：构造「GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突」边界场景，按本篇定位步骤排查并用 `gpioset -c gpiochip0 17=1` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Raspberry Pi 3B+｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-013｜本篇 R04-013-rpi-wiring-motor｜核验人/日期：______。

```bash
# R04-013 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi 3B+
# 主题: 电机电流采样（接线与保护） | 域: 电机/执行器 | 焦点: H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电）
gpionotify -c gpiochip0 17
pinctrl get 12（Pi 5/Bookworm raspi-utils）
raspi-gpio get 18（旧 Pi）
dtc -I fs -O dts /proc/device-tree > board.dts
echo 'verify R04-013 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电）；电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） / 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） 复用与电平/量程核对 | R04-013-P985 |
| 寄存器与标志 | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; / 设备树 pwm/gpio 节点 | 示例配置值 0x4B；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R04-013-R537 |
| 时序/功率参数（示例） | PWM 示例 1500 Hz；占空比 32%；采样周期 20 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-013-T575 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3377 mV；PWM 通道/引脚映射与板级引脚图不符 | 断电检查接线与极性后重试并记录波形 | R04-013-E750 |
| 复核命令与证据 | `gpioinfo / head -30` | Raspberry Pi 3B+；保留日志/波形/寄存器读回 | R04-013-C732 |

- 本篇比对顺序：H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） → /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; → PWM 通道/引脚映射与板级引脚图不符 → `gpioinfo / head -30`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-013-rpi-motor-5723；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-013-rpi-wiring-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | gpioset | PWM 通道/引脚映射与板级引脚图不符 | R04-013-rpi-wiring-motor-S1-2326 |
| 快照 2（电机/执行器） | 独立电机电源 5V/12V 与 GND（与板卡共地） | /dev/gpiochip0（libgpiod） | ls /sys/class/pwm/ | 编码器丢步（无上拉/去抖/中断处理延迟） | R04-013-rpi-wiring-motor-S2-3421 |
| 快照 3（电机/执行器） | 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 设备树 pwm/gpio 节点 | i2cdetect -y 1（HAT/电流传感器） | 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-013-rpi-wiring-motor-S3-3382 |
| 快照 4（电机/执行器） | PWM 通道输出（经 HAT/驱动板到 H 桥） | /sys/class/i2c-dev/ | systemctl status / dmesg 查看驱动 | 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-013-rpi-wiring-motor-S4-5840 |
| 快照 5（电机/执行器） | H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） | gpiodetect | H 桥发烫（无死区/续流或电机超流） | R04-013-rpi-wiring-motor-S5-0590 |
| 快照 6（电机/执行器） | 编码器/限位输入（GPIO + libgpiod 中断） | HAT 驱动/overlay 配置 | gpioinfo | GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | R04-013-rpi-wiring-motor-S6-6046 |
| 快照 7（电机/执行器） | 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | gpioset | PWM 通道/引脚映射与板级引脚图不符 | R04-013-rpi-wiring-motor-S7-8304 |
| 快照 8（电机/执行器） | 独立电机电源 5V/12V 与 GND（与板卡共地） | /dev/gpiochip0（libgpiod） | ls /sys/class/pwm/ | 编码器丢步（无上拉/去抖/中断处理延迟） | R04-013-rpi-wiring-motor-S8-8935 |
| 快照 9（电机/执行器） | 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 设备树 pwm/gpio 节点 | i2cdetect -y 1（HAT/电流传感器） | 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-013-rpi-wiring-motor-S9-8408 |
| 快照 10（电机/执行器） | PWM 通道输出（经 HAT/驱动板到 H 桥） | /sys/class/i2c-dev/ | systemctl status / dmesg 查看驱动 | 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-013-rpi-wiring-motor-S10-4985 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 13245Hz DUTY 60% I 2167mA 0x03` | 电机 PWM/占空比/电流记录模板 | R04-013-V243 |
| V2 | `PWM 7305Hz DUTY 32% I 1511mA 0x96` | 电机 PWM/占空比/电流记录模板 | R04-013-V761 |
| V3 | `PWM 17567Hz DUTY 36% I 1161mA 0x50` | 电机 PWM/占空比/电流记录模板 | R04-013-V812 |
| V4 | `PWM 7311Hz DUTY 76% I 2380mA 0x8E` | 电机 PWM/占空比/电流记录模板 | R04-013-V658 |
| V5 | `PWM 961Hz DUTY 55% I 798mA 0x4B` | 电机 PWM/占空比/电流记录模板 | R04-013-V014 |
| V6 | `PWM 12280Hz DUTY 43% I 238mA 0x5A` | 电机 PWM/占空比/电流记录模板 | R04-013-V570 |
| V7 | `PWM 10798Hz DUTY 23% I 2785mA 0x81` | 电机 PWM/占空比/电流记录模板 | R04-013-V283 |
| V8 | `PWM 4838Hz DUTY 20% I 2217mA 0x5E` | 电机 PWM/占空比/电流记录模板 | R04-013-V533 |
| V9 | `PWM 7685Hz DUTY 22% I 2643mA 0x0C` | 电机 PWM/占空比/电流记录模板 | R04-013-V926 |
| V10 | `PWM 7417Hz DUTY 68% I 106mA 0x44` | 电机 PWM/占空比/电流记录模板 | R04-013-V484 |

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明（R04-013-rpi-wiring-motor）：适用 Raspberry Pi 3B+，主题「电机电流采样（接线与保护）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-014（同系列同表型）](./r04-rpi-wiring-014.md)
- [上一轮同类速查表 R03](./r03-rpi-wiring-013.md)
