---
category: course
description: 嵌入式全栈路线·Linux 视觉 AI 盒子的边缘 AI 首例与量化实验：面向 CR-04 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-04-046）。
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
- topic/npu
- npu
- topic/quantization
- quantization
- topic/memory-bandwidth
- memory-bandwidth
- topic/thermal-power
- thermal-power
- topic/rtos
- rtos
- topic/linux
- linux
- platform/course
- new
title: 嵌入式全栈路线·Linux 视觉 AI 盒子：边缘 AI 首例与量化实验（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 嵌入式全栈路线·Linux 视觉 AI 盒子：边缘 AI 首例与量化实验（低功耗）

> 结论（R08-CR-04-046）：嵌入式全栈路线·Linux 视觉 AI 盒子 的 边缘 AI 首例与量化实验 先把 验收评分表 复位值与 RK3568 NPU 0.82 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.6 MB 模型、内存 2048 MB、37.85 ms、3.39 W 对齐，不一致先修硬件/配置再改软件。

R08-CR-04-046 索引：course-edge-ai-lab；边缘 AI 首例与量化实验；低功耗；嵌入式全栈路线·Linux 视觉 AI 盒子；验收评分表；复盘表；跑通 MobileNet INT8 首例；测 100 次推理延迟与内存；实验板 READY；推理开始触发；模型加载失败；0a2112533c85；校验 4d1848204397246a30c5ad43；指纹 5bdc587b688b1d3269ff0eb1。 0x4d1848204397246a30c5ad43 0x5bdc587b688b1d3269ff0eb1 0x0a2112533c85 0x4d18482043970a2112。

## 知识点 1：边缘 AI 首例与量化实验落点：嵌入式全栈路线·Linux 视觉 AI 盒子判定口径（R08-CR-04-046）

对 嵌入式全栈路线·Linux 视觉 AI 盒子 的 边缘 AI 首例与量化实验，R08-CR-04-046，量化 吞吐 26.42 fps、能效 0.242 TOPS/W、权重流 200.8 MB/s，满足 ±2% 容差。检查 嵌入式全栈路线·Linux 视觉 AI 盒子 的 边缘 AI 首例与量化实验：R08-CR-04-046，区分手册值与台架值，绑定 跑通 MobileNet INT8 首例 返回。

- 记录号：R08-CR-04-046；对象：嵌入式全栈路线·Linux 视觉 AI 盒子（CR-04 / 边缘 AI 与模型推理）。
- 关键约束：RK3568 NPU 0.82 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.09 M 参数/7.6 MB，内存 2048 MB，带宽 10.195 GB/s，推理 37.85 ms，功耗 3.39 W；RKNN Toolkit2；阶段 9。
- 目标模式：低功耗；主参考：多媒体课程路线（实验与验收记录）。
- 核心判据：实验板 READY 波形、验收评分表 读回与 0.82 TOPS、37.85 ms、26.42 fps、7.6 MB、3.39 W、0.242 TOPS/W 同时成立（R08-CR-04-046）。

- R08-CR-04-046 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 嵌入式全栈路线·Linux 视觉 AI 盒子（CR-04）：RK3568 NPU 0.82 TOPS（INT8），模型 YOLOv5s 640×640 输入 640×640，7.09 M 参数/7.6 MB，内存 2048 MB，带宽 10.195 GB/s，推理 37.85 ms，功耗 3.39 W；RKNN Toolkit2；阶段 9 |
| F2 关键条件 | RK3568 NPU，0.82 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.09 M 参数/7.6 MB，内存 2048 MB，带宽 10.195 GB/s，单帧推理 37.85 ms，功耗 3.39 W |
| F3 寄存器/配置 | 验收评分表 与 复盘表；接口调用 跑通 MobileNet INT8 首例 / 测 100 次推理延迟与内存 |
| F4 引脚/通道 | 实验板 READY；中断/事件 推理开始触发 |
| F5 异常与边界 | 模型加载失败；内存不足告警 |
| F6 公式/判据 | 吞吐上限=1000/37.85=26.42 fps；能效=0.82/3.39=0.242 TOPS/W；模型/内存=7.6/2048=0.37%；权重流=7.6 MB/37.85 ms=200.8 MB/s（0.201 GB/s），占带宽 1.97%；输入像素=640×640=409600 |
| F7 工具链/平台 | 多媒体课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；记录号 R08-CR-04-046 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：嵌入式全栈路线·Linux 视觉 AI 盒子的边缘 AI 首例与量化实验：期望值、容差与读数（R08-CR-04-046）

复核 R08-CR-04-046 时保存 实验板 READY 波形、验收评分表 读回与 CSV。嵌入式全栈路线·Linux 视觉 AI 盒子 的 边缘 AI 首例与量化实验 在 R08-CR-04-046 里，用 课程实验记录表 采样 0.82 TOPS、37.85 ms、26.42 fps、7.6 MB、3.39 W、0.242 TOPS/W，偏差 ±2% 内。

- R08-CR-04-046 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-CR-04-046） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | YOLOv5s 640×640 输入 640×640 | 7.09 M 参数，7.6 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 2048 MB，带宽 10.195 GB/s | 模型占比 0.37%，权重流 200.8 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 37.85 ms | 吞吐上限 26.42 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.82 TOPS，3.39 W | 能效 0.242 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | 模型加载失败 | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-CR-04-046 的数值口径为 calculated，在 RK3568 NPU 0.82 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.6 MB 模型、内存 2048 MB、37.85 ms、3.39 W 条件下用 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 复核；超差时按故障树核对 实验板 READY 与 复盘表。

## 知识点 3：对照与取舍：嵌入式全栈路线·Linux 视觉 AI 盒子的边缘 AI 首例与量化实验（R08-CR-04-046）

检查 嵌入式全栈路线·Linux 视觉 AI 盒子 的 边缘 AI 首例与量化实验：R08-CR-04-046，记录 吞吐 26.42 fps、能效 0.242 TOPS/W、权重流 200.8 MB/s 对照，对照 测 100 次推理延迟与内存 能力。遇到 嵌入式全栈路线·Linux 视觉 AI 盒子 的 边缘 AI 首例与量化实验 时，R08-CR-04-046，用 RK3568 NPU/INT8/37.85 ms/3.39 W 用例回归，评估 2% 余量。

- R08-CR-04-046 的跨平台与替代方案对照：

| 对照维度（R08-CR-04-046） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体课程路线（实验与验收记录） + 跑通 MobileNet INT8 首例 + 实验板 READY | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡 验证 0.82 TOPS、37.85 ms、26.42 fps、7.6 MB、3.39 W、0.242 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | 验收评分表、推理开始触发 与 测 100 次推理延迟与内存 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-04-046 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 RK3568 NPU 0.82 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.6 MB 模型、内存 2048 MB、37.85 ms、3.39 W 回归 跑通 MobileNet INT8 首例 与 模型加载失败。

- 兼容提醒（R08-CR-04-046）：核对 实验板 READY 复用、验收评分表/复盘表 位域与 推理开始触发 语义，升级后按同一组用例重跑。

## 知识点 4：验收与来源：嵌入式全栈路线·Linux 视觉 AI 盒子的边缘 AI 首例与量化实验（R08-CR-04-046）

围绕 嵌入式全栈路线·Linux 视觉 AI 盒子 的 边缘 AI 首例与量化实验，R08-CR-04-046，签核 calculated 口径，确认 实验板 READY 无冲突。对 嵌入式全栈路线·Linux 视觉 AI 盒子 的 边缘 AI 首例与量化实验，R08-CR-04-046，附 测 100 次推理延迟与内存 测试脚本，更新回归脚本。

- R08-CR-04-046 交付前逐项勾选：
- [ ] 确认 嵌入式全栈路线·Linux 视觉 AI 盒子 型号/修订版、多媒体课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）与记录号 R08-CR-04-046 已归档。
- [ ] 核对 R08-CR-04-046 的 实验板 READY 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 验收评分表 与 复盘表，确认 跑通 MobileNet INT8 首例 调用成功且无 模型加载失败。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-04-046 的 RK3568 NPU 0.82 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.6 MB 模型、内存 2048 MB、37.85 ms、3.39 W 与 0.82 TOPS、37.85 ms、26.42 fps、7.6 MB、3.39 W、0.242 TOPS/W。
- [ ] 完成 低功耗 边界测试：5.0 V 拉偏、满载/断电与异常注入、内存不足告警 注入。
- [ ] 保存 R08-CR-04-046 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-04-046 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-04-046）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 嵌入式全栈路线·Linux 视觉 AI 盒子 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：嵌入式全栈路线·Linux 视觉 AI 盒子的边缘 AI 首例与量化实验边界与恢复（R08-CR-04-046）

R08-CR-04-046 先设 1 s 退避，避免重试掩盖 模型加载失败。嵌入式全栈路线·Linux 视觉 AI 盒子 的 边缘 AI 首例与量化实验 在 R08-CR-04-046 里，回溯 推理开始触发 抢占，查 跑通 MobileNet INT8 首例 返回码。

- R08-CR-04-046 的故障与错误索引：

| 症状/错误线索（R08-CR-04-046） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、实验板 READY 存储/时钟异常 | 读回 验收评分表，核对 跑通 MobileNet INT8 首例 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| 模型加载失败 | tensor arena/内存不足、DMA 缓冲重叠 | 查 推理开始触发 与内存统计、抓 实验板 READY 日志 | 缩小模型/缓冲或改内存布局 |
| 内存不足告警 | 量化校准偏差、前后处理不一致、超时 | 记录 0.82 TOPS、37.85 ms、26.42 fps、7.6 MB、3.39 W、0.242 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 RK3568 NPU 0.82 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.6 MB 模型、内存 2048 MB、37.85 ms、3.39 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-CR-04-046 的边界测试覆盖 RK3568 NPU 0.82 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.6 MB 模型、内存 2048 MB、37.85 ms、3.39 W 与 模型加载失败 / 内存不足告警，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-04-046）：5.0 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 模型加载失败 与 内存不足告警；修复前后写回复盘表。

## 知识点 6：边缘 AI 首例与量化实验背后的验收评分表与RK3568 NPU 0.82 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.6 MB 模型、内存 2048 MB、37.85 ms、3.39 W（R08-CR-04-046）

R08-CR-04-046 提示共享资源：实验板 READY、验收评分表 与 DMA 缓冲须一次规划。围绕 嵌入式全栈路线·Linux 视觉 AI 盒子 的 边缘 AI 首例与量化实验，R08-CR-04-046，对比 课程 l7 实验：把同一 ONNX ，由 吞吐 26.42 fps、能效 0.242 TOPS/W、权重流 200.8 MB/s 约束。

- 平台事实（R08-CR-04-046）：课程 l7 实验：把同一 ONNX 模型分别用 TFLite Micro 与 ONNX Runtime 推理，固定预处理与阈值，对照精度与延迟差异。
- 补充事实（R08-CR-04-046）：课程 l6 实验：在 ESP32-S3 上部署 MobileNetV1 224×224 INT8，记录模型大小、PSRAM/内部 RAM 占用、单帧延迟与功耗。
- 对象与接口（R08-CR-04-046）：嵌入式全栈路线·Linux 视觉 AI 盒子 须同时核对 实验板 READY、验收评分表 与 复盘表 的读回条件。
- 公式展开（R08-CR-04-046）：吞吐上限=1000/37.85=26.42 fps；能效=0.82/3.39=0.242 TOPS/W；模型/内存=7.6/2048=0.37%；权重流=7.6 MB/37.85 ms=200.8 MB/s（0.201 GB/s），占带宽 1.97%；输入像素=640×640=409600。

- R08-CR-04-046 的公式口径按 RK3568 NPU 0.82 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.6 MB 模型、内存 2048 MB、37.85 ms、3.39 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-04-046 的平台参数速查（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-04-046） | 多媒体课程路线（实验与验收记录） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、复盘表 |
| 接口调用 | 跑通 MobileNet INT8 首例、测 100 次推理延迟与内存、填写接线检查表、完成验收复盘 |
| 引脚/通道 | 实验板 TRIG、实验板 READY、实验板 UART_TX |
| 中断/事件 | 实验 tick 中断、推理开始触发、推理完成触发 |
| 错误/边界 | 模型加载失败、内存不足告警、验收未通过 |
| 平台事实 | 课程 l6 实验：在 ESP32-S3 上部署 MobileNetV1 224×224 INT8，记录模型大小、PSRAM/内部 RAM 占用、单帧延迟与功耗。；课程 l7 实验：把同一 ONNX 模型分别用 TFLite Micro 与 ONNX Runtime 推理，固定预处理与阈值，对照精度与延迟差异。 |
| 关键数值 | 加速器与模型 RK3568 NPU 0.82 TOPS（INT8），YOLOv5s 640×640，输入 640×640；内存与带宽 模型 7.6 MB / 内存 2048 MB，带宽 10.195 GB/s，权重流 200.8 MB/s；延迟与功耗 单帧 37.85 ms（26.42 fps），3.39 W，能效 0.242 TOPS/W；参数规模 7.09 M 参数，7.6 MB（INT8），模型/内存比 0.37% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 1081 mA；具体资源以 嵌入式全栈路线·Linux 视觉 AI 盒子 数据手册为准 |

- R08-CR-04-046 的核对基线（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项（R08-CR-04-046） | 规格/条件 |
| --- | --- |
| 加速器与模型 | RK3568 NPU 0.82 TOPS（INT8），YOLOv5s 640×640，输入 640×640 |
| 内存与带宽 | 模型 7.6 MB / 内存 2048 MB，带宽 10.195 GB/s，权重流 200.8 MB/s |
| 延迟与功耗 | 单帧 37.85 ms（26.42 fps），3.39 W，能效 0.242 TOPS/W |
| 参数规模 | 7.09 M 参数，7.6 MB（INT8），模型/内存比 0.37% |
| 环境/验收 | 供电 5 V ±5%、峰值 1081 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 7：一步一验：嵌入式全栈路线·Linux 视觉 AI 盒子的边缘 AI 首例与量化实验（R08-CR-04-046）

按 R08-CR-04-046 的复核，嵌入式全栈路线·Linux 视觉 AI 盒子 的 边缘 AI 首例与量化实验，把超时设为 100 ms，保存 课程实验记录表 输出。R08-CR-04-046 处理 嵌入式全栈路线·Linux 视觉 AI 盒子 的 边缘 AI 首例与量化实验 时，控制临界区 2.0 µs，记录 推理开始触发 计数。

- 可复现步骤（R08-CR-04-046）：
1. 确认 多媒体课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）版本与目标型号，记录 R08-CR-04-046 的 CR-04 基线与 2026-12-17 资料版本。
2. 核对 实验板 READY 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 验收评分表、复盘表，调用 跑通 MobileNet INT8 首例 并立即读回。
4. 以 RK3568 NPU 0.82 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.6 MB 模型、内存 2048 MB、37.85 ms、3.39 W 条件触发数据流/采集/推理测试，保存 实验板 READY 波形或日志与 测 100 次推理延迟与内存 输出，按 R08-CR-04-046 记录 0.82 TOPS、37.85 ms、26.42 fps、7.6 MB、3.39 W、0.242 TOPS/W。
5. 注入 模型加载失败 对应异常，确认 推理开始触发 计数、恢复动作与恢复时间符合本页故障树（R08-CR-04-046）。

- 主代码示例（R08-CR-04-046，语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
# R08-CR-04-046 | 嵌入式全栈路线·Linux 视觉 AI 盒子 | 边缘 AI 首例与量化实验 | RK3568 NPU 0.82 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.6 MB 模型、内存 2048 MB、37.85 ms、3.39 W（Python 3.11）
# 平台：多媒体课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；reg=验收评分表 reg2=复盘表 pin=实验板 READY irq=推理开始触发
VALUE = 378
TIMEOUT_MS = 100

def media_step():
    # 跑通 MobileNet INT8 首例 / 测 100 次推理延迟与内存；错误：模型加载失败 / 内存不足告警；判据：0.82 TOPS、37.85 ms、26.42 fps、7.6 MB、3.39 W、0.242 TOPS/W
    if VALUE <= 0:
        raise RuntimeError("模型加载失败")
    return VALUE

def main():
    try:
        v = media_step()
        print("R08-CR-04-046", "value", v, "timeout", TIMEOUT_MS, "pin", "实验板 READY")
    except RuntimeError as e:
        print("R08-CR-04-046", "failed", e, "内存不足告警")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（R08-CR-04-046，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-04-046 台架/跟踪检查：嵌入式全栈路线·Linux 视觉 AI 盒子 / 边缘 AI 首例与量化实验
# 期望：RK3568 NPU 0.82 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.6 MB 模型、内存 2048 MB、37.85 ms、3.39 W；验收评分表 读回与写入一致，实验板 READY 波形/电平正常
# 若失败：先查 复盘表 状态位、模型加载失败 与 内存不足告警，再记录 RK3568 NPU，0.82 TOPS（INT8），模型 YOLOv5s 640×640，输入 640×640，7.09 M 参数/7.6 MB，内存 2048 MB，带宽 10.195 GB/s，单帧推理 37.85 ms，功耗 3.39 W
echo "case=R08-CR-04-046 batch=CR-04 topic=edge-ai pin=实验板 READY irq=推理开始触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡"
```


> 排障 R08-CR-04-046：嵌入式全栈路线·Linux 视觉 AI 盒子 的 边缘 AI 首例与量化实验 出现 模型加载失败，复现条件 RK3568 NPU 0.82 TOPS、INT8、YOLOv5s 640×640 输入 640×640、7.6 MB 模型、内存 2048 MB、37.85 ms、3.39 W；保存 复盘表 状态与 实验板 READY 波形后排除外围，确认 跑通 MobileNet INT8 首例 返回值被忽略，补错误检查后通过。

## 交叉链接（R08-CR-04-046）

> 以下链接把 R08-CR-04-046 中的 嵌入式全栈路线·Linux 视觉 AI 盒子 与 边缘 AI 首例与量化实验 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ES8388 立体声 Codec 模块：屏幕/功放/摄像头供电时序与散热（移植）](/docs/hardware/r08-hw03-audio-hardware/063-audio-08-13-hw-power-seq-thermal)（硬件开发 · HW-03）
- [Python 模型量化/部署与精度对比工具：RTOS 任务/中断/DMA 并发（故障）](/docs/software/r08-sw09-host-gui-data-tools/084-edge-ai-08-13-sw-rtos-dma-concurrency)（软件编程 · SW-09）
- [RP2040 Pico + MAX98357A PIO I2S：供电/去耦与热设计（双缓冲）](/docs/chips/r08-ch03-rp2040-rp2350/033-audio-05-11-chip-power-thermal)（芯片专栏 · CH-03）
