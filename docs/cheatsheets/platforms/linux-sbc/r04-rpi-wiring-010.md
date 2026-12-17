---
title: "树莓派 3/4/5/Zero 模块接线速查表：H 桥互补 PWM 与死区（接线与保护）（Raspberry Pi CM4 · R04-010）"
description: "树莓派 3/4/5/Zero 模块接线速查表：H 桥互补 PWM 与死区（接线与保护）；适用 Raspberry Pi CM4 与 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "树莓派 3/4/5/Zero / Raspberry Pi CM4 / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
  - "Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）"
---

# 树莓派 3/4/5/Zero 模块接线速查表：H 桥互补 PWM 与死区（接线与保护）（Raspberry Pi CM4 · R04-010）

> **适用型号/版本**：树莓派 3/4/5/Zero（代表：Raspberry Pi CM4）｜ **SDK/工具链**：Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：模块接线 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-010 ｜ **本页**：R04-010-rpi-wiring-motor

## 适用范围与版本

- 适用型号：Raspberry Pi CM4
- 芯片/内核：ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：树莓派 3/4/5/Zero 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器
- 表型/平台组：模块接线（linux-sbc / rpi）
- 核验日期：2026-12-16
- 本表编号：R04-010-rpi-wiring-motor

## 12 个核心要点

1. **主题定位与适用范围｜H 桥互补 PWM 与死区（接线与保护）**：树莓派 3/4/5/Zero（适用 Raspberry Pi CM4）以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为工具链，本篇聚焦「H 桥互补 PWM 与死区（接线与保护）」（电机/执行器）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-010-rpi-wiring-motor。
2. **电机/执行器 模块与平台匹配**：树莓派 3/4/5/Zero（Raspberry Pi CM4）接「H 桥互补 PWM 与死区（接线与保护）」模块前，先查明模块供电/逻辑电平与 3.3V 逻辑；5V 仅供电；GPIO 不耐 5V 一致；树莓派 3/4/5/Zero 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；信号线以 编码器/限位输入（GPIO + libgpiod 中断） 与 独立电机电源 5V/12V 与 GND（与板卡共地） 为候选。
3. **H 桥互补 PWM 与死区（接线与保护）｜供电、共地与去耦**：模块 VCC/GND 与开发板共地，电源入口加 100nF/10uF 去耦；调试时优先校验 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） 与 独立电机电源 5V/12V 与 GND（与板卡共地） 的电流/量程/上拉/续流约束，防止大电流模块共用细地线。
4. **H 桥互补 PWM 与死区（接线与保护）｜信号线与上拉/续流**：电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219）；独立电机电源 5V/12V 与 GND（与板卡共地）；GPIO 输出电流有限（约 mA 级），绝不能直接驱动电机/继电器。I2C 上拉 4.7k（长线/多从机按电容计算），电机/继电器加续流二极管，模拟输入加 RC 滤波/分压。
5. **H 桥互补 PWM 与死区（接线与保护）｜电平转换与保护**：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；5V 模块接 3.3V 引脚务必电平转换/分压；模拟输入不得超过 ADC 量程；感性负载加续流二极管，长线加 TVS/ESD 与串阻；隔离总线需隔离电源，不能只隔信号不隔地。
6. **H 桥互补 PWM 与死区（接线与保护）｜五类主题接线交叉比对**：同页还需比对 ADC/模拟采样：GND（Pin6/9/14/20/25/30/34/39，与外部模拟电路共地）；PWM/定时输出：GND（Pin6/9/14/20/25/30/34/39）；电源/低功耗：5V/12V 直流输入（按板卡，电源适配器规格按官方手册）；电池/充电管理：5V/12V 电源输入（适配器或 UPS 输出，按板卡）；以免同一排针/跳帽并且占用或电源/地线冲突。
7. **H 桥互补 PWM 与死区（接线与保护）｜典型模块接线示例**：光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C）、低功耗唤醒按键（GPIO3/17 中断 + 事件循环）、按键（GPIO17 上拉 + gpiomon 边沿）；按模块数据手册复核引脚顺序与电平，先空载量电压再插模块。
8. **H 桥互补 PWM 与死区（接线与保护）｜驱动设置与软件配合**：i2cdetect -y 1（HAT/电流传感器） 与 PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） 配合设置引脚方向/开漏/上下拉/分频/增益；PWM 通道/引脚映射与板级引脚图不符 出现时先断线量电平，再查寄存器与日志。
9. **H 桥互补 PWM 与死区（接线与保护）｜时钟/终端/走线约束**：用 libgpiod/gpiozero 控制并做去抖；模拟走线短且远离 PWM/电机功率线，PWM/开关电源地回流完整，CAN/RS485 用双绞线并加终端，长距离信号用差分/隔离。
10. **H 桥互补 PWM 与死区（接线与保护）｜多模块冲突规划**：并使用 旋转编码器 EC11（GPIO5/6 + libgpiod 边沿事件） 与 PWM 调光 LED（GPIO12/18 + dtoverlay=pwm-2chan） 时列出各自占用引脚/地址/通道/电源；比对 HAT 驱动/overlay 设定 冲突并分配独立 CS/中断/电源使能与去耦。
11. **H 桥互补 PWM 与死区（接线与保护）｜测量、抓包与复用复核**：用 raspi-gpio get 18（旧 Pi） 核实设置，用示波器/万用表/逻辑分析仪看 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） 波形与电平；迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换模块/开发板时复核引脚复用、电平、量程与驱动极性。
12. **H 桥互补 PWM 与死区（接线与保护）｜来源与核验边界**：核验日期 2026-12-16；根据 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档 与 Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）；模块接线图与电气参数以模块数据手册和本页数据手册为准，超出绝对最大额定值的接法禁止运用。

## 对照表

| 模块/场景 | 信号/引脚接线 | 电气与配置 | 接线注意事项 |
| --- | --- | --- | --- |
| 光敏/ADC（树莓派无内置 ADC，需 MCP3008 SPI 或 ADS1115 I2C） | 模块供电/共地：电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | 树莓派 3/4/5/Zero 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；3.3V/5V 电平核对 | 先断电量线再上电；PWM 通道/引脚映射与板级引脚图不符 |
| 低功耗唤醒按键（GPIO3/17 中断 + 事件循环） | 主信号线：独立电机电源 5V/12V 与 GND（与板卡共地） | 树莓派 3/4/5/Zero 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；100nF 去耦 | 先断电量线再上电；编码器丢步（无上拉/去抖/中断处理延迟） |
| 按键（GPIO17 上拉 + gpiomon 边沿） | 时钟/控制线：40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 树莓派 3/4/5/Zero 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；续流/ESD/限流 | 先断电量线再上电；电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） |
| 旋转编码器 EC11（GPIO5/6 + libgpiod 边沿事件） | 上拉/续流/保护：PWM 通道输出（经 HAT/驱动板到 H 桥） | 树莓派 3/4/5/Zero 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；独立供电共地 | 先断电量线再上电；板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） |
| PWM 调光 LED（GPIO12/18 + dtoverlay=pwm-2chan） | 测量与抓包点：H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | 树莓派 3/4/5/Zero 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；单点接地/测量 | 先断电量线再上电；H 桥发烫（无死区/续流或电机超流） |

## 命令 / 代码片段

```bash
# R04-010 · 树莓派 3/4/5/Zero · 电机/执行器 | 核验日期 2026-12-16
# 主题: H 桥互补 PWM 与死区（接线与保护） | 适用: Raspberry Pi CM4
gpiodetect
gpioinfo | head -20
ls /sys/class/pwm/
i2cdetect -y 1 2>/dev/null | head -5 || true
# 电机 VM 独立供电并与板卡共地；PWM/HAT 经外置 H 桥驱动，GPIO 不直驱电机
# 先断电检查接线，再逐步上电验证方向/使能/PWM 占空比
```

## 使用与核验建议

阅读本页后可直接按 Raspberry Pi CM4 的「H 桥互补 PWM 与死区（接线与保护）」查验清单比对 编码器/限位输入（GPIO + libgpiod 中断） 与 独立电机电源 5V/12V 与 GND（与板卡共地），以免把其他系列或旧版本的设置套用到本页对象。 迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本比对数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-010 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-010-rpi-wiring-motor）。

## 易错点与边界条件

- PWM 通道/引脚映射与板级引脚图不符（本篇 R04-010-rpi-wiring-motor 观察项）。
- 编码器丢步（无上拉/去抖/中断处理延迟）（本篇 R04-010-rpi-wiring-motor 观察项）。
- 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高）（本篇 R04-010-rpi-wiring-motor 观察项）。
- 设置边界：编码器/限位输入（GPIO + libgpiod 中断） 与 独立电机电源 5V/12V 与 GND（与板卡共地） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 对照复位值与保留位。（本篇 R04-010-rpi-wiring-motor）
- 版本边界：R04-010-rpi-wiring-motor 以 Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-010-rpi-wiring-motor 迁移前先复核「H 桥互补 PWM 与死区（接线与保护）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 编码器/限位输入（GPIO + libgpiod 中断） 与 独立电机电源 5V/12V 与 GND（与板卡共地）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-010）

- 任务 A（Raspberry Pi CM4）：围绕「H 桥互补 PWM 与死区（接线与保护）」在 编码器/限位输入（GPIO + libgpiod 中断） 上搭建最小测试，记录 `pinctrl get 12（Pi 5/Bookworm raspi-utils）` 的输出，并查验 `HAT 驱动/overlay 设置` 的读回值。
- 任务 B：以 独立电机电源 5V/12V 与 GND（与板卡共地） 作交叉查验，对照 `/sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}` 与 `编码器/限位输入（GPIO + libgpiod 中断）` 查验波形、电平与状态标志，记录 R04-010 实测数据。
- 任务 C：构造「PWM 通道/引脚映射与板级引脚图不符」边界场景，按本页定位步骤排查并用 `dtc -I fs -O dts /proc/device-tree > board.dts` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Raspberry Pi CM4｜SDK Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04｜文档 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-010｜本篇 R04-010-rpi-wiring-motor｜核验人/日期：______。

```bash
# R04-010 复核命令单 | 树莓派 3/4/5/Zero | Raspberry Pi CM4
# 主题: H 桥互补 PWM 与死区（接线与保护） | 域: 电机/执行器 | 焦点: 编码器/限位输入（GPIO + libgpiod 中断）
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
echo 'verify R04-010 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 编码器/限位输入（GPIO + libgpiod 中断）；独立电机电源 5V/12V 与 GND（与板卡共地） | 编码器/限位输入（GPIO + libgpiod 中断） / 独立电机电源 5V/12V 与 GND（与板卡共地） 复用与电平/量程核对 | R04-010-P854 |
| 寄存器与标志 | /dev/gpiochip0（libgpiod） / /sys/class/i2c-dev/ | 示例配置值 0x1B；按 Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt） 读回 | R04-010-R349 |
| 时序/功率参数（示例） | PWM 示例 400 Hz；占空比 35%；采样周期 25 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-010-T058 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2870 mV；编码器丢步（无上拉/去抖/中断处理延迟） | 断电检查接线与极性后重试并记录波形 | R04-010-E869 |
| 复核命令与证据 | `gpiomon -c gpiochip0 17` | Raspberry Pi CM4；保留日志/波形/寄存器读回 | R04-010-C308 |

- 本篇查验顺序：编码器/限位输入（GPIO + libgpiod 中断） → /dev/gpiochip0（libgpiod） → 编码器丢步（无上拉/去抖/中断处理延迟） → `gpiomon -c gpiochip0 17`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-010-rpi-motor-0873；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-010-rpi-wiring-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 编码器/限位输入（GPIO + libgpiod 中断）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | 独立电机电源 5V/12V 与 GND（与板卡共地） | /dev/gpiochip0（libgpiod） | ls /sys/class/pwm/ | 编码器丢步（无上拉/去抖/中断处理延迟） | R04-010-rpi-wiring-motor-S1-3452 |
| 快照 2（电机/执行器） | 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 设备树 pwm/gpio 节点 | i2cdetect -y 1（HAT/电流传感器） | 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-010-rpi-wiring-motor-S2-7458 |
| 快照 3（电机/执行器） | PWM 通道输出（经 HAT/驱动板到 H 桥） | /sys/class/i2c-dev/ | systemctl status / dmesg 查看驱动 | 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-010-rpi-wiring-motor-S3-8267 |
| 快照 4（电机/执行器） | H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） | gpiodetect | H 桥发烫（无死区/续流或电机超流） | R04-010-rpi-wiring-motor-S4-5061 |
| 快照 5（电机/执行器） | 编码器/限位输入（GPIO + libgpiod 中断） | HAT 驱动/overlay 配置 | gpioinfo | GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | R04-010-rpi-wiring-motor-S5-8240 |
| 快照 6（电机/执行器） | 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | gpioset | PWM 通道/引脚映射与板级引脚图不符 | R04-010-rpi-wiring-motor-S6-8513 |
| 快照 7（电机/执行器） | 独立电机电源 5V/12V 与 GND（与板卡共地） | /dev/gpiochip0（libgpiod） | ls /sys/class/pwm/ | 编码器丢步（无上拉/去抖/中断处理延迟） | R04-010-rpi-wiring-motor-S7-8221 |
| 快照 8（电机/执行器） | 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 设备树 pwm/gpio 节点 | i2cdetect -y 1（HAT/电流传感器） | 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-010-rpi-wiring-motor-S8-1526 |
| 快照 9（电机/执行器） | PWM 通道输出（经 HAT/驱动板到 H 桥） | /sys/class/i2c-dev/ | systemctl status / dmesg 查看驱动 | 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-010-rpi-wiring-motor-S9-8986 |
| 快照 10（电机/执行器） | H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） | gpiodetect | H 桥发烫（无死区/续流或电机超流） | R04-010-rpi-wiring-motor-S10-6479 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 11444Hz DUTY 82% I 1294mA 0x43` | 电机 PWM/占空比/电流记录模板 | R04-010-V250 |
| V2 | `PWM 15337Hz DUTY 39% I 2484mA 0xD3` | 电机 PWM/占空比/电流记录模板 | R04-010-V402 |
| V3 | `PWM 12594Hz DUTY 29% I 360mA 0xBB` | 电机 PWM/占空比/电流记录模板 | R04-010-V485 |
| V4 | `PWM 6884Hz DUTY 85% I 1663mA 0x6C` | 电机 PWM/占空比/电流记录模板 | R04-010-V053 |
| V5 | `PWM 760Hz DUTY 28% I 1894mA 0xCB` | 电机 PWM/占空比/电流记录模板 | R04-010-V399 |
| V6 | `PWM 1963Hz DUTY 59% I 2600mA 0xCA` | 电机 PWM/占空比/电流记录模板 | R04-010-V479 |
| V7 | `PWM 794Hz DUTY 5% I 2808mA 0x87` | 电机 PWM/占空比/电流记录模板 | R04-010-V845 |
| V8 | `PWM 17000Hz DUTY 93% I 1972mA 0x0E` | 电机 PWM/占空比/电流记录模板 | R04-010-V108 |
| V9 | `PWM 18408Hz DUTY 7% I 2015mA 0x4A` | 电机 PWM/占空比/电流记录模板 | R04-010-V859 |
| V10 | `PWM 4372Hz DUTY 30% I 1373mA 0xEA` | 电机 PWM/占空比/电流记录模板 | R04-010-V550 |

## 来源与口径

- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- Broadcom BCM2711/BCM2712 ARM Peripherals Datasheet（GPIO/PWM/UART/SPI/I2C 章节）
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档
- Linux 6.6 LTS / 6.12 内核 pinctrl-bcm2835 与 RP1 pinctrl 文档（2026-12 核验）

- 口径说明（R04-010-rpi-wiring-motor）：适用 Raspberry Pi CM4，主题「H 桥互补 PWM 与死区（接线与保护）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-011（同系列同表型）](./r04-rpi-wiring-011.md)
- [上一轮同类速查表 R03](./r03-rpi-wiring-010.md)
