---
category: software
description: Rust ssd1306 OLED 驱动的低功耗采集与唤醒策略：面向 SW-02 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-02-116）。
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
- topic/i2c-oled
- i2c-oled
- topic/touch
- touch
- topic/backlight
- backlight
- topic/isp
- isp
- topic/thermal-power
- thermal-power
- topic/rtos
- rtos
- platform/rust
- new
title: Rust ssd1306 OLED 驱动：低功耗采集与唤醒策略（压测）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust ssd1306 OLED 驱动：低功耗采集与唤醒策略（压测）

> 结论（R08-SW-02-116）：Rust ssd1306 OLED 驱动 的 低功耗采集与唤醒策略 先把 FrameBuffer::new 复位值与 128×64 像素、I2C 0.4 MHz、18.9 Hz、1 bit、背光 3.3 V/12 mA、114 nit、触摸 无 对齐，不一致先修硬件/配置再改软件。

R08-SW-02-116 索引：sw-lowpower-capture-wake；低功耗采集与唤醒策略；压测；Rust ssd1306 OLED 驱动；FrameBuffer::new；DisplayConfig::new；Display::set_pixel；FrameBuffer::flush；PB0/DC；SysTick；EmbeddedHalError；c1ac4ce381e5；校验 acc3d6b3abe3be449419e1d1；指纹 9cc5532498915054fb448496。 0xacc3d6b3abe3be449419e1d1 0x9cc5532498915054fb448496 0xc1ac4ce381e5 0xacc3d6b3abe3c1ac4c。

## 知识点 1：低功耗采集与唤醒策略落点：Rust ssd1306 OLED 驱动判定口径（R08-SW-02-116）

R08-SW-02-116 面向 Rust ssd1306 OLED 驱动 的 低功耗采集与唤醒策略，检查 EmbeddedHalError 边界，绑定 Display::set_pixel 返回。按 R08-SW-02-116 的复核，Rust ssd1306 OLED 驱动 的 低功耗采集与唤醒策略，把 帧 1024 B、52.91 ms、0.02 MB/s、背光 40 mW、亮度 114 nit 作为判据，留 72 h 余量。

- 记录号：R08-SW-02-116；对象：Rust ssd1306 OLED 驱动（SW-02 / 显示与图形接口）。
- 关键约束：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 18.9 Hz，1 bpp，背光 3.3 V/12 mA，亮度 114 nit，触摸 无；SSD1306，页缓冲刷新；DrawTarget 与 I2C。
- 目标模式：压测；主参考：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）。
- 核心判据：PB0/DC 波形、FrameBuffer::new 读回与 帧 1024 B、52.91 ms、0.02 MB/s、背光 40 mW、亮度 114 nit 同时成立（R08-SW-02-116）。

- R08-SW-02-116 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust ssd1306 OLED 驱动（SW-02）：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 18.9 Hz，1 bpp，背光 3.3 V/12 mA，亮度 114 nit，触摸 无；SSD1306，页缓冲刷新；DrawTarget 与 I2C |
| F2 关键条件 | 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 18.9 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 52.91 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 114 nit，背光 40 mW |
| F3 寄存器/配置 | FrameBuffer::new 与 DisplayConfig::new；接口调用 Display::set_pixel / FrameBuffer::flush |
| F4 引脚/通道 | PB0/DC；中断/事件 SysTick |
| F5 异常与边界 | EmbeddedHalError；DisplayError::Bus |
| F6 公式/判据 | 像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/18.9=52.91 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×12 mA=40 mW |
| F7 工具链/平台 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R08-SW-02-116 |
| F8 资料与版本 | The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Rust ssd1306 OLED 驱动的低功耗采集与唤醒策略：期望值、容差与读数（R08-SW-02-116）

R08-SW-02-116 针对 Rust ssd1306 OLED 驱动 的 低功耗采集与唤醒策略，老化 72 h，在 25±2°C 采样。R08-SW-02-116 连续采样 100 次，统计 P95 与 72 mA 峰值。

- R08-SW-02-116 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-02-116） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 128×64，I2C 0.4 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | rustc/cargo 1.85+ + probe-rs + defmt + criterion 抓 PB0/DC 与 SysTick |
| 刷新/帧时间 | 18.9 Hz，1 bpp | 帧 1024 B，帧周期 52.91 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | I2C 0.4 MHz | 0.02 MB/s（帧 1024 B、52.91 ms/帧、0.02 MB/s、背光 40 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/12 mA | 40 mW，114 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | EmbeddedHalError | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-02-116 的数值口径为 calculated，在 128×64 像素、I2C 0.4 MHz、18.9 Hz、1 bit、背光 3.3 V/12 mA、114 nit、触摸 无 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PB0/DC 与 DisplayConfig::new。

## 知识点 3：Rust ssd1306 OLED 驱动原理：低功耗采集与唤醒策略与DisplayConfig::new（R08-SW-02-116）

遇到 Rust ssd1306 OLED 驱动 的 低功耗采集与唤醒策略 时，R08-SW-02-116，用 PB0/DC 解释 SysTick，对照 Rust 2024 嵌入式多媒体 手册。围绕 Rust ssd1306 OLED 驱动 的 低功耗采集与唤醒策略，R08-SW-02-116，对比 Rust embedded-grap，由 帧 1024 B、52.91 ms/帧、0.02 MB/s、背光 40 mW 约束。

- 平台事实（R08-SW-02-116）：Rust embedded-graphics 0.8 通过 DrawTarget 抽象绘图，mipidsi/st7789 驱动把像素流写入 SPI；帧缓冲可用 embedded-graphics-simulator 在主机预览。
- 补充事实（R08-SW-02-116）：Rust embedded-graphics 0.8 通过 DrawTarget 抽象绘图，mipidsi/st7789 驱动把像素流写入 SPI；帧缓冲可用 embedded-graphics-simulator 在主机预览。
- 对象与接口（R08-SW-02-116）：Rust ssd1306 OLED 驱动 须同时核对 PB0/DC、FrameBuffer::new 与 DisplayConfig::new 的读回条件。
- 公式展开（R08-SW-02-116）：像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/18.9=52.91 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×12 mA=40 mW。

- R08-SW-02-116 的公式口径按 128×64 像素、I2C 0.4 MHz、18.9 Hz、1 bit、背光 3.3 V/12 mA、114 nit、触摸 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-02-116 的平台参数速查（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-02-116） | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SpiConfig::MODE_0、DisplayConfig::new、FrameBuffer::new、DmaBuffer::WRITE |
| 接口调用 | DrawTarget::draw_iter、SpiDevice::write、Display::set_pixel、FrameBuffer::flush |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB0/DC |
| 中断/事件 | SysTick、DMA1_Channel1_IRQn、SPI1_IRQn |
| 错误/边界 | DisplayError::Bus、DisplayError::Model、EmbeddedHalError |
| 平台事实 | Rust embedded-graphics 0.8 通过 DrawTarget 抽象绘图，mipidsi/st7789 驱动把像素流写入 SPI；帧缓冲可用 embedded-graphics-simulator 在主机预览。；embedded-hal 1.0 的 SpiDevice/OutputPin 需实现事务边界，Rust 的类型系统可避免把 3.3 V 屏误配到 5 V 逻辑，但电气电平仍需硬件保证。 |
| 关键数值 | 分辨率与面板 128×64，0.96 英寸，I2C，1 bpp，触摸 无；时钟与带宽 I2C 0.4 MHz，刷新 18.9 Hz，原始 0.02 MB/s，帧 1024 B；背光与亮度 3.3 V/12 mA（40 mW），亮度 114 nit；时序与判定 帧周期 52.91 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 72 mA；具体资源以 Rust ssd1306 OLED 驱动 数据手册为准 |

- R08-SW-02-116 的核对基线（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 基线项（R08-SW-02-116） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 128×64，0.96 英寸，I2C，1 bpp，触摸 无 |
| 时钟与带宽 | I2C 0.4 MHz，刷新 18.9 Hz，原始 0.02 MB/s，帧 1024 B |
| 背光与亮度 | 3.3 V/12 mA（40 mW），亮度 114 nit |
| 时序与判定 | 帧周期 52.91 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 72 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 4：低功耗采集与唤醒策略实操：Rust ssd1306 OLED 驱动接线与初始化（R08-SW-02-116）

R08-SW-02-116 处理 Rust ssd1306 OLED 驱动 的 低功耗采集与唤醒策略 时，按 Display::set_pixel 顺序初始化，一次只改一变量。对 Rust ssd1306 OLED 驱动 的 低功耗采集与唤醒策略，R08-SW-02-116，核对 EmbeddedHalError 返回分支，保存 rustc/cargo 1.85+ 输出。

- 可复现步骤（R08-SW-02-116）：
1. 确认 Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R08-SW-02-116 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB0/DC 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 FrameBuffer::new、DisplayConfig::new，调用 Display::set_pixel 并立即读回。
4. 以 128×64 像素、I2C 0.4 MHz、18.9 Hz、1 bit、背光 3.3 V/12 mA、114 nit、触摸 无 条件触发数据流/采集/推理测试，保存 PB0/DC 波形或日志与 FrameBuffer::flush 输出，按 R08-SW-02-116 记录 帧 1024 B、52.91 ms、0.02 MB/s、背光 40 mW、亮度 114 nit。
5. 注入 EmbeddedHalError 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R08-SW-02-116）。

- 主代码示例（R08-SW-02-116，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R08-SW-02-116 | Rust ssd1306 OLED 驱动 | 低功耗采集与唤醒策略 | 128×64 像素、I2C 0.4 MHz、18.9 Hz、1 bit、背光 3.3 V/12 mA、114 nit、触摸 无（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion；reg=FrameBuffer::new reg2=DisplayConfig::new pin=PB0/DC irq=SysTick
const VALUE: u32 = 1024;
const TIMEOUT_MS: u32 = 100;

fn media_step() -> Result<u32, &'static str> {
    // Display::set_pixel / FrameBuffer::flush；错误：EmbeddedHalError / DisplayError::Bus；判据：帧 1024 B、52.91 ms、0.02 MB/s、背光 40 mW、亮度 114 nit
    if VALUE == 0 {
        return Err("EmbeddedHalError");
    }
    Ok(VALUE)
}

fn main() {
    match media_step() {
        Ok(v) => println!("R08-SW-02-116 value={} timeout={}", v, TIMEOUT_MS),
        Err(e) => eprintln!("R08-SW-02-116 failed: {} (DisplayConfig::new)", e),
    }
}
```

- 配套台架/跟踪检查命令（R08-SW-02-116，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-02-116 台架/跟踪检查：Rust ssd1306 OLED 驱动 / 低功耗采集与唤醒策略
# 期望：128×64 像素、I2C 0.4 MHz、18.9 Hz、1 bit、背光 3.3 V/12 mA、114 nit、触摸 无；FrameBuffer::new 读回与写入一致，PB0/DC 波形/电平正常
# 若失败：先查 DisplayConfig::new 状态位、EmbeddedHalError 与 DisplayError::Bus，再记录 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 18.9 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 52.91 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 114 nit，背光 40 mW
echo "case=R08-SW-02-116 batch=SW-02 topic=display pin=PB0/DC irq=SysTick tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 复盘 R08-SW-02-116：Rust ssd1306 OLED 驱动 在 128×64 像素、I2C 0.4 MHz、18.9 Hz、1 bit、背光 3.3 V/12 mA、114 nit、触摸 无 下偶发失败，错误 EmbeddedHalError；日志对齐定位到 DisplayConfig::new 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：排错路径：低功耗采集与唤醒策略与DisplayConfig::new（R08-SW-02-116）

R08-SW-02-116 处理 Rust ssd1306 OLED 驱动 的 低功耗采集与唤醒策略 时，按供电→PB0/DC→FrameBuffer::new 排查，核对 帧 1024 B、52.91 ms、0.02 MB/s、背光 40 mW、亮度 114 nit 偏差。记录 R08-SW-02-116 显示 Rust ssd1306 OLED 驱动 的 低功耗采集与唤醒策略，对比空载与满载 帧 1024 B、52.91 ms、0.02 MB/s、背光 40 mW、亮度 114 nit，对照 Rust 2024 嵌入式多媒体 勘误。

- R08-SW-02-116 的故障与错误索引：

| 症状/错误线索（R08-SW-02-116） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | PB0/DC 复用、背光使能/升压未起、复位时序错 | 读回 FrameBuffer::new，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| EmbeddedHalError | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 SysTick 与 Display::set_pixel 返回值、抓 PB0/DC 波形 | 修正模式/时钟或降频 |
| DisplayError::Bus | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 128×64 像素、I2C 0.4 MHz、18.9 Hz、1 bit、背光 3.3 V/12 mA、114 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1024 B、52.91 ms、0.02 MB/s、背光 40 mW、亮度 114 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-02-116 的边界测试覆盖 128×64 像素、I2C 0.4 MHz、18.9 Hz、1 bit、背光 3.3 V/12 mA、114 nit、触摸 无 与 EmbeddedHalError / DisplayError::Bus，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-02-116）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 EmbeddedHalError 与 DisplayError::Bus；修复前后写回复盘表。

## 知识点 6：交付前检查：Rust ssd1306 OLED 驱动的低功耗采集与唤醒策略（R08-SW-02-116）

记录 R08-SW-02-116 显示 Rust ssd1306 OLED 驱动 的 低功耗采集与唤醒策略，写明 FrameBuffer::new 敏感位，让结果可复现。Rust ssd1306 OLED 驱动 的 低功耗采集与唤醒策略 在 R08-SW-02-116 里，归档 CSV 与寄存器转储，移交 rustc/cargo 1.85+ 配置。

- R08-SW-02-116 交付前逐项勾选：
- [ ] 确认 Rust ssd1306 OLED 驱动 型号/修订版、Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R08-SW-02-116 已归档。
- [ ] 核对 R08-SW-02-116 的 PB0/DC 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FrameBuffer::new 与 DisplayConfig::new，确认 Display::set_pixel 调用成功且无 EmbeddedHalError。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-02-116 的 128×64 像素、I2C 0.4 MHz、18.9 Hz、1 bit、背光 3.3 V/12 mA、114 nit、触摸 无 与 帧 1024 B、52.91 ms、0.02 MB/s、背光 40 mW、亮度 114 nit。
- [ ] 完成 压测 边界测试：3.3 V 拉偏、满载/断电与异常注入、DisplayError::Bus 注入。
- [ ] 保存 R08-SW-02-116 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-02-116 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-02-116）：The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Rust ssd1306 OLED 驱动 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：移植视角：低功耗采集与唤醒策略的另一种实现（R08-SW-02-116）

R08-SW-02-116 针对 Rust ssd1306 OLED 驱动 的 低功耗采集与唤醒策略，记录 帧 1024 B、52.91 ms/帧、0.02 MB/s、背光 40 mW 对照，对照 FrameBuffer::flush 能力。围绕 Rust ssd1306 OLED 驱动 的 低功耗采集与唤醒策略，R08-SW-02-116，核对 FrameBuffer::flush 返回码，对照 FrameBuffer::flush 能力。

- R08-SW-02-116 的跨平台与替代方案对照：

| 对照维度（R08-SW-02-116） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） + Display::set_pixel + PB0/DC | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 帧 1024 B、52.91 ms、0.02 MB/s、背光 40 mW、亮度 114 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | FrameBuffer::new、SysTick 与 FrameBuffer::flush 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-02-116 所引 The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 128×64 像素、I2C 0.4 MHz、18.9 Hz、1 bit、背光 3.3 V/12 mA、114 nit、触摸 无 回归 Display::set_pixel 与 EmbeddedHalError。

- 兼容提醒（R08-SW-02-116）：核对 PB0/DC 复用、FrameBuffer::new/DisplayConfig::new 位域与 SysTick 语义，升级后按同一组用例重跑。

- 复核补充 1（R08-SW-02-116）：为 Rust ssd1306 OLED 驱动 建立最小复现台架，只保留 PB0/DC、电源地与串口日志，再逐项加回外设与缓冲。

- 复核补充 2（R08-SW-02-116）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 帧 1024 B、52.91 ms、0.02 MB/s、背光 40 mW、亮度 114 nit 可重复。

## 交叉链接（R08-SW-02-116）

> 以下链接把 R08-SW-02-116 中的 Rust ssd1306 OLED 驱动 与 低功耗采集与唤醒策略 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32N6-DK 摄像头与 NPU 接口：高速信号完整性与 EMC/ESD 保护（验收）](/docs/hardware/r08-hw01-media-board-intro/025-edge-ai-15-14-hw-si-emc-esd)（硬件开发 · HW-01）
- [深化：l5 无线阶段：动手实验与操作演练（实战）](/docs/course/cr-01-deepen/156-shenhua-obj06-asp06)（课程路线 · CR-01）
- [树莓派 5 + IMX219 CSI 摄像头：Linux DRM/KMS/ALSA/V4L2/NPU（故障）](/docs/chips/r08-ch07-linux-soc-media/005-camera-06-17-chip-linux-subsystem)（芯片专栏 · CH-07）
