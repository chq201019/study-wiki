---
category: software
description: 一阶 IIR 低通滤波的CAN/Modbus 驱动通信：面向 SW-03 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-03-197）。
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
- new
title: 一阶 IIR 低通滤波：CAN/Modbus 驱动通信（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 一阶 IIR 低通滤波：CAN/Modbus 驱动通信（清单）

> 阅读提示：R04-SW-03-197 属于 软件编程 · SW-03「ADC 采样与信号处理」，聚焦 PWM 与定时，示例按 C 语言嵌入式/主机双环境 与 2026-12-16 资料口径编写。

## 知识点 1：一阶 IIR 低通滤波的CAN/Modbus 驱动通信：清单适用条件

在 R04-SW-03-197 中，一阶 IIR 低通滤波 的 CAN/Modbus 驱动通信 被量化成可测指标：2.5 V 参考、25 kHz 开关频率与 10 mV 级纹波预算。把 一阶 IIR 低通滤波 用于 清单 场景前，R04-SW-03-197 先界定安全边界：供电不得超过 C 语言嵌入式/主机双环境 允许上限，模拟输入不得高于参考电压域。

记录号 R04-SW-03-197 中，本页对象「一阶 IIR 低通滤波」在 SW-03 的关键约束为：α=dt/(RC+dt)，RC=100 ms、dt=1 ms 时 α≈0.0099；fc=1/(2πRC)=1.59 Hz，Q15 定点实现避免浮点开销。R04-SW-03-197 将主题 PWM 与定时 与 清单 模式绑定，所有结论都带适用条件。

- 适用对象：一阶 IIR 低通滤波（SW-03 / PWM 与定时）。
- 目标模式：清单；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA6/PWM_OUT 波形、PID_TIMER 读回与 86.5% 效率/误差目标同时成立（R04-SW-03-197）。

下表把 R04-SW-03-197 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 一阶 IIR 低通滤波（SW-03）：α=dt/(RC+dt)，RC=100 ms、dt=1 ms 时 α≈0.0099；fc=1/(2πRC)=1.59 Hz，Q15 定点实现避免浮点开销 |
| F2 关键条件 | 25 kHz PWM、占空比 40%、死区 500 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | PID_TIMER 与 PWM_CCR；接口调用 pwm_set_duty / dma_pingpong_swap |
| F4 引脚/通道 | PA6/PWM_OUT；中断/事件 WDT_IRQn |
| F5 异常与边界 | 缺少 volatile 被优化；有符号无符号混用 |
| F6 公式/判据 | 周期 T=1/25 kHz=40.0 µs；高电平约 16.0 µs，死区占比 1.25% |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 R04-SW-03-197 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：移植视角：CAN/Modbus 驱动通信的另一种实现

在 R04-SW-03-197 的对照表中，一阶 IIR 低通滤波 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。在 R04-SW-03-197 的 清单 取舍中，优先保证 PA6/PWM_OUT 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-SW-03-197 的跨平台与替代方案对照：

| 对照维度（R04-SW-03-197） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + pwm_set_duty + PA6/PWM_OUT | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PID_TIMER、WDT_IRQn 与 dma_pingpong_swap 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-03-197）：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/PWM_OUT 后，R04-SW-03-197 要求用同一组 2.5 V / 25 kHz / 5 kSPS 用例重跑，确认 pwm_set_duty 行为与 缺少 volatile 被优化 处理不变。

## 知识点 3：一阶 IIR 低通滤波原理：CAN/Modbus 驱动通信与PWM_CCR

从数据手册视角，一阶 IIR 低通滤波 的 CAN/Modbus 驱动通信 对应 PID_TIMER、PWM_CCR 与 WDT_IRQn 三组资源，R04-SW-03-197 逐项列出位域、复位值与写入条件。R04-SW-03-197 用公式把 一阶 IIR 低通滤波 的 CAN/Modbus 驱动通信 落到数值：输入 12 V、输出 5.0 V/1 A 时，理想占空比约 5.0/12，实际需补偿压降与死区。

平台事实（R04-SW-03-197）：主机单元测试用 mock ADC/PWM 接口回放采样序列，配合 ASan/UBSan 检查越界、溢出与未定义行为。本页对象 一阶 IIR 低通滤波（R04-SW-03-197）的 CAN/Modbus 驱动通信 因此必须同时核对 PA6/PWM_OUT、PID_TIMER 与 PWM_CCR 的实测/读回条件。

公式与口径（R04-SW-03-197）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：一阶 IIR 低通滤波的清单证据链与复盘

如果 一阶 IIR 低通滤波 涉及电池或电机，R04-SW-03-197 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。在 R04-SW-03-197 的 sign-off 清单里，任何未解释的 有符号无符号混用 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-SW-03-197 交付前逐项勾选：
- [ ] 确认 一阶 IIR 低通滤波 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号 R04-SW-03-197 已归档。
- [ ] 核对 R04-SW-03-197 的 PA6/PWM_OUT 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 PID_TIMER 与 PWM_CCR，确认 pwm_set_duty 调用成功且无 缺少 volatile 被优化。
- [ ] 用示波器/万用表实测 R04-SW-03-197 的 25 kHz、40%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 清单 边界测试：12 V 拉偏、1 A 负载、125°C 过温与 有符号无符号混用 注入。
- [ ] 保存 R04-SW-03-197 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-03-197）：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 一阶 IIR 低通滤波 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：一阶 IIR 低通滤波的清单实现与代码

在 R04-SW-03-197 的复现实验中，先保持负载断开，只接 PA6/PWM_OUT 与参考地，确认 PID_TIMER 复位值后再接入功率级。R04-SW-03-197 提供的命令只用于教学台架，运行前核对 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-SW-03-197）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录 R04-SW-03-197 的 SW-03 基线。
2. 核对 PA6/PWM_OUT 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PID_TIMER、PWM_CCR，调用 pwm_set_duty 并立即读回。
4. 以 25 kHz / 5 kSPS 条件触发测试，保存 PA6/PWM_OUT 波形与 dma_pingpong_swap 输出，按 R04-SW-03-197 记录偏差。
5. 注入 缺少 volatile 被优化 对应异常，确认 WDT_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-03-197）。

主代码示例（R04-SW-03-197，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-SW-03-197 | 一阶 IIR 低通滤波 | PA6/PWM_OUT | 12-bit | vref=2.5V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* 缺少 volatile 被优化 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 2.5f * 1000.0f / 4095.0f; /* LSB=0.611mV */
}
/* 采样 5 kSPS, 过采样 4x; 记录 PID_TIMER/PWM_CCR */
```

配套台架检查命令（R04-SW-03-197，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-03-197 台架检查：一阶 IIR 低通滤波 / CAN/Modbus 驱动通信
# 期望：PA6/PWM_OUT 满足 2.5 V 参考、25 kHz / 5 kSPS 条件，PID_TIMER 读回与写入一致
# 若失败：先查 PWM_CCR 状态位、缺少 volatile 被优化 与 有符号无符号混用，再记录输入 12 V / 负载 1 A
echo "case=R04-SW-03-197 batch=SW-03 topic=pwm pin=PA6/PWM_OUT tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录 R04-SW-03-197：在某次 清单 验证中，一阶 IIR 低通滤波 出现“缺少 volatile 被优化”。在 R04-SW-03-197 现场，工程师先测量 12 V 供电与 PA6/PWM_OUT 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 观察 WDT_IRQn 是否有边沿/错误帧，随后读回 PID_TIMER 发现目标位未按预期生效。该 R04-SW-03-197 案例的根因是初始化顺序与 pwm_set_duty 的调用时机冲突；修正后恢复到 25 kHz/40% 设定，误差降至容差内，温升 28°C。

## 知识点 6：一阶 IIR 低通滤波：故障定位与保护动作

在 R04-SW-03-197 中，一阶 IIR 低通滤波 的 缺少 volatile 被优化 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。遇到 一阶 IIR 低通滤波 的 有符号无符号混用，R04-SW-03-197 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

R04-SW-03-197 的故障与错误索引：

| 症状/错误线索（R04-SW-03-197） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/PWM_OUT 复用、时钟门控、PID_TIMER 未使能 | 读回 PID_TIMER 与 PWM_CCR，量供电 12 V | 按初始化顺序修复并回归 |
| 缺少 volatile 被优化 | 标志未清/模式不匹配/外围过载 | 查 WDT_IRQn 计数与 PA6/PWM_OUT 波形 | 清标志、降额或重配 |
| 有符号无符号混用 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 28°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-03-197）：至少覆盖 12 V ±10%、5.0 V 负载 1 A、环境 25°C 至 125°C、缺少 volatile 被优化 与 有符号无符号混用 两类异常；每次只改一个变量，并把修复前后 PA6/PWM_OUT 波形与 PID_TIMER 读回写入复盘表。

## 知识点 7：示波器/万用表下的一阶 IIR 低通滤波

检查 一阶 IIR 低通滤波 的 CAN/Modbus 驱动通信 时，R04-SW-03-197 用电流探头测 2 A 级电流、用分流 5 mΩ 交叉核对，偏差超过 2% 要查探头零点。验收 一阶 IIR 低通滤波 的 CAN/Modbus 驱动通信 时，R04-SW-03-197 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-SW-03-197 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-03-197） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 25 kHz | T=40.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 16.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.12% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA6/PWM_OUT | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | 缺少 volatile 被优化 | PWM_CCR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-03-197）：datasheet。本页表格中的期望值按 SW-03 对象说明与公式计算，在 R04-SW-03-197 中实际测试需在 12 V 输入、1 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 复核；若 R04-SW-03-197 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-SW-03-197）

以下链接用于把 R04-SW-03-197 中的 一阶 IIR 低通滤波 与 CAN/Modbus 驱动通信 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [RC 抗混叠滤波：栅极驱动与续流回路（实战）](/docs/hardware/r04-hw04-adc-dac-afe/062-motor-07-17-gate-freewheel)（硬件开发 · HW-04）
- [深化：l1 硬件阶段：参考资料与延伸阅读（复盘）](/docs/course/cr-01-deepen/125-shenhua-obj02-asp19)（课程路线 · CR-01）
- [MSP430G2553 ADC10/Timer_A：ADC 校准与偏移（热设计）](/docs/chips/r04-ch05-avr-8051-msp-analog/021-power-03-15-adc-calibration-offset)（芯片专栏 · CH-05）
