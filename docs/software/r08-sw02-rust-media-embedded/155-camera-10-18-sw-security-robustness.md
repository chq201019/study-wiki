---
category: software
description: Rust MIPI CSI 摄像头 I2C 配置的安全/鲁棒性与异常恢复：面向 SW-02 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-02-201）。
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
- topic/mipi
- mipi
- topic/mipi-csi
- mipi-csi
- topic/lens
- lens
- platform/rust
- new
title: Rust MIPI CSI 摄像头 I2C 配置：安全/鲁棒性与异常恢复（驱动）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Rust MIPI CSI 摄像头 I2C 配置：安全/鲁棒性与异常恢复（驱动）

> 范围声明：R08-SW-02-201 只覆盖 Rust MIPI CSI 摄像头 I2C 配置 的 安全/鲁棒性与异常恢复，寄存器、引脚与多媒体参数按 Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 文档 2026-12-17 口径列出。

R08-SW-02-201 索引：sw-security-robustness；安全/鲁棒性与异常恢复；驱动；Rust MIPI CSI 摄像头 I2C 配置；I2cConfig::new(400.kHz())；DmaBuffer::WRITE；FrameBuffer::as_slice；DmaBuffer::start；PA1/DVP_PCLK；I2C1_IRQn；CameraError::Timeout；18b6f8fa56c8；校验 088f773865fae7baeec96de2；指纹 3e46ceb317d92a1f4d99dc6d。 0x088f773865fae7baeec96de2 0x3e46ceb317d92a1f4d99dc6d 0x18b6f8fa56c8 0x088f773865fa18b6f8。

## 知识点 1：Rust MIPI CSI 摄像头 I2C 配置的安全/鲁棒性与异常恢复：驱动适用条件（R08-SW-02-201）

就 Rust MIPI CSI 摄像头 I2C 配置 的 安全/鲁棒性与异常恢复 而言，R08-SW-02-201，区分手册值与台架值，满足 ±0.5% 容差。按 R08-SW-02-201 的复核，Rust MIPI CSI 摄像头 I2C 配置 的 安全/鲁棒性与异常恢复，固定 1920×1080@30 fps/CSI/74.08 MHz 边界，留 168 h 余量。

- 记录号：R08-SW-02-201；对象：Rust MIPI CSI 摄像头 I2C 配置（SW-02 / 摄像头与图像采集）。
- 关键约束：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 930 Mbps/lane，像素时钟 74.08 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；SCCB 寄存器表。
- 目标模式：驱动；主参考：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）。
- 核心判据：PA1/DVP_PCLK 波形、I2cConfig::new(400.kHz()) 读回与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 186.0 MB/s、焦距 3.1 mm 同时成立（R08-SW-02-201）。

- R08-SW-02-201 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust MIPI CSI 摄像头 I2C 配置（SW-02）：1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 930 Mbps/lane，像素时钟 74.08 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无；Raspberry Pi Camera V2 兼容；SCCB 寄存器表 |
| F2 关键条件 | 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×930 Mbps，80% 有效带宽 186.0 MB/s，像素时钟 74.08 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s |
| F3 寄存器/配置 | I2cConfig::new(400.kHz()) 与 DmaBuffer::WRITE；接口调用 FrameBuffer::as_slice / DmaBuffer::start |
| F4 引脚/通道 | PA1/DVP_PCLK；中断/事件 I2C1_IRQn |
| F5 异常与边界 | CameraError::Timeout；CameraError::Overflow |
| F6 公式/判据 | 像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×930×0.8/8=186.0 MB/s |
| F7 工具链/平台 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R08-SW-02-201 |
| F8 资料与版本 | The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Rust MIPI CSI 摄像头 I2C 配置常见失败模式与CameraError::Overflow（R08-SW-02-201）

遇到 Rust MIPI CSI 摄像头 I2C 配置 的 安全/鲁棒性与异常恢复 时，R08-SW-02-201，先查 CameraError::Timeout 与 CameraError::Overflow，补测 CameraError::Overflow 回归。R08-SW-02-201 处理 Rust MIPI CSI 摄像头 I2C 配置 的 安全/鲁棒性与异常恢复 时，查 DmaBuffer::WRITE 状态位，对照 Rust 2024 嵌入式多媒体 勘误。

- R08-SW-02-201 的故障与错误索引：

| 症状/错误线索（R08-SW-02-201） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | PA1/DVP_PCLK 供电/复位/MCLK 时序错、I2C 0x10 读写失败 | 读回 I2cConfig::new(400.kHz())，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| CameraError::Timeout | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 I2C1_IRQn 与 FrameBuffer::as_slice 返回值、抓 PA1/DVP_PCLK 波形 | 修正地址/上拉/设备树 |
| CameraError::Overflow | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 186.0 MB/s、焦距 3.1 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1920×1080、30 fps、CSI 2-lane/930 Mbps、PCLK 74.08 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-SW-02-201 的边界测试覆盖 1920×1080、30 fps、CSI 2-lane/930 Mbps、PCLK 74.08 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 与 CameraError::Timeout / CameraError::Overflow，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-02-201）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 CameraError::Timeout 与 CameraError::Overflow；修复前后写回复盘表。

## 知识点 3：代码路径：Rust MIPI CSI 摄像头 I2C 配置的安全/鲁棒性与异常恢复（R08-SW-02-201）

遇到 Rust MIPI CSI 摄像头 I2C 配置 的 安全/鲁棒性与异常恢复 时，R08-SW-02-201，先调用 FrameBuffer::as_slice 初始化，条件固定 1920×1080@30 fps/CSI/74.08 MHz。对 Rust MIPI CSI 摄像头 I2C 配置 的 安全/鲁棒性与异常恢复，R08-SW-02-201，固定 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane 930 Mbps/lane，像素时钟 74.08 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无 参数，失败进 CameraError::Timeout 分支。

- 可复现步骤（R08-SW-02-201）：
1. 确认 Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R08-SW-02-201 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA1/DVP_PCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2cConfig::new(400.kHz())、DmaBuffer::WRITE，调用 FrameBuffer::as_slice 并立即读回。
4. 以 1920×1080、30 fps、CSI 2-lane/930 Mbps、PCLK 74.08 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 条件触发数据流/采集/推理测试，保存 PA1/DVP_PCLK 波形或日志与 DmaBuffer::start 输出，按 R08-SW-02-201 记录 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 186.0 MB/s、焦距 3.1 mm。
5. 注入 CameraError::Timeout 对应异常，确认 I2C1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-SW-02-201）。

- 主代码示例（R08-SW-02-201，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R08-SW-02-201 | Rust MIPI CSI 摄像头 I2C 配置 | 安全/鲁棒性与异常恢复 | 1920×1080、30 fps、CSI 2-lane/930 Mbps、PCLK 74.08 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion；reg=I2cConfig::new(400.kHz()) reg2=DmaBuffer::WRITE pin=PA1/DVP_PCLK irq=I2C1_IRQn
const VALUE: u32 = 7776;
const TIMEOUT_MS: u32 = 100;

fn media_step() -> Result<u32, &'static str> {
    // FrameBuffer::as_slice / DmaBuffer::start；错误：CameraError::Timeout / CameraError::Overflow；判据：1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 186.0 MB/s、焦距 3.1 mm
    if VALUE == 0 {
        return Err("CameraError::Timeout");
    }
    Ok(VALUE)
}

fn main() {
    match media_step() {
        Ok(v) => println!("R08-SW-02-201 value={} timeout={}", v, TIMEOUT_MS),
        Err(e) => eprintln!("R08-SW-02-201 failed: {} (DmaBuffer::WRITE)", e),
    }
}
```

- 配套台架/跟踪检查命令（R08-SW-02-201，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-02-201 台架/跟踪检查：Rust MIPI CSI 摄像头 I2C 配置 / 安全/鲁棒性与异常恢复
# 期望：1920×1080、30 fps、CSI 2-lane/930 Mbps、PCLK 74.08 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无；I2cConfig::new(400.kHz()) 读回与写入一致，PA1/DVP_PCLK 波形/电平正常
# 若失败：先查 DmaBuffer::WRITE 状态位、CameraError::Timeout 与 CameraError::Overflow，再记录 1920×1080（8 MP），30 fps，MIPI CSI-2 2-lane×930 Mbps，80% 有效带宽 186.0 MB/s，像素时钟 74.08 MHz，I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无，帧周期 33.33 ms，原始数据率 77.76 MB/s
echo "case=R08-SW-02-201 batch=SW-02 topic=camera pin=PA1/DVP_PCLK irq=I2C1_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 现场 R08-SW-02-201：Rust MIPI CSI 摄像头 I2C 配置 的 驱动 版本首次运行报 CameraError::Timeout；检查发现 PA1/DVP_PCLK 复用与默认配置冲突、I2cConfig::new(400.kHz()) 写入顺序错误，按 DmaBuffer::start→FrameBuffer::as_slice 修正并复测。

## 知识点 4：Rust MIPI CSI 摄像头 I2C 配置放行清单与维护要点（R08-SW-02-201）

R08-SW-02-201 针对 Rust MIPI CSI 摄像头 I2C 配置 的 安全/鲁棒性与异常恢复，核对 2026-12-17 日期，归档 I2cConfig::new(400.kHz()) 转储。遇到 Rust MIPI CSI 摄像头 I2C 配置 的 安全/鲁棒性与异常恢复 时，R08-SW-02-201，加入 72 h 压测，核对 DmaBuffer::start 输出。

- R08-SW-02-201 交付前逐项勾选：
- [ ] 确认 Rust MIPI CSI 摄像头 I2C 配置 型号/修订版、Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R08-SW-02-201 已归档。
- [ ] 核对 R08-SW-02-201 的 PA1/DVP_PCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 I2cConfig::new(400.kHz()) 与 DmaBuffer::WRITE，确认 FrameBuffer::as_slice 调用成功且无 CameraError::Timeout。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-02-201 的 1920×1080、30 fps、CSI 2-lane/930 Mbps、PCLK 74.08 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 与 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 186.0 MB/s、焦距 3.1 mm。
- [ ] 完成 驱动 边界测试：3.3 V 拉偏、满载/断电与异常注入、CameraError::Overflow 注入。
- [ ] 保存 R08-SW-02-201 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-02-201 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-02-201）：The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Rust MIPI CSI 摄像头 I2C 配置 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：Rust MIPI CSI 摄像头 I2C 配置在带宽、功耗与成本间的权衡（R08-SW-02-201）

遇到 Rust MIPI CSI 摄像头 I2C 配置 的 安全/鲁棒性与异常恢复 时，R08-SW-02-201，记录 帧 33.33 ms、原始 77.76 MB/s、接口上限 186.0 MB/s 对照，复测 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 186.0 MB/s、焦距 3.1 mm。围绕 Rust MIPI CSI 摄像头 I2C 配置 的 安全/鲁棒性与异常恢复，R08-SW-02-201，核对 DmaBuffer::start 返回码，对照 DmaBuffer::start 能力。

- R08-SW-02-201 的跨平台与替代方案对照：

| 对照维度（R08-SW-02-201） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） + FrameBuffer::as_slice + PA1/DVP_PCLK | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 1920×1080@30 fps、帧 33.33 ms、原始 77.76 MB/s、上限 186.0 MB/s、焦距 3.1 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2cConfig::new(400.kHz())、I2C1_IRQn 与 DmaBuffer::start 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-02-201 所引 The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1920×1080、30 fps、CSI 2-lane/930 Mbps、PCLK 74.08 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 回归 FrameBuffer::as_slice 与 CameraError::Timeout。

- 兼容提醒（R08-SW-02-201）：核对 PA1/DVP_PCLK 复用、I2cConfig::new(400.kHz())/DmaBuffer::WRITE 位域与 I2C1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 6：安全/鲁棒性与异常恢复背后的I2cConfig::new(400.kHz())与1920×1080、30 fps、CSI 2-lane/930 Mbps、PCLK 74.08 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无（R08-SW-02-201）

遇到 Rust MIPI CSI 摄像头 I2C 配置 的 安全/鲁棒性与异常恢复 时，R08-SW-02-201，用 PA1/DVP_PCLK 解释 I2C1_IRQn，对照 Rust 2024 嵌入式多媒体 手册。在 R08-SW-02-201 中，Rust MIPI CSI 摄像头 I2C 配置 的 安全/鲁棒性与异常恢复，区分典型值与保证值，核对 DmaBuffer::start 语义。

- 平台事实（R08-SW-02-201）：Rust 摄像头驱动需把 SCCB/I2C 配置、DVP 捕获与帧缓冲生命周期分开建模；帧缓冲常用 DMA-safe 的静态数组或 DMA 分配器。
- 补充事实（R08-SW-02-201）：Embassy 的异步捕获可用 FSM 把 VSYNC/PCLK 中断转成帧完成 Future，但 PCLK 较高时中断开销大，需用 DMA 或 PIO。
- 对象与接口（R08-SW-02-201）：Rust MIPI CSI 摄像头 I2C 配置 须同时核对 PA1/DVP_PCLK、I2cConfig::new(400.kHz()) 与 DmaBuffer::WRITE 的读回条件。
- 公式展开（R08-SW-02-201）：像素=1920×1080=2073600；帧周期=1000/30=33.33 ms；RAW10 原始率=2073600×30×10/8/1e6=77.76 MB/s；CSI 有效带宽=2×930×0.8/8=186.0 MB/s。

- R08-SW-02-201 的公式口径按 1920×1080、30 fps、CSI 2-lane/930 Mbps、PCLK 74.08 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-02-201 的平台参数速查（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-02-201） | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | DvpConfig::new、FrameBuffer::new、DmaBuffer::WRITE、I2cConfig::new(400.kHz()) |
| 接口调用 | DvpCapture::start、I2cDevice::write、FrameBuffer::as_slice、DmaBuffer::start |
| 引脚/通道 | PA0/DVP_D0、PA1/DVP_PCLK、PB0/CAM_XCLK |
| 中断/事件 | DMA1_Channel3_IRQn、DVP_IRQn、I2C1_IRQn |
| 错误/边界 | CameraError::Timeout、CameraError::Overflow、I2cError::Nack |
| 平台事实 | Rust 摄像头驱动需把 SCCB/I2C 配置、DVP 捕获与帧缓冲生命周期分开建模；帧缓冲常用 DMA-safe 的静态数组或 DMA 分配器。；Embassy 的异步捕获可用 FSM 把 VSYNC/PCLK 中断转成帧完成 Future，但 PCLK 较高时中断开销大，需用 DMA 或 PIO。 |
| 关键数值 | 分辨率与帧率 1920×1080（8 MP），30 fps，帧周期 33.33 ms；接口与带宽 CSI 2-lane/930 Mbps，PCLK 74.08 MHz，原始 77.76 MB/s；控制与光学 I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无；帧缓冲预算 单帧原始约 2.59 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 150 mA；具体资源以 Rust MIPI CSI 摄像头 I2C 配置 数据手册为准 |

- R08-SW-02-201 的核对基线（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 基线项（R08-SW-02-201） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1920×1080（8 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | CSI 2-lane/930 Mbps，PCLK 74.08 MHz，原始 77.76 MB/s |
| 控制与光学 | I2C 0x10，焦距 3.1 mm，IR-CUT 有，补光 无 |
| 帧缓冲预算 | 单帧原始约 2.59 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 150 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 7：逻辑分析仪/示波器下的Rust MIPI CSI 摄像头 I2C 配置（R08-SW-02-201）

R08-SW-02-201 针对 Rust MIPI CSI 摄像头 I2C 配置 的 安全/鲁棒性与异常恢复，对 3.3 V 做 ±0.5% 拉偏，口径标 calculated。R08-SW-02-201 针对 Rust MIPI CSI 摄像头 I2C 配置 的 安全/鲁棒性与异常恢复，记录带宽与采样率，口径标 calculated。

- R08-SW-02-201 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-SW-02-201） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | I2C 0x10，CSI 2 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | rustc/cargo 1.85+ + probe-rs + defmt + criterion 抓 PA1/DVP_PCLK 与 I2C1_IRQn |
| 帧率/帧时间 | 1920×1080@30 fps | 帧周期 33.33 ms，原始 77.76 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.1 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 8 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | CameraError::Timeout | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-SW-02-201 的数值口径为 calculated，在 1920×1080、30 fps、CSI 2-lane/930 Mbps、PCLK 74.08 MHz、I2C 0x10、焦距 3.1 mm、IR-CUT 有、补光 无 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA1/DVP_PCLK 与 DmaBuffer::WRITE。

## 交叉链接（R08-SW-02-201）

> 以下链接把 R08-SW-02-201 中的 Rust MIPI CSI 摄像头 I2C 配置 与 安全/鲁棒性与异常恢复 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [TLV320AIC3104 Codec 模块：I2S/TDM 与 PDM 麦克风接口（高速）](/docs/hardware/r08-hw03-audio-hardware/166-audio-10-06-hw-i2s-pdm-interface)（硬件开发 · HW-03）
- [Rust 路线·I2S 音频播放器：项目里程碑与作品交付（验收）](/docs/course/r08-cr06-rust-media-route/013-audio-03-12-course-project-milestone)（课程路线 · CR-06）
- [ESP32-P4 + MIPI DSI 屏：寄存器位域与复位值（首例）](/docs/chips/r08-ch02-esp-media/026-display-05-15-chip-register-bitfield)（芯片专栏 · CH-02）
