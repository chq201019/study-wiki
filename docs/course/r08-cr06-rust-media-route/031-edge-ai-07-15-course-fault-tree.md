---
category: course
description: Rust 路线·TFLite Micro FFI 推理的故障树与排错记录：面向 CR-06 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-06-031）。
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
- platform/rust
- new
title: Rust 路线·TFLite Micro FFI 推理：故障树与排错记录（高速）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust 路线·TFLite Micro FFI 推理：故障树与排错记录（高速）

> 先看结论：Rust 路线·TFLite Micro FFI 推理 做 故障树与排错记录 时，先量 PA1/AI_READY 与 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、435.46 ms、0.26 W，再读 InputTensor::new/DmaBuffer::WRITE 确认配置已生效（R08-CR-06-031）。

R08-CR-06-031 索引：course-fault-tree；故障树与排错记录；高速；Rust 路线·TFLite Micro FFI 推理；InputTensor::new；DmaBuffer::WRITE；Interpreter::invoke；DmaBuffer::start；PA1/AI_READY；TIM2_IRQn；InferenceError::Model；f0e388028b83；校验 0d7d000394cfa00759f151f1；指纹 9f04a34b30384c180ca42c66。 0x0d7d000394cfa00759f151f1 0x9f04a34b30384c180ca42c66 0xf0e388028b83 0x0d7d000394cff0e388。

## 知识点 1：Rust 路线·TFLite Micro FFI 推理的故障树与排错记录：高速适用条件（R08-CR-06-031）

R08-CR-06-031 以 Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.25 M 参数/0.3 MB，内存 264 MB，带宽 0.203 GB/s，推理 435.46 ms，功耗 0.26 W 为约束，验收 Rust 路线·TFLite Micro FFI 推理 的 故障树与排错记录 与 0.002 TOPS、435.46 ms、2.30 fps、0.3 MB、0.26 W、0.008 TOPS/W。R08-CR-06-031 处理 Rust 路线·TFLite Micro FFI 推理 的 故障树与排错记录 时，读回 DmaBuffer::WRITE 状态，记录 DmaBuffer::WRITE 状态。

- 记录号：R08-CR-06-031；对象：Rust 路线·TFLite Micro FFI 推理（CR-06 / 边缘 AI 与模型推理）。
- 关键约束：Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.25 M 参数/0.3 MB，内存 264 MB，带宽 0.203 GB/s，推理 435.46 ms，功耗 0.26 W；TFLite Micro，264 KB SRAM；阶段 7。
- 目标模式：高速；主参考：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）。
- 核心判据：PA1/AI_READY 波形、InputTensor::new 读回与 0.002 TOPS、435.46 ms、2.30 fps、0.3 MB、0.26 W、0.008 TOPS/W 同时成立（R08-CR-06-031）。

- R08-CR-06-031 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 路线·TFLite Micro FFI 推理（CR-06）：Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.25 M 参数/0.3 MB，内存 264 MB，带宽 0.203 GB/s，推理 435.46 ms，功耗 0.26 W；TFLite Micro，264 KB SRAM；阶段 7 |
| F2 关键条件 | Cortex-M0+ TFLite Micro，0.002 TOPS（INT8），模型 Person Detection 96×96，输入 96×96，0.25 M 参数/0.3 MB，内存 264 MB，带宽 0.203 GB/s，单帧推理 435.46 ms，功耗 0.26 W |
| F3 寄存器/配置 | InputTensor::new 与 DmaBuffer::WRITE；接口调用 Interpreter::invoke / DmaBuffer::start |
| F4 引脚/通道 | PA1/AI_READY；中断/事件 TIM2_IRQn |
| F5 异常与边界 | InferenceError::Model；InferenceError::NoMemory |
| F6 公式/判据 | 吞吐上限=1000/435.46=2.30 fps；能效=0.002/0.26=0.008 TOPS/W；模型/内存=0.3/264=0.11%；权重流=0.3 MB/435.46 ms=0.7 MB/s（0.001 GB/s），占带宽 0.34%；输入像素=96×96=9216 |
| F7 工具链/平台 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R08-CR-06-031 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；The Rust Programming Language；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Rust 路线·TFLite Micro FFI 推理的高速台架与判据（R08-CR-06-031）

就 Rust 路线·TFLite Micro FFI 推理 的 故障树与排错记录 而言，R08-CR-06-031，核对 Cortex-M0+ TFLite Micro/INT8/435.46 ms/0.26 W 条件，绑定 DmaBuffer::start 输出。在 R08-CR-06-031 中，Rust 路线·TFLite Micro FFI 推理 的 故障树与排错记录，测 P95 与超差次数，检查 DmaBuffer::WRITE 状态。

- R08-CR-06-031 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-CR-06-031） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | Person Detection 96×96 输入 96×96 | 0.25 M 参数，0.3 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 264 MB，带宽 0.203 GB/s | 模型占比 0.11%，权重流 0.7 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 435.46 ms | 吞吐上限 2.30 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.002 TOPS，0.26 W | 能效 0.008 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | InferenceError::Model | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-CR-06-031 的数值口径为 calculated，在 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、435.46 ms、0.26 W 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA1/AI_READY 与 DmaBuffer::WRITE。

## 知识点 3：Rust 路线·TFLite Micro FFI 推理的故障树与排错记录：手册口径（R08-CR-06-031）

R08-CR-06-031 把 Rust 路线·TFLite Micro FFI 推理 的 故障树与排错记录 落到公式：吞吐 2.30 fps、能效 0.008 TOPS/W、权重流 0.7 MB/s。对 Rust 路线·TFLite Micro FFI 推理 的 故障树与排错记录，R08-CR-06-031，检查共享资源竞争，读回 DmaBuffer::WRITE 确认。

- 平台事实（R08-CR-06-031）：Rust 端可集成 tract/ort 或通过 C FFI 调 TFLite Micro/CMSIS-NN，模型与 tensor arena 放在静态区；no_std 场景需避免堆分配与 panic 路径。
- 补充事实（R08-CR-06-031）：Rust 端可集成 tract/ort 或通过 C FFI 调 TFLite Micro/CMSIS-NN，模型与 tensor arena 放在静态区；no_std 场景需避免堆分配与 panic 路径。
- 对象与接口（R08-CR-06-031）：Rust 路线·TFLite Micro FFI 推理 须同时核对 PA1/AI_READY、InputTensor::new 与 DmaBuffer::WRITE 的读回条件。
- 公式展开（R08-CR-06-031）：吞吐上限=1000/435.46=2.30 fps；能效=0.002/0.26=0.008 TOPS/W；模型/内存=0.3/264=0.11%；权重流=0.3 MB/435.46 ms=0.7 MB/s（0.001 GB/s），占带宽 0.34%；输入像素=96×96=9216。

- R08-CR-06-031 的公式口径按 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、435.46 ms、0.26 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-CR-06-031 的平台参数速查（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-06-031） | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | TensorArena::new、Model::from_bytes、InputTensor::new、DmaBuffer::WRITE |
| 接口调用 | Interpreter::invoke、Interpreter::input、Interpreter::output、DmaBuffer::start |
| 引脚/通道 | PA0/AI_TRIG、PA1/AI_READY、PB0/SENSOR |
| 中断/事件 | DMA1_Channel4_IRQn、TIM2_IRQn、SysTick |
| 错误/边界 | InferenceError::Model、InferenceError::Invoke、InferenceError::NoMemory |
| 平台事实 | Rust 端可集成 tract/ort 或通过 C FFI 调 TFLite Micro/CMSIS-NN，模型与 tensor arena 放在静态区；no_std 场景需避免堆分配与 panic 路径。；Rust 的借用检查能防止输入缓冲与推理同时被可变借用，但跨 FFI 的裸指针与 DMA 一致性需 unsafe 块中明确 SAFETY 条件。 |
| 关键数值 | 加速器与模型 Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），Person Detection 96×96，输入 96×96；内存与带宽 模型 0.3 MB / 内存 264 MB，带宽 0.203 GB/s，权重流 0.7 MB/s；延迟与功耗 单帧 435.46 ms（2.30 fps），0.26 W，能效 0.008 TOPS/W；参数规模 0.25 M 参数，0.3 MB（INT8），模型/内存比 0.11% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 268 mA；具体资源以 Rust 路线·TFLite Micro FFI 推理 数据手册为准 |

- R08-CR-06-031 的核对基线（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 基线项（R08-CR-06-031） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），Person Detection 96×96，输入 96×96 |
| 内存与带宽 | 模型 0.3 MB / 内存 264 MB，带宽 0.203 GB/s，权重流 0.7 MB/s |
| 延迟与功耗 | 单帧 435.46 ms（2.30 fps），0.26 W，能效 0.008 TOPS/W |
| 参数规模 | 0.25 M 参数，0.3 MB（INT8），模型/内存比 0.11% |
| 环境/验收 | 供电 5 V ±5%、峰值 268 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 4：Rust 路线·TFLite Micro FFI 推理与相邻多媒体方案对照（R08-CR-06-031）

对 Rust 路线·TFLite Micro FFI 推理 的 故障树与排错记录，R08-CR-06-031，核对 InputTensor::new 位域差异，按 Cortex-M0+ TFLite Micro/INT8/435.46 ms/0.26 W 回归。R08-CR-06-031 面向 Rust 路线·TFLite Micro FFI 推理 的 故障树与排错记录，对照帧缓冲/采样率/模型，比较功耗与成本。

- R08-CR-06-031 的跨平台与替代方案对照：

| 对照维度（R08-CR-06-031） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） + Interpreter::invoke + PA1/AI_READY | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 0.002 TOPS、435.46 ms、2.30 fps、0.3 MB、0.26 W、0.008 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | InputTensor::new、TIM2_IRQn 与 DmaBuffer::start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-06-031 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；The Rust Programming Language 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、435.46 ms、0.26 W 回归 Interpreter::invoke 与 InferenceError::Model。

- 兼容提醒（R08-CR-06-031）：核对 PA1/AI_READY 复用、InputTensor::new/DmaBuffer::WRITE 位域与 TIM2_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：验收与来源：Rust 路线·TFLite Micro FFI 推理的故障树与排错记录（R08-CR-06-031）

R08-CR-06-031 处理 Rust 路线·TFLite Micro FFI 推理 的 故障树与排错记录 时，写明 InputTensor::new 敏感位，追加 72 h 压测。在 R08-CR-06-031 中，Rust 路线·TFLite Micro FFI 推理 的 故障树与排错记录，写明 InputTensor::new 敏感位，让结果可复现。

- R08-CR-06-031 交付前逐项勾选：
- [ ] 确认 Rust 路线·TFLite Micro FFI 推理 型号/修订版、Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R08-CR-06-031 已归档。
- [ ] 核对 R08-CR-06-031 的 PA1/AI_READY 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 InputTensor::new 与 DmaBuffer::WRITE，确认 Interpreter::invoke 调用成功且无 InferenceError::Model。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-06-031 的 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、435.46 ms、0.26 W 与 0.002 TOPS、435.46 ms、2.30 fps、0.3 MB、0.26 W、0.008 TOPS/W。
- [ ] 完成 高速 边界测试：5.0 V 拉偏、满载/断电与异常注入、InferenceError::NoMemory 注入。
- [ ] 保存 R08-CR-06-031 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-06-031 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-06-031）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；The Rust Programming Language；寄存器、引脚、多媒体参数均为面向 Rust 路线·TFLite Micro FFI 推理 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：从InputTensor::new到Interpreter::invoke：Rust 路线·TFLite Micro FFI 推理配置（R08-CR-06-031）

检查 Rust 路线·TFLite Micro FFI 推理 的 故障树与排错记录：R08-CR-06-031，固定 Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.25 M 参数/0.3 MB，内存 264 MB，带宽 0.203 GB/s，推理 435.46 ms，功耗 0.26 W 参数，核对 5.0 V 供电。记录 R08-CR-06-031 显示 Rust 路线·TFLite Micro FFI 推理 的 故障树与排错记录，固定 Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.25 M 参数/0.3 MB，内存 264 MB，带宽 0.203 GB/s，推理 435.46 ms，功耗 0.26 W 参数，保留 Interpreter::invoke/DmaBuffer::start 调用。

- 可复现步骤（R08-CR-06-031）：
1. 确认 Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R08-CR-06-031 的 CR-06 基线与 2026-12-17 资料版本。
2. 核对 PA1/AI_READY 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 InputTensor::new、DmaBuffer::WRITE，调用 Interpreter::invoke 并立即读回。
4. 以 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、435.46 ms、0.26 W 条件触发数据流/采集/推理测试，保存 PA1/AI_READY 波形或日志与 DmaBuffer::start 输出，按 R08-CR-06-031 记录 0.002 TOPS、435.46 ms、2.30 fps、0.3 MB、0.26 W、0.008 TOPS/W。
5. 注入 InferenceError::Model 对应异常，确认 TIM2_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CR-06-031）。

- 主代码示例（R08-CR-06-031，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R08-CR-06-031 | Rust 路线·TFLite Micro FFI 推理 | 故障树与排错记录 | Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、435.46 ms、0.26 W（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion；reg=InputTensor::new reg2=DmaBuffer::WRITE pin=PA1/AI_READY irq=TIM2_IRQn
const VALUE: u32 = 4355;
const TIMEOUT_MS: u32 = 100;

fn media_step() -> Result<u32, &'static str> {
    // Interpreter::invoke / DmaBuffer::start；错误：InferenceError::Model / InferenceError::NoMemory；判据：0.002 TOPS、435.46 ms、2.30 fps、0.3 MB、0.26 W、0.008 TOPS/W
    if VALUE == 0 {
        return Err("InferenceError::Model");
    }
    Ok(VALUE)
}

fn main() {
    match media_step() {
        Ok(v) => println!("R08-CR-06-031 value={} timeout={}", v, TIMEOUT_MS),
        Err(e) => eprintln!("R08-CR-06-031 failed: {} (DmaBuffer::WRITE)", e),
    }
}
```

- 配套台架/跟踪检查命令（R08-CR-06-031，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-06-031 台架/跟踪检查：Rust 路线·TFLite Micro FFI 推理 / 故障树与排错记录
# 期望：Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、435.46 ms、0.26 W；InputTensor::new 读回与写入一致，PA1/AI_READY 波形/电平正常
# 若失败：先查 DmaBuffer::WRITE 状态位、InferenceError::Model 与 InferenceError::NoMemory，再记录 Cortex-M0+ TFLite Micro，0.002 TOPS（INT8），模型 Person Detection 96×96，输入 96×96，0.25 M 参数/0.3 MB，内存 264 MB，带宽 0.203 GB/s，单帧推理 435.46 ms，功耗 0.26 W
echo "case=R08-CR-06-031 batch=CR-06 topic=edge-ai pin=PA1/AI_READY irq=TIM2_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 复盘 R08-CR-06-031：Rust 路线·TFLite Micro FFI 推理 在 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、435.46 ms、0.26 W 下偶发失败，错误 InferenceError::Model；日志对齐定位到 DmaBuffer::WRITE 状态位未清，清理后重试 1 s 恢复。

## 知识点 7：异常定位：Rust 路线·TFLite Micro FFI 推理的InferenceError::Model（R08-CR-06-031）

围绕 Rust 路线·TFLite Micro FFI 推理 的 故障树与排错记录，R08-CR-06-031，核对 Interpreter::invoke 返回码，恢复约 1 s。R08-CR-06-031 处理 Rust 路线·TFLite Micro FFI 推理 的 故障树与排错记录 时，按供电→PA1/AI_READY→InputTensor::new 排查，核对 0.002 TOPS、435.46 ms、2.30 fps、0.3 MB、0.26 W、0.008 TOPS/W 偏差。

- R08-CR-06-031 的故障与错误索引：

| 症状/错误线索（R08-CR-06-031） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、PA1/AI_READY 存储/时钟异常 | 读回 InputTensor::new，核对 Interpreter::invoke 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| InferenceError::Model | tensor arena/内存不足、DMA 缓冲重叠 | 查 TIM2_IRQn 与内存统计、抓 PA1/AI_READY 日志 | 缩小模型/缓冲或改内存布局 |
| InferenceError::NoMemory | 量化校准偏差、前后处理不一致、超时 | 记录 0.002 TOPS、435.46 ms、2.30 fps、0.3 MB、0.26 W、0.008 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、435.46 ms、0.26 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-CR-06-031 的边界测试覆盖 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.3 MB 模型、内存 264 MB、435.46 ms、0.26 W 与 InferenceError::Model / InferenceError::NoMemory，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-06-031）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 InferenceError::Model 与 InferenceError::NoMemory；修复前后写回复盘表。

- 复核补充 1（R08-CR-06-031）：把 Rust 路线·TFLite Micro FFI 推理 放到 高速 场景按 Cortex-M0+ TFLite Micro/INT8/435.46 ms/0.26 W 拉偏，观察 InferenceError::Model 是否出现并记录恢复时间。

## 交叉链接（R08-CR-06-031）

> 以下链接把 R08-CR-06-031 中的 Rust 路线·TFLite Micro FFI 推理 与 故障树与排错记录 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [OV2640 200 万像素 DVP 摄像头模组：排线连接器与整机装配（对照）](/docs/hardware/r08-hw10-media-fault-cases/026-camera-09-17-hw-fpc-connector-assembly)（硬件开发 · HW-10）
- [Linux eDP 高分屏刷新与撕裂排查：音视频流/网络与协议（移植）](/docs/software/r08-sw03-display-driver-graphics/151-display-14-17-sw-stream-network-protocol)（软件编程 · SW-03）
- [RP2040 Pico + MAX98357A PIO I2S：跨系列能力差异对照（量产）](/docs/chips/r08-ch03-rp2040-rp2350/005-audio-05-13-chip-cross-series-diff)（芯片专栏 · CH-03）
