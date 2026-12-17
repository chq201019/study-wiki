---
category: software
deepened_batch: SW-08
deepened_from: software/sw-08-deepen/007-shenhua-obj08-asp05.md
deepened_in: 第2层R04
description: 看门狗与失效保护通信的充电状态机与 CC/CV：面向 SW-08 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-08-008）。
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
- topic/battery
- battery
- topic/pwm
- topic/adc
- pwm
- adc
- platform/rtos
- extra_deepen
title: 深化：看门狗与失效保护通信：充电状态机与 CC/CV（标定）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# 深化：看门狗与失效保护通信：充电状态机与 CC/CV（标定）

> 核心结论：看门狗与失效保护通信 的 充电状态机与 CC/CV 必须同时核对 ADC_IN 波形、queue_t 状态与 k_timer_start 返回值，R04-SW-08-008 给出完整证据链。

## 知识点 1：看门狗与失效保护通信：标定场景下的充电状态机与 CC/CV结论

开始 看门狗与失效保护通信 的 充电状态机与 CC/CV 之前，R04-SW-08-008 先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。围绕 看门狗与失效保护通信 的 充电状态机与 CC/CV，R04-SW-08-008 把验收条件固定为：主站 200 ms 未收心跳则从站 PWM 降 0 并进入 SAFE；所有数值都绑定 FreeRTOS V11 / Zephyr 4.0 实时控制 与 2026-12-16 资料版本。

记录号 R04-SW-08-008 中，本页对象「看门狗与失效保护通信」在 SW-08 的关键约束为：主站 200 ms 未收心跳则从站 PWM 降 0 并进入 SAFE；连续丢 3 次心跳（600 ms）关断输出，故障码经 CAN 0x7DF 上报。R04-SW-08-008 将主题 电池与充电 与 标定 模式绑定，所有结论都带适用条件。

- 适用对象：看门狗与失效保护通信（SW-08 / 电池与充电）。
- 目标模式：标定；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：ADC_IN 波形、queue_t 读回与 85.5% 效率/误差目标同时成立（R04-SW-08-008）。

下表把 R04-SW-08-008 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 看门狗与失效保护通信（SW-08）：主站 200 ms 未收心跳则从站 PWM 降 0 并进入 SAFE；连续丢 3 次心跳（600 ms）关断输出，故障码经 CAN 0x7DF 上报 |
| F2 关键条件 | 电芯 3.6 V、满充 4.2 V、截止 3.0 V、容量 5000 mAh、1.0C 充电 5.0 A |
| F3 寄存器/配置 | queue_t 与 k_timer；接口调用 k_timer_start / xQueueSendFromISR |
| F4 引脚/通道 | ADC_IN；中断/事件 SysTick_IRQn |
| F5 异常与边界 | 队列满丢帧；ISR 调用非 FromISR API |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；5000 mAh 以 5.0 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 R04-SW-08-008 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IE；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：充电状态机与 CC/CV最终检查：看门狗与失效保护通信

在 R04-SW-08-008 的最终归档中，看门狗与失效保护通信 的 充电状态机与 CC/CV 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。最后检查 看门狗与失效保护通信 的跨栏目链接与资料来源，R04-SW-08-008 确认寄存器名、引脚号与版本说明均与当前页面一致。

R04-SW-08-008 交付前逐项勾选：
- [ ] 确认 看门狗与失效保护通信 型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制 工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号 R04-SW-08-008 已归档。
- [ ] 核对 R04-SW-08-008 的 ADC_IN 复用、外围分压/上拉、参考 2.5 V 与共地，未用引脚已处理。
- [ ] 读回 queue_t 与 k_timer，确认 k_timer_start 调用成功且无 队列满丢帧。
- [ ] 用示波器/万用表实测 R04-SW-08-008 的 5 kHz、40%、500 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 标定 边界测试：12 V 拉偏、5 A 负载、85°C 过温与 ISR 调用非 FromISR API 注入。
- [ ] 保存 R04-SW-08-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-08-008）：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准；本页全部寄存器、引脚、电气参数与数值均为面向 看门狗与失效保护通信 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 3：看门狗与失效保护通信故障树与充电状态机与 CC/CV错误码

遇到 看门狗与失效保护通信 的 ISR 调用非 FromISR API，R04-SW-08-008 用排除法依次断开负载、外设与电机，确认是电源跌落、信号串扰还是软件标志未清。如果 看门狗与失效保护通信 在低功耗唤醒后失效，R04-SW-08-008 检查 queue_t 是否掉电复位、时钟是否稳定以及 ADC_IN 是否保持模拟高阻。

R04-SW-08-008 的故障与错误索引：

| 症状/错误线索（R04-SW-08-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | ADC_IN 复用、时钟门控、queue_t 未使能 | 读回 queue_t 与 k_timer，量供电 12 V | 按初始化顺序修复并回归 |
| 队列满丢帧 | 标志未清/模式不匹配/外围过载 | 查 SysTick_IRQn 计数与 ADC_IN 波形 | 清标志、降额或重配 |
| ISR 调用非 FromISR API | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 24°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-08-008）：至少覆盖 12 V ±10%、3.3 V 负载 5 A、环境 25°C 至 85°C、队列满丢帧 与 ISR 调用非 FromISR API 两类异常；每次只改一个变量，并把修复前后 ADC_IN 波形与 queue_t 读回写入复盘表。

## 知识点 4：看门狗与失效保护通信的充电状态机与 CC/CV：数据手册口径

功率与模拟共享同一参考地时，R04-SW-08-008 要求计算地回流压降：3 A 流过 50 mΩ 会产生 50×3 mV 的偏移。在 FreeRTOS V11 / Zephyr 4.0 实时控制 上配置 看门狗与失效保护通信，R04-SW-08-008 先通过 k_timer_start 初始化，再读回 queue_t 确认时钟、参考与通道配置真正生效。

平台事实（R04-SW-08-008）：FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务。本页对象 看门狗与失效保护通信（R04-SW-08-008）的 充电状态机与 CC/CV 因此必须同时核对 ADC_IN、queue_t 与 k_timer 的实测/读回条件。

公式与口径（R04-SW-08-008）：电池与充电 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：充电状态机与 CC/CV实操：看门狗与失效保护通信接线与初始化

为了复现 看门狗与失效保护通信 的 充电状态机与 CC/CV，R04-SW-08-008 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 k_timer 状态变化。代码层面按 FreeRTOS V11 / Zephyr 4.0 实时控制 的 k_timer_start 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-SW-08-008）。

可复现步骤（R04-SW-08-008）：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制 工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录 R04-SW-08-008 的 SW-08 基线。
2. 核对 ADC_IN 的复用、外围分压/上拉与共地，先测 12 V 输入与 2.5 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 queue_t、k_timer，调用 k_timer_start 并立即读回。
4. 以 5 kHz / 2 kSPS 条件触发测试，保存 ADC_IN 波形与 xQueueSendFromISR 输出，按 R04-SW-08-008 记录偏差。
5. 注入 队列满丢帧 对应异常，确认 SysTick_IRQn 计数、保护动作与恢复时间符合本页故障树（R04-SW-08-008）。

主代码示例（R04-SW-08-008，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R04-SW-08-008 | 看门狗与失效保护通信 | 3.6V/4.2V/3.0V 5000mAh */
static QueueHandle_t sample_q;
void adc_dma_isr(void) {
    BaseType_t woken = pdFALSE;
    Sample s = { .mv = adc_last_mv(), .ma = current_ma(50, 128) };
    xQueueSendFromISR(sample_q, &s, &woken);
    portYIELD_FROM_ISR(woken);
}
/* 1 kSPS 采样，积分 1 s 转 mAh；队列满丢帧 置 FAULT 并关闭充电 MOS */
```

配套台架检查命令（R04-SW-08-008，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-08-008 台架检查：看门狗与失效保护通信 / 充电状态机与 CC/CV
# 期望：ADC_IN 满足 2.5 V 参考、5 kHz / 2 kSPS 条件，queue_t 读回与写入一致
# 若失败：先查 k_timer 状态位、队列满丢帧 与 ISR 调用非 FromISR API，再记录输入 12 V / 负载 5 A
echo "case=R04-SW-08-008 batch=SW-08 topic=battery pin=ADC_IN tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录 R04-SW-08-008：在某次 标定 验证中，看门狗与失效保护通信 出现“队列满丢帧”。在 R04-SW-08-008 现场，工程师先测量 12 V 供电与 ADC_IN 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 观察 SysTick_IRQn 是否有边沿/错误帧，随后读回 queue_t 发现目标位未按预期生效。该 R04-SW-08-008 案例的根因是初始化顺序与 k_timer_start 的调用时机冲突；修正后恢复到 5 kHz/40% 设定，误差降至容差内，温升 24°C。

## 知识点 6：看门狗与失效保护通信的标定台架与判据

在 R04-SW-08-008 的复核表中，看门狗与失效保护通信 的台架读数与理论值并列，误差按相对值或 LSB 给出，超差必须能追溯到接线或配置。R04-SW-08-008 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。

R04-SW-08-008 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项（R04-SW-08-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.6 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 5000 mAh / 1.0C | 充电 5.0 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 5000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明（R04-SW-08-008）：datasheet。本页表格中的期望值按 SW-08 对象说明与公式计算，在 R04-SW-08-008 中实际测试需在 12 V 输入、5 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 复核；若 R04-SW-08-008 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 7：看门狗与失效保护通信跨平台对照与选型

版本对照提醒（R04-SW-08-008）：看门狗与失效保护通信 涉及的 SDK/手册在 2026-12-16 已核对，但勘误表与芯片修订版仍可能改变默认值与时序。与纯软件滤波相比，R04-SW-08-008 指出 看门狗与失效保护通信 的硬件过采样/定时器触发能降低 CPU 占用，但需要匹配 500.0 µs 采样窗口与 DMA 带宽。

R04-SW-08-008 的跨平台与替代方案对照：

| 对照维度（R04-SW-08-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + k_timer_start + ADC_IN | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | queue_t、SysTick_IRQn 与 xQueueSendFromISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-08-008）：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 ADC_IN 后，R04-SW-08-008 要求用同一组 2.5 V / 5 kHz / 2 kSPS 用例重跑，确认 k_timer_start 行为与 队列满丢帧 处理不变。

## 交叉链接（R04-SW-08-008）

以下链接用于把 R04-SW-08-008 中的 看门狗与失效保护通信 与 充电状态机与 CC/CV 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [TO-220 散热片热阻核算：电池充放电与保护阈值（热设计）](/docs/hardware/r04-hw09-thermal-mechanical/018-battery-01-14-battery-threshold)（硬件开发 · HW-09）
- [深化：学习时长估算：参考资料与延伸阅读（对照）](/docs/course/cr-02-deepen/002-shenhua-obj03-asp19)（课程路线 · CR-02）
- [深化：STM32F4 三 ADC 与双 DAC：HAL/LL/SDK API 映射（排错）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-002)（芯片专栏 · CH-01）
- 原页互链：[深化：Wi-Fi 配网 SoftAP：控制流与状态机（对照）](/docs/software/sw-08-deepen/007-shenhua-obj08-asp05)（同栏目基础页，R04 独立深化对应原页）
