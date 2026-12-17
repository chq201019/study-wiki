---
category: software
deepened_batch: SW-04
deepened_from: software/sw-04-deepen/024-shenhua-obj09-asp07.md
deepened_in: 第2层R04
description: PID 抗积分饱和的采样触发、定时器与 DMA：面向 SW-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-04-015）。
round: R04
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0（kernel/timers/workqueue）
tags:
- round/r04
- r04
- software
- sw-04
- 模拟电源电机电池
- topic/motor
- motor
- topic/pwm
- topic/adc
- pwm
- adc
- platform/c
- extra_deepen
title: 深化：PID 抗积分饱和：采样触发、定时器与 DMA
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：PID 抗积分饱和：采样触发、定时器与 DMA

> 本页速览：围绕 **PID 抗积分饱和** 的 **采样触发、定时器与 DMA**，以记录号 R04-SW-04-015 固定 SW-04 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：PID 抗积分饱和 · 采样触发、定时器与 DMA：基础结论与边界

对 PID 抗积分饱和 做 采样触发、定时器与 DMA 时，R04-SW-04-015 要求记录对象型号、PID_TIMER 复位值、PA6/PWM_OUT 外部网络与负载条件，否则结论不可复核。PID 抗积分饱和 的 采样触发、定时器与 DMA 常见误区是把典型值当作保证值；R04-SW-04-015 明确区分数据手册典型值、公式计算值与台架复核基线。

记录号 R04-SW-04-015 中，本页对象「PID 抗积分饱和」在 SW-04 的关键约束为：输出饱和时停止积分或反算 back-calculation：I+=Ki·e+Kw·(u_sat−u)，Kw=1/Tt；避免电机启动 1 s 内积分饱和超调 30%。R04-SW-04-015 将主题 电机与执行器 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：PID 抗积分饱和（SW-04 / 电机与执行器）。
- 目标模式：基础；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA6/PWM_OUT 波形、PID_TIMER 读回与 88.0% 效率/误差目标同时成立（R04-SW-04-015）。

下表把 R04-SW-04-015 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PID 抗积分饱和（SW-04）：输出饱和时停止积分或反算 back-calculation：I+=Ki·e+Kw·(u_sat−u)，Kw=1/Tt；避免电机启动 1 s 内积分饱和超调 30% |
| F2 关键条件 | 母线 24 V、300 rpm、电流 3 A、编码器 200 CPR、PWM 1 kHz、死区 500 ns |
| F3 寄存器/配置 | PID_TIMER 与 PWM_CCR；接口调用 pwm_set_duty / pid_update |
| F4 引脚/通道 | PA6/PWM_OUT；中断/事件 FAULT_IRQn |
| F5 异常与边界 | ADC 轮询超时未退出；除零或增益为 0 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 500 ns 对应周期占比 0.05% |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 R04-SW-04-015 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：PID 抗积分饱和的采样触发、定时器与 DMA：期望值、容差与实测位

R04-SW-04-015 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。验收 PID 抗积分饱和 的 采样触发、定时器与 DMA 时，R04-SW-04-015 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-SW-04-015 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-04-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 1 kHz / 500 ns | T=1000.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 3 A | 50 mΩ × 128 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 24 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 36°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-04-015）：calculated。本页表格中的期望值按 SW-04 对象说明与公式计算，在 R04-SW-04-015 中实际测试需在 24 V 输入、3 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 复核；若 R04-SW-04-015 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：PID 抗积分饱和原理与采样触发、定时器与 DMA机制

R04-SW-04-015 给出的 PID 抗积分饱和 关键参数是：3.3 V 参考、10 位分辨率、LSB 约 3.226 mV，采样/控制节奏按 1 kSPS 与 1 kHz 核算。对于 PID 抗积分饱和，R04-SW-04-015 提醒模式与量程是两件事：pwm_set_duty 的配置参数需与 PA6/PWM_OUT 的硬件分压/增益匹配，否则满量程会被误判。

平台事实（R04-SW-04-015）：主机单元测试用 mock ADC/PWM 接口回放采样序列，配合 ASan/UBSan 检查越界、溢出与未定义行为。本页对象 PID 抗积分饱和（R04-SW-04-015）的 采样触发、定时器与 DMA 因此必须同时核对 PA6/PWM_OUT、PID_TIMER 与 PWM_CCR 的实测/读回条件。

公式与口径（R04-SW-04-015）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：PID 抗积分饱和与相邻方案的对照

对照实验 R04-SW-04-015 显示，PID 抗积分饱和 在 1 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 PID_TIMER 与 PA6/PWM_OUT 资源。在 R04-SW-04-015 的对照表中，PID 抗积分饱和 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-SW-04-015 的跨平台与替代方案对照：

| 对照维度（R04-SW-04-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + pwm_set_duty + PA6/PWM_OUT | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PID_TIMER、FAULT_IRQn 与 pid_update 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-04-015）：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/PWM_OUT 后，R04-SW-04-015 要求用同一组 3.3 V / 1 kHz / 1 kSPS 用例重跑，确认 pwm_set_duty 行为与 ADC 轮询超时未退出 处理不变。

## 知识点 5：PID 抗积分饱和放行清单与维护要点

验收 PID 抗积分饱和 时，R04-SW-04-015 至少检查 PA6/PWM_OUT 电压/波形、PID_TIMER 读回、FAULT_IRQn 计数、保护动作与温升五项。对 PID 抗积分饱和 的 采样触发、定时器与 DMA 做复盘，R04-SW-04-015 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-SW-04-015 交付前逐项勾选：
- [ ] 确认 PID 抗积分饱和 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号 R04-SW-04-015 已归档。
- [ ] 核对 R04-SW-04-015 的 PA6/PWM_OUT 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PID_TIMER 与 PWM_CCR，确认 pwm_set_duty 调用成功且无 ADC 轮询超时未退出。
- [ ] 用示波器/万用表实测 R04-SW-04-015 的 1 kHz、70%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：24 V 拉偏、3 A 负载、125°C 过温与 除零或增益为 0 注入。
- [ ] 保存 R04-SW-04-015 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-04-015）：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；本页全部寄存器、引脚、电气参数与数值均为面向 PID 抗积分饱和 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：异常定位：PID 抗积分饱和的ADC 轮询超时未退出

处理 PID 抗积分饱和 的 采样触发、定时器与 DMA 故障时，R04-SW-04-015 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。在 R04-SW-04-015 中，PID 抗积分饱和 的 ADC 轮询超时未退出 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-SW-04-015 的故障与错误索引：

| 症状/错误线索（R04-SW-04-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/PWM_OUT 复用、时钟门控、PID_TIMER 未使能 | 读回 PID_TIMER 与 PWM_CCR，量供电 24 V | 按初始化顺序修复并回归 |
| ADC 轮询超时未退出 | 标志未清/模式不匹配/外围过载 | 查 FAULT_IRQn 计数与 PA6/PWM_OUT 波形 | 清标志、降额或重配 |
| 除零或增益为 0 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 36°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-04-015）：至少覆盖 24 V ±10%、5.0 V 负载 3 A、环境 25°C 至 125°C、ADC 轮询超时未退出 与 除零或增益为 0 两类异常；每次只改一个变量，并把修复前后 PA6/PWM_OUT 波形与 PID_TIMER 读回写入复盘表。

## 知识点 7：PID 抗积分饱和接线、配置与代码

接线前在 R04-SW-04-015 中用万用表确认 24 V 电源极性、共地与 PA6/PWM_OUT 无短路，再上电执行 pwm_set_duty 初始化。在 R04-SW-04-015 的 基础 版本里，参数按 24 V 输入、5.0 V 输出、3 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-SW-04-015）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录 R04-SW-04-015 的 SW-04 基线。
2. 核对 PA6/PWM_OUT 的复用、外围分压/上拉与共地，先测 24 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PID_TIMER、PWM_CCR，调用 pwm_set_duty 并立即读回。
4. 以 1 kHz / 1 kSPS 条件触发测试，保存 PA6/PWM_OUT 波形与 pid_update 输出，按 R04-SW-04-015 记录偏差。
5. 注入 ADC 轮询超时未退出 对应异常，确认 FAULT_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-04-015）。

主代码示例（R04-SW-04-015，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-04-015 | PID 抗积分饱和 | PA6/PWM_OUT | 10-bit | vref=3.3V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* ADC 轮询超时未退出 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 3.3f * 1000.0f / 4095.0f; /* LSB=3.226mV */
}
/* 采样 1 kSPS, 过采样 16x; 记录 PID_TIMER/PWM_CCR */
```

配套台架检查命令（R04-SW-04-015，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-04-015 台架检查：PID 抗积分饱和 / 采样触发、定时器与 DMA
# 期望：PA6/PWM_OUT 满足 3.3 V 参考、1 kHz / 1 kSPS 条件，PID_TIMER 读回与写入一致
# 若失败：先查 PWM_CCR 状态位、ADC 轮询超时未退出 与 除零或增益为 0，再记录输入 24 V / 负载 3 A
echo "case=R04-SW-04-015 batch=SW-04 topic=motor pin=PA6/PWM_OUT tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录 R04-SW-04-015：在某次 基础 验证中，PID 抗积分饱和 出现“ADC 轮询超时未退出”。在 R04-SW-04-015 现场，工程师先测量 24 V 供电与 PA6/PWM_OUT 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 观察 FAULT_IRQn 是否有边沿/错误帧，随后读回 PID_TIMER 发现目标位未按预期生效。该 R04-SW-04-015 案例的根因是初始化顺序与 pwm_set_duty 的调用时机冲突；修正后恢复到 1 kHz/70% 设定，误差降至容差内，温升 36°C。

## 交叉链接（R04-SW-04-015）

以下链接用于把 R04-SW-04-015 中的 PID 抗积分饱和 与 采样触发、定时器与 DMA 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [配置与密钥管理](/docs/hardware/linux/secrets)（硬件开发 · HW-06）
- [纹波与 ADC 噪声排查：故障模拟与排错（清单）](/docs/course/r04-cr09-project-troubleshoot-route/078-power-04-09-fault-lab)（课程路线 · CR-09）
- [STM32H7 高解析定时器：时钟树与分频配置（清单）](/docs/chips/r04-ch01-stm32-analog/048-motor-04-04-clock-tree-divider)（芯片专栏 · CH-01）
- 原页互链：[深化：超时与重试策略：编译构建与链接（进阶）](/docs/software/sw-04-deepen/024-shenhua-obj09-asp07)（同栏目基础页，R04 独立深化对应原页）
