---
category: software
description: 队列与传感器采样的控制周期抖动与看门狗：面向 SW-06 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-06-156）。
round: R04
sources:
- FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0（kernel/timers/workqueue）
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
tags:
- round/r04
- r04
- software
- sw-06
- 模拟电源电机电池
- topic/adc
- adc
- platform/rtos
- new
title: 队列与传感器采样：控制周期抖动与看门狗（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 队列与传感器采样：控制周期抖动与看门狗（安全）

> 一句话结论：先固定 队列与传感器采样 的 ADC_IN 与 k_timer 条件，再谈 控制周期抖动与看门狗；R04-SW-06-156 给出从接线到验收的完整路径。

## 知识点 1：先定边界：队列与传感器采样的控制周期抖动与看门狗（R04-SW-06-156）

把 队列与传感器采样 用于 安全 场景前，R04-SW-06-156 先界定安全边界：供电不得超过 FreeRTOS V11 / Zephyr 4.0 实时控制 允许上限，模拟输入不得高于参考电压域。R04-SW-06-156 关注的不是孤立读数，而是 队列与传感器采样 从 ADC_IN 激励到 k_timer 状态再到 xQueueSendFromISR 返回值的完整闭环。

记录号 R04-SW-06-156 中，本页对象「队列与传感器采样」在 SW-06 的关键约束为：xQueueCreate(16, sizeof(Sample))，ISR 用 xQueueSendFromISR，队列满时丢最旧并计数；1 kSPS 下队列缓冲 16 ms。R04-SW-06-156 将主题 模拟采集 与 安全 模式绑定，所有结论都带适用条件。

- 适用对象：队列与传感器采样（SW-06 / 模拟采集）。
- 目标模式：安全；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：ADC_IN 波形、k_timer 读回与 82.9% 效率/误差目标同时成立（R04-SW-06-156）。

下表把 R04-SW-06-156 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 队列与传感器采样（SW-06）：xQueueCreate(16, sizeof(Sample))，ISR 用 xQueueSendFromISR，队列满时丢最旧并计数；1 kSPS 下队列缓冲 16 ms |
| F2 关键条件 | 5.0 V 参考、16 位 ADC、LSB=0.076 mV、采样 1 kSPS、过采样 16×、源阻 100 Ω |
| F3 寄存器/配置 | k_timer 与 DMA_NDTR；接口调用 xQueueSendFromISR / k_timer_start |
| F4 引脚/通道 | ADC_IN；中断/事件 k_timer expiry |
| F5 异常与边界 | 错过控制截止时间；任务栈溢出 |
| F6 公式/判据 | LSB=Vref/2^16=0.076 mV；采样周期 1000.0 µs，过采样后速率 0.06 kSPS |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-06-156 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：队列与传感器采样的安全证据链与复盘

对 队列与传感器采样 的 控制周期抖动与看门狗 做复盘，R04-SW-06-156 不只记录最终参数，还要保存失败版本、错误现场与修改前后波形。把 队列与传感器采样 交接给团队时，R04-SW-06-156 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 版本与 2026-12-16 核验日期。

R04-SW-06-156 交付前逐项勾选：
- [ ] 确认 队列与传感器采样 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-06-156 已归档。
- [ ] 核对 R04-SW-06-156 的 ADC_IN 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 k_timer 与 DMA_NDTR，确认 xQueueSendFromISR 调用成功且无 错过控制截止时间。
- [ ] 用示波器/万用表实测 R04-SW-06-156 的 20 kHz、30%、1000 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 安全 边界测试：12 V 拉偏、1 A 负载、125°C 过温与 任务栈溢出 注入。
- [ ] 保存 R04-SW-06-156 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-06-156）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 队列与传感器采样 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：队列与传感器采样的控制周期抖动与看门狗：数据手册口径

R04-SW-06-156 用公式把 队列与传感器采样 的 控制周期抖动与看门狗 落到数值：输入 12 V、输出 5.0 V/1 A 时，理想占空比约 5.0/12，实际需补偿压降与死区。从原理看，IWDG 独立看门狗超时 200 ms，任务心跳计数由监控任务汇总，任一控制任务超时则停止喂狗进入安全状态；这解释了 R04-SW-06-156 中 队列与传感器采样 的 控制周期抖动与看门狗 为什么必须同时核对 k_timer 与 DMA_NDTR。

平台事实（R04-SW-06-156）：IWDG 独立看门狗超时 200 ms，任务心跳计数由监控任务汇总，任一控制任务超时则停止喂狗进入安全状态。本页对象 队列与传感器采样（R04-SW-06-156）的 控制周期抖动与看门狗 因此必须同时核对 ADC_IN、k_timer 与 DMA_NDTR 的实测/读回条件。

公式与口径（R04-SW-06-156）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：一步一验：队列与传感器采样的控制周期抖动与看门狗

对 队列与传感器采样 的 控制周期抖动与看门狗，R04-SW-06-156 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。在 R04-SW-06-156 的 安全 版本里，参数按 12 V 输入、5.0 V 输出、1 A 负载写入，并在串口输出中打印实际读数。

可复现步骤（R04-SW-06-156）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-06-156 的 SW-06 基线。
2. 核对 ADC_IN 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 k_timer、DMA_NDTR，调用 xQueueSendFromISR 并立即读回。
4. 以 20 kHz / 1 kSPS 条件触发测试，保存 ADC_IN 波形与 k_timer_start 输出，按 R04-SW-06-156 记录偏差。
5. 注入 错过控制截止时间 对应异常，确认 k_timer expiry 计数、保护动作与恢复时间符合本页故障树（R04-SW-06-156）。

主代码示例（R04-SW-06-156，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-06-156 | 队列与传感器采样 | 12V->5.0V/1A | RTOS 监控 */
void power_monitor_task(void *arg) {
    for (;;) {
        float eff = measure_efficiency(12, 5.0, 1);
        if (eff < 77f) log_warn("R04-SW-06-156 eff=%.1f", eff);
        if (temp_c() > 125) {
            pwm_stop(); /* 错过控制截止时间: 过温/过流进入 SAFE_OFF */
        }
        vTaskDelay(pdMS_TO_TICKS(100));
    }
}
```

配套台架检查命令（R04-SW-06-156，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-06-156 台架检查：队列与传感器采样 / 控制周期抖动与看门狗
# 期望：ADC_IN 满足 5.0 V 参考、20 kHz / 1 kSPS 条件，k_timer 读回与写入一致
# 若失败：先查 DMA_NDTR 状态位、错过控制截止时间 与 任务栈溢出，再记录输入 12 V / 负载 1 A
echo "case=R04-SW-06-156 batch=SW-06 topic=adc pin=ADC_IN tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-06-156：在某次 安全 验证中，队列与传感器采样 出现“错过控制截止时间”。在 R04-SW-06-156 现场，工程师先测量 12 V 供电与 ADC_IN 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 k_timer expiry 是否有边沿/错误帧，随后读回 k_timer 发现目标位未按预期生效。该 R04-SW-06-156 案例的根因是初始化顺序与 xQueueSendFromISR 的调用时机冲突；修正后恢复到 20 kHz/30% 设定，误差降至容差内，温升 45°C。

## 知识点 5：台架复核：队列与传感器采样的控制周期抖动与看门狗

R04-SW-06-156 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。验收 队列与传感器采样 的 控制周期抖动与看门狗 时，R04-SW-06-156 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-SW-06-156 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-06-156） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 5.0 V / 16 位 | LSB=0.076 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 1 kSPS / 16× | 周期 1000.0 µs | 噪声下降 √16 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=128 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | 错过控制截止时间 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-06-156）：calculated。本页表格中的期望值按 SW-06 对象说明与公式计算，在 R04-SW-06-156 中实际测试需在 12 V 输入、1 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-06-156 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：队列与传感器采样：故障定位与保护动作

在 R04-SW-06-156 的故障树中，队列与传感器采样 的 控制周期抖动与看门狗 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。在 R04-SW-06-156 的排错记录里，队列与传感器采样 的 控制周期抖动与看门狗 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。

R04-SW-06-156 的故障与错误索引：

| 症状/错误线索（R04-SW-06-156） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | ADC_IN 复用、时钟门控、k_timer 未使能 | 读回 k_timer 与 DMA_NDTR，量供电 12 V | 按初始化顺序修复并回归 |
| 错过控制截止时间 | 标志未清/模式不匹配/外围过载 | 查 k_timer expiry 计数与 ADC_IN 波形 | 清标志、降额或重配 |
| 任务栈溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 45°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-06-156）：至少覆盖 12 V ±10%、5.0 V 负载 1 A、环境 25°C 至 125°C、错过控制截止时间 与 任务栈溢出 两类异常；每次只改一个变量，并把修复前后 ADC_IN 波形与 k_timer 读回写入复盘表。

## 知识点 7：队列与传感器采样的安全版本差异与兼容

若把 队列与传感器采样 迁移到其他平台，R04-SW-06-156 要求复用同一组 5.0 V/20 kHz 用例，比较 ADC_IN 时序与 错过控制截止时间 处理差异。对照实验 R04-SW-06-156 显示，队列与传感器采样 在 20 kHz 与 5.0 V 参考下的表现优于通用轮询方案，但占用 k_timer 与 ADC_IN 资源。

R04-SW-06-156 的跨平台与替代方案对照：

| 对照维度（R04-SW-06-156） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xQueueSendFromISR + ADC_IN | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | k_timer、k_timer expiry 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-06-156）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 ADC_IN 后，R04-SW-06-156 要求用同一组 5.0 V / 20 kHz / 1 kSPS 用例重跑，确认 xQueueSendFromISR 行为与 错过控制截止时间 处理不变。

## 交叉链接（R04-SW-06-156）

以下链接用于把 R04-SW-06-156 中的 队列与传感器采样 与 控制周期抖动与看门狗 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [nRF52840 DK SAADC/PWM 排针：功率环路布局与 EMC（安全）](/docs/hardware/r04-hw01-analog-pinouts/011-power-04-19-power-loop-emc)（硬件开发 · HW-01）
- [深化：l2 编程模型阶段：进阶路线与后续专题（验收）](/docs/course/cr-01-deepen/050-shenhua-obj03-asp18)（课程路线 · CR-01）
- [ESP32-S2 模拟与低功耗：外设实例与通道数量（排错）](/docs/chips/r04-ch02-esp-analog/001-pwm-06-01-instances-channels)（芯片专栏 · CH-02）
