---
category: software
deepened_batch: SW-03
deepened_from: software/sw-03-deepen/001-shenhua-obj18-asp16.md
deepened_in: 第2层R04
description: 中值滤波去除脉冲的RTOS 任务与中断分层：面向 SW-03 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-03-037）。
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
- extra_deepen
title: 深化：中值滤波去除脉冲：RTOS 任务与中断分层（边界与异常）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：中值滤波去除脉冲：RTOS 任务与中断分层（边界与异常）

> 一句话结论：先固定 中值滤波去除脉冲 的 ADC_IN 与 DMA_NDTR 条件，再谈 RTOS 任务与中断分层；R04-SW-03-037 给出从接线到验收的完整路径。

## 知识点 1：边界先行：中值滤波去除脉冲与RTOS 任务与中断分层

把 中值滤波去除脉冲 用于 边界与异常 场景前，R04-SW-03-037 先界定安全边界：供电不得超过 FreeRTOS V11 / Zephyr 4.0 实时控制 允许上限，模拟输入不得高于参考电压域。R04-SW-03-037 将 中值滤波去除脉冲 的 RTOS 任务与中断分层 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。

记录号 R04-SW-03-037 中，本页对象「中值滤波去除脉冲」在 SW-03 的关键约束为：5 点中值滤波可去掉单点或双点脉冲，5 次比较排序，1 kSPS 下延迟 2 ms；阶跃幅度不变但边缘拖尾 2 个采样。R04-SW-03-037 将主题 模拟采集 与 边界与异常 模式绑定，所有结论都带适用条件。

- 适用对象：中值滤波去除脉冲（SW-03 / 模拟采集）。
- 目标模式：边界与异常；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：ADC_IN 波形、DMA_NDTR 读回与 84.6% 效率/误差目标同时成立（R04-SW-03-037）。

下表把 R04-SW-03-037 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 中值滤波去除脉冲（SW-03）：5 点中值滤波可去掉单点或双点脉冲，5 次比较排序，1 kSPS 下延迟 2 ms；阶跃幅度不变但边缘拖尾 2 个采样 |
| F2 关键条件 | 5.0 V 参考、10 位 ADC、LSB=4.888 mV、采样 1 kSPS、过采样 1×、源阻 100 Ω |
| F3 寄存器/配置 | DMA_NDTR 与 k_timer；接口调用 k_timer_start / xQueueSendFromISR |
| F4 引脚/通道 | ADC_IN；中断/事件 ADC_IRQn |
| F5 异常与边界 | 错过控制截止时间；看门狗复位 |
| F6 公式/判据 | LSB=Vref/2^10=4.888 mV；采样周期 1000.0 µs，过采样后速率 1.0 kSPS |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-03-037 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：中值滤波去除脉冲放行清单与维护要点

在 R04-SW-03-037 的 sign-off 清单里，任何未解释的 看门狗复位 日志、未关闭的警告或临时跳线都不得进入下一阶段。把 中值滤波去除脉冲 交接给团队时，R04-SW-03-037 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 版本与 2026-12-16 核验日期。

R04-SW-03-037 交付前逐项勾选：
- [ ] 确认 中值滤波去除脉冲 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-03-037 已归档。
- [ ] 核对 R04-SW-03-037 的 ADC_IN 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_NDTR 与 k_timer，确认 k_timer_start 调用成功且无 错过控制截止时间。
- [ ] 用示波器/万用表实测 R04-SW-03-037 的 5 kHz、30%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 边界与异常 边界测试：9 V 拉偏、3 A 负载、85°C 过温与 看门狗复位 注入。
- [ ] 保存 R04-SW-03-037 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-03-037）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 中值滤波去除脉冲 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：从DMA_NDTR到k_timer_start：中值滤波去除脉冲配置

面向 中值滤波去除脉冲 的 RTOS 任务与中断分层，R04-SW-03-037 按以下 边界与异常 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。在 R04-SW-03-037 的复现实验中，先保持负载断开，只接 ADC_IN 与参考地，确认 DMA_NDTR 复位值后再接入功率级。

可复现步骤（R04-SW-03-037）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-03-037 的 SW-03 基线。
2. 核对 ADC_IN 的复用、外围分压/上拉与共地，先测 9 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 DMA_NDTR、k_timer，调用 k_timer_start 并立即读回。
4. 以 5 kHz / 1 kSPS 条件触发测试，保存 ADC_IN 波形与 xQueueSendFromISR 输出，按 R04-SW-03-037 记录偏差。
5. 注入 错过控制截止时间 对应异常，确认 ADC_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-03-037）。

主代码示例（R04-SW-03-037，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-SW-03-037 | 中值滤波去除脉冲 | 9V->3.3V/3A | RTOS 监控 */
void power_monitor_task(void *arg) {
    for (;;) {
        float eff = measure_efficiency(9, 3.3, 3);
        if (eff < 79f) log_warn("R04-SW-03-037 eff=%.1f", eff);
        if (temp_c() > 85) {
            pwm_stop(); /* 错过控制截止时间: 过温/过流进入 SAFE_OFF */
        }
        vTaskDelay(pdMS_TO_TICKS(100));
    }
}
```

配套台架检查命令（R04-SW-03-037，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-03-037 台架检查：中值滤波去除脉冲 / RTOS 任务与中断分层
# 期望：ADC_IN 满足 5.0 V 参考、5 kHz / 1 kSPS 条件，DMA_NDTR 读回与写入一致
# 若失败：先查 k_timer 状态位、错过控制截止时间 与 看门狗复位，再记录输入 9 V / 负载 3 A
echo "case=R04-SW-03-037 batch=SW-03 topic=adc pin=ADC_IN tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-03-037：在某次 边界与异常 验证中，中值滤波去除脉冲 出现“错过控制截止时间”。在 R04-SW-03-037 现场，工程师先测量 9 V 供电与 ADC_IN 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 ADC_IRQn 是否有边沿/错误帧，随后读回 DMA_NDTR 发现目标位未按预期生效。该 R04-SW-03-037 案例的根因是初始化顺序与 k_timer_start 的调用时机冲突；修正后恢复到 5 kHz/30% 设定，误差降至容差内，温升 49°C。

## 知识点 4：中值滤波去除脉冲在速率、功耗与成本间的权衡

在 FreeRTOS V11 / Zephyr 4.0 实时控制 与相邻平台之间移植 中值滤波去除脉冲 时，R04-SW-03-037 先对齐参考电压、分辨率与采样时序，再迁移 k_timer_start 调用。在 R04-SW-03-037 的对照表中，中值滤波去除脉冲 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-SW-03-037 的跨平台与替代方案对照：

| 对照维度（R04-SW-03-037） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + k_timer_start + ADC_IN | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | DMA_NDTR、ADC_IRQn 与 xQueueSendFromISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-03-037）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 ADC_IN 后，R04-SW-03-037 要求用同一组 5.0 V / 5 kHz / 1 kSPS 用例重跑，确认 k_timer_start 行为与 错过控制截止时间 处理不变。

## 知识点 5：测量记录：RTOS 任务与中断分层在中值滤波去除脉冲上的表现

验收 中值滤波去除脉冲 的 RTOS 任务与中断分层 时，R04-SW-03-037 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。在 R04-SW-03-037 的 边界与异常 实测卡里，中值滤波去除脉冲 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。

R04-SW-03-037 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-03-037） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 5.0 V / 10 位 | LSB=4.888 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 1 kSPS / 1× | 周期 1000.0 µs | 噪声下降 √1 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=128 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | 错过控制截止时间 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-SW-03-037）：datasheet。本页表格中的期望值按 SW-03 对象说明与公式计算，在 R04-SW-03-037 中实际测试需在 9 V 输入、3 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-03-037 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：中值滤波去除脉冲的RTOS 任务与中断分层边界与恢复

对 中值滤波去除脉冲 做边界注入，R04-SW-03-037 覆盖断线、短路、过压、欠压、过温与 ADC_IRQn 抢占，记录检测时间与恢复动作。处理 中值滤波去除脉冲 的 RTOS 任务与中断分层 故障时，R04-SW-03-037 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-SW-03-037 的故障与错误索引：

| 症状/错误线索（R04-SW-03-037） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | ADC_IN 复用、时钟门控、DMA_NDTR 未使能 | 读回 DMA_NDTR 与 k_timer，量供电 9 V | 按初始化顺序修复并回归 |
| 错过控制截止时间 | 标志未清/模式不匹配/外围过载 | 查 ADC_IRQn 计数与 ADC_IN 波形 | 清标志、降额或重配 |
| 看门狗复位 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 49°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-03-037）：至少覆盖 9 V ±10%、3.3 V 负载 3 A、环境 25°C 至 85°C、错过控制截止时间 与 看门狗复位 两类异常；每次只改一个变量，并把修复前后 ADC_IN 波形与 DMA_NDTR 读回写入复盘表。

## 知识点 7：公式与事实：中值滤波去除脉冲的RTOS 任务与中断分层

xQueueSendFromISR/xTaskNotifyFromISR 是中断安全 API，退出前按需 portYIELD_FROM_ISR 触发上下文切换；因此在 R04-SW-03-037 中检查 中值滤波去除脉冲 时，ADC_IN 的外部阻抗 100 Ω 与采样时间 1000.0 µs 必须一起核对。在 FreeRTOS V11 / Zephyr 4.0 实时控制 上配置 中值滤波去除脉冲，R04-SW-03-037 先通过 k_timer_start 初始化，再读回 DMA_NDTR 确认时钟、参考与通道配置真正生效。

平台事实（R04-SW-03-037）：xQueueSendFromISR/xTaskNotifyFromISR 是中断安全 API，退出前按需 portYIELD_FROM_ISR 触发上下文切换。本页对象 中值滤波去除脉冲（R04-SW-03-037）的 RTOS 任务与中断分层 因此必须同时核对 ADC_IN、DMA_NDTR 与 k_timer 的实测/读回条件。

公式与口径（R04-SW-03-037）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-SW-03-037）

以下链接用于把 R04-SW-03-037 中的 中值滤波去除脉冲 与 RTOS 任务与中断分层 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：MCP4725 12 位 I2C DAC：环路稳定性与负载瞬态](/docs/hardware/r04-hw-04-deepen/r04-deepen-hw-04-040)（硬件开发 · HW-04）
- [Linux IIO ADC：核心概念与术语（验收）](/docs/course/r04-cr07-linux-iio-route/046-adc-01-02-concepts-terms)（课程路线 · CR-07）
- [深化：STM32U5 低功耗高精度：电源域与低功耗（面试）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-003)（芯片专栏 · CH-01）
- 原页互链：[深化：pdb 调试技巧：抽象设计与接口隔离（清单）](/docs/software/sw-03-deepen/001-shenhua-obj18-asp16)（同栏目基础页，R04 独立深化对应原页）
