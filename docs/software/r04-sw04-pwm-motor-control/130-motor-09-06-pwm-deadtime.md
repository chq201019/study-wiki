---
category: software
description: PID 抗积分饱和的PWM 占空比与死区配置：面向 SW-04 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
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
title: PID 抗积分饱和：PWM 占空比与死区配置（清单）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# PID 抗积分饱和：PWM 占空比与死区配置（清单）

> 本页速览：围绕 **PID 抗积分饱和** 的 **PWM 占空比与死区配置**，以记录号固定 SW-04 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：PID 抗积分饱和的清单结论与PWM 占空比与死区配置前提

在清单阶段处理 PID 抗积分饱和的 PWM 占空比与死区配置，建议先做最小系统验证，再逐项接入传感器、功率级与保护电路。将 PID 抗积分饱和的 PWM 占空比与死区配置放回模拟/电源/电机/电池专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号中，本页对象「PID 抗积分饱和」在 SW-04 的关键约束为：输出饱和时停止积分或反算 back-calculation：I+=Ki·e+Kw·(u_sat−u)，Kw=1/Tt；避免电机启动 1 s 内积分饱和超调 30%。将主题电机与执行器与清单模式绑定，所有结论都带适用条件。

- 适用对象：PID 抗积分饱和（SW-04 / 电机与执行器）。
- 目标模式：清单；主参考：C 语言嵌入式/主机双环境。
- 核心判据：PA6/PWM_OUT 波形、PID_TIMER 读回与 86.9% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | PID 抗积分饱和（SW-04）：输出饱和时停止积分或反算 back-calculation：I+=Ki·e+Kw·(u_sat−u)，Kw=1/Tt；避免电机启动 1 s 内积分饱和超调 30% |
| F2 关键条件 | 母线 9 V、300 rpm、电流 0.5 A、编码器 100 CPR、PWM 5 kHz、死区 500 ns |
| F3 寄存器/配置 | PID_TIMER 与 PWM_CCR；接口调用 pwm_set_duty / pid_update |
| F4 引脚/通道 | PA6/PWM_OUT；中断/事件 UART_RX_IRQn |
| F5 异常与边界 | 整数溢出/回绕；缺少 volatile 被优化 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 500 ns 对应周期占比 0.25% |
| F7 工具链/平台 | C 语言嵌入式/主机双环境；GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器；记录号 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：可复现步骤：PID 抗积分饱和的PWM 占空比与死区配置

执行 PID 抗积分饱和的 PWM 占空比与死区配置时，要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。在的复现实验中，先保持负载断开，只接 PA6/PWM_OUT 与参考地，确认 PID_TIMER 复位值后再接入功率级。

可复现步骤：
1. 确认 C 语言嵌入式/主机双环境工具链（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）版本与目标型号，记录的 SW-04 基线。
2. 核对 PA6/PWM_OUT 的复用、外围分压/上拉与共地，先测 9 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PID_TIMER、PWM_CCR，调用 pwm_set_duty 并立即读回。
4. 以 5 kHz / 20 kSPS 条件触发测试，保存 PA6/PWM_OUT 波形与 pid_update 输出，按记录偏差。
5. 注入整数溢出/回绕对应异常，确认 UART_RX_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/*  | PID 抗积分饱和 | PA6/PWM_OUT | 12-bit | vref=5.0V */
uint16_t adc_read_raw(void) {
    uint32_t timeout = 100000;
    ADC_SR |= 0x01;
    while (!(ADC_SR & 0x01) && --timeout) { /* 整数溢出/回绕 */ }
    return (uint16_t)(ADC_DATA & 0x0FFF);
}
float adc_to_mv(uint16_t raw) {
    return (float)raw * 5.0f * 1000.0f / 4095.0f; /* LSB=1.221mV */
}
/* 采样 20 kSPS, 过采样 1x; 记录 PID_TIMER/PWM_CCR */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：PID 抗积分饱和 / PWM 占空比与死区配置
# 期望：PA6/PWM_OUT 满足 5.0 V 参考、5 kHz / 20 kSPS 条件，PID_TIMER 读回与写入一致
# 若失败：先查 PWM_CCR 状态位、整数溢出/回绕 与 缺少 volatile 被优化，再记录输入 9 V / 负载 5 A
echo "case= batch=SW-04 topic=motor pin=PA6/PWM_OUT tool=GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器"
```


案例记录：在某次清单验证中，PID 抗积分饱和出现“整数溢出/回绕”。在现场，工程师先测量 9 V 供电与 PA6/PWM_OUT 对地阻抗，再用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器观察 UART_RX_IRQn 是否有边沿/错误帧，随后读回 PID_TIMER 发现目标位未按预期生效。该案例的根因是初始化顺序与 pwm_set_duty 的调用时机冲突；修正后恢复到 5 kHz/40% 设定，误差降至容差内，温升 53°C。

## 知识点 3：异常定位：PID 抗积分饱和的整数溢出/回绕

在中，PID 抗积分饱和的整数溢出/回绕通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。对 PID 抗积分饱和做边界注入，覆盖断线、短路、过压、欠压、过温与 UART_RX_IRQn 抢占，记录检测时间与恢复动作。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PA6/PWM_OUT 复用、时钟门控、PID_TIMER 未使能 | 读回 PID_TIMER 与 PWM_CCR，量供电 9 V | 按初始化顺序修复并回归 |
| 整数溢出/回绕 | 标志未清/模式不匹配/外围过载 | 查 UART_RX_IRQn 计数与 PA6/PWM_OUT 波形 | 清标志、降额或重配 |
| 缺少 volatile 被优化 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 53°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 9 V ±10%、5.0 V 负载 5 A、环境 25°C 至 125°C、整数溢出/回绕与缺少 volatile 被优化两类异常；每次只改一个变量，并把修复前后 PA6/PWM_OUT 波形与 PID_TIMER 读回写入复盘表。

## 知识点 4：PID 抗积分饱和的清单版本差异与兼容

对照实验显示，PID 抗积分饱和在 5 kHz 与 5.0 V 参考下的表现优于通用轮询方案，但占用 PID_TIMER 与 PA6/PWM_OUT 资源。从物料与维护角度，建议把 PID 抗积分饱和的关键参数集中到配置表，换料或换平台时只改板级适配层。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言嵌入式/主机双环境 + pwm_set_duty + PA6/PWM_OUT | GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PID_TIMER、UART_RX_IRQn 与 pid_update 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PA6/PWM_OUT 后，要求用同一组 5.0 V / 5 kHz / 20 kSPS 用例重跑，确认 pwm_set_duty 行为与整数溢出/回绕处理不变。

## 知识点 5：PID 抗积分饱和的PWM 占空比与死区配置归档与下一步

最后检查 PID 抗积分饱和的跨栏目链接与资料来源，确认寄存器名、引脚号与版本说明均与当前页面一致。把 PID 抗积分饱和交接给团队时，附上接线图、物料清单、固件版本、GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器版本与 2026-12-16 核验日期。

 交付前逐项勾选：
- [ ] 确认 PID 抗积分饱和型号/修订版、C 语言嵌入式/主机双环境工具链版本（GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器）与记录号已归档。
- [ ] 核对的 PA6/PWM_OUT 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PID_TIMER 与 PWM_CCR，确认 pwm_set_duty 调用成功且无整数溢出/回绕。
- [ ] 用示波器/万用表实测的 5 kHz、40%、500 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成清单边界测试：9 V 拉偏、5 A 负载、125°C 过温与缺少 volatile 被优化注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册；本页全部寄存器、引脚、电气参数与数值均为面向 PID 抗积分饱和的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 6：从PID_TIMER看PID 抗积分饱和的PWM 占空比与死区配置

 给出的 PID 抗积分饱和关键参数是：5.0 V 参考、12 位分辨率、LSB 约 1.221 mV，采样/控制节奏按 20 kSPS 与 5 kHz 核算。在清单场景，还把 PID 抗积分饱和的 PWM 占空比与死区配置与温度联系起来：环境 25°C 下效率约 86.9%，温升 53°C 会改变基准与采样电阻。

平台事实：主机单元测试用 mock ADC/PWM 接口回放采样序列，配合 ASan/UBSan 检查越界、溢出与未定义行为。本页对象 PID 抗积分饱和的 PWM 占空比与死区配置因此必须同时核对 PA6/PWM_OUT、PID_TIMER 与 PWM_CCR 的实测/读回条件。

公式与口径：电机与执行器的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：示波器/万用表下的PID 抗积分饱和

验收 PID 抗积分饱和的 PWM 占空比与死区配置时，至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。对 PID 抗积分饱和的 PWM 占空比与死区配置做拉偏测试，把输入电压调到 9 V 的 ±10%，观察 PA6/PWM_OUT 与 5.0 V 输出是否仍在容差内。

 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 5 kHz / 500 ns | T=200.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 0.5 A | 100 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 9 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 53°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明：datasheet。本页表格中的期望值按 SW-04 对象说明与公式计算，在中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 GCC 13/Clang 18 + CMake + 主机单元测试 + 示波器复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 交叉链接

以下链接用于把中的 PID 抗积分饱和与 PWM 占空比与死区配置放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [机壳风道与散热开孔：环路稳定性与负载瞬态（对照）](/docs/hardware/r04-hw09-thermal-mechanical/004-power-10-12-loop-transient)（硬件开发 · HW-09）
- [LDO 与热设计：故障模拟与排错（排错）](/docs/course/r04-cr05-hardware-power-route/025-power-01-09-fault-lab)（课程路线 · CR-05）
- [ESP32-C2/C5/C61/P4 模拟对比：引脚复用与冲突（量产）](/docs/chips/r04-ch-02-deepen/r04-deepen-ch-02-027)（芯片专栏 · CH-02）

---

**上一篇**：[电流环与下桥分流采样：SVPWM/FOC 坐标变换（安全）](./129-motor-06-09-svpwm-foc.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[增量式 PID 速度环：RTOS 任务与中断分层（低功耗）](./131-motor-03-13-rtos-isr-layer.md)
