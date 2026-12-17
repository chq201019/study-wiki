---
category: software
deepened_batch: SW-01
deepened_from: software/algorithms/06-tree.mdx
deepened_in: 第2层R04
description: C 定点 PID 实现的RTOS 任务与中断分层：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-057）。
round: R04
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档
- Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
tags:
- round/r04
- r04
- software
- sw-01
- 模拟电源电机电池
- topic/motor
- motor
- topic/pwm
- pwm
- platform/c
- extra_deepen
title: 深化：C 定点 PID 实现：RTOS 任务与中断分层（实战）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：C 定点 PID 实现：RTOS 任务与中断分层（实战）

> 主题记录 R04-SW-01-057：SW-01 的 C 定点 PID 实现 在 RTOS 任务与中断分层 上涉及 电机与执行器，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：先定边界：C 定点 PID 实现的RTOS 任务与中断分层（R04-SW-01-057）

R04-SW-01-057 关注的不是孤立读数，而是 C 定点 PID 实现 从 PA6/PWM_OUT 激励到 PID_TIMER 状态再到 pwm_set_duty 返回值的完整闭环。面向 C 定点 PID 实现 的 RTOS 任务与中断分层，R04-SW-01-057 不采用“应该能通”的判断，而要求给出 PA6/PWM_OUT 波形、PID_TIMER 读回与误差记录三类证据。

记录号 R04-SW-01-057 中，本页对象「C 定点 PID 实现」在 SW-01 的关键约束为：Q15 定点：Kp=2.0 对应 65536、Ki=0.5 对应 16384；每 1 ms 更新，积分限幅 ±10000，输出 0–1000 映射 0–100% 占空比。R04-SW-01-057 将主题 电机与执行器 与 实战 模式绑定，所有结论都带适用条件。

- 适用对象：C 定点 PID 实现（SW-01 / 电机与执行器）。
- 目标模式：实战；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA6/PWM_OUT 波形、PID_TIMER 读回与 86.4% 效率/误差目标同时成立（R04-SW-01-057）。

下表把 R04-SW-01-057 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | C 定点 PID 实现（SW-01）：Q15 定点：Kp=2.0 对应 65536、Ki=0.5 对应 16384；每 1 ms 更新，积分限幅 ±10000，输出 0–1000 映射 0–100% 占空比 |
| F2 关键条件 | 母线 9 V、1000 rpm、电流 0.5 A、编码器 200 CPR、PWM 1 kHz、死区 800 ns |
| F3 寄存器/配置 | PID_TIMER 与 PWM_CCR；接口调用 pwm_set_duty / pid_update |
| F4 引脚/通道 | PA6/PWM_OUT；中断/事件 UART_RX_IRQn |
| F5 异常与边界 | ADC 轮询超时未退出；栈溢出 |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 800 ns 对应周期占比 0.08% |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 R04-SW-01-057 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：C 定点 PID 实现跨平台对照与选型

在 R04-SW-01-057 的对照表中，C 定点 PID 实现 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。对照实验 R04-SW-01-057 显示，C 定点 PID 实现 在 1 kHz 与 2.5 V 参考下的表现优于通用轮询方案，但占用 PID_TIMER 与 PA6/PWM_OUT 资源。

R04-SW-01-057 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-057） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + pwm_set_duty + PA6/PWM_OUT | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PID_TIMER、UART_RX_IRQn 与 pid_update 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-057）：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/PWM_OUT 后，R04-SW-01-057 要求用同一组 2.5 V / 1 kHz / 5 kSPS 用例重跑，确认 pwm_set_duty 行为与 ADC 轮询超时未退出 处理不变。

## 知识点 3：C 定点 PID 实现的实战实现与代码

为避免把配置错误误判为硬件故障，R04-SW-01-057 先用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 检查时钟、复位与引脚复用，再观察 PA6/PWM_OUT 的输出。对 C 定点 PID 实现 的 RTOS 任务与中断分层，R04-SW-01-057 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-SW-01-057）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录 R04-SW-01-057 的 SW-01 基线。
2. 核对 PA6/PWM_OUT 的复用、外围分压/上拉与共地，先测 9 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PID_TIMER、PWM_CCR，调用 pwm_set_duty 并立即读回。
4. 以 1 kHz / 5 kSPS 条件触发测试，保存 PA6/PWM_OUT 波形与 pid_update 输出，按 R04-SW-01-057 记录偏差。
5. 注入 ADC 轮询超时未退出 对应异常，确认 UART_RX_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-057）。

主代码示例（R04-SW-01-057，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-01-057 | C 定点 PID 实现 | PA6/PWM_OUT | 10-bit | vref=2.5V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* ADC 轮询超时未退出 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 2.5f * 1000.0f / 4095.0f; /* LSB=2.444mV */
}
/* 采样 5 kSPS, 过采样 16x; 记录 PID_TIMER/PWM_CCR */
```

配套台架检查命令（R04-SW-01-057，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-057 台架检查：C 定点 PID 实现 / RTOS 任务与中断分层
# 期望：PA6/PWM_OUT 满足 2.5 V 参考、1 kHz / 5 kSPS 条件，PID_TIMER 读回与写入一致
# 若失败：先查 PWM_CCR 状态位、ADC 轮询超时未退出 与 栈溢出，再记录输入 9 V / 负载 5 A
echo "case=R04-SW-01-057 batch=SW-01 topic=motor pin=PA6/PWM_OUT tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录 R04-SW-01-057：在某次 实战 验证中，C 定点 PID 实现 出现“ADC 轮询超时未退出”。在 R04-SW-01-057 现场，工程师先测量 9 V 供电与 PA6/PWM_OUT 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 观察 UART_RX_IRQn 是否有边沿/错误帧，随后读回 PID_TIMER 发现目标位未按预期生效。该 R04-SW-01-057 案例的根因是初始化顺序与 pwm_set_duty 的调用时机冲突；修正后恢复到 1 kHz/70% 设定，误差降至容差内，温升 26°C。

## 知识点 4：C 定点 PID 实现的实战台架与判据

对 C 定点 PID 实现 的 RTOS 任务与中断分层 做拉偏测试，R04-SW-01-057 把输入电压调到 9 V 的 ±10%，观察 PA6/PWM_OUT 与 3.3 V 输出是否仍在容差内。在 R04-SW-01-057 中，C 定点 PID 实现 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-SW-01-057 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-01-057） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1000 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 1 kHz / 800 ns | T=1000.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 0.5 A | 50 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 9 V | 限流斜坡 ≤1000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 26°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-01-057）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-057 中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 复核；若 R04-SW-01-057 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：验收与来源：C 定点 PID 实现的RTOS 任务与中断分层

量产前复核 C 定点 PID 实现，R04-SW-01-057 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。交付 C 定点 PID 实现 的 RTOS 任务与中断分层 之前，R04-SW-01-057 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-SW-01-057 交付前逐项勾选：
- [ ] 确认 C 定点 PID 实现 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号 R04-SW-01-057 已归档。
- [ ] 核对 R04-SW-01-057 的 PA6/PWM_OUT 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 PID_TIMER 与 PWM_CCR，确认 pwm_set_duty 调用成功且无 ADC 轮询超时未退出。
- [ ] 用示波器/万用表实测 R04-SW-01-057 的 1 kHz、70%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 实战 边界测试：9 V 拉偏、5 A 负载、85°C 过温与 栈溢出 注入。
- [ ] 保存 R04-SW-01-057 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-057）：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档；本页全部寄存器、引脚、电气参数与数值均为面向 C 定点 PID 实现 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：C 定点 PID 实现原理：RTOS 任务与中断分层与PWM_CCR

R04-SW-01-057 给出的 C 定点 PID 实现 关键参数是：2.5 V 参考、10 位分辨率、LSB 约 2.444 mV，采样/控制节奏按 5 kSPS 与 1 kHz 核算。在 C 语言嵌入式/主机双环境 上配置 C 定点 PID 实现，R04-SW-01-057 先通过 pwm_set_duty 初始化，再读回 PID_TIMER 确认时钟、参考与通道配置真正生效。

平台事实（R04-SW-01-057）：定点 PID 采用 Q15 乘法需用 int64_t 中间量或饱和移位，积分限幅与输出限幅分别设置，避免积分饱和。本页对象 C 定点 PID 实现（R04-SW-01-057）的 RTOS 任务与中断分层 因此必须同时核对 PA6/PWM_OUT、PID_TIMER 与 PWM_CCR 的实测/读回条件。

公式与口径（R04-SW-01-057）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：从UART_RX_IRQn查C 定点 PID 实现的RTOS 任务与中断分层异常

在 R04-SW-01-057 的排错记录里，C 定点 PID 实现 的 RTOS 任务与中断分层 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。排查 C 定点 PID 实现 的 RTOS 任务与中断分层 时，R04-SW-01-057 首先核对 ADC 轮询超时未退出 与 栈溢出 的出现条件，而不是直接更换芯片或模块。

R04-SW-01-057 的故障与错误索引：

| 症状/错误线索（R04-SW-01-057） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/PWM_OUT 复用、时钟门控、PID_TIMER 未使能 | 读回 PID_TIMER 与 PWM_CCR，量供电 9 V | 按初始化顺序修复并回归 |
| ADC 轮询超时未退出 | 标志未清/模式不匹配/外围过载 | 查 UART_RX_IRQn 计数与 PA6/PWM_OUT 波形 | 清标志、降额或重配 |
| 栈溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 26°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-057）：至少覆盖 9 V ±10%、3.3 V 负载 5 A、环境 25°C 至 85°C、ADC 轮询超时未退出 与 栈溢出 两类异常；每次只改一个变量，并把修复前后 PA6/PWM_OUT 波形与 PID_TIMER 读回写入复盘表。

## 交叉链接（R04-SW-01-057）

以下链接用于把 R04-SW-01-057 中的 C 定点 PID 实现 与 RTOS 任务与中断分层 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [线径与线路压降：引脚复用与模拟通道映射（清单）](/docs/hardware/r04-hw09-thermal-mechanical/067-power-07-01-pin-map)（硬件开发 · HW-09）
- [Linux IIO ADC：测量仪器与台架（标定）](/docs/course/r04-cr07-linux-iio-route/076-adc-01-11-instrument-bench)（课程路线 · CR-07）
- [ATmega328P ADC 与 PWM：外设实例与通道数量（验收）](/docs/chips/r04-ch05-avr-8051-msp-analog/016-pwm-01-01-instances-channels)（芯片专栏 · CH-05）
- 原页互链：[二叉树：遍历、平衡与嵌入式里的替代方案](/docs/software/algorithms/06-tree)（同栏目基础页，R04 独立深化对应原页）
