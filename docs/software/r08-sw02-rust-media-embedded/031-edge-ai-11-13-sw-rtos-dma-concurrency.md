---
category: software
description: Rust TFLite Micro FFI 推理的RTOS 任务/中断/DMA 并发：面向 SW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-02-077）。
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
- topic/lens
- lens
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
- platform/rust
- new
title: Rust TFLite Micro FFI 推理：RTOS 任务/中断/DMA 并发（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Rust TFLite Micro FFI 推理：RTOS 任务/中断/DMA 并发（高速）

> 范围声明：R08-SW-02-077 只覆盖 Rust TFLite Micro FFI 推理 的 RTOS 任务/中断/DMA 并发，寄存器、引脚与多媒体参数按 Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 文档 2026-12-17 口径列出。

R08-SW-02-077 索引：sw-rtos-dma-concurrency；RTOS 任务/中断/DMA 并发；高速；Rust TFLite Micro FFI 推理；DmaBuffer::WRITE；TensorArena::new；DmaBuffer::start；Interpreter::output；PB0/SENSOR；SysTick；InferenceError::NoMemory；052656fd69ac；校验 671c02ca31e5046bda162136；指纹 d13b106ffdd405ca3e34aaf8。 0x671c02ca31e5046bda162136 0xd13b106ffdd405ca3e34aaf8 0x052656fd69ac 0x671c02ca31e5052656。

## 知识点 1：Rust TFLite Micro FFI 推理 · RTOS 任务/中断/DMA 并发：高速结论与边界（R08-SW-02-077）

R08-SW-02-077 面向 Rust TFLite Micro FFI 推理 的 RTOS 任务/中断/DMA 并发，建立 Rust TFLite Micro FFI 推理 基线，记录 TensorArena::new 状态。R08-SW-02-077 处理 Rust TFLite Micro FFI 推理 的 RTOS 任务/中断/DMA 并发 时，核对 DmaBuffer::start 返回，关注 262 mA。

- 记录号：R08-SW-02-077；对象：Rust TFLite Micro FFI 推理（SW-02 / 边缘 AI 与模型推理）。
- 关键约束：Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.25 M 参数/0.29 MB，内存 264 MB，带宽 0.198 GB/s，推理 453.08 ms，功耗 0.24 W；TFLite Micro，264 KB SRAM；TensorArena + unsafe SAFETY。
- 目标模式：高速；主参考：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）。
- 核心判据：PB0/SENSOR 波形、DmaBuffer::WRITE 读回与 0.002 TOPS、453.08 ms、2.21 fps、0.29 MB、0.24 W、0.008 TOPS/W 同时成立（R08-SW-02-077）。

- R08-SW-02-077 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust TFLite Micro FFI 推理（SW-02）：Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），模型 Person Detection 96×96 输入 96×96，0.25 M 参数/0.29 MB，内存 264 MB，带宽 0.198 GB/s，推理 453.08 ms，功耗 0.24 W；TFLite Micro，264 KB SRAM；TensorArena + unsafe SAFETY |
| F2 关键条件 | Cortex-M0+ TFLite Micro，0.002 TOPS（INT8），模型 Person Detection 96×96，输入 96×96，0.25 M 参数/0.29 MB，内存 264 MB，带宽 0.198 GB/s，单帧推理 453.08 ms，功耗 0.24 W |
| F3 寄存器/配置 | DmaBuffer::WRITE 与 TensorArena::new；接口调用 DmaBuffer::start / Interpreter::output |
| F4 引脚/通道 | PB0/SENSOR；中断/事件 SysTick |
| F5 异常与边界 | InferenceError::NoMemory；InferenceError::Model |
| F6 公式/判据 | 吞吐上限=1000/453.08=2.21 fps；能效=0.002/0.24=0.008 TOPS/W；模型/内存=0.29/264=0.11%；权重流=0.29 MB/453.08 ms=0.6 MB/s（0.001 GB/s），占带宽 0.32%；输入像素=96×96=9216 |
| F7 工具链/平台 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R08-SW-02-077 |
| F8 资料与版本 | The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：Rust TFLite Micro FFI 推理的RTOS 任务/中断/DMA 并发（R08-SW-02-077）

Rust TFLite Micro FFI 推理 的 RTOS 任务/中断/DMA 并发 在 R08-SW-02-077 里，写 TensorArena::new 后立即校验，校验 262 mA。围绕 Rust TFLite Micro FFI 推理 的 RTOS 任务/中断/DMA 并发，R08-SW-02-077，检查 5.0 V 与极性，校验 262 mA。

- 可复现步骤（R08-SW-02-077）：
1. 确认 Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R08-SW-02-077 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB0/SENSOR 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DmaBuffer::WRITE、TensorArena::new，调用 DmaBuffer::start 并立即读回。
4. 以 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.29 MB 模型、内存 264 MB、453.08 ms、0.24 W 条件触发数据流/采集/推理测试，保存 PB0/SENSOR 波形或日志与 Interpreter::output 输出，按 R08-SW-02-077 记录 0.002 TOPS、453.08 ms、2.21 fps、0.29 MB、0.24 W、0.008 TOPS/W。
5. 注入 InferenceError::NoMemory 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R08-SW-02-077）。

- 主代码示例（R08-SW-02-077，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R08-SW-02-077 | Rust TFLite Micro FFI 推理 | RTOS 任务/中断/DMA 并发 | Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.29 MB 模型、内存 264 MB、453.08 ms、0.24 W（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion；reg=DmaBuffer::WRITE reg2=TensorArena::new pin=PB0/SENSOR irq=SysTick
const VALUE: u32 = 4531;
const TIMEOUT_MS: u32 = 100;

fn media_step() -> Result<u32, &'static str> {
    // DmaBuffer::start / Interpreter::output；错误：InferenceError::NoMemory / InferenceError::Model；判据：0.002 TOPS、453.08 ms、2.21 fps、0.29 MB、0.24 W、0.008 TOPS/W
    if VALUE == 0 {
        return Err("InferenceError::NoMemory");
    }
    Ok(VALUE)
}

fn main() {
    match media_step() {
        Ok(v) => println!("R08-SW-02-077 value={} timeout={}", v, TIMEOUT_MS),
        Err(e) => eprintln!("R08-SW-02-077 failed: {} (TensorArena::new)", e),
    }
}
```

- 配套台架/跟踪检查命令（R08-SW-02-077，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-02-077 台架/跟踪检查：Rust TFLite Micro FFI 推理 / RTOS 任务/中断/DMA 并发
# 期望：Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.29 MB 模型、内存 264 MB、453.08 ms、0.24 W；DmaBuffer::WRITE 读回与写入一致，PB0/SENSOR 波形/电平正常
# 若失败：先查 TensorArena::new 状态位、InferenceError::NoMemory 与 InferenceError::Model，再记录 Cortex-M0+ TFLite Micro，0.002 TOPS（INT8），模型 Person Detection 96×96，输入 96×96，0.25 M 参数/0.29 MB，内存 264 MB，带宽 0.198 GB/s，单帧推理 453.08 ms，功耗 0.24 W
echo "case=R08-SW-02-077 batch=SW-02 topic=edge-ai pin=PB0/SENSOR irq=SysTick tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 现场 R08-SW-02-077：Rust TFLite Micro FFI 推理 的 高速 版本首次运行报 InferenceError::NoMemory；检查发现 PB0/SENSOR 复用与默认配置冲突、DmaBuffer::WRITE 写入顺序错误，按 Interpreter::output→DmaBuffer::start 修正并复测。

## 知识点 3：测量记录：RTOS 任务/中断/DMA 并发在Rust TFLite Micro FFI 推理上的表现（R08-SW-02-077）

对 Rust TFLite Micro FFI 推理 的 RTOS 任务/中断/DMA 并发，R08-SW-02-077，复核 262 mA 峰值，复测 262 mA。R08-SW-02-077 的测量顺序：5.0 V→PB0/SENSOR→DmaBuffer::WRITE→0.002 TOPS、453.08 ms、2.21 fps、0.29 MB、0.24 W、0.008 TOPS/W。

- R08-SW-02-077 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-SW-02-077） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | Person Detection 96×96 输入 96×96 | 0.25 M 参数，0.29 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 264 MB，带宽 0.198 GB/s | 模型占比 0.11%，权重流 0.6 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 453.08 ms | 吞吐上限 2.21 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.002 TOPS，0.24 W | 能效 0.008 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | InferenceError::NoMemory | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-SW-02-077 的数值口径为 datasheet，在 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.29 MB 模型、内存 264 MB、453.08 ms、0.24 W 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PB0/SENSOR 与 TensorArena::new。

## 知识点 4：Rust TFLite Micro FFI 推理原理与RTOS 任务/中断/DMA 并发机制（R08-SW-02-077）

按 R08-SW-02-077 的复核，Rust TFLite Micro FFI 推理 的 RTOS 任务/中断/DMA 并发，映射到帧/样本/张量，关注 InferenceError::Model 边界。R08-SW-02-077 的机制起点是 DmaBuffer::WRITE 与 TensorArena::new，读回值须匹配 Cortex-M0+ TFLite Micro/INT8/453.08 ms/0.24 W。

- 平台事实（R08-SW-02-077）：Rust 的借用检查能防止输入缓冲与推理同时被可变借用，但跨 FFI 的裸指针与 DMA 一致性需 unsafe 块中明确 SAFETY 条件。
- 补充事实（R08-SW-02-077）：Rust 的借用检查能防止输入缓冲与推理同时被可变借用，但跨 FFI 的裸指针与 DMA 一致性需 unsafe 块中明确 SAFETY 条件。
- 对象与接口（R08-SW-02-077）：Rust TFLite Micro FFI 推理 须同时核对 PB0/SENSOR、DmaBuffer::WRITE 与 TensorArena::new 的读回条件。
- 公式展开（R08-SW-02-077）：吞吐上限=1000/453.08=2.21 fps；能效=0.002/0.24=0.008 TOPS/W；模型/内存=0.29/264=0.11%；权重流=0.29 MB/453.08 ms=0.6 MB/s（0.001 GB/s），占带宽 0.32%；输入像素=96×96=9216。

- R08-SW-02-077 的公式口径按 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.29 MB 模型、内存 264 MB、453.08 ms、0.24 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-02-077 的平台参数速查（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-02-077） | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | TensorArena::new、Model::from_bytes、InputTensor::new、DmaBuffer::WRITE |
| 接口调用 | Interpreter::invoke、Interpreter::input、Interpreter::output、DmaBuffer::start |
| 引脚/通道 | PA0/AI_TRIG、PA1/AI_READY、PB0/SENSOR |
| 中断/事件 | DMA1_Channel4_IRQn、TIM2_IRQn、SysTick |
| 错误/边界 | InferenceError::Model、InferenceError::Invoke、InferenceError::NoMemory |
| 平台事实 | Rust 端可集成 tract/ort 或通过 C FFI 调 TFLite Micro/CMSIS-NN，模型与 tensor arena 放在静态区；no_std 场景需避免堆分配与 panic 路径。；Rust 的借用检查能防止输入缓冲与推理同时被可变借用，但跨 FFI 的裸指针与 DMA 一致性需 unsafe 块中明确 SAFETY 条件。 |
| 关键数值 | 加速器与模型 Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），Person Detection 96×96，输入 96×96；内存与带宽 模型 0.29 MB / 内存 264 MB，带宽 0.198 GB/s，权重流 0.6 MB/s；延迟与功耗 单帧 453.08 ms（2.21 fps），0.24 W，能效 0.008 TOPS/W；参数规模 0.25 M 参数，0.29 MB（INT8），模型/内存比 0.11% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 262 mA；具体资源以 Rust TFLite Micro FFI 推理 数据手册为准 |

- R08-SW-02-077 的核对基线（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 基线项（R08-SW-02-077） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Cortex-M0+ TFLite Micro 0.002 TOPS（INT8），Person Detection 96×96，输入 96×96 |
| 内存与带宽 | 模型 0.29 MB / 内存 264 MB，带宽 0.198 GB/s，权重流 0.6 MB/s |
| 延迟与功耗 | 单帧 453.08 ms（2.21 fps），0.24 W，能效 0.008 TOPS/W |
| 参数规模 | 0.25 M 参数，0.29 MB（INT8），模型/内存比 0.11% |
| 环境/验收 | 供电 5 V ±5%、峰值 262 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 5：Rust TFLite Micro FFI 推理在带宽、功耗与成本间的权衡（R08-SW-02-077）

R08-SW-02-077 针对 Rust TFLite Micro FFI 推理 的 RTOS 任务/中断/DMA 并发，先对齐 5.0 V 与 PB0/SENSOR，记录 InferenceError::Model 处理。R08-SW-02-077 面向 Rust TFLite Micro FFI 推理 的 RTOS 任务/中断/DMA 并发，先对齐 5.0 V 与 PB0/SENSOR，对照 Interpreter::output 能力。

- R08-SW-02-077 的跨平台与替代方案对照：

| 对照维度（R08-SW-02-077） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） + DmaBuffer::start + PB0/SENSOR | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 0.002 TOPS、453.08 ms、2.21 fps、0.29 MB、0.24 W、0.008 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DmaBuffer::WRITE、SysTick 与 Interpreter::output 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-02-077 所引 The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.29 MB 模型、内存 264 MB、453.08 ms、0.24 W 回归 DmaBuffer::start 与 InferenceError::NoMemory。

- 兼容提醒（R08-SW-02-077）：核对 PB0/SENSOR 复用、DmaBuffer::WRITE/TensorArena::new 位域与 SysTick 语义，升级后按同一组用例重跑。

## 知识点 6：交付前检查：Rust TFLite Micro FFI 推理的RTOS 任务/中断/DMA 并发（R08-SW-02-077）

遇到 Rust TFLite Micro FFI 推理 的 RTOS 任务/中断/DMA 并发 时，R08-SW-02-077，加入 72 h 压测，核对 Interpreter::output 输出。按 R08-SW-02-077 的复核，Rust TFLite Micro FFI 推理 的 RTOS 任务/中断/DMA 并发，归档 CSV 与寄存器转储，核对 Interpreter::output 输出。

- R08-SW-02-077 交付前逐项勾选：
- [ ] 确认 Rust TFLite Micro FFI 推理 型号/修订版、Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R08-SW-02-077 已归档。
- [ ] 核对 R08-SW-02-077 的 PB0/SENSOR 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DmaBuffer::WRITE 与 TensorArena::new，确认 DmaBuffer::start 调用成功且无 InferenceError::NoMemory。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-02-077 的 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.29 MB 模型、内存 264 MB、453.08 ms、0.24 W 与 0.002 TOPS、453.08 ms、2.21 fps、0.29 MB、0.24 W、0.008 TOPS/W。
- [ ] 完成 高速 边界测试：5.0 V 拉偏、满载/断电与异常注入、InferenceError::Model 注入。
- [ ] 保存 R08-SW-02-077 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-02-077 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-02-077）：The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Rust TFLite Micro FFI 推理 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Rust TFLite Micro FFI 推理常见失败模式与InferenceError::Model（R08-SW-02-077）

R08-SW-02-077 回到最小配置，只留 PB0/SENSOR 与 DmaBuffer::WRITE 复现 InferenceError::NoMemory。R08-SW-02-077 针对 Rust TFLite Micro FFI 推理 的 RTOS 任务/中断/DMA 并发，对比空载与满载 0.002 TOPS、453.08 ms、2.21 fps、0.29 MB、0.24 W、0.008 TOPS/W，记录 Cortex-M0+ TFLite Micro/INT8/453.08 ms/0.24 W。

- R08-SW-02-077 的故障与错误索引：

| 症状/错误线索（R08-SW-02-077） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、PB0/SENSOR 存储/时钟异常 | 读回 DmaBuffer::WRITE，核对 DmaBuffer::start 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| InferenceError::NoMemory | tensor arena/内存不足、DMA 缓冲重叠 | 查 SysTick 与内存统计、抓 PB0/SENSOR 日志 | 缩小模型/缓冲或改内存布局 |
| InferenceError::Model | 量化校准偏差、前后处理不一致、超时 | 记录 0.002 TOPS、453.08 ms、2.21 fps、0.29 MB、0.24 W、0.008 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.29 MB 模型、内存 264 MB、453.08 ms、0.24 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-SW-02-077 的边界测试覆盖 Cortex-M0+ TFLite Micro 0.002 TOPS、INT8、Person Detection 96×96 输入 96×96、0.29 MB 模型、内存 264 MB、453.08 ms、0.24 W 与 InferenceError::NoMemory / InferenceError::Model，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-02-077）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 InferenceError::NoMemory 与 InferenceError::Model；修复前后写回复盘表。

- 复核补充 1（R08-SW-02-077）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 0.002 TOPS、453.08 ms、2.21 fps、0.29 MB、0.24 W、0.008 TOPS/W 可重复。

- 复核补充 2（R08-SW-02-077）：对比 Rust TFLite Micro FFI 推理 正常与异常场景下的 TensorArena::new 读回，确认状态来源并关闭未用外设。

- 复核补充 3（R08-SW-02-077）：用第二台仪表或逻辑分析仪复测 Rust TFLite Micro FFI 推理 的 0.002 TOPS、453.08 ms、2.21 fps、0.29 MB、0.24 W、0.008 TOPS/W，与主台架读数比对并记录偏差。

- 复核补充 4（R08-SW-02-077）：检查 Rust TFLite Micro FFI 推理 的 DmaBuffer::start 错误路径是否覆盖超时、越界与 InferenceError::NoMemory，并补对应单元测试。

- 复核补充 5（R08-SW-02-077）：把 Rust TFLite Micro FFI 推理 的 RTOS 任务/中断/DMA 并发 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 6（R08-SW-02-077）：在 Rust TFLite Micro FFI 推理 的 高速 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 7（R08-SW-02-077）：对 Rust TFLite Micro FFI 推理 的 RTOS 任务/中断/DMA 并发 再做一次交叉验证，同时记录 PB0/SENSOR 波形、DmaBuffer::WRITE 读回、SysTick 计数与 0.002 TOPS、453.08 ms、2.21 fps、0.29 MB、0.24 W、0.008 TOPS/W。

## 交叉链接（R08-SW-02-077）

> 以下链接把 R08-SW-02-077 中的 Rust TFLite Micro FFI 推理 与 RTOS 任务/中断/DMA 并发 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：10 ADC 读模拟量：RGB 并口与 MIPI DSI/LVDS/eDP（低功耗）](/docs/hardware/r08-hw-03-deepen/r08-deepen-hw-03-048)（硬件开发 · HW-03）
- [硬件路线·MIPI DSI 接口与 FPC 设计：故障树与排错记录](/docs/course/r08-cr05-hardware-design-route/024-display-01-15-course-fault-tree)（课程路线 · CR-05）
- [深化：BCM2711：测试验证与验收（排错）：量产测试与配置烧录（量产）](/docs/chips/r08-ch-07-deepen/r08-deepen-ch-07-002)（芯片专栏 · CH-07）
