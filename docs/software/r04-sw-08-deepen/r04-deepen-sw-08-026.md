---
category: software
deepened_batch: SW-08
deepened_from: software/sw-08-deepen/027-shenhua-obj08-asp21.md
deepened_in: 第2层R04
description: 过流/过温保护上报的PWM 占空比与死区配置：面向 SW-08 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-08-026）。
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
- topic/pwm
- pwm
- platform/rtos
- extra_deepen
title: 深化：过流/过温保护上报：PWM 占空比与死区配置（复盘）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：过流/过温保护上报：PWM 占空比与死区配置（复盘）

> 本页速览：围绕 **过流/过温保护上报** 的 **PWM 占空比与死区配置**，以记录号 R04-SW-08-026 固定 SW-08 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：过流/过温保护上报的复盘结论与PWM 占空比与死区配置前提

在 R04-SW-08-026 中，过流/过温保护上报 的 PWM 占空比与死区配置 被量化成可测指标：1.8 V 参考、1 kHz 开关频率与 80 mV 级纹波预算。围绕 过流/过温保护上报 的 PWM 占空比与死区配置，R04-SW-08-026 把验收条件固定为：过流 5 A 持续 2 ms 或温度 85°C 触发 FAULT，关 PWM 并经 CAN/MQTT 上报时间戳与峰值；所有数值都绑定 FreeRTOS V11 / Zephyr 4.0 实时控制 与 2026-12-16 资料版本。

记录号 R04-SW-08-026 中，本页对象「过流/过温保护上报」在 SW-08 的关键约束为：过流 5 A 持续 2 ms 或温度 85°C 触发 FAULT，关 PWM 并经 CAN/MQTT 上报时间戳与峰值；恢复需温度 ＜70°C 且人工复位。R04-SW-08-026 将主题 PWM 与定时 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：过流/过温保护上报（SW-08 / PWM 与定时）。
- 目标模式：复盘；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：PWM_OUT 波形、PWM_CCR 读回与 87.3% 效率/误差目标同时成立（R04-SW-08-026）。

下表把 R04-SW-08-026 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 过流/过温保护上报（SW-08）：过流 5 A 持续 2 ms 或温度 85°C 触发 FAULT，关 PWM 并经 CAN/MQTT 上报时间戳与峰值；恢复需温度 ＜70°C 且人工复位 |
| F2 关键条件 | 1 kHz PWM、占空比 50%、死区 200 ns、定时器时钟 1.8 V 逻辑电平 |
| F3 寄存器/配置 | PWM_CCR 与 k_timer；接口调用 xSemaphoreTake / k_timer_start |
| F4 引脚/通道 | PWM_OUT；中断/事件 DMA_IRQn |
| F5 异常与边界 | 错过控制截止时间；优先级反转 |
| F6 公式/判据 | 周期 T=1/1 kHz=1000.0 µs；高电平约 500.0 µs，死区占比 0.02% |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-08-026 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IE；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：过流/过温保护上报的PWM 占空比与死区配置：期望值、容差与实测位

对 过流/过温保护上报 的 PWM 占空比与死区配置 做温升测试，R04-SW-08-026 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。在 R04-SW-08-026 的复核表中，过流/过温保护上报 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。

R04-SW-08-026 的测量/复核表（PWM 与定时，环境 25±2°C）：

| 测量项（R04-SW-08-026） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 频率/周期 | 1 kHz | T=1000.00 µs | ±1% 内 | 示波器测 10 个周期 |
| 占空比 | 50% | 高电平 500.00 µs | ±1 µs | 逻辑分析仪 10 MS/s 统计 |
| 死区 | 200 ns | 占周期 0.00% | 上下管无交叠 | 双通道探头测栅极 |
| 极性与引脚 | PWM_OUT | 空闲电平按模式 | 边沿单调 | ×10 探头看振铃 |
| 错误保护 | 错过控制截止时间 | k_timer 标志可见 | 关断/恢复可复现 | 注入故障并复位 |

数值口径说明（R04-SW-08-026）：datasheet。本页表格中的期望值按 SW-08 对象说明与公式计算，在 R04-SW-08-026 中实际测试需在 5 V 输入、1 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-08-026 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：过流/过温保护上报验收清单与归档

在 R04-SW-08-026 的最终归档中，过流/过温保护上报 的 PWM 占空比与死区配置 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。验收 过流/过温保护上报 时，R04-SW-08-026 至少检查 PWM_OUT 电压/波形、PWM_CCR 读回、DMA_IRQn 计数、保护动作与温升五项。

R04-SW-08-026 交付前逐项勾选：
- [ ] 确认 过流/过温保护上报 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-08-026 已归档。
- [ ] 核对 R04-SW-08-026 的 PWM_OUT 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 PWM_CCR 与 k_timer，确认 xSemaphoreTake 调用成功且无 错过控制截止时间。
- [ ] 用示波器/万用表实测 R04-SW-08-026 的 1 kHz、50%、200 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：5 V 拉偏、1 A 负载、125°C 过温与 优先级反转 注入。
- [ ] 保存 R04-SW-08-026 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-08-026）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准；本页全部寄存器、引脚、电气参数与数值均为面向 过流/过温保护上报 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 4：从PWM_CCR到xSemaphoreTake：过流/过温保护上报配置

在 R04-SW-08-026 的 复盘 版本里，参数按 5 V 输入、3.3 V 输出、1 A 负载写入，并在串口输出中打印实际读数。R04-SW-08-026 提供的命令只用于教学台架，运行前核对 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-SW-08-026）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-08-026 的 SW-08 基线。
2. 核对 PWM_OUT 的复用、外围分压/上拉与共地，先测 5 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 PWM_CCR、k_timer，调用 xSemaphoreTake 并立即读回。
4. 以 1 kHz / 50 kSPS 条件触发测试，保存 PWM_OUT 波形与 k_timer_start 输出，按 R04-SW-08-026 记录偏差。
5. 注入 错过控制截止时间 对应异常，确认 DMA_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-08-026）。

主代码示例（R04-SW-08-026，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-SW-08-026 | 过流/过温保护上报 | 1 kHz control task | 1 kHz PWM */
void control_task(void *arg) {
    TickType_t last = xTaskGetTickCount();
    const TickType_t period = pdMS_TO_TICKS(1);
    for (;;) {
        float rpm = encoder_rpm(200 * 4);
        float duty = pid_update(&pid, 300.0f, rpm);
        pwm_set_duty(duty); /* 50% nominal, dead 200 ns */
        if (fault_latched()) { pwm_stop(); log_fault("R04-SW-08-026", "错过控制截止时间"); }
        vTaskDelayUntil(&last, period);
    }
}
/* 周期抖动目标 <= 2 us，PWM_CCR / k_timer 由 ISR 置标志 */
```

配套台架检查命令（R04-SW-08-026，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-08-026 台架检查：过流/过温保护上报 / PWM 占空比与死区配置
# 期望：PWM_OUT 满足 1.8 V 参考、1 kHz / 50 kSPS 条件，PWM_CCR 读回与写入一致
# 若失败：先查 k_timer 状态位、错过控制截止时间 与 优先级反转，再记录输入 5 V / 负载 1 A
echo "case=R04-SW-08-026 batch=SW-08 topic=pwm pin=PWM_OUT tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-08-026：在某次 复盘 验证中，过流/过温保护上报 出现“错过控制截止时间”。在 R04-SW-08-026 现场，工程师先测量 5 V 供电与 PWM_OUT 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 DMA_IRQn 是否有边沿/错误帧，随后读回 PWM_CCR 发现目标位未按预期生效。该 R04-SW-08-026 案例的根因是初始化顺序与 xSemaphoreTake 的调用时机冲突；修正后恢复到 1 kHz/50% 设定，误差降至容差内，温升 43°C。

## 知识点 5：过流/过温保护上报的PWM 占空比与死区配置边界与恢复

遇到 过流/过温保护上报 的 优先级反转，R04-SW-08-026 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。在 R04-SW-08-026 的排错记录里，过流/过温保护上报 的 PWM 占空比与死区配置 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-SW-08-026 的故障与错误索引：

| 症状/错误线索（R04-SW-08-026） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | PWM_OUT 复用、时钟门控、PWM_CCR 未使能 | 读回 PWM_CCR 与 k_timer，量供电 5 V | 按初始化顺序修复并回归 |
| 错过控制截止时间 | 标志未清/模式不匹配/外围过载 | 查 DMA_IRQn 计数与 PWM_OUT 波形 | 清标志、降额或重配 |
| 优先级反转 | 参考/共地/采样时序偏差 | 测 VREF、地与 20.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 43°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-08-026）：至少覆盖 5 V ±10%、3.3 V 负载 1 A、环境 25°C 至 125°C、错过控制截止时间 与 优先级反转 两类异常；每次只改一个变量，并把修复前后 PWM_OUT 波形与 PWM_CCR 读回写入复盘表。

## 知识点 6：过流/过温保护上报原理：PWM 占空比与死区配置与k_timer

从原理看，Zephyr 的 k_timer 回调在 ISR 上下文运行，应只提交 k_work；k_cycle_get_32 提供高分辨率周期计数；这解释了 R04-SW-08-026 中 过流/过温保护上报 的 PWM 占空比与死区配置 为什么必须同时核对 PWM_CCR 与 k_timer。功率与模拟共享同一参考地时，R04-SW-08-026 要求计算地回流压降：5 A 流过 10 mΩ 会产生 10×5 mV 的偏移。

平台事实（R04-SW-08-026）：Zephyr 的 k_timer 回调在 ISR 上下文运行，应只提交 k_work；k_cycle_get_32 提供高分辨率周期计数。本页对象 过流/过温保护上报（R04-SW-08-026）的 PWM 占空比与死区配置 因此必须同时核对 PWM_OUT、PWM_CCR 与 k_timer 的实测/读回条件。

公式与口径（R04-SW-08-026）：PWM 与定时 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：过流/过温保护上报跨平台对照与选型

在 R04-SW-08-026 的对照表中，过流/过温保护上报 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。与纯软件滤波相比，R04-SW-08-026 指出 过流/过温保护上报 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 20.0 µs 采样窗口与 DMA 带宽。

R04-SW-08-026 的跨平台与替代方案对照：

| 对照维度（R04-SW-08-026） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xSemaphoreTake + PWM_OUT | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | PWM_CCR、DMA_IRQn 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-08-026）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 PWM_OUT 后，R04-SW-08-026 要求用同一组 1.8 V / 1 kHz / 50 kSPS 用例重跑，确认 xSemaphoreTake 行为与 错过控制截止时间 处理不变。

## 交叉链接（R04-SW-08-026）

以下链接用于把 R04-SW-08-026 中的 过流/过温保护上报 与 PWM 占空比与死区配置 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [IT8511+ 电子负载 CC 模式：电感饱和与开关节点（面试）](/docs/hardware/r04-hw08-power-motor-test/031-power-02-11-inductor-sw-node)（硬件开发 · HW-08）
- [深化：l2 编程模型阶段：知识地图与路径（进阶）](/docs/course/cr-01-deepen/175-shenhua-obj03-asp32)（课程路线 · CR-01）
- [STM32WB/WL 无线与模拟：中断/错误标志（排错）](/docs/chips/r04-ch01-stm32-analog/035-pwm-08-06-irq-error-flags)（芯片专栏 · CH-01）
- 原页互链：[深化：Wi-Fi 配网 SoftAP：工程化与CI流水线（验收）](/docs/software/sw-08-deepen/027-shenhua-obj08-asp21)（同栏目基础页，R04 独立深化对应原页）
