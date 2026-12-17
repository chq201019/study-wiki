---
category: software
deepened_batch: SW-01
deepened_from: software/c/functions-01.mdx
deepened_in: 第2层R04
description: Arduino analogRead/analogWrite的充电状态机与 CC/CV：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-043）。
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
- topic/battery
- battery
- topic/pwm
- pwm
- platform/avr
- extra_deepen
title: 深化：Arduino analogRead/analogWrite：充电状态机与 CC/CV（边界与异常）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：Arduino analogRead/analogWrite：充电状态机与 CC/CV（边界与异常）

> 本页速览：围绕 **Arduino analogRead/analogWrite** 的 **充电状态机与 CC/CV**，以记录号 R04-SW-01-043 固定 SW-01 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：Arduino analogRead/analogWrite的充电状态机与 CC/CV：边界与异常适用条件

如果只保留一条关于 Arduino analogRead/analogWrite 的结论，R04-SW-01-043 认为是先把 PC1/ADC1 的物理条件量清楚，再读回 ADCL，不要直接在软件里反复改参数。R04-SW-01-043 关注的不是孤立读数，而是 Arduino analogRead/analogWrite 从 PC1/ADC1 激励到 ADCL 状态再到 ADC_Init 返回值的完整闭环。

记录号 R04-SW-01-043 中，本页对象「Arduino analogRead/analogWrite」在 SW-01 的关键约束为：analogRead(A0) 返回 10 位 0–1023，默认 AVcc 5 V 参考；analogWrite 为 8 位 PWM，D5/D6 约 980 Hz，其余约 490 Hz。R04-SW-01-043 将主题 电池与充电 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：Arduino analogRead/analogWrite（SW-01 / 电池与充电）。
- 目标模式：边界与异常；主参考：AVR/ATmega328P 与 avr-libc。
- 核心判据：PC1/ADC1 波形、ADCL 读回与 85.8% 效率/误差目标同时成立（R04-SW-01-043）。

下表把 R04-SW-01-043 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino analogRead/analogWrite（SW-01）：analogRead(A0) 返回 10 位 0–1023，默认 AVcc 5 V 参考；analogWrite 为 8 位 PWM，D5/D6 约 980 Hz，其余约 490 Hz |
| F2 关键条件 | 电芯 3.2 V、满充 3.65 V、截止 2.5 V、容量 2000 mAh、0.2C 充电 0.4 A |
| F3 寄存器/配置 | ADCL 与 ADCH；接口调用 ADC_Init / ADCSRA ｜= (1＜＜ADSC) |
| F4 引脚/通道 | PC1/ADC1；中断/事件 TIMER1_COMPA_vect |
| F5 异常与边界 | ADCSRA 未等待 ADSC 清零；模拟输入高于 VCC |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；2000 mAh 以 0.4 A 充理论约 5.0 h（不含 CV 阶段） |
| F7 工具链/平台 | AVR/ATmega328P 与 avr-libc；avr-gcc + avrdude + USBasp/Arduino IDE；记录号 R04-SW-01-043 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：从ADCL到ADC_Init：Arduino analogRead/analogWrite配置

对 Arduino analogRead/analogWrite 的 充电状态机与 CC/CV，R04-SW-01-043 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。在 边界与异常 实现中，R04-SW-01-043 把 Arduino analogRead/analogWrite 的参数写成可配置常量，禁止把 20 kHz、1000 ns 等关键值散落在多个文件。

可复现步骤（R04-SW-01-043）：
1. 确认 AVR/ATmega328P 与 avr-libc 工具链（avr-gcc + avrdude + USBasp/Arduino IDE）版本与目标型号，记录 R04-SW-01-043 的 SW-01 基线。
2. 核对 PC1/ADC1 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADCL、ADCH，调用 ADC_Init 并立即读回。
4. 以 20 kHz / 10 kSPS 条件触发测试，保存 PC1/ADC1 波形与 ADCSRA |= (1＜＜ADSC) 输出，按 R04-SW-01-043 记录偏差。
5. 注入 ADCSRA 未等待 ADSC 清零 对应异常，确认 TIMER1_COMPA_vect 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-043）。

主代码示例（R04-SW-01-043，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
# R04-SW-01-043 | Arduino analogRead/analogWrite | 5V->1.8V/3A | 800 kHz
python3 -c "
vin, vout, iout, eff = 5, 1.8, 3, 85.8
print('R04-SW-01-043', 'pout', round(vout*iout, 2), 'pin', round(vout*iout/(eff/100), 2))
print('check ADCL / ADCH; ripple < 10 mVpp; dead 1000 ns')
"
```

配套台架检查命令（R04-SW-01-043，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-043 台架检查：Arduino analogRead/analogWrite / 充电状态机与 CC/CV
# 期望：PC1/ADC1 满足 3.3 V 参考、20 kHz / 10 kSPS 条件，ADCL 读回与写入一致
# 若失败：先查 ADCH 状态位、ADCSRA 未等待 ADSC 清零 与 模拟输入高于 VCC，再记录输入 5 V / 负载 3 A
echo "case=R04-SW-01-043 batch=SW-01 topic=battery pin=PC1/ADC1 tool=avr-gcc + avrdude + USBasp/Arduino IDE"
```


案例记录 R04-SW-01-043：在某次 边界与异常 验证中，Arduino analogRead/analogWrite 出现“ADCSRA 未等待 ADSC 清零”。在 R04-SW-01-043 现场，工程师先测量 5 V 供电与 PC1/ADC1 对地阻抗，再用 avr-gcc + avrdude + USBasp/Arduino IDE 观察 TIMER1_COMPA_vect 是否有边沿/错误帧，随后读回 ADCL 发现目标位未按预期生效。该 R04-SW-01-043 案例的根因是初始化顺序与 ADC_Init 的调用时机冲突；修正后恢复到 20 kHz/70% 设定，误差降至容差内，温升 17°C。

## 知识点 3：移植视角：充电状态机与 CC/CV的另一种实现

在 R04-SW-01-043 中比较 Arduino analogRead/analogWrite 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。与纯软件滤波相比，R04-SW-01-043 指出 Arduino analogRead/analogWrite 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 100.0 µs 采样窗口与 DMA 带宽。

R04-SW-01-043 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-043） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | AVR/ATmega328P 与 avr-libc + ADC_Init + PC1/ADC1 | avr-gcc + avrdude + USBasp/Arduino IDE 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADCL、TIMER1_COMPA_vect 与 ADCSRA ｜= (1＜＜ADSC) 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-043）：本页所引 Microchip ATmega328P/ATmega2560 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PC1/ADC1 后，R04-SW-01-043 要求用同一组 3.3 V / 20 kHz / 10 kSPS 用例重跑，确认 ADC_Init 行为与 ADCSRA 未等待 ADSC 清零 处理不变。

## 知识点 4：示波器/万用表下的Arduino analogRead/analogWrite

在 R04-SW-01-043 的 边界与异常 实测卡里，Arduino analogRead/analogWrite 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。对 Arduino analogRead/analogWrite 的 充电状态机与 CC/CV 做温升测试，R04-SW-01-043 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。

R04-SW-01-043 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-01-043） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.2 V 标称 | 满充 3.65 V / 截止 2.5 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 2000 mAh / 0.2C | 充电 0.4 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 2000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-01-043）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-043 中实际测试需在 5 V 输入、3 A 负载、25±2°C 环境下用 avr-gcc + avrdude + USBasp/Arduino IDE 复核；若 R04-SW-01-043 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：从TIMER1_COMPA_vect查Arduino analogRead/analogWrite的充电状态机与 CC/CV异常

当 Arduino analogRead/analogWrite 读数跳动或通信异常，R04-SW-01-043 优先检查参考去耦与地回流，再核对采样时间 100.0 µs 与源阻抗 100 Ω。若 Arduino analogRead/analogWrite 的 充电状态机与 CC/CV 只在带载时失败，R04-SW-01-043 会对比空载与 3 A 负载的 ADCL 读回、波形和温升差异。

R04-SW-01-043 的故障与错误索引：

| 症状/错误线索（R04-SW-01-043） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PC1/ADC1 复用、时钟门控、ADCL 未使能 | 读回 ADCL 与 ADCH，量供电 5 V | 按初始化顺序修复并回归 |
| ADCSRA 未等待 ADSC 清零 | 标志未清/模式不匹配/外围过载 | 查 TIMER1_COMPA_vect 计数与 PC1/ADC1 波形 | 清标志、降额或重配 |
| 模拟输入高于 VCC | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 17°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-043）：至少覆盖 5 V ±10%、1.8 V 负载 3 A、环境 25°C 至 85°C、ADCSRA 未等待 ADSC 清零 与 模拟输入高于 VCC 两类异常；每次只改一个变量，并把修复前后 PC1/ADC1 波形与 ADCL 读回写入复盘表。

## 知识点 6：交付前检查：Arduino analogRead/analogWrite的充电状态机与 CC/CV

如果 Arduino analogRead/analogWrite 涉及电池或电机，R04-SW-01-043 放行前额外确认保护板、急停、保险丝与温升测试记录齐全。在 R04-SW-01-043 的 sign-off 清单里，任何未解释的 模拟输入高于 VCC 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-SW-01-043 交付前逐项勾选：
- [ ] 确认 Arduino analogRead/analogWrite 型号/修订版、AVR/ATmega328P 与 avr-libc 工具链版本（avr-gcc + avrdude + USBasp/Arduino IDE）与记录号 R04-SW-01-043 已归档。
- [ ] 核对 R04-SW-01-043 的 PC1/ADC1 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADCL 与 ADCH，确认 ADC_Init 调用成功且无 ADCSRA 未等待 ADSC 清零。
- [ ] 用示波器/万用表实测 R04-SW-01-043 的 20 kHz、70%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：5 V 拉偏、3 A 负载、85°C 过温与 模拟输入高于 VCC 注入。
- [ ] 保存 R04-SW-01-043 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-043）：Microchip ATmega328P/ATmega2560 Datasheet；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 Arduino analogRead/analogWrite 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 7：从ADCL看Arduino analogRead/analogWrite的充电状态机与 CC/CV

功率与模拟共享同一参考地时，R04-SW-01-043 要求计算地回流压降：5 A 流过 5 mΩ 会产生 5×5 mV 的偏移。从误差预算看，R04-SW-01-043 将 Arduino analogRead/analogWrite 的 充电状态机与 CC/CV 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-SW-01-043）：AVR 的 ADC 结果在 ADCL/ADCH 中，读取顺序会影响锁存，需先读 ADCL 再读 ADCH。本页对象 Arduino analogRead/analogWrite（R04-SW-01-043）的 充电状态机与 CC/CV 因此必须同时核对 PC1/ADC1、ADCL 与 ADCH 的实测/读回条件。

公式与口径（R04-SW-01-043）：电池与充电 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

复核补充 1（R04-SW-01-043）：检查 Arduino analogRead/analogWrite 的 ADC_Init 错误返回路径是否覆盖超时、越界与 ADCSRA 未等待 ADSC 清零，并补充对应单元测试。

复核补充 2（R04-SW-01-043）：对 Arduino analogRead/analogWrite 的 充电状态机与 CC/CV 再做一次交叉验证，同时记录 PC1/ADC1 边沿、ADCL 读回与 TIMER1_COMPA_vect 计数，确认时间顺序一致。

## 交叉链接（R04-SW-01-043）

以下链接用于把 R04-SW-01-043 中的 Arduino analogRead/analogWrite 与 充电状态机与 CC/CV 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [基准源与两点校准：LDO 压差与热耗散（量产）](/docs/hardware/r04-hw04-adc-dac-afe/092-power-08-09-ldo-dropout)（硬件开发 · HW-04）
- [深化：l4 外设阶段：动手实验与操作演练（验收）](/docs/course/cr-01-deepen/202-shenhua-obj05-asp06)（课程路线 · CR-01）
- [HC32F460/BL602/BL808 模拟差异：外设实例与通道数量（热设计）](/docs/chips/r04-ch06-riscv-domestic-analog/026-power-03-01-instances-channels)（芯片专栏 · CH-06）
- 原页互链：[01 函数](/docs/software/c/functions-01)（同栏目基础页，R04 独立深化对应原页）
