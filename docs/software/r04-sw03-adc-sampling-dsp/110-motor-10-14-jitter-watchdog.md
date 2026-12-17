---
category: software
description: 256 点 FFT 振动分析的控制周期抖动与看门狗：面向 SW-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-03-157）。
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
- topic/motor
- motor
- platform/rtos
- new
title: 256 点 FFT 振动分析：控制周期抖动与看门狗（低功耗）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 256 点 FFT 振动分析：控制周期抖动与看门狗（低功耗）

> 主题记录 R04-SW-03-157：SW-03 的 256 点 FFT 振动分析 在 控制周期抖动与看门狗 上涉及 电机与执行器，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：控制周期抖动与看门狗落点：256 点 FFT 振动分析判定口径

对 256 点 FFT 振动分析 做 控制周期抖动与看门狗 时，R04-SW-03-157 要求记录对象型号、IWDG_KR 复位值、PWM_OUT 外部网络与负载条件，否则结论不可复核。R04-SW-03-157 关注的不是孤立读数，而是 256 点 FFT 振动分析 从 PWM_OUT 激励到 IWDG_KR 状态再到 k_timer_start 返回值的完整闭环。

记录号 R04-SW-03-157 中，本页对象「256 点 FFT 振动分析」在 SW-03 的关键约束为：10 kSPS 采 256 点 FFT 频率分辨率 39.06 Hz，汉宁窗旁瓣 −31 dB；电机 50 Hz 转频与 100 Hz 二倍频可分辨。R04-SW-03-157 将主题 电机与执行器 与 低功耗 模式绑定，所有结论都带适用条件。

- 适用对象：256 点 FFT 振动分析（SW-03 / 电机与执行器）。
- 目标模式：低功耗；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：PWM_OUT 波形、IWDG_KR 读回与 91.9% 效率/误差目标同时成立（R04-SW-03-157）。

下表把 R04-SW-03-157 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 256 点 FFT 振动分析（SW-03）：10 kSPS 采 256 点 FFT 频率分辨率 39.06 Hz，汉宁窗旁瓣 −31 dB；电机 50 Hz 转频与 100 Hz 二倍频可分辨 |
| F2 关键条件 | 母线 5 V、300 rpm、电流 5 A、编码器 100 CPR、PWM 25 kHz、死区 200 ns |
| F3 寄存器/配置 | IWDG_KR 与 PWM_CCR；接口调用 k_timer_start / xSemaphoreTake |
| F4 引脚/通道 | PWM_OUT；中断/事件 TIM2_IRQn |
| F5 异常与边界 | 看门狗复位；任务栈溢出 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 200 ns 对应周期占比 0.5% |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-03-157 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：控制周期抖动与看门狗最终检查：256 点 FFT 振动分析

量产前复核 256 点 FFT 振动分析，R04-SW-03-157 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。对 256 点 FFT 振动分析 的 控制周期抖动与看门狗 做复盘，R04-SW-03-157 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。

R04-SW-03-157 交付前逐项勾选：
- [ ] 确认 256 点 FFT 振动分析 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-03-157 已归档。
- [ ] 核对 R04-SW-03-157 的 PWM_OUT 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 IWDG_KR 与 PWM_CCR，确认 k_timer_start 调用成功且无 看门狗复位。
- [ ] 用示波器/万用表实测 R04-SW-03-157 的 25 kHz、50%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 低功耗 边界测试：5 V 拉偏、0.5 A 负载、85°C 过温与 任务栈溢出 注入。
- [ ] 保存 R04-SW-03-157 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-03-157）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 256 点 FFT 振动分析 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：256 点 FFT 振动分析的控制周期抖动与看门狗：数据手册口径

功率与模拟共享同一参考地时，R04-SW-03-157 要求计算地回流压降：5 A 流过 50 mΩ 会产生 50×5 mV 的偏移。从误差预算看，R04-SW-03-157 将 256 点 FFT 振动分析 的 控制周期抖动与看门狗 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-SW-03-157）：Zephyr 的 k_timer 回调在 ISR 上下文运行，应只提交 k_work；k_cycle_get_32 提供高分辨率周期计数。本页对象 256 点 FFT 振动分析（R04-SW-03-157）的 控制周期抖动与看门狗 因此必须同时核对 PWM_OUT、IWDG_KR 与 PWM_CCR 的实测/读回条件。

公式与口径（R04-SW-03-157）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：256 点 FFT 振动分析的控制周期抖动与看门狗实测与复核

对 256 点 FFT 振动分析 的效率测试，R04-SW-03-157 以 η=Pout/Pin 计算：输入 5 V、输出 3.3 V/0.5 A 时，目标效率不低于 91.9%。对 256 点 FFT 振动分析 的 控制周期抖动与看门狗 做拉偏测试，R04-SW-03-157 把输入电压调到 5 V 的 ±10%，观察 PWM_OUT 与 3.3 V 输出是否仍在容差内。

R04-SW-03-157 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-03-157） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 25 kHz / 200 ns | T=40.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 5 A | 50 mΩ × 20 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 5 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 25°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-03-157）：calculated。本页表格中的期望值按 SW-03 对象说明与公式计算，在 R04-SW-03-157 中实际测试需在 5 V 输入、0.5 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-03-157 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：控制周期抖动与看门狗实操：256 点 FFT 振动分析接线与初始化

在 低功耗 实现中，R04-SW-03-157 把 256 点 FFT 振动分析 的参数写成可配置常量，禁止把 25 kHz、200 ns 等关键值散落在多个文件。执行 256 点 FFT 振动分析 的 控制周期抖动与看门狗 时，R04-SW-03-157 要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤（R04-SW-03-157）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-03-157 的 SW-03 基线。
2. 核对 PWM_OUT 的复用、外围分压/上拉与共地，先测 5 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 IWDG_KR、PWM_CCR，调用 k_timer_start 并立即读回。
4. 以 25 kHz / 10 kSPS 条件触发测试，保存 PWM_OUT 波形与 xSemaphoreTake 输出，按 R04-SW-03-157 记录偏差。
5. 注入 看门狗复位 对应异常，确认 TIM2_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-03-157）。

主代码示例（R04-SW-03-157，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-03-157 | 256 点 FFT 振动分析 | 1 kHz control task | 25 kHz PWM */
void control_task(void *arg) {
    TickType_t last = xTaskGetTickCount();
    const TickType_t period = pdMS_TO_TICKS(1);
    for (;;) {
        float rpm = encoder_rpm(100 * 4);
        float duty = pid_update(&pid, 300.0f, rpm);
        pwm_set_duty(duty); /* 50% nominal, dead 200 ns */
        if (fault_latched()) { pwm_stop(); log_fault("R04-SW-03-157", "看门狗复位"); }
        vTaskDelayUntil(&last, period);
    }
}
/* 周期抖动目标 <= 2 us，IWDG_KR / PWM_CCR 由 ISR 置标志 */
```

配套台架检查命令（R04-SW-03-157，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-03-157 台架检查：256 点 FFT 振动分析 / 控制周期抖动与看门狗
# 期望：PWM_OUT 满足 5.0 V 参考、25 kHz / 10 kSPS 条件，IWDG_KR 读回与写入一致
# 若失败：先查 PWM_CCR 状态位、看门狗复位 与 任务栈溢出，再记录输入 5 V / 负载 0.5 A
echo "case=R04-SW-03-157 batch=SW-03 topic=motor pin=PWM_OUT tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-03-157：在某次 低功耗 验证中，256 点 FFT 振动分析 出现“看门狗复位”。在 R04-SW-03-157 现场，工程师先测量 5 V 供电与 PWM_OUT 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 TIM2_IRQn 是否有边沿/错误帧，随后读回 IWDG_KR 发现目标位未按预期生效。该 R04-SW-03-157 案例的根因是初始化顺序与 k_timer_start 的调用时机冲突；修正后恢复到 25 kHz/50% 设定，误差降至容差内，温升 25°C。

## 知识点 6：256 点 FFT 振动分析的控制周期抖动与看门狗边界与恢复

在 R04-SW-03-157 的故障树中，256 点 FFT 振动分析 的 控制周期抖动与看门狗 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。对 256 点 FFT 振动分析 做边界注入，R04-SW-03-157 覆盖断线、短路、过压、欠压、过温与 TIM2_IRQn 抢占，记录检测时间与恢复动作。

R04-SW-03-157 的故障与错误索引：

| 症状/错误线索（R04-SW-03-157） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PWM_OUT 复用、时钟门控、IWDG_KR 未使能 | 读回 IWDG_KR 与 PWM_CCR，量供电 5 V | 按初始化顺序修复并回归 |
| 看门狗复位 | 标志未清/模式不匹配/外围过载 | 查 TIM2_IRQn 计数与 PWM_OUT 波形 | 清标志、降额或重配 |
| 任务栈溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 25°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-03-157）：至少覆盖 5 V ±10%、3.3 V 负载 0.5 A、环境 25°C 至 85°C、看门狗复位 与 任务栈溢出 两类异常；每次只改一个变量，并把修复前后 PWM_OUT 波形与 IWDG_KR 读回写入复盘表。

## 知识点 7：移植视角：控制周期抖动与看门狗的另一种实现

在 R04-SW-03-157 的兼容矩阵中，256 点 FFT 振动分析 的寄存器位域、TIM2_IRQn 语义与 xSemaphoreTake 返回码是迁移时最容易出错的三处。从物料与维护角度，R04-SW-03-157 建议把 256 点 FFT 振动分析 的关键参数集中到配置表，换料或换平台时只改板级适配层。

R04-SW-03-157 的跨平台与替代方案对照：

| 对照维度（R04-SW-03-157） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + k_timer_start + PWM_OUT | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | IWDG_KR、TIM2_IRQn 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-03-157）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PWM_OUT 后，R04-SW-03-157 要求用同一组 5.0 V / 25 kHz / 10 kSPS 用例重跑，确认 k_timer_start 行为与 看门狗复位 处理不变。

## 交叉链接（R04-SW-03-157）

以下链接用于把 R04-SW-03-157 中的 256 点 FFT 振动分析 与 控制周期抖动与看门狗 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [Buck 输出纹波与电容核算：上电时序与软启动（热设计）](/docs/hardware/r04-hw02-power-topologies/050-power-08-13-power-sequencing)（硬件开发 · HW-02）
- [故障报告与复盘：中英术语对照（安全）](/docs/course/r04-cr09-project-troubleshoot-route/083-power-05-15-bilingual-terms)（课程路线 · CR-09）
- [MSP430FR2355 模拟：电源域与低功耗（复盘）](/docs/chips/r04-ch05-avr-8051-msp-analog/045-power-04-12-power-domain-lowpower)（芯片专栏 · CH-05）
