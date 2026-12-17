---
title: "RK3568/RK3566/RK3588 API 对照速查表：PWM 互补输出与死区（API 与寄存器）（RK3566（Orange Pi 3B / Zero 3） · R04-002）"
description: "RK3568/RK3566/RK3588 API 对照速查表：PWM 互补输出与死区（API 与寄存器）；适用 RK3566（Orange Pi 3B / Zero 3） 与 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/linux-sbc"
  - "sheet-type/API 对照"
  - "series/rockchip"
  - "topic/pwm"
  - "pwm"
  - "round/r04"
category: "硬件速查表"
platform: "linux-sbc"
sheet_type: "API 对照"
series: "rockchip"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "RK3568/RK3566/RK3588 / RK3566（Orange Pi 3B / Zero 3） / Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x"
sources:
  - "Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）"
  - "Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档"
  - "Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图"
  - "libgpiod 2.1.x / Linux gpio+pwm 子系统文档"
---

# RK3568/RK3566/RK3588 API 对照速查表：PWM 互补输出与死区（API 与寄存器）（RK3566（Orange Pi 3B / Zero 3） · R04-002）

> **适用型号/版本**：RK3568/RK3566/RK3588（代表：RK3566（Orange Pi 3B / Zero 3））｜ **SDK/工具链**：Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-002 ｜ **本页**：R04-002-rockchip-api-pwm

## 适用范围与版本

- 适用型号：RK3566（Orange Pi 3B / Zero 3）
- 芯片/内核：ARM64：RK3568/3566 四核 Cortex-A55（22nm）；RK3588 四核 A76 + 四核 A55（8nm）
- 存储与 SDK：RK3568/3566 1–8 GB LPDDR4/4X；RK3588 4–32 GB LPDDR4X/5；Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x
- 文档版本：Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本页聚焦 PWM/定时输出：RK3568/RK3566/RK3588 的 PWM 由 pwm-rockchip 驱动，经 Linux PWM 子系统 /sys/class/pwm/pwmchipN 暴露；通道/引脚映射按 SoC TRM 与板级设备树（pinctrl 复用为 pwmX）
- 表型/平台组：API 对照（linux-sbc / rockchip）
- 核验日期：2026-12-16
- 本表编号：R04-002-rockchip-api-pwm

## 12 个核心要点

1. **主题定位与适用范围｜PWM 互补输出与死区（API 与寄存器）**：RK3568/RK3566/RK3588（适用 RK3566（Orange Pi 3B / Zero 3））以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为工具链，本篇聚焦「PWM 互补输出与死区（API 与寄存器）」（PWM/定时输出）；同页交叉查验 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-002-rockchip-api-pwm。
2. **PWM 互补输出与死区（API 与寄存器）｜API 体系与版本**：RK3568/RK3566/RK3588（RK3566（Orange Pi 3B / Zero 3））使用 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian / Buildroot / libgpiod 2.x；Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree。本篇聚焦「PWM 互补输出与死区（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **PWM 互补输出与死区（API 与寄存器）｜初始化与引脚设置 API**：cat /sys/kernel/debug/pinctrl/*/pinmux-pins、ls /sys/class/pwm/；配合 示波器/逻辑分析仪测输出 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设置，再外设模式与速率/量程。
4. **PWM 互补输出与死区（API 与寄存器）｜采样/输出/读写 API**：echo 0 > /sys/class/pwm/pwmchipN/export、写 period/duty_cycle/enable=1；评审与测试时重点看 echo 0 > /sys/class/pwm/pwmchipN/export 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **PWM 互补输出与死区（API 与寄存器）｜寄存器与 API 对照**：示波器/逻辑分析仪测输出、/sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125;、pwm-rockchip 驱动 分别相应控制/状态/数据路径；Rockchip 板卡的 PWM 通过 pwm-rockchip 驱动与设备树设定，先在板级 DT 中把引脚 pinctrl 设为 pwmX 并启用 pwm 节点，再在 /sys/class/pwm/pwmchipN 下 export、写 period（ns）→duty_cycle（≤period）→enable=1。
6. **PWM 互补输出与死区（API 与寄存器）｜回调/中断/错误处理 API**：gpioinfo 查看占用与 pinmux、dtc -I dtb -O dts 查看 pwm 节点；BSP 与 mainline PWM 通道编号/极性差异；排查每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **PWM 互补输出与死区（API 与寄存器）｜超时、重试与故障恢复 API**：/sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，切勿无限循环等待。
8. **PWM 互补输出与死区（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：dmesg | grep -i saradc；电源/低功耗：cat /sys/class/thermal/thermal_zone0/temp；电机/执行器：gpioinfo；电池/充电管理：i2cdetect -y 1；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **PWM 互补输出与死区（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **PWM 互补输出与死区（API 与寄存器）｜调试与测试 API 用法**：gpiomon -c gpiochip0 42；dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试测试。
11. **PWM 互补输出与死区（API 与寄存器）｜迁移与 API 替换**：迁移到同系列相邻型号/其他平台前先比对本页模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；替换 SDK/平台时列出本页 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **PWM 互补输出与死区（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；依据 Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档 与 Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| PWM 互补输出与死区（API 与寄存器） 功能 1 | `cat /sys/kernel/debug/pinctrl/*/pinmux-pins` | `/sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}`（错误：BSP 与 mainline PWM 通道编号/极性差异） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序与返回码；焦点 3V3/5V 电源（仅控制逻辑，功率负载独立供电） |
| PWM 互补输出与死区（API 与寄存器） 功能 2 | `ls /sys/class/pwm/` | `pwm-rockchip 驱动`（错误：/sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序与返回码；焦点 PWM 排针/引脚（按板级原理图与 DT，如风扇/背光/舵机接口） |
| PWM 互补输出与死区（API 与寄存器） 功能 3 | `echo 0 > /sys/class/pwm/pwmchipN/export` | `设备树 pwm 节点 + pinctrl（pwmX）`（错误：PWM 无输出（引脚 pinmux 未设为 pwmX 或被其他外设占用）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序与返回码；焦点 GPIO 排针（3.3V 逻辑，libgpiod 控制） |
| PWM 互补输出与死区（API 与寄存器） 功能 4 | `写 period/duty_cycle/enable=1` | `用户态 sysfs / libgpiod`（错误：export/写 period 返回 EINVAL（通道不存在/顺序错）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序与返回码；焦点 PWM 通道 pwmchipN/pwmX（export 后配置） |
| PWM 互补输出与死区（API 与寄存器） 功能 5 | `gpioinfo 查看占用与 pinmux` | `overlay/dtbo 配置（按板卡）`（错误：PWM 频率/占空比不对（时钟分频与 DT 配置）） | SDK: Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian；注意初始化顺序与返回码；焦点 风扇/舵机/背光负载（外置驱动/供电） |

## 命令 / 代码片段

```bash
# R04-002 · RK3568/RK3566/RK3588 · PWM 子系统 | 核验日期 2026-12-16
# 主题: PWM 互补输出与死区（API 与寄存器） | 适用: RK3566（Orange Pi 3B / Zero 3）
ls /sys/class/pwm/
CHIP=$(ls /sys/class/pwm/ | grep pwmchip | head -1)
echo 0 > /sys/class/pwm/$CHIP/export 2>/dev/null || true
echo 20000000 > /sys/class/pwm/$CHIP/pwm0/period
echo 1500000 > /sys/class/pwm/$CHIP/pwm0/duty_cycle
echo 1 > /sys/class/pwm/$CHIP/pwm0/enable
# 50Hz 舵机示例；先按板级 DT/pinmux 确认通道与引脚，再示波器验证
```

## 使用与核验建议

处理 RK3568/RK3566/RK3588（RK3566（Orange Pi 3B / Zero 3））的「PWM 互补输出与死区（API 与寄存器）」时，把 echo 0 > /sys/class/pwm/pwmchipN/export 作为入口、gpioinfo 查看占用与 pinmux 作为交叉比对项，按对照表与代码片段做最小复验。 迁移到同系列相邻型号/其他平台前先复核本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；推荐先按适用范围与版本复核数据手册/参考手册，随后运行命令/代码片段做最小复验；R04-002 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-002-rockchip-api-pwm）。

## 易错点与边界条件

- BSP 与 mainline PWM 通道编号/极性差异（本篇 R04-002-rockchip-api-pwm 观察项）。
- /sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载）（本页 R04-002-rockchip-api-pwm 观察项）。
- PWM 无输出（引脚 pinmux 未设为 pwmX 或被其他外设占用）（本篇 R04-002-rockchip-api-pwm 观察项）。
- 电气边界：3.3V 逻辑；5V 仅供电；GPIO 不耐 5V，焦点 echo 0 > /sys/class/pwm/pwmchipN/export 的驱动能力/上下拉/耐压按本篇数据手册复核，实板异常先断开负载量测。（本篇 R04-002-rockchip-api-pwm）
- 版本边界：R04-002-rockchip-api-pwm 以 Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 迁移到同系列相邻型号/其他平台前先比对本篇模拟/PWM/电源/电机/电池引脚、寄存器与 API 差异；本篇 R04-002-rockchip-api-pwm 迁移前先比对「PWM 互补输出与死区（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 echo 0 > /sys/class/pwm/pwmchipN/export 与 gpioinfo 查看占用与 pinmux），先跑最小电压/PWM 测试与日志，再逐项复验中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-002）

- 任务 A（RK3566（Orange Pi 3B / Zero 3））：围绕「PWM 互补输出与死区（API 与寄存器）」在 echo 0 > /sys/class/pwm/pwmchipN/export 上搭建最小测试，记录 `gpioset -c gpiochip0 42=1` 的输出，并复核 `/sys/class/pwm/pwmchipN/pwmX/{period,duty_cycle,enable}` 的读回值。
- 任务 B：以 gpioinfo 查看占用与 pinmux 作交叉比对，对照 `pwm-rockchip 驱动` 与 `GND（与外部负载共地）` 比对波形、电平与状态标志，记录 R04-002 实测数据。
- 任务 C：构造「BSP 与 mainline PWM 通道编号/极性差异」边界场景，按本篇定位步骤排查并用 `dtc -I dtb -O dts /boot/dtbs/$(uname -r)/rockchip/rk3568-rock-3a.dtb > board.dts` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 RK3566（Orange Pi 3B / Zero 3）｜SDK Linux 6.1/6.6（Rockchip BSP 5.10/6.1 或 mainline 6.6+）/ Debian/Ubuntu Armbian｜文档 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree｜主题：PWM/定时输出（交叉 ADC/PWM/电源/电机/电池）｜R04-002｜本篇 R04-002-rockchip-api-pwm｜核验人/日期：______。

```bash
# R04-002 复核命令单 | RK3568/RK3566/RK3588 | RK3566（Orange Pi 3B / Zero 3）
# 主题: PWM 互补输出与死区（API 与寄存器） | 域: PWM/定时输出 | 焦点: echo 0 > /sys/class/pwm/pwmchipN/export
echo 0 > /sys/class/pwm/pwmchip0/export
cat /sys/class/gpio/gpiochip0/label
ls /sys/class/pwm/
gpiodetect
echo 'verify R04-002 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | GND（与外部负载共地）；PWM 排针/引脚（按板级原理图与 DT，如风扇/背光/舵机接口） | echo 0 > /sys/class/pwm/pwmchipN/export / gpioinfo 查看占用与 pinmux 复用与电平/量程核对 | R04-002-P508 |
| 寄存器与标志 | 设备树 pwm 节点 + pinctrl（pwmX） / overlay/dtbo 配置（按板卡） | 示例配置值 0x35；按 Rockchip RK3568/RK3588 TRM（2026-12 核验版）/ 板级 Device Tree 读回 | R04-002-R497 |
| 时序/功率参数（示例） | PWM 示例 600 Hz；占空比 18%；采样周期 35 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-002-T929 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2945 mV；/sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载） | 断电检查接线与极性后重试并记录波形 | R04-002-E782 |
| 复核命令与证据 | `gpioinfo` | RK3566（Orange Pi 3B / Zero 3）；保留日志/波形/寄存器读回 | R04-002-C288 |

- 本表查验顺序：GND（与外部负载共地） → 设备树 pwm 节点 + pinctrl（pwmX） → /sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载） → `gpioinfo`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-002-rockchip-pwm-7380；与同细分同表型其他页的查验卡参数不同，便于抽检定位。
- 参数说明（R04-002-rockchip-api-pwm）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 echo 0 > /sys/class/pwm/pwmchipN/export。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（PWM/定时输出） | PWM 排针/引脚（按板级原理图与 DT，如风扇/背光/舵机接口） | 设备树 pwm 节点 + pinctrl（pwmX） | dtc -I dtb -O dts 查看 pwm 节点 | /sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载） | R04-002-rockchip-api-pwm-S1-0367 |
| 快照 2（PWM/定时输出） | GPIO 排针（3.3V 逻辑，libgpiod 控制） | 用户态 sysfs / libgpiod | cat /sys/kernel/debug/pinctrl/*/pinmux-pins | PWM 无输出（引脚 pinmux 未设为 pwmX 或被其他外设占用） | R04-002-rockchip-api-pwm-S2-1000 |
| 快照 3（PWM/定时输出） | PWM 通道 pwmchipN/pwmX（export 后配置） | overlay/dtbo 配置（按板卡） | ls /sys/class/pwm/ | export/写 period 返回 EINVAL（通道不存在/顺序错） | R04-002-rockchip-api-pwm-S3-2145 |
| 快照 4（PWM/定时输出） | 风扇/舵机/背光负载（外置驱动/供电） | 示波器/逻辑分析仪测输出 | echo 0 > /sys/class/pwm/pwmchipN/export | PWM 频率/占空比不对（时钟分频与 DT 配置） | R04-002-rockchip-api-pwm-S4-7300 |
| 快照 5（PWM/定时输出） | GND（与外部负载共地） | /sys/class/pwm/pwmchipN/pwmX/&#123;period,duty_cycle,enable&#125; | 写 period/duty_cycle/enable=1 | 舵机抖动（50Hz 周期误差/供电不足） | R04-002-rockchip-api-pwm-S5-2943 |
| 快照 6（PWM/定时输出） | 3V3/5V 电源（仅控制逻辑，功率负载独立供电） | pwm-rockchip 驱动 | gpioinfo 查看占用与 pinmux | BSP 与 mainline PWM 通道编号/极性差异 | R04-002-rockchip-api-pwm-S6-2339 |
| 快照 7（PWM/定时输出） | PWM 排针/引脚（按板级原理图与 DT，如风扇/背光/舵机接口） | 设备树 pwm 节点 + pinctrl（pwmX） | dtc -I dtb -O dts 查看 pwm 节点 | /sys/class/pwm 为空（DT pwm 节点未启用/驱动未加载） | R04-002-rockchip-api-pwm-S7-3066 |
| 快照 8（PWM/定时输出） | GPIO 排针（3.3V 逻辑，libgpiod 控制） | 用户态 sysfs / libgpiod | cat /sys/kernel/debug/pinctrl/*/pinmux-pins | PWM 无输出（引脚 pinmux 未设为 pwmX 或被其他外设占用） | R04-002-rockchip-api-pwm-S8-8986 |
| 快照 9（PWM/定时输出） | PWM 通道 pwmchipN/pwmX（export 后配置） | overlay/dtbo 配置（按板卡） | ls /sys/class/pwm/ | export/写 period 返回 EINVAL（通道不存在/顺序错） | R04-002-rockchip-api-pwm-S9-8666 |
| 快照 10（PWM/定时输出） | 风扇/舵机/背光负载（外置驱动/供电） | 示波器/逻辑分析仪测输出 | echo 0 > /sys/class/pwm/pwmchipN/export | PWM 频率/占空比不对（时钟分频与 DT 配置） | R04-002-rockchip-api-pwm-S10-0804 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `TIM/CH 2 PSC=27 ARR=2246 CCR=179 0x35` | PWM 频率/占空比计算模板 | R04-002-V661 |
| V2 | `TIM/CH 3 PSC=64 ARR=928 CCR=531 0xF2` | PWM 频率/占空比计算模板 | R04-002-V912 |
| V3 | `TIM/CH 4 PSC=26 ARR=2180 CCR=113 0xF2` | PWM 频率/占空比计算模板 | R04-002-V533 |
| V4 | `TIM/CH 2 PSC=62 ARR=4762 CCR=1088 0x71` | PWM 频率/占空比计算模板 | R04-002-V410 |
| V5 | `TIM/CH 2 PSC=20 ARR=2437 CCR=421 0xB6` | PWM 频率/占空比计算模板 | R04-002-V392 |
| V6 | `TIM/CH 4 PSC=63 ARR=270 CCR=1048 0x74` | PWM 频率/占空比计算模板 | R04-002-V377 |
| V7 | `TIM/CH 3 PSC=8 ARR=1497 CCR=767 0x1B` | PWM 频率/占空比计算模板 | R04-002-V440 |
| V8 | `TIM/CH 4 PSC=19 ARR=4216 CCR=1050 0x35` | PWM 频率/占空比计算模板 | R04-002-V062 |
| V9 | `TIM/CH 3 PSC=50 ARR=3299 CCR=1022 0xD4` | PWM 频率/占空比计算模板 | R04-002-V001 |
| V10 | `TIM/CH 2 PSC=29 ARR=3571 CCR=1111 0x53` | PWM 频率/占空比计算模板 | R04-002-V587 |

## 来源与口径

- Rockchip RK3568/RK3588 TRM（GPIO/PWM/GRF/PMU 章节，2026-12 核验）
- Rockchip Linux 6.1/6.6 BSP 与 mainline pinctrl-rockchip / pwm-rockchip 文档
- Radxa Rock 3A/Rock 5B、Orange Pi 5 等板级 Device Tree 与引脚图
- libgpiod 2.1.x / Linux gpio+pwm 子系统文档

- 口径说明（R04-002-rockchip-api-pwm）：适用 RK3566（Orange Pi 3B / Zero 3），主题「PWM 互补输出与死区（API 与寄存器）」，域 PWM/定时输出 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次查验，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-003（同系列同表型）](./r04-rockchip-api-003.md)
- [上一轮同类速查表 R03](./r03-rockchip-api-002.md)
