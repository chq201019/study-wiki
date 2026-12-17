---
category: software
description: SVPWM 扇区判断的低电/过流/过温保护状态机：面向 SW-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-04-082）。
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
- new
title: SVPWM 扇区判断：低电/过流/过温保护状态机（验收）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# SVPWM 扇区判断：低电/过流/过温保护状态机（验收）

> 核心结论：SVPWM 扇区判断 的 低电/过流/过温保护状态机 必须同时核对 PA6/PWM_OUT 波形、PWM_CCR 状态与 pwm_set_duty 返回值，R04-SW-04-082 给出完整证据链。

## 知识点 1：边界先行：SVPWM 扇区判断与低电/过流/过温保护状态机

R04-SW-04-082 关注的不是孤立读数，而是 SVPWM 扇区判断 从 PA6/PWM_OUT 激励到 PWM_CCR 状态再到 pwm_set_duty 返回值的完整闭环。围绕 SVPWM 扇区判断 的 低电/过流/过温保护状态机，R04-SW-04-082 把验收条件固定为：三相参考 Uα/Uβ 经 Clarke 变换，由符号组合判定扇区 N；所有数值都绑定 C 语言嵌入式/主机双环境 与 2026-12-16 资料版本。

记录号 R04-SW-04-082 中，本页对象「SVPWM 扇区判断」在 SW-04 的关键约束为：三相参考 Uα/Uβ 经 Clarke 变换，由符号组合判定扇区 N；SVPWM 线电压利用率比 SPWM 高 15.5%，开关频率 20 kHz。R04-SW-04-082 将主题 电机与执行器 与 验收 模式绑定，所有结论都带适用条件。

- 适用对象：SVPWM 扇区判断（SW-04 / 电机与执行器）。
- 目标模式：验收；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA6/PWM_OUT 波形、PWM_CCR 读回与 93.0% 效率/误差目标同时成立（R04-SW-04-082）。

下表把 R04-SW-04-082 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | SVPWM 扇区判断（SW-04）：三相参考 Uα/Uβ 经 Clarke 变换，由符号组合判定扇区 N；SVPWM 线电压利用率比 SPWM 高 15.5%，开关频率 20 kHz |
| F2 关键条件 | 母线 5 V、600 rpm、电流 0.5 A、编码器 100 CPR、PWM 10 kHz、死区 200 ns |
| F3 寄存器/配置 | PWM_CCR 与 PID_TIMER；接口调用 pwm_set_duty / pid_update |
| F4 引脚/通道 | PA6/PWM_OUT；中断/事件 ADC_DMA_IRQn |
| F5 异常与边界 | 整数溢出/回绕；PID 积分饱和 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 200 ns 对应周期占比 0.2% |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 R04-SW-04-082 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：机制拆解：低电/过流/过温保护状态机如何作用于SVPWM 扇区判断

对于 SVPWM 扇区判断，R04-SW-04-082 提醒模式与量程是两件事：pwm_set_duty 的配置参数需与 PA6/PWM_OUT 的硬件分压/增益匹配，否则满量程会被误判。对 SVPWM 扇区判断 的 低电/过流/过温保护状态机，R04-SW-04-082 把信号链拆成前端调理、PWM_CCR 采样/定时与 pid_update 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-SW-04-082）：主机单元测试用 mock ADC/PWM 接口回放采样序列，配合 ASan/UBSan 检查越界、溢出与未定义行为。本页对象 SVPWM 扇区判断（R04-SW-04-082）的 低电/过流/过温保护状态机 因此必须同时核对 PA6/PWM_OUT、PWM_CCR 与 PID_TIMER 的实测/读回条件。

公式与口径（R04-SW-04-082）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：SVPWM 扇区判断验收清单与归档

交付 SVPWM 扇区判断 的 低电/过流/过温保护状态机 之前，R04-SW-04-082 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。验收 SVPWM 扇区判断 时，R04-SW-04-082 至少检查 PA6/PWM_OUT 电压/波形、PWM_CCR 读回、ADC_DMA_IRQn 计数、保护动作与温升五项。

R04-SW-04-082 交付前逐项勾选：
- [ ] 确认 SVPWM 扇区判断 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号 R04-SW-04-082 已归档。
- [ ] 核对 R04-SW-04-082 的 PA6/PWM_OUT 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CCR 与 PID_TIMER，确认 pwm_set_duty 调用成功且无 整数溢出/回绕。
- [ ] 用示波器/万用表实测 R04-SW-04-082 的 10 kHz、80%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 验收 边界测试：5 V 拉偏、2 A 负载、105°C 过温与 PID 积分饱和 注入。
- [ ] 保存 R04-SW-04-082 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-04-082）：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；本页全部寄存器、引脚、电气参数与数值均为面向 SVPWM 扇区判断 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 4：SVPWM 扇区判断的验收台架与判据

在 R04-SW-04-082 的复核表中，SVPWM 扇区判断 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。在 R04-SW-04-082 的 验收 实测卡里，SVPWM 扇区判断 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-SW-04-082 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-04-082） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 600 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 10 kHz / 200 ns | T=100.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 0.5 A | 5 mΩ × 128 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 5 V | 限流斜坡 ≤600 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 26°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-04-082）：calculated。本页表格中的期望值按 SW-04 对象说明与公式计算，在 R04-SW-04-082 中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 复核；若 R04-SW-04-082 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：SVPWM 扇区判断跨平台对照与选型

版本对照提醒（R04-SW-04-082）：SVPWM 扇区判断 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。若把 SVPWM 扇区判断 迁移到其他平台，R04-SW-04-082 要求复用同一组 3.3 V/10 kHz 用例，比较 PA6/PWM_OUT 时序与 整数溢出/回绕 处理差异。

R04-SW-04-082 的跨平台与替代方案对照：

| 对照维度（R04-SW-04-082） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + pwm_set_duty + PA6/PWM_OUT | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CCR、ADC_DMA_IRQn 与 pid_update 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-04-082）：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/PWM_OUT 后，R04-SW-04-082 要求用同一组 3.3 V / 10 kHz / 20 kSPS 用例重跑，确认 pwm_set_duty 行为与 整数溢出/回绕 处理不变。

## 知识点 6：SVPWM 扇区判断的验收实现与代码

在 R04-SW-04-082 的 验收 版本里，参数按 5 V 输入、3.3 V 输出、2 A 负载写入，并在串口输出中打印实际读数。为避免把配置错误误判为硬件故障，R04-SW-04-082 先用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 检查时钟、复位与引脚复用，再观察 PA6/PWM_OUT 的输出。

可复现步骤（R04-SW-04-082）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录 R04-SW-04-082 的 SW-04 基线。
2. 核对 PA6/PWM_OUT 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CCR、PID_TIMER，调用 pwm_set_duty 并立即读回。
4. 以 10 kHz / 20 kSPS 条件触发测试，保存 PA6/PWM_OUT 波形与 pid_update 输出，按 R04-SW-04-082 记录偏差。
5. 注入 整数溢出/回绕 对应异常，确认 ADC_DMA_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-04-082）。

主代码示例（R04-SW-04-082，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-04-082 | SVPWM 扇区判断 | PA6/PWM_OUT | 10-bit | vref=3.3V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* 整数溢出/回绕 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 3.3f * 1000.0f / 4095.0f; /* LSB=3.226mV */
}
/* 采样 20 kSPS, 过采样 16x; 记录 PWM_CCR/PID_TIMER */
```

配套台架检查命令（R04-SW-04-082，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-04-082 台架检查：SVPWM 扇区判断 / 低电/过流/过温保护状态机
# 期望：PA6/PWM_OUT 满足 3.3 V 参考、10 kHz / 20 kSPS 条件，PWM_CCR 读回与写入一致
# 若失败：先查 PID_TIMER 状态位、整数溢出/回绕 与 PID 积分饱和，再记录输入 5 V / 负载 2 A
echo "case=R04-SW-04-082 batch=SW-04 topic=motor pin=PA6/PWM_OUT tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录 R04-SW-04-082：在某次 验收 验证中，SVPWM 扇区判断 出现“整数溢出/回绕”。在 R04-SW-04-082 现场，工程师先测量 5 V 供电与 PA6/PWM_OUT 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 观察 ADC_DMA_IRQn 是否有边沿/错误帧，随后读回 PWM_CCR 发现目标位未按预期生效。该 R04-SW-04-082 案例的根因是初始化顺序与 pwm_set_duty 的调用时机冲突；修正后恢复到 10 kHz/80% 设定，误差降至容差内，温升 26°C。

## 知识点 7：SVPWM 扇区判断故障树与低电/过流/过温保护状态机错误码

在 R04-SW-04-082 的排错记录里，SVPWM 扇区判断 的 低电/过流/过温保护状态机 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。处理 SVPWM 扇区判断 的 低电/过流/过温保护状态机 故障时，R04-SW-04-082 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-SW-04-082 的故障与错误索引：

| 症状/错误线索（R04-SW-04-082） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/PWM_OUT 复用、时钟门控、PWM_CCR 未使能 | 读回 PWM_CCR 与 PID_TIMER，量供电 5 V | 按初始化顺序修复并回归 |
| 整数溢出/回绕 | 标志未清/模式不匹配/外围过载 | 查 ADC_DMA_IRQn 计数与 PA6/PWM_OUT 波形 | 清标志、降额或重配 |
| PID 积分饱和 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 26°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-04-082）：至少覆盖 5 V ±10%、3.3 V 负载 2 A、环境 25°C 至 105°C、整数溢出/回绕 与 PID 积分饱和 两类异常；每次只改一个变量，并把修复前后 PA6/PWM_OUT 波形与 PWM_CCR 读回写入复盘表。

## 交叉链接（R04-SW-04-082）

以下链接用于把 R04-SW-04-082 中的 SVPWM 扇区判断 与 低电/过流/过温保护状态机 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：TPS63020 Buck-Boost 四开关：电量计与均衡策略（安全）](/docs/hardware/r04-hw-02-deepen/r04-deepen-hw-02-016)（硬件开发 · HW-02）
- [LDO 与热设计：常见卡点与突破（复盘）](/docs/course/r04-cr05-hardware-power-route/089-power-01-14-stuck-points)（课程路线 · CR-05）
- [深化：RP2350 扩展 ADC 与 PWM：HAL/LL/SDK API 映射（低功耗）](/docs/chips/r04-ch-03-deepen/r04-deepen-ch-03-012)（芯片专栏 · CH-03）
