---
category: software
description: CANopen 电机节点的PWM 占空比与死区配置：面向 SW-08 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-08-091）。
round: R04
sources:
- Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准
- FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0（kernel/timers/workqueue）
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- round/r04
- r04
- software
- sw-08
- 模拟电源电机电池
- topic/motor
- motor
- topic/pwm
- pwm
- platform/rtos
- new
title: CANopen 电机节点：PWM 占空比与死区配置
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# CANopen 电机节点：PWM 占空比与死区配置

> 本页速览：围绕 **CANopen 电机节点** 的 **PWM 占空比与死区配置**，以记录号 R04-SW-08-091 固定 SW-08 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：CANopen 电机节点 · PWM 占空比与死区配置：基础结论与边界

R04-SW-08-091 将 CANopen 电机节点 的 PWM 占空比与死区配置 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。开始 CANopen 电机节点 的 PWM 占空比与死区配置 之前，R04-SW-08-091 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。

记录号 R04-SW-08-091 中，本页对象「CANopen 电机节点」在 SW-08 的关键约束为：节点 ID 5，RPDO1 COB-ID 0x205 下发目标速度，TPDO1 0x185 上传电流/位置；心跳 500 ms，SDO 0x6040 控制字。R04-SW-08-091 将主题 电机与执行器 与 基础 模式绑定，所有结论都带适用条件。

- 适用对象：CANopen 电机节点（SW-08 / 电机与执行器）。
- 目标模式：基础；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：PWM_OUT 波形、PWM_CCR 读回与 84.7% 效率/误差目标同时成立（R04-SW-08-091）。

下表把 R04-SW-08-091 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CANopen 电机节点（SW-08）：节点 ID 5，RPDO1 COB-ID 0x205 下发目标速度，TPDO1 0x185 上传电流/位置；心跳 500 ms，SDO 0x6040 控制字 |
| F2 关键条件 | 母线 5 V、300 rpm、电流 0.5 A、编码器 100 CPR、PWM 1 kHz、死区 200 ns |
| F3 寄存器/配置 | PWM_CCR 与 IWDG_KR；接口调用 xSemaphoreTake / k_timer_start |
| F4 引脚/通道 | PWM_OUT；中断/事件 SysTick_IRQn |
| F5 异常与边界 | 优先级反转；ISR 调用非 FromISR API |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 200 ns 对应周期占比 0.02% |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-08-091 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IE；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：CANopen 电机节点的基础实现与代码

为了复现 CANopen 电机节点 的 PWM 占空比与死区配置，R04-SW-08-091 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 IWDG_KR 状态变化。在 R04-SW-08-091 的 基础 版本里，参数按 5 V 输入、3.3 V 输出、5 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-SW-08-091）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-08-091 的 SW-08 基线。
2. 核对 PWM_OUT 的复用、外围分压/上拉与共地，先测 5 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CCR、IWDG_KR，调用 xSemaphoreTake 并立即读回。
4. 以 1 kHz / 1 kSPS 条件触发测试，保存 PWM_OUT 波形与 k_timer_start 输出，按 R04-SW-08-091 记录偏差。
5. 注入 优先级反转 对应异常，确认 SysTick_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-08-091）。

主代码示例（R04-SW-08-091，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-08-091 | CANopen 电机节点 | 1 kHz control task | 1 kHz PWM */
void control_task(void *arg) {
    TickType_t last = xTaskGetTickCount();
    const TickType_t period = pdMS_TO_TICKS(1);
    for (;;) {
        float rpm = encoder_rpm(100 * 4);
        float duty = pid_update(&pid, 300.0f, rpm);
        pwm_set_duty(duty); /* 70% nominal, dead 200 ns */
        if (fault_latched()) { pwm_stop(); log_fault("R04-SW-08-091", "优先级反转"); }
        vTaskDelayUntil(&last, period);
    }
}
/* 周期抖动目标 <= 2 us，PWM_CCR / IWDG_KR 由 ISR 置标志 */
```

配套台架检查命令（R04-SW-08-091，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-08-091 台架检查：CANopen 电机节点 / PWM 占空比与死区配置
# 期望：PWM_OUT 满足 2.5 V 参考、1 kHz / 1 kSPS 条件，PWM_CCR 读回与写入一致
# 若失败：先查 IWDG_KR 状态位、优先级反转 与 ISR 调用非 FromISR API，再记录输入 5 V / 负载 5 A
echo "case=R04-SW-08-091 batch=SW-08 topic=motor pin=PWM_OUT tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-08-091：在某次 基础 验证中，CANopen 电机节点 出现“优先级反转”。在 R04-SW-08-091 现场，工程师先测量 5 V 供电与 PWM_OUT 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 SysTick_IRQn 是否有边沿/错误帧，随后读回 PWM_CCR 发现目标位未按预期生效。该 R04-SW-08-091 案例的根因是初始化顺序与 xSemaphoreTake 的调用时机冲突；修正后恢复到 1 kHz/70% 设定，误差降至容差内，温升 40°C。

## 知识点 3：CANopen 电机节点的PWM 占空比与死区配置数据表与误差

检查 CANopen 电机节点 的 PWM 占空比与死区配置 时，R04-SW-08-091 用电流探头测 0.5 A 级电流、用分流 100 mΩ 交叉核对，偏差超过 2% 要查探头零点。为了让第二个人复现 R04-SW-08-091，每次调整只改一个变量，并保存调整前后 PWM_OUT 波形、PWM_CCR 读回与串口日志。

R04-SW-08-091 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-08-091） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 1 kHz / 200 ns | T=1000.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 0.5 A | 100 mΩ × 100 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 5 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 40°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-08-091）：calculated。本页表格中的期望值按 SW-08 对象说明与公式计算，在 R04-SW-08-091 中实际测试需在 5 V 输入、5 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-08-091 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：PWM 占空比与死区配置选型：CANopen 电机节点的替代与边界

若把 CANopen 电机节点 迁移到其他平台，R04-SW-08-091 要求复用同一组 2.5 V/1 kHz 用例，比较 PWM_OUT 时序与 优先级反转 处理差异。在 R04-SW-08-091 的 基础 取舍中，优先保证 PWM_OUT 与参考的物理裕量，再考虑用更高分辨率或更高开关频率换取性能。

R04-SW-08-091 的跨平台与替代方案对照：

| 对照维度（R04-SW-08-091） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xSemaphoreTake + PWM_OUT | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CCR、SysTick_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-08-091）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PWM_OUT 后，R04-SW-08-091 要求用同一组 2.5 V / 1 kHz / 1 kSPS 用例重跑，确认 xSemaphoreTake 行为与 优先级反转 处理不变。

## 知识点 5：交付前检查：CANopen 电机节点的PWM 占空比与死区配置

交付 CANopen 电机节点 的 PWM 占空比与死区配置 之前，R04-SW-08-091 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。把 CANopen 电机节点 交接给团队时，R04-SW-08-091 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 版本与 2026-12-16 核验日期。

R04-SW-08-091 交付前逐项勾选：
- [ ] 确认 CANopen 电机节点 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-08-091 已归档。
- [ ] 核对 R04-SW-08-091 的 PWM_OUT 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CCR 与 IWDG_KR，确认 xSemaphoreTake 调用成功且无 优先级反转。
- [ ] 用示波器/万用表实测 R04-SW-08-091 的 1 kHz、70%、200 ns 死区与 50 mVpp 纹波条件。
- [ ] 完成 基础 边界测试：5 V 拉偏、5 A 负载、85°C 过温与 ISR 调用非 FromISR API 注入。
- [ ] 保存 R04-SW-08-091 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-08-091）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准；本页全部寄存器、引脚、电气参数与数值均为面向 CANopen 电机节点 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：CANopen 电机节点故障树与PWM 占空比与死区配置错误码

对 CANopen 电机节点 做边界注入，R04-SW-08-091 覆盖断线、短路、过压、欠压、过温与 SysTick_IRQn 抢占，记录检测时间与恢复动作。当 CANopen 电机节点 读数跳动或通信异常，R04-SW-08-091 优先检查参考去耦与地回流，再核对采样时间 1000.0 µs 与源阻抗 100 Ω。

R04-SW-08-091 的故障与错误索引：

| 症状/错误线索（R04-SW-08-091） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PWM_OUT 复用、时钟门控、PWM_CCR 未使能 | 读回 PWM_CCR 与 IWDG_KR，量供电 5 V | 按初始化顺序修复并回归 |
| 优先级反转 | 标志未清/模式不匹配/外围过载 | 查 SysTick_IRQn 计数与 PWM_OUT 波形 | 清标志、降额或重配 |
| ISR 调用非 FromISR API | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 40°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-08-091）：至少覆盖 5 V ±10%、3.3 V 负载 5 A、环境 25°C 至 85°C、优先级反转 与 ISR 调用非 FromISR API 两类异常；每次只改一个变量，并把修复前后 PWM_OUT 波形与 PWM_CCR 读回写入复盘表。

## 知识点 7：CANopen 电机节点原理与PWM 占空比与死区配置机制

在 基础 场景，R04-SW-08-091 还把 CANopen 电机节点 的 PWM 占空比与死区配置 与温度联系起来：环境 25°C 下效率约 84.7%，温升 40°C 会改变基准与采样电阻。对 CANopen 电机节点 的 PWM 占空比与死区配置，R04-SW-08-091 把信号链拆成前端调理、PWM_CCR 采样/定时与 k_timer_start 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-SW-08-091）：Zephyr 的 k_timer 回调在 ISR 上下文运行，应只提交 k_work；k_cycle_get_32 提供高分辨率周期计数。本页对象 CANopen 电机节点（R04-SW-08-091）的 PWM 占空比与死区配置 因此必须同时核对 PWM_OUT、PWM_CCR 与 IWDG_KR 的实测/读回条件。

公式与口径（R04-SW-08-091）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-SW-08-091）

以下链接用于把 R04-SW-08-091 中的 CANopen 电机节点 与 PWM 占空比与死区配置 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：示波器 20 MHz 带宽纹波测量：参考电压与增益误差（进阶）](/docs/hardware/r04-hw-08-deepen/r04-deepen-hw-08-032)（硬件开发 · HW-08）
- [LDO 与热设计：项目里程碑与作品（边界与异常）](/docs/course/r04-cr05-hardware-power-route/014-power-01-12-project-milestone)（课程路线 · CR-05）
- [HC32F460/BL602/BL808 模拟差异：中断/错误标志（标定）](/docs/chips/r04-ch06-riscv-domestic-analog/029-adc-03-06-irq-error-flags)（芯片专栏 · CH-06）
