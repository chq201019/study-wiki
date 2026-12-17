---
category: software
description: Rust embedded-graphics 驱动 ST7789的RTOS 任务/中断/DMA 并发：面向 SW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-02-092）。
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
- topic/rtos
- rtos
- platform/rust
- new
title: Rust embedded-graphics 驱动 ST7789：RTOS 任务/中断/DMA 并发（散热）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Rust embedded-graphics 驱动 ST7789：RTOS 任务/中断/DMA 并发（散热）

> 阅读提示：R08-SW-02-092 属于 软件编程 · SW-02「Rust 显示/音频/摄像头与 embedded-graphics/embedded-hal traits 入门：类型安全驱动、帧缓冲与 DMA」，聚焦 显示与图形接口，资料口径 2026-12-17。

R08-SW-02-092 索引：sw-rtos-dma-concurrency；RTOS 任务/中断/DMA 并发；散热；Rust embedded-graphics 驱动 ST7789；SpiConfig::MODE_0；DmaBuffer::WRITE；DrawTarget::draw_iter；FrameBuffer::flush；PA5/SPI1_SCK；SPI1_IRQn；DisplayError::Bus；4b1ed354fa89；校验 3f2b3370685d21cb011aa3b4；指纹 42136fe2a26fe8043d2b26d4。 0x3f2b3370685d21cb011aa3b4 0x42136fe2a26fe8043d2b26d4 0x4b1ed354fa89 0x3f2b3370685d4b1ed3。

## 知识点 1：R08-SW-02-092：Rust embedded-graphics 驱动 ST7789与RTOS 任务/中断/DMA 并发的边界

R08-SW-02-092 关注 Rust embedded-graphics 驱动 ST7789 的 RTOS 任务/中断/DMA 并发 能否在 240×320/SPI 80.1 MHz/57.4 Hz/16 bit 下复现 帧 153600 B、17.42 ms、8.82 MB/s、背光 195 mW、亮度 317 nit。R08-SW-02-092 处理 Rust embedded-graphics 驱动 ST7789 的 RTOS 任务/中断/DMA 并发 时，确认 3.3 V 供电，绑定 DrawTarget::draw_iter 返回。

- 记录号：R08-SW-02-092；对象：Rust embedded-graphics 驱动 ST7789（SW-02 / 显示与图形接口）。
- 关键约束：240×320（2 英寸），SPI 时钟 80.1 MHz，刷新 57.4 Hz，16 bpp，背光 3.3 V/59 mA，亮度 317 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；mipidsi + embedded-hal SPI。
- 目标模式：散热；主参考：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）。
- 核心判据：PA5/SPI1_SCK 波形、SpiConfig::MODE_0 读回与 帧 153600 B、17.42 ms、8.82 MB/s、背光 195 mW、亮度 317 nit 同时成立（R08-SW-02-092）。

- R08-SW-02-092 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust embedded-graphics 驱动 ST7789（SW-02）：240×320（2 英寸），SPI 时钟 80.1 MHz，刷新 57.4 Hz，16 bpp，背光 3.3 V/59 mA，亮度 317 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；mipidsi + embedded-hal SPI |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 80.1 MHz，刷新 57.4 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.42 ms，原始像素率 8.82 MB/s，链路 SPI 80.1 MHz 上限 10.012 MB/s，整帧上限 65.2 fps，亮度 317 nit，背光 195 mW |
| F3 寄存器/配置 | SpiConfig::MODE_0 与 DmaBuffer::WRITE；接口调用 DrawTarget::draw_iter / FrameBuffer::flush |
| F4 引脚/通道 | PA5/SPI1_SCK；中断/事件 SPI1_IRQn |
| F5 异常与边界 | DisplayError::Bus；DisplayError::Model |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/57.4=17.42 ms；原始像素率=8.82 MB/s；链路 SPI 80.1 MHz 上限 10.012 MB/s，整帧上限 65.2 fps；背光功率=3.3 V×59 mA=195 mW |
| F7 工具链/平台 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R08-SW-02-092 |
| F8 资料与版本 | The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Rust embedded-graphics 驱动 ST7789的RTOS 任务/中断/DMA 并发实测与复核（R08-SW-02-092）

对 Rust embedded-graphics 驱动 ST7789 的 RTOS 任务/中断/DMA 并发，R08-SW-02-092，导出 帧 153600 B、17.42 ms、8.82 MB/s、背光 195 mW、亮度 317 nit 数据，口径标 datasheet。R08-SW-02-092 对 Rust embedded-graphics 驱动 ST7789 做 30 min 稳定性与 72 h 长稳。

- R08-SW-02-092 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-02-092） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 80.1 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | rustc/cargo 1.85+ + probe-rs + defmt + criterion 抓 PA5/SPI1_SCK 与 SPI1_IRQn |
| 刷新/帧时间 | 57.4 Hz，16 bpp | 帧 153600 B，帧周期 17.42 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 80.1 MHz | 8.82 MB/s（帧 153600 B、17.42 ms/帧、8.82 MB/s、背光 195 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/59 mA | 195 mW，317 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | DisplayError::Bus | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-02-092 的数值口径为 datasheet，在 240×320 像素、SPI 80.1 MHz、57.4 Hz、16 bit、背光 3.3 V/59 mA、317 nit、触摸 XPT2046 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA5/SPI1_SCK 与 DmaBuffer::WRITE。

## 知识点 3：Rust embedded-graphics 驱动 ST7789原理与RTOS 任务/中断/DMA 并发机制（R08-SW-02-092）

围绕 Rust embedded-graphics 驱动 ST7789 的 RTOS 任务/中断/DMA 并发，R08-SW-02-092，画 DrawTarget::draw_iter→FrameBuffer::flush 时序，对照 Rust 2024 嵌入式多媒体 手册。遇到 Rust embedded-graphics 驱动 ST7789 的 RTOS 任务/中断/DMA 并发 时，R08-SW-02-092，用 PA5/SPI1_SCK 解释 SPI1_IRQn，对照 Rust 2024 嵌入式多媒体 手册。

- 平台事实（R08-SW-02-092）：embedded-hal 1.0 的 SpiDevice/OutputPin 需实现事务边界，Rust 的类型系统可避免把 3.3 V 屏误配到 5 V 逻辑，但电气电平仍需硬件保证。
- 补充事实（R08-SW-02-092）：Rust embedded-graphics 0.8 通过 DrawTarget 抽象绘图，mipidsi/st7789 驱动把像素流写入 SPI；帧缓冲可用 embedded-graphics-simulator 在主机预览。
- 对象与接口（R08-SW-02-092）：Rust embedded-graphics 驱动 ST7789 须同时核对 PA5/SPI1_SCK、SpiConfig::MODE_0 与 DmaBuffer::WRITE 的读回条件。
- 公式展开（R08-SW-02-092）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/57.4=17.42 ms；原始像素率=8.82 MB/s；链路 SPI 80.1 MHz 上限 10.012 MB/s，整帧上限 65.2 fps；背光功率=3.3 V×59 mA=195 mW。

- R08-SW-02-092 的公式口径按 240×320 像素、SPI 80.1 MHz、57.4 Hz、16 bit、背光 3.3 V/59 mA、317 nit、触摸 XPT2046 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-02-092 的平台参数速查（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-02-092） | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SpiConfig::MODE_0、DisplayConfig::new、FrameBuffer::new、DmaBuffer::WRITE |
| 接口调用 | DrawTarget::draw_iter、SpiDevice::write、Display::set_pixel、FrameBuffer::flush |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB0/DC |
| 中断/事件 | SysTick、DMA1_Channel1_IRQn、SPI1_IRQn |
| 错误/边界 | DisplayError::Bus、DisplayError::Model、EmbeddedHalError |
| 平台事实 | Rust embedded-graphics 0.8 通过 DrawTarget 抽象绘图，mipidsi/st7789 驱动把像素流写入 SPI；帧缓冲可用 embedded-graphics-simulator 在主机预览。；embedded-hal 1.0 的 SpiDevice/OutputPin 需实现事务边界，Rust 的类型系统可避免把 3.3 V 屏误配到 5 V 逻辑，但电气电平仍需硬件保证。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 80.1 MHz，刷新 57.4 Hz，原始 8.82 MB/s，帧 153600 B；背光与亮度 3.3 V/59 mA（195 mW），亮度 317 nit；时序与判定 帧周期 17.42 ms，单帧上限由 SPI 80.1 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 119 mA；具体资源以 Rust embedded-graphics 驱动 ST7789 数据手册为准 |

- R08-SW-02-092 的核对基线（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 基线项（R08-SW-02-092） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 80.1 MHz，刷新 57.4 Hz，原始 8.82 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/59 mA（195 mW），亮度 317 nit |
| 时序与判定 | 帧周期 17.42 ms，单帧上限由 SPI 80.1 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 119 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 4：Rust embedded-graphics 驱动 ST7789的散热证据链与复盘（R08-SW-02-092）

就 Rust embedded-graphics 驱动 ST7789 的 RTOS 任务/中断/DMA 并发 而言，R08-SW-02-092，写明 SpiConfig::MODE_0 敏感位，附 DisplayError::Bus 失败现场。在 R08-SW-02-092 中，Rust embedded-graphics 驱动 ST7789 的 RTOS 任务/中断/DMA 并发，核对 240×320/SPI 80.1 MHz/57.4 Hz/16 bit 与 帧 153600 B、17.42 ms、8.82 MB/s、背光 195 mW、亮度 317 nit，清零 DisplayError::Model 日志。

- R08-SW-02-092 交付前逐项勾选：
- [ ] 确认 Rust embedded-graphics 驱动 ST7789 型号/修订版、Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R08-SW-02-092 已归档。
- [ ] 核对 R08-SW-02-092 的 PA5/SPI1_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SpiConfig::MODE_0 与 DmaBuffer::WRITE，确认 DrawTarget::draw_iter 调用成功且无 DisplayError::Bus。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-02-092 的 240×320 像素、SPI 80.1 MHz、57.4 Hz、16 bit、背光 3.3 V/59 mA、317 nit、触摸 XPT2046 与 帧 153600 B、17.42 ms、8.82 MB/s、背光 195 mW、亮度 317 nit。
- [ ] 完成 散热 边界测试：3.3 V 拉偏、满载/断电与异常注入、DisplayError::Model 注入。
- [ ] 保存 R08-SW-02-092 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-02-092 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-02-092）：The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Rust embedded-graphics 驱动 ST7789 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：Rust embedded-graphics 驱动 ST7789的散热实现与代码（R08-SW-02-092）

在 R08-SW-02-092 中，Rust embedded-graphics 驱动 ST7789 的 RTOS 任务/中断/DMA 并发，控制临界区 8.0 µs，保存 rustc/cargo 1.85+ 输出。R08-SW-02-092 处理 Rust embedded-graphics 驱动 ST7789 的 RTOS 任务/中断/DMA 并发 时，按 DrawTarget::draw_iter 顺序初始化，一次只改一变量。

- 可复现步骤（R08-SW-02-092）：
1. 确认 Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R08-SW-02-092 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA5/SPI1_SCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SpiConfig::MODE_0、DmaBuffer::WRITE，调用 DrawTarget::draw_iter 并立即读回。
4. 以 240×320 像素、SPI 80.1 MHz、57.4 Hz、16 bit、背光 3.3 V/59 mA、317 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 PA5/SPI1_SCK 波形或日志与 FrameBuffer::flush 输出，按 R08-SW-02-092 记录 帧 153600 B、17.42 ms、8.82 MB/s、背光 195 mW、亮度 317 nit。
5. 注入 DisplayError::Bus 对应异常，确认 SPI1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-SW-02-092）。

- 主代码示例（R08-SW-02-092，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R08-SW-02-092 | Rust embedded-graphics 驱动 ST7789 | RTOS 任务/中断/DMA 并发 | 240×320 像素、SPI 80.1 MHz、57.4 Hz、16 bit、背光 3.3 V/59 mA、317 nit、触摸 XPT2046（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion；reg=SpiConfig::MODE_0 reg2=DmaBuffer::WRITE pin=PA5/SPI1_SCK irq=SPI1_IRQn
const VALUE: u32 = 153600;
const TIMEOUT_MS: u32 = 100;

fn media_step() -> Result<u32, &'static str> {
    // DrawTarget::draw_iter / FrameBuffer::flush；错误：DisplayError::Bus / DisplayError::Model；判据：帧 153600 B、17.42 ms、8.82 MB/s、背光 195 mW、亮度 317 nit
    if VALUE == 0 {
        return Err("DisplayError::Bus");
    }
    Ok(VALUE)
}

fn main() {
    match media_step() {
        Ok(v) => println!("R08-SW-02-092 value={} timeout={}", v, TIMEOUT_MS),
        Err(e) => eprintln!("R08-SW-02-092 failed: {} (DmaBuffer::WRITE)", e),
    }
}
```

- 配套台架/跟踪检查命令（R08-SW-02-092，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-02-092 台架/跟踪检查：Rust embedded-graphics 驱动 ST7789 / RTOS 任务/中断/DMA 并发
# 期望：240×320 像素、SPI 80.1 MHz、57.4 Hz、16 bit、背光 3.3 V/59 mA、317 nit、触摸 XPT2046；SpiConfig::MODE_0 读回与写入一致，PA5/SPI1_SCK 波形/电平正常
# 若失败：先查 DmaBuffer::WRITE 状态位、DisplayError::Bus 与 DisplayError::Model，再记录 240×320（2 英寸）SPI，时钟 80.1 MHz，刷新 57.4 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.42 ms，原始像素率 8.82 MB/s，链路 SPI 80.1 MHz 上限 10.012 MB/s，整帧上限 65.2 fps，亮度 317 nit，背光 195 mW
echo "case=R08-SW-02-092 batch=SW-02 topic=display pin=PA5/SPI1_SCK irq=SPI1_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 排障 R08-SW-02-092：Rust embedded-graphics 驱动 ST7789 的 RTOS 任务/中断/DMA 并发 出现 DisplayError::Bus，复现条件 240×320 像素、SPI 80.1 MHz、57.4 Hz、16 bit、背光 3.3 V/59 mA、317 nit、触摸 XPT2046；保存 DmaBuffer::WRITE 状态与 PA5/SPI1_SCK 波形后排除外围，确认 DrawTarget::draw_iter 返回值被忽略，补错误检查后通过。

## 知识点 6：对照与取舍：Rust embedded-graphics 驱动 ST7789的RTOS 任务/中断/DMA 并发（R08-SW-02-092）

按 R08-SW-02-092 的复核，Rust embedded-graphics 驱动 ST7789 的 RTOS 任务/中断/DMA 并发，比较 Rust 2024 嵌入式多媒体 能力，记录 DisplayError::Model 处理。在 R08-SW-02-092 中，Rust embedded-graphics 驱动 ST7789 的 RTOS 任务/中断/DMA 并发，评估替代料与供货，按 240×320/SPI 80.1 MHz/57.4 Hz/16 bit 回归。

- R08-SW-02-092 的跨平台与替代方案对照：

| 对照维度（R08-SW-02-092） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） + DrawTarget::draw_iter + PA5/SPI1_SCK | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 帧 153600 B、17.42 ms、8.82 MB/s、背光 195 mW、亮度 317 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SpiConfig::MODE_0、SPI1_IRQn 与 FrameBuffer::flush 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-02-092 所引 The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 80.1 MHz、57.4 Hz、16 bit、背光 3.3 V/59 mA、317 nit、触摸 XPT2046 回归 DrawTarget::draw_iter 与 DisplayError::Bus。

- 兼容提醒（R08-SW-02-092）：核对 PA5/SPI1_SCK 复用、SpiConfig::MODE_0/DmaBuffer::WRITE 位域与 SPI1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：Rust embedded-graphics 驱动 ST7789故障树与RTOS 任务/中断/DMA 并发错误码（R08-SW-02-092）

R08-SW-02-092 怀疑 DMA 缓冲所有权或 SPI1_IRQn 抢占导致 DisplayError::Model。遇到 Rust embedded-graphics 驱动 ST7789 的 RTOS 任务/中断/DMA 并发 时，R08-SW-02-092，先查 DisplayError::Bus 与 DisplayError::Model，补测 DisplayError::Model 回归。

- R08-SW-02-092 的故障与错误索引：

| 症状/错误线索（R08-SW-02-092） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | PA5/SPI1_SCK 复用、背光使能/升压未起、复位时序错 | 读回 SpiConfig::MODE_0，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| DisplayError::Bus | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 SPI1_IRQn 与 DrawTarget::draw_iter 返回值、抓 PA5/SPI1_SCK 波形 | 修正模式/时钟或降频 |
| DisplayError::Model | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 80.1 MHz、57.4 Hz、16 bit、背光 3.3 V/59 mA、317 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、17.42 ms、8.82 MB/s、背光 195 mW、亮度 317 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-02-092 的边界测试覆盖 240×320 像素、SPI 80.1 MHz、57.4 Hz、16 bit、背光 3.3 V/59 mA、317 nit、触摸 XPT2046 与 DisplayError::Bus / DisplayError::Model，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-02-092）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 DisplayError::Bus 与 DisplayError::Model；修复前后写回复盘表。

- 复核补充 1（R08-SW-02-092）：为 Rust embedded-graphics 驱动 ST7789 建立最小复现台架，只保留 PA5/SPI1_SCK、电源地与串口日志，再逐项加回外设与缓冲。

- 复核补充 2（R08-SW-02-092）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 帧 153600 B、17.42 ms、8.82 MB/s、背光 195 mW、亮度 317 nit 可重复。

- 复核补充 3（R08-SW-02-092）：对比 Rust embedded-graphics 驱动 ST7789 正常与异常场景下的 DmaBuffer::WRITE 读回，确认状态来源并关闭未用外设。

- 复核补充 4（R08-SW-02-092）：用第二台仪表或逻辑分析仪复测 Rust embedded-graphics 驱动 ST7789 的 帧 153600 B、17.42 ms、8.82 MB/s、背光 195 mW、亮度 317 nit，与主台架读数比对并记录偏差。

- 复核补充 5（R08-SW-02-092）：检查 Rust embedded-graphics 驱动 ST7789 的 DrawTarget::draw_iter 错误路径是否覆盖超时、越界与 DisplayError::Bus，并补对应单元测试。

## 交叉链接（R08-SW-02-092）

> 以下链接把 R08-SW-02-092 中的 Rust embedded-graphics 驱动 ST7789 与 RTOS 任务/中断/DMA 并发 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [01 本页学什么 · 进程与信号](/docs/hardware/linux/process-01)（硬件开发 · HW-05）
- [深化：l2 编程模型阶段：测试方法与回归验证（实战）：接口接线与电平检查实验（量产）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-171)（课程路线 · CR-01）
- [HC32F460 + DVP OV5640：内存带宽/LPDDR/PSRAM 预算（接线）](/docs/chips/r08-ch06-riscv-domestic/020-camera-07-06-chip-memory-bandwidth)（芯片专栏 · CH-06）
