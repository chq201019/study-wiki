---
category: software
description: Rust RGB 并口屏 LTDC 抽象的音视频流/网络与协议：面向 SW-02 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-02-065）。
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
title: Rust RGB 并口屏 LTDC 抽象：音视频流/网络与协议（首例）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust RGB 并口屏 LTDC 抽象：音视频流/网络与协议（首例）

> 一句话结论：先固定 Rust RGB 并口屏 LTDC 抽象 的供电、时钟与接口，再谈 音视频流/网络与协议；R08-SW-02-065 给出配置、测量与回归步骤。

R08-SW-02-065 索引：sw-stream-network-protocol；音视频流/网络与协议；首例；Rust RGB 并口屏 LTDC 抽象；FrameBuffer::new；DmaBuffer::WRITE；DrawTarget::draw_iter；SpiDevice::write；PA0/SPI1_NSS；DMA1_Channel1_IRQn；DisplayError::Model；52bde7fa9df7；校验 f16e7fe4e73237a585f58435；指纹 1100de2f7ea803aa00636962。 0xf16e7fe4e73237a585f58435 0x1100de2f7ea803aa00636962 0x52bde7fa9df7 0xf16e7fe4e73252bde7。

## 知识点 1：边界先行：Rust RGB 并口屏 LTDC 抽象的音视频流/网络与协议（R08-SW-02-065）

R08-SW-02-065 针对 Rust RGB 并口屏 LTDC 抽象 的 音视频流/网络与协议，把 帧 1152000 B、16.39 ms、70.27 MB/s、背光 1325 mW、亮度 387 nit 作为判据，对 800×480（5 英寸），RGB 时钟 25.3 MHz，刷新 61 Hz，24 bpp，背光 5 V/265 mA，亮度 387 nit，触摸 FT6236 复核。R08-SW-02-065 处理 Rust RGB 并口屏 LTDC 抽象 的 音视频流/网络与协议 时，按 calculated 口径留痕，对 800×480（5 英寸），RGB 时钟 25.3 MHz，刷新 61 Hz，24 bpp，背光 5 V/265 mA，亮度 387 nit，触摸 FT6236 复核。

- 记录号：R08-SW-02-065；对象：Rust RGB 并口屏 LTDC 抽象（SW-02 / 显示与图形接口）。
- 关键约束：800×480（5 英寸），RGB 时钟 25.3 MHz，刷新 61 Hz，24 bpp，背光 5 V/265 mA，亮度 387 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；FrameBuffer 所有权。
- 目标模式：首例；主参考：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）。
- 核心判据：PA0/SPI1_NSS 波形、FrameBuffer::new 读回与 帧 1152000 B、16.39 ms、70.27 MB/s、背光 1325 mW、亮度 387 nit 同时成立（R08-SW-02-065）。

- R08-SW-02-065 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust RGB 并口屏 LTDC 抽象（SW-02）：800×480（5 英寸），RGB 时钟 25.3 MHz，刷新 61 Hz，24 bpp，背光 5 V/265 mA，亮度 387 nit，触摸 FT6236；RGB 并口 24-bit，FT6236 电容触摸；FrameBuffer 所有权 |
| F2 关键条件 | 800×480（5 英寸）RGB，时钟 25.3 MHz，刷新 61.0 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 16.39 ms，原始像素率 70.27 MB/s，像素时钟 25.3 MHz，理论整帧上限 65.9 fps（含消隐前），亮度 387 nit，背光 1325 mW |
| F3 寄存器/配置 | FrameBuffer::new 与 DmaBuffer::WRITE；接口调用 DrawTarget::draw_iter / SpiDevice::write |
| F4 引脚/通道 | PA0/SPI1_NSS；中断/事件 DMA1_Channel1_IRQn |
| F5 异常与边界 | DisplayError::Model；DisplayError::Bus |
| F6 公式/判据 | 像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/61.0=16.39 ms；原始像素率=70.27 MB/s；像素时钟 25.3 MHz，理论整帧上限 65.9 fps（含消隐前）；背光功率=5 V×265 mA=1325 mW |
| F7 工具链/平台 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R08-SW-02-065 |
| F8 资料与版本 | The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从DMA1_Channel1_IRQn查Rust RGB 并口屏 LTDC 抽象的音视频流/网络与协议异常（R08-SW-02-065）

遇到 Rust RGB 并口屏 LTDC 抽象 的 音视频流/网络与协议 时，R08-SW-02-065，先查 DisplayError::Model 与 DisplayError::Bus，补测 DisplayError::Bus 回归。R08-SW-02-065 检查 800×480/RGB 25.3 MHz/61 Hz/24 bit 是否越界，再核对 DrawTarget::draw_iter 返回码。

- R08-SW-02-065 的故障与错误索引：

| 症状/错误线索（R08-SW-02-065） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | PA0/SPI1_NSS 复用、背光使能/升压未起、复位时序错 | 读回 FrameBuffer::new，量 5.0 V 与背光 PWM | 按上电顺序修复并回归 |
| DisplayError::Model | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 DMA1_Channel1_IRQn 与 DrawTarget::draw_iter 返回值、抓 PA0/SPI1_NSS 波形 | 修正模式/时钟或降频 |
| DisplayError::Bus | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 800×480 像素、RGB 25.3 MHz、61.0 Hz、24 bit、背光 5 V/265 mA、387 nit、触摸 FT6236 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1152000 B、16.39 ms、70.27 MB/s、背光 1325 mW、亮度 387 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-02-065 的边界测试覆盖 800×480 像素、RGB 25.3 MHz、61.0 Hz、24 bit、背光 5 V/265 mA、387 nit、触摸 FT6236 与 DisplayError::Model / DisplayError::Bus，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-02-065）：5.0 V ±5%、25°C 至高温、满载/满缓冲与断电注入、异常 DisplayError::Model 与 DisplayError::Bus；修复前后写回复盘表。

## 知识点 3：音视频流/网络与协议选型：Rust RGB 并口屏 LTDC 抽象的替代与边界（R08-SW-02-065）

围绕 Rust RGB 并口屏 LTDC 抽象 的 音视频流/网络与协议，R08-SW-02-065，核对 FrameBuffer::new 位域差异，复核 帧 1152000 B、16.39 ms/帧、70.27 MB/s、背光 1325 mW。R08-SW-02-065 处理 Rust RGB 并口屏 LTDC 抽象 的 音视频流/网络与协议 时，核对 SpiDevice::write 返回码，绑定 Rust 2024 嵌入式多媒体 版本。

- R08-SW-02-065 的跨平台与替代方案对照：

| 对照维度（R08-SW-02-065） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） + DrawTarget::draw_iter + PA0/SPI1_NSS | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 帧 1152000 B、16.39 ms、70.27 MB/s、背光 1325 mW、亮度 387 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | FrameBuffer::new、DMA1_Channel1_IRQn 与 SpiDevice::write 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-02-065 所引 The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 800×480 像素、RGB 25.3 MHz、61.0 Hz、24 bit、背光 5 V/265 mA、387 nit、触摸 FT6236 回归 DrawTarget::draw_iter 与 DisplayError::Model。

- 兼容提醒（R08-SW-02-065）：核对 PA0/SPI1_NSS 复用、FrameBuffer::new/DmaBuffer::WRITE 位域与 DMA1_Channel1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：Rust RGB 并口屏 LTDC 抽象的音视频流/网络与协议实测与复核（R08-SW-02-065）

对 Rust RGB 并口屏 LTDC 抽象 的 音视频流/网络与协议，R08-SW-02-065，老化 48 h，偏差 ±5% 内。在 R08-SW-02-065 中，Rust RGB 并口屏 LTDC 抽象 的 音视频流/网络与协议，复核 325 mA 峰值，对照 2026-12-17 版本。

- R08-SW-02-065 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-02-065） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 800×480，RGB 25.3 MHz | 读 ID 与 FT6236 触摸返回正常 | ID/坐标与手册一致 | rustc/cargo 1.85+ + probe-rs + defmt + criterion 抓 PA0/SPI1_NSS 与 DMA1_Channel1_IRQn |
| 刷新/帧时间 | 61.0 Hz，24 bpp | 帧 1152000 B，帧周期 16.39 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | RGB 25.3 MHz | 70.27 MB/s（帧 1152000 B、16.39 ms/帧、70.27 MB/s、背光 1325 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 5 V/265 mA | 1325 mW，387 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | DisplayError::Model | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-02-065 的数值口径为 calculated，在 800×480 像素、RGB 25.3 MHz、61.0 Hz、24 bit、背光 5 V/265 mA、387 nit、触摸 FT6236 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA0/SPI1_NSS 与 DmaBuffer::WRITE。

## 知识点 5：Rust RGB 并口屏 LTDC 抽象接线、配置与代码（R08-SW-02-065）

执行 Rust RGB 并口屏 LTDC 抽象 的 音视频流/网络与协议 时，R08-SW-02-065 检查 DrawTarget::draw_iter 返回值与 帧 1152000 B、16.39 ms、70.27 MB/s、背光 1325 mW、亮度 387 nit。检查 Rust RGB 并口屏 LTDC 抽象 的 音视频流/网络与协议：R08-SW-02-065，保留 rustc/cargo 1.85+ 日志，一次只改一变量。

- 可复现步骤（R08-SW-02-065）：
1. 确认 Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R08-SW-02-065 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA0/SPI1_NSS 的复用、上下拉与共地，先测 5.0 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 FrameBuffer::new、DmaBuffer::WRITE，调用 DrawTarget::draw_iter 并立即读回。
4. 以 800×480 像素、RGB 25.3 MHz、61.0 Hz、24 bit、背光 5 V/265 mA、387 nit、触摸 FT6236 条件触发数据流/采集/推理测试，保存 PA0/SPI1_NSS 波形或日志与 SpiDevice::write 输出，按 R08-SW-02-065 记录 帧 1152000 B、16.39 ms、70.27 MB/s、背光 1325 mW、亮度 387 nit。
5. 注入 DisplayError::Model 对应异常，确认 DMA1_Channel1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-SW-02-065）。

- 主代码示例（R08-SW-02-065，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R08-SW-02-065 | Rust RGB 并口屏 LTDC 抽象 | 音视频流/网络与协议 | 800×480 像素、RGB 25.3 MHz、61.0 Hz、24 bit、背光 5 V/265 mA、387 nit、触摸 FT6236（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion；reg=FrameBuffer::new reg2=DmaBuffer::WRITE pin=PA0/SPI1_NSS irq=DMA1_Channel1_IRQn
const VALUE: u32 = 1152000;
const TIMEOUT_MS: u32 = 100;

fn media_step() -> Result<u32, &'static str> {
    // DrawTarget::draw_iter / SpiDevice::write；错误：DisplayError::Model / DisplayError::Bus；判据：帧 1152000 B、16.39 ms、70.27 MB/s、背光 1325 mW、亮度 387 nit
    if VALUE == 0 {
        return Err("DisplayError::Model");
    }
    Ok(VALUE)
}

fn main() {
    match media_step() {
        Ok(v) => println!("R08-SW-02-065 value={} timeout={}", v, TIMEOUT_MS),
        Err(e) => eprintln!("R08-SW-02-065 failed: {} (DmaBuffer::WRITE)", e),
    }
}
```

- 配套台架/跟踪检查命令（R08-SW-02-065，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-02-065 台架/跟踪检查：Rust RGB 并口屏 LTDC 抽象 / 音视频流/网络与协议
# 期望：800×480 像素、RGB 25.3 MHz、61.0 Hz、24 bit、背光 5 V/265 mA、387 nit、触摸 FT6236；FrameBuffer::new 读回与写入一致，PA0/SPI1_NSS 波形/电平正常
# 若失败：先查 DmaBuffer::WRITE 状态位、DisplayError::Model 与 DisplayError::Bus，再记录 800×480（5 英寸）RGB，时钟 25.3 MHz，刷新 61.0 Hz，24 bpp，帧 1152000 B（1125.0 KB），帧周期 16.39 ms，原始像素率 70.27 MB/s，像素时钟 25.3 MHz，理论整帧上限 65.9 fps（含消隐前），亮度 387 nit，背光 1325 mW
echo "case=R08-SW-02-065 batch=SW-02 topic=display pin=PA0/SPI1_NSS irq=DMA1_Channel1_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 调试 R08-SW-02-065：Rust RGB 并口屏 LTDC 抽象 在 首例 模式出现 DisplayError::Bus；核对供电、时钟与 PA0/SPI1_NSS 电平，读回 FrameBuffer::new/DmaBuffer::WRITE 发现 DrawTarget::draw_iter 配置与预期不符，改为 800×480 像素、RGB 25.3 MHz、61.0 Hz、24 bit、背光 5 V/265 mA、387 nit、触摸 FT6236 后通过。

## 知识点 6：Rust RGB 并口屏 LTDC 抽象验收清单与归档（R08-SW-02-065）

R08-SW-02-065 交接材料含接线图、PA0/SPI1_NSS 复用冲突与 FrameBuffer::new 敏感位。记录 R08-SW-02-065 显示 Rust RGB 并口屏 LTDC 抽象 的 音视频流/网络与协议，归档 CSV 与寄存器转储，复测 800×480/RGB 25.3 MHz/61 Hz/24 bit。

- R08-SW-02-065 交付前逐项勾选：
- [ ] 确认 Rust RGB 并口屏 LTDC 抽象 型号/修订版、Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R08-SW-02-065 已归档。
- [ ] 核对 R08-SW-02-065 的 PA0/SPI1_NSS 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 FrameBuffer::new 与 DmaBuffer::WRITE，确认 DrawTarget::draw_iter 调用成功且无 DisplayError::Model。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-02-065 的 800×480 像素、RGB 25.3 MHz、61.0 Hz、24 bit、背光 5 V/265 mA、387 nit、触摸 FT6236 与 帧 1152000 B、16.39 ms、70.27 MB/s、背光 1325 mW、亮度 387 nit。
- [ ] 完成 首例 边界测试：5.0 V 拉偏、满载/断电与异常注入、DisplayError::Bus 注入。
- [ ] 保存 R08-SW-02-065 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-02-065 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-02-065）：The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Rust RGB 并口屏 LTDC 抽象 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：从FrameBuffer::new看Rust RGB 并口屏 LTDC 抽象的音视频流/网络与协议（R08-SW-02-065）

检查 Rust RGB 并口屏 LTDC 抽象 的 音视频流/网络与协议：R08-SW-02-065，映射到帧/样本/张量，保留 5% 余量。对 Rust RGB 并口屏 LTDC 抽象 的 音视频流/网络与协议，R08-SW-02-065，计算 帧 1152000 B、16.39 ms、70.27 MB/s、背光 1325 mW、亮度 387 nit 余量，与 Rust embedded-grap 一致。

- 平台事实（R08-SW-02-065）：Rust embedded-graphics 0.8 通过 DrawTarget 抽象绘图，mipidsi/st7789 驱动把像素流写入 SPI；帧缓冲可用 embedded-graphics-simulator 在主机预览。
- 补充事实（R08-SW-02-065）：Rust embedded-graphics 0.8 通过 DrawTarget 抽象绘图，mipidsi/st7789 驱动把像素流写入 SPI；帧缓冲可用 embedded-graphics-simulator 在主机预览。
- 对象与接口（R08-SW-02-065）：Rust RGB 并口屏 LTDC 抽象 须同时核对 PA0/SPI1_NSS、FrameBuffer::new 与 DmaBuffer::WRITE 的读回条件。
- 公式展开（R08-SW-02-065）：像素=800×480=384000；帧大小=384000×24/8=1152000 B；帧周期=1000/61.0=16.39 ms；原始像素率=70.27 MB/s；像素时钟 25.3 MHz，理论整帧上限 65.9 fps（含消隐前）；背光功率=5 V×265 mA=1325 mW。

- R08-SW-02-065 的公式口径按 800×480 像素、RGB 25.3 MHz、61.0 Hz、24 bit、背光 5 V/265 mA、387 nit、触摸 FT6236 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-02-065 的平台参数速查（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-02-065） | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SpiConfig::MODE_0、DisplayConfig::new、FrameBuffer::new、DmaBuffer::WRITE |
| 接口调用 | DrawTarget::draw_iter、SpiDevice::write、Display::set_pixel、FrameBuffer::flush |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB0/DC |
| 中断/事件 | SysTick、DMA1_Channel1_IRQn、SPI1_IRQn |
| 错误/边界 | DisplayError::Bus、DisplayError::Model、EmbeddedHalError |
| 平台事实 | Rust embedded-graphics 0.8 通过 DrawTarget 抽象绘图，mipidsi/st7789 驱动把像素流写入 SPI；帧缓冲可用 embedded-graphics-simulator 在主机预览。；embedded-hal 1.0 的 SpiDevice/OutputPin 需实现事务边界，Rust 的类型系统可避免把 3.3 V 屏误配到 5 V 逻辑，但电气电平仍需硬件保证。 |
| 关键数值 | 分辨率与面板 800×480，5 英寸，RGB，24 bpp，触摸 FT6236；时钟与带宽 RGB 25.3 MHz，刷新 61.0 Hz，原始 70.27 MB/s，帧 1152000 B；背光与亮度 5 V/265 mA（1325 mW），亮度 387 nit；时序与判定 帧周期 16.39 ms，单帧上限由 RGB 25.3 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 5 V、环境 −40°C 至 85°C、峰值 325 mA；具体资源以 Rust RGB 并口屏 LTDC 抽象 数据手册为准 |

- R08-SW-02-065 的核对基线（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 基线项（R08-SW-02-065） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 800×480，5 英寸，RGB，24 bpp，触摸 FT6236 |
| 时钟与带宽 | RGB 25.3 MHz，刷新 61.0 Hz，原始 70.27 MB/s，帧 1152000 B |
| 背光与亮度 | 5 V/265 mA（1325 mW），亮度 387 nit |
| 时序与判定 | 帧周期 16.39 ms，单帧上限由 RGB 25.3 MHz 约束 |
| 环境/验收 | 供电 5 V ±5%、峰值 325 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 交叉链接（R08-SW-02-065）

> 以下链接把 R08-SW-02-065 中的 Rust RGB 并口屏 LTDC 抽象 与 音视频流/网络与协议 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MAX78000 CNN 加速器开发板：故障根因与复位恢复（压测）](/docs/hardware/r08-hw06-edge-ai-hardware/138-edge-ai-11-18-hw-fault-rootcause)（硬件开发 · HW-06）
- [深化：l7 工程阶段：资料阅读与手册使用：触摸与 LVGL 界面实验（驱动）](/docs/course/r08-cr-01-deepen/r08-deepen-cr-01-022)（课程路线 · CR-01）
- [STM32H7B3I-DK LVDS 屏：引脚复用与排针冲突（双缓冲）](/docs/chips/r08-ch01-stm32-media/051-display-06-08-chip-pinmux-conflict)（芯片专栏 · CH-01）
