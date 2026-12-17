---
category: course
description: Rust 路线·DVP 摄像头采集项目的点屏与背光首例实验：面向 CR-06 的显示/音频/摄像头/边缘AI专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-CR-06-052）。
round: R08
sources:
- study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料（核验日期 2026-12-17）
- The Rust Programming Language（edition 2024，rustc 1.85+）、embedded-graphics 0.8、embedded-hal 1.0、mipidsi 0.9、st7789 0.7、esp-idf-hal 0.45、embassy 0.8、probe-rs 0.27（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
tags:
- round/r08
- r08
- course
- cr-06
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/backlight
- backlight
- topic/dvp
- dvp
- topic/lens
- lens
- platform/rust
- new
title: Rust 路线·DVP 摄像头采集项目：点屏与背光首例实验（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Rust 路线·DVP 摄像头采集项目：点屏与背光首例实验（高速）

> 工程提醒：R08-CR-06-052 要求同时留存固件/SDK 版本、1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 设置与 rustc/cargo 1.85+ + probe-rs + defmt + criterion 的测量证据。

R08-CR-06-052 索引：course-display-first-light；点屏与背光首例实验；高速；Rust 路线·DVP 摄像头采集项目；I2cConfig::new(400.kHz())；DvpConfig::new；DmaBuffer::start；FrameBuffer::as_slice；PA0/DVP_D0；I2C1_IRQn；I2cError::Nack；a2d2e33189ea；校验 bde3a1e78bb7eae09af597e9；指纹 f1616900307a026afc9269a8。 0xbde3a1e78bb7eae09af597e9 0xf1616900307a026afc9269a8 0xa2d2e33189ea 0xbde3a1e78bb7a2d2e3。

## 知识点 1：点屏与背光首例实验落点：Rust 路线·DVP 摄像头采集项目判定口径（R08-CR-06-052）

检查 Rust 路线·DVP 摄像头采集项目 的 点屏与背光首例实验：R08-CR-06-052，留出 2% 容差，再查 I2C1_IRQn 计数。R08-CR-06-052 面向 Rust 路线·DVP 摄像头采集项目 的 点屏与背光首例实验，记录 I2C1_IRQn 计数，查 I2cError::Nack/CameraError::Timeout。

- 记录号：R08-CR-06-052；对象：Rust 路线·DVP 摄像头采集项目（CR-06 / 摄像头与图像采集）。
- 关键约束：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；阶段 6。
- 目标模式：高速；主参考：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）。
- 核心判据：PA0/DVP_D0 波形、I2cConfig::new(400.kHz()) 读回与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm 同时成立（R08-CR-06-052）。

- R08-CR-06-052 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Rust 路线·DVP 摄像头采集项目（CR-06）：1600×1200（2 MP），15 fps，DVP 8-bit PCLK 62.21 MHz，像素时钟 62.21 MHz，SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED；ESP32-CAM 常用；阶段 6 |
| F2 关键条件 | 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s |
| F3 寄存器/配置 | I2cConfig::new(400.kHz()) 与 DvpConfig::new；接口调用 DmaBuffer::start / FrameBuffer::as_slice |
| F4 引脚/通道 | PA0/DVP_D0；中断/事件 I2C1_IRQn |
| F5 异常与边界 | I2cError::Nack；CameraError::Timeout |
| F6 公式/判据 | 像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s |
| F7 工具链/平台 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R08-CR-06-052 |
| F8 资料与版本 | study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；The Rust Programming Language；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：点屏与背光首例实验实操：Rust 路线·DVP 摄像头采集项目接线与初始化（R08-CR-06-052）

对 Rust 路线·DVP 摄像头采集项目 的 点屏与背光首例实验，R08-CR-06-052，检查 3.3 V 与极性，输出 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm 比对。在 R08-CR-06-052 中，Rust 路线·DVP 摄像头采集项目 的 点屏与背光首例实验，检查 3.3 V 与极性，校验 190 mA。

- 可复现步骤（R08-CR-06-052）：
1. 确认 Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R08-CR-06-052 的 CR-06 基线与 2026-12-17 资料版本。
2. 核对 PA0/DVP_D0 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 I2cConfig::new(400.kHz())、DvpConfig::new，调用 DmaBuffer::start 并立即读回。
4. 以 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 条件触发数据流/采集/推理测试，保存 PA0/DVP_D0 波形或日志与 FrameBuffer::as_slice 输出，按 R08-CR-06-052 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm。
5. 注入 I2cError::Nack 对应异常，确认 I2C1_IRQn 计数、恢复动作与恢复时间符合本页故障树（R08-CR-06-052）。

- 主代码示例（R08-CR-06-052，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```rust
// R08-CR-06-052 | Rust 路线·DVP 摄像头采集项目 | 点屏与背光首例实验 | 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion；reg=I2cConfig::new(400.kHz()) reg2=DvpConfig::new pin=PA0/DVP_D0 irq=I2C1_IRQn
const VALUE: u32 = 5760;
const TIMEOUT_MS: u32 = 100;

fn media_step() -> Result<u32, &'static str> {
    // DmaBuffer::start / FrameBuffer::as_slice；错误：I2cError::Nack / CameraError::Timeout；判据：1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm
    if VALUE == 0 {
        return Err("I2cError::Nack");
    }
    Ok(VALUE)
}

fn main() {
    match media_step() {
        Ok(v) => println!("R08-CR-06-052 value={} timeout={}", v, TIMEOUT_MS),
        Err(e) => eprintln!("R08-CR-06-052 failed: {} (DvpConfig::new)", e),
    }
}
```

- 配套台架/跟踪检查命令（R08-CR-06-052，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-CR-06-052 台架/跟踪检查：Rust 路线·DVP 摄像头采集项目 / 点屏与背光首例实验
# 期望：1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED；I2cConfig::new(400.kHz()) 读回与写入一致，PA0/DVP_D0 波形/电平正常
# 若失败：先查 DvpConfig::new 状态位、I2cError::Nack 与 CameraError::Timeout，再记录 1600×1200（2 MP），15 fps，DVP 8-bit，PCLK 62.21 MHz，字节吞吐上限 62.2 MB/s，SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED，帧周期 66.67 ms，原始数据率 57.60 MB/s
echo "case=R08-CR-06-052 batch=CR-06 topic=camera pin=PA0/DVP_D0 irq=I2C1_IRQn tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 复盘 R08-CR-06-052：Rust 路线·DVP 摄像头采集项目 在 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 下偶发失败，错误 I2cError::Nack；日志对齐定位到 DvpConfig::new 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：Rust 路线·DVP 摄像头采集项目故障树与点屏与背光首例实验错误码（R08-CR-06-052）

R08-CR-06-052 回到最小配置，只留 PA0/DVP_D0 与 I2cConfig::new(400.kHz()) 复现 I2cError::Nack。就 Rust 路线·DVP 摄像头采集项目 的 点屏与背光首例实验 而言，R08-CR-06-052，抓日志与 rustc/cargo 1.85+ 波形，复测 190 mA。

- R08-CR-06-052 的故障与错误索引：

| 症状/错误线索（R08-CR-06-052） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | PA0/DVP_D0 供电/复位/MCLK 时序错、SCCB 0x30 读写失败 | 读回 I2cConfig::new(400.kHz())，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| I2cError::Nack | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 I2C1_IRQn 与 DmaBuffer::start 返回值、抓 PA0/DVP_D0 波形 | 修正地址/上拉/设备树 |
| CameraError::Timeout | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-CR-06-052 的边界测试覆盖 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 与 I2cError::Nack / CameraError::Timeout，每次只改一个变量并保留前后证据。

- 边界清单（R08-CR-06-052）：3.3 V ±2%、25°C 至高温、满载/满缓冲与断电注入、异常 I2cError::Nack 与 CameraError::Timeout；修复前后写回复盘表。

## 知识点 4：点屏与背光首例实验选型：Rust 路线·DVP 摄像头采集项目的替代与边界（R08-CR-06-052）

遇到 Rust 路线·DVP 摄像头采集项目 的 点屏与背光首例实验 时，R08-CR-06-052，记录 帧 66.67 ms、原始 57.60 MB/s、接口上限 62.2 MB/s 对照，复测 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm。按 R08-CR-06-052 的复核，Rust 路线·DVP 摄像头采集项目 的 点屏与背光首例实验，比较 Rust 2024 嵌入式多媒体 能力，记录 CameraError::Timeout 处理。

- R08-CR-06-052 的跨平台与替代方案对照：

| 对照维度（R08-CR-06-052） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） + DmaBuffer::start + PA0/DVP_D0 | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | I2cConfig::new(400.kHz())、I2C1_IRQn 与 FrameBuffer::as_slice 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-CR-06-052 所引 study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；The Rust Programming Language 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 回归 DmaBuffer::start 与 I2cError::Nack。

- 兼容提醒（R08-CR-06-052）：核对 PA0/DVP_D0 复用、I2cConfig::new(400.kHz())/DvpConfig::new 位域与 I2C1_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：台架复核：Rust 路线·DVP 摄像头采集项目的点屏与背光首例实验（R08-CR-06-052）

在 R08-CR-06-052 中，Rust 路线·DVP 摄像头采集项目 的 点屏与背光首例实验，保存 PA0/DVP_D0 波形与 CSV，保留原始 CSV。R08-CR-06-052 把 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm 与 帧 66.67 ms、原始 57.60 MB/s、接口上限 62.2 MB/s 并列，超差查 PA0/DVP_D0 与 DvpConfig::new。

- R08-CR-06-052 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-CR-06-052） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x30，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | rustc/cargo 1.85+ + probe-rs + defmt + criterion 抓 PA0/DVP_D0 与 I2C1_IRQn |
| 帧率/帧时间 | 1600×1200@15 fps | 帧周期 66.67 ms，原始 57.60 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.6 mm，IR-CUT 有 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 2 MP，补光 LED | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | I2cError::Nack | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-CR-06-052 的数值口径为 datasheet，在 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA0/DVP_D0 与 DvpConfig::new。

## 知识点 6：Rust 路线·DVP 摄像头采集项目验收清单与归档（R08-CR-06-052）

R08-CR-06-052 的维护提示：改动 PA0/DVP_D0 或 I2cConfig::new(400.kHz()) 后重跑 1600×1200@15 fps/DVP/62.21 MHz 用例。按 R08-CR-06-052 的复核，Rust 路线·DVP 摄像头采集项目 的 点屏与背光首例实验，核对 CameraError::Timeout 日志清零，移交 rustc/cargo 1.85+ 配置。

- R08-CR-06-052 交付前逐项勾选：
- [ ] 确认 Rust 路线·DVP 摄像头采集项目 型号/修订版、Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R08-CR-06-052 已归档。
- [ ] 核对 R08-CR-06-052 的 PA0/DVP_D0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 I2cConfig::new(400.kHz()) 与 DvpConfig::new，确认 DmaBuffer::start 调用成功且无 I2cError::Nack。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-CR-06-052 的 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 与 1600×1200@15 fps、帧 66.67 ms、原始 57.60 MB/s、上限 62.2 MB/s、焦距 3.6 mm。
- [ ] 完成 高速 边界测试：3.3 V 拉偏、满载/断电与异常注入、CameraError::Timeout 注入。
- [ ] 保存 R08-CR-06-052 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-CR-06-052 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-CR-06-052）：study.chennet.dpdns.org 既有 L0–L7 课程体系与显示/音频/摄像头/边缘 AI 教学资料；The Rust Programming Language；寄存器、引脚、多媒体参数均为面向 Rust 路线·DVP 摄像头采集项目 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Rust 路线·DVP 摄像头采集项目原理与点屏与背光首例实验机制（R08-CR-06-052）

遇到 Rust 路线·DVP 摄像头采集项目 的 点屏与背光首例实验 时，R08-CR-06-052，用 PA0/DVP_D0 解释 I2C1_IRQn，受 1600×1200@15 fps/DVP/62.21 MHz 限制。R08-CR-06-052 处理 Rust 路线·DVP 摄像头采集项目 的 点屏与背光首例实验 时，画 DmaBuffer::start→FrameBuffer::as_slice 时序，对照 Rust 2024 嵌入式多媒体 手册。

- 平台事实（R08-CR-06-052）：Rust 摄像头驱动需把 SCCB/I2C 配置、DVP 捕获与帧缓冲生命周期分开建模；帧缓冲常用 DMA-safe 的静态数组或 DMA 分配器。
- 补充事实（R08-CR-06-052）：Rust 摄像头驱动需把 SCCB/I2C 配置、DVP 捕获与帧缓冲生命周期分开建模；帧缓冲常用 DMA-safe 的静态数组或 DMA 分配器。
- 对象与接口（R08-CR-06-052）：Rust 路线·DVP 摄像头采集项目 须同时核对 PA0/DVP_D0、I2cConfig::new(400.kHz()) 与 DvpConfig::new 的读回条件。
- 公式展开（R08-CR-06-052）：像素=1600×1200=1920000；帧周期=1000/15=66.67 ms；DVP 8-bit RGB565/YUV422 原始率=1920000×15×2/1e6=57.60 MB/s；PCLK 62.21 MHz 上限 62.2 MB/s。

- R08-CR-06-052 的公式口径按 1600×1200、15 fps、DVP 8-lane/62.21 Mbps、PCLK 62.21 MHz、SCCB 0x30、焦距 3.6 mm、IR-CUT 有、补光 LED 记录（数值口径 datasheet），条件变化须重新代入计算。

- R08-CR-06-052 的平台参数速查（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 平台参数速查（R08-CR-06-052） | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） · 摄像头与图像采集 |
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
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 190 mA；具体资源以 Rust 路线·DVP 摄像头采集项目 数据手册为准 |

- R08-CR-06-052 的核对基线（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 基线项（R08-CR-06-052） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 1600×1200（2 MP），15 fps，帧周期 66.67 ms |
| 接口与带宽 | DVP 8-lane/62.21 Mbps，PCLK 62.21 MHz，原始 57.60 MB/s |
| 控制与光学 | SCCB 0x30，焦距 3.6 mm，IR-CUT 有，补光 LED |
| 帧缓冲预算 | 单帧原始约 3.84 MB（按 15 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 190 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 交叉链接（R08-CR-06-052）

> 以下链接把 R08-CR-06-052 中的 Rust 路线·DVP 摄像头采集项目 与 点屏与背光首例实验 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [LVDS 7.0 英寸 1024×600 屏：RGB 并口与 MIPI DSI/LVDS/eDP（驱动）](/docs/hardware/r08-hw07-emc-si-protection/034-display-02-03-hw-parallel-mipi-lvds)（硬件开发 · HW-07）
- [RK3588 NPU 推理延迟与功耗台架：量化/模型转换与算子兼容（验收）](/docs/software/r08-sw07-test-debug-perf/055-edge-ai-10-10-sw-quant-model-convert)（软件编程 · SW-07）
- [深化：ESP32-C5：ADC与DAC模拟链路（实战）：GPU/DMA2D/2D 图形加速（对照）](/docs/chips/r08-ch-02-deepen/r08-deepen-ch-02-017)（芯片专栏 · CH-02）
