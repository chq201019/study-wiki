---
category: software
deepened_batch: SW-02
deepened_from: software/sw-02-deepen/006-shenhua-obj05-asp24.md
deepened_in: 第2层R08
description: 《cargo test 测试：实战案例与落地步骤》的自动化测试/仿真与 CI：面向 SW-02 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-SW-02-025）。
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
- topic/production
- production
- platform/rust
- extra_deepen
title: 深化：cargo test 测试：实战案例与落地步骤：自动化测试/仿真与 CI（时序）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：cargo test 测试：实战案例与落地步骤：自动化测试/仿真与 CI（时序）

> 先看结论：《cargo test 测试：实战案例与落地步骤》 做 自动化测试/仿真与 CI 时，先量 PA5/SPI1_SCK 与 128×64 像素、I2C 0.4 MHz、19.6 Hz、1 bit、背光 3.3 V/12 mA、115 nit、触摸 无，再读 DisplayConfig::new/FrameBuffer::new 确认配置已生效（R08-SW-02-025）。

R08-SW-02-025 索引：sw-test-sim-ci；自动化测试/仿真与 CI；时序；《cargo test 测试：实战案例与落地步骤》；DisplayConfig::new；FrameBuffer::new；FrameBuffer::flush；Display::set_pixel；PA5/SPI1_SCK；SysTick；DisplayError::Bus；293a3550f05a；校验 dc8a9db1b763311e8fc67ab8；指纹 7059473dbf1f88685e0a8ae6。 0xdc8a9db1b763311e8fc67ab8 0x7059473dbf1f88685e0a8ae6 0x293a3550f05a 0xdc8a9db1b763293a35。

## 知识点 1：《cargo test 测试：实战案例与落地步骤》的自动化测试/仿真与 CI：时序适用条件（R08-SW-02-025）

对 《cargo test 测试：实战案例与落地步骤》 的 自动化测试/仿真与 CI，R08-SW-02-025，区分手册值与台架值，并记录 DisplayError::Bus。按 R08-SW-02-025 的复核，《cargo test 测试：实战案例与落地步骤》 的 自动化测试/仿真与 CI，建立 《cargo test 测试：实战案例与落地步骤》 基线，满足 ±0.5% 容差。

- 记录号：R08-SW-02-025；对象：《cargo test 测试：实战案例与落地步骤》（SW-02 / 显示与图形接口）。
- 关键约束：落地案例按需求拆解、方案对比、最小验证、逐步集成、测试验收、上线复盘的顺序推进，每一阶段都有可演示产物和明确退出条件；对cargo test 测试而言，实战案例与落地步骤不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R08 参照模块：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 19.6 Hz，1 bpp，背光 3.3 V/12 mA，亮度 115 nit，触摸 无；SSD1306，页缓冲刷新；DrawTarget 与 I2C。
- 目标模式：时序；主参考：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）。
- 核心判据：PA5/SPI1_SCK 波形、DisplayConfig::new 读回与 帧 1024 B、51.02 ms、0.02 MB/s、背光 40 mW、亮度 115 nit 同时成立（R08-SW-02-025）。

- R08-SW-02-025 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 《cargo test 测试：实战案例与落地步骤》（SW-02）：落地案例按需求拆解、方案对比、最小验证、逐步集成、测试验收、上线复盘的顺序推进，每一阶段都有可演示产物和明确退出条件；对cargo test 测试而言，实战案例与落地步骤不是孤立步骤，而是贯穿选型、搭建、验证和复盘的完整闭环；R08 参照模块：128×64（0.96 英寸），I2C 时钟 0.4 MHz（400 kHz），刷新 19.6 Hz，1 bpp，背光 3.3 V/12 mA，亮度 115 nit，触摸 无；SSD1306，页缓冲刷新；DrawTarget 与 I2C |
| F2 关键条件 | 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 19.6 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 51.02 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 115 nit，背光 40 mW |
| F3 寄存器/配置 | DisplayConfig::new 与 FrameBuffer::new；接口调用 FrameBuffer::flush / Display::set_pixel |
| F4 引脚/通道 | PA5/SPI1_SCK；中断/事件 SysTick |
| F5 异常与边界 | DisplayError::Bus；EmbeddedHalError |
| F6 公式/判据 | 像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/19.6=51.02 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×12 mA=40 mW |
| F7 工具链/平台 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；rustc/cargo 1.85+ + probe-rs + defmt + criterion；记录号 R08-SW-02-025 |
| F8 资料与版本 | The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：一步一验：《cargo test 测试：实战案例与落地步骤》的自动化测试/仿真与 CI（R08-SW-02-025）

对 《cargo test 测试：实战案例与落地步骤》 的 自动化测试/仿真与 CI，R08-SW-02-025，检查 3.3 V 与极性，保留 FrameBuffer::flush/Display::set_pixel 调用。就 《cargo test 测试：实战案例与落地步骤》 的 自动化测试/仿真与 CI 而言，R08-SW-02-025，保存 PA5/SPI1_SCK 波形，检查 PA5/SPI1_SCK 与 FrameBuffer::new。

- 可复现步骤（R08-SW-02-025）：
1. 确认 Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链（rustc/cargo 1.85+ + probe-rs + defmt + criterion）版本与目标型号，记录 R08-SW-02-025 的 SW-02 基线与 2026-12-17 资料版本。
2. 核对 PA5/SPI1_SCK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 DisplayConfig::new、FrameBuffer::new，调用 FrameBuffer::flush 并立即读回。
4. 以 128×64 像素、I2C 0.4 MHz、19.6 Hz、1 bit、背光 3.3 V/12 mA、115 nit、触摸 无 条件触发数据流/采集/推理测试，保存 PA5/SPI1_SCK 波形或日志与 Display::set_pixel 输出，按 R08-SW-02-025 记录 帧 1024 B、51.02 ms、0.02 MB/s、背光 40 mW、亮度 115 nit。
5. 注入 DisplayError::Bus 对应异常，确认 SysTick 计数、恢复动作与恢复时间符合本页故障树（R08-SW-02-025）。

- 主代码示例（R08-SW-02-025，语言/平台与围栏标注一致，参数为 calculated 口径）：

```rust
// R08-SW-02-025 | 《cargo test 测试：实战案例与落地步骤》 | 自动化测试/仿真与 CI | 128×64 像素、I2C 0.4 MHz、19.6 Hz、1 bit、背光 3.3 V/12 mA、115 nit、触摸 无（Rust 2024, rustc 1.85+）
// 平台：Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal）；工具链：rustc/cargo 1.85+ + probe-rs + defmt + criterion；reg=DisplayConfig::new reg2=FrameBuffer::new pin=PA5/SPI1_SCK irq=SysTick
const VALUE: u32 = 1024;
const TIMEOUT_MS: u32 = 100;

fn media_step() -> Result<u32, &'static str> {
    // FrameBuffer::flush / Display::set_pixel；错误：DisplayError::Bus / EmbeddedHalError；判据：帧 1024 B、51.02 ms、0.02 MB/s、背光 40 mW、亮度 115 nit
    if VALUE == 0 {
        return Err("DisplayError::Bus");
    }
    Ok(VALUE)
}

fn main() {
    match media_step() {
        Ok(v) => println!("R08-SW-02-025 value={} timeout={}", v, TIMEOUT_MS),
        Err(e) => eprintln!("R08-SW-02-025 failed: {} (FrameBuffer::new)", e),
    }
}
```

- 配套台架/跟踪检查命令（R08-SW-02-025，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-SW-02-025 台架/跟踪检查：《cargo test 测试：实战案例与落地步骤》 / 自动化测试/仿真与 CI
# 期望：128×64 像素、I2C 0.4 MHz、19.6 Hz、1 bit、背光 3.3 V/12 mA、115 nit、触摸 无；DisplayConfig::new 读回与写入一致，PA5/SPI1_SCK 波形/电平正常
# 若失败：先查 FrameBuffer::new 状态位、DisplayError::Bus 与 EmbeddedHalError，再记录 128×64（0.96 英寸）I2C，时钟 0.4 MHz，刷新 19.6 Hz，1 bpp，帧 1024 B（1.0 KB），帧周期 51.02 ms，原始像素率 0.02 MB/s，链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps，亮度 115 nit，背光 40 mW
echo "case=R08-SW-02-025 batch=SW-02 topic=display pin=PA5/SPI1_SCK irq=SysTick tool=rustc/cargo 1.85+ + probe-rs + defmt + criterion"
```


> 排障 R08-SW-02-025：《cargo test 测试：实战案例与落地步骤》 的 自动化测试/仿真与 CI 出现 DisplayError::Bus，复现条件 128×64 像素、I2C 0.4 MHz、19.6 Hz、1 bit、背光 3.3 V/12 mA、115 nit、触摸 无；保存 FrameBuffer::new 状态与 PA5/SPI1_SCK 波形后排除外围，确认 FrameBuffer::flush 返回值被忽略，补错误检查后通过。

## 知识点 3：排错路径：自动化测试/仿真与 CI与FrameBuffer::new（R08-SW-02-025）

遇到 《cargo test 测试：实战案例与落地步骤》 的 自动化测试/仿真与 CI 时，R08-SW-02-025，先查 DisplayError::Bus 与 EmbeddedHalError，补测 EmbeddedHalError 回归。就 《cargo test 测试：实战案例与落地步骤》 的 自动化测试/仿真与 CI 而言，R08-SW-02-025，检查 DMA 缓冲所有权，避免盲换模块。

- R08-SW-02-025 的故障与错误索引：

| 症状/错误线索（R08-SW-02-025） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 白屏/背光不亮 | PA5/SPI1_SCK 复用、背光使能/升压未起、复位时序错 | 读回 DisplayConfig::new，量 3.3 V 与背光 PWM | 按上电顺序修复并回归 |
| DisplayError::Bus | SPI/I2C 模式错、CS/DC 接反、时钟超上限 | 查 SysTick 与 FrameBuffer::flush 返回值、抓 PA5/SPI1_SCK 波形 | 修正模式/时钟或降频 |
| EmbeddedHalError | 触摸 NAK、排线过长、帧缓冲/带宽不足 | 记录 128×64 像素、I2C 0.4 MHz、19.6 Hz、1 bit、背光 3.3 V/12 mA、115 nit、触摸 无 与帧周期 | 降分辨率、缩短排线或加缓冲 |
| 花屏/撕裂/闪烁 | 双缓冲竞争、DMA 未完成、PWM 调光频率低 | 测 帧 1024 B、51.02 ms、0.02 MB/s、背光 40 mW、亮度 115 nit 与 30 min 稳定性 | 改为 DMA 完成回调、提高调光频率 |

- R08-SW-02-025 的边界测试覆盖 128×64 像素、I2C 0.4 MHz、19.6 Hz、1 bit、背光 3.3 V/12 mA、115 nit、触摸 无 与 DisplayError::Bus / EmbeddedHalError，每次只改一个变量并保留前后证据。

- 边界清单（R08-SW-02-025）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 DisplayError::Bus 与 EmbeddedHalError；修复前后写回复盘表。

## 知识点 4：《cargo test 测试：实战案例与落地步骤》验收清单与归档（R08-SW-02-025）

围绕 《cargo test 测试：实战案例与落地步骤》 的 自动化测试/仿真与 CI，R08-SW-02-025，保存 DisplayError::Bus 失败现场，移交 rustc/cargo 1.85+ 配置。《cargo test 测试：实战案例与落地步骤》 的 自动化测试/仿真与 CI 在 R08-SW-02-025 里，建立 帧 1024 B、51.02 ms、0.02 MB/s、背光 40 mW、亮度 115 nit 月度回归，附 DisplayError::Bus 失败现场。

- R08-SW-02-025 交付前逐项勾选：
- [ ] 确认 《cargo test 测试：实战案例与落地步骤》 型号/修订版、Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） 工具链版本（rustc/cargo 1.85+ + probe-rs + defmt + criterion）与记录号 R08-SW-02-025 已归档。
- [ ] 核对 R08-SW-02-025 的 PA5/SPI1_SCK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 DisplayConfig::new 与 FrameBuffer::new，确认 FrameBuffer::flush 调用成功且无 DisplayError::Bus。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-SW-02-025 的 128×64 像素、I2C 0.4 MHz、19.6 Hz、1 bit、背光 3.3 V/12 mA、115 nit、触摸 无 与 帧 1024 B、51.02 ms、0.02 MB/s、背光 40 mW、亮度 115 nit。
- [ ] 完成 时序 边界测试：3.3 V 拉偏、满载/断电与异常注入、EmbeddedHalError 注入。
- [ ] 保存 R08-SW-02-025 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-SW-02-025 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-SW-02-025）：The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 《cargo test 测试：实战案例与落地步骤》 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：对照与取舍：《cargo test 测试：实战案例与落地步骤》的自动化测试/仿真与 CI（R08-SW-02-025）

对 《cargo test 测试：实战案例与落地步骤》 的 自动化测试/仿真与 CI，R08-SW-02-025，记录 帧 1024 B、51.02 ms/帧、0.02 MB/s、背光 40 mW 对照，评估 DisplayError::Bus 差异。对 《cargo test 测试：实战案例与落地步骤》 的 自动化测试/仿真与 CI，R08-SW-02-025，核对 DisplayError::Bus 处理差异，必要时降频/降载。

- R08-SW-02-025 的跨平台与替代方案对照：

| 对照维度（R08-SW-02-025） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） + FrameBuffer::flush + PA5/SPI1_SCK | rustc/cargo 1.85+ + probe-rs + defmt + criterion 验证 帧 1024 B、51.02 ms、0.02 MB/s、背光 40 mW、亮度 115 nit |
| 相邻方案 | SPI/I2C 小屏 vs RGB/MIPI DSI/LVDS/eDP | 小屏省引脚但带宽低；高速屏需差分/并口与时序预算 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | DisplayConfig::new、SysTick 与 Display::set_pixel 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-SW-02-025 所引 The Rust Programming Language；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 128×64 像素、I2C 0.4 MHz、19.6 Hz、1 bit、背光 3.3 V/12 mA、115 nit、触摸 无 回归 FrameBuffer::flush 与 DisplayError::Bus。

- 兼容提醒（R08-SW-02-025）：核对 PA5/SPI1_SCK 复用、DisplayConfig::new/FrameBuffer::new 位域与 SysTick 语义，升级后按同一组用例重跑。

## 知识点 6：《cargo test 测试：实战案例与落地步骤》原理：自动化测试/仿真与 CI与FrameBuffer::new（R08-SW-02-025）

就 《cargo test 测试：实战案例与落地步骤》 的 自动化测试/仿真与 CI 而言，R08-SW-02-025，映射到帧/样本/张量，口径为 2026-12-17。《cargo test 测试：实战案例与落地步骤》 的 自动化测试/仿真与 CI 在 R08-SW-02-025 里，从 DisplayConfig::new 位域入手，按 calculated 记录。

- 平台事实（R08-SW-02-025）：embedded-hal 1.0 的 SpiDevice/OutputPin 需实现事务边界，Rust 的类型系统可避免把 3.3 V 屏误配到 5 V 逻辑，但电气电平仍需硬件保证。
- 补充事实（R08-SW-02-025）：Rust embedded-graphics 0.8 通过 DrawTarget 抽象绘图，mipidsi/st7789 驱动把像素流写入 SPI；帧缓冲可用 embedded-graphics-simulator 在主机预览。
- 对象与接口（R08-SW-02-025）：《cargo test 测试：实战案例与落地步骤》 须同时核对 PA5/SPI1_SCK、DisplayConfig::new 与 FrameBuffer::new 的读回条件。
- 公式展开（R08-SW-02-025）：像素=128×64=8192；帧大小=8192×1/8=1024 B；帧周期=1000/19.6=51.02 ms；原始像素率=0.02 MB/s；链路 I2C 0.4 MHz 上限 0.040 MB/s，整帧上限 39.1 fps；背光功率=3.3 V×12 mA=40 mW。

- R08-SW-02-025 的公式口径按 128×64 像素、I2C 0.4 MHz、19.6 Hz、1 bit、背光 3.3 V/12 mA、115 nit、触摸 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-SW-02-025 的平台参数速查（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 平台参数速查（R08-SW-02-025） | Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal） · 显示与图形接口 |
| --- | --- |
| 寄存器/配置 | SpiConfig::MODE_0、DisplayConfig::new、FrameBuffer::new、DmaBuffer::WRITE |
| 接口调用 | DrawTarget::draw_iter、SpiDevice::write、Display::set_pixel、FrameBuffer::flush |
| 引脚/通道 | PA0/SPI1_NSS、PA5/SPI1_SCK、PB0/DC |
| 中断/事件 | SysTick、DMA1_Channel1_IRQn、SPI1_IRQn |
| 错误/边界 | DisplayError::Bus、DisplayError::Model、EmbeddedHalError |
| 平台事实 | Rust embedded-graphics 0.8 通过 DrawTarget 抽象绘图，mipidsi/st7789 驱动把像素流写入 SPI；帧缓冲可用 embedded-graphics-simulator 在主机预览。；embedded-hal 1.0 的 SpiDevice/OutputPin 需实现事务边界，Rust 的类型系统可避免把 3.3 V 屏误配到 5 V 逻辑，但电气电平仍需硬件保证。 |
| 关键数值 | 分辨率与面板 128×64，0.96 英寸，I2C，1 bpp，触摸 无；时钟与带宽 I2C 0.4 MHz，刷新 19.6 Hz，原始 0.02 MB/s，帧 1024 B；背光与亮度 3.3 V/12 mA（40 mW），亮度 115 nit；时序与判定 帧周期 51.02 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 72 mA；具体资源以 《cargo test 测试：实战案例与落地步骤》 数据手册为准 |

- R08-SW-02-025 的核对基线（Rust 2024 嵌入式多媒体（embedded-graphics/embedded-hal/esp-idf-hal），2026-12-17 资料口径）：

| 基线项（R08-SW-02-025） | 规格/条件 |
| --- | --- |
| 分辨率与面板 | 128×64，0.96 英寸，I2C，1 bpp，触摸 无 |
| 时钟与带宽 | I2C 0.4 MHz，刷新 19.6 Hz，原始 0.02 MB/s，帧 1024 B |
| 背光与亮度 | 3.3 V/12 mA（40 mW），亮度 115 nit |
| 时序与判定 | 帧周期 51.02 ms，单帧上限由 I2C 0.4 MHz 约束 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 72 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 7：逻辑分析仪/示波器下的《cargo test 测试：实战案例与落地步骤》（R08-SW-02-025）

《cargo test 测试：实战案例与落地步骤》 的 自动化测试/仿真与 CI 在 R08-SW-02-025 里，用 rustc/cargo 1.85+ 采样 帧 1024 B、51.02 ms、0.02 MB/s、背光 40 mW、亮度 115 nit，在 25±2°C 采样。检查 《cargo test 测试：实战案例与落地步骤》 的 自动化测试/仿真与 CI：R08-SW-02-025，做 30 min 稳定性，绑定 Display::set_pixel 输出。

- R08-SW-02-025 的测量/复核表（显示与图形接口，环境 25±2°C）：

| 测量项（R08-SW-02-025） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 上电/面板 ID | 128×64，I2C 0.4 MHz | 读 ID 与 无 触摸返回正常 | ID/坐标与手册一致 | rustc/cargo 1.85+ + probe-rs + defmt + criterion 抓 PA5/SPI1_SCK 与 SysTick |
| 刷新/帧时间 | 19.6 Hz，1 bpp | 帧 1024 B，帧周期 51.02 ms | ±5% 与无撕裂 | GPIO 帧标记 + 逻辑分析仪 |
| 带宽/像素率 | I2C 0.4 MHz | 0.02 MB/s（帧 1024 B、51.02 ms/帧、0.02 MB/s、背光 40 mW） | ≤链路/像素能力 | 连续刷彩条 + 计时 |
| 背光/亮度 | 3.3 V/12 mA | 40 mW，115 nit | 亮度均匀性 ≥80% | 色彩分析仪/照度计 |
| 边界/异常 | DisplayError::Bus | 复位、花屏、触摸 NAK 可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R08-SW-02-025 的数值口径为 calculated，在 128×64 像素、I2C 0.4 MHz、19.6 Hz、1 bit、背光 3.3 V/12 mA、115 nit、触摸 无 条件下用 rustc/cargo 1.85+ + probe-rs + defmt + criterion 复核；超差时按故障树核对 PA5/SPI1_SCK 与 FrameBuffer::new。

## 交叉链接（R08-SW-02-025）

> 以下链接把 R08-SW-02-025 中的 《cargo test 测试：实战案例与落地步骤》 与 自动化测试/仿真与 CI 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [INMP441 I2S MEMS 麦克风：量产校准与测试治具（低功耗）](/docs/hardware/r08-hw03-audio-hardware/080-audio-13-19-hw-production-calibration)（硬件开发 · HW-03）
- [Rust 路线·TFLite Micro FFI 推理：DVP/MIPI 摄像头采集实验（驱动）](/docs/course/r08-cr06-rust-media-route/007-edge-ai-07-08-course-camera-capture-lab)（课程路线 · CR-06）
- [STM32F429ZI + 5 英寸 RGB 屏（LTDC）：量产测试与配置烧录（时序）](/docs/chips/r08-ch01-stm32-media/010-display-03-19-chip-production-test)（芯片专栏 · CH-01）
- 原页互链：[cargo test 测试：实战案例与落地步骤](/docs/software/sw-02-deepen/006-shenhua-obj05-asp24)（同栏目基础页，R08 独立深化对应原页）
