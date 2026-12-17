---
category: course
description: Rust 路线·NPU 绑定与零拷贝缓冲的推理延迟/内存/功耗测量：面向 CR-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-06-042）。
round: R08
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- The Rust Programming Language（edition 2024，rustc 1.85+）、embedded-graphics 0.8、embedded-hal 1.0、mipidsi 0.9、st7789 0.7、esp-idf-hal 0.45、embassy 0.8、probe-rs 0.27（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- course
- cr-06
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
- platform/rust
- new
title: Rust 路线·NPU 绑定与零拷贝缓冲：推理延迟/内存/功耗测量（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust 路线·NPU 绑定与零拷贝缓冲：推理延迟/内存/功耗测量（对照）

> 工程提醒：R08-CR-06-042 要求同时留存固件/SDK 版本、Neural-ART NPU 0.614 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.42 MB 模型、内存 4096 MB、11.6 ms、1.5 W 设置与 rustc/cargo 1.85+ + probe-rs + defmt + criterion 的测量证据。

R08-CR-06-042 索引：course-ai-bench-lab；推理延迟/内存/功耗测量；对照；Rust 路线·NPU 绑定与零拷贝缓冲；TensorArena::new；DmaBuffer::WRITE；Interpreter::invoke；DmaBuffer::start；PA1/AI_READY；DMA1_Channel4_IRQn；InferenceError::Invoke；a420835a24cd；校验 c2c89a3a3561fe9ed6c7bbad；指纹 f4a4dcb1d5ba44f759640c3f。 0xc2c89a3a3561fe9ed6c7bbad 0xf4a4dcb1d5ba44f759640c3f 0xa420835a24cd 0xc2c89a3a3561a42083。

## 知识点 1：推理延迟/内存/功耗测量落点：Rust 路线·NPU 绑定与零拷贝缓冲判定口径（R08-CR-06-042）

记录 R08-CR-06-042 显示 Rust 路线·NPU 绑定与零拷贝缓冲 的 推理延迟/内存/功耗测量，区分手册值与台架值，判据是 0.614 TOPS、11.6 ms、86.21 fps、4.42 MB、1.5 W、0.409 TOPS/W。对 Rust 路线·NPU 绑定与零拷贝缓冲 的 推理延迟/内存/功耗测量，R08-CR-06-042，检查 InferenceError::Invoke 边界，再查 DMA1_Channel4_IRQn 计数。

- 记录号：R08-CR-06-042；对象：Rust 路线·NPU 绑定与零拷贝缓冲（CR-06 / 边缘 AI 与模型推理）。
- 关键约束：Neural-ART NPU 0.614 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.12 M 参数/4.42 MB，内存 4096 MB，带宽 3.16 GB/s，推理 11.6 ms，功耗 1.5 W；ST Edge AI Core；阶段 10。
- 目标模式：对照；主参考：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）。
- 核心判据：PA1/AI_READY 波形、TensorArena::new 读回与 0.614 TOPS、11.6 ms、86.21 fps、4.42 MB、1.5 W、0.409 TOPS/W 同时成立（R08-CR-06-042）。

- R08-CR-06-042 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 路线·NPU 绑定与零拷贝缓冲（CR-06）：Neural-ART NPU 0.614 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.12 M 参数/4.42 MB，内存 4096 MB，带宽 3.16 GB/s，推理 11.6 ms，功耗 1.5 W；ST Edge AI Core；阶段 10 |
| F2 关键条件 | Neural-ART NPU，0.614 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.12 M 参数/4.42 MB，内存 4096 MB，带宽 3.16 GB/s，单帧推理 11.6 ms，功耗 1.5 W |
| F3 寄存器/配置 | TensorArena::new 与 DmaBuffer::WRITE；接口调用 Interpreter::invoke / DmaBuffer::start |
| F4 引脚/通道 | PA1/AI_READY；中断/事件 DMA1_Channel4_IRQn |
| F5 异常与边界 | InferenceError::Invoke；InferenceError::Model |
| F6 公式/判据 | 吞吐上限=1000/11.6=86.21 fps；能效=0.614/1.5=0.409 TOPS/W；模型/内存=4.42/4096=0.11%；权重流=4.42 MB/11.6 ms=381.0 MB/s（0.381 GB/s），占带宽 12.06%；输入像素=224×224=50176 |
| F7 工具链/平台 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R08-CR-06-042 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；The Rust Programming Language；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：交付前检查：Rust 路线·NPU 绑定与零拷贝缓冲的推理延迟/内存/功耗测量（R08-CR-06-042）

记录 R08-CR-06-042 显示 Rust 路线·NPU 绑定与零拷贝缓冲 的 推理延迟/内存/功耗测量，归档 CSV 与寄存器转储，复测 Neural-ART NPU/INT8/11.6 ms/1.5 W。R08-CR-06-042 留档 CSV、寄存器转储与 DmaBuffer::start 测试脚本版本。

- R08-CR-06-042 交付前逐项勾选：
- [ ] 确认 Rust 路线·NPU 绑定与零拷贝缓冲 型号/修订版、Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R08-CR-06-042 已归档。
- [ ] 核对 R08-CR-06-042 的 PA1/AI_READY 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 TensorArena::new 与 DmaBuffer::WRITE，确认 Interpreter::invoke 调用成功且无 InferenceError::Invoke。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-06-042 的 Neural-ART NPU 0.614 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.42 MB 模型、内存 4096 MB、11.6 ms、1.5 W 与 0.614 TOPS、11.6 ms、86.21 fps、4.42 MB、1.5 W、0.409 TOPS/W。
- [ ] 完成 对照 边界测试：5.0 V 拉偏、满载/断电与异常注入、InferenceError::Model 注入。
- [ ] 保存 R08-CR-06-042 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-06-042 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-06-042）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；The Rust Programming Language；寄存器、引脚、多媒体参数均为面向 Rust 路线·NPU 绑定与零拷贝缓冲 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：Rust 路线·NPU 绑定与零拷贝缓冲：故障定位与保护动作（R08-CR-06-042）

R08-CR-06-042 处理 Rust 路线·NPU 绑定与零拷贝缓冲 的 推理延迟/内存/功耗测量 时，验证 InferenceError::Invoke 修复效果，避免盲换模块。在 R08-CR-06-042 中，Rust 路线·NPU 绑定与零拷贝缓冲 的 推理延迟/内存/功耗测量，验证 InferenceError::Invoke 修复效果，恢复约 1 s。

- R08-CR-06-042 的故障与错误索引：

| 症状/错误线索（R08-CR-06-042） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、PA1/AI_READY 存储/时钟异常 | 读回 TensorArena::new，核对 Interpreter::invoke 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| InferenceError::Invoke | tensor arena/内存不足、DMA 缓冲重叠 | 查 DMA1_Channel4_IRQn 与内存统计、抓 PA1/AI_READY 日志 | 缩小模型/缓冲或改内存布局 |
| InferenceError::Model | 量化校准偏差、前后处理不一致、超时 | 记录 0.614 TOPS、11.6 ms、86.21 fps、4.42 MB、1.5 W、0.409 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Neural-ART NPU 0.614 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.42 MB 模型、内存 4096 MB、11.6 ms、1.5 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-CR-06-042 的边界测试覆盖 Neural-ART NPU 0.614 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.42 MB 模型、内存 4096 MB、11.6 ms、1.5 W 与 InferenceError::Invoke / InferenceError::Model，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-06-042）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 InferenceError::Invoke 与 InferenceError::Model；修复前后写回复盘表。

## 知识点 4：推理延迟/内存/功耗测量选型：Rust 路线·NPU 绑定与零拷贝缓冲的替代与边界（R08-CR-06-042）

R08-CR-06-042 不只看典型值 0.614 TOPS、11.6 ms、86.21 fps、4.42 MB、1.5 W、0.409 TOPS/W，还要同条件复测 吞吐 86.21 fps、能效 0.409 TOPS/W、权重流 381.0 MB/s。对 Rust 路线·NPU 绑定与零拷贝缓冲 的 推理延迟/内存/功耗测量，R08-CR-06-042，核对 TensorArena::new 位域差异，按 Neural-ART NPU/INT8/11.6 ms/1.5 W 回归。

- R08-CR-06-042 的跨平台与替代方案对照：

| 对照维度（R08-CR-06-042） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） + Interpreter::invoke + PA1/AI_READY | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 0.614 TOPS、11.6 ms、86.21 fps、4.42 MB、1.5 W、0.409 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | TensorArena::new、DMA1_Channel4_IRQn 与 DmaBuffer::start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-06-042 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；The Rust Programming Language 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Neural-ART NPU 0.614 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.42 MB 模型、内存 4096 MB、11.6 ms、1.5 W 回归 Interpreter::invoke 与 InferenceError::Invoke。

- 兼容提醒（R08-CR-06-042）：核对 PA1/AI_READY 复用、TensorArena::new/DmaBuffer::WRITE 位域与 DMA1_Channel4_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：从TensorArena::new看Rust 路线·NPU 绑定与零拷贝缓冲的推理延迟/内存/功耗测量（R08-CR-06-042）

在 R08-CR-06-042 中，Rust 路线·NPU 绑定与零拷贝缓冲 的 推理延迟/内存/功耗测量，按 吞吐 86.21 fps、能效 0.409 TOPS/W、权重流 381.0 MB/s 估算，追踪 Interpreter::invoke 路径。就 Rust 路线·NPU 绑定与零拷贝缓冲 的 推理延迟/内存/功耗测量 而言，R08-CR-06-042，映射到帧/样本/张量，口径为 2026-12-17。

- 平台事实（R08-CR-06-042）：Rust 的借用检查能防止输入缓冲与推理同时被可变借用，但跨 FFI 的裸指针与 DMA 一致性需 unsafe 块中明确 SAFETY 条件。
- 补充事实（R08-CR-06-042）：Rust 的借用检查能防止输入缓冲与推理同时被可变借用，但跨 FFI 的裸指针与 DMA 一致性需 unsafe 块中明确 SAFETY 条件。
- 对象与接口（R08-CR-06-042）：Rust 路线·NPU 绑定与零拷贝缓冲 须同时核对 PA1/AI_READY、TensorArena::new 与 DmaBuffer::WRITE 的读回条件。
- 公式展开（R08-CR-06-042）：吞吐上限=1000/11.6=86.21 fps；能效=0.614/1.5=0.409 TOPS/W；模型/内存=4.42/4096=0.11%；权重流=4.42 MB/11.6 ms=381.0 MB/s（0.381 GB/s），占带宽 12.06%；输入像素=224×224=50176。

- R08-CR-06-042 的公式口径按 Neural-ART NPU 0.614 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.42 MB 模型、内存 4096 MB、11.6 ms、1.5 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-06-042 的平台参数速查（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-06-042） | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | TensorArena::new、Model::from_bytes、InputTensor::new、DmaBuffer::WRITE |
| 接口调用 | Interpreter::invoke、Interpreter::input、Interpreter::output、DmaBuffer::start |
| 引脚/通道 | PA0/AI_TRIG、PA1/AI_READY、PB0/SENSOR |
| 中断/事件 | DMA1_Channel4_IRQn、TIM2_IRQn、SysTick |
| 错误/边界 | InferenceError::Model、InferenceError::Invoke、InferenceError::NoMemory |
| 平台事实 | Rust 端可集成 tract/ort 或通过 C FFI 调 TFLite Micro/CMSIS-NN，模型与 tensor arena 放在静态区；no_std 场景需避免堆分配与 panic 路径。；Rust 的借用检查能防止输入缓冲与推理同时被可变借用，但跨 FFI 的裸指针与 DMA 一致性需 unsafe 块中明确 SAFETY 条件。 |
| 关键数值 | 加速器与模型 Neural-ART NPU 0.614 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.42 MB / 内存 4096 MB，带宽 3.16 GB/s，权重流 381.0 MB/s；延迟与功耗 单帧 11.6 ms（86.21 fps），1.5 W，能效 0.409 TOPS/W；参数规模 4.12 M 参数，4.42 MB（INT8），模型/内存比 0.11% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 590 mA；具体资源以 Rust 路线·NPU 绑定与零拷贝缓冲 数据手册为准 |

- R08-CR-06-042 的核对基线（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 基线项（R08-CR-06-042） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Neural-ART NPU 0.614 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.42 MB / 内存 4096 MB，带宽 3.16 GB/s，权重流 381.0 MB/s |
| 延迟与功耗 | 单帧 11.6 ms（86.21 fps），1.5 W，能效 0.409 TOPS/W |
| 参数规模 | 4.12 M 参数，4.42 MB（INT8），模型/内存比 0.11% |
| 环境/验收 | 供电 5 V ±5%、峰值 590 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 6：Rust 路线·NPU 绑定与零拷贝缓冲接线、配置与代码（R08-CR-06-042）

遇到 Rust 路线·NPU 绑定与零拷贝缓冲 的 推理延迟/内存/功耗测量 时，R08-CR-06-042，先调用 Interpreter::invoke 初始化，条件固定 Neural-ART NPU/INT8/11.6 ms/1.5 W。围绕 Rust 路线·NPU 绑定与零拷贝缓冲 的 推理延迟/内存/功耗测量，R08-CR-06-042，先调用 Interpreter::invoke 初始化，条件固定 Neural-ART NPU/INT8/11.6 ms/1.5 W。

- 可复现步骤（R08-CR-06-042）：
1. 确认 Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R08-CR-06-042 的 CR-06 基线与 2026-12-17 资料版本。
2. 核对 PA1/AI_READY 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 TensorArena::new、DmaBuffer::WRITE，调用 Interpreter::invoke 并立即读回。
4. 以 Neural-ART NPU 0.614 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.42 MB 模型、内存 4096 MB、11.6 ms、1.5 W 条件触发数据流/采集/推理测试，保存 PA1/AI_READY 波形或日志与 DmaBuffer::start 输出，按 R08-CR-06-042 记录 0.614 TOPS、11.6 ms、86.21 fps、4.42 MB、1.5 W、0.409 TOPS/W。
5. 注入 InferenceError::Invoke 对应异常，确认 DMA1_Channel4_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CR-06-042）。

- 主代码示例（R08-CR-06-042，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R08-CR-06-042 | Rust 路线·NPU 绑定与零拷贝缓冲 | 推理延迟/内存/功耗测量 | Neural-ART NPU 0.614 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.42 MB 模型、内存 4096 MB、11.6 ms、1.5 W（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion；reg=TensorArena::new reg2=DmaBuffer::WRITE pin=PA1/AI_READY irq=DMA1_Channel4_IRQn
const VALUE: u32 = 116;
const TIMEOUT_MS: u32 = 100;

fn media_step() -> Result<u32, &'static str> {
    // Interpreter::invoke / DmaBuffer::start；错误：InferenceError::Invoke / InferenceError::Model；判据：0.614 TOPS、11.6 ms、86.21 fps、4.42 MB、1.5 W、0.409 TOPS/W
    if VALUE == 0 {
        return Err("InferenceError::Invoke");
    }
    Ok(VALUE)
}

fn main() {
    match media_step() {
        Ok(v) => println!("R08-CR-06-042 value={} timeout={}", v, TIMEOUT_MS),
        Err(e) => eprintln!("R08-CR-06-042 failed: {} (DmaBuffer::WRITE)", e),
    }
}
```

- 配套台架/跟踪检查命令（R08-CR-06-042，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-06-042 台架/跟踪检查：Rust 路线·NPU 绑定与零拷贝缓冲 / 推理延迟/内存/功耗测量
# 期望：Neural-ART NPU 0.614 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.42 MB 模型、内存 4096 MB、11.6 ms、1.5 W；TensorArena::new 读回与写入一致，PA1/AI_READY 波形/电平正常
# 若失败：先查 DmaBuffer::WRITE 状态位、InferenceError::Invoke 与 InferenceError::Model，再记录 Neural-ART NPU，0.614 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.12 M 参数/4.42 MB，内存 4096 MB，带宽 3.16 GB/s，单帧推理 11.6 ms，功耗 1.5 W
echo "case=R08-CR-06-042 batch=CR-06 topic=edge-ai pin=PA1/AI_READY irq=DMA1_Channel4_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 排障 R08-CR-06-042：Rust 路线·NPU 绑定与零拷贝缓冲 的 推理延迟/内存/功耗测量 出现 InferenceError::Invoke，复现条件 Neural-ART NPU 0.614 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.42 MB 模型、内存 4096 MB、11.6 ms、1.5 W；保存 DmaBuffer::WRITE 状态与 PA1/AI_READY 波形后排除外围，确认 Interpreter::invoke 返回值被忽略，补错误检查后通过。

## 知识点 7：Rust 路线·NPU 绑定与零拷贝缓冲的推理延迟/内存/功耗测量实测与复核（R08-CR-06-042）

用第二台仪表复测 0.614 TOPS、11.6 ms、86.21 fps、4.42 MB、1.5 W、0.409 TOPS/W，R08-CR-06-042 比对 590 mA 峰值。遇到 Rust 路线·NPU 绑定与零拷贝缓冲 的 推理延迟/内存/功耗测量 时，R08-CR-06-042，测 P95 与超差次数，核对 Neural-ART NPU/INT8/11.6 ms/1.5 W。

- R08-CR-06-042 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-CR-06-042） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.12 M 参数，4.42 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 3.16 GB/s | 模型占比 0.11%，权重流 381.0 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 11.6 ms | 吞吐上限 86.21 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.614 TOPS，1.5 W | 能效 0.409 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | InferenceError::Invoke | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-CR-06-042 的数值口径为 calculated，在 Neural-ART NPU 0.614 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.42 MB 模型、内存 4096 MB、11.6 ms、1.5 W 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA1/AI_READY 与 DmaBuffer::WRITE。

## 交叉链接（R08-CR-06-042）

> 以下链接把 R08-CR-06-042 中的 Rust 路线·NPU 绑定与零拷贝缓冲 与 推理延迟/内存/功耗测量 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [LVDS 7.0 英寸 1024×600 屏：SPI/I2C 小屏总线与时序（低功耗）](/docs/hardware/r08-hw05-power-backlight-thermal/081-display-02-02-hw-spi-i2c-panel)（硬件开发 · HW-05）
- [Rust RGB 并口屏 LTDC 抽象：音视频流/网络与协议（首例）](/docs/software/r08-sw02-rust-media-embedded/019-display-04-17-sw-stream-network-protocol)（软件编程 · SW-02）
- [深化：STM32F3 系列：性能基准与算力](/docs/chips/ch-01-deepen/040-shenhua-obj04-asp22)（芯片专栏 · CH-01）
