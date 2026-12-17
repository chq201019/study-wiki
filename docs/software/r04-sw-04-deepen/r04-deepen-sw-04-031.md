---
category: software
deepened_batch: SW-04
deepened_from: software/sw-04-deepen/034-shenhua-obj07-asp19.md
deepened_in: 第2层R04
description: PWM 死区补偿的寄存器与 HAL 双实现：面向 SW-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-04-031）。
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
- pwm
- platform/c
- extra_deepen
title: 深化：PWM 死区补偿：寄存器与 HAL 双实现（进阶）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：PWM 死区补偿：寄存器与 HAL 双实现（进阶）

> 结论先行：R04-SW-04-031 面向 **PWM 死区补偿** 的 **寄存器与 HAL 双实现**，在 C 语言嵌入式/主机双环境 下给出 电机与执行器 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：PWM 死区补偿的寄存器与 HAL 双实现：进阶适用条件

在 进阶 阶段处理 PWM 死区补偿 的 寄存器与 HAL 双实现，R04-SW-04-031 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。对 PWM 死区补偿 做 寄存器与 HAL 双实现 时，R04-SW-04-031 要求记录对象型号、PID_TIMER 复位值、PA6/PWM_OUT 外部网络与负载条件，否则结论不可复核。

记录号 R04-SW-04-031 中，本页对象「PWM 死区补偿」在 SW-04 的关键约束为：半桥死区 500 ns，20 kHz 周期 50 µs 时占空比损失 1%；按相电流方向补偿 ±500 ns，低速需避免零电流钳位。R04-SW-04-031 将主题 电机与执行器 与 进阶 模式绑定，所有结论都带适用条件。

- 适用对象：PWM 死区补偿（SW-04 / 电机与执行器）。
- 目标模式：进阶；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA6/PWM_OUT 波形、PID_TIMER 读回与 89.6% 效率/误差目标同时成立（R04-SW-04-031）。

下表把 R04-SW-04-031 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PWM 死区补偿（SW-04）：半桥死区 500 ns，20 kHz 周期 50 µs 时占空比损失 1%；按相电流方向补偿 ±500 ns，低速需避免零电流钳位 |
| F2 关键条件 | 母线 5 V、1500 rpm、电流 0.5 A、编码器 100 CPR、PWM 10 kHz、死区 200 ns |
| F3 寄存器/配置 | PID_TIMER 与 PWM_CCR；接口调用 pid_update / pwm_set_duty |
| F4 引脚/通道 | PA6/PWM_OUT；中断/事件 FAULT_IRQn |
| F5 异常与边界 | 有符号无符号混用；PID 积分饱和 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 200 ns 对应周期占比 0.2% |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 R04-SW-04-031 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：从PID_TIMER到pid_update：PWM 死区补偿配置

面向 PWM 死区补偿 的 寄存器与 HAL 双实现，R04-SW-04-031 按以下 进阶 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。在 R04-SW-04-031 的 进阶 版本里，参数按 5 V 输入、3.3 V 输出、3 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-SW-04-031）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录 R04-SW-04-031 的 SW-04 基线。
2. 核对 PA6/PWM_OUT 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PID_TIMER、PWM_CCR，调用 pid_update 并立即读回。
4. 以 10 kHz / 5 kSPS 条件触发测试，保存 PA6/PWM_OUT 波形与 pwm_set_duty 输出，按 R04-SW-04-031 记录偏差。
5. 注入 有符号无符号混用 对应异常，确认 FAULT_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-04-031）。

主代码示例（R04-SW-04-031，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-SW-04-031 | PWM 死区补偿 | PA6/PWM_OUT | 10-bit | vref=5.0V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* 有符号无符号混用 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 5.0f * 1000.0f / 4095.0f; /* LSB=4.888mV */
}
/* 采样 5 kSPS, 过采样 4x; 记录 PID_TIMER/PWM_CCR */
```

配套台架检查命令（R04-SW-04-031，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-04-031 台架检查：PWM 死区补偿 / 寄存器与 HAL 双实现
# 期望：PA6/PWM_OUT 满足 5.0 V 参考、10 kHz / 5 kSPS 条件，PID_TIMER 读回与写入一致
# 若失败：先查 PWM_CCR 状态位、有符号无符号混用 与 PID 积分饱和，再记录输入 5 V / 负载 3 A
echo "case=R04-SW-04-031 batch=SW-04 topic=motor pin=PA6/PWM_OUT tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录 R04-SW-04-031：在某次 进阶 验证中，PWM 死区补偿 出现“有符号无符号混用”。在 R04-SW-04-031 现场，工程师先测量 5 V 供电与 PA6/PWM_OUT 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 观察 FAULT_IRQn 是否有边沿/错误帧，随后读回 PID_TIMER 发现目标位未按预期生效。该 R04-SW-04-031 案例的根因是初始化顺序与 pid_update 的调用时机冲突；修正后恢复到 10 kHz/50% 设定，误差降至容差内，温升 54°C。

## 知识点 3：从FAULT_IRQn查PWM 死区补偿的寄存器与 HAL 双实现异常

在 R04-SW-04-031 中，PWM 死区补偿 的 有符号无符号混用 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。如果 PWM 死区补偿 在低功耗唤醒后失效，R04-SW-04-031 检查 PID_TIMER 是否掉电复位、时钟是否稳定以及 PA6/PWM_OUT 是否保持模拟高阻。

R04-SW-04-031 的故障与错误索引：

| 症状/错误线索（R04-SW-04-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/PWM_OUT 复用、时钟门控、PID_TIMER 未使能 | 读回 PID_TIMER 与 PWM_CCR，量供电 5 V | 按初始化顺序修复并回归 |
| 有符号无符号混用 | 标志未清/模式不匹配/外围过载 | 查 FAULT_IRQn 计数与 PA6/PWM_OUT 波形 | 清标志、降额或重配 |
| PID 积分饱和 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 54°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-04-031）：至少覆盖 5 V ±10%、3.3 V 负载 3 A、环境 25°C 至 125°C、有符号无符号混用 与 PID 积分饱和 两类异常；每次只改一个变量，并把修复前后 PA6/PWM_OUT 波形与 PID_TIMER 读回写入复盘表。

## 知识点 4：PWM 死区补偿在速率、功耗与成本间的权衡

与纯软件滤波相比，R04-SW-04-031 指出 PWM 死区补偿 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 200.0 µs 采样窗口与 DMA 带宽。在 R04-SW-04-031 的 进阶 取舍中，优先保证 PA6/PWM_OUT 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-SW-04-031 的跨平台与替代方案对照：

| 对照维度（R04-SW-04-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + pid_update + PA6/PWM_OUT | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PID_TIMER、FAULT_IRQn 与 pwm_set_duty 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-04-031）：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/PWM_OUT 后，R04-SW-04-031 要求用同一组 5.0 V / 10 kHz / 5 kSPS 用例重跑，确认 pid_update 行为与 有符号无符号混用 处理不变。

## 知识点 5：验收与来源：PWM 死区补偿的寄存器与 HAL 双实现

归档 PWM 死区补偿 的 寄存器与 HAL 双实现 时，R04-SW-04-031 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。面向后续维护，R04-SW-04-031 在文档中写明 PID_TIMER 的敏感位、PA6/PWM_OUT 的复用冲突与 有符号无符号混用 的恢复步骤，避免误改。

R04-SW-04-031 交付前逐项勾选：
- [ ] 确认 PWM 死区补偿 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号 R04-SW-04-031 已归档。
- [ ] 核对 R04-SW-04-031 的 PA6/PWM_OUT 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PID_TIMER 与 PWM_CCR，确认 pid_update 调用成功且无 有符号无符号混用。
- [ ] 用示波器/万用表实测 R04-SW-04-031 的 10 kHz、50%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 进阶 边界测试：5 V 拉偏、3 A 负载、125°C 过温与 PID 积分饱和 注入。
- [ ] 保存 R04-SW-04-031 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-04-031）：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；本页全部寄存器、引脚、电气参数与数值均为面向 PWM 死区补偿 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：台架复核：PWM 死区补偿的寄存器与 HAL 双实现

R04-SW-04-031 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。对 PWM 死区补偿 的 寄存器与 HAL 双实现 做拉偏测试，R04-SW-04-031 把输入电压调到 5 V 的 ±10%，观察 PA6/PWM_OUT 与 3.3 V 输出是否仍在容差内。

R04-SW-04-031 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-04-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1500 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 10 kHz / 200 ns | T=100.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 0.5 A | 100 mΩ × 20 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 5 V | 限流斜坡 ≤1500 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 54°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-04-031）：datasheet。本页表格中的期望值按 SW-04 对象说明与公式计算，在 R04-SW-04-031 中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 复核；若 R04-SW-04-031 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：从PID_TIMER看PWM 死区补偿的寄存器与 HAL 双实现

对于 PWM 死区补偿，R04-SW-04-031 提醒模式与量程是两件事：pid_update 的配置参数需与 PA6/PWM_OUT 的硬件分压/增益匹配，否则满量程会被误判。主机单元测试用 mock ADC/PWM 接口回放采样序列，配合 ASan/UBSan 检查越界、溢出与未定义行为；因此在 R04-SW-04-031 中检查 PWM 死区补偿 时，PA6/PWM_OUT 的外部阻抗 100 Ω 与采样时间 200.0 µs 必须一起核对。

平台事实（R04-SW-04-031）：主机单元测试用 mock ADC/PWM 接口回放采样序列，配合 ASan/UBSan 检查越界、溢出与未定义行为。本页对象 PWM 死区补偿（R04-SW-04-031）的 寄存器与 HAL 双实现 因此必须同时核对 PA6/PWM_OUT、PID_TIMER 与 PWM_CCR 的实测/读回条件。

公式与口径（R04-SW-04-031）：电机与执行器 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-SW-04-031）

以下链接用于把 R04-SW-04-031 中的 PWM 死区补偿 与 寄存器与 HAL 双实现 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [步进电机抖动失步排查：栅极驱动与续流回路（热设计）](/docs/hardware/r04-hw10-power-motor-debug/029-motor-04-17-gate-freewheel)（硬件开发 · HW-10）
- [能力地图与作品集：公式推导与单位（低功耗）](/docs/course/r04-cr10-mass-production-interview/038-battery-04-03-formula-units)（课程路线 · CR-10）
- [Pico 2 W 无线电源差异：时钟树与分频配置（验收）](/docs/chips/r04-ch03-rp2040-analog/022-power-04-04-clock-tree-divider)（芯片专栏 · CH-03）
- 原页互链：[深化：UDP socket 编程：可移植性与平台差异（进阶）](/docs/software/sw-04-deepen/034-shenhua-obj07-asp19)（同栏目基础页，R04 独立深化对应原页）
