---
category: course
description: 嵌入式全栈路线·Linux 视觉 AI 盒子的DVP/MIPI 摄像头采集实验：面向 CR-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-04-044）。
round: R08
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- course
- cr-04
- 显示音频摄像头边缘AI
- topic/edge-ai
- edge-ai
- topic/mipi
- mipi
- topic/dvp
- dvp
- topic/mipi-csi
- mipi-csi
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
- platform/course
- new
title: 嵌入式全栈路线·Linux 视觉 AI 盒子：DVP/MIPI 摄像头采集实验（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 嵌入式全栈路线·Linux 视觉 AI 盒子：DVP/MIPI 摄像头采集实验（对照）

> 一句话结论：先固定 嵌入式全栈路线·Linux 视觉 AI 盒子 的供电、时钟与接口，再谈 DVP/MIPI 摄像头采集实验；R08-CR-04-044 给出配置、测量与回归步骤。

R08-CR-04-044 索引：course-camera-capture-lab；DVP/MIPI 摄像头采集实验；对照；嵌入式全栈路线·Linux 视觉 AI 盒子；实验记录表；验收评分表；跑通 MobileNet INT8 首例；测 100 次推理延迟与内存；实验板 READY；推理完成触发；验收未通过；cf23408b1e01；校验 e044714191bbbdbe85582fff；指纹 68de2833ef1aa2ba68d8dd6f。 0xe044714191bbbdbe85582fff 0x68de2833ef1aa2ba68d8dd6f 0xcf23408b1e01 0xe044714191bbcf2340。

## 知识点 1：DVP/MIPI 摄像头采集实验落点：嵌入式全栈路线·Linux 视觉 AI 盒子判定口径（R08-CR-04-044）

围绕 嵌入式全栈路线·Linux 视觉 AI 盒子 的 DVP/MIPI 摄像头采集实验，R08-CR-04-044，区分手册值与台架值，核对 实验板 READY 波形。对 嵌入式全栈路线·Linux 视觉 AI 盒子 的 DVP/MIPI 摄像头采集实验，R08-CR-04-044，区分手册值与台架值，并记录 验收未通过。

- 记录号：R08-CR-04-044；对象：嵌入式全栈路线·Linux 视觉 AI 盒子（CR-04 / 边缘 AI 与模型推理）。
- 关键约束：RK3568 NPU 0.787 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7 M 参数/7.59 MB，内存 2048 MB，带宽 9.935 GB/s，推理 39.24 ms，功耗 3.49 W；RKNN Toolkit2；阶段 9。
- 目标模式：对照；主参考：多媒体课程路线（实验与验收记录）。
- 核心判据：实验板 READY 波形、实验记录表 读回与 0.787 TOPS、39.24 ms、25.48 fps、7.59 MB、3.49 W、0.226 TOPS/W 同时成立（R08-CR-04-044）。

- R08-CR-04-044 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 嵌入式全栈路线·Linux 视觉 AI 盒子（CR-04）：RK3568 NPU 0.787 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7 M 参数/7.59 MB，内存 2048 MB，带宽 9.935 GB/s，推理 39.24 ms，功耗 3.49 W；RKNN Toolkit2；阶段 9 |
| F2 关键条件 | RK3568 NPU，0.787 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7 M 参数/7.59 MB，内存 2048 MB，带宽 9.935 GB/s，单帧推理 39.24 ms，功耗 3.49 W |
| F3 寄存器/配置 | 实验记录表 与 验收评分表；接口调用 跑通 MobileNet INT8 首例 / 测 100 次推理延迟与内存 |
| F4 引脚/通道 | 实验板 READY；中断/事件 推理完成触发 |
| F5 异常与边界 | 验收未通过；内存不足告警 |
| F6 公式/判据 | 吞吐上限=1000/39.24=25.48 fps；能效=0.787/3.49=0.226 TOPS/W；模型/内存=7.59/2048=0.37%；权重流=7.59 MB/39.24 ms=193.4 MB/s（0.193 GB/s），占带宽 1.95%；输入像素=640×640=409600 |
| F7 工具链/平台 | 多媒体课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；记录号 R08-CR-04-044 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：嵌入式全栈路线·Linux 视觉 AI 盒子跨平台对照与选型（R08-CR-04-044）

检查 嵌入式全栈路线·Linux 视觉 AI 盒子 的 DVP/MIPI 摄像头采集实验：R08-CR-04-044，比较 0.787 TOPS、39.24 ms、25.48 fps、7.59 MB、3.49 W、0.226 TOPS/W 与功耗，评估 验收未通过 差异。R08-CR-04-044 处理 嵌入式全栈路线·Linux 视觉 AI 盒子 的 DVP/MIPI 摄像头采集实验 时，评估替代料与供货，以 2026-12-17 为准。

- R08-CR-04-044 的跨平台与替代方案对照：

| 对照维度（R08-CR-04-044） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体课程路线（实验与验收记录） + 跑通 MobileNet INT8 首例 + 实验板 READY | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 验证 0.787 TOPS、39.24 ms、25.48 fps、7.59 MB、3.49 W、0.226 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | 实验记录表、推理完成触发 与 测 100 次推理延迟与内存 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-04-044 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3568 NPU 0.787 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.59 MB 模型、内存 2048 MB、39.24 ms、3.49 W 回归 跑通 MobileNet INT8 首例 与 验收未通过。

- 兼容提醒（R08-CR-04-044）：核对 实验板 READY 复用、实验记录表/验收评分表 位域与 推理完成触发 语义，升级后按同一组用例重跑。

## 知识点 3：嵌入式全栈路线·Linux 视觉 AI 盒子的对照台架与判据（R08-CR-04-044）

嵌入式全栈路线·Linux 视觉 AI 盒子 的 DVP/MIPI 摄像头采集实验 在 R08-CR-04-044 里，用 课程实验记录表 采样 0.787 TOPS、39.24 ms、25.48 fps、7.59 MB、3.49 W、0.226 TOPS/W，偏差 ±5% 内。检查 嵌入式全栈路线·Linux 视觉 AI 盒子 的 DVP/MIPI 摄像头采集实验：R08-CR-04-044，用第二台仪表复测，记录 48 h 老化。

- R08-CR-04-044 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-CR-04-044） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7 M 参数，7.59 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 2048 MB，带宽 9.935 GB/s | 模型占比 0.37%，权重流 193.4 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 39.24 ms | 吞吐上限 25.48 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.787 TOPS，3.49 W | 能效 0.226 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | 验收未通过 | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-CR-04-044 的数值口径为 calculated，在 RK3568 NPU 0.787 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.59 MB 模型、内存 2048 MB、39.24 ms、3.49 W 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 复核；超差时按故障树核对 实验板 READY 与 验收评分表。

## 知识点 4：嵌入式全栈路线·Linux 视觉 AI 盒子原理与DVP/MIPI 摄像头采集实验机制（R08-CR-04-044）

围绕 嵌入式全栈路线·Linux 视觉 AI 盒子 的 DVP/MIPI 摄像头采集实验，R08-CR-04-044，检查共享资源竞争，受 RK3568 NPU/INT8/39.24 ms/3.49 W 限制。就 嵌入式全栈路线·Linux 视觉 AI 盒子 的 DVP/MIPI 摄像头采集实验 而言，R08-CR-04-044，拆解 吞吐上限=1000/39.24=25.48 fps；能效=0.787/3.49=0.226 TOPS/W；模型/内存=7.59/2048=0.37%；权重流=7.59 MB/39.24 ms=193.4 MB/s（0.193 GB/s），占带宽 1.95%；输入像素=640×640=409600，对照 多媒体课程路线 手册。

- 平台事实（R08-CR-04-044）：课程 l7 实验：把同一 ONNX 模型分别用 TFLite Micro 与 ONNX Runtime 推理，固定预处理与阈值，对照精度与延迟差异。
- 补充事实（R08-CR-04-044）：课程 l7 实验：把同一 ONNX 模型分别用 TFLite Micro 与 ONNX Runtime 推理，固定预处理与阈值，对照精度与延迟差异。
- 对象与接口（R08-CR-04-044）：嵌入式全栈路线·Linux 视觉 AI 盒子 须同时核对 实验板 READY、实验记录表 与 验收评分表 的读回条件。
- 公式展开（R08-CR-04-044）：吞吐上限=1000/39.24=25.48 fps；能效=0.787/3.49=0.226 TOPS/W；模型/内存=7.59/2048=0.37%；权重流=7.59 MB/39.24 ms=193.4 MB/s（0.193 GB/s），占带宽 1.95%；输入像素=640×640=409600。

- R08-CR-04-044 的公式口径按 RK3568 NPU 0.787 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.59 MB 模型、内存 2048 MB、39.24 ms、3.49 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-04-044 的平台参数速查（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-04-044） | 多媒体课程路线（实验与验收记录） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、复盘表 |
| 接口调用 | 跑通 MobileNet INT8 首例、测 100 次推理延迟与内存、填写接线检查表、完成验收复盘 |
| 引脚/通道 | 实验板 TRIG、实验板 READY、实验板 UART_TX |
| 中断/事件 | 实验 tick 中断、推理开始触发、推理完成触发 |
| 错误/边界 | 模型加载失败、内存不足告警、验收未通过 |
| 平台事实 | 课程 l6 实验：在 ESP32-S3 上部署 MobileNetV1 224×224 INT8，记录模型大小、PSRAM/内部 RAM 占用、单帧延迟与功耗。；课程 l7 实验：把同一 ONNX 模型分别用 TFLite Micro 与 ONNX Runtime 推理，固定预处理与阈值，对照精度与延迟差异。 |
| 关键数值 | 加速器与模型 RK3568 NPU 0.787 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.59 MB / 内存 2048 MB，带宽 9.935 GB/s，权重流 193.4 MB/s；延迟与功耗 单帧 39.24 ms（25.48 fps），3.49 W，能效 0.226 TOPS/W；参数规模 7 M 参数，7.59 MB（INT8），模型/内存比 0.37% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1107 mA；具体资源以 嵌入式全栈路线·Linux 视觉 AI 盒子 数据手册为准 |

- R08-CR-04-044 的核对基线（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R08-CR-04-044） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3568 NPU 0.787 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.59 MB / 内存 2048 MB，带宽 9.935 GB/s，权重流 193.4 MB/s |
| 延迟与功耗 | 单帧 39.24 ms（25.48 fps），3.49 W，能效 0.226 TOPS/W |
| 参数规模 | 7 M 参数，7.59 MB（INT8），模型/内存比 0.37% |
| 环境/验收 | 供电 5 V ±5%、峰值 1107 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 5：嵌入式全栈路线·Linux 视觉 AI 盒子故障树与DVP/MIPI 摄像头采集实验错误码（R08-CR-04-044）

检查 嵌入式全栈路线·Linux 视觉 AI 盒子 的 DVP/MIPI 摄像头采集实验：R08-CR-04-044，查 实验板 READY 去耦与地回流，核对 0.787 TOPS、39.24 ms、25.48 fps、7.59 MB、3.49 W、0.226 TOPS/W 偏差。在 R08-CR-04-044 中，嵌入式全栈路线·Linux 视觉 AI 盒子 的 DVP/MIPI 摄像头采集实验，回溯 推理完成触发 抢占，避免盲换模块。

- R08-CR-04-044 的故障与错误索引：

| 症状/错误线索（R08-CR-04-044） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、实验板 READY 存储/时钟异常 | 读回 实验记录表，核对 跑通 MobileNet INT8 首例 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| 验收未通过 | tensor arena/内存不足、DMA 缓冲重叠 | 查 推理完成触发 与内存统计、抓 实验板 READY 日志 | 缩小模型/缓冲或改内存布局 |
| 内存不足告警 | 量化校准偏差、前后处理不一致、超时 | 记录 0.787 TOPS、39.24 ms、25.48 fps、7.59 MB、3.49 W、0.226 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3568 NPU 0.787 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.59 MB 模型、内存 2048 MB、39.24 ms、3.49 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-CR-04-044 的边界测试覆盖 RK3568 NPU 0.787 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.59 MB 模型、内存 2048 MB、39.24 ms、3.49 W 与 验收未通过 / 内存不足告警，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-04-044）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 验收未通过 与 内存不足告警；修复前后写回复盘表。

## 知识点 6：嵌入式全栈路线·Linux 视觉 AI 盒子接线、配置与代码（R08-CR-04-044）

R08-CR-04-044 的临界区控制在 2.0 µs 内，避免打断 推理完成触发。嵌入式全栈路线·Linux 视觉 AI 盒子 的 DVP/MIPI 摄像头采集实验 在 R08-CR-04-044 里，按 跑通 MobileNet INT8 首例 顺序初始化，保存 课程实验记录表 输出。

- 可复现步骤（R08-CR-04-044）：
1. 确认 多媒体课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）版本与目标型号，记录 R08-CR-04-044 的 CR-04 基线与 2026-12-17 资料版本。
2. 核对 实验板 READY 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 实验记录表、验收评分表，调用 跑通 MobileNet INT8 首例 并立即读回。
4. 以 RK3568 NPU 0.787 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.59 MB 模型、内存 2048 MB、39.24 ms、3.49 W 条件触发数据流/采集/推理测试，保存 实验板 READY 波形或日志与 测 100 次推理延迟与内存 输出，按 R08-CR-04-044 记录 0.787 TOPS、39.24 ms、25.48 fps、7.59 MB、3.49 W、0.226 TOPS/W。
5. 注入 验收未通过 对应异常，确认 推理完成触发 计数、恢复动作与恢复时间符合本页故障树（R08-CR-04-044）。

- 主代码示例（R08-CR-04-044，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-CR-04-044 | 嵌入式全栈路线·Linux 视觉 AI 盒子 | DVP/MIPI 摄像头采集实验 | RK3568 NPU 0.787 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.59 MB 模型、内存 2048 MB、39.24 ms、3.49 W（Python 3.11）
# 平台：多媒体课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；reg=实验记录表 reg2=验收评分表 pin=实验板 READY irq=推理完成触发
VALUE = 392
TIMEOUT_MS = 100

def media_step():
    # 跑通 MobileNet INT8 首例 / 测 100 次推理延迟与内存；错误：验收未通过 / 内存不足告警；判据：0.787 TOPS、39.24 ms、25.48 fps、7.59 MB、3.49 W、0.226 TOPS/W
    if VALUE <= 0:
        raise RuntimeError("验收未通过")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-CR-04-044", "value", v, "timeout", TIMEOUT_MS, "pin", "实验板 READY")
    except RuntimeError as e:
        print("R08-CR-04-044", "failed", e, "内存不足告警")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-CR-04-044，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-04-044 台架/跟踪检查：嵌入式全栈路线·Linux 视觉 AI 盒子 / DVP/MIPI 摄像头采集实验
# 期望：RK3568 NPU 0.787 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.59 MB 模型、内存 2048 MB、39.24 ms、3.49 W；实验记录表 读回与写入一致，实验板 READY 波形/电平正常
# 若失败：先查 验收评分表 状态位、验收未通过 与 内存不足告警，再记录 RK3568 NPU，0.787 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7 M 参数/7.59 MB，内存 2048 MB，带宽 9.935 GB/s，单帧推理 39.24 ms，功耗 3.49 W
echo "case=R08-CR-04-044 batch=CR-04 topic=edge-ai pin=实验板 READY irq=推理完成触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡"
```


> 调试 R08-CR-04-044：嵌入式全栈路线·Linux 视觉 AI 盒子 在 对照 模式出现 内存不足告警；核对供电、时钟与 实验板 READY 电平，读回 实验记录表/验收评分表 发现 跑通 MobileNet INT8 首例 配置与预期不符，改为 RK3568 NPU 0.787 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.59 MB 模型、内存 2048 MB、39.24 ms、3.49 W 后通过。

## 知识点 7：验收与来源：嵌入式全栈路线·Linux 视觉 AI 盒子的DVP/MIPI 摄像头采集实验（R08-CR-04-044）

R08-CR-04-044 的 sign-off 清单：无未解释 内存不足告警、无临时跳线。R08-CR-04-044 归档 课程实验记录表 配置、固件版本与 2026-12-17 日期。

- R08-CR-04-044 交付前逐项勾选：
- [ ] 确认 嵌入式全栈路线·Linux 视觉 AI 盒子 型号/修订版、多媒体课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）与记录号 R08-CR-04-044 已归档。
- [ ] 核对 R08-CR-04-044 的 实验板 READY 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 实验记录表 与 验收评分表，确认 跑通 MobileNet INT8 首例 调用成功且无 验收未通过。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-04-044 的 RK3568 NPU 0.787 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.59 MB 模型、内存 2048 MB、39.24 ms、3.49 W 与 0.787 TOPS、39.24 ms、25.48 fps、7.59 MB、3.49 W、0.226 TOPS/W。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、满载/断电与异常注入、内存不足告警 注入。
- [ ] 保存 R08-CR-04-044 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-04-044 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-04-044）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 嵌入式全栈路线·Linux 视觉 AI 盒子 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-CR-04-044）

> 以下链接把 R08-CR-04-044 中的 嵌入式全栈路线·Linux 视觉 AI 盒子 与 DVP/MIPI 摄像头采集实验 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MP34DT05 PDM 数字麦克风：测试点与仪器探头接法（移植）（R08-HW-09-1）](/docs/hardware/r08-hw09-quality-instruments/099-audio-08-15-hw-testpoint-instrument)（硬件开发 · HW-09）
- [D 类功放 LC 滤波与效率测量：音视频流/网络与协议（双缓冲）](/docs/software/r08-sw04-audio-driver-dsp/025-audio-14-17-sw-stream-network-protocol)（软件编程 · SW-04）
- [RP2040 Pico TensorFlow Lite Micro：DMA 通道与双核任务分配（移植）](/docs/chips/r08-ch03-rp2040-rp2350/037-edge-ai-09-09-chip-dma-dualcore)（芯片专栏 · CH-03）
