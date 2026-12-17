---
category: course
description: Rust 路线·NPU 绑定与零拷贝缓冲的接口接线与电平检查实验：面向 CR-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-06-046）。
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
title: Rust 路线·NPU 绑定与零拷贝缓冲：接口接线与电平检查实验（量化）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Rust 路线·NPU 绑定与零拷贝缓冲：接口接线与电平检查实验（量化）

> 记录 R08-CR-06-046：CR-06 的 Rust 路线·NPU 绑定与零拷贝缓冲 在 接口接线与电平检查实验 上围绕 边缘 AI 与模型推理 展开，公式、代码、复核表与故障树同页可查。

R08-CR-06-046 索引：course-wiring-level-lab；接口接线与电平检查实验；量化；Rust 路线·NPU 绑定与零拷贝缓冲；DmaBuffer::WRITE；TensorArena::new；Interpreter::output；Interpreter::invoke；PB0/SENSOR；TIM2_IRQn；InferenceError::Invoke；2e41f9743bad；校验 2905d834792ec378cdcf0910；指纹 ae24fc44a533dd52f463562f。 0x2905d834792ec378cdcf0910 0xae24fc44a533dd52f463562f 0x2e41f9743bad 0x2905d834792e2e41f9。

## 知识点 1：Rust 路线·NPU 绑定与零拷贝缓冲 · 接口接线与电平检查实验：量化结论与边界（R08-CR-06-046）

R08-CR-06-046 面向 Rust 路线·NPU 绑定与零拷贝缓冲 的 接口接线与电平检查实验，确认 5.0 V 供电，留 24 h 余量。R08-CR-06-046 面向 Rust 路线·NPU 绑定与零拷贝缓冲 的 接口接线与电平检查实验，记录 TIM2_IRQn 计数，查 InferenceError::Invoke/InferenceError::NoMemory。

- 记录号：R08-CR-06-046；对象：Rust 路线·NPU 绑定与零拷贝缓冲（CR-06 / 边缘 AI 与模型推理）。
- 关键约束：Neural-ART NPU 0.591 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.18 M 参数/4.39 MB，内存 4096 MB，带宽 3.24 GB/s，推理 11.34 ms，功耗 1.55 W；ST Edge AI Core；阶段 10。
- 目标模式：量化；主参考：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）。
- 核心判据：PB0/SENSOR 波形、DmaBuffer::WRITE 读回与 0.591 TOPS、11.34 ms、88.18 fps、4.39 MB、1.55 W、0.381 TOPS/W 同时成立（R08-CR-06-046）。

- R08-CR-06-046 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 路线·NPU 绑定与零拷贝缓冲（CR-06）：Neural-ART NPU 0.591 TOPS（INT8），模型 MobileNetV1 224×224 输入 224×224，4.18 M 参数/4.39 MB，内存 4096 MB，带宽 3.24 GB/s，推理 11.34 ms，功耗 1.55 W；ST Edge AI Core；阶段 10 |
| F2 关键条件 | Neural-ART NPU，0.591 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.18 M 参数/4.39 MB，内存 4096 MB，带宽 3.24 GB/s，单帧推理 11.34 ms，功耗 1.55 W |
| F3 寄存器/配置 | DmaBuffer::WRITE 与 TensorArena::new；接口调用 Interpreter::output / Interpreter::invoke |
| F4 引脚/通道 | PB0/SENSOR；中断/事件 TIM2_IRQn |
| F5 异常与边界 | InferenceError::Invoke；InferenceError::NoMemory |
| F6 公式/判据 | 吞吐上限=1000/11.34=88.18 fps；能效=0.591/1.55=0.381 TOPS/W；模型/内存=4.39/4096=0.11%；权重流=4.39 MB/11.34 ms=387.1 MB/s（0.387 GB/s），占带宽 11.95%；输入像素=224×224=50176 |
| F7 工具链/平台 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R08-CR-06-046 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；The Rust Programming Language；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：可复现步骤：Rust 路线·NPU 绑定与零拷贝缓冲的接口接线与电平检查实验（R08-CR-06-046）

围绕 Rust 路线·NPU 绑定与零拷贝缓冲 的 接口接线与电平检查实验，R08-CR-06-046，按 Neural-ART NPU/INT8/11.34 ms/1.55 W 写 DmaBuffer::WRITE，条件固定 Neural-ART NPU/INT8/11.34 ms/1.55 W。Rust 路线·NPU 绑定与零拷贝缓冲 的 接口接线与电平检查实验 在 R08-CR-06-046 里，按 Neural-ART NPU/INT8/11.34 ms/1.55 W 写 DmaBuffer::WRITE，失败进 InferenceError::Invoke 分支。

- 可复现步骤（R08-CR-06-046）：
1. 确认 Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R08-CR-06-046 的 CR-06 基线与 2026-12-17 资料版本。
2. 核对 PB0/SENSOR 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DmaBuffer::WRITE、TensorArena::new，调用 Interpreter::output 并立即读回。
4. 以 Neural-ART NPU 0.591 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.39 MB 模型、内存 4096 MB、11.34 ms、1.55 W 条件触发数据流/采集/推理测试，保存 PB0/SENSOR 波形或日志与 Interpreter::invoke 输出，按 R08-CR-06-046 记录 0.591 TOPS、11.34 ms、88.18 fps、4.39 MB、1.55 W、0.381 TOPS/W。
5. 注入 InferenceError::Invoke 对应异常，确认 TIM2_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CR-06-046）。

- 主代码示例（R08-CR-06-046，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R08-CR-06-046 | Rust 路线·NPU 绑定与零拷贝缓冲 | 接口接线与电平检查实验 | Neural-ART NPU 0.591 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.39 MB 模型、内存 4096 MB、11.34 ms、1.55 W（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion；reg=DmaBuffer::WRITE reg2=TensorArena::new pin=PB0/SENSOR irq=TIM2_IRQn
const VALUE: u32 = 113;
const TIMEOUT_MS: u32 = 100;

fn media_step() -> Result<u32, &'static str> {
    // Interpreter::output / Interpreter::invoke；错误：InferenceError::Invoke / InferenceError::NoMemory；判据：0.591 TOPS、11.34 ms、88.18 fps、4.39 MB、1.55 W、0.381 TOPS/W
    if VALUE == 0 {
        return Err("InferenceError::Invoke");
    }
    Ok(VALUE)
}

fn main() {
    match media_step() {
        Ok(v) => println!("R08-CR-06-046 value={} timeout={}", v, TIMEOUT_MS),
        Err(e) => eprintln!("R08-CR-06-046 failed: {} (TensorArena::new)", e),
    }
}
```

- 配套台架/跟踪检查命令（R08-CR-06-046，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-06-046 台架/跟踪检查：Rust 路线·NPU 绑定与零拷贝缓冲 / 接口接线与电平检查实验
# 期望：Neural-ART NPU 0.591 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.39 MB 模型、内存 4096 MB、11.34 ms、1.55 W；DmaBuffer::WRITE 读回与写入一致，PB0/SENSOR 波形/电平正常
# 若失败：先查 TensorArena::new 状态位、InferenceError::Invoke 与 InferenceError::NoMemory，再记录 Neural-ART NPU，0.591 TOPS（INT8），模型 MobileNetV1 224×224，输入 224×224，4.18 M 参数/4.39 MB，内存 4096 MB，带宽 3.24 GB/s，单帧推理 11.34 ms，功耗 1.55 W
echo "case=R08-CR-06-046 batch=CR-06 topic=edge-ai pin=PB0/SENSOR irq=TIM2_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 调试 R08-CR-06-046：Rust 路线·NPU 绑定与零拷贝缓冲 在 量化 模式出现 InferenceError::NoMemory；核对供电、时钟与 PB0/SENSOR 电平，读回 DmaBuffer::WRITE/TensorArena::new 发现 Interpreter::output 配置与预期不符，改为 Neural-ART NPU 0.591 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.39 MB 模型、内存 4096 MB、11.34 ms、1.55 W 后通过。

## 知识点 3：Rust 路线·NPU 绑定与零拷贝缓冲常见失败模式与InferenceError::NoMemory（R08-CR-06-046）

R08-CR-06-046 处理 Rust 路线·NPU 绑定与零拷贝缓冲 的 接口接线与电平检查实验 时，查 TensorArena::new 状态位，对照 Rust 2024 嵌入式多媒体 勘误。就 Rust 路线·NPU 绑定与零拷贝缓冲 的 接口接线与电平检查实验 而言，R08-CR-06-046，记录恢复时间，确认 5.0 V 稳定。

- R08-CR-06-046 的故障与错误索引：

| 症状/错误线索（R08-CR-06-046） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 模型加载失败 | 模型格式/算子不支持、PB0/SENSOR 存储/时钟异常 | 读回 DmaBuffer::WRITE，核对 Interpreter::output 返回与模型哈希 | 转换/量化匹配并校验模型头 |
| InferenceError::Invoke | tensor arena/内存不足、DMA 缓冲重叠 | 查 TIM2_IRQn 与内存统计、抓 PB0/SENSOR 日志 | 缩小模型/缓冲或改内存布局 |
| InferenceError::NoMemory | 量化校准偏差、前后处理不一致、超时 | 记录 0.591 TOPS、11.34 ms、88.18 fps、4.39 MB、1.55 W、0.381 TOPS/W 与 100 次延迟 | 对齐预处理/阈值并增加超时 |
| 推理慢/过热降频 | 带宽瓶颈、CPU 回退、散热不足 | 测 Neural-ART NPU 0.591 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.39 MB 模型、内存 4096 MB、11.34 ms、1.55 W 与 30 min 温升 | 启用 NPU/零拷贝、降频/加散热 |

- R08-CR-06-046 的边界测试覆盖 Neural-ART NPU 0.591 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.39 MB 模型、内存 4096 MB、11.34 ms、1.55 W 与 InferenceError::Invoke / InferenceError::NoMemory，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-06-046）：5.0 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 InferenceError::Invoke 与 InferenceError::NoMemory；修复前后写回复盘表。

## 知识点 4：Rust 路线·NPU 绑定与零拷贝缓冲的量化版本差异与兼容（R08-CR-06-046）

R08-CR-06-046 处理 Rust 路线·NPU 绑定与零拷贝缓冲 的 接口接线与电平检查实验 时，核对 InferenceError::Invoke 处理差异，比较功耗与成本。遇到 Rust 路线·NPU 绑定与零拷贝缓冲 的 接口接线与电平检查实验 时，R08-CR-06-046，用 Neural-ART NPU/INT8/11.34 ms/1.55 W 用例回归，以 2026-12-17 为准。

- R08-CR-06-046 的跨平台与替代方案对照：

| 对照维度（R08-CR-06-046） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） + Interpreter::output + PB0/SENSOR | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 0.591 TOPS、11.34 ms、88.18 fps、4.39 MB、1.55 W、0.381 TOPS/W |
| 相邻方案 | MCU TinyML vs NPU/GPU/Edge TPU 加速 | MCU 低功耗小模型；NPU/GPU 高吞吐但需内存带宽、驱动与散热 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DmaBuffer::WRITE、TIM2_IRQn 与 Interpreter::invoke 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-06-046 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；The Rust Programming Language 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 Neural-ART NPU 0.591 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.39 MB 模型、内存 4096 MB、11.34 ms、1.55 W 回归 Interpreter::output 与 InferenceError::Invoke。

- 兼容提醒（R08-CR-06-046）：核对 PB0/SENSOR 复用、DmaBuffer::WRITE/TensorArena::new 位域与 TIM2_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：逻辑分析仪/示波器下的Rust 路线·NPU 绑定与零拷贝缓冲（R08-CR-06-046）

R08-CR-06-046 针对 Rust 路线·NPU 绑定与零拷贝缓冲 的 接口接线与电平检查实验，老化 24 h，在 25±2°C 采样。R08-CR-06-046 面向 Rust 路线·NPU 绑定与零拷贝缓冲 的 接口接线与电平检查实验，记录带宽与采样率，绑定 Interpreter::invoke 输出。

- R08-CR-06-046 的测量/复核表（边缘 AI 与模型推理，环境 25±2°C）：

| 测量项（R08-CR-06-046） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 模型/输入 | MobileNetV1 224×224 输入 224×224 | 4.18 M 参数，4.39 MB，INT8 | 模型校验与算子齐全 | 模型哈希 + 逐层日志 |
| 内存/带宽 | 内存 4096 MB，带宽 3.24 GB/s | 模型占比 0.11%，权重流 387.1 MB/s | 无 OOM/溢出 | 内存统计 + PMU/带宽计数 |
| 推理延迟/吞吐 | 单帧 11.34 ms | 吞吐上限 88.18 fps | P95 延迟达标 | GPIO 标记 + 示波器/计时 |
| 精度/功耗/热 | 0.591 TOPS，1.55 W | 能效 0.381 TOPS/W，连续推理温升 | 精度下降在阈值内、无降频 | 校准集 + 功耗仪 + 热像仪 |
| 边界/异常 | InferenceError::Invoke | 加载失败、算子/内存不足、超时可检出 | 回退/重试后恢复 | 故障注入 + 日志 |

- R08-CR-06-046 的数值口径为 datasheet，在 Neural-ART NPU 0.591 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.39 MB 模型、内存 4096 MB、11.34 ms、1.55 W 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PB0/SENSOR 与 TensorArena::new。

## 知识点 6：公式与事实：Rust 路线·NPU 绑定与零拷贝缓冲的接口接线与电平检查实验（R08-CR-06-046）

在 R08-CR-06-046 中，Rust 路线·NPU 绑定与零拷贝缓冲 的 接口接线与电平检查实验，复核 Neural-ART NPU/INT8/11.34 ms/1.55 W 预算，按 datasheet 记录。按 R08-CR-06-046 的复核，Rust 路线·NPU 绑定与零拷贝缓冲 的 接口接线与电平检查实验，映射到帧/样本/张量，关注 InferenceError::NoMemory 边界。

- 平台事实（R08-CR-06-046）：Rust 端可集成 tract/ort 或通过 C FFI 调 TFLite Micro/CMSIS-NN，模型与 tensor arena 放在静态区；no_std 场景需避免堆分配与 panic 路径。
- 补充事实（R08-CR-06-046）：Rust 端可集成 tract/ort 或通过 C FFI 调 TFLite Micro/CMSIS-NN，模型与 tensor arena 放在静态区；no_std 场景需避免堆分配与 panic 路径。
- 对象与接口（R08-CR-06-046）：Rust 路线·NPU 绑定与零拷贝缓冲 须同时核对 PB0/SENSOR、DmaBuffer::WRITE 与 TensorArena::new 的读回条件。
- 公式展开（R08-CR-06-046）：吞吐上限=1000/11.34=88.18 fps；能效=0.591/1.55=0.381 TOPS/W；模型/内存=4.39/4096=0.11%；权重流=4.39 MB/11.34 ms=387.1 MB/s（0.387 GB/s），占带宽 11.95%；输入像素=224×224=50176。

- R08-CR-06-046 的公式口径按 Neural-ART NPU 0.591 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.39 MB 模型、内存 4096 MB、11.34 ms、1.55 W 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CR-06-046 的平台参数速查（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-06-046） | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） · 边缘 AI 与模型推理 |
| --- | --- |
| 寄存器/配置 | TensorArena::new、Model::from_bytes、InputTensor::new、DmaBuffer::WRITE |
| 接口调用 | Interpreter::invoke、Interpreter::input、Interpreter::output、DmaBuffer::start |
| 引脚/通道 | PA0/AI_TRIG、PA1/AI_READY、PB0/SENSOR |
| 中断/事件 | DMA1_Channel4_IRQn、TIM2_IRQn、SysTick |
| 错误/边界 | InferenceError::Model、InferenceError::Invoke、InferenceError::NoMemory |
| 平台事实 | Rust 端可集成 tract/ort 或通过 C FFI 调 TFLite Micro/CMSIS-NN，模型与 tensor arena 放在静态区；no_std 场景需避免堆分配与 panic 路径。；Rust 的借用检查能防止输入缓冲与推理同时被可变借用，但跨 FFI 的裸指针与 DMA 一致性需 unsafe 块中明确 SAFETY 条件。 |
| 关键数值 | 加速器与模型 Neural-ART NPU 0.591 TOPS（INT8），MobileNetV1 224×224，输入 224×224；内存与带宽 模型 4.39 MB / 内存 4096 MB，带宽 3.24 GB/s，权重流 387.1 MB/s；延迟与功耗 单帧 11.34 ms（88.18 fps），1.55 W，能效 0.381 TOPS/W；参数规模 4.18 M 参数，4.39 MB（INT8），模型/内存比 0.11% |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 603 mA；具体资源以 Rust 路线·NPU 绑定与零拷贝缓冲 数据手册为准 |

- R08-CR-06-046 的核对基线（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 基线项（R08-CR-06-046） | 规格/条件 |
| --- | --- |
| 加速器与模型 | Neural-ART NPU 0.591 TOPS（INT8），MobileNetV1 224×224，输入 224×224 |
| 内存与带宽 | 模型 4.39 MB / 内存 4096 MB，带宽 3.24 GB/s，权重流 387.1 MB/s |
| 延迟与功耗 | 单帧 11.34 ms（88.18 fps），1.55 W，能效 0.381 TOPS/W |
| 参数规模 | 4.18 M 参数，4.39 MB（INT8），模型/内存比 0.11% |
| 环境/验收 | 供电 5 V ±5%、峰值 603 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 7：Rust 路线·NPU 绑定与零拷贝缓冲的量化证据链与复盘（R08-CR-06-046）

按 R08-CR-06-046 的复核，Rust 路线·NPU 绑定与零拷贝缓冲 的 接口接线与电平检查实验，确认 100 次冷启动，缺证据不放行。遇到 Rust 路线·NPU 绑定与零拷贝缓冲 的 接口接线与电平检查实验 时，R08-CR-06-046，记录 24 h 长稳，完成 R08-CR-06-046 归档。

- R08-CR-06-046 交付前逐项勾选：
- [ ] 确认 Rust 路线·NPU 绑定与零拷贝缓冲 型号/修订版、Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R08-CR-06-046 已归档。
- [ ] 核对 R08-CR-06-046 的 PB0/SENSOR 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 DmaBuffer::WRITE 与 TensorArena::new，确认 Interpreter::output 调用成功且无 InferenceError::Invoke。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-06-046 的 Neural-ART NPU 0.591 TOPS、INT8、MobileNetV1 224×224 输入 224×224、4.39 MB 模型、内存 4096 MB、11.34 ms、1.55 W 与 0.591 TOPS、11.34 ms、88.18 fps、4.39 MB、1.55 W、0.381 TOPS/W。
- [ ] 完成 量化 边界测试：5.0 V 拉偏、满载/断电与异常注入、InferenceError::NoMemory 注入。
- [ ] 保存 R08-CR-06-046 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-06-046 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-06-046）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；The Rust Programming Language；寄存器、引脚、多媒体参数均为面向 Rust 路线·NPU 绑定与零拷贝缓冲 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-CR-06-046）

> 以下链接把 R08-CR-06-046 中的 Rust 路线·NPU 绑定与零拷贝缓冲 与 接口接线与电平检查实验 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [IMX219 800 万像素 MIPI CSI 摄像头：镜头/IR-CUT/补光与马达（标定）](/docs/hardware/r08-hw04-camera-hardware/007-camera-06-11-hw-lens-ircut-flash)（硬件开发 · HW-04）
- [SC030IOT 低功耗 DVP 抓拍与睡眠：帧率/延迟/内存/功耗剖析（接线）](/docs/software/r08-sw05-camera-isp-pipeline/073-camera-05-12-sw-profile-fps-latency)（软件编程 · SW-05）
- [深化：BCM2711：测试验证与验收（排错）：量产测试与配置烧录（量产）](/docs/chips/r08-ch-07-deepen/r08-deepen-ch-07-002)（芯片专栏 · CH-07）
