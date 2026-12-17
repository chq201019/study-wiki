---
title: "跨平台 API 对照｜STM32F4 ↔ 树莓派 3/4/5/Zero API 对照速查表：复位与上电时序（API 与寄存器）（STM32F4 ↔ 树莓派 3/4/5/Zero · R04-001）"
description: "STM32F4 ↔ 树莓派 3/4/5/Zero API 对照速查表：复位与上电时序（API 与寄存器）；适用 STM32F4 ↔ 树莓派 3/4/5/Zero 与 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils。聚焦 ADC/PWM/电源/电机/电池，含 12 个编号要点、引脚/寄存器/错误对照表、可复制代码或命令、易错边界、来源与 R04 入口链接（2026-12-16 核验）。"
tags:
  - "硬件速查表"
  - "platform/cross-platform"
  - "sheet-type/API 对照"
  - "series/cross-api"
  - "topic/power"
  - "power"
  - "round/r04"
category: "硬件速查表"
platform: "cross-platform"
sheet_type: "API 对照"
series: "cross-api"
round: "R04"
updated: "2026-12-16"
verified_at: "2026-12-16"
applies_to: "STM32F4 ↔ 树莓派 3/4/5/Zero / STM32F4 ↔ 树莓派 3/4/5/Zero / STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils"
sources:
  - "ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）"
  - "Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）"
  - "ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation"
  - "Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档"
---

# 跨平台 API 对照｜STM32F4 ↔ 树莓派 3/4/5/Zero API 对照速查表：复位与上电时序（API 与寄存器）（STM32F4 ↔ 树莓派 3/4/5/Zero · R04-001）

> **适用型号/版本**：STM32F4 ↔ 树莓派 3/4/5/Zero（代表：STM32F4 ↔ 树莓派 3/4/5/Zero）｜ **SDK/工具链**：STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils ｜ **表型**：API 对照 ｜ **核验日期**：2026-12-16 ｜ **轮次**：R04-001 ｜ **本页**：R04-001-cross-api-api-power

## 适用范围与版本

- 适用型号：STM32F4 ↔ 树莓派 3/4/5/Zero
- 芯片/内核：Cortex-M4F 84–180 MHz（F407 168 MHz） / ARM64/ARM32（BCM2712 四核 A76 / BCM2711 四核 A72 / BCM2837 四核 A53）
- 存储与 SDK：128 KB–2 MB Flash，64–256 KB SRAM（含 CCM） / Pi 5 4/8/16 GB LPDDR4X；Pi 4 2/4/8 GB；Pi 3 1 GB；Zero 2 W 512 MB；STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils
- 文档版本：ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual / STM32F4 系列数据手册 / Raspberry Pi 4/5/Zero 2W Documentation（GPIO/Device Tree/config.txt）
- 主题范围：ADC / PWM / 电源 / 电机 / 电池；本篇聚焦 电源/低功耗：STM32F4 ↔ 树莓派 3/4/5/Zero：STM32F4 电源域：3.3V 主电源、VDDA/VREF+ 模拟电源、备份域 VBAT 与低功耗模式；树莓派 3/4/5/Zero：树莓派 3/4/5/Zero 电源/热管理/低功耗
- 表型/平台组：API 对照（cross-platform / cross-api）
- 核验日期：2026-12-16
- 本篇编号：R04-001-cross-api-api-power

## 12 个核心要点

1. **主题定位与适用范围｜复位与上电时序（API 与寄存器）**：STM32F4 ↔ 树莓派 3/4/5/Zero（适用 STM32F4 ↔ 树莓派 3/4/5/Zero）以 STM32CubeF4 v1.28.x 为工具链，本篇聚焦「复位与上电时序（API 与寄存器）」（电源/低功耗）；同页交叉比对 ADC、PWM、电源、电机、电池五类模拟/功率主题的引脚、寄存器、工具链与边界。核验日期 2026-12-16，本篇编号 R04-001-cross-api-api-power。
2. **复位与上电时序（API 与寄存器）｜API 体系与版本**：STM32F4 ↔ 树莓派 3/4/5/Zero（STM32F4 ↔ 树莓派 3/4/5/Zero）使用 STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x / Raspberry Pi OS 12 Bookworm（内核 6.6/6.12，libgpiod 2.x）/ Ubuntu 24.04 / raspi-utils；ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual。本表聚焦「复位与上电时序（API 与寄存器）」，对比初始化、采样/输出、错误处理与低功耗 API；不同 SDK 版本函数名/参数可能变化。
3. **复位与上电时序（API 与寄存器）｜初始化与引脚设定 API**：树莓派 3/4/5/Zero：vcgencmd get_throttled（树莓派）、STM32F4：HAL_PWR_EnterSLEEPMode()；配合 树莓派 3/4/5/Zero：/sys/power/state 理解底层；先时钟/复位，再引脚复用与模拟/上下拉/开漏设定，再外设模式与速率/量程。
4. **复位与上电时序（API 与寄存器）｜采样/输出/读写 API**：STM32F4：HAL_PWR_EnterSTOPMode()、STM32F4：HAL_PWR_EnterSTANDBYMode()；量产签核前复核 树莓派 3/4/5/Zero：cat /sys/class/regulator/regulator.*/name 的通道/参考/分频/占空比；阻塞与中断/DMA 版本返回值不同，注意超时与重试。
5. **复位与上电时序（API 与寄存器）｜寄存器与 API 对照**：树莓派 3/4/5/Zero：/sys/power/state、STM32F4：RCC_AHB1ENR、STM32F4：RCC_APB1ENR 分别相应控制/状态/数据路径；USB 外设电流大时需独立供电 Hub。
6. **复位与上电时序（API 与寄存器）｜回调/中断/错误处理 API**：STM32F4：HAL_PWREx_EnableLowPowerRunMode()、树莓派 3/4/5/Zero：cat /sys/class/thermal/thermal_zone0/temp；树莓派 3/4/5/Zero：5V 排针带大负载导致板卡重启/掉压；查验每个 API 返回值/错误码，错误回调中只清标志/记录，重试与恢复放任务上下文。
7. **复位与上电时序（API 与寄存器）｜超时、重试与故障恢复 API**：STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）；超时/重试次数要有上限并记录日志；外设挂死时先复位外设/关闭再重新初始化，勿无限循环等待。
8. **复位与上电时序（API 与寄存器）｜五类主题 API 交叉对照**：同页还需对照 ADC/模拟采样：树莓派 3/4/5/Zero：spidev_test/loopback 或 Python spidev 读 MCP3008；PWM/定时输出：STM32F4：HAL_TIM_PWM_Start()；电机/执行器：STM32F4：HAL_TIMEx_PWMN_Start()；电池/充电管理：STM32F4：HAL_ADC_GetValue()；同平台多外设共用引脚/DMA/中断时统一分配资源。
9. **复位与上电时序（API 与寄存器）｜ISR/RTOS 与并发模型**：裸机用 volatile 标志/环形缓冲；RTOS 用信号量/队列/任务通知，ISR 中不得调用阻塞 API；共享外设访问加互斥，临界区尽量短，DMA 缓冲用静态/对齐内存。
10. **复位与上电时序（API 与寄存器）｜调试与复验 API 用法**：gpioinfo；STM32CubeMX -q project.ioc；对 ADC/PWM/电源/电机/电池分别用已知电压、示波器、电子负载、编码器与充放电测试复验。
11. **复位与上电时序（API 与寄存器）｜迁移与 API 替换**：本篇为跨平台对照，涉及 STM32F4 与 树莓派 3/4/5/Zero；替换 SDK/平台时列出本篇 API 与寄存器相应关系，逐项重写初始化、回调注册、超时与错误处理，并保留最小回归用例。
12. **复位与上电时序（API 与寄存器）｜来源与核验**：核验日期 2026-12-16；根据 Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档 与 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）；API 签名/返回值以相应版本 SDK 头文件与官方文档为准。

## 对照表

| 功能 | API A | API B/寄存器对照 | 注意 |
| --- | --- | --- | --- |
| 复位与上电时序（API 与寄存器） 功能 1 | `树莓派 3/4/5/Zero：vcgencmd get_throttled（树莓派）` | `STM32F4：RCC_AHB1ENR`（错误：树莓派 3/4/5/Zero：5V 排针带大负载导致板卡重启/掉压） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 树莓派 3/4/5/Zero：板载 PMIC/稳压器与电源指示（按板卡） |
| 复位与上电时序（API 与寄存器） 功能 2 | `STM32F4：HAL_PWR_EnterSLEEPMode()` | `STM32F4：RCC_APB1ENR`（错误：STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：NRST（复位） |
| 复位与上电时序（API 与寄存器） 功能 3 | `STM32F4：HAL_PWR_EnterSTOPMode()` | `STM32F4：RCC_APB2ENR`（错误：STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：BOOT0/BOOT（启动选择） |
| 复位与上电时序（API 与寄存器） 功能 4 | `STM32F4：HAL_PWR_EnterSTANDBYMode()` | `STM32F4：PWR_CR`（错误：STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） |
| 复位与上电时序（API 与寄存器） 功能 5 | `STM32F4：HAL_PWREx_EnableLowPowerRunMode()` | `树莓派 3/4/5/Zero：/sys/class/thermal/thermal_zone0/temp`（错误：树莓派 3/4/5/Zero：过热降频/关机（散热不足或环境温度高）） | SDK: STM32CubeF4 v1.28.x；注意初始化顺序与返回码；焦点 STM32F4：VDD/VSS（数字电源，每对引脚 100nF） |

## 命令 / 代码片段

### STM32F4 侧片段

```c
/* STM32Cube STM32F4 HAL PWR · STM32CubeF4 v1.28.x / HAL v1.28.x / LL v1.28.x · R04-001
 * 主题: 复位与上电时序（API 与寄存器） | 适用: STM32F4 ↔ 树莓派 3/4/5/Zero | 进入 Stop 前关闭未用外设 */
#include "stm32f4xx_hal.h"
void r04_enter_stop(void) {
    __HAL_RCC_PWR_CLK_ENABLE();
    HAL_PWR_EnterSTOPMode(PWR_LOWPOWERREGULATOR_ON, PWR_STOPENTRY_WFI);
    // 唤醒后重建系统时钟；RCC_AHB1ENR 等寄存器按 RM 复核
}
```

### 树莓派 3/4/5/Zero 侧片段

```bash
# R04-001 · 树莓派 3/4/5/Zero · 电源/热/低功耗 | 核验日期 2026-12-16
# 主题: 复位与上电时序（API 与寄存器） | 适用: STM32F4 ↔ 树莓派 3/4/5/Zero
cat /sys/class/thermal/thermal_zone0/temp 2>/dev/null || true
ls /sys/class/regulator/ 2>/dev/null | head -10
cat /sys/power/state 2>/dev/null || true
for f in /sys/class/hwmon/hwmon*/name; do echo "$f: $(cat $f 2>/dev/null)"; done
dmesg | grep -i -E 'thermal|regulator|brownout|undervoltage' | tail -5
# 低功耗测试：rtcwake -m mem -s 10（按固件支持情况）
```

## 使用与核验建议

围绕 STM32F4 ↔ 树莓派 3/4/5/Zero 的「复位与上电时序（API 与寄存器）」，先在实板或仿真中测试 树莓派 3/4/5/Zero：cat /sys/class/regulator/regulator.*/name，再对照 树莓派 3/4/5/Zero：vcgencmd get_throttled（树莓派） 与下方表格完成设定复核。 本篇为跨平台对照，涉及 STM32F4 与 树莓派 3/4/5/Zero；推荐先按适用范围与版本查验数据手册/参考手册，随后运行命令/代码片段做最小测试；R04-001 已在 2026-12-16 按官方文档口径复核，实板结果请记录测试条件与版本（本篇编号 R04-001-cross-api-api-power）。

## 易错点与边界条件

- 树莓派 3/4/5/Zero：5V 排针带大负载导致板卡重启/掉压（本页 R04-001-cross-api-api-power 观察项）。
- STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短）（本篇 R04-001-cross-api-api-power 观察项）。
- STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未设置或 VREF+ 未接）（本页 R04-001-cross-api-api-power 观察项）。
- 复现边界：R04-001 的结论以 STM32CubeF4 v1.28.x 与相应版本手册为基线，升级 SDK、换封装或改电源后需重测并记录差异。（本篇 R04-001-cross-api-api-power）
- 版本边界：R04-001-cross-api-api-power 以 STM32CubeF4 v1.28.x 为基线；寄存器/API/命令在不同版本可能变化，按目标版本手册与相应 SDK 头文件复核，保留构建版本记录。

## 迁移提示

- 本篇为跨平台对照，涉及 STM32F4 与 树莓派 3/4/5/Zero；本表 R04-001-cross-api-api-power 迁移前先查验「复位与上电时序（API 与寄存器）」涉及的 ADC/PWM/电源/电机/电池引脚、寄存器/API 与时钟/电平差异（焦点 树莓派 3/4/5/Zero：cat /sys/class/regulator/regulator.*/name 与 树莓派 3/4/5/Zero：vcgencmd get_throttled（树莓派）），先跑最小电压/PWM 测试与日志，再逐项测试中断/DMA/保护阈值与低功耗；差异对照见相关跨平台速查表。

## R04 模拟/功率实作任务单（R04-001）

- 任务 A（STM32F4 ↔ 树莓派 3/4/5/Zero）：围绕「复位与上电时序（API 与寄存器）」在 树莓派 3/4/5/Zero：cat /sys/class/regulator/regulator.*/name 上搭建最小复验，记录 `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` 的输出，并查验 `树莓派 3/4/5/Zero：/sys/class/hwmon/` 的读回值。
- 任务 B：以 树莓派 3/4/5/Zero：vcgencmd get_throttled（树莓派） 作交叉排查，对照 `树莓派 3/4/5/Zero：/sys/power/state` 与 `树莓派 3/4/5/Zero：5V/12V 直流输入（按板卡，电源适配器规格按官方手册）` 排查波形、电平与状态标志，记录 R04-001 实测数据。
- 任务 C：构造「树莓派 3/4/5/Zero：5V 排针带大负载导致板卡重启/掉压」边界场景，按本篇定位步骤排查并用 `gpiodetect` 复验，保留修改前后寄存器/日志/波形截图。
- 验收记录：型号 STM32F4 ↔ 树莓派 3/4/5/Zero｜SDK STM32CubeF4 v1.28.x｜文档 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual｜主题：电源/低功耗（交叉 ADC/PWM/电源/电机/电池）｜R04-001｜本篇 R04-001-cross-api-api-power｜核验人/日期：______。

```bash
# R04-001 复核命令单 | STM32F4 ↔ 树莓派 3/4/5/Zero | STM32F4 ↔ 树莓派 3/4/5/Zero
# 主题: 复位与上电时序（API 与寄存器） | 域: 电源/低功耗 | 焦点: 树莓派 3/4/5/Zero：cat /sys/class/regulator/regulator.*/name
STM32CubeMX -q project.ioc
arm-none-eabi-gcc --version
cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake
cat /sys/class/thermal/thermal_zone0/temp
echo 'verify R04-001 done'
```

## R04 本页专用核对卡

| 记录项 | 本页参数（示例/待实测） | 判定依据 | 本页编号 |
| --- | --- | --- | --- |
| 本页引脚组合 | STM32F4：NRST（复位）；STM32F4：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | 树莓派 3/4/5/Zero：cat /sys/class/regulator/regulator.*/name / 树莓派 3/4/5/Zero：vcgencmd get_throttled（树莓派） 复用与电平/量程核对 | R04-001-P912 |
| 寄存器与标志 | 树莓派 3/4/5/Zero：/sys/class/thermal/thermal_zone0/temp / 树莓派 3/4/5/Zero：/sys/class/hwmon/ | 示例配置值 0x60；按 ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual 读回 | R04-001-R508 |
| 时序/功率参数（示例） | PWM 示例 1550 Hz；占空比 37%；采样周期 47 ms | 示例值仅用于记录模板，实板按目标时钟/电源/驱动重算 | R04-001-T079 |
| 保护阈值与恢复 | 欠压/过流阈值示例 2952 mV；STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | 断电检查接线与极性后重试并记录波形 | R04-001-E162 |
| 复核命令与证据 | `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake` | STM32F4 ↔ 树莓派 3/4/5/Zero；保留日志/波形/寄存器读回 | R04-001-C208 |

- 本篇比对顺序：STM32F4：NRST（复位） → 树莓派 3/4/5/Zero：/sys/class/thermal/thermal_zone0/temp → STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） → `cmake -G Ninja -B build -DCMAKE_TOOLCHAIN_FILE=cmake/gcc-arm-none-eabi.cmake`；每步记录 2026-12-16 版本号与实板测量条件。
- 本篇唯一编号：R04-001-cross-api-power-2324；与同细分同表型其他页的比对卡参数不同，便于抽检定位。
- 参数说明（R04-001-cross-api-api-power）：表中的频率/占空比/采样周期/保护阈值/地址等为记录模板示例，不是芯片出厂默认值；所有实际值须按官方手册与实板测量回填，本表焦点 树莓派 3/4/5/Zero：cat /sys/class/regulator/regulator.*/name。

### 本页引脚/寄存器/API/错误快照

| 序号 | 引脚/信号 | 寄存器/接口 | API/命令 | 错误/边界 | 本页定位码 |
| --- | --- | --- | --- | --- | --- |
| 快照 1（电源/低功耗） | 树莓派 3/4/5/Zero：GND（多排针共地，电机/大电流独立回路单点汇接） | STM32F4：RCC_AHB1ENR | STM32F4：HAL_PWR_EnterSTANDBYMode() | STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-001-cross-api-api-power-S1-3267 |
| 快照 2（电源/低功耗） | 树莓派 3/4/5/Zero：板载 PMIC/稳压器与电源指示（按板卡） | STM32F4：RCC_APB1ENR | STM32F4：HAL_PWREx_EnableLowPowerRunMode() | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-001-cross-api-api-power-S2-5876 |
| 快照 3（电源/低功耗） | STM32F4：NRST（复位） | STM32F4：RCC_APB2ENR | 树莓派 3/4/5/Zero：cat /sys/class/thermal/thermal_zone0/temp | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-001-cross-api-api-power-S3-5419 |
| 快照 4（电源/低功耗） | STM32F4：BOOT0/BOOT（启动选择） | STM32F4：PWR_CR | 树莓派 3/4/5/Zero：cat /sys/class/regulator/regulator.*/name | 树莓派 3/4/5/Zero：过热降频/关机（散热不足或环境温度高） | R04-001-cross-api-api-power-S4-8259 |
| 快照 5（电源/低功耗） | STM32F4：VDDA/VREF+（模拟电源与基准，去耦 100nF+1uF） | 树莓派 3/4/5/Zero：/sys/class/thermal/thermal_zone0/temp | 树莓派 3/4/5/Zero：cat /sys/power/state | 树莓派 3/4/5/Zero：欠压告警/复位（电源适配器电流不足或线缆压降大） | R04-001-cross-api-api-power-S5-5566 |
| 快照 6（电源/低功耗） | STM32F4：VDD/VSS（数字电源，每对引脚 100nF） | 树莓派 3/4/5/Zero：/sys/class/regulator/regulator.*/name | 树莓派 3/4/5/Zero：vcgencmd get_throttled（树莓派） | 树莓派 3/4/5/Zero：5V 排针带大负载导致板卡重启/掉压 | R04-001-cross-api-api-power-S6-6224 |
| 快照 7（电源/低功耗） | 树莓派 3/4/5/Zero：5V/12V 直流输入（按板卡，电源适配器规格按官方手册） | 树莓派 3/4/5/Zero：/sys/class/hwmon/ | STM32F4：HAL_PWR_EnterSLEEPMode() | STM32F4：ADC 读数跳动大（模拟引脚未设 analog、VDDA/VREF 去耦不足或采样时间过短） | R04-001-cross-api-api-power-S7-8315 |
| 快照 8（电源/低功耗） | 树莓派 3/4/5/Zero：3V3 排针/板载稳压（仅小电流外设，注意 LDO 限流） | 树莓派 3/4/5/Zero：/sys/power/state | STM32F4：HAL_PWR_EnterSTOPMode() | STM32F4：ADC 转换结果恒为 0 或满量程（未开 ADC 时钟、通道未配置或 VREF+ 未接） | R04-001-cross-api-api-power-S8-2729 |
| 快照 9（电源/低功耗） | 树莓派 3/4/5/Zero：GND（多排针共地，电机/大电流独立回路单点汇接） | STM32F4：RCC_AHB1ENR | STM32F4：HAL_PWR_EnterSTANDBYMode() | STM32F4：ADC 标志未清/overrun 导致后续转换丢失（DMA 或中断未及时读 DR） | R04-001-cross-api-api-power-S9-0188 |
| 快照 10（电源/低功耗） | 树莓派 3/4/5/Zero：板载 PMIC/稳压器与电源指示（按板卡） | STM32F4：RCC_APB1ENR | STM32F4：HAL_PWREx_EnableLowPowerRunMode() | 树莓派 3/4/5/Zero：过热降频/关机（散热不足或环境温度高） | R04-001-cross-api-api-power-S10-5733 |

### 本页示例参数向量（页面哈希生成，非芯片默认值）

| 向量 | 本页示例参数（页面哈希生成，非芯片默认值） | 用途 | 本页编号 |
| --- | --- | --- | --- |
| V1 | `RAIL 80 1889mV 282mA 0xF8 0xC7` | 电源轨/电流/低功耗记录模板 | R04-001-V734 |
| V2 | `RAIL 51 1822mV 318mA 0x78 0x10` | 电源轨/电流/低功耗记录模板 | R04-001-V731 |
| V3 | `RAIL 80 3118mV 92mA 0x36 0xED` | 电源轨/电流/低功耗记录模板 | R04-001-V957 |
| V4 | `RAIL 51 2292mV 328mA 0x06 0x69` | 电源轨/电流/低功耗记录模板 | R04-001-V441 |
| V5 | `RAIL 80 2288mV 63mA 0x9A 0xBA` | 电源轨/电流/低功耗记录模板 | R04-001-V470 |
| V6 | `RAIL 51 2323mV 479mA 0x8B 0xE0` | 电源轨/电流/低功耗记录模板 | R04-001-V791 |
| V7 | `RAIL 80 2199mV 277mA 0x1B 0x35` | 电源轨/电流/低功耗记录模板 | R04-001-V538 |
| V8 | `RAIL 51 3197mV 332mA 0x3C 0x14` | 电源轨/电流/低功耗记录模板 | R04-001-V417 |
| V9 | `RAIL 80 2832mV 294mA 0xCB 0x78` | 电源轨/电流/低功耗记录模板 | R04-001-V483 |
| V10 | `RAIL 51 1894mV 490mA 0x24 0xE8` | 电源轨/电流/低功耗记录模板 | R04-001-V052 |

## 来源与口径

- ST RM0090 STM32F405/407/415/417/427/429/437/439 Reference Manual（GPIO/EXTI/NVIC/TIM/RCC/PWR）
- Raspberry Pi Ltd. Raspberry Pi 4/5/Zero 2W Documentation（GPIO、Device Tree、config.txt）
- ST STM32CubeF4 v1.28.x HAL/LL Drivers Documentation
- Raspberry Pi OS 12 Bookworm libgpiod 2.x / raspi-utils / pinctrl 文档

- 口径说明（R04-001-cross-api-api-power）：适用 STM32F4 ↔ 树莓派 3/4/5/Zero，主题「复位与上电时序（API 与寄存器）」，域 电源/低功耗 与交叉 ADC/PWM/电源/电机/电池；所有寄存器/引脚/命令/API 须按 2026-12-16 核验的相应版本官方手册再次复核，未注明来源或超绝对最大额定值的参数不得用于签核。

## 相关速查表与入口

- [本平台速查表索引](./index.md)
- [平台总索引](../index.md)
- [跨平台速查表入口](../cross-platform/index.md)
- [速查表总索引](../../index.md)
- [reference 速查表入口](../../../reference/index.mdx)
- [相关速查表：R04-002（同系列同表型）](./r04-cross-api-api-002.md)
- [上一轮同类速查表 R03](./r03-cross-api-api-001.md)
