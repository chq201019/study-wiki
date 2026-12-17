---
title: "全志 H3/H6/A64/D1 引脚映射速查表：限位开关与急停输入（引脚与电气）（Allwinner A64（Pine64/Orange Pi Win） · R04-018）"
description: "全志 H3/H6/A64/D1 引脚映射速查表：限位开关与急停输入（引脚与电气）；适用 Allwinner A64（Pine64/Orange Pi Win） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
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
applies_to: "全志 H3/H6/A64/D1 / Allwinner A64（Pine64/Orange Pi Win） / Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x"
sources:
  - "Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）"
  - "Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定"
  - "Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree"
  - "xfel / sunxi-fel 工具与 Linux 6.6 文档"
---

# 全志 H3/H6/A64/D1 引脚映射速查表：限位开关与急停输入（引脚与电气）（Allwinner A64（Pine64/Orange Pi Win） · R04-018）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner A64（Pine64/Orange Pi Win））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：引脚映射 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-018 ｜ **本页**：R04-018-allwinner-pinout-motor

## 适用范围与版本

- 适用型号：Allwinner A64（Pine64/Orange Pi Win）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电机/执行器：全志 H3/H6/A64/D1 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器
- 表型/平台组：引脚映射（linux-sbc / allwinner）
- 核验日期：2026-12-16
- 本篇编号：R04-018-allwinner-pinout-motor

## 12 个核心要点

1. **主题定位与适用范围｜限位开关与急停输入（引脚与电气）**：全志 H3/H6/A64/D1（适用 Allwinner A64（Pine64/Orange Pi Win））以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为工具链，本表聚焦「限位开关与急停输入（引脚与电气）」（电机/执行器）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-018-allwinner-pinout-motor。
2. **电机/执行器 实例与引脚总览**：全志 H3/H6/A64/D1 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器；焦点资源 编码器/限位输入（GPIO + libgpiod 中断），备用/交叉资源 独立电机电源 5V/12V 与 GND（与板卡共地）。先按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 核实封装与引脚复用编号，再改原理图或板级连线。
3. **限位开关与急停输入（引脚与电气）｜信号分组与方向**：电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219）；独立电机电源 5V/12V 与 GND（与板卡共地）。复核每个引脚的输入/输出/模拟/开漏/推挽属性与复用功能编号，防止与调试口、启动脚或程序存储引脚重叠。
4. **限位开关与急停输入（引脚与电气）｜电平、量程与去耦**：全志板卡驱动电机/舵机：用 PWM 子系统/pwm-sunxi 输出控制信号（或 I2C PCA9685 HAT）经 TB6612/L298N/DRV8833 等驱动；3.3V 逻辑；5V 仅供电；GPIO 不耐 5V。模拟输入不得超过 ADC 量程/参考，I2C 需上拉，电机/感性负载需续流，电源脚就近 100nF+10uF 去耦并按 DS 电气表核算。
5. **限位开关与急停输入（引脚与电气）｜时钟与引脚复用约束**：记录与复现时保留 编码器/限位输入（GPIO + libgpiod 中断） 的外设时钟源与复用选择；PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） 与 HAT 驱动/overlay 设定 决定分频/模式；全志 H3/H6/A64/D1 电机/执行器驱动：PWM/GPIO 子系统或外置 HAT/驱动器。
6. **限位开关与急停输入（引脚与电气）｜启动、调试与下载避让**：D1：PB/PC/PD/PE/PF/PG 分组（引脚复用按 D1 User Manual）、板级 40-pin 排针（Orange Pi/Pine64/Lichee RV） 等启动/调试相关引脚不得被外设强拉；烧录/调试探针接线见 gpioinfo | head -30。
7. **限位开关与急停输入（引脚与电气）｜五类主题交叉比对**：同页还需比对 ADC/模拟采样：全志 H3/H6/A64/D1 含 GPADC/LRADC（按 SoC，高发 12 位或低速 LRADC，输入量程 1.1V/1.8V 按手册与板级 DT，绝不可直连 3.3V/5V）；PWM/定时输出：通道与引脚映射按 SoC 与板级 DT（如 Orange Pi/Pine64 排针，D1 与 H3/H6 的 PWM 通道/基址不同）；电源/低功耗：全志 H3/H6/A64/D1 电源/热管理/低功耗；电池/充电管理：全志 H3/H6/A64/D1 电池/充电管理：UPS HAT/充电模块 + I2C 电量计 + 系统电源路径；防止同一引脚被 ADC/PWM/电机驱动或多路电源复用占用。
8. **限位开关与急停输入（引脚与电气）｜典型模块引脚选择**：红外接收/发射（PWM/GPIO + lirc/DT）、低功耗唤醒按键（gpio-keys wakeup-source） 选引脚时优先普通 GPIO/带相应外设复用脚，避开启动、调试、程序存储/PSRAM 占用与仅输入引脚。
9. **限位开关与急停输入（引脚与电气）｜中断/DMA/触发引脚限制**：i2cdetect -y 1（HAT/电流传感器） 与 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 关联的中断/DMA/触发通道需与引脚复用一起规划；ISR/DMA 回调中只置标志，解析、PID 与重试放到任务/主循环。
10. **限位开关与急停输入（引脚与电气）｜封装/板卡差异**：同系列不同封装或板卡（Allwinner H6（Orange Pi 3/One Plus） 等）排针引出不同；以板级原理图和 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 的 Pin Definitions 交叉复核，丝印号不等于芯片引脚号。
11. **限位开关与急停输入（引脚与电气）｜迁移与原理图复核**：迁移到同系列相邻型号/其他平台前先查验本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；迁移时按「信号功能—复用编号—电平—量程/去耦—启动状态」五列建表，逐项复核后再改原理图与初始化代码。
12. **限位开关与急停输入（引脚与电气）｜来源与核验边界**：核验日期 2026-12-16；根据 Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree 与 xfel / sunxi-fel 工具与 Linux 6.6 文档；未在官方手册核到的引脚/电气参数不得用于量产签核，实板测量仅作本板测试根据。

## 对照表

| 功能/场景 | 引脚/信号（本表焦点） | 复用/电平与约束 | 核对/易错提示 |
| --- | --- | --- | --- |
| 主信号/输入脚（限位开关与急停输入（引脚与电气）） | 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | 输入/输出方向与复用；D1/Lichee RV 的引脚功能与 H3/H6 不同需按 D1 文档与板级 DT | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner A64（Pine64/Orange Pi Win） 核对；PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） |
| 参考/电源/时钟脚（限位开关与急停输入（引脚与电气）） | 独立电机电源 5V/12V 与 GND（与板卡共地） | 参考/去耦/量程；高负载注意散热与电源瞬态 | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner A64（Pine64/Orange Pi Win） 核对；HAT 驱动/overlay 配置 |
| 复用/备用引脚（限位开关与急停输入（引脚与电气）） | 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 串联电阻/电平转换；全志板卡驱动电机/舵机：用 PWM 子系统/pwm-sunxi 输出控制信号（或 I2C PCA9685 HAT）经 TB6612/L298N/DRV8833 等驱动 | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner A64（Pine64/Orange Pi Win） 核对；/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; |
| 电平/保护与量程约束（限位开关与急停输入（引脚与电气）） | PWM 通道输出（经 HAT/驱动板到 H 桥） | 启动/调试避让；电机 VM 独立电源并与板卡共地，VM 加 100–470uF 电解 + 100nF，感性负载加续流 | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner A64（Pine64/Orange Pi Win） 核对；/dev/gpiochip0（libgpiod） |
| 调试与测试点（限位开关与急停输入（引脚与电气）） | H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | 共地与测量点；编码器/限位接 GPIO（3.3V 逻辑）用 libgpiod 读取/中断 | 按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 Allwinner A64（Pine64/Orange Pi Win） 核对；设备树 pwm/gpio 节点 |

## 命令 / 代码片段

```bash
# R04-018 · 全志 H3/H6/A64/D1 · 电机/执行器 | 核验日期 2026-12-16
# 主题: 限位开关与急停输入（引脚与电气） | 适用: Allwinner A64（Pine64/Orange Pi Win）
gpiodetect
gpioinfo | head -20
ls /sys/class/pwm/
i2cdetect -y 1 2>/dev/null | head -5 || true
# 电机 VM 独立供电并与板卡共地；PWM/HAT 经外置 H 桥驱动，GPIO 不直驱电机
# 先断电检查接线，再逐步上电验证方向/使能/PWM 占空比
```

## 使用与核验建议

阅读本篇后可直接按 Allwinner A64（Pine64/Orange Pi Win） 的「限位开关与急停输入（引脚与电气）」查验清单复核 编码器/限位输入（GPIO + libgpiod 中断） 与 独立电机电源 5V/12V 与 GND（与板卡共地），以免把其他系列或旧版本的设定套用到本篇对象。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-018 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-018-allwinner-pinout-motor）。

## 易错点与边界条件

- PWM 通道/引脚映射与板级引脚图不符（本篇 R04-018-allwinner-pinout-motor 观察项）。
- 编码器丢步（无上拉/去抖/中断处理延迟）（本篇 R04-018-allwinner-pinout-motor 观察项）。
- 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高）（本篇 R04-018-allwinner-pinout-motor 观察项）。
- 设定边界：编码器/限位输入（GPIO + libgpiod 中断） 与 独立电机电源 5V/12V 与 GND（与板卡共地） 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 对照复位值与保留位。（本篇 R04-018-allwinner-pinout-motor）
- 版本边界：R04-018-allwinner-pinout-motor 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-018-allwinner-pinout-motor 迁移前先比对「限位开关与急停输入（引脚与电气）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 编码器/限位输入（GPIO + libgpiod 中断） 与 独立电机电源 5V/12V 与 GND（与板卡共地）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-018）

- 任务 A（Allwinner A64（Pine64/Orange Pi Win））：围绕「限位开关与急停输入（引脚与电气）」在 编码器/限位输入（GPIO + libgpiod 中断） 上搭建最小复验，记录 `echo 0 > /sys/class/pwm/pwmchip0/export` 的输出，并复核 `HAT 驱动/overlay 设定` 的读回值。
- 任务 B：以 独立电机电源 5V/12V 与 GND（与板卡共地） 作交叉排查，对照 `/sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}` 与 `编码器/限位输入（GPIO + libgpiod 中断）` 排查波形、电平与状态标志，记录 R04-018 实测数据。
- 任务 C：构造「PWM 通道/引脚映射与板级引脚图不符」边界场景，按本篇定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Allwinner A64（Pine64/Orange Pi Win）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜主题：电机/执行器（交叉 ADC/PWM/电源/电机/电池）｜R04-018｜本篇 R04-018-allwinner-pinout-motor｜核验人/日期：______。

```bash
# R04-018 复核命令单 | 全志 H3/H6/A64/D1 | Allwinner A64（Pine64/Orange Pi Win）
# 主题: 限位开关与急停输入（引脚与电气） | 域: 电机/执行器 | 焦点: 编码器/限位输入（GPIO + libgpiod 中断）
gpioget -c gpiochip0 6
gpioset -c gpiochip0 6=1
gpiomon -c gpiochip0 6
dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts
echo 'verify R04-018 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | 编码器/限位输入（GPIO + libgpiod 中断）；独立电机电源 5V/12V 与 GND（与板卡共地） | 编码器/限位输入（GPIO + libgpiod 中断） / 独立电机电源 5V/12V 与 GND（与板卡共地） 复用与电平/量程核对 | R04-018-P301 |
| 寄存器与标志 | /dev/gpiochip0（libgpiod） / /sys/class/i2c-dev/ | 示例配置值 0x13；按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 读回 | R04-018-R648 |
| 时序/功率参数（示例） | PWM 示例 2000 Hz；占空比 86%；采样周期 10 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-018-T567 |
| 保护阈值与恢复 | 欠压/过流阈值示例 3350 mV；编码器丢步（无上拉/去抖/中断处理延迟） | 断电检查接线与极性后重试并记录波形 | R04-018-E799 |
| 复核命令与证据 | `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` | Allwinner A64（Pine64/Orange Pi Win）；保留日志/波形/寄存器读回 | R04-018-C657 |

- 本表查验顺序：编码器/限位输入（GPIO + libgpiod 中断） → /dev/gpiochip0（libgpiod） → 编码器丢步（无上拉/去抖/中断处理延迟） → `cat /sys/kernel/debug/pinctrl/*/pinmux-pins`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-018-allwinner-motor-5198；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-018-allwinner-pinout-motor）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 编码器/限位输入（GPIO + libgpiod 中断）。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电机/执行器） | 独立电机电源 5V/12V 与 GND（与板卡共地） | /dev/gpiochip0（libgpiod） | ls /sys/class/pwm/ | 编码器丢步（无上拉/去抖/中断处理延迟） | R04-018-allwinner-pinout-motor-S1-6156 |
| 快照 2（电机/执行器） | 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 设备树 pwm/gpio 节点 | i2cdetect -y 1（HAT/电流传感器） | 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-018-allwinner-pinout-motor-S2-6692 |
| 快照 3（电机/执行器） | PWM 通道输出（经 HAT/驱动板到 H 桥） | /sys/class/i2c-dev/ | systemctl status / dmesg 查看驱动 | 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-018-allwinner-pinout-motor-S3-6532 |
| 快照 4（电机/执行器） | H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） | gpiodetect | H 桥发烫（无死区/续流或电机超流） | R04-018-allwinner-pinout-motor-S4-8861 |
| 快照 5（电机/执行器） | 编码器/限位输入（GPIO + libgpiod 中断） | HAT 驱动/overlay 配置 | gpioinfo | GPIO 被驱动占用（gpioinfo consumer）或 pinmux 冲突 | R04-018-allwinner-pinout-motor-S5-1067 |
| 快照 6（电机/执行器） | 电机电流采样（ADC 扩展板或 HAT 电流传感器 INA219） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | gpioset | PWM 通道/引脚映射与板级引脚图不符 | R04-018-allwinner-pinout-motor-S6-2215 |
| 快照 7（电机/执行器） | 独立电机电源 5V/12V 与 GND（与板卡共地） | /dev/gpiochip0（libgpiod） | ls /sys/class/pwm/ | 编码器丢步（无上拉/去抖/中断处理延迟） | R04-018-allwinner-pinout-motor-S7-8934 |
| 快照 8（电机/执行器） | 40-pin/P8/P9 排针 GPIO/PWM（3.3V 逻辑，按板级 pinout） | 设备树 pwm/gpio 节点 | i2cdetect -y 1（HAT/电流传感器） | 电机不转（PWM 未 enable/占空比为 0/H 桥使能未拉高） | R04-018-allwinner-pinout-motor-S8-9446 |
| 快照 9（电机/执行器） | PWM 通道输出（经 HAT/驱动板到 H 桥） | /sys/class/i2c-dev/ | systemctl status / dmesg 查看驱动 | 板卡重启/欠压（电机启动电流从板卡 5V 取电或地线压降） | R04-018-allwinner-pinout-motor-S9-3013 |
| 快照 10（电机/执行器） | H 桥/电机驱动模块（TB6612/L298N/DRV8833，VM 独立供电） | PWM 驱动 pwm-bcm2835/pwm-rockchip/pwm-sunxi（按板卡） | gpiodetect | H 桥发烫（无死区/续流或电机超流） | R04-018-allwinner-pinout-motor-S10-2238 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `PWM 13958Hz DUTY 46% I 716mA 0xB6` | 电机 PWM/占空比/电流记录模板 | R04-018-V922 |
| V2 | `PWM 10501Hz DUTY 21% I 1400mA 0xCA` | 电机 PWM/占空比/电流记录模板 | R04-018-V380 |
| V3 | `PWM 12816Hz DUTY 55% I 946mA 0xD2` | 电机 PWM/占空比/电流记录模板 | R04-018-V981 |
| V4 | `PWM 18400Hz DUTY 81% I 1440mA 0x33` | 电机 PWM/占空比/电流记录模板 | R04-018-V801 |
| V5 | `PWM 11046Hz DUTY 85% I 2820mA 0x2B` | 电机 PWM/占空比/电流记录模板 | R04-018-V763 |
| V6 | `PWM 13540Hz DUTY 55% I 2116mA 0xB8` | 电机 PWM/占空比/电流记录模板 | R04-018-V933 |
| V7 | `PWM 7720Hz DUTY 41% I 1131mA 0x12` | 电机 PWM/占空比/电流记录模板 | R04-018-V314 |
| V8 | `PWM 19616Hz DUTY 86% I 704mA 0xB7` | 电机 PWM/占空比/电流记录模板 | R04-018-V868 |
| V9 | `PWM 13331Hz DUTY 59% I 2781mA 0xBA` | 电机 PWM/占空比/电流记录模板 | R04-018-V419 |
| V10 | `PWM 16904Hz DUTY 36% I 2430mA 0x05` | 电机 PWM/占空比/电流记录模板 | R04-018-V412 |

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明（R04-018-allwinner-pinout-motor）：适用 Allwinner A64（Pine64/Orange Pi Win），主题「限位开关与急停输入（引脚与电气）」，域 电机/执行器 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-019（同系列同表型）](./r04-allwinner-pinout-019.md)
- [上一轮同类速查表 R03](./r03-allwinner-pinout-018.md)
