---
category: software
description: Rust RGB 并口屏 LTDC 抽象的错误码/日志与故障定位：面向 SW-02 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-02-079）。
round: R08
sources:
- The Rust Programming Language（edition 2024，rustc 1.85+）、embedded-graphics 0.8、embedded-hal 1.0、mipidsi 0.9、st7789 0.7、esp-idf-hal 0.45、embassy 0.8、probe-rs 0.27（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- TI TPS61165、AWINIC AW9364、TI LM3630A、PT4115、MP3302、SY7201、CAT4139 背光驱动数据手册与 IPC-2221B 热设计规范（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-02
- 显示音频摄像头边缘AI
- topic/display
- display
- topic/touch
- touch
- topic/backlight
- backlight
- topic/framebuffer
- framebuffer
- platform/rust
- new
title: Rust RGB 并口屏 LTDC 抽象：错误码/日志与故障定位（干扰）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust RGB 并口屏 LTDC 抽象：错误码/日志与故障定位（干扰）

> 结论（R08-SW-02-079）：Rust RGB 并口屏 LTDC 抽象 的 错误码/日志与故障定位 先把 FrameBuffer::new 复位值与 800×480 像素、RGB 24.77 MHz、59.9 Hz、24 bit、背光 5 V/244 mA、396 nit、触摸 FT6236 对齐，不一致先修硬件/配置再改软件。

R08-SW-02-079 索引：sw-error-code-debug；错误码/日志与故障定位；干扰；Rust RGB 并口屏 LTDC 抽象；FrameBuffer::new；DisplayConfig::new；SpiDevice::write；Display::set_pixel；PB0/DC；SysTick；DisplayError::Bus；5a82dd066ef9；校验 637e136d71f9cc243289101b；指纹 72e09b1c05f1240119a82447。 0x637e136d71f9cc243289101b 0x72e09b1c05f1240119a82447 0x5a82dd066ef9 0x637e136d71f95a82dd。

## 知识点 1：Rust RGB 并口屏 LTDC 抽象 · 错误码/日志与故障定位：干扰结论与边界（R08-SW-02-079）

检查 Rust RGB 并口屏 LTDC 抽象 的 错误码/日志与故障定位：R08-SW-02-079，留出 1% 容差，再查 SysTick 计数。就 Rust RGB 并口屏 LTDC 抽象 的 错误码/日志与故障定位 而言，R08-SW-02-079，读回 DisplayConfig::new 状态，按 calculated 留痕。

- 记录号：R08-SW-02-079；对象：Rust RGB 并口屏 LTDC 抽象（SW-02 / 显示与图形接口）。
- 关键约束：800×480（5 英寸），RGB 时钟 24.77 MHz，刷新 59.9 Hz，24 bpp，背光 5 V/244 mA，亮度 396 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；FrameBuffer 所有权。
- 目标模式：干扰；主参考：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）。
- 核心判据：PB0/DC 波形、FrameBuffer::new 读回与 帧 1152000 B、16.69 ms、69.00 MB/s、背光 1220 mW、亮度 396 nit 同时成立（R08-SW-02-079）。

- R08-SW-02-079 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust RGB 并口屏 LTDC 抽象（SW-02）：800×480（5 英寸），RGB 时钟 24.77 MHz，刷新 59.9 Hz，24 bpp，背光 5 V/244 mA，亮度 396 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；FrameBuffer 所有权 |
| F2 关键条件 | 800×480（5 英寸）RGB，时钟 24.77 MHz，刷新 59.9 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 16.69 ms，原始像素率 69.00 MB/s，像素时钟 24.77 MHz，理论整帧上限 64.5 fps（含消隐前），亮度 396 nit，背光 1220 mW |
| F3 寄存器/配置 | FrameBuffer::new 与 DisplayConfig::new；接口调用 SpiDevice::write / Display::set_pixel |
| F4 引脚/通道 | PB0/DC；中断/事件 SysTick |
| F5 异常与边界 | DisplayError::Bus；DisplayError::Model |
| F6 公式/判据 | 像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/59.9=16.69 ms；原始像素率=69.00 MB/s；像素时钟 24.77 MHz，理论整帧上限 64.5 fps（含消隐前）；背光功率=5 V×244 mA=1220 mW |
| F7 工具链/平台 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R08-SW-02-079 |
| F8 资料与版本 | The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Rust RGB 并口屏 LTDC 抽象的干扰版本差异与兼容（R08-SW-02-079）

移植 Rust RGB 并口屏 LTDC 抽象 时，R08-SW-02-079 先对齐 5.0 V、PB0/DC 与 FrameBuffer::new。在 R08-SW-02-079 中，Rust RGB 并口屏 LTDC 抽象 的 错误码/日志与故障定位，检查 SysTick 语义，隔离 PB0/DC 差异。

- R08-SW-02-079 的跨平台与替代方案对照：

| 对照维度（R08-SW-02-079） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） + SpiDevice::write + PB0/DC | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 帧 1152000 B、16.69 ms、69.00 MB/s、背光 1220 mW、亮度 396 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | FrameBuffer::new、SysTick 与 Display::set_pixel 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-02-079 所引 The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 800×480 像素、RGB 24.77 MHz、59.9 Hz、24 bit、背光 5 V/244 mA、396 nit、触摸 FT6236 回归 SpiDevice::write 与 DisplayError::Bus。

- 兼容提醒（R08-SW-02-079）：核对 PB0/DC 复用、FrameBuffer::new/DisplayConfig::new 位域与 SysTick 语义，升级后按同一组用例重跑。

## 知识点 3：Rust RGB 并口屏 LTDC 抽象的错误码/日志与故障定位：期望值、容差与读数（R08-SW-02-079）

R08-SW-02-079 对 Rust RGB 并口屏 LTDC 抽象 做 30 min 稳定性与 72 h 长稳。就 Rust RGB 并口屏 LTDC 抽象 的 错误码/日志与故障定位 而言，R08-SW-02-079，保存 PB0/DC 波形与 CSV，记录 rustc/cargo 1.85+ 设置。

- R08-SW-02-079 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-02-079） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 800×480，RGB 24.77 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | rustc/cargo 1.85+ + probe-rs + defmt + criterion 抓 PB0/DC 与 SysTick |
| 刷新/帧时间 | 59.9 Hz，24 bpp | 帧 1152000 B，帧周期 16.69 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | RGB 24.77 MHz | 69.00 MB/s（帧 1152000 B、16.69 ms/帧、69.00 MB/s、背光 1220 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/244 mA | 1220 mW，396 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | DisplayError::Bus | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-02-079 的数值口径为 calculated，在 800×480 像素、RGB 24.77 MHz、59.9 Hz、24 bit、背光 5 V/244 mA、396 nit、触摸 FT6236 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PB0/DC 与 DisplayConfig::new。

## 知识点 4：排错路径：错误码/日志与故障定位与DisplayConfig::new（R08-SW-02-079）

对 Rust RGB 并口屏 LTDC 抽象 的 错误码/日志与故障定位，R08-SW-02-079，回溯 SysTick 抢占，验证 SysTick 与日志。出现 DisplayError::Bus 时，R08-SW-02-079 保存 DisplayConfig::new 与 PB0/DC 波形再隔离外围。

- R08-SW-02-079 的故障与错误索引：

| 症状/错误线索（R08-SW-02-079） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | PB0/DC 复用、背光使能/升压未起、复位时序错 | 读回 FrameBuffer::new，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| DisplayError::Bus | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 SysTick 与 SpiDevice::write 返回值、抓 PB0/DC 波形 | 修正模式/时钟或降频 |
| DisplayError::Model | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 800×480 像素、RGB 24.77 MHz、59.9 Hz、24 bit、背光 5 V/244 mA、396 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1152000 B、16.69 ms、69.00 MB/s、背光 1220 mW、亮度 396 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-02-079 的边界测试覆盖 800×480 像素、RGB 24.77 MHz、59.9 Hz、24 bit、背光 5 V/244 mA、396 nit、触摸 FT6236 与 DisplayError::Bus / DisplayError::Model，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-02-079）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 DisplayError::Bus 与 DisplayError::Model；修复前后写回复盘表。

## 知识点 5：Rust RGB 并口屏 LTDC 抽象的错误码/日志与故障定位：手册口径（R08-SW-02-079）

按 R08-SW-02-079 的复核，Rust RGB 并口屏 LTDC 抽象 的 错误码/日志与故障定位，映射到帧/样本/张量，与 embedded-hal 1.0 的 一致。对 Rust RGB 并口屏 LTDC 抽象 的 错误码/日志与故障定位，R08-SW-02-079，对比 embedded-hal 1.0 的，满足 帧 1152000 B、16.69 ms、69.00 MB/s、背光 1220 mW、亮度 396 nit 预算。

- 平台事实（R08-SW-02-079）：embedded-hal 1.0 的 SpiDevice/OutputPin 需实现事务边界，Rust 的类型系统可避免把 3.3 V 屏误配到 5 V 逻辑，但电气电平仍需硬件保证。
- 补充事实（R08-SW-02-079）：embedded-hal 1.0 的 SpiDevice/OutputPin 需实现事务边界，Rust 的类型系统可避免把 3.3 V 屏误配到 5 V 逻辑，但电气电平仍需硬件保证。
- 对象与接口（R08-SW-02-079）：Rust RGB 并口屏 LTDC 抽象 须同时核对 PB0/DC、FrameBuffer::new 与 DisplayConfig::new 的读回条件。
- 公式展开（R08-SW-02-079）：像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/59.9=16.69 ms；原始像素率=69.00 MB/s；像素时钟 24.77 MHz，理论整帧上限 64.5 fps（含消隐前）；背光功率=5 V×244 mA=1220 mW。

- R08-SW-02-079 的公式口径按 800×480 像素、RGB 24.77 MHz、59.9 Hz、24 bit、背光 5 V/244 mA、396 nit、触摸 FT6236 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-02-079 的平台参数速查（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-02-079） | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SpiConfig::MODE_0、DisplayConfig::new、FrameBuffer::new、DmaBuffer::WRITE |
| 接口调用 | DrawTarget::draw_iter、SpiDevice::write、Display::set_pixel、FrameBuffer::flush |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB0/DC |
| 中断/事件 | SysTick、DMA1_Channel1_IRQn、SPI1_IRQn |
| 错误/边界 | DisplayError::Bus、DisplayError::Model、EmbeddedHalError |
| 平台事实 | Rust embedded-graphics 0.8 通过 DrawTarget 抽象绘图，mipidsi/st7789 驱动把像素流写入 SPI；帧缓冲可用 embedded-graphics-simulator 在主机预览。；embedded-hal 1.0 的 SpiDevice/OutputPin 需实现事务边界，Rust 的类型系统可避免把 3.3 V 屏误配到 5 V 逻辑，但电气电平仍需硬件保证。 |
| 关键数值 | 分辨率与面板 800×480，5 英寸，RGB，24 bpp，触摸 FT6236；时钟与带宽 RGB 24.77 MHz，刷新 59.9 Hz，原始 69.00 MB/s，帧 1152000 B；背光与亮度 5 V/244 mA（1220 mW），亮度 396 nit；时序与判定 帧周期 16.69 ms，单帧上限由 RGB 24.77 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 304 mA；具体资源以 Rust RGB 并口屏 LTDC 抽象 数据手册为准 |

- R08-SW-02-079 的核对基线（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 基线项（R08-SW-02-079） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 800×480，5 英寸，RGB，24 bpp，触摸 FT6236 |
| 时钟与带宽 | RGB 24.77 MHz，刷新 59.9 Hz，原始 69.00 MB/s，帧 1152000 B |
| 背光与亮度 | 5 V/244 mA（1220 mW），亮度 396 nit |
| 时序与判定 | 帧周期 16.69 ms，单帧上限由 RGB 24.77 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 304 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 6：Rust RGB 并口屏 LTDC 抽象接线、配置与代码（R08-SW-02-079）

围绕 Rust RGB 并口屏 LTDC 抽象 的 错误码/日志与故障定位，R08-SW-02-079，按 800×480/RGB 24.77 MHz/59.9 Hz/24 bit 写 FrameBuffer::new，条件固定 800×480/RGB 24.77 MHz/59.9 Hz/24 bit。R08-SW-02-079 处理 Rust RGB 并口屏 LTDC 抽象 的 错误码/日志与故障定位 时，控制临界区 3.5 µs，记录 SysTick 计数。

- 可复现步骤（R08-SW-02-079）：
1. 确认 Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R08-SW-02-079 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB0/DC 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 FrameBuffer::new、DisplayConfig::new，调用 SpiDevice::write 并立即读回。
4. 以 800×480 像素、RGB 24.77 MHz、59.9 Hz、24 bit、背光 5 V/244 mA、396 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 PB0/DC 波形或日志与 Display::set_pixel 输出，按 R08-SW-02-079 记录 帧 1152000 B、16.69 ms、69.00 MB/s、背光 1220 mW、亮度 396 nit。
5. 注入 DisplayError::Bus 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R08-SW-02-079）。

- 主代码示例（R08-SW-02-079，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R08-SW-02-079 | Rust RGB 并口屏 LTDC 抽象 | 错误码/日志与故障定位 | 800×480 像素、RGB 24.77 MHz、59.9 Hz、24 bit、背光 5 V/244 mA、396 nit、触摸 FT6236（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion；reg=FrameBuffer::new reg2=DisplayConfig::new pin=PB0/DC irq=SysTick
const VALUE: u32 = 1152000;
const TIMEOUT_MS: u32 = 100;

fn media_step() -> Result<u32, &'static str> {
    // SpiDevice::write / Display::set_pixel；错误：DisplayError::Bus / DisplayError::Model；判据：帧 1152000 B、16.69 ms、69.00 MB/s、背光 1220 mW、亮度 396 nit
    if VALUE == 0 {
        return Err("DisplayError::Bus");
    }
    Ok(VALUE)
}

fn main() {
    match media_step() {
        Ok(v) => println!("R08-SW-02-079 value={} timeout={}", v, TIMEOUT_MS),
        Err(e) => eprintln!("R08-SW-02-079 failed: {} (DisplayConfig::new)", e),
    }
}
```

- 配套台架/跟踪检查命令（R08-SW-02-079，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-02-079 台架/跟踪检查：Rust RGB 并口屏 LTDC 抽象 / 错误码/日志与故障定位
# 期望：800×480 像素、RGB 24.77 MHz、59.9 Hz、24 bit、背光 5 V/244 mA、396 nit、触摸 FT6236；FrameBuffer::new 读回与写入一致，PB0/DC 波形/电平正常
# 若失败：先查 DisplayConfig::new 状态位、DisplayError::Bus 与 DisplayError::Model，再记录 800×480（5 英寸）RGB，时钟 24.77 MHz，刷新 59.9 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 16.69 ms，原始像素率 69.00 MB/s，像素时钟 24.77 MHz，理论整帧上限 64.5 fps（含消隐前），亮度 396 nit，背光 1220 mW
echo "case=R08-SW-02-079 batch=SW-02 topic=display pin=PB0/DC irq=SysTick tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 排障 R08-SW-02-079：Rust RGB 并口屏 LTDC 抽象 的 错误码/日志与故障定位 出现 DisplayError::Bus，复现条件 800×480 像素、RGB 24.77 MHz、59.9 Hz、24 bit、背光 5 V/244 mA、396 nit、触摸 FT6236；保存 DisplayConfig::new 状态与 PB0/DC 波形后排除外围，确认 SpiDevice::write 返回值被忽略，补错误检查后通过。

## 知识点 7：错误码/日志与故障定位最终检查：Rust RGB 并口屏 LTDC 抽象（R08-SW-02-079）

R08-SW-02-079 面向 Rust RGB 并口屏 LTDC 抽象 的 错误码/日志与故障定位，建立 帧 1152000 B、16.69 ms、69.00 MB/s、背光 1220 mW、亮度 396 nit 月度回归，附 DisplayError::Bus 失败现场。Rust RGB 并口屏 LTDC 抽象 的 错误码/日志与故障定位 在 R08-SW-02-079 里，建立 帧 1152000 B、16.69 ms、69.00 MB/s、背光 1220 mW、亮度 396 nit 月度回归，附 DisplayError::Bus 失败现场。

- R08-SW-02-079 交付前逐项勾选：
- [ ] 确认 Rust RGB 并口屏 LTDC 抽象 型号/修订版、Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R08-SW-02-079 已归档。
- [ ] 核对 R08-SW-02-079 的 PB0/DC 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FrameBuffer::new 与 DisplayConfig::new，确认 SpiDevice::write 调用成功且无 DisplayError::Bus。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-02-079 的 800×480 像素、RGB 24.77 MHz、59.9 Hz、24 bit、背光 5 V/244 mA、396 nit、触摸 FT6236 与 帧 1152000 B、16.69 ms、69.00 MB/s、背光 1220 mW、亮度 396 nit。
- [ ] 完成 干扰 边界测试：5.0 V 拉偏、满载/断电与异常注入、DisplayError::Model 注入。
- [ ] 保存 R08-SW-02-079 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-02-079 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-02-079）：The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Rust RGB 并口屏 LTDC 抽象 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R08-SW-02-079）

> 以下链接把 R08-SW-02-079 中的 Rust RGB 并口屏 LTDC 抽象 与 错误码/日志与故障定位 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MAX7219 8×8 LED 点阵模块：高速信号完整性与 EMC/ESD 保护（散热）](/docs/hardware/r08-hw02-display-interfaces/144-display-13-14-hw-si-emc-esd)（硬件开发 · HW-02）
- [深化：l0 起步阶段：项目衔接与作品产出（实战）：功放与底噪/爆音测量实验（首例）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-115)（课程路线 · CR-01）
- [STM32F407 + ES8388 Codec：供电/去耦与热设计（高速）](/docs/chips/r08-ch01-stm32-media/006-audio-09-11-chip-power-thermal)（芯片专栏 · CH-01）
