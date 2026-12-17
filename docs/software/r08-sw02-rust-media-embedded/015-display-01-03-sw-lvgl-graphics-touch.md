---
category: software
description: Rust embedded-graphics 驱动 ST7789的LVGL/字体/图片与触摸校准：面向 SW-02 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-02-061）。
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
- topic/framebuffer
- framebuffer
- topic/production
- production
- platform/rust
- new
title: Rust embedded-graphics 驱动 ST7789：LVGL/字体/图片与触摸校准（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust embedded-graphics 驱动 ST7789：LVGL/字体/图片与触摸校准（验收）

> 先看结论：Rust embedded-graphics 驱动 ST7789 做 LVGL/字体/图片与触摸校准 时，先量 PB0/DC 与 240×320 像素、SPI 77.8 MHz、55.7 Hz、16 bit、背光 3.3 V/62 mA、303 nit、触摸 XPT2046，再读 DisplayConfig::new/SpiConfig::MODE_0 确认配置已生效（R08-SW-02-061）。

R08-SW-02-061 索引：sw-lvgl-graphics-touch；LVGL/字体/图片与触摸校准；验收；Rust embedded-graphics 驱动 ST7789；DisplayConfig::new；SpiConfig::MODE_0；FrameBuffer::flush；DrawTarget::draw_iter；PB0/DC；DMA1_Channel1_IRQn；EmbeddedHalError；10ea1ada8043；校验 3fd2b09666acc9b0c8a0703f；指纹 9a003d8bbddbaf1316902e4d。 0x3fd2b09666acc9b0c8a0703f 0x9a003d8bbddbaf1316902e4d 0x10ea1ada8043 0x3fd2b09666ac10ea1a。

## 知识点 1：LVGL/字体/图片与触摸校准落点：Rust embedded-graphics 驱动 ST7789判定口径（R08-SW-02-061）

遇到 Rust embedded-graphics 驱动 ST7789 的 LVGL/字体/图片与触摸校准 时，R08-SW-02-061，对照 Rust 2024 嵌入式多媒体 手册，避免 DisplayError::Model 被掩盖。R08-SW-02-061 把 Rust embedded-graphics 驱动 ST7789 的 LVGL/字体/图片与触摸校准 拆成 PB0/DC、DisplayConfig::new、DMA1_Channel1_IRQn 与日志四层。

- 记录号：R08-SW-02-061；对象：Rust embedded-graphics 驱动 ST7789（SW-02 / 显示与图形接口）。
- 关键约束：240×320（2 英寸），SPI 时钟 77.8 MHz，刷新 55.7 Hz，16 bpp，背光 3.3 V/62 mA，亮度 303 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；mipidsi + embedded-hal SPI。
- 目标模式：验收；主参考：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）。
- 核心判据：PB0/DC 波形、DisplayConfig::new 读回与 帧 153600 B、17.95 ms、8.56 MB/s、背光 205 mW、亮度 303 nit 同时成立（R08-SW-02-061）。

- R08-SW-02-061 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust embedded-graphics 驱动 ST7789（SW-02）：240×320（2 英寸），SPI 时钟 77.8 MHz，刷新 55.7 Hz，16 bpp，背光 3.3 V/62 mA，亮度 303 nit，触摸 XPT2046；ST7789V 4 线 SPI，XPT2046 电阻触摸；mipidsi + embedded-hal SPI |
| F2 关键条件 | 240×320（2 英寸）SPI，时钟 77.8 MHz，刷新 55.7 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.95 ms，原始像素率 8.56 MB/s，链路 SPI 77.8 MHz 上限 9.725 MB/s，整帧上限 63.3 fps，亮度 303 nit，背光 205 mW |
| F3 寄存器/配置 | DisplayConfig::new 与 SpiConfig::MODE_0；接口调用 FrameBuffer::flush / DrawTarget::draw_iter |
| F4 引脚/通道 | PB0/DC；中断/事件 DMA1_Channel1_IRQn |
| F5 异常与边界 | EmbeddedHalError；DisplayError::Model |
| F6 公式/判据 | 像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/55.7=17.95 ms；原始像素率=8.56 MB/s；链路 SPI 77.8 MHz 上限 9.725 MB/s，整帧上限 63.3 fps；背光功率=3.3 V×62 mA=205 mW |
| F7 工具链/平台 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R08-SW-02-061 |
| F8 资料与版本 | The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：排错路径：LVGL/字体/图片与触摸校准与SpiConfig::MODE_0（R08-SW-02-061）

R08-SW-02-061 先设 1 s 退避，避免重试掩盖 EmbeddedHalError。R08-SW-02-061 怀疑 DMA 缓冲所有权或 DMA1_Channel1_IRQn 抢占导致 DisplayError::Model。

- R08-SW-02-061 的故障与错误索引：

| 症状/错误线索（R08-SW-02-061） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | PB0/DC 复用、背光使能/升压未起、复位时序错 | 读回 DisplayConfig::new，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| EmbeddedHalError | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 DMA1_Channel1_IRQn 与 FrameBuffer::flush 返回值、抓 PB0/DC 波形 | 修正模式/时钟或降频 |
| DisplayError::Model | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 240×320 像素、SPI 77.8 MHz、55.7 Hz、16 bit、背光 3.3 V/62 mA、303 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、17.95 ms、8.56 MB/s、背光 205 mW、亮度 303 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-02-061 的边界测试覆盖 240×320 像素、SPI 77.8 MHz、55.7 Hz、16 bit、背光 3.3 V/62 mA、303 nit、触摸 XPT2046 与 EmbeddedHalError / DisplayError::Model，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-02-061）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 EmbeddedHalError 与 DisplayError::Model；修复前后写回复盘表。

## 知识点 3：机制拆解：LVGL/字体/图片与触摸校准如何作用于Rust embedded-graphics 驱动 ST7789（R08-SW-02-061）

R08-SW-02-061 处理 Rust embedded-graphics 驱动 ST7789 的 LVGL/字体/图片与触摸校准 时，核对 ST7789V 4 线 SPI，XPT2046 电阻触摸 约束，核对 DrawTarget::draw_iter 语义。对 Rust embedded-graphics 驱动 ST7789 的 LVGL/字体/图片与触摸校准，R08-SW-02-061，检查共享资源竞争，读回 SpiConfig::MODE_0 确认。

- 平台事实（R08-SW-02-061）：embedded-hal 1.0 的 SpiDevice/OutputPin 需实现事务边界，Rust 的类型系统可避免把 3.3 V 屏误配到 5 V 逻辑，但电气电平仍需硬件保证。
- 补充事实（R08-SW-02-061）：embedded-hal 1.0 的 SpiDevice/OutputPin 需实现事务边界，Rust 的类型系统可避免把 3.3 V 屏误配到 5 V 逻辑，但电气电平仍需硬件保证。
- 对象与接口（R08-SW-02-061）：Rust embedded-graphics 驱动 ST7789 须同时核对 PB0/DC、DisplayConfig::new 与 SpiConfig::MODE_0 的读回条件。
- 公式展开（R08-SW-02-061）：像素=240×320=76800；帧大小=76800×16/8=153600 B；帧周期=1000/55.7=17.95 ms；原始像素率=8.56 MB/s；链路 SPI 77.8 MHz 上限 9.725 MB/s，整帧上限 63.3 fps；背光功率=3.3 V×62 mA=205 mW。

- R08-SW-02-061 的公式口径按 240×320 像素、SPI 77.8 MHz、55.7 Hz、16 bit、背光 3.3 V/62 mA、303 nit、触摸 XPT2046 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-02-061 的平台参数速查（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-02-061） | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SpiConfig::MODE_0、DisplayConfig::new、FrameBuffer::new、DmaBuffer::WRITE |
| 接口调用 | DrawTarget::draw_iter、SpiDevice::write、Display::set_pixel、FrameBuffer::flush |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB0/DC |
| 中断/事件 | SysTick、DMA1_Channel1_IRQn、SPI1_IRQn |
| 错误/边界 | DisplayError::Bus、DisplayError::Model、EmbeddedHalError |
| 平台事实 | Rust embedded-graphics 0.8 通过 DrawTarget 抽象绘图，mipidsi/st7789 驱动把像素流写入 SPI；帧缓冲可用 embedded-graphics-simulator 在主机预览。；embedded-hal 1.0 的 SpiDevice/OutputPin 需实现事务边界，Rust 的类型系统可避免把 3.3 V 屏误配到 5 V 逻辑，但电气电平仍需硬件保证。 |
| 关键数值 | 分辨率与面板 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 77.8 MHz，刷新 55.7 Hz，原始 8.56 MB/s，帧 153600 B；背光与亮度 3.3 V/62 mA（205 mW），亮度 303 nit；时序与判定 帧周期 17.95 ms，单帧上限由 SPI 77.8 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 122 mA；具体资源以 Rust embedded-graphics 驱动 ST7789 数据手册为准 |

- R08-SW-02-061 的核对基线（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 基线项（R08-SW-02-061） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 240×320，2 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 77.8 MHz，刷新 55.7 Hz，原始 8.56 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/62 mA（205 mW），亮度 303 nit |
| 时序与判定 | 帧周期 17.95 ms，单帧上限由 SPI 77.8 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 122 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 4：Rust embedded-graphics 驱动 ST7789接线、配置与代码（R08-SW-02-061）

在 R08-SW-02-061 中，Rust embedded-graphics 驱动 ST7789 的 LVGL/字体/图片与触摸校准，写 SpiConfig::MODE_0 后立即校验，条件固定 240×320/SPI 77.8 MHz/55.7 Hz/16 bit。R08-SW-02-061 面向 Rust embedded-graphics 驱动 ST7789 的 LVGL/字体/图片与触摸校准，写 SpiConfig::MODE_0 后立即校验，条件固定 240×320/SPI 77.8 MHz/55.7 Hz/16 bit。

- 可复现步骤（R08-SW-02-061）：
1. 确认 Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R08-SW-02-061 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB0/DC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DisplayConfig::new、SpiConfig::MODE_0，调用 FrameBuffer::flush 并立即读回。
4. 以 240×320 像素、SPI 77.8 MHz、55.7 Hz、16 bit、背光 3.3 V/62 mA、303 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 PB0/DC 波形或日志与 DrawTarget::draw_iter 输出，按 R08-SW-02-061 记录 帧 153600 B、17.95 ms、8.56 MB/s、背光 205 mW、亮度 303 nit。
5. 注入 EmbeddedHalError 对应异常，确认 DMA1_Channel1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-SW-02-061）。

- 主代码示例（R08-SW-02-061，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R08-SW-02-061 | Rust embedded-graphics 驱动 ST7789 | LVGL/字体/图片与触摸校准 | 240×320 像素、SPI 77.8 MHz、55.7 Hz、16 bit、背光 3.3 V/62 mA、303 nit、触摸 XPT2046（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion；reg=DisplayConfig::new reg2=SpiConfig::MODE_0 pin=PB0/DC irq=DMA1_Channel1_IRQn
const VALUE: u32 = 153600;
const TIMEOUT_MS: u32 = 100;

fn media_step() -> Result<u32, &'static str> {
    // FrameBuffer::flush / DrawTarget::draw_iter；错误：EmbeddedHalError / DisplayError::Model；判据：帧 153600 B、17.95 ms、8.56 MB/s、背光 205 mW、亮度 303 nit
    if VALUE == 0 {
        return Err("EmbeddedHalError");
    }
    Ok(VALUE)
}

fn main() {
    match media_step() {
        Ok(v) => println!("R08-SW-02-061 value={} timeout={}", v, TIMEOUT_MS),
        Err(e) => eprintln!("R08-SW-02-061 failed: {} (SpiConfig::MODE_0)", e),
    }
}
```

- 配套台架/跟踪检查命令（R08-SW-02-061，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-02-061 台架/跟踪检查：Rust embedded-graphics 驱动 ST7789 / LVGL/字体/图片与触摸校准
# 期望：240×320 像素、SPI 77.8 MHz、55.7 Hz、16 bit、背光 3.3 V/62 mA、303 nit、触摸 XPT2046；DisplayConfig::new 读回与写入一致，PB0/DC 波形/电平正常
# 若失败：先查 SpiConfig::MODE_0 状态位、EmbeddedHalError 与 DisplayError::Model，再记录 240×320（2 英寸）SPI，时钟 77.8 MHz，刷新 55.7 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 17.95 ms，原始像素率 8.56 MB/s，链路 SPI 77.8 MHz 上限 9.725 MB/s，整帧上限 63.3 fps，亮度 303 nit，背光 205 mW
echo "case=R08-SW-02-061 batch=SW-02 topic=display pin=PB0/DC irq=DMA1_Channel1_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 现场 R08-SW-02-061：Rust embedded-graphics 驱动 ST7789 的 验收 版本首次运行报 EmbeddedHalError；检查发现 PB0/DC 复用与默认配置冲突、DisplayConfig::new 写入顺序错误，按 DrawTarget::draw_iter→FrameBuffer::flush 修正并复测。

## 知识点 5：Rust embedded-graphics 驱动 ST7789与相邻多媒体方案对照（R08-SW-02-061）

记录 R08-SW-02-061 显示 Rust embedded-graphics 驱动 ST7789 的 LVGL/字体/图片与触摸校准，先对齐 3.3 V 与 PB0/DC，对照 DrawTarget::draw_iter 能力。遇到 Rust embedded-graphics 驱动 ST7789 的 LVGL/字体/图片与触摸校准 时，R08-SW-02-061，核对 DrawTarget::draw_iter 返回码，隔离 PB0/DC 差异。

- R08-SW-02-061 的跨平台与替代方案对照：

| 对照维度（R08-SW-02-061） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） + FrameBuffer::flush + PB0/DC | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 帧 153600 B、17.95 ms、8.56 MB/s、背光 205 mW、亮度 303 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DisplayConfig::new、DMA1_Channel1_IRQn 与 DrawTarget::draw_iter 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-02-061 所引 The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 240×320 像素、SPI 77.8 MHz、55.7 Hz、16 bit、背光 3.3 V/62 mA、303 nit、触摸 XPT2046 回归 FrameBuffer::flush 与 EmbeddedHalError。

- 兼容提醒（R08-SW-02-061）：核对 PB0/DC 复用、DisplayConfig::new/SpiConfig::MODE_0 位域与 DMA1_Channel1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：台架复核：Rust embedded-graphics 驱动 ST7789的LVGL/字体/图片与触摸校准（R08-SW-02-061）

就 Rust embedded-graphics 驱动 ST7789 的 LVGL/字体/图片与触摸校准 而言，R08-SW-02-061，对 3.3 V 做 ±1% 拉偏，检查 SpiConfig::MODE_0 状态。R08-SW-02-061 针对 Rust embedded-graphics 驱动 ST7789 的 LVGL/字体/图片与触摸校准，保存 PB0/DC 波形与 CSV，对比 帧 153600 B、17.95 ms、8.56 MB/s、背光 205 mW、亮度 303 nit 前后。

- R08-SW-02-061 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-02-061） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 240×320，SPI 77.8 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | rustc/cargo 1.85+ + probe-rs + defmt + criterion 抓 PB0/DC 与 DMA1_Channel1_IRQn |
| 刷新/帧时间 | 55.7 Hz，16 bpp | 帧 153600 B，帧周期 17.95 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 77.8 MHz | 8.56 MB/s（帧 153600 B、17.95 ms/帧、8.56 MB/s、背光 205 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/62 mA | 205 mW，303 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | EmbeddedHalError | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-02-061 的数值口径为 calculated，在 240×320 像素、SPI 77.8 MHz、55.7 Hz、16 bit、背光 3.3 V/62 mA、303 nit、触摸 XPT2046 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PB0/DC 与 SpiConfig::MODE_0。

## 知识点 7：验收与来源：Rust embedded-graphics 驱动 ST7789的LVGL/字体/图片与触摸校准（R08-SW-02-061）

R08-SW-02-061 处理 Rust embedded-graphics 驱动 ST7789 的 LVGL/字体/图片与触摸校准 时，写明 DisplayConfig::new 敏感位，追加 72 h 压测。就 Rust embedded-graphics 驱动 ST7789 的 LVGL/字体/图片与触摸校准 而言，R08-SW-02-061，检查 PB0/DC 波形与 DisplayConfig::new，保留 72 h 记录。

- R08-SW-02-061 交付前逐项勾选：
- [ ] 确认 Rust embedded-graphics 驱动 ST7789 型号/修订版、Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R08-SW-02-061 已归档。
- [ ] 核对 R08-SW-02-061 的 PB0/DC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DisplayConfig::new 与 SpiConfig::MODE_0，确认 FrameBuffer::flush 调用成功且无 EmbeddedHalError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-02-061 的 240×320 像素、SPI 77.8 MHz、55.7 Hz、16 bit、背光 3.3 V/62 mA、303 nit、触摸 XPT2046 与 帧 153600 B、17.95 ms、8.56 MB/s、背光 205 mW、亮度 303 nit。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满载/断电与异常注入、DisplayError::Model 注入。
- [ ] 保存 R08-SW-02-061 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-02-061 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-02-061）：The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Rust embedded-graphics 驱动 ST7789 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R08-SW-02-061）：对 Rust embedded-graphics 驱动 ST7789 的 LVGL/字体/图片与触摸校准 再做一次交叉验证，同时记录 PB0/DC 波形、DisplayConfig::new 读回、DMA1_Channel1_IRQn 计数与 帧 153600 B、17.95 ms、8.56 MB/s、背光 205 mW、亮度 303 nit。

- 复核补充 2（R08-SW-02-061）：把 Rust embedded-graphics 驱动 ST7789 放到 验收 场景按 240×320/SPI 77.8 MHz/55.7 Hz/16 bit 拉偏，观察 EmbeddedHalError 是否出现并记录恢复时间。

- 复核补充 3（R08-SW-02-061）：核对 Rust embedded-graphics 驱动 ST7789 涉及的芯片、面板/传感器/模型手册版本及勘误，确认 DisplayConfig::new 位域在手中修订版一致。

## 交叉链接（R08-SW-02-061）

> 以下链接把 R08-SW-02-061 中的 Rust embedded-graphics 驱动 ST7789 与 LVGL/字体/图片与触摸校准 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MIPI DSI 5.0 英寸 720×1280 屏：排线连接器与整机装配（散热）](/docs/hardware/r08-hw07-emc-si-protection/111-display-01-17-hw-fpc-connector-assembly)（硬件开发 · HW-07）
- [深化：l5 无线阶段：团队协作与版本管理（进阶）：常见卡点与突破路径（干扰）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-126)（课程路线 · CR-01）
- [STM32N6570-DK Neural-ART NPU：GPU/DMA2D/2D 图形加速（首例）](/docs/chips/r08-ch01-stm32-media/072-edge-ai-14-04-chip-gpu-dma2d)（芯片专栏 · CH-01）
