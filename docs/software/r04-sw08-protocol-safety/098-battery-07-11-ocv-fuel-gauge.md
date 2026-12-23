---
category: software
description: 固件升级与 A/B 回滚的电量计与 OCV 查表：面向 SW-08 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准
- FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0（kernel/timers/workqueue）
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- TI DRV8833/DRV8301、Allegro A4988、Trinamic TMC2209、Toshiba TB6612FNG 官方数据手册（核验日期 2026-12-16）
tags:
- software
- sw-08
- 模拟电源电机电池
- topic/battery
- battery
- topic/motor
- motor
- platform/rtos
- new
title: 固件升级与 A/B 回滚：电量计与 OCV 查表（安全）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# 固件升级与 A/B 回滚：电量计与 OCV 查表（安全）

> 本页速览：围绕 **固件升级与 A/B 回滚** 的 **电量计与 OCV 查表**，以记录号固定 SW-08 主题，所有示例值标注数值口径与适用条件。

## 知识点 1：固件升级与 A/B 回滚：安全场景下的电量计与 OCV 查表结论

开始固件升级与 A/B 回滚的电量计与 OCV 查表之前，先列出会被误占用的引脚、时钟门控与外设实例，避免与调试口或通信口冲突。在中，固件升级与 A/B 回滚的电量计与 OCV 查表被量化成可测指标：5.0 V 参考、20 kHz 开关频率与 80 mV 级纹波预算。

记录号中，本页对象「固件升级与 A/B 回滚」在 SW-08 的关键约束为：Bootloader A/B 双分区，新固件签名校验通过后切换；启动失败 3 次自动回滚，升级期间禁止电机运行且电池 SOC>30%。将主题电池与充电与安全模式绑定，所有结论都带适用条件。

- 适用对象：固件升级与 A/B 回滚（SW-08 / 电池与充电）。
- 目标模式：安全；主参考：FreeRTOS V11 / Zephyr 4.0 实时控制。
- 核心判据：ADC_IN 波形、k_timer 读回与 92.6% 效率/误差目标同时成立。

下表把的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 固件升级与 A/B 回滚（SW-08）：Bootloader A/B 双分区，新固件签名校验通过后切换；启动失败 3 次自动回滚，升级期间禁止电机运行且电池 SOC>30% |
| F2 关键条件 | 电芯 3.7 V、满充 4.2 V、截止 3.0 V、容量 3000 mAh、1.0C 充电 3.0 A |
| F3 寄存器/配置 | k_timer 与 queue_t；接口调用 k_timer_start / xQueueSendFromISR |
| F4 引脚/通道 | ADC_IN；中断/事件 ADC_IRQn |
| F5 异常与边界 | 任务栈溢出；ISR 调用非 FromISR API |
| F6 公式/判据 | 续航 t=容量×0.85/平均电流；3000 mAh 以 3.0 A 充理论约 1.0 h（不含 CV 阶段） |
| F7 工具链/平台 | FreeRTOS V11 / Zephyr 4.0 实时控制；FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪；记录号 |
| F8 资料与版本 | FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IE；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：异常定位：固件升级与 A/B 回滚的任务栈溢出

对固件升级与 A/B 回滚做边界注入，覆盖断线、短路、过压、欠压、过温与 ADC_IRQn 抢占，记录检测时间与恢复动作。排查固件升级与 A/B 回滚的电量计与 OCV 查表时，首先核对任务栈溢出与 ISR 调用非 FromISR API 的出现条件，而不是直接更换芯片或模块。

 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | ADC_IN 复用、时钟门控、k_timer 未使能 | 读回 k_timer 与 queue_t，量供电 24 V | 按初始化顺序修复并回归 |
| 任务栈溢出 | 标志未清/模式不匹配/外围过载 | 查 ADC_IRQn 计数与 ADC_IN 波形 | 清标志、降额或重配 |
| ISR 调用非 FromISR API | 参考/共地/采样时序偏差 | 测 VREF、地与 50.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 24°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件：至少覆盖 24 V ±10%、5.0 V 负载 5 A、环境 25°C 至 85°C、任务栈溢出与 ISR 调用非 FromISR API 两类异常；每次只改一个变量，并把修复前后 ADC_IN 波形与 k_timer 读回写入复盘表。

## 知识点 3：示波器/万用表下的固件升级与 A/B 回滚

在的安全实测卡里，固件升级与 A/B 回滚的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。验收固件升级与 A/B 回滚的电量计与 OCV 查表时，至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

 的测量/复核表（电池与充电，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 电芯/电压 | 3.7 V 标称 | 满充 4.2 V / 截止 3.0 V | 单节误差 ±25 mV | 四线测电池端电压 |
| 容量/充电 | 3000 mAh / 1.0C | 充电 3.0 A | CC/CV 截止 0.05C | 库仑计记录容量 |
| 温度保护 | NTC 10 kΩ / B=3950 | 充电 0–45°C | 超温停止充电 | 温箱或冷热风模拟 |
| 均衡/保护 | 均衡阈值 4.18 V 或 3.6 V | 压差 >30 mV 启动 | 过放 2.4–3.0 V 关断 | 模拟单体压差验证 |
| 能量/续航 | 3000 mAh | 0.85×容量/平均电流 | 记录实际放电曲线 | 电子负载 0.2C/0.5C 放电 |

数值口径说明：calculated。本页表格中的期望值按 SW-08 对象说明与公式计算，在中实际测试需在 24 V 输入、5 A 负载、25±2°C 环境下用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪复核；若的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 4：固件升级与 A/B 回滚接线、配置与代码

在的安全版本里，参数按 24 V 输入、5.0 V 输出、5 A 负载写入，并在串口输出中打印实际读数。执行固件升级与 A/B 回滚的电量计与 OCV 查表时，要求每条命令都留下可回放的日志或波形，至少包含时间戳、设定值与读数。

可复现步骤：
1. 确认 FreeRTOS V11 / Zephyr 4.0 实时控制工具链（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）版本与目标型号，记录的 SW-08 基线。
2. 核对 ADC_IN 的复用、外围分压/上拉与共地，先测 24 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 k_timer、queue_t，调用 k_timer_start 并立即读回。
4. 以 20 kHz / 20 kSPS 条件触发测试，保存 ADC_IN 波形与 xQueueSendFromISR 输出，按记录偏差。
5. 注入任务栈溢出对应异常，确认 ADC_IRQn 计数、保护动作与恢复时间符合本页故障树。

主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/*  | 固件升级与 A/B 回滚 | 3.7V/4.2V/3.0V 3000mAh */
static QueueHandle_t sample_q;
void adc_dma_isr(void) {
    BaseType_t woken = pdFALSE;
    Sample s = { .mv = adc_last_mv(), .ma = current_ma(50, 20) };
    xQueueSendFromISR(sample_q, &s, &woken);
    portYIELD_FROM_ISR(woken);
}
/* 1 kSPS 采样，积分 1 s 转 mAh；任务栈溢出 置 FAULT 并关闭充电 MOS */
```

配套台架检查命令（仅作教学基线，输出以实际仪器为准）：

```bash
#  台架检查：固件升级与 A/B 回滚 / 电量计与 OCV 查表
# 期望：ADC_IN 满足 5.0 V 参考、20 kHz / 20 kSPS 条件，k_timer 读回与写入一致
# 若失败：先查 queue_t 状态位、任务栈溢出 与 ISR 调用非 FromISR API，再记录输入 24 V / 负载 5 A
echo "case= batch=SW-08 topic=battery pin=ADC_IN tool=FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪"
```


案例记录：在某次安全验证中，固件升级与 A/B 回滚出现“任务栈溢出”。在现场，工程师先测量 24 V 供电与 ADC_IN 对地阻抗，再用 FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪观察 ADC_IRQn 是否有边沿/错误帧，随后读回 k_timer 发现目标位未按预期生效。该案例的根因是初始化顺序与 k_timer_start 的调用时机冲突；修正后恢复到 20 kHz/70% 设定，误差降至容差内，温升 24°C。

## 知识点 5：电量计与 OCV 查表最终检查：固件升级与 A/B 回滚

量产前复核固件升级与 A/B 回滚，建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。在的 sign-off 清单里，任何未解释的 ISR 调用非 FromISR API 日志、未关闭的警告或临时跳线都不得进入下一阶段。

 交付前逐项勾选：
- [ ] 确认固件升级与 A/B 回滚型号/修订版、FreeRTOS V11 / Zephyr 4.0 实时控制工具链版本（FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪）与记录号已归档。
- [ ] 核对的 ADC_IN 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 k_timer 与 queue_t，确认 k_timer_start 调用成功且无任务栈溢出。
- [ ] 用示波器/万用表实测的 20 kHz、70%、500 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成安全边界测试：24 V 拉偏、5 A 负载、85°C 过温与 ISR 调用非 FromISR API 注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径：FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准；本页全部寄存器、引脚、电气参数与数值均为面向固件升级与 A/B 回滚的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 6：电量计与 OCV 查表选型：固件升级与 A/B 回滚的替代与边界

若把固件升级与 A/B 回滚迁移到其他平台，要求复用同一组 5.0 V/20 kHz 用例，比较 ADC_IN 时序与任务栈溢出处理差异。把固件升级与 A/B 回滚的电量计与 OCV 查表与其他方案对照时，比较 k_timer、k_timer_start、精度、功耗与物料成本，而不是只比较引脚数量。

 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | FreeRTOS V11 / Zephyr 4.0 实时控制 + k_timer_start + ADC_IN | FreeRTOS/Zephyr + 跟踪工具 + 示波器 + 逻辑分析仪验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | k_timer、ADC_IRQn 与 xQueueSendFromISR 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒：本页所引 FreeRTOS Kernel V11 Reference Manual 与 Zephyr Project Documentation 4.0；Modbus Application Protocol V1.1b3、CiA 301 CANopen、UN38.3 Rev.8 与 IEC 62133-2 电池安全标准以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 ADC_IN 后，要求用同一组 5.0 V / 20 kHz / 20 kSPS 用例重跑，确认 k_timer_start 行为与任务栈溢出处理不变。

## 知识点 7：机制拆解：电量计与 OCV 查表如何作用于固件升级与 A/B 回滚

在 FreeRTOS V11 / Zephyr 4.0 实时控制上配置固件升级与 A/B 回滚，先通过 k_timer_start 初始化，再读回 k_timer 确认时钟、参考与通道配置真正生效。从数据手册视角，固件升级与 A/B 回滚的电量计与 OCV 查表对应 k_timer、queue_t 与 ADC_IRQn 三组资源，逐项列出位域、复位值与写入条件。

平台事实：FreeRTOS 互斥量支持优先级继承，可缓解优先级反转；二值信号量不继承优先级，不适合保护长事务。本页对象固件升级与 A/B 回滚的电量计与 OCV 查表因此必须同时核对 ADC_IN、k_timer 与 queue_t 的实测/读回条件。

公式与口径：电池与充电的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 交叉链接

以下链接用于把中的固件升级与 A/B 回滚与电量计与 OCV 查表放回模拟/电源/电机/电池知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [电池接口与电机驱动排针：分压/分流与功耗核算](/docs/hardware/r04-hw01-analog-pinouts/144-battery-12-06-divider-shunt)（硬件开发 · HW-01）
- [Linux thermal/regulator：进阶路线与专题（验收）](/docs/course/r04-cr07-linux-iio-route/027-battery-03-19-advanced-roadmap)（课程路线 · CR-07）
- [ESP32 ADC1/ADC2 与 DAC：中断/错误标志（标定）](/docs/chips/r04-ch02-esp-analog/047-adc-01-06-irq-error-flags)（芯片专栏 · CH-02）

---

**上一篇**：[Modbus RTU 驱动器通信：电量计与 OCV 查表（低功耗）](./097-battery-01-11-ocv-fuel-gauge.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[固件升级与 A/B 回滚：编码器测速与位置解算（验收）](./099-battery-07-08-encoder-speed.md)
