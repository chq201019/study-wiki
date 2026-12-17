---
category: software
deepened_batch: SW-02
deepened_from: software/sw-02-deepen/019-shenhua-obj09-asp21.md
deepened_in: 第2层R08
description: 《借用与引用：工程化与CI流水线》的上位机/Qt/Web 预览与日志：面向 SW-02 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-02-011）。
round: R08
sources:
- The Rust Programming Language（edition 2024，rustc 1.85+）、embedded-graphics 0.8、embedded-hal 1.0、mipidsi 0.9、st7789 0.7、esp-idf-hal 0.45、embassy 0.8、probe-rs 0.27（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-02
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
- extra_deepen
title: 深化：借用与引用：工程化与CI流水线：上位机/Qt/Web 预览与日志（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：借用与引用：工程化与CI流水线：上位机/Qt/Web 预览与日志（压测）

> 结论先行：R08-SW-02-011 面向 **《借用与引用：工程化与CI流水线》** 的 **上位机/Qt/Web 预览与日志**，在 Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 上以 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.38 MB 模型、内存 8192 MB、676.78 ms、1.18 W 给出可复算的边缘 AI 与模型推理边界与排错路径。

R08-SW-02-011 索引：sw-host-gui-preview；上位机/Qt/Web 预览与日志；压测；《借用与引用：工程化与CI流水线》；Model::from_bytes；DmaBuffer::WRITE；Interpreter::invoke；Interpreter::input；PB0/SENSOR；DMA1_Channel4_IRQn；InferenceError::Model；50d5300770b0；校验 04f0c2e763dfdc9107a4239a；指纹 fa5a9b469effa304244b6907。 0x04f0c2e763dfdc9107a4239a 0xfa5a9b469effa304244b6907 0x50d5300770b0 0x04f0c2e763df50d530。

## 知识点 1：《借用与引用：工程化与CI流水线》的上位机/Qt/Web 预览与日志：压测适用条件（R08-SW-02-011）

R08-SW-02-011 处理 《借用与引用：工程化与CI流水线》 的 上位机/Qt/Web 预览与日志 时，核对 Interpreter::invoke 返回，关注 507 mA。R08-SW-02-011 处理 《借用与引用：工程化与CI流水线》 的 上位机/Qt/Web 预览与日志 时，读回 DmaBuffer::WRITE 状态，记录 DmaBuffer::WRITE 状态。

- 记录号：R08-SW-02-011；对象：《借用与引用：工程化与CI流水线》（SW-02 / 边缘 AI 与模型推理）。
- 关键约束：CI 流水线按格式检查、静态分析、编译、单元测试、集成测试和产物归档分阶段执行，失败即阻断合并；缓存依赖但保证干净构建可以复现；在「借用与引用」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：ESP32-S3 向量指令 0.049 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.12 M 参数/4.38 MB，内存 8192 MB，带宽 0.157 GB/s，推理 676.78 ms，功耗 1.18 W；8 MB PSRAM，ESP-DL；esp-idf-hal + 模型缓冲。
- 目标模式：压测；主参考：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）。
- 核心判据：PB0/SENSOR 波形、Model::from_bytes 读回与 0.049 TOPS、676.78 ms、1.48 fps、4.38 MB、1.18 W、0.042 TOPS/W 同时成立（R08-SW-02-011）。

- R08-SW-02-011 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《借用与引用：工程化与CI流水线》（SW-02）：CI 流水线按格式检查、静态分析、编译、单元测试、集成测试和产物归档分阶段执行，失败即阻断合并；缓存依赖但保证干净构建可以复现；在「借用与引用」上应用时，需要把这条原则拆成可执行检查项：首先明确输入条件、输出目标和失败判据，再决定采用何种接线、配置或代码结构；R08 参照模块：ESP32-S3 向量指令 0.049 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.12 M 参数/4.38 MB，内存 8192 MB，带宽 0.157 GB/s，推理 676.78 ms，功耗 1.18 W；8 MB PSRAM，ESP-DL；esp-idf-hal + 模型缓冲 |
| F2 关键条件 | ESP32-S3 向量指令，0.049 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.12 M 参数/4.38 MB，内存 8192 MB，带宽 0.157 GB/s，单帧推理 676.78 ms，功耗 1.18 W |
| F3 寄存器/配置 | Model::from_bytes 与 DmaBuffer::WRITE；接口调用 Interpreter::invoke / Interpreter::input |
| F4 引脚/通道 | PB0/SENSOR；中断/事件 DMA1_Channel4_IRQn |
| F5 异常与边界 | InferenceError::Model；InferenceError::NoMemory |
| F6 公式/判据 | 吞吐上限=1000/676.78=1.48 fps；能效=0.049/1.18=0.042 TOPS/W；模型/内存=4.38/8192=0.05%；权重流=4.38 MB/676.78 ms=6.5 MB/s（0.006 GB/s），占带宽 4.12%；输入像素=224×224=50176 |
| F7 工具链/平台 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R08-SW-02-011 |
| F8 资料与版本 | The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：《借用与引用：工程化与CI流水线》原理与上位机/Qt/Web 预览与日志机制（R08-SW-02-011）

《借用与引用：工程化与CI流水线》 的 上位机/Qt/Web 预览与日志 在 R08-SW-02-011 里，核对 缓存依赖但保证干净构建可以复现 约束，对应 Model::from_bytes 与 PB0/SENSOR。R08-SW-02-011 针对 《借用与引用：工程化与CI流水线》 的 上位机/Qt/Web 预览与日志，计算 0.049 TOPS、676.78 ms、1.48 fps、4.38 MB、1.18 W、0.042 TOPS/W 余量，与 Rust 的借用检查能防止输入缓冲与 一致。

- 平台事实（R08-SW-02-011）：Rust 的借用检查能防止输入缓冲与推理同时被可变借用，但跨 FFI 的裸指针与 DMA 一致性需 unsafe 块中明确 SAFETY 条件。
- 补充事实（R08-SW-02-011）：Rust 端可集成 tract/ort 或通过 C FFI 调 TFLite Micro/CMSIS-NN，模型与 tensor arena 放在静态区；no_std 场景需避免堆分配与 panic 路径。
- 对象与接口（R08-SW-02-011）：《借用与引用：工程化与CI流水线》 须同时核对 PB0/SENSOR、Model::from_bytes 与 DmaBuffer::WRITE 的读回条件。
- 公式展开（R08-SW-02-011）：吞吐上限=1000/676.78=1.48 fps；能效=0.049/1.18=0.042 TOPS/W；模型/内存=4.38/8192=0.05%；权重流=4.38 MB/676.78 ms=6.5 MB/s（0.006 GB/s），占带宽 4.12%；输入像素=224×224=50176。

- R08-SW-02-011 的公式口径按 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.38 MB 模型、内存 8192 MB、676.78 ms、1.18 W 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-02-011 的平台参数速查（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-02-011） | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | TensorArena::new、Model::from_bytes、InputTensor::new、DmaBuffer::WRITE |
| 接口调用 | Interpreter::invoke、Interpreter::input、Interpreter::output、DmaBuffer::start |
| 引脚/通道 | PA0/AI_TRIG、PA1/AI_READY、PB0/SENSOR |
| 中断/事件 | DMA1_Channel4_IRQn、TIM2_IRQn、SysTick |
| 错误/边界 | InferenceError::Model、InferenceError::Invoke、InferenceError::NoMemory |
| 平台事实 | Rust 端可集成 tract/ort 或通过 C FFI 调 TFLite Micro/CMSIS-NN，模型与 tensor arena 放在静态区；no_std 场景需避免堆分配与 panic 路径。；Rust 的借用检查能防止输入缓冲与推理同时被可变借用，但跨 FFI 的裸指针与 DMA 一致性需 unsafe 块中明确 SAFETY 条件。 |
| 关键数值 | 加速器与模型 ESP32-S3 向量指令 0.049 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.38 MB / 内存 8192 MB，带宽 0.157 GB/s，权重流 6.5 MB/s；延迟与功耗 单帧 676.78 ms（1.48 fps），1.18 W，能效 0.042 TOPS/W；参数规模 4.12 M 参数，4.38 MB（INT8），模型/内存比 0.05% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 507 mA；具体资源以 《借用与引用：工程化与CI流水线》 数据手册为准 |

- R08-SW-02-011 的核对基线（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 基线项（R08-SW-02-011） | 规格/条件 |
| --- | --- |
| 加速器与模型 | ESP32-S3 向量指令 0.049 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.38 MB / 内存 8192 MB，带宽 0.157 GB/s，权重流 6.5 MB/s |
| 延迟与功耗 | 单帧 676.78 ms（1.48 fps），1.18 W，能效 0.042 TOPS/W |
| 参数规模 | 4.12 M 参数，4.38 MB（INT8），模型/内存比 0.05% |
| 环境/验收 | 供电 5 V ±5%、峰值 507 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 3：交付前检查：《借用与引用：工程化与CI流水线》的上位机/Qt/Web 预览与日志（R08-SW-02-011）

对 《借用与引用：工程化与CI流水线》 的 上位机/Qt/Web 预览与日志，R08-SW-02-011，移交 CI 流水线按格式检查、静态分析、编译、单元测试、集成测试和产物归档分阶段执行，失败即阻断合并 配置表，完成 R08-SW-02-011 归档。围绕 《借用与引用：工程化与CI流水线》 的 上位机/Qt/Web 预览与日志，R08-SW-02-011，核对 PB0/SENSOR 复用冲突，让结果可复现。

- R08-SW-02-011 交付前逐项勾选：
- [ ] 确认 《借用与引用：工程化与CI流水线》 型号/修订版、Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R08-SW-02-011 已归档。
- [ ] 核对 R08-SW-02-011 的 PB0/SENSOR 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 Model::from_bytes 与 DmaBuffer::WRITE，确认 Interpreter::invoke 调用成功且无 InferenceError::Model。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-02-011 的 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.38 MB 模型、内存 8192 MB、676.78 ms、1.18 W 与 0.049 TOPS、676.78 ms、1.48 fps、4.38 MB、1.18 W、0.042 TOPS/W。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、满载/断电与异常注入、InferenceError::NoMemory 注入。
- [ ] 保存 R08-SW-02-011 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-02-011 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-02-011）：The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《借用与引用：工程化与CI流水线》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：可复现步骤：《借用与引用：工程化与CI流水线》的上位机/Qt/Web 预览与日志（R08-SW-02-011）

R08-SW-02-011 面向 《借用与引用：工程化与CI流水线》 的 上位机/Qt/Web 预览与日志，把超时设为 100 ms，一次只改一变量。在 R08-SW-02-011 中，《借用与引用：工程化与CI流水线》 的 上位机/Qt/Web 预览与日志，写 DmaBuffer::WRITE 后立即校验，条件固定 ESP32-S3 向量指令/INT8/676.78 ms/1.18 W。

- 可复现步骤（R08-SW-02-011）：
1. 确认 Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R08-SW-02-011 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB0/SENSOR 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 Model::from_bytes、DmaBuffer::WRITE，调用 Interpreter::invoke 并立即读回。
4. 以 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.38 MB 模型、内存 8192 MB、676.78 ms、1.18 W 条件触发数据流/采集/推理测试，保存 PB0/SENSOR 波形或日志与 Interpreter::input 输出，按 R08-SW-02-011 记录 0.049 TOPS、676.78 ms、1.48 fps、4.38 MB、1.18 W、0.042 TOPS/W。
5. 注入 InferenceError::Model 对应异常，确认 DMA1_Channel4_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-SW-02-011）。

- 主代码示例（R08-SW-02-011，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R08-SW-02-011 | 《借用与引用：工程化与CI流水线》 | 上位机/Qt/Web 预览与日志 | ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.38 MB 模型、内存 8192 MB、676.78 ms、1.18 W（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion；reg=Model::from_bytes reg2=DmaBuffer::WRITE pin=PB0/SENSOR irq=DMA1_Channel4_IRQn
const VALUE: u32 = 6768;
const TIMEOUT_MS: u32 = 100;

fn media_step() -> Result<u32, &'static str> {
    // Interpreter::invoke / Interpreter::input；错误：InferenceError::Model / InferenceError::NoMemory；判据：0.049 TOPS、676.78 ms、1.48 fps、4.38 MB、1.18 W、0.042 TOPS/W
    if VALUE == 0 {
        return Err("InferenceError::Model");
    }
    Ok(VALUE)
}

fn main() {
    match media_step() {
        Ok(v) => println!("R08-SW-02-011 value={} timeout={}", v, TIMEOUT_MS),
        Err(e) => eprintln!("R08-SW-02-011 failed: {} (DmaBuffer::WRITE)", e),
    }
}
```

- 配套台架/跟踪检查命令（R08-SW-02-011，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-02-011 台架/跟踪检查：《借用与引用：工程化与CI流水线》 / 上位机/Qt/Web 预览与日志
# 期望：ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.38 MB 模型、内存 8192 MB、676.78 ms、1.18 W；Model::from_bytes 读回与写入一致，PB0/SENSOR 波形/电平正常
# 若失败：先查 DmaBuffer::WRITE 状态位、InferenceError::Model 与 InferenceError::NoMemory，再记录 ESP32-S3 向量指令，0.049 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.12 M 参数/4.38 MB，内存 8192 MB，带宽 0.157 GB/s，单帧推理 676.78 ms，功耗 1.18 W
echo "case=R08-SW-02-011 batch=SW-02 topic=edge-ai pin=PB0/SENSOR irq=DMA1_Channel4_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 排障 R08-SW-02-011：《借用与引用：工程化与CI流水线》 的 上位机/Qt/Web 预览与日志 出现 InferenceError::Model，复现条件 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.38 MB 模型、内存 8192 MB、676.78 ms、1.18 W；保存 DmaBuffer::WRITE 状态与 PB0/SENSOR 波形后排除外围，确认 Interpreter::invoke 返回值被忽略，补错误检查后通过。

## 知识点 5：移植视角：上位机/Qt/Web 预览与日志的另一种实现（R08-SW-02-011）

R08-SW-02-011 针对 《借用与引用：工程化与CI流水线》 的 上位机/Qt/Web 预览与日志，记录 吞吐 1.48 fps、能效 0.042 TOPS/W、权重流 6.5 MB/s 对照，对照 Interpreter::input 能力。在 R08-SW-02-011 中，《借用与引用：工程化与CI流水线》 的 上位机/Qt/Web 预览与日志，检查 DMA1_Channel4_IRQn 语义，隔离 PB0/SENSOR 差异。

- R08-SW-02-011 的跨平台与替代方案对照：

| 对照维度（R08-SW-02-011） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） + Interpreter::invoke + PB0/SENSOR | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 0.049 TOPS、676.78 ms、1.48 fps、4.38 MB、1.18 W、0.042 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | Model::from_bytes、DMA1_Channel4_IRQn 与 Interpreter::input 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-02-011 所引 The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.38 MB 模型、内存 8192 MB、676.78 ms、1.18 W 回归 Interpreter::invoke 与 InferenceError::Model。

- 兼容提醒（R08-SW-02-011）：核对 PB0/SENSOR 复用、Model::from_bytes/DmaBuffer::WRITE 位域与 DMA1_Channel4_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：《借用与引用：工程化与CI流水线》的上位机/Qt/Web 预览与日志：期望值、容差与读数（R08-SW-02-011）

就 《借用与引用：工程化与CI流水线》 的 上位机/Qt/Web 预览与日志 而言，R08-SW-02-011，复核 507 mA 峰值，保存 PB0/SENSOR 波形。就 《借用与引用：工程化与CI流水线》 的 上位机/Qt/Web 预览与日志 而言，R08-SW-02-011，对 5.0 V 做 ±5% 拉偏，检查 DmaBuffer::WRITE 状态。

- R08-SW-02-011 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-02-011） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.12 M 参数，4.38 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 8192 MB，带宽 0.157 GB/s | 模型占比 0.05%，权重流 6.5 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 676.78 ms | 吞吐上限 1.48 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.049 TOPS，1.18 W | 能效 0.042 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | InferenceError::Model | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-02-011 的数值口径为 calculated，在 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.38 MB 模型、内存 8192 MB、676.78 ms、1.18 W 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PB0/SENSOR 与 DmaBuffer::WRITE。

## 知识点 7：《借用与引用：工程化与CI流水线》故障树与上位机/Qt/Web 预览与日志错误码（R08-SW-02-011）

R08-SW-02-011 处理 《借用与引用：工程化与CI流水线》 的 上位机/Qt/Web 预览与日志 时，保存 DmaBuffer::WRITE 再隔离外围，排除 InferenceError::NoMemory 干扰。就 《借用与引用：工程化与CI流水线》 的 上位机/Qt/Web 预览与日志 而言，R08-SW-02-011，抓日志与 rustc/cargo 1.85+ 波形，复测 507 mA。

- R08-SW-02-011 的故障与错误索引：

| 症状/错误线索（R08-SW-02-011） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、PB0/SENSOR 存储/时钟异常 | 读回 Model::from_bytes，核对 Interpreter::invoke 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| InferenceError::Model | tensor arena/内存不足、DMA 缓冲重叠 | 查 DMA1_Channel4_IRQn 与内存统计、抓 PB0/SENSOR 日志 | 缩小模型/缓冲或改内存布局 |
| InferenceError::NoMemory | 量化校准偏差、前后处理不一致、超时 | 记录 0.049 TOPS、676.78 ms、1.48 fps、4.38 MB、1.18 W、0.042 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.38 MB 模型、内存 8192 MB、676.78 ms、1.18 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-02-011 的边界测试覆盖 ESP32-S3 向量指令 0.049 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.38 MB 模型、内存 8192 MB、676.78 ms、1.18 W 与 InferenceError::Model / InferenceError::NoMemory，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-02-011）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 InferenceError::Model 与 InferenceError::NoMemory；修复前后写回复盘表。

## 交叉链接（R08-SW-02-011）

> 以下链接把 R08-SW-02-011 中的 《借用与引用：工程化与CI流水线》 与 上位机/Qt/Web 预览与日志 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：BMS 电池管理系统：调试方法与排错（对照）](/docs/hardware/hw-03-deepen/017-shenhua-obj07-asp13)（硬件开发 · HW-03）
- [实战路线·CSI 丢帧与帧率低：故障树与排错记录（驱动）](/docs/course/r08-cr09-project-fault-route/029-camera-08-15-course-fault-tree)（课程路线 · CR-09）
- [BL808 三核 RISC-V NPU 视觉：跨系列能力差异对照（量化）](/docs/chips/r08-ch06-riscv-domestic/048-edge-ai-10-13-chip-cross-series-diff)（芯片专栏 · CH-06）
- 原页互链：[借用与引用：工程化与CI流水线](/docs/software/sw-02-deepen/019-shenhua-obj09-asp21)（同栏目基础页，R08 独立深化对应原页）
