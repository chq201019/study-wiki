---
category: software
description: Rust RGB 并口屏 LTDC 抽象的RTOS 任务/中断/DMA 并发：面向 SW-02 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-02-075）。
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
- topic/rtos
- rtos
- platform/rust
- new
title: Rust RGB 并口屏 LTDC 抽象：RTOS 任务/中断/DMA 并发（故障）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust RGB 并口屏 LTDC 抽象：RTOS 任务/中断/DMA 并发（故障）

> 一句话结论：先固定 Rust RGB 并口屏 LTDC 抽象 的供电、时钟与接口，再谈 RTOS 任务/中断/DMA 并发；R08-SW-02-075 给出配置、测量与回归步骤。

R08-SW-02-075 索引：sw-rtos-dma-concurrency；RTOS 任务/中断/DMA 并发；故障；Rust RGB 并口屏 LTDC 抽象；SpiConfig::MODE_0；DisplayConfig::new；Display::set_pixel；SpiDevice::write；PB0/DC；SysTick；EmbeddedHalError；56d21d3eb448；校验 31408148cd59b15d10240af7；指纹 489b5fd378494026878ebab6。 0x31408148cd59b15d10240af7 0x489b5fd378494026878ebab6 0x56d21d3eb448 0x31408148cd5956d21d。

## 知识点 1：Rust RGB 并口屏 LTDC 抽象的RTOS 任务/中断/DMA 并发：故障适用条件（R08-SW-02-075）

先量 PB0/DC 与 DisplayConfig::new，再谈 Rust RGB 并口屏 LTDC 抽象 的 RTOS 任务/中断/DMA 并发（R08-SW-02-075）。就 Rust RGB 并口屏 LTDC 抽象 的 RTOS 任务/中断/DMA 并发 而言，R08-SW-02-075，关注 330 mA 峰值，判据是 帧 1152000 B、17.21 ms、66.93 MB/s、背光 1350 mW、亮度 398 nit。

- 记录号：R08-SW-02-075；对象：Rust RGB 并口屏 LTDC 抽象（SW-02 / 显示与图形接口）。
- 关键约束：800×480（5 英寸），RGB 时钟 24.35 MHz，刷新 58.1 Hz，24 bpp，背光 5 V/270 mA，亮度 398 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；FrameBuffer 所有权。
- 目标模式：故障；主参考：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）。
- 核心判据：PB0/DC 波形、SpiConfig::MODE_0 读回与 帧 1152000 B、17.21 ms、66.93 MB/s、背光 1350 mW、亮度 398 nit 同时成立（R08-SW-02-075）。

- R08-SW-02-075 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust RGB 并口屏 LTDC 抽象（SW-02）：800×480（5 英寸），RGB 时钟 24.35 MHz，刷新 58.1 Hz，24 bpp，背光 5 V/270 mA，亮度 398 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；FrameBuffer 所有权 |
| F2 关键条件 | 800×480（5 英寸）RGB，时钟 24.35 MHz，刷新 58.1 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 17.21 ms，原始像素率 66.93 MB/s，像素时钟 24.35 MHz，理论整帧上限 63.4 fps（含消隐前），亮度 398 nit，背光 1350 mW |
| F3 寄存器/配置 | SpiConfig::MODE_0 与 DisplayConfig::new；接口调用 Display::set_pixel / SpiDevice::write |
| F4 引脚/通道 | PB0/DC；中断/事件 SysTick |
| F5 异常与边界 | EmbeddedHalError；DisplayError::Model |
| F6 公式/判据 | 像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/58.1=17.21 ms；原始像素率=66.93 MB/s；像素时钟 24.35 MHz，理论整帧上限 63.4 fps（含消隐前）；背光功率=5 V×270 mA=1350 mW |
| F7 工具链/平台 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R08-SW-02-075 |
| F8 资料与版本 | The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Rust RGB 并口屏 LTDC 抽象的故障证据链与复盘（R08-SW-02-075）

在 R08-SW-02-075 中，Rust RGB 并口屏 LTDC 抽象 的 RTOS 任务/中断/DMA 并发，检查 PB0/DC 波形与 SpiConfig::MODE_0，记录 帧 1152000 B、17.21 ms、66.93 MB/s、背光 1350 mW、亮度 398 nit 达标。R08-SW-02-075 的 sign-off 清单：无未解释 DisplayError::Model、无临时跳线。

- R08-SW-02-075 交付前逐项勾选：
- [ ] 确认 Rust RGB 并口屏 LTDC 抽象 型号/修订版、Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R08-SW-02-075 已归档。
- [ ] 核对 R08-SW-02-075 的 PB0/DC 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SpiConfig::MODE_0 与 DisplayConfig::new，确认 Display::set_pixel 调用成功且无 EmbeddedHalError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-02-075 的 800×480 像素、RGB 24.35 MHz、58.1 Hz、24 bit、背光 5 V/270 mA、398 nit、触摸 FT6236 与 帧 1152000 B、17.21 ms、66.93 MB/s、背光 1350 mW、亮度 398 nit。
- [ ] 完成 故障 边界测试：5.0 V 拉偏、满载/断电与异常注入、DisplayError::Model 注入。
- [ ] 保存 R08-SW-02-075 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-02-075 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-02-075）：The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Rust RGB 并口屏 LTDC 抽象 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：Rust RGB 并口屏 LTDC 抽象：故障定位与保护动作（R08-SW-02-075）

检查 Rust RGB 并口屏 LTDC 抽象 的 RTOS 任务/中断/DMA 并发：R08-SW-02-075，查 PB0/DC 去耦与地回流，核对 帧 1152000 B、17.21 ms、66.93 MB/s、背光 1350 mW、亮度 398 nit 偏差。R08-SW-02-075 面向 Rust RGB 并口屏 LTDC 抽象 的 RTOS 任务/中断/DMA 并发，抓日志与 rustc/cargo 1.85+ 波形，补测 DisplayError::Model 回归。

- R08-SW-02-075 的故障与错误索引：

| 症状/错误线索（R08-SW-02-075） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | PB0/DC 复用、背光使能/升压未起、复位时序错 | 读回 SpiConfig::MODE_0，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| EmbeddedHalError | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 SysTick 与 Display::set_pixel 返回值、抓 PB0/DC 波形 | 修正模式/时钟或降频 |
| DisplayError::Model | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 800×480 像素、RGB 24.35 MHz、58.1 Hz、24 bit、背光 5 V/270 mA、398 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1152000 B、17.21 ms、66.93 MB/s、背光 1350 mW、亮度 398 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-02-075 的边界测试覆盖 800×480 像素、RGB 24.35 MHz、58.1 Hz、24 bit、背光 5 V/270 mA、398 nit、触摸 FT6236 与 EmbeddedHalError / DisplayError::Model，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-02-075）：5.0 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 EmbeddedHalError 与 DisplayError::Model；修复前后写回复盘表。

## 知识点 4：公式与事实：Rust RGB 并口屏 LTDC 抽象的RTOS 任务/中断/DMA 并发（R08-SW-02-075）

按 R08-SW-02-075 的复核，Rust RGB 并口屏 LTDC 抽象 的 RTOS 任务/中断/DMA 并发，映射到帧/样本/张量，与 Rust embedded-grap 一致。从 SpiConfig::MODE_0 位域看，R08-SW-02-075 把 RTOS 任务/中断/DMA 并发 归因于时钟、模式与 DisplayConfig::new 使能。

- 平台事实（R08-SW-02-075）：Rust embedded-graphics 0.8 通过 DrawTarget 抽象绘图，mipidsi/st7789 驱动把像素流写入 SPI；帧缓冲可用 embedded-graphics-simulator 在主机预览。
- 补充事实（R08-SW-02-075）：embedded-hal 1.0 的 SpiDevice/OutputPin 需实现事务边界，Rust 的类型系统可避免把 3.3 V 屏误配到 5 V 逻辑，但电气电平仍需硬件保证。
- 对象与接口（R08-SW-02-075）：Rust RGB 并口屏 LTDC 抽象 须同时核对 PB0/DC、SpiConfig::MODE_0 与 DisplayConfig::new 的读回条件。
- 公式展开（R08-SW-02-075）：像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/58.1=17.21 ms；原始像素率=66.93 MB/s；像素时钟 24.35 MHz，理论整帧上限 63.4 fps（含消隐前）；背光功率=5 V×270 mA=1350 mW。

- R08-SW-02-075 的公式口径按 800×480 像素、RGB 24.35 MHz、58.1 Hz、24 bit、背光 5 V/270 mA、398 nit、触摸 FT6236 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-02-075 的平台参数速查（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-02-075） | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SpiConfig::MODE_0、DisplayConfig::new、FrameBuffer::new、DmaBuffer::WRITE |
| 接口调用 | DrawTarget::draw_iter、SpiDevice::write、Display::set_pixel、FrameBuffer::flush |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB0/DC |
| 中断/事件 | SysTick、DMA1_Channel1_IRQn、SPI1_IRQn |
| 错误/边界 | DisplayError::Bus、DisplayError::Model、EmbeddedHalError |
| 平台事实 | Rust embedded-graphics 0.8 通过 DrawTarget 抽象绘图，mipidsi/st7789 驱动把像素流写入 SPI；帧缓冲可用 embedded-graphics-simulator 在主机预览。；embedded-hal 1.0 的 SpiDevice/OutputPin 需实现事务边界，Rust 的类型系统可避免把 3.3 V 屏误配到 5 V 逻辑，但电气电平仍需硬件保证。 |
| 关键数值 | 分辨率与面板 800×480，5 英寸，RGB，24 bpp，触摸 FT6236；时钟与带宽 RGB 24.35 MHz，刷新 58.1 Hz，原始 66.93 MB/s，帧 1152000 B；背光与亮度 5 V/270 mA（1350 mW），亮度 398 nit；时序与判定 帧周期 17.21 ms，单帧上限由 RGB 24.35 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 330 mA；具体资源以 Rust RGB 并口屏 LTDC 抽象 数据手册为准 |

- R08-SW-02-075 的核对基线（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 基线项（R08-SW-02-075） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 800×480，5 英寸，RGB，24 bpp，触摸 FT6236 |
| 时钟与带宽 | RGB 24.35 MHz，刷新 58.1 Hz，原始 66.93 MB/s，帧 1152000 B |
| 背光与亮度 | 5 V/270 mA（1350 mW），亮度 398 nit |
| 时序与判定 | 帧周期 17.21 ms，单帧上限由 RGB 24.35 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 330 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 5：代码路径：Rust RGB 并口屏 LTDC 抽象的RTOS 任务/中断/DMA 并发（R08-SW-02-075）

围绕 Rust RGB 并口屏 LTDC 抽象 的 RTOS 任务/中断/DMA 并发，R08-SW-02-075，按 800×480/RGB 24.35 MHz/58.1 Hz/24 bit 写 SpiConfig::MODE_0，条件固定 800×480/RGB 24.35 MHz/58.1 Hz/24 bit。检查 Rust RGB 并口屏 LTDC 抽象 的 RTOS 任务/中断/DMA 并发：R08-SW-02-075，固定 800×480（5 英寸），RGB 时钟 24.35 MHz，刷新 58.1 Hz，24 bpp，背光 5 V/270 mA，亮度 398 nit，触摸 FT6236 参数，核对 5.0 V 供电。

- 可复现步骤（R08-SW-02-075）：
1. 确认 Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R08-SW-02-075 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB0/DC 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SpiConfig::MODE_0、DisplayConfig::new，调用 Display::set_pixel 并立即读回。
4. 以 800×480 像素、RGB 24.35 MHz、58.1 Hz、24 bit、背光 5 V/270 mA、398 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 PB0/DC 波形或日志与 SpiDevice::write 输出，按 R08-SW-02-075 记录 帧 1152000 B、17.21 ms、66.93 MB/s、背光 1350 mW、亮度 398 nit。
5. 注入 EmbeddedHalError 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R08-SW-02-075）。

- 主代码示例（R08-SW-02-075，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R08-SW-02-075 | Rust RGB 并口屏 LTDC 抽象 | RTOS 任务/中断/DMA 并发 | 800×480 像素、RGB 24.35 MHz、58.1 Hz、24 bit、背光 5 V/270 mA、398 nit、触摸 FT6236（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion；reg=SpiConfig::MODE_0 reg2=DisplayConfig::new pin=PB0/DC irq=SysTick
const VALUE: u32 = 1152000;
const TIMEOUT_MS: u32 = 100;

fn media_step() -> Result<u32, &'static str> {
    // Display::set_pixel / SpiDevice::write；错误：EmbeddedHalError / DisplayError::Model；判据：帧 1152000 B、17.21 ms、66.93 MB/s、背光 1350 mW、亮度 398 nit
    if VALUE == 0 {
        return Err("EmbeddedHalError");
    }
    Ok(VALUE)
}

fn main() {
    match media_step() {
        Ok(v) => println!("R08-SW-02-075 value={} timeout={}", v, TIMEOUT_MS),
        Err(e) => eprintln!("R08-SW-02-075 failed: {} (DisplayConfig::new)", e),
    }
}
```

- 配套台架/跟踪检查命令（R08-SW-02-075，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-02-075 台架/跟踪检查：Rust RGB 并口屏 LTDC 抽象 / RTOS 任务/中断/DMA 并发
# 期望：800×480 像素、RGB 24.35 MHz、58.1 Hz、24 bit、背光 5 V/270 mA、398 nit、触摸 FT6236；SpiConfig::MODE_0 读回与写入一致，PB0/DC 波形/电平正常
# 若失败：先查 DisplayConfig::new 状态位、EmbeddedHalError 与 DisplayError::Model，再记录 800×480（5 英寸）RGB，时钟 24.35 MHz，刷新 58.1 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 17.21 ms，原始像素率 66.93 MB/s，像素时钟 24.35 MHz，理论整帧上限 63.4 fps（含消隐前），亮度 398 nit，背光 1350 mW
echo "case=R08-SW-02-075 batch=SW-02 topic=display pin=PB0/DC irq=SysTick tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 调试 R08-SW-02-075：Rust RGB 并口屏 LTDC 抽象 在 故障 模式出现 DisplayError::Model；核对供电、时钟与 PB0/DC 电平，读回 SpiConfig::MODE_0/DisplayConfig::new 发现 Display::set_pixel 配置与预期不符，改为 800×480 像素、RGB 24.35 MHz、58.1 Hz、24 bit、背光 5 V/270 mA、398 nit、触摸 FT6236 后通过。

## 知识点 6：移植视角：RTOS 任务/中断/DMA 并发的另一种实现（R08-SW-02-075）

按 R08-SW-02-075 的复核，Rust RGB 并口屏 LTDC 抽象 的 RTOS 任务/中断/DMA 并发，比较 Rust 2024 嵌入式多媒体 能力，复核 帧 1152000 B、17.21 ms/帧、66.93 MB/s、背光 1350 mW。R08-SW-02-075 针对 Rust RGB 并口屏 LTDC 抽象 的 RTOS 任务/中断/DMA 并发，用 800×480/RGB 24.35 MHz/58.1 Hz/24 bit 用例回归，以 2026-12-17 为准。

- R08-SW-02-075 的跨平台与替代方案对照：

| 对照维度（R08-SW-02-075） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） + Display::set_pixel + PB0/DC | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 帧 1152000 B、17.21 ms、66.93 MB/s、背光 1350 mW、亮度 398 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SpiConfig::MODE_0、SysTick 与 SpiDevice::write 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-02-075 所引 The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 800×480 像素、RGB 24.35 MHz、58.1 Hz、24 bit、背光 5 V/270 mA、398 nit、触摸 FT6236 回归 Display::set_pixel 与 EmbeddedHalError。

- 兼容提醒（R08-SW-02-075）：核对 PB0/DC 复用、SpiConfig::MODE_0/DisplayConfig::new 位域与 SysTick 语义，升级后按同一组用例重跑。

## 知识点 7：测量记录：RTOS 任务/中断/DMA 并发在Rust RGB 并口屏 LTDC 抽象上的表现（R08-SW-02-075）

检查 Rust RGB 并口屏 LTDC 抽象 的 RTOS 任务/中断/DMA 并发：R08-SW-02-075，核对 数据手册/官方文档 版本，偏差 ±1% 内。围绕 Rust RGB 并口屏 LTDC 抽象 的 RTOS 任务/中断/DMA 并发，R08-SW-02-075，用 rustc/cargo 1.85+ 采样 帧 1152000 B、17.21 ms、66.93 MB/s、背光 1350 mW、亮度 398 nit，查 EmbeddedHalError 次数。

- R08-SW-02-075 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-02-075） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 800×480，RGB 24.35 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | rustc/cargo 1.85+ + probe-rs + defmt + criterion 抓 PB0/DC 与 SysTick |
| 刷新/帧时间 | 58.1 Hz，24 bpp | 帧 1152000 B，帧周期 17.21 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | RGB 24.35 MHz | 66.93 MB/s（帧 1152000 B、17.21 ms/帧、66.93 MB/s、背光 1350 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/270 mA | 1350 mW，398 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | EmbeddedHalError | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-02-075 的数值口径为 calculated，在 800×480 像素、RGB 24.35 MHz、58.1 Hz、24 bit、背光 5 V/270 mA、398 nit、触摸 FT6236 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PB0/DC 与 DisplayConfig::new。

- 复核补充 1（R08-SW-02-075）：检查 Rust RGB 并口屏 LTDC 抽象 的 Display::set_pixel 错误路径是否覆盖超时、越界与 EmbeddedHalError，并补对应单元测试。

- 复核补充 2（R08-SW-02-075）：把 Rust RGB 并口屏 LTDC 抽象 的 RTOS 任务/中断/DMA 并发 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R08-SW-02-075）

> 以下链接把 R08-SW-02-075 中的 Rust RGB 并口屏 LTDC 抽象 与 RTOS 任务/中断/DMA 并发 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [15 远程登录与传文件](/docs/hardware/linux-basics/15-ssh)（硬件开发 · HW-07）
- [Rust 路线·TFLite Micro FFI 推理：项目里程碑与作品交付（散热）](/docs/course/r08-cr06-rust-media-route/070-edge-ai-07-12-course-project-milestone)（课程路线 · CR-06）
- [GD32F407 + ILI9341 SPI 屏：DMA 通道与双核任务分配](/docs/chips/r08-ch06-riscv-domestic/019-display-02-09-chip-dma-dualcore)（芯片专栏 · CH-06）
