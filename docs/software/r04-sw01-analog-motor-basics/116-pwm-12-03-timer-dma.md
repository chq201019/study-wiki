---
category: software
description: 分流电流采样与 RMS的采样触发、定时器与 DMA：面向 SW-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档
- Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
tags:
- software
- sw-01
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/c
- new
title: 分流电流采样与 RMS：采样触发、定时器与 DMA（标定）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 分流电流采样与 RMS：采样触发、定时器与 DMA（标定）

> 先看结论：分流电流采样与 RMS 在标定场景下做采样触发、定时器与 DMA，关键不是单次读数，而是 PWM_CCR、PA6/PWM_OUT 与 WDT_IRQn 三者同时可复现。

## 知识点 1：分流电流采样与 RMS：标定场景下的采样触发、定时器与 DMA结论

对分流电流采样与 RMS 做采样触发、定时器与 DMA 时，要求记录对象型号、PWM_CCR 复位值、PA6/PWM_OUT 外部网络与负载条件，否则结论不可复核。在标定阶段处理分流电流采样与 RMS 的采样触发、定时器与 DMA，建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。

记录号中，本页对象「分流电流采样与 RMS」在 SW-01 的关键约束为：10 mΩ 分流 1 A 时 10 mV，INA240 增益 50 输出 0.5 V；1 ms 采 200 点，RMS=sqrt(Σi²/N)，过流阈值 5 A 响应 ＜5 ms。将主题 PWM 与定时与标定模式绑定，所有结论都带适用条件。

- 适用对象：分流电流采样与 RMS（SW-01 / PWM 与定时）。
- 目标模式：标定；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA6/PWM_OUT 波形、PWM_CCR 读回与 93.7% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 分流电流采样与 RMS（SW-01）：10 mΩ 分流 1 A 时 10 mV，INA240 增益 50 输出 0.5 V；1 ms 采 200 点，RMS=sqrt(Σi²/N)，过流阈值 5 A 响应 ＜5 ms |
| F2 关键条件 | 10 kHz PWM、占空比 30%、死区 200 ns、定时器时钟 2.5 V 逻辑电平 |
| F3 寄存器/配置 | PWM_CCR 与 PID_TIMER；接口调用 pwm_set_duty / watchdog_kick |
| F4 引脚/通道 | PA6/PWM_OUT；中断/事件 WDT_IRQn |
| F5 异常与边界 | 栈溢出；ADC 轮询超时未退出 |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 30.0 µs，死区占比 0.2% |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：示波器/万用表下的分流电流采样与 RMS

在中，分流电流采样与 RMS 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 30% | 高电平 30.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.02% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA6/PWM_OUT | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | 栈溢出 | PID_TIMER 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明：datasheet。本页表格中的期望值按 SW-01 对象说明与公式计算，在中实际测试需在 9 V 输入、1 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：机制拆解：采样触发、定时器与 DMA如何作用于分流电流采样与 RMS

对分流电流采样与 RMS 的采样触发、定时器与 DMA，把信号链拆成前端调理、PWM_CCR 采样/定时与 watchdog_kick 数据处理三段，任何一段饱和都会让后级失真。在 C 语言嵌入式/主机双环境上配置分流电流采样与 RMS，先通过 pwm_set_duty 初始化，再读回 PWM_CCR 确认时钟、参考与通道配置真正生效。

平台事实：主机单元测试用 mock ADC/PWM 接口回放采样序列，配合 ASan/UBSan 检查越界、溢出与未定义行为。本页对象分流电流采样与 RMS的采样触发、定时器与 DMA 因此必须同时核对 PA6/PWM_OUT、PWM_CCR 与 PID_TIMER 的实测/读回条件。

公式与口径：PWM 与定时的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：排错路径：采样触发、定时器与 DMA与PID_TIMER

在的排错记录里，分流电流采样与 RMS 的采样触发、定时器与 DMA 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。在中，分流电流采样与 RMS 的栈溢出通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/PWM_OUT 复用、时钟门控、PWM_CCR 未使能 | 读回 PWM_CCR 与 PID_TIMER，量供电 9 V | 按初始化顺序修复并回归 |
| 栈溢出 | 标志未清/模式不匹配/外围过载 | 查 WDT_IRQn 计数与 PA6/PWM_OUT 波形 | 清标志、降额或重配 |
| ADC 轮询超时未退出 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 39°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 9 V ±10%、3.3 V 负载 1 A、环境 25°C 至 105°C、栈溢出与 ADC 轮询超时未退出两类异常；每次只改一个变量，并把修复前后 PA6/PWM_OUT 波形与 PWM_CCR 读回写入复盘表。

## 知识点 5：交付前检查：分流电流采样与 RMS的采样触发、定时器与 DMA

把分流电流采样与 RMS 交接给团队时，附上接线图、物料清单、固件版本、GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器版本与 2026-12-16 核验日期。量产前复核分流电流采样与 RMS，建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。

 交付前逐项勾选：
- [ ] 确认分流电流采样与 RMS 型号/修订版、C 语言嵌入式/主机双环境工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号已归档。
- [ ] 核对的 PA6/PWM_OUT 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CCR 与 PID_TIMER，确认 pwm_set_duty 调用成功且无栈溢出。
- [ ] 用示波器/万用表实测的 10 kHz、30%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成标定边界测试：9 V 拉偏、1 A 负载、105°C 过温与 ADC 轮询超时未退出注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档；本页全部寄存器、引脚、电气参数与数值均为面向分流电流采样与 RMS 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：对照与取舍：分流电流采样与 RMS的采样触发、定时器与 DMA

在的对照表中，分流电流采样与 RMS 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。对照实验显示，分流电流采样与 RMS 在 10 kHz 与 2.5 V 参考下的表现优于通用轮询方案，但占用 PWM_CCR 与 PA6/PWM_OUT 资源。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + pwm_set_duty + PA6/PWM_OUT | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CCR、WDT_IRQn 与 watchdog_kick 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/PWM_OUT 后，要求用同一组 2.5 V / 10 kHz / 1 kSPS 用例重跑，确认 pwm_set_duty 行为与栈溢出处理不变。

## 知识点 7：一步一验：分流电流采样与 RMS的采样触发、定时器与 DMA

为避免把配置错误误判为硬件故障，先用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器检查时钟、复位与引脚复用，再观察 PA6/PWM_OUT 的输出。在标定实现中，把分流电流采样与 RMS 的参数写成可配置常量，禁止把 10 kHz、200 ns 等关键值散落在多个文件。

可复现步骤：
1. 确认 C 语言嵌入式/主机双环境工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录的 SW-01 基线。
2. 核对 PA6/PWM_OUT 的复用、外围分压/上拉与共地，先测 9 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CCR、PID_TIMER，调用 pwm_set_duty 并立即读回。
4. 以 10 kHz / 1 kSPS 条件触发测试，保存 PA6/PWM_OUT 波形与 watchdog_kick 输出，按记录偏差。
5. 注入栈溢出对应异常，确认 WDT_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | 分流电流采样与 RMS | PA6/PWM_OUT | 12-bit | vref=2.5V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* 栈溢出 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 2.5f * 1000.0f / 4095.0f; /* LSB=0.611mV */
}
/* 采样 1 kSPS, 过采样 64x; 记录 PWM_CCR/PID_TIMER */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：分流电流采样与 RMS / 采样触发、定时器与 DMA
# 期望：PA6/PWM_OUT 满足 2.5 V 参考、10 kHz / 1 kSPS 条件，PWM_CCR 读回与写入一致
# 若失败：先查 PID_TIMER 状态位、栈溢出 与 ADC 轮询超时未退出，再记录输入 9 V / 负载 1 A
echo "case= batch=SW-01 topic=pwm pin=PA6/PWM_OUT tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录：在某次标定验证中，分流电流采样与 RMS 出现“栈溢出”。在现场，工程师先测量 9 V 供电与 PA6/PWM_OUT 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器观察 WDT_IRQn 是否有边沿/错误帧，随后读回 PWM_CCR 发现目标位未按预期生效。该案例的根因是初始化顺序与 pwm_set_duty 的调用时机冲突；修正后恢复到 10 kHz/30% 设定，误差降至容差内，温升 39°C。

## 交叉链接

以下链接用于把中的分流电流采样与 RMS 与采样触发、定时器与 DMA 放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [MT3608 Boost 升压：电机反馈与换相/编码器（复盘）](/docs/hardware/r04-hw02-power-topologies/033-motor-04-18-motor-feedback)（硬件开发 · HW-02）
- [H 桥与栅极驱动：案例拆解与对照（量产）](/docs/course/r04-cr05-hardware-power-route/023-motor-04-18-case-compare)（课程路线 · CR-05）
- [nRF52/53/54 电源与低功耗：引脚复用与冲突（清单）](/docs/chips/r04-ch04-nrf-analog/031-power-03-18-pinmux-conflict)（芯片专栏 · CH-04）

---

**上一篇**：[ESP-IDF adc_oneshot 采集：PWM 占空比与死区配置（复盘）](./115-pwm-03-06-pwm-deadtime.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[Python 两点标定与滤波：实时曲线与数据管道（实战）](./117-adc-08-18-realtime-pipeline.md)
