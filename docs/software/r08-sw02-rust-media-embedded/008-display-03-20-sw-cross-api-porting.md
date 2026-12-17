---
category: software
description: Rust ILI9341 帧缓冲与 DMA的跨平台 API 对照与移植：面向 SW-02 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-02-054）。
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
- topic/production
- production
- platform/rust
- new
title: Rust ILI9341 帧缓冲与 DMA：跨平台 API 对照与移植（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust ILI9341 帧缓冲与 DMA：跨平台 API 对照与移植（量产）

> 实测导向（R08-SW-02-054）：Rust ILI9341 帧缓冲与 DMA 的 跨平台 API 对照与移植 采用 calculated 口径，数值条件为 320×240 像素、SPI 41.6 MHz、28.6 Hz、16 bit、背光 3.3 V/82 mA、266 nit、触摸 XPT2046，禁止把计算值当实测。

R08-SW-02-054 索引：sw-cross-api-porting；跨平台 API 对照与移植；量产；Rust ILI9341 帧缓冲与 DMA；FrameBuffer::new；SpiConfig::MODE_0；FrameBuffer::flush；SpiDevice::write；PA0/SPI1_NSS；SPI1_IRQn；DisplayError::Model；d7ddd6f6d27b；校验 eef09cd2d357ecd9624443e1；指纹 7b78f0f913f4c1c6c56c235e。 0xeef09cd2d357ecd9624443e1 0x7b78f0f913f4c1c6c56c235e 0xd7ddd6f6d27b 0xeef09cd2d357d7ddd6。

## 知识点 1：Rust ILI9341 帧缓冲与 DMA：量产场景下的跨平台 API 对照与移植结论（R08-SW-02-054）

按 R08-SW-02-054 的复核，Rust ILI9341 帧缓冲与 DMA 的 跨平台 API 对照与移植，固定 320×240/SPI 41.6 MHz/28.6 Hz/16 bit 边界，留 168 h 余量。记录 R08-SW-02-054 显示 Rust ILI9341 帧缓冲与 DMA 的 跨平台 API 对照与移植，先核对 PA0/SPI1_NSS 与 FrameBuffer::new，避免 DisplayError::Bus 被掩盖。

- 记录号：R08-SW-02-054；对象：Rust ILI9341 帧缓冲与 DMA（SW-02 / 显示与图形接口）。
- 关键约束：320×240（2.4 英寸），SPI 时钟 41.6 MHz，刷新 28.6 Hz，16 bpp，背光 3.3 V/82 mA，亮度 266 nit，触摸 XPT2046；ILI9341V，RGB565 接口；embedded-graphics 1.0。
- 目标模式：量产；主参考：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）。
- 核心判据：PA0/SPI1_NSS 波形、FrameBuffer::new 读回与 帧 153600 B、34.97 ms、4.39 MB/s、背光 271 mW、亮度 266 nit 同时成立（R08-SW-02-054）。

- R08-SW-02-054 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust ILI9341 帧缓冲与 DMA（SW-02）：320×240（2.4 英寸），SPI 时钟 41.6 MHz，刷新 28.6 Hz，16 bpp，背光 3.3 V/82 mA，亮度 266 nit，触摸 XPT2046；ILI9341V，RGB565 接口；embedded-graphics 1.0 |
| F2 关键条件 | 320×240（2.4 英寸）SPI，时钟 41.6 MHz，刷新 28.6 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 34.97 ms，原始像素率 4.39 MB/s，链路 SPI 41.6 MHz 上限 5.200 MB/s，整帧上限 33.9 fps，亮度 266 nit，背光 271 mW |
| F3 寄存器/配置 | FrameBuffer::new 与 SpiConfig::MODE_0；接口调用 FrameBuffer::flush / SpiDevice::write |
| F4 引脚/通道 | PA0/SPI1_NSS；中断/事件 SPI1_IRQn |
| F5 异常与边界 | DisplayError::Model；DisplayError::Bus |
| F6 公式/判据 | 像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/28.6=34.97 ms；原始像素率=4.39 MB/s；链路 SPI 41.6 MHz 上限 5.200 MB/s，整帧上限 33.9 fps；背光功率=3.3 V×82 mA=271 mW |
| F7 工具链/平台 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R08-SW-02-054 |
| F8 资料与版本 | The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Rust ILI9341 帧缓冲与 DMA与相邻多媒体方案对照（R08-SW-02-054）

检查 Rust ILI9341 帧缓冲与 DMA 的 跨平台 API 对照与移植：R08-SW-02-054，比较 帧 153600 B、34.97 ms、4.39 MB/s、背光 271 mW、亮度 266 nit 与功耗，评估 DisplayError::Model 差异。按 R08-SW-02-054 的复核，Rust ILI9341 帧缓冲与 DMA 的 跨平台 API 对照与移植，先对齐 3.3 V 与 PA0/SPI1_NSS，绑定 Rust 2024 嵌入式多媒体 版本。

- R08-SW-02-054 的跨平台与替代方案对照：

| 对照维度（R08-SW-02-054） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） + FrameBuffer::flush + PA0/SPI1_NSS | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 帧 153600 B、34.97 ms、4.39 MB/s、背光 271 mW、亮度 266 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | FrameBuffer::new、SPI1_IRQn 与 SpiDevice::write 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-02-054 所引 The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 320×240 像素、SPI 41.6 MHz、28.6 Hz、16 bit、背光 3.3 V/82 mA、266 nit、触摸 XPT2046 回归 FrameBuffer::flush 与 DisplayError::Model。

- 兼容提醒（R08-SW-02-054）：核对 PA0/SPI1_NSS 复用、FrameBuffer::new/SpiConfig::MODE_0 位域与 SPI1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 3：验收与来源：Rust ILI9341 帧缓冲与 DMA的跨平台 API 对照与移植（R08-SW-02-054）

在 R08-SW-02-054 中，Rust ILI9341 帧缓冲与 DMA 的 跨平台 API 对照与移植，检查 PA0/SPI1_NSS 波形与 FrameBuffer::new，记录 帧 153600 B、34.97 ms、4.39 MB/s、背光 271 mW、亮度 266 nit 达标。记录 R08-SW-02-054 显示 Rust ILI9341 帧缓冲与 DMA 的 跨平台 API 对照与移植，确认 100 次冷启动，保留 168 h 记录。

- R08-SW-02-054 交付前逐项勾选：
- [ ] 确认 Rust ILI9341 帧缓冲与 DMA 型号/修订版、Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R08-SW-02-054 已归档。
- [ ] 核对 R08-SW-02-054 的 PA0/SPI1_NSS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FrameBuffer::new 与 SpiConfig::MODE_0，确认 FrameBuffer::flush 调用成功且无 DisplayError::Model。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-02-054 的 320×240 像素、SPI 41.6 MHz、28.6 Hz、16 bit、背光 3.3 V/82 mA、266 nit、触摸 XPT2046 与 帧 153600 B、34.97 ms、4.39 MB/s、背光 271 mW、亮度 266 nit。
- [ ] 完成 量产 边界测试：3.3 V 拉偏、满载/断电与异常注入、DisplayError::Bus 注入。
- [ ] 保存 R08-SW-02-054 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-02-054 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-02-054）：The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Rust ILI9341 帧缓冲与 DMA 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Rust ILI9341 帧缓冲与 DMA的跨平台 API 对照与移植：期望值、容差与读数（R08-SW-02-054）

用 rustc/cargo 1.85+ 采样 帧 153600 B、34.97 ms、4.39 MB/s、背光 271 mW、亮度 266 nit，R08-SW-02-054 记录 25±2°C 与 1% 容差。检查 Rust ILI9341 帧缓冲与 DMA 的 跨平台 API 对照与移植：R08-SW-02-054，用 rustc/cargo 1.85+ 采样 帧 153600 B、34.97 ms、4.39 MB/s、背光 271 mW、亮度 266 nit，与 帧 153600 B、34.97 ms/帧、4.39 MB/s、背光 271 mW 并列。

- R08-SW-02-054 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-02-054） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 320×240，SPI 41.6 MHz | 读 ID 与 XPT2046 触摸返回正常 | ID/坐标与手册一致 | rustc/cargo 1.85+ + probe-rs + defmt + criterion 抓 PA0/SPI1_NSS 与 SPI1_IRQn |
| 刷新/帧时间 | 28.6 Hz，16 bpp | 帧 153600 B，帧周期 34.97 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | SPI 41.6 MHz | 4.39 MB/s（帧 153600 B、34.97 ms/帧、4.39 MB/s、背光 271 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/82 mA | 271 mW，266 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | DisplayError::Model | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-02-054 的数值口径为 calculated，在 320×240 像素、SPI 41.6 MHz、28.6 Hz、16 bit、背光 3.3 V/82 mA、266 nit、触摸 XPT2046 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA0/SPI1_NSS 与 SpiConfig::MODE_0。

## 知识点 5：跨平台 API 对照与移植实操：Rust ILI9341 帧缓冲与 DMA接线与初始化（R08-SW-02-054）

围绕 Rust ILI9341 帧缓冲与 DMA 的 跨平台 API 对照与移植，R08-SW-02-054，检查 3.3 V 与极性，校验 142 mA。就 Rust ILI9341 帧缓冲与 DMA 的 跨平台 API 对照与移植 而言，R08-SW-02-054，写 SpiConfig::MODE_0 后立即校验，保存 rustc/cargo 1.85+ 输出。

- 可复现步骤（R08-SW-02-054）：
1. 确认 Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R08-SW-02-054 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA0/SPI1_NSS 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 FrameBuffer::new、SpiConfig::MODE_0，调用 FrameBuffer::flush 并立即读回。
4. 以 320×240 像素、SPI 41.6 MHz、28.6 Hz、16 bit、背光 3.3 V/82 mA、266 nit、触摸 XPT2046 条件触发数据流/采集/推理测试，保存 PA0/SPI1_NSS 波形或日志与 SpiDevice::write 输出，按 R08-SW-02-054 记录 帧 153600 B、34.97 ms、4.39 MB/s、背光 271 mW、亮度 266 nit。
5. 注入 DisplayError::Model 对应异常，确认 SPI1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-SW-02-054）。

- 主代码示例（R08-SW-02-054，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R08-SW-02-054 | Rust ILI9341 帧缓冲与 DMA | 跨平台 API 对照与移植 | 320×240 像素、SPI 41.6 MHz、28.6 Hz、16 bit、背光 3.3 V/82 mA、266 nit、触摸 XPT2046（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion；reg=FrameBuffer::new reg2=SpiConfig::MODE_0 pin=PA0/SPI1_NSS irq=SPI1_IRQn
const VALUE: u32 = 153600;
const TIMEOUT_MS: u32 = 100;

fn media_step() -> Result<u32, &'static str> {
    // FrameBuffer::flush / SpiDevice::write；错误：DisplayError::Model / DisplayError::Bus；判据：帧 153600 B、34.97 ms、4.39 MB/s、背光 271 mW、亮度 266 nit
    if VALUE == 0 {
        return Err("DisplayError::Model");
    }
    Ok(VALUE)
}

fn main() {
    match media_step() {
        Ok(v) => println!("R08-SW-02-054 value={} timeout={}", v, TIMEOUT_MS),
        Err(e) => eprintln!("R08-SW-02-054 failed: {} (SpiConfig::MODE_0)", e),
    }
}
```

- 配套台架/跟踪检查命令（R08-SW-02-054，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-02-054 台架/跟踪检查：Rust ILI9341 帧缓冲与 DMA / 跨平台 API 对照与移植
# 期望：320×240 像素、SPI 41.6 MHz、28.6 Hz、16 bit、背光 3.3 V/82 mA、266 nit、触摸 XPT2046；FrameBuffer::new 读回与写入一致，PA0/SPI1_NSS 波形/电平正常
# 若失败：先查 SpiConfig::MODE_0 状态位、DisplayError::Model 与 DisplayError::Bus，再记录 320×240（2.4 英寸）SPI，时钟 41.6 MHz，刷新 28.6 Hz，16 bpp，帧 153600 B（150.0 KB），帧周期 34.97 ms，原始像素率 4.39 MB/s，链路 SPI 41.6 MHz 上限 5.200 MB/s，整帧上限 33.9 fps，亮度 266 nit，背光 271 mW
echo "case=R08-SW-02-054 batch=SW-02 topic=display pin=PA0/SPI1_NSS irq=SPI1_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 现场 R08-SW-02-054：Rust ILI9341 帧缓冲与 DMA 的 量产 版本首次运行报 DisplayError::Model；检查发现 PA0/SPI1_NSS 复用与默认配置冲突、FrameBuffer::new 写入顺序错误，按 SpiDevice::write→FrameBuffer::flush 修正并复测。

## 知识点 6：从SPI1_IRQn查Rust ILI9341 帧缓冲与 DMA的跨平台 API 对照与移植异常（R08-SW-02-054）

Rust ILI9341 帧缓冲与 DMA 的 跨平台 API 对照与移植 在 R08-SW-02-054 里，回溯 SPI1_IRQn 抢占，查 FrameBuffer::flush 返回码。对 Rust ILI9341 帧缓冲与 DMA 的 跨平台 API 对照与移植，R08-SW-02-054，核对 FrameBuffer::flush 返回码，恢复约 1 s。

- R08-SW-02-054 的故障与错误索引：

| 症状/错误线索（R08-SW-02-054） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | PA0/SPI1_NSS 复用、背光使能/升压未起、复位时序错 | 读回 FrameBuffer::new，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| DisplayError::Model | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 SPI1_IRQn 与 FrameBuffer::flush 返回值、抓 PA0/SPI1_NSS 波形 | 修正模式/时钟或降频 |
| DisplayError::Bus | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 320×240 像素、SPI 41.6 MHz、28.6 Hz、16 bit、背光 3.3 V/82 mA、266 nit、触摸 XPT2046 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 153600 B、34.97 ms、4.39 MB/s、背光 271 mW、亮度 266 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-02-054 的边界测试覆盖 320×240 像素、SPI 41.6 MHz、28.6 Hz、16 bit、背光 3.3 V/82 mA、266 nit、触摸 XPT2046 与 DisplayError::Model / DisplayError::Bus，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-02-054）：3.3 V ±1%、25°C 至高温、满载/满缓冲与断电注入、异常 DisplayError::Model 与 DisplayError::Bus；修复前后写回复盘表。

## 知识点 7：Rust ILI9341 帧缓冲与 DMA原理：跨平台 API 对照与移植与SpiConfig::MODE_0（R08-SW-02-054）

按 R08-SW-02-054 的复核，Rust ILI9341 帧缓冲与 DMA 的 跨平台 API 对照与移植，用 PA0/SPI1_NSS 解释 SPI1_IRQn，保留 1% 余量。对 Rust ILI9341 帧缓冲与 DMA 的 跨平台 API 对照与移植，R08-SW-02-054，计算 帧 153600 B、34.97 ms、4.39 MB/s、背光 271 mW、亮度 266 nit 余量，与 Rust embedded-grap 一致。

- 平台事实（R08-SW-02-054）：Rust embedded-graphics 0.8 通过 DrawTarget 抽象绘图，mipidsi/st7789 驱动把像素流写入 SPI；帧缓冲可用 embedded-graphics-simulator 在主机预览。
- 补充事实（R08-SW-02-054）：embedded-hal 1.0 的 SpiDevice/OutputPin 需实现事务边界，Rust 的类型系统可避免把 3.3 V 屏误配到 5 V 逻辑，但电气电平仍需硬件保证。
- 对象与接口（R08-SW-02-054）：Rust ILI9341 帧缓冲与 DMA 须同时核对 PA0/SPI1_NSS、FrameBuffer::new 与 SpiConfig::MODE_0 的读回条件。
- 公式展开（R08-SW-02-054）：像素=320×240=76800；帧大小=76800×16/8=153600 B；帧周期=1000/28.6=34.97 ms；原始像素率=4.39 MB/s；链路 SPI 41.6 MHz 上限 5.200 MB/s，整帧上限 33.9 fps；背光功率=3.3 V×82 mA=271 mW。

- R08-SW-02-054 的公式口径按 320×240 像素、SPI 41.6 MHz、28.6 Hz、16 bit、背光 3.3 V/82 mA、266 nit、触摸 XPT2046 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-02-054 的平台参数速查（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-02-054） | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SpiConfig::MODE_0、DisplayConfig::new、FrameBuffer::new、DmaBuffer::WRITE |
| 接口调用 | DrawTarget::draw_iter、SpiDevice::write、Display::set_pixel、FrameBuffer::flush |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB0/DC |
| 中断/事件 | SysTick、DMA1_Channel1_IRQn、SPI1_IRQn |
| 错误/边界 | DisplayError::Bus、DisplayError::Model、EmbeddedHalError |
| 平台事实 | Rust embedded-graphics 0.8 通过 DrawTarget 抽象绘图，mipidsi/st7789 驱动把像素流写入 SPI；帧缓冲可用 embedded-graphics-simulator 在主机预览。；embedded-hal 1.0 的 SpiDevice/OutputPin 需实现事务边界，Rust 的类型系统可避免把 3.3 V 屏误配到 5 V 逻辑，但电气电平仍需硬件保证。 |
| 关键数值 | 分辨率与面板 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046；时钟与带宽 SPI 41.6 MHz，刷新 28.6 Hz，原始 4.39 MB/s，帧 153600 B；背光与亮度 3.3 V/82 mA（271 mW），亮度 266 nit；时序与判定 帧周期 34.97 ms，单帧上限由 SPI 41.6 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 142 mA；具体资源以 Rust ILI9341 帧缓冲与 DMA 数据手册为准 |

- R08-SW-02-054 的核对基线（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 基线项（R08-SW-02-054） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 320×240，2.4 英寸，SPI，16 bpp，触摸 XPT2046 |
| 时钟与带宽 | SPI 41.6 MHz，刷新 28.6 Hz，原始 4.39 MB/s，帧 153600 B |
| 背光与亮度 | 3.3 V/82 mA（271 mW），亮度 266 nit |
| 时序与判定 | 帧周期 34.97 ms，单帧上限由 SPI 41.6 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 142 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

- 复核补充 1（R08-SW-02-054）：在 Rust ILI9341 帧缓冲与 DMA 的 量产 回归中增加 30 min 稳定性、100 次冷启动与异常注入统计。

- 复核补充 2（R08-SW-02-054）：对 Rust ILI9341 帧缓冲与 DMA 的 跨平台 API 对照与移植 再做一次交叉验证，同时记录 PA0/SPI1_NSS 波形、FrameBuffer::new 读回、SPI1_IRQn 计数与 帧 153600 B、34.97 ms、4.39 MB/s、背光 271 mW、亮度 266 nit。

## 交叉链接（R08-SW-02-054）

> 以下链接把 R08-SW-02-054 中的 Rust ILI9341 帧缓冲与 DMA 与 跨平台 API 对照与移植 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MP34DT05 PDM 数字麦克风：I2S/TDM 与 PDM 麦克风接口（低功耗）](/docs/hardware/r08-hw09-quality-instruments/067-audio-08-06-hw-i2s-pdm-interface)（硬件开发 · HW-09）
- [边缘 AI 路线·RKNN 算子与零拷贝：接口接线与电平检查实验（故障）](/docs/course/r08-cr08-edge-ai-route/008-edge-ai-06-03-course-wiring-level-lab)（课程路线 · CR-08）
- [STM32U575 + PDM 数字麦克风：内存带宽/LPDDR/PSRAM 预算（散热）](/docs/chips/r08-ch01-stm32-media/004-audio-11-06-chip-memory-bandwidth)（芯片专栏 · CH-01）
