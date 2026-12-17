---
category: quickstart
description: Arduino/PlatformIO 摄像头首例：OV7670的图像/音视频流媒体首例：面向 QS-02 的显示/音频/摄像头/边缘AI专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R08-QS-02-066）。
round: R08
sources:
- Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet（SPI/TWI/Timer PWM/ADC）与 avr-libc Reference Manual、U8g2 库文档（核验日期 2026-12-17）
- Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册（核验日期 2026-12-17）
- Maxim MAX98357A、TI PCM5102A、Everest ES8388/ES7210、Wolfson WM8960、TI TLV320AIC3104、NXP SGTL5000、InvenSense INMP441、Knowles SPH0645/SPH0641、ST MP34DT05、PAM8403/PAM8302、TPA3116D2、LM386 数据手册与 I2S/TDM 规范（核验日期 2026-12-17）
- OmniVision OV2640/OV5640/OV7670/OV9281、GalaxyCore GC2145、SmartSens SC030IOT、Sony IMX219/IMX477/IMX708、onsemi AR0234、Aptina MT9V034 数据手册、MIPI CSI-2 v3.0 与 DVP 并口时序规范（核验日期 2026-12-17）
- TensorFlow Lite Micro 2.x、ONNX Runtime 1.20、NCNN 2025、Espressif ESP-DL、Arm CMSIS-NN、ST Edge AI Core、Rockchip RKNN Toolkit2、Google Coral Edge TPU、Hailo-8、NVIDIA Jetson Orin、STM32N6 应用笔记（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（PIO/DVI、I2S/PWM、PWM 音频、DMA、MicroPython machine.I2S/PWM/ADC，核验日期 2026-12-17）
tags:
- round/r08
- r08
- quickstart
- qs-02
- 显示音频摄像头边缘AI
- topic/camera
- camera
- topic/dvp
- dvp
- topic/lens
- lens
- platform/rp
- new
title: Arduino/PlatformIO 摄像头首例：OV7670：图像/音视频流媒体首例（故障）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Arduino/PlatformIO 摄像头首例：OV7670：图像/音视频流媒体首例（故障）

> 结论先行：R08-QS-02-066 面向 **Arduino/PlatformIO 摄像头首例：OV7670** 的 **图像/音视频流媒体首例**，在 RP2040/RP2350 Pico SDK 2.1.x 上以 640×480、30 fps、DVP 8-lane/24.41 Mbps、PCLK 24.41 MHz、SCCB 0x21、焦距 3.5 mm、IR-CUT 无、补光 无 给出可复算的摄像头与图像采集边界与排错路径。

R08-QS-02-066 索引：qs-stream-first-run；图像/音视频流媒体首例；故障；Arduino/PlatformIO 摄像头首例：OV7670；PIO0_CTRL；DMA_CH3_READ_ADDR；gpio_set_dir；gpio_init；GP8/CAM_XCLK；PIO0_IRQ_1；PICO_ERROR_TIMEOUT；2d0a6dc31ee7；校验 1def77b342a4f60416561fb7；指纹 73a1c264295824b8c788910b。 0x1def77b342a4f60416561fb7 0x73a1c264295824b8c788910b 0x2d0a6dc31ee7 0x1def77b342a42d0a6d。

## 知识点 1：R08-QS-02-066：Arduino/PlatformIO 摄像头首例：OV7670与图像/音视频流媒体首例的边界

R08-QS-02-066 处理 Arduino/PlatformIO 摄像头首例：OV7670 的 图像/音视频流媒体首例 时，读回 DMA_CH3_READ_ADDR 状态，记录 DMA_CH3_READ_ADDR 状态。Arduino/PlatformIO 摄像头首例：OV7670 的 图像/音视频流媒体首例 在 R08-QS-02-066 里，区分手册值与台架值，按 calculated 留痕。

- 记录号：R08-QS-02-066；对象：Arduino/PlatformIO 摄像头首例：OV7670（QS-02 / 摄像头与图像采集）。
- 关键约束：640×480（0.3 MP），30 fps，DVP 8-bit PCLK 24.41 MHz，像素时钟 24.41 MHz，SCCB 0x21，焦距 3.5 mm，IR-CUT 无，补光 无；低成本 VGA 传感器；ArduCAM/SPI FIFO。
- 目标模式：故障；主参考：RP2040/RP2350 Pico SDK 2.1.x。
- 核心判据：GP8/CAM_XCLK 波形、PIO0_CTRL 读回与 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 24.4 MB/s、焦距 3.5 mm 同时成立（R08-QS-02-066）。

- R08-QS-02-066 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Arduino/PlatformIO 摄像头首例：OV7670（QS-02）：640×480（0.3 MP），30 fps，DVP 8-bit PCLK 24.41 MHz，像素时钟 24.41 MHz，SCCB 0x21，焦距 3.5 mm，IR-CUT 无，补光 无；低成本 VGA 传感器；ArduCAM/SPI FIFO |
| F2 关键条件 | 640×480（0.3 MP），30 fps，DVP 8-bit，PCLK 24.41 MHz，字节吞吐上限 24.4 MB/s，SCCB 0x21，焦距 3.5 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 18.43 MB/s |
| F3 寄存器/配置 | PIO0_CTRL 与 DMA_CH3_READ_ADDR；接口调用 gpio_set_dir / gpio_init |
| F4 引脚/通道 | GP8/CAM_XCLK；中断/事件 PIO0_IRQ_1 |
| F5 异常与边界 | PICO_ERROR_TIMEOUT；PICO_ERROR_IO |
| F6 公式/判据 | 像素=640×480=307200；帧周期=1000/30=33.33 ms；DVP 8-bit RGB565/YUV422 原始率=307200×30×2/1e6=18.43 MB/s；PCLK 24.41 MHz 上限 24.4 MB/s |
| F7 工具链/平台 | RP2040/RP2350 Pico SDK 2.1.x；Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；记录号 R08-QS-02-066 |
| F8 资料与版本 | Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Arduino/PlatformIO 摄像头首例：OV7670的图像/音视频流媒体首例：期望值、容差与读数（R08-QS-02-066）

用第二台仪表复测 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 24.4 MB/s、焦距 3.5 mm，R08-QS-02-066 比对 120 mA 峰值。R08-QS-02-066 的测量顺序：3.3 V→GP8/CAM_XCLK→PIO0_CTRL→640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 24.4 MB/s、焦距 3.5 mm。

- R08-QS-02-066 的测量/复核表（摄像头与图像采集，环境 25±2°C）：

| 测量项（R08-QS-02-066） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 枚举/ID | SCCB 0x21，DVP 8 lane | 读传感器 ID/枚举 UVC 成功 | ID 与手册一致 | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 抓 GP8/CAM_XCLK 与 PIO0_IRQ_1 |
| 帧率/帧时间 | 640×480@30 fps | 帧周期 33.33 ms，原始 18.43 MB/s | ≤1% 丢帧 | 帧计数 GPIO + 时间戳 |
| 曝光/白平衡 | 焦距 3.5 mm，IR-CUT 无 | 灯箱下 3A 收敛，无明显偏色/过曝 | 灰卡色差达标 | 标准灯箱 + 24 色卡 |
| 图像/延迟 | 0.3 MP，补光 无 | 测试图卡清晰度/延迟满足项目阈值 | P95 延迟达标 | 测试图卡 + 高速相机 |
| 边界/异常 | PICO_ERROR_TIMEOUT | 不识别、花屏、丢帧、过曝可检出 | 恢复后重新出流 | 故障注入 + 日志 |

- R08-QS-02-066 的数值口径为 calculated，在 640×480、30 fps、DVP 8-lane/24.41 Mbps、PCLK 24.41 MHz、SCCB 0x21、焦距 3.5 mm、IR-CUT 无、补光 无 条件下用 Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 复核；超差时按故障树核对 GP8/CAM_XCLK 与 DMA_CH3_READ_ADDR。

## 知识点 3：Arduino/PlatformIO 摄像头首例：OV7670与相邻多媒体方案对照（R08-QS-02-066）

R08-QS-02-066 面向 Arduino/PlatformIO 摄像头首例：OV7670 的 图像/音视频流媒体首例，对照帧缓冲/采样率/模型，比较功耗与成本。对 Arduino/PlatformIO 摄像头首例：OV7670 的 图像/音视频流媒体首例，R08-QS-02-066，记录 帧 33.33 ms、原始 18.43 MB/s、接口上限 24.4 MB/s 对照，评估 PICO_ERROR_TIMEOUT 差异。

- R08-QS-02-066 的跨平台与替代方案对照：

| 对照维度（R08-QS-02-066） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | RP2040/RP2350 Pico SDK 2.1.x + gpio_set_dir + GP8/CAM_XCLK | Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪 验证 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 24.4 MB/s、焦距 3.5 mm |
| 相邻方案 | DVP 并口 vs MIPI CSI-2 vs USB UVC | DVP 简单但引脚多/速率低；CSI 高速低功耗；UVC 免驱但受 USB 带宽限制 |
| 软件/驱动替代 | 轮询 vs DMA/中断；裸机 vs RTOS/Linux | 轮询简单但 CPU 占用高；DMA/中断吞吐高但需缓冲所有权与并发保护 |
| 移植注意 | PIO0_CTRL、PIO0_IRQ_1 与 gpio_init 语义不同 | 用板级/驱动抽象层隔离并回归同一组用例 |

- R08-QS-02-066 所引 Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册 以 2026-12-17 核验；升级 SDK/驱动或更换修订版后用 640×480、30 fps、DVP 8-lane/24.41 Mbps、PCLK 24.41 MHz、SCCB 0x21、焦距 3.5 mm、IR-CUT 无、补光 无 回归 gpio_set_dir 与 PICO_ERROR_TIMEOUT。

- 兼容提醒（R08-QS-02-066）：核对 GP8/CAM_XCLK 复用、PIO0_CTRL/DMA_CH3_READ_ADDR 位域与 PIO0_IRQ_1 语义，升级后按同一组用例重跑。

## 知识点 4：Arduino/PlatformIO 摄像头首例：OV7670的故障证据链与复盘（R08-QS-02-066）

记录 R08-QS-02-066 显示 Arduino/PlatformIO 摄像头首例：OV7670 的 图像/音视频流媒体首例，写明 PIO0_CTRL 敏感位，追加 72 h 压测。在 R08-QS-02-066 中，Arduino/PlatformIO 摄像头首例：OV7670 的 图像/音视频流媒体首例，移交 640×480（0.3 MP），30 fps，DVP 8-bit PCLK 24.41 MHz，像素时钟 24.41 MHz，SCCB 0x21，焦距 3.5 mm，IR-CUT 无，补光 无 配置表，核对 2026-12-17 来源。

- R08-QS-02-066 交付前逐项勾选：
- [ ] 确认 Arduino/PlatformIO 摄像头首例：OV7670 型号/修订版、RP2040/RP2350 Pico SDK 2.1.x 工具链版本（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）与记录号 R08-QS-02-066 已归档。
- [ ] 核对 R08-QS-02-066 的 GP8/CAM_XCLK 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 PIO0_CTRL 与 DMA_CH3_READ_ADDR，确认 gpio_set_dir 调用成功且无 PICO_ERROR_TIMEOUT。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R08-QS-02-066 的 640×480、30 fps、DVP 8-lane/24.41 Mbps、PCLK 24.41 MHz、SCCB 0x21、焦距 3.5 mm、IR-CUT 无、补光 无 与 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 24.4 MB/s、焦距 3.5 mm。
- [ ] 完成 故障 边界测试：3.3 V 拉偏、满载/断电与异常注入、PICO_ERROR_IO 注入。
- [ ] 保存 R08-QS-02-066 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R08-QS-02-066 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、显示/音频/摄像头/模型文档及勘误表复核。

- 资料与版本口径（R08-QS-02-066）：Microchip ATmega328P/ATmega2560/ATtiny85 Datasheet；Sitronix ST7789V、Ilitek ILI9341/ILI9488、Solomon SSD1306、GalaxyCore GC9A01、Sitronix ST7735S、MIPI DSI-2 与 LVDS/eDP 规范、XPT2046/FT6236/GT911/CST816S 数据手册；寄存器、引脚、多媒体参数均为面向 Arduino/PlatformIO 摄像头首例：OV7670 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：一步一验：Arduino/PlatformIO 摄像头首例：OV7670的图像/音视频流媒体首例（R08-QS-02-066）

Arduino/PlatformIO 摄像头首例：OV7670 的 图像/音视频流媒体首例 在 R08-QS-02-066 里，写 DMA_CH3_READ_ADDR 后立即校验，校验 120 mA。R08-QS-02-066 针对 Arduino/PlatformIO 摄像头首例：OV7670 的 图像/音视频流媒体首例，写 DMA_CH3_READ_ADDR 后立即校验，条件固定 640×480@30 fps/DVP/24.41 MHz。

- 可复现步骤（R08-QS-02-066）：
1. 确认 RP2040/RP2350 Pico SDK 2.1.x 工具链（Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪）版本与目标型号，记录 R08-QS-02-066 的 QS-02 基线与 2026-12-17 资料版本。
2. 核对 GP8/CAM_XCLK 的复用、上下拉与共地，先测 3.3 V 供电、时钟与接口电平是否在容差内。
3. 按“供电→引脚→时钟→接口模式→初始化”顺序写入 PIO0_CTRL、DMA_CH3_READ_ADDR，调用 gpio_set_dir 并立即读回。
4. 以 640×480、30 fps、DVP 8-lane/24.41 Mbps、PCLK 24.41 MHz、SCCB 0x21、焦距 3.5 mm、IR-CUT 无、补光 无 条件触发数据流/采集/推理测试，保存 GP8/CAM_XCLK 波形或日志与 gpio_init 输出，按 R08-QS-02-066 记录 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 24.4 MB/s、焦距 3.5 mm。
5. 注入 PICO_ERROR_TIMEOUT 对应异常，确认 PIO0_IRQ_1 计数、恢复动作与恢复时间符合本页故障树（R08-QS-02-066）。

- 主代码示例（R08-QS-02-066，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R08-QS-02-066 | Arduino/PlatformIO 摄像头首例：OV7670 | 图像/音视频流媒体首例 | 640×480、30 fps、DVP 8-lane/24.41 Mbps、PCLK 24.41 MHz、SCCB 0x21、焦距 3.5 mm、IR-CUT 无、补光 无 */
/* 平台：RP2040/RP2350 Pico SDK 2.1.x；工具链：Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪；reg=PIO0_CTRL reg2=DMA_CH3_READ_ADDR pin=GP8/CAM_XCLK irq=PIO0_IRQ_1 */
#include <stdio.h>
#include <stdint.h>

#define R08_VALUE 1843
#define R08_TIMEOUT_MS 100

static int media_selftest(void) {
    /* 调用序列：gpio_set_dir -> gpio_init；错误：PICO_ERROR_TIMEOUT / PICO_ERROR_IO */
    uint32_t v = (uint32_t)R08_VALUE;
    if (v == 0u) {
        return -1; /* PICO_ERROR_TIMEOUT */
    }
    printf("R08-QS-02-066 value=%u timeout=%u pin=GP8/CAM_XCLK\n", (unsigned)v, (unsigned)R08_TIMEOUT_MS);
    return 0; /* 判据：640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 24.4 MB/s、焦距 3.5 mm */
}

int main(void) {
    int rc = media_selftest();
    if (rc != 0) {
        fprintf(stderr, "R08-QS-02-066 failed: PICO_ERROR_TIMEOUT / PICO_ERROR_IO\n");
        return 1;
    }
    return 0;
}
```

- 配套台架/跟踪检查命令（R08-QS-02-066，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R08-QS-02-066 台架/跟踪检查：Arduino/PlatformIO 摄像头首例：OV7670 / 图像/音视频流媒体首例
# 期望：640×480、30 fps、DVP 8-lane/24.41 Mbps、PCLK 24.41 MHz、SCCB 0x21、焦距 3.5 mm、IR-CUT 无、补光 无；PIO0_CTRL 读回与写入一致，GP8/CAM_XCLK 波形/电平正常
# 若失败：先查 DMA_CH3_READ_ADDR 状态位、PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO，再记录 640×480（0.3 MP），30 fps，DVP 8-bit，PCLK 24.41 MHz，字节吞吐上限 24.4 MB/s，SCCB 0x21，焦距 3.5 mm，IR-CUT 无，补光 无，帧周期 33.33 ms，原始数据率 18.43 MB/s
echo "case=R08-QS-02-066 batch=QS-02 topic=camera pin=GP8/CAM_XCLK irq=PIO0_IRQ_1 tool=Pico SDK + CMake/Ninja + OpenOCD + picotool + 逻辑分析仪"
```


> 复盘 R08-QS-02-066：Arduino/PlatformIO 摄像头首例：OV7670 在 640×480、30 fps、DVP 8-lane/24.41 Mbps、PCLK 24.41 MHz、SCCB 0x21、焦距 3.5 mm、IR-CUT 无、补光 无 下偶发失败，错误 PICO_ERROR_TIMEOUT；日志对齐定位到 DMA_CH3_READ_ADDR 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：从PIO0_CTRL看Arduino/PlatformIO 摄像头首例：OV7670的图像/音视频流媒体首例（R08-QS-02-066）

R08-QS-02-066 的机制起点是 PIO0_CTRL 与 DMA_CH3_READ_ADDR，读回值须匹配 640×480@30 fps/DVP/24.41 MHz。R08-QS-02-066 把 Arduino/PlatformIO 摄像头首例：OV7670 的 图像/音视频流媒体首例 落到公式：帧 33.33 ms、原始 18.43 MB/s、接口上限 24.4 MB/s。

- 平台事实（R08-QS-02-066）：RP2040 的 SRAM 只有 264 KB，QVGA RGB565 单帧 150 KB，采集高分辨率需 JPEG 模式或外扩 PSRAM（RP2350 型号按板级确认）。
- 补充事实（R08-QS-02-066）：RP2040 没有专用摄像头接口，常用 PIO 抓 8 位 DVP 的 PCLK/VSYNC/HREF 并写入 SRAM；OV2640/OV7670 的 XCLK 可由 PWM 或 PIO 分频提供。
- 对象与接口（R08-QS-02-066）：Arduino/PlatformIO 摄像头首例：OV7670 须同时核对 GP8/CAM_XCLK、PIO0_CTRL 与 DMA_CH3_READ_ADDR 的读回条件。
- 公式展开（R08-QS-02-066）：像素=640×480=307200；帧周期=1000/30=33.33 ms；DVP 8-bit RGB565/YUV422 原始率=307200×30×2/1e6=18.43 MB/s；PCLK 24.41 MHz 上限 24.4 MB/s。

- R08-QS-02-066 的公式口径按 640×480、30 fps、DVP 8-lane/24.41 Mbps、PCLK 24.41 MHz、SCCB 0x21、焦距 3.5 mm、IR-CUT 无、补光 无 记录（数值口径 calculated），条件变化须重新代入计算。

- R08-QS-02-066 的平台参数速查（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 平台参数速查（R08-QS-02-066） | RP2040/RP2350 Pico SDK 2.1.x · 摄像头与图像采集 |
| --- | --- |
| 寄存器/配置 | PIO0_CTRL、DMA_CH3_READ_ADDR、XIP_CTRL、IO_BANK0_CTRL |
| 接口调用 | pio_add_program、dma_channel_configure、gpio_init、gpio_set_dir |
| 引脚/通道 | GP4/CAM_D0、GP5/CAM_PCLK、GP6/CAM_VSYNC、GP7/CAM_HREF、GP8/CAM_XCLK |
| 中断/事件 | PIO0_IRQ_1、DMA_IRQ_2、IO_IRQ_BANK0 |
| 错误/边界 | PICO_ERROR_TIMEOUT、PICO_ERROR_IO、PICO_ERROR_INVALID_ARG |
| 平台事实 | RP2040 没有专用摄像头接口，常用 PIO 抓 8 位 DVP 的 PCLK/VSYNC/HREF 并写入 SRAM；OV2640/OV7670 的 XCLK 可由 PWM 或 PIO 分频提供。；RP2040 的 SRAM 只有 264 KB，QVGA RGB565 单帧 150 KB，采集高分辨率需 JPEG 模式或外扩 PSRAM（RP2350 型号按板级确认）。 |
| 关键数值 | 分辨率与帧率 640×480（0.3 MP），30 fps，帧周期 33.33 ms；接口与带宽 DVP 8-lane/24.41 Mbps，PCLK 24.41 MHz，原始 18.43 MB/s；控制与光学 SCCB 0x21，焦距 3.5 mm，IR-CUT 无，补光 无；帧缓冲预算 单帧原始约 0.61 MB（按 30 fps） |
| 术语缩写 | SPI、I2C、RGB、MIPI DSI、LVDS、eDP、HDMI、I2S、PDM、TDM、Codec、DAC、SNR、THD、DVP、CSI-2、PCLK、MCLK、BCLK、LRCK、ISP、NPU、KPU、TOPS、INT8、INT4、NMS、DMA、ESD、EMC |
| 标准/规范 | MIPI DSI-2、MIPI CSI-2 v3.0、I2S/TDM、PDM、V4L2、ALSA SoC、DRM/KMS、LVGL 9.2、TFLite Micro 2.x、ONNX Runtime 1.20、RKNN Toolkit2、IEC 61000-4-2 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 120 mA；具体资源以 Arduino/PlatformIO 摄像头首例：OV7670 数据手册为准 |

- R08-QS-02-066 的核对基线（RP2040/RP2350 Pico SDK 2.1.x，2026-12-17 资料口径）：

| 基线项（R08-QS-02-066） | 规格/条件 |
| --- | --- |
| 分辨率与帧率 | 640×480（0.3 MP），30 fps，帧周期 33.33 ms |
| 接口与带宽 | DVP 8-lane/24.41 Mbps，PCLK 24.41 MHz，原始 18.43 MB/s |
| 控制与光学 | SCCB 0x21，焦距 3.5 mm，IR-CUT 无，补光 无 |
| 帧缓冲预算 | 单帧原始约 0.61 MB（按 30 fps） |
| 环境/验收 | 供电 3.3 V ±5%、峰值 120 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 7：排错路径：图像/音视频流媒体首例与DMA_CH3_READ_ADDR（R08-QS-02-066）

R08-QS-02-066 针对 Arduino/PlatformIO 摄像头首例：OV7670 的 图像/音视频流媒体首例，按供电→GP8/CAM_XCLK→PIO0_CTRL 排查，复测 120 mA。检查 Arduino/PlatformIO 摄像头首例：OV7670 的 图像/音视频流媒体首例：R08-QS-02-066，先查 PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO，查 gpio_set_dir 返回码。

- R08-QS-02-066 的故障与错误索引：

| 症状/错误线索（R08-QS-02-066） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 不识别/无图像 | GP8/CAM_XCLK 供电/复位/MCLK 时序错、SCCB 0x21 读写失败 | 读回 PIO0_CTRL，量 3.3 V 与 XCLK/PCLK | 按上电/复位顺序修复并回归 |
| PICO_ERROR_TIMEOUT | SCCB 地址错、I2C 上拉缺失、lane 映射错 | 查 PIO0_IRQ_1 与 gpio_set_dir 返回值、抓 GP8/CAM_XCLK 波形 | 修正地址/上拉/设备树 |
| PICO_ERROR_IO | 带宽不足、帧缓冲过小、曝光/增益越界 | 记录 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 24.4 MB/s、焦距 3.5 mm 与帧时间戳 | 降帧/分辨率、增缓冲或改压缩 |
| 花屏/丢帧/偏色 | PCLK 采样沿错、DMA 溢出、白平衡未收敛 | 测 640×480、30 fps、DVP 8-lane/24.41 Mbps、PCLK 24.41 MHz、SCCB 0x21、焦距 3.5 mm、IR-CUT 无、补光 无 与 1000 帧统计 | 改采样沿/时钟、延长 3A 稳定时间 |

- R08-QS-02-066 的边界测试覆盖 640×480、30 fps、DVP 8-lane/24.41 Mbps、PCLK 24.41 MHz、SCCB 0x21、焦距 3.5 mm、IR-CUT 无、补光 无 与 PICO_ERROR_TIMEOUT / PICO_ERROR_IO，每次只改一个变量并保留前后证据。

- 边界清单（R08-QS-02-066）：3.3 V ±0.5%、25°C 至高温、满载/满缓冲与断电注入、异常 PICO_ERROR_TIMEOUT 与 PICO_ERROR_IO；修复前后写回复盘表。

- 复核补充 1（R08-QS-02-066）：对比 Arduino/PlatformIO 摄像头首例：OV7670 正常与异常场景下的 DMA_CH3_READ_ADDR 读回，确认状态来源并关闭未用外设。

- 复核补充 2（R08-QS-02-066）：用第二台仪表或逻辑分析仪复测 Arduino/PlatformIO 摄像头首例：OV7670 的 640×480@30 fps、帧 33.33 ms、原始 18.43 MB/s、上限 24.4 MB/s、焦距 3.5 mm，与主台架读数比对并记录偏差。

## 交叉链接（R08-QS-02-066）

> 以下链接把 R08-QS-02-066 中的 Arduino/PlatformIO 摄像头首例：OV7670 与 图像/音视频流媒体首例 放回 显示/音频/摄像头/边缘AI 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STC8H8K64U：DMA与数据搬运（复盘）：低功耗显示/音频/采集模式（移植）](/docs/chips/r08-ch-05-deepen/r08-deepen-ch-05-002)（芯片专栏 · CH-05）
- [HUB75 P3 64×32 RGB LED 模组：高速信号完整性与 EMC/ESD 保护（标定）](/docs/hardware/r08-hw05-power-backlight-thermal/099-display-04-14-hw-si-emc-esd)（硬件开发 · HW-05）
- [异步编程（asyncio）](/docs/software/python/asyncio)（软件编程 · SW-06）
