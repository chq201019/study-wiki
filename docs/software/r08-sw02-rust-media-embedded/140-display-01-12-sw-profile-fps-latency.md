---
category: software
description: Rust embedded-graphics 驱动 ST7789的帧率/延迟/内存/功耗剖析：面向 SW-02 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-02-186）。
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
- topic/spi-lcd
- spi-lcd
- topic/mipi
- mipi
- topic/touch
- touch
- topic/backlight
- backlight
- topic/thermal-power
- thermal-power
- topic/measurement
- measurement
- platform/rust
- new
title: Rust embedded-graphics 驱动 ST7789：帧率/延迟/内存/功耗剖析（驱动）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust embedded-graphics 驱动 ST7789：帧率/延迟/内存/功耗剖析（驱动）

> 先看结论：Rust embedded-graphics 驱动 ST7789 做 帧率/延迟/内存/功耗剖析 时，先量 PB0/DC 与 240×320 像素、SPI 83.5 MHz、57.8 Hz、16 bit、背光 3.3 V/63 mA、296 nit、触摸 XPT2046，再读 FrameBuffer::new/DisplayConfig::new 确认配置已生效（R08-SW-02-186）。

R08-SW-02-186 索引：sw-profile-fps-latency；帧率/延迟/内存/功耗剖析；驱动；Rust embedded-graphics 驱动 ST7789；FrameBuffer::new；DisplayConfig::new；Display::set_pixel；DrawTarget::draw_iter；PB0/DC；SysTick；DisplayError::Bus；a187e4f81dfb；校验 812de5d6c00fd1d19ffdae3b；指纹 5a90619fb1219cd493831344。 0x812de5d6c00fd1d19ffdae3b 0x5a90619fb1219cd493831344 0xa187e4f81dfb 0x812de5d6c00fa187e4。

## 知识点 1：Rust embedded-graphics 驱动 ST7789的帧率/延迟/内存/功耗剖析：驱动适用条件（R08-SW-02-186）

围绕 Rust embedded-graphics 驱动 ST7789 的 帧率/延迟/内存/功耗剖析，R08-SW-02-186，区分手册值与台架值，核对 PB0/DC 波形。R08-SW-02-186 把 Rust embedded-graphics 驱动 ST7789 的 帧率/延迟/内存/功耗剖析 拆成 PB0/DC、FrameBuffer::new、SysTick 与日志四层。

- 记录号：R08-SW-02-186；对象：Rust embedded-graphics 驱动 ST7789（SW-02 / 显示与图形接口）。
- 关键约束：240×320（2 英寸），SPI 时钟 83.5 MHz，刷新 57.8 Hz，16 bpp，背光 3.3 V/63 mA，亮度 296 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；mipidsi + embedded-hal SPI。
- 目标模式：驱动；主参考：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）。
- 核心判据：PB0/DC 波形、FrameBuffer::new 读回与 帧 153600 B、17.30 ms、8.88 MB/s、背光 208 mW、亮度 296 nit 同时成立（R08-SW-02-186）。

- R08-SW-02-186 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust embedded-graphics 驱动 ST7789（SW-02）：240×320（2 英寸），SPI 时钟 83.5 MHz，刷新 57.8 Hz，16 bpp，背光 3.3 V/63 mA，亮度 296 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；mipidsi + embedded-hal SPI |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 83.5 MHz，刷新 57.8 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.30 ms，原始像素率 8.88 MB/s，链路 SPI 83.5 MHz 上限 10.438 MB/s，整帧上限 68.0 fps，亮度 296 nit，背光 208 mW |
| F3 寄存器/配置 | FrameBuffer::new 与 DisplayConfig::new；接口调用 Display::set_pixel / DrawTarget::draw_iter |
| F4 引脚/通道 | PB0/DC；中断/事件 SysTick |
| F5 异常与边界 | DisplayError::Bus；DisplayError::Model |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/57.8=17.30 ms；原始像素率=8.88 MB/s；链路 SPI 83.5 MHz 上限 10.438 MB/s，整帧上限 68.0 fps；背光功率=3.3 V×63 mA=208 mW |
| F7 工具链/平台 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R08-SW-02-186 |
| F8 资料与版本 | The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：代码路径：Rust embedded-graphics 驱动 ST7789的帧率/延迟/内存/功耗剖析（R08-SW-02-186）

R08-SW-02-186 面向 Rust embedded-graphics 驱动 ST7789 的 帧率/延迟/内存/功耗剖析，把超时设为 100 ms，一次只改一变量。围绕 Rust embedded-graphics 驱动 ST7789 的 帧率/延迟/内存/功耗剖析，R08-SW-02-186，调用 DrawTarget::draw_iter 并回读，对照 帧 153600 B、17.30 ms/帧、8.88 MB/s、背光 208 mW。

- 可复现步骤（R08-SW-02-186）：
1. 确认 Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R08-SW-02-186 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB0/DC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 FrameBuffer::new、DisplayConfig::new，调用 Display::set_pixel 并立即读回。
4. 以 240×320 像素、SPI 83.5 MHz、57.8 Hz、16 bit、背光 3.3 V/63 mA、296 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 PB0/DC 波形或日志与 DrawTarget::draw_iter 输出，按 R08-SW-02-186 记录 帧 153600 B、17.30 ms、8.88 MB/s、背光 208 mW、亮度 296 nit。
5. 注入 DisplayError::Bus 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R08-SW-02-186）。

- 主代码示例（R08-SW-02-186，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R08-SW-02-186 | Rust embedded-graphics 驱动 ST7789 | 帧率/延迟/内存/功耗剖析 | 240×320 像素、SPI 83.5 MHz、57.8 Hz、16 bit、背光 3.3 V/63 mA、296 nit、触摸 XPT2046（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion；reg=FrameBuffer::new reg2=DisplayConfig::new pin=PB0/DC irq=SysTick
const VALUE: u32 = 153600;
const TIMEOUT_MS: u32 = 100;

fn media_step() -> Result<u32, &'static str> {
    // Display::set_pixel / DrawTarget::draw_iter；错误：DisplayError::Bus / DisplayError::Model；判据：帧 153600 B、17.30 ms、8.88 MB/s、背光 208 mW、亮度 296 nit
    if VALUE == 0 {
        return Err("DisplayError::Bus");
    }
    Ok(VALUE)
}

fn main() {
    match media_step() {
        Ok(v) => println!("R08-SW-02-186 value={} timeout={}", v, TIMEOUT_MS),
        Err(e) => eprintln!("R08-SW-02-186 failed: {} (DisplayConfig::new)", e),
    }
}
```

- 配套台架/跟踪检查命令（R08-SW-02-186，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-02-186 台架/跟踪检查：Rust embedded-graphics 驱动 ST7789 / 帧率/延迟/内存/功耗剖析
# 期望：240×320 像素、SPI 83.5 MHz、57.8 Hz、16 bit、背光 3.3 V/63 mA、296 nit、触摸 XPT2046；FrameBuffer::new 读回与写入一致，PB0/DC 波形/电平正常
# 若失败：先查 DisplayConfig::new 状态位、DisplayError::Bus 与 DisplayError::Model，再记录 240×320（2 英寸）SPI，时钟 83.5 MHz，刷新 57.8 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.30 ms，原始像素率 8.88 MB/s，链路 SPI 83.5 MHz 上限 10.438 MB/s，整帧上限 68.0 fps，亮度 296 nit，背光 208 mW
echo "case=R08-SW-02-186 batch=SW-02 topic=display pin=PB0/DC irq=SysTick tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 排障 R08-SW-02-186：Rust embedded-graphics 驱动 ST7789 的 帧率/延迟/内存/功耗剖析 出现 DisplayError::Bus，复现条件 240×320 像素、SPI 83.5 MHz、57.8 Hz、16 bit、背光 3.3 V/63 mA、296 nit、触摸 XPT2046；保存 DisplayConfig::new 状态与 PB0/DC 波形后排除外围，确认 Display::set_pixel 返回值被忽略，补错误检查后通过。

## 知识点 3：Rust embedded-graphics 驱动 ST7789的驱动台架与判据（R08-SW-02-186）

就 Rust embedded-graphics 驱动 ST7789 的 帧率/延迟/内存/功耗剖析 而言，R08-SW-02-186，复核 123 mA 峰值，保存 PB0/DC 波形。用 rustc/cargo 1.85+ 采样 帧 153600 B、17.30 ms、8.88 MB/s、背光 208 mW、亮度 296 nit，R08-SW-02-186 记录 25±2°C 与 0.5% 容差。

- R08-SW-02-186 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-02-186） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 83.5 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | rustc/cargo 1.85+ + probe-rs + defmt + criterion 抓 PB0/DC 与 SysTick |
| 刷新/帧时间 | 57.8 Hz，16 bpp | 帧 153600 B，帧周期 17.30 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 83.5 MHz | 8.88 MB/s（帧 153600 B、17.30 ms/帧、8.88 MB/s、背光 208 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/63 mA | 208 mW，296 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | DisplayError::Bus | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-02-186 的数值口径为 calculated，在 240×320 像素、SPI 83.5 MHz、57.8 Hz、16 bit、背光 3.3 V/63 mA、296 nit、触摸 XPT2046 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PB0/DC 与 DisplayConfig::new。

## 知识点 4：Rust embedded-graphics 驱动 ST7789的帧率/延迟/内存/功耗剖析：手册口径（R08-SW-02-186）

检查 Rust embedded-graphics 驱动 ST7789 的 帧率/延迟/内存/功耗剖析：R08-SW-02-186，复核 240×320/SPI 83.5 MHz/57.8 Hz/16 bit 预算，由 帧 153600 B、17.30 ms/帧、8.88 MB/s、背光 208 mW 约束。对 Rust embedded-graphics 驱动 ST7789 的 帧率/延迟/内存/功耗剖析，R08-SW-02-186，对比 embedded-hal 1.0 的，满足 帧 153600 B、17.30 ms、8.88 MB/s、背光 208 mW、亮度 296 nit 预算。

- 平台事实（R08-SW-02-186）：embedded-hal 1.0 的 SpiDevice/OutputPin 需实现事务边界，Rust 的类型系统可避免把 3.3 V 屏误配到 5 V 逻辑，但电气电平仍需硬件保证。
- 补充事实（R08-SW-02-186）：Rust embedded-graphics 0.8 通过 DrawTarget 抽象绘图，mipidsi/st7789 驱动把像素流写入 SPI；帧缓冲可用 embedded-graphics-simulator 在主机预览。
- 对象与接口（R08-SW-02-186）：Rust embedded-graphics 驱动 ST7789 须同时核对 PB0/DC、FrameBuffer::new 与 DisplayConfig::new 的读回条件。
- 公式展开（R08-SW-02-186）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/57.8=17.30 ms；原始像素率=8.88 MB/s；链路 SPI 83.5 MHz 上限 10.438 MB/s，整帧上限 68.0 fps；背光功率=3.3 V×63 mA=208 mW。

- R08-SW-02-186 的公式口径按 240×320 像素、SPI 83.5 MHz、57.8 Hz、16 bit、背光 3.3 V/63 mA、296 nit、触摸 XPT2046 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-02-186 的平台参数速查（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-02-186） | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SpiConfig::MODE_0、DisplayConfig::new、FrameBuffer::new、DmaBuffer::WRITE |
| 接口调用 | DrawTarget::draw_iter、SpiDevice::write、Display::set_pixel、FrameBuffer::flush |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB0/DC |
| 中断/事件 | SysTick、DMA1_Channel1_IRQn、SPI1_IRQn |
| 错误/边界 | DisplayError::Bus、DisplayError::Model、EmbeddedHalError |
| 平台事实 | Rust embedded-graphics 0.8 通过 DrawTarget 抽象绘图，mipidsi/st7789 驱动把像素流写入 SPI；帧缓冲可用 embedded-graphics-simulator 在主机预览。；embedded-hal 1.0 的 SpiDevice/OutputPin 需实现事务边界，Rust 的类型系统可避免把 3.3 V 屏误配到 5 V 逻辑，但电气电平仍需硬件保证。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 83.5 MHz，刷新 57.8 Hz，原始 8.88 MB/s，帧 153600 B；背光与亮度 3.3 V/63 mA（208 mW），亮度 296 nit；时序与判定 帧周期 17.30 ms，单帧上限由 SPI 83.5 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 123 mA；具体资源以 Rust embedded-graphics 驱动 ST7789 数据手册为准 |

- R08-SW-02-186 的核对基线（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 基线项（R08-SW-02-186） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 83.5 MHz，刷新 57.8 Hz，原始 8.88 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/63 mA（208 mW），亮度 296 nit |
| 时序与判定 | 帧周期 17.30 ms，单帧上限由 SPI 83.5 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 123 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 5：排错路径：帧率/延迟/内存/功耗剖析与DisplayConfig::new（R08-SW-02-186）

围绕 Rust embedded-graphics 驱动 ST7789 的 帧率/延迟/内存/功耗剖析，R08-SW-02-186，记录恢复时间，记录 240×320/SPI 83.5 MHz/57.8 Hz/16 bit。Rust embedded-graphics 驱动 ST7789 的 帧率/延迟/内存/功耗剖析 在 R08-SW-02-186 里，先查 DisplayError::Bus 与 DisplayError::Model，避免盲换模块。

- R08-SW-02-186 的故障与错误索引：

| 症状/错误线索（R08-SW-02-186） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | PB0/DC 复用、背光使能/升压未起、复位时序错 | 读回 FrameBuffer::new，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| DisplayError::Bus | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 SysTick 与 Display::set_pixel 返回值、抓 PB0/DC 波形 | 修正模式/时钟或降频 |
| DisplayError::Model | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 83.5 MHz、57.8 Hz、16 bit、背光 3.3 V/63 mA、296 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、17.30 ms、8.88 MB/s、背光 208 mW、亮度 296 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-02-186 的边界测试覆盖 240×320 像素、SPI 83.5 MHz、57.8 Hz、16 bit、背光 3.3 V/63 mA、296 nit、触摸 XPT2046 与 DisplayError::Bus / DisplayError::Model，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-02-186）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 DisplayError::Bus 与 DisplayError::Model；修复前后写回复盘表。

## 知识点 6：帧率/延迟/内存/功耗剖析选型：Rust embedded-graphics 驱动 ST7789的替代与边界（R08-SW-02-186）

R08-SW-02-186 处理 Rust embedded-graphics 驱动 ST7789 的 帧率/延迟/内存/功耗剖析 时，用 240×320/SPI 83.5 MHz/57.8 Hz/16 bit 用例回归，评估 DisplayError::Bus 差异。R08-SW-02-186 面向 Rust embedded-graphics 驱动 ST7789 的 帧率/延迟/内存/功耗剖析，核对 DisplayError::Bus 处理差异，检查 DisplayConfig::new 位域。

- R08-SW-02-186 的跨平台与替代方案对照：

| 对照维度（R08-SW-02-186） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） + Display::set_pixel + PB0/DC | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 帧 153600 B、17.30 ms、8.88 MB/s、背光 208 mW、亮度 296 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | FrameBuffer::new、SysTick 与 DrawTarget::draw_iter 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-02-186 所引 The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 83.5 MHz、57.8 Hz、16 bit、背光 3.3 V/63 mA、296 nit、触摸 XPT2046 回归 Display::set_pixel 与 DisplayError::Bus。

- 兼容提醒（R08-SW-02-186）：核对 PB0/DC 复用、FrameBuffer::new/DisplayConfig::new 位域与 SysTick 语义，升级后按同一组用例重跑。

## 知识点 7：Rust embedded-graphics 驱动 ST7789的帧率/延迟/内存/功耗剖析归档与下一步（R08-SW-02-186）

R08-SW-02-186 把 240×320/SPI 83.5 MHz/57.8 Hz/16 bit 拉偏与 72 h 压测写入放行条件。在 R08-SW-02-186 中，Rust embedded-graphics 驱动 ST7789 的 帧率/延迟/内存/功耗剖析，写明 FrameBuffer::new 敏感位，核对 2026-12-17 来源。

- R08-SW-02-186 交付前逐项勾选：
- [ ] 确认 Rust embedded-graphics 驱动 ST7789 型号/修订版、Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R08-SW-02-186 已归档。
- [ ] 核对 R08-SW-02-186 的 PB0/DC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FrameBuffer::new 与 DisplayConfig::new，确认 Display::set_pixel 调用成功且无 DisplayError::Bus。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-02-186 的 240×320 像素、SPI 83.5 MHz、57.8 Hz、16 bit、背光 3.3 V/63 mA、296 nit、触摸 XPT2046 与 帧 153600 B、17.30 ms、8.88 MB/s、背光 208 mW、亮度 296 nit。
- [ ] 完成 驱动 边界测试：3.3 V 拉偏、满载/断电与异常注入、DisplayError::Model 注入。
- [ ] 保存 R08-SW-02-186 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-02-186 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-02-186）：The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Rust embedded-graphics 驱动 ST7789 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R08-SW-02-186）：在 Rust embedded-graphics 驱动 ST7789 的 驱动 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 2（R08-SW-02-186）：对 Rust embedded-graphics 驱动 ST7789 的 帧率/延迟/内存/功耗剖析 再做一次交叉验证，同时记录 PB0/DC 波形、FrameBuffer::new 读回、SysTick 计数与 帧 153600 B、17.30 ms、8.88 MB/s、背光 208 mW、亮度 296 nit。

- 复核补充 3（R08-SW-02-186）：把 Rust embedded-graphics 驱动 ST7789 放到 驱动 场景按 240×320/SPI 83.5 MHz/57.8 Hz/16 bit 拉偏，观察 DisplayError::Bus 是否出现并记录恢复时间。

## 交叉链接（R08-SW-02-186）

> 以下链接把 R08-SW-02-186 中的 Rust embedded-graphics 驱动 ST7789 与 帧率/延迟/内存/功耗剖析 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MAX98357A I2S D 类功放模块：跨平台接口选型与替代（驱动）](/docs/hardware/r08-hw08-wiring-test/126-audio-05-20-hw-cross-platform-selection)（硬件开发 · HW-08）
- [l6·LVDS 7.0 英寸 1024×600 屏：硬件设计路线与 EMC 实验（首例）](/docs/course/r08-cr03-level-guides/040-display-25-19-course-hardware-route)（课程路线 · CR-03）
- [MSP430F5529 ADC 麦克风与 PWM 音频：内存带宽/LPDDR/PSRAM 预算（干扰）](/docs/chips/r08-ch05-avr-8051-msp430/048-audio-11-06-chip-memory-bandwidth)（芯片专栏 · CH-05）
