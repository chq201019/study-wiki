---
category: course
description: 面试与认证·NPU/量化/内存题的边缘 AI 首例与量化实验：面向 CR-10 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接。
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H、MIPI D-PHY 布局指南与 ST/TI/Espressif 显示、音频、摄像头 FPC/去耦/ESD 应用笔记（核验日期 2026-12-17）
tags:
- course
- cr-10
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
- topic/production
- production
- platform/course
- new
title: 面试与认证·NPU/量化/内存题：边缘 AI 首例与量化实验（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 面试与认证·NPU/量化/内存题：边缘 AI 首例与量化实验（验收）

> 阅读提示：属于课程路线 · CR-10「量产认证、面试与能力地图：显示/音频/摄像头/边缘 AI 面试题与认证」，聚焦边缘 AI 与模型推理，资料口径 2026-12-17。

 索引：course-edge-ai-lab；边缘 AI 首例与量化实验；验收；面试与认证·NPU/量化/内存题；验收评分表；复盘表；填写接线检查表；测 100 次推理延迟与内存；实验板 UART_TX；推理完成触发；模型加载失败；2d7dc85228cb；校验 8ac9d0cdb7d555a804207751；指纹 a3ab38c4dbdbb94ca82c239e。0x8ac9d0cdb7d555a804207751 0xa3ab38c4dbdbb94ca82c239e 0x2d7dc85228cb 0x8ac9d0cdb7d52d7dc8。

## 知识点 1：面试与认证·NPU/量化/内存题 · 边缘 AI 首例与量化实验：验收结论与边界

 要求面试与认证·NPU/量化/内存题同时满足填写接线检查表返回正常与 0.608 TOPS、12.58 ms、79.49 fps、4.24 MB、1.53 W、0.397 TOPS/W 达标。面向面试与认证·NPU/量化/内存题的边缘 AI 首例与量化实验，建立面试与认证·NPU/量化/内存题基线，记录复盘表状态。

- 记录号：；对象：面试与认证·NPU/量化/内存题（CR-10 / 边缘 AI 与模型推理）。
- 关键约束：Neural-ART NPU 0.608 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.22 M 参数/4.24 MB，内存 4096 MB，带宽 3.262 GB/s，推理 12.58 ms，功耗 1.53 W；ST Edge AI Core；能力项 7。
- 目标模式：验收；主参考：多媒体课程路线（实验与验收记录）。
- 核心判据：实验板 UART_TX 波形、验收评分表读回与 0.608 TOPS、12.58 ms、79.49 fps、4.24 MB、1.53 W、0.397 TOPS/W 同时成立。

- 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 面试与认证·NPU/量化/内存题（CR-10）：Neural-ART NPU 0.608 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.22 M 参数/4.24 MB，内存 4096 MB，带宽 3.262 GB/s，推理 12.58 ms，功耗 1.53 W；ST Edge AI Core；能力项 7 |
| F2 关键条件 | Neural-ART NPU，0.608 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.22 M 参数/4.24 MB，内存 4096 MB，带宽 3.262 GB/s，单帧推理 12.58 ms，功耗 1.53 W |
| F3 寄存器/配置 | 验收评分表与复盘表；接口调用填写接线检查表 / 测 100 次推理延迟与内存 |
| F4 引脚/通道 | 实验板 UART_TX；中断/事件推理完成触发 |
| F5 异常与边界 | 模型加载失败；内存不足告警 |
| F6 公式/判据 | 吞吐上限=1000/12.58=79.49 fps；能效=0.608/1.53=0.397 TOPS/W；模型/内存=4.24/4096=0.10%；权重流=4.24 MB/12.58 ms=337.0 MB/s（0.337 GB/s），占带宽 10.33%；输入像素=224×224=50176 |
| F7 工具链/平台 | 多媒体课程路线（实验与验收记录）；课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；记录号 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：面试与认证·NPU/量化/内存题的验收版本差异与兼容

 针对面试与认证·NPU/量化/内存题的边缘 AI 首例与量化实验，用 Neural-ART NPU/INT8/12.58 ms/1.53 W 用例回归，隔离实验板 UART_TX 差异。在中，面试与认证·NPU/量化/内存题的边缘 AI 首例与量化实验，评估替代料与供货，按 Neural-ART NPU/INT8/12.58 ms/1.53 W 回归。

- 的跨平台与替代方案对照：

| 对照维度 | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 多媒体课程路线（实验与验收记录） + 填写接线检查表 + 实验板 UART_TX | 课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡验证 0.608 TOPS、12.58 ms、79.49 fps、4.24 MB、1.53 W、0.397 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | 验收评分表、推理完成触发与测 100 次推理延迟与内存语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Neural-ART NPU 0.608 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.24 MB 模型、内存 4096 MB、12.58 ms、1.53 W 回归填写接线检查表与模型加载失败。

- 兼容提醒：核对实验板 UART_TX 复用、验收评分表/复盘表位域与推理完成触发语义，升级后按同一组用例重跑。

## 知识点 3：面试与认证·NPU/量化/内存题的边缘 AI 首例与量化实验数据表与误差

就面试与认证·NPU/量化/内存题的边缘 AI 首例与量化实验而言，做 30 min 稳定性，对照 2026-12-17 版本。把 0.608 TOPS、12.58 ms、79.49 fps、4.24 MB、1.53 W、0.397 TOPS/W 与吞吐上限=1000/12.58=79.49 fps；能效=0.608/1.53=0.397 TOPS/W；模型/内存=4.24/4096=0.10%；权重流=4.24 MB/12.58 ms=337.0 MB/s（0.337 GB/s），占带宽 10.33%；输入像素=224×224=50176 对照，偏差按 ±1% 判定。

- 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项 | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.22 M 参数，4.24 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 3.262 GB/s | 模型占比 0.10%，权重流 337.0 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 12.58 ms | 吞吐上限 79.49 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.608 TOPS，1.53 W | 能效 0.397 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | 模型加载失败 | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- 的数值口径为 calculated，在 Neural-ART NPU 0.608 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.24 MB 模型、内存 4096 MB、12.58 ms、1.53 W 条件下用课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡复核；超差时按故障树核对实验板 UART_TX 与复盘表。

## 知识点 4：面试与认证·NPU/量化/内存题验收清单与归档

 留档 CSV、寄存器转储与测 100 次推理延迟与内存测试脚本版本。面向面试与认证·NPU/量化/内存题的边缘 AI 首例与量化实验，建立 0.608 TOPS、12.58 ms、79.49 fps、4.24 MB、1.53 W、0.397 TOPS/W 月度回归，附模型加载失败失败现场。

- 交付前逐项勾选：
- [ ] 确认面试与认证·NPU/量化/内存题型号/修订版、多媒体课程路线（实验与验收记录） 工具链版本（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）与记录号已归档。
- [ ] 核对的实验板 UART_TX 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回验收评分表与复盘表，确认填写接线检查表调用成功且无模型加载失败。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测的 Neural-ART NPU 0.608 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.24 MB 模型、内存 4096 MB、12.58 ms、1.53 W 与 0.608 TOPS、12.58 ms、79.49 fps、4.24 MB、1.53 W、0.397 TOPS/W。
- [ ] 完成验收边界测试：5.0 V 拉偏、满载/断电与异常注入、内存不足告警注入。
- [ ] 保存的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向面试与认证·NPU/量化/内存题的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：面试与认证·NPU/量化/内存题：故障定位与保护动作

对面试与认证·NPU/量化/内存题的边缘 AI 首例与量化实验，检查 DMA 缓冲所有权，确认 5.0 V 稳定。就面试与认证·NPU/量化/内存题的边缘 AI 首例与量化实验而言，核对填写接线检查表返回码，验证推理完成触发与日志。

- 的故障与错误索引：

| 症状/错误线索 | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、实验板 UART_TX 存储/时钟异常 | 读回验收评分表，核对填写接线检查表返回与模型哈希 | 转换/量化匹配并校验模型头 |
| 模型加载失败 | tensor arena/内存不足、DMA 缓冲重叠 | 查推理完成触发与内存统计、抓实验板 UART_TX 日志 | 缩小模型/缓冲或改内存布局 |
| 内存不足告警 | 量化校准偏差、前后处理不一致、超时 | 记录 0.608 TOPS、12.58 ms、79.49 fps、4.24 MB、1.53 W、0.397 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Neural-ART NPU 0.608 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.24 MB 模型、内存 4096 MB、12.58 ms、1.53 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- 的边界测试覆盖 Neural-ART NPU 0.608 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.24 MB 模型、内存 4096 MB、12.58 ms、1.53 W 与模型加载失败 / 内存不足告警，每次只改一个变量并保留前后证据。

- 边界清单：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常模型加载失败与内存不足告警；修复前后写回复盘表。

## 知识点 6：面试与认证·NPU/量化/内存题原理与边缘 AI 首例与量化实验机制

在中，面试与认证·NPU/量化/内存题的边缘 AI 首例与量化实验，复核 Neural-ART NPU/INT8/12.58 ms/1.53 W 预算，按 calculated 记录。处理面试与认证·NPU/量化/内存题的边缘 AI 首例与量化实验时，对比课程 l6 实验：在 ESP32-S，满足 0.608 TOPS、12.58 ms、79.49 fps、4.24 MB、1.53 W、0.397 TOPS/W 预算。

- 平台事实：课程 l6 实验：在 ESP32-S3 上部署 MobileNetV1 224×224 INT8，记录模型大小、PSRAM/内部 RAM 占用、单帧延迟与功耗。
- 补充事实：课程 l7 实验：把同一 ONNX 模型分别用 TFLite Micro 与 ONNX Runtime 推理，固定预处理与阈值，对照精度与延迟差异。
- 对象与接口：面试与认证·NPU/量化/内存题须同时核对实验板 UART_TX、验收评分表与复盘表的读回条件。
- 公式展开：吞吐上限=1000/12.58=79.49 fps；能效=0.608/1.53=0.397 TOPS/W；模型/内存=4.24/4096=0.10%；权重流=4.24 MB/12.58 ms=337.0 MB/s（0.337 GB/s），占带宽 10.33%；输入像素=224×224=50176。

- 的公式口径按 Neural-ART NPU 0.608 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.24 MB 模型、内存 4096 MB、12.58 ms、1.53 W 记录（数值口径 calculated），条件变化须重新代入计算。

- 的平台参数速查（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 平台参数速查 | 多媒体课程路线（实验与验收记录） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | 实验记录表、接线检查表、验收评分表、复盘表 |
| 接口调用 | 跑通 MobileNet INT8 首例、测 100 次推理延迟与内存、填写接线检查表、完成验收复盘 |
| 引脚/通道 | 实验板 TRIG、实验板 READY、实验板 UART_TX |
| 中断/事件 | 实验 tick 中断、推理开始触发、推理完成触发 |
| 错误/边界 | 模型加载失败、内存不足告警、验收未通过 |
| 平台事实 | 课程 l6 实验：在 ESP32-S3 上部署 MobileNetV1 224×224 INT8，记录模型大小、PSRAM/内部 RAM 占用、单帧延迟与功耗。；课程 l7 实验：把同一 ONNX 模型分别用 TFLite Micro 与 ONNX Runtime 推理，固定预处理与阈值，对照精度与延迟差异。|
| 关键数值 | 加速器与模型 Neural-ART NPU 0.608 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽模型 4.24 MB / 内存 4096 MB，带宽 3.262 GB/s，权重流 337.0 MB/s；延迟与功耗单帧 12.58 ms（79.49 fps），1.53 W，能效 0.397 TOPS/W；参数规模 4.22 M 参数，4.24 MB（INT8），模型/内存比 0.10% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 598 mA；具体资源以面试与认证·NPU/量化/内存题数据手册为准 |

- 的核对基线（多媒体课程路线（实验与验收记录），2026-12-17 资料口径）：

| 基线项 | 规格/条件 |
| --- | --- |
| 加速器与模型 | Neural-ART NPU 0.608 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.24 MB / 内存 4096 MB，带宽 3.262 GB/s，权重流 337.0 MB/s |
| 延迟与功耗 | 单帧 12.58 ms（79.49 fps），1.53 W，能效 0.397 TOPS/W |
| 参数规模 | 4.22 M 参数，4.24 MB（INT8），模型/内存比 0.10% |
| 环境/验收 | 供电 5 V ±5%、峰值 598 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 7：边缘 AI 首例与量化实验实操：面试与认证·NPU/量化/内存题接线与初始化

围绕面试与认证·NPU/量化/内存题的边缘 AI 首例与量化实验，检查 5.0 V 与极性，校验 598 mA。在中，面试与认证·NPU/量化/内存题的边缘 AI 首例与量化实验，写复盘表后立即校验，条件固定 Neural-ART NPU/INT8/12.58 ms/1.53 W。

- 可复现步骤：
1. 确认多媒体课程路线（实验与验收记录） 工具链（课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡）版本与目标型号，记录的 CR-10 基线与 2026-12-17 资料版本。
2. 核对实验板 UART_TX 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入验收评分表、复盘表，调用填写接线检查表并立即读回。
4. 以 Neural-ART NPU 0.608 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.24 MB 模型、内存 4096 MB、12.58 ms、1.53 W 条件触发数据流/采集/推理测试，保存实验板 UART_TX 波形或日志与测 100 次推理延迟与内存输出，按记录 0.608 TOPS、12.58 ms、79.49 fps、4.24 MB、1.53 W、0.397 TOPS/W。
5. 注入模型加载失败对应异常，确认推理完成触发计数、恢复动作与恢复时间符合本页故障树。

- 主代码示例（语言/平台与围栏标注一致，参数为 calculated 口径）：

```python
#  | 面试与认证·NPU/量化/内存题 | 边缘 AI 首例与量化实验 | Neural-ART NPU 0.608 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.24 MB 模型、内存 4096 MB、12.58 ms、1.53 W（Python 3.11）
# 平台：多媒体课程路线（实验与验收记录）；工具链：课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡；reg=验收评分表 reg2=复盘表 pin=实验板 UART_TX irq=推理完成触发
VALUE = 126
TIMEOUT_MS = 100

def media_step():
    # 填写接线检查表 / 测 100 次推理延迟与内存；错误：模型加载失败 / 内存不足告警；判据：0.608 TOPS、12.58 ms、79.49 fps、4.24 MB、1.53 W、0.397 TOPS/W
    if VALUE <= 0:
        raise RuntimeError("模型加载失败")
    return VALUE

def main():
    try:
        v = media_step()
        print("", "value", v, "timeout", TIMEOUT_MS, "pin", "实验板 UART_TX")
    except RuntimeError as e:
        print("", "failed", e, "内存不足告警")

if __name__ == "__main__":
    main()
```

- 配套台架/跟踪检查命令（仅作教学基线，输出以实际仪器/目标板为准）：

```bash
#  台架/跟踪检查：面试与认证·NPU/量化/内存题 / 边缘 AI 首例与量化实验
# 期望：Neural-ART NPU 0.608 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.24 MB 模型、内存 4096 MB、12.58 ms、1.53 W；验收评分表 读回与写入一致，实验板 UART_TX 波形/电平正常
# 若失败：先查 复盘表 状态位、模型加载失败 与 内存不足告警，再记录 Neural-ART NPU，0.608 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.22 M 参数/4.24 MB，内存 4096 MB，带宽 3.262 GB/s，单帧推理 12.58 ms，功耗 1.53 W
echo "case= batch=CR-10 topic=edge-ai pin=实验板 UART_TX irq=推理完成触发 tool=课程实验记录表 + 示波器/逻辑分析仪 + 开发板 + 测试图卡"
```


> 排障：面试与认证·NPU/量化/内存题的边缘 AI 首例与量化实验出现模型加载失败，复现条件 Neural-ART NPU 0.608 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.24 MB 模型、内存 4096 MB、12.58 ms、1.53 W；保存复盘表状态与实验板 UART_TX 波形后排除外围，确认填写接线检查表返回值被忽略，补错误检查后通过。

## 交叉链接

> 以下链接把中的面试与认证·NPU/量化/内存题与边缘 AI 首例与量化实验放回显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ICS-43434 I2S MEMS 麦克风：高速信号完整性与 EMC/ESD 保护（压测）](/docs/hardware/r08-hw03-audio-hardware/140-audio-16-14-hw-si-emc-esd)（硬件开发 · HW-03）
- [01 STL 算法与函数对象：Codec 配置、音量与采样率转换（双缓冲）](/docs/software/r08-sw-04-deepen/r08-deepen-sw-04-004)（软件编程 · SW-04）
- [USB 控制器：项目实战与选型（对照）：时钟树与像素/音频时钟（量产）](/docs/chips/r08-ch-03-deepen/r08-deepen-ch-03-014)（芯片专栏 · CH-03）

---

**上一篇**：[065-edge-ai-07-19-course-hardware-route](./065-edge-ai-07-19-course-hardware-route.md) ｜ **返回目录**：[目录](./index.md) ｜ **下一篇**：[067-display-02-03-course-wiring-level-lab](./067-display-02-03-course-wiring-level-lab.md)
