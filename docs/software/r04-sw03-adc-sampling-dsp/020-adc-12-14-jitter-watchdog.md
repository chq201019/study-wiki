---
category: software
description: ADC 线性与噪声测试的控制周期抖动与看门狗：面向 SW-03 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-03-067）。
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
- topic/adc
- adc
- platform/rtos
- new
title: ADC 线性与噪声测试：控制周期抖动与看门狗（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ADC 线性与噪声测试：控制周期抖动与看门狗（排错）

> 主题记录 R04-SW-03-067：SW-03 的 ADC 线性与噪声测试 在 控制周期抖动与看门狗 上涉及 模拟采集，本文把公式、代码、实测卡与错误码放在同一页。

## 知识点 1：ADC 线性与噪声测试的控制周期抖动与看门狗：排错适用条件

在 R04-SW-03-067 中，ADC 线性与噪声测试 的 控制周期抖动与看门狗 被量化成可测指标：3.3 V 参考、5 kHz 开关频率与 10 mV 级纹波预算。把 ADC 线性与噪声测试 用于 排错 场景前，R04-SW-03-067 先界定安全边界：供电不得超过 FreeRTOS V11 / Zephyr 4.0 实时控制 允许上限，模拟输入不得高于参考电压域。

记录号 R04-SW-03-067 中，本页对象「ADC 线性与噪声测试」在 SW-03 的关键约束为：输入 0.5/1.5/2.5 V，记录 1000 点均值与标准差；要求 INL＜±2 LSB、噪声有效值 ＜1.5 LSB，直方图测 DNL＜±1 LSB。R04-SW-03-067 将主题 模拟采集 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：ADC 线性与噪声测试（SW-03 / 模拟采集）。
- 目标模式：排错；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：ADC_IN 波形、k_timer 读回与 87.2% 效率/误差目标同时成立（R04-SW-03-067）。

下表把 R04-SW-03-067 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ADC 线性与噪声测试（SW-03）：输入 0.5/1.5/2.5 V，记录 1000 点均值与标准差；要求 INL＜±2 LSB、噪声有效值 ＜1.5 LSB，直方图测 DNL＜±1 LSB |
| F2 关键条件 | 3.3 V 参考、10 位 ADC、LSB=3.226 mV、采样 2 kSPS、过采样 1×、源阻 100 Ω |
| F3 寄存器/配置 | k_timer 与 DMA_NDTR；接口调用 xQueueSendFromISR / k_timer_start |
| F4 引脚/通道 | ADC_IN；中断/事件 k_timer expiry |
| F5 异常与边界 | 错过控制截止时间；任务栈溢出 |
| F6 公式/判据 | LSB=Vref/2^10=3.226 mV；采样周期 500.0 µs，过采样后速率 2.0 kSPS |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-03-067 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：ADC 线性与噪声测试常见失败模式与任务栈溢出

在 R04-SW-03-067 的排错记录里，ADC 线性与噪声测试 的 控制周期抖动与看门狗 最终多定位到配置顺序、外部上拉/分压或仪器接地，而非算法本身。处理 ADC 线性与噪声测试 的 控制周期抖动与看门狗 故障时，R04-SW-03-067 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-SW-03-067 的故障与错误索引：

| 症状/错误线索（R04-SW-03-067） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | ADC_IN 复用、时钟门控、k_timer 未使能 | 读回 k_timer 与 DMA_NDTR，量供电 9 V | 按初始化顺序修复并回归 |
| 错过控制截止时间 | 标志未清/模式不匹配/外围过载 | 查 k_timer expiry 计数与 ADC_IN 波形 | 清标志、降额或重配 |
| 任务栈溢出 | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 29°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-03-067）：至少覆盖 9 V ±10%、5.0 V 负载 0.5 A、环境 25°C 至 100°C、错过控制截止时间 与 任务栈溢出 两类异常；每次只改一个变量，并把修复前后 ADC_IN 波形与 k_timer 读回写入复盘表。

## 知识点 3：公式与事实：ADC 线性与噪声测试的控制周期抖动与看门狗

在 排错 场景，R04-SW-03-067 还把 ADC 线性与噪声测试 的 控制周期抖动与看门狗 与温度联系起来：环境 25°C 下效率约 87.2%，温升 29°C 会改变基准与采样电阻。R04-SW-03-067 给出的 ADC 线性与噪声测试 关键参数是：3.3 V 参考、10 位分辨率、LSB 约 3.226 mV，采样/控制节奏按 2 kSPS 与 5 kHz 核算。

平台事实（R04-SW-03-067）：xQueueSendFromISR/xTaskNotifyFromISR 是中断安全 API，退出前按需 portYIELD_FROM_ISR 触发上下文切换。本页对象 ADC 线性与噪声测试（R04-SW-03-067）的 控制周期抖动与看门狗 因此必须同时核对 ADC_IN、k_timer 与 DMA_NDTR 的实测/读回条件。

公式与口径（R04-SW-03-067）：模拟采集 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 4：代码路径：ADC 线性与噪声测试的控制周期抖动与看门狗

下面代码块给出 ADC 线性与噪声测试 在 FreeRTOS V11 / Zephyr 4.0 实时控制 上的最小实现骨架，R04-SW-03-067 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。R04-SW-03-067 提供的命令只用于教学台架，运行前核对 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。

可复现步骤（R04-SW-03-067）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-03-067 的 SW-03 基线。
2. 核对 ADC_IN 的复用、外围分压/上拉与共地，先测 9 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 k_timer、DMA_NDTR，调用 xQueueSendFromISR 并立即读回。
4. 以 5 kHz / 2 kSPS 条件触发测试，保存 ADC_IN 波形与 k_timer_start 输出，按 R04-SW-03-067 记录偏差。
5. 注入 错过控制截止时间 对应异常，确认 k_timer expiry 计数、保护动作与恢复时间符合本页故障树（R04-SW-03-067）。

主代码示例（R04-SW-03-067，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-03-067 | ADC 线性与噪声测试 | 9V->5.0V/0.5A | RTOS 监控 */
void power_monitor_task(void *arg) {
    for (;;) {
        float eff = measure_efficiency(9, 5.0, 0.5);
        if (eff < 82f) log_warn("R04-SW-03-067 eff=%.1f", eff);
        if (temp_c() > 100) {
            pwm_stop(); /* 错过控制截止时间: 过温/过流进入 SAFE_OFF */
        }
        vTaskDelay(pdMS_TO_TICKS(100));
    }
}
```

配套台架检查命令（R04-SW-03-067，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-03-067 台架检查：ADC 线性与噪声测试 / 控制周期抖动与看门狗
# 期望：ADC_IN 满足 3.3 V 参考、5 kHz / 2 kSPS 条件，k_timer 读回与写入一致
# 若失败：先查 DMA_NDTR 状态位、错过控制截止时间 与 任务栈溢出，再记录输入 9 V / 负载 0.5 A
echo "case=R04-SW-03-067 batch=SW-03 topic=adc pin=ADC_IN tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-03-067：在某次 排错 验证中，ADC 线性与噪声测试 出现“错过控制截止时间”。在 R04-SW-03-067 现场，工程师先测量 9 V 供电与 ADC_IN 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 k_timer expiry 是否有边沿/错误帧，随后读回 k_timer 发现目标位未按预期生效。该 R04-SW-03-067 案例的根因是初始化顺序与 xQueueSendFromISR 的调用时机冲突；修正后恢复到 5 kHz/50% 设定，误差降至容差内，温升 29°C。

## 知识点 5：测量记录：控制周期抖动与看门狗在ADC 线性与噪声测试上的表现

为了让第二个人复现 R04-SW-03-067，每次调整只改一个变量，并保存调整前后 ADC_IN 波形、k_timer 读回与串口日志。在 R04-SW-03-067 中，ADC 线性与噪声测试 的测量条件固定为环境 25±2°C、相对湿度 45±5%，被测量与仪器预热 10 分钟后再读数。

R04-SW-03-067 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-03-067） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 10 位 | LSB=3.226 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 2 kSPS / 1× | 周期 500.0 µs | 噪声下降 √1 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=100 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | 错过控制截止时间 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-03-067）：calculated。本页表格中的期望值按 SW-03 对象说明与公式计算，在 R04-SW-03-067 中实际测试需在 9 V 输入、0.5 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-03-067 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：ADC 线性与噪声测试的排错版本差异与兼容

在 R04-SW-03-067 中比较 ADC 线性与噪声测试 的两种实现：硬件外设抖动小但资源固定，软件模拟灵活但受中断延迟与 2 µs 级抖动影响。在 R04-SW-03-067 的对照表中，ADC 线性与噪声测试 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-SW-03-067 的跨平台与替代方案对照：

| 对照维度（R04-SW-03-067） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xQueueSendFromISR + ADC_IN | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | k_timer、k_timer expiry 与 k_timer_start 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-03-067）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 ADC_IN 后，R04-SW-03-067 要求用同一组 3.3 V / 5 kHz / 2 kSPS 用例重跑，确认 xQueueSendFromISR 行为与 错过控制截止时间 处理不变。

## 知识点 7：验收与来源：ADC 线性与噪声测试的控制周期抖动与看门狗

验收 ADC 线性与噪声测试 时，R04-SW-03-067 至少检查 ADC_IN 电压/波形、k_timer 读回、k_timer expiry 计数、保护动作与温升五项。完成 ADC 线性与噪声测试 的 控制周期抖动与看门狗 后，R04-SW-03-067 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。

R04-SW-03-067 交付前逐项勾选：
- [ ] 确认 ADC 线性与噪声测试 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-03-067 已归档。
- [ ] 核对 R04-SW-03-067 的 ADC_IN 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 k_timer 与 DMA_NDTR，确认 xQueueSendFromISR 调用成功且无 错过控制截止时间。
- [ ] 用示波器/万用表实测 R04-SW-03-067 的 5 kHz、50%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：9 V 拉偏、0.5 A 负载、100°C 过温与 任务栈溢出 注入。
- [ ] 保存 R04-SW-03-067 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-03-067）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 ADC 线性与噪声测试 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-SW-03-067）

以下链接用于把 R04-SW-03-067 中的 ADC 线性与噪声测试 与 控制周期抖动与看门狗 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电池仓固定与膨胀余量：环路稳定性与负载瞬态（进阶）](/docs/hardware/r04-hw09-thermal-mechanical/082-battery-04-12-loop-transient)（硬件开发 · HW-09）
- [H 桥与栅极驱动：工具链与环境准备](/docs/course/r04-cr05-hardware-power-route/037-motor-04-16-toolchain-env)（课程路线 · CR-05）
- [STM32F4 三 ADC 与双 DAC：稳压器/PMIC 配置（低功耗）](/docs/chips/r04-ch01-stm32-analog/030-power-02-13-regulator-pmic)（芯片专栏 · CH-01）
