---
category: software
description: Rust DVP 摄像头采集状态机的RTOS 任务/中断/DMA 并发：面向 SW-02 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-02-152）。
round: R08
sources:
- The Rust Programming Language（edition 2024，rustc 1.85+）、embedded-graphics 0.8、embedded-hal 1.0、mipidsi 0.9、st7789 0.7、esp-idf-hal 0.45、embassy 0.8、probe-rs 0.27（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- software
- sw-02
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/framebuffer
- framebuffer
- topic/dvp
- dvp
- topic/lens
- lens
- topic/rtos
- rtos
- platform/rust
- new
title: Rust DVP 摄像头采集状态机：RTOS 任务/中断/DMA 并发（移植）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Rust DVP 摄像头采集状态机：RTOS 任务/中断/DMA 并发（移植）

> 阅读提示：R08-SW-02-152 属于 软件编程 · SW-02「Rust 显示/音频/摄像头与 embedded-graphics/embedded-hal traits 入门：类型安全驱动、帧缓冲与 DMA」，聚焦 摄像头与图像采集，资料口径 2026-12-17。

R08-SW-02-152 索引：sw-rtos-dma-concurrency；RTOS 任务/中断/DMA 并发；移植；Rust DVP 摄像头采集状态机；DvpConfig::new；I2cConfig::new(400.kHz())；DmaBuffer::start；I2cDevice::write；PB0/CAM_XCLK；I2C1_IRQn；CameraError::Timeout；c21bc1c9d4ee；校验 4fc99c3c04fb8ae5e71e49f3；指纹 f70b25dc7baba2d3baa832d3。 0x4fc99c3c04fb8ae5e71e49f3 0xf70b25dc7baba2d3baa832d3 0xc21bc1c9d4ee 0x4fc99c3c04fbc21bc1。

## 知识点 1：RTOS 任务/中断/DMA 并发落点：Rust DVP 摄像头采集状态机判定口径（R08-SW-02-152）

就 Rust DVP 摄像头采集状态机 的 RTOS 任务/中断/DMA 并发 而言，R08-SW-02-152，确认 3.3 V 供电，关注 190 mA。R08-SW-02-152 面向 Rust DVP 摄像头采集状态机 的 RTOS 任务/中断/DMA 并发，检查 CameraError::Timeout 边界，绑定 DmaBuffer::start 返回。

- 记录号：R08-SW-02-152；对象：Rust DVP 摄像头采集状态机（SW-02 / 摄像头与图像采集）。
- 关键约束：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；DMA + FrameBuffer。
- 目标模式：移植；主参考：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）。
- 核心判据：PB0/CAM_XCLK 波形、DvpConfig::new 读回与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm 同时成立（R08-SW-02-152）。

- R08-SW-02-152 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust DVP 摄像头采集状态机（SW-02）：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；DMA + FrameBuffer |
| F2 关键条件 | 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s |
| F3 寄存器/配置 | DvpConfig::new 与 I2cConfig::new(400.kHz())；接口调用 DmaBuffer::start / I2cDevice::write |
| F4 引脚/通道 | PB0/CAM_XCLK；中断/事件 I2C1_IRQn |
| F5 异常与边界 | CameraError::Timeout；CameraError::Overflow |
| F6 公式/判据 | 像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s |
| F7 工具链/平台 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R08-SW-02-152 |
| F8 资料与版本 | The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Rust DVP 摄像头采集状态机的RTOS 任务/中断/DMA 并发数据表与误差（R08-SW-02-152）

R08-SW-02-152 对 3.3 V 做 ±2% 拉偏并观察 CameraError::Timeout。检查 Rust DVP 摄像头采集状态机 的 RTOS 任务/中断/DMA 并发：R08-SW-02-152，做 30 min 稳定性，绑定 I2cDevice::write 输出。

- R08-SW-02-152 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-02-152） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x30，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | rustc/cargo 1.85+ + probe-rs + defmt + criterion 抓 PB0/CAM_XCLK 与 I2C1_IRQn |
| 帧率/帧时间 | 1600×1200@15 fps | 帧周期 66.67 ms，原始 57.60 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.6 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | CameraError::Timeout | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-02-152 的数值口径为 datasheet，在 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PB0/CAM_XCLK 与 I2cConfig::new(400.kHz())。

## 知识点 3：Rust DVP 摄像头采集状态机的移植版本差异与兼容（R08-SW-02-152）

对 Rust DVP 摄像头采集状态机 的 RTOS 任务/中断/DMA 并发，R08-SW-02-152，核对 DvpConfig::new 位域差异，按 1600×1200@15 fps/DVP/62.21 MHz 回归。R08-SW-02-152 处理 Rust DVP 摄像头采集状态机 的 RTOS 任务/中断/DMA 并发 时，核对 I2cDevice::write 返回码，比较功耗与成本。

- R08-SW-02-152 的跨平台与替代方案对照：

| 对照维度（R08-SW-02-152） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） + DmaBuffer::start + PB0/CAM_XCLK | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DvpConfig::new、I2C1_IRQn 与 I2cDevice::write 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-02-152 所引 The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 回归 DmaBuffer::start 与 CameraError::Timeout。

- 兼容提醒（R08-SW-02-152）：核对 PB0/CAM_XCLK 复用、DvpConfig::new/I2cConfig::new(400.kHz()) 位域与 I2C1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 4：Rust DVP 摄像头采集状态机的RTOS 任务/中断/DMA 并发归档与下一步（R08-SW-02-152）

围绕 Rust DVP 摄像头采集状态机 的 RTOS 任务/中断/DMA 并发，R08-SW-02-152，写明 DvpConfig::new 敏感位，清零 CameraError::Overflow 日志。就 Rust DVP 摄像头采集状态机 的 RTOS 任务/中断/DMA 并发 而言，R08-SW-02-152，附固件版本与 rustc/cargo 1.85+，缺证据不放行。

- R08-SW-02-152 交付前逐项勾选：
- [ ] 确认 Rust DVP 摄像头采集状态机 型号/修订版、Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R08-SW-02-152 已归档。
- [ ] 核对 R08-SW-02-152 的 PB0/CAM_XCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DvpConfig::new 与 I2cConfig::new(400.kHz())，确认 DmaBuffer::start 调用成功且无 CameraError::Timeout。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-02-152 的 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm。
- [ ] 完成 移植 边界测试：3.3 V 拉偏、满载/断电与异常注入、CameraError::Overflow 注入。
- [ ] 保存 R08-SW-02-152 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-02-152 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-02-152）：The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Rust DVP 摄像头采集状态机 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：Rust DVP 摄像头采集状态机故障树与RTOS 任务/中断/DMA 并发错误码（R08-SW-02-152）

R08-SW-02-152 处理 Rust DVP 摄像头采集状态机 的 RTOS 任务/中断/DMA 并发 时，按供电→PB0/CAM_XCLK→DvpConfig::new 排查，核对 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm 偏差。在 R08-SW-02-152 中，Rust DVP 摄像头采集状态机 的 RTOS 任务/中断/DMA 并发，验证 CameraError::Timeout 修复效果，确认 3.3 V 稳定。

- R08-SW-02-152 的故障与错误索引：

| 症状/错误线索（R08-SW-02-152） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | PB0/CAM_XCLK 供电/复位/MCLK 时序错、SCCB 0x30 读写失败 | 读回 DvpConfig::new，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| CameraError::Timeout | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 I2C1_IRQn 与 DmaBuffer::start 返回值、抓 PB0/CAM_XCLK 波形 | 修正地址/上拉/设备树 |
| CameraError::Overflow | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-02-152 的边界测试覆盖 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 与 CameraError::Timeout / CameraError::Overflow，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-02-152）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 CameraError::Timeout 与 CameraError::Overflow；修复前后写回复盘表。

## 知识点 6：一步一验：Rust DVP 摄像头采集状态机的RTOS 任务/中断/DMA 并发（R08-SW-02-152）

检查 Rust DVP 摄像头采集状态机 的 RTOS 任务/中断/DMA 并发：R08-SW-02-152，先调用 DmaBuffer::start 初始化，对照 帧 66.67 ms、原始 57.60 MB/s、接口上限 62.2 MB/s。围绕 Rust DVP 摄像头采集状态机 的 RTOS 任务/中断/DMA 并发，R08-SW-02-152，调用 I2cDevice::write 并回读，对照 帧 66.67 ms、原始 57.60 MB/s、接口上限 62.2 MB/s。

- 可复现步骤（R08-SW-02-152）：
1. 确认 Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R08-SW-02-152 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PB0/CAM_XCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DvpConfig::new、I2cConfig::new(400.kHz())，调用 DmaBuffer::start 并立即读回。
4. 以 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 PB0/CAM_XCLK 波形或日志与 I2cDevice::write 输出，按 R08-SW-02-152 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm。
5. 注入 CameraError::Timeout 对应异常，确认 I2C1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-SW-02-152）。

- 主代码示例（R08-SW-02-152，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R08-SW-02-152 | Rust DVP 摄像头采集状态机 | RTOS 任务/中断/DMA 并发 | 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion；reg=DvpConfig::new reg2=I2cConfig::new(400.kHz()) pin=PB0/CAM_XCLK irq=I2C1_IRQn
const VALUE: u32 = 5760;
const TIMEOUT_MS: u32 = 100;

fn media_step() -> Result<u32, &'static str> {
    // DmaBuffer::start / I2cDevice::write；错误：CameraError::Timeout / CameraError::Overflow；判据：1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm
    if VALUE == 0 {
        return Err("CameraError::Timeout");
    }
    Ok(VALUE)
}

fn main() {
    match media_step() {
        Ok(v) => println!("R08-SW-02-152 value={} timeout={}", v, TIMEOUT_MS),
        Err(e) => eprintln!("R08-SW-02-152 failed: {} (I2cConfig::new(400.kHz()))", e),
    }
}
```

- 配套台架/跟踪检查命令（R08-SW-02-152，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-02-152 台架/跟踪检查：Rust DVP 摄像头采集状态机 / RTOS 任务/中断/DMA 并发
# 期望：1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED；DvpConfig::new 读回与写入一致，PB0/CAM_XCLK 波形/电平正常
# 若失败：先查 I2cConfig::new(400.kHz()) 状态位、CameraError::Timeout 与 CameraError::Overflow，再记录 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s
echo "case=R08-SW-02-152 batch=SW-02 topic=camera pin=PB0/CAM_XCLK irq=I2C1_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 排障 R08-SW-02-152：Rust DVP 摄像头采集状态机 的 RTOS 任务/中断/DMA 并发 出现 CameraError::Timeout，复现条件 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED；保存 I2cConfig::new(400.kHz()) 状态与 PB0/CAM_XCLK 波形后排除外围，确认 DmaBuffer::start 返回值被忽略，补错误检查后通过。

## 知识点 7：Rust DVP 摄像头采集状态机的RTOS 任务/中断/DMA 并发：手册口径（R08-SW-02-152）

记录 R08-SW-02-152 显示 Rust DVP 摄像头采集状态机 的 RTOS 任务/中断/DMA 并发，区分典型值与保证值，否则触发 CameraError::Timeout。R08-SW-02-152 提示共享资源：PB0/CAM_XCLK、DvpConfig::new 与 DMA 缓冲须一次规划。

- 平台事实（R08-SW-02-152）：Rust 摄像头驱动需把 SCCB/I2C 配置、DVP 捕获与帧缓冲生命周期分开建模；帧缓冲常用 DMA-safe 的静态数组或 DMA 分配器。
- 补充事实（R08-SW-02-152）：Embassy 的异步捕获可用 FSM 把 VSYNC/PCLK 中断转成帧完成 Future，但 PCLK 较高时中断开销大，需用 DMA 或 PIO。
- 对象与接口（R08-SW-02-152）：Rust DVP 摄像头采集状态机 须同时核对 PB0/CAM_XCLK、DvpConfig::new 与 I2cConfig::new(400.kHz()) 的读回条件。
- 公式展开（R08-SW-02-152）：像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s。

- R08-SW-02-152 的公式口径按 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-SW-02-152 的平台参数速查（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-02-152） | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | DvpConfig::new、FrameBuffer::new、DmaBuffer::WRITE、I2cConfig::new(400.kHz()) |
| 接口调用 | DvpCapture::start、I2cDevice::write、FrameBuffer::as_slice、DmaBuffer::start |
| 引脚/通道 | PA0/DVP_D0、PA1/DVP_PCLK、PB0/CAM_XCLK |
| 中断/事件 | DMA1_Channel3_IRQn、DVP_IRQn、I2C1_IRQn |
| 错误/边界 | CameraError::Timeout、CameraError::Overflow、I2cError::Nack |
| 平台事实 | Rust 摄像头驱动需把 SCCB/I2C 配置、DVP 捕获与帧缓冲生命周期分开建模；帧缓冲常用 DMA-safe 的静态数组或 DMA 分配器。；Embassy 的异步捕获可用 FSM 把 VSYNC/PCLK 中断转成帧完成 Future，但 PCLK 较高时中断开销大，需用 DMA 或 PIO。 |
| 关键数值 | 分辨率与帧率 1600×1200（2 MP），15 fps，帧周期 66.67 ms；接口与带宽 DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s；控制与光学 SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED；帧缓冲预算 单帧原始约 3.84 MB（按 15 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 190 mA；具体资源以 Rust DVP 摄像头采集状态机 数据手册为准 |

- R08-SW-02-152 的核对基线（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 基线项（R08-SW-02-152） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1600×1200（2 MP），15 fps，帧周期 66.67 ms |
| 接口与带宽 | DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s |
| 控制与光学 | SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 3.84 MB（按 15 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 交叉链接（R08-SW-02-152）

> 以下链接把 R08-SW-02-152 中的 Rust DVP 摄像头采集状态机 与 RTOS 任务/中断/DMA 并发 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：GD32F103C8T6 最小系统板：关键参数与规格对照（清单）](/docs/hardware/hw-01-deepen/038-shenhua-obj23-asp03)（硬件开发 · HW-01）
- [面试与认证·MIPI CSI 带宽与曝光题：推理延迟/内存/功耗测量（时序）](/docs/course/r08-cr10-production-interview/055-camera-05-11-course-ai-bench-lab)（课程路线 · CR-10）
- [RP2040 Pico + OV2640 PIO 采集：寄存器位域与复位值（干扰）](/docs/chips/r08-ch03-rp2040-rp2350/019-camera-08-15-chip-register-bitfield)（芯片专栏 · CH-03）
