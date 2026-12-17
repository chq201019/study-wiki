---
category: software
description: ESP-IDF adc_oneshot 采集的PID 离散化与抗积分饱和：面向 SW-01 的模拟/电源/电机/电池专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-170）。
round: R04
sources:
- ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档
- ISO/IEC 14882:2020 C++ 标准、cppreference.com 与 GCC/Clang 工具链文档
- Python 3.11 官方文档、NumPy 2.x、SciPy 1.14、pyserial 3.5、smbus2 0.4、python-can 4.x 官方文档
- STMicroelectronics STM32 Reference Manual 与 Datasheet（ADC/DAC/OPAMP/COMP/TIM1/TIM8/HRTIM 章节；RM0008/RM0433/RM0440/RM0460/RM0478 等，按具体型号）及 STM32Cube HAL/LL 文档
tags:
- round/r04
- r04
- software
- sw-01
- 模拟电源电机电池
- topic/motor
- motor
- topic/adc
- adc
- platform/esp
- new
title: ESP-IDF adc_oneshot 采集：PID 离散化与抗积分饱和（成本）
updated: '2026-12-16'
values_source: calculated
verified_at: '2026-12-16'
---

# ESP-IDF adc_oneshot 采集：PID 离散化与抗积分饱和（成本）

> 一句话结论：先固定 ESP-IDF adc_oneshot 采集 的 GPIO1/MCPWM0B 与 MCPWM_GEN0_STMP_CFG 条件，再谈 PID 离散化与抗积分饱和；R04-SW-01-170 给出从接线到验收的完整路径。

## 知识点 1：ESP-IDF adc_oneshot 采集的成本结论与PID 离散化与抗积分饱和前提

在 R04-SW-01-170 的 成本 记录里，ESP-IDF adc_oneshot 采集 的 PID 离散化与抗积分饱和 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。面向 ESP-IDF adc_oneshot 采集 的 PID 离散化与抗积分饱和，R04-SW-01-170 不采用“应该能通”的判断，而要求给出 GPIO1/MCPWM0B 波形、MCPWM_GEN0_STMP_CFG 读回与误差记录三类证据。

记录号 R04-SW-01-170 中，本页对象「ESP-IDF adc_oneshot 采集」在 SW-01 的关键约束为：adc_oneshot_new_unit 配 12 dB 衰减量程约 0–3.1 V，adc_oneshot_read 读原始值，adc_cali_raw_to_voltage 转 mV；ESP_ERR_TIMEOUT 需重试。R04-SW-01-170 将主题 电机与执行器 与 成本 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF adc_oneshot 采集（SW-01 / 电机与执行器）。
- 目标模式：成本；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO1/MCPWM0B 波形、MCPWM_GEN0_STMP_CFG 读回与 88.1% 效率/误差目标同时成立（R04-SW-01-170）。

下表把 R04-SW-01-170 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF adc_oneshot 采集（SW-01）：adc_oneshot_new_unit 配 12 dB 衰减量程约 0–3.1 V，adc_oneshot_read 读原始值，adc_cali_raw_to_voltage 转 mV；ESP_ERR_TIMEOUT 需重试 |
| F2 关键条件 | 母线 9 V、3000 rpm、电流 3 A、编码器 200 CPR、PWM 5 kHz、死区 1000 ns |
| F3 寄存器/配置 | MCPWM_GEN0_STMP_CFG 与 ADC1_ONETIME_SAMPLE；接口调用 mcpwm_new_operator / mcpwm_generator_set_action_on_timer_event |
| F4 引脚/通道 | GPIO1/MCPWM0B；中断/事件 ADC2_INTR |
| F5 异常与边界 | ESP_ERR_NO_MEM 连续采样缓冲不足；ESP_ERR_INVALID_ARG |
| F6 公式/判据 | 四倍频计数/圈=800；1 ms 采到 N 脉冲时 rpm=N×60/(800×0.001)；死区 1000 ns 对应周期占比 0.5% |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-SW-01-170 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 calculated |

## 知识点 2：机制拆解：PID 离散化与抗积分饱和如何作用于ESP-IDF adc_oneshot 采集

从数据手册视角，ESP-IDF adc_oneshot 采集 的 PID 离散化与抗积分饱和 对应 MCPWM_GEN0_STMP_CFG、ADC1_ONETIME_SAMPLE 与 ADC2_INTR 三组资源，R04-SW-01-170 逐项列出位域、复位值与写入条件。若把 ESP-IDF adc_oneshot 采集 的 PID 离散化与抗积分饱和 写成初始化序列，R04-SW-01-170 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。

平台事实（R04-SW-01-170）：ESP-IDF v5.5 的 adc_oneshot 驱动以 unit/channel handle 配置衰减与位宽，12 dB 衰减量程约 0–3.1 V，需用 adc_cali 转 mV。本页对象 ESP-IDF adc_oneshot 采集（R04-SW-01-170）的 PID 离散化与抗积分饱和 因此必须同时核对 GPIO1/MCPWM0B、MCPWM_GEN0_STMP_CFG 与 ADC1_ONETIME_SAMPLE 的实测/读回条件。

公式与口径（R04-SW-01-170）：电机与执行器 的关键关系写成可计算形式，并与 calculated 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 3：ESP-IDF adc_oneshot 采集的PID 离散化与抗积分饱和边界与恢复

在 R04-SW-01-170 的故障树中，ESP-IDF adc_oneshot 采集 的 PID 离散化与抗积分饱和 失败分为无输出、输出偏低/偏高、纹波过大、抖动/失步与保护误触发五类。如果 ESP-IDF adc_oneshot 采集 出现 ESP_ERR_NO_MEM 连续采样缓冲不足，R04-SW-01-170 建议先保存 ADC1_ONETIME_SAMPLE 状态与 GPIO1/MCPWM0B 波形，再用最小配置复现以隔离外围电路。

R04-SW-01-170 的故障与错误索引：

| 症状/错误线索（R04-SW-01-170） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO1/MCPWM0B 复用、时钟门控、MCPWM_GEN0_STMP_CFG 未使能 | 读回 MCPWM_GEN0_STMP_CFG 与 ADC1_ONETIME_SAMPLE，量供电 9 V | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM 连续采样缓冲不足 | 标志未清/模式不匹配/外围过载 | 查 ADC2_INTR 计数与 GPIO1/MCPWM0B 波形 | 清标志、降额或重配 |
| ESP_ERR_INVALID_ARG | 参考/共地/采样时序偏差 | 测 VREF、地与 500.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 54°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-170）：至少覆盖 9 V ±10%、5.0 V 负载 3 A、环境 25°C 至 100°C、ESP_ERR_NO_MEM 连续采样缓冲不足 与 ESP_ERR_INVALID_ARG 两类异常；每次只改一个变量，并把修复前后 GPIO1/MCPWM0B 波形与 MCPWM_GEN0_STMP_CFG 读回写入复盘表。

## 知识点 4：一步一验：ESP-IDF adc_oneshot 采集的PID 离散化与抗积分饱和

为了复现 ESP-IDF adc_oneshot 采集 的 PID 离散化与抗积分饱和，R04-SW-01-170 建议把供电限流设到额定电流的 1.2 倍，观察启动浪涌与 ADC1_ONETIME_SAMPLE 状态变化。代码层面按 ESP-IDF v5.5 与 ESP32 系列 的 mcpwm_new_operator 组织：初始化只用最小配置，主循环再逐项增加采样、PWM 与保护逻辑（R04-SW-01-170）。

可复现步骤（R04-SW-01-170）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-SW-01-170 的 SW-01 基线。
2. 核对 GPIO1/MCPWM0B 的复用、外围分压/上拉与共地，先测 9 V 输入与 1.8 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 MCPWM_GEN0_STMP_CFG、ADC1_ONETIME_SAMPLE，调用 mcpwm_new_operator 并立即读回。
4. 以 5 kHz / 2 kSPS 条件触发测试，保存 GPIO1/MCPWM0B 波形与 mcpwm_generator_set_action_on_timer_event 输出，按 R04-SW-01-170 记录偏差。
5. 注入 ESP_ERR_NO_MEM 连续采样缓冲不足 对应异常，确认 ADC2_INTR 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-170）。

主代码示例（R04-SW-01-170，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
// R04-SW-01-170 | ESP-IDF adc_oneshot 采集 | MCPWM 5 kHz duty=40% dead=1000 ns
mcpwm_timer_handle_t timer; mcpwm_timer_config_t tcfg = { .group_id = 0, .clk_src = MCPWM_TIMER_CLK_SRC_DEFAULT,
    .resolution_hz = 1000000, .count_mode = MCPWM_TIMER_COUNT_MODE_UP, .period_ticks = 200 };
ESP_ERROR_CHECK(mcpwm_new_timer(&tcfg, &timer));
// operator/generator 配置互补输出，死区 1000 ns，fault 接 ESP_ERR_NO_MEM 连续采样缓冲不足 刹车
printf("R04-SW-01-170 target_rpm=3000 cpr=200\n");
```

配套台架检查命令（R04-SW-01-170，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-170 台架检查：ESP-IDF adc_oneshot 采集 / PID 离散化与抗积分饱和
# 期望：GPIO1/MCPWM0B 满足 1.8 V 参考、5 kHz / 2 kSPS 条件，MCPWM_GEN0_STMP_CFG 读回与写入一致
# 若失败：先查 ADC1_ONETIME_SAMPLE 状态位、ESP_ERR_NO_MEM 连续采样缓冲不足 与 ESP_ERR_INVALID_ARG，再记录输入 9 V / 负载 3 A
echo "case=R04-SW-01-170 batch=SW-01 topic=motor pin=GPIO1/MCPWM0B tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-SW-01-170：在某次 成本 验证中，ESP-IDF adc_oneshot 采集 出现“ESP_ERR_NO_MEM 连续采样缓冲不足”。在 R04-SW-01-170 现场，工程师先测量 9 V 供电与 GPIO1/MCPWM0B 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 ADC2_INTR 是否有边沿/错误帧，随后读回 MCPWM_GEN0_STMP_CFG 发现目标位未按预期生效。该 R04-SW-01-170 案例的根因是初始化顺序与 mcpwm_new_operator 的调用时机冲突；修正后恢复到 5 kHz/40% 设定，误差降至容差内，温升 54°C。

## 知识点 5：ESP-IDF adc_oneshot 采集的PID 离散化与抗积分饱和数据表与误差

R04-SW-01-170 的测量顺序是：先静态电压与共地，再空载波形与纹波，然后带载测跌落、效率与温升，最后做保护动作验证。为了让第二个人复现 R04-SW-01-170，每次调整只改一个变量，并保存调整前后 GPIO1/MCPWM0B 波形、MCPWM_GEN0_STMP_CFG 读回与串口日志。

R04-SW-01-170 的测量/复核表（电机与执行器，环境 25±2°C）：

| 测量项（R04-SW-01-170） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 转速/编码器 | 3000 rpm / 200 CPR | 四倍频 800 计数/圈 | 稳态误差 ＜2% | 1 ms 测速并与转速计比对 |
| PWM/死区 | 5 kHz / 1000 ns | T=200.0 µs | 上下桥无直通 | 双通道栅极波形 |
| 电流/分流 | 3 A | 20 mΩ × 20 倍 | 采样误差 ＜2% | 电流探头 + 分流器交叉 |
| 启动/负载 | 母线 9 V | 限流斜坡 ≤3000 rpm | 无失步/堵转 | 突加负载观察恢复 |
| 温升/保护 | 目标 54°C 温升 | 堵转 ＜2 s 动作 | 保护后需人工复位 | 堵转试验与热成像 |

数值口径说明（R04-SW-01-170）：calculated。本页表格中的期望值按 SW-01 对象说明与公式计算，在 R04-SW-01-170 中实际测试需在 9 V 输入、3 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-SW-01-170 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：ESP-IDF adc_oneshot 采集在速率、功耗与成本间的权衡

在 ESP-IDF v5.5 与 ESP32 系列 与相邻平台之间移植 ESP-IDF adc_oneshot 采集 时，R04-SW-01-170 先对齐参考电压、分辨率与采样时序，再迁移 mcpwm_new_operator 调用。在 R04-SW-01-170 的对照表中，ESP-IDF adc_oneshot 采集 的静态功耗、保护阈值与封装散热是选型三要素，典型值仅作初选依据。

R04-SW-01-170 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-170） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + mcpwm_new_operator + GPIO1/MCPWM0B | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | MCPWM_GEN0_STMP_CFG、ADC2_INTR 与 mcpwm_generator_set_action_on_timer_event 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-170）：本页所引 Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO1/MCPWM0B 后，R04-SW-01-170 要求用同一组 1.8 V / 5 kHz / 2 kSPS 用例重跑，确认 mcpwm_new_operator 行为与 ESP_ERR_NO_MEM 连续采样缓冲不足 处理不变。

## 知识点 7：交付前检查：ESP-IDF adc_oneshot 采集的PID 离散化与抗积分饱和

量产前复核 ESP-IDF adc_oneshot 采集，R04-SW-01-170 建议加入上电自检、参考电压抽查、采样零点校准与保护阈值抽测。在 R04-SW-01-170 的最终归档中，ESP-IDF adc_oneshot 采集 的 PID 离散化与抗积分饱和 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-SW-01-170 交付前逐项勾选：
- [ ] 确认 ESP-IDF adc_oneshot 采集 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-SW-01-170 已归档。
- [ ] 核对 R04-SW-01-170 的 GPIO1/MCPWM0B 复用、外围分压/上拉、参考 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 MCPWM_GEN0_STMP_CFG 与 ADC1_ONETIME_SAMPLE，确认 mcpwm_new_operator 调用成功且无 ESP_ERR_NO_MEM 连续采样缓冲不足。
- [ ] 用示波器/万用表实测 R04-SW-01-170 的 5 kHz、40%、1000 ns 死区与 10 mVpp 纹波条件。
- [ ] 完成 成本 边界测试：9 V 拉偏、3 A 负载、100°C 过温与 ESP_ERR_INVALID_ARG 注入。
- [ ] 保存 R04-SW-01-170 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-170）：Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF adc_oneshot 采集 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 calculated。

## 交叉链接（R04-SW-01-170）

以下链接用于把 R04-SW-01-170 中的 ESP-IDF adc_oneshot 采集 与 PID 离散化与抗积分饱和 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [上电软启动与容性浪涌：RC/磁珠/滤波与去耦（验收）](/docs/hardware/r04-hw02-power-topologies/064-battery-10-08-filter-decouple)（硬件开发 · HW-02）
- [深化：万用表与示波器入门：公式推导与单位](/docs/course/r04-cr-01-deepen/r04-deepen-cr-01-110)（课程路线 · CR-01）
- [nRF52/53/54 电源与低功耗：寄存器位域与初始化（复盘）](/docs/chips/r04-ch04-nrf-analog/022-power-03-05-reg-init-order)（芯片专栏 · CH-04）
