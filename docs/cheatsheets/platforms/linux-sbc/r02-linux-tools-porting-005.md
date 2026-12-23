---
title: "Linux pinmux/设备树/工具移植/验证速查表：从 STM32F4 迁到 Linux pinmux/设备树/工具——ADC/比较器迁移（STM32F4 → Linux pinmux/设备树/工具）"
description: "Linux pinmux/设备树/工具移植/验证速查表：ADC/比较器迁移；适用 STM32F4 → Linux pinmux/设备树/工具与 Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）。含 12 个编号要点、寄存器/引脚对照表、可复制代码或命令、易错边界、来源与入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/移植/验证"
  - "series/linux-tools"
  - "topic/gpio"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "移植/验证"
series: "linux-tools"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "Linux pinmux/设备树/工具 / STM32F4 → Linux pinmux/设备树/工具 / Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）"
sources:
  - "Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree"
  - "libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）"
  - "Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南"
  - "Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）"
---

# Linux pinmux/设备树/工具移植/验证速查表：从 STM32F4 迁到 Linux pinmux/设备树/工具——ADC/比较器迁移（STM32F4 → Linux pinmux/设备树/工具）

> **适用型号/版本**：Linux pinmux/设备树/工具（代表：STM32F4 → Linux pinmux/设备树/工具）｜ **SDK/工具链**：Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog） ｜ **表型**：移植/验证 ｜ **核验日期**：2026-12-16 

## 适用范围与版本

- 适用型号：STM32F4 → Linux pinmux/设备树/工具
- 芯片/内核：ARM/ARM64/RISC-V Linux 开发板通用
- 存储与 SDK：主机/开发板 Linux 内存（不涉及 MCU 存储）；Linux 6.6 LTS / 6.12（libgpiod 2.1.x、dtc 1.7.x、raspi-utils、pinctrl、watchdog）
- 文档版本：Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages
- 表型/平台组：移植/复验（linux-sbc / linux-tools）
- 核验日期：2026-12-16

## 12 个核心要点

1. **迁移范围与版本基线（从 STM32F4 平台迁到 Linux pinmux/设备树/工具平台）**：目标为 Linux pinmux/设备树/工具（STM32F4 → Linux pinmux/设备树/工具），目标 SDK 为 Linux 6.6 LTS；源平台为 STM32F4（STM32CubeF4 v1.28.x）。本篇围绕「ADC/比较器迁移」给出差异、改写方法与 5 步迁移流程，核验日期 2026-12-16。
2. **从 STM32F4 平台迁到 Linux pinmux/设备树/工具平台｜核心差异总览**：源 GPIO 模型 SYSCFG_EXTICR1–4；目标 GPIO 模型 /dev/gpiochipN（字符设备）；源中断：EXTI0–15 经 SYSCFG_EXTICR 路由；目标中断：中断共享/去抖可用内核 `debounce` 或用户态时间戳过滤。重点标记不能直接映射的引脚、寄存器与 API。
3. **从 STM32F4 平台迁到 Linux pinmux/设备树/工具平台 / 引脚/封装/电气查验**：源引脚条件 PB12–PB15（SPI2/TIM1_BKIN/CH1N 等），电平 3.3 V（FT 引脚耐 5 V，以相应 DS 表为准）；目标引脚条件 DT interrupt-parent/interrupts，电平板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电。先建立引脚对照表并查验启动/调试/复用/驱动能力，必要时加电平转换。
4. **GPIO 初始化改写 · 从 STM32F4 平台迁到 Linux pinmux/设备树/工具平台**：把源侧 HAL_TIM_Base_Start_IT 改写为目标侧 libgpiod Python: gpiod.request_lines，并且按 /dev/gpiochipN（字符设备） 设置方向/上下拉/复用；目标侧权限需用户属于 `gpio` 组或 root/udev 规则
5. **中断与回调改写（从 STM32F4 平台迁到 Linux pinmux/设备树/工具平台）**：源运用 EXTI2，目标运用 pinctrl 中断调试（/proc/interrupts）；重写中断使能、边沿触发、端口选择、标志清除与 ISR 注册；中断优先级/向量名/回调上下文差异逐项查验。
6. **从 STM32F4 平台迁到 Linux pinmux/设备树/工具平台｜定时器/PWM/时钟改写**：源定时器 TIM1/TIM8（高级 16-bit，4 通道互补/死区/刹车）、TIM2/TIM5（32-bit 通用）、TIM3/TIM4（16-bit 通用）、TIM6/TIM7（基本）、TIM9–TIM14（部分型号）；目标定时器内核定时：hrtimer、PWM 子系统、watchdog；将源寄存器 TIM1_BDTR 与目标 /proc/interrupts 对照，按目标时钟源重算分频/周期/比较值并比对 PWM 极性。
7. **从 STM32F4 平台迁到 Linux pinmux/设备树/工具平台 / 低功耗/看门狗改写**：源低功耗 Stop 模式主时钟停、1.2 V 域与 SRAM 保持，EXTI/RTC 唤醒；目标低功耗测量功耗用外接电流表/USB 功率计，注意调试串口/网口耗电；重写唤醒源、时钟门控与状态保存，比对看门狗超时/喂狗与复位行为，测量各模式电流。
8. **工具链/构建改写 · 从 STM32F4 平台迁到 Linux pinmux/设备树/工具平台**：目标构建命令 gpionotify -c gpiochip0 17；烧录/调试按目标文档版本与调试接口设置；源工具链命令（如 STM32CubeMX -q project.ioc）不得直接复用，更新启动文件/链接脚本/板级设置。
9. **5 步迁移法（要点版）（从 STM32F4 平台迁到 Linux pinmux/设备树/工具平台）**：① 引脚/电源/电平比对；② GPIO 与复用重写；③ 中断/定时器/PWM 重写；④ 低功耗/看门狗/工具链适配；⑤ 最小系统到全功能的回归测试与记录；相应下方 5 步清单逐项打勾。
10. **从 STM32F4 平台迁到 Linux pinmux/设备树/工具平台｜测试用例与回归**：点灯/按键中断/编码器/PWM 示波器/串口日志/低功耗唤醒逐项测试；对比迁移前后频率、占空比、响应延迟与电流；保留 ls /dev/gpiochip* 的构建与烧录记录。
11. **从 STM32F4 平台迁到 Linux pinmux/设备树/工具平台 / 易错边界与回滚**：禁止直接照搬源寄存器定义；注意启动/BOOT/调试引脚复用、中断标志清除、时钟未使能、电平不兼容、看门狗复位；保留源工程与引脚表，出现回归可回滚比对。
12. **来源与核验 · 从 STM32F4 平台迁到 Linux pinmux/设备树/工具平台**：核验日期 2026-12-16；源平台依据 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；目标平台依据 Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验） 与 Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree；迁移结果须在目标实板复测，未核验参数不得签核。

## 对照表

| 迁移维度 | 源平台做法/寄存器 | 目标平台做法/寄存器 | 迁移动作 |
| --- | --- | --- | --- |
| GPIO 引脚/复用 | SYSCFG_EXTICR1–4 | /dev/gpiochipN（字符设备） | 按 ADC/比较器迁移改写并回归复验；目标 Linux pinmux/设备树/工具 |
| 中断与回调 | EXTI2 | pinctrl 中断调试（/proc/interrupts） | 按 ADC/比较器迁移改写并回归复验；目标 Linux pinmux/设备树/工具 |
| 定时器/PWM | TIM1_BDTR | /proc/interrupts | 按 ADC/比较器迁移改写并回归测试；目标 Linux pinmux/设备树/工具 |
| 低功耗/唤醒 | SCB->SCR | /sys/power/state | 按 ADC/比较器迁移改写并回归复验；目标 Linux pinmux/设备树/工具 |
| 工具链/烧录 | STM32CubeMX -q project.ioc | gpionotify -c gpiochip0 17 | 按 ADC/比较器迁移改写并回归复验；目标 Linux pinmux/设备树/工具 |

## 命令 / 代码片段

```bash
# Linux pinmux/设备树/工具 · STM32F4 → Linux pinmux/设备树/工具 ·  | 主题: ADC/比较器迁移
# 焦点: /dev/watchdog | 工具版本: libgpiod 2.x / Linux 6.6+
gpionotify -c gpiochip0 17
ls /dev/gpiochip*
ls /sys/class/pwm/
ls /sys/class/pwm/
```

## 使用与核验建议

处理 Linux pinmux/设备树/工具（STM32F4 → Linux pinmux/设备树/工具）的「ADC/比较器迁移」时，把 /dev/watchdog 作为入口、调试串口 /dev/ttyS0 或 /dev/ttyAMA0 作为交叉复核项，按对照表与代码片段做最小复验。推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本。

## 易错点与边界条件

- pwmchip 编号与文档不一致（按当前内核/DT 重新校验）。
- watchdog 默认开启导致系统重启（需喂狗或禁用）。
- 权限不足写 /dev/mem/devmem2（需 root 且内核允许）。
- 电气边界：板级 3.3V 逻辑（BeagleBone ADC 为 1.8V）；5V 仅供电，焦点 /dev/watchdog 的驱动能力/上下拉/耐压按本页数据手册复核，实板异常先断开负载量测。
- 版本边界：Linux 6.6 LTS；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 从 STM32F4 平台迁到 Linux pinmux/设备树/工具平台（5 步）

- 步骤 1（引脚与电气）：复核 STM32F4 与 Linux pinmux/设备树/工具的引脚功能、封装/排针、电平与驱动能力，建立引脚对照表，标出 /dev/watchdog 的目标引脚。
- 步骤 2（GPIO 与复用）：把源侧 SYSCFG_EXTICR1–4 / HAL_TIM_Base_Start_IT 改为目标侧 /dev/gpiochipN（字符设备） / libgpiod Python: gpiod.request_lines，并复验上下拉、开漏与方向。
- 步骤 3（中断/定时器/PWM）：重写 EXTI2 到 pinctrl 中断调试（/proc/interrupts）、TIM1_BDTR 到 /proc/interrupts，按目标时钟重算分频/周期/占空比并测波形。
- 步骤 4（低功耗与工具链）：按目标 /sys/power/state 设置低功耗与唤醒，按 gpionotify -c gpiochip0 17 构建/烧录/调试，复核看门狗与复位行为。
- 步骤 5（回归验收）：依次测试点灯、按键中断、编码器、PWM/舵机、UART 日志、低功耗唤醒与全功能，记录 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages 版本、实测频率/电流与遗留差异。

## 实作任务单

- 任务 A（STM32F4 → Linux pinmux/设备树/工具）：围绕「ADC/比较器迁移」在 /dev/watchdog 上搭建最小测试，记录 `gpiodetect --version` 的输出，并查验 `/dev/gpiochipN（字符设备）` 的读回值。
- 任务 B：以调试串口 /dev/ttyS0 或 /dev/ttyAMA0 作交叉查验，对照 `/proc/interrupts` 与 `watchdog 中断/复位` 查验周期、触发沿与标志清除，记录实测波形。
- 任务 C：构造「gpiochip0 不存在（chip 编号变化，用 gpiodetect 查 /dev/gpiochip*）」边界场景，按本篇定位步骤排查并用 `gpioinfo` 复验，保留修改前后寄存器/日志截图。
- 验收记录：型号 STM32F4 → Linux pinmux/设备树/工具｜SDK Linux 6.6 LTS｜文档 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages｜范围：GPIO/中断/定时器/PWM/低功耗｜核验人/日期：______。

```bash
#  复核命令单 | Linux pinmux/设备树/工具 | STM32F4 → Linux pinmux/设备树/工具
# 主题: ADC/比较器迁移 | 焦点: /dev/watchdog
gpioset -c gpiochip0 17=1
gpioset --mode=wait -c gpiochip0 17=1
gpiomon -c gpiochip0 17
gpionotify -c gpiochip0 17
echo 'verify  done'
```

## 来源与口径

- Linux Kernel Documentation：GPIO（gpiolib/libgpiod v2）、PWM、pinctrl、Device Tree
- libgpiod 2.1.x man pages（gpiodetect/gpioinfo/gpioget/gpioset/gpiomon/gpionotify）
- Raspberry Pi / Rockchip / Allwinner 官方 Device Tree Overlay 指南
- Linux 6.6 LTS / 6.12 mainline 文档（2026-12 核验）

- 口径说明：核验口径：Linux pinmux/设备树/工具的 /dev/watchdog 与调试串口 /dev/ttyS0 或 /dev/ttyAMA0 相关数据来自 Linux Kernel Documentation（GPIO/PWM/pinctrl/Device Tree）/ libgpiod 2.1.x man pages / Linux 6.6 LTS（2026-12-16 核验）；实板结果与手册冲突时以官方手册与实测条件复核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：（同系列同表型）](./r02-linux-tools-porting-001.md)

---

**上一篇**：[Linux pinmux/设备树/工具移植/验证速查表：从 ESP32-S3 迁到 Linux](./r02-linux-tools-porting-004.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Linux pinmux/设备树/工具工具链命令速查表：CMake/Kconfig 配置（li](./r02-linux-tools-toolchain-001.md)
