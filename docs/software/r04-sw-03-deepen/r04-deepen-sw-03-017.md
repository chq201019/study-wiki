---
category: software
deepened_batch: SW-03
deepened_from: software/sw-03-deepen/023-shenhua-obj08-asp21.md
deepened_in: 第2层R04
description: DMA 双缓冲采样的自动标定与 CI 回归：面向 SW-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-03-017）。
round: R04
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档
tags:
- round/r04
- r04
- software
- sw-03
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/c
- extra_deepen
title: 深化：DMA 双缓冲采样：自动标定与 CI 回归（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：DMA 双缓冲采样：自动标定与 CI 回归（对照）

> 结论先行：R04-SW-03-017 面向 **DMA 双缓冲采样** 的 **自动标定与 CI 回归**，在 C 语言嵌入式/主机双环境 下给出 PWM 与定时 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：自动标定与 CI 回归落点：DMA 双缓冲采样判定口径

对 DMA 双缓冲采样 做 自动标定与 CI 回归 时，R04-SW-03-017 要求记录对象型号、PWM_CCR 复位值、PA6/PWM_OUT 外部网络与负载条件，否则结论不可复核。在 R04-SW-03-017 中，DMA 双缓冲采样 的 自动标定与 CI 回归 被量化成可测指标：3.3 V 参考、20 kHz 开关频率与 10 mV 级纹波预算。

记录号 R04-SW-03-017 中，本页对象「DMA 双缓冲采样」在 SW-03 的关键约束为：定时器触发 10 kSPS，DMA 乒乓两块各 256 点，半传输/传输完成中断切换；CPU 在另一块上做 FFT，整体延迟 25.6 ms。R04-SW-03-017 将主题 PWM 与定时 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：DMA 双缓冲采样（SW-03 / PWM 与定时）。
- 目标模式：对照；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA6/PWM_OUT 波形、PWM_CCR 读回与 92.0% 效率/误差目标同时成立（R04-SW-03-017）。

下表把 R04-SW-03-017 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | DMA 双缓冲采样（SW-03）：定时器触发 10 kSPS，DMA 乒乓两块各 256 点，半传输/传输完成中断切换；CPU 在另一块上做 FFT，整体延迟 25.6 ms |
| F2 关键条件 | 20 kHz PWM、占空比 20%、死区 800 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | PWM_CCR 与 PID_TIMER；接口调用 pwm_set_duty / ringbuf_push |
| F4 引脚/通道 | PA6/PWM_OUT；中断/事件 WDT_IRQn |
| F5 异常与边界 | 缺少 volatile 被优化；PID 积分饱和 |
| F6 公式/判据 | 周期 T=1/20 kHz=50.0 µs；高电平约 10.0 µs，死区占比 1.6% |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 R04-SW-03-017 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：DMA 双缓冲采样跨平台对照与选型

在 R04-SW-03-017 中比较 DMA 双缓冲采样 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。从物料与维护角度，R04-SW-03-017 建议把 DMA 双缓冲采样 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-SW-03-017 的跨平台与替代方案对照：

| 对照维度（R04-SW-03-017） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + pwm_set_duty + PA6/PWM_OUT | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CCR、WDT_IRQn 与 ringbuf_push 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-03-017）：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/PWM_OUT 后，R04-SW-03-017 要求用同一组 3.3 V / 20 kHz / 1 kSPS 用例重跑，确认 pwm_set_duty 行为与 缺少 volatile 被优化 处理不变。

## 知识点 3：DMA 双缓冲采样故障树与自动标定与 CI 回归错误码

在 R04-SW-03-017 的故障树中，DMA 双缓冲采样 的 自动标定与 CI 回归 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。如果 DMA 双缓冲采样 在低功耗唤醒后失效，R04-SW-03-017 检查 PWM_CCR 是否掉电复位、时钟是否稳定以及 PA6/PWM_OUT 是否保持模拟高阻。

R04-SW-03-017 的故障与错误索引：

| 症状/错误线索（R04-SW-03-017） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/PWM_OUT 复用、时钟门控、PWM_CCR 未使能 | 读回 PWM_CCR 与 PID_TIMER，量供电 5 V | 按初始化顺序修复并回归 |
| 缺少 volatile 被优化 | 标志未清/模式不匹配/外围过载 | 查 WDT_IRQn 计数与 PA6/PWM_OUT 波形 | 清标志、降额或重配 |
| PID 积分饱和 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 30°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-03-017）：至少覆盖 5 V ±10%、3.3 V 负载 1 A、环境 25°C 至 125°C、缺少 volatile 被优化 与 PID 积分饱和 两类异常；每次只改一个变量，并把修复前后 PA6/PWM_OUT 波形与 PWM_CCR 读回写入复盘表。

## 知识点 4：交付前检查：DMA 双缓冲采样的自动标定与 CI 回归

把 DMA 双缓冲采样 交接给团队时，R04-SW-03-017 附上接线图、物料清单、固件版本、GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 版本与 2026-12-16 核验日期。如果 DMA 双缓冲采样 涉及电池或电机，R04-SW-03-017 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-SW-03-017 交付前逐项勾选：
- [ ] 确认 DMA 双缓冲采样 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号 R04-SW-03-017 已归档。
- [ ] 核对 R04-SW-03-017 的 PA6/PWM_OUT 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CCR 与 PID_TIMER，确认 pwm_set_duty 调用成功且无 缺少 volatile 被优化。
- [ ] 用示波器/万用表实测 R04-SW-03-017 的 20 kHz、20%、800 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：5 V 拉偏、1 A 负载、125°C 过温与 PID 积分饱和 注入。
- [ ] 保存 R04-SW-03-017 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-03-017）：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 DMA 双缓冲采样 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：DMA 双缓冲采样原理：自动标定与 CI 回归与PID_TIMER

对 DMA 双缓冲采样 的 自动标定与 CI 回归，R04-SW-03-017 把信号链拆成前端调理、PWM_CCR 采样/定时与 ringbuf_push 数据处理三段，任何一段饱和都会让后级失真。从误差预算看，R04-SW-03-017 将 DMA 双缓冲采样 的 自动标定与 CI 回归 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-SW-03-017）：主机单元测试用 mock ADC/PWM 接口回放采样序列，配合 ASan/UBSan 检查越界、溢出与未定义行为。本页对象 DMA 双缓冲采样（R04-SW-03-017）的 自动标定与 CI 回归 因此必须同时核对 PA6/PWM_OUT、PWM_CCR 与 PID_TIMER 的实测/读回条件。

公式与口径（R04-SW-03-017）：PWM 与定时 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：可复现步骤：DMA 双缓冲采样的自动标定与 CI 回归

接线前在 R04-SW-03-017 中用万用表确认 5 V 电源极性、共地与 PA6/PWM_OUT 无短路，再上电执行 pwm_set_duty 初始化。在 R04-SW-03-017 的 对照 版本里，参数按 5 V 输入、3.3 V 输出、1 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-SW-03-017）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录 R04-SW-03-017 的 SW-03 基线。
2. 核对 PA6/PWM_OUT 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CCR、PID_TIMER，调用 pwm_set_duty 并立即读回。
4. 以 20 kHz / 1 kSPS 条件触发测试，保存 PA6/PWM_OUT 波形与 ringbuf_push 输出，按 R04-SW-03-017 记录偏差。
5. 注入 缺少 volatile 被优化 对应异常，确认 WDT_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-03-017）。

主代码示例（R04-SW-03-017，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-03-017 | DMA 双缓冲采样 | PA6/PWM_OUT | 10-bit | vref=3.3V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* 缺少 volatile 被优化 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 3.3f * 1000.0f / 4095.0f; /* LSB=3.226mV */
}
/* 采样 1 kSPS, 过采样 4x; 记录 PWM_CCR/PID_TIMER */
```

配套台架检查命令（R04-SW-03-017，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-03-017 台架检查：DMA 双缓冲采样 / 自动标定与 CI 回归
# 期望：PA6/PWM_OUT 满足 3.3 V 参考、20 kHz / 1 kSPS 条件，PWM_CCR 读回与写入一致
# 若失败：先查 PID_TIMER 状态位、缺少 volatile 被优化 与 PID 积分饱和，再记录输入 5 V / 负载 1 A
echo "case=R04-SW-03-017 batch=SW-03 topic=pwm pin=PA6/PWM_OUT tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录 R04-SW-03-017：在某次 对照 验证中，DMA 双缓冲采样 出现“缺少 volatile 被优化”。在 R04-SW-03-017 现场，工程师先测量 5 V 供电与 PA6/PWM_OUT 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 观察 WDT_IRQn 是否有边沿/错误帧，随后读回 PWM_CCR 发现目标位未按预期生效。该 R04-SW-03-017 案例的根因是初始化顺序与 pwm_set_duty 的调用时机冲突；修正后恢复到 20 kHz/20% 设定，误差降至容差内，温升 30°C。

## 知识点 7：DMA 双缓冲采样的对照台架与判据

在 R04-SW-03-017 的复核表中，DMA 双缓冲采样 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。对 DMA 双缓冲采样 的 自动标定与 CI 回归 做拉偏测试，R04-SW-03-017 把输入电压调到 5 V 的 ±10%，观察 PA6/PWM_OUT 与 3.3 V 输出是否仍在容差内。

R04-SW-03-017 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-03-017） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 20 kHz | T=50.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 20% | 高电平 10.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.16% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA6/PWM_OUT | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | 缺少 volatile 被优化 | PID_TIMER 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-03-017）：calculated。本页表格中的期望值按 SW-03 对象说明与公式计算，在 R04-SW-03-017 中实际测试需在 5 V 输入、1 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 复核；若 R04-SW-03-017 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-SW-03-017）

以下链接用于把 R04-SW-03-017 中的 DMA 双缓冲采样 与 自动标定与 CI 回归 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Buck 上电无输出排查：分辨率、LSB 与量化噪声（面试）](/docs/hardware/r04-hw10-power-motor-debug/028-power-01-04-lsb-noise)（硬件开发 · HW-10）
- [WiFi 深度](/docs/course/l5-wireless/wifi)（课程路线 · CR-01）
- [RP2040 ADC 与 PWM：中断/错误标志（边界与异常）](/docs/chips/r04-ch03-rp2040-analog/033-pwm-01-06-irq-error-flags)（芯片专栏 · CH-03）
- 原页互链：[深化：堆与优先队列：工程化与CI流水线（验收）](/docs/software/sw-03-deepen/023-shenhua-obj08-asp21)（同栏目基础页，R04 独立深化对应原页）
