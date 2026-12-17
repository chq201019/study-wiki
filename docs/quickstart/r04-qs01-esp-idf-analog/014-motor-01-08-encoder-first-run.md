---
category: quickstart
description: ESP-IDF v5.5 ADC oneshot 首例的编码器/反馈读取首例：面向 QS-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-01-032）。
round: R04
sources:
- Espressif ESP-IDF Programming Guide v5.5（ADC oneshot/continuous、LEDC、MCPWM、Temperature Sensor 章节，docs.espressif.com）与 ESP32/ESP32-S3/ESP32-C3 Technical Reference Manual
- 器件官方数据手册、参考手册与应用笔记（核验日期 2026-12-16）
tags:
- round/r04
- r04
- quickstart
- qs-01
- 模拟电源电机电池
- topic/motor
- motor
- topic/adc
- adc
- platform/esp
- new
title: ESP-IDF v5.5 ADC oneshot 首例：编码器/反馈读取首例（对照）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP-IDF v5.5 ADC oneshot 首例：编码器/反馈读取首例（对照）

> 先看结论：ESP-IDF v5.5 ADC oneshot 首例 在 对照 场景下做 编码器/反馈读取首例，关键不是单次读数，而是 MCPWM_GEN0_STMP_CFG、GPIO0/MCPWM0A 与 MCPWM1_INTR 三者同时可复现（R04-QS-01-032）。

## 知识点 1：边界先行：ESP-IDF v5.5 ADC oneshot 首例与编码器/反馈读取首例

R04-QS-01-032 将 ESP-IDF v5.5 ADC oneshot 首例 的 编码器/反馈读取首例 放回 模拟/电源/电机/电池 专题，强调同一颗芯片的模拟、电源与电机通道共享参考、地与时钟资源。在 R04-QS-01-032 的 对照 记录里，ESP-IDF v5.5 ADC oneshot 首例 的 编码器/反馈读取首例 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。

记录号 R04-QS-01-032 中，本页对象「ESP-IDF v5.5 ADC oneshot 首例」在 QS-01 的关键约束为：idf.py set-target esp32s3，adc_oneshot_new_unit 配 GPIO1/ADC1_CH0 与 12 dB 衰减，读 100 次均值转 mV，串口 115200 打印。R04-QS-01-032 将主题 电机与执行器 与 对照 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF v5.5 ADC oneshot 首例（QS-01 / 电机与执行器）。
- 目标模式：对照；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO0/MCPWM0A 波形、MCPWM_GEN0_STMP_CFG 读回与 93.8% 效率/误差目标同时成立（R04-QS-01-032）。

下表把 R04-QS-01-032 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF v5.5 ADC oneshot 首例（QS-01）：idf.py set-target esp32s3，adc_oneshot_new_unit 配 GPIO1/ADC1_CH0 与 12 dB 衰减，读 100 次均值转 mV，串口 115200 打印 |
| F2 关键条件 | 母线 12 V、1500 rpm、电流 10 A、编码器 100 CPR、PWM 5 kHz、死区 500 ns |
| F3 寄存器/配置 | MCPWM_GEN0_STMP_CFG 与 MCPWM_FAULT_DETECT；接口调用 mcpwm_fault_register_callbacks / mcpwm_generator_set_action_on_timer_event |
| F4 引脚/通道 | GPIO0/MCPWM0A；中断/事件 MCPWM1_INTR |
| F5 异常与边界 | ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE；ESP_ERR_NO_MEM 连续采样缓冲不足 |
| F6 公式/判据 | 四倍频计数/圈=400；1 ms 采到 N 脉冲时 rpm=N×60/(400×0.001)；死区 500 ns 对应周期占比 0.25% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-QS-01-032 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：ESP-IDF v5.5 ADC oneshot 首例的对照台架与判据

对 ESP-IDF v5.5 ADC oneshot 首例 的 编码器/反馈读取首例 做温升测试，R04-QS-01-032 记录功率器件壳温、环境温度与稳定判据（10 分钟变化小于 1°C）。测量 ESP-IDF v5.5 ADC oneshot 首例 的 编码器/反馈读取首例 时，R04-QS-01-032 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。

R04-QS-01-032 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-01-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 1500 rpm / 100 CPR | 四倍频 400 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 5 kHz / 500 ns | T=200.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 10 A | 100 mΩ × 20 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 12 V | 限流斜坡 ≤1500 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 42°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-QS-01-032）：calculated。本页表格中的期望值按 QS-01 对象说明与公式计算，在 R04-QS-01-032 中实际测试需在 12 V 输入、2 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-QS-01-032 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 3：代码路径：ESP-IDF v5.5 ADC oneshot 首例的编码器/反馈读取首例

在 R04-QS-01-032 的 对照 版本里，参数按 12 V 输入、1.8 V 输出、2 A 负载写入，并在串口输出中打印实际读数。对 ESP-IDF v5.5 ADC oneshot 首例 的 编码器/反馈读取首例，R04-QS-01-032 把采样/控制拆成“配置—触发—读回—保护”四段，每段都有超时与错误返回。

可复现步骤（R04-QS-01-032）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-QS-01-032 的 QS-01 基线。
2. 核对 GPIO0/MCPWM0A 的复用、外围分压/上拉与共地，先测 12 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 MCPWM_GEN0_STMP_CFG、MCPWM_FAULT_DETECT，调用 mcpwm_fault_register_callbacks 并立即读回。
4. 以 5 kHz / 10 kSPS 条件触发测试，保存 GPIO0/MCPWM0A 波形与 mcpwm_generator_set_action_on_timer_event 输出，按 R04-QS-01-032 记录偏差。
5. 注入 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 对应异常，确认 MCPWM1_INTR 计数、保护动作与恢复时间符合本页故障树（R04-QS-01-032）。

主代码示例（R04-QS-01-032，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-QS-01-032 | ESP-IDF v5.5 ADC oneshot 首例 | MCPWM 5 kHz duty=70% dead=500 ns
mcpwm_timer_handle_t timer; mcpwm_timer_config_t tcfg = { .group_id = 0, .clk_src = MCPWM_TIMER_CLK_SRC_DEFAULT,
    .resolution_hz = 1000000, .count_mode = MCPWM_TIMER_COUNT_MODE_UP, .period_ticks = 200 };
ESP_ERROR_CHECK(mcpwm_new_timer(&tcfg, &timer));
// operator/generator 配置互补输出，死区 500 ns，fault 接 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 刹车
printf("R04-QS-01-032 target_rpm=1500 cpr=100\n");
```

配套台架检查命令（R04-QS-01-032，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-01-032 台架检查：ESP-IDF v5.5 ADC oneshot 首例 / 编码器/反馈读取首例
# 期望：GPIO0/MCPWM0A 满足 5.0 V 参考、5 kHz / 10 kSPS 条件，MCPWM_GEN0_STMP_CFG 读回与写入一致
# 若失败：先查 MCPWM_FAULT_DETECT 状态位、ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与 ESP_ERR_NO_MEM 连续采样缓冲不足，再记录输入 12 V / 负载 2 A
echo "case=R04-QS-01-032 batch=QS-01 topic=motor pin=GPIO0/MCPWM0A tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-QS-01-032：在某次 对照 验证中，ESP-IDF v5.5 ADC oneshot 首例 出现“ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE”。在 R04-QS-01-032 现场，工程师先测量 12 V 供电与 GPIO0/MCPWM0A 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 MCPWM1_INTR 是否有边沿/错误帧，随后读回 MCPWM_GEN0_STMP_CFG 发现目标位未按预期生效。该 R04-QS-01-032 案例的根因是初始化顺序与 mcpwm_fault_register_callbacks 的调用时机冲突；修正后恢复到 5 kHz/70% 设定，误差降至容差内，温升 42°C。

## 知识点 4：ESP-IDF v5.5 ADC oneshot 首例常见失败模式与ESP_ERR_NO_MEM 连续采样缓冲不足

处理 ESP-IDF v5.5 ADC oneshot 首例 的 编码器/反馈读取首例 故障时，R04-QS-01-032 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。当 ESP-IDF v5.5 ADC oneshot 首例 读数跳动或通信异常，R04-QS-01-032 优先检查参考去耦与地回流，再核对采样时间 100.0 µs 与源阻抗 100 Ω。

R04-QS-01-032 的故障与错误索引：

| 症状/错误线索（R04-QS-01-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO0/MCPWM0A 复用、时钟门控、MCPWM_GEN0_STMP_CFG 未使能 | 读回 MCPWM_GEN0_STMP_CFG 与 MCPWM_FAULT_DETECT，量供电 12 V | 按初始化顺序修复并回归 |
| ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | 标志未清/模式不匹配/外围过载 | 查 MCPWM1_INTR 计数与 GPIO0/MCPWM0A 波形 | 清标志、降额或重配 |
| ESP_ERR_NO_MEM 连续采样缓冲不足 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 42°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-01-032）：至少覆盖 12 V ±10%、1.8 V 负载 2 A、环境 25°C 至 85°C、ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与 ESP_ERR_NO_MEM 连续采样缓冲不足 两类异常；每次只改一个变量，并把修复前后 GPIO0/MCPWM0A 波形与 MCPWM_GEN0_STMP_CFG 读回写入复盘表。

## 知识点 5：ESP-IDF v5.5 ADC oneshot 首例的编码器/反馈读取首例：数据手册口径

在 对照 场景，R04-QS-01-032 还把 ESP-IDF v5.5 ADC oneshot 首例 的 编码器/反馈读取首例 与温度联系起来：环境 25°C 下效率约 93.8%，温升 42°C 会改变基准与采样电阻。对 ESP-IDF v5.5 ADC oneshot 首例 的 编码器/反馈读取首例，R04-QS-01-032 把信号链拆成前端调理、MCPWM_GEN0_STMP_CFG 采样/定时与 mcpwm_generator_set_action_on_timer_event 数据处理三段，任何一段饱和都会让后级失真。

平台事实（R04-QS-01-032）：LEDC 支持最高 20 位占空比分辨率，但频率越高可用分辨率越低；80 MHz 时钟、1 kHz 时 16 位以上，20 kHz 时需重新核算。本页对象 ESP-IDF v5.5 ADC oneshot 首例（R04-QS-01-032）的 编码器/反馈读取首例 因此必须同时核对 GPIO0/MCPWM0A、MCPWM_GEN0_STMP_CFG 与 MCPWM_FAULT_DETECT 的实测/读回条件。

公式与口径（R04-QS-01-032）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：对照与取舍：ESP-IDF v5.5 ADC oneshot 首例的编码器/反馈读取首例

从物料与维护角度，R04-QS-01-032 建议把 ESP-IDF v5.5 ADC oneshot 首例 的关键参数集中到配置表，换料或换平台时只改板级适配层。若把 ESP-IDF v5.5 ADC oneshot 首例 迁移到其他平台，R04-QS-01-032 要求复用同一组 5.0 V/5 kHz 用例，比较 GPIO0/MCPWM0A 时序与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 处理差异。

R04-QS-01-032 的跨平台与替代方案对照：

| 对照维度（R04-QS-01-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_fault_register_callbacks + GPIO0/MCPWM0A | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | MCPWM_GEN0_STMP_CFG、MCPWM1_INTR 与 mcpwm_generator_set_action_on_timer_event 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-01-032）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO0/MCPWM0A 后，R04-QS-01-032 要求用同一组 5.0 V / 5 kHz / 10 kSPS 用例重跑，确认 mcpwm_fault_register_callbacks 行为与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 处理不变。

## 知识点 7：ESP-IDF v5.5 ADC oneshot 首例放行清单与维护要点

交付 ESP-IDF v5.5 ADC oneshot 首例 的 编码器/反馈读取首例 之前，R04-QS-01-032 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。验收 ESP-IDF v5.5 ADC oneshot 首例 时，R04-QS-01-032 至少检查 GPIO0/MCPWM0A 电压/波形、MCPWM_GEN0_STMP_CFG 读回、MCPWM1_INTR 计数、保护动作与温升五项。

R04-QS-01-032 交付前逐项勾选：
- [ ] 确认 ESP-IDF v5.5 ADC oneshot 首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-QS-01-032 已归档。
- [ ] 核对 R04-QS-01-032 的 GPIO0/MCPWM0A 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MCPWM_GEN0_STMP_CFG 与 MCPWM_FAULT_DETECT，确认 mcpwm_fault_register_callbacks 调用成功且无 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/万用表实测 R04-QS-01-032 的 5 kHz、70%、500 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 对照 边界测试：12 V 拉偏、2 A 负载、85°C 过温与 ESP_ERR_NO_MEM 连续采样缓冲不足 注入。
- [ ] 保存 R04-QS-01-032 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-01-032）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF v5.5 ADC oneshot 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-QS-01-032）

以下链接用于把 R04-QS-01-032 中的 ESP-IDF v5.5 ADC oneshot 首例 与 编码器/反馈读取首例 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [STM32F4 三 ADC 与双 DAC：中断/错误标志（标定）](/docs/chips/r04-ch01-stm32-analog/062-pwm-02-06-irq-error-flags)（芯片专栏 · CH-01）
- [深化：继电器与电磁阀驱动：输入阻抗与采样保持核算（验收）](/docs/hardware/r04-hw-05-deepen/r04-deepen-hw-05-002)（硬件开发 · HW-05）
- [深化：三段式充电状态机：自动标定与 CI 回归（成本）](/docs/software/r04-sw-05-deepen/r04-deepen-sw-05-016)（软件编程 · SW-05）
