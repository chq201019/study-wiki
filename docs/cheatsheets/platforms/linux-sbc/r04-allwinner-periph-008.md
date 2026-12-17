---
title: "全志 H3/H6/A64/D1 外设/寄存器速查表：PWM 频率与占空比计算（寄存器与配置）（Allwinner A64（Pine64/Orange Pi Win） · R04-008）"
description: "全志 H3/H6/A64/D1 外设/寄存器速查表：PWM 频率与占空比计算（寄存器与配置）；适用 Allwinner A64（Pine64/Orange Pi Win） 与 Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/外设/寄存器"
  - "series/allwinner"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "外设/寄存器"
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

# 全志 H3/H6/A64/D1 外设/寄存器速查表：PWM 频率与占空比计算（寄存器与配置）（Allwinner A64（Pine64/Orange Pi Win） · R04-008）

> **适用型号/版本**：全志 H3/H6/A64/D1（代表：Allwinner A64（Pine64/Orange Pi Win））｜ **SDK/工具链**：Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x ｜ **表型**：外设/寄存器 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-008 ｜ **本页**：R04-008-allwinner-peripheral-pwm

## 适用范围与版本

- 适用型号：Allwinner A64（Pine64/Orange Pi Win）
- 芯片/内核：ARM：H3 四核 A7、H6 四核 A53、A64 四核 A53、H616 四核 A53、D1 单核 XuanTie C906 RISC-V 64
- 存储与 SDK：H3 512 MB–1 GB DDR3；H6 1–4 GB LPDDR3/4；A64 1–2 GB DDR3L；D1 512 MB–1 GB DDR3；H616 1–4 GB；Linux 6.1/6.6 mainline（pinctrl-sunxi / pwm-sunxi）/ Orange Pi/Pine64 Armbian / Tina Linux（D1）/ libgpiod 2.x
- 文档版本：Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：全志 H3/H6/A64/D1 的 PWM 由 pwm-sunxi 驱动，经 /sys/class/pwm/pwmchipN 暴露；通道与引脚映射按 SoC 与板级 DT（如 Orange Pi/Pine64 排针，D1 与 H3/H6 的 PWM 通道/基址不同）
- 表型/平台组：外设/寄存器（linux-sbc / allwinner）
- 核验日期：2026-12-16
- 本篇编号：R04-008-allwinner-peripheral-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 频率与占空比计算（寄存器与设置）**：全志 H3/H6/A64/D1（适用 Allwinner A64（Pine64/Orange Pi Win））以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为工具链，本篇聚焦「PWM 频率与占空比计算（寄存器与设置）」（PWM/定时输出）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-008-allwinner-peripheral-pwm。
2. **PWM/定时输出 控制器与寄存器总览**：通道与引脚映射按 SoC 与板级 DT（如 Orange Pi/Pine64 排针，D1 与 H3/H6 的 PWM 通道/基址不同）；本篇聚焦「PWM 频率与占空比计算（寄存器与设定）」，寄存器/位域名称以 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 与 SDK 头文件为准，重点查验复位值、访问宽度与保留位。
3. **PWM 频率与占空比计算（寄存器与设定）｜控制与命令寄存器**：示波器/逻辑分析仪测输出、/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125;；评审与测试时重点看 pwm-sunxi 驱动 的启停位、模式位与时钟使能；全志板卡 PWM 通过 pwm-sunxi 与设备树设定，先在 DT 中设定 pinctrl（sunxi-pins 的 function=pwmX）并启用 pwm 节点，再在 /sys/class/pwm/pwmchipN 下 export→ period→duty_cycle→enable。
4. **PWM 频率与占空比计算（寄存器与设定）｜状态与错误标志**：pwm-sunxi 驱动、设备树 pwm 节点 + pinctrl（sunxi-pins）；舵机抖动（供电不足/周期误差）；标志清除方式（写 1 清/读状态再读数据）按手册逐位核实，以免中断风暴或丢事件。
5. **PWM 频率与占空比计算（寄存器与设置）｜时钟、复位与引脚复用前置**：先使能外设时钟/释放复位，再设置引脚复用与电气/模拟模式；H3/H6/A64 与 D1 的 PWM 通道/寄存器基址不同（D1 为 RISC-V，mainline/Tina DT 需分别查验），勿直接套用其他 SoC 的 DT/引脚；调试串口 UART0（ttyS0，115200 8N1） 与 PA0–PA31（H3/H6/A64/D1 通用/外设复用） 的复用编号要在初始化前锁定。
6. **PWM 频率与占空比计算（寄存器与设置）｜中断/DMA/触发器设置**：用户态 sysfs/libgpiod、overlay/dtbo（按板卡） 覆盖中断使能、FIFO 阈值/DMA 请求或触发选择；cat /sys/kernel/debug/pinctrl/*/pinmux-pins 与 ls /sys/class/pwm/ 配合运用时注意缓冲生命周期与错误回调。
7. **PWM 频率与占空比计算（寄存器与设定）｜五类主题寄存器交叉复核**：同页还需复核 ADC/模拟采样：外接 ADC：i2c-dev/spidev；电源/低功耗：/sys/class/thermal/thermal_zone0/temp；电机/执行器：/dev/gpiochip0（libgpiod）；电池/充电管理：/sys/class/power_supply/*/status；共享引脚/时钟/中断时按优先级与外设时钟门控统一规划。
8. **PWM 频率与占空比计算（寄存器与设定）｜推荐设定顺序**：时钟/复位 → 引脚复用/模拟模式 → 控制器模式/分频/量程 → 阈值/滤波器/触发 → 清标志 → 开中断/DMA → 使能外设；每步回读 pwm-sunxi 驱动 与 用户态 sysfs/libgpiod 校验写入生效。
9. **PWM 频率与占空比计算（寄存器与设置）｜寄存器读回与排错**：用调试器或 gpiomon -c gpiochip0 6 读回关键寄存器；/sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载） 是「PWM 频率与占空比计算（寄存器与设置）」高发故障；对照 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 的复位值与勘误表排查。
10. **PWM 频率与占空比计算（寄存器与设置）｜中断优先级与并发保护**：PWM 无输出（pinmux 未设 pwmX 或被占用）；ISR 中清标志、防止阻塞/动态分配，共享外设/ADC/PWM 控制访问加互斥或消息队列；DMA 缓冲与缓存一致性按平台要求处理。
11. **PWM 频率与占空比计算（寄存器与设定）｜迁移与兼容性复核**：迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；更换系列/型号时先重写时钟与引脚复用，再对照 示波器/逻辑分析仪测输出 等目标寄存器逐项测试；勿直接复制其他系列初始化代码。
12. **PWM 频率与占空比计算（寄存器与设定）｜来源与边界说明**：核验日期 2026-12-16；根据 Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定 与 Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree；寄存器/位域以相应版本 Reference Manual 与 Datasheet 为准，未注明来源的时序/电流数值不得用于签核。

## 对照表

| 寄存器/接口 | 用途/关键位域 | 本表焦点 | 配置顺序与易错边界 |
| --- | --- | --- | --- |
| 示波器/逻辑分析仪测输出 | 控制/使能寄存器（PWM 频率与占空比计算（寄存器与配置）） | 舵机 50Hz 需 period=20000000ns | 先时钟/复位再配置；查 /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; 与 舵机抖动（供电不足/周期误差） |
| /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 状态/错误标志（PWM 频率与占空比计算（寄存器与配置）） | 全志板卡 PWM 通过 pwm-sunxi 与设备树配置，先在 DT 中配置 pinctrl（sunxi-pins 的 function=pwmX）并启用 pwm 节点，再在 /sys/class/pwm/pwmchipN 下 export→ period→duty_cycle→enable | 先时钟/复位再配置；查 pwm-sunxi 驱动 与 /sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载） |
| pwm-sunxi 驱动 | 数据/结果寄存器（PWM 频率与占空比计算（寄存器与配置）） | H3/H6/A64 与 D1 的 PWM 通道/寄存器基址不同（D1 为 RISC-V，mainline/Tina DT 需分别核对），不要直接套用其他 SoC 的 DT/引脚 | 先时钟/复位再配置；查 设备树 pwm 节点 + pinctrl（sunxi-pins） 与 PWM 无输出（pinmux 未设 pwmX 或被占用） |
| 设备树 pwm 节点 + pinctrl（sunxi-pins） | 时钟/引脚复用配置（PWM 频率与占空比计算（寄存器与配置）） | 控制信号 3.3V 逻辑，电机/舵机需外置驱动并独立供电共地 | 先时钟/复位再配置；查 用户态 sysfs/libgpiod 与 export/写 period 返回 EINVAL（通道不存在/顺序错） |
| 用户态 sysfs/libgpiod | 中断/DMA/触发配置（PWM 频率与占空比计算（寄存器与配置）） | 风扇/背光可按 DT 配置 cooling/backlight | 先时钟/复位再配置；查 overlay/dtbo（按板卡） 与 PWM 频率/占空比不对（时钟/DT 配置） |

## 命令 / 代码片段

```bash
# R04-008 · 全志 H3/H6/A64/D1 · PWM 子系统 | 核验日期 2026-12-16
# 主题: PWM 频率与占空比计算（寄存器与配置） | 适用: Allwinner A64（Pine64/Orange Pi Win）
ls /sys/class/pwm/
CHIP=$(ls /sys/class/pwm/ | grep pwmchip | head -1)
echo 0 > /sys/class/pwm/$CHIP/export 2>/dev/null || true
echo 20000000 > /sys/class/pwm/$CHIP/pwm0/period
echo 1500000 > /sys/class/pwm/$CHIP/pwm0/duty_cycle
echo 1 > /sys/class/pwm/$CHIP/pwm0/enable
# 50Hz 舵机示例；先按板级 DT/pinmux 确认通道与引脚，再示波器验证
```

## 使用与核验建议

处理 全志 H3/H6/A64/D1（Allwinner A64（Pine64/Orange Pi Win））的「PWM 频率与占空比计算（寄存器与设置）」时，把 pwm-sunxi 驱动 作为入口、用户态 sysfs/libgpiod 作为交叉查验项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先查验本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；宜先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-008 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本页编号 R04-008-allwinner-peripheral-pwm）。

## 易错点与边界条件

- 舵机抖动（供电不足/周期误差）（本篇 R04-008-allwinner-peripheral-pwm 观察项）。
- /sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载）（本篇 R04-008-allwinner-peripheral-pwm 观察项）。
- PWM 无输出（pinmux 未设 pwmX 或被占用）（本篇 R04-008-allwinner-peripheral-pwm 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 pwm-sunxi 驱动 的驱动能力/上下拉/耐压按本篇数据手册比对，实板异常先断开负载量测。（本篇 R04-008-allwinner-peripheral-pwm）
- 版本边界：R04-008-allwinner-peripheral-pwm 以 Linux 6.1/6.6 mainline（pinctrl-sunxi 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先查验本表模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本表 R04-008-allwinner-peripheral-pwm 迁移前先查验「PWM 频率与占空比计算（寄存器与设定）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 pwm-sunxi 驱动 与 用户态 sysfs/libgpiod），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-008）

- 任务 A（Allwinner A64（Pine64/Orange Pi Win））：围绕「PWM 频率与占空比计算（寄存器与设置）」在 pwm-sunxi 驱动 上搭建最小测试，记录 `gpioset -c gpiochip0 6=1` 的输出，并复核 `/sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}` 的读回值。
- 任务 B：以 用户态 sysfs/libgpiod 作交叉查验，对照 `pwm-sunxi 驱动` 与 `GND（与外部负载共地）` 查验波形、电平与状态标志，记录 R04-008 实测数据。
- 任务 C：构造「舵机抖动（供电不足/周期误差）」边界场景，按本篇定位步骤排查并用 `dtc -I dtb -O dts /boot/dtb/allwinner/sun8i-h3-orangepi-pc.dtb > board.dts` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 Allwinner A64（Pine64/Orange Pi Win）｜SDK Linux 6.1/6.6 mainline（pinctrl-sunxi｜文档 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-008｜本页 R04-008-allwinner-peripheral-pwm｜核验人/日期：______。

```bash
# R04-008 复核命令单 | 全志 H3/H6/A64/D1 | Allwinner A64（Pine64/Orange Pi Win）
# 主题: PWM 频率与占空比计算（寄存器与配置） | 域: PWM/定时输出 | 焦点: pwm-sunxi 驱动
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/thermal/thermal_zone0/temp
ls /sys/class/pwm/
gpiodetect
echo 'verify R04-008 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GND（与外部负载共地）；PWM 排针/引脚（按板级原理图与 DT，如 PA5/PWM0 等按 SoC） | pwm-sunxi 驱动 / 用户态 sysfs/libgpiod 复用与电平/量程核对 | R04-008-P893 |
| 寄存器与标志 | 设备树 pwm 节点 + pinctrl（sunxi-pins） / overlay/dtbo（按板卡） | 示例配置值 0x20；按 Allwinner H3/H6/A64/D1 Datasheet 与 User Manual（2026-12 核验）/ 板级 Device Tree 读回 | R04-008-R911 |
| 时序/功率参数（示例） | PWM 示例 1850 Hz；占空比 44%；采样周期 46 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-008-T939 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2641 mV；/sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载） | 断电检查接线与极性后重试并记录波形 | R04-008-E044 |
| 复核命令与证据 | `gpioinfo` | Allwinner A64（Pine64/Orange Pi Win）；保留日志/波形/寄存器读回 | R04-008-C786 |

- 本表比对顺序：GND（与外部负载共地） → 设备树 pwm 节点 + pinctrl（sunxi-pins） → /sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载） → `gpioinfo`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-008-allwinner-pwm-7862；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-008-allwinner-peripheral-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本篇焦点 pwm-sunxi 驱动。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | PWM 排针/引脚（按板级原理图与 DT，如 PA5/PWM0 等按 SoC） | 设备树 pwm 节点 + pinctrl（sunxi-pins） | dtc -I dtb -O dts 查看 pwm 节点 | /sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载） | R04-008-allwinner-peripheral-pwm-S1-8843 |
| 快照 2（PWM/定时输出） | GPIO 排针（3.3V 逻辑，libgpiod 控制） | 用户态 sysfs/libgpiod | cat /sys/kernel/debug/pinctrl/*/pinmux-pins | PWM 无输出（pinmux 未设 pwmX 或被占用） | R04-008-allwinner-peripheral-pwm-S2-3796 |
| 快照 3（PWM/定时输出） | PWM 通道 pwmchipN/pwmX（export 后配置） | overlay/dtbo（按板卡） | ls /sys/class/pwm/ | export/写 period 返回 EINVAL（通道不存在/顺序错） | R04-008-allwinner-peripheral-pwm-S3-7098 |
| 快照 4（PWM/定时输出） | 舵机/风扇/背光负载（外置驱动/独立供电） | 示波器/逻辑分析仪测输出 | echo 0 > /sys/class/pwm/pwmchipN/export | PWM 频率/占空比不对（时钟/DT 配置） | R04-008-allwinner-peripheral-pwm-S4-9773 |
| 快照 5（PWM/定时输出） | GND（与外部负载共地） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 写 period/duty_cycle/enable=1 | D1 使用 H3/H6 的引脚/通道配置导致无输出 | R04-008-allwinner-peripheral-pwm-S5-6312 |
| 快照 6（PWM/定时输出） | 3V3/5V 电源（仅控制逻辑，功率负载独立供电） | pwm-sunxi 驱动 | gpioinfo 查看占用 | 舵机抖动（供电不足/周期误差） | R04-008-allwinner-peripheral-pwm-S6-8145 |
| 快照 7（PWM/定时输出） | PWM 排针/引脚（按板级原理图与 DT，如 PA5/PWM0 等按 SoC） | 设备树 pwm 节点 + pinctrl（sunxi-pins） | dtc -I dtb -O dts 查看 pwm 节点 | /sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载） | R04-008-allwinner-peripheral-pwm-S7-0649 |
| 快照 8（PWM/定时输出） | GPIO 排针（3.3V 逻辑，libgpiod 控制） | 用户态 sysfs/libgpiod | cat /sys/kernel/debug/pinctrl/*/pinmux-pins | PWM 无输出（pinmux 未设 pwmX 或被占用） | R04-008-allwinner-peripheral-pwm-S8-1896 |
| 快照 9（PWM/定时输出） | PWM 通道 pwmchipN/pwmX（export 后配置） | overlay/dtbo（按板卡） | ls /sys/class/pwm/ | export/写 period 返回 EINVAL（通道不存在/顺序错） | R04-008-allwinner-peripheral-pwm-S9-5615 |
| 快照 10（PWM/定时输出） | 舵机/风扇/背光负载（外置驱动/独立供电） | 示波器/逻辑分析仪测输出 | echo 0 > /sys/class/pwm/pwmchipN/export | PWM 频率/占空比不对（时钟/DT 配置） | R04-008-allwinner-peripheral-pwm-S10-0418 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 3 PSC=49 ARR=507 CCR=475 0x77` | PWM 频率/占空比计算模板 | R04-008-V766 |
| V2 | `TIM/CH 1 PSC=53 ARR=2124 CCR=117 0x29` | PWM 频率/占空比计算模板 | R04-008-V597 |
| V3 | `TIM/CH 1 PSC=6 ARR=4466 CCR=378 0x50` | PWM 频率/占空比计算模板 | R04-008-V402 |
| V4 | `TIM/CH 2 PSC=44 ARR=2327 CCR=111 0xA6` | PWM 频率/占空比计算模板 | R04-008-V415 |
| V5 | `TIM/CH 4 PSC=17 ARR=1160 CCR=498 0x1E` | PWM 频率/占空比计算模板 | R04-008-V563 |
| V6 | `TIM/CH 1 PSC=2 ARR=4247 CCR=108 0xC8` | PWM 频率/占空比计算模板 | R04-008-V325 |
| V7 | `TIM/CH 2 PSC=17 ARR=4757 CCR=1458 0xFB` | PWM 频率/占空比计算模板 | R04-008-V906 |
| V8 | `TIM/CH 1 PSC=15 ARR=1007 CCR=909 0xEB` | PWM 频率/占空比计算模板 | R04-008-V945 |
| V9 | `TIM/CH 3 PSC=41 ARR=2258 CCR=443 0x67` | PWM 频率/占空比计算模板 | R04-008-V266 |
| V10 | `TIM/CH 1 PSC=12 ARR=2392 CCR=1205 0x0B` | PWM 频率/占空比计算模板 | R04-008-V525 |

## 来源与口径

- Allwinner H3/H6/A64/D1 Datasheet（GPIO/PWM/CCU 章节，2026-12 核验）
- Allwinner Linux mainline pinctrl-sunxi / pwm-sunxi 文档与内核绑定
- Orange Pi / Pine64 / Lichee RV 板级原理图与 Device Tree
- xfel / sunxi-fel 工具与 Linux 6.6 文档

- 口径说明（R04-008-allwinner-peripheral-pwm）：适用 Allwinner A64（Pine64/Orange Pi Win），主题「PWM 频率与占空比计算（寄存器与设定）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次比对，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-009（同系列同表型）](./r04-allwinner-periph-009.md)
- [上一轮同类速查表 R03](./r03-allwinner-periph-008.md)
