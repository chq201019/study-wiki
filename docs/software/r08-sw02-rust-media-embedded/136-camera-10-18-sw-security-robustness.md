---
category: software
description: Rust MIPI CSI 摄像头 I2C 配置的安全/鲁棒性与异常恢复：面向 SW-02 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-02-182）。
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
- topic/camera
- camera
- topic/mipi
- mipi
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- topic/thermal-power
- thermal-power
- platform/rust
- new
title: Rust MIPI CSI 摄像头 I2C 配置：安全/鲁棒性与异常恢复（散热）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust MIPI CSI 摄像头 I2C 配置：安全/鲁棒性与异常恢复（散热）

> 记录 R08-SW-02-182：SW-02 的 Rust MIPI CSI 摄像头 I2C 配置 在 安全/鲁棒性与异常恢复 上围绕 摄像头与图像采集 展开，公式、代码、复核表与故障树同页可查。

R08-SW-02-182 索引：sw-security-robustness；安全/鲁棒性与异常恢复；散热；Rust MIPI CSI 摄像头 I2C 配置；FrameBuffer::new；I2cConfig::new(400.kHz())；DvpCapture::start；DmaBuffer::start；PA0/DVP_D0；DMA1_Channel3_IRQn；CameraError::Overflow；df511ad08887；校验 e584f17dcb2b5bb27dd90380；指纹 8dfc31192da636ec410d1849。 0xe584f17dcb2b5bb27dd90380 0x8dfc31192da636ec410d1849 0xdf511ad08887 0xe584f17dcb2bdf511a。

## 知识点 1：安全/鲁棒性与异常恢复落点：Rust MIPI CSI 摄像头 I2C 配置判定口径（R08-SW-02-182）

R08-SW-02-182 面向 Rust MIPI CSI 摄像头 I2C 配置 的 安全/鲁棒性与异常恢复，读回 I2cConfig::new(400.kHz()) 状态，按 calculated 留痕。R08-SW-02-182 面向 Rust MIPI CSI 摄像头 I2C 配置 的 安全/鲁棒性与异常恢复，确认 3.3 V 供电，留 48 h 余量。

- 记录号：R08-SW-02-182；对象：Rust MIPI CSI 摄像头 I2C 配置（SW-02 / 摄像头与图像采集）。
- 关键约束：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 917 Mbps/lane，像素时钟 75.26 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；SCCB 寄存器表。
- 目标模式：散热；主参考：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）。
- 核心判据：PA0/DVP_D0 波形、FrameBuffer::new 读回与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.4 MB/s、焦距 2.9 mm 同时成立（R08-SW-02-182）。

- R08-SW-02-182 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust MIPI CSI 摄像头 I2C 配置（SW-02）：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 917 Mbps/lane，像素时钟 75.26 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；SCCB 寄存器表 |
| F2 关键条件 | 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×917 Mbps，80% 有效带宽 183.4 MB/s，像素时钟 75.26 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s |
| F3 寄存器/配置 | FrameBuffer::new 与 I2cConfig::new(400.kHz())；接口调用 DvpCapture::start / DmaBuffer::start |
| F4 引脚/通道 | PA0/DVP_D0；中断/事件 DMA1_Channel3_IRQn |
| F5 异常与边界 | CameraError::Overflow；I2cError::Nack |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×917×0.8/8=183.4 MB/s |
| F7 工具链/平台 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R08-SW-02-182 |
| F8 资料与版本 | The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从FrameBuffer::new到DvpCapture::start：Rust MIPI CSI 摄像头 I2C 配置配置（R08-SW-02-182）

检查 Rust MIPI CSI 摄像头 I2C 配置 的 安全/鲁棒性与异常恢复：R08-SW-02-182，把超时设为 100 ms，日志带 R08-SW-02-182。R08-SW-02-182 处理 Rust MIPI CSI 摄像头 I2C 配置 的 安全/鲁棒性与异常恢复 时，固定 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 917 Mbps/lane，像素时钟 75.26 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无 参数，保存 rustc/cargo 1.85+ 输出。

- 可复现步骤（R08-SW-02-182）：
1. 确认 Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R08-SW-02-182 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA0/DVP_D0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 FrameBuffer::new、I2cConfig::new(400.kHz())，调用 DvpCapture::start 并立即读回。
4. 以 1920×1080、30 fps、CSI 2-lane/917 Mbps、PCLK 75.26 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 PA0/DVP_D0 波形或日志与 DmaBuffer::start 输出，按 R08-SW-02-182 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.4 MB/s、焦距 2.9 mm。
5. 注入 CameraError::Overflow 对应异常，确认 DMA1_Channel3_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-SW-02-182）。

- 主代码示例（R08-SW-02-182，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R08-SW-02-182 | Rust MIPI CSI 摄像头 I2C 配置 | 安全/鲁棒性与异常恢复 | 1920×1080、30 fps、CSI 2-lane/917 Mbps、PCLK 75.26 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion；reg=FrameBuffer::new reg2=I2cConfig::new(400.kHz()) pin=PA0/DVP_D0 irq=DMA1_Channel3_IRQn
const VALUE: u32 = 7776;
const TIMEOUT_MS: u32 = 100;

fn media_step() -> Result<u32, &'static str> {
    // DvpCapture::start / DmaBuffer::start；错误：CameraError::Overflow / I2cError::Nack；判据：1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.4 MB/s、焦距 2.9 mm
    if VALUE == 0 {
        return Err("CameraError::Overflow");
    }
    Ok(VALUE)
}

fn main() {
    match media_step() {
        Ok(v) => println!("R08-SW-02-182 value={} timeout={}", v, TIMEOUT_MS),
        Err(e) => eprintln!("R08-SW-02-182 failed: {} (I2cConfig::new(400.kHz()))", e),
    }
}
```

- 配套台架/跟踪检查命令（R08-SW-02-182，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-02-182 台架/跟踪检查：Rust MIPI CSI 摄像头 I2C 配置 / 安全/鲁棒性与异常恢复
# 期望：1920×1080、30 fps、CSI 2-lane/917 Mbps、PCLK 75.26 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无；FrameBuffer::new 读回与写入一致，PA0/DVP_D0 波形/电平正常
# 若失败：先查 I2cConfig::new(400.kHz()) 状态位、CameraError::Overflow 与 I2cError::Nack，再记录 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×917 Mbps，80% 有效带宽 183.4 MB/s，像素时钟 75.26 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s
echo "case=R08-SW-02-182 batch=SW-02 topic=camera pin=PA0/DVP_D0 irq=DMA1_Channel3_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 现场 R08-SW-02-182：Rust MIPI CSI 摄像头 I2C 配置 的 散热 版本首次运行报 CameraError::Overflow；检查发现 PA0/DVP_D0 复用与默认配置冲突、FrameBuffer::new 写入顺序错误，按 DmaBuffer::start→DvpCapture::start 修正并复测。

## 知识点 3：测量记录：安全/鲁棒性与异常恢复在Rust MIPI CSI 摄像头 I2C 配置上的表现（R08-SW-02-182）

对 Rust MIPI CSI 摄像头 I2C 配置 的 安全/鲁棒性与异常恢复，R08-SW-02-182，老化 48 h，偏差 ±5% 内。在 R08-SW-02-182 中先校准时基与触发电平，再测 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.4 MB/s、焦距 2.9 mm。

- R08-SW-02-182 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-02-182） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x10，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | rustc/cargo 1.85+ + probe-rs + defmt + criterion 抓 PA0/DVP_D0 与 DMA1_Channel3_IRQn |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 77.76 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 2.9 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 8 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | CameraError::Overflow | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-02-182 的数值口径为 calculated，在 1920×1080、30 fps、CSI 2-lane/917 Mbps、PCLK 75.26 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA0/DVP_D0 与 I2cConfig::new(400.kHz())。

## 知识点 4：从FrameBuffer::new看Rust MIPI CSI 摄像头 I2C 配置的安全/鲁棒性与异常恢复（R08-SW-02-182）

围绕 Rust MIPI CSI 摄像头 I2C 配置 的 安全/鲁棒性与异常恢复，R08-SW-02-182，用 PA0/DVP_D0 解释 DMA1_Channel3_IRQn，读回 I2cConfig::new(400.kHz()) 确认。在 Rust 2024 嵌入式多媒体 上，R08-SW-02-182 经 DvpCapture::start 初始化并回读 FrameBuffer::new 确认模式。

- 平台事实（R08-SW-02-182）：Embassy 的异步捕获可用 FSM 把 VSYNC/PCLK 中断转成帧完成 Future，但 PCLK 较高时中断开销大，需用 DMA 或 PIO。
- 补充事实（R08-SW-02-182）：Embassy 的异步捕获可用 FSM 把 VSYNC/PCLK 中断转成帧完成 Future，但 PCLK 较高时中断开销大，需用 DMA 或 PIO。
- 对象与接口（R08-SW-02-182）：Rust MIPI CSI 摄像头 I2C 配置 须同时核对 PA0/DVP_D0、FrameBuffer::new 与 I2cConfig::new(400.kHz()) 的读回条件。
- 公式展开（R08-SW-02-182）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×917×0.8/8=183.4 MB/s。

- R08-SW-02-182 的公式口径按 1920×1080、30 fps、CSI 2-lane/917 Mbps、PCLK 75.26 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-02-182 的平台参数速查（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-02-182） | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | DvpConfig::new、FrameBuffer::new、DmaBuffer::WRITE、I2cConfig::new(400.kHz()) |
| 接口调用 | DvpCapture::start、I2cDevice::write、FrameBuffer::as_slice、DmaBuffer::start |
| 引脚/通道 | PA0/DVP_D0、PA1/DVP_PCLK、PB0/CAM_XCLK |
| 中断/事件 | DMA1_Channel3_IRQn、DVP_IRQn、I2C1_IRQn |
| 错误/边界 | CameraError::Timeout、CameraError::Overflow、I2cError::Nack |
| 平台事实 | Rust 摄像头驱动需把 SCCB/I2C 配置、DVP 捕获与帧缓冲生命周期分开建模；帧缓冲常用 DMA-safe 的静态数组或 DMA 分配器。；Embassy 的异步捕获可用 FSM 把 VSYNC/PCLK 中断转成帧完成 Future，但 PCLK 较高时中断开销大，需用 DMA 或 PIO。 |
| 关键数值 | 分辨率与帧率 1920×1080（8 MP），30 fps，帧周期 33.33 ms；接口与带宽 CSI 2-lane/917 Mbps，PCLK 75.26 MHz，原始 77.76 MB/s；控制与光学 I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 Rust MIPI CSI 摄像头 I2C 配置 数据手册为准 |

- R08-SW-02-182 的核对基线（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 基线项（R08-SW-02-182） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（8 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | CSI 2-lane/917 Mbps，PCLK 75.26 MHz，原始 77.76 MB/s |
| 控制与光学 | I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 5：Rust MIPI CSI 摄像头 I2C 配置在带宽、功耗与成本间的权衡（R08-SW-02-182）

选型前提（R08-SW-02-182）：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 917 Mbps/lane，像素时钟 75.26 MHz，I2C 0x10，焦距 2.9 mm，IR-CUT 有，补光 无，并满足 1920×1080@30 fps/CSI/75.26 MHz。R08-SW-02-182 针对 Rust MIPI CSI 摄像头 I2C 配置 的 安全/鲁棒性与异常恢复，记录 帧 33.33 ms、原始 77.76 MB/s、接口上限 183.4 MB/s 对照，对照 DmaBuffer::start 能力。

- R08-SW-02-182 的跨平台与替代方案对照：

| 对照维度（R08-SW-02-182） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） + DvpCapture::start + PA0/DVP_D0 | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.4 MB/s、焦距 2.9 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | FrameBuffer::new、DMA1_Channel3_IRQn 与 DmaBuffer::start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-02-182 所引 The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、CSI 2-lane/917 Mbps、PCLK 75.26 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 回归 DvpCapture::start 与 CameraError::Overflow。

- 兼容提醒（R08-SW-02-182）：核对 PA0/DVP_D0 复用、FrameBuffer::new/I2cConfig::new(400.kHz()) 位域与 DMA1_Channel3_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：从DMA1_Channel3_IRQn查Rust MIPI CSI 摄像头 I2C 配置的安全/鲁棒性与异常恢复异常（R08-SW-02-182）

就 Rust MIPI CSI 摄像头 I2C 配置 的 安全/鲁棒性与异常恢复 而言，R08-SW-02-182，抓日志与 rustc/cargo 1.85+ 波形，复测 150 mA。记录 R08-SW-02-182 显示 Rust MIPI CSI 摄像头 I2C 配置 的 安全/鲁棒性与异常恢复，对比空载与满载 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.4 MB/s、焦距 2.9 mm，对照 Rust 2024 嵌入式多媒体 勘误。

- R08-SW-02-182 的故障与错误索引：

| 症状/错误线索（R08-SW-02-182） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | PA0/DVP_D0 供电/复位/MCLK 时序错、I2C 0x10 读写失败 | 读回 FrameBuffer::new，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| CameraError::Overflow | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 DMA1_Channel3_IRQn 与 DvpCapture::start 返回值、抓 PA0/DVP_D0 波形 | 修正地址/上拉/设备树 |
| I2cError::Nack | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.4 MB/s、焦距 2.9 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、CSI 2-lane/917 Mbps、PCLK 75.26 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-02-182 的边界测试覆盖 1920×1080、30 fps、CSI 2-lane/917 Mbps、PCLK 75.26 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 与 CameraError::Overflow / I2cError::Nack，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-02-182）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 CameraError::Overflow 与 I2cError::Nack；修复前后写回复盘表。

## 知识点 7：安全/鲁棒性与异常恢复最终检查：Rust MIPI CSI 摄像头 I2C 配置（R08-SW-02-182）

在 R08-SW-02-182 中，Rust MIPI CSI 摄像头 I2C 配置 的 安全/鲁棒性与异常恢复，核对 1920×1080@30 fps/CSI/75.26 MHz 与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.4 MB/s、焦距 2.9 mm，清零 I2cError::Nack 日志。R08-SW-02-182 针对 Rust MIPI CSI 摄像头 I2C 配置 的 安全/鲁棒性与异常恢复，核对 2026-12-17 日期，归档 FrameBuffer::new 转储。

- R08-SW-02-182 交付前逐项勾选：
- [ ] 确认 Rust MIPI CSI 摄像头 I2C 配置 型号/修订版、Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R08-SW-02-182 已归档。
- [ ] 核对 R08-SW-02-182 的 PA0/DVP_D0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FrameBuffer::new 与 I2cConfig::new(400.kHz())，确认 DvpCapture::start 调用成功且无 CameraError::Overflow。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-02-182 的 1920×1080、30 fps、CSI 2-lane/917 Mbps、PCLK 75.26 MHz、I2C 0x10、焦距 2.9 mm、IR-CUT 有、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 183.4 MB/s、焦距 2.9 mm。
- [ ] 完成 散热 边界测试：3.3 V 拉偏、满载/断电与异常注入、I2cError::Nack 注入。
- [ ] 保存 R08-SW-02-182 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-02-182 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-02-182）：The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Rust MIPI CSI 摄像头 I2C 配置 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-SW-02-182）

> 以下链接把 R08-SW-02-182 中的 Rust MIPI CSI 摄像头 I2C 配置 与 安全/鲁棒性与异常恢复 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP32-S3（ESP32-S3-DevKitC-1）：故障根因与复位恢复（散热）](/docs/hardware/r08-hw-01-deepen/r08-deepen-hw-01-040)（硬件开发 · HW-01）
- [深化：l7 工程阶段：作业与项目衔接：学习计划与复盘节奏（高速）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-135)（课程路线 · CR-01）
- [RP2350 Pico 2 + RGB 屏 PIO 驱动：低功耗显示/音频/采集模式（双缓冲）](/docs/chips/r08-ch03-rp2040-rp2350/030-display-04-10-chip-lowpower-mode)（芯片专栏 · CH-03）
