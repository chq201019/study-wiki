---
category: software
description: 过流/过温保护上报的标定、线性化与温漂补偿：面向 SW-08 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准
- FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0（kernel/timers/workqueue）
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- software
- sw-08
- 模拟电源电机电池
- topic/pwm
- pwm
- topic/adc
- adc
- platform/rtos
- new
title: 过流/过温保护上报：标定、线性化与温漂补偿（清单）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 过流/过温保护上报：标定、线性化与温漂补偿（清单）

> 主题记录：SW-08 的过流/过温保护上报在标定、线性化与温漂补偿上涉及 PWM 与定时，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：标定、线性化与温漂补偿落点：过流/过温保护上报判定口径

 关注的不是孤立读数，而是过流/过温保护上报从 TP1/ISR_TOGGLE 激励到 PWM_CCR 状态再到 k_timer_start 返回值的完整闭环。将过流/过温保护上报的标定、线性化与温漂补偿放回模拟/电源/电机/电池专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号中，本页对象「过流/过温保护上报」在 SW-08 的关键约束为：过流 5 A 持续 2 ms 或温度 85°C 触发 FAULT，关 PWM 并经 CAN/MQTT 上报时间戳与峰值；恢复需温度 ＜70°C 且人工复位。将主题 PWM 与定时与清单模式绑定，所有结论都带适用条件。

- 适用对象：过流/过温保护上报（SW-08 / PWM 与定时）。
- 目标模式：清单；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：TP1/ISR_TOGGLE 波形、PWM_CCR 读回与 89.8% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 过流/过温保护上报（SW-08）：过流 5 A 持续 2 ms 或温度 85°C 触发 FAULT，关 PWM 并经 CAN/MQTT 上报时间戳与峰值；恢复需温度 ＜70°C 且人工复位 |
| F2 关键条件 | 1 kHz PWM、占空比 40%、死区 800 ns、定时器时钟 5.0 V 逻辑电平 |
| F3 寄存器/配置 | PWM_CCR 与 k_timer；接口调用 k_timer_start / xSemaphoreTake |
| F4 引脚/通道 | TP1/ISR_TOGGLE；中断/事件 PendSV_IRQn |
| F5 异常与边界 | 互斥锁死锁；tick 丢失 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 400.0 µs，死区占比 0.08% |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IE；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：过流/过温保护上报的清单证据链与复盘

对过流/过温保护上报的标定、线性化与温漂补偿做复盘，不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。面向后续维护，在文档中写明 PWM_CCR 的敏感位、TP1/ISR_TOGGLE 的复用冲突与互斥锁死锁的恢复步骤，避免误改。

 交付前逐项勾选：
- [ ] 确认过流/过温保护上报型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号已归档。
- [ ] 核对的 TP1/ISR_TOGGLE 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CCR 与 k_timer，确认 k_timer_start 调用成功且无互斥锁死锁。
- [ ] 用示波器/万用表实测的 1 kHz、40%、800 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成清单边界测试：12 V 拉偏、3 A 负载、100°C 过温与 tick 丢失注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准；本页全部寄存器、引脚、电气参数与数值均为面向过流/过温保护上报的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：过流/过温保护上报接线、配置与代码

在的清单版本里，参数按 12 V 输入、3.3 V 输出、3 A 负载写入，并在串口输出中打印实际读数。接线前在中用万用表确认 12 V 电源极性、共地与 TP1/ISR_TOGGLE 无短路，再上电执行 k_timer_start 初始化。

可复现步骤：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录的 SW-08 基线。
2. 核对 TP1/ISR_TOGGLE 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CCR、k_timer，调用 k_timer_start 并立即读回。
4. 以 1 kHz / 1 kSPS 条件触发测试，保存 TP1/ISR_TOGGLE 波形与 xSemaphoreTake 输出，按记录偏差。
5. 注入互斥锁死锁对应异常，确认 PendSV_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | 过流/过温保护上报 | 1 kHz control task | 1 kHz PWM */
void control_task(void *arg) {
    TickType_t last = xTaskGetTickCount();
    const TickType_t period = pdMS_TO_TICKS(1);
    for (;;) {
        float rpm = encoder_rpm(100 * 4);
        float duty = pid_update(&pid, 1000.0f, rpm);
        pwm_set_duty(duty); /* 40% nominal, dead 800 ns */
        if (fault_latched()) { pwm_stop(); log_fault("", "互斥锁死锁"); }
        vTaskDelayUntil(&last, period);
    }
}
/* 周期抖动目标 <= 2 us，PWM_CCR / k_timer 由 ISR 置标志 */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：过流/过温保护上报 / 标定、线性化与温漂补偿
# 期望：TP1/ISR_TOGGLE 满足 5.0 V 参考、1 kHz / 1 kSPS 条件，PWM_CCR 读回与写入一致
# 若失败：先查 k_timer 状态位、互斥锁死锁 与 tick 丢失，再记录输入 12 V / 负载 3 A
echo "case= batch=SW-08 topic=pwm pin=TP1/ISR_TOGGLE tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录：在某次清单验证中，过流/过温保护上报出现“互斥锁死锁”。在现场，工程师先测量 12 V 供电与 TP1/ISR_TOGGLE 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪观察 PendSV_IRQn 是否有边沿/错误帧，随后读回 PWM_CCR 发现目标位未按预期生效。该案例的根因是初始化顺序与 k_timer_start 的调用时机冲突；修正后恢复到 1 kHz/40% 设定，误差降至容差内，温升 22°C。

## 知识点 4：台架复核：过流/过温保护上报的标定、线性化与温漂补偿

对过流/过温保护上报的效率测试，以 η=Pout/Pin 计算：输入 12 V、输出 3.3 V/3 A 时，目标效率不低于 89.8%。在的台架记录中，过流/过温保护上报的标定、线性化与温漂补偿同时用万用表与示波器交叉验证，避免探头地环路或量程设置造成假象。

 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 40% | 高电平 400.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 800 ns | 占周期 0.01% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | TP1/ISR_TOGGLE | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | 互斥锁死锁 | k_timer 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明：calculated。本页表格中的期望值按 SW-08 对象说明与公式计算，在中实际测试需在 12 V 输入、3 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 5：过流/过温保护上报与相邻方案的对照

版本对照提醒：过流/过温保护上报涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。与纯软件滤波相比，指出过流/过温保护上报的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 1000.0 µs 采样窗口与 DMA 带宽。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + k_timer_start + TP1/ISR_TOGGLE | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CCR、PendSV_IRQn 与 xSemaphoreTake 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 TP1/ISR_TOGGLE 后，要求用同一组 5.0 V / 1 kHz / 1 kSPS 用例重跑，确认 k_timer_start 行为与互斥锁死锁处理不变。

## 知识点 6：公式与事实：过流/过温保护上报的标定、线性化与温漂补偿

对过流/过温保护上报的标定、线性化与温漂补偿，把信号链拆成前端调理、PWM_CCR 采样/定时与 xSemaphoreTake 数据处理三段，任何一段饱和都会让后级失真。给出的过流/过温保护上报关键参数是：5.0 V 参考、10 位分辨率、LSB 约 4.888 mV，采样/控制节奏按 1 kSPS 与 1 kHz 核算。

平台事实：1 kHz 控制环用 vTaskDelayUntil 或硬件定时器触发，周期抖动应控制在 ±2% 内，ISR 只置标志不做重计算。本页对象过流/过温保护上报的标定、线性化与温漂补偿因此必须同时核对 TP1/ISR_TOGGLE、PWM_CCR 与 k_timer 的实测/读回条件。

公式与口径：PWM 与定时的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：异常定位：过流/过温保护上报的互斥锁死锁

排查过流/过温保护上报的标定、线性化与温漂补偿时，首先核对互斥锁死锁与 tick 丢失的出现条件，而不是直接更换芯片或模块。若过流/过温保护上报的标定、线性化与温漂补偿只在带载时失败，会对比空载与 3 A 负载的 PWM_CCR 读回、波形和温升差异。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | TP1/ISR_TOGGLE 复用、时钟门控、PWM_CCR 未使能 | 读回 PWM_CCR 与 k_timer，量供电 12 V | 按初始化顺序修复并回归 |
| 互斥锁死锁 | 标志未清/模式不匹配/外围过载 | 查 PendSV_IRQn 计数与 TP1/ISR_TOGGLE 波形 | 清标志、降额或重配 |
| tick 丢失 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 22°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 12 V ±10%、3.3 V 负载 3 A、环境 25°C 至 100°C、互斥锁死锁与 tick 丢失两类异常；每次只改一个变量，并把修复前后 TP1/ISR_TOGGLE 波形与 PWM_CCR 读回写入复盘表。

## 交叉链接

以下链接用于把中的过流/过温保护上报与标定、线性化与温漂补偿放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [12 V 电源树与多路上电时序：采样率、带宽与混叠（热设计）](/docs/hardware/r04-hw02-power-topologies/148-power-07-05-sampling-alias)（硬件开发 · HW-02）
- [功率环路与 PCB 布局：分步实验与接线（低功耗）](/docs/course/r04-cr05-hardware-power-route/058-power-03-05-lab-wiring)（课程路线 · CR-05）
- [ESP32-C2/C5/C61/P4 模拟对比：电源域与低功耗（对照）](/docs/chips/r04-ch-02-deepen/r04-deepen-ch-02-020)（芯片专栏 · CH-02）

---

**上一篇**：[安全限值与权限：寄存器与 HAL 双实现](./076-adc-09-01-reg-hal.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[安全限值与权限：跨平台移植与抽象层（低功耗）](./078-adc-09-19-porting-abstraction.md)
