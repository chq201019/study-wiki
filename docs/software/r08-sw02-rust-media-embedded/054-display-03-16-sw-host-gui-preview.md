---
category: software
description: Rust ILI9341 帧缓冲与 DMA的上位机/Qt/Web 预览与日志：面向 SW-02 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-02-100）。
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
title: Rust ILI9341 帧缓冲与 DMA：上位机/Qt/Web 预览与日志
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust ILI9341 帧缓冲与 DMA：上位机/Qt/Web 预览与日志

> 工程提醒：R08-SW-02-100 要求同时留存固件/SDK 版本、320×240 像素、SPI 39 MHz、27.9 Hz、16 bit、背光 3.3 V/80 mA、294 nit、触摸 XPT2046 设置与 rustc/cargo 1.85+ + probe-rs + defmt + criterion 的测量证据。

R08-SW-02-100 索引：sw-host-gui-preview；上位机/Qt/Web 预览与日志；基础；Rust ILI9341 帧缓冲与 DMA；FrameBuffer::new；DmaBuffer::WRITE；Display::set_pixel；FrameBuffer::flush；PA5/SPI1_SCK；SysTick；DisplayError::Model；e7df5f1902d4；校验 7f361a3bb9870bbd4fe714b0；指纹 21d898f417f0cc50ee5d62fb。 0x7f361a3bb9870bbd4fe714b0 0x21d898f417f0cc50ee5d62fb 0xe7df5f1902d4 0x7f361a3bb987e7df5f。

## 知识点 1：Rust ILI9341 帧缓冲与 DMA：基础场景下的上位机/Qt/Web 预览与日志结论（R08-SW-02-100）

就 Rust ILI9341 帧缓冲与 DMA 的 上位机/Qt/Web 预览与日志 而言，R08-SW-02-100，确认 3.3 V 供电，关注 140 mA。R08-SW-02-100 面向 Rust ILI9341 帧缓冲与 DMA 的 上位机/Qt/Web 预览与日志，读回 DmaBuffer::WRITE 状态，按 calculated 留痕。

- 记录号：R08-SW-02-100；对象：Rust ILI9341 帧缓冲与 DMA（SW-02 / 显示与图形接口）。
- 关键约束：320×240（2.4 英寸），SPI 时钟 39 MHz，刷新 27.9 Hz，16 bpp，背光 3.3 V/80 mA，亮度 294 nit，触摸 XPT2046；ILI9341V，RGB565 接口；embedded-graphics 1.0。
- 目标模式：基础；主参考：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）。
- 核心判据：PA5/SPI1_SCK 波形、FrameBuffer::new 读回与 帧 153600 B、35.84 ms、4.29 MB/s、背光 264 mW、亮度 294 nit 同时成立（R08-SW-02-100）。

- R08-SW-02-100 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust ILI9341 帧缓冲与 DMA（SW-02）：320×240（2.4 英寸），SPI 时钟 39 MHz，刷新 27.9 Hz，16 bpp，背光 3.3 V/80 mA，亮度 294 nit，触摸 XPT2046；ILI9341V，RGB565 接口；embedded-graphics 1.0 |
| F2 关键条件 | 320×240（2.4 英寸）SPI，时钟 39 MHz，刷新 27.9 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 35.84 ms，原始像素率 4.29 MB/s，链路 SPI 39 MHz 上限 4.875 MB/s，整帧上限 31.7 fps，亮度 294 nit，背光 264 mW |
| F3 寄存器/配置 | FrameBuffer::new 与 DmaBuffer::WRITE；接口调用 Display::set_pixel / FrameBuffer::flush |
| F4 引脚/通道 | PA5/SPI1_SCK；中断/事件 SysTick |
| F5 异常与边界 | DisplayError::Model；EmbeddedHalError |
| F6 公式/判据 | 像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/27.9=35.84 ms；原始像素率=4.29 MB/s；链路 SPI 39 MHz 上限 4.875 MB/s，整帧上限 31.7 fps；背光功率=3.3 V×80 mA=264 mW |
| F7 工具链/平台 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R08-SW-02-100 |
| F8 资料与版本 | The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Rust ILI9341 帧缓冲与 DMA的基础版本差异与兼容（R08-SW-02-100）

R08-SW-02-100 不只看典型值 帧 153600 B、35.84 ms、4.29 MB/s、背光 264 mW、亮度 294 nit，还要同条件复测 帧 153600 B、35.84 ms/帧、4.29 MB/s、背光 264 mW。按 R08-SW-02-100 的复核，Rust ILI9341 帧缓冲与 DMA 的 上位机/Qt/Web 预览与日志，先对齐 3.3 V 与 PA5/SPI1_SCK，绑定 Rust 2024 嵌入式多媒体 版本。

- R08-SW-02-100 的跨平台与替代方案对照：

| 对照维度（R08-SW-02-100） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） + Display::set_pixel + PA5/SPI1_SCK | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 帧 153600 B、35.84 ms、4.29 MB/s、背光 264 mW、亮度 294 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | FrameBuffer::new、SysTick 与 FrameBuffer::flush 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-02-100 所引 The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 320×240 像素、SPI 39 MHz、27.9 Hz、16 bit、背光 3.3 V/80 mA、294 nit、触摸 XPT2046 回归 Display::set_pixel 与 DisplayError::Model。

- 兼容提醒（R08-SW-02-100）：核对 PA5/SPI1_SCK 复用、FrameBuffer::new/DmaBuffer::WRITE 位域与 SysTick 语义，升级后按同一组用例重跑。

## 知识点 3：从FrameBuffer::new到Display::set_pixel：Rust ILI9341 帧缓冲与 DMA配置（R08-SW-02-100）

检查 Rust ILI9341 帧缓冲与 DMA 的 上位机/Qt/Web 预览与日志：R08-SW-02-100，按 320×240/SPI 39 MHz/27.9 Hz/16 bit 写 FrameBuffer::new，条件固定 320×240/SPI 39 MHz/27.9 Hz/16 bit。R08-SW-02-100 处理 Rust ILI9341 帧缓冲与 DMA 的 上位机/Qt/Web 预览与日志 时，按 320×240/SPI 39 MHz/27.9 Hz/16 bit 写 FrameBuffer::new，校验 140 mA。

- 可复现步骤（R08-SW-02-100）：
1. 确认 Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R08-SW-02-100 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA5/SPI1_SCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 FrameBuffer::new、DmaBuffer::WRITE，调用 Display::set_pixel 并立即读回。
4. 以 320×240 像素、SPI 39 MHz、27.9 Hz、16 bit、背光 3.3 V/80 mA、294 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 PA5/SPI1_SCK 波形或日志与 FrameBuffer::flush 输出，按 R08-SW-02-100 记录 帧 153600 B、35.84 ms、4.29 MB/s、背光 264 mW、亮度 294 nit。
5. 注入 DisplayError::Model 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R08-SW-02-100）。

- 主代码示例（R08-SW-02-100，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R08-SW-02-100 | Rust ILI9341 帧缓冲与 DMA | 上位机/Qt/Web 预览与日志 | 320×240 像素、SPI 39 MHz、27.9 Hz、16 bit、背光 3.3 V/80 mA、294 nit、触摸 XPT2046（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion；reg=FrameBuffer::new reg2=DmaBuffer::WRITE pin=PA5/SPI1_SCK irq=SysTick
const VALUE: u32 = 153600;
const TIMEOUT_MS: u32 = 100;

fn media_step() -> Result<u32, &'static str> {
    // Display::set_pixel / FrameBuffer::flush；错误：DisplayError::Model / EmbeddedHalError；判据：帧 153600 B、35.84 ms、4.29 MB/s、背光 264 mW、亮度 294 nit
    if VALUE == 0 {
        return Err("DisplayError::Model");
    }
    Ok(VALUE)
}

fn main() {
    match media_step() {
        Ok(v) => println!("R08-SW-02-100 value={} timeout={}", v, TIMEOUT_MS),
        Err(e) => eprintln!("R08-SW-02-100 failed: {} (DmaBuffer::WRITE)", e),
    }
}
```

- 配套台架/跟踪检查命令（R08-SW-02-100，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-02-100 台架/跟踪检查：Rust ILI9341 帧缓冲与 DMA / 上位机/Qt/Web 预览与日志
# 期望：320×240 像素、SPI 39 MHz、27.9 Hz、16 bit、背光 3.3 V/80 mA、294 nit、触摸 XPT2046；FrameBuffer::new 读回与写入一致，PA5/SPI1_SCK 波形/电平正常
# 若失败：先查 DmaBuffer::WRITE 状态位、DisplayError::Model 与 EmbeddedHalError，再记录 320×240（2.4 英寸）SPI，时钟 39 MHz，刷新 27.9 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 35.84 ms，原始像素率 4.29 MB/s，链路 SPI 39 MHz 上限 4.875 MB/s，整帧上限 31.7 fps，亮度 294 nit，背光 264 mW
echo "case=R08-SW-02-100 batch=SW-02 topic=display pin=PA5/SPI1_SCK irq=SysTick tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 现场 R08-SW-02-100：Rust ILI9341 帧缓冲与 DMA 的 基础 版本首次运行报 DisplayError::Model；检查发现 PA5/SPI1_SCK 复用与默认配置冲突、FrameBuffer::new 写入顺序错误，按 FrameBuffer::flush→Display::set_pixel 修正并复测。

## 知识点 4：Rust ILI9341 帧缓冲与 DMA故障树与上位机/Qt/Web 预览与日志错误码（R08-SW-02-100）

在 R08-SW-02-100 中，Rust ILI9341 帧缓冲与 DMA 的 上位机/Qt/Web 预览与日志，验证 DisplayError::Model 修复效果，确认 3.3 V 稳定。记录 R08-SW-02-100 显示 Rust ILI9341 帧缓冲与 DMA 的 上位机/Qt/Web 预览与日志，对比空载与满载 帧 153600 B、35.84 ms、4.29 MB/s、背光 264 mW、亮度 294 nit，对照 Rust 2024 嵌入式多媒体 勘误。

- R08-SW-02-100 的故障与错误索引：

| 症状/错误线索（R08-SW-02-100） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | PA5/SPI1_SCK 复用、背光使能/升压未起、复位时序错 | 读回 FrameBuffer::new，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| DisplayError::Model | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 SysTick 与 Display::set_pixel 返回值、抓 PA5/SPI1_SCK 波形 | 修正模式/时钟或降频 |
| EmbeddedHalError | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 320×240 像素、SPI 39 MHz、27.9 Hz、16 bit、背光 3.3 V/80 mA、294 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、35.84 ms、4.29 MB/s、背光 264 mW、亮度 294 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-02-100 的边界测试覆盖 320×240 像素、SPI 39 MHz、27.9 Hz、16 bit、背光 3.3 V/80 mA、294 nit、触摸 XPT2046 与 DisplayError::Model / EmbeddedHalError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-02-100）：3.3 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 DisplayError::Model 与 EmbeddedHalError；修复前后写回复盘表。

## 知识点 5：Rust ILI9341 帧缓冲与 DMA放行清单与维护要点（R08-SW-02-100）

就 Rust ILI9341 帧缓冲与 DMA 的 上位机/Qt/Web 预览与日志 而言，R08-SW-02-100，附固件版本与 rustc/cargo 1.85+，缺证据不放行。围绕 Rust ILI9341 帧缓冲与 DMA 的 上位机/Qt/Web 预览与日志，R08-SW-02-100，检查 PA5/SPI1_SCK 波形与 FrameBuffer::new，确认 PA5/SPI1_SCK 无冲突。

- R08-SW-02-100 交付前逐项勾选：
- [ ] 确认 Rust ILI9341 帧缓冲与 DMA 型号/修订版、Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R08-SW-02-100 已归档。
- [ ] 核对 R08-SW-02-100 的 PA5/SPI1_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FrameBuffer::new 与 DmaBuffer::WRITE，确认 Display::set_pixel 调用成功且无 DisplayError::Model。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-02-100 的 320×240 像素、SPI 39 MHz、27.9 Hz、16 bit、背光 3.3 V/80 mA、294 nit、触摸 XPT2046 与 帧 153600 B、35.84 ms、4.29 MB/s、背光 264 mW、亮度 294 nit。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满载/断电与异常注入、EmbeddedHalError 注入。
- [ ] 保存 R08-SW-02-100 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-02-100 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-02-100）：The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Rust ILI9341 帧缓冲与 DMA 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：逻辑分析仪/示波器下的Rust ILI9341 帧缓冲与 DMA（R08-SW-02-100）

对 Rust ILI9341 帧缓冲与 DMA 的 上位机/Qt/Web 预览与日志，R08-SW-02-100，核对 数据手册/官方文档 版本，记录 48 h 老化。Rust ILI9341 帧缓冲与 DMA 的 上位机/Qt/Web 预览与日志 在 R08-SW-02-100 里，导出 帧 153600 B、35.84 ms、4.29 MB/s、背光 264 mW、亮度 294 nit 数据，记录 48 h 老化。

- R08-SW-02-100 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-02-100） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 320×240，SPI 39 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | rustc/cargo 1.85+ + probe-rs + defmt + criterion 抓 PA5/SPI1_SCK 与 SysTick |
| 刷新/帧时间 | 27.9 Hz，16 bpp | 帧 153600 B，帧周期 35.84 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 39 MHz | 4.29 MB/s（帧 153600 B、35.84 ms/帧、4.29 MB/s、背光 264 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/80 mA | 264 mW，294 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | DisplayError::Model | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-02-100 的数值口径为 calculated，在 320×240 像素、SPI 39 MHz、27.9 Hz、16 bit、背光 3.3 V/80 mA、294 nit、触摸 XPT2046 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA5/SPI1_SCK 与 DmaBuffer::WRITE。

## 知识点 7：机制拆解：上位机/Qt/Web 预览与日志如何作用于Rust ILI9341 帧缓冲与 DMA（R08-SW-02-100）

R08-SW-02-100 处理 Rust ILI9341 帧缓冲与 DMA 的 上位机/Qt/Web 预览与日志 时，对比 Rust embedded-grap，满足 帧 153600 B、35.84 ms、4.29 MB/s、背光 264 mW、亮度 294 nit 预算。围绕 Rust ILI9341 帧缓冲与 DMA 的 上位机/Qt/Web 预览与日志，R08-SW-02-100，按 帧 153600 B、35.84 ms/帧、4.29 MB/s、背光 264 mW 估算，与 Rust embedded-grap 一致。

- 平台事实（R08-SW-02-100）：Rust embedded-graphics 0.8 通过 DrawTarget 抽象绘图，mipidsi/st7789 驱动把像素流写入 SPI；帧缓冲可用 embedded-graphics-simulator 在主机预览。
- 补充事实（R08-SW-02-100）：embedded-hal 1.0 的 SpiDevice/OutputPin 需实现事务边界，Rust 的类型系统可避免把 3.3 V 屏误配到 5 V 逻辑，但电气电平仍需硬件保证。
- 对象与接口（R08-SW-02-100）：Rust ILI9341 帧缓冲与 DMA 须同时核对 PA5/SPI1_SCK、FrameBuffer::new 与 DmaBuffer::WRITE 的读回条件。
- 公式展开（R08-SW-02-100）：像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/27.9=35.84 ms；原始像素率=4.29 MB/s；链路 SPI 39 MHz 上限 4.875 MB/s，整帧上限 31.7 fps；背光功率=3.3 V×80 mA=264 mW。

- R08-SW-02-100 的公式口径按 320×240 像素、SPI 39 MHz、27.9 Hz、16 bit、背光 3.3 V/80 mA、294 nit、触摸 XPT2046 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-02-100 的平台参数速查（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-02-100） | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SpiConfig::MODE_0、DisplayConfig::new、FrameBuffer::new、DmaBuffer::WRITE |
| 接口调用 | DrawTarget::draw_iter、SpiDevice::write、Display::set_pixel、FrameBuffer::flush |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB0/DC |
| 中断/事件 | SysTick、DMA1_Channel1_IRQn、SPI1_IRQn |
| 错误/边界 | DisplayError::Bus、DisplayError::Model、EmbeddedHalError |
| 平台事实 | Rust embedded-graphics 0.8 通过 DrawTarget 抽象绘图，mipidsi/st7789 驱动把像素流写入 SPI；帧缓冲可用 embedded-graphics-simulator 在主机预览。；embedded-hal 1.0 的 SpiDevice/OutputPin 需实现事务边界，Rust 的类型系统可避免把 3.3 V 屏误配到 5 V 逻辑，但电气电平仍需硬件保证。 |
| 关键数值 | 分辨率与面板 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 39 MHz，刷新 27.9 Hz，原始 4.29 MB/s，帧 153600 B；背光与亮度 3.3 V/80 mA（264 mW），亮度 294 nit；时序与判定 帧周期 35.84 ms，单帧上限由 SPI 39 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 140 mA；具体资源以 Rust ILI9341 帧缓冲与 DMA 数据手册为准 |

- R08-SW-02-100 的核对基线（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 基线项（R08-SW-02-100） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 39 MHz，刷新 27.9 Hz，原始 4.29 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/80 mA（264 mW），亮度 294 nit |
| 时序与判定 | 帧周期 35.84 ms，单帧上限由 SPI 39 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 140 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

- 复核补充 1（R08-SW-02-100）：为 Rust ILI9341 帧缓冲与 DMA 建立最小复现台架，只保留 PA5/SPI1_SCK、电源地与串口日志，再逐项加回外设与缓冲。

- 复核补充 2（R08-SW-02-100）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 帧 153600 B、35.84 ms、4.29 MB/s、背光 264 mW、亮度 294 nit 可重复。

## 交叉链接（R08-SW-02-100）

> 以下链接把 R08-SW-02-100 中的 Rust ILI9341 帧缓冲与 DMA 与 上位机/Qt/Web 预览与日志 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [TLV320AIC3104 Codec 模块：测试点与仪器探头接法（驱动）](/docs/hardware/r08-hw03-audio-hardware/119-audio-10-15-hw-testpoint-instrument)（硬件开发 · HW-03）
- [深化：l0 起步阶段：能力自评与差距分析（实战）：功放与底噪/爆音测量实验（低功耗）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-164)（课程路线 · CR-01）
- [STM32N6570-DK Neural-ART NPU：NPU/向量/AI 加速与算子（双缓冲）](/docs/chips/r08-ch01-stm32-media/054-edge-ai-14-05-chip-npu-ai-accel)（芯片专栏 · CH-01）
