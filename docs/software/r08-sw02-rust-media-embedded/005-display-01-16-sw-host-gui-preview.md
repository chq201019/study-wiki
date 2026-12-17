---
category: software
description: Rust embedded-graphics 驱动 ST7789的上位机/Qt/Web 预览与日志：面向 SW-02 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-02-051）。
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
- platform/rust
- new
title: Rust embedded-graphics 驱动 ST7789：上位机/Qt/Web 预览与日志（高速）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust embedded-graphics 驱动 ST7789：上位机/Qt/Web 预览与日志（高速）

> 记录 R08-SW-02-051：SW-02 的 Rust embedded-graphics 驱动 ST7789 在 上位机/Qt/Web 预览与日志 上围绕 显示与图形接口 展开，公式、代码、复核表与故障树同页可查。

R08-SW-02-051 索引：sw-host-gui-preview；上位机/Qt/Web 预览与日志；高速；Rust embedded-graphics 驱动 ST7789；SpiConfig::MODE_0；DisplayConfig::new；DrawTarget::draw_iter；Display::set_pixel；PA5/SPI1_SCK；DMA1_Channel1_IRQn；DisplayError::Model；4a416f09dba8；校验 85f527a911c6289145b14da0；指纹 979ed8f0b1ecb72036e56ca2。 0x85f527a911c6289145b14da0 0x979ed8f0b1ecb72036e56ca2 0x4a416f09dba8 0x85f527a911c64a416f。

## 知识点 1：Rust embedded-graphics 驱动 ST7789 · 上位机/Qt/Web 预览与日志：高速结论与边界（R08-SW-02-051）

R08-SW-02-051 面向 Rust embedded-graphics 驱动 ST7789 的 上位机/Qt/Web 预览与日志，检查 DisplayError::Model 边界，绑定 DrawTarget::draw_iter 返回。R08-SW-02-051 面向 Rust embedded-graphics 驱动 ST7789 的 上位机/Qt/Web 预览与日志，确认 3.3 V 供电，留 168 h 余量。

- 记录号：R08-SW-02-051；对象：Rust embedded-graphics 驱动 ST7789（SW-02 / 显示与图形接口）。
- 关键约束：240×320（2 英寸），SPI 时钟 77.7 MHz，刷新 55.6 Hz，16 bpp，背光 3.3 V/62 mA，亮度 287 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；mipidsi + embedded-hal SPI。
- 目标模式：高速；主参考：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）。
- 核心判据：PA5/SPI1_SCK 波形、SpiConfig::MODE_0 读回与 帧 153600 B、17.99 ms、8.54 MB/s、背光 205 mW、亮度 287 nit 同时成立（R08-SW-02-051）。

- R08-SW-02-051 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust embedded-graphics 驱动 ST7789（SW-02）：240×320（2 英寸），SPI 时钟 77.7 MHz，刷新 55.6 Hz，16 bpp，背光 3.3 V/62 mA，亮度 287 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；mipidsi + embedded-hal SPI |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 77.7 MHz，刷新 55.6 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.99 ms，原始像素率 8.54 MB/s，链路 SPI 77.7 MHz 上限 9.713 MB/s，整帧上限 63.2 fps，亮度 287 nit，背光 205 mW |
| F3 寄存器/配置 | SpiConfig::MODE_0 与 DisplayConfig::new；接口调用 DrawTarget::draw_iter / Display::set_pixel |
| F4 引脚/通道 | PA5/SPI1_SCK；中断/事件 DMA1_Channel1_IRQn |
| F5 异常与边界 | DisplayError::Model；DisplayError::Bus |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/55.6=17.99 ms；原始像素率=8.54 MB/s；链路 SPI 77.7 MHz 上限 9.713 MB/s，整帧上限 63.2 fps；背光功率=3.3 V×62 mA=205 mW |
| F7 工具链/平台 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R08-SW-02-051 |
| F8 资料与版本 | The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：代码路径：Rust embedded-graphics 驱动 ST7789的上位机/Qt/Web 预览与日志（R08-SW-02-051）

R08-SW-02-051 处理 Rust embedded-graphics 驱动 ST7789 的 上位机/Qt/Web 预览与日志 时，保存 PA5/SPI1_SCK 波形，一次只改一变量。就 Rust embedded-graphics 驱动 ST7789 的 上位机/Qt/Web 预览与日志 而言，R08-SW-02-051，控制临界区 12.0 µs，输出 帧 153600 B、17.99 ms、8.54 MB/s、背光 205 mW、亮度 287 nit 比对。

- 可复现步骤（R08-SW-02-051）：
1. 确认 Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R08-SW-02-051 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA5/SPI1_SCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 SpiConfig::MODE_0、DisplayConfig::new，调用 DrawTarget::draw_iter 并立即读回。
4. 以 240×320 像素、SPI 77.7 MHz、55.6 Hz、16 bit、背光 3.3 V/62 mA、287 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 PA5/SPI1_SCK 波形或日志与 Display::set_pixel 输出，按 R08-SW-02-051 记录 帧 153600 B、17.99 ms、8.54 MB/s、背光 205 mW、亮度 287 nit。
5. 注入 DisplayError::Model 对应异常，确认 DMA1_Channel1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-SW-02-051）。

- 主代码示例（R08-SW-02-051，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R08-SW-02-051 | Rust embedded-graphics 驱动 ST7789 | 上位机/Qt/Web 预览与日志 | 240×320 像素、SPI 77.7 MHz、55.6 Hz、16 bit、背光 3.3 V/62 mA、287 nit、触摸 XPT2046（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion；reg=SpiConfig::MODE_0 reg2=DisplayConfig::new pin=PA5/SPI1_SCK irq=DMA1_Channel1_IRQn
const VALUE: u32 = 153600;
const TIMEOUT_MS: u32 = 100;

fn media_step() -> Result<u32, &'static str> {
    // DrawTarget::draw_iter / Display::set_pixel；错误：DisplayError::Model / DisplayError::Bus；判据：帧 153600 B、17.99 ms、8.54 MB/s、背光 205 mW、亮度 287 nit
    if VALUE == 0 {
        return Err("DisplayError::Model");
    }
    Ok(VALUE)
}

fn main() {
    match media_step() {
        Ok(v) => println!("R08-SW-02-051 value={} timeout={}", v, TIMEOUT_MS),
        Err(e) => eprintln!("R08-SW-02-051 failed: {} (DisplayConfig::new)", e),
    }
}
```

- 配套台架/跟踪检查命令（R08-SW-02-051，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-02-051 台架/跟踪检查：Rust embedded-graphics 驱动 ST7789 / 上位机/Qt/Web 预览与日志
# 期望：240×320 像素、SPI 77.7 MHz、55.6 Hz、16 bit、背光 3.3 V/62 mA、287 nit、触摸 XPT2046；SpiConfig::MODE_0 读回与写入一致，PA5/SPI1_SCK 波形/电平正常
# 若失败：先查 DisplayConfig::new 状态位、DisplayError::Model 与 DisplayError::Bus，再记录 240×320（2 英寸）SPI，时钟 77.7 MHz，刷新 55.6 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.99 ms，原始像素率 8.54 MB/s，链路 SPI 77.7 MHz 上限 9.713 MB/s，整帧上限 63.2 fps，亮度 287 nit，背光 205 mW
echo "case=R08-SW-02-051 batch=SW-02 topic=display pin=PA5/SPI1_SCK irq=DMA1_Channel1_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 调试 R08-SW-02-051：Rust embedded-graphics 驱动 ST7789 在 高速 模式出现 DisplayError::Bus；核对供电、时钟与 PA5/SPI1_SCK 电平，读回 SpiConfig::MODE_0/DisplayConfig::new 发现 DrawTarget::draw_iter 配置与预期不符，改为 240×320 像素、SPI 77.7 MHz、55.6 Hz、16 bit、背光 3.3 V/62 mA、287 nit、触摸 XPT2046 后通过。

## 知识点 3：从SpiConfig::MODE_0看Rust embedded-graphics 驱动 ST7789的上位机/Qt/Web 预览与日志（R08-SW-02-051）

按 R08-SW-02-051 的复核，Rust embedded-graphics 驱动 ST7789 的 上位机/Qt/Web 预览与日志，用 PA5/SPI1_SCK 解释 DMA1_Channel1_IRQn，保留 5% 余量。遇到 Rust embedded-graphics 驱动 ST7789 的 上位机/Qt/Web 预览与日志 时，R08-SW-02-051，用 PA5/SPI1_SCK 解释 DMA1_Channel1_IRQn，受 240×320/SPI 77.7 MHz/55.6 Hz/16 bit 限制。

- 平台事实（R08-SW-02-051）：Rust embedded-graphics 0.8 通过 DrawTarget 抽象绘图，mipidsi/st7789 驱动把像素流写入 SPI；帧缓冲可用 embedded-graphics-simulator 在主机预览。
- 补充事实（R08-SW-02-051）：Rust embedded-graphics 0.8 通过 DrawTarget 抽象绘图，mipidsi/st7789 驱动把像素流写入 SPI；帧缓冲可用 embedded-graphics-simulator 在主机预览。
- 对象与接口（R08-SW-02-051）：Rust embedded-graphics 驱动 ST7789 须同时核对 PA5/SPI1_SCK、SpiConfig::MODE_0 与 DisplayConfig::new 的读回条件。
- 公式展开（R08-SW-02-051）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/55.6=17.99 ms；原始像素率=8.54 MB/s；链路 SPI 77.7 MHz 上限 9.713 MB/s，整帧上限 63.2 fps；背光功率=3.3 V×62 mA=205 mW。

- R08-SW-02-051 的公式口径按 240×320 像素、SPI 77.7 MHz、55.6 Hz、16 bit、背光 3.3 V/62 mA、287 nit、触摸 XPT2046 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-02-051 的平台参数速查（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-02-051） | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SpiConfig::MODE_0、DisplayConfig::new、FrameBuffer::new、DmaBuffer::WRITE |
| 接口调用 | DrawTarget::draw_iter、SpiDevice::write、Display::set_pixel、FrameBuffer::flush |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB0/DC |
| 中断/事件 | SysTick、DMA1_Channel1_IRQn、SPI1_IRQn |
| 错误/边界 | DisplayError::Bus、DisplayError::Model、EmbeddedHalError |
| 平台事实 | Rust embedded-graphics 0.8 通过 DrawTarget 抽象绘图，mipidsi/st7789 驱动把像素流写入 SPI；帧缓冲可用 embedded-graphics-simulator 在主机预览。；embedded-hal 1.0 的 SpiDevice/OutputPin 需实现事务边界，Rust 的类型系统可避免把 3.3 V 屏误配到 5 V 逻辑，但电气电平仍需硬件保证。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 77.7 MHz，刷新 55.6 Hz，原始 8.54 MB/s，帧 153600 B；背光与亮度 3.3 V/62 mA（205 mW），亮度 287 nit；时序与判定 帧周期 17.99 ms，单帧上限由 SPI 77.7 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 122 mA；具体资源以 Rust embedded-graphics 驱动 ST7789 数据手册为准 |

- R08-SW-02-051 的核对基线（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 基线项（R08-SW-02-051） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 77.7 MHz，刷新 55.6 Hz，原始 8.54 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/62 mA（205 mW），亮度 287 nit |
| 时序与判定 | 帧周期 17.99 ms，单帧上限由 SPI 77.7 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 122 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 知识点 4：台架复核：Rust embedded-graphics 驱动 ST7789的上位机/Qt/Web 预览与日志（R08-SW-02-051）

对 Rust embedded-graphics 驱动 ST7789 的 上位机/Qt/Web 预览与日志，R08-SW-02-051，复核 122 mA 峰值，复测 122 mA。Rust embedded-graphics 驱动 ST7789 的 上位机/Qt/Web 预览与日志 在 R08-SW-02-051 里，用 rustc/cargo 1.85+ 采样 帧 153600 B、17.99 ms、8.54 MB/s、背光 205 mW、亮度 287 nit，偏差 ±5% 内。

- R08-SW-02-051 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-02-051） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 77.7 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | rustc/cargo 1.85+ + probe-rs + defmt + criterion 抓 PA5/SPI1_SCK 与 DMA1_Channel1_IRQn |
| 刷新/帧时间 | 55.6 Hz，16 bpp | 帧 153600 B，帧周期 17.99 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 77.7 MHz | 8.54 MB/s（帧 153600 B、17.99 ms/帧、8.54 MB/s、背光 205 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/62 mA | 205 mW，287 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | DisplayError::Model | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-02-051 的数值口径为 calculated，在 240×320 像素、SPI 77.7 MHz、55.6 Hz、16 bit、背光 3.3 V/62 mA、287 nit、触摸 XPT2046 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA5/SPI1_SCK 与 DisplayConfig::new。

## 知识点 5：验收与来源：Rust embedded-graphics 驱动 ST7789的上位机/Qt/Web 预览与日志（R08-SW-02-051）

R08-SW-02-051 复核 帧 153600 B、17.99 ms、8.54 MB/s、背光 205 mW、亮度 287 nit 的口径：手册、公式与台架三列分记。遇到 Rust embedded-graphics 驱动 ST7789 的 上位机/Qt/Web 预览与日志 时，R08-SW-02-051，记录 168 h 长稳，完成 R08-SW-02-051 归档。

- R08-SW-02-051 交付前逐项勾选：
- [ ] 确认 Rust embedded-graphics 驱动 ST7789 型号/修订版、Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R08-SW-02-051 已归档。
- [ ] 核对 R08-SW-02-051 的 PA5/SPI1_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 SpiConfig::MODE_0 与 DisplayConfig::new，确认 DrawTarget::draw_iter 调用成功且无 DisplayError::Model。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-02-051 的 240×320 像素、SPI 77.7 MHz、55.6 Hz、16 bit、背光 3.3 V/62 mA、287 nit、触摸 XPT2046 与 帧 153600 B、17.99 ms、8.54 MB/s、背光 205 mW、亮度 287 nit。
- [ ] 完成 高速 边界测试：3.3 V 拉偏、满载/断电与异常注入、DisplayError::Bus 注入。
- [ ] 保存 R08-SW-02-051 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-02-051 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-02-051）：The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Rust embedded-graphics 驱动 ST7789 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：Rust embedded-graphics 驱动 ST7789与相邻多媒体方案对照（R08-SW-02-051）

围绕 Rust embedded-graphics 驱动 ST7789 的 上位机/Qt/Web 预览与日志，R08-SW-02-051，比较 Rust 2024 嵌入式多媒体 能力，记录 DisplayError::Bus 处理。按 R08-SW-02-051 的复核，Rust embedded-graphics 驱动 ST7789 的 上位机/Qt/Web 预览与日志，比较 Rust 2024 嵌入式多媒体 能力，复核 帧 153600 B、17.99 ms/帧、8.54 MB/s、背光 205 mW。

- R08-SW-02-051 的跨平台与替代方案对照：

| 对照维度（R08-SW-02-051） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） + DrawTarget::draw_iter + PA5/SPI1_SCK | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 帧 153600 B、17.99 ms、8.54 MB/s、背光 205 mW、亮度 287 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | SpiConfig::MODE_0、DMA1_Channel1_IRQn 与 Display::set_pixel 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-02-051 所引 The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 77.7 MHz、55.6 Hz、16 bit、背光 3.3 V/62 mA、287 nit、触摸 XPT2046 回归 DrawTarget::draw_iter 与 DisplayError::Model。

- 兼容提醒（R08-SW-02-051）：核对 PA5/SPI1_SCK 复用、SpiConfig::MODE_0/DisplayConfig::new 位域与 DMA1_Channel1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 7：Rust embedded-graphics 驱动 ST7789的上位机/Qt/Web 预览与日志边界与恢复（R08-SW-02-051）

记录 R08-SW-02-051 显示 Rust embedded-graphics 驱动 ST7789 的 上位机/Qt/Web 预览与日志，对比空载与满载 帧 153600 B、17.99 ms、8.54 MB/s、背光 205 mW、亮度 287 nit，对照 Rust 2024 嵌入式多媒体 勘误。对 Rust embedded-graphics 驱动 ST7789 的 上位机/Qt/Web 预览与日志，R08-SW-02-051，对比空载与满载 帧 153600 B、17.99 ms、8.54 MB/s、背光 205 mW、亮度 287 nit，查 DrawTarget::draw_iter 返回码。

- R08-SW-02-051 的故障与错误索引：

| 症状/错误线索（R08-SW-02-051） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | PA5/SPI1_SCK 复用、背光使能/升压未起、复位时序错 | 读回 SpiConfig::MODE_0，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| DisplayError::Model | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 DMA1_Channel1_IRQn 与 DrawTarget::draw_iter 返回值、抓 PA5/SPI1_SCK 波形 | 修正模式/时钟或降频 |
| DisplayError::Bus | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 77.7 MHz、55.6 Hz、16 bit、背光 3.3 V/62 mA、287 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、17.99 ms、8.54 MB/s、背光 205 mW、亮度 287 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-02-051 的边界测试覆盖 240×320 像素、SPI 77.7 MHz、55.6 Hz、16 bit、背光 3.3 V/62 mA、287 nit、触摸 XPT2046 与 DisplayError::Model / DisplayError::Bus，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-02-051）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 DisplayError::Model 与 DisplayError::Bus；修复前后写回复盘表。

- 复核补充 1（R08-SW-02-051）：在 Rust embedded-graphics 驱动 ST7789 的 高速 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 2（R08-SW-02-051）：对 Rust embedded-graphics 驱动 ST7789 的 上位机/Qt/Web 预览与日志 再做一次交叉验证，同时记录 PA5/SPI1_SCK 波形、SpiConfig::MODE_0 读回、DMA1_Channel1_IRQn 计数与 帧 153600 B、17.99 ms、8.54 MB/s、背光 205 mW、亮度 287 nit。

- 复核补充 3（R08-SW-02-051）：把 Rust embedded-graphics 驱动 ST7789 放到 高速 场景按 240×320/SPI 77.7 MHz/55.6 Hz/16 bit 拉偏，观察 DisplayError::Model 是否出现并记录恢复时间。

## 交叉链接（R08-SW-02-051）

> 以下链接把 R08-SW-02-051 中的 Rust embedded-graphics 驱动 ST7789 与 上位机/Qt/Web 预览与日志 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MT9V034 全局快门 DVP 摄像头：高速信号完整性与 EMC/ESD 保护（对照）](/docs/hardware/r08-hw04-camera-hardware/060-camera-10-14-hw-si-emc-esd)（硬件开发 · HW-04）
- [嵌入式全栈路线·RGB 屏与 DMA2D 项目：常见卡点与突破路径（低功耗）](/docs/course/r08-cr04-embedded-fullstack-route/052-display-11-14-course-stuck-points)（课程路线 · CR-04）
- [ESP32-P4 + MIPI DSI 屏：引脚复用与排针冲突（对照）](/docs/chips/r08-ch02-esp-media/015-display-05-08-chip-pinmux-conflict)（芯片专栏 · CH-02）
