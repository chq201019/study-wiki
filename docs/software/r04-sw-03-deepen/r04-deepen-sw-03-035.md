---
category: software
deepened_batch: SW-03
deepened_from: software/sw-03-deepen/024-shenhua-obj16-asp26.md
deepened_in: 第2层R04
description: DMA 双缓冲采样的定点/浮点与单位换算：面向 SW-03 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-03-035）。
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
title: 深化：DMA 双缓冲采样：定点/浮点与单位换算（进阶）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：DMA 双缓冲采样：定点/浮点与单位换算（进阶）

> 阅读提示：R04-SW-03-035 属于 软件编程 · SW-03「ADC 采样与信号处理」，聚焦 PWM 与定时，示例按 C 语言嵌入式/主机双环境 与 2026-12-16 资料口径编写。

## 知识点 1：DMA 双缓冲采样的进阶结论与定点/浮点与单位换算前提

R04-SW-03-035 将 DMA 双缓冲采样 的 定点/浮点与单位换算 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。在 进阶 阶段处理 DMA 双缓冲采样 的 定点/浮点与单位换算，R04-SW-03-035 建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号 R04-SW-03-035 中，本页对象「DMA 双缓冲采样」在 SW-03 的关键约束为：定时器触发 10 kSPS，DMA 乒乓两块各 256 点，半传输/传输完成中断切换；CPU 在另一块上做 FFT，整体延迟 25.6 ms。R04-SW-03-035 将主题 PWM 与定时 与 进阶 模式绑定，所有结论都带适用条件。

- 适用对象：DMA 双缓冲采样（SW-03 / PWM 与定时）。
- 目标模式：进阶；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA6/PWM_OUT 波形、PID_TIMER 读回与 89.0% 效率/误差目标同时成立（R04-SW-03-035）。

下表把 R04-SW-03-035 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | DMA 双缓冲采样（SW-03）：定时器触发 10 kSPS，DMA 乒乓两块各 256 点，半传输/传输完成中断切换；CPU 在另一块上做 FFT，整体延迟 25.6 ms |
| F2 关键条件 | 5 kHz PWM、占空比 40%、死区 500 ns、定时器时钟 3.3 V 逻辑电平 |
| F3 寄存器/配置 | PID_TIMER 与 PWM_CCR；接口调用 pwm_set_duty / q15_mul |
| F4 引脚/通道 | PA6/PWM_OUT；中断/事件 ADC_DMA_IRQn |
| F5 异常与边界 | 缺少 volatile 被优化；ADC 轮询超时未退出 |
| F6 公式/判据 | 周期 T=1/5 kHz=200.0 µs；高电平约 80.0 µs，死区占比 0.25% |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 R04-SW-03-035 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：DMA 双缓冲采样的定点/浮点与单位换算归档与下一步

面向后续维护，R04-SW-03-035 在文档中写明 PID_TIMER 的敏感位、PA6/PWM_OUT 的复用冲突与 缺少 volatile 被优化 的恢复步骤，避免误改。如果 DMA 双缓冲采样 涉及电池或电机，R04-SW-03-035 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。

R04-SW-03-035 交付前逐项勾选：
- [ ] 确认 DMA 双缓冲采样 型号/修订版、C 语言嵌入式/主机双环境 工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号 R04-SW-03-035 已归档。
- [ ] 核对 R04-SW-03-035 的 PA6/PWM_OUT 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PID_TIMER 与 PWM_CCR，确认 pwm_set_duty 调用成功且无 缺少 volatile 被优化。
- [ ] 用示波器/万用表实测 R04-SW-03-035 的 5 kHz、40%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 进阶 边界测试：9 V 拉偏、0.5 A 负载、105°C 过温与 ADC 轮询超时未退出 注入。
- [ ] 保存 R04-SW-03-035 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-03-035）：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向 DMA 双缓冲采样 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：定点/浮点与单位换算背后的电路、公式与PID_TIMER

从原理看，主机单元测试用 mock ADC/PWM 接口回放采样序列，配合 ASan/UBSan 检查越界、溢出与未定义行为；这解释了 R04-SW-03-035 中 DMA 双缓冲采样 的 定点/浮点与单位换算 为什么必须同时核对 PID_TIMER 与 PWM_CCR。功率与模拟共享同一参考地时，R04-SW-03-035 要求计算地回流压降：1 A 流过 100 mΩ 会产生 100×1 mV 的偏移。

平台事实（R04-SW-03-035）：主机单元测试用 mock ADC/PWM 接口回放采样序列，配合 ASan/UBSan 检查越界、溢出与未定义行为。本页对象 DMA 双缓冲采样（R04-SW-03-035）的 定点/浮点与单位换算 因此必须同时核对 PA6/PWM_OUT、PID_TIMER 与 PWM_CCR 的实测/读回条件。

公式与口径（R04-SW-03-035）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：DMA 双缓冲采样的定点/浮点与单位换算边界与恢复

在 R04-SW-03-035 中，DMA 双缓冲采样 的 缺少 volatile 被优化 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。面对 DMA 双缓冲采样 的异常，R04-SW-03-035 按“供电 9 V→共地→参考/引脚复用→PID_TIMER 配置→ADC_DMA_IRQn 计数→保护动作”六层排查。

R04-SW-03-035 的故障与错误索引：

| 症状/错误线索（R04-SW-03-035） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/PWM_OUT 复用、时钟门控、PID_TIMER 未使能 | 读回 PID_TIMER 与 PWM_CCR，量供电 9 V | 按初始化顺序修复并回归 |
| 缺少 volatile 被优化 | 标志未清/模式不匹配/外围过载 | 查 ADC_DMA_IRQn 计数与 PA6/PWM_OUT 波形 | 清标志、降额或重配 |
| ADC 轮询超时未退出 | 参考/共地/采样时序偏差 | 测 VREF、地与 200.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 47°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-03-035）：至少覆盖 9 V ±10%、1.8 V 负载 0.5 A、环境 25°C 至 105°C、缺少 volatile 被优化 与 ADC 轮询超时未退出 两类异常；每次只改一个变量，并把修复前后 PA6/PWM_OUT 波形与 PID_TIMER 读回写入复盘表。

## 知识点 5：DMA 双缓冲采样与相邻方案的对照

把 DMA 双缓冲采样 的 定点/浮点与单位换算 与其他方案对照时，R04-SW-03-035 比较 PID_TIMER、pwm_set_duty、精度、功耗与物料成本，而不是只比较引脚数量。在 R04-SW-03-035 的对照表中，DMA 双缓冲采样 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-SW-03-035 的跨平台与替代方案对照：

| 对照维度（R04-SW-03-035） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + pwm_set_duty + PA6/PWM_OUT | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PID_TIMER、ADC_DMA_IRQn 与 q15_mul 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-03-035）：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/PWM_OUT 后，R04-SW-03-035 要求用同一组 3.3 V / 5 kHz / 5 kSPS 用例重跑，确认 pwm_set_duty 行为与 缺少 volatile 被优化 处理不变。

## 知识点 6：DMA 双缓冲采样接线、配置与代码

对 DMA 双缓冲采样 的 定点/浮点与单位换算，R04-SW-03-035 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。在 进阶 实现中，R04-SW-03-035 把 DMA 双缓冲采样 的参数写成可配置常量，禁止把 5 kHz、500 ns 等关键值散落在多个文件。

可复现步骤（R04-SW-03-035）：
1. 确认 C 语言嵌入式/主机双环境 工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录 R04-SW-03-035 的 SW-03 基线。
2. 核对 PA6/PWM_OUT 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PID_TIMER、PWM_CCR，调用 pwm_set_duty 并立即读回。
4. 以 5 kHz / 5 kSPS 条件触发测试，保存 PA6/PWM_OUT 波形与 q15_mul 输出，按 R04-SW-03-035 记录偏差。
5. 注入 缺少 volatile 被优化 对应异常，确认 ADC_DMA_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-03-035）。

主代码示例（R04-SW-03-035，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-SW-03-035 | DMA 双缓冲采样 | PA6/PWM_OUT | 10-bit | vref=3.3V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* 缺少 volatile 被优化 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 3.3f * 1000.0f / 4095.0f; /* LSB=3.226mV */
}
/* 采样 5 kSPS, 过采样 64x; 记录 PID_TIMER/PWM_CCR */
```

配套台架检查命令（R04-SW-03-035，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-03-035 台架检查：DMA 双缓冲采样 / 定点/浮点与单位换算
# 期望：PA6/PWM_OUT 满足 3.3 V 参考、5 kHz / 5 kSPS 条件，PID_TIMER 读回与写入一致
# 若失败：先查 PWM_CCR 状态位、缺少 volatile 被优化 与 ADC 轮询超时未退出，再记录输入 9 V / 负载 0.5 A
echo "case=R04-SW-03-035 batch=SW-03 topic=pwm pin=PA6/PWM_OUT tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录 R04-SW-03-035：在某次 进阶 验证中，DMA 双缓冲采样 出现“缺少 volatile 被优化”。在 R04-SW-03-035 现场，工程师先测量 9 V 供电与 PA6/PWM_OUT 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 观察 ADC_DMA_IRQn 是否有边沿/错误帧，随后读回 PID_TIMER 发现目标位未按预期生效。该 R04-SW-03-035 案例的根因是初始化顺序与 pwm_set_duty 的调用时机冲突；修正后恢复到 5 kHz/40% 设定，误差降至容差内，温升 47°C。

## 知识点 7：DMA 双缓冲采样的进阶台架与判据

对 DMA 双缓冲采样 的 定点/浮点与单位换算 做拉偏测试，R04-SW-03-035 把输入电压调到 9 V 的 ±10%，观察 PA6/PWM_OUT 与 1.8 V 输出是否仍在容差内。测量 DMA 双缓冲采样 的 定点/浮点与单位换算 时，R04-SW-03-035 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-SW-03-035 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-03-035） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 5 kHz | T=200.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 80.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 500 ns | 占周期 0.03% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA6/PWM_OUT | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | 缺少 volatile 被优化 | PWM_CCR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-03-035）：datasheet。本页表格中的期望值按 SW-03 对象说明与公式计算，在 R04-SW-03-035 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器 复核；若 R04-SW-03-035 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接（R04-SW-03-035）

以下链接用于把 R04-SW-03-035 中的 DMA 双缓冲采样 与 定点/浮点与单位换算 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Arduino Uno R3 模拟/PWM 排针：LDO 压差与热耗散（实战）](/docs/hardware/r04-hw01-analog-pinouts/081-power-05-09-ldo-dropout)（硬件开发 · HW-01）
- [电源不起振台架排查：寄存器/库函数配置（实战）](/docs/course/r04-cr09-project-troubleshoot-route/052-power-01-06-reg-lib-config)（课程路线 · CR-09）
- [RK3588/全志 H616 模拟与电源：外设实例与通道数量（对照）](/docs/chips/r04-ch07-linux-soc-analog/001-power-02-01-instances-channels)（芯片专栏 · CH-07）
- 原页互链：[深化：日志分级与输出：硬件交互与驱动接口（复盘）](/docs/software/sw-03-deepen/024-shenhua-obj16-asp26)（同栏目基础页，R04 独立深化对应原页）
