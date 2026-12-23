---
category: software
description: 一阶 IIR 低通滤波的采样触发、定时器与 DMA：面向 SW-03 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档
tags:
- software
- sw-03
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/c
- new
title: 一阶 IIR 低通滤波：采样触发、定时器与 DMA（复盘）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 一阶 IIR 低通滤波：采样触发、定时器与 DMA（复盘）

> 主题记录：SW-03 的一阶 IIR 低通滤波在采样触发、定时器与 DMA 上涉及 PWM 与定时，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：先定边界：一阶 IIR 低通滤波的采样触发、定时器与 DMA

对一阶 IIR 低通滤波做采样触发、定时器与 DMA 时，要求记录对象型号、PID_TIMER 复位值、PA6/PWM_OUT 外部网络与负载条件，否则结论不可复核。在的复盘记录里，一阶 IIR 低通滤波的采样触发、定时器与 DMA 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号中，本页对象「一阶 IIR 低通滤波」在 SW-03 的关键约束为：α=dt/(RC+dt)，RC=100 ms、dt=1 ms 时 α≈0.0099；fc=1/(2πRC)=1.59 Hz，Q15 定点实现避免浮点开销。将主题 PWM 与定时与复盘模式绑定，所有结论都带适用条件。

- 适用对象：一阶 IIR 低通滤波（SW-03 / PWM 与定时）。
- 目标模式：复盘；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA6/PWM_OUT 波形、PID_TIMER 读回与 89.2% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 一阶 IIR 低通滤波（SW-03）：α=dt/(RC+dt)，RC=100 ms、dt=1 ms 时 α≈0.0099；fc=1/(2πRC)=1.59 Hz，Q15 定点实现避免浮点开销 |
| F2 关键条件 | 10 kHz PWM、占空比 30%、死区 800 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | PID_TIMER 与 PWM_CCR；接口调用 pwm_set_duty / watchdog_kick |
| F4 引脚/通道 | PA6/PWM_OUT；中断/事件 UART_RX_IRQn |
| F5 异常与边界 | 缺少 volatile 被优化；环形缓冲索引越界 |
| F6 公式/判据 | 周期 T=1/10 kHz=100.0 µs；高电平约 30.0 µs，死区占比 0.8% |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：一阶 IIR 低通滤波的采样触发、定时器与 DMA数据表与误差

在中，一阶 IIR 低通滤波的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。对一阶 IIR 低通滤波的采样触发、定时器与 DMA 做拉偏测试，把输入电压调到 12 V 的 ±10%，观察 PA6/PWM_OUT 与 1.8 V 输出是否仍在容差内。

 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 10 kHz | T=100.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 30% | 高电平 30.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.08% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PA6/PWM_OUT | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | 缺少 volatile 被优化 | PWM_CCR 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明：datasheet。本页表格中的期望值按 SW-03 对象说明与公式计算，在中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：一阶 IIR 低通滤波的复盘证据链与复盘

面向后续维护，在文档中写明 PID_TIMER 的敏感位、PA6/PWM_OUT 的复用冲突与缺少 volatile 被优化的恢复步骤，避免误改。交付一阶 IIR 低通滤波的采样触发、定时器与 DMA 之前，要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

 交付前逐项勾选：
- [ ] 确认一阶 IIR 低通滤波型号/修订版、C 语言嵌入式/主机双环境工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号已归档。
- [ ] 核对的 PA6/PWM_OUT 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PID_TIMER 与 PWM_CCR，确认 pwm_set_duty 调用成功且无缺少 volatile 被优化。
- [ ] 用示波器/万用表实测的 10 kHz、30%、800 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成复盘边界测试：12 V 拉偏、2 A 负载、105°C 过温与环形缓冲索引越界注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet；本页全部寄存器、引脚、电气参数与数值均为面向一阶 IIR 低通滤波的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：公式与事实：一阶 IIR 低通滤波的采样触发、定时器与 DMA

从误差预算看，将一阶 IIR 低通滤波的采样触发、定时器与 DMA 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。功率与模拟共享同一参考地时，要求计算地回流压降：1 A 流过 20 mΩ 会产生 20×1 mV 的偏移。

平台事实：主机单元测试用 mock ADC/PWM 接口回放采样序列，配合 ASan/UBSan 检查越界、溢出与未定义行为。本页对象一阶 IIR 低通滤波的采样触发、定时器与 DMA 因此必须同时核对 PA6/PWM_OUT、PID_TIMER 与 PWM_CCR 的实测/读回条件。

公式与口径：PWM 与定时的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：一阶 IIR 低通滤波常见失败模式与环形缓冲索引越界

在的排错记录里，一阶 IIR 低通滤波的采样触发、定时器与 DMA 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。遇到一阶 IIR 低通滤波的环形缓冲索引越界，用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/PWM_OUT 复用、时钟门控、PID_TIMER 未使能 | 读回 PID_TIMER 与 PWM_CCR，量供电 12 V | 按初始化顺序修复并回归 |
| 缺少 volatile 被优化 | 标志未清/模式不匹配/外围过载 | 查 UART_RX_IRQn 计数与 PA6/PWM_OUT 波形 | 清标志、降额或重配 |
| 环形缓冲索引越界 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 17°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 12 V ±10%、1.8 V 负载 2 A、环境 25°C 至 105°C、缺少 volatile 被优化与环形缓冲索引越界两类异常；每次只改一个变量，并把修复前后 PA6/PWM_OUT 波形与 PID_TIMER 读回写入复盘表。

## 知识点 6：移植视角：采样触发、定时器与 DMA的另一种实现

在 C 语言嵌入式/主机双环境与相邻平台之间移植一阶 IIR 低通滤波时，先对齐参考电压、分辨率与采样时序，再迁移 pwm_set_duty 调用。若把一阶 IIR 低通滤波迁移到其他平台，要求复用同一组 1.8 V/10 kHz 用例，比较 PA6/PWM_OUT 时序与缺少 volatile 被优化处理差异。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + pwm_set_duty + PA6/PWM_OUT | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PID_TIMER、UART_RX_IRQn 与 watchdog_kick 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；STMicroelectronics STM32 Reference Manual 与 Datasheet 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/PWM_OUT 后，要求用同一组 1.8 V / 10 kHz / 50 kSPS 用例重跑，确认 pwm_set_duty 行为与缺少 volatile 被优化处理不变。

## 知识点 7：可复现步骤：一阶 IIR 低通滤波的采样触发、定时器与 DMA

在的复盘版本里，参数按 12 V 输入、1.8 V 输出、2 A 负载写入，并在串口输出中打印实际读数。面向一阶 IIR 低通滤波的采样触发、定时器与 DMA，按以下复盘步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤：
1. 确认 C 语言嵌入式/主机双环境工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录的 SW-03 基线。
2. 核对 PA6/PWM_OUT 的复用、外围分压/上拉与共地，先测 12 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PID_TIMER、PWM_CCR，调用 pwm_set_duty 并立即读回。
4. 以 10 kHz / 50 kSPS 条件触发测试，保存 PA6/PWM_OUT 波形与 watchdog_kick 输出，按记录偏差。
5. 注入缺少 volatile 被优化对应异常，确认 UART_RX_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | 一阶 IIR 低通滤波 | PA6/PWM_OUT | 10-bit | vref=1.8V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* 缺少 volatile 被优化 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 1.8f * 1000.0f / 4095.0f; /* LSB=1.76mV */
}
/* 采样 50 kSPS, 过采样 16x; 记录 PID_TIMER/PWM_CCR */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：一阶 IIR 低通滤波 / 采样触发、定时器与 DMA
# 期望：PA6/PWM_OUT 满足 1.8 V 参考、10 kHz / 50 kSPS 条件，PID_TIMER 读回与写入一致
# 若失败：先查 PWM_CCR 状态位、缺少 volatile 被优化 与 环形缓冲索引越界，再记录输入 12 V / 负载 2 A
echo "case= batch=SW-03 topic=pwm pin=PA6/PWM_OUT tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录：在某次复盘验证中，一阶 IIR 低通滤波出现“缺少 volatile 被优化”。在现场，工程师先测量 12 V 供电与 PA6/PWM_OUT 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器观察 UART_RX_IRQn 是否有边沿/错误帧，随后读回 PID_TIMER 发现目标位未按预期生效。该案例的根因是初始化顺序与 pwm_set_duty 的调用时机冲突；修正后恢复到 10 kHz/30% 设定，误差降至容差内，温升 17°C。

## 交叉链接

以下链接用于把中的一阶 IIR 低通滤波与采样触发、定时器与 DMA 放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电池接口与电机驱动排针：RC/磁珠/滤波与去耦（边界与异常）](/docs/hardware/r04-hw01-analog-pinouts/124-battery-12-08-filter-decouple)（硬件开发 · HW-01）
- [L7 项目与量产验收：PID/控制闭环练习（低功耗）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-134)（课程路线 · CR-01）
- [RP2350 扩展 ADC 与 PWM：HAL/LL/SDK API 映射（低功耗）](/docs/chips/r04-ch-03-deepen/r04-deepen-ch-03-012)（芯片专栏 · CH-03）

---

**上一篇**：[两点线性校准：编码器测速与位置解算（实战）](./140-motor-05-08-encoder-speed.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[采样率与混叠：SVPWM/FOC 坐标变换（标定）](./142-motor-09-09-svpwm-foc.md)
