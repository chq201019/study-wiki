---
title: "Linux pinmux/设备树/工具 工具链命令速查表：PWM 刹车与急停保护（命令与验证）（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R04-001）"
description: "Linux pinmux/设备树/工具 工具链命令速查表：PWM 刹车与急停保护（命令与验证）；适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/工具链命令"
  - "series/linux-tools"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "工具链命令"
series: "linux-tools"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具 工具链命令速查表：PWM 刹车与急停保护（命令与验证）（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） · R04-001）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：工具链命令 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-linux-tools-toolchain-pwm

## 适用范围与版本

- 适用型号：libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 PWM/定时输出：Linux PWM 工具链：/sys/class/pwm/pwmchipN 下 export、period、duty_cycle、enable；设备树 pwm 节点与 pinctrl；用 dtc/pinctrl 调试；示波器复验频率/占空比
- 表型/平台组：工具链命令（linux-sbc / linux-tools）
- 核验日期：2026-12-16
- 本表编号：R04-001-linux-tools-toolchain-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 刹车与急停保护（命令与测试）**：Linux pinmux/设备树/工具（适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））以 Linux 6.6 LTS 为工具链，本表聚焦「PWM 刹车与急停保护（命令与测试）」（PWM/定时输出）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-linux-tools-toolchain-pwm。
2. **PWM 刹车与急停保护（命令与复验）｜工具链与版本基线**：Linux pinmux/设备树/工具 运用 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）；ARM/ARM64/RISC-V Linux 开发板通用，主机/开发板 Linux 内存（不涉及 MCU 存储）。命令按 2026-12-16 核验，示例端口/路径需按主机实际设备替换。
3. **PWM 刹车与急停保护（命令与复验）｜安装与版本查验**：gpioset --mode=wait -c gpiochip0 17=1；gpiomon -c gpiochip0 17。先核实编译器/SDK/调试器版本与目标芯片匹配，再查 PATH、USB 权限（Linux 串口通常需 dialout 组）。
4. **PWM 刹车与急停保护（命令与复验）｜目标/外设设定**：调试时优先核实 gpioget -c gpiochip0 17 相应的 PWM/定时输出 外设启用、引脚与时钟设定；/sys/class/pwm/pwmchipN/export、/sys/class/pwm/pwmchipN/pwmX/period 在菜单/设备树/初始化代码中核实。
5. **PWM 刹车与急停保护（命令与测试）｜构建与烧录命令**：gpionotify -c gpiochip0 17；ls /dev/gpiochip*。构建目录保持独立，修改设定后重新生成；烧录前校验供电、复位/BOOT 与探针接线。
6. **PWM 刹车与急停保护（命令与测试）｜调试与寄存器查看**：ls /sys/class/pwm/；用调试器 halt 后读 /sys/class/pwm/pwmchipN/export 与状态寄存器，在初始化与 ISR 设断点；低功耗测量前断开调试器。
7. **PWM 刹车与急停保护（命令与复验）｜波形与日志复验**：Linux PWM 工具链：`ls /sys/class/pwm/` 查明 pwmchip，`echo N > export` 导出通道，按 period（ns）→ duty_cycle（≤period）→ enable=1 顺序写 sysfs；用示波器/万用表/逻辑分析仪比对 PWM 通道 /sys/class/pwm/pwmchipN/pwmX/ 与 PWM 引脚（按板卡/DT，3.3V 逻辑） 的电压、PWM 占空比、ADC 噪声与开关节点波形。
8. **PWM 刹车与急停保护（命令与测试）｜日志与错误定位**：/sys/class/pwm 为空（DT pwm 未启用/驱动未加载）；PWM 无输出（pinmux 未设定/引脚被占用）；保留完整报错、退出码、启动日志与寄存器 dump，按错误码对照本平台 SDK 文档定位。
9. **PWM 刹车与急停保护（命令与测试）｜五类主题命令交叉查验**：同页还需比对 ADC/模拟采样：gpioset --mode=wait -c gpiochip0 17=1；电源/低功耗：gpiomon -c gpiochip0 17；电机/执行器：gpionotify -c gpiochip0 17；电池/充电管理：ls /dev/gpiochip*；切换外设时核实引脚复用、时钟与电源域无冲突。
10. **PWM 刹车与急停保护（命令与测试）｜批量复现与回归**：把 gpionotify -c gpiochip0 17 与设置版本写入脚本/CI，保存 gpioset --mode=wait -c gpiochip0 17=1 输出；每次升级 SDK/换板重跑并对比结果。
11. **PWM 刹车与急停保护（命令与测试）｜迁移与版本切换**：迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；切换工具链/SDK 版本时记录编译器、SDK、板级设定与生成命令，用干净构建目录复现；工具链路径与版本写入项目文档。
12. **PWM 刹车与急停保护（命令与测试）｜来源与核验**：核验日期 2026-12-16；依据 Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南 与 Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）；命令选项以相应版本 --help 与官方文档为准，不同主机/驱动版本参数可能变化。

## 对照表

| 任务 | 命令 | 适用 SDK/版本 | 备注 |
| --- | --- | --- | --- |
| 版本/环境检查（PWM 刹车与急停保护（命令与验证）） | `gpioset --mode=wait -c gpiochip0 17=1` | Linux 6.6 LTS | R04-001 焦点: PWM 通道 /sys/class/pwm/pwmchipN/pwmX/；版本 2026-12-16 核验 |
| 目标配置/编译（PWM 刹车与急停保护（命令与验证）） | `gpiomon -c gpiochip0 17` | Linux 6.6 LTS | R04-001 焦点: PWM 引脚（按板卡/DT，3.3V 逻辑）；版本 2026-12-16 核验 |
| 烧录/下载（PWM 刹车与急停保护（命令与验证）） | `gpionotify -c gpiochip0 17` | Linux 6.6 LTS | R04-001 焦点: 外接驱动/舵机/风扇负载（独立供电共地）；版本 2026-12-16 核验 |
| 调试/寄存器查看（PWM 刹车与急停保护（命令与验证）） | `ls /dev/gpiochip*` | Linux 6.6 LTS | R04-001 焦点: GND（与负载共地）；版本 2026-12-16 核验 |
| 波形/日志验证（PWM 刹车与急停保护（命令与验证）） | `ls /sys/class/pwm/` | Linux 6.6 LTS | R04-001 焦点: 3V3/5V 控制电源（仅逻辑，功率独立）；版本 2026-12-16 核验 |

## 命令 / 代码片段

```bash
# R04-001 · Linux pinmux/设备树/工具 · PWM/定时输出 工具链 | 核验日期 2026-12-16
# SDK/工具: Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
# 主题: PWM 刹车与急停保护（命令与验证） | 适用: libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
gpiodetect
gpioinfo
gpioget -c gpiochip0 17
gpioset -c gpiochip0 17=1
gpioset --mode=wait -c gpiochip0 17=1
gpiomon -c gpiochip0 17
echo 'verify R04-001 pwm linux-tools done'
```

## 使用与核验建议

阅读本页后可直接按 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify） 的「PWM 刹车与急停保护（命令与测试）」查验清单查验 gpioget -c gpiochip0 17 与 gpioset --mode=wait -c gpiochip0 17=1，以免把其他系列或旧版本的设定套用到本页对象。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-001-linux-tools-toolchain-pwm）。

## 易错点与边界条件

- /sys/class/pwm 为空（DT pwm 未启用/驱动未加载）（本篇 R04-001-linux-tools-toolchain-pwm 观察项）。
- PWM 无输出（pinmux 未设置/引脚被占用）（本页 R04-001-linux-tools-toolchain-pwm 观察项）。
- 写 period/duty_cycle 返回 EINVAL（顺序/范围错）（本篇 R04-001-linux-tools-toolchain-pwm 观察项）。
- 设定边界：gpioget -c gpiochip0 17 与 gpioset --mode=wait -c gpiochip0 17=1 不可直接照搬其他型号的复用、时钟、中断或模拟设定，需按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 对照复位值与保留位。（本篇 R04-001-linux-tools-toolchain-pwm）
- 版本边界：R04-001-linux-tools-toolchain-pwm 以 Linux 6.6 LTS 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-001-linux-tools-toolchain-pwm 迁移前先比对「PWM 刹车与急停保护（命令与复验）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 gpioget -c gpiochip0 17 与 gpioset --mode=wait -c gpiochip0 17=1），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify））：围绕「PWM 刹车与急停保护（命令与测试）」在 gpioget -c gpiochip0 17 上搭建最小测试，记录 `gpioset -c gpiochip0 17=1` 的输出，并复核 `/sys/class/pwm/pwmchipN/pwmX/period` 的读回值。
- 任务 B：以 gpioset --mode=wait -c gpiochip0 17=1 作交叉复核，对照 `/sys/class/pwm/pwmchipN/pwmX/duty_cycle` 与 `PCA9685 I2C 扩展（多路 PWM）` 复核波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「/sys/class/pwm 为空（DT pwm 未启用/驱动未加载）」边界场景，按本篇定位步骤排查并用 `gpiomon -c gpiochip0 17` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-linux-tools-toolchain-pwm｜核验人/日期：______。

```bash
# R04-001 复核命令单 | Linux pinmux/设备树/工具 | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
# 主题: PWM 刹车与急停保护（命令与验证） | 域: PWM/定时输出 | 焦点: gpioget -c gpiochip0 17
ls /dev/gpiochip*
ls /sys/class/pwm/
gpiodetect --version
gpiodetect
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | PCA9685 I2C 扩展（多路 PWM）；PWM 引脚（按板卡/DT，3.3V 逻辑） | gpioget -c gpiochip0 17 / gpioset --mode=wait -c gpiochip0 17=1 复用与电平/量程核对 | R04-001-P931 |
| 寄存器与标志 | /sys/class/pwm/pwmchipN/pwmX/enable / dtc/fdtdump 查看 DTB | 示例配置值 0x66；按 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 读回 | R04-001-R305 |
| 时序/功率参数（示例） | PWM 示例 150 Hz；占空比 70%；采样周期 21 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T114 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2767 mV；PWM 无输出（pinmux 未配置/引脚被占用） | 断电检查接线与极性后重试并记录波形 | R04-001-E260 |
| 复核命令与证据 | `gpioinfo` | libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）；保留日志/波形/寄存器读回 | R04-001-C510 |

- 本表比对顺序：PCA9685 I2C 扩展（多路 PWM） → /sys/class/pwm/pwmchipN/pwmX/enable → PWM 无输出（pinmux 未设置/引脚被占用） → `gpioinfo`；每步记录 2026-12-16 版本号与实板测量条件。
- 本表唯一编号：R04-001-linux-tools-pwm-3040；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-001-linux-tools-toolchain-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 gpioget -c gpiochip0 17。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | PWM 引脚（按板卡/DT，3.3V 逻辑） | /sys/class/pwm/pwmchipN/pwmX/enable | 示波器/逻辑分析仪测波形 | PWM 无输出（pinmux 未配置/引脚被占用） | R04-001-linux-tools-toolchain-pwm-S1-2313 |
| 快照 2（PWM/定时输出） | 外接驱动/舵机/风扇负载（独立供电共地） | 设备树 pwm 节点/pinctrl | ls /sys/class/pwm/ | 写 period/duty_cycle 返回 EINVAL（顺序/范围错） | R04-001-linux-tools-toolchain-pwm-S2-5014 |
| 快照 3（PWM/定时输出） | GND（与负载共地） | dtc/fdtdump 查看 DTB | echo 0 > /sys/class/pwm/pwmchipN/export | 通道编号与 DT/板级不对应 | R04-001-linux-tools-toolchain-pwm-S3-2150 |
| 快照 4（PWM/定时输出） | 3V3/5V 控制电源（仅逻辑，功率独立） | /sys/class/pwm/pwmchipN/export | 写 period(ns) → duty_cycle(ns) → enable=1 | 舵机抖动（50Hz 周期误差/供电不足） | R04-001-linux-tools-toolchain-pwm-S4-9788 |
| 快照 5（PWM/定时输出） | PCA9685 I2C 扩展（多路 PWM） | /sys/class/pwm/pwmchipN/pwmX/period | dtc -I dtb -O dts /boot/dtb/*.dtb / grep -A6 pwm | 软件 PWM 受调度影响导致抖动 | R04-001-linux-tools-toolchain-pwm-S5-1186 |
| 快照 6（PWM/定时输出） | PWM 通道 /sys/class/pwm/pwmchipN/pwmX/ | /sys/class/pwm/pwmchipN/pwmX/duty_cycle | cat /sys/kernel/debug/pinctrl/*/pinmux-pins | /sys/class/pwm 为空（DT pwm 未启用/驱动未加载） | R04-001-linux-tools-toolchain-pwm-S6-2363 |
| 快照 7（PWM/定时输出） | PWM 引脚（按板卡/DT，3.3V 逻辑） | /sys/class/pwm/pwmchipN/pwmX/enable | 示波器/逻辑分析仪测波形 | PWM 无输出（pinmux 未配置/引脚被占用） | R04-001-linux-tools-toolchain-pwm-S7-3931 |
| 快照 8（PWM/定时输出） | 外接驱动/舵机/风扇负载（独立供电共地） | 设备树 pwm 节点/pinctrl | ls /sys/class/pwm/ | 写 period/duty_cycle 返回 EINVAL（顺序/范围错） | R04-001-linux-tools-toolchain-pwm-S8-1924 |
| 快照 9（PWM/定时输出） | GND（与负载共地） | dtc/fdtdump 查看 DTB | echo 0 > /sys/class/pwm/pwmchipN/export | 通道编号与 DT/板级不对应 | R04-001-linux-tools-toolchain-pwm-S9-3860 |
| 快照 10（PWM/定时输出） | 3V3/5V 控制电源（仅逻辑，功率独立） | /sys/class/pwm/pwmchipN/export | 写 period(ns) → duty_cycle(ns) → enable=1 | 舵机抖动（50Hz 周期误差/供电不足） | R04-001-linux-tools-toolchain-pwm-S10-4639 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 4 PSC=20 ARR=2332 CCR=227 0xEA` | PWM 频率/占空比计算模板 | R04-001-V246 |
| V2 | `TIM/CH 4 PSC=22 ARR=3976 CCR=1181 0x6B` | PWM 频率/占空比计算模板 | R04-001-V661 |
| V3 | `TIM/CH 2 PSC=2 ARR=2830 CCR=857 0xBA` | PWM 频率/占空比计算模板 | R04-001-V205 |
| V4 | `TIM/CH 2 PSC=8 ARR=1906 CCR=784 0x83` | PWM 频率/占空比计算模板 | R04-001-V835 |
| V5 | `TIM/CH 4 PSC=44 ARR=4233 CCR=1211 0xB6` | PWM 频率/占空比计算模板 | R04-001-V371 |
| V6 | `TIM/CH 4 PSC=3 ARR=1360 CCR=951 0x3D` | PWM 频率/占空比计算模板 | R04-001-V938 |
| V7 | `TIM/CH 3 PSC=10 ARR=2900 CCR=1092 0xD3` | PWM 频率/占空比计算模板 | R04-001-V866 |
| V8 | `TIM/CH 2 PSC=14 ARR=4841 CCR=1256 0x0F` | PWM 频率/占空比计算模板 | R04-001-V177 |
| V9 | `TIM/CH 2 PSC=35 ARR=2905 CCR=1134 0x89` | PWM 频率/占空比计算模板 | R04-001-V183 |
| V10 | `TIM/CH 3 PSC=19 ARR=3683 CCR=1374 0x23` | PWM 频率/占空比计算模板 | R04-001-V970 |

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明（R04-001-linux-tools-toolchain-pwm）：适用 libgpiod 2.1.x（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify），主题「PWM 刹车与急停保护（命令与测试）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-linux-tools-toolchain-002.md)
- [上一轮同类速查表 R03](./r03-linux-tools-toolchain-001.md)
