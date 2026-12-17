---
category: reference
deepened_batch: RF-05
deepened_from: reference/rf-05-deepen/001-shenhua-obj15-asp23.md
deepened_in: 第2层R08
description: 《内存泄漏错误：时序图阅读与标注（验收）》的AI 模型/精度/内存/延迟表：面向 RF-05 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-RF-05-002）。
round: R08
sources:
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
tags:
- round/r08
- r08
- reference
- rf-05
- 显示音频摄像头边缘AI
- topic/edge-ai
- edge-ai
- topic/npu
- npu
- topic/quantization
- quantization
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- topic/production
- production
- platform/bench
- extra_deepen
title: 深化：内存泄漏错误：时序图阅读与标注（验收）：AI 模型/精度/内存/延迟表（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：内存泄漏错误：时序图阅读与标注（验收）：AI 模型/精度/内存/延迟表（压测）

> 适用边界：R08-RF-05-002 讨论 《内存泄漏错误：时序图阅读与标注（验收）》 的 AI 模型/精度/内存/延迟表，ESP32-S3 向量指令，0.05 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.25 M 参数/4.42 MB，内存 8192 MB，带宽 0.161 GB/s，单帧推理 649.45 ms，功耗 1.21 W，超出边界须按新条件重算。

R08-RF-05-002 索引：ref-ai-model-perf-table；AI 模型/精度/内存/延迟表；压测；《内存泄漏错误：时序图阅读与标注（验收）》；tb_power_analyzer；tb_scope_bw；measure_inference_latency；measure_temperature；CH2/AI_READY；CH3_falling；trigger_missed；ac8a2f72c583；校验 752694e9f3734c80b8346678；指纹 e9303585967e43b18ea231ff。 0x752694e9f3734c80b8346678 0xe9303585967e43b18ea231ff 0xac8a2f72c583 0x752694e9f373ac8a2f。

## 知识点 1：《内存泄漏错误：时序图阅读与标注（验收）》：压测场景下的AI 模型/精度/内存/延迟表结论（R08-RF-05-002）

就 《内存泄漏错误：时序图阅读与标注（验收）》 的 AI 模型/精度/内存/延迟表 而言，R08-RF-05-002，读回 tb_scope_bw 状态，按 datasheet 留痕。就 《内存泄漏错误：时序图阅读与标注（验收）》 的 AI 模型/精度/内存/延迟表 而言，R08-RF-05-002，关注 515 mA 峰值，判据是 0.05 TOPS、649.45 ms、1.54 fps、4.42 MB、1.21 W、0.041 TOPS/W。

- 记录号：R08-RF-05-002；对象：《内存泄漏错误：时序图阅读与标注（验收）》（RF-05 / 边缘 AI 与模型推理）。
- 关键约束：读时序图先确认时间轴、信号方向和建立保持时间标注，重点关注边沿关系、等待周期与最大最小延迟，必要时用逻辑分析仪实测对照；在「内存泄漏错误」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：ESP32-S3 向量指令 0.05 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.25 M 参数/4.42 MB，内存 8192 MB，带宽 0.161 GB/s，推理 649.45 ms，功耗 1.21 W；8 MB PSRAM，ESP-DL；arena/模型头。
- 目标模式：压测；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH2/AI_READY 波形、tb_power_analyzer 读回与 0.05 TOPS、649.45 ms、1.54 fps、4.42 MB、1.21 W、0.041 TOPS/W 同时成立（R08-RF-05-002）。

- R08-RF-05-002 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《内存泄漏错误：时序图阅读与标注（验收）》（RF-05）：读时序图先确认时间轴、信号方向和建立保持时间标注，重点关注边沿关系、等待周期与最大最小延迟，必要时用逻辑分析仪实测对照；在「内存泄漏错误」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：ESP32-S3 向量指令 0.05 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.25 M 参数/4.42 MB，内存 8192 MB，带宽 0.161 GB/s，推理 649.45 ms，功耗 1.21 W；8 MB PSRAM，ESP-DL；arena/模型头 |
| F2 关键条件 | ESP32-S3 向量指令，0.05 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.25 M 参数/4.42 MB，内存 8192 MB，带宽 0.161 GB/s，单帧推理 649.45 ms，功耗 1.21 W |
| F3 寄存器/配置 | tb_power_analyzer 与 tb_scope_bw；接口调用 measure_inference_latency / measure_temperature |
| F4 引脚/通道 | CH2/AI_READY；中断/事件 CH3_falling |
| F5 异常与边界 | trigger_missed；sample_rate_overflow |
| F6 公式/判据 | 吞吐上限=1000/649.45=1.54 fps；能效=0.05/1.21=0.041 TOPS/W；模型/内存=4.42/8192=0.05%；权重流=4.42 MB/649.45 ms=6.8 MB/s（0.007 GB/s），占带宽 4.23%；输入像素=224×224=50176 |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-RF-05-002 |
| F8 资料与版本 | Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX9；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：AI 模型/精度/内存/延迟表最终检查：《内存泄漏错误：时序图阅读与标注（验收）》（R08-RF-05-002）

R08-RF-05-002 的维护提示：改动 CH2/AI_READY 或 tb_power_analyzer 后重跑 ESP32-S3 向量指令/INT8/649.45 ms/1.21 W 用例。R08-RF-05-002 复核 0.05 TOPS、649.45 ms、1.54 fps、4.42 MB、1.21 W、0.041 TOPS/W 的口径：手册、公式与台架三列分记。

- R08-RF-05-002 交付前逐项勾选：
- [ ] 确认 《内存泄漏错误：时序图阅读与标注（验收）》 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-RF-05-002 已归档。
- [ ] 核对 R08-RF-05-002 的 CH2/AI_READY 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_power_analyzer 与 tb_scope_bw，确认 measure_inference_latency 调用成功且无 trigger_missed。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-RF-05-002 的 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.42 MB 模型、内存 8192 MB、649.45 ms、1.21 W 与 0.05 TOPS、649.45 ms、1.54 fps、4.42 MB、1.21 W、0.041 TOPS/W。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、满载/断电与异常注入、sample_rate_overflow 注入。
- [ ] 保存 R08-RF-05-002 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-RF-05-002 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-RF-05-002）：Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范；寄存器、引脚、多媒体参数均为面向 《内存泄漏错误：时序图阅读与标注（验收）》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：代码路径：《内存泄漏错误：时序图阅读与标注（验收）》的AI 模型/精度/内存/延迟表（R08-RF-05-002）

在 R08-RF-05-002 中，《内存泄漏错误：时序图阅读与标注（验收）》 的 AI 模型/精度/内存/延迟表，保存 CH2/AI_READY 波形，超时 100 ms。R08-RF-05-002 要求保留 CH2/AI_READY 波形、tb_power_analyzer 读回与 0.05 TOPS、649.45 ms、1.54 fps、4.42 MB、1.21 W、0.041 TOPS/W 日志。

- 可复现步骤（R08-RF-05-002）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-RF-05-002 的 RF-05 基线与 2026-12-17 资料版本。
2. 核对 CH2/AI_READY 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_power_analyzer、tb_scope_bw，调用 measure_inference_latency 并立即读回。
4. 以 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.42 MB 模型、内存 8192 MB、649.45 ms、1.21 W 条件触发数据流/采集/推理测试，保存 CH2/AI_READY 波形或日志与 measure_temperature 输出，按 R08-RF-05-002 记录 0.05 TOPS、649.45 ms、1.54 fps、4.42 MB、1.21 W、0.041 TOPS/W。
5. 注入 trigger_missed 对应异常，确认 CH3_falling 计数、恢复动作与恢复时间符合本页故障树（R08-RF-05-002）。

- 主代码示例（R08-RF-05-002，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R08-RF-05-002 | 《内存泄漏错误：时序图阅读与标注（验收）》 | AI 模型/精度/内存/延迟表 | ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.42 MB 模型、内存 8192 MB、649.45 ms、1.21 W
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_power_analyzer reg2=tb_scope_bw pin=CH2/AI_READY irq=CH3_falling
set -uo pipefail
# 触发/采集：measure_inference_latency / measure_temperature；错误：trigger_missed / sample_rate_overflow
echo "case=R08-RF-05-002 bench value=6494 pin=CH2/AI_READY timeout_ms=100"
python3 - <<'PY'
print("R08-RF-05-002", "metric", "0.05 TOPS、649.45 ms、1.54 fps、4.42 MB、1.21 W、0.041 TOPS/W")
print("errors", "trigger_missed", "sample_rate_overflow")
PY
```

- 配套台架/跟踪检查命令（R08-RF-05-002，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-RF-05-002 台架/跟踪检查：《内存泄漏错误：时序图阅读与标注（验收）》 / AI 模型/精度/内存/延迟表
# 期望：ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.42 MB 模型、内存 8192 MB、649.45 ms、1.21 W；tb_power_analyzer 读回与写入一致，CH2/AI_READY 波形/电平正常
# 若失败：先查 tb_scope_bw 状态位、trigger_missed 与 sample_rate_overflow，再记录 ESP32-S3 向量指令，0.05 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.25 M 参数/4.42 MB，内存 8192 MB，带宽 0.161 GB/s，单帧推理 649.45 ms，功耗 1.21 W
echo "case=R08-RF-05-002 batch=RF-05 topic=edge-ai pin=CH2/AI_READY irq=CH3_falling tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 复盘 R08-RF-05-002：《内存泄漏错误：时序图阅读与标注（验收）》 在 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.42 MB 模型、内存 8192 MB、649.45 ms、1.21 W 下偶发失败，错误 trigger_missed；日志对齐定位到 tb_scope_bw 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：《内存泄漏错误：时序图阅读与标注（验收）》跨平台对照与选型（R08-RF-05-002）

记录 R08-RF-05-002 显示 《内存泄漏错误：时序图阅读与标注（验收）》 的 AI 模型/精度/内存/延迟表，核对 trigger_missed 处理差异，复测 0.05 TOPS、649.45 ms、1.54 fps、4.42 MB、1.21 W、0.041 TOPS/W。记录 R08-RF-05-002 显示 《内存泄漏错误：时序图阅读与标注（验收）》 的 AI 模型/精度/内存/延迟表，先对齐 5.0 V 与 CH2/AI_READY，对照 measure_temperature 能力。

- R08-RF-05-002 的跨平台与替代方案对照：

| 对照维度（R08-RF-05-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_inference_latency + CH2/AI_READY | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 0.05 TOPS、649.45 ms、1.54 fps、4.42 MB、1.21 W、0.041 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_power_analyzer、CH3_falling 与 measure_temperature 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-RF-05-002 所引 Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.42 MB 模型、内存 8192 MB、649.45 ms、1.21 W 回归 measure_inference_latency 与 trigger_missed。

- 兼容提醒（R08-RF-05-002）：核对 CH2/AI_READY 复用、tb_power_analyzer/tb_scope_bw 位域与 CH3_falling 语义，升级后按同一组用例重跑。

## 知识点 5：《内存泄漏错误：时序图阅读与标注（验收）》：故障定位与保护动作（R08-RF-05-002）

R08-RF-05-002 处理 《内存泄漏错误：时序图阅读与标注（验收）》 的 AI 模型/精度/内存/延迟表 时，回溯 CH3_falling 抢占，保存 CH2/AI_READY 波形。R08-RF-05-002 处理 《内存泄漏错误：时序图阅读与标注（验收）》 的 AI 模型/精度/内存/延迟表 时，排除外设与负载，避免盲换模块。

- R08-RF-05-002 的故障与错误索引：

| 症状/错误线索（R08-RF-05-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、CH2/AI_READY 存储/时钟异常 | 读回 tb_power_analyzer，核对 measure_inference_latency 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| trigger_missed | tensor arena/内存不足、DMA 缓冲重叠 | 查 CH3_falling 与内存统计、抓 CH2/AI_READY 日志 | 缩小模型/缓冲或改内存布局 |
| sample_rate_overflow | 量化校准偏差、前后处理不一致、超时 | 记录 0.05 TOPS、649.45 ms、1.54 fps、4.42 MB、1.21 W、0.041 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.42 MB 模型、内存 8192 MB、649.45 ms、1.21 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-RF-05-002 的边界测试覆盖 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.42 MB 模型、内存 8192 MB、649.45 ms、1.21 W 与 trigger_missed / sample_rate_overflow，每次只改一个变量并保留前后证据。

- 边界清单（R08-RF-05-002）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 trigger_missed 与 sample_rate_overflow；修复前后写回复盘表。

## 知识点 6：《内存泄漏错误：时序图阅读与标注（验收）》原理与AI 模型/精度/内存/延迟表机制（R08-RF-05-002）

围绕 《内存泄漏错误：时序图阅读与标注（验收）》 的 AI 模型/精度/内存/延迟表，R08-RF-05-002，用 CH2/AI_READY 解释 CH3_falling，读回 tb_scope_bw 确认。R08-RF-05-002 面向 《内存泄漏错误：时序图阅读与标注（验收）》 的 AI 模型/精度/内存/延迟表，核对 在「内存泄漏错误」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构 约束，按 datasheet 记录。

- 平台事实（R08-RF-05-002）：比较不同量化/加速器时必须固定模型版本、输入尺寸、batch=1、环境温度与散热条件，报告 P50/P95 延迟与每帧能耗，而非单次最快值。
- 补充事实（R08-RF-05-002）：AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。
- 对象与接口（R08-RF-05-002）：《内存泄漏错误：时序图阅读与标注（验收）》 须同时核对 CH2/AI_READY、tb_power_analyzer 与 tb_scope_bw 的读回条件。
- 公式展开（R08-RF-05-002）：吞吐上限=1000/649.45=1.54 fps；能效=0.05/1.21=0.041 TOPS/W；模型/内存=4.42/8192=0.05%；权重流=4.42 MB/649.45 ms=6.8 MB/s（0.007 GB/s），占带宽 4.23%；输入像素=224×224=50176。

- R08-RF-05-002 的公式口径按 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.42 MB 模型、内存 8192 MB、649.45 ms、1.21 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-RF-05-002 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-RF-05-002） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | tb_power_analyzer、tb_scope_bw、tb_thermal_cam、tb_la_sample_rate |
| 接口调用 | measure_inference_latency、measure_power、measure_temperature、export_csv |
| 引脚/通道 | CH1/AI_TRIG、CH2/AI_READY、CH3/VDD_CORE、CH4/DDR |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。；比较不同量化/加速器时必须固定模型版本、输入尺寸、batch=1、环境温度与散热条件，报告 P50/P95 延迟与每帧能耗，而非单次最快值。 |
| 关键数值 | 加速器与模型 ESP32-S3 向量指令 0.05 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.42 MB / 内存 8192 MB，带宽 0.161 GB/s，权重流 6.8 MB/s；延迟与功耗 单帧 649.45 ms（1.54 fps），1.21 W，能效 0.041 TOPS/W；参数规模 4.25 M 参数，4.42 MB（INT8），模型/内存比 0.05% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 515 mA；具体资源以 《内存泄漏错误：时序图阅读与标注（验收）》 数据手册为准 |

- R08-RF-05-002 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-RF-05-002） | 规格/条件 |
| --- | --- |
| 加速器与模型 | ESP32-S3 向量指令 0.05 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.42 MB / 内存 8192 MB，带宽 0.161 GB/s，权重流 6.8 MB/s |
| 延迟与功耗 | 单帧 649.45 ms（1.54 fps），1.21 W，能效 0.041 TOPS/W |
| 参数规模 | 4.25 M 参数，4.42 MB（INT8），模型/内存比 0.05% |
| 环境/验收 | 供电 5 V ±5%、峰值 515 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 7：《内存泄漏错误：时序图阅读与标注（验收）》的AI 模型/精度/内存/延迟表实测与复核（R08-RF-05-002）

就 《内存泄漏错误：时序图阅读与标注（验收）》 的 AI 模型/精度/内存/延迟表 而言，R08-RF-05-002，做 30 min 稳定性，对照 2026-12-17 版本。在 R08-RF-05-002 中，《内存泄漏错误：时序图阅读与标注（验收）》 的 AI 模型/精度/内存/延迟表，保存 CH2/AI_READY 波形与 CSV，保留原始 CSV。

- R08-RF-05-002 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-RF-05-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.25 M 参数，4.42 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 0.161 GB/s | 模型占比 0.05%，权重流 6.8 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 649.45 ms | 吞吐上限 1.54 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.05 TOPS，1.21 W | 能效 0.041 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | trigger_missed | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-RF-05-002 的数值口径为 datasheet，在 ESP32-S3 向量指令 0.05 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.42 MB 模型、内存 8192 MB、649.45 ms、1.21 W 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH2/AI_READY 与 tb_scope_bw。

## 交叉链接（R08-RF-05-002）

> 以下链接把 R08-RF-05-002 中的 《内存泄漏错误：时序图阅读与标注（验收）》 与 AI 模型/精度/内存/延迟表 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [PAM8403 3 W D 类功放模块：故障根因与复位恢复（对照）](/docs/hardware/r08-hw08-wiring-test/039-audio-08-18-hw-fault-rootcause)（硬件开发 · HW-08）
- [Zephyr 视频队列与丢帧策略：自动化测试/仿真与 CI（验收）](/docs/software/r08-sw08-rtos-network-multimedia/012-camera-09-15-sw-test-sim-ci)（软件编程 · SW-08）
- [边缘 AI 路线·STM32N6 NPU 与缓存：常见卡点与突破路径（干扰）](/docs/course/r08-cr08-edge-ai-route/046-edge-ai-02-14-course-stuck-points)（课程路线 · CR-08）
- 原页互链：[内存泄漏错误：时序图阅读与标注（验收）](/docs/reference/rf-05-deepen/001-shenhua-obj15-asp23)（同栏目基础页，R08 独立深化对应原页）
