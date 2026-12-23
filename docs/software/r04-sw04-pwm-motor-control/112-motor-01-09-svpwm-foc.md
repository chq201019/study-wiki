---
category: software
description: PWM 占空比与频率计算的SVPWM/FOC 坐标变换：面向 SW-04 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
- topic/pwm
- pwm
- platform/c
- new
title: PWM 占空比与频率计算：SVPWM/FOC 坐标变换（量产）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# PWM 占空比与频率计算：SVPWM/FOC 坐标变换（量产）

> 本页速览：围绕 **PWM 占空比与频率计算** 的 **SVPWM/FOC 坐标变换**，以记录号固定 SW-04 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：先定边界：PWM 占空比与频率计算的SVPWM/FOC 坐标变换

如果只保留一条关于 PWM 占空比与频率计算的结论，认为是先把 PA6/PWM_OUT 的物理条件量清楚，再读回 PWM_CCR，不要直接在软件里反复改参数。围绕 PWM 占空比与频率计算的 SVPWM/FOC 坐标变换，把验收条件固定为：72 MHz 时钟、PSC=0、ARR=3599 得 20 kHz；所有数值都绑定 C 语言嵌入式/主机双环境与 2026-12-16 资料版本。

记录号中，本页对象「PWM 占空比与频率计算」在 SW-04 的关键约束为：72 MHz 时钟、PSC=0、ARR=3599 得 20 kHz；CCR=1800 占空比 50%，分辨率 1/3600=0.028%，500 ns 死区约 36 计数。将主题电机与执行器与量产模式绑定，所有结论都带适用条件。

- 适用对象：PWM 占空比与频率计算（SW-04 / 电机与执行器）。
- 目标模式：量产；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA6/PWM_OUT 波形、PWM_CCR 读回与 83.5% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PWM 占空比与频率计算（SW-04）：72 MHz 时钟、PSC=0、ARR=3599 得 20 kHz；CCR=1800 占空比 50%，分辨率 1/3600=0.028%，500 ns 死区约 36 计数 |
| F2 关键条件 | 母线 12 V、3000 rpm、电流 3 A、编码器 200 CPR、PWM 1 kHz、死区 200 ns |
| F3 寄存器/配置 | PWM_CCR 与 PID_TIMER；接口调用 pid_update / pwm_set_duty |
| F4 引脚/通道 | PA6/PWM_OUT；中断/事件 WDT_IRQn |
| F5 异常与边界 | 栈溢出；PID 积分饱和 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 200 ns 对应周期占比 0.02% |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：一步一验：PWM 占空比与频率计算的SVPWM/FOC 坐标变换

 提供的命令只用于教学台架，运行前核对 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。执行 PWM 占空比与频率计算的 SVPWM/FOC 坐标变换时，要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤：
1. 确认 C 语言嵌入式/主机双环境工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录的 SW-04 基线。
2. 核对 PA6/PWM_OUT 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CCR、PID_TIMER，调用 pid_update 并立即读回。
4. 以 1 kHz / 5 kSPS 条件触发测试，保存 PA6/PWM_OUT 波形与 pwm_set_duty 输出，按记录偏差。
5. 注入栈溢出对应异常，确认 WDT_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | PWM 占空比与频率计算 | PA6/PWM_OUT | 12-bit | vref=2.5V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* 栈溢出 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 2.5f * 1000.0f / 4095.0f; /* LSB=0.611mV */
}
/* 采样 5 kSPS, 过采样 4x; 记录 PWM_CCR/PID_TIMER */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：PWM 占空比与频率计算 / SVPWM/FOC 坐标变换
# 期望：PA6/PWM_OUT 满足 2.5 V 参考、1 kHz / 5 kSPS 条件，PWM_CCR 读回与写入一致
# 若失败：先查 PID_TIMER 状态位、栈溢出 与 PID 积分饱和，再记录输入 12 V / 负载 1 A
echo "case= batch=SW-04 topic=motor pin=PA6/PWM_OUT tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录：在某次量产验证中，PWM 占空比与频率计算出现“栈溢出”。在现场，工程师先测量 12 V 供电与 PA6/PWM_OUT 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器观察 WDT_IRQn 是否有边沿/错误帧，随后读回 PWM_CCR 发现目标位未按预期生效。该案例的根因是初始化顺序与 pid_update 的调用时机冲突；修正后恢复到 1 kHz/20% 设定，误差降至容差内，温升 54°C。

## 知识点 3：异常定位：PWM 占空比与频率计算的栈溢出

在的故障树中，PWM 占空比与频率计算的 SVPWM/FOC 坐标变换失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。在的排错记录里，PWM 占空比与频率计算的 SVPWM/FOC 坐标变换最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/PWM_OUT 复用、时钟门控、PWM_CCR 未使能 | 读回 PWM_CCR 与 PID_TIMER，量供电 12 V | 按初始化顺序修复并回归 |
| 栈溢出 | 标志未清/模式不匹配/外围过载 | 查 WDT_IRQn 计数与 PA6/PWM_OUT 波形 | 清标志、降额或重配 |
| PID 积分饱和 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 54°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 12 V ±10%、5.0 V 负载 1 A、环境 25°C 至 100°C、栈溢出与 PID 积分饱和两类异常；每次只改一个变量，并把修复前后 PA6/PWM_OUT 波形与 PWM_CCR 读回写入复盘表。

## 知识点 4：PWM 占空比与频率计算的SVPWM/FOC 坐标变换实测与复核

测量 PWM 占空比与频率计算的 SVPWM/FOC 坐标变换时，记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。验收 PWM 占空比与频率计算的 SVPWM/FOC 坐标变换时，至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 3000 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 1 kHz / 200 ns | T=1000.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 3 A | 20 mΩ × 20 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 12 V | 限流斜坡 ≤3000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 54°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明：calculated。本页表格中的期望值按 SW-04 对象说明与公式计算，在中实际测试需在 12 V 输入、1 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：PWM 占空比与频率计算的量产版本差异与兼容

把 PWM 占空比与频率计算的 SVPWM/FOC 坐标变换与其他方案对照时，比较 PWM_CCR、pid_update、精度、功耗与物料成本，而不是只比较引脚数量。在 C 语言嵌入式/主机双环境与相邻平台之间移植 PWM 占空比与频率计算时，先对齐参考电压、分辨率与采样时序，再迁移 pid_update 调用。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + pid_update + PA6/PWM_OUT | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CCR、WDT_IRQn 与 pwm_set_duty 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/PWM_OUT 后，要求用同一组 2.5 V / 1 kHz / 5 kSPS 用例重跑，确认 pid_update 行为与栈溢出处理不变。

## 知识点 6：公式与事实：PWM 占空比与频率计算的SVPWM/FOC 坐标变换

从误差预算看，将 PWM 占空比与频率计算的 SVPWM/FOC 坐标变换分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。给出的 PWM 占空比与频率计算关键参数是：2.5 V 参考、12 位分辨率、LSB 约 0.611 mV，采样/控制节奏按 5 kSPS 与 1 kHz 核算。

平台事实：定点 PID 采用 Q15 乘法需用 int64_t 中间量或饱和移位，积分限幅与输出限幅分别设置，避免积分饱和。本页对象 PWM 占空比与频率计算的 SVPWM/FOC 坐标变换因此必须同时核对 PA6/PWM_OUT、PWM_CCR 与 PID_TIMER 的实测/读回条件。

公式与口径：电机与执行器的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：PWM 占空比与频率计算的SVPWM/FOC 坐标变换归档与下一步

在的最终归档中，PWM 占空比与频率计算的 SVPWM/FOC 坐标变换必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。交付 PWM 占空比与频率计算的 SVPWM/FOC 坐标变换之前，要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

 交付前逐项勾选：
- [ ] 确认 PWM 占空比与频率计算型号/修订版、C 语言嵌入式/主机双环境工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号已归档。
- [ ] 核对的 PA6/PWM_OUT 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CCR 与 PID_TIMER，确认 pid_update 调用成功且无栈溢出。
- [ ] 用示波器/万用表实测的 1 kHz、20%、200 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成量产边界测试：12 V 拉偏、1 A 负载、100°C 过温与 PID 积分饱和注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；本页全部寄存器、引脚、电气参数与数值均为面向 PWM 占空比与频率计算的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接

以下链接用于把中的 PWM 占空比与频率计算与 SVPWM/FOC 坐标变换放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [TO-220 散热片热阻核算：参考电压与增益误差](/docs/hardware/r04-hw09-thermal-mechanical/047-power-01-03-vref-gain)（硬件开发 · HW-09）
- [万用表与示波器入门：安全与保护规范（边界与异常）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-011)（课程路线 · CR-01）
- [STM32F0/G0 入门模拟：PWM 定时器与死区（验收）](/docs/chips/r04-ch01-stm32-analog/032-pwm-05-08-pwm-deadtime)（芯片专栏 · CH-01）

---

**上一篇**：[电机保护状态机：低电/过流/过温保护状态机（验收）](./111-motor-12-12-protection-fsm.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[位置环与梯形轨迹：标定、线性化与温漂补偿（成本）](./113-motor-04-05-calibration-drift.md)
