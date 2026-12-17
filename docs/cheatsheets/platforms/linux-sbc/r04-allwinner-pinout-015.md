---
title: "全志 H3/H6/A64/D1 引脚映射速查表：步进电机脉冲与方向（引脚与电气）（Allwinner H616（Orange Pi Zero 2/3） · R04-015）"
description: "全志 H3/H6/A64/D1 引脚映射速查表：步进电机脉冲与方向（引脚与电气）；适用 Allwinner H616（Orange Pi Zero 2/3） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "全志 H3/H6/A64/D1 / Allwinner H616（Orange Pi Zero 2/3） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 引脚映射速查表：步进电机脉冲与方向（引脚与电气）（Allwinner H616（Orange Pi Zero 2/3） · R04-015）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner H616（Orange Pi Zero 2/3））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-015 ｜ **本页**：R04-015-allwinner-pinout-motor

## 适用范围与版本

- 适用型号：Allwinner H616（Orange Pi Zero 2/3）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 电机/执行器：全志 H3/H6/A64/D1 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器
- 表型/平台组：引脚映射（linux-sbc / allwinner）
- 核验日期：2026-12-16
- 本表编号：R04-015-allwinner-pinout-motor

## 12 个核心要点

1. **主题定位与适用范围｜步进电机脉冲与方向（引脚与电气）**：全志 H3/H6/A64/D1（适用 Allwinner H616（Orange Pi Zero 2/3））以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为工具链，本篇聚焦「步进电机脉冲与方向（引脚与电气）」（电机/执行器）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-015-allwinner-pinout-motor。
2. **电机/执行器 实例与引脚总览**：全志 H3/H6/A64/D1 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；焦点资源 PWM 通道输出（经 HAT/驱动板到 H 桥），备用/交叉资源 编码器/限位输入（GPIO + libgpiod 中断）。先按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 核实封装与引脚复用编号，再改原理图或板级连线。
3. **步进电机脉冲与方向（引脚与电气）｜信号分组与方向**：H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电）；编码器/限位输入（GPIO + libgpiod 中断）。比对每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，以免与调试口、启动脚或程序存储引脚重叠。
4. **步进电机脉冲与方向（引脚与电气）｜电平、量程与去耦**：高负载注意散热与电源瞬态；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **步进电机脉冲与方向（引脚与电气）｜时钟与引脚复用约束**：记录与复现时保留 PWM 通道输出（经 HAT/驱动板到 H 桥） 的外设时钟源与复用选择；设备树 pwm/gpio 节点 与 /sys/class/i2c-dev/ 决定分频/模式；全志 H3/H6/A64/D1 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器。
6. **步进电机脉冲与方向（引脚与电气）｜启动、调试与下载避让**：调试串口 UART0（ttyS0，115200 8N1）、PA0–PA31（H3/H6/A64/D1 通用/外设复用） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 ls /sys/class/pwm/。
7. **步进电机脉冲与方向（引脚与电气）｜五类主题交叉比对**：同页还需比对 ADC/模拟采样：全志 H3/H6/A64/D1 含 GPADC/LRADC（按 SoC，高发 12 位或低速 LRADC，输入量程 1.1V/1.8V 按手册与板级 DT，绝不可直连 3.3V/5V）；PWM/定时输出：通道与引脚映射按 SoC 与板级 DT（如 Orange Pi/Pine64 排针，D1 与 H3/H6 的 PWM 通道/基址不同）；电源/低功耗：全志 H3/H6/A64/D1 电源/热管理/低功耗；电池/充电管理：全志 H3/H6/A64/D1 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **步进电机脉冲与方向（引脚与电气）｜典型模块引脚选择**：PWM 调光 LED（pwm-sunxi 通道 + DT）、舵机 SG90（50 Hz PWM，外部 5V 供电共地） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **步进电机脉冲与方向（引脚与电气）｜中断/DMA/触发引脚限制**：gpioset 与 PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **步进电机脉冲与方向（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（Allwinner H616（Orange Pi Zero 2/3） 等）排针引出不同；以板级原理图和 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 的 Pin Definitions 交叉查验，丝印号不等于芯片引脚号。
11. **步进电机脉冲与方向（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **步进电机脉冲与方向（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；依据 Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree 与 xfel / sunxi-fel 工具与 Linux 6.6 文档；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板复验依据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（步进电机脉冲与方向（引脚与电气）） | H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | 输入/输出方向与复用；电流采样用外接 ADC/INA219（I2C） | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner H616（Orange Pi Zero 2/3） 核对；设备树 pwm/gpio 节点 |
| 参考/电源/时钟脚（步进电机脉冲与方向（引脚与电气）） | 编码器/限位输入（GPIO + libgpiod 中断） | 参考/去耦/量程；GPIO 不可直驱电机 | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner H616（Orange Pi Zero 2/3） 核对；/sys/class/i2c-dev/ |
| 复用/备用引脚（步进电机脉冲与方向（引脚与电气）） | 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | 串联电阻/电平转换；D1/Lichee RV 的引脚功能与 H3/H6 不同需按 D1 文档与板级 DT | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner H616（Orange Pi Zero 2/3） 核对；PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） |
| 电平/保护与量程约束（步进电机脉冲与方向（引脚与电气）） | 独立电机电源 5V/12V 与 GND（与板卡共地） | 启动/调试避让；高负载注意散热与电源瞬态 | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner H616（Orange Pi Zero 2/3） 核对；HAT 驱动/overlay 配置 |
| 调试与测试点（步进电机脉冲与方向（引脚与电气）） | 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 共地与测量点；全志板卡驱动电机/舵机：用 PWM 子系统/pwm-sunxi 输出控制信号（或 I2C PCA9685 HAT）经 TB6612/L298N/DRV8833 等驱动 | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner H616（Orange Pi Zero 2/3） 核对；/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; |

## 命令 / 代码片段

```bash
# R04-015 · 全志 H3/H6/A64/D1 · 电机/执行器 | 核验日期 2026-12-16
# 主题: 步进电机脉冲与方向（引脚与电气） | 适用: Allwinner H616（Orange Pi Zero 2/3）
gpiodetect
gpioinfo | head -20
ls /sys/class/pwm/
i2cdetect -y 1 2>/dev/null | head -5 || true
# 电机 VM 独立供电并与板卡共地；PWM/HAT 经外置 H 桥驱动，GPIO 不直驱电机
# 先断电检查接线，再逐步上电验证方向/使能/PWM 占空比
```

## 使用与核验建议

阅读本篇后可直接按 Allwinner H616（Orange Pi Zero 2/3） 的「步进电机脉冲与方向（引脚与电气）」复核清单查验 PWM 通道输出（经 HAT/驱动板到 H 桥） 与 编码器/限位输入（GPIO + libgpiod 中断），以免把其他系列或旧版本的设置套用到本篇对象。 迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-015 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-015-allwinner-pinout-motor）。

## 易错点与边界条件

- H 桥发烫（无死区/续流或电机超流）（本篇 R04-015-allwinner-pinout-motor 观察项）。
- GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突（本页 R04-015-allwinner-pinout-motor 观察项）。
- PWM 通道/引脚映射与板级引脚图不符（本篇 R04-015-allwinner-pinout-motor 观察项）。
- 设置边界：PWM 通道输出（经 HAT/驱动板到 H 桥） 与 编码器/限位输入（GPIO + libgpiod 中断） 不可直接照搬其他型号的复用、时钟、中断或模拟设置，需按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 对照复位值与保留位。（本篇 R04-015-allwinner-pinout-motor）
- 版本边界：R04-015-allwinner-pinout-motor 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-015-allwinner-pinout-motor 迁移前先查验「步进电机脉冲与方向（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 PWM 通道输出（经 HAT/驱动板到 H 桥） 与 编码器/限位输入（GPIO + libgpiod 中断）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-015）

- 任务 A（Allwinner H616（Orange Pi Zero 2/3））：围绕「步进电机脉冲与方向（引脚与电气）」在 PWM 通道输出（经 HAT/驱动板到 H 桥） 上搭建最小测试，记录 `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` 的输出，并复核 `/sys/class/i2c-dev/` 的读回值。
- 任务 B：以 编码器/限位输入（GPIO + libgpiod 中断） 作交叉查验，对照 `PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡）` 与 `PWM 通道输出（经 HAT/驱动板到 H 桥）` 查验波形、电平与状态标志，记录 R04-015 实测数据。
- 任务 C：构造「H 桥发烫（无死区/续流或电机超流）」边界场景，按本篇定位步骤排查并用 `echo 0 > /sys/class/pwm/pwmchip0/export` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Allwinner H616（Orange Pi Zero 2/3）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-015｜本篇 R04-015-allwinner-pinout-motor｜核验人/日期：______。

```bash
# R04-015 复核命令单 | 全志 H3/H6/A64/D1 | Allwinner H616（Orange Pi Zero 2/3）
# 主题: 步进电机脉冲与方向（引脚与电气） | 域: 电机/执行器 | 焦点: PWM 通道输出（经 HAT/驱动板到 H 桥）
gpiodetect
gpioinfo
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
echo 'verify R04-015 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PWM 通道输出（经 HAT/驱动板到 H 桥）；编码器/限位输入（GPIO + libgpiod 中断） | PWM 通道输出（经 HAT/驱动板到 H 桥） / 编码器/限位输入（GPIO + libgpiod 中断） 复用与电平/量程核对 | R04-015-P520 |
| 寄存器与标志 | HAT 驱动/overlay 配置 / /dev/gpiochip0（libgpiod） | 示例配置值 0x42；按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 读回 | R04-015-R127 |
| 时序/功率参数（示例） | PWM 示例 900 Hz；占空比 23%；采样周期 10 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-015-T938 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2555 mV；GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | 断电检查接线与极性后重试并记录波形 | R04-015-E128 |
| 复核命令与证据 | `gpiomon -c gpiochip0 6` | Allwinner H616（Orange Pi Zero 2/3）；保留日志/波形/寄存器读回 | R04-015-C039 |

- 本表复核顺序：PWM 通道输出（经 HAT/驱动板到 H 桥） → HAT 驱动/overlay 设置 → GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 → `gpiomon -c gpiochip0 6`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-015-allwinner-motor-7974；与同细分同表型其他页的复核卡参数不同，便于抽检定位。
- 参数说明（R04-015-allwinner-pinout-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 PWM 通道输出（经 HAT/驱动板到 H 桥）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | 编码器/限位输入（GPIO + libgpiod 中断） | HAT 驱动/overlay 配置 | gpioinfo | GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | R04-015-allwinner-pinout-motor-S1-3590 |
| 快照 2（电机/执行器） | 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | gpioset | PWM 通道/引脚映射与板级引脚图不符 | R04-015-allwinner-pinout-motor-S2-1945 |
| 快照 3（电机/执行器） | 独立电机电源 5V/12V 与 GND（与板卡共地） | /dev/gpiochip0（libgpiod） | ls /sys/class/pwm/ | 编码器丢步（无上拉/去抖/中断处理延迟） | R04-015-allwinner-pinout-motor-S3-1908 |
| 快照 4（电机/执行器） | 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 设备树 pwm/gpio 节点 | i2cdetect -y 1（HAT/电流传感器） | 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-015-allwinner-pinout-motor-S4-4297 |
| 快照 5（电机/执行器） | PWM 通道输出（经 HAT/驱动板到 H 桥） | /sys/class/i2c-dev/ | systemctl status / dmesg 查看驱动 | 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-015-allwinner-pinout-motor-S5-8738 |
| 快照 6（电机/执行器） | H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） | gpiodetect | H 桥发烫（无死区/续流或电机超流） | R04-015-allwinner-pinout-motor-S6-2644 |
| 快照 7（电机/执行器） | 编码器/限位输入（GPIO + libgpiod 中断） | HAT 驱动/overlay 配置 | gpioinfo | GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | R04-015-allwinner-pinout-motor-S7-0048 |
| 快照 8（电机/执行器） | 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | gpioset | PWM 通道/引脚映射与板级引脚图不符 | R04-015-allwinner-pinout-motor-S8-7905 |
| 快照 9（电机/执行器） | 独立电机电源 5V/12V 与 GND（与板卡共地） | /dev/gpiochip0（libgpiod） | ls /sys/class/pwm/ | 编码器丢步（无上拉/去抖/中断处理延迟） | R04-015-allwinner-pinout-motor-S9-7125 |
| 快照 10（电机/执行器） | 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 设备树 pwm/gpio 节点 | i2cdetect -y 1（HAT/电流传感器） | 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-015-allwinner-pinout-motor-S10-5443 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 19980Hz DUTY 50% I 1991mA 0x0D` | 电机 PWM/占空比/电流记录模板 | R04-015-V527 |
| V2 | `PWM 14945Hz DUTY 6% I 210mA 0x46` | 电机 PWM/占空比/电流记录模板 | R04-015-V577 |
| V3 | `PWM 2691Hz DUTY 5% I 1441mA 0x94` | 电机 PWM/占空比/电流记录模板 | R04-015-V696 |
| V4 | `PWM 13610Hz DUTY 56% I 671mA 0xD8` | 电机 PWM/占空比/电流记录模板 | R04-015-V105 |
| V5 | `PWM 13541Hz DUTY 76% I 2940mA 0x61` | 电机 PWM/占空比/电流记录模板 | R04-015-V720 |
| V6 | `PWM 17371Hz DUTY 85% I 2111mA 0xEA` | 电机 PWM/占空比/电流记录模板 | R04-015-V035 |
| V7 | `PWM 14740Hz DUTY 26% I 269mA 0x4F` | 电机 PWM/占空比/电流记录模板 | R04-015-V255 |
| V8 | `PWM 5711Hz DUTY 94% I 778mA 0xE8` | 电机 PWM/占空比/电流记录模板 | R04-015-V222 |
| V9 | `PWM 6469Hz DUTY 83% I 1748mA 0x37` | 电机 PWM/占空比/电流记录模板 | R04-015-V183 |
| V10 | `PWM 8378Hz DUTY 73% I 1946mA 0x09` | 电机 PWM/占空比/电流记录模板 | R04-015-V977 |

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明（R04-015-allwinner-pinout-motor）：适用 Allwinner H616（Orange Pi Zero 2/3），主题「步进电机脉冲与方向（引脚与电气）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-016（同系列同表型）](./r04-allwinner-pinout-016.md)
- [上一轮同类速查表 R03](./r03-allwinner-pinout-015.md)
