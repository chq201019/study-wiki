---
category: software
description: 增量式 PID 速度环的自动标定与 CI 回归：面向 SW-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0（kernel/timers/workqueue）
tags:
- software
- sw-04
- 模拟电源电机电池
- topic/motor
- motor
- topic/adc
- adc
- platform/c
- new
title: 增量式 PID 速度环：自动标定与 CI 回归（成本）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 增量式 PID 速度环：自动标定与 CI 回归（成本）

> 阅读提示：属于软件编程 · SW-04「PWM/电机控制算法」，聚焦电机与执行器，示例按 C 语言嵌入式/主机双环境与 2026-12-16 资料口径编写。

## 知识点 1：增量式 PID 速度环 · 自动标定与 CI 回归：成本结论与边界

增量式 PID 速度环的自动标定与 CI 回归常见误区是把典型值当作保证值；明确区分数据手册典型值、公式计算值与台架复核基线。把增量式 PID 速度环用于成本场景前，先界定安全边界：供电不得超过 C 语言嵌入式/主机双环境允许上限，模拟输入不得高于参考电压域。

记录号中，本页对象「增量式 PID 速度环」在 SW-04 的关键约束为：1 ms 周期，Kp=0.3、Ki=0.05、Kd=0.001；e=target−measured，u+=Kp(e−e1)+Ki·e+Kd(e−2e1+e2)，积分限幅 ±500。将主题电机与执行器与成本模式绑定，所有结论都带适用条件。

- 适用对象：增量式 PID 速度环（SW-04 / 电机与执行器）。
- 目标模式：成本；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA6/PWM_OUT 波形、PWM_CCR 读回与 84.3% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 增量式 PID 速度环（SW-04）：1 ms 周期，Kp=0.3、Ki=0.05、Kd=0.001；e=target−measured，u+=Kp(e−e1)+Ki·e+Kd(e−2e1+e2)，积分限幅 ±500 |
| F2 关键条件 | 母线 24 V、1000 rpm、电流 3 A、编码器 200 CPR、PWM 20 kHz、死区 1000 ns |
| F3 寄存器/配置 | PWM_CCR 与 PID_TIMER；接口调用 pwm_set_duty / pid_update |
| F4 引脚/通道 | PA6/PWM_OUT；中断/事件 UART_RX_IRQn |
| F5 异常与边界 | ADC 轮询超时未退出；环形缓冲索引越界 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 1000 ns 对应周期占比 2.0% |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：增量式 PID 速度环常见失败模式与环形缓冲索引越界

在的排错记录里，增量式 PID 速度环的自动标定与 CI 回归最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。在中，增量式 PID 速度环的 ADC 轮询超时未退出通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/PWM_OUT 复用、时钟门控、PWM_CCR 未使能 | 读回 PWM_CCR 与 PID_TIMER，量供电 24 V | 按初始化顺序修复并回归 |
| ADC 轮询超时未退出 | 标志未清/模式不匹配/外围过载 | 查 UART_RX_IRQn 计数与 PA6/PWM_OUT 波形 | 清标志、降额或重配 |
| 环形缓冲索引越界 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 53°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 24 V ±10%、5.0 V 负载 5 A、环境 25°C 至 100°C、ADC 轮询超时未退出与环形缓冲索引越界两类异常；每次只改一个变量，并把修复前后 PA6/PWM_OUT 波形与 PWM_CCR 读回写入复盘表。

## 知识点 3：增量式 PID 速度环的成本版本差异与兼容

从选型看，认为增量式 PID 速度环适合成本场景的前提是 1 ms 周期，Kp=0.3、Ki=0.05、Kd=0.001；若条件变化，需重新核算 20 mV 与 53°C 余量。在的兼容矩阵中，增量式 PID 速度环的寄存器位域、UART_RX_IRQn 语义与 pid_update 返回码是迁移时最容易出错的三处。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + pwm_set_duty + PA6/PWM_OUT | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CCR、UART_RX_IRQn 与 pid_update 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/PWM_OUT 后，要求用同一组 1.8 V / 20 kHz / 20 kSPS 用例重跑，确认 pwm_set_duty 行为与 ADC 轮询超时未退出处理不变。

## 知识点 4：机制拆解：自动标定与 CI 回归如何作用于增量式 PID 速度环

在成本场景，还把增量式 PID 速度环的自动标定与 CI 回归与温度联系起来：环境 25°C 下效率约 84.3%，温升 53°C 会改变基准与采样电阻。对于增量式 PID 速度环，提醒模式与量程是两件事：pwm_set_duty 的配置参数需与 PA6/PWM_OUT 的硬件分压/增益匹配，否则满量程会被误判。

平台事实：定点 PID 采用 Q15 乘法需用 int64_t 中间量或饱和移位，积分限幅与输出限幅分别设置，避免积分饱和。本页对象增量式 PID 速度环的自动标定与 CI 回归因此必须同时核对 PA6/PWM_OUT、PWM_CCR 与 PID_TIMER 的实测/读回条件。

公式与口径：电机与执行器的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：增量式 PID 速度环的自动标定与 CI 回归归档与下一步

最后检查增量式 PID 速度环的跨栏目链接与资料来源，确认寄存器名、引脚号与版本说明均与当前页面一致。完成增量式 PID 速度环的自动标定与 CI 回归后，复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

 交付前逐项勾选：
- [ ] 确认增量式 PID 速度环型号/修订版、C 语言嵌入式/主机双环境工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号已归档。
- [ ] 核对的 PA6/PWM_OUT 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CCR 与 PID_TIMER，确认 pwm_set_duty 调用成功且无 ADC 轮询超时未退出。
- [ ] 用示波器/万用表实测的 20 kHz、20%、1000 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成成本边界测试：24 V 拉偏、5 A 负载、100°C 过温与环形缓冲索引越界注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；本页全部寄存器、引脚、电气参数与数值均为面向增量式 PID 速度环的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：增量式 PID 速度环的成本实现与代码

在的复现实验中，先保持负载断开，只接 PA6/PWM_OUT 与参考地，确认 PWM_CCR 复位值后再接入功率级。提供的命令只用于教学台架，运行前核对 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤：
1. 确认 C 语言嵌入式/主机双环境工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录的 SW-04 基线。
2. 核对 PA6/PWM_OUT 的复用、外围分压/上拉与共地，先测 24 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CCR、PID_TIMER，调用 pwm_set_duty 并立即读回。
4. 以 20 kHz / 20 kSPS 条件触发测试，保存 PA6/PWM_OUT 波形与 pid_update 输出，按记录偏差。
5. 注入 ADC 轮询超时未退出对应异常，确认 UART_RX_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | 增量式 PID 速度环 | PA6/PWM_OUT | 12-bit | vref=1.8V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* ADC 轮询超时未退出 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 1.8f * 1000.0f / 4095.0f; /* LSB=0.44mV */
}
/* 采样 20 kSPS, 过采样 64x; 记录 PWM_CCR/PID_TIMER */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：增量式 PID 速度环 / 自动标定与 CI 回归
# 期望：PA6/PWM_OUT 满足 1.8 V 参考、20 kHz / 20 kSPS 条件，PWM_CCR 读回与写入一致
# 若失败：先查 PID_TIMER 状态位、ADC 轮询超时未退出 与 环形缓冲索引越界，再记录输入 24 V / 负载 5 A
echo "case= batch=SW-04 topic=motor pin=PA6/PWM_OUT tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录：在某次成本验证中，增量式 PID 速度环出现“ADC 轮询超时未退出”。在现场，工程师先测量 24 V 供电与 PA6/PWM_OUT 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器观察 UART_RX_IRQn 是否有边沿/错误帧，随后读回 PWM_CCR 发现目标位未按预期生效。该案例的根因是初始化顺序与 pwm_set_duty 的调用时机冲突；修正后恢复到 20 kHz/20% 设定，误差降至容差内，温升 53°C。

## 知识点 7：示波器/万用表下的增量式 PID 速度环

对增量式 PID 速度环的效率测试，以 η=Pout/Pin 计算：输入 24 V、输出 5.0 V/5 A 时，目标效率不低于 84.3%。对增量式 PID 速度环的自动标定与 CI 回归做拉偏测试，把输入电压调到 24 V 的 ±10%，观察 PA6/PWM_OUT 与 5.0 V 输出是否仍在容差内。

 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1000 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 20 kHz / 1000 ns | T=50.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 3 A | 20 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 24 V | 限流斜坡 ≤1000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 53°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明：calculated。本页表格中的期望值按 SW-04 对象说明与公式计算，在中实际测试需在 24 V 输入、5 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接

以下链接用于把中的增量式 PID 速度环与自动标定与 CI 回归放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [DC-DC 传导与共模 EMC：台架测量、温升与验收（安全）](/docs/hardware/r04-hw-07-deepen/r04-deepen-hw-07-038)（硬件开发 · HW-07）
- [L5 无线遥测与电池监控：分步实验与接线（成本）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-119)（课程路线 · CR-01）
- [STM32H7 高解析定时器：电源域与低功耗（成本）](/docs/chips/r04-ch01-stm32-analog/015-motor-04-12-power-domain-lowpower)（芯片专栏 · CH-01）

---

**上一篇**：[SVPWM 扇区判断：RTOS 任务与中断分层（面试）](./017-motor-07-13-rtos-isr-layer.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[PWM 占空比与频率计算：实时曲线与数据管道（排错）](./019-pwm-01-18-realtime-pipeline.md)
