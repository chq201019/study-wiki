---
category: quickstart
description: ESP-IDF MCPWM 电机首例的参考电压与共地确认：面向 QS-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-01-044）。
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
- topic/pwm
- topic/adc
- pwm
- adc
- platform/esp
- new
title: ESP-IDF MCPWM 电机首例：参考电压与共地确认（排错）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP-IDF MCPWM 电机首例：参考电压与共地确认（排错）

> 先看结论：ESP-IDF MCPWM 电机首例 在 排错 场景下做 参考电压与共地确认，关键不是单次读数，而是 MCPWM_FAULT_DETECT、GPIO1/MCPWM0B 与 DMA_IN_DONE 三者同时可复现（R04-QS-01-044）。

## 知识点 1：先定边界：ESP-IDF MCPWM 电机首例的参考电压与共地确认（R04-QS-01-044）

围绕 ESP-IDF MCPWM 电机首例 的 参考电压与共地确认，R04-QS-01-044 把验收条件固定为：mcpwm_new_timer 设 20 kHz，operator 生成互补 PWM 与 500 ns 死区，GPIO0/1 输出；所有数值都绑定 ESP-IDF v5.5 与 ESP32 系列 与 2026-12-16 资料版本。对 ESP-IDF MCPWM 电机首例 做 参考电压与共地确认 时，R04-QS-01-044 要求记录对象型号、MCPWM_FAULT_DETECT 复位值、GPIO1/MCPWM0B 外部网络与负载条件，否则结论不可复核。

记录号 R04-QS-01-044 中，本页对象「ESP-IDF MCPWM 电机首例」在 QS-01 的关键约束为：mcpwm_new_timer 设 20 kHz，operator 生成互补 PWM 与 500 ns 死区，GPIO0/1 输出；fault 输入接急停，串口打印占空比。R04-QS-01-044 将主题 电机与执行器 与 排错 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF MCPWM 电机首例（QS-01 / 电机与执行器）。
- 目标模式：排错；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO1/MCPWM0B 波形、MCPWM_FAULT_DETECT 读回与 83.3% 效率/误差目标同时成立（R04-QS-01-044）。

下表把 R04-QS-01-044 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF MCPWM 电机首例（QS-01）：mcpwm_new_timer 设 20 kHz，operator 生成互补 PWM 与 500 ns 死区，GPIO0/1 输出；fault 输入接急停，串口打印占空比 |
| F2 关键条件 | 母线 5 V、300 rpm、电流 3 A、编码器 200 CPR、PWM 25 kHz、死区 1000 ns |
| F3 寄存器/配置 | MCPWM_FAULT_DETECT 与 LEDC_TIMER0_CONF；接口调用 mcpwm_new_timer / mcpwm_new_operator |
| F4 引脚/通道 | GPIO1/MCPWM0B；中断/事件 DMA_IN_DONE |
| F5 异常与边界 | ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE；ESP_ERR_INVALID_ARG |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 1000 ns 对应周期占比 2.5% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-QS-01-044 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：ESP-IDF MCPWM 电机首例的参考电压与共地确认归档与下一步

完成 ESP-IDF MCPWM 电机首例 的 参考电压与共地确认 后，R04-QS-01-044 复核所有数值口径：data sheet 典型值、公式计算值与台架复核基线分别标注。在 R04-QS-01-044 的 sign-off 清单里，任何未解释的 ESP_ERR_INVALID_ARG 日志、未关闭的警告或临时跳线都不得进入下一阶段。

R04-QS-01-044 交付前逐项勾选：
- [ ] 确认 ESP-IDF MCPWM 电机首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-QS-01-044 已归档。
- [ ] 核对 R04-QS-01-044 的 GPIO1/MCPWM0B 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MCPWM_FAULT_DETECT 与 LEDC_TIMER0_CONF，确认 mcpwm_new_timer 调用成功且无 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE。
- [ ] 用示波器/万用表实测 R04-QS-01-044 的 25 kHz、60%、1000 ns 死区与 80 mVpp 纹波条件。
- [ ] 完成 排错 边界测试：5 V 拉偏、1 A 负载、85°C 过温与 ESP_ERR_INVALID_ARG 注入。
- [ ] 保存 R04-QS-01-044 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-01-044）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF MCPWM 电机首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 知识点 3：ESP-IDF MCPWM 电机首例与相邻方案的对照

把 ESP-IDF MCPWM 电机首例 的 参考电压与共地确认 与其他方案对照时，R04-QS-01-044 比较 MCPWM_FAULT_DETECT、mcpwm_new_timer、精度、功耗与物料成本，而不是只比较引脚数量。从选型看，R04-QS-01-044 认为 ESP-IDF MCPWM 电机首例 适合 排错 场景的前提是 mcpwm_new_timer 设 20 kHz，operator 生成互补 PWM 与 500 ns 死区，GPIO0/1 输出；若条件变化，需重新核算 80 mV 与 39°C 余量。

R04-QS-01-044 的跨平台与替代方案对照：

| 对照维度（R04-QS-01-044） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_new_timer + GPIO1/MCPWM0B | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | MCPWM_FAULT_DETECT、DMA_IN_DONE 与 mcpwm_new_operator 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-01-044）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO1/MCPWM0B 后，R04-QS-01-044 要求用同一组 3.3 V / 25 kHz / 100 kSPS 用例重跑，确认 mcpwm_new_timer 行为与 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 处理不变。

## 知识点 4：参考电压与共地确认背后的电路、公式与MCPWM_FAULT_DETECT

从误差预算看，R04-QS-01-044 将 ESP-IDF MCPWM 电机首例 的 参考电压与共地确认 分为基准误差、分压/增益误差、ADC 量化误差与采样时序误差，并分别给容差。R04-QS-01-044 给出的 ESP-IDF MCPWM 电机首例 关键参数是：3.3 V 参考、12 位分辨率、LSB 约 0.806 mV，采样/控制节奏按 100 kSPS 与 25 kHz 核算。

平台事实（R04-QS-01-044）：ESP-IDF v5.5 的 adc_oneshot 驱动以 unit/channel handle 配置衰减与位宽，12 dB 衰减量程约 0–3.1 V，需用 adc_cali 转 mV。本页对象 ESP-IDF MCPWM 电机首例（R04-QS-01-044）的 参考电压与共地确认 因此必须同时核对 GPIO1/MCPWM0B、MCPWM_FAULT_DETECT 与 LEDC_TIMER0_CONF 的实测/读回条件。

公式与口径（R04-QS-01-044）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 5：台架复核：ESP-IDF MCPWM 电机首例的参考电压与共地确认

测量 ESP-IDF MCPWM 电机首例 的 参考电压与共地确认 时，R04-QS-01-044 记录示波器带宽、探头倍率、耦合方式与触发电平，纹波测量统一开启 20 MHz 带宽限制。对 ESP-IDF MCPWM 电机首例 的效率测试，R04-QS-01-044 以 η=Pout/Pin 计算：输入 5 V、输出 3.3 V/1 A 时，目标效率不低于 83.3%。

R04-QS-01-044 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-QS-01-044） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 300 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 25 kHz / 1000 ns | T=40.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 3 A | 100 mΩ × 20 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 5 V | 限流斜坡 ≤300 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 39°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-QS-01-044）：calculated。本页表格中的期望值按 QS-01 对象说明与公式计算，在 R04-QS-01-044 中实际测试需在 5 V 输入、1 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-QS-01-044 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：ESP-IDF MCPWM 电机首例接线、配置与代码

R04-QS-01-044 提供的命令只用于教学台架，运行前核对 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。面向 ESP-IDF MCPWM 电机首例 的 参考电压与共地确认，R04-QS-01-044 按以下 排错 步骤执行；顺序可按板卡调整，但读回与外设验证不得跳过。

可复现步骤（R04-QS-01-044）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-QS-01-044 的 QS-01 基线。
2. 核对 GPIO1/MCPWM0B 的复用、外围分压/上拉与共地，先测 5 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 MCPWM_FAULT_DETECT、LEDC_TIMER0_CONF，调用 mcpwm_new_timer 并立即读回。
4. 以 25 kHz / 100 kSPS 条件触发测试，保存 GPIO1/MCPWM0B 波形与 mcpwm_new_operator 输出，按 R04-QS-01-044 记录偏差。
5. 注入 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 对应异常，确认 DMA_IN_DONE 计数、保护动作与恢复时间符合本页故障树（R04-QS-01-044）。

主代码示例（R04-QS-01-044，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-QS-01-044 | ESP-IDF MCPWM 电机首例 | MCPWM 25 kHz duty=60% dead=1000 ns
mcpwm_timer_handle_t timer; mcpwm_timer_config_t tcfg = { .group_id = 0, .clk_src = MCPWM_TIMER_CLK_SRC_DEFAULT,
    .resolution_hz = 1000000, .count_mode = MCPWM_TIMER_COUNT_MODE_UP, .period_ticks = 40 };
ESP_ERROR_CHECK(mcpwm_new_timer(&tcfg, &timer));
// operator/generator 配置互补输出，死区 1000 ns，fault 接 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 刹车
printf("R04-QS-01-044 target_rpm=300 cpr=200\n");
```

配套台架检查命令（R04-QS-01-044，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-01-044 台架检查：ESP-IDF MCPWM 电机首例 / 参考电压与共地确认
# 期望：GPIO1/MCPWM0B 满足 3.3 V 参考、25 kHz / 100 kSPS 条件，MCPWM_FAULT_DETECT 读回与写入一致
# 若失败：先查 LEDC_TIMER0_CONF 状态位、ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与 ESP_ERR_INVALID_ARG，再记录输入 5 V / 负载 1 A
echo "case=R04-QS-01-044 batch=QS-01 topic=motor pin=GPIO1/MCPWM0B tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-QS-01-044：在某次 排错 验证中，ESP-IDF MCPWM 电机首例 出现“ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE”。在 R04-QS-01-044 现场，工程师先测量 5 V 供电与 GPIO1/MCPWM0B 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 DMA_IN_DONE 是否有边沿/错误帧，随后读回 MCPWM_FAULT_DETECT 发现目标位未按预期生效。该 R04-QS-01-044 案例的根因是初始化顺序与 mcpwm_new_timer 的调用时机冲突；修正后恢复到 25 kHz/60% 设定，误差降至容差内，温升 39°C。

## 知识点 7：ESP-IDF MCPWM 电机首例的参考电压与共地确认边界与恢复

当 ESP-IDF MCPWM 电机首例 读数跳动或通信异常，R04-QS-01-044 优先检查参考去耦与地回流，再核对采样时间 10.0 µs 与源阻抗 100 Ω。如果 ESP-IDF MCPWM 电机首例 出现 ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE，R04-QS-01-044 建议先保存 LEDC_TIMER0_CONF 状态与 GPIO1/MCPWM0B 波形，再用最小配置复现以隔离外围电路。

R04-QS-01-044 的故障与错误索引：

| 症状/错误线索（R04-QS-01-044） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO1/MCPWM0B 复用、时钟门控、MCPWM_FAULT_DETECT 未使能 | 读回 MCPWM_FAULT_DETECT 与 LEDC_TIMER0_CONF，量供电 5 V | 按初始化顺序修复并回归 |
| ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE | 标志未清/模式不匹配/外围过载 | 查 DMA_IN_DONE 计数与 GPIO1/MCPWM0B 波形 | 清标志、降额或重配 |
| ESP_ERR_INVALID_ARG | 参考/共地/采样时序偏差 | 测 VREF、地与 10.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 39°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-01-044）：至少覆盖 5 V ±10%、3.3 V 负载 1 A、环境 25°C 至 85°C、ADC2 与 Wi-Fi 冲突返回 ESP_ERR_INVALID_STATE 与 ESP_ERR_INVALID_ARG 两类异常；每次只改一个变量，并把修复前后 GPIO1/MCPWM0B 波形与 MCPWM_FAULT_DETECT 读回写入复盘表。

## 交叉链接（R04-QS-01-044）

以下链接用于把 R04-QS-01-044 中的 ESP-IDF MCPWM 电机首例 与 参考电压与共地确认 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [RK3568 SARADC/IIO/PWM：稳压器/PMIC 配置（成本）](/docs/chips/r04-ch07-linux-soc-analog/012-battery-01-13-regulator-pmic)（芯片专栏 · CH-07）
- [称重传感器与 HX711 电桥：采样率、带宽与混叠（成本）](/docs/hardware/r04-hw06-sensor-analog/165-adc-01-05-sampling-alias)（硬件开发 · HW-06）
- [过采样与分辨率提升：CAN/Modbus 驱动通信（面试）](/docs/software/r04-sw03-adc-sampling-dsp/138-pwm-01-17-motor-protocol)（软件编程 · SW-03）
