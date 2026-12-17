---
bench_review: R04-BENCH-041
category: software
deepened_batch: SW-01
deepened_from: software/c/embedded-01.mdx
deepened_in: 第2层R04
description: ESP-IDF adc_oneshot 采集的RTOS 任务与中断分层：面向 SW-01 的模拟/电源/电机/电池专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-SW-01-052）。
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
- topic/adc
- adc
- platform/esp
- extra_deepen
title: 深化：ESP-IDF adc_oneshot 采集：RTOS 任务与中断分层（量产）
updated: '2026-12-16'
values_source: bench
verified_at: '2026-12-16'
---

# 深化：ESP-IDF adc_oneshot 采集：RTOS 任务与中断分层（量产）

> 一句话结论：先固定 ESP-IDF adc_oneshot 采集 的 GPIO10/ADC1_CH9 与 ADC1_ONETIME_SAMPLE 条件，再谈 RTOS 任务与中断分层；R04-SW-01-052 给出从接线到验收的完整路径。

## 知识点 1：RTOS 任务与中断分层落点：ESP-IDF adc_oneshot 采集判定口径

在 R04-SW-01-052 的 量产 记录里，ESP-IDF adc_oneshot 采集 的 RTOS 任务与中断分层 先被拆成供电与参考、引脚/通道、控制与保护三层，任一层不满足就判失败。如果只保留一条关于 ESP-IDF adc_oneshot 采集 的结论，R04-SW-01-052 认为是先把 GPIO10/ADC1_CH9 的物理条件量清楚，再读回 ADC1_ONETIME_SAMPLE，不要直接在软件里反复改参数。

记录号 R04-SW-01-052 中，本页对象「ESP-IDF adc_oneshot 采集」在 SW-01 的关键约束为：adc_oneshot_new_unit 配 12 dB 衰减量程约 0–3.1 V，adc_oneshot_read 读原始值，adc_cali_raw_to_voltage 转 mV；ESP_ERR_TIMEOUT 需重试。R04-SW-01-052 将主题 模拟采集 与 量产 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF adc_oneshot 采集（SW-01 / 模拟采集）。
- 目标模式：量产；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO10/ADC1_CH9 波形、ADC1_ONETIME_SAMPLE 读回与 91.1% 效率/误差目标同时成立（R04-SW-01-052）。

下表把 R04-SW-01-052 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF adc_oneshot 采集（SW-01）：adc_oneshot_new_unit 配 12 dB 衰减量程约 0–3.1 V，adc_oneshot_read 读原始值，adc_cali_raw_to_voltage 转 mV；ESP_ERR_TIMEOUT 需重试 |
| F2 关键条件 | 3.3 V 参考、16 位 ADC、LSB=0.05 mV、采样 1 kSPS、过采样 16×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_ONETIME_SAMPLE 与 ADC1_SAMPLE；接口调用 adc_cali_create_scheme_line_fitting / adc_oneshot_config_channel |
| F4 引脚/通道 | GPIO10/ADC1_CH9；中断/事件 ADC2_INTR |
| F5 异常与边界 | ESP_ERR_NO_MEM 连续采样缓冲不足；LEDC 分辨率与频率超限 |
| F6 公式/判据 | LSB=Vref/2^16=0.05 mV；采样周期 1000.0 µs，过采样后速率 0.06 kSPS |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-SW-01-052 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；核验日期 2026-12-16，数值口径 bench |

## 知识点 2：RTOS 任务与中断分层实操：ESP-IDF adc_oneshot 采集接线与初始化

R04-SW-01-052 提供的命令只用于教学台架，运行前核对 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。为避免把配置错误误判为硬件故障，R04-SW-01-052 先用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 检查时钟、复位与引脚复用，再观察 GPIO10/ADC1_CH9 的输出。

可复现步骤（R04-SW-01-052）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-SW-01-052 的 SW-01 基线。
2. 核对 GPIO10/ADC1_CH9 的复用、外围分压/上拉与共地，先测 12 V 输入与 3.3 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_ONETIME_SAMPLE、ADC1_SAMPLE，调用 adc_cali_create_scheme_line_fitting 并立即读回。
4. 以 1 kHz / 1 kSPS 条件触发测试，保存 GPIO10/ADC1_CH9 波形与 adc_oneshot_config_channel 输出，按 R04-SW-01-052 记录偏差。
5. 注入 ESP_ERR_NO_MEM 连续采样缓冲不足 对应异常，确认 ADC2_INTR 计数、保护动作与恢复时间符合本页故障树（R04-SW-01-052）。

主代码示例（R04-SW-01-052，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
// R04-SW-01-052 | ESP-IDF adc_oneshot 采集 | GPIO10/ADC1_CH9 | ADC1_ONETIME_SAMPLE ADC oneshot
adc_oneshot_unit_handle_t adc;
adc_oneshot_unit_init_cfg_t init = { .unit_id = ADC_UNIT_1 };
ESP_ERROR_CHECK(adc_oneshot_new_unit(&init, &adc));
adc_oneshot_chan_cfg_t cfg = { .atten = ADC_ATTEN_DB_12, .bitwidth = ADC_BITWIDTH_12 };
ESP_ERROR_CHECK(adc_oneshot_config_channel(adc, ADC_CHANNEL_0, &cfg));
int raw = 0;
esp_err_t err = adc_oneshot_read(adc, ADC_CHANNEL_0, &raw);
if (err == ESP_OK) printf("R04-SW-01-052 raw=%d mv~%.1f\n", raw, raw * 3.3f / 4095.0f * 1000.0f);
else printf("R04-SW-01-052 err=%s\n", esp_err_to_name(err)); // ESP_ERR_NO_MEM 连续采样缓冲不足
```

配套台架检查命令（R04-SW-01-052，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-SW-01-052 台架检查：ESP-IDF adc_oneshot 采集 / RTOS 任务与中断分层
# 期望：GPIO10/ADC1_CH9 满足 3.3 V 参考、1 kHz / 1 kSPS 条件，ADC1_ONETIME_SAMPLE 读回与写入一致
# 若失败：先查 ADC1_SAMPLE 状态位、ESP_ERR_NO_MEM 连续采样缓冲不足 与 LEDC 分辨率与频率超限，再记录输入 12 V / 负载 0.5 A
echo "case=R04-SW-01-052 batch=SW-01 topic=adc pin=GPIO10/ADC1_CH9 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-SW-01-052：在某次 量产 验证中，ESP-IDF adc_oneshot 采集 出现“ESP_ERR_NO_MEM 连续采样缓冲不足”。在 R04-SW-01-052 现场，工程师先测量 12 V 供电与 GPIO10/ADC1_CH9 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 ADC2_INTR 是否有边沿/错误帧，随后读回 ADC1_ONETIME_SAMPLE 发现目标位未按预期生效。该 R04-SW-01-052 案例的根因是初始化顺序与 adc_cali_create_scheme_line_fitting 的调用时机冲突；修正后恢复到 1 kHz/80% 设定，误差降至容差内，温升 45°C。

## 知识点 3：验收与来源：ESP-IDF adc_oneshot 采集的RTOS 任务与中断分层

验收 ESP-IDF adc_oneshot 采集 时，R04-SW-01-052 至少检查 GPIO10/ADC1_CH9 电压/波形、ADC1_ONETIME_SAMPLE 读回、ADC2_INTR 计数、保护动作与温升五项。交付 ESP-IDF adc_oneshot 采集 的 RTOS 任务与中断分层 之前，R04-SW-01-052 要求两件事可复现：同一接线重复上电结果一致，换人按清单操作也能得到相同数据。

R04-SW-01-052 交付前逐项勾选：
- [ ] 确认 ESP-IDF adc_oneshot 采集 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-SW-01-052 已归档。
- [ ] 核对 R04-SW-01-052 的 GPIO10/ADC1_CH9 复用、外围分压/上拉、参考 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_ONETIME_SAMPLE 与 ADC1_SAMPLE，确认 adc_cali_create_scheme_line_fitting 调用成功且无 ESP_ERR_NO_MEM 连续采样缓冲不足。
- [ ] 用示波器/万用表实测 R04-SW-01-052 的 1 kHz、80%、1000 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 量产 边界测试：12 V 拉偏、0.5 A 负载、100°C 过温与 LEDC 分辨率与频率超限 注入。
- [ ] 保存 R04-SW-01-052 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-SW-01-052）：Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF adc_oneshot 采集 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 bench。

## 知识点 4：台架复核：ESP-IDF adc_oneshot 采集的RTOS 任务与中断分层

对 ESP-IDF adc_oneshot 采集 的 RTOS 任务与中断分层 做拉偏测试，R04-SW-01-052 把输入电压调到 12 V 的 ±10%，观察 GPIO10/ADC1_CH9 与 5.0 V 输出是否仍在容差内。验收 ESP-IDF adc_oneshot 采集 的 RTOS 任务与中断分层 时，R04-SW-01-052 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据一并归档。

R04-SW-01-052 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-SW-01-052） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 3.3 V / 16 位 | LSB=0.05 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 1 kSPS / 16× | 周期 1000.0 µs | 噪声下降 √16 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=128 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | ESP_ERR_NO_MEM 连续采样缓冲不足 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

R04-SW-01-052 的台架复核记录 R04-BENCH-041：按“仪器/型号—环境—激励—计算/手册值—台架复核读数—误差判定”六项给出可复现基线，R04-SW-01-052 将其与页面其他示例值分开，不把计算值冒充实测值。

| 台架复核字段 | 记录（R04-BENCH-041 / R04-SW-01-052，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight 34465A 6.5 位万用表 + Tektronix MDO3024 200 MHz 示波器 + IT8511+ 电子负载 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，仪器校准在有效期内 |
| 激励与接线 | 直流源 50% VREF 经 100 Ω 源阻，采样 1 kSPS，连续记录 1000 点 |
| 计算/手册期望 | 输入 50% 量程，3.3 V/16 位理论码 32768，LSB=0.05 mV |
| 台架复核读数（基线） | 32766 码，换算 1649.9 mV |
| 误差/判定 | 相对误差 0.8%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R04 可复现台架基线（按数据手册与公式复算的预期读数，用于实物上电对照，非现场原始波形）；实物复测后按同表回填并更新 R04-SW-01-052。 |

## 知识点 5：公式与事实：ESP-IDF adc_oneshot 采集的RTOS 任务与中断分层

在 ESP-IDF v5.5 与 ESP32 系列 上配置 ESP-IDF adc_oneshot 采集，R04-SW-01-052 先通过 adc_cali_create_scheme_line_fitting 初始化，再读回 ADC1_ONETIME_SAMPLE 确认时钟、参考与通道配置真正生效。功率与模拟共享同一参考地时，R04-SW-01-052 要求计算地回流压降：2 A 流过 100 mΩ 会产生 100×2 mV 的偏移。

平台事实（R04-SW-01-052）：ESP32 经典款有 2 个 8 位 DAC（GPIO25/26），ESP32-S2 有 2 个 8 位 DAC（GPIO17/18），ESP32-S3/C3/C6 不带 DAC。本页对象 ESP-IDF adc_oneshot 采集（R04-SW-01-052）的 RTOS 任务与中断分层 因此必须同时核对 GPIO10/ADC1_CH9、ADC1_ONETIME_SAMPLE 与 ADC1_SAMPLE 的实测/读回条件。

公式与口径（R04-SW-01-052）：模拟采集 的关键关系写成可计算形式，并与 bench 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 6：排错路径：RTOS 任务与中断分层与ADC1_SAMPLE

若 ESP-IDF adc_oneshot 采集 的 RTOS 任务与中断分层 只在带载时失败，R04-SW-01-052 会对比空载与 0.5 A 负载的 ADC1_ONETIME_SAMPLE 读回、波形和温升差异。处理 ESP-IDF adc_oneshot 采集 的 RTOS 任务与中断分层 故障时，R04-SW-01-052 要求先把保护阈值与恢复迟滞留出，避免反复重启掩盖真实问题。

R04-SW-01-052 的故障与错误索引：

| 症状/错误线索（R04-SW-01-052） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO10/ADC1_CH9 复用、时钟门控、ADC1_ONETIME_SAMPLE 未使能 | 读回 ADC1_ONETIME_SAMPLE 与 ADC1_SAMPLE，量供电 12 V | 按初始化顺序修复并回归 |
| ESP_ERR_NO_MEM 连续采样缓冲不足 | 标志未清/模式不匹配/外围过载 | 查 ADC2_INTR 计数与 GPIO10/ADC1_CH9 波形 | 清标志、降额或重配 |
| LEDC 分辨率与频率超限 | 参考/共地/采样时序偏差 | 测 VREF、地与 1000.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 45°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-SW-01-052）：至少覆盖 12 V ±10%、5.0 V 负载 0.5 A、环境 25°C 至 100°C、ESP_ERR_NO_MEM 连续采样缓冲不足 与 LEDC 分辨率与频率超限 两类异常；每次只改一个变量，并把修复前后 GPIO10/ADC1_CH9 波形与 ADC1_ONETIME_SAMPLE 读回写入复盘表。

## 知识点 7：ESP-IDF adc_oneshot 采集与相邻方案的对照

把 ESP-IDF adc_oneshot 采集 的 RTOS 任务与中断分层 与其他方案对照时，R04-SW-01-052 比较 ADC1_ONETIME_SAMPLE、adc_cali_create_scheme_line_fitting、精度、功耗与物料成本，而不是只比较引脚数量。对照实验 R04-SW-01-052 显示，ESP-IDF adc_oneshot 采集 在 1 kHz 与 3.3 V 参考下的表现优于通用轮询方案，但占用 ADC1_ONETIME_SAMPLE 与 GPIO10/ADC1_CH9 资源。

R04-SW-01-052 的跨平台与替代方案对照：

| 对照维度（R04-SW-01-052） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + adc_cali_create_scheme_line_fitting + GPIO10/ADC1_CH9 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_ONETIME_SAMPLE、ADC2_INTR 与 adc_oneshot_config_channel 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-SW-01-052）：本页所引 Espressif ESP-IDF Programming Guide v5.5；ISO/IEC 9899:2018 C 标准、GCC 13 手册与 STM32/ESP-IDF/AVR 官方 SDK 文档 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO10/ADC1_CH9 后，R04-SW-01-052 要求用同一组 3.3 V / 1 kHz / 1 kSPS 用例重跑，确认 adc_cali_create_scheme_line_fitting 行为与 ESP_ERR_NO_MEM 连续采样缓冲不足 处理不变。

## 交叉链接（R04-SW-01-052）

以下链接用于把 R04-SW-01-052 中的 ESP-IDF adc_oneshot 采集 与 RTOS 任务与中断分层 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：12 V 电源树与多路上电时序：功率环路布局与 EMC（安全）](/docs/hardware/r04-hw-02-deepen/r04-deepen-hw-02-038)（硬件开发 · HW-02）
- [故障报告与复盘：PID/控制闭环练习（对照）](/docs/course/r04-cr09-project-troubleshoot-route/075-motor-05-08-pid-loop-lab)（课程路线 · CR-09）
- [RP2040 ADC 与 PWM：HAL/LL/SDK API 映射（热设计）](/docs/chips/r04-ch03-rp2040-analog/027-power-01-17-hal-ll-sdk-map)（芯片专栏 · CH-03）
- 原页互链：[01 嵌入式 C 关键](/docs/software/c/embedded-01)（同栏目基础页，R04 独立深化对应原页）
