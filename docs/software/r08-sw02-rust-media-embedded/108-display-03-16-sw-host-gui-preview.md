---
category: software
description: Rust ILI9341 帧缓冲与 DMA的上位机/Qt/Web 预览与日志：面向 SW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-02-154）。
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
title: Rust ILI9341 帧缓冲与 DMA：上位机/Qt/Web 预览与日志（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Rust ILI9341 帧缓冲与 DMA：上位机/Qt/Web 预览与日志（清单）

> 工程提醒：R08-SW-02-154 要求同时留存固件/SDK 版本、320×240 像素、SPI 41.8 MHz、29.9 Hz、16 bit、背光 3.3 V/80 mA、280 nit、触摸 XPT2046 设置与 rustc/cargo 1.85+ + probe-rs + defmt + criterion 的测量证据。

R08-SW-02-154 索引：sw-host-gui-preview；上位机/Qt/Web 预览与日志；清单；Rust ILI9341 帧缓冲与 DMA；FrameBuffer::new；DmaBuffer::WRITE；Display::set_pixel；DrawTarget::draw_iter；PA0/SPI1_NSS；SysTick；EmbeddedHalError；421968f173f2；校验 c982a1ccbabac9a7542a4fa0；指纹 0d8fe6179ac56cd20fcdf471。 0xc982a1ccbabac9a7542a4fa0 0x0d8fe6179ac56cd20fcdf471 0x421968f173f2 0xc982a1ccbaba421968。

## 知识点 1：上位机/Qt/Web 预览与日志落点：Rust ILI9341 帧缓冲与 DMA判定口径（R08-SW-02-154）

R08-SW-02-154 处理 Rust ILI9341 帧缓冲与 DMA 的 上位机/Qt/Web 预览与日志 时，确认 3.3 V 供电，绑定 Display::set_pixel 返回。按 R08-SW-02-154 的复核，Rust ILI9341 帧缓冲与 DMA 的 上位机/Qt/Web 预览与日志，建立 Rust ILI9341 帧缓冲与 DMA 基线，满足 ±0.5% 容差。

- 记录号：R08-SW-02-154；对象：Rust ILI9341 帧缓冲与 DMA（SW-02 / 显示与图形接口）。
- 关键约束：320×240（2.4 英寸），SPI 时钟 41.8 MHz，刷新 29.9 Hz，16 bpp，背光 3.3 V/80 mA，亮度 280 nit，触摸 XPT2046；ILI9341V，RGB565 接口；embedded-graphics 1.0。
- 目标模式：清单；主参考：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）。
- 核心判据：PA0/SPI1_NSS 波形、FrameBuffer::new 读回与 帧 153600 B、33.44 ms、4.59 MB/s、背光 264 mW、亮度 280 nit 同时成立（R08-SW-02-154）。

- R08-SW-02-154 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust ILI9341 帧缓冲与 DMA（SW-02）：320×240（2.4 英寸），SPI 时钟 41.8 MHz，刷新 29.9 Hz，16 bpp，背光 3.3 V/80 mA，亮度 280 nit，触摸 XPT2046；ILI9341V，RGB565 接口；embedded-graphics 1.0 |
| F2 关键条件 | 320×240（2.4 英寸）SPI，时钟 41.8 MHz，刷新 29.9 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 33.44 ms，原始像素率 4.59 MB/s，链路 SPI 41.8 MHz 上限 5.225 MB/s，整帧上限 34.0 fps，亮度 280 nit，背光 264 mW |
| F3 寄存器/配置 | FrameBuffer::new 与 DmaBuffer::WRITE；接口调用 Display::set_pixel / DrawTarget::draw_iter |
| F4 引脚/通道 | PA0/SPI1_NSS；中断/事件 SysTick |
| F5 异常与边界 | EmbeddedHalError；DisplayError::Model |
| F6 公式/判据 | 像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/29.9=33.44 ms；原始像素率=4.59 MB/s；链路 SPI 41.8 MHz 上限 5.225 MB/s，整帧上限 34.0 fps；背光功率=3.3 V×80 mA=264 mW |
| F7 工具链/平台 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R08-SW-02-154 |
| F8 资料与版本 | The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：上位机/Qt/Web 预览与日志最终检查：Rust ILI9341 帧缓冲与 DMA（R08-SW-02-154）

按 R08-SW-02-154 的复核，Rust ILI9341 帧缓冲与 DMA 的 上位机/Qt/Web 预览与日志，核对 DisplayError::Model 日志清零，移交 rustc/cargo 1.85+ 配置。R08-SW-02-154 交接材料含接线图、PA0/SPI1_NSS 复用冲突与 FrameBuffer::new 敏感位。

- R08-SW-02-154 交付前逐项勾选：
- [ ] 确认 Rust ILI9341 帧缓冲与 DMA 型号/修订版、Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R08-SW-02-154 已归档。
- [ ] 核对 R08-SW-02-154 的 PA0/SPI1_NSS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FrameBuffer::new 与 DmaBuffer::WRITE，确认 Display::set_pixel 调用成功且无 EmbeddedHalError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-02-154 的 320×240 像素、SPI 41.8 MHz、29.9 Hz、16 bit、背光 3.3 V/80 mA、280 nit、触摸 XPT2046 与 帧 153600 B、33.44 ms、4.59 MB/s、背光 264 mW、亮度 280 nit。
- [ ] 完成 清单 边界测试：3.3 V 拉偏、满载/断电与异常注入、DisplayError::Model 注入。
- [ ] 保存 R08-SW-02-154 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-02-154 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-02-154）：The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Rust ILI9341 帧缓冲与 DMA 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：从FrameBuffer::new到Display::set_pixel：Rust ILI9341 帧缓冲与 DMA配置（R08-SW-02-154）

记录 R08-SW-02-154 显示 Rust ILI9341 帧缓冲与 DMA 的 上位机/Qt/Web 预览与日志，固定 320×240（2.4 英寸），SPI 时钟 41.8 MHz，刷新 29.9 Hz，16 bpp，背光 3.3 V/80 mA，亮度 280 nit，触摸 XPT2046 参数，保留 Display::set_pixel/DrawTarget::draw_iter 调用。R08-SW-02-154 处理 Rust ILI9341 帧缓冲与 DMA 的 上位机/Qt/Web 预览与日志 时，按 Display::set_pixel 顺序初始化，一次只改一变量。

- 可复现步骤（R08-SW-02-154）：
1. 确认 Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R08-SW-02-154 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA0/SPI1_NSS 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 FrameBuffer::new、DmaBuffer::WRITE，调用 Display::set_pixel 并立即读回。
4. 以 320×240 像素、SPI 41.8 MHz、29.9 Hz、16 bit、背光 3.3 V/80 mA、280 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 PA0/SPI1_NSS 波形或日志与 DrawTarget::draw_iter 输出，按 R08-SW-02-154 记录 帧 153600 B、33.44 ms、4.59 MB/s、背光 264 mW、亮度 280 nit。
5. 注入 EmbeddedHalError 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R08-SW-02-154）。

- 主代码示例（R08-SW-02-154，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R08-SW-02-154 | Rust ILI9341 帧缓冲与 DMA | 上位机/Qt/Web 预览与日志 | 320×240 像素、SPI 41.8 MHz、29.9 Hz、16 bit、背光 3.3 V/80 mA、280 nit、触摸 XPT2046（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion；reg=FrameBuffer::new reg2=DmaBuffer::WRITE pin=PA0/SPI1_NSS irq=SysTick
const VALUE: u32 = 153600;
const TIMEOUT_MS: u32 = 100;

fn media_step() -> Result<u32, &'static str> {
    // Display::set_pixel / DrawTarget::draw_iter；错误：EmbeddedHalError / DisplayError::Model；判据：帧 153600 B、33.44 ms、4.59 MB/s、背光 264 mW、亮度 280 nit
    if VALUE == 0 {
        return Err("EmbeddedHalError");
    }
    Ok(VALUE)
}

fn main() {
    match media_step() {
        Ok(v) => println!("R08-SW-02-154 value={} timeout={}", v, TIMEOUT_MS),
        Err(e) => eprintln!("R08-SW-02-154 failed: {} (DmaBuffer::WRITE)", e),
    }
}
```

- 配套台架/跟踪检查命令（R08-SW-02-154，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-02-154 台架/跟踪检查：Rust ILI9341 帧缓冲与 DMA / 上位机/Qt/Web 预览与日志
# 期望：320×240 像素、SPI 41.8 MHz、29.9 Hz、16 bit、背光 3.3 V/80 mA、280 nit、触摸 XPT2046；FrameBuffer::new 读回与写入一致，PA0/SPI1_NSS 波形/电平正常
# 若失败：先查 DmaBuffer::WRITE 状态位、EmbeddedHalError 与 DisplayError::Model，再记录 320×240（2.4 英寸）SPI，时钟 41.8 MHz，刷新 29.9 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 33.44 ms，原始像素率 4.59 MB/s，链路 SPI 41.8 MHz 上限 5.225 MB/s，整帧上限 34.0 fps，亮度 280 nit，背光 264 mW
echo "case=R08-SW-02-154 batch=SW-02 topic=display pin=PA0/SPI1_NSS irq=SysTick tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 案例 R08-SW-02-154：清单 验证中 Rust ILI9341 帧缓冲与 DMA 触发“EmbeddedHalError”；现场先量 3.3 V 与 PA0/SPI1_NSS，再用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 观察 SysTick 与日志，读回 FrameBuffer::new 发现配置位未生效，修正后恢复 320×240 像素、SPI 41.8 MHz、29.9 Hz、16 bit、背光 3.3 V/80 mA、280 nit、触摸 XPT2046。

## 知识点 4：Rust ILI9341 帧缓冲与 DMA原理与上位机/Qt/Web 预览与日志机制（R08-SW-02-154）

对 Rust ILI9341 帧缓冲与 DMA 的 上位机/Qt/Web 预览与日志，R08-SW-02-154，对比 Rust embedded-grap，满足 帧 153600 B、33.44 ms、4.59 MB/s、背光 264 mW、亮度 280 nit 预算。在 Rust 2024 嵌入式多媒体 上，R08-SW-02-154 经 Display::set_pixel 初始化并回读 FrameBuffer::new 确认模式。

- 平台事实（R08-SW-02-154）：Rust embedded-graphics 0.8 通过 DrawTarget 抽象绘图，mipidsi/st7789 驱动把像素流写入 SPI；帧缓冲可用 embedded-graphics-simulator 在主机预览。
- 补充事实（R08-SW-02-154）：embedded-hal 1.0 的 SpiDevice/OutputPin 需实现事务边界，Rust 的类型系统可避免把 3.3 V 屏误配到 5 V 逻辑，但电气电平仍需硬件保证。
- 对象与接口（R08-SW-02-154）：Rust ILI9341 帧缓冲与 DMA 须同时核对 PA0/SPI1_NSS、FrameBuffer::new 与 DmaBuffer::WRITE 的读回条件。
- 公式展开（R08-SW-02-154）：像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/29.9=33.44 ms；原始像素率=4.59 MB/s；链路 SPI 41.8 MHz 上限 5.225 MB/s，整帧上限 34.0 fps；背光功率=3.3 V×80 mA=264 mW。

- R08-SW-02-154 的公式口径按 320×240 像素、SPI 41.8 MHz、29.9 Hz、16 bit、背光 3.3 V/80 mA、280 nit、触摸 XPT2046 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-02-154 的平台参数速查（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-02-154） | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SpiConfig::MODE_0、DisplayConfig::new、FrameBuffer::new、DmaBuffer::WRITE |
| 接口调用 | DrawTarget::draw_iter、SpiDevice::write、Display::set_pixel、FrameBuffer::flush |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB0/DC |
| 中断/事件 | SysTick、DMA1_Channel1_IRQn、SPI1_IRQn |
| 错误/边界 | DisplayError::Bus、DisplayError::Model、EmbeddedHalError |
| 平台事实 | Rust embedded-graphics 0.8 通过 DrawTarget 抽象绘图，mipidsi/st7789 驱动把像素流写入 SPI；帧缓冲可用 embedded-graphics-simulator 在主机预览。；embedded-hal 1.0 的 SpiDevice/OutputPin 需实现事务边界，Rust 的类型系统可避免把 3.3 V 屏误配到 5 V 逻辑，但电气电平仍需硬件保证。 |
| 关键数值 | 分辨率与面板 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 41.8 MHz，刷新 29.9 Hz，原始 4.59 MB/s，帧 153600 B；背光与亮度 3.3 V/80 mA（264 mW），亮度 280 nit；时序与判定 帧周期 33.44 ms，单帧上限由 SPI 41.8 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 140 mA；具体资源以 Rust ILI9341 帧缓冲与 DMA 数据手册为准 |

- R08-SW-02-154 的核对基线（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 基线项（R08-SW-02-154） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 41.8 MHz，刷新 29.9 Hz，原始 4.59 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/80 mA（264 mW），亮度 280 nit |
| 时序与判定 | 帧周期 33.44 ms，单帧上限由 SPI 41.8 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 140 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 5：Rust ILI9341 帧缓冲与 DMA故障树与上位机/Qt/Web 预览与日志错误码（R08-SW-02-154）

围绕 Rust ILI9341 帧缓冲与 DMA 的 上位机/Qt/Web 预览与日志，R08-SW-02-154，记录恢复时间，记录 320×240/SPI 41.8 MHz/29.9 Hz/16 bit。排查 Rust ILI9341 帧缓冲与 DMA 的 上位机/Qt/Web 预览与日志 时，R08-SW-02-154 优先查去处耦与地回流。

- R08-SW-02-154 的故障与错误索引：

| 症状/错误线索（R08-SW-02-154） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | PA0/SPI1_NSS 复用、背光使能/升压未起、复位时序错 | 读回 FrameBuffer::new，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| EmbeddedHalError | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 SysTick 与 Display::set_pixel 返回值、抓 PA0/SPI1_NSS 波形 | 修正模式/时钟或降频 |
| DisplayError::Model | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 320×240 像素、SPI 41.8 MHz、29.9 Hz、16 bit、背光 3.3 V/80 mA、280 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、33.44 ms、4.59 MB/s、背光 264 mW、亮度 280 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-02-154 的边界测试覆盖 320×240 像素、SPI 41.8 MHz、29.9 Hz、16 bit、背光 3.3 V/80 mA、280 nit、触摸 XPT2046 与 EmbeddedHalError / DisplayError::Model，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-02-154）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 EmbeddedHalError 与 DisplayError::Model；修复前后写回复盘表。

## 知识点 6：Rust ILI9341 帧缓冲与 DMA在带宽、功耗与成本间的权衡（R08-SW-02-154）

R08-SW-02-154 针对 Rust ILI9341 帧缓冲与 DMA 的 上位机/Qt/Web 预览与日志，先对齐 3.3 V 与 PA0/SPI1_NSS，记录 DisplayError::Model 处理。围绕 Rust ILI9341 帧缓冲与 DMA 的 上位机/Qt/Web 预览与日志，R08-SW-02-154，比较 Rust 2024 嵌入式多媒体 能力，评估 EmbeddedHalError 差异。

- R08-SW-02-154 的跨平台与替代方案对照：

| 对照维度（R08-SW-02-154） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） + Display::set_pixel + PA0/SPI1_NSS | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 帧 153600 B、33.44 ms、4.59 MB/s、背光 264 mW、亮度 280 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | FrameBuffer::new、SysTick 与 DrawTarget::draw_iter 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-02-154 所引 The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 320×240 像素、SPI 41.8 MHz、29.9 Hz、16 bit、背光 3.3 V/80 mA、280 nit、触摸 XPT2046 回归 Display::set_pixel 与 EmbeddedHalError。

- 兼容提醒（R08-SW-02-154）：核对 PA0/SPI1_NSS 复用、FrameBuffer::new/DmaBuffer::WRITE 位域与 SysTick 语义，升级后按同一组用例重跑。

## 知识点 7：测量记录：上位机/Qt/Web 预览与日志在Rust ILI9341 帧缓冲与 DMA上的表现（R08-SW-02-154）

R08-SW-02-154 对 3.3 V 做 ±0.5% 拉偏并观察 EmbeddedHalError。Rust ILI9341 帧缓冲与 DMA 的 上位机/Qt/Web 预览与日志 在 R08-SW-02-154 里，复核 140 mA 峰值，对比 帧 153600 B、33.44 ms、4.59 MB/s、背光 264 mW、亮度 280 nit 前后。

- R08-SW-02-154 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-02-154） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 320×240，SPI 41.8 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | rustc/cargo 1.85+ + probe-rs + defmt + criterion 抓 PA0/SPI1_NSS 与 SysTick |
| 刷新/帧时间 | 29.9 Hz，16 bpp | 帧 153600 B，帧周期 33.44 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 41.8 MHz | 4.59 MB/s（帧 153600 B、33.44 ms/帧、4.59 MB/s、背光 264 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/80 mA | 264 mW，280 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | EmbeddedHalError | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-02-154 的数值口径为 datasheet，在 320×240 像素、SPI 41.8 MHz、29.9 Hz、16 bit、背光 3.3 V/80 mA、280 nit、触摸 XPT2046 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA0/SPI1_NSS 与 DmaBuffer::WRITE。

- 复核补充 1（R08-SW-02-154）：为 Rust ILI9341 帧缓冲与 DMA 建立最小复现台架，只保留 PA0/SPI1_NSS、电源地与串口日志，再逐项加回外设与缓冲。

- 复核补充 2（R08-SW-02-154）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 帧 153600 B、33.44 ms、4.59 MB/s、背光 264 mW、亮度 280 nit 可重复。

- 复核补充 3（R08-SW-02-154）：对比 Rust ILI9341 帧缓冲与 DMA 正常与异常场景下的 DmaBuffer::WRITE 读回，确认状态来源并关闭未用外设。

## 交叉链接（R08-SW-02-154）

> 以下链接把 R08-SW-02-154 中的 Rust ILI9341 帧缓冲与 DMA 与 上位机/Qt/Web 预览与日志 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [2.13 英寸 250×122 电子纸：测试点与仪器探头接法（验收）](/docs/hardware/r08-hw02-display-interfaces/147-display-15-15-hw-testpoint-instrument)（硬件开发 · HW-02）
- [硬件路线·SPI 屏与背光升压：故障树与排错记录（标定）](/docs/course/r08-cr05-hardware-design-route/073-display-02-15-course-fault-tree)（课程路线 · CR-05）
- [ESP32-S3 + MAX98357A I2S 功放：选型替代与供货（移植）](/docs/chips/r08-ch02-esp-media/005-audio-06-20-chip-selection-alternate)（芯片专栏 · CH-02）
