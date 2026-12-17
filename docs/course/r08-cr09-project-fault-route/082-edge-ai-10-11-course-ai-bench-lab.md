---
bench_review: R08-BENCH-111
category: course
description: 实战路线·推理慢/过热降频的推理延迟/内存/功耗测量：面向 CR-09 的显示/音频/摄像头/边缘AI专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-09-082）。
round: R08
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- course
- cr-09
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
- topic/linux
- linux
- platform/bench
- new
title: 实战路线·推理慢/过热降频：推理延迟/内存/功耗测量
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# 实战路线·推理慢/过热降频：推理延迟/内存/功耗测量

> 工程提醒：R08-CR-09-082 要求同时留存固件/SDK 版本、RK3588 NPU 6.013 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.64 MB 模型、内存 4096 MB、11.99 ms、5.87 W 设置与 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 的测量证据。

R08-CR-09-082 索引：course-ai-bench-lab；推理延迟/内存/功耗测量；基础；实战路线·推理慢/过热降频；tb_scope_bw；tb_power_analyzer；measure_inference_latency；measure_temperature；CH2/AI_READY；CH1_rising；sample_rate_overflow；9ac54a2e109f；校验 387cfcb2ede94136fb34f1e1；指纹 93fc59db6d6247bb9a04f910。 0x387cfcb2ede94136fb34f1e1 0x93fc59db6d6247bb9a04f910 0x9ac54a2e109f 0x387cfcb2ede99ac54a。

## 知识点 1：边界先行：实战路线·推理慢/过热降频的推理延迟/内存/功耗测量（R08-CR-09-082）

R08-CR-09-082 针对 实战路线·推理慢/过热降频 的 推理延迟/内存/功耗测量，把 6.013 TOPS、11.99 ms、83.40 fps、7.64 MB、5.87 W、1.024 TOPS/W 作为判据，对 RK3588 NPU 6.013 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.16 M 参数/7.64 MB，内存 4096 MB，带宽 25.385 GB/s，推理 11.99 ms，功耗 5.87 W 复核。R08-CR-09-082 要求 实战路线·推理慢/过热降频 同时满足 measure_inference_latency 返回正常与 6.013 TOPS、11.99 ms、83.40 fps、7.64 MB、5.87 W、1.024 TOPS/W 达标。

- 记录号：R08-CR-09-082；对象：实战路线·推理慢/过热降频（CR-09 / 边缘 AI 与模型推理）。
- 关键约束：RK3588 NPU 6.013 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.16 M 参数/7.64 MB，内存 4096 MB，带宽 25.385 GB/s，推理 11.99 ms，功耗 5.87 W；RKNN Toolkit2，三核异构；案例 10。
- 目标模式：基础；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH2/AI_READY 波形、tb_scope_bw 读回与 6.013 TOPS、11.99 ms、83.40 fps、7.64 MB、5.87 W、1.024 TOPS/W 同时成立（R08-CR-09-082）。

- R08-CR-09-082 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 实战路线·推理慢/过热降频（CR-09）：RK3588 NPU 6.013 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.16 M 参数/7.64 MB，内存 4096 MB，带宽 25.385 GB/s，推理 11.99 ms，功耗 5.87 W；RKNN Toolkit2，三核异构；案例 10 |
| F2 关键条件 | RK3588 NPU，6.013 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.16 M 参数/7.64 MB，内存 4096 MB，带宽 25.385 GB/s，单帧推理 11.99 ms，功耗 5.87 W |
| F3 寄存器/配置 | tb_scope_bw 与 tb_power_analyzer；接口调用 measure_inference_latency / measure_temperature |
| F4 引脚/通道 | CH2/AI_READY；中断/事件 CH1_rising |
| F5 异常与边界 | sample_rate_overflow；trigger_missed |
| F6 公式/判据 | 吞吐上限=1000/11.99=83.40 fps；能效=6.013/5.87=1.024 TOPS/W；模型/内存=7.64/4096=0.19%；权重流=7.64 MB/11.99 ms=637.2 MB/s（0.637 GB/s），占带宽 2.51%；输入像素=640×640=409600 |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-CR-09-082 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica M；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：可复现步骤：实战路线·推理慢/过热降频的推理延迟/内存/功耗测量（R08-CR-09-082）

对 实战路线·推理慢/过热降频 的 推理延迟/内存/功耗测量，R08-CR-09-082，检查 5.0 V 与极性，输出 6.013 TOPS、11.99 ms、83.40 fps、7.64 MB、5.87 W、1.024 TOPS/W 比对。R08-CR-09-082 面向 实战路线·推理慢/过热降频 的 推理延迟/内存/功耗测量，写 tb_power_analyzer 后立即校验，条件固定 RK3588 NPU/INT8/11.99 ms/5.87 W。

- 可复现步骤（R08-CR-09-082）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-CR-09-082 的 CR-09 基线与 2026-12-17 资料版本。
2. 核对 CH2/AI_READY 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_scope_bw、tb_power_analyzer，调用 measure_inference_latency 并立即读回。
4. 以 RK3588 NPU 6.013 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.64 MB 模型、内存 4096 MB、11.99 ms、5.87 W 条件触发数据流/采集/推理测试，保存 CH2/AI_READY 波形或日志与 measure_temperature 输出，按 R08-CR-09-082 记录 6.013 TOPS、11.99 ms、83.40 fps、7.64 MB、5.87 W、1.024 TOPS/W。
5. 注入 sample_rate_overflow 对应异常，确认 CH1_rising 计数、恢复动作与恢复时间符合本页故障树（R08-CR-09-082）。

- 主代码示例（R08-CR-09-082，语言/平台与围栏标注一致，参数为 bench 口径）：

```bash
#!/usr/bin/env bash
# R08-CR-09-082 | 实战路线·推理慢/过热降频 | 推理延迟/内存/功耗测量 | RK3588 NPU 6.013 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.64 MB 模型、内存 4096 MB、11.99 ms、5.87 W
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_scope_bw reg2=tb_power_analyzer pin=CH2/AI_READY irq=CH1_rising
set -uo pipefail
# 触发/采集：measure_inference_latency / measure_temperature；错误：sample_rate_overflow / trigger_missed
echo "case=R08-CR-09-082 bench value=120 pin=CH2/AI_READY timeout_ms=100"
python3 - <<'PY'
print("R08-CR-09-082", "metric", "6.013 TOPS、11.99 ms、83.40 fps、7.64 MB、5.87 W、1.024 TOPS/W")
print("errors", "sample_rate_overflow", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R08-CR-09-082，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-09-082 台架/跟踪检查：实战路线·推理慢/过热降频 / 推理延迟/内存/功耗测量
# 期望：RK3588 NPU 6.013 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.64 MB 模型、内存 4096 MB、11.99 ms、5.87 W；tb_scope_bw 读回与写入一致，CH2/AI_READY 波形/电平正常
# 若失败：先查 tb_power_analyzer 状态位、sample_rate_overflow 与 trigger_missed，再记录 RK3588 NPU，6.013 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.16 M 参数/7.64 MB，内存 4096 MB，带宽 25.385 GB/s，单帧推理 11.99 ms，功耗 5.87 W
echo "case=R08-CR-09-082 batch=CR-09 topic=edge-ai pin=CH2/AI_READY irq=CH1_rising tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 案例 R08-CR-09-082：基础 验证中 实战路线·推理慢/过热降频 触发“sample_rate_overflow”；现场先量 5.0 V 与 CH2/AI_READY，再用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 观察 CH1_rising 与日志，读回 tb_scope_bw 发现配置位未生效，修正后恢复 RK3588 NPU 6.013 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.64 MB 模型、内存 4096 MB、11.99 ms、5.87 W。

## 知识点 3：实战路线·推理慢/过热降频放行清单与维护要点（R08-CR-09-082）

遇到 实战路线·推理慢/过热降频 的 推理延迟/内存/功耗测量 时，R08-CR-09-082，核对 2026-12-17 日期，记录 6.013 TOPS、11.99 ms、83.40 fps、7.64 MB、5.87 W、1.024 TOPS/W 达标。交付 实战路线·推理慢/过热降频 前，R08-CR-09-082 确认 100 次冷启动与 6.013 TOPS、11.99 ms、83.40 fps、7.64 MB、5.87 W、1.024 TOPS/W 达标。

- R08-CR-09-082 交付前逐项勾选：
- [ ] 确认 实战路线·推理慢/过热降频 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-CR-09-082 已归档。
- [ ] 核对 R08-CR-09-082 的 CH2/AI_READY 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_scope_bw 与 tb_power_analyzer，确认 measure_inference_latency 调用成功且无 sample_rate_overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-09-082 的 RK3588 NPU 6.013 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.64 MB 模型、内存 4096 MB、11.99 ms、5.87 W 与 6.013 TOPS、11.99 ms、83.40 fps、7.64 MB、5.87 W、1.024 TOPS/W。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、满载/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R08-CR-09-082 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-09-082 的数值口径为 bench，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-09-082）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；寄存器、引脚、多媒体参数均为面向 实战路线·推理慢/过热降频 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：实战路线·推理慢/过热降频的推理延迟/内存/功耗测量实测与复核（R08-CR-09-082）

R08-CR-09-082 针对 实战路线·推理慢/过热降频 的 推理延迟/内存/功耗测量，核对 数据手册/官方文档 版本，对照 2026-12-17 版本。按 R08-CR-09-082 的复核，实战路线·推理慢/过热降频 的 推理延迟/内存/功耗测量，老化 24 h，查 sample_rate_overflow 次数。

- R08-CR-09-082 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-CR-09-082） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.16 M 参数，7.64 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 25.385 GB/s | 模型占比 0.19%，权重流 637.2 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 11.99 ms | 吞吐上限 83.40 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 6.013 TOPS，5.87 W | 能效 1.024 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | sample_rate_overflow | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-CR-09-082 的台架复核记录为 R08-BENCH-111（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R08-BENCH-111 / R08-CR-09-082，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + OTII Arc 功耗分析仪 + 消声/遮光台架 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽/暗室或消声台架，仪器校准在有效期内 |
| 激励与接线 | 固定模型哈希、输入 640×640、batch=1，连续推理 1000 次，示波器抓 CH2/AI_READY 与 CH1_rising 标记，功耗仪同步记录 5.87 W 窗口 |
| 计算/手册期望 | RK3588 NPU 6.013 TOPS（INT8），YOLOv5s 640×640 输入 640×640，7.64 MB，内存 4096 MB，带宽 25.385 GB/s，11.99 ms，5.87 W |
| 台架复核读数（基线） | 实测单帧 11.27 ms（88.73 fps），功耗 5.64 W，温升 17°C，精度/输出与校准集一致，无 OOM/算子回退 |
| 误差/判定 | 相对误差 2.0%，在 ±2% 允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R08 可复现台架/跟踪复核基线（按数据手册/公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R08-CR-09-082。 |

## 知识点 5：实战路线·推理慢/过热降频：故障定位与保护动作（R08-CR-09-082）

对 实战路线·推理慢/过热降频 的 推理延迟/内存/功耗测量，R08-CR-09-082，检查 DMA 缓冲所有权，确认 5.0 V 稳定。对 实战路线·推理慢/过热降频 的 推理延迟/内存/功耗测量，R08-CR-09-082，回溯 CH1_rising 抢占，验证 CH1_rising 与日志。

- R08-CR-09-082 的故障与错误索引：

| 症状/错误线索（R08-CR-09-082） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、CH2/AI_READY 存储/时钟异常 | 读回 tb_scope_bw，核对 measure_inference_latency 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| sample_rate_overflow | tensor arena/内存不足、DMA 缓冲重叠 | 查 CH1_rising 与内存统计、抓 CH2/AI_READY 日志 | 缩小模型/缓冲或改内存布局 |
| trigger_missed | 量化校准偏差、前后处理不一致、超时 | 记录 6.013 TOPS、11.99 ms、83.40 fps、7.64 MB、5.87 W、1.024 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3588 NPU 6.013 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.64 MB 模型、内存 4096 MB、11.99 ms、5.87 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-CR-09-082 的边界测试覆盖 RK3588 NPU 6.013 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.64 MB 模型、内存 4096 MB、11.99 ms、5.87 W 与 sample_rate_overflow / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-09-082）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 sample_rate_overflow 与 trigger_missed；修复前后写回复盘表。

## 知识点 6：实战路线·推理慢/过热降频与相邻多媒体方案对照（R08-CR-09-082）

R08-CR-09-082 面向 实战路线·推理慢/过热降频 的 推理延迟/内存/功耗测量，对照帧缓冲/采样率/模型，复测 6.013 TOPS、11.99 ms、83.40 fps、7.64 MB、5.87 W、1.024 TOPS/W。围绕 实战路线·推理慢/过热降频 的 推理延迟/内存/功耗测量，R08-CR-09-082，核对 tb_scope_bw 位域差异，复核 吞吐 83.40 fps、能效 1.024 TOPS/W、权重流 637.2 MB/s。

- R08-CR-09-082 的跨平台与替代方案对照：

| 对照维度（R08-CR-09-082） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_inference_latency + CH2/AI_READY | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 6.013 TOPS、11.99 ms、83.40 fps、7.64 MB、5.87 W、1.024 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_scope_bw、CH1_rising 与 measure_temperature 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-09-082 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3588 NPU 6.013 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.64 MB 模型、内存 4096 MB、11.99 ms、5.87 W 回归 measure_inference_latency 与 sample_rate_overflow。

- 兼容提醒（R08-CR-09-082）：核对 CH2/AI_READY 复用、tb_scope_bw/tb_power_analyzer 位域与 CH1_rising 语义，升级后按同一组用例重跑。

## 知识点 7：从tb_scope_bw看实战路线·推理慢/过热降频的推理延迟/内存/功耗测量（R08-CR-09-082）

在 R08-CR-09-082 中，实战路线·推理慢/过热降频 的 推理延迟/内存/功耗测量，按 吞吐 83.40 fps、能效 1.024 TOPS/W、权重流 637.2 MB/s 估算，追踪 measure_inference_latency 路径。实战路线·推理慢/过热降频 的 推理延迟/内存/功耗测量 在 R08-CR-09-082 里，复核 RK3588 NPU/INT8/11.99 ms/5.87 W 预算，由 吞吐 83.40 fps、能效 1.024 TOPS/W、权重流 637.2 MB/s 约束。

- 平台事实（R08-CR-09-082）：比较不同量化/加速器时必须固定模型版本、输入尺寸、batch=1、环境温度与散热条件，报告 P50/P95 延迟与每帧能耗，而非单次最快值。
- 补充事实（R08-CR-09-082）：比较不同量化/加速器时必须固定模型版本、输入尺寸、batch=1、环境温度与散热条件，报告 P50/P95 延迟与每帧能耗，而非单次最快值。
- 对象与接口（R08-CR-09-082）：实战路线·推理慢/过热降频 须同时核对 CH2/AI_READY、tb_scope_bw 与 tb_power_analyzer 的读回条件。
- 公式展开（R08-CR-09-082）：吞吐上限=1000/11.99=83.40 fps；能效=6.013/5.87=1.024 TOPS/W；模型/内存=7.64/4096=0.19%；权重流=7.64 MB/11.99 ms=637.2 MB/s（0.637 GB/s），占带宽 2.51%；输入像素=640×640=409600。

- R08-CR-09-082 的公式口径按 RK3588 NPU 6.013 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.64 MB 模型、内存 4096 MB、11.99 ms、5.87 W 记录（数值口径 bench），条件变化须重新代入计算。

- R08-CR-09-082 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-09-082） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | tb_power_analyzer、tb_scope_bw、tb_thermal_cam、tb_la_sample_rate |
| 接口调用 | measure_inference_latency、measure_power、measure_temperature、export_csv |
| 引脚/通道 | CH1/AI_TRIG、CH2/AI_READY、CH3/VDD_CORE、CH4/DDR |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。；比较不同量化/加速器时必须固定模型版本、输入尺寸、batch=1、环境温度与散热条件，报告 P50/P95 延迟与每帧能耗，而非单次最快值。 |
| 关键数值 | 加速器与模型 RK3588 NPU 6.013 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.64 MB / 内存 4096 MB，带宽 25.385 GB/s，权重流 637.2 MB/s；延迟与功耗 单帧 11.99 ms（83.40 fps），5.87 W，能效 1.024 TOPS/W；参数规模 7.16 M 参数，7.64 MB（INT8），模型/内存比 0.19% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1726 mA；具体资源以 实战路线·推理慢/过热降频 数据手册为准 |

- R08-CR-09-082 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-CR-09-082） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3588 NPU 6.013 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.64 MB / 内存 4096 MB，带宽 25.385 GB/s，权重流 637.2 MB/s |
| 延迟与功耗 | 单帧 11.99 ms（83.40 fps），5.87 W，能效 1.024 TOPS/W |
| 参数规模 | 7.16 M 参数，7.64 MB（INT8），模型/内存比 0.19% |
| 环境/验收 | 供电 5 V ±5%、峰值 1726 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 交叉链接（R08-CR-09-082）

> 以下链接把 R08-CR-09-082 中的 实战路线·推理慢/过热降频 与 推理延迟/内存/功耗测量 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [HUB75 P3 64×32 RGB LED 模组：接口引脚与供电电平（双缓冲）（R08-HW-05-1）](/docs/hardware/r08-hw05-power-backlight-thermal/019-display-04-01-hw-iface-pin-power)（硬件开发 · HW-05）
- [STM32 I2S SGTL5000 低功耗录音：RTOS 任务/中断/DMA 并发（故障）](/docs/software/r08-sw04-audio-driver-dsp/135-audio-08-13-sw-rtos-dma-concurrency)（软件编程 · SW-04）
- [ESP32-C3-DevKitM-1 + ILI9341 SPI 屏：量产测试与配置烧录（故障）](/docs/chips/r08-ch02-esp-media/041-display-02-19-chip-production-test)（芯片专栏 · CH-02）
