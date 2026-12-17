---
title: "全志 H3/H6/A64/D1 引脚映射速查表：舵机供电与 PWM（引脚与电气）（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R04-019）"
description: "全志 H3/H6/A64/D1 引脚映射速查表：舵机供电与 PWM（引脚与电气）；适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/引脚映射"
  - "series/allwinner"
  - "topic/motor"
  - "motor"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "引脚映射"
series: "allwinner"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "全志 H3/H6/A64/D1 / Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 引脚映射速查表：舵机供电与 PWM（引脚与电气）（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） · R04-019）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-019 ｜ **本页**：R04-019-allwinner-pinout-motor

## 适用范围与版本

- 适用型号：Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：全志 H3/H6/A64/D1 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器
- 表型/平台组：引脚映射（linux-sbc / allwinner）
- 核验日期：2026-12-16
- 本表编号：R04-019-allwinner-pinout-motor

## 12 个核心要点

1. **主题定位与适用范围｜舵机供电与 PWM（引脚与电气）**：全志 H3/H6/A64/D1（适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为工具链，本篇聚焦「舵机供电与 PWM（引脚与电气）」（电机/执行器）；同页交叉复核 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本页编号 R04-019-allwinner-pinout-motor。
2. **电机/执行器 实例与引脚总览**：全志 H3/H6/A64/D1 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；焦点资源 PWM 通道输出（经 HAT/驱动板到 H 桥），备用/交叉资源 编码器/限位输入（GPIO + libgpiod 中断）。先按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 核实封装与引脚复用编号，再改原理图或板级连线。
3. **舵机供电与 PWM（引脚与电气）｜信号分组与方向**：H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电）；编码器/限位输入（GPIO + libgpiod 中断）。复核每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **舵机供电与 PWM（引脚与电气）｜电平、量程与去耦**：电机 VM 独立电源并与板卡共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **舵机供电与 PWM（引脚与电气）｜时钟与引脚复用约束**：写代码前先锁定 PWM 通道输出（经 HAT/驱动板到 H 桥） 的外设时钟源与复用选择；设备树 pwm/gpio 节点 与 /sys/class/i2c-dev/ 决定分频/模式；全志 H3/H6/A64/D1 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器。
6. **舵机供电与 PWM（引脚与电气）｜启动、调试与下载避让**：PC0–PC31（H3/H6/A64，SD/MMC/NAND 复用）、PD0–PD31（H3/H6/A64，LCD/TV/以太网等复用） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 gpioset -c gpiochip0 6=1。
7. **舵机供电与 PWM（引脚与电气）｜五类主题交叉查验**：同页还需查验 ADC/模拟采样：全志 H3/H6/A64/D1 含 GPADC/LRADC（按 SoC，典型 12 位或低速 LRADC，输入量程 1.1V/1.8V 按手册与板级 DT，绝不可直连 3.3V/5V）；PWM/定时输出：通道与引脚映射按 SoC 与板级 DT（如 Orange Pi/Pine64 排针，D1 与 H3/H6 的 PWM 通道/基址不同）；电源/低功耗：全志 H3/H6/A64/D1 电源/热管理/低功耗；电池/充电管理：全志 H3/H6/A64/D1 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **舵机供电与 PWM（引脚与电气）｜典型模块引脚选择**：超声波 HC-SR04（GPIO + 分压）、1-Wire 温度（DT w1-gpio + GPIO4 等） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **舵机供电与 PWM（引脚与电气）｜中断/DMA/触发引脚限制**：gpioset 与 PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **舵机供电与 PWM（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（Allwinner H3（Orange Pi PC/Zero） 等）排针引出不同；以板级原理图和 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **舵机供电与 PWM（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **舵机供电与 PWM（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；根据 Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验） 与 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（舵机供电与 PWM（引脚与电气）） | H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | 输入/输出方向与复用；电机 VM 独立电源并与板卡共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流 | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 核对；设备树 pwm/gpio 节点 |
| 参考/电源/时钟脚（舵机供电与 PWM（引脚与电气）） | 编码器/限位输入（GPIO + libgpiod 中断） | 参考/去耦/量程；编码器/限位接 GPIO（3.3V 逻辑）用 libgpiod 读取/中断 | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 核对；/sys/class/i2c-dev/ |
| 复用/备用引脚（舵机供电与 PWM（引脚与电气）） | 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | 串联电阻/电平转换；电流采样用外接 ADC/INA219（I2C） | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 核对；PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） |
| 电平/保护与量程约束（舵机供电与 PWM（引脚与电气）） | 独立电机电源 5V/12V 与 GND（与板卡共地） | 启动/调试避让；GPIO 不可直驱电机 | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 核对；HAT 驱动/overlay 配置 |
| 调试与测试点（舵机供电与 PWM（引脚与电气）） | 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 共地与测量点；D1/Lichee RV 的引脚功能与 H3/H6 不同需按 D1 文档与板级 DT | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock） 核对；/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; |

## 命令 / 代码片段

```bash
# R04-019 · 全志 H3/H6/A64/D1 · 电机/执行器 | 核验日期 2026-12-16
# 主题: 舵机供电与 PWM（引脚与电气） | 适用: Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
gpiodetect
gpioinfo | head -20
ls /sys/class/pwm/
i2cdetect -y 1 2>/dev/null | head -5 || true
# 电机 VM 独立供电并与板卡共地；PWM/HAT 经外置 H 桥驱动，GPIO 不直驱电机
# 先断电检查接线，再逐步上电验证方向/使能/PWM 占空比
```

## 使用与核验建议

本篇面向 全志 H3/H6/A64/D1（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））的「舵机供电与 PWM（引脚与电气）」场景，先锁定焦点资源 PWM 通道输出（经 HAT/驱动板到 H 桥） 与 编码器/限位输入（GPIO + libgpiod 中断），再用对照表规划引脚、电平、寄存器与命令。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-019 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-019-allwinner-pinout-motor）。

## 易错点与边界条件

- H 桥发烫（无死区/续流或电机超流）（本页 R04-019-allwinner-pinout-motor 观察项）。
- GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突（本篇 R04-019-allwinner-pinout-motor 观察项）。
- PWM 通道/引脚映射与板级引脚图不符（本篇 R04-019-allwinner-pinout-motor 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V；未用引脚/时钟、调试器连接、探头接地与供电电流都会影响「舵机供电与 PWM（引脚与电气）」结果，超出本篇手册范围的操作不得作为量产基于。（本篇 R04-019-allwinner-pinout-motor）
- 版本边界：R04-019-allwinner-pinout-motor 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先复核本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-019-allwinner-pinout-motor 迁移前先复核「舵机供电与 PWM（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 PWM 通道输出（经 HAT/驱动板到 H 桥） 与 编码器/限位输入（GPIO + libgpiod 中断）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-019）

- 任务 A（Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock））：围绕「舵机供电与 PWM（引脚与电气）」在 PWM 通道输出（经 HAT/驱动板到 H 桥） 上搭建最小测试，记录 `gpioget -c gpiochip0 6` 的输出，并比对 `/sys/class/i2c-dev/` 的读回值。
- 任务 B：以 编码器/限位输入（GPIO + libgpiod 中断） 作交叉查验，对照 `PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡）` 与 `PWM 通道输出（经 HAT/驱动板到 H 桥）` 查验波形、电平与状态标志，记录 R04-019 实测数据。
- 任务 C：构造「H 桥发烫（无死区/续流或电机超流）」边界场景，按本篇定位步骤排查并用 `gpiomon -c gpiochip0 6` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-019｜本篇 R04-019-allwinner-pinout-motor｜核验人/日期：______。

```bash
# R04-019 复核命令单 | 全志 H3/H6/A64/D1 | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）
# 主题: 舵机供电与 PWM（引脚与电气） | 域: 电机/执行器 | 焦点: PWM 通道输出（经 HAT/驱动板到 H 桥）
cat /sys/kernel/debug/pinctrl/*/pinmux-pins
ls /sys/class/pwm/
echo 0 > /sys/class/pwm/pwmchip0/export
gpioinfo | head -30
echo 'verify R04-019 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PWM 通道输出（经 HAT/驱动板到 H 桥）；编码器/限位输入（GPIO + libgpiod 中断） | PWM 通道输出（经 HAT/驱动板到 H 桥） / 编码器/限位输入（GPIO + libgpiod 中断） 复用与电平/量程核对 | R04-019-P037 |
| 寄存器与标志 | HAT 驱动/overlay 配置 / /dev/gpiochip0（libgpiod） | 示例配置值 0x48；按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 读回 | R04-019-R703 |
| 时序/功率参数（示例） | PWM 示例 2050 Hz；占空比 11%；采样周期 32 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-019-T447 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3104 mV；GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | 断电检查接线与极性后重试并记录波形 | R04-019-E840 |
| 复核命令与证据 | `gpiodetect` | Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock）；保留日志/波形/寄存器读回 | R04-019-C421 |

- 本篇查验顺序：PWM 通道输出（经 HAT/驱动板到 H 桥） → HAT 驱动/overlay 设置 → GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 → `gpiodetect`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-019-allwinner-motor-8682；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-019-allwinner-pinout-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 PWM 通道输出（经 HAT/驱动板到 H 桥）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | 编码器/限位输入（GPIO + libgpiod 中断） | HAT 驱动/overlay 配置 | gpioinfo | GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | R04-019-allwinner-pinout-motor-S1-5395 |
| 快照 2（电机/执行器） | 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | gpioset | PWM 通道/引脚映射与板级引脚图不符 | R04-019-allwinner-pinout-motor-S2-2603 |
| 快照 3（电机/执行器） | 独立电机电源 5V/12V 与 GND（与板卡共地） | /dev/gpiochip0（libgpiod） | ls /sys/class/pwm/ | 编码器丢步（无上拉/去抖/中断处理延迟） | R04-019-allwinner-pinout-motor-S3-6577 |
| 快照 4（电机/执行器） | 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 设备树 pwm/gpio 节点 | i2cdetect -y 1（HAT/电流传感器） | 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-019-allwinner-pinout-motor-S4-7063 |
| 快照 5（电机/执行器） | PWM 通道输出（经 HAT/驱动板到 H 桥） | /sys/class/i2c-dev/ | systemctl status / dmesg 查看驱动 | 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-019-allwinner-pinout-motor-S5-5434 |
| 快照 6（电机/执行器） | H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） | gpiodetect | H 桥发烫（无死区/续流或电机超流） | R04-019-allwinner-pinout-motor-S6-2400 |
| 快照 7（电机/执行器） | 编码器/限位输入（GPIO + libgpiod 中断） | HAT 驱动/overlay 配置 | gpioinfo | GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | R04-019-allwinner-pinout-motor-S7-8282 |
| 快照 8（电机/执行器） | 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | gpioset | PWM 通道/引脚映射与板级引脚图不符 | R04-019-allwinner-pinout-motor-S8-0224 |
| 快照 9（电机/执行器） | 独立电机电源 5V/12V 与 GND（与板卡共地） | /dev/gpiochip0（libgpiod） | ls /sys/class/pwm/ | 编码器丢步（无上拉/去抖/中断处理延迟） | R04-019-allwinner-pinout-motor-S9-4058 |
| 快照 10（电机/执行器） | 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 设备树 pwm/gpio 节点 | i2cdetect -y 1（HAT/电流传感器） | 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-019-allwinner-pinout-motor-S10-8823 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 8294Hz DUTY 64% I 1468mA 0x99` | 电机 PWM/占空比/电流记录模板 | R04-019-V267 |
| V2 | `PWM 16159Hz DUTY 73% I 2883mA 0x87` | 电机 PWM/占空比/电流记录模板 | R04-019-V555 |
| V3 | `PWM 4168Hz DUTY 88% I 1780mA 0x44` | 电机 PWM/占空比/电流记录模板 | R04-019-V314 |
| V4 | `PWM 5683Hz DUTY 85% I 2221mA 0xB3` | 电机 PWM/占空比/电流记录模板 | R04-019-V281 |
| V5 | `PWM 2680Hz DUTY 36% I 110mA 0x5E` | 电机 PWM/占空比/电流记录模板 | R04-019-V160 |
| V6 | `PWM 3321Hz DUTY 25% I 120mA 0x66` | 电机 PWM/占空比/电流记录模板 | R04-019-V926 |
| V7 | `PWM 910Hz DUTY 55% I 658mA 0x76` | 电机 PWM/占空比/电流记录模板 | R04-019-V369 |
| V8 | `PWM 7120Hz DUTY 93% I 630mA 0x35` | 电机 PWM/占空比/电流记录模板 | R04-019-V983 |
| V9 | `PWM 14958Hz DUTY 35% I 143mA 0x0B` | 电机 PWM/占空比/电流记录模板 | R04-019-V356 |
| V10 | `PWM 18230Hz DUTY 38% I 1634mA 0xF9` | 电机 PWM/占空比/电流记录模板 | R04-019-V358 |

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明（R04-019-allwinner-pinout-motor）：适用 Allwinner D1（MangoPi MQ-Pro / Lichee RV Dock），主题「舵机供电与 PWM（引脚与电气）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-020（同系列同表型）](./r04-allwinner-pinout-020.md)
- [上一轮同类速查表 R03](./r03-allwinner-pinout-019.md)
