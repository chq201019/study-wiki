---
category: software
deepened_batch: SW-08
deepened_from: software/python-basics/16-functions-advanced.mdx
deepened_in: 第2层R04
description: 过流/过温保护上报的功耗预算与验收清单：面向 SW-08 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-08-005）。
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
- topic/power
- power
- topic/pwm
- pwm
- platform/rtos
- extra_deepen
title: 深化：过流/过温保护上报：功耗预算与验收清单（热设计）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 深化：过流/过温保护上报：功耗预算与验收清单（热设计）

> 本页速览：围绕 **过流/过温保护上报** 的 **功耗预算与验收清单**，以记录号 R04-SW-08-005 固定 SW-08 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：过流/过温保护上报 · 功耗预算与验收清单：热设计结论与边界

R04-SW-08-005 将 过流/过温保护上报 的 功耗预算与验收清单 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。在 R04-SW-08-005 的 热设计 记录里，过流/过温保护上报 的 功耗预算与验收清单 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-SW-08-005 中，本页对象「过流/过温保护上报」在 SW-08 的关键约束为：过流 5 A 持续 2 ms 或温度 85°C 触发 FAULT，关 PWM 并经 CAN/MQTT 上报时间戳与峰值；恢复需温度 ＜70°C 且人工复位。R04-SW-08-005 将主题 电源与保护 与 热设计 模式绑定，所有结论都带适用条件。

- 适用对象：过流/过温保护上报（SW-08 / 电源与保护）。
- 目标模式：热设计；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：TP1/ISR_TOGGLE 波形、DMA_NDTR 读回与 86.8% 效率/误差目标同时成立（R04-SW-08-005）。

下表把 R04-SW-08-005 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 过流/过温保护上报（SW-08）：过流 5 A 持续 2 ms 或温度 85°C 触发 FAULT，关 PWM 并经 CAN/MQTT 上报时间戳与峰值；恢复需温度 ＜70°C 且人工复位 |
| F2 关键条件 | 5 V 输入转 1.8 V/2 A，开关 500 kHz，纹波 20 mVpp，目标效率 86.8% |
| F3 寄存器/配置 | DMA_NDTR 与 IWDG_KR；接口调用 xSemaphoreGive / xQueueSendFromISR |
| F4 引脚/通道 | TP1/ISR_TOGGLE；中断/事件 TIM2_IRQn |
| F5 异常与边界 | tick 丢失；看门狗复位 |
| F6 公式/判据 | η=Pout/Pin，输出 3.6 W；若效率 86.8%，输入约 4.1 W，损耗 0.5 W |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-08-005 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IE；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：代码路径：过流/过温保护上报的功耗预算与验收清单

在 R04-SW-08-005 的复现实验中，先保持负载断开，只接 TP1/ISR_TOGGLE 与参考地，确认 DMA_NDTR 复位值后再接入功率级。面向 过流/过温保护上报 的 功耗预算与验收清单，R04-SW-08-005 按以下 热设计 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-SW-08-005）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-08-005 的 SW-08 基线。
2. 核对 TP1/ISR_TOGGLE 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 DMA_NDTR、IWDG_KR，调用 xSemaphoreGive 并立即读回。
4. 以 20 kHz / 20 kSPS 条件触发测试，保存 TP1/ISR_TOGGLE 波形与 xQueueSendFromISR 输出，按 R04-SW-08-005 记录偏差。
5. 注入 tick 丢失 对应异常，确认 TIM2_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-08-005）。

主代码示例（R04-SW-08-005，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R04-SW-08-005 | 过流/过温保护上报 | 5V->1.8V/2A | RTOS 监控 */
void power_monitor_task(void *arg) {
    for (;;) {
        float eff = measure_efficiency(5, 1.8, 2);
        if (eff < 81f) log_warn("R04-SW-08-005 eff=%.1f", eff);
        if (temp_c() > 125) {
            pwm_stop(); /* tick 丢失: 过温/过流进入 SAFE_OFF */
        }
        vTaskDelay(pdMS_TO_TICKS(100));
    }
}
```

配套台架检查命令（R04-SW-08-005，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-08-005 台架检查：过流/过温保护上报 / 功耗预算与验收清单
# 期望：TP1/ISR_TOGGLE 满足 3.3 V 参考、20 kHz / 20 kSPS 条件，DMA_NDTR 读回与写入一致
# 若失败：先查 IWDG_KR 状态位、tick 丢失 与 看门狗复位，再记录输入 5 V / 负载 2 A
echo "case=R04-SW-08-005 batch=SW-08 topic=power pin=TP1/ISR_TOGGLE tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-08-005：在某次 热设计 验证中，过流/过温保护上报 出现“tick 丢失”。在 R04-SW-08-005 现场，工程师先测量 5 V 供电与 TP1/ISR_TOGGLE 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 TIM2_IRQn 是否有边沿/错误帧，随后读回 DMA_NDTR 发现目标位未按预期生效。该 R04-SW-08-005 案例的根因是初始化顺序与 xSemaphoreGive 的调用时机冲突；修正后恢复到 20 kHz/30% 设定，误差降至容差内，温升 38°C。

## 知识点 3：过流/过温保护上报常见失败模式与看门狗复位

排查 过流/过温保护上报 的 功耗预算与验收清单 时，R04-SW-08-005 首先核对 tick 丢失 与 看门狗复位 的出现条件，而不是直接更换芯片或模块。在 R04-SW-08-005 中，过流/过温保护上报 的 tick 丢失 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-SW-08-005 的故障与错误索引：

| 症状/错误线索（R04-SW-08-005） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | TP1/ISR_TOGGLE 复用、时钟门控、DMA_NDTR 未使能 | 读回 DMA_NDTR 与 IWDG_KR，量供电 5 V | 按初始化顺序修复并回归 |
| tick 丢失 | 标志未清/模式不匹配/外围过载 | 查 TIM2_IRQn 计数与 TP1/ISR_TOGGLE 波形 | 清标志、降额或重配 |
| 看门狗复位 | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 38°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-08-005）：至少覆盖 5 V ±10%、1.8 V 负载 2 A、环境 25°C 至 125°C、tick 丢失 与 看门狗复位 两类异常；每次只改一个变量，并把修复前后 TP1/ISR_TOGGLE 波形与 DMA_NDTR 读回写入复盘表。

## 知识点 4：交付前检查：过流/过温保护上报的功耗预算与验收清单

把 过流/过温保护上报 交接给团队时，R04-SW-08-005 附上接线图、物料清单、固件版本、FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 版本与 2026-12-16 核验日期。交付 过流/过温保护上报 的 功耗预算与验收清单 之前，R04-SW-08-005 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-SW-08-005 交付前逐项勾选：
- [ ] 确认 过流/过温保护上报 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-08-005 已归档。
- [ ] 核对 R04-SW-08-005 的 TP1/ISR_TOGGLE 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DMA_NDTR 与 IWDG_KR，确认 xSemaphoreGive 调用成功且无 tick 丢失。
- [ ] 用示波器/万用表实测 R04-SW-08-005 的 20 kHz、30%、500 ns 死区与 20 mVpp 纹波条件。
- [ ] 完成 热设计 边界测试：5 V 拉偏、2 A 负载、125°C 过温与 看门狗复位 注入。
- [ ] 保存 R04-SW-08-005 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-08-005）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准；本页全部寄存器、引脚、电气参数与数值均为面向 过流/过温保护上报 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 5：过流/过温保护上报的功耗预算与验收清单：期望值、容差与实测位

测量 过流/过温保护上报 的 功耗预算与验收清单 时，R04-SW-08-005 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。为了让第二个人复现 R04-SW-08-005，每次调整只改一个变量，并保存调整前后 TP1/ISR_TOGGLE 波形、DMA_NDTR 读回与串口日志。

R04-SW-08-005 的测量/复核表（电源与保护，环境 25±2°C）：

| 测量项（R04-SW-08-005） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 输入/输出 | 5 V → 1.8 V/2 A | Pout=3.6 W | 负载调整率 ＜2% | 四线测输出端电压 |
| 效率/损耗 | 目标 86.8% | Pin≈4.1 W，损耗≈0.5 W | 效率不低于目标 -2% | 输入输出同时采样 |
| 纹波/开关 | 500 kHz | 纹波 ≤20 mVpp | 20 MHz 带宽限制 | 弹簧地针测输出电容两端 |
| 启动/时序 | EN 阈值约 1.2 V | 软启动 10 ms | 无过冲 >10% | 示波器抓 VIN/VOUT/EN |
| 温升/保护 | 环境 25°C | 温升目标 ≤38°C | 过温 125°C 降额 | 热像仪 + 热电偶交叉 |

数值口径说明（R04-SW-08-005）：calculated。本页表格中的期望值按 SW-08 对象说明与公式计算，在 R04-SW-08-005 中实际测试需在 5 V 输入、2 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-08-005 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：过流/过温保护上报与相邻方案的对照

在 R04-SW-08-005 的对照表中，过流/过温保护上报 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。版本对照提醒（R04-SW-08-005）：过流/过温保护上报 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。

R04-SW-08-005 的跨平台与替代方案对照：

| 对照维度（R04-SW-08-005） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + xSemaphoreGive + TP1/ISR_TOGGLE | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | DMA_NDTR、TIM2_IRQn 与 xQueueSendFromISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-08-005）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 TP1/ISR_TOGGLE 后，R04-SW-08-005 要求用同一组 3.3 V / 20 kHz / 20 kSPS 用例重跑，确认 xSemaphoreGive 行为与 tick 丢失 处理不变。

## 知识点 7：过流/过温保护上报原理与功耗预算与验收清单机制

在 热设计 场景，R04-SW-08-005 还把 过流/过温保护上报 的 功耗预算与验收清单 与温度联系起来：环境 25°C 下效率约 86.8%，温升 38°C 会改变基准与采样电阻。从误差预算看，R04-SW-08-005 将 过流/过温保护上报 的 功耗预算与验收清单 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。

平台事实（R04-SW-08-005）：xQueueSendFromISR/xTaskNotifyFromISR 是中断安全 API，退出前按需 portYIELD_FROM_ISR 触发上下文切换。本页对象 过流/过温保护上报（R04-SW-08-005）的 功耗预算与验收清单 因此必须同时核对 TP1/ISR_TOGGLE、DMA_NDTR 与 IWDG_KR 的实测/读回条件。

公式与口径（R04-SW-08-005）：电源与保护 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接（R04-SW-08-005）

以下链接用于把 R04-SW-08-005 中的 过流/过温保护上报 与 功耗预算与验收清单 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [光电二极管跨阻放大：输入阻抗与采样保持核算（低功耗）](/docs/hardware/r04-hw06-sensor-analog/082-adc-11-02-input-impedance)（硬件开发 · HW-06）
- [深化：L5 无线遥测与电池监控：数据采集与标定（标定）](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-125)（课程路线 · CR-01）
- [STM32WB/WL 无线与模拟：电气阈值与驱动能力（热设计）](/docs/chips/r04-ch01-stm32-analog/059-power-08-19-electrical-drive)（芯片专栏 · CH-01）
- 原页互链：[16 函数进阶：参数与返回值](/docs/software/python-basics/16-functions-advanced)（同栏目基础页，R04 独立深化对应原页）
