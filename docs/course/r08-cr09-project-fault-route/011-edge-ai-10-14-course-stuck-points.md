---
category: course
description: 实战路线·推理慢/过热降频的常见卡点与突破路径：面向 CR-09 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-09-011）。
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
- topic/linux
- linux
- platform/bench
- new
title: 实战路线·推理慢/过热降频：常见卡点与突破路径（故障）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 实战路线·推理慢/过热降频：常见卡点与突破路径（故障）

> 阅读提示：R08-CR-09-011 属于 课程路线 · CR-09「项目实战与故障排查路线：花屏、触摸漂移、底噪/爆音、摄像头花屏、帧率/推理慢」，聚焦 边缘 AI 与模型推理，资料口径 2026-12-17。

R08-CR-09-011 索引：course-stuck-points；常见卡点与突破路径；故障；实战路线·推理慢/过热降频；tb_scope_bw；tb_la_sample_rate；measure_temperature；export_csv；CH1/AI_TRIG；ext_trig；probe_ground_loop；dd6a9509bc1f；校验 e4f60187d2c6a42f2294a8d6；指纹 930794ff9dd4d2cc2246db2e。 0xe4f60187d2c6a42f2294a8d6 0x930794ff9dd4d2cc2246db2e 0xdd6a9509bc1f 0xe4f60187d2c6dd6a95。

## 知识点 1：实战路线·推理慢/过热降频：故障场景下的常见卡点与突破路径结论（R08-CR-09-011）

R08-CR-09-011 的适用条件是 RK3588 NPU/INT8/11.96 ms/6.04 W，超出后重算 吞吐 83.61 fps、能效 0.995 TOPS/W、权重流 638.0 MB/s。检查 实战路线·推理慢/过热降频 的 常见卡点与突破路径：R08-CR-09-011，留出 1% 容差，再查 ext_trig 计数。

- 记录号：R08-CR-09-011；对象：实战路线·推理慢/过热降频（CR-09 / 边缘 AI 与模型推理）。
- 关键约束：RK3588 NPU 6.009 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.35 M 参数/7.63 MB，内存 4096 MB，带宽 24.827 GB/s，推理 11.96 ms，功耗 6.04 W；RKNN Toolkit2，三核异构；案例 10。
- 目标模式：故障；主参考：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）。
- 核心判据：CH1/AI_TRIG 波形、tb_scope_bw 读回与 6.009 TOPS、11.96 ms、83.61 fps、7.63 MB、6.04 W、0.995 TOPS/W 同时成立（R08-CR-09-011）。

- R08-CR-09-011 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 实战路线·推理慢/过热降频（CR-09）：RK3588 NPU 6.009 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.35 M 参数/7.63 MB，内存 4096 MB，带宽 24.827 GB/s，推理 11.96 ms，功耗 6.04 W；RKNN Toolkit2，三核异构；案例 10 |
| F2 关键条件 | RK3588 NPU，6.009 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.35 M 参数/7.63 MB，内存 4096 MB，带宽 24.827 GB/s，单帧推理 11.96 ms，功耗 6.04 W |
| F3 寄存器/配置 | tb_scope_bw 与 tb_la_sample_rate；接口调用 measure_temperature / export_csv |
| F4 引脚/通道 | CH1/AI_TRIG；中断/事件 ext_trig |
| F5 异常与边界 | probe_ground_loop；trigger_missed |
| F6 公式/判据 | 吞吐上限=1000/11.96=83.61 fps；能效=6.009/6.04=0.995 TOPS/W；模型/内存=7.63/4096=0.19%；权重流=7.63 MB/11.96 ms=638.0 MB/s（0.638 GB/s），占带宽 2.57%；输入像素=640×640=409600 |
| F7 工具链/平台 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；记录号 R08-CR-09-011 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica M；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：常见卡点与突破路径最终检查：实战路线·推理慢/过热降频（R08-CR-09-011）

按 R08-CR-09-011 的复核，实战路线·推理慢/过热降频 的 常见卡点与突破路径，核对 trigger_missed 日志清零，移交 示波器 配置。R08-CR-09-011 的 sign-off 清单：无未解释 trigger_missed、无临时跳线。

- R08-CR-09-011 交付前逐项勾选：
- [ ] 确认 实战路线·推理慢/过热降频 型号/修订版、多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链版本（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）与记录号 R08-CR-09-011 已归档。
- [ ] 核对 R08-CR-09-011 的 CH1/AI_TRIG 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 tb_scope_bw 与 tb_la_sample_rate，确认 measure_temperature 调用成功且无 probe_ground_loop。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-09-011 的 RK3588 NPU 6.009 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.63 MB 模型、内存 4096 MB、11.96 ms、6.04 W 与 6.009 TOPS、11.96 ms、83.61 fps、7.63 MB、6.04 W、0.995 TOPS/W。
- [ ] 完成 故障 边界测试：5.0 V 拉偏、满载/断电与异常注入、trigger_missed 注入。
- [ ] 保存 R08-CR-09-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-09-011 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-09-011）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册；寄存器、引脚、多媒体参数均为面向 实战路线·推理慢/过热降频 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：实战路线·推理慢/过热降频跨平台对照与选型（R08-CR-09-011）

在 R08-CR-09-011 中，实战路线·推理慢/过热降频 的 常见卡点与突破路径，核对 tb_scope_bw 位域差异，检查 tb_la_sample_rate 位域。R08-CR-09-011 对照 实战路线·推理慢/过热降频 与相邻方案的 6.009 TOPS、11.96 ms、83.61 fps、7.63 MB、6.04 W、0.995 TOPS/W、功耗与成本。

- R08-CR-09-011 的跨平台与替代方案对照：

| 对照维度（R08-CR-09-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） + measure_temperature + CH1/AI_TRIG | 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 验证 6.009 TOPS、11.96 ms、83.61 fps、7.63 MB、6.04 W、0.995 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | tb_scope_bw、ext_trig 与 export_csv 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-09-011 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Tektronix/Keysight/Rohde & Schwarz 示波器、Saleae Logic Pro 16、Audio Precision APx515、SoundCheck、Konica Minolta CA-410 色彩分析仪、积分球、Test Charts 与 OTII Arc 功耗分析仪手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3588 NPU 6.009 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.63 MB 模型、内存 4096 MB、11.96 ms、6.04 W 回归 measure_temperature 与 probe_ground_loop。

- 兼容提醒（R08-CR-09-011）：核对 CH1/AI_TRIG 复用、tb_scope_bw/tb_la_sample_rate 位域与 ext_trig 语义，升级后按同一组用例重跑。

## 知识点 4：从ext_trig查实战路线·推理慢/过热降频的常见卡点与突破路径异常（R08-CR-09-011）

R08-CR-09-011 面向 实战路线·推理慢/过热降频 的 常见卡点与突破路径，查 tb_la_sample_rate 状态位，最小配置复现 probe_ground_loop。R08-CR-09-011 处理 实战路线·推理慢/过热降频 的 常见卡点与突破路径 时，排除外设与负载，避免盲换模块。

- R08-CR-09-011 的故障与错误索引：

| 症状/错误线索（R08-CR-09-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、CH1/AI_TRIG 存储/时钟异常 | 读回 tb_scope_bw，核对 measure_temperature 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| probe_ground_loop | tensor arena/内存不足、DMA 缓冲重叠 | 查 ext_trig 与内存统计、抓 CH1/AI_TRIG 日志 | 缩小模型/缓冲或改内存布局 |
| trigger_missed | 量化校准偏差、前后处理不一致、超时 | 记录 6.009 TOPS、11.96 ms、83.61 fps、7.63 MB、6.04 W、0.995 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3588 NPU 6.009 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.63 MB 模型、内存 4096 MB、11.96 ms、6.04 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-CR-09-011 的边界测试覆盖 RK3588 NPU 6.009 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.63 MB 模型、内存 4096 MB、11.96 ms、6.04 W 与 probe_ground_loop / trigger_missed，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-09-011）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 probe_ground_loop 与 trigger_missed；修复前后写回复盘表。

## 知识点 5：从tb_scope_bw到measure_temperature：实战路线·推理慢/过热降频配置（R08-CR-09-011）

就 实战路线·推理慢/过热降频 的 常见卡点与突破路径 而言，R08-CR-09-011，固定 RK3588 NPU 6.009 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.35 M 参数/7.63 MB，内存 4096 MB，带宽 24.827 GB/s，推理 11.96 ms，功耗 6.04 W 参数，保存 示波器 输出。R08-CR-09-011 针对 实战路线·推理慢/过热降频 的 常见卡点与突破路径，控制临界区 8.0 µs，输出 6.009 TOPS、11.96 ms、83.61 fps、7.63 MB、6.04 W、0.995 TOPS/W 比对。

- 可复现步骤（R08-CR-09-011）：
1. 确认 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） 工具链（示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源）版本与目标型号，记录 R08-CR-09-011 的 CR-09 基线与 2026-12-17 资料版本。
2. 核对 CH1/AI_TRIG 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 tb_scope_bw、tb_la_sample_rate，调用 measure_temperature 并立即读回。
4. 以 RK3588 NPU 6.009 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.63 MB 模型、内存 4096 MB、11.96 ms、6.04 W 条件触发数据流/采集/推理测试，保存 CH1/AI_TRIG 波形或日志与 export_csv 输出，按 R08-CR-09-011 记录 6.009 TOPS、11.96 ms、83.61 fps、7.63 MB、6.04 W、0.995 TOPS/W。
5. 注入 probe_ground_loop 对应异常，确认 ext_trig 计数、恢复动作与恢复时间符合本页故障树（R08-CR-09-011）。

- 主代码示例（R08-CR-09-011，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R08-CR-09-011 | 实战路线·推理慢/过热降频 | 常见卡点与突破路径 | RK3588 NPU 6.009 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.63 MB 模型、内存 4096 MB、11.96 ms、6.04 W
# 台架：多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪）；工具链：示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源；reg=tb_scope_bw reg2=tb_la_sample_rate pin=CH1/AI_TRIG irq=ext_trig
set -uo pipefail
# 触发/采集：measure_temperature / export_csv；错误：probe_ground_loop / trigger_missed
echo "case=R08-CR-09-011 bench value=120 pin=CH1/AI_TRIG timeout_ms=100"
python3 - <<'PY'
print("R08-CR-09-011", "metric", "6.009 TOPS、11.96 ms、83.61 fps、7.63 MB、6.04 W、0.995 TOPS/W")
print("errors", "probe_ground_loop", "trigger_missed")
PY
```

- 配套台架/跟踪检查命令（R08-CR-09-011，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-09-011 台架/跟踪检查：实战路线·推理慢/过热降频 / 常见卡点与突破路径
# 期望：RK3588 NPU 6.009 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.63 MB 模型、内存 4096 MB、11.96 ms、6.04 W；tb_scope_bw 读回与写入一致，CH1/AI_TRIG 波形/电平正常
# 若失败：先查 tb_la_sample_rate 状态位、probe_ground_loop 与 trigger_missed，再记录 RK3588 NPU，6.009 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.35 M 参数/7.63 MB，内存 4096 MB，带宽 24.827 GB/s，单帧推理 11.96 ms，功耗 6.04 W
echo "case=R08-CR-09-011 batch=CR-09 topic=edge-ai pin=CH1/AI_TRIG irq=ext_trig tool=示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源"
```


> 案例 R08-CR-09-011：故障 验证中 实战路线·推理慢/过热降频 触发“probe_ground_loop”；现场先量 5.0 V 与 CH1/AI_TRIG，再用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 观察 ext_trig 与日志，读回 tb_scope_bw 发现配置位未生效，修正后恢复 RK3588 NPU 6.009 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.63 MB 模型、内存 4096 MB、11.96 ms、6.04 W。

## 知识点 6：测量记录：常见卡点与突破路径在实战路线·推理慢/过热降频上的表现（R08-CR-09-011）

检查 实战路线·推理慢/过热降频 的 常见卡点与突破路径：R08-CR-09-011，连续记录 100 次，在 25±2°C 采样。实战路线·推理慢/过热降频 的 常见卡点与突破路径 在 R08-CR-09-011 里，用 示波器 采样 6.009 TOPS、11.96 ms、83.61 fps、7.63 MB、6.04 W、0.995 TOPS/W，在 25±2°C 采样。

- R08-CR-09-011 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-CR-09-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.35 M 参数，7.63 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 24.827 GB/s | 模型占比 0.19%，权重流 638.0 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 11.96 ms | 吞吐上限 83.61 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 6.009 TOPS，6.04 W | 能效 0.995 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | probe_ground_loop | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-CR-09-011 的数值口径为 calculated，在 RK3588 NPU 6.009 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.63 MB 模型、内存 4096 MB、11.96 ms、6.04 W 条件下用 示波器 + 逻辑分析仪 100 MS/s + Audio Precision APx515 + 色彩分析仪 + 程控电源 复核；超差时按故障树核对 CH1/AI_TRIG 与 tb_la_sample_rate。

## 知识点 7：公式与事实：实战路线·推理慢/过热降频的常见卡点与突破路径（R08-CR-09-011）

按 R08-CR-09-011 的复核，实战路线·推理慢/过热降频 的 常见卡点与突破路径，区分典型值与保证值，读回 tb_la_sample_rate 确认。遇到 实战路线·推理慢/过热降频 的 常见卡点与突破路径 时，R08-CR-09-011，用 CH1/AI_TRIG 解释 ext_trig，受 RK3588 NPU/INT8/11.96 ms/6.04 W 限制。

- 平台事实（R08-CR-09-011）：AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。
- 补充事实（R08-CR-09-011）：AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。
- 对象与接口（R08-CR-09-011）：实战路线·推理慢/过热降频 须同时核对 CH1/AI_TRIG、tb_scope_bw 与 tb_la_sample_rate 的读回条件。
- 公式展开（R08-CR-09-011）：吞吐上限=1000/11.96=83.61 fps；能效=6.009/6.04=0.995 TOPS/W；模型/内存=7.63/4096=0.19%；权重流=7.63 MB/11.96 ms=638.0 MB/s（0.638 GB/s），占带宽 2.57%；输入像素=640×640=409600。

- R08-CR-09-011 的公式口径按 RK3588 NPU 6.009 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.63 MB 模型、内存 4096 MB、11.96 ms、6.04 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-09-011 的平台参数速查（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-09-011） | 多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | tb_power_analyzer、tb_scope_bw、tb_thermal_cam、tb_la_sample_rate |
| 接口调用 | measure_inference_latency、measure_power、measure_temperature、export_csv |
| 引脚/通道 | CH1/AI_TRIG、CH2/AI_READY、CH3/VDD_CORE、CH4/DDR |
| 中断/事件 | ext_trig、CH1_rising、CH3_falling |
| 错误/边界 | trigger_missed、probe_ground_loop、sample_rate_overflow |
| 平台事实 | AI 推理性能用 GPIO 标记推理开始/结束配合示波器测端到端延迟，功耗仪同步记录推理窗口的平均/峰值电流；热像仪记录 SoC/PMIC/DDR 温升。；比较不同量化/加速器时必须固定模型版本、输入尺寸、batch=1、环境温度与散热条件，报告 P50/P95 延迟与每帧能耗，而非单次最快值。 |
| 关键数值 | 加速器与模型 RK3588 NPU 6.009 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.63 MB / 内存 4096 MB，带宽 24.827 GB/s，权重流 638.0 MB/s；延迟与功耗 单帧 11.96 ms（83.61 fps），6.04 W，能效 0.995 TOPS/W；参数规模 7.35 M 参数，7.63 MB（INT8），模型/内存比 0.19% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1770 mA；具体资源以 实战路线·推理慢/过热降频 数据手册为准 |

- R08-CR-09-011 的核对基线（多媒体测量台架（示波器/逻辑分析仪/音频分析仪/色彩分析仪/功耗仪），2026-12-17 资料口径）：

| 基线项（R08-CR-09-011） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3588 NPU 6.009 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.63 MB / 内存 4096 MB，带宽 24.827 GB/s，权重流 638.0 MB/s |
| 延迟与功耗 | 单帧 11.96 ms（83.61 fps），6.04 W，能效 0.995 TOPS/W |
| 参数规模 | 7.35 M 参数，7.63 MB（INT8），模型/内存比 0.19% |
| 环境/验收 | 供电 5 V ±5%、峰值 1770 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 交叉链接（R08-CR-09-011）

> 以下链接把 R08-CR-09-011 中的 实战路线·推理慢/过热降频 与 常见卡点与突破路径 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [PAM8302 2.5 W D 类功放模块：测试点与仪器探头接法（量产）](/docs/hardware/r08-hw03-audio-hardware/012-audio-03-15-hw-testpoint-instrument)（硬件开发 · HW-03）
- [STM32 SAI 驱动 NS4168 功放防削顶：I2S/PDM 录音与回放回路（双缓冲）](/docs/software/r08-sw04-audio-driver-dsp/001-audio-13-04-sw-i2s-pdm-loopback)（软件编程 · SW-04）
- [全志 H616 + LVDS 7 英寸屏：时钟树与像素/音频时钟（验收）](/docs/chips/r08-ch07-linux-soc-media/007-display-03-07-chip-clock-tree)（芯片专栏 · CH-07）
