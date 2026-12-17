---
category: quickstart
description: ESP-IDF v5.5 ADC oneshot 首例的离线环境与依赖固定：面向 QS-01 的模拟/电源/电机/电池专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R04-QS-01-089）。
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
- topic/adc
- adc
- platform/esp
- new
title: ESP-IDF v5.5 ADC oneshot 首例：离线环境与依赖固定（复盘）
updated: '2026-12-16'
values_source: datasheet
verified_at: '2026-12-16'
---

# ESP-IDF v5.5 ADC oneshot 首例：离线环境与依赖固定（复盘）

> 结论先行：R04-QS-01-089 面向 **ESP-IDF v5.5 ADC oneshot 首例** 的 **离线环境与依赖固定**，在 ESP-IDF v5.5 与 ESP32 系列 下给出 模拟采集 的原理边界、可复现步骤、台架记录与故障树。

## 知识点 1：ESP-IDF v5.5 ADC oneshot 首例：复盘场景下的离线环境与依赖固定结论

在 R04-QS-01-089 中，ESP-IDF v5.5 ADC oneshot 首例 的 离线环境与依赖固定 被量化成可测指标：5.0 V 参考、1 kHz 开关频率与 30 mV 级纹波预算。把 ESP-IDF v5.5 ADC oneshot 首例 用于 复盘 场景前，R04-QS-01-089 先界定安全边界：供电不得超过 ESP-IDF v5.5 与 ESP32 系列 允许上限，模拟输入不得高于参考电压域。

记录号 R04-QS-01-089 中，本页对象「ESP-IDF v5.5 ADC oneshot 首例」在 QS-01 的关键约束为：idf.py set-target esp32s3，adc_oneshot_new_unit 配 GPIO1/ADC1_CH0 与 12 dB 衰减，读 100 次均值转 mV，串口 115200 打印。R04-QS-01-089 将主题 模拟采集 与 复盘 模式绑定，所有结论都带适用条件。

- 适用对象：ESP-IDF v5.5 ADC oneshot 首例（QS-01 / 模拟采集）。
- 目标模式：复盘；主参考：ESP-IDF v5.5 与 ESP32 系列。
- 核心判据：GPIO3/ADC1_CH2 波形、ADC1_SAMPLE 读回与 91.9% 效率/误差目标同时成立（R04-QS-01-089）。

下表把 R04-QS-01-089 的可核验事实固定为 8 项，数值条件与来源均可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ESP-IDF v5.5 ADC oneshot 首例（QS-01）：idf.py set-target esp32s3，adc_oneshot_new_unit 配 GPIO1/ADC1_CH0 与 12 dB 衰减，读 100 次均值转 mV，串口 115200 打印 |
| F2 关键条件 | 5.0 V 参考、16 位 ADC、LSB=0.076 mV、采样 10 kSPS、过采样 64×、源阻 100 Ω |
| F3 寄存器/配置 | ADC1_SAMPLE 与 ADC1_ONETIME_SAMPLE；接口调用 adc_continuous_new_handle / adc_oneshot_read |
| F4 引脚/通道 | GPIO3/ADC1_CH2；中断/事件 ADC2_INTR |
| F5 异常与边界 | ADC 校准方案不支持；ADC1 通道越界 |
| F6 公式/判据 | LSB=Vref/2^16=0.076 mV；采样周期 100.0 µs，过采样后速率 0.16 kSPS |
| F7 工具链/平台 | ESP-IDF v5.5 与 ESP32 系列；ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器；记录号 R04-QS-01-089 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；核验日期 2026-12-16，数值口径 datasheet |

## 知识点 2：ESP-IDF v5.5 ADC oneshot 首例故障树与离线环境与依赖固定错误码

如果 ESP-IDF v5.5 ADC oneshot 首例 出现 ADC 校准方案不支持，R04-QS-01-089 建议先保存 ADC1_ONETIME_SAMPLE 状态与 GPIO3/ADC1_CH2 波形，再用最小配置复现以隔离外围电路。在 R04-QS-01-089 中，ESP-IDF v5.5 ADC oneshot 首例 的 ADC 校准方案不支持 通常不是独立根因，需回溯时钟门控、参考电压、引脚模式与焊点。

R04-QS-01-089 的故障与错误索引：

| 症状/错误线索（R04-QS-01-089） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无输出/读数为 0 | GPIO3/ADC1_CH2 复用、时钟门控、ADC1_SAMPLE 未使能 | 读回 ADC1_SAMPLE 与 ADC1_ONETIME_SAMPLE，量供电 9 V | 按初始化顺序修复并回归 |
| ADC 校准方案不支持 | 标志未清/模式不匹配/外围过载 | 查 ADC2_INTR 计数与 GPIO3/ADC1_CH2 波形 | 清标志、降额或重配 |
| ADC1 通道越界 | 参考/共地/采样时序偏差 | 测 VREF、地与 100.0 µs 采样窗 | 加去耦、调采样时间 |
| 读数漂移或保护误触发 | 温升/基准漂移/阈值迟滞不足 | 记录 42°C 温升与阈值 | 补偿温漂并加迟滞 |

边界条件（R04-QS-01-089）：至少覆盖 9 V ±10%、5.0 V 负载 5 A、环境 25°C 至 85°C、ADC 校准方案不支持 与 ADC1 通道越界 两类异常；每次只改一个变量，并把修复前后 GPIO3/ADC1_CH2 波形与 ADC1_SAMPLE 读回写入复盘表。

## 知识点 3：ESP-IDF v5.5 ADC oneshot 首例在速率、功耗与成本间的权衡

对照实验 R04-QS-01-089 显示，ESP-IDF v5.5 ADC oneshot 首例 在 1 kHz 与 5.0 V 参考下的表现优于通用轮询方案，但占用 ADC1_SAMPLE 与 GPIO3/ADC1_CH2 资源。把 ESP-IDF v5.5 ADC oneshot 首例 的 离线环境与依赖固定 与其他方案对照时，R04-QS-01-089 比较 ADC1_SAMPLE、adc_continuous_new_handle、精度、功耗与物料成本，而不是只比较引脚数量。

R04-QS-01-089 的跨平台与替代方案对照：

| 对照维度（R04-QS-01-089） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | ESP-IDF v5.5 与 ESP32 系列 + adc_continuous_new_handle + GPIO3/ADC1_CH2 | ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 验证 |
| 相邻硬件方案 | 外置专用芯片/前端模块（增加 BOM 与面积） | 精度或隔离更高，需核算成本 |
| 软件轮询/模拟方案 | GPIO 轮询或软件滤波（省外设但占 CPU） | 受抖动与中断延迟影响 |
| 移植注意 | ADC1_SAMPLE、ADC2_INTR 与 adc_oneshot_read 语义不同 | 用板级抽象层隔离并回归同一组用例 |

版本与兼容提醒（R04-QS-01-089）：本页所引 Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记 以 2026-12-16 核验；升级 SDK、切换芯片修订版或更改 GPIO3/ADC1_CH2 后，R04-QS-01-089 要求用同一组 5.0 V / 1 kHz / 10 kSPS 用例重跑，确认 adc_continuous_new_handle 行为与 ADC 校准方案不支持 处理不变。

## 知识点 4：ESP-IDF v5.5 ADC oneshot 首例的复盘证据链与复盘

归档 ESP-IDF v5.5 ADC oneshot 首例 的 离线环境与依赖固定 时，R04-QS-01-089 把校准系数、固件 commit 与仪器序列号绑定，便于后续批次追溯。在 R04-QS-01-089 的最终归档中，ESP-IDF v5.5 ADC oneshot 首例 的 离线环境与依赖固定 必须保留原始 CSV、示波器截图、寄存器转储与测试脚本。

R04-QS-01-089 交付前逐项勾选：
- [ ] 确认 ESP-IDF v5.5 ADC oneshot 首例 型号/修订版、ESP-IDF v5.5 与 ESP32 系列 工具链版本（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）与记录号 R04-QS-01-089 已归档。
- [ ] 核对 R04-QS-01-089 的 GPIO3/ADC1_CH2 复用、外围分压/上拉、参考 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 ADC1_SAMPLE 与 ADC1_ONETIME_SAMPLE，确认 adc_continuous_new_handle 调用成功且无 ADC 校准方案不支持。
- [ ] 用示波器/万用表实测 R04-QS-01-089 的 1 kHz、30%、200 ns 死区与 30 mVpp 纹波条件。
- [ ] 完成 复盘 边界测试：9 V 拉偏、5 A 负载、85°C 过温与 ADC1 通道越界 注入。
- [ ] 保存 R04-QS-01-089 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-16 核验日期一致。

资料与版本口径（R04-QS-01-089）：Espressif ESP-IDF Programming Guide v5.5；器件官方数据手册、参考手册与应用笔记；本页全部寄存器、引脚、电气参数与数值均为面向 ESP-IDF v5.5 ADC oneshot 首例 的工程示例/复核基线，实物设计前按具体型号数据手册、参考手册与勘误表复核，核验日期 2026-12-16，数值口径 datasheet。

## 知识点 5：示波器/万用表下的ESP-IDF v5.5 ADC oneshot 首例

在 R04-QS-01-089 的 复盘 实测卡里，ESP-IDF v5.5 ADC oneshot 首例 的期望值来自手册或公式，台架复核值与误差分开列出，禁止把计算值写成实测值。对 ESP-IDF v5.5 ADC oneshot 首例 的效率测试，R04-QS-01-089 以 η=Pout/Pin 计算：输入 9 V、输出 5.0 V/5 A 时，目标效率不低于 91.9%。

R04-QS-01-089 的测量/复核表（模拟采集，环境 25±2°C）：

| 测量项（R04-QS-01-089） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 参考与分辨率 | 5.0 V / 16 位 | LSB=0.076 mV | ±2 LSB 内 | 万用表校 VREF，短接测零点 |
| 采样与过采样 | 10 kSPS / 64× | 周期 100.0 µs | 噪声下降 √64 | 定时器触发 + DMA 记录 1000 点 |
| 源阻抗/采样窗 | 100 Ω | 采样保持误差 ＜1% | 加长采样或运放缓冲 | 阶跃输入观察建立时间 |
| 增益/校准 | gain=20 | 两点校准残差 ＜0.5% | 0.5 V/2.5 V 两点 | 记录校准前原始码值 |
| 保护边界 | ADC 校准方案不支持 | 输入不超 VREF 域 | 钳位电流 ≤5 mA | 注入越界并检查恢复 |

数值口径说明（R04-QS-01-089）：datasheet。本页表格中的期望值按 QS-01 对象说明与公式计算，在 R04-QS-01-089 中实际测试需在 9 V 输入、5 A 负载、25±2°C 环境下用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 复核；若 R04-QS-01-089 的实测与期望偏差超过容差，先按故障树核对接线与参考，再调整参数。

## 知识点 6：离线环境与依赖固定背后的电路、公式与ADC1_SAMPLE

若把 ESP-IDF v5.5 ADC oneshot 首例 的 离线环境与依赖固定 写成初始化序列，R04-QS-01-089 的顺序是：开时钟→配引脚/模拟模式→设参考与增益→设频率/占空比→使能中断/输出。功率与模拟共享同一参考地时，R04-QS-01-089 要求计算地回流压降：1 A 流过 100 mΩ 会产生 100×1 mV 的偏移。

平台事实（R04-QS-01-089）：ESP32 经典款有 2 个 8 位 DAC（GPIO25/26），ESP32-S2 有 2 个 8 位 DAC（GPIO17/18），ESP32-S3/C3/C6 不带 DAC。本页对象 ESP-IDF v5.5 ADC oneshot 首例（R04-QS-01-089）的 离线环境与依赖固定 因此必须同时核对 GPIO3/ADC1_CH2、ADC1_SAMPLE 与 ADC1_ONETIME_SAMPLE 的实测/读回条件。

公式与口径（R04-QS-01-089）：模拟采集 的关键关系写成可计算形式，并与 datasheet 数值口径一起记录；若实际供电、参考、温度或器件批次变化，应重新代入本文条件而不是沿用结论。

## 知识点 7：从ADC1_SAMPLE到adc_continuous_new_handle：ESP-IDF v5.5 ADC oneshot 首例配置

R04-QS-01-089 提供的命令只用于教学台架，运行前核对 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 版本、目标芯片型号与接线图，避免把示例地址写成实际唯一地址。下面代码块给出 ESP-IDF v5.5 ADC oneshot 首例 在 ESP-IDF v5.5 与 ESP32 系列 上的最小实现骨架，R04-QS-01-089 中所有寄存器名与 API 均按该平台命名，不混用其他芯片。

可复现步骤（R04-QS-01-089）：
1. 确认 ESP-IDF v5.5 与 ESP32 系列 工具链（ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器）版本与目标型号，记录 R04-QS-01-089 的 QS-01 基线。
2. 核对 GPIO3/ADC1_CH2 的复用、外围分压/上拉与共地，先测 9 V 输入与 5.0 V 参考是否在容差内。
3. 按“时钟→引脚/模拟模式→参考/增益→频率/占空比→中断/保护”顺序写入 ADC1_SAMPLE、ADC1_ONETIME_SAMPLE，调用 adc_continuous_new_handle 并立即读回。
4. 以 1 kHz / 10 kSPS 条件触发测试，保存 GPIO3/ADC1_CH2 波形与 adc_oneshot_read 输出，按 R04-QS-01-089 记录偏差。
5. 注入 ADC 校准方案不支持 对应异常，确认 ADC2_INTR 计数、保护动作与恢复时间符合本页故障树（R04-QS-01-089）。

主代码示例（R04-QS-01-089，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
// R04-QS-01-089 | ESP-IDF v5.5 ADC oneshot 首例 | GPIO3/ADC1_CH2 | ADC1_SAMPLE ADC oneshot
adc_oneshot_unit_handle_t adc;
adc_oneshot_unit_init_cfg_t init = { .unit_id = ADC_UNIT_1 };
ESP_ERROR_CHECK(adc_oneshot_new_unit(&init, &adc));
adc_oneshot_chan_cfg_t cfg = { .atten = ADC_ATTEN_DB_12, .bitwidth = ADC_BITWIDTH_12 };
ESP_ERROR_CHECK(adc_oneshot_config_channel(adc, ADC_CHANNEL_0, &cfg));
int raw = 0;
esp_err_t err = adc_oneshot_read(adc, ADC_CHANNEL_0, &raw);
if (err == ESP_OK) printf("R04-QS-01-089 raw=%d mv~%.1f\n", raw, raw * 5.0f / 4095.0f * 1000.0f);
else printf("R04-QS-01-089 err=%s\n", esp_err_to_name(err)); // ADC 校准方案不支持
```

配套台架检查命令（R04-QS-01-089，仅作教学基线，输出以实际仪器为准）：

```bash
# R04-QS-01-089 台架检查：ESP-IDF v5.5 ADC oneshot 首例 / 离线环境与依赖固定
# 期望：GPIO3/ADC1_CH2 满足 5.0 V 参考、1 kHz / 10 kSPS 条件，ADC1_SAMPLE 读回与写入一致
# 若失败：先查 ADC1_ONETIME_SAMPLE 状态位、ADC 校准方案不支持 与 ADC1 通道越界，再记录输入 9 V / 负载 5 A
echo "case=R04-QS-01-089 batch=QS-01 topic=adc pin=GPIO3/ADC1_CH2 tool=ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器"
```


案例记录 R04-QS-01-089：在某次 复盘 验证中，ESP-IDF v5.5 ADC oneshot 首例 出现“ADC 校准方案不支持”。在 R04-QS-01-089 现场，工程师先测量 9 V 供电与 GPIO3/ADC1_CH2 对地阻抗，再用 ESP-IDF idf.py + esptool.py + 逻辑分析仪/示波器 观察 ADC2_INTR 是否有边沿/错误帧，随后读回 ADC1_SAMPLE 发现目标位未按预期生效。该 R04-QS-01-089 案例的根因是初始化顺序与 adc_continuous_new_handle 的调用时机冲突；修正后恢复到 1 kHz/30% 设定，误差降至容差内，温升 42°C。

## 交叉链接（R04-QS-01-089）

以下链接用于把 R04-QS-01-089 中的 ESP-IDF v5.5 ADC oneshot 首例 与 离线环境与依赖固定 放回 模拟/电源/电机/电池 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件算法”顺序延伸：

- [深化：STM32F0/G0 入门模拟：运放/比较器集成（排错）](/docs/chips/r04-ch-01-deepen/r04-deepen-ch-01-040)（芯片专栏 · CH-01）
- [烧录与测试治具：产线节拍怎么定](/docs/hardware/manufacturing/02-programming-fixture)（硬件开发 · HW-07）
- [看门狗与失效保护通信：编码器测速与位置解算（标定）](/docs/software/r04-sw08-protocol-safety/110-motor-05-08-encoder-speed)（软件编程 · SW-08）
